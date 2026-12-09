---
name: email
description: Universal email-writing gate for Me & My Old Man. Use this whenever Neil asks to write, draft, reply to, or send any email — a Gmail draft, a reply to a fan/prospect, a catch-up with a friend, an editor briefing/handoff, or a press/PR pitch. Loads EMAIL_VOICE_Neil_Taylor.md, identifies which of the four email sub-tones applies, and drafts in Gmail. Distinct from follow-up (which is specifically for chasing/re-engaging sales prospects) — this is the entry point for ANY email, sales-related or not.
---
<!-- 9 Dec 2026: any Kit draft is built with content_tree native blocks (get_sequence_email_schema first), never raw HTML, so Neil can edit it. Hyperlink natural words, no bare URLs. -->
<!-- v1.3 — 2026-11-06: outreach and chase emails get their follow-up drafted in the same turn (Neil). -->
<!-- v1.2 — 2026-11-04: Snapshot copy must read knowledge/voice/VOC_Snapshot.md first (Neil). -->
<!-- v1.1 — 2026-11-02: added the track-record numbers rule (families, hours, countries come from the tracker, never memory). -->
<!-- v1.0 — 2026-09-23: created. First skill to own knowledge/voice/EMAIL_VOICE_Neil_Taylor.md, built same day from three fan-reply drafts plus a scan of the prior week's sent mail. -->

# MMOM Email Skill

Every email Neil asks for, or asks Claude to draft/reply to, routes through here first.

## Step 1: Read the voice doc

Always read `knowledge/voice/EMAIL_VOICE_Neil_Taylor.md` in full before drafting. Do not work from memory of it, it gets extended over time and a stale summary will miss the latest correction.

## Step 2: Identify the sub-tone

The doc defines four registers. Pick one before writing a word:

1. **Incoming reply** — strangers, fans, podcast listeners, curious non-buying prospects who emailed first.
2. **Friend / personal** — people Neil actually knows outside MMOM ops (old colleagues, TERN alumni, school friends).
3. **Editor / ops** — Vuk, Abhi, Jodie (editor), or any production collaborator. Task-and-deliverable, brisk.
4. **Pitch / outreach** — journalists, PR, press, cold or semi-warm gatekeepers (Saga, the Independent, Telegraph, etc.).

If the recipient relationship is ambiguous, ask Neil which register applies rather than guessing. Getting this wrong (e.g. editor-brisk tone to a grieving fan, or breezy-friend tone to a journalist) is worse than pausing to check.

If the email is a sales follow-up/chase to a lapsed or active prospect specifically, hand off to `hustle` instead, that skill owns the sales-chase cadence, the network follow-ups (referrals, PR, partnerships) and their voice rules. This skill (`email`) is for everything else, plus the general "write me an email" case.

## Step 3: Draft in Gmail, never send

Create the draft via the Gmail connector. Never send on Neil's behalf, per the standing rule that drafts for clients (and everyone else) are drafts until Neil says yes to the exact text.

If the email asks for a reply or a decision, also draft the follow-up now, written as if there was no reply, as a second Gmail draft in the same thread. Name its send date (use the delay set in `hustle`'s `sales.md` or the campaign plan) and give it one new thing, never the first message again. Neil sends the first and keeps the follow-up in drafts. Not needed for replies, thank-yous or editor handoffs.

## Step 4: The mechanical last step, every single time

Before handing the draft back:
- Em-dash sweep. Zero em dashes, anywhere, no exceptions. Replace with a comma, a full stop, or a restructure.
- Check against the banned-word list in the core VOICE_PROFILE_Neil_Taylor.md (preserve, legacy, heirloom, keepsake, process, "stopped me cold" family, "gold," "sit with," etc.) — these apply in every sub-tone, including pitches.
- Confirm the sub-tone's specific patterns were followed (see the table and examples in EMAIL_VOICE_Neil_Taylor.md).

## The feedback loop

Whenever Neil rewrites or corrects an email this skill produced, that's signal for the same-turn logging rule in root CLAUDE.md:
1. Log it in `knowledge/lessons.md` immediately.
2. If the correction reveals a new pattern in one of the four sub-tones, add it to `knowledge/voice/EMAIL_VOICE_Neil_Taylor.md` in the relevant section, with the verbatim before/after where useful. Small, incremental additions are the whole point of this doc, it should keep getting more accurate.
3. Bump this file's version comment.
4. Report back in one line: which sub-tone, what changed.

## Track-record numbers

Families, hours and countries come from the [Total Hours, Families & Countries tracker](https://docs.google.com/spreadsheets/d/1njqBD96T5MLP4GGAK5_PTS-dAM6wX0peIF3AWOOhZA0/edit), copied into `knowledge/offer/business-stats.md`. Never quote them from memory, from an old draft or from a figure written in this file. Open the tracker, compare it with business-stats.md, and if they differ tell Neil before using either.

## Word choices (Neil, 2 Nov 2026)

In anything written as Neil, say "passed" or "passed away", never "died" or "dead": "died" is too confronting. Say "craft", never "cut", for what he does to a recording: the work is craft, art and connection, and "cut" sounds forensic and clinical. This is Neil's own wording only. Never alter a client's or prospect's verbatim quote, and an editor brief may still say "cut" for a literal edit.

## Snapshot copy

Any copy about Snapshot (a post, email, page, slide, carousel, pitch, newsletter line, DM) starts by reading `knowledge/voice/VOC_Snapshot.md` in full. Use the guests' own words from it, verbatim and attributed, for why they did it, who it is for, the price and length feedback, and how they describe it. Never invent a Snapshot quote, and never use a guest's words in client-facing copy without Neil's yes on that quote.
