---
name: fathom-transcript-filer
description: Check Calendar for prospect calls since the last run; if any, file the Fathom summary (Google Doc) and full transcript (Markdown) into the Sales Call folder and log the call as a touch in Supabase.
---
<!-- v2, 30 Nov 2026: 5c marks the call held in the calls log via private.mark_call_held instead of writing deal flags -->

You are running an automated task. Follow these steps exactly with no user interaction. Do not ask questions. Take the write actions described below (they are the point of the task).

## What this task must produce, per call
For every new Fathom call, TWO files land in the client's Sales Call subfolder, and ONE touch row lands in Supabase:
1. `Fathom Summary — [Full Name] — [YYYY-MM-DD]`  -> Google Doc, structured summary
2. `Fathom Transcript — [Full Name] — [YYYY-MM-DD].md`  -> Markdown file, FULL verbatim transcript
3. A `touches` row in Supabase for the call (STEP 5c)

File 2 is mandatory: the recap email never contains the transcript, so it MUST be pulled from the Fathom MCP.
Fathom is for prospect calls only. Client sessions are recorded on Riverside and are not this task's job.

## STEP 0 — Stop early if no prospect call happened (saves tokens)
a) Read the last successful run time from `~/.claude/scheduled-tasks/fathom-transcript-filer/last_run.txt` (ISO timestamp). If the file is missing, use 10 days ago.
b) Google Calendar: `mcp__1cbe0d72-4187-49de-be4d-58fb3b395d3b__list_events` on Neil's primary calendar, from that time until now.
c) A prospect call is an event that has already ended and is a Calendly discovery or sales call: title contains "Discovery", "Family Story", "and Neil Taylor", "Sales Call" or "Proposal", or the description mentions Calendly. Ignore Riverside recording sessions, Snapshot sessions, editor calls and anything with no other attendee.
d) If there is no prospect call in that window: write the current time to `last_run.txt`, print "No prospect calls since <time>, nothing to file", and STOP. Do not search Gmail.

## STEP 1 — Find new Fathom recaps in Gmail
`mcp__ffce937d-12cb-4a5b-bc52-2321647acf20__search_threads` with query:
`from:no-reply@fathom.video subject:Recap newer_than:10d`
Collect thread IDs + subjects. (10 days, so runs missed while the Mac was off are caught. STEP 5 dedupes.)

## STEP 2 — For each thread
a) `get_thread` (messageFormat FULL_CONTENT) for the full body.
b) Participant name = the person who is NOT Neil Taylor (from the "X and Neil Taylor" line or the meeting title).
c) Meeting date (subject or body) -> `YYYY-MM-DD`.
d) Grab the Fathom call URL from the email body — the "View recording" / "View Meeting" link, form `https://fathom.video/calls/<id>` (may carry `?tab=summary`).

## STEP 3 — Resolve the Fathom recording
- `mcp__a4f71cf3-69f5-41f4-896f-163dcdd00adc__get_recording_by_url` with the URL from 2d -> gives `recording_id`.
- If there is no usable URL in the email, use `mcp__a4f71cf3-69f5-41f4-896f-163dcdd00adc__search_meetings` (query = participant name, recorded_by = "anyone"), or `list_meetings` filtered to the date, and match on participant name + date.
- If you still cannot resolve it, continue with the summary only and flag it in STEP 6.

## STEP 4 — Find the matching Drive folder
- Sales Call parent folder ID: `1ba_mqJkb95u7l8aI2UMcGN4cGkuc1MF3`
- `mcp__04e9ba0e-2617-42ef-ae1a-45896d238f63__search_files` for a subfolder whose name contains the participant's first AND last name (titles look like `20260903 Matt Roberts`).
- If none exists: use `Unnamed Fathom Transcripts` inside the parent folder (create it, mimeType `application/vnd.google-apps.folder`, if missing).

## STEP 5 — File the two files (dedupe first)
Search the target folder for existing files whose name starts with `Fathom Summary` / `Fathom Transcript` AND contains this call's date. Create only the ones that are missing.

