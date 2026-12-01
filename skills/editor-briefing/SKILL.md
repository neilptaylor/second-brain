---
name: editor-briefing
description: "Creates an Editor Briefing doc for a client editing session at Me & My Old Man, links it to the Drive editing folder and the matching recording (Riverside or Zoom), reformats the raw transcript into a clean Google Doc and .md file, proposes chapter titles from the transcript (fixed formula for a Child Briefing or Wrap Up, 3-4 house-style options for a Parent Session), fills in the music track for each chapter and logs each selected track against its chapter in the music tracking sheet, moves the session's status on in the Supabase production record, and drafts the Gmail handoff to the assigned editor. Also handles interviewer prep: after the last child in a family is recorded, it builds an Interview Briefing for the parent's Session 1 from all children's transcripts; after a parent's Session 1, it builds a follow-up briefing for Session 2, and so on for later sessions. Use whenever Neil says \"brief the editor for [family/interviewee] session [n]\", \"create the briefing doc for [name]\", \"set up Ch[x]&[y] briefing\", or names a family + chapters + session number for handing a recording to an editor. Trigger even on terse asks like \"briefing for Jim Kumar S2\" — ask for missing pieces rather than skipping."
---

<!-- v1.29 — 2026-11-29: Final-session emails stay short. Each parent gets one two-page PDF (page 1 their own questions, page 2 the quickfire; 12pt, A4, built from HTML with headless Chrome), both attached to the Gmail draft. The Interview Briefing keeps the full 10 and 10, the one-pagers carry the set Neil has chosen. Neil trims drafts in Gmail, so read the live draft before changing it and make a new draft rather than overwrite his. Neil, Ann and Peter Sturgess S3. -->
<!-- v1.28 — 2026-11-29: The S3 (final session) Interview Briefing opens with "Still to cover from children", cross-referencing the parent's S1 and S2 transcripts against every recorded child's transcript and homework. Step 5c gains the tone of Neil's sent Rowena email, the 10 and 10 counts confirmed, speaker-fit rules, and the final-session quickfire exception (full set from the child's transcript, family round included). Neil, Peter Sturgess S3. -->
<!-- v1.30 — 2026-12-01: V1 deadline is never a question for Neil. Source it from his request, then his sent emails and threads with the editor, then sibling rows; set it with the status update; sweep every row of the family each briefing and fix missing or changed deadlines from Gmail (Step 4, Input 6). Neil, Sturgess and Hayward. -->
<!-- v1.26 — 2026-11-29: V1 deadline is always asked for and set on the dashboard row with status To edit (Step 4). Next-session Interview Briefing now opens with Where we left off, 10 rewind questions, 10 thought-provoking questions (Parent Reflection Guide + 107 Questions doc as sources), replacing v1.25's 3 and 3. New Step 5c drafts the thank-you email to the parent with the same lists for Neil to trim to 2-3, plus the closing questions before the final parent session (S3 unless /new-client says otherwise). Neil, Rowena Hayward S1. -->
<!-- v1.27 — 2026-11-29: Step 5c weights the advance questions by session. S2 follows the timeline and gaps in the history; reflective questions belong to S3, which has Neil's 30 minute reflection. Neil kept 5 and 5, so every line must be sendable. Neil, Rowena Hayward S2. -->
<!-- v1.25 — 2026-11-29: Step 5 Case B (the next-session Interview Briefing) now opens with Where we left off, 3 rewind questions and 3 thought-provoking questions to send the parent in advance, all above the run-down of stories shared. Neil, Rowena Hayward S1. -->
<!-- v1.24 — 2026-11-27: a multi-child session about Dad (Haywards on Dad) needs its own Dad "Us" row in Supabase edits, like the Mum "Us" row. Create it when missing, copying project, editor and session_type from the Mum row. Neil, Hayward. -->
<!-- v1.23 — 2026-11-27: Steps 3c (music log), 4 (Supabase row), 4b (hours tracker, business-stats refresh, commit) run automatically on every session briefing, never waiting to be asked; Step 7 reports each one. Neil, Peter Sturgess S2. -->
<!-- v1.22 — 2026-11-26: a voice note Neil links is for the editor to hear. Link it with "please listen first", never transcribe or paraphrase it into the doc; only his typed commentary becomes bullets. A V1 deadline he gives goes in the Vuk email as "V1 Deadline [day] [date]". Neil, Ann Sturgess S2. -->
<!-- v1.21 — 2026-11-26: Step 4b moves only the briefed session's hours (child 1hr, parent 2hr, wrap up per Neil) from tracker columns H-J to C-E, leaves a "-" when a parked cell empties, then refreshes business-stats.md and commits. Neil, Hayward. -->
<!-- v1.20 — 2026-11-24: raw Riverside track download is part of every Riverside briefing, always via Chrome (Recordings tab, Download, Raw audio, once per speaker), moved into Raw Audio (Riverside) in the session folder before Step 7. Never left as an open item for Neil. Neil, Rafael Gomes Ch1. -->
<!-- v1.19 — 2026-11-23: Step 3c now fires the moment Neil names a track, same turn, before the doc and email. Neil, Ann Sturgess Ch2 & 3. -->
<!-- v1.18 — 2026-11-17: Step 3 now downloads every separate speaker track from Riverside into a "Raw Audio (Riverside)" sub-folder, keeps Chrome as the default for Riverside (MCP only a trial shortcut), retitles superseded stub briefings, and never calls a recording clean unchecked. Neil, Henry & Mum Ch1. -->
<!-- v1.17 — 2026-11-16: Step 5b now runs the testimonial scan itself after a Wrap Up briefing (children's opening answers, first 10 minutes of parent Session 1, the whole Wrap Up), and writes audio, video and written candidates into the family's /refer copy deck. Neil, Tillett set. -->
<!-- v1.16 — 2026-11-16: status, session type and editor paid are lists in field_options (Neil edits them on the dashboard), not fixed enums. -->
<!-- v1.15 — 2026-11-14: Step 4 uses the short session types, sets deadline_on, and knows the paid status and v1_on. -->
<!-- v1.14 — 2026-11-14: Step 4 now updates the Supabase edits row (status, editor, session date, doc link) instead of Airtable. Editors see their own rows on the dashboard. -->
<!-- v1.13 — 2026-11-12: added Step 4b, move the family's hours from tracker columns I-K into C-E (where they are counted) and refresh business-stats.md. -->
<!-- v1.12 — 2026-11-03: Abhi's handover always states the GBP fee and links his rate card (editor-contacts.md). Wrap Up commentary names which people share a Riverside track and notes the high-quality tracks go in the Drive folder. -->
<!-- v1.11 — 2026-11-02: added the track-record numbers rule (families, hours, countries come from the tracker, never memory). -->
<!-- v1.10 — 2026-10-05: Titles section moved to the bottom of the doc and
renamed "Titles (for Neil only)"; title options must favour quirky concrete
beats ("Squirrels at Tea") and carry any big theme (Zoroastrian values). -->
<!-- v1.9 — 2026-10-05: track logging promoted to its own mandatory Step 3c
with a read, update-the-seeded-row, duplicate-check, re-read procedure. It had
been skipped on Tillett Ch2 (Tanya & Mum), so Neil's tab 2 had no record for
him to check against. -->
<!-- v1.8 — 2026-09-25: added Step 5b — a Wrap Up briefing now flags the
referral-landing-page skill in its Step 7 report, since the wrap-up is the trigger
point for building a family's /refer-[family] page and Neil said he's prone
to forgetting otherwise. -->
<!-- v1.7 — 2026-09-22: merged the forked Drive lineage back in. Gained Step 3b
(propose chapter titles, fixed formula for Child Briefing and Wrap Up, 3-4
house-style options for a Parent Session) plus references/chapter-title-style-examples.md,
and the rule to log every selected track in the "family - selected tracks" tab.
Both had been developed only in the Drive copy between 24 Aug and 16 Sep. -->
<!-- v1.6 — 2026-09-18: two fixes.
(1) All editor rates are quoted to Neil in GBP, always — never USD, even for
editing whose rate card is denominated in USD with a GBP equivalent
alongside. Fixed Abhi's rate card in references/editor-contacts.md to state
GBP-only figures pulled from his current rate doc, and added a hard rule in
Step 6 that the handoff email must always quote GBP regardless of how the
source rate card is denominated. Previously Abhi's rates defaulted to USD
with GBP only as a fallback "if that's what's been used in the thread" —
this caused a live handoff email to quote $25 instead of the correct £22.
(2) Reiterated and hardened the music-link step: the Music Library &
Selections sheet
(https://docs.google.com/spreadsheets/d/1DtURDPqUp1rbz6lAGOY_WrCVeoo9l_JcXWJZOQ2fBTg/edit)
must actually be opened and the real hyperlink extracted and used in the
briefing doc's Music section — this step was skipped on a live job (left as
"TBC (Neil to add link)" instead of being looked up), so the instruction now
spells out that leaving it TBC is only acceptable after a genuine attempt
(Chrome tools unavailable, or track truly not found in the sheet), not as a
default shortcut. -->

<!-- v1.5 — 2026-09-17: added an "Edits" line (Heading 3) as the final item
in the briefing doc template, below Stings & Outro - Timestamps, so the
editor has a dedicated place to drop the G Drive link to their edits (V1, V2,
Final, etc.) once they start delivering work back. Previously there was no
place in the doc for the editor's return-delivery link. -->

Neil records life-story sessions with clients, then hands the raw footage to an
editor. Sessions are recorded on either Riverside or Zoom, depending on the
setup. Each editing chunk covers one recorded session — typically 1hr for a
child session, 2hr for a parent life-story session, or 1–1.5hr for a family
wrap-up — and needs a short briefing doc so the editor knows which files to use,
what music to drop in, and how long the piece should run. This skill produces
that doc and does the bits of bookkeeping that go with it: linking the Drive
folder + recording (Riverside or Zoom), reformatting the transcript, proposing
the chapter titles, and updating the CRM row so the session shows as handed
off.

There's a second, separate purpose bundled in here too: prepping Neil (as
interviewer, not editor) for upcoming sessions. Kids get interviewed first, and
what they say shapes the questions Neil should ask their parent. Once every
child in a family has been recorded, that's the moment to pull all the kids'
transcripts together into a single briefing for the parent's Session 1. And once
any parent session is done (S1, S2, S3, and so on), that transcript becomes the
basis for a follow-up briefing ahead of the next session, so Neil doesn't have
to remember everything that was covered or start the next session cold. Do
this automatically whenever it applies — don't wait to be asked separately,
since it's part of the same handoff moment as the editor briefing.

