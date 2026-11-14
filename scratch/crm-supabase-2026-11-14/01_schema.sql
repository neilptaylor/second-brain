-- MMOM CRM and production system: Supabase schema v1 (14 Nov 2026)
-- Run once in the Supabase SQL editor (or via the connector) on a fresh project, UK or EU region.
-- Row-level security is switched on for every table in this file. Nothing is readable
-- by the anon key. Neil (admin) sees everything. An editor sees only edits allocated to
-- them and the projects those edits belong to. Claude's server-side work uses the
-- service role key, which bypasses RLS and must never go in a web page.

-- Whatever "Automatically expose new tables" was set to at project creation,
-- nothing created from here on is granted to the anon (public) key.
alter default privileges in schema public revoke all on tables from anon;
alter default privileges in schema public revoke all on sequences from anon;
alter default privileges in schema public revoke all on functions from anon;

create extension if not exists citext with schema extensions;  -- Supabase keeps extensions out of public

-- ---------------------------------------------------------------------------
-- Enums
-- ---------------------------------------------------------------------------
create type contact_type as enum ('lead', 'client_family', 'network', 'test');
create type deal_stage   as enum ('new', 'contacted', 'engaged', 'in_discussion',
                                  'discovery', 'sales_call', 'proposal', 'won',
                                  'lost', 'lapsed', 'closed');
create type channel      as enum ('email', 'whatsapp', 'linkedin', 'call', 'meeting',
                                  'kit', 'instagram', 'post', 'other');
create type direction    as enum ('out', 'in');
create type action_status as enum ('open', 'done', 'skipped');
create type offer_shape  as enum ('hero_story', 'family_documentary', 'full_chorus', 'snapshot', 'other');
create type edit_status  as enum ('tbc', 'to_schedule', 'to_record', 'to_brief',
                                  'to_edit', 'to_feedback', 'complete');
create type editor_payment as enum ('wip', 'pending_invoice', 'pending_payment', 'paid', 'logged_in_xero');

-- ---------------------------------------------------------------------------
-- People with logins
-- ---------------------------------------------------------------------------
create table admins (
  user_id uuid primary key references auth.users(id) on delete cascade,
  name    text not null
);

create table editors (
  id           uuid primary key default gen_random_uuid(),
  name         text not null unique,          -- Vuk, Abhi, Jody
  email        citext unique,
  auth_user_id uuid unique references auth.users(id) on delete set null,
  active       boolean not null default true,
  created_at   timestamptz not null default now()
);

create or replace function is_admin() returns boolean
language sql stable security definer set search_path = public as $$
  select exists (select 1 from admins where user_id = auth.uid());
$$;

create or replace function my_editor_id() returns uuid
language sql stable security definer set search_path = public as $$
  select id from editors where auth_user_id = auth.uid();
$$;

-- ---------------------------------------------------------------------------
-- Sales
-- ---------------------------------------------------------------------------
create table campaigns (
  id         uuid primary key default gen_random_uuid(),
  name       text not null unique,            -- "London Welsh", "Christmas 2026", "Snapshot F5"
  channel    channel,
  starts_on  date,
  ends_on    date,
  notes      text,
  created_at timestamptz not null default now()
);

create table contacts (
  id               uuid primary key default gen_random_uuid(),
  first_name       text,
  last_name        text,
  email            citext unique,
  other_emails     citext[] not null default '{}',
  phone            text,
  contact_type     contact_type not null default 'lead',
  family_name      text,                       -- links client family members to a project
  parent_child     text,                       -- Parent, Child, B2B, Unknown
  lead_status      text,                       -- Airtable Lead Status, kept as it was
  temperature      text,                       -- Hot, Warm, Cold, Lapsed, No FUP
  priority         text,
  lead_source      text,                       -- options in knowledge/systems-map.md
  knows_me         text,                       -- Knows personally, Knew of me, Stranger
  referred_by      text,
  first_campaign_id uuid references campaigns(id) on delete set null,
  tags             text[] not null default '{}',   -- Airtable Tag field
  notes            text,
  kit_subscriber_id bigint unique,
  kit_state        text,                       -- active, cancelled, bounced...
  kit_tags         text[] not null default '{}',
  kit_synced_at    timestamptz,
  airtable_ids     text[] not null default '{}',   -- every Airtable row merged into this contact
  needs_review     text,                       -- why a human should look at this row
  created_at       timestamptz not null default now(),
  updated_at       timestamptz not null default now()
);
create index contacts_name_idx on contacts (lower(last_name), lower(first_name));
create index contacts_other_emails_idx on contacts using gin (other_emails);

create table deals (
  id              uuid primary key default gen_random_uuid(),
  contact_id      uuid not null references contacts(id) on delete cascade,
  campaign_id     uuid references campaigns(id) on delete set null,
  stage           deal_stage not null default 'new',
  situation       text,                        -- follow-up playbook play
  sales_stage_old text,                        -- Airtable Sales Stage, for reference
  offer_shape     offer_shape,
  price_quoted    text,
  value_pence     integer,
  discovery_call  boolean not null default false,
  discovery_on    date,
  sales_call      boolean not null default false,
  sales_call_on   date,
  won_on          date,
  lost_on         date,
  lost_reason     text,
  created_at      timestamptz not null default now(),
  updated_at      timestamptz not null default now()
);
create index deals_contact_idx on deals (contact_id);
create index deals_stage_idx on deals (stage);

