---
name: snapshot-briefing
description: >
  Prepare for a Me & My Old Man Snapshot interview once the guest has
  submitted the "Your Snapshot" Google Form. Creates the guest's folder in
  "03 Clients - Internal", logs their form responses as a Google Doc, and
  writes a prep sheet (briefing note) for the call. Use when Neil says
  "snapshot briefing for [name]", "[name] just submitted", "prepare the
  snapshot briefing", or names a guest whose form has come in.
---
<!-- v0.3 — 2026-11-04: added the "how it went" briefing and its fixed 30-minute agenda. -->
<!-- v0.2 — 2026-11-02: added the track-record numbers rule (families, hours, countries come from the tracker, never memory). -->
<!-- v0.1, 2026-10-19: built from the Geoff Griffiths run, modelled on the Ed Finley and Sam Ulph docs. -->

# Snapshot briefing

Runs before the call. `snapshot-production` runs after it. Output is two Google Docs in a new folder per guest.

## Fixed IDs
- Parent folder, `03 Clients - Internal`: `1Jk3Udf0ojnKAY3j-htCXF1qL9cYoeES5`
- Form responses sheet, `Your Snapshot (Responses)`: `1Ul3Ci3AZfmQvRPbomIQeWczjd0frTSVakHf9Rqmz-yI`, tab `Form responses 1`, columns A to V. One row per guest, the newest at the bottom.
- Notification: Gmail from forms-receipts-noreply@google.com, subject "Your form, Your Snapshot, has new responses". It carries only the guest's email, not the answers.
- Pattern to copy: the Ed Finley and Sam Ulph folders in the parent folder.

## Steps
1. Read `knowledge/lessons.md` and `knowledge/voice/VOICE_PROFILE_Neil_Taylor.md` in full. Read `knowledge/voice/VOC_Snapshot.md` if the guest has a past-client or prospect history.
2. Get the row. Pull the sheet, match on the email in the Gmail notification (or the name Neil gave). If two rows match, use the latest and say so.
3. Context. Search Drive and `knowledge/` for the guest's name: past client, founding six, sales call, family project. Use only what is written down. Never invent a relationship or a fact. Note the guest's actual name spelling from the form and check family names against Drive filenames.
4. Create the folder `[First Last]` under the parent folder. Check first that one does not already exist.
5. Doc 1, `[Name]: Your Snapshot form responses`. Verbatim answers, nothing tidied or corrected. Layout: H1 title; a line "Submitted [date, time]. Email: [email]. Name given: [name]. Date of birth: [dob]."; then one H2 per question using the short labels below, answer in a paragraph; blank answers read "Not answered".
   Labels in order: Who is listening? / What might you want them to hear? / Who's in your household and close family? / Who else has been in your corner this year? / What has taken up the most room in your head this year? / Your life in chapters, seasons, a list on the fridge / The photo that says "this was my year" / The high point / The hard bit / What surprised you / "This was the year I..." / A phrase you've said a lot / Looking twelve months ahead, what are you hoping for? / When you listen back in ten years, what do you hope you'll hear? / Someone in your family you wish you'd asked more, or still could / Anything off limits? / Book: happy for Neil to use something anonymously? / Song or artist.
6. Doc 2, `[Name]: Snapshot prep sheet`. Sections, in order: Who is listening / His or her people / Where to go deep / The year, line by line / Looking ahead / Handle with care / Running order (table) / Skill to practise: the redo. Rules for the content:
   - Open with one paragraph: when the form came in, who they are to Neil, and how they write (short and dry, or long and full), so Neil knows how hard to prompt.
   - People: names, relationship, date of birth, and work out ages from today's date. Where a relationship is not stated, say so and ask Neil to confirm on the call. Check for pets (see snapshot-production v0.18).
   - Year, line by line: every answer gets a one-line instruction, usually a "tell me about" prompt or a follow-up question. Quote the guest's own words. Flag what is vague, unnamed or missing ("big ticket items are not named, ask which").
   - Handle with care: anything heavy, offhand or hinted at (loss, illness, a person named in one word, work ending). Do not guess what it is. Write how to give the guest the choice. Never quote a "wish you'd asked" answer back (buyer signal, offer weeks later). Record the book consent and any off-limits answer.
   - Running order table: 0:00, 0:05, 0:15, 0:25, 1:05, 1:20, built from the guest's own answers. The 0:00 opener is built from their "This was the year I..." line.
   - Close the running order with "Say something to [the people they said it is for]."
   - Do not repeat the interview intro checklist. It lives in Drive: "Snapshot Interview Briefing Template, 16 Oct" (`1SxUjbqCbuC7ZjB-VHXNS43cRx_xd8QwngJGe50Kfs_o`). Use it to pick the three story options for the call and name them in the prep sheet.
