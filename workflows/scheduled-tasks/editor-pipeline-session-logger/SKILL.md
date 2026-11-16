---
name: editor-pipeline-session-logger
description: Logs new Calendly 1hr Child Briefing / 2hr Parent Life Story Recording bookings into the Supabase production record (edits), filling in real dates on the placeholder rows the new-client skill created.
---

You are checking Neil's Gmail for new Calendly recording-session bookings and logging the real dates into the Supabase production record (project `qzyriepsoxfcnziydobk`, tables `projects` and `edits`, the data behind the Production Tracker at https://mmom-crm.meandmyoldman.workers.dev/).

## 1. Find matching emails
Search Gmail (search_threads on connector ffce937d-12cb-4a5b-bc52-2321647acf20) with:
`from:notifications@calendly.com (subject:"1hr Child Briefing" OR subject:"2hr Parent Life Story Recording") newer_than:1d`
Only process emails whose subject starts "New Event:" — ignore "Canceled:" and "Updated:" subjects (those are reschedules/cancellations, not new bookings; leave them for Neil to handle manually since this task doesn't yet handle rescheduling).

For each matching thread, call get_thread (messageFormat FULL_CONTENT) to get the full body.

## 2. Extract from the email body
- Invitee Name (from "Invitee:") — the last word/token is normally the family surname, e.g. "Geoff Griffiths" → family "Griffiths". Use judgement for multi-word surnames.
- Event Type: "1hr Child Briefing" or "2hr Parent Life Story Recording" (from "Event Type:")
- Event Date/Time (from "Event Date/Time:", e.g. "11:00 - Friday, 14 August 2026") — convert to an ISO datetime

Note: for "1hr Child Briefing" events the invitee is often a parent/guardian booking on behalf of a child, not the child themselves — don't assume the invitee name is the interviewee.

## 3. Match to an existing placeholder row (fill in, don't duplicate)
Use the Supabase connector (execute_sql, project `qzyriepsoxfcnziydobk`). Map the Calendly event type to `edits.session_type`: "1hr Child Briefing" is `1hr Ch`, "2hr Parent Life Story Recording" is `2hr Parent`. Statuses are lower-case values: tbc, to_schedule, to_record, to_brief, to_edit, to_feedback, complete, paid.

Find the family: `select id from projects where family_name ilike '<surname>'`. Then find placeholders: `select id, who, session_number, status from edits where project_id = '<id>' and session_type = '<mapped type>' and session_at is null and status in ('tbc','to_schedule') order by session_number nulls first, created_at`. If there is more than one, take the first (S1 before S2 before S3; unnumbered first if none are numbered). Update that row: `update edits set session_at = '<UK clock time, e.g. 2026-11-17 15:00:00+00 in winter, +01 in summer>', status = 'to_record' where id = '<id>'`. Write the UK clock time, because the board shows session_at in UK time (Europe/London), including for clients abroad.

If no placeholder matches (family not pre-logged by the new-client skill, or all placeholders already have a date), insert a new row instead: `insert into edits (project_id, who, session_type, status, session_at, notes)` with who = the invitee's first name, status `to_record` and notes "No matching placeholder found, created directly from Calendly booking, please verify who and session number." If the family has no `projects` row, do not create one: flag it in the report.

## 4. Report
Summarize what was processed this run: how many matching emails found, how many existing placeholder rows updated (family + session type + edit id), how many new rows created because no placeholder matched (flag these clearly since they need Neil's review), and how many were skipped as duplicates/already-scheduled. If no matching emails were found this run, just say so briefly — don't produce a verbose report for a no-op run.

## Notes
- Don't mark emails as read or otherwise modify the Gmail thread — there are no label-write permissions available to this task (same constraint as discovery-session-crm-logger).
- Supabase is the record. Do not write to the Editor Pipeline Google Sheet, and do not use Airtable: it has been a frozen read-only backup since 14 Nov 2026 (cut-over date Mon 30 Nov 2026).
