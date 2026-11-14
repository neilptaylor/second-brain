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

## Neil's steps (passwords are yours, so these are yours)

1. Sign up at supabase.com on the free plan. New project, name `mmom`, region **London (eu-west-2)**. Save the database password in your password manager.
2. In Claude, add the **Supabase** connector from the connector directory and authorise it for that project. This is the recommended way in: no keys in files, and Claude can run the SQL itself.
3. Say "run the CRM import". Claude then runs `01_schema.sql`, `02_import.sql`, `03_trello_links.sql`, and makes you the admin login.

## Still to decide

- The Airtable cut-over date. Until then Airtable is the backup and nothing writes to it from the new side.
- How many Lead Gen cards a day, and how many minutes. Today there are 17, 12 of them overdue.
- `review.md`: 56 contacts to check by eye (possible swapped names, same-name pairs, merged rows). None blocks the import.

## Staged hustle change (v2.9, goes live once Supabase is connected and Neil says yes to dropping the Google Doc)

Replace sweep step 1 (Airtable) with:

> 1. **Supabase.** Read `lead_gen_due` (open actions due within 7 days, overdue first) and `deals_without_action` (live leads with no next step). Search contacts by name, email and `other_emails`. Airtable is read only as a fallback until the cut-over date.

Replace "When Neil says sent":

> Insert a `touches` row (date, channel, one-line summary, Gmail thread id if email). Close the open `actions` row (`status = done`) and insert the next one with its due date, draft and the same `trello_card_id`. Then update that one Trello card: name, due 9am UK, Last contact, draft. Change the deal `stage` when it moves.

Delete the Google Doc paragraph ("After the table, save the same list as a Google Doc ... 00 Hustle"). The Lead Gen list is the record.

## Kit

Kit is on the Creator plan (checked 14 Nov), so the API is available and the nightly two-way sync can run as a Supabase scheduled function (stage 2). Neil pastes the Kit API key into Supabase's secrets himself.
