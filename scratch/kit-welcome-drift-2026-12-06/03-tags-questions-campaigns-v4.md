# 3. Tags, Questions and Campaigns v4 (7 Dec 2026)

Replaces v3. Everyone leaves the Drift with tags, and the tags decide what they get next. The flow map is in the artifact (section 0). Decisions and changes are logged at the bottom.

**Your to-do is in doc 2, section 0. The clip briefs for the drips are in section 5.**

## 0. The flow map

Every path, every email and what each one serves, as a mind map: https://claude.ai/artifact/4dguq2mEXxjWLGwXQ8kzF6 (the "Flow map" section).

## 1. How the loop works

1. **Drift**, 21 days. The Welcome plus six emails. Two polls and four content clicks build a profile.
2. **Exit**, day 21 (three days after D6). Every reader gets one Heat tag, and their Stage moves to Drip.
3. **Segment drip**, straight away. Three emails over 7 to 10 days, written for that Heat tag.
4. **Listen**, 3 weeks. Saturday broadcasts only. Clicks keep adding Int tags.
5. **Rest**, 4 weeks. Saturday broadcasts only, no drips.
6. **Re-score.** Heat is recalculated from the last 7 weeks, and the next drip fires. Back to step 3.

Drips never fire while someone has Seg: In Sales, Seg: In Progress, Buyer or Won. Cold readers stay on the list (section 4).

## 2. Tags

### Stage (yes, add it: one per person, alongside Heat)

Heat says how warm someone is. Stage says where they are in the loop. Without Stage you can't tell a Warm reader who's resting from a Warm reader halfway through a drip, and Kit needs that to know what to send next.

Stage: Welcome / Stage: Drift / Stage: Drip / Stage: Listen / Stage: Rest

In the rebuild these replace the three tags doing the job today: Welcome (Active), In Drift Sequence (active) and Drift-ED.

### Heat (one per person, replaced at every re-score)

| Tag | Rule at exit | Next |
|---|---|---|
| Heat: Booked | Calendly booking during the Drift | Hand to Seg: In Sales, no drip |
| Heat: Hot | Clicked a call link (Int: Book a call), didn't book | Hot drip, plus your hustle list |
| Heat: Warm | Clicked at least one content link (D2, D3 or D4) | Warm drip |
| Heat: Quiet | Opened in the last 21 days, no clicks | Quiet drip |
| Heat: Cold | No opens in the last 21 days | Cold, stays on broadcasts |

**One change:** Warm is now "one or more content clicks", not "two or more". Kit's automation conditions can check whether a tag is there, but they can't count clicks. Every rule above is a yes/no tag check, or Kit's "opened in the last X days" check, so the exit automation can run all of it with no workaround.

### Who (Welcome poll)

Who: Mum / Who: Dad / Who: Both / Who: In-laws / Who: Partner / Who: Friend / Who: In memory

"In memory" replaces "Lost", which read like a lost lead. These readers get Sarah's audio in D1 and their own drip after the Drift.

### Type (D1 poll)

Type: Catch-Up / Type: Greatest Hits / Type: Between Two Worlds / Type: Drips and Drabs / Type: Don't Go There

### Int (set by the link they click)

| Email | Link | Tag |
|---|---|---|
| D1 (In memory P.S. only) | Listen to Sarah | Int: In memory audio (new) |
| D2 | Watch Jessica (/clip) | Int: Stories and films (existing) |
| D3 | Watch them (siblings montage) | Int: Siblings (new) |
| D4 | Listen to Abel and Keith | Int: Hear the work (new) |
| D5, D6 | Book a 30-minute call | Int: Book a call (existing) |
| Any broadcast | Snapshot or Christmas links | Int: Snapshot, Int: Christmas (existing) |

**Int: Closed book is gone.** In v1 it was set by clicking the Playbook, which has now left the Drift. Whether a family is "closed book" now comes from the Type poll: Greatest Hits and Don't Go There.

### Tidy-up

Agreed: retire once everyone has moved across. That means the 174 people in the old Drift have finished, and the old automations are off.

- Replaced by Stage tags: Welcome (Active), In Drift Sequence (active), Drift-ED, Segment: Drift-ED.
- No longer used: Engaged (12), Automation entry, Snapshot Founding Wait List (0, duplicates snapshot-waitlist).
- **BringThisUp stays.** The new entry automation uses it as the Bring It Up trigger.

I'll check each one has no live automation or form on it before deleting.

**Kept:** remove subs, marianne, 107Q-retire and 107Q-joblackwell. These are your podcast-source tags.