7. Build both docs as HTML (`<h1>`, `<h2>`, `<b>`, `<table>`) and upload with contentMimeType `text/html` so they convert to Google Docs. Never markdown. Read one back to check the headings rendered.
8. Reply with the folder link, the two doc links, and one or two lines on what to be careful of. Nothing else.

## How it went briefing (the founding five feedback call)

A second job for this skill: a two-page note ahead of each 30-minute "how it went" call. One Google Doc, `[Name]: How it went briefing`, saved in the guest's folder in `03 Clients - Internal`. Build as HTML like the others. Max two pages.

Sources: the "Your Snapshot: how it went (Responses)" sheet (`1_ON-p1WUqSHJ5ZIR8ljhU-fwmjK1u-0iwXieGMpo-qY`), the guest's Your Snapshot form row, and the call plan in Drive ("Snapshot founding five: the how it went call", latest version). If the survey has not come in, work from the screengrabs Neil sends and say the answers are provisional.

Order of the doc, always the same:

1. Title, call day, time, Riverside, 30 minutes, when their form came in.
2. **The agenda**, identical for everyone, as a table: 1 Open 0:00, 2 Headline 0:02, 3 What worked 0:05, 4 What to change 0:10, 5 What it's worth 0:17, 6 The video 0:22, 7 Close 0:28. Wording as in the Laura Heaton and Geoff Griffiths notes. Feedback first, video last (the invite lists the video first, so say so up front). Record from the first minute. Video: the three starters from the invite, second starter last if they flagged length, no feeding words, clear yes on the recording for clips, ask for two or three lines in writing. Close with no offer. "Every call" line: no price offer or quote, never call it coaching, leave anything heavy from their Snapshot form unless they raise it.
3. Their answers, a compact table, quotes verbatim, typos kept. Flag an unusable ranking (two answers in one column) and anything not seen.
4. What stands out, three or four bullets. Compare with the other guests' answers where it helps, and flag any contradiction in their own answers.
5. Extra questions for them, each tagged to an agenda step.
6. Price and next step, and one "Careful" line. Margin arithmetic only from pricing.md figures, labelled as not checked against Cost Model V10.

## Style
British English. No em dashes. Double quotes. Plain words Neil would say to a mate. Every instruction should name a concrete moment or object from the guest's own answers, never a generic prompt.

## Never
- Send anything to the guest. Drafts only.
- Quote an answer back that the form marked as private or off limits.
- Fill a blank answer with a guess.
- Put the prep sheet in the guest's own client folder. It is internal.

## Trial log
- 2026-10-19, Geoff Griffiths: first run. The form notification email holds no answers, so the sheet is the source. Geoff mentioned a bereavement in an aside and said it fell outside the 12 months, so the prep sheet gives Neil a way to offer it once and let him choose.

## Track-record numbers

Families, hours and countries come from the [Total Hours, Families & Countries tracker](https://docs.google.com/spreadsheets/d/1njqBD96T5MLP4GGAK5_PTS-dAM6wX0peIF3AWOOhZA0/edit), copied into `knowledge/offer/business-stats.md`. Never quote them from memory, from an old draft or from a figure written in this file. Open the tracker, compare it with business-stats.md, and if they differ tell Neil before using either.

## Word choices (Neil, 2 Nov 2026)

In anything written as Neil, say "passed" or "passed away", never "died" or "dead": "died" is too confronting. Say "craft", never "cut", for what he does to a recording: the work is craft, art and connection, and "cut" sounds forensic and clinical. This is Neil's own wording only. Never alter a client's or prospect's verbatim quote, and an editor brief may still say "cut" for a literal edit.