There's a third piece too: once the briefing doc and bookkeeping are done, the
handoff isn't complete until Neil actually has something to send the editor.
This skill drafts that Gmail handoff automatically as the final production
step, in each editor's own established style.

## Overview of steps

1. Find the Drive session folder
2. Create the editor briefing doc
3. Link the recording, download its transcript, and reformat it into a clean
   Google Doc and .md file saved in the session folder
3b. Propose chapter titles and write them into the doc
3c. Log every chosen track in tab 2 ("Family - Selected Tracks") of the music sheet
4. Update the production record in Supabase
4b. Move the family's hours into the counted columns of the Total Hours tracker,
   then refresh business-stats.md
5. Check whether this triggers an interviewer briefing (last child session, or
   parent S1, S2, S3...) and build it if so
5c. After a parent session that is not their last, draft the email to the
   parent with the thank-you, where we left off and the question lists
6. Draft the Gmail handoff to the assigned editor
7. Confirm with Neil

## Inputs needed

Before starting, make sure you have:

1. **Family name + interviewee** (e.g. "Kumar", "Jim Kumar")
2. **Session number and chapters** (e.g. "S1", "Ch3 & 4")
3. **Session date** in `YYYYMMDD` format — ask Neil if not given, don't guess
4. **Recording platform** — Riverside or Zoom. If not stated, ask; the lookup
   method in Step 3 differs between the two.
5. **Music track(s) per chapter** — Neil picks these by ear from the Music Library
   sheet, or sometimes hands you a direct Drive link to the track file itself —
   ask him for the track name(s) or link per chapter rather than choosing
   yourself. It's fine to leave a chapter as "TBC" if he doesn't have a pick yet
   — but once he HAS named a track, the link lookup in Step 3 is mandatory, not
   optional (see below).

6. **V1 deadline** (Neil, 29 Nov and 1 Dec 2026) — never blank, and never a
   question Neil has to answer first. Take it from, in order: what he says in
   the request; the deadlines in his sent emails and threads with the editor
   (Gmail, `to:` the editor, newest first, including any date the editor
   pushed back on and Neil accepted, and any "correction" email); the date on
   the family's sibling sessions still open on the dashboard. Set it on the
   dashboard row (Step 4) and put it in the editor email (Step 6) in the same
   run, and state the date and where it came from in Step 7 so he can change
   it. Only ask if there is no signal at all.

If any of these are missing, ask — don't invent chapter numbers or dates.

## Step 1: Find the Drive session folder

The folder structure is:
`Editing / EDITOR [Editor Name] / Editing - [Family Name] / Ch[x]&[y] [Interviewee First] - S.[n]`

Search Drive for a folder matching `Ch[x]&[y] * S.[n]` under the relevant
`Editing - [Family]` parent. If there's no existing folder for this chapter/session
combination, check whether an adjacent one exists (e.g. `Ch1&2 ... S.1`) and create
the new one as a sibling, matching the naming convention exactly. Neil sometimes
names a child session folder descriptively (e.g. "Ch1. Sam & Mum") rather than
with the strict `S.[n]` suffix — if an existing folder for this session already
exists under a name like that, use it as-is rather than creating a duplicate in
the stricter naming pattern.

## Step 2: Create the briefing doc

