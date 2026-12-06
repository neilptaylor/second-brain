---
name: "onboarding-complete"
description: "Runs the wrap-up after a family's 1hr Family Onboarding Call at Me & My Old Man. Drafts the \"everything you need to know\" welcome email (Gmail draft, never sent), builds the family's Google Drive folder structure, and updates the Production Tracker (ticks Onboarding complete on the family bar, puts real dates and times on every session). Trigger when Neil says \"onboarding complete for [family]\", \"send the everything you need to know email for [family]\", \"wrap up onboarding for [family]\", or names a family that just had their onboarding call and wants the welcome email/folder/pipeline set up. Distinct from the `new-client` skill, which builds the *editor* folder tree before a client has even booked — this skill runs after the client-facing onboarding call, builds the *family's own* Drive folder (trees/guides/photos/stories/mementos), and produces the welcome email, not an editor briefing."
---

<![CDATA[<!-- v2.2 (2026-11-25): Step 4 sets sharing itself with share_file: family folder Anyone with the link Viewer, 01 Trees and 03 Photos Anyone with the link Contributor. Replaces the old "flag Content Manager for Neil" rule.
     v2.1 (2026-11-20): Step 3 draft is built as HTML: hyperlinked anchor text with clean URLs (never bare links), bold numbered headings and lead-in names, no duplicate Thanks/Neil above the signature.
     v2.1 (2026-12-06): Getting Ready guide is now 7 pages. New page 3 "Have a go first" carries the Riverside test link (riverside.com/studio/podcast-ZtSak/bmtj-zwlr), explains they stop at "Waiting for host" because Neil is not there, and says the real link is in the original invite plus the automatic email "Link for our call in 1hr" an hour before each session. Replaced in place (Drive Manage versions) in Master, Ritchie, Hayward, Gomes and Kumar.
     v2.0 (2026-11-16): Step 5 now updates the Production Tracker (Supabase projects.onboarding_complete and onboarding_call_at, edits.session_at in UK time) instead of Airtable, and asks Neil for any missing component before writing.
     v1.9 (2026-10-16): link format rule added to Step 3 style rules (direct drive.google.com/file/d/ID/view links, no usp tail, no google.com/url wrapper in the href); Mum & Dad rule restated there.
     v1.8 (2026-10-16): edits Neil made to the sent Sturgess email: photos ask is 10 per parent and "saves us time" (was 30 per parent, "saves us hours"); tree line reads "your parents and grandparents"; when writing to the child, parents are "Mum & Dad"; Gmail signature included; standard homework form as full docs.google.com URL. Sessions line also carried the Brazil-time change for Henry.
     v1.7 (2026-10-16): Airtable base is now apprk3RUXdvZNJ8TF (was app077Z4RXX1PShzN). For a client abroad, show their first sessions in their own timezone and say so in the Sessions line. Step 1 still names a Full CRM table and Won - Recent view, confirm they exist in the new base before relying on them.
     v1.6.1 (2026-10-16): merged back the v1.5 family tree and photos detail (30 per parent, daylight, number in order; tree voice-note option dropped at Neil's request) alongside the artwork and file-naming line.
     v1.6 (2026-10-16): Step 3 email replaced with the template Neil approved (no timing lines, Getting Ready section, family-folder link table, photos explained as chapter artwork with names and year in the file name). This supersedes the v1.5 section 3 wording below.
     v1.5 (2026-10-16): email section 3 now calls out the family tree and photos as things Neil needs uploaded, wording taken from the Marsh and Pinkham kick-off emails (photos count per parent, snap in daylight, number and title, tree can be a voice note). Step 4 reuses the folder new-client builds.
     v1.4 (2026-10-16): guides rebuilt as A4 portrait PDFs from assets/guides, plus a new Getting Ready guide and two reassurance clips. See "The guides" section.
     v1.3 — 2026-08-13: fixed family folder location — must go directly in the Shared Drive root (0ALiqx6MMMJj3Uk9PVA), not a My Drive "Families" folder; added mandatory Content Manager / sharing-permissions flag to Step 6 since the Drive tool can't set permissions itself -->

---
name: "onboarding-complete"
---

# Onboarding Complete — Welcome Email, Family Folder & Pipeline Log

After Neil runs a family's 1hr Family Onboarding Call (booked via Calendly),
three things need to happen: the family gets a personal "everything you need
to know" email with their session times and homework links, they get a
shared Drive folder to hold their family tree/photos/stories, and their
confirmed sessions get their real dates and times in the Production Tracker,
with Onboarding complete ticked on the family bar. This skill does all three from one trigger.

## Inputs needed

Before starting, confirm you have:

1. **Family surname** (e.g. "Griffiths", "Best")
2. Optionally the parent's/interviewee's first name if Neil gives it, to
   disambiguate if there are two families with the same surname

If the surname is ambiguous or not given, ask — don't guess which family
just onboarded.

## Step 1: Identify the family and their emails (Airtable is canonical)

Search the Airtable base **M&MOM Database** (`apprk3RUXdvZNJ8TF`), table
**Full CRM**, view **Won - Recent**, for rows matching the family surname.
This is the fastest and most reliable source for names and emails — trust it
over Calendly invitee names, which can be stale (e.g. a daughter's maiden
name vs. married name).

Collect for every family member found:
- First name, last name (as recorded in Airtable — this is the name to use
  in the email and folder, not whatever name appears on the Calendly invite)
- Email address

If the family isn't in Airtable yet, or a member is clearly missing (e.g.
the onboarding call had 3 attendees but only 2 rows exist), fall back to
searching Gmail for the "1hr Family Onboarding Call" Calendly confirmation
thread for that surname to fill the gap — then flag to Neil that Airtable is
missing that person so he can add them.

Use whatever short first name/nickname Neil or the family actually use in
correspondence (e.g. "Liz" not "Elisabeth" if that's how she signs emails or
appears in Calendly) for the email greeting and body — Airtable is canonical
for matching the *record*, but the email should read the way Neil actually
talks to them. If unsure which form to use, default to the Calendly invitee
name since that's what the family sees on their own bookings.

## Step 2: Find all their sessions (Calendly)

Search Calendly (`meetings-list_events` / `list_calendly_skills` tools, or
the connector search) for every booking involving these family members —
match by attendee email from Step 1, not just name, since Calendly session
titles are generic ("1hr Family Onboarding Call", "2hr Parent Life Story
Recording", "1hr Family Wrap Up & Reflections", "The Handover"). Look across
the full booking history, not just upcoming — the sequence typically runs:

- Child Briefing(s) — one per child
- Parent Life Story Recording(s) — 2hr each, one per planned session (S1,
  S2, S3...)
- Family Wrap Up & Reflections
- The Handover

For each session found, get the date/time **converted into that attendee's
own local timezone** (Calendly's invitee details show each invitee's
timezone — use it; don't assume everyone is on Neil's UK time). If a session
isn't booked yet, list it as TBC rather than omitting it.

## Step 3: Draft the welcome email (Gmail draft only — never send)

Create a **Gmail draft, addressed to all family members**, using this
template (v1.8, taken from the Sturgess email Neil sent on 16 Oct 2026, his reference version). Use it verbatim, adapting only
the bracketed placeholders. Don't paraphrase it and don't redesign the layout.

**Links.** Every link goes to this family's own folder at the Shared Drive
root (`[Surname]/...`), never to the Master folder. The guides are copied in
from Master when the folder is built (Step 4), so build the folder first and
take each link from the family's copy.

| Placeholder | Points to |
|---|---|
| FOLDER_LINK | `[Surname]` |
| CHILD_GUIDE_LINK | `[Surname]/02 Guides/01 Children/Child Reflection Guide.pdf` |
| FORM_LINK | This family's own homework form if there is one. Otherwise the standard Child Briefing form, `https://docs.google.com/forms/d/e/1FAIpQLScA1-NqgkfDiot8OHeX5pdQcMm_OEXPqNGtF0kWNodBnzC1iA/viewform` (full URL, not forms.gle). Never reuse another family's own form |
| PARENT_FOLDER_LINK | `[Surname]/02 Guides/02 Parents` |
| GETTING_READY_LINK | `[Surname]/02 Guides/Getting Ready for Your Sessions.pdf` |
| TREES_LINK | `[Surname]/01 Trees` |
| PHOTOS_LINK | `[Surname]/03 Photos` |

```
Subject: The "everything you need to know" email

Hi [first names, e.g. Henry, Ann & Peter],

I'm so excited to be making this happen!

Everything you need is in your [Family Project Folder](FOLDER_LINK).

**1. Sessions.** UK times[, except [Name]'s first two, which are [Brazil] times]
- [Day DD Mon], [HH:MM-HH:MM] [UK] | [Child Briefing / Parent Life Story Recording / Family Wrap Up & Reflections / The Handover] | [Name]
  (one line per session from Step 2, in date order)

**2. Reflection Guides**
- **[Children's names]**, your guide is [here](CHILD_GUIDE_LINK). As you look through it you'll see a link to your homework. I'm popping it [here](FORM_LINK) too for easy access. I need this 24hrs before we talk. You'll see reminders.
- **[Parent names]**, your folder is [here](PARENT_FOLDER_LINK). Print off your Guide, grab a pen, and take your time. Some people write pages. Some make a few scribbles. Some keep it all in their head. Whatever works. There's also a life chart and an audio version of the prompts. Dig out the old photo albums, and ring round brothers, sisters and old friends to piece the stories together. That's all part of the experience!

**3. Getting ready.** The practical bits are all in [this short guide](GETTING_READY_LINK): joining Riverside step by step, headphones and microphones, and six things for a good session. **[Children's names]**, if technology isn't [Mum & Dad / Mum / Dad]'s favourite thing, please check they have Google Chrome, try a test run the day before, and have someone on hand (you, a grandchild, a neighbour) for the first ten minutes of the first session.

**4. Simple family tree.** This helps me understand relationships and ask better questions in the sessions. Nothing fancy: [Parent names], your parents and grandparents (names, even just first names if that's all you know), and anyone who shaped their story. Jot it in an email, or sketch it and send a photo. Whatever's easiest. Drop it [here](TREES_LINK) before [Parent names]'s first session[s].

**5. Photos.** I'll need around 10 per parent. I use them for the artwork on each chapter of the audio documentary. Old printed photos? Snap them with your phone, in natural daylight by a window. Digital ones? Send them as they are. Please number them roughly in order, childhood to today, and name each file with who's in it, and the year if you know it. "Dad and Uncle John, Cornwall 1965"… "Mum, first car, 1970ish". That saves us time. [Upload them here](PHOTOS_LINK).

Other than that, come as you are. Share what matters. That's it.

I'm your single point of contact for everything. For questions, excitement, or random memories that pop up at 11pm, my inbox is always open.

Can't wait to get started!

Thanks,
Neil
```

**Rules for this email:**

- **Nothing tied to timing.** No "great to meet you the other day", no "as
  mentioned", no "I hope your holiday...". The email has to read right
  whenever it goes out.
- **No "sit with them".** It's on the banned list. The line is "Print off
  your Guide, grab a pen, and take your time."
- **No em dashes.** Full stops and commas.
- **Bold** each numbered section header, and each family member's name where
  they're addressed directly.
- **Every link sits on a short word or phrase** ("here", "upload it here",
  "this short guide"). Never a bare URL, and never Gmail's
  `google.com/url?q=` wrapper as the visible text (lessons.md, 13 Aug 2026).
- **Links are the short direct ones.** A guide or PDF links to the file itself,
  `https://drive.google.com/file/d/FILE_ID/view`, so the family lands on the
  document, not a Drive holding page. No `?usp=drive_link` tail, and never the
  long `google.com/url?q=...` wrapper in the href either (Gmail adds it when a
  link is pasted from a rendered page; type or paste the plain URL). Folders
  use `https://drive.google.com/drive/folders/FOLDER_ID`.
- **Mum & Dad.** Speaking to the child, the parents are "Mum & Dad" (never
  their first names). Speaking to the parents, "your parents".
- **Mic and headphone advice lives in the Getting Ready guide**, not in the
  email. Don't add a separate Tech section.
- **Grandchildren voice notes** only if agreed on the call. Add them as a
  section after Getting ready: "Kids and grandkids, please send voice notes
  before [Parent]'s first session on [date]. One voice note per question
  works best. Send them to me on WhatsApp: +34 628 02 21 26." Renumber the
  rest.
- **Sessions in another timezone** are listed in that person's local time,
  and the header says so, e.g. "UK times, except Henry's first two, which
  are Brazil times".
- **Create the draft with `includeSignature: true`** so Neil's Gmail signature (Founder & CEO, Website | Instagram | LinkedIn) sits under "Thanks, Neil".
- **Sign-off is "Thanks, Neil".** Never the "Tayls / Neil / Teil / Nails"
  variant unless Neil asks for it.
- **Session times** come from each invitee's own timezone in Calendly. Check
  every line against the invite before drafting. The Tilletts email went out
  with the wrong times and needed a correction.
- Drop any placeholder that doesn't apply (one child means no plural
  "children"). Never leave a link pointing at nothing.

**Always save as a Gmail draft. Never send it yourself.** Neil reviews,
checks names and times, and sends it himself. Proofread for small grammar
gaps before handing it back: missing articles ("a link"), missing objects
("popping it here"), missing conjunctions ("grab a pen, and take your
time"), and verb slips ("You'll see reminders").

## Step 4: Build the family's Drive folder

**First check whether `new-client` (v1.6 onward) already built it.** Search
`parentId = '0ALiqx6MMMJj3Uk9PVA' and title contains '[Surname]'`. If the folder
exists with the five numbered folders, the guides copied into `02 Guides`, and
link sharing set, reuse it and just take its link. Only build from scratch
below if it doesn't exist. Never create a second `[Surname]` folder. The
email must not go out until `00 Clips`, `01 Children` and `02 Parents` hold
the Master's files. Upload access: `01 Trees` and `03 Photos` are set
to Anyone with the link, Contributor (everything else Viewer), as `new-client`
does it. If they aren't, set them in the browser (select the row, Share icon,
role dropdown > Contributor). The email should say to open the folder while
signed in to Google. Confirm both settings in Step 6.

**Location: directly at the root of the Shared Drive with ID
`0ALiqx6MMMJj3Uk9PVA`.** This Shared Drive holds every family folder flat at
its top level — e.g. Griffiths, Blakes, Cheyneys, Taylors, McMullans,
Salvesens, Normans all sit directly there, no intermediate "Families"
subfolder. **Do NOT create or use a "Families" folder** — a folder with that
name exists in Neil's My Drive (`0AFnWiLtGFlyNUk9PVA`) but it is the WRONG
location; using it was a logged mistake (2026-08-13, Best family). Before
creating a new family folder, list the existing siblings at
`0ALiqx6MMMJj3Uk9PVA` first (search `parentId = '0ALiqx6MMMJj3Uk9PVA'`) to
confirm you're building in the same place as every other family, named
**[Surname]** (e.g. `Griffiths`, `Bests`).

Inside it, create exactly these five subfolders:

- `01 Trees` — empty
- `02 Guides` — copied from the Master folder (`Master I Family Project
  Folder/02 Guides`, see "The guides" below), never from an older family:
  - `Getting Ready for Your Sessions.pdf` at the top of `02 Guides`
  - `01 Children` — **one single shared "Child Reflection Guide.pdf", used
    by ALL children in the family.** Never a copy per child, never a name
    prefix.
  - `02 Parents` — `01 Parent Reflection Guide.pdf`,
    `02 Parent Reflection Guide_Audio.mp3`, `03 Parent Life Chart.pdf`
  Don't copy `00 Clips` or `99 Archive`. The clips are linked from the
  guides straight to Master.
- `03 Photos` — empty
- `04 Stories` — empty
- `05 Mementos` — empty

If Neil gives you a specific master folder to copy wholesale (e.g. pastes a
Drive link and says "copy this over and call it [Surname]"), note that the
Drive connector's `copy_file` tool only duplicates single files, not folder
trees — it will error on a folder ID. Build the structure manually instead:
create the top-level folder (at the Shared Drive root per above), the five
subfolders, and copy each file individually into the right destination,
matching the master's layout exactly.

**Set sharing yourself, every run, the moment the folder is built** (Neil,
25 Nov 2026, Kumar). The Drive connector's `share_file` does it:

- Top-level `[Surname]` folder: `share_file(fileId, permissionId: "anyoneWithLink", role: "reader")`. Anyone with the link can view, always.
- `01 Trees` and `03 Photos`: `share_file(fileId, permissionId: "anyoneWithLink", role: "writer")`. Anyone with the link is a Contributor, so the family can upload.

Never leave sharing for Neil to do, and never share to named emails instead.
Confirm both in Step 6.

Copy the shareable link to the top-level folder — this is what goes in the
email's "Family Project Folder" hyperlink (Step 3).

## The guides (approved 16 Oct 2026)

The Master folder (`Shared drives/Families/Master I Family Project Folder/02 Guides`, Drive `1wemJRa-lLAb-C2CsynYOgCtVpkVPK86O`) holds the approved set. Copy guides from there, not from an older family's folder. The pre-October versions are in `02 Guides/99 Archive (pre Oct 2026)` and must not be sent.

The guides are built as HTML in `assets/guides/` and rendered to A4 portrait PDFs with `assets/guides/render-all.sh <out_dir>`. The look matches the That's A Wrap ebook (Lora, DM Sans, terracotta), on white pages because parents print them.

| File in Master `02 Guides` | Source | Who it's for |
|---|---|---|
| `Getting Ready for Your Sessions.pdf` | `getting-ready.html` | Everyone. Test-room link (page 3), Riverside step by step, headphones and mic, six things for a good session |
| `01 Children/Child Reflection Guide.pdf` | `child-guide.html` | The children. Includes the set-up job: Chrome, a test run the day before, someone on hand |
| `02 Parents/01 Parent Reflection Guide.pdf` | `parent-guide.html` | The parent. Print-first, 13pt body, private and "I'll always have a prompt" on page 3 |
| `02 Parents/03 Parent Life Chart.pdf` | `life-chart.html` | The parent. A4 landscape, five years per page, one row per year |
| `00 Clips/` | Richard Beard (prompts) and Jane Frith (reassuring) | Linked from both reflection guides |

Rules:
- The Child Guide's form link is the master form. If a family has its own form, swap the link in `child-guide.html`, render, and put that PDF in the family's folder.
- Parent Guide (added 20 Nov 2026): a dashed "Photos homework" box on page 5 (about ten photos per life stage, not the big themes) and a "Family tree homework" box on the Next steps page. Keep both when editing.
- Parent Guide: one page per life stage with three note lines, questions drawn from Neil's "107 Questions to Ask Your Parents" doc (Drive `1n43KnTuq4MNEpehtj4O4Rn1jwUs6VPhps9TEC1kZ8F0`). No negative prompts ("what did your parents argue about" was cut). Links to the life chart.
- Child Guide: more questions per stage, no note lines, a siblings benefit (Axel Dumont quote), and a "make it a family project" page (talk to siblings, albums out on the next visit, a project WhatsApp group, Neil's Michael Bolton story).
- No QR codes. Parents of 70 won't scan them. Clips are clickable thumbnails in the Child Guide, and the Parent Guide prints the words of the quote and says their children can play the clip.
- The Riverside screens in Getting Ready are drawings based on Riverside's own help article, not screenshots. If Riverside changes its join screen, update the drawing.
- `02 Parent Reflection Guide_Audio.mp3` was recorded against the old wording. Same questions, lighter edits. Re-record if Neil wants it word for word.

## Step 5: Update the Production Tracker (Supabase, the record)

The tracker is https://mmom-crm.meandmyoldman.workers.dev/ (Production board, grouped by family). It reads Supabase project `qzyriepsoxfcnziydobk`, tables `projects` and `edits`, reached with the Supabase connector's `execute_sql`. Airtable's Editor Pipeline is a frozen backup: do not write to it.

Find the family: `select id, onboarding_call_at, onboarding_complete from projects where family_name = '[Surname]'`. If there is no row, `new-client` hasn't been run: tell Neil, don't create one here.

Do all three, same turn:

1. **Tick "Onboarding complete" on the family bar.** `update projects set onboarding_complete = true where id = ...`. If `onboarding_call_at` is empty, set it too (see times below).
2. **Put every confirmed session's date and time on its row.** From Step 2, match each Calendly booking to its `edits` row on `who` and `session_type` (parent sessions by order, S1 then S2 then S3) and set `session_at`. Move rows that now have a date from `tbc` or `to_schedule` to `to_record`. If a booked session has no row yet (a Wrap Up added later, an extra parent session), insert one with the same columns `new-client` uses. The Handover gets no row.
3. **Ask Neil for anything missing, in one short message, before writing.** Ask for: the onboarding call date and time if Calendly doesn't show it; any session that isn't booked yet (leave `session_at` blank and list it, never guess); the editor for any row where `editor_id` is null; and whether a Wrap Up is 1hr or 1.5hr (`session_type` is "1hr Wrap Up" or "1.5hr Wrap Up"). Don't ask for what Calendly or the rows already answer.

**Times.** `session_at` and `onboarding_call_at` are `timestamptz`, and the board shows them in UK time (e.g. "Tue 17/11 3pm"). Always write the UK clock time: `'2026-11-17 15:00' at time zone 'Europe/London'`. A family abroad has their local time in the email (Step 3), but the tracker gets the UK time so editors see the same thing. Midnight is read as "no time set", so never store a bare date as 00:00 when the time is known.

```sql
update projects set onboarding_complete = true,
  onboarding_call_at = coalesce(onboarding_call_at, '2026-11-12 16:00'::timestamp at time zone 'Europe/London')
where family_name = 'Surname';

update edits set session_at = '2026-11-17 15:00'::timestamp at time zone 'Europe/London', status = 'to_record'
where project_id = (select id from projects where family_name = 'Surname')
  and who = 'Rafael' and session_type = '1hr Ch';
```

Read the rows back (`select who, session_type, session_number, session_at, status from edits where project_id = ...`) and check each against Calendly.

If you can't confidently match a Calendly session to a row, don't guess or overwrite: flag it to Neil in Step 6.

## Step 6: Confirm with Neil

Summarize in a few short lines: the Gmail draft created (recipients,
subject — note it's a draft, not sent), the Drive folder link (confirm it's
at the Shared Drive root, not a "Families" subfolder), what's in `02
Guides` (or what's missing/TBC), and whether Onboarding complete is ticked on the tracker, which session rows got real dates and times vs.
any sessions you couldn't confidently match or that still need a date from Neil.

**Always confirm, every run:** the folder is Anyone with the link, Viewer, and
`01 Trees` and `03 Photos` are Anyone with the link, Contributor. Also flag anything else
that needed guessing (missing Airtable row, ambiguous guide template,
timezone uncertainty) so Neil can spot-check before the email goes out.
]]>

## Track-record numbers

Families, hours and countries come from the [Total Hours, Families & Countries tracker](https://docs.google.com/spreadsheets/d/1njqBD96T5MLP4GGAK5_PTS-dAM6wX0peIF3AWOOhZA0/edit), copied into `knowledge/offer/business-stats.md`. Never quote them from memory, from an old draft or from a figure written in this file. Open the tracker, compare it with business-stats.md, and if they differ tell Neil before using either.

## Word choices (Neil, 2 Nov 2026)

In anything written as Neil, say "passed" or "passed away", never "died" or "dead": "died" is too confronting. Say "craft", never "cut", for what he does to a recording: the work is craft, art and connection, and "cut" sounds forensic and clinical. This is Neil's own wording only. Never alter a client's or prospect's verbatim quote, and an editor brief may still say "cut" for a literal edit.