create table touches (
  id          uuid primary key default gen_random_uuid(),
  contact_id  uuid not null references contacts(id) on delete cascade,
  deal_id     uuid references deals(id) on delete set null,
  campaign_id uuid references campaigns(id) on delete set null,
  occurred_on date not null,
  channel     channel not null default 'other',
  direction   direction not null default 'out',
  summary     text not null,
  source_ref  text,                            -- Gmail thread id, Fathom link, "screengrab 14 Nov"
  created_by  text not null default 'claude',
  created_at  timestamptz not null default now()
);
create index touches_contact_idx on touches (contact_id, occurred_on desc);

create table actions (
  id             uuid primary key default gen_random_uuid(),
  contact_id     uuid not null references contacts(id) on delete cascade,
  deal_id        uuid references deals(id) on delete set null,
  campaign_id    uuid references campaigns(id) on delete set null,
  due_on         date not null,
  channel        channel,
  title          text not null,                -- "chase 2", "send proposal"
  draft          text,                         -- the exact next message
  status         action_status not null default 'open',
  trello_card_id text unique,
  gmail_draft_id text,
  completed_on   date,
  created_at     timestamptz not null default now(),
  updated_at     timestamptz not null default now()
);
create index actions_open_due_idx on actions (due_on) where status = 'open';
-- One open action per contact: the Trello rule "one card per person, never two".
create unique index actions_one_open_per_contact on actions (contact_id) where status = 'open';

-- ---------------------------------------------------------------------------
-- Production
-- ---------------------------------------------------------------------------
create table projects (
  id               uuid primary key default gen_random_uuid(),
  family_name      text not null unique,
  buyer_contact_id uuid references contacts(id) on delete set null,
  deal_id          uuid references deals(id) on delete set null,
  offer_shape      offer_shape,
  status           text not null default 'in_production',  -- in_production, delivered, paused
  started_on       date,
  delivered_on     date,
  notes            text,
  created_at       timestamptz not null default now(),
  updated_at       timestamptz not null default now()
);

create table edits (
  id              uuid primary key default gen_random_uuid(),
  project_id      uuid not null references projects(id) on delete cascade,
  editor_id       uuid references editors(id) on delete set null,
  who             text,                         -- "Laila", "Family", "Jodie & Dad"
  session_type    text not null,                -- "1hr Child Briefing", "2hr Parent Life Story Recording", "Wrap Up"
  session_number  smallint,                     -- S1, S2, S3
  status          edit_status not null default 'tbc',
  session_at      timestamptz,
  budget_pence    integer,
  budget_text     text,                         -- original Airtable text, kept for checking
  payment_status  editor_payment,
  onboarding      text,
  notes           text,
  airtable_id     text unique,
  created_at      timestamptz not null default now(),
  updated_at      timestamptz not null default now()
);
create index edits_editor_idx on edits (editor_id);
create index edits_project_idx on edits (project_id);

-- ---------------------------------------------------------------------------
-- Money (Xero pulled weekly by Claude; Xero connector is read-only)
-- ---------------------------------------------------------------------------
create table invoices (
  id                uuid primary key default gen_random_uuid(),
  xero_invoice_id   text unique,
  number            text,
  contact_id        uuid references contacts(id) on delete set null,
  project_id        uuid references projects(id) on delete set null,
  issued_on         date,
  due_on            date,
  total_pence       integer not null,
  amount_paid_pence integer not null default 0,
  status            text,                       -- Xero status: DRAFT, AUTHORISED, PAID, VOIDED
  pay_method        text,                       -- card, bank transfer, GoCardless, Revolut link
  created_at        timestamptz not null default now(),
  updated_at        timestamptz not null default now()
);

create table payments (
  id              uuid primary key default gen_random_uuid(),
  invoice_id      uuid references invoices(id) on delete set null,
  xero_payment_id text unique,
  paid_on         date not null,
  amount_pence    integer not null,
  method          text,
  created_at      timestamptz not null default now()
);

create table weekly_snapshots (
  week_start            date primary key,     -- Monday
  cash_in_bank_pence    integer,
  cash_collected_pence  integer,
  forecast_90d_pence    integer,
  discovery_calls       integer,
  sales_calls           integer,
  won                   integer,
  lost                  integer,
  extra                 jsonb not null default '{}',
  created_at            timestamptz not null default now()
);

-- ---------------------------------------------------------------------------
-- updated_at triggers
-- ---------------------------------------------------------------------------
create or replace function touch_updated_at() returns trigger language plpgsql as $$
begin new.updated_at = now(); return new; end $$;

do $$ declare t text; begin
  foreach t in array array['contacts','deals','actions','projects','edits','invoices'] loop
    execute format('create trigger %I_updated before update on %I for each row execute function touch_updated_at()', t, t);
  end loop;
