// Nightly Kit <-> Supabase sync for the MMOM CRM.
// Kit -> Supabase: every subscriber's id, state and tags onto the matching contact (by email);
//   new active subscribers become lead contacts via private.log_lead.
// Supabase -> Kit: deal stage sets a segment tag. Dry-run (logged, not applied) until
//   private.settings kit_tagging_live = 'true'. Tags are only ever added, never removed.
// Auth: header x-sync-secret must match the Vault secret kit_sync_secret.
import postgres from "npm:postgres@3.4.4";

const KIT = "https://api.kit.com/v4";
const KEY = Deno.env.get("KIT_API_KEY") ?? "";

async function kit(path: string, init: RequestInit = {}) {
  const r = await fetch(KIT + path, {
    ...init,
    headers: { "X-Kit-Api-Key": KEY, Accept: "application/json", "Content-Type": "application/json" },
  });
  if (!r.ok) throw new Error(`Kit ${r.status} on ${path}: ${(await r.text()).slice(0, 200)}`);
  return r.status === 204 ? null : await r.json();
}

async function all(path: string, field: string) {
  const out: any[] = [];
  let after: string | null = null;
  do {
    const sep = path.includes("?") ? "&" : "?";
    const j: any = await kit(`${path}${sep}per_page=1000${after ? `&after=${encodeURIComponent(after)}` : ""}`);
    out.push(...(j[field] ?? []));
    after = j.pagination?.has_next_page ? j.pagination.end_cursor : null;
  } while (after);
  return out;
}

const STAGE_TAGS: Record<string, string> = {
  discovery: "Seg: In Sales",
  sales_call: "Seg: In Sales",
  proposal: "Seg: In Sales",
  won: "Seg: In Progress",
};

Deno.serve(async (req) => {
  const sql = postgres(Deno.env.get("SUPABASE_DB_URL")!, { prepare: false, max: 1 });
  const summary: Record<string, unknown> = {};
  try {
    const [{ s }] = await sql`select decrypted_secret as s from vault.decrypted_secrets where name = 'kit_sync_secret'`;
    if (!s || req.headers.get("x-sync-secret") !== s) return new Response("unauthorised", { status: 401 });
    if (!KEY) throw new Error("KIT_API_KEY secret is not set");

    // ---- Kit -> Supabase
    const subs = await all("/subscribers?status=all", "subscribers");
    const tags = await all("/tags", "tags");
    const tagsBySub = new Map<number, string[]>();
    for (const t of tags) {
      const members = await all(`/tags/${t.id}/subscribers?status=all`, "subscribers");
      for (const m of members) tagsBySub.set(m.id, [...(tagsBySub.get(m.id) ?? []), t.name]);
    }
    const rows = subs.map((x: any) => ({
      id: x.id,
      email: String(x.email_address ?? "").toLowerCase().trim(),
      first_name: x.first_name ?? null,
      state: x.state ?? null,
      tags: (tagsBySub.get(x.id) ?? []).sort(),
    })).filter((r: any) => r.email);
    summary.kit_subscribers = rows.length;
    summary.kit_tags = tags.length;

    const matched = await sql`
      with s as (select * from jsonb_to_recordset(${sql.json(rows)}::jsonb)
                 as x(id bigint, email text, first_name text, state text, tags text[]))
      update public.contacts c set
        kit_subscriber_id = coalesce(c.kit_subscriber_id, s.id),
        kit_state = s.state, kit_tags = s.tags, kit_synced_at = now()
      from s
      where c.kit_subscriber_id = s.id
         or (c.kit_subscriber_id is null and (c.email = s.email or s.email = any(c.other_emails::text[])))
      returning c.id`;
    summary.contacts_updated = matched.length;

    const added = await sql`
      with s as (select * from jsonb_to_recordset(${sql.json(rows)}::jsonb)
                 as x(id bigint, email text, first_name text, state text, tags text[]))
      select private.log_lead('lead_magnet', s.email, s.first_name, null, null,
               case when '107 Questions' = any(s.tags) then 'Lead Magnet (107 Questions)' else 'Kit Newsletter' end,
               null, 'Joined the Kit list', 'kit:' || s.id, null, s.id) as contact_id
      from s
      where s.state = 'active'
        and not exists (select 1 from public.contacts c
                        where c.kit_subscriber_id = s.id or c.email = s.email or s.email = any(c.other_emails::text[]))`;
    const newIds = added.map((r: any) => r.contact_id).filter(Boolean);
    summary.new_leads = newIds.length;
    if (newIds.length) {
      await sql`
        with s as (select * from jsonb_to_recordset(${sql.json(rows)}::jsonb)
                   as x(id bigint, email text, first_name text, state text, tags text[]))
        update public.contacts c set kit_state = s.state, kit_tags = s.tags, kit_synced_at = now()
        from s where c.kit_subscriber_id = s.id and c.id = any(${newIds}::uuid[])`;
    }

    // ---- Supabase -> Kit (segment tags from deal stage)
    const live = (await sql`select value from private.settings where key = 'kit_tagging_live'`)[0]?.value === "true";
    const tagId = new Map(tags.map((t: any) => [t.name, t.id]));
    const wanted = await sql`
      select c.id as contact_id, c.kit_subscriber_id, c.kit_tags, d.stage
      from public.contacts c
      join lateral (select stage, won_on from public.deals where contact_id = c.id order by updated_at desc limit 1) d on true
      where c.kit_subscriber_id is not null and c.kit_state = 'active' and c.contact_type = 'lead'
        and (d.stage in ('discovery','sales_call','proposal')
             or (d.stage = 'won' and d.won_on >= current_date - 60))`;
    let queued = 0, applied = 0;
    for (const w of wanted) {
      const tag = STAGE_TAGS[w.stage];
      if (!tag || (w.kit_tags ?? []).includes(tag) || !tagId.has(tag)) continue;
      if (live) {
        await kit(`/tags/${tagId.get(tag)}/subscribers/${w.kit_subscriber_id}`, { method: "POST", body: "{}" });
        await sql`update public.contacts set kit_tags = array_append(kit_tags, ${tag}) where id = ${w.contact_id}`;
        applied++;
      } else queued++;
      await sql`insert into private.kit_tag_log (contact_id, kit_subscriber_id, tag, reason, applied)
                values (${w.contact_id}, ${w.kit_subscriber_id}, ${tag}, ${"deal stage " + w.stage}, ${live})
                on conflict do nothing`;
    }
    summary.tagging = live ? "live" : "dry-run";
    summary.tags_applied = applied;
    summary.tags_would_apply = queued;

    await sql`insert into private.kit_sync_runs (ok, summary) values (true, ${sql.json(summary)})`;
    return new Response(JSON.stringify(summary), { headers: { "Content-Type": "application/json" } });
  } catch (e) {
    summary.error = String(e);
    try { await sql`insert into private.kit_sync_runs (ok, summary) values (false, ${sql.json(summary)})`; } catch (_) { /* ignore */ }
    return new Response(JSON.stringify(summary), { status: 500, headers: { "Content-Type": "application/json" } });
  } finally {
    await sql.end();
  }
});