Find an existing "Editor Briefing" doc in the same client folder (or a template
folder if Neil has designated one) to copy the structure from — don't invent a new
layout. The doc title follows this pattern:

```
YYYYMMDD [Interviewee Full Name] S[n] | Ch[x] & [y] | Editor Briefing
```

Example: `20260803 Jim Kumar S1 | Ch3 & 4 | Editor Briefing`

The body structure (copy this shape, don't redesign it):

```
[Doc title as Title style]

Link to files in G Drive Folder - here (hyperlinked to the Step 1 folder)

Link to Recording - here (hyperlinked to the Riverside/Zoom link, see Step 3)

Transcript (Google Doc) - here / Transcript (.md) - here (hyperlinked to the
Step 3a reformatted transcript files)

Loom Briefing / Commentary [Heading 3]
xx

Voice note rule: if Neil gives a voice note (a Drive link or a file in the
session folder), link it in the Commentary with "please listen to it first".
Do not transcribe, summarise or paraphrase it into the doc, because he links it
so the editor hears it in his own voice. You may listen to it yourself to catch
anything that changes the email or the rest of the job, but none of its content
is written into the doc. Only commentary he types goes in as bullets.

Music [Heading 3]
Ch[x] - [track name, hyperlinked — see Step 3 for how to get the real URL]
Ch[y] - [track name, hyperlinked — see Step 3 for how to get the real URL]

Duration [Heading 3]
xx

COMMENTARY & STINGS FROM EDITOR [Heading 3]

Commentary [Heading 3]

Stings & Outro - Timestamps [Heading 3]
- Xx
- xx

Edits [Heading 3]
Please drop the G Drive link to your edits here (V1, V2, Final, etc.)

Titles (for Neil only) [Heading 3]
Ch[x] TBC
Ch[y] TBC
```

The Titles block always sits at the very bottom of the doc, below Edits, under
the heading "Titles (for Neil only)", for every briefing type (Child, Parent,
Wrap Up). The editor doesn't need it, Neil does, so it must not sit near the
top where the editor reads first.

The final "Edits" heading is where the assigned editor drops the G Drive link
to their delivered cuts as they come in — leave the line under it as a plain
instruction (not a placeholder link) since there's nothing to link yet when the
doc is first created; the editor fills this in themselves once they have
something to share.

Create this as a Google Doc directly in the session's Drive folder (or its parent
client folder, matching where the existing briefing docs live). Don't upload plain
text — plain text loses the Title/Heading 3 styling and produces dead-text links
instead of real hyperlinks. Instead, build the body as HTML (real `<h1>` for the
doc title, `<h3>` for each subtitle, `<a href="...">` for every link) and upload it
via the Drive file-creation tool with `contentMimeType: "text/html"` and
`mimeType: "application/vnd.google-apps.document"` — Drive converts this into a
native Google Doc with working Title/Heading 3 styles and live hyperlinks. Verify
after creating by reading the file back and checking for `# **title**`, `### **heading**`,
and `[text](url)` markdown in the result, which confirms the styles/links landed
correctly rather than as literal text.

## Step 3: Link the recording and download its transcript

**Before assuming any asset needs pulling from Zoom or Riverside, check the
session's Drive folder first.** Neil often uploads recordings, separate audio
tracks, or transcripts manually ahead of asking — don't flag Zoom login or
Riverside browser access as a blocker until you've confirmed the file isn't
already sitting in Drive. Note that Neil sometimes drops separate raw audio
tracks (e.g. `riverside_<name>_raw-audio_...wav`) into a generic Drive
"Downloads" folder rather than the session folder itself — check there too if
he mentions separate tracks being available, and link to them from wherever
they actually are rather than moving them.

**If Zoom:** use the Zoom connector directly — no browser needed. Use
`recordings_list` (or `search_meetings` / `ask` if you need to find the meeting
by name/date first) to find the session recording, then `get_meeting_assets` to
get the cloud recording's play URL. Match by date and interviewee name if there
are multiple candidates. Drop the play URL straight into the doc. Then pull the
transcript with `get_meeting_assets` / `get_recording_resource` (`types=transcript`).
Note: `get_meeting_assets` / `get_recording_resource` responses can be very large
(hundreds of KB) and may get saved to a local file rather than returned inline —
if so, use bash/jq to extract just the play_url and the transcript timeline array
rather than reading the whole payload into context.

**If Riverside:** the default is Chrome. Neil only has a trial of the Riverside
MCP (started mid Nov 2026, ending within days), so never depend on it. Use the
Claude in Chrome tools to open the project link Neil pasted, or navigate to
riverside.com and find the project (names follow the pattern `[First] [Last]
S.[n]`, e.g. "Vaughan Griffiths S.1") via the search box (Cmd/Ctrl+K), and copy
its project URL and duration. Riverside projects also have a "Transcript" export
on the project page if a transcript isn't already sitting in Drive. While the
MCP trial lasts, `platform_get_project` and `platform_get_transcript` are a
faster shortcut for the project, duration and transcript, but fall back to
Chrome the moment they are missing or fail. If Chrome tools aren't available
either, ask Neil to paste the Riverside project URL and transcript instead, or
leave the recording line as a placeholder (`Link to Recording - TBC`) and tell
him those are the things he needs to drop in himself. Don't guess a URL either
way.

**Download every separate speaker track, every time, always via Chrome, never left for Neil (Neil, 17 and 24 Nov 2026).** In Chrome: project page, Recordings tab, each speaker row, Download, Raw audio (not video, not compressed). Each WAV is about 340 MB an hour, so wait for the .crdownload files to clear in ~/Downloads, then move them into the Drive-mounted session folder (~/Library/CloudStorage/GoogleDrive-*/Shared drives/Editing/EDITOR [Editor]/Editing - [Family]/[session folder]/Raw Audio (Riverside)). Do not report the briefing finished until they have landed. The
project link is given so you can pull each speaker's separate raw audio (the
`riverside_<name>_raw-audio_...wav` files, one per speaker, plus extra tracks if
someone's connection dropped) from the project's download/recordings page in
Chrome. Save them in a sub-folder called `Raw Audio (Riverside)` inside the
session folder, create it if missing, and link it from the briefing doc's Drive
folder line, e.g. "(raw tracks are in Raw Audio (Riverside))". Do this before
Step 7 and say in Step 7 which tracks landed. If Chrome can't do the download,
say so plainly and tell Neil which tracks are still to be saved by hand. Check
the folder first: Neil sometimes saves them himself, in which case don't
duplicate. Name any track pair that shares one Riverside track in the commentary
so the editor knows. Never describe a recording as "clean" or glitch-free in the
briefing unless you have checked it, since you only see the transcript.

**Tidy old files in the session folder.** When a pre-seeded stub (for example
`Ch1. Henry & Mum | Editor Briefing` from new-client) is replaced by the real
dated briefing, retitle the stub `SUPERSEDED ...` straight away (fastest), or
move it to an `old` sub-folder. Don't leave two live-looking briefing docs.

