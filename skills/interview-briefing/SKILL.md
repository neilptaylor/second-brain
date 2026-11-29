---
name: interview-briefing
description: >
  Builds the Interview Briefing Neil takes into a parent recording session at Me & My Old Man.
  Session 1 is built from the children's transcripts and homework. Session 2 onwards is built
  from the parent's previous session transcript plus the briefing used going into it. Trigger
  when Neil says "/interview-briefing", "interview briefing for [parent]", "brief me for
  [parent] S1", "prep [parent]'s session", or asks what parent sessions are coming up and need
  a briefing. Manual, on demand. Not a scheduled job. Drafts only, never sends.
---
<!-- v1.1 2026-11-29: Case B now also drafts the parent email (editor-briefing Step 5c) and the briefing opens with 10 rewind and 10 thought-provoking questions. -->
<!-- v1.0 2026-11-20: replaces the interview-briefing-watcher scheduled task. Manual only. Structure itself is owned by editor-briefing Step 5. -->

# Interview Briefing

On demand. Neil names the parent (and session number if he knows it), or asks "what's coming up". Build only what is missing. Never rebuild an existing briefing.

Read `README.md` for voice. British English, no em dashes, "audio documentaries".

## Step 1: Find the session

**Neil named a parent.** Look up that person's `2hr Parent` rows in the Supabase production record.

**Neil asked what's coming up.** Pull every parent session in the next 6 days that has not happened yet.

Supabase project `qzyriepsoxfcnziydobk`, SELECT only. The production record is `edits` joined to `projects`. Columns: `projects.family_name`, `edits.who` (as Neil writes it: "Phil", "Mum", "Carl & Dad"), `edits.session_type` ("1hr Ch", "2hr Parent", "1hr Wrap Up", "1.5hr Wrap Up", "Other"), `edits.session_number` (1, 2, 3 for parents, blank for children), `edits.status` (tbc, to_schedule, to_record, to_brief, to_edit, to_feedback, complete, paid), `edits.session_at` (timestamptz, show in UK time), `edits.notes`.

```sql
select p.id as project_id, p.family_name, e.who, e.session_number, e.session_at, e.status, e.notes
from edits e join projects p on p.id = e.project_id
where e.session_type = '2hr Parent'
  and e.session_at >= now() and e.session_at < now() + interval '6 days'
  and e.status in ('tbc','to_schedule','to_record')
order by e.session_at;
```

If `session_number` is blank, sort that person's `2hr Parent` rows by `session_at` to work it out. If `who` is just "Mum" or "Dad", find the full name from the family's Drive folders or the onboarding email. No matching rows: say so in one line and stop.

## Step 2: Check whether a briefing exists

Search Drive for `title contains 'Interview Briefing' and title contains '[parent first name]'`.

Naming: `YYYYMMDD Interview Briefing [Parent Full Name]` for Session 1, `YYYYMMDD Interview Briefing [Parent Full Name] S[n]` for Session 2 onwards.

If a briefing for that person and session already exists, do not rebuild or overwrite it. Give Neil the link. If a title is ambiguous, leave it alone and tell him.

## Step 3: Which case

**Case A, Session 1.** Built from all the children's transcripts and homework. First confirm every child has been recorded: select the family's `1hr Ch` rows (`select e.who, e.status from edits e where e.project_id = '<project_id>' and e.session_type = '1hr Ch'`) and check each is at `to_brief` or beyond, and that each has a session folder with a transcript in Drive. If Supabase and Drive disagree, or a child clearly has not been recorded, do not build. Tell Neil what disagrees so he can decide. Children usually record twice, once about each parent: only sessions about this parent matter.

**Case B, Session 2, 3 or 4.** Built from the transcript of the parent's previous session, the briefing used going into it (read that first so ground is not repeated), and anything the children flagged that still has not been reached.

## Step 4: Gather sources

**Transcripts** are in the Editing shared drive: `[Family] - [Editor]` (e.g. "Taylors - Jodie", `1WeH_F2PtCNq5ZnzGXIuAXNdbbxzz9Ypi`), then a folder per parent, then chapter folders. Naming is inconsistent between families, so search by family and person name.

Two traps that blow context:
- `.vtt` transcripts are not readable via `read_file_content`. Use `download_file_content`, base64-decode, and collapse cue blocks into speaker lines with a short Python script.
- Large reads get persisted to a file. Extract what you need with `jq` or Python rather than reading the whole payload.

**Children's homework** is in the Child Primer_Homework (Responses) sheet, `1WSC3YBarKi3_CrHQW3o07i-9FBjCr6-zVlAoaed_wWY`. It is large: read it, then grep the persisted file for the family surname. The name column says which parent the response is about, in free text ("jodie taylor - Dad"). Match on that, not position. Struck-through text still counts as what the child said, but the un-struck line is usually the one they landed on. Note the difference.

## Step 5: Build the doc

Load the `editor-briefing` skill and follow its Step 5 for the matching case. It owns the structure. If it cannot be loaded, copy the shape of the examples:
- Phil Taylor S1 (Case A, fullest): `10S-bR6PTNBB_HHsRy1ACpCXD2N6UVsz28Rq2CSmtVt0`
- Maggie Taylor S2: `1_HxVm4FEGMO1W-h60PBO1jXV_8LvDqbBCSP8171FpU4`
- Maggie Taylor S3 (Case B): `1iDXrvGS_gM6tUrzGtBT6F-FuZ0eROmWeoBcDzK6tnNo`

What to preserve:
- Sensitivities go first, if the children flagged any: what to avoid, what is safe, and why.
- Life stages in the order of the parent's life, flagged as second-hand and possibly wrong.
- Tag every want-to-know with the child who said it.
- Quote questions verbatim.
- Name the gaps ("neither child knows X").
- Where two children's accounts conflict, say so and mark it to pin down.
- Finish with a suggested session arc and a few craft notes.

Write as HTML (`<h1>` title, `<h3>` section headings, real `<a href>` links) and upload with `contentMimeType: "text/html"` and `mimeType: "application/vnd.google-apps.document"`. No `<hr>` tags. Read the doc back to confirm the styles landed.

Save into the parent's folder for that session. Before creating a new folder, check for one under a name you have not matched (e.g. "Ch7 & 8 Phil Taylor" may be S3 with no explicit "S.3").

## Step 6: Report

Three lines: the session day, date and time, what the briefing was built from, the single sharpest point to know going in, and the doc link as a real link. For Case B, also draft the email to the parent per editor-briefing Step 5c (Gmail draft, never sent); otherwise no email unless Neil asks. If transcripts are missing entirely, say so rather than building a thin briefing from homework alone.

## Guard rails

- Never send email. Drafts only, and only if asked.
- Never overwrite or rebuild an existing briefing.
- Supabase is read-only here. Status changes belong to editor-briefing after a session is recorded. Airtable has been a frozen backup since 14 Nov 2026: never read it.
- Never RSVP to or modify a calendar event.
