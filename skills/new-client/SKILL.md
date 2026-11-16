---
name: new-client
description: >
  Set up the Google Drive editing folder structure for a new Me & My Old Man
  family client. Trigger this whenever Neil says "/new client", "new client",
  "set up a new family", "create the editing folder for [family name]", or
  names a family and starts listing children/parents/editor for a project —
  even if he doesn't use the exact phrase "new client". This is a fixed,
  mechanical folder-creation workflow (not a writing task), so use it any
  time the ask is about creating the Drive structure for a family, not about
  drafting content for one.
---
<!-- v1.11 — 2026-11-16: set-up now fills the Production Tracker family bar with the onboarding call date and time, and puts every planned recording (who, type, date and time) on its row; asks Neil for the missing pieces. -->
<!-- v1.2 — 2026-11-02: added the track-record numbers rule (families, hours, countries come from the tracker, never memory). -->
<!-- v1.1 — 2026-07-24: Bronze tier is dad/mum-only, 3 folders total (S.1/S.2/S.3), never a 4th Wrap Up folder. Confirmed after the Kumar (Bronze) build initially added a Wrap Up chapter in error. -->
<!-- v1.2 — 2026-07-24: Added Airtable Editor Pipeline logging step so upcoming sessions are tracked (TBC) from the moment a client closes, ahead of real dates. -->
<!-- v1.3 — 2026-08-24: Added Music Selection Tracker Google Sheet logging step, so intro/outro picks are tracked per chapter and don't get duplicated within a family. -->
<!-- v1.4 — 2026-09-22: Retranslated from Bronze/Silver/Gold to the A to D option ladder. Option A is the only one with no Wrap Up. B gets a buyer chapter, C gets one shared children chapter. -->
<!-- v1.10 — 2026-11-16: statuses and session types are editable lists in field_options, not fixed enums. -->
<!-- v1.9 — 2026-11-14: session types shortened (1hr Ch, 2hr Parent, 1hr Wrap Up), added v1_on/deadline_on/paid status, and the prompt-driven session-dates step from Calendar and Calendly. -->
<!-- v1.8 — 2026-11-14: production logging moved from Airtable and the Production Tracker sheet to Supabase (projects and edits), which drives the dashboard Production board and the editor logins. -->
<!-- v1.7 — 2026-11-14: chapter titles are personalised. Child chapters read "ChN. [Name] & [Mum/Granny/Dad]"; use XX placeholders for parent chapter names not yet known, never invent one. Ask whether the family wants a grandchildren folder. Confirm the surname spelling before building. -->
<!-- v1.5 — 2026-09-22: Added Family Hours & Countries Tracker logging step, and a step to refresh knowledge/offer/business-stats.md from it. business-stats.md is now the single source of truth every content skill reads its families/hours/countries figure from, so it must be kept current the moment a new client is won. -->

<!-- v1.6 — 2026-10-16: Added Client Family Folder step (Shared drive Families/[Surname], five numbered folders as per the Master, link sharing set to Anyone with the link, Viewer) so the post-onboarding "everything you need to know" email can link to it. Also: families with two parent tracks (Sturgess) restart chapter numbering per parent and share one Wrap Up. -->

# New Client — Editing Folder Setup

Builds the standard Google Drive folder tree for a new family under
`Shared Drive > Editing > Editor [Name]`, ready for editors to receive
briefings and drop edits.

## Before you start: gather the details

Never guess at family structure — always confirm with Neil first if any of
this is missing or ambiguous:

1. **Family surname** (used in the top folder name: `Editing - [Surname]`)
2. **Editor** — one of Vuk, Jodie, Abhi, Neil, or TBC if not yet assigned
3. **Option** — A, B, C or D. This determines the folder count (see below),
   so always confirm it. These are the internal labels; families see Hero
   Story (A and B), Family Documentary (C) and Full Chorus (D). See
   `knowledge/offer/pricing.md`.
4. **Children** — full list of first names, in the order chapters should run.
   Option A has no children chapters at all. Option B has one, for the
   buying child only. Confirm which before skipping this step.
5. **Parent(s)** — name(s), and whether each is "The Old Man" or "Mum" (use
   whichever term matches how Neil refers to them — check his phrasing)
6. **Number of parent sessions** — parents are normally recorded across 3
   sessions (S.1, S.2, S.3), each covering 2 chapters. Confirm this is still
   3 for this family; some families may differ.
7. **Onboarding call** — date and time (UK time) of the family's 1hr Family
   Onboarding Call. It goes on the family bar in the Production Tracker.