## 3. Questions that collect data

| Where | Question | Answers (each one a link trigger) | Why it matters |
|---|---|---|---|
| Welcome | Who's on your mind as you read this? | My mum / My dad / Both of them / My in-laws / My partner / My friend / Someone I've already lost | Picks the drip and the pronouns. |
| D1 | Which one sounds like home? | The five family types | Picks the Warm variant and the objection to handle. Each answer opens that type's page. |
| Warm and Quiet drips, email 1 or 2 | What's stopping you from asking? | He won't open up / The siblings won't agree / The price / The timing's not right / I don't know where to start | Kit tags the answer, and the next email serves the matching reply (section 4). |
| Hot drip, email 2 | What would make now the right time? | A birthday coming up / A health scare / I'm ready, just busy / Christmas | Finds the occasion buyer and the ticking-clock buyer. |
| Saturday broadcast, quarterly | Which stories do you want more of? | Closed-book dads / Siblings / Grief and the ones we've lost / Questions to ask / Behind the mic | Keeps the newsletter pointed at what they click. |

Always pair a poll with a reply ask. Clicks tell you who they are. A reply tells you why.

## 4. The drips, segment by segment

You were right: the plan collected Who, Type and Int, then sent nearly everyone the same thing. This is the fix. Three layers decide what each reader gets.

1. **Heat picks the drip.** Booked, In memory, Hot, Warm, Quiet or Cold.
2. **Type picks the Warm variant.** Closed book, Drifted or Story Hunter.
3. **Who and Int change the words and the asset inside every email.** One email, with Kit's conditional blocks, so "your dad" reads "your mum" for a Who: Mum reader, and a clip clicker gets a clip while an audio listener gets audio.

**Who goes where at day 21 (checked in this order, first match wins):**

| Order | If they have | They get | Why first |
|---|---|---|---|
| 1 | Heat: Booked | Before our call (1 email) | Never ask a booked person to book |
| 2 | Who: In memory | In memory drip | Grief overrides heat. No urgency, ever |
| 3 | Heat: Hot | Hot drip | Closest to a call |
| 4 | Heat: Warm | Warm drip, variant by Type | Interested, needs the right story |
| 5 | Heat: Quiet | Quiet drip | Reading, not clicking. Find the blocker |
| 6 | Heat: Cold | One last email, then broadcasts | Don't chase |

**Warm with no Type tag** (skipped the D1 poll): Int: Siblings or Int: Stories and films go to Drifted. Int: Hear the work goes to Story Hunter. Anyone else goes to Story Hunter.

**Who, in every email.** One Kit snippet at the top of each drip email sets the words: Who: Mum gives "your mum", Who: Dad "your dad", Both "your mum and dad", In-laws "your in-laws", Partner "your partner's parents", Friend "the person you're thinking of", no tag "your mum or dad".

Every drip link carries utm_campaign=drip-[name] and utm_content=[email number], so a booking shows which drip email sent it.

### Before our call (Heat: Booked)

**Objective:** they turn up, relaxed, with someone in mind. Show-up rate is the number.

| # | When | Message | Asset | CTA |
|---|---|---|---|---|
| 1 | On booking | "Here's what the 30 minutes are." Bring a cuppa, nothing to prepare. One thing to think about: who in the family would be first to say yes. | [ASSET: 45-sec call video] | Reply: "Who are you thinking of?" |

Then out of the loop. Seg: In Sales takes over.

### In memory (Who: In memory, any heat)

**Objective:** move from "it's too late" to "who's still here". Then a call. Pain is the doorway, never the destination.

| # | Day | Objective | Message | Asset | CTA |
|---|---|---|---|---|---|
| 1 | 1 | Get a reply | Colin had every photo of Doreen, but no record of her voice. What you can still capture: the parent who's still here, the aunt, the friend. | None | Reply: "Who's still around who knew them?" |
| 2 | 4 | Show it's possible | Sarah, recording the people who loved her husband for children he'd never meet. If they already clicked her audio in D1, this moves to what she said afterwards. | The /in-memory page | Read Sarah's story |
| 3 | 8 | The call | Harriet: "I'm determined for it not to happen again." Regret into action. | Harriet's verbatim (section 4a) | Book a call, "at your pace" |

### Hot (clicked a call link, didn't book)

**Objective:** a booking within 10 days. They've looked at the calendar, so something stopped them. Find out what.

