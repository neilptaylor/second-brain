# 2. The Drift v4.1: Data and Plan (live 7 Dec 2026)

Replaces "The Drift v3" doc. The emails are in doc 4, the tags and drips in doc 3, the Lovable copy in doc 5. Every decision and change is logged at the bottom.

## 0. Status: live in Kit since Mon 7 Dec

**Live now:**

- The Welcome and D1 to D6 are published. D1 to D6 send Monday to Friday, 9am Madrid.
- Both v3 automations are on: Entry (lead magnets into the Welcome) and Welcome + Drift + Exit tags.
- The Welcome links go to /my-story with UTMs. The /mystory links were 404s, caught before go-live.
- D5 has no video placeholder. D5 and D6 skip the booking ask for anyone tagged Heat: Booked.
- The kit-booked function is live in Supabase. It tags Heat: Booked when /booked sends it an email.

**Old automations:**

- 107Q (1942366) and Playbook (2064123) no longer take new people. Their 107Q and Playbook triggers now point at a tag nobody gets, "ZZ Retired trigger (never apply)". The 98 people already in them finish as normal.
- Still on: 10Q (1928234) and FOMO LP (1763635). Their forms aren't in the new Entry automation yet, so switching them off would leave new 10Q and LP sign-ups with nothing.
- Still on: the tag housekeeping pair (2070159, 2070161). They retire once the old Drift is empty.

**Still yours, in this order:**

1. **By Thu 10 Dec: the Lovable pages** from doc 5 (five family types, In memory, /book, /booked). D1 goes out on Fri 11 Dec at the earliest, and its links 404 until these exist.
2. **Calendly:** set the redirect to /booked (doc 5 has the two-minute steps).
3. **Record the Patrick clip.** Send me the link and it goes into the Welcome.
4. **Record the 45-second call video** (script in section 9). It goes back into D5.

## 1. The objective

Move a new subscriber from "I liked his story" to a booked 30-minute call within 21 days. We measure it in clicks, every email. Anyone who doesn't book still leaves with tags that say how warm they are and what they care about.

**Hypothesis:** 3 in every 50 people who finish the Drift book a call (6%). Review once the first 50 are through, or on 31 Jan 2027, whichever comes first. Then keep it, change it or bin it.

## 2. What the data says

Opens of 51% to 65% across the old Drift, clicks of 1.2% to 7.2%, and a 15.3% click on the Welcome.

**Who clicked which link** (unique people with a Drift tag, 2026, across every email carrying the link):

| Link | People | Where it appeared |
|---|---|---|
| Terry Willis podcast on YouTube (the jacket story at 33 mins) | 23 | Emails 6, 7, 10 |
| The wife's audio (Sarah) | 20 | Email 9 |
| Your Instagram profile (your name) | 19 | Every email |
| Weekly Family Call template | 15 | Email 9 |
| 20-minute Calendly | 13 | Emails 5, 7, 10 |

**What it tells us:** real voices beat the call link. Instagram took clicks and led nowhere, so it's gone. The 13 who opened the calendar are your Hot list.

## 3. The patterns

- Opens aren't the problem. Keep subject lines specific, domestic and half-finished.
- The ask works when it's the point of the email (5.7%) and fails when it's bolted on (1.2%).
- Make each email as short as the story allows, then one link.
- A specific promise beats a general one: "the dream at around 33 mins" got 6.5%, "about 35 minutes" got 2.6%.
- A real voice wins.

## 4. "Nine more at bats"

Every email is another turn at bat: another chance for the reader to click. Our version gives seven, and every one carries a click.

## 5. The new Drift: 7 emails over 21 days

The Welcome plus six. Gaps of 4, 4, 3, 3, 2, 2 days. Sends Monday to Friday, 9am Madrid (8am UK). Every link adds a tag.

| # | Day | Job | Key message | Asset | The one click | Tag on click |
|---|---|---|---|---|---|---|
| W | 0 | Origin story | Why I do this. Dad's voice. | You telling the Patrick story (recording tomorrow) | Who's on your mind? (7 answers) | Who: Mum, Dad, Both, In-laws, Partner, Friend, In memory |
| D1 | 4 | Read their mind | Twelve minutes, the dishwasher. Five ways families tell their story. | None. In memory readers get Sarah's audio in the P.S. | Which one sounds like home? (5 answers, each to its own Lovable page) | Type: Catch-Up, Greatest Hits, Between Two Worlds, Drips and Drabs, Don't Go There |
| D2 | 8 | Transformation | Ben's idea. Ronen recorded. Then the family trips, and his best friend took them to every place Ronen described. | Jessica, 1 min 40, on /clip | Watch Jessica | Int: Stories and films |
| D3 | 11 | The unexpected benefit | Everyone comes for the parent. Nobody expects the siblings. | Siblings montage, 59 secs | Watch them | Int: Siblings |
| D4 | 14 | Hear the work | Abel and Keith in the coal cellar. "That's my idea of parenting." | "Standing the Test of Time", 3 mins | Listen to Abel and Keith | Int: Hear the work |
| D5 | 16 | The invitation | Someone has to go first. What the 30 minutes are. Five families a month. | The 45-sec call video (to record) | Book a 30-minute call | Int: Book a call |
| D6 | 18 | Objections, then the P.S. | He won't talk. What if something comes out? Can't we do it ourselves? The Patrick P.S. | None | Book a 30-minute call | Int: Book a call |
| Exit | 21 | Tag and hand over | Heat tag set, Stage moves to Drip | None | None | Heat, Stage (doc 3) |

**What retires:** "What your mum would say", "My sister listened last night", "I didn't apologise for crying", "My mum caught me" (back to the newsletter) and "One question". The green tweed jacket and Stephen are free for a broadcast. Jane's epitaph line moves to the Warm drip.

**The Playbook** leaves the Drift. It stays as a lead magnet and as the follow-up asset in the Warm and Quiet drips.

**D2 landing page:** keep /clip for now. It already plays Jessica in one tap, and the d2-jessica UTM separates Drift visitors from your PR traffic. If D2 gets clicks but no bookings after the first 50 readers, that's the moment to build a dedicated page with a call button under the clip.

## 6. The principles

One asset and one link per email, apart from the polls. Every link sets a tag. Your name is unlinked. Clips play in one tap. Every link says what they'll get and how long it takes. From D5 onwards the call link appears every time, with a reason. Keep the P.S. Subject and preview in lower case.

## 7. Kit build record

**Sequences (unpublished drafts):**

- **Welcome v2: My Story | Dec-26** (3002281): one email. https://app.kit.com/sequences/3002281
- **The Drift v3 | Dec-26** (3002280): D1 to D6, Monday to Friday, 9am Madrid. https://app.kit.com/sequences/3002280

**Automations (built, switched off):**

- **v3 | Entry: lead magnets → Welcome (Dec-26)**: https://app.kit.com/automations/2398544/edit. 107 Questions, Conversation Playbook, Bring It Up, Life With Grief and the Newsletter page each run their delivery, then add Stage: Welcome. Life With Grief also adds Who: In memory.
- **v3 | Welcome + Drift + Exit tags (Dec-26)**: https://app.kit.com/automations/2398542/edit. Anyone in Sales, In Progress, Buyer or Won exits at the door. Everyone else gets the Welcome, waits 4 days, then the Drift, waits 3 days, then moves to Stage: Drip with a Heat tag:
  - Calendly tag: Heat: Booked
  - Clicked "Book a call": Heat: Hot
  - Clicked any clip (Stories and films, Siblings or Hear the work): Heat: Warm
  - Opened an email in the last 21 days: Heat: Quiet
  - Anything else: Heat: Cold

**Tags created:** 5 Stage, 5 Heat, 7 Who, 5 Type, 3 Int (full list in doc 3).

**Link triggers:** built into every link in every email. Clicking a link adds its tag, no separate rule needed.

**Publish order (one sitting, about 10 minutes):**

1. Check the Lovable pages are live (five family types, In memory).
2. Swap in the Patrick clip and the call video, or remove the yellow placeholders.
3. Publish every email in both sequences.
4. Switch on the Welcome + Drift + Exit automation, then the Entry automation.
5. The same minute, switch off the old ones: 107Q (1942366), Playbook (2064123), 1928234, 1763635, 2070159, 2070161. Let the 174 people already in the old Drift finish.
6. Once the old Drift is empty, retire its sequence and the old tags (doc 3, section 6).

**Sequences retired (renamed "ZZ Retired | …" and put on hold, so they can come back):** Snapshot Founding Wait List confirmation, Sequence (3), both Father's Day 2026, Regular Flow, Financial Legacy LM, More about me, Christmas FOMO 2025. All had no active subscribers.

**Kept for now, because live automations still use them:** FOMO Series, FOMO Barrier and the old Welcome Series (13 people), 10Q, the old Drift (174 people), My Story Welcome, the Snapshot sequences and every delivery sequence. They retire once their people are through.