8. **Planned recordings** — for each session, which family member it is with
   and, if booked, the date and time (UK time). If a time isn't fixed yet, it
   stays blank and the row reads TBC.
9. Whether the briefing doc content should come from the standard template
   (ask if unsure where that lives) or something Neil supplies directly.

Ask concise, single questions rather than assuming — getting the chapter
sequence wrong means renumbering every folder and doc afterwards.

## Option rules — folder count (read before building)

The option decides how the children are recorded, which decides the chapter
count. Confirm the option before creating anything.

| Option | Children chapters | Wrap Up | Total folders |
|---|---|---|---|
| A — solo, no child interview | none | no | 3 |
| B — solo, buyer interviewed | 1, the buying child | yes | 5 |
| C — children batched, one session | 1, all children together | yes | 5 |
| D — children individually | one per child | yes | 4 + one per child |

- **Option A** is the only option with no Wrap Up. Exactly 3 chapter folders:
  Ch1&2 (S.1), Ch3&4 (S.2), Ch5&6 (S.3). Never create a 4th folder for A.
- **Option B** opens with one child chapter for the buying child, then the
  parent pairs, then the Wrap Up.
- **Option C** opens with one shared chapter covering all the children in a
  single session, named `Ch1. Us & [The Old Man / Mum]`, then the parent
  pairs, then the Wrap Up.
- **Option D** gives each child their own chapter, then the parent pairs,
  then the Wrap Up.

If the option is ambiguous, ask before creating any folders. The gap between
A and D is three folders or more, and renumbering afterwards means renaming
every folder and every briefing doc inside it.

## Folder and chapter logic

The chapter numbering is sequential and follows this fixed order:

1. **One chapter per child**, in the order given, each titled:
   `ChN. [FirstName] & [The Old Man / Mum]`
   (N starts at 1 and increments per child — 2 kids means Ch1 and Ch2, 3 kids
   means Ch1, Ch2, Ch3, etc.)

   This is the Option D shape. **Option A skips this step entirely.**
   **Option B** creates exactly one chapter here, for the buying child.
   **Option C** creates exactly one shared chapter for all the children
   together, named `Ch1. Us & [The Old Man / Mum]` rather than naming one
   child.

2. **Three chapter-pairs for the parent**, continuing the sequence
   immediately after the children (or starting at Ch1 for Option A), each
   covering 2 chapters and one session: `ChX & Y [ParentFirstName]` — e.g.
   if children took Ch1-2, the parent pairs are Ch3&4, Ch5&6, Ch7&8. These
   map to sessions S.1, S.2, S.3 in that order.

   If there are two parents (e.g. Mum and Dad), ask Neil whether each
   parent gets their own set of three chapter-pairs, or whether they share
   the sequence — don't assume.

3. **One final "Wrap Up" chapter** — **every option except A.** Numbered to
   continue the sequence immediately after the last parent chapter:
   `ChZ Wrap Up`. **Do not create this folder for Option A projects.**

## What to create, in order

1. **Locate the editor folder**: search Drive for `title = 'Editor [Name]'`
   (or `'EDITOR [Name]'` — check the actual casing used in Drive) under the
   Shared Drive Editing root. If Neil hasn't said which editor yet, use
   `Editor TBC`.

2. **Create the family folder** inside that editor folder:
   `Editing [- Surname]` — e.g. `Editing - Griffith`.

3. **Create each chapter folder** inside the family folder, using the
   naming logic above. For Option A, this means exactly 3 folders — stop
   there.

4. **Inside every chapter folder**, create three subfolders:
   `Neil Internal`, `Edits`, `Video`.

5. **Duplicate the briefing doc template as a Gdoc into each chapter
   folder** (not into the subfolders — it sits alongside them). Rename each
   copy following this convention:
   - Children: `ChN [FirstName] - Editor Briefing`
   - Parent chapters: `ChX&Y [ParentFirstName] - S.[1/2/3] | Editor Briefing`
   - Wrap Up (every option except A): `ChZ Wrap Up - Editor Briefing`

   If a template file can't be found or read, ask Neil to point you to it or
   paste the content rather than inventing placeholder text — the briefing
   doc structure (titles, music, commentary, stings) is specific and used
   by editors downstream.

## Create the Client Family Folder (what the family sees)

Separate from the editing tree. This is the folder the "everything you need
to know" email links to after onboarding. It lives in the Families shared
drive (root `0ALiqx6MMMJj3Uk9PVA`, alongside the other family folders and the
Master), not under Editing.

