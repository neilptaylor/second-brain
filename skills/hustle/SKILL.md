---
name: hustle
description: "Neil's one skill for every follow-up he owes, in two halves. SALES / LEAD GEN (prospects in the Supabase CRM, the chase ladder, LinkedIn Asking Engine DMs, calls, proposals, lapsed re-opens) and NETWORK (referrals, clients' testimonials and referral pages, PR and press, partnerships, collabs, events, old-pals replies, connectors). Runs a cross-source sweep of Supabase, Gmail, Trello and Calendar, then returns who needs what, what stage they are at and a draft. Invoke with 'hustle' or '/follow-ups'. Also use for 'who's due', 'run the pipeline', 'follow-ups today', 'what's outstanding', 'cleanse the list', 'who's gone quiet', 'what do I send', 'chase [name]', 'nudge', 'park it', 'go/no-go', 're-open [lead]', 'referral ask', 'thank you email', 'welcome email for [new client]', 'WhatsApp voice note for', 'LinkedIn outreach', 'today's five', 'PR chase', 'pitch [journalist/outlet]', 'events I should apply to', 'chase [organiser]', or any DM, pitch or press message. Replaces the old follow-up and sales-hustle skills."
---
<!-- v2.23 — 2026-12-09: evening sync step 3b clears the Kit tag "Sales: No-show" for anyone who rebooked or replied, so the no-show chase (automation 2416992) stops without Neil (Neil: "i need a way to break it if they reply"). -->
<!-- v2.22 — 2026-12-01: the evening sync ends by writing the next morning's brief as a "Tomorrow" card on Lead Gen (answer first, send tomorrow, calls tomorrow, tidy, last night), replacing the 7am morning brief (Neil: "nothing happens between those hours and i'm more likely to have mac on at 6pm"). -->
<!-- v2.21 — 2026-12-01: evening sync, a 6pm daily unattended run (task hustle-evening-sync, or "evening sync") that reads the last 2 days of Gmail and updates Supabase, the dashboard, cards and PR rows, drafts replies, and puts every question on one card for the morning (Neil: "spending more time on generating, chasing leads, vs updating status"). -->
<!-- v2.20 — 2026-11-30: every run reads the inbox and acts on it unasked: PR threads update pr_conversations (the dashboard PR box) and their cards, replies get drafted, stale Gmail drafts are listed. Neil: "review my inbox and clean up dashboard, trello cards, draft new messages, instead of me telling you". -->
<!-- v2.19 — 2026-11-30: bank screenshots go to weekly_snapshots as cash in bank; "X is lapsed" closes the deal, action and card with no exit message; when Neil has moved a card to Done This Week, the next step gets a new card (Neil). -->
<!-- v2.18 — 2026-11-30: sweep starts the Calendar step with private.calls_awaiting_outcome, Calendly bookings also go to log_call_booking, sales.md no longer ticks held flags for booked calls (Neil). -->
<!-- v2.17 — 2026-11-30: held calls are logged through private.log_call_done into the calls log (the dashboard's source for discovery and sales counts); Won means the deposit is collected, a yes alone is agreed; after a call Neil uses /call-done (Neil). -->
<!-- v2.16 — 2026-11-25: any draft that carries a tracked link shows the full URL inline, never a tracker row reference like "[S18]"; a link the person can't see gets replaced by one grabbed by hand (Neil, Zoe). -->
<!-- v2.15 — 2026-11-18: every run and every named person starts with a Gmail Sent sweep (last 3 days); sent emails are logged to Supabase, Trello and the PR tracker automatically, the sent text beats the draft, Neil is never asked whether an email went (Neil). -->
<!-- v2.14 — 2026-11-17: journalist call briefs go in PR Outreach/<journalist name>/ as a Google Doc; check the live site before stating what a case study shows publicly (network.md, PR and press). (Neil) -->
<!-- v2.13 — 2026-11-14: stage names mean booked, not held; discovery and sales call held, won and lost each write their flag and date to deals so the dashboard Sales conversion table stays current (Neil). -->
<!-- v2.12 — 2026-11-14: every LinkedIn or WhatsApp screenshot or paste Neil shares is logged verbatim against the contact (touches.body), and contact_conversation is read before any draft. Deals on a campaign with no send date stay off the roster. (Neil) -->
<!-- v2.11 — 2026-11-14: the sweep starts from the Supabase view hustle_roster (every open action plus every live deal), never from the Lead Gen list; actions.checked_on marks a draft rebuilt from source; cards are TLDR (Last / Next / Draft, blank line between, channel in the title); "look only" mode. Neil, after the 14 Nov run missed Lex Scott, Sam Compagnoni, Keith Smith and the cold leads. -->
<!-- v2.10 — 2026-11-14: Google Doc step dropped, Lead Gen list and Supabase are the record. Channel is settled before any draft (email preferred where the person already uses it, LinkedIn and WhatsApp drafted on the card). (Neil) -->
<!-- v2.9 — 2026-11-14: Supabase (project qzyriepsoxfcnziydobk) is the long list and the record; hustle reads lead_gen_due and deals_without_action and writes touches, actions and deal stage on every "sent". Airtable is read-only backup until cut-over. The Google Doc step stays until Neil says yes to dropping it. -->
<!-- v2.8 — 2026-11-14: cards built outside a hustle run (from old hustle files or Airtable) are checked against Gmail first on the next run before any draft is sent (Neil). -->
<!-- v2.7 — 2026-11-14: Sales cards due within 7 days live in the new "Lead Gen" list on the M&MOM board (the board no longer has a "This Week" list). Search before creating, move rather than duplicate. Supabase read/write and dropping the Google Doc step are staged, not live (CRM build, see scratch/crm-supabase-2026-11-14/). -->
<!-- v2.6 — 2026-11-09: every run ends with the hustle list saved as a Google Doc in the Drive folder 00 Hustle, link in the closing message (Neil). -->
<!-- v2.5 — 2026-11-06: every drafted message gets its follow-up drafted too, in Gmail drafts, with a send date (Neil). -->
<!-- v2.4 — 2026-11-06: re-opening a lead who stalled on price: acknowledge the gap, quote her price in her words, offer a smaller shape not a cheaper one, never say "objection" (Neil, Joanna Hinvest). -->
<!-- v2.3 — 2026-11-04: Snapshot copy must read knowledge/voice/VOC_Snapshot.md first (Neil). -->
<!-- v2.2 — 2026-11-02: added the track-record numbers rule (families, hours, countries come from the tracker, never memory). -->
<!-- v2.1, 2026-10-28: cards live on the M&MOM board (This Week / Backlog), not the Inbox; Airtable gets Last Action, Last Action date, Next Action Date, Next Line every run. Neil: "i can't see them. make updates in to airtable". -->
<!-- v2.0, 2026-10-28: one open Trello card per live person, Last contact rebuilt from Gmail/screengrabs every sweep, morning queue first, Last Action written back to Airtable. Neil: missed chases on Dougie and Petts (London Welsh) because Airtable showed no last contact or next date. -->
<!-- v1.1, 2026-10-21: sweep step 3 now checks Gmail Sent before asking whether a Trello card went. Neil: "Dont ask me on katy evans, check gmail!!" -->
<!-- v1.0, 2026-10-19: follow-up v4.9 and sales-hustle v3.3 merged into one skill, split Sales / Lead Gen and Network. Neil: the two overlapped and handed off to each other, so he wants one entry point, "hustle". Old files kept in docs/retired-skills/. Rule history lives in the dated notes inside sales.md, network.md and voice-rules.md and in knowledge/lessons.md. -->

# Hustle

Neil's problem is never wording. It is knowing who is owed what, deciding how hard to push, and worrying what people think. This skill takes that out of his head. The count and the dates decide, not his mood. Every message must pass one test: would Neil send this to an old friend he happens to be in business with?

Neil says "hustle". He never names a person, pastes a thread or asks "who else?". Reacting only to the names he gives you is the failure this skill exists to prevent.

| Half | Who | Rules |
|---|---|---|
| **Sales / Lead Gen** | Prospects, anyone who could buy: the CRM roster, Asking Engine DMs, warm comments, lapsed leads | `sales.md`. A fixed ladder, a rung brief per message, Airtable plus Trello close-out. |
| **Network** | People who help or refer: referrals, client testimonials and refer pages, PR and press, partnerships, collabs, events, old pals, connectors | `network.md`. No ladder. Each gets a next step, an owner and a date. |

If someone is both (a friend who is also a lead), they are Sales until they say no, then Network.

## Read first, every run

1. `voice-rules.md` in this folder, and `knowledge/voice/VOICE_PROFILE_Neil_Taylor.md` in full, never a summary. Load `voice-check` before drafting a word.
2. `knowledge/offer/follow-up-playbook.md`: the play for each Airtable Situation and the friends-versus-leads table.
3. `knowledge/lessons.md`. Do not repeat a logged mistake.
4. `knowledge/offer/pricing.md` before any number goes near a message. A skill never holds a price.
5. Sales only: `knowledge/voice/VOC_Intelligence_System.md`, and the prospect's own words. Sales call transcripts are in `/Users/neiltayloradmin/Library/CloudStorage/GoogleDrive-neil@meandmyoldman.co.uk/Shared drives/Systems/03 Sale/02 Sales Call/` (folders `YYYYMMDD FirstName LastName`, fuzzy match, most recent). Email threads via Gmail. WhatsApp is never connected, so Neil pastes screenshots.

If history can't be found, say so and ask Neil. Never invent it.

## The chase queue (the one rule, v2.0)

Supabase is the long list and the record (since 14 Nov 2026). Trello is the queue Neil opens every morning. Airtable is the frozen backup until Neil sets a cut-over date: read it only to look something up, never write to it. Rows go stale when nothing writes to them, so the skill never trusts a stored date alone (Dougie Douglas and Jonathan Pettermides, London Welsh, Oct 2026: owed chases, invisible because nobody could see the last contact).

**Supabase** (connector, project `qzyriepsoxfcnziydobk`, MMOM, London). Read and write with `execute_sql`, never `apply_migration` (that is for table changes). Tables: `contacts`, `deals`, `touches`, `actions`. Views: **`hustle_roster`** (the starting point: every open action plus every live deal with no action, one row per person, with the last touch and the flags `action_missing`, `card_missing`, `unchecked`, `email_missing`, and a `bucket` of due / this week / later / no next step), `lead_gen_due` (open actions due within 7 days, overdue first) and `deals_without_action` (live leads with no next step). One open action per contact is enforced by the database. Look people up by `first_name`, `last_name`, `email` and `other_emails`, with `ilike` so trailing spaces and case don't hide anyone; `needs_review` says when Airtable had the names swapped.

**Every live prospect and live network contact has exactly one open card on the M&MOM board** (https://trello.com/b/xCJOiLq7/mmom). Sales / Lead Gen cards due within 7 days (and every overdue one) go in the list **"Lead Gen"**, the first list on the board. Later ones go in "Backlog" and move to Lead Gen when they come within 7 days. Network cards stay in "Planned" or "Backlog". Never the Trello Inbox, Neil doesn't look there. Create straight on the list with trelloWriteCard, label "Lead Gen & Sales". Before creating, search the board for the person's name (first name, surname, nickname) and move an existing card rather than make a second. Never zero, never two.

- Name: `<Person> · <next step> · <channel>` e.g. `Mark Douglas · chase 2 · email`. The channel is always in the title.
- Due: the next action date, 9am UK. Overdue cards are the morning list.
- Description is TLDR: three short lines with a blank line between each, nothing else (Neil, 14 Nov 2026: "The cards are TLDR. Cut words. put line spacing between them as i can't read it/dont read it"):

  `Last: 13 Nov, email, he replied: wants dates after Christmas`

  `Next: offer two January call slots`

  `Draft: <the message, or the Gmail draft link>`

  Cut every word that is not a fact or the message. No Stage, Source or Supabase id lines: the card id is stored in Supabase, the source goes as a link inside `Last`.

**Every sweep rebuilds "Last contact" from the source, not from Airtable:**
- Email: search Gmail by the person's address and name. The newest message wins. If they spoke last and Neil hasn't replied, the card is due today.
- LinkedIn or WhatsApp: cannot be read. If the card's last contact is LinkedIn/WhatsApp and older than its due date, ask Neil in one batched line: "Screengrab the latest for: X, Y, Z." Update the card from the screenshots.
- Calls: Fathom and Calendar.

**A draft is unchecked until it is rebuilt from the source.** `actions.checked_on` is the date the next step and draft were last rebuilt from Gmail, a screengrab or Fathom. `hustle_roster.unchecked` is true when it is empty or older than the last touch. Unchecked rows are checked first on every run, before any new drafting: search Gmail by the person's address, rebuild `Last`, rewrite or drop the draft if the thread has moved on, then set `checked_on = current_date`. Never let Neil send a draft from an unchecked row (the 17 cards built from old hustle files and Airtable on 14 Nov 2026 were stale before the run started: seven contradicted Gmail).

**Gaps get fixed on the run, no asking:** every `hustle_roster` row with `action_missing` gets an open action and a card (draft written from the last contact). Every row with `card_missing` gets a card the same run (Lead Gen if due within 7 days or overdue, Backlog if later), and the card id is written back. The exception is a batch of old leads with no touch in 60 days: list them as names only, grouped, and get Neil's chase, keep or lapse call per group before carding any (the cold Airtable leads, 14 Nov 2026). A card for someone who has bought, said no or gone to Network is closed with a one-line comment, and their action is set `done` and the deal `stage` changed. Supabase is written every run, so the long list stops drifting. Airtable is not written.

**Campaign pushes** (London Welsh, an event list, a referral batch): every person contacted in the push gets a card the day they are contacted, labelled with the campaign name, so the push can be read as one list in Trello.

## The morning 10 minutes

When run as part of `morning` or with "hustle", the answer opens with the queue only:

`Due today / overdue | Last contact | Draft ready?`

One line per card, oldest first, each draft below it. Then the screengrab ask, if any. Then the rest of the output below. Neil reads, sends, says "sent".

## The sweep (what "hustle" runs)

Run all of this before saying a word. Then answer once: who, what stage, what they need, a draft.

1. **Supabase, `hustle_roster` first, always.** Start from `select * from hustle_roster order by bucket, due_on`, never from the Lead Gen list or any one Trello list: the 14 Nov 2026 run swept Lead Gen only and missed Lex Scott (card in Backlog), Sam Compagnoni and Keith Smith (actions with no card) and every cold lead. Then reconcile Trello to it: every row has exactly one card, every Lead Gen card matches a row. A card with no row is a lead missing from Supabase: add them. Then the whole live roster (every deal not won, lost, lapsed or closed, never a due-date filter, see `sales.md` "The daily run"). Search by surname, first name, nickname and every email, and expect odd rows: "Brownie" is James Brown, Petts is Jonathan Pettermerides, Wiggy is Owain Walbyoff. A search that returns nothing is not "not in the CRM": try the other keys, then Airtable (base `apprk3RUXdvZNJ8TF`, table `Full CRM`) read-only, then ask.
2. **Gmail, Sent first, then inbound.** Search `in:sent newer_than:3d` before anything else. Every email Neil actually sent (he edits drafts, and sends without saying) is logged as a `touches` row with `source_ref 'gmail:<message id>'`, closes or moves the open action, updates the Trello card, and for a journalist updates the PR tracker row. The sent text beats the draft. Then inbound.
   Inbound: Threads from the last 14 days where someone else spoke last and Neil has not replied. These sit unnoticed: friend replies to the old-pals email, a family saying "ok to publish", clients sending edited quotes, bumps ("just bumping this up"). Then Neil's sent mail with no reply, to count touches. Calendly confirmations arrive from notifications@calendly.com as "New Event", "Updated" or "Canceled". Log what the sweep finds in Supabase as it goes: a reply from a lead is a `touches` row with `direction 'in'` and `source_ref 'gmail:<message id>'` (skip if that ref exists); a Calendly booking or reschedule is `select private.log_lead(p_event => 'discovery_booked', ...)` and then `select private.log_call_booking(...)`, the same calls the discovery logger makes, so a booking the logger missed is caught here (Making It Happen bookings: `log_call_booking` with type sales only).
3. **Trello.** Read the board once with `trelloReadCard` `list_by_board`, save the output to a file in the scratchpad and filter it with `jq` by list name (it runs to 280,000 characters, never read it inline). The M&MOM board lists Lead Gen, Planned and In Progress (each card carries its drafted message and a due date). A card that is due or overdue is the next step already written. Before asking Neil whether it went, check Gmail (Sent) for the message. Gmail threads, replies and Sent mail are answerable without him. Only ask, in one batched line, about WhatsApp, LinkedIn and calls, which cannot be read. Asking about something Gmail could have told you is the failure (Katy Evans, 21 Oct 2026).
4. **Calendar and Calendly.** Run `select * from private.calls_awaiting_outcome` first: calls whose time has passed with no `/call-done` and no Fathom recording. Add each one to the batched line ("Dedman, sales call Mon 30 Nov: held? outcome?") and log the answer through the `call-done` flow. Then check booked calls against reality. A call the guest declined or moved is stale. Flag it and fix the row. Propose real times from the diary, never bracketed placeholders.
5. **The other trackers**, for Network: the PR sheet "MMOM PR Outreach Master v2" (rows with Next Action today or earlier, P1 first), the Events sheet "Speaking Priorities: Mass Awareness" (Tier P1 Now with nothing actioned or stalled, by Score), and the Asking Engine sheet for the next five unsent rows.
6. **Fathom and Drive** for held calls, and `scratch/` for drafts already written.
7. **WhatsApp, LinkedIn and voice notes cannot be read.** Use the person's `contact_conversation` rows (verbatim `body` where Neil has shared the exchange) and anything Neil has said or pasted this session. Ask once, in one batched list, never person by person. Say plainly which rows rest on that.

## Output

**"Look only"** (or "no drafts"): run the whole sweep from `hustle_roster`, fix cards and Supabase to match Gmail, set `checked_on`, and show the list. No drafts, no Gmail drafts, no sends. Neil gives a decision per person; write those, then stop.

One table per half, then the drafts. No preamble.

`Who | Relationship | Channel | Stage and days since | What they need | Due`

Order inside each half: due today and overdue, then waiting on them, then dated ("no action until [date]"), then nurture and lapsed as names only. Every person is in the table. A person with nothing due is listed as "no action until [date]", never left out. Anyone Neil names mid-run goes into the same table.

**Every screenshot or paste gets logged, the same turn** (Neil, 14 Nov 2026: "if i ever share a screenshot or copy and paste of messages from LI or Whatsapp - i need these to be logged against that contact, so suggested responses are personalised and in-tune with previous conversations"). Whenever Neil shares LinkedIn or WhatsApp messages, in a hustle run or any other task, before anything else:
1. Match the person in Supabase (name, nickname, phone). If it is not clear who it is, ask.
2. Insert one `touches` row for the exchange: `channel` linkedin or whatsapp, `direction` from who spoke last, `occurred_on` the date of the last message (from the screenshot; if none shows, today and say so), `summary` one line, `body` the messages word for word with speaker and time on each line (`Jimmy, 6 Oct 19:20: ...`), `source_ref 'paste:<date>:<surname>'` or `'screengrab:<date>:<surname>'`, `created_by 'neil paste'`. Transcribe screenshots exactly, never paraphrase, never fix their spelling.
3. Skip lines already in an earlier `body` for that person, so a screenshot that overlaps the last one adds only the new messages.
4. Set the open action's `checked_on` to today, since the card has just been checked against the source.

**Before drafting to anyone, read their conversation:** `select occurred_on, channel, direction, summary, body from contact_conversation where contact_id = '<id>' limit 10`. The draft answers what they last said, uses their words and the names they use, keeps any promise Neil made ("I'll touch base in Jan"), and never repeats an ask they have already answered.

**Campaign deals** (a `campaigns` row with no `starts_on`) stay off `hustle_roster` and `deals_without_action`: the campaign's one card is the reminder. When Neil picks a send date, set `starts_on`, and every deal on it gets its own action and card that run.

**Channel first, before a word is drafted** (Neil, 14 Nov 2026). For each person, settle which channel the next message goes on: the channel of the last two-way exchange (newest `touches` row with `direction 'in'`, the Gmail thread, or what Neil says), then the card's channel. Email is preferred when the person already talks to Neil by email, because Claude can draft it in the thread and pre-draft the follow-up with its send date. If the conversation lives on LinkedIn or WhatsApp, the message goes there: never move someone to email just because it is easier for Claude. If the channel is unclear, ask in the batched screengrab line, do not guess. Then draft for that channel:
- Email: Gmail draft in the existing thread, follow-up drafted in the same turn with its send date. Schedule-sending only after Neil says yes to that exact text.
- LinkedIn: draft in the card. When LinkedIn drafting through Chrome is live, put it in the LinkedIn message box for Neil to press send.
- WhatsApp: draft in the card, with the due date as the reminder. Neil sends by hand.

**Tracked links go in the draft as the real URL** (Neil, 25 Nov 2026: "I couldn't see Zoe's UTM so went in and grabbed one"). When a draft carries a site link, paste the full tracked URL into the draft text on the card, in Supabase and in chat, and log the row in the UTM tracker the same turn. Never write a tracker reference ("[S18]", "link in the tracker") in place of the link. If Neil then uses a different link, rewrite the tracker row to match what actually went out.

Draft every message that is due today or overdue, grouped by channel, in the friend or lead voice, with two alternative openers on the main ones. Where a draft already exists (Trello card, Gmail draft, `scratch/`), point at it and do not rewrite it. Save drafts as `.md`, never leave one only in chat.

No Google Doc. The Lead Gen list on the M&MOM board and Supabase are the record (v2.10, Neil: "this new system blows it out the water").

End Sales with the reconciliation line, counted from Supabase `deals`: "N deals = LIVE a + NURTURE b + LAPSED c + closed d". A miss shows up as a sum that doesn't add. End with the data fixes found (duplicate rows, stale call times, obsolete reminders) as a list, and do them only when Neil says.

## When Neil says "sent" or "actioned"

Log the touch and write the NEXT step, dated: touch 2 three to four days later, the fork four to five. If the channel is Gmail, create it as a Gmail draft in the same thread straight away. Update that person's one open M&MOM board card (never a second card): new name for the next step, due 9am UK on that date, `Last contact` set to today's send, the new draft, the Gmail draft link if any. Neil picks it up on the day, reviews and sends. Claude never sends. Trello is the reminder, Supabase is the record. In one `execute_sql` call, inside `begin; ... commit;`:

1. Insert a `touches` row: `contact_id`, `deal_id`, `occurred_on` today, `channel`, `direction 'out'`, a one-line `summary` of what went, `source_ref` (Gmail thread id, or "screengrab D Mon"), `created_by 'hustle'`.
2. Close the open action: `status 'done'`, `completed_on` today, and `trello_card_id = null` (the column is unique, so the new action cannot take the card until the old one lets it go).
3. Insert the next action: `due_on`, `channel`, `title` (the next step), `draft`, `gmail_draft_id` if any, `checked_on` today, and the same `trello_card_id` as the card being updated.

`channel` and `direction` are Postgres enums: write `'email'::text::channel` and `'out'::text::direction`, not bare text. Search Gmail by the person's email address, never by surname alone ("Gregory" found an unrelated Adrian Gregory). If `email_missing`, search the full name in quotes, and when the address turns up, write it to `contacts.email`.
4. If the lead moved (call booked, proposal sent, won, lost, parked), update `deals.stage`, and the date field that goes with it (`discovery_on`, `sales_call_on`, `won_on`, `lost_on`).
   The dashboard's Sales conversion table reads straight from `deals`, so these writes are the conversion data. Stage names: `discovery` means a discovery call is booked, `sales_call` means a sales call is booked (shown as "Discovery (booked)" and "Sales call (booked)"). When a call has been held, set the flag and the date: discovery held, `discovery_call = true` and `discovery_on`; sales call held, `sales_call = true` and `sales_call_on`. Won: `stage = 'won'`, `won_on` (the payment date), `value_pence`. Lost: `stage = 'lost'`, `lost_on`, `lost_reason`. Do this the moment Neil says a call finished or a lead is lost, without being asked.
   **Since 30 Nov 2026 a held call is logged through the calls log, not by hand:** `select private.log_call_done(p_deal, p_type, p_held_on, p_outcome, p_next_step, ...)` (see the `call-done` skill). It sets the flags and dates above through a trigger, and the dashboard counts calls from `calls`. A sales call is any call where Neil shared price and the full approach. Won means the deposit is collected (`won_on` = date paid). A yes with no deposit is outcome `agreed` (`deals.agreed_on`), shown on the dashboard as awaiting deposit. When Neil says a call has finished, run the `call-done` flow.

Never write Airtable.

Every parked Sales lead also gets a Google Calendar reminder at 9am on its date, with the drafted message in the description.

## Cash, lapses and done cards (Neil, 30 Nov 2026)

- **Bank screenshots are cash in bank.** When Neil shares Revolut (or any bank) balances, add them up and write this week's Monday row in `weekly_snapshots`: `cash_in_bank_pence`, and in `extra` the source and each account (`cash_source`, `main_gbp_pence`, `savings_pence`). Upsert on `week_start`, never overwrite another week. The dashboard's top tile reads the newest row and says where it came from. Xero's bank feed has shown the same figure for weeks at a time, so his screenshot beats it.
- **"X is lapsed" means do it, now, no exit message.** In one transaction: log any shared messages verbatim first, set `deals.stage = 'lapsed'`, `contacts.temperature = 'Lapsed'`, close the open action (`status 'done'`, `trello_card_id = null`), and move the card to "Done This Week" with a one-line comment ("Lapsed 30 Nov (Neil). No exit message."). Only draft an exit message if Neil asks for one. They go on the 4 to 6 week drip from then.
- **Cards Neil has moved to Done This Week stay there.** It means he has acted on them. The next step gets a new card on Lead Gen (or Backlog), labelled "Lead Gen & Sales", and the new card id goes on the new action. Still one open card per person.

## The inbox does the telling (Neil, 30 Nov 2026)

Neil should never have to say "X replied" or "I emailed Y". Every run, and whenever Neil mentions any person, Gmail decides first:

1. **Every thread with a reply or a send in the last 3 days gets acted on, no asking.** Sales leads: touches, action, card (see the sweep). Journalists and PR (any "What was Dad like?" thread, any address in `pr_conversations` or the PR tracker): update that `pr_conversations` row (`status`, `last_on`, `last_note` in one line, `next_step`, `next_on`, `gmail_draft_url`), so the dashboard PR box is current, and the person's card. A journalist who passes is `status 'Parked'` with the date they gave (Mother's Day, the new year), never deleted. Someone new who is helping with press (Poppy Begum) gets a row too.
2. **A reply means a draft.** They spoke last: draft Neil's answer in the thread the same run, and if the next touch has a date, draft that one too with a `[SEND <date>]` line at the top and put the date on the card. A card whose `Draft:` points at a Gmail draft must have that draft: check `list_drafts`, and write it if it is missing (Laura Honey's card pointed at a draft that did not exist).
3. **Things Neil tells you in passing ("Poppy is asking Aimee tomorrow", "Sarah doesn't want to be the central story")** go on the card and the row straight away, and change any other draft they touch (Sarah's answer changes Katherine's and Sadie's next messages).
4. **Stale drafts get listed, never left.** Gmail drafts older than 5 days that were never sent: one line each at the end of the run (who, how old, send or bin). Drafts for someone now lapsed, lost or closed are flagged for deletion. Claude never deletes a draft without Neil's yes.
5. **Cards Neil marked complete or moved to Done This Week** are not reopened. The next step gets a new card.

## Evening sync, 6pm daily (Neil, 1 Dec 2026)

Neil's goal: the CRM updates itself, so his time goes on generating and chasing leads, not on telling Claude who replied. The scheduled task `hustle-evening-sync` runs this every day at 18:00, and Neil can run it any time with "evening sync" or "sync the CRM". It is the bookkeeping half of hustle only. Nobody is there to answer, so it never stops to ask: every question goes on the Tomorrow card and is answered in the morning.

**Window:** Gmail `newer_than:2d`, so a night the Mac was off is caught the next evening. Dedupe on `touches.source_ref = 'gmail:<message id>'`, so a second run in a day writes nothing twice.

Run in this order, writing as it goes:

1. **Sent.** Every email Neil sent in the window: `touches` row (`direction 'out'`), close or move the open action, rename and re-date the one card, update `pr_conversations` for a journalist. The sent text beats the draft (see "When Neil says sent").
2. **Inbound.** Every thread where someone else spoke last: `touches` row (`direction 'in'`), action due today, card moved to Lead Gen and its `Last:` line rewritten, a reply drafted in the thread (Gmail draft, never sent) with `gmail_draft_id` on the action. Journalists and PR update `pr_conversations` instead of a deal. Someone new showing interest is logged with `private.log_lead`, Lead Source left null and named on the Tomorrow card.
3. **Calendly.** New, moved and cancelled bookings in the window through `log_lead` and `log_call_booking`, the same calls the discovery logger makes (it dedupes, so double logging is safe).
3b. **No-show chase.** For everyone holding the Kit tag `Sales: No-show` (`list_subscribers_for_tag`, tag 27074048): if Calendly shows a new booking for them, or Gmail shows a reply since the tag went on, remove the tag with `remove_tag_from_subscriber` (this stops the Day 2 and Day 6 emails; it is the one Kit write the sync makes) and log the touch. Name them in the Tomorrow card under `Answer first:` ("X replied or rebooked, taken out of the no-show chase"). Skill `no-show` owns the rest.
4. **Stage moves Gmail proves.** A deposit receipt or Stripe payment email means won (`won_on` = paid date); a "no thanks" means lost with `lost_reason` in their words; a proposal Neil sent means `stage 'proposal'`. Anything less clear goes on the Tomorrow card, never guessed.
5. **Roster gaps.** `select * from hustle_roster`: every `action_missing` gets an action, every `card_missing` a card, every `unchecked` row rebuilt from Gmail and `checked_on` set. The 60-day-cold batch rule still holds: names only on the Tomorrow card.
6. **Trello tidy.** Cards due within 7 days move to Lead Gen, later ones to Backlog. A card with no Supabase row gets one. Cards in Done This Week are left alone.
7. **Tomorrow card (the morning brief, built the night before).** One card at the top of Lead Gen, `Tomorrow · <D Mon of the next day>`, due 8am that day, label "Lead Gen & Sales". If yesterday's Tomorrow card is still on Lead Gen, move it to Done This Week first. Nothing happens between 6pm and the morning, so the brief is written at the end of the sync, not at 7am (Neil, 1 Dec 2026). TLDR blocks, blank line between, in this order:
   - `Answer first:` calls awaiting an outcome (`private.calls_awaiting_outcome`), "screengrab the latest for: X, Y" (LinkedIn and WhatsApp cards older than their due date), new leads needing a Lead Source, stage moves it would not guess.
   - `Send tomorrow:` every action due tomorrow or overdue, oldest first, one line each: `Name · channel · draft ready / no draft`, with the Gmail draft link where there is one.
   - `Calls tomorrow:` from Google Calendar, time, name, call type, and a link to the prep (briefing doc or Sales Call folder) if one exists.
   - `Tidy:` Gmail drafts older than 5 days (send or bin), and anything that failed or a connector that was not reachable.
   - `Last night:` the counts in one line (touches logged, cards moved, drafts written, stages changed).
   If a block is empty, leave it out.
8. **Report.** Save the full version to `scratch/hustle-sync/<YYYY-MM-DD>.md`: the same blocks, one line per person touched, the reconciliation line. The card is what Neil reads, the file is the record.

**Never in the evening sync:** send, schedule-send or delete anything (emails, drafts, cards); write Airtable; reopen a card Neil moved to Done This Week; draft a first touch to a cold lead (that is the morning hustle run, with Neil there). Replies to people who wrote in are fine: they are drafts Neil reads in the morning.

## Never

- Send anything. Neil sends it.
- Answer only the names Neil gives. Sweep first.
- Leave a draft only in chat.
- Name a sales guru, framework or adviser in a message.
- Decide a lead is "too much to chase" from feel.
- Offer TARGET price to break a silence.
- Draft a fork for a lead who is moving.
- Quote an exact figure or TARGET in a message (a range, only when asked, is fine), or apologise for a number.
- Write a closing line that claims a decision the other person is making.
- Log a correction late: when Neil corrects output from this skill, log it in `knowledge/lessons.md` the same turn and edit the right file in this folder.

## Track-record numbers

Families, hours and countries come from the [Total Hours, Families & Countries tracker](https://docs.google.com/spreadsheets/d/1njqBD96T5MLP4GGAK5_PTS-dAM6wX0peIF3AWOOhZA0/edit), copied into `knowledge/offer/business-stats.md`. Never quote them from memory, from an old draft or from a figure written in this file. Open the tracker, compare it with business-stats.md, and if they differ tell Neil before using either.

## Word choices (Neil, 2 Nov 2026)

In anything written as Neil, say "passed" or "passed away", never "died" or "dead": "died" is too confronting. Say "craft", never "cut", for what he does to a recording: the work is craft, art and connection, and "cut" sounds forensic and clinical. This is Neil's own wording only. Never alter a client's or prospect's verbatim quote, and an editor brief may still say "cut" for a literal edit.

## Snapshot copy

Any copy about Snapshot (a post, email, page, slide, carousel, pitch, newsletter line, DM) starts by reading `knowledge/voice/VOC_Snapshot.md` in full. Use the guests' own words from it, verbatim and attributed, for why they did it, who it is for, the price and length feedback, and how they describe it. Never invent a Snapshot quote, and never use a guest's words in client-facing copy without Neil's yes on that quote.