**Broadcasts moved to Saturday:** "11 days. Pringle pots" now Sat 12 Dec, 7:05 UK. "4 days. how she sees herself" now Sat 19 Dec, 7:05 UK. The countdown line in each was changed to match.

## 8. Tracking bookings back to the email

You asked whether a booking page on your website could do this. Yes, and it's the right answer.

**How it works:**

1. Build one page on your site, /book, with the Calendly 30-minute embed on it.
2. Every call link in Kit points at /book, carrying its UTMs (utm_content=d5-call, d6-call and so on).
3. Calendly's embed picks up the UTMs from the page address and stores them on the booking.
4. A small connection (Calendly webhook into your Supabase) reads each new booking, adds Heat: Booked in Kit, and logs which email sent them.

**What you get:** every booking tied to the exact email or page that sent it, Heat: Booked set the moment they book rather than at day 21, and one booking page to change instead of thirty links.

**Today, without building anything:** the D5 and D6 links already go straight to Calendly with UTMs, so Calendly stores the source on each booking. I can read them through the Calendly connector. The old Calendly tag in Kit can't be trusted for this, because it includes a bulk import from Sep 2025.

**My recommendation:** build /book alongside the five Lovable pages, and I'll wire the webhook. Then I'll point every call link at /book.

## 9. The 45-second call video script

About 110 words. Say it to the lens, as you'd say it to a friend.

> Hi, I'm Neil.
>
> If you're thinking about booking a call, here's what the thirty minutes actually are.
>
> You tell me about your mum or dad. And the rest of the family. Who's close, who's far away, who'd be up for it, and who'd roll their eyes.
>
> I'll ask a few questions. Then I'll tell you honestly whether this is something I can help with, and if it is, what it could look like for your family.
>
> That's it.
>
> You don't need anything figured out. Most people don't.
>
> Bring a cuppa. I'll see you there.

---

## Decisions and change log

**v4.1, 7 Dec 2026 (go-live):**

1. Everything published and switched on. Your call was to go live now and add the two recordings later.
2. Kit's "Hold at entry" would have frozen the 95 people already in 107Q, so it wasn't used. The old triggers were repointed instead.
3. The Welcome links were fixed from /mystory (404) to /my-story.
4. D1 to D6 send Monday to Friday. They had been set to every day.
5. /book and /booked go ahead. They stop booked people being asked to book again, and they tie each booking to the email that sent it.
6. The drips after day 21 are designed in doc 3 v4 and on the whiteboard. They aren't built in Kit yet.

**v4, 7 Dec 2026 (from your green and orange notes):**

1. D2 is Jessica, not the green tweed jacket and Stephen. Readers land on /clip with a d2-jessica UTM. A dedicated landing page waits until the data says we need one.
2. D3 siblings montage and D1 Sarah's audio are live on YouTube and linked.
3. D4 is Abel on his dad Keith (the Smiths). It uses "Standing the Test of Time" on YouTube instead of the memento on /clip.
4. D5 has no month in it. The series is timeless: "I only take on five families a month".
5. Lovable: go on the five family-type pages and the In memory page. Copy decks are in doc 5.
6. Booking tracking: a /book page on your site with the Calendly embed, plus a webhook into Supabase that tags Heat: Booked in Kit (section 8).
7. Subject lines and previews are lower case, as house style. Your line spacing is house style too (doc 4).
8. Built in Kit: both sequences, all tags, every link trigger, the entry and exit automations. All off until you publish (section 7).
9. Old tags retire once everyone has moved across. Old sequences with nobody in them are retired now (section 7).
10. The two Friday Christmas broadcasts moved to Saturday, with their countdowns changed.
11. Welcome Patrick clip and the 45-second call video are still to record.

**v3, 6 Dec 2026:**

1. The Drift went from 9 emails over 14 days to 7 over 21.
2. Transformation (D2) now comes before objections (D6). The Playbook left the Drift.
3. The call is the 30-minute Calendly everywhere.
4. Per-link click data added.
5. The Drift-ED "bug" was withdrawn. A real bug was found instead: the Playbook automation tagged everyone Seg: Cold. A fix is drafted on 2064123, superseded once v3 goes live.
6. Send days set to Monday to Friday, applied on the new sequence.
7. Lovable lead-magnet audit: Bring It Up and Life With Grief never reached the Welcome. Both now do, through the entry automation.
8. Capacity wording added (D5). The shy-dad objection added, in your words (D6).
9. The 45-second call video script written.