1. Create `[Surname]` (e.g. `Sturgess`) at the Families root.
2. Mirror the Master (`190fINyTnNmTUyMsown-H3b0uC1f2j1LK`): `01 Trees`,
   `02 Guides`, `03 Photos`, `04 Stories`, `05 Mementos`. Inside `02 Guides`
   create `01 Children`, `02 Parents`, then **copy every file
   from the Master's matching folders into them, one by one with
   `copy_file`** (the tool can't copy folders). This is the key part of the
   step, not optional: `02 Guides` gets `Getting Ready for Your
   Sessions.pdf`; `01 Children` gets
   `Child Reflection Guide.pdf`; `02 Parents` gets the Parent Reflection
   Guide PDF, its audio mp3 and the Parent Life Chart PDF. Re-list the
   Master (`search_files` on each folder ID) first, as its contents change,
   and verify the family's folders hold the same files afterwards. Skip
   `99 Archive` and `00 Clips`: the clips stay in the Master only and the
   guides link straight to them.
3. Set General access to **Anyone with the link, Viewer**. The Drive
   connector's share tool only handles named people, so do this in the
   browser (claude-in-chrome): folder dropdown > Share > Share > General
   access > Anyone with the link, leave on Viewer, Done. Confirm the dialog
   says "Access updated". If no browser is available, flag it. Never leave
   it Restricted without telling Neil.
4. **Upload access (Neil's call, 16 Oct 2026).** Families must upload
   photos and the family tree, so set `01 Trees` and `03 Photos` only to
   **Anyone with the link, Contributor** (Editor level: add, edit, share
   files, can't delete others'). Same browser route as step 3, on each
   subfolder: select its row, click the Share icon, General access role
   dropdown > Contributor, confirm "Access updated". The top-level folder,
   `02 Guides`, `04 Stories` and `05 Mementos` stay Viewer. Contributor via
   link needs a Google sign-in, so tell families to open the link while
   signed in to Google. No emails are needed. Check the dialog doesn't show
   the file as Restricted afterwards.
5. Keep the folder link. The post-onboarding email uses it.

## Log the pipeline (Supabase, the record)

Since 14 Nov 2026 the production record is Supabase (project
`qzyriepsoxfcnziydobk`, tables `projects` and `edits`), reached with the
Supabase connector's `execute_sql`. Airtable's Editor Pipeline and the
Production Tracker Google Sheet are frozen backups until the 30 Nov 2026
cut-over: do not write to them. The dashboard's Production board and each
editor's own login read straight from these rows.

First check the family is not already there: `select id from projects where
family_name = '[Surname]'`. If it is, add only the missing edits.

One `projects` row per family, one `edits` row per session:

- `projects`: `family_name` (surname), `offer_shape` (the enum value for the
  option, see `knowledge/offer/pricing.md`), `status` `'in_production'`,
  `started_on` today, and `onboarding_call_at` (the onboarding call as UK time,
  see "Times" below) if Neil gave it. Link `buyer_contact_id` and `deal_id` when the won deal
  exists in Supabase.
- `edits`: `project_id`, `editor_id` (look up `editors.id` by name, Vuk,
  Abhi or Jodie, leave null if TBC), `who` (first name, or "Family" for the
  Wrap Up), `session_type`, `session_number`, `session_at` (the planned
  recording date and time, UK time, if Neil gave it), `status` (`'to_record'`
  when `session_at` is set, otherwise `'tbc'`).
- `session_type` is one of "1hr Ch" (a child session), "2hr Parent" (a parent
  session, with `session_number` 1, 2, 3), "1hr Wrap Up", "1.5hr Wrap Up" or
  "Other". Same
  chapter rules as the folders: **skip child rows entirely for Option A**, one
  row for Option B and C, one per child for D, and **no Wrap Up row for Option
  A**. For Option C one row for the batched child session with `who` = "Us".
  The Wrap Up row is added with the others now so the board shows the whole
  job, status `'tbc'`.

```sql
with p as (
  insert into projects (family_name, offer_shape, status, started_on)
  values ('Surname', 'OFFER_SHAPE', 'in_production', current_date)
  returning id
)
insert into edits (project_id, editor_id, who, session_type, session_number, status)
select p.id, (select id from editors where name = 'Vuk'), v.who, v.session_type, v.session_number, 'tbc'
from p, (values
  ('Rafael', '1hr Ch', null::smallint),
  ('Graca',  '2hr Parent', 1::smallint),
  ('Family', '1hr Wrap Up', null::smallint)
) as v(who, session_type, session_number);
```

Statuses an edit moves through (a list Neil edits on the dashboard, table
`field_options`, `field = 'status'`; session types are `field = 'session_type'`):
`tbc`, `to_schedule`, `to_record`, `to_brief`, `to_edit`, `to_feedback`,
`complete`, `paid`, plus anything Neil has added. A value not in the list is
rejected, so read the list first if a new type or status seems needed. Other
date columns: `v1_on` (when the editor delivered V1) and `deadline_on` (V1
deadline). Read the rows back and list them for Neil.

### Onboarding date and planned recordings (ask at set-up)

The Production Tracker (https://mmom-crm.meandmyoldman.workers.dev/) shows the
onboarding call on the family bar and each session's date and time on its row.
Fill them at set-up from what Neil gives you in "Before you start". Ask for
whatever is missing in one short message (onboarding call date and time, then
each planned recording: who it is with, and its date and time if booked, and
whether the Wrap Up is 1hr or 1.5hr). If Neil doesn't know a date yet, leave
`session_at` blank, keep the row `tbc` and list it back. Never guess a date. A
booked session can also be found in Neil's Google Calendar and the Calendly
connector (match on surname and invitee names), but confirm it with Neil
before writing.

**Times.** `onboarding_call_at` and `session_at` are `timestamptz`, shown on the
board in UK time ("Tue 17/11 3pm"). Always write UK clock time, and never store
a bare date as 00:00 when the time is known (midnight reads as "no time set"):

```sql
update projects set onboarding_call_at = '2026-11-23 16:00'::timestamp at time zone 'Europe/London'
where family_name = 'Surname';

update edits set session_at = '2026-12-01 10:00'::timestamp at time zone 'Europe/London', status = 'to_record'
where project_id = (select id from projects where family_name = 'Surname')
  and who = 'Graca' and session_type = '2hr Parent' and session_number = 1;
```

Match each recording to its row on `who` and type (parent sessions by order, S1
then S2 then S3). If Neil later says "pull the dates for [family]", repeat the
Calendar and Calendly match for any rows still blank. After the onboarding
call itself, `onboarding-complete` ticks "Onboarding complete" on the family bar
and confirms every date.

Until the cut-over, also mirror the rows to the Production Tracker Google Sheet
only if Neil asks; Supabase is the source of truth.

## Also log it in the Music Selection Tracker Google Sheet

Neil tracks which intro/outro track has been chosen for each chapter so he
doesn't reuse the same piece of music twice within one family's audio
documentary. Once the Supabase edits rows above exist (correct
family surname and interviewee first name), add matching rows to the
Music Selection Tracker Sheet:
`https://docs.google.com/spreadsheets/d/1DtURDPqUp1rbz6lAGOY_WrCVeoo9l_JcXWJZOQ2fBTg/edit`
— the **"Family - Selected Tracks"** tab specifically (not "Music Library",
which is the master track catalogue and shouldn't be touched here).

Columns, in order: `Last Name` | `First Name` | `Chapter` | `Track` | `Status`.

Rows are per individual chapter, not per folder/session-pair — split each
parent chapter-pair into its two chapter rows:
- **Children**: one row per child chapter — `Last Name` = surname,
  `First Name` = child's first name, `Chapter` = `ChN` (e.g. `Ch1`),
  matching that child's chapter number from the folder logic above. Skip
  for Option A. For Option C, one row for the shared chapter with
  `First Name` = `Us`.
- **Parent sessions**: two rows per session, one per chapter in the pair —
  `Last Name` = surname, `First Name` = parent's first name, `Chapter` =
  `ChN. [Old Man/Mum]` using whichever term Neil used for that parent (e.g.
  a `Ch3&4` session folder becomes two rows: `Ch3. Dad` and `Ch4. Dad`).
- **Wrap Up**: skip for now, same as the Supabase step above — it gets
  logged later, closer to when it's actually scheduled, and never for
  Option A.

For every new row, set `Track` to `tbc` and leave `Status` blank — don't
invent a track or mark a status. Before adding rows, scan the sheet for
this family's existing `Last Name` entries so you don't create a duplicate
row for a chapter that's already logged.

Use the claude-in-chrome browser tools to edit this Sheet, same as the
browser steps above. If the browser isn't available in this
session, skip this step and flag it clearly so Neil (or a later run) can
add the rows once a browser is available.

## Also log it in the Family Hours & Countries Tracker Google Sheet

Neil tracks total families, hours and countries served in this Sheet, and
it's the source data behind every "X families / Y hours / Z countries"
figure used in his bios and content:
`https://docs.google.com/spreadsheets/d/1njqBD96T5MLP4GGAK5_PTS-dAM6wX0peIF3AWOOhZA0/edit`.
Columns, in order: `#` | `Family` | `Child` (hours) | `Parent` (hours) |
`Wrap Ups` (hours) | `Countries` | `Country #`.

Add one new row for this family:
- **#** — next sequential number after the last filled row.
- **Family** — the surname.
- **Child / Parent / Wrap Ups** — hours for each, following the pattern of
  existing rows for the same option (A/B/C/D). If it isn't obvious from the
  option and session count, ask Neil for the hours rather than guessing —
  these numbers roll up into the headline stats everyone else quotes.
- **Countries** — only fill in if this family is based outside the UK. If
  Neil hasn't said where the family is based when invoking this skill, ask.
  Leave blank for UK families.
- **Country #** — put `1` only if this is a country not already listed
  elsewhere in the Countries column (i.e. it adds a new country to the
  total, not a repeat). Scan the existing Countries column first. Leave
  blank for UK families or repeat countries.

Use the claude-in-chrome browser tools to edit this Sheet, same as the
browser steps above. If the browser isn't available in this
session, skip this step and flag it clearly — the stats refresh below
depends on it, so do it as soon as a browser is available.

## Refresh knowledge/offer/business-stats.md

`knowledge/offer/business-stats.md` is the single source of truth every
content skill (linkedin-post, newsletter, podcast-pr,
sales-strategist, instagram, and others) reads its families/hours/
countries figure from. It must be updated the same session a new client is
won, using the tracker sheet you just updated:

1. Read the tracker sheet's totals row (Sub-Total Hrs / Total, and the
   Country # sum).
2. **Families** — exact count of families logged in the tracker (no
   rounding).
3. **Hours** — sum of the Child + Parent + Wrap Ups totals, rounded DOWN to
   the nearest 10. Never round up, never use the raw total.
4. **Countries** — exact count of flagged (`1`) entries in the Country #
   column (no rounding).
5. Edit `knowledge/offer/business-stats.md`: update the three numbers, the
   "Current numbers (as of ...)" date, and the worked examples under "How
   to phrase it in copy" so they still read correctly with the new figures.

Do this even if the Sheet step above had to be skipped for lack of a
browser — in that case, compute the new totals from what you just logged
in Supabase instead, and flag that the Sheet itself
still needs the row added later.

## After building

List back the full folder tree you created (chapter names, subfolder names,
doc names) AND the production rows you logged (Supabase, plus the Music Selection Tracker Sheet, and
the Family Hours & Countries Tracker), plus the new families/hours/
countries figures now in `business-stats.md`, so Neil can quickly eyeball
all of it against what he asked for — this catches naming mistakes before
an editor starts working from a wrong folder. For Option A, explicitly
confirm only 3 chapter folders were created (no Wrap Up). For every other
option, confirm the Wrap Up folder exists.
Share the link to the top-level editing folder AND the Client Family Folder,
and confirm the latter is set to Anyone with the link (Viewer).

## Notes on care

Getting names, spelling, and chapter numbers exactly right matters more than
speed here — these folders get used by editors for weeks and a wrong name
(e.g. "Geoff" vs "Jeff") causes confusion downstream. When in doubt about a
spelling or a detail Neil mentioned casually, read it back to confirm before
creating dozens of files around it.

## Track-record numbers

Families, hours and countries come from the [Total Hours, Families & Countries tracker](https://docs.google.com/spreadsheets/d/1njqBD96T5MLP4GGAK5_PTS-dAM6wX0peIF3AWOOhZA0/edit), copied into `knowledge/offer/business-stats.md`. Never quote them from memory, from an old draft or from a figure written in this file. Open the tracker, compare it with business-stats.md, and if they differ tell Neil before using either.

## Word choices (Neil, 2 Nov 2026)

In anything written as Neil, say "passed" or "passed away", never "died" or "dead": "died" is too confronting. Say "craft", never "cut", for what he does to a recording: the work is craft, art and connection, and "cut" sounds forensic and clinical. This is Neil's own wording only. Never alter a client's or prospect's verbatim quote, and an editor brief may still say "cut" for a literal edit.
