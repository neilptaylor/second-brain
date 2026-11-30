# Hustle: Sales / Lead Gen

Everything about prospects: the CRM roster, the chase ladder, the messages for each rung, LinkedIn Asking Engine DMs, warm comments, lapsed leads, and pricing the close. Voice rules are in `voice-rules.md`. Read `knowledge/offer/follow-up-playbook.md` first: the ladder, the plays and the call script live there. Do not work from memory of it.

Dated rule notes below carry their source (a person or a date) so they can be checked.

## The method

**1. Run the roster scan (The daily run, below).** Never build the list from Follow-up Date alone: about 40 live leads have no date and a due-date filter silently drops them. Airtable is a "who to check" list, never "what to send". Read the real latest thread before drafting, and gather it yourself (Gmail, Calendar, Fathom, Drive, `scratch/`) before asking Neil for anything.

**2. Read the temperature, in one line, before any draft.** Moving or stalled. Who they are to Neil (friend or lead). What they last said, and in what tone. The real next step. Show Neil the line. A lead who has moved in the last 7 days (booked or held a call, a parent or partner engaged) is moving: a warm nudge on the next step, never a go/no-go. The decision belongs after the call that answers their questions.

**3. Pick the rung.** Three touches, then the fork (real date, true reason), then one exit message, then Lapsed. A lead older than 6 weeks that is standing still skips to the fork. Count touches from the thread, not from feel.

**4. Pick the shortcut that beats chasing.**
- Send the invite, not the question. Silence means no, a moved invite means yes.
- A diary link for the elusive, ending on the link. Never "I'll park it". Silence is the answer, and the row goes to Lapsed after about two weeks.
- Send the invite now to someone who is away.
- Exact price goes on a call. If they ask "how much" in a message, answer with the per-parent range from `pricing.md` (Hero Story figure up to the top Full Chorus figure for one parent), then the call for their figure. Own a deck that went out first only if the lead raised it or it is why they went quiet, never as a reflex.

**5. Draft** to the rung brief below, in `voice-rules.md` (banned phrases, friend or lead table, subject lines written like chapter titles, two alternative openers). One question per message, answerable with a word or a date. Echo what the lead actually said, in their words, and never credit them with an action they have not taken ("as I thought about how to sell it to my folks" is thinking, not "how you've been trying to sell it"). Mark Douglas, 8 Oct 2026.

**5b. Draft the next touch in the same turn (Neil, 6 Nov 2026).** Every message you draft gets its follow-up drafted with it, written as if there was no reply, saved as a Gmail draft in the same thread and left there. Neil sends the first one. Say the send date beside it, taken from the ladder or the campaign (two weeks for a touch, Sat 5 Dec for the Christmas lapsed leads), and put one new thing in it, never the first message again. Skip it only when the draft is itself the exit message.

**6. If it's a call**, use the call script in the playbook.

**7. Close the loop** as in `SKILL.md` ("When Neil says sent"). Log any correction in `knowledge/lessons.md` the same turn and edit the right section here.

## What each rung's message carries