| # | Day | Objective | Message | Asset | CTA |
|---|---|---|---|---|---|
| 1 | 1 | Lower the stakes | "You had a look at the calendar. Here's what the 30 minutes actually are." | [ASSET: 45-sec call video] | Book a call |
| 2 | 3 | Learn the trigger | One question: "What would make now the right time?" A birthday coming up / A health scare / I'm ready, just busy / Christmas | Timing poll (tags Time: Birthday, Time: Health, Time: Busy, Time: Christmas) | Click an answer, or reply |
| 3 | 6 | Book, with their reason | The reply to their timing answer (conditional block), plus "I take on five families a month". | [ASSET: one client line per timing answer, e.g. a family who did it before a birthday] | Book a call |

Plus a short personal email from you on day 2, from the hustle list. The drip is the safety net, your email is the one that books.

### Warm: Closed book (Type: Greatest Hits or Don't Go There)

**Objective:** take down "he won't talk". The fix for both types is someone from outside the family doing the asking.

| # | Day | Objective | Message | Asset | CTA |
|---|---|---|---|---|---|
| 1 | 1 | Proof it happens | "Most dads were described to me as 'not like that' first." | [ASSET: Clip A, a son or daughter surprised a guarded parent opened up, 30 to 60 secs] | Watch |
| 2 | 4 | Find the blocker, give a tool | "What's stopping you from asking?" plus the Conversation Playbook as a gift | Objection poll (Obj tags), the Playbook | Click an answer |
| 3 | 7 | The call | The answer to their objection, then the offer from D6: "I'm happy to have a chat with him first." | None | Book a call |

### Warm: Drifted (Type: Catch-Up or Between Two Worlds)

**Objective:** give the family a shared reason to talk, and bring a sibling in. Siblings book together.

| # | Day | Objective | Message | Asset | CTA |
|---|---|---|---|---|---|
| 1 | 1 | Show the after | "The group chat came back to life." | [ASSET: Clip B, a parent or two siblings on what changed between them] | Watch |
| 2 | 4 | A small win this week | The Weekly Family Call template. 15 people clicked it in the old Drift, your fourth-best link. | Weekly Family Call template | Get the template, then "forward this to your sibling" |
| 3 | 7 | The call | Between Two Worlds readers: "It's all recorded online, nobody has to fly." Catch-Up readers: "You already talk every week. This gives the calls somewhere to go." | None | Book a call |

### Warm: Story Hunter (Type: Drips and Drabs, or clicked Hear the work)

**Objective:** they want the whole picture. Show them what "all at once" sounds like, and what they'd be holding at the end.

