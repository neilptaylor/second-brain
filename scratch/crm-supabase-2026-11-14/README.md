# MMOM CRM on Supabase: v1 build, 14 Nov 2026

Working folder for the move off Airtable. Not a source of truth until the import has run and Neil has worked five leads from it.

## What is here

| File | What it is |
|---|---|
| `01_schema.sql` | Every table (contacts, deals, touches, actions, campaigns, projects, edits, editors, invoices, payments, weekly snapshots), row-level security on all of them, and the views hustle and the editor page read. |
| `clean_airtable.py` | Turns the Airtable and Kit exports into `data/`. Re-runnable, same ids every time. |
| `data/` | Contact data, never committed (`.gitignore`). Raw exports, cleaned CSVs, `02_import.sql`, `03_trello_links.sql`, `review.md`. |

## Tested

Loaded into a real Postgres (PGlite) with Supabase's auth stubbed: 711 contacts (663 from Airtable after merging 17 duplicate rows, 48 from Kit only), 241 deals, 228 touches, 90 open actions, 12 projects, 68 edits, 426 Kit subscribers linked. Logged in as Vuk: 0 contacts, only his own 44 edits, cannot change budget or another editor's edit. The anon key reads nothing. Running the import twice changes nothing.

## Live status (14 Nov 2026)

- Project MMOM, `qzyriepsoxfcnziydobk`, London (eu-west-2). Supabase connector authorised. Security advisor: no warnings. The public key reads nothing.
- Imported: 711 contacts, 241 deals, 228 touches, 90 actions, 12 projects, 68 edits, 426 Kit subscribers linked, 17 Lead Gen cards linked to their actions.
- `private.log_lead(...)` is the one way automations log a lead (finds or creates by email, deal, touch, open action, dedupe). Not callable from outside.
- DB password in the Mac Keychain (`mmom-supabase-db`). `workflows/crm-backup/` holds the backup and import scripts.
- Scheduled tasks on Supabase: fathom-transcript-filer, discovery-session-crm-logger, inbound-weekly-scan, lead-source-sync, weekly-sales-tracker, crm-weekly-backup (new, Sundays 6pm). questions-lead-crm-logger is not scheduled; the Kit sync replaces it.
- Skills on Supabase: hustle v2.9, inbound v1.3.

## Decided since

- Airtable cut-over: Mon 30 Nov 2026 (see knowledge/systems-map.md). Lead Gen cards: as many as are due, a handful a day (Neil).
- Kit two-way sync live nightly at 02:15, tagging in dry-run.

## Still to decide
- `review.md`: 56 contacts to check by eye (possible swapped names, same-name pairs, merged rows). None blocks the import.

## Staged hustle change (v2.9, goes live once Supabase is connected and Neil says yes to dropping the Google Doc)

Replace sweep step 1 (Airtable) with:

> 1. **Supabase.** Read `lead_gen_due` (open actions due within 7 days, overdue first) and `deals_without_action` (live leads with no next step). Search contacts by name, email and `other_emails`. Airtable is read only as a fallback until the cut-over date.

Replace "When Neil says sent":

> Insert a `touches` row (date, channel, one-line summary, Gmail thread id if email). Close the open `actions` row (`status = done`) and insert the next one with its due date, draft and the same `trello_card_id`. Then update that one Trello card: name, due 9am UK, Last contact, draft. Change the deal `stage` when it moves.

Delete the Google Doc paragraph ("After the table, save the same list as a Google Doc ... 00 Hustle"). The Lead Gen list is the record.

## Kit

Kit is on the Creator plan (checked 14 Nov), so the API is available and the nightly two-way sync can run as a Supabase scheduled function (stage 2). Neil pastes the Kit API key into Supabase's secrets himself.
