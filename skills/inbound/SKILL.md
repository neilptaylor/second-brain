---
name: inbound
description: "Weekly scan of Neil's Gmail for inbound leads he has not spotted: someone he does not know, or knows only as a Kit subscriber, who has written in showing interest. Reads the content, not the sender list, decides who is a prospect, makes sure they are in the Supabase CRM, drafts the three-touch drip as Gmail drafts, sets a Trello card with a deadline for each touch, and sets the fork and the Lapsed decision. Use when Neil says 'inbound', 'scan my email for leads', 'any new enquiries', 'did anyone reply to the guide', 'add [name] as a prospect', or on the Thursday morning routine. Dated lead-magnet and Kit replies, LinkedIn-post enquiries, 'how much' emails, referrals and cold interest all count. hustle owns every chase after the first drip and holds the voice rules."
---
<!-- v1.3 — 2026-11-14: Supabase replaces Airtable (private.log_lead), one Lead Gen card per lead instead of an Inbox card per touch (CRM build). -->
<!-- v1.2 — 2026-11-02: added the track-record numbers rule (families, hours, countries come from the tracker, never memory). -->
<!-- v1.1 — 2026-10-16: drip builds on Neil's last sent message and what they promised next; no go/no-go fork for a lead who has never been asked anything (Sapna). v1.0 — 2026-10-15: built from the Sapna Nundloll miss (replied to the 107 Questions guide on 8 Oct about rebuilding things with her parents and sisters; Kit had made an Airtable row, Neil's reply carried no ask, nothing was ever scheduled). Best of the small-business lead-triage skill folded in: rank by signal, say plainly when the signal is flat, drafts never sent, nothing changed without a yes. -->

# Inbound

A lead is anyone who writes in, or replies, and shows interest in what Neil does. The test is reading what they said. Not whether they are in a CRM, not the subject line.

## Read first, every run

1. `knowledge/offer/follow-up-playbook.md` (the ladder).
2. `knowledge/voice/VOICE_PROFILE_Neil_Taylor.md` in full, and `knowledge/lessons.md`. Load `voice-check` before drafting a word.
3. `knowledge/offer/pricing.md` only if they asked "how much". Then the range rule in the playbook applies.

## 1. Scan

Gmail, last 7 days (8 on the Thursday run, so nothing falls between weeks), both directions. Search inbox excluding promotions, social and updates, then check the Kit "Your guide" replies and any thread with a Kit or Calendly sender separately. Also look at threads Neil has sent a reply to that carry no question or next step. That is the Sapna shape: he answered, she was never asked anything.

Skip without comment: current clients and their families, editors, suppliers, the UK Audio Network list, calendar acceptances, newsletters, anyone already on the live ladder with a dated next step.

## 2. Decide: prospect or not

Read each candidate thread and sort into one of four buckets.

- **Prospect.** A person Neil does not already work with who has said something about their own situation or asked a question about the service, the price, the process or a call. Strong signals, in order: asked for a call or a price; named a parent, sibling or family situation in their own words; replied to a lead magnet or newsletter with anything personal; thanked Neil and said it sounds like what they need. Weak signals: "great idea", a one-line thank-you, an out-of-office.
- **Warm, not yet a lead.** Friendly, no family situation, no ask. One human reply with a real question (see the DM rules in `hustle`, `sales.md`), no ladder.
- **Not a lead.** Press, vendors, peers, spam. List by name in one line.
- **Already handled.** In Supabase with an open dated action. One line, nothing to do.

Rank the prospects by signal strength, strongest first. If every prospect has the same weak signal and there is nothing to separate them, say so plainly and order by date received. Never present a ranking that the evidence does not support.

## 3. For each prospect, same turn

