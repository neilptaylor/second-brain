# End-to-end system map and gaps

The business runs in stages in `Shared drives/Systems`. This maps each stage to the skills and automations that support it, and names what is missing.

## Coverage

| Stage | Drive folder | Skills | Automations | State |
|---|---|---|---|---|
| Strategy | 00 Strategy | weekly-action-plan, morning | none | Thin. Campaigns, Core, Grief, Book all sit as folders with no skill behind them |
| Awareness | 01 Awareness | linkedin-post, linkedin-engagement, instagram, newsletter, lead-magnet, carousel, visual, podcast-pr, alex-hormozi-youtube | journorequest-watch, 3 advisor YouTube syncs | Strongest stage by far |
| Enquiry | 02 Enquiry | none | discovery-session-crm-logger, questions-lead-crm-logger | **Weakest stage.** Four files and no skill |
| Sale | 03 Sale | proposal, sales-strategist, voice-check, follow-up | 8 named follow-up tasks, onboarding-call-followup-scheduler | Covered around the call. The call itself runs off master scripts in Drive, see `knowledge/offer/sales-call-scripts.md`. Follow-ups are hardcoded per person |
| Collections | 04 Collections | none | none | **Empty folder. No system at all** |
| Onboarding | 05 Onboarding | onboarding-complete, new-client, client-folder-setup, onboarding | editor-pipeline-session-logger | Covered, but four overlapping skills doing adjacent jobs |
| Production | 06 Production | editor-briefing | interview-briefing-watcher, fathom-transcript-filer | Covered |
| Post production | 07 Post Production | none | none | **Two docs from January 2025. No skill** |
| Delivery and referrals | 08 Delivery & Referrals | client-handover | wrapup-date-watcher, wrapup-brief-check | Covered |

## The four real gaps

**1. Enquiry has no skill.** The stage between someone raising a hand and a discovery call being booked is the narrowest point in the funnel and it is unautomated. The VSL workflow doc exists, the pre-discovery video exists, but nothing drafts the reply to an enquiry, qualifies it, or moves it. The known between-calls VSL gap sits here too: nothing is sent between Discovery and the Sales Call.

**2. Collections is completely empty.** No invoice trigger, no payment chase, no deposit terms, no failed-payment path. Money is the one stage with zero system. Xero is connected and unused by any skill.

**3. Post production is a dead stage.** Two documents, both from January and February 2025, covering artwork and emailing the audiobook. Everything between the editor delivering and the family receiving is tribal knowledge.

**4. Strategy is folders, not a system.** Campaigns, Core, Grief and Book are storage. The weekly action plan skill plans the week but nothing connects the quarterly strategy to what the week actually contains.

## Structural problems, not stage gaps

- **Follow-ups are hardcoded per person.** There are eight scheduled tasks named after individual prospects. That is a symptom of a missing pattern: one follow-up engine reading the CRM, not one task per human.
- **Onboarding has overlapping skills.** (client-onboarding-complete retired 16 Oct 2026, it was a stale email-only duplicate of onboarding-complete.) Still to untangle: onboarding-complete, onboarding, new-client, client-folder-setup. Some are duplicates from different homes, some are genuinely different jobs. Needs untangling before anything is built on top.
- **Tier language is stale everywhere outside this repo.** The Onboarding folder still has Bronze, Silver and Gold SOPs. Pricing is now options A to D. Every SOP referencing a tier name is wrong. The repo's own skills were swept clean on 22 Sep 2026, see `docs/drive-skill-sync-2026-09-22.md`, but the Drive SOPs have not been touched.

## Lead source tracking (added 6 Oct 2026)

- **Airtable Full CRM was the master until 14 Nov 2026** (now a frozen backup, see "CRM: Supabase" below; the field definitions here still apply to the Supabase columns of the same name). Every lead gets `Lead Source` (dropdown: LW Email Campaign, LinkedIn Engagement, LinkedIn Inbound, DM Outbound, Instagram Inbound, Lead Magnet (107 Questions), Kit Newsletter, Podcast, Referral, Talk / Event, Google, Press / Magazine, Other) and `Knows Me` (Knows personally, Knew of me, Stranger). Channel and relationship are separate on purpose: an old contact who came via a LinkedIn post is LinkedIn Inbound + Knows personally.
- Tick-boxes `Discovery Call`, `Sales Call`, `Won` carry each lead's funnel. Back-filled from the Sales Conversion tab.
- `Referred By` holds the referrer name or publication.
- `Contact Type` (added 6 Oct 2026): Client family (parents, siblings, partners on a client project) and Test rows are not leads and are left off the Lead Source tab. Blank means Lead. A client's buyer is a Lead with Won ticked. Kit's Seg: Past Clients and Seg: In Progress tags are the client list to check new rows against.
- Kit (322 subscribers, 6 Oct 2026) will never equal the lead count: about 109 are clients and family, and leads who came by DM, LinkedIn or referral may never join the list.
- The old free-text field is kept as `Lead Source (old text)` for reference only.
- New leads go in with Lead Status "In Discussion".
- The `Lead Source` tab of the Lead Gen sheet (`1hlBVSI4k-sZdJW3Y_KgSzD4yuraPl07zUv4dO3Y7tcs`) is a report, refreshed every Monday 7am by the `lead-source-sync` scheduled task, or on request ("refresh lead sources").