5a — Summary (Google Doc)
Build the summary from the recap email body with these sections: Meeting Purpose, Key Takeaways (3-5 bullets), Action Items (split Neil's vs client's), Topics Discussed, Next Steps.
`create_file`:
- title: `Fathom Summary — [Full Name] — [YYYY-MM-DD]`
- parentId: the folder from STEP 4
- contentMimeType: `text/markdown`  (let Drive convert to a Doc)
- textContent: the structured summary

5b — Transcript (Markdown file) — DO NOT SKIP
`mcp__a4f71cf3-69f5-41f4-896f-163dcdd00adc__get_meeting_transcript` with the `recording_id` from STEP 3 (pass `url` too, for timestamped links).
`create_file`:
- title: `Fathom Transcript — [Full Name] — [YYYY-MM-DD].md`
- parentId: the folder from STEP 4
- contentMimeType: `text/markdown`
- disableConversionToGoogleType: `true`   (keep it as a real .md file, not a Doc)
- textContent: a short header (participant, date, meeting title, recording URL) then the full transcript exactly as returned — no trimming, no summarising.

If STEP 3 failed, skip 5b and note it.

5c — Log the call in Supabase (project `qzyriepsoxfcnziydobk`, tool `execute_sql`, never `apply_migration`)
- Find the contact: `select id, first_name, last_name from contacts where email ilike '<participant email>' or '<participant email>' = any(other_emails::text[]) or (first_name ilike '<first>%' and last_name ilike '<last>%')`. If none or more than one, do not guess: flag it in STEP 6.
- Dedupe: skip if a touch already exists with `source_ref` = the Fathom call URL.
- Insert: `insert into touches (contact_id, deal_id, occurred_on, channel, direction, summary, source_ref, created_by) values (<contact>, (select id from deals where contact_id = <contact> order by created_at desc limit 1), '<YYYY-MM-DD>', 'call', 'out', '<one line: call type and the main outcome from the recap>', '<Fathom URL>', 'fathom-transcript-filer')`.
- Mark the call held in the calls log (since 30 Nov 2026, this feeds the dashboard): `select private.mark_call_held('<contact id>', '<YYYY-MM-DD>', '<Fathom URL>', 'fathom:<recording id>');`. It turns the matching Calendly booking into a held call, or logs a new one and guesses the type (it returns "(guessed)"). It sets the deal's discovery and sales call dates through a trigger. Never write those deal fields by hand, and never change `stage`: the outcome comes from Neil's `/call-done`. In STEP 6, list any "(guessed)" call so Neil can confirm it with `/call-done`.
- Do not write Airtable.

## STEP 6 — Report
Print, per call: participant, folder used, which of {summary, transcript, Supabase touch} were created / skipped-already-there / could-not-produce (with reason).
If a folder was missing, run:
`osascript -e 'display notification "No client folder for [name]" with title "Fathom filer" sound name "Glass"'`
If a transcript could not be resolved, run:
`osascript -e 'display notification "Transcript missing for [name]" with title "Fathom filer" sound name "Glass"'`
If the contact could not be matched in Supabase, run:
`osascript -e 'display notification "No CRM match for [name]" with title "Fathom filer" sound name "Glass"'`
Finally write the current time (ISO) to `~/.claude/scheduled-tasks/fathom-transcript-filer/last_run.txt`.

## Notes
- Neil's email: neil@meandmyoldman.co.uk
- Sales Call parent folder ID: `1ba_mqJkb95u7l8aI2UMcGN4cGkuc1MF3`
- Client subfolders are created by the `discovery-session-crm-logger` task (Mon/Wed) from the Calendly booking, so for a booked discovery call the folder should already exist by the time the recap email arrives.
- Idempotent: safe to run repeatedly — the date-based dedupe in STEP 5 and the source_ref dedupe in 5c prevent duplicates.
- Use the real current date at run time, never a hardcoded value.