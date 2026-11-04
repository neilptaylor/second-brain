---
name: referral-landing-page
description: Builds or updates a family's forwardable /refer-[family] referral landing page for Me & My Old Man — scans their Drive session transcripts for approved-worthy stories and testimonials, drafts the consent HTML for family sign-off, and once approved, hands the copy deck + build brief to Lovable to publish. Also writes the Lovable copy deck on its own when consent is already in hand. Trigger when Neil says "referral landing page for [family]", "copy deck for /refer-[family]", "build the referral page for [family]", "refer page for [family]", "/refer-[family]", or after a client-handover call where a family consented to testimonials/stories being used. Distinct from client-handover, which runs the call itself and captures consent — this skill turns that consent into the actual page.
---

<!-- v1.1 — 2026-11-02: added the track-record numbers rule (families, hours, countries come from the tracker, never memory). -->
<!-- v1.0 — 2026-09-25: built from Neil's existing Marsh/Pinkham/Normans/Mcmullan referral pages, which were hand-built one at a time. This skill systemises that same process. -->
<!-- v1.1 — 2026-10-05: renamed from referral-page. Added the copy-deck-only path and the video vs text testimonial split, from the Beard build. -->
<!-- v1.2 — 2026-10-05: every quote must speak warmly about the experience; video orientation check. From the Griffiths build. -->

## What this builds

A single forwardable page per family, `meandmyoldman.co.uk/refer-[family]` (published via a dedicated, noindexed Lovable project, never the main site), built entirely from that family's own approved stories and testimonials. Never generic copy. The whole point is a friend or relative reading it thinks "these guys really got to know this family."

**This only runs for a family who consented on their handover call** (see `client-handover` skill). Never build or send anything using a story, quote, or clip nobody signed off — check the family's Consent & Referral Tracker doc before pulling anything.

## Canonical references — read these fresh every time, don't work from memory of them

- **Master build brief** (design system, section-by-section copy spec, per-family data model): Google Doc `1Sab8S9V-CCDoXlDRDZiLGDPW2gl_QFSZHvCQ3HcCzUU`, "refer-[family] — Build Brief & Copy Deck v2"
- **Hosting/indexing setup**: Google Doc/`.md` `1KSmMtwpVd7magVhBX28SSPhJ0YVc9DHs`, "HOSTING — refer pages in Lovable (keep them hidden)"
- **Canonical reference builds (match these exactly for layout/type/spacing)**: `refer-marsh.html` (Drive `1XNKwPBB5jOd6O3zcFb91FO18JIPKJDyz`, video hero) and `refer-pinkham.html` (Drive `16EuPeGCLYusAD2yK8byYbLWoxuuD57Y_`, audio waveform hero). If the brief and these files ever disagree, the files win.
- **All families' folders live under**: Drive folder `1pty6Q4_2yNWC57bttJkOR6u0vBelgiaa` ("05 Referral Landing Pages" — or wherever it currently sits, confirm with Neil if moved), one `[Family] HTML & LP` subfolder per family.

Read the brief and hosting doc fresh each run — they are the source of truth, not this file. If Neil has revised the offer terms (currently 5% off, book before end of year — check this against `knowledge/offer/pricing.md` too, since pricing terms can move independently), the brief's copy wins on wording but pricing.md wins on any number.

## Fast path: copy deck only

When Neil already has consent and the clips cut (usually a Riverside clip brief plus a Drive folder of testimonial videos), skip Steps 1 and 2 and write the copy deck straight from those. Reference build: `scratch/refer-beard-lovable-copy-deck.md` (Beard, 5 Oct 2026).

- **Video carries the testimonial. Text is for short, sharp hooks only.** Never put a text quote on the page that repeats what someone says in one of the videos. Text slots (hero pull-quote, section 3 quotes, why-now quote) go to lines that are NOT clipped: an aside, a one-line exchange, the parent on their own parent.
- **Every quote and clip must speak positively about the experience.** Read each line as a stranger would: does it make them want this? A funny or self-deprecating line that could read as criticism of the family or the process ("you bothered to take an interest in my poor father more than I have") is out, however true.
- Check each video's orientation with ffprobe and list it in the assets table. Families often mix portrait phone clips and landscape Riverside clips; tell Lovable to frame each to its own shape.
- Map every video file to the clip it contains. If the filenames do not say which is which, state the inferred mapping in the deck and ask Neil to confirm. Never guess silently.
- Slots: strongest child video in the hero, parent video in section 2 (after "What it is"), remaining videos in section 3 grouped by person.
- The "What it is" detail clause uses three concrete story moments from the clip brief, never the held-back or private ones. List the held-back items at the foot of the deck so Lovable never picks them up.
- Never fill a gap with an invented fact (an age, a date, a count). Leave it out or ask.
- Save as `scratch/refer-[family]-lovable-copy-deck.md`, fixed copy from the master brief untouched, two alternative hero H1s at the bottom, and a short "Before it goes to Lovable" checklist.

## Step 1: Find the family's transcripts

Family session material lives under the `Editing - [Family]` Drive tree (same parent editor-briefing works from). Search for:

- **Parent session folders** (`Ch[x]&[y] * S.[n]` under the parent's own chapter set) — this is where the **stories** live: the specific, concrete, textured details (a place, an object, a turn of phrase) that go in the hero headline detail and the "What it is" section's one-clause specific-detail line. Read the reformatted transcript `.md` file in each folder — these already carry speaker + timestamp per line, from the editor-briefing skill's Step 3a reformat.
- **Child briefing folders** — this is where **testimonials about the service itself** tend to surface, since the buying child is usually the one reflecting on why they did it.
- **Family Wrap Up folder/session** — this is where **most testimonials** live; the wrap-up call is explicitly a reflection on the whole experience. Also check the "[FAMILY NAME] Wrap Up Prep" doc under Drive folder `1bG1j428y4CVHr5X78NX6VIvOJmrnHVzF` if `wrapup-brief-check` has already logged Q1-Q5 homework responses for this family — those are pre-extracted testimonial material, often faster than re-scanning the raw transcript.

If a family's transcripts aren't reformatted yet (no `.md`/Doc in the session folder), that's a gap in the editor-briefing pipeline for that session — flag it to Neil rather than reading a raw, unstamped transcript by hand.

## Step 2: Pull candidate material, with timestamps

For each transcript, pull:
- 1-2 candidate **stories** per parent (concrete, specific, a real moment — not a summary) with the timestamp and speaker
- 2-5 candidate **testimonial quotes** per family member who consented, with timestamp and speaker, verbatim (strip filler words only, never reword)

Cross-check every name against the family's Consent & Referral Tracker doc (from `client-handover`). Anyone who didn't consent, or wasn't asked, gets nothing on the page — no quote, no clip, no name in a caption. This is not optional; see the Pinkham build, where a non-consenting parent was fully excluded.

## Step 3: Build the per-family data model and draft the page

Fill the data model from section 4 of the master build brief (family_name, possessive, month_year, project_shape, hero_headline_tail, hero_clip, hero_quote, what_it_is_detail, quotes[], why_now_quote, extra_clips[]).

Build the HTML page matching `refer-marsh.html` / `refer-pinkham.html` exactly for design (tokens, type, components) — video hero if the strongest consented clip is video, audio waveform hero if it's audio. Save it to the family's `[Family] HTML & LP` Drive subfolder as `refer-[family].html`, and the matching Lovable copy deck as `refer-[family]-lovable-copy-deck.md` (same folder), per the existing Marsh/Pinkham naming convention.

Any media clip referenced must be a Drive file shared "anyone with the link" — check/set this before the page can render.

## Step 4: Consent sign-off — mandatory gate before anything goes live

Send Neil (not the family directly — he sends it) the built `refer-[family].html` for the family's approval, with the private-preview bar left in place ("Private preview for the [Family] family · not published · not indexed"). **No page goes live without the family approving this exact draft.** One family previously asked theirs taken down because video use hadn't been discussed with them first — that is the failure mode this gate exists to prevent.

## Step 5: Hand to Lovable, once approved

Only after family approval: hand the copy deck + brief to the **MMOM Referral Pages** Lovable project (one shared project, one route per family — never a new project per family) via `send_message` / `create_project` on the Lovable connector. Confirm all four noindex steps are in place (they're project-wide, so only need checking on the very first family, per the hosting doc) and that the Drive audio/video files are still shared correctly. Test both the family's live route and the bare root (should 404/blank) before sending Neil the final link. Never publish the URL anywhere public — email/message directly to the family only.

## Step 6: Report

Tell Neil: which page was built, where the HTML/copy-deck landed in Drive, what needs his review before it can go to Lovable (the consent HTML), and any consent gaps found (someone whose material was strong but who wasn't asked, or said no).

## Feedback loop

If Neil corrects the copy, the design, the consent gate, or anything about how a page turned out, log it in `knowledge/lessons.md` the same turn and fold the fix back into this SKILL.md, per the CLAUDE.md skill feedback loop. Bump the version comment.

## Track-record numbers

Families, hours and countries come from the [Total Hours, Families & Countries tracker](https://docs.google.com/spreadsheets/d/1njqBD96T5MLP4GGAK5_PTS-dAM6wX0peIF3AWOOhZA0/edit), copied into `knowledge/offer/business-stats.md`. Never quote them from memory, from an old draft or from a figure written in this file. Open the tracker, compare it with business-stats.md, and if they differ tell Neil before using either.

## Word choices (Neil, 2 Nov 2026)

In anything written as Neil, say "passed" or "passed away", never "died" or "dead": "died" is too confronting. Say "craft", never "cut", for what he does to a recording: the work is craft, art and connection, and "cut" sounds forensic and clinical. This is Neil's own wording only. Never alter a client's or prospect's verbatim quote, and an editor brief may still say "cut" for a literal edit.