1. **Supabase** (connector, project `qzyriepsoxfcnziydobk`, `execute_sql`). Search `contacts` by email, `other_emails` and surname first. Then log them with one call, which finds or creates the contact, opens an in_discussion deal and logs the touch without duplicates:
   `select private.log_lead(p_event => 'inbound', p_email => '<email>', p_first => '<first>', p_last => '<last>', p_phone => '<phone or null>', p_lead_source => null, p_note => '<their own words, short>', p_summary => 'Wrote in: <one line>', p_source_ref => 'gmail:<message id>');`
   Leave `lead_source` null and ask Neil for it in one line, never pick one. Then set `contacts.lead_status` to Engaged and `knows_me` if known, and insert the one open `actions` row for touch 1 (`due_on`, `channel`, `title`, `draft`, `gmail_draft_id`). Never create a duplicate. Airtable is a frozen backup: do not write to it.
2. **Temperature line before any draft.** Moving or stalled, who they are to Neil, what they said in their words, the real next step. Show it in the output.
3. **Drip as three Gmail drafts**, replies in the existing thread where there is one. Voice and rung briefs are in `hustle` (`sales.md` and `voice-rules.md`). Read Neil's last sent message in the thread first and write the drip as its continuation: if he said "let me know how you get on", touch 1 asks how they got on; if he promised more resources or his story, touch 2 delivers it. Touch 1 within 1 to 2 days (one question that follows from what he said, a 20-minute chat offered with two real times from Google Calendar in their timezone plus the Calendly link as backup). Touch 2 three to four days later (one new thing, never a re-send). Touch 3 four to five days after that: a soft close that asks how it went and ends on the diary link. No go/no-go fork and no "I've nudged" line for a lead who has been asked nothing yet or who raised something tender. The hard fork is for leads who have already had a call or a proposal. Never invent a family story or reuse a client's without consent.
4. **One Trello card per lead** on the M&MOM board, list "Lead Gen", label "Lead Gen & Sales", due 9am UK on the touch 1 date, named "<Lead> · touch 1 · <channel>". Description in the hustle order (Last contact, Stage, Draft with the Gmail draft link, Supabase contact id), plus the dates for touches 2 and 3, each "only if no reply". Write the card id to the action's `trello_card_id`. hustle moves the same card on to touch 2 and 3; never a card per touch, never the Trello Inbox.
5. **The decision.** When the soft close has gone and there is no booking after about two weeks, the row goes to Temp Lapsed and into the no-ask drip. A reply or a booking at any point cancels the remaining touches: Neil tells Claude, Claude archives the card, deletes the unsent drafts and moves the deal to the right stage.

A lead who asks "how much" gets the per-parent range in the message, exact figure on the call. A lead whose email suggests a difficult family situation (estrangement, illness, bereavement) gets a softening aside from Neil before the question, and no lead magnet.

## 4. Output

One table, nothing before it: Lead | How they came in | What they said (their words) | Signal | Supabase | Drafts and card. Below it, prospects ranked with one line of talking point each. Then "Not leads" and "Already handled" as single lines. Then the touch 1 draft text for each new prospect and two alternative opening lines. If there is nothing new, say "No new inbound this week" and list what was checked.

## Gates

- Claude never sends. Drafts and cards only.
- Never change a lead's stage to Won or Lost, and never mark Lapsed, without Neil's yes (the fork-then-two-weeks rule is the exception, and still only proposed).
- Never create a calendar event for a lead without a yes.
- If the Gmail or Supabase connector is not authorised in the session, say so and stop, do not guess.
- Log any correction in `knowledge/lessons.md` the same turn and edit this file, bump the version comment.

## Track-record numbers

Families, hours and countries come from the [Total Hours, Families & Countries tracker](https://docs.google.com/spreadsheets/d/1njqBD96T5MLP4GGAK5_PTS-dAM6wX0peIF3AWOOhZA0/edit), copied into `knowledge/offer/business-stats.md`. Never quote them from memory, from an old draft or from a figure written in this file. Open the tracker, compare it with business-stats.md, and if they differ tell Neil before using either.

## Word choices (Neil, 2 Nov 2026)

In anything written as Neil, say "passed" or "passed away", never "died" or "dead": "died" is too confronting. Say "craft", never "cut", for what he does to a recording: the work is craft, art and connection, and "cut" sounds forensic and clinical. This is Neil's own wording only. Never alter a client's or prospect's verbatim quote, and an editor brief may still say "cut" for a literal edit.