| # | Day | Objective | Message | Asset | CTA |
|---|---|---|---|---|---|
| 1 | 1 | Let them hear more | "You've heard the stories. You've never heard them all at once." | [ASSET: Clip C, a different family from Abel and Keith, 60 secs]. Until it exists: you on the Terry Willis podcast, the jacket story at 33 mins (23 clicks, your top link) | Listen |
| 2 | 4 | Find the blocker | "What's stopping you from asking?" | Objection poll (Obj tags) | Click an answer |
| 3 | 7 | Show the finished thing | The answer to their objection, then what a family ends up holding: chapters, artwork, the album on their phone. | [ASSET: screenshot of a family's chapters in Apple Music, with their OK] | Book a call |

### Quiet (opened, didn't click)

**Objective:** a first click. They read you, so the content's fine. Something's in the way.

| # | Day | Objective | Message | Asset | CTA |
|---|---|---|---|---|---|
| 1 | 1 | One click | One question, nothing else: "What's stopping you from asking?" | Objection poll | Click an answer |
| 2 | 4 | Answer it | About 150 words, the conditional block for their answer (section 4a) | The matching asset: Playbook, Clip B, or Snapshot | One link |
| 3 | 7 | The smallest step | The Snapshot, with what they pay coming off a full audio documentary. Price read from pricing.md on the day. Copy starts from VOC_Snapshot.md. | The Snapshot page | See the Snapshot |

### Cold (no opens in 21 days)

**Objective:** one more chance, then leave them be.

| # | Day | Message | CTA |
|---|---|---|---|
| 1 | 1 | Your best email, the dishwasher, under a new subject line | The family-type poll |

Then Saturday broadcasts only. A click on anything moves them to Quiet or Warm at the next re-score.

### After every drip

Listen (3 weeks, Saturday broadcasts, clicks keep adding Int tags), then Rest (4 weeks), then re-score and the next drip. Second time round, a reader gets the variant they haven't had: a Closed book reader who's still Warm moves to Story Hunter, and so on.

## 4a. Objection answers, Harriet, and keeping Cold readers

**Your question: does email 2 need variations, and does Kit do it automatically?** Yes to both, and you only build one email. Each poll answer in email 1 is a link trigger that adds a tag, for example "Obj: Won't open up". Email 2 then holds five short blocks wrapped in Kit's conditional content:

`{% if subscriber.tags contains "Obj: Won't open up" %}` the shy and closed-book answer, plus the Playbook `{% elsif subscriber.tags contains "Obj: Siblings" %}` the siblings answer, plus Clip B ... `{% else %}` a general version for anyone who didn't click `{% endif %}`

Kit collects the answer when they click, and serves the right block when email 2 sends. Nobody fills in a form, and you never touch it by hand.

**Snapshot pricing for email 3** is checked against pricing.md on the day the copy is written. Today: £199 for the next 10 new customers or until Wed 23 Dec 2026, then £249. What they pay comes off a full audio documentary. The copy will start from VOC_Snapshot.md.

**Harriet, for email 3.** Real client, name changed for anonymity. Her full verbatim, unedited:

> "We're here to talk about mum because one of my greatest regrets in life is I never ask my grandparents and also my father about their family and their childhood and their passions. And I wish with all my heart that I had done that. And so that is my biggest regret in life. And I'm determined for it not to happen again with mommy. And mommy is the only one left to tell these stories. So she is very kindly agreeing to do it and she's been a legend and she's all in and it's brilliant.
>
> The experience has been amazing from the start to finish. Can't believe everybody's carved out time. Very impressed, everybody. You've done an amazing job at finding photos, finding stories, and really being prepared, which just seems quite unlucky. I loved listening to your voice. I could listen to it for hours. I could listen to the stories for hours. I loved hearing the siblings, the brothers say that I was the worst driver when I put myself as the best driver.
>
> I laughed out loud a lot. The kids sort of came in and went and sort of listened to snippets and were laughing too. I loved spending time with you mum going through all the photos and the photo albums. That was really special. And I think the whole experience has been fantastic. And the boys, your stories, I just loved hearing all three of our different perspectives on growing up in the same family, which was hilarious."

The email uses the first paragraph, cut only at sentence ends, never reworded: from "one of my greatest regrets" to "mommy is the only one left to tell these stories." Then one line from the end: "I loved hearing all three of our different perspectives on growing up in the same family." Signed "Harriet, on her mum's audio documentary".

**No unsubscribing.** "A cleaner list sends better" meant this: Gmail and Outlook watch how many readers ignore you, and a large block of never-openers can nudge your emails towards Promotions or spam for everyone. At your list size that risk is small. Keeping them is the right call. If open rates on broadcasts ever slide, look at it again then.

## 5. Clip briefs for the drips (what's needed, and from whom)

The Warm drips don't repeat anything from the Drift. Already used in the Drift: Jessica (D2), the siblings montage (D3), Abel and Keith (D4), Sarah (D1, In memory only).

| Clip | Message it has to carry | Ideally from | Length |
|---|---|---|---|
| A: Closed book | "He told stuff he'd never told us." A child surprised that a guarded or performing parent opened up to someone outside the family. | A son or daughter | 30 to 60 secs |
| B: Drifted | What changed between the family afterwards: siblings or parent and child talking properly again. Colin Best's "But now they can, and now they have." is this message from the parent's side. | A parent, or two siblings | 30 to 60 secs |
| C: Story Hunter | An excerpt from a finished audio documentary, or a child describing hearing it all together for the first time. Abel and Keith (the Smiths) are used in D4, so this needs a different family. | The documentary itself, or a child | 60 secs |
| In memory | Sarah, in her own words. Live: https://youtu.be/acCqlvpRNJk | Sarah | 56 secs |

## 6. The seasonal layer

Unchanged. Each calendar moment gets its own page and its own version for each Heat tag: Mothering Sunday, Easter, Father's Day, Grief Awareness Week, Black Friday and Christmas. Plan, build, run, then review a week after it ends, and draft next year's version while the numbers are fresh.

## 7. Data: what we look at, and what we do about it

**Every Monday, 15 minutes.** I pull it from Kit and Calendly and give you one table: each drip email's sends, open rate, click rate and bookings, plus how many people sit in each Heat, Type and Who.

| What we measure | Where it comes from | If this happens | We do this |
|---|---|---|---|
| Open rate per email | Kit | Under 40% after 50 sends | Swap in hook B for the subject |
| Click rate per email | Kit | Under 3% after 50 sends | Change the asset or the line before the link |
| Bookings per drip | Calendly UTMs (section 8) | A Warm variant books nobody after 50 readers | Rewrite email 3. If it's still zero, split it into its own five-type version |
| Objection poll answers | Obj tags | One answer is over 40% | A Saturday broadcast on it, and a line on the matching Lovable page |
| Timing poll answers | Time tags | Christmas or birthdays lead | Build an occasion drip for the next date |
| Type split | Type tags | One type is over a third of the list | That type gets its own drip first |
| Who split | Who tags | Mums outnumber dads two to one | Lead the drips with mum stories and assets |
| Heat at re-score | Heat tags | Fewer than 1 in 10 move up a heat | The drip isn't working, rethink the asset, not the wording |
| The whole loop | Bookings over Drift finishers | Under 6% at 31 Jan 2027 or 50 finishers | Keep, change or bin, as in doc 2 |
| Hot list | Heat: Hot | Anyone new | Goes on your hustle list that day |

## 8. UTMs: do you need them, and what are you missing?

**Kit's click tracking tells you who clicked what inside an email.** That's enough to tag people and run the drips, and you don't need UTMs for any of that.

**What Kit can't tell you is what happened after the click.** That's the job UTMs do. Without them you'd miss three things:

1. **Which email booked the call.** Calendly stores the UTMs on every booking. That's the only way to see which email, or which drip, booked each call.
2. **What a page did.** Your Lovable pages count visits by source. With UTMs you can tell the people who arrived from D1 apart from your LinkedIn traffic, and see whether the call button on /family/catch-up gets pressed.
3. **Which channel works.** The same page gets traffic from email, LinkedIn, PR and podcasts. UTMs split them.

**One thing that can mislead you:** some work email systems click every link to check it's safe. That can tag someone Hot who never saw the email. If a Hot reader looks wrong (a company address, clicked every link within a second), check them before you chase.

**The rule from now on:**

- Every link to your site or to Calendly carries a UTM: utm_source=kit, utm_medium=email, utm_campaign=welcome / the-drift / drip-hot / drip-warm-closed / broadcast, utm_content=the email and link (d5-call).
- YouTube links don't need one. YouTube doesn't report UTMs, so Kit's click is all you'll get there.
- The Drift already does this. The drips will too.

## Decisions and change log

**v4, 7 Dec 2026 (your notes on the whiteboard and doc 4):**

1. The drips are now planned segment by segment (section 4). Heat picks the drip, Type picks the Warm variant, Who and Int change the words and asset inside each email. Every email has an objective, a message, an asset and one CTA.
2. New: a "Before our call" email for anyone who books, and a routing order so nobody gets two drips at once.
3. New: Warm readers who skipped the D1 poll are routed by what they clicked.
4. New: the Weekly Family Call template (15 clicks in the old Drift) goes into the Drifted drip, and the Terry Willis jacket story (23 clicks) stands in for Clip C until it exists.
5. New section 7: what we look at every Monday and what we do about it.
6. New section 8: what UTMs add on top of Kit's click tracking, and the rule for every link.
7. The flow map on the whiteboard now shows every drip and the data loop.

**v3, 7 Dec 2026:**

1. In memory drip, email 3: Harriet's verbatim (anonymised) replaces Alison Scott-Welsh. Full verbatim kept above, never reworded.
2. Assets updated to match doc 2: Jessica in D2, the siblings montage in D3, Abel and Keith in D4, Sarah live on YouTube for D1 and the In memory drip.
3. Clip C (Story Hunter) still needs a family other than the Smiths, who are in D4.
4. Old tags retire once everyone has moved across. BringThisUp stays, because the new entry automation uses it.
5. Flow map added to the artifact, linked in section 0.
6. All tags in this doc are now built in Kit (doc 2, section 7). The Obj tags for the objection poll get built with the drips.

**v2, 6 Dec 2026:**

1. The loop is built on a 21-day Drift (the Welcome plus six emails).
2. Stage tags added: Welcome, Drift, Drip, Listen, Rest. They replace Welcome (Active), In Drift (active) and Drift-ED.
3. Heat: Warm is one or more content clicks, so Kit can run it.
4. Who tags gained In-laws, Partner and Friend. "Lost" renamed "In memory".
5. Int: Closed book removed, replaced by the Type grouping. Int: In memory audio added.
6. Podcast-source tags kept: remove subs, marianne, 107Q-retire, 107Q-joblackwell.
7. Cold: no unsubscribing. They stay on broadcasts, with occasional bursts.
8. The Quiet drip uses Kit conditional content. The Snapshot goes in email 3, with its cost coming off a documentary.
9. Clip briefs added. The Warm drips don't reuse Drift clips.