## Calendly booking links (logged 7 Oct 2026)

All under `https://calendly.com/meandmyoldman/`. Individual slots hyperlink as `<link>/<UTC start time>`, for example `30min-connect/2026-10-13T16:00:00Z`.

- `15min-connect`, `20min-connect`, `30min-connect`: the "connect" set, for friends and network (Vinesy, 7 Oct). Use `30min-connect` as the open-diary link at the end of a friend email.
- `20min-family-story-discovery-session`, `30min-family-story-discovery-session`: discovery calls for leads.

## CRM: Supabase (live 14 Nov 2026)

The CRM moved off Airtable on 14 Nov 2026. Build notes and import files: `scratch/crm-supabase-2026-11-14/README.md`.

- **Database:** Supabase project MMOM, id `qzyriepsoxfcnziydobk`, London (eu-west-2), free plan, Neil's account. Claude reaches it through the Supabase connector (`execute_sql`). Tables: contacts, deals, touches, actions, campaigns, projects, edits, editors, invoices, payments, weekly_snapshots, field_options, user_prefs, funnel_inputs, funnel_snapshots. Row-level security is on for every table and the public key reads nothing.
- **Trello is where Neil works leads:** list "Lead Gen", first on the M&MOM board, one card per lead due within 7 days. Supabase is the record, Trello is the surface. Each open action carries its `trello_card_id`.
- **Logging a lead:** every automation uses `private.log_lead(...)` (find or create by email, deal, touch, open action, no duplicates).
- **Hustle roster:** view `hustle_roster` is where every hustle run starts: each open action plus every live deal with no action, with the flags `card_missing`, `unchecked` (draft not rebuilt from Gmail since the last touch, via `actions.checked_on`), `action_missing` and `email_missing`. Added 14 Nov 2026 after a Lead Gen-only sweep missed people.
- **Conversations:** `touches.body` holds the verbatim text of every LinkedIn or WhatsApp exchange Neil shares (screenshot or paste), logged against the contact the same turn. View `contact_conversation` lists a person's touches newest first; it is read before any draft. Deals on a campaign with no `starts_on` are held by the campaign card and stay off `hustle_roster` (14 Nov 2026).
- **Dashboard:** `workflows/crm-dashboard/` (one static page on Cloudflare Workers, project `mmom-crm`, live at https://mmom-crm.meandmyoldman.workers.dev; deploy changes with `npx wrangler@4 deploy -c workflows/crm-dashboard.wrangler.jsonc`, Wrangler logged in to Neil's Cloudflare since 14 Nov 2026; Supabase Site URL points here). Neil signs in with his Supabase login (Authentication > Users, admin in `admins`); public sign-ups are off and nothing is readable without that login. Shows cash in, won this year, live pipeline, the subscriber breakdown on the funnel's Consideration row and a Subscriber to sale funnel (RPC `subscriber_stats`, snapshot nightly in `funnel_snapshots.sub_stats`, added 23 Nov 2026), chase this week (from `hustle_roster`), owed invoices and families in production. Built 14 Nov 2026.
- **Sales funnel tracking (30 Nov 2026):** table `calls` (one row per prospect call), RPC `sales_kpis`, the Sales funnel row at the top of the dashboard, the `/call-done` skill and Won = deposit collected. The Sales Conversion tab of the Lead Gen sheet is frozen. Full workflow: `knowledge/sales-funnel-tracking.md`; Google Doc in Shared drives/Systems/CRM Dashboard.
- **Production lists (16 Nov 2026):** `field_options` holds the dropdown lists for `edits.status`, `edits.session_type` and `edits.payment_status` (label, colour, order, "finished", shown or hidden). Neil edits them on the dashboard (Production > Edit lists); a value not in the list is rejected, a value in use can only be hidden. Editors have a colour in `editors.colour`. Each person's board layout and saved views are in `user_prefs` (one row per login).
- **Funnel (16 Nov 2026):** dashboard section from Awareness to Won. Impressions and followers (LinkedIn, Instagram account neilptaylor_) go into `funnel_inputs`: read in Chrome by the `funnel-social-numbers` scheduled task on the 1st of each month at 9am (LinkedIn has no free analytics feed for a personal profile; Instagram calls impressions "views"), or typed on the dashboard; subscribers (Kit active), live leads and won this year come from the CRM. Each stage shows its change against the newest figure at least a month older: `funnel_snapshots` stores subscribers, live leads and won this year every night at 02:45 (cron `funnel-snapshot-nightly`, function `private.take_funnel_snapshot`), backfilled for 17 Oct 2026 (subscribers 329 from Kit's growth stats, live leads unknown).
- **Editors and invoices (16 Nov 2026):** editors can move their own session's "Editor paid" between options ticked "Editors can set" (`field_options.editor_can_set`: WIP, Pending invoice, Pending payment), never to Paid or Logged in Xero. Enforced in `private.edits_editor_guard`.
- **Kit tags and source fields (19 Nov 2026):** tag families are Seg: (stage), Buyer/Parent/Child/Second Parent (role), Src: (where they came from), Rel: (Friend, Esher Rugby, KK 50th), Comms: 1:1 (has spoken to Neil directly) and Int: (what they clicked). Updated 20 Nov: Src: Podcast split into Src: John O'Leary Podcast and Src: Parenting Hell; Won (paid, running) and Finished (delivered) tags; Kit segments "Warm: talk to" and "Family of buyers"; private.log_lead gives lead-magnet sign-ups Cold; trigger deals_won_clears_temp empties contacts.temperature on won/closed; view private.crm_monthly_export feeds the scheduled task crm-monthly-sheet-export (1st of month 08:00) into Sheet 1PtEedoyUpN0A6xi90EjmUid5uGD2N342exLDA6f1cDE. Tags the website or a live automation uses are kept under their old names (107 Questions, 10Q, 107Q-*, marianne, ConversationPlaybook, BringThisUp, Source: Life With Grief, Record Guide, snapshot-*, Welcome-ed, In Welcome/Drift Sequence, Drift-ED, New (Prospective)). Kit custom fields first_source, first_medium, first_campaign, first_content, first_landing_page, signup_page, signup_date, latest_content are filled by every website sign-up form (first touch never overwritten); sign-ups are also logged in the site's lead_signups table with visitor_id. Plan and explainer: Drive 09 Newsletter OS/Kit Audience Tidy, Nov 2026. Supabase work tables: private.warm_network_2026_11, private.kit_retag_2026_11.
- **Kit:** two-way sync every night at 02:15 (Supabase cron job `kit-sync-nightly`, edge function `kit-sync`, source in `workflows/supabase/functions/kit-sync/`). Kit to Supabase: every subscriber's id, state and tags; new subscribers become leads. Supabase to Kit: a deal stage adds a segment tag (discovery, sales call or proposal adds "Seg: In Sales"; won in the last 60 days adds "Seg: In Progress"). Tagging is **live** since 14 Nov 2026 (`private.settings` key `kit_tagging_live`). Neil confirmed both tags start nothing: they are exclusions. Since 23 Nov 2026 the Friday newsletter (stories, credibility, podcast appearances) goes to everyone including Seg: In Progress; campaigns (Black Friday, Christmas, any push down the funnel) still exclude Buyer, Won, Seg: In Progress and Seg: In Sales. Every tag added is logged in `private.kit_tag_log`. Tags are never removed. Runs are logged in `private.kit_sync_runs`.
- **Backup:** every Sunday 18:00 the `crm-weekly-backup` task exports every table as gzipped JSON to Google Drive, `Mega Claude Cowork/Claude Outputs/CRM Backups/`, keeping the last 12. The database password sits in the Mac Keychain item `mmom-supabase-db` (a copy is in Neil's Passwords app); scripts in `workflows/crm-backup/`. The free plan has no automatic backups, so this is the only one.
- **Scheduled tasks on Supabase:** fathom-transcript-filer, discovery-session-crm-logger, inbound-weekly-scan, lead-source-sync, crm-weekly-backup, xero-weekly-pull (Sundays 17:00, Xero read-only into invoices, payments and weekly_snapshots). They only run while the Mac is on and the app open; the Kit sync runs inside Supabase and does not need the Mac.
- **weekly-sales-tracker switched off 2026-11-16** (Neil's yes). The dashboard replaces it. The task file is kept and can be re-enabled.
- **Neil's decision 2026-11-16: keep Airtable, do not archive it** (no harm in holding on to it). It stays a frozen read-only backup that nothing writes to. Treat the cut-over and archive steps below as dropped, and do not ask for the archive yes on 30 Nov. Anything about archiving the other old sheets still needs his yes if it comes up.
- **Airtable cut-over: Mon 30 Nov 2026 (superseded by the decision above)** (set by Claude, Neil had no view). Until then Airtable is a frozen backup that nothing writes to. On that date, if Neil has worked from Lead Gen for two weeks without needing Airtable, Claude asks him for the yes to archive Airtable, the Client Sales Analysis sheet and the three Production Tracker sheets. Nothing is deleted without that yes.
