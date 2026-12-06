# 3. Tags, Questions and Campaigns (updated 7 Dec 2026)

Replaces v2. Everyone leaves the Drift with tags, and the tags decide what they get next. The flow map is in the artifact (section 0). Decisions and changes are logged at the bottom.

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

## 4. Starter drips (3 emails each)

The shape is the same every time. Email 1 matches what they clicked. Email 2 handles their objection. Email 3 asks for the call, with a reason. The call is always the 30-minute one.

### Heat: Hot (clicked the call link, didn't book)

| # | Day | Key message | Asset | Click |
|---|---|---|---|---|
| 1 | 1 | "You had a look at the calendar. Here's what the 30 minutes actually are." | The 45-sec call video (script in doc 2, section 9) | Book the call |
| 2 | 3 | "What would make now the right time?" | Timing poll | Click an answer |
| 3 | 6 | A reply to their timing answer, plus the five-families-a-month reason | One client line | Book the call |

Hot readers also go on your hustle list. A short personal email from you, on top of the drip.

### Heat: Warm, split three ways by Type

**Why these groupings.** The five types reduce to three problems, and each problem needs a different first email:

- **Closed book: Greatest Hits and Don't Go There.** Both have the stories locked in one parent. Greatest Hits performs them ("five stories at every dinner"). Don't Go There never opens the door. Either way the fix is the same: someone who isn't family does the asking.
- **Drifted: Catch-Up and Between Two Worlds.** Both families talk, by phone, often, and never get past logistics. One is busy, the other is far away. The fix is a shared reason to talk, which is where the siblings and the WhatsApp group come in.
- **Story Hunter: Drips and Drabs.** They already have the fragments. What they want is the whole picture, "all at once". Anyone who clicked Hear the work joins this group.

Five variants, one per type, is possible later. Three is enough to start and to learn from.

| Variant | Key message | Asset (new, not seen in the Drift) | Clicks |
|---|---|---|---|
| Closed book | "Most dads were described to me as 'not like that' first." | Clip A (brief below) | Email 1: watch. Email 2: objection poll. Email 3: book. |
| Drifted | "The group chat came back to life." | Clip B (brief below) | Email 1: watch. Email 2: "forward this to your sibling". Email 3: book. |
| Story Hunter | "You've heard the stories. You've never heard them all at once." | Clip C (brief below) | Email 1: listen. Email 2: objection poll. Email 3: book. |

### Who: In memory (its own drip, whatever their heat)

| # | Key message | Asset | Click |
|---|---|---|---|
| 1 | Colin had every photo of Doreen, but no record of her voice. What you can still capture: the parent who's still here, the aunt, the uncle. | None | Reply: "Who's still around who knew them?" |
| 2 | Sarah, who asked me to capture her husband's story for the children he'd never meet. If they clicked her audio in D1, this email moves on to what she said afterwards. | The In memory page (Lovable, /in-memory) | Listen |
| 3 | "I'm determined for it not to happen again." Past regret into present action. | Harriet's words (below) | Book a call |

No urgency language in this drip. Pain is the doorway, never the destination.

**Harriet, for email 3.** Real client, name changed for anonymity. Her full verbatim, unedited:

> "We're here to talk about mum because one of my greatest regrets in life is I never ask my grandparents and also my father about their family and their childhood and their passions. And I wish with all my heart that I had done that. And so that is my biggest regret in life. And I'm determined for it not to happen again with mommy. And mommy is the only one left to tell these stories. So she is very kindly agreeing to do it and she's been a legend and she's all in and it's brilliant.
>
> The experience has been amazing from the start to finish. Can't believe everybody's carved out time. Very impressed, everybody. You've done an amazing job at finding photos, finding stories, and really being prepared, which just seems quite unlucky. I loved listening to your voice. I could listen to it for hours. I could listen to the stories for hours. I loved hearing the siblings, the brothers say that I was the worst driver when I put myself as the best driver.
>
> I laughed out loud a lot. The kids sort of came in and went and sort of listened to snippets and were laughing too. I loved spending time with you mum going through all the photos and the photo albums. That was really special. And I think the whole experience has been fantastic. And the boys, your stories, I just loved hearing all three of our different perspectives on growing up in the same family, which was hilarious."

The email uses the first paragraph, cut only at sentence ends, never reworded: from "one of my greatest regrets" to "mommy is the only one left to tell these stories." Then one line from the end: "I loved hearing all three of our different perspectives on growing up in the same family." Signed "Harriet, on her mum's audio documentary".

### Heat: Quiet (opened, didn't click)

| # | Key message | Click |
|---|---|---|
| 1 | One question, nothing else: "What's stopping you from asking?" | Objection poll |
| 2 | The reply to their answer, about 150 words, with the matching asset | One link |
| 3 | The smallest step: the Snapshot, with what they pay for it coming off a full audio documentary | The Snapshot page |

**Your question: does email 2 need variations, and does Kit do it automatically?** Yes to both, and you only build one email. Each poll answer in email 1 is a link trigger that adds a tag, for example "Obj: Won't open up". Email 2 then holds five short blocks wrapped in Kit's conditional content:

`{% if subscriber.tags contains "Obj: Won't open up" %}` the shy and closed-book answer, plus the Playbook `{% elsif subscriber.tags contains "Obj: Siblings" %}` the siblings answer, plus Clip B ... `{% else %}` a general version for anyone who didn't click `{% endif %}`

Kit collects the answer when they click, and serves the right block when email 2 sends. Nobody fills in a form, and you never touch it by hand.

**Snapshot pricing for email 3** is checked against pricing.md on the day the copy is written. Today: £199 for the next 10 new customers or until Wed 23 Dec 2026, then £249. What they pay comes off a full audio documentary. The copy will start from VOC_Snapshot.md.

### Heat: Cold (no opens)

| # | Key message | Click |
|---|---|---|
| 1 | Your best email, the dishwasher, under a new subject line | The family-type poll |
| 2 | Nothing more. They stay tagged Cold, on the Saturday broadcast, with an occasional burst (Christmas, Mothering Sunday). | Whatever that burst asks |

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

## Decisions and change log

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
