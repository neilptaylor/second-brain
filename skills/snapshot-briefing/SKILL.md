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

## Style
British English. No em dashes. Double quotes. Plain words Neil would say to a mate. Every instruction should name a concrete moment or object from the guest's own answers, never a generic prompt.

## Never
- Send anything to the guest. Drafts only.
- Quote an answer back that the form marked as private or off limits.
- Fill a blank answer with a guess.
- Put the prep sheet in the guest's own client folder. It is internal.

## Trial log
- 2026-10-19, Geoff Griffiths: first run. The form notification email holds no answers, so the sheet is the source. Geoff mentioned a bereavement in an aside and said it fell outside the 12 months, so the prep sheet gives Neil a way to offer it once and let him choose.
