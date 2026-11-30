---
name: call-done
description: "Neil's one line after every prospect call. '/call-done [name] [outcome] [next step]' logs the call in the Supabase calls log (discovery or sales), moves the deal, files the Fathom summary and transcript, sets up the follow-up (Trello card, Supabase action, Gmail draft plus its follow-up, booking link) through the hustle rules, and the dashboard updates from there. Use when Neil says '/call-done', 'call done', 'just finished with [name]', 'discovery done', 'sales call done', '[name] paid', '[name] said yes' or '[name] is a no'."
---
<!-- v1.0, 30 Nov 2026: built for the sales funnel tracking (Neil: "/call-done [name] + quick next step + the outcome, you then review and file transcript and set up actions from there and it talks to the /hustle skill so the dashboard updates") -->

# /call-done

Neil types one line when he comes off a discovery or sales call. You do the rest. Drafts only, never send anything.

`/call-done Dedman sales, proposal, send deck Thursday`
`/call-done Walkers discovery, sales call booked 11 Dec`
`/call-done Petts paid`

## 1. Read the line

- **Who:** match in Supabase by surname, first name, nickname and email (Brownie is James Brown, Petts is Jonathan Pettermerides, Wiggy is Owain Walbyoff). Pick the live deal. If two people could match, ask.
- **Call type:**
  - `discovery`: a first chat, no price shared.
  - `sales`: a 'Making It Happen' call, or any call where Neil shared price and the full approach.
  - `discovery_sales`: a discovery call Neil turned into a sales call on the day ("turned it into a sales call", "shared price"). It counts in both.
  - If Neil doesn't say, use the Calendly booking (Discovery Session or Friends & Warm Intros means discovery, Making It Happen means sales). If there's still no answer, ask: "Did you share price on that one?"
- **Outcome**, one of:
  - `sales_call_booked`
  - `proposal_sent` (or proposal to send)
  - `thinking` (going away to think)
  - `agreed` (said yes, deposit not in yet)
  - `won` (deposit paid)
  - `lost`
  - `nurture` (not now, keep warm)
- **Next step:** Neil's words, kept as he wrote them.
- **Date:** today, unless he names another day.

## 2. Log it (one `execute_sql` call, project `qzyriepsoxfcnziydobk`)

```
select private.log_call_done(
  p_deal => '<deal id>', p_type => '<discovery|sales|discovery_sales>', p_held_on => '<YYYY-MM-DD>',
  p_outcome => '<outcome>', p_next_step => '<Neil''s next step>', p_notes => '<one line from the Fathom summary>',
  p_fathom_url => '<fathom url or null>', p_ref => 'fathom:<recording id>' or null);
```
This marks the booked Calendly call as held (or creates the row), sets the outcome, and moves the deal: stage, `agreed_on`, `lost_on`. A trigger keeps `deals.discovery_on` and `sales_call_on` in step, so the dashboard and the hustle roster both see it.

- **Won means the deposit is in** (Neil, 30 Nov 2026). "Said yes" is `agreed`. That shows on the dashboard as "Agreed, awaiting deposit" and is not counted as a win.
- When Neil says paid, or the Sunday Xero pull finds the deposit: `update deals set stage='won', won_on='<date paid>', value_pence=<agreed price in pence> where id='<deal>'`. Check the price against `knowledge/offer/pricing.md` and the Cost Model V10 margin check before writing `value_pence`.
- **Lost:** also write `lost_reason` in Neil's words.
- **A new call booked in the same breath** ("sales call booked 11 Dec"): if Calendly has the booking, the booking logger handles it. If it was booked by hand, insert it now: `insert into calls (contact_id, deal_id, call_type, status, scheduled_at, source, source_ref) values (..., 'sales', 'booked', '<ISO time>', 'manual', 'manual:<surname>-<date>')`.

## 3. File the Fathom call

Run the `fathom-transcript-filer` steps (`workflows/scheduled-tasks/fathom-transcript-filer/SKILL.md`, steps 2 to 5) for this one call now, so you don't wait for the schedule:
- the summary Doc and the full transcript `.md` go in the client's Sales Call folder
- log the touch

Find the recording with Fathom `list_meetings` for today, matching the invitee email. If the recording isn't ready yet, say so in one line, and let the scheduled filer pick it up.

Read the transcript before step 4. The follow-up has to use what was actually said: names, the parent, the date or moment the family mentioned, what they're worried about.

## 4. Set up the next step (the hustle rules)

Load the `hustle` skill and follow "When Neil says sent or actioned" and "Channel first". In short:
- **Supabase:** close the open action, then insert the next action with its due date, channel, title and draft. Keep the same `trello_card_id`.
- **Trello:** update that person's one card on the M&MOM board. Never add a second card. Name it "I will… Done when…, by date" and give it a due date at 9am UK.
- **Email channel:** a Gmail draft in the existing thread, plus its follow-up drafted in the same thread as if there was no reply, with its send date.
- **Next meeting needed:** include the right booking link in the draft (`knowledge/systems-map.md`, Calendly links). Or, if Neil names a time, put it in the Calendar.

Load `voice-check` before drafting anything to a prospect, and read `contact_conversation` first. For `proposal_sent`, hand off to the `proposal` skill. For `won`, hand off to `new-client` / `onboarding`, as Neil asks.

## 5. Report

Two lines, no recap:
1. What was logged: "Dedman: sales call held 30 Nov, proposal. Deal at Proposal."
2. What's waiting for Neil: the draft or card link, and anything you couldn't do (Fathom not ready, no email on file).

## Never

- Count a "yes" as Won before the deposit lands.
- Send anything.
- Invent a quote, price or date that isn't in the transcript or Neil's words. If something's missing, ask.
- Write Airtable or the old Sales Conversion sheet (frozen 30 Nov 2026).