end $$;

-- ---------------------------------------------------------------------------
-- Row-level security: on for every table, admin sees all, editors see their own
-- ---------------------------------------------------------------------------
do $$ declare t text; begin
  foreach t in array array['admins','editors','campaigns','contacts','deals','touches','actions',
                           'projects','edits','invoices','payments','weekly_snapshots'] loop
    execute format('alter table %I enable row level security', t);
    execute format('alter table %I force row level security', t);
    execute format('create policy admin_all on %I for all to authenticated using (is_admin()) with check (is_admin())', t);
  end loop;
end $$;

-- Editors: read their own row, their own edits, and the projects those edits belong to.
create policy editor_self on editors for select to authenticated
  using (auth_user_id = auth.uid());

create policy editor_own_edits on edits for select to authenticated
  using (editor_id = my_editor_id());

create policy editor_update_own_edits on edits for update to authenticated
  using (editor_id = my_editor_id()) with check (editor_id = my_editor_id());

create policy editor_projects on projects for select to authenticated
  using (exists (select 1 from edits e where e.project_id = projects.id and e.editor_id = my_editor_id()));

-- Editors may change only status and notes on their own edits, never budget, payment or allocation.
create or replace function edits_editor_guard() returns trigger
language plpgsql security definer set search_path = public as $$
begin
  if is_admin() or auth.uid() is null then return new; end if;  -- Neil, or the service role
  if (to_jsonb(new) - 'status' - 'notes' - 'updated_at') <> (to_jsonb(old) - 'status' - 'notes' - 'updated_at') then
    raise exception 'Editors can change only status and notes';
  end if;
  return new;
end $$;
create trigger edits_editor_guard before update on edits for each row execute function edits_editor_guard();

-- Table privileges are granted here, not by Supabase's "Automatically expose new tables"
-- (leave that unticked). Logged-in users get the privilege, RLS above decides which rows.
grant usage on schema public to authenticated, service_role;
grant select, insert, update, delete on all tables in schema public to authenticated, service_role;

-- Nothing at all for the anon role.
revoke all on all tables in schema public from anon;

-- ---------------------------------------------------------------------------
-- Views (security_invoker so RLS still applies to whoever reads them)
-- ---------------------------------------------------------------------------
-- What hustle reads: every open action due in the next 7 days, overdue first.
create view lead_gen_due with (security_invoker = true) as
select a.id as action_id, a.due_on, a.channel, a.title, a.draft, a.trello_card_id, a.gmail_draft_id,
       c.id as contact_id, c.first_name, c.last_name, c.email, c.phone, c.contact_type,
       c.temperature, c.lead_source, d.id as deal_id, d.stage, d.situation,
       (select t.occurred_on from touches t where t.contact_id = c.id order by t.occurred_on desc limit 1) as last_touch_on,
       (select t.summary     from touches t where t.contact_id = c.id order by t.occurred_on desc limit 1) as last_touch
from actions a
join contacts c on c.id = a.contact_id
left join deals d on d.id = a.deal_id
where a.status = 'open' and a.due_on <= current_date + 7
order by a.due_on, c.last_name;

-- Live deals with no open action: the gaps hustle must fill.
create view deals_without_action with (security_invoker = true) as
select d.*, c.first_name, c.last_name, c.email
from deals d join contacts c on c.id = d.contact_id
where d.stage not in ('won','lost','lapsed','closed')
  and not exists (select 1 from actions a where a.contact_id = d.contact_id and a.status = 'open');

-- What an editor's page shows.
create view my_edits with (security_invoker = true) as
select e.id, p.family_name, e.who, e.session_type, e.session_number, e.status, e.session_at,
       e.notes, ed.name as editor
from edits e join projects p on p.id = e.project_id left join editors ed on ed.id = e.editor_id;

grant select on lead_gen_due, deals_without_action, my_edits to authenticated;

-- Final lock, after every table and view exists: the anon key gets nothing.
revoke all on all tables in schema public from anon;
revoke all on all functions in schema public from anon;

-- ---------------------------------------------------------------------------
-- Applied on Supabase 14 Nov 2026 (migration crm_v1_private_helpers): the helper
-- functions live in a private schema so the public API cannot call them.
-- ---------------------------------------------------------------------------
create schema if not exists private;
revoke all on schema private from public, anon;
grant usage on schema private to authenticated, service_role;
alter function public.is_admin() set schema private;
alter function public.my_editor_id() set schema private;
alter function public.edits_editor_guard() set schema private;
create or replace function private.edits_editor_guard() returns trigger
language plpgsql security definer set search_path = public as $$
begin
  if private.is_admin() or auth.uid() is null then return new; end if;
  if (to_jsonb(new) - 'status' - 'notes' - 'updated_at') <> (to_jsonb(old) - 'status' - 'notes' - 'updated_at') then
    raise exception 'Editors can change only status and notes';
  end if;
  return new;
end $$;
revoke all on all functions in schema private from public, anon;
grant execute on function private.is_admin(), private.my_editor_id() to authenticated, service_role;
revoke execute on function public.touch_updated_at() from public, anon, authenticated;