You need this transcript regardless of whether Step 5 ends up applying — it
costs little to grab it now and saves a second trip back into Riverside/Zoom
later.

**Music track links — THIS IS A REQUIRED LOOKUP, NOT AN OPTIONAL NICE-TO-HAVE:**
Whenever Neil has named a track (by song name, or artist + song), the skill
must go and find its real hyperlink and put that hyperlink in the briefing
doc's Music section — do not write the track name as plain unlinked text, and
do not default to "link TBC" just because the lookup takes browser steps.
"TBC" is only acceptable when Chrome tooling is genuinely unavailable in this
session, or the track truly cannot be found in the sheet after a real search
— not as a shortcut to save time.

The sheet is **Music Library & Selections**:
https://docs.google.com/spreadsheets/d/1DtURDPqUp1rbz6lAGOY_WrCVeoo9l_JcXWJZOQ2fBTg/edit
It has a "Song (hyperlinked)" column where each track filename is a rich-text
hyperlink to the actual Drive (or YouTube) file — but that underlying URL does
NOT show up in any Drive-read export (plain text read, or `gviz`/CSV export all
strip cell-level hyperlinks and return just the filename). To get the real URL:

1. Open the sheet above in Claude in Chrome.
2. Navigate to (or confirm you're on) the "Music Library" tab.
3. Locate the track's row — the Name Box (e.g. typing `B84` and Enter) is much
   faster than scrolling or Ctrl+F. Ctrl+F does not open Sheets' native
   find-in-sheet from these tools, it types into whatever cell is currently
   selected, so avoid it; instead use the sheet's own on-screen filter/search
   UI or scroll/Name-Box navigation to locate the artist/song.
4. Click the cell in the "Song (hyperlinked)" column to pop up its link chip.
5. Use `find` (natural-language element search) on the page to pull the full
   un-truncated href out of the popup — don't rely on any truncated/visible
   text, the popup can clip long Drive URLs.
6. Copy that Drive/YouTube URL into the briefing doc's Music section as the
   hyperlink target for the track name (e.g. `Ch8 - <a href="...">Come
   Together - The Beatles</a>`).

Alternatively, Neil sometimes hands you a direct Drive link to the music file
itself (e.g. an mp3 he's already placed in Drive) — use that directly, no
sheet lookup needed in that case.

If Chrome tooling isn't available in this session AND no direct link was
given, that's the one legitimate reason to leave it as "TBC" — ask Neil to
paste the URL directly rather than guessing or linking to the sheet itself,
and say plainly in Step 7 that this is why the music link is still open.

**Logging selected tracks (Step 3c, MANDATORY, never skipped):** every time a
music track is chosen for a chapter (picked from the Music Library sheet, or
handed to you as a Drive/YouTube link), write it into tab 2, "Family - Selected
Tracks", of
https://docs.google.com/spreadsheets/d/1DtURDPqUp1rbz6lAGOY_WrCVeoo9l_JcXWJZOQ2fBTg/edit
Neil uses this tab to check he never repeats a track within one family's audio
documentary, so a missing row defeats its purpose. It was missed on Tillett
Ch2 (Tanya) for exactly that reason.

**Trigger: the moment Neil names or links a track** (Neil, 23 Nov 2026, Ann
Sturgess Ch2 & 3), do this step in that same turn, before building the doc or
the email, and say in Step 7 which rows are set. Don't wait to be reminded. If
the row already holds the same track, leave it and say it was already logged.

1. Read the tab with the Sheets connector (`get_values`, range
   `'Family - Selected Tracks'!A1:F400`). Columns: Last Name | First Name |
   Chapter | Track | Status.
2. Find the family's existing rows. new-client seeds one row per chapter with
   Track "tbc", so update the matching row's Track cell (`update_values`), do
   not append a duplicate. Only append a new row if none exists for that
   family and chapter.
3. Track text is the music file name, e.g. `Leo Delibes_The Flower Duet (From
   Lakmé).mp3`, taken from the Drive file title. Leave Status as it is.
4. Before settling on a track, check the family's other rows. If the same track
   is already used in this family's documentary, tell Neil before logging it.
5. Re-read the cells afterwards to confirm the write landed.
6. Log every chapter briefed in this run, including any earlier chapter in the
   same family that is still "tbc" when Neil hands you its track.
7. Say in Step 7 which rows you set.

Before typing into any cell in the Music Library sheet via browser automation,
verify the Name Box shows the intended cell and the formula bar shows the
expected pre-edit content — a misdirected click/type sequence can silently
overwrite the wrong cell. Re-read the cell after any edit to confirm it landed
correctly; don't assume an undo worked without checking.

## Step 3a: Reformat the transcript into a clean Google Doc and .md file

Raw transcripts (whether pulled from Zoom, Riverside, or a .txt file Neil has
already dropped in the session folder) come as a wall of `Speaker (mm:ss.mmm)`
headers followed by unbroken paragraph text. Always clean this up into two
files, saved in the session folder alongside the recording link:

1. **A `.md` file** named `[Interviewee] Ch[x] Transcript.md` — speaker names in
   markdown bold (`**Speaker**`) with the timestamp alongside, a blank line,
   then the turn's text as a paragraph. Add a one-line H1 title and a short
   context line (who's interviewing whom, platform, date, duration) at the top.
   Upload via the Drive file-creation tool with `contentMimeType: "text/markdown"`
   and `disableConversionToGoogleType: true` so it stays a real .md file rather
   than being converted.
2. **A native Google Doc** with the same content and title (no `.md` extension),
   built the same way as the briefing doc: upload markdown content via
   `contentMimeType: "text/markdown"` (conversion enabled, i.e. omit
   `disableConversionToGoogleType`) so Drive auto-converts it into a proper
   Google Doc with heading/bold formatting intact — this is far more reliable
   for a long transcript than hand-building HTML paragraph by paragraph.

When decoding transcript content pulled via a Drive read tool, check whether
the returned content is base64-encoded before treating it as plain text —
some large text-file reads come back base64-wrapped, and writing that
undecoded produces a garbled file.

Always paste the FULL transcript content into both files — never truncate,
summarize, or leave a placeholder note pointing at "the other file" partway
through. Verify each file after creating it by reading back its size/content
snippet; a suspiciously small result (a few dozen bytes on a file that should
be tens of thousands) means the upload didn't actually carry the content and
needs to be redone.

Link both files from the editor briefing doc's top section (see Step 2's body
structure) so the editor can open whichever format they prefer.

## Step 3b: Propose chapter titles

Every briefing carries a chapter title proposal in its Titles section — for a
Child Briefing or a Wrap Up session this is a fixed formula, for a Parent
Session it's a set of creative options pulled from the transcript for Neil to
choose between.

If Step 3 couldn't get a transcript (Riverside without Chrome access, and Neil
hasn't supplied one manually), skip this step for a Parent Session (leave the
Titles section in the doc as "TBC", flag it in Step 7) — but a Child Briefing or
Wrap Up title doesn't need the transcript at all, since it's a fixed formula;
fill those in regardless.

**Child Briefing** — apply this fixed formula directly, no creative proposals
needed:

```
Ch[x]. [Child First Name] & The Old Man
```

Use "& The Old Man" when the project is about Dad, "& Mum" when it's about Mum
(see Inputs needed — confirm which if it isn't already obvious). This single
line goes straight into the Titles section of the doc created in Step 2,
replacing "TBC" — it's
not a set of options, since there's only one child and one answer.

**Wrap Up session** — this is always the family's final chapter, closing out
after every child and the parent have been recorded. Apply this fixed formula,
no creative proposals needed:

```
Ch[x]. Wrap Up & Reflections
```

Neil has also used "Family Wrap Up & Reflections" for this same chapter in past
briefings — either wording is fine; default to the plainer "Wrap Up &
Reflections" unless Neil says otherwise for a given family. Like the Child
Briefing case, this is a single fixed line straight into the doc's Titles
section, not a set of options.

**Parent Session** — parent sessions run ~2hrs and the editor splits them into
2 chapters of roughly an hour each; the exact cut point isn't finalised until
they edit, so treat the transcript as one continuous conversation and propose
titles for a natural first-half / second-half split, using whichever two
chapter numbers apply to this session (e.g. "Ch3" and "Ch4"). For **each** of
the two chapters, propose **3-4 title options** in Neil's house style. Read
`references/chapter-title-style-examples.md` in full before generating — it
has the complete rule set and real worked examples from Neil's own
"Audiobook Chapter Title Creator" project; the summary below is not a
substitute:

- Format: a comma-separated string of short beats, ending "& [Last Beat]" —
  a short word/phrase + short word/phrase + ampersand rhythm on the final pair
- 10 words max per title
- Beats run in chronological order of when they came up in the transcript
- Cover the full chapter: aim for a beat from the beginning, middle, and end,
  but let the strongest story in the chapter decide the actual weighting —
  don't force even spacing across the three
- 1-2 alliterative pairs read well; don't force alliteration throughout
- Verbatim words/phrases from the transcript are great (they carry the
  interviewee's own voice) but use them sparingly: at most 1 verbatim phrase
  across the whole set of titles proposed in this briefing, never more than 2
  in any single title
- Favour the quirky, concrete moment over the bare noun. "Squirrels at Tea"
  beats "Squirrels", "Runaway Donkey" beats "Donkey". Write the beat the way
  the family would tell the story, with the small odd detail in it.
- Give a big theme the room it earned. If a large part of the session
  covered a value or belief (e.g. Zoroastrian values for Laila, which ran
  through the whole chapter), at least one option per chapter must carry it
  as a beat, don't drop it for a string of small anecdotes.
- Under each option, add a one-line reasoning note — succinctly, what story
  each beat refers to, so Neil can pick without re-reading the transcript

Take your time on this — read the full transcript before drafting, don't
skim for keywords.

Write the chosen titles (or the options, for a Parent Session) into the
"Titles (for Neil only)" section at the bottom of the briefing doc created in
Step 2, replacing the `Ch[x] TBC` placeholders.


## Step 4: Update the production record (Supabase)

Since 14 Nov 2026 the record is Supabase (project `qzyriepsoxfcnziydobk`),
table `edits`, reached with the Supabase connector's `execute_sql`. Airtable's
Editor Pipeline is a frozen backup until the 30 Nov 2026 cut-over: do not
write to it. The editor sees this row on their own login, so keep it right.

Find the row: `edits` joined to `projects` on `family_name`, matched on `who`
(the interviewee's first name, or "Family" for the Wrap Up) and `session_type`
("1hr Ch", "2hr Parent", "1hr Wrap Up") / `session_number` (parent sessions are 1, 2, 3, not chapter numbers, so Ch3&4
is `session_number` 1).

```sql
select e.id, e.who, e.session_type, e.session_number, e.status, e.session_at, ed.name editor
from edits e join projects p on p.id = e.project_id
left join editors ed on ed.id = e.editor_id
where p.family_name = 'Kumar' and e.who = 'Jim';
```

Update, using `update edits set ... where id = '...'`:
- `status` to `'to_edit'` (it reads "To edit" in the CRM dashboard's Editor
  pipeline section). Statuses are a list Neil edits on the dashboard
  (table `field_options`, `field = 'status'`), so check `select value, label
  from field_options where field = 'status'` if unsure. Seeded values: `tbc`,
  `to_schedule`, `to_record`, `to_brief`, `to_edit`, `to_feedback`,
  `complete`, `paid`. A value not in the list is rejected.
- `editor_id` to the assigned editor's `editors.id` if it is still null.
- `session_at` to the recording date if it is blank.
- `deadline_on` to the V1 deadline. This is always set, in the same update
  as status (Neil, 1 Dec 2026: "I shouldn't have to ask"). Source it as in
  Input 6, never block on Neil. The editor (or Neil) sets `v1_on` when V1
  arrives; if the editor's email carries the V1 link, set `v1_on` to its date.
- **Sweep the whole family, every briefing** (Neil, 1 Dec 2026, Sturgess and
  Hayward): read `deadline_on` and `v1_on` for every `edits` row of the
  family, and for any row with a briefing sent but no deadline, or whose
  deadline differs from the latest email or thread with the editor, fix it
  from the Gmail threads. Convert "end of next week", "Friday next week" and
  "end of this week" to the actual date from the email's send date. A deadline
  Neil later corrects by email ("Rowena's can be end of next week") replaces
  the earlier one. Say in Step 7 which rows you changed.
- Read the row back and confirm `status = 'to_edit'` and `deadline_on` match,
  so the Editor pipeline shows "To edit" with the V1 date. Quote both in Step 7.
- Put the briefing doc link in `notes` so the editor can find it from their
  own view, keeping anything already there.

A multi-child session about Dad (for example "Haywards on Dad", all the children together) needs its own Dad "Us" row, exactly as the Mum one has (Neil, 27 Nov 2026, Hayward). If only the Mum "Us" row exists, create the Dad one: same `project_id` and `editor_id`, `who` = 'Us', `session_type` = '1hr Ch', `status` = 'to_edit', `session_at`, `deadline_on` if given, and the briefing link in `notes`. This is the one case where you create a row without asking. Never reuse the Mum row for the Dad session.

For any other missing row, don't create one blind: tell Neil so he can
check the family and session naming. If the row's `session_at` is a different
day from the actual recording, update the row anyway and flag the mismatch in
Step 7. If the family has no `projects` row at all, tell Neil and point to the
new-client skill.

## Step 4b: Move this session's hours into the counted columns (Total Hours tracker)

**Automatic, every briefing (Neil, 27 Nov 2026).** Steps 3c, 4 and 4b are part of every session briefing. Never wait for Neil to ask for the production record, the hours tracker or business-stats, and say in Step 7 what each now reads (new tracker total, Supabase status).

New clients are logged with their planned hours parked in columns H to J of the
[Total Hours tracker](https://docs.google.com/spreadsheets/d/1njqBD96T5MLP4GGAK5_PTS-dAM6wX0peIF3AWOOhZA0/edit)
(tab "Total Hrs": H = Child, I = Parent, J = Wrap Up). Only columns C to E on the
same row (C = Child, D = Parent, E = Wrap Ups) feed the Sub-Total, Total and the
footer "Total Hours", so hours do not count until they are moved across. Hours
move one session at a time, when that session has actually been recorded and
briefed, never earlier and never the whole parked amount in one go (Neil, 26
Nov 2026: a first run moved Hayward's hours before any Hayward parent session
had been recorded, and had to be undone).

When you brief a session:
1. Work out the session's hours from its type: a Child session is 1hr, a Parent
   session is 2hr, a Wrap Up is the hours Neil gives (usually 1 to 1.5). Use the
   session's actual length if Neil states it.
2. Open the tracker and find the family's row (match the Family column in B).
3. Take exactly those hours out of the matching parked cell (Child H to C,
   Parent I to D, Wrap Up J to E) and add them to the counted cell. Example:
   Hayward, 2hr parent session: I 12 becomes 10, D blank becomes 2. Add to any
   hours already in C to E, and never overwrite a different figure without
   telling Neil.
4. When a parked cell reaches zero, replace it with "-", not a blank or 0.
5. Read back the Sub-Total and the footer "Total Hours" so you can quote the new
   total in Step 7.
6. Refresh `knowledge/offer/business-stats.md` from the tracker (families = rows
   with a family name, hours = footer Total Hours rounded to the nearest 10,
   countries = the Country # sub-total), and update its date line. Do this here
   even if another prompt normally does it, so the file never lags the tracker.
   If the figures already match, say "business-stats already current" in Step 7.
7. Commit the business-stats.md change (small, described commit; never push).

If the family has no row, or the matching parked cell has fewer hours than the
session, tell Neil rather than guessing.

## Step 5: Check for an interviewer briefing

This step only produces a document in two situations: the session you just
briefed was the **last child in the family** to be recorded, or it was **any
parent session that isn't their last** (S1, S2, S3, and so on — not just S1).
Work out which (if either) applies, then build the matching briefing
automatically — don't ask Neil first, just do it and tell him in Step 7. If
Neil tells you a separate Interview Briefing for this exact session was
already created independently (e.g. earlier the same day), skip this step —
don't duplicate it. If Neil explicitly says not to build it yet (e.g. because
another child hasn't been interviewed yet even though Supabase/Drive suggest
this is the last one), skip it and say so plainly in Step 7 — don't second-guess him.

### Case A: This was the last child session in the family

Check both places, since either alone can be stale:

- **Supabase**: pull every `edits` row for the family (`projects.family_name`). Look
  at the children (Parent/Child or Session Type will tell you who's a child vs
  a parent) and check whether all of them now have a session recorded/briefed
  (Status of `To Edit` or further along, not still `To Schedule`/`To Record`).
- **Drive**: check the `Editing - [Family]` folder for a session folder + editor
  briefing doc for each child. If a child has no folder yet, they haven't been
  recorded, so this isn't the last one.

Only proceed if both checks agree every child is done. If they disagree (e.g.
Supabase shows a child still `to_record` but there's a Drive folder for them, or
vice versa), don't guess — flag the mismatch to Neil in Step 6 instead of
building the briefing.

If this genuinely is the last child session:

1. Gather the transcripts for **every child's** session in this family (you
   should already have this one from Step 3; find the others in their
   respective session folders — download them the same way if they weren't
   already saved there).
2. Read through all of them and pull out, in chronological order of the
   **parent's life** (not the order kids mentioned things):
   - Key life stages the children shared stories or memories about
   - Things the children said they want to know about the parent's life —
     tag each bullet with which child said it, e.g. `(Priya)`
   - Verbatim questions the children asked or said they'd want asked — quote
     these directly, don't paraphrase, and tag with the child's name
3. Create a Google Doc titled `YYYYMMDD Interview Briefing [Parent Full Name]`
   (use today's date) and save it in the **parent's Session 1** Drive folder —
   create that folder now if it doesn't exist yet, following the same naming
   convention as the child folders.
4. Structure the doc with three sections matching the bullets above: "Key Life
   Stages", "Things The Kids Want To Know", "Questions From The Kids".

### Case B: This was any parent session (S1, S2, S3...) that isn't their last

This applies after every parent session except the final one in the family's
plan — not just S1→S2. Work out the next session number as this session's
number + 1.

1. Take this session's transcript from Step 3.
2. Write a follow-up briefing for the next session that builds on whatever
   Interview Briefing already exists for *this* session (read it first so
   you're not repeating ground already flagged — e.g. before writing the S3
   briefing, read the S2 briefing that was used going into this recording)
   covering, in this order (Neil, 29 Nov 2026, Rowena Hayward S1). The first
   three sit at the very top of the doc, as numbered sections, above the
   run-down of stories. This replaces the earlier 3 and 3:
   1. **Where we left off** / what was cut short by time, anything Neil
      parked or left with them, and any photos or items they promised to send.
      Name the year, their age and the key event they had just shared or were
      about to share, so the email in Step 5c can quote it.
   2. **10 "rewind" questions**: things to circle back to that deserve more
      depth, each grounded in a moment from the transcript (with timestamp).
   3. **10 thought-provoking questions**, written for this speaker from what
      they shared in the session just recorded (their own phrases, regrets,
      beliefs, the thing they said they had never reflected on). Work from
      two sources, read both every time: the Parent Reflection Guide
      (`skills/onboarding-complete/assets/guides/parent-guide.html`, especially
      stages 08 to 10: work and later life, who you are, the big themes) and
      the 107 Questions document (Drive file
      `1np5oBCvEOEIYZvy3w4hCmhP3znC1kOMb`, especially "Big Philosophies,
      Dreams & Regrets" and "Perspectives, Love & The Big Questions").
      Adapt, never copy a guide question cold: each must be tied to something
      this person said, and phrased as an invitation to tell a story, not a
      yes/no. Do not repeat the closing questions Step 5c adds before the final
      session (ingredients of a good life, what they have learnt for their
      kids and grandkids, dinner guests, billboard). One line on why each
      suits them.
   - Then the bullet run-down of **key stories the parent shared** in this
     session, with transcript timestamps
   - What the session answered (names, dates confirmed) and what is still open
   - Areas the children flagged interest in (from the original Case A
     briefing, if one exists) that still haven't been reached
3. Create a Google Doc titled `YYYYMMDD Interview Briefing [Parent Full Name]
   S[next]` and save it in the **parent's next-session** Drive folder — create
   that folder now if it doesn't exist yet, checking first whether it already
   exists under a name you haven't matched yet (e.g. `Ch7 & 8 [Name]` might
   already exist as the S3 folder even without an explicit "S.3" suffix) so
   you don't create a duplicate. If an earlier briefing for the same session
   already exists, build a "v2" and retitle the old one "SUPERSEDED by S3 v2: ..."
   rather than overwriting it.

**For the final session (S3 unless the plan says otherwise), add a first section
above "Where we left off": "Still to cover from children"** (Neil, 29 Nov 2026,
Peter Sturgess S3). Re-read this parent's S1 and S2 transcripts in full, then
every recorded child's transcript about this parent (the Dad or Mum sessions) and
their homework, and cross-reference them. List each child's wish or claim, tagged
with the child who said it and in their own words, under three headings: **Not
asked yet**, **Asked, still thin** (give the S1 or S2 timestamp where it was
asked and say what was missing) and **Covered, leave alone**. Say which children
have not been recorded, so Neil knows the list is partial. Never mark something
as covered without finding it in the transcript.

**Fit the questions to the speaker** (Neil, 29 Nov 2026). The aim is that the
child feels Neil has personalised the experience to their parent's needs and
capabilities. For a parent who answers in short concrete lines or whose memory is
patchy (Peter), rewind questions are single clear scenes taken from what he did
not answer in detail and what the child wanted to know, and the thought-provoking
set is replaced by 3 simple big themes (best decision and any regret, advice for
the grandchildren, faith or what matters). For a reflective parent (Ann), the
thought-provoking questions are more insightful and tied to her own phrases.
Neil states which fits each parent; if he has not, ask.

## Step 5b: Wrap Up session — scan for testimonials, then flag the referral page

If this briefing is for a **Wrap Up session**, it is the final chapter and the moment to gather testimonial material for the family's `/refer-[family]` page. Do the scan yourself, the same turn, once the briefing is done (Neil, 16 Nov 2026). Neil forgets it otherwise.

**Read these, and only these:**
1. Every child chapter: the child's answer to Neil's opening question or two (why they're doing it, first impressions). The first few minutes are enough.
2. The parent's Session 1: the first 10 minutes, around Neil's first two questions.
3. The Wrap Up: the whole session.

**Pull three kinds of candidate, each with speaker, chapter and timestamp:**
- **Audio clip:** a clean, continuous passage of 15 to 60 seconds, one voice, no cross-talk, that stands on its own.
- **Video clip:** the same, but only where the recording has usable video of that speaker.
- **Written pull quote:** one to three sentences, verbatim. Trim only with "..." and never reword a client's line.

Say plainly when nothing stands out as audio or video (the Tilletts had none) and give written lines instead. Flag any line on a shared Riverside track whose speaker is inferred, and any line that touches a passing, illness or money, for Neil to check.

**Where it goes:** a "Pull quotes" section in `scratch/refer-[family]-lovable-copy-deck.md` (create the deck from the latest family deck if none exists), with Neil's picks marked. Nothing goes on a live page until the family's consent is on the Consent & Referral Tracker.

Then flag the next step in your Step 7 report, e.g. "Pull quotes are in the refer-griffiths deck. Run client-handover next to build the /refer-griffiths page." Skip all of this for a Child Briefing or Parent Session.

## Step 5c: Draft the email to the parent (Case B only)

Runs whenever Step 5 Case B built a next-session briefing (Neil, 29 Nov 2026,
Rowena Hayward S1). It is a menu for Neil, not the final email: he reviews it in
Gmail and keeps only 2 to 3 questions before sending. No follow-up email is
needed, since this is a thank-you, not outreach.

Read `knowledge/voice/EMAIL_VOICE_Neil_Taylor.md` and
`knowledge/voice/VOICE_PROFILE_Neil_Taylor.md` first. Gmail draft only, never
sent, built as `htmlBody` (see Step 6 for the HTML rules). To: the parent's
address, found from the onboarding thread or past Gmail threads with them; if
you cannot find it, leave To blank and say so in Step 7. Never guess it.

The body, in this order:
1. A short, warm thank you for the session, with one concrete moment from it
   (a name, a story), not a generic line.
2. **Where we left off**: the year, their age and the key event that happened or
   the one they were about to share (taken from section 1 of the briefing).
3. One sentence saying the first question next time will be whether anything
   has come up for them since the last session.
4. **10 rewind questions** as an HTML `<ul>`, one question per `<li>`, so Neil
   can delete lines down to 2 or 3.
5. **10 thought-provoking questions**, same format.

**Weight the questions by the next session** (Neil, 29 Nov 2026, Rowena Hayward
S2). Neil kept 5 rewind and 5 to think about, not 2 to 3, so every line must be
sendable as written. For an **S2** email, both lists follow the timeline and the
gaps in the history: years, people, places and life stages not yet covered, drawn
from the stage questions in the 107 Questions and Parent Reflection Guide, with
at most a light touch of reflection. The deep, reflective questions belong to
**S3**, where Neil always runs a 30 minute reflection and stops moving forward on
the timeline to take stock. The same weighting applies to the thought-provoking
questions in the S2 Interview Briefing itself (Step 5 Case B).

**Before the final parent session**, add a third block after the lists, again one
question per `<li>`, using Neil's exact wording:
- What do you believe to be the ingredients to a good life?
- What have you learnt about life that you'd like your kids and grandkids to know?
- You're hosting a dinner, you need to invite 3 dinner guests from any moment in
  time, dead or alive, preferably not family or friends, who would you like to
  invite?
- If the billboard in Piccadilly Circus was yours for the day, what message would
  you write for the world to see?

The final parent session is S3 unless the family's plan says otherwise: Neil
sets a different number at the start of the project in `new-client`, so check
the family's `2hr Parent` rows in Supabase for how many parent sessions that
person has, and treat the last one as final. After a parent S1, the email is for
S2 and carries no closing questions. After the second-to-last session, the
email carries them.

**Counts (Neil, 29 Nov 2026):** 10 rewind and 10 thought-provoking, as written
above. Neil trims in Gmail, so every line must be sendable as written. For a
parent on the simple fit (see Step 5 Case B), 10 rewind and 3 big themes.

**Tone of the email, taken from Neil's sent Rowena S1 email (29 Nov 2026).**
Check every draft against these:
- Open with thanks and one concrete moment ("it was really lovely to hold the
  space for you"), then straight into where we left off.
- Where we left off is a scene, not a summary: the year, their age, a vivid small
  detail ("Dan was a baby holding his breath the morning Richard went back to
  work, and your mum said she'd be over in half an hour"), then where the story
  sits in order.
- The "first thing I'll ask" line names the kind of thing that might have come
  up: "A name, a smell, something that popped into your head over the weekend."
- Plain italic headings ("Circling back to last time", "Ones to think about"),
  numbered lists, and "Here are the questions I might ask, so you can mull them
  over."
- Rewind questions quote their own words back and name a moment ("You told me
  you were an awful girl because you didn't want to share her. What did awful
  look like?"). Ask who, where, what was said, what it felt like. Chase anything
  Neil left with them last time ("Last time I left a question with you...").
- Reflective questions use the guide's or 107 Questions' words where they fit
  ("Can you think of a moment when your childhood finished?") and are otherwise
  tailored with a concrete scene ("If she walked into your kitchen today, what
  would you tell her, and what would you ask her?").
- Short sign-off ("See you tomorrow, Neil"), no recap, no em dashes.
These were read from the sent email only, not compared against the draft, so
refine them when Neil next changes a draft.

**Two-pagers keep the email short** (Neil, 29 Nov 2026, Ann and Peter Sturgess
S3). For a final-session email, build one two-page PDF per parent (page 1 their
own questions, page 2 the quickfire), attach both to the Gmail draft, and
keep the email body to the opening, a line saying the pages are attached and the
sign-off. Rules:
- The Interview Briefing keeps the full 10 and 10 (or 10 and 3). The one-pagers
  carry the set Neil has chosen, which is usually shorter (Peter ended on 4 rewind
  and 3 themes, Ann on 7 and 3). If he has not chosen, ask.
- Read the live Gmail draft before building anything: Neil edits it (he changed
  names to "Dad/Peter", trimmed lists, dropped Top Trumps and the parents
  question from the quickfire). Use his wording. Never overwrite his draft; create
  a new draft and say which one is old.
- Build as HTML with the MMOM look (Lora headings, DM Sans body, terracotta
  accents, white background so it prints), A4, 12pt for the parent pages so an
  older reader can print it easily, render with headless Chrome
  (`--headless=new --no-pdf-header-footer --print-to-pdf`), confirm each is exactly
  two pages and look at them, then attach with the file reference (sha256 and path). Keep the house-on-fire question in the quickfire (Neil, 29 Nov 2026).
  Source files live in `scratch/[family]-s3-one-pagers/`.
- For the parent's own S3 briefing, re-read that parent's S1 and S2 transcripts
  and the child's session about them (for Ann, Henry's Mum session), and check
  every detail you quote back to them (a place, a date, a phrase) against the
  transcript before it goes on a page they will read.

**Final-session exception: share the full quickfire** (Neil, 29 Nov 2026, Peter
and Ann Sturgess). When Neil asks, put the whole quickfire round the child did into
the email, so the parents can ponder it first. Take it from the child's
transcript, never from memory, and check every question against it: food and
drink, sports and entertainment, happy place, house on fire, Top Trumps, the
family round (the core family members: driving rank, most likely to get lost,
break something, fall asleep in a film, cheat at a board game, band name and
instruments) only if that child session had one, dinner guests ("dead or alive",
Neil's own wording), what they learned from their parent, and the billboard. Turn
"your dad" into "you". Note in the doc any question whose answer is missing from
the transcript. Address the email to whoever Neil names (here Ann and Henry, not
Peter), and use his dictated opening where he gives one.

## Step 6: Draft the Gmail handoff to the assigned editor

This step always runs — don't ask Neil first, just draft it and mention it in
Step 7. Read `references/editor-contacts.md` for the recipient address and
email style rules, matched against the editor on the Supabase row you
updated in Step 4.

1. Resolve the editor's real email address from `editor-contacts.md`. If the
   name isn't listed there, search recent Gmail thread history for that
   editor's name in past briefing-handoff subject lines to find their address
   — don't guess an address from a name pattern. Watch for name collisions:
   Neil has both editors and unrelated clients/interviewees who can share a
   first name (e.g. the editor Jodie vs. the interviewee Jodie Taylor), confirm
   the address by checking it against actual past briefing threads to that
   exact address before using it.
2. Follow that editor's saved style exactly, including whether a rate and/or
   deadline should be quoted. The V1 deadline from Step 4 always goes in as
   "V1 Deadline [day] [date]". Link the Step 2 briefing doc using "here" or
   "is here" as the link text, matching Neil's established pattern — don't
   restate the full briefing content in the email body.
3. **All editor rates are always quoted in GBP (£) — never USD, and never any
   other currency, regardless of how the editor's own rate card is
   denominated.** Some rate cards (e.g. Abhi's) are written primarily in USD
   with a GBP equivalent alongside — always use the GBP figure from those
   cards, never the USD one. If a rate card only lists USD with no GBP
   equivalent given, don't guess a conversion — flag this to Neil in Step 7
   and ask him to confirm the GBP figure before it's used again.
4. **Build the email as real HTML with a genuine hyperlink — never plain
   text with a raw URL pasted in.** Call `create_draft` (and `update_draft`
   if revising) with the `htmlBody` field, and put the doc link on an actual
   `<a href="...">here</a>` tag around the word "here"/"is here" — e.g.
   `<p>Colin Best S1 - Ch3 &amp; 4 briefing is <a href="https://docs.google.com/document/d/...">here</a>.</p>`.
   Do **not** use the plain-text `body` field for the message content: Gmail's
   compose UI will auto-linkify a bare URL dropped in plain text into a long
   wrapped `https://www.google.com/url?q=...` redirect link, which is exactly
   the broken look Neil doesn't want. If a tool only accepts a single `body`
   field, write real `<a href="...">text</a>` markup into it rather than a
   plain-text link. Never paste a raw or wrapped URL into the visible email
   text — the URL only ever belongs inside an `href`.
5. Create the email as a **Gmail draft only** — never send it. Neil reviews
   and sends himself.
6. If the assigned editor has no saved style in `editor-contacts.md` and no
   usable history in Gmail, draft a minimal version (greeting, doc link,
   "Please confirm receipt.", sign-off) and flag in Step 7 that this editor
   has no saved style yet, so Neil can confirm and it can be added.

## Step 7: Confirm with Neil

Summarize what was created/updated: the doc link, the Drive folder link, the
transcript Google Doc + .md links, whether the recording link needs to be
added by hand (Riverside without Chrome access), the music tracks used (or
left TBC), the status change in Supabase ("To edit" plus the V1 deadline date,
and any date/naming mismatch flagged), the Gmail draft created for the editor
(recipient + subject), the Gmail draft to the parent from Step 5c if one was
built (recipient, and whether it carries the closing questions), and — if applicable — the
interviewer briefing you built (or the mismatch you flagged, or that Neil
asked to hold it back), and — if this was a Wrap Up session — the referral-landing-page
flag from Step 5b. Keep this short — a few lines, not a report.

## Track-record numbers

Families, hours and countries come from the [Total Hours, Families & Countries tracker](https://docs.google.com/spreadsheets/d/1njqBD96T5MLP4GGAK5_PTS-dAM6wX0peIF3AWOOhZA0/edit), copied into `knowledge/offer/business-stats.md`. Never quote them from memory, from an old draft or from a figure written in this file. Open the tracker, compare it with business-stats.md, and if they differ tell Neil before using either.

## Word choices (Neil, 2 Nov 2026)

In anything written as Neil, say "passed" or "passed away", never "died" or "dead": "died" is too confronting. Say "craft", never "cut", for what he does to a recording: the work is craft, art and connection, and "cut" sounds forensic and clinical. This is Neil's own wording only. Never alter a client's or prospect's verbatim quote, and an editor brief may still say "cut" for a literal edit.