- **Touch 1:** the specific next step and two real times. One detail from their call so it could only be to them ("been thinking about what you said about your mum's laugh"). No re-pitch, no price. Real times come from Google Calendar and Calendly, never placeholders.
- **Touch 2:** one new thing, never the same message again: a detail from their call, a real family story, an answer to a worry they raised. Plus the same step.
- **Touch 3, the fork:** "Do you want to take this forward, or park it?" with a real date and the true reason. The diary-link version ends on the link.
- **Exit message:** one line, warm, leaves the door open. Then Lapsed.
- **Re-opening a Lapsed lead Neil wants to try again:** read the temperature fresh. If the old block was timing or another person, name it from their own words and ask whether it has moved. Never write an own-the-deck line ("a deck's a rubbish way to see the options, I should have talked you through it") unless they raised the deck themselves: it casts them as waiting on Neil when they are getting on with their life. For a friend, open warm with a real line about the season or their week, circle back, name the block from their own words, say there are now a few ways in that suit a busy life, then one call ask with loose windows ("Mon and Wed AM next week, let me know"). Brittany Gregory, 15 Oct 2026. **When the lead stalled on price (Joanna Hinvest, 6 Nov 2026, a year on):** say how long it has been, quote her price concern in her own words, then offer a different shape that starts smaller (one parent, fewer sessions, a different build), with the bonus on top. Never "I've got it cheaper now", which is the same thing for less and tells her the first price was wrong. Never the word "objection" in anything consumer-facing: say "price" or "the number". Exact figure on the call; a comparison to what she heard ("well below the £5k") is fine.
- **Lapsed and staying lapsed:** the no-ask drip. Never more than one message every 4 to 6 weeks. It must work even if they never reply. Lead with something worth having (a new lead magnet, a story from a recent family, a podcast clip). No reference to the silence, no guilt, no "circling back".
- **Lead parks it to talk to siblings or family (Dele Aro, 16 Oct 2026, Neil's sent version):** agree in one line and relate it to his own family ("That's what I'd encourage for Mum and Dad as well"). Attach or link the short guide for family chats. Close on his own move ("I'll touch base with you early November, so we can try and find time to chat"). No price, no range, no correction of an earlier figure, no call offer, no Hero Story P.S. Money in this message makes it a problem before the siblings have even talked.
- **Lead parks it with an apology:** short shrug back, confirm the date and his own move, no replaying their situation. If the block is busy siblings or timing, a P.S. naming Hero Story as the lighter shape (undersold, with his own reason). If it is money, leave the lighter option out. Full wording in `voice-rules.md` (Alison, 7 Oct 2026).
- **A WhatsApp voice note instead of text:** 30 to 60 seconds, written for the ear. Long sentence building, short sentence landing. Open with their detail, not Neil's news. A stage direction at the top: (tone: warm, unhurried, one smile in it). End with one small next step, or none.

Never two asks in a row. Never "did you get my proposal?". Never apologise for following up. Never discount to break a silence.

## The daily run

Supabase project `qzyriepsoxfcnziydobk` (since 14 Nov 2026, see `SKILL.md` "The chase queue"). Funnel flags live on `deals`: `discovery_call`, `sales_call`, `stage`. Airtable (base `apprk3RUXdvZNJ8TF`) is a read-only backup until Neil's cut-over date.

**A. Pull the whole roster, not the due list.** Start from the `hustle_roster` view (every open action plus every live deal, with card and check flags), then every `deals` row whose `stage` is new, contacted, engaged, in_discussion, discovery, sales_call or proposal, joined to `contacts` where `contact_type = 'lead'`. Client family and test contacts are left out by type. A person found on two contacts is merged into the one with the most history (keep both emails in `other_emails`, move its touches and actions across), never just deleted, and Neil is told. Sort every row into one bucket:
- **LIVE:** any `touches` row or open `actions` row, a Gmail thread or booking in the last 60 days, temperature Hot, or a draft in `scratch/`.
- **NURTURE:** Engaged or Warm with nothing else. No chase. Names only.
- **LAPSED:** Temp Lapsed or a lapsed Stage. Only the 4 to 6 week no-ask drip check.

**B. Gather evidence for every LIVE lead, in this order.** Gmail both directions for 60 days by the lead's address (who spoke last and when). Google Calendar events titled "<Name> and Neil Taylor", 14 days back to 60 forward (past means held, future means booked). Fathom for held calls. Drive (prospect or family folder, Sales Calls folder) and `scratch/` for drafts already written. WhatsApp and LinkedIn: use the latest `touches` row and anything Neil has pasted. For leads on those channels whose last touch is over 3 days old, ask once in one batched list. Then the M&MOM board (Lead Gen first), and a Gmail sweep of the last 14 days for threads where someone else spoke last and Neil has not replied. Match each to a contact or flag it as a lead not yet in Supabase.

**C. Sync status without being asked.**
- Booked call found: log it with `select private.log_call_booking('<email>', '<discovery|sales>', '<ISO time>', 'calendly:<event id>')` (a Making It Happen booking, or any call to share price, is sales). Never tick `discovery_call` or `sales_call` for a call that is only booked: those flags mean held, and the calls log sets them. The open action becomes due on the call date, title "CALL <day, time UK>. Nothing to chase before it. After: post-call follow-up same day".
- Held: Neil runs `/call-done` (the `call-done` skill). If the sweep finds a held call with no outcome (`private.calls_awaiting_outcome`, or a Fathom recording not yet logged via `private.mark_call_held`), ask about it in the one batched line. Action due the next day. Canceled or declined: `update calls set status = 'cancelled'` (or `'no_show'`) on that booking, log a touch, back on the ladder.
- Won means the deposit is collected (Neil, 30 Nov 2026). A paid deposit in Xero is stamped Won by the Sunday `xero-weekly-pull`, or when Neil says "/call-done <name> paid". A yes with no money is `agreed` (`deals.agreed_on`). A Family Onboarding call booked, or an invoice email with no payment: propose won, never set `stage = 'won'` without Neil's yes or a paid deposit. Before reading a quiet Xero month as "nothing billed", check for recent won deals: that is the tell that someone paid by another route.
- A reply received: insert a `touches` row with `direction 'in'`.
- A calendar reminder made obsolete by a booking: list it for Neil.

**D. Decide per lead, one line each:** stage (touch count from the evidence, days since last touch, moving or stalled, age), the rung (touch 1, touch 2, fork, exit, re-open, no-ask drip, call prep, post-call, or nothing today), relationship (close = friends, chummy = has met or a warm thread, unknown = stranger, from Knows Me plus the tone of the thread), channel, the one question, the tone in a few words.

**E. Output** as in `SKILL.md`.

## Asking Engine (LinkedIn outreach to Neil's own network)

Tracker: Google Sheet "The Asking Engine: LinkedIn Outreach", five a day. It has no working Day or Sent columns yet despite its header note. Flag that once, don't fix it silently. Until it is tidied: take the next 5 rows in list order with no Status or Sent marker, Group A before B before C. Skip names Neil has already told you he DM'd today. People who replied (Reply = Y) come before new cold sends, and each is sorted before anything is drafted: a **lead** (their own parent is in play, move towards a call) or a **connector** (they refer others, e.g. Anthony Agnew). A connector gets thanks and the occasional warm touch, never a sales follow-up, and moves to Network.

**First-touch DM.** Cold to Neil's own extended network, so it reads as a genuine reconnect, not a pitch. Reference something specific and real about them (role, a mutual, a post), never generic ("noticed we're connected"). No mention of Me & My Old Man in message one unless their own situation makes it obviously relevant (they have posted about a parent). The goal is a reply, not a booking. No link, no ask beyond "how's things" or one real question. If Neil has messaged them before, check for a reply first rather than sending a second cold open.

**New follower** (sent within 24 to 48 hours of the follow). The thinking is from the Chris Donnelly outbound corpus, never named in a draft:
> Thanks for the follow, [first name]. Out of curiosity, what caught your eye, something about your own mum or dad, or something else?
- The only goal is a reply. No pitch, no link, no price, no call ask. One question, easy to answer in a line.
- Swap the first line for something real from their profile or the post they engaged with when there is one. Parent first, never the business.
- If they reply, move to a call ask. If not, one value follow-up at 3 to 4 days (the questions list, no ask), then stop. Two unanswered is the ceiling.
- Every follow-up gives them something: a story, a resource, a clearer picture. Never "just checking in".

Every DM draft comes with a suggested subject, written like a chapter title with the person's name and the real subject, e.g. "Sam, That Garage & Trying It Out" (Neil, 8 Oct 2026).

## A warm comment or reply becomes a DM (8 Oct 2026)

Comments on Neil's posts, or on a client's post that tags him, are the warmest cold-start signal he gets. Most deserve only a public reply. DM only when the person has said something about their own parent or asked, and no more than a handful per post.

**The three-signals test.** DM if the comment (1) names their own parent, (2) says they'll do it, or already did something with a parent, or (3) is a referral from the post's author. Reactions ("great idea", "lovely"), friends catching up and anyone with no parent in the comment get the public thread only.

- **Referred or asked** (Vincent Leonard, dad is 90, referred by the author): a lead from today. Public reply, then a DM the same day, one question about the parent plus a 20-minute offer. Start the ladder: touch 1 within 2 days with two real times, touch 2 and the fork on the normal gaps. Create the Airtable row (ask for Lead Source, never pick one; Referred By is the post's author).
- **Their parent won't** (Chris Miller, "no way my old fella would do it"): not a lead. Ask what a mate would ask: is the other parent around? "Shame your old man won't go for it. Is your mum around? Could be worth asking her." If they reply, send the opt-in landing page for "How Do I Actually Bring This Up?" (written to the adult child), never the raw Doc, and end on one question.
- **Passed it to their parents** (Lex Scott): not a lead yet. A plain thank-you plus the question a friend would ask: "did it spark anything, are you thinking of doing something like it with them?" If they answer, offer a 20-minute chat and nothing more.

The question must be one a normal person would ask. Mirror what they actually said and ask about their real situation. Never a floating question designed to get engagement that the next message pounces on ("is there a story you've always wanted to hear?"), which Neil called obvious bait. The model is the Vincent DM: "Are you thinking of having a go at recording him yourself, or would you rather someone else did the asking?" It sorts DIY from done-for-you. If the lead said "borrow the idea", that may mean DIY, so ask which before offering help.

Rules: non-leads get one DM and no ladder until they put a hand up. A DM never carries a price, a deck or a lead magnet before the person has answered a question. The call is the only destination. When the question touches something sensitive (a parent who may have died or be unwell), Neil softens it with a self-aware aside ("I hope I'm not putting my foot in it here, but is your mum around?") and may add a short line of his own experience. Neil writes and sends every DM, never a VA. Put a Google Calendar reminder on every DM and ladder step with the drafted message in the description.

## Pricing the close, once a lead is moving (9 Oct 2026)

Order of concessions: ask for the sale at list first, then bonuses, then payment terms, then target price last. Never stack them. Each carries a reason and a decision date, and target is only ever offered against a decision by that date, never to break a silence. Bonuses before a discount because a discount teaches that the price moves. A payment plan is the downsell, not the lead. Target and instalment figures come from `knowledge/offer/pricing.md`. A "how much" in a message gets the per-parent range, not a dodge, and the exact figure stays on the call (Dele, 14 Oct 2026).

When the family has said yes on the call (parents opted in, buyer circling back), send the same day a short deck with price, guarantee, the pay link and next steps, dated to the family's own timeline. Say nothing about bonuses, instalments or target. Send the deck as a PDF made with headless Chrome (see `knowledge/lessons.md`, 9 Oct 2026), not a browser print. A Xero payment link raises a live invoice, so if a lever is used later, void that invoice first.

Invoices: search Xero for the surname first, copy the nearest existing draft, match its reference naming (Option, List or Target), set Account 200 - Sales, No VAT, and leave every invoice in Draft. Neil approves and sends.

## A new lead comes in

Neil says "add [name], lead source [x], email, number" (or still says "add to airtable"). Search Supabase first by name and email so nobody goes in twice. Then insert into `contacts` (`lead_source` from the options in `knowledge/systems-map.md`, `knows_me` if he says, `referred_by`, `email`, `phone`, `lead_status` "In Discussion"), a `deals` row at stage in_discussion, and an open `actions` row with its date, plus the Trello card. If the source is missing, ask in one line. Never pick one. When a lead books or holds a discovery call or sales call, or wins, set the deal flag and stage the same turn. Until the lead-source-sync task is repointed to Supabase, new leads also need a row in Airtable for the Monday Lead Source report: say so to Neil rather than writing it.

## What the advisers add

Adviser input, not yet tested with Neil unless stated. Never name an adviser in a message to a lead.

Hormozi: a deadline needs its own reason why, good selling feels good, price goes on a phone call. Donnelly: every follow-up gives something new, a graceful exit often gets the reply nothing else did, objections are interest. Neither teaches a post-call chase cadence in the current corpora, so the ladder is Neil's, built from the Daniel Beard line: "I've chased three times. If this isn't for you, just let me know, or let's get a date in the next two weeks."

Gray (Instagram carousel, 2 Jul 2026, "invitation vs manipulation") backs the ladder: invite when they are ready, scarcity only if real (capacity or their own date), "not now" is an answer, never apologise for asking for money. Say the price plainly on the call, no cushion before or after. DMs are the warmest channel and the founder's own DM conversations outconvert a team's (Hormozi corpus, Jan to Oct 2026), though his volume advice of 10 to 20 cold DMs a day does not apply here.
