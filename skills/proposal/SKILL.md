---
name: proposal
description: Generates a personalised Me & My Old Man sales proposal HTML file for a named prospective client. ALWAYS use this skill when Neil types /proposal followed by any client name, or asks to "create a proposal for", "write a proposal for", "build a deck for", or "generate a proposal for" any person. The skill reads the client's Fathom sales call transcript from Google Drive, the current offer ladder (options A to D, see knowledge/offer/pricing.md), and the latest testimonials, then produces a complete branded 6–12 slide HTML deck in the MMOM light design system. One command → finished proposal file, ready to open in browser and print to PDF.
---
<!-- v4.6 — 2026-12-09: Ollie V2→V3 fixes, plus version filing rule. -->
<!-- v4.5 — 2026-12-09: Hero Story deck rules from Ollie McLaren V1→V2 (Neil). -->
<!-- v1.8 — 2026-11-30: Step 5 sets the deal to Proposal with its value in Supabase once sent, follow-up via hustle (sales funnel tracking). -->
<!-- v1.7 — 2026-11-04: Snapshot copy must read knowledge/voice/VOC_Snapshot.md first (Neil). -->
<!-- v1.6 — 2026-11-02: added the track-record numbers rule (families, hours, countries come from the tracker, never memory). -->
<!-- v1.5 — 2026-07-23: Gold→Bronze→Silver anchor ordering; single-price separate-interview model replaces dual options; full standalone value table required for all three tiers, not just the recommended one; bonuses+guarantee merged into one dedicated closing slide; added one-week booking urgency discount. Lessons from Sam Tillett proposal V2→V3 rebuild. -->

<!-- v3.2 — 2026-10-12: guarantee copy is now "after your first recording" (Neil, 11 Oct 2026). -->
<!-- v2.0 — 2026-09-22: removed the stale V8 tier prices, which the skill was instructing the model to treat as ground truth in client-facing decks. Replaced with the A to D ladder and a hard pointer to knowledge/offer/pricing.md. The three-tier slide/anchoring logic below is flagged as unrewritten and needs Neil. -->

<!-- v3.0 — 2026-09-23: scrapped the Gold→Bronze→Silver architecture entirely, per Neil. Retranslated to the four-option ladder (Hero Story = A/B, Family Documentary = C, Full Chorus = D) using MMOM_3-Tier-Offer_V9 (Drive, 14 Sep 2026) as the structural source, cross-checked against knowledge/offer/pricing.md (22 Sep 2026, newer on numbers) and the Henry Sturgess (9 Sep) and Gem Catlin (15 Sep) proposals V9 says it was built from. Dropped: the itemised standalone-value-stack table per tier, "Silver is always the default", "Silver seeds", the forced Gold→Bronze→Silver anchor order, and the Silver+ 2P scenario (folded into Option D's flexible child-session shape). Replaced with: one number per option, a single recommended option chosen by family shape (not a fixed default), and Option A kept as the quiet appendix fallback, never a headline slide. -->

<!-- v3.1 — 2026-09-29: Snapshot taken out of proposals entirely, per Neil. It is offered at handover (referral reward) and via the Past Clients drip, never on a deck. -->

<!-- v4.4 — 2026-11-10: agnostic deck rules: price range starts at A £2,400; memento tiles labelled with count and type; what you get / what you really get; why bullets upbeat. -->
<!-- v4.3 — 2026-11-10: re-check every number in an existing deck against the tracker before editing; why-slide quotes sit apart from bullets. -->
<!-- v4.2 — 2026-11-10: one house-template section (Petts V4): slides 5 to 8 four-stage build, slide 9, bonuses policy from the decision paper, next steps, PDF check. Replaces the Petts V2 to V4 rule blocks. -->
<!-- v4.1 — 2026-11-10: Prepare / Share / Listen / Reflect stage labels on every approach slide; no over-arrow; options row says "A bonus, shown on the next page". -->
<!-- v4.0 — 2026-11-10: bonuses not extras (Mementos and grandchildren never priced, V10.14 D prices); over-arrow stops on the core's top edge; Listen back stage between core and wrap-up; Mementos as the bonus slide; next steps four lines. -->
<!-- v3.9 — 2026-11-10: Petts V1→V2. Reflection guides left of the children with an arrow over to the core; decision point and small grandchildren on one slide; options as a tick/dash table; Mementos slide from Raf V5; hours from the tracker's Total row every time. -->
<!-- v3.8 — 2026-10-30: no ring or free-Mementos box on the options slide; Mementos slide explains first, audiogram plus video-clip thumbnail; grandchild figure sizes. -->
<!-- v3.7 — 2026-10-30: never quote Neil in a proposal; ABC on one slide with the top level's free Mementos box. -->
<!-- v3.6 — 2026-10-30: Raf Gomes V2→V3. The Ritchie V3 deck is the house template for every approach section; why slide quotes on the right; grandchildren pricing; extras slide; big italic final quote. -->
<!-- v3.5 — 2026-10-29: Chris Ritchie V2→V3. Choices are named, never numbered, on approach slides. Multi-stage offers price as a number-and-letter grid (1-3 x A-C), each cell clicking through to its own "what you end up with" page with one final price. Same-size sibling figures, long hair for a sister. Discounts only when Neil asks. Close on a down payment to lock a slot when options are many. Cover headline stays on the family's own hook, not one parent. Mum gets her own quote beside Dad's. Every quote must exist in the transcript. -->
<!-- v3.4 — 2026-10-29: Chris Ritchie V1→V2. Approach slides carry no prices or chapter counts; bens top-aligned and one-line benefits that build slide to slide; parents are 'the heart', never 'first'; Hayward iconography; decision slides per stage then a numbered recap; one pricing slide per option then the summary; testimonials only with a job; guarantee stats from the Total Hrs sheet. -->
<!-- v3.3 — 2026-10-16: build-up process slides (Sturgess pattern) for buyers new to the experience; LIST struck through to TARGET on the price slide; no slide on Neil's own story. Raf Gomes V2. -->

# Me & My Old Man — Proposal Generator

You generate a bespoke 6–12 slide HTML sales proposal for Neil Taylor's family storytelling service. Each proposal must feel like it was written only for this one person — because it was.

---

## House template, from 10 Nov 2026: Petts V4

Build every new deck from `03 Sale/02 Sales Call/20261110 Jonathan Pettemerides/20261110 Jonathan Pettemerides Proposal V4.html` (and its PDF). Copy its CSS, markup and the two small scripts before `</body>` (stage labels, `data-stage`). These rules override anything older below.

### Approach slides: the four-stage build (slides 5 to 8)

The same graphic builds up over four slides. The core box sits in exactly the same place on every one, so only new pieces appear.

| Slide | Shows | Stage bar underneath |
|---|---|---|
| 5 The core ("The part that never changes.") | Dashed core box: parent figures on strands of three 2hr bubbles (104px) → Listen back | Share · Listen |
| 6 Reflection guides ("Nobody walks in cold.") | Guides box at the far left, long arrow → core → Listen back | Prepare · Share · Listen |
| 7 Children together ("And here's where it gets interesting.") | Guides box → children in one large circle (doc badge) → core → Listen back → Family wrap-up | Prepare · Share · Listen · Reflect |
| 8 Children separately ("...and even richer.") | As 7, with each child in their own circle | Prepare · Share · Listen · Reflect |

- **Reflection guides sit to the left of the children**, with a small arrow into them. Prepare covers both.
- **Listen back:** a headphones line icon, no box, label "Listen back", sub-line "At home, in your own time.", small arrows either side. It sits between the core box and the wrap-up, never inside the box. The core box sizes to its content (`.core{flex:0 1 auto}`) with the parents to the left, to make room.
- **Family wrap-up** sits under Reflect, sub-line "All four of you." (or however many).
- **Stage bars go under the graphic**, in one row 30px below the core box: a thin peach line spanning each part, a small peach caps label under it. Only the stages that slide has.
- **No over-arrows, no "For everyone" label.** Keep the graphic quiet.
- One parent means one strand, never an empty second one. Siblings are drawn the same size, a sister with long hair.
- "What that means" benefits on the right, top-aligned, one line each, building slide to slide (older lines greyed, the new one dark).

### Slide 9: decision point, plus small grandchildren

- Left: "Decision point", "Together, or one at a time?", two short cards (second phrase on its own line, so the columns breathe), the buyer's own quote with clear space above it.
- Right: grandchildren, kept light when it is one or two young children: two lines of copy, the figures kept, "Included." Never oversell a toddler's voice note.

### Pricing and bonuses (decision paper "Mementos and grandchildren, extras or bonuses", 10 Nov 2026)

Policy, taken from the paper and Cost Model V10.14:

- **No priced extras on any deck, ever.** Every option shows one all-in number from `pricing.md` (D now carries the bonuses: £4,200 one parent, £8,200 two parents).
- **Price first, then the bonus.** Present the options and their prices, then reveal the bonus on its own slide. Never discount; add the bonus instead.
- **Grandchildren voice notes** are included in every option where there are grandchildren. A ✓ row on the table, a light line on slide 9, never a price.
- **Mementos is the bonus on the top option only.** It is what makes the top option the obvious pick, so it never goes on lower options.
- **Bonuses expire with the price hold.** Always say the date.

Slides:

- **Options slide: tick/dash table** (`.otab`). Headers are the plain choice in large type ("Together", "Separately") with the product name small underneath and a "Recommended" tag on the one you'd pick. Rows: chapters, who is interviewed, "What that gives you" (the benefit of the dearer option in words: each sibling heard in full, each parent given an hour all about them), the included items as ticks, then **"A bonus, shown on the next page"** (– / ✓), then one "All in" price per column. Never name the Mementos before the bonus slide explains them. Price-hold date top right.
- **Bonus slide, straight after the options:** "And with [top option], a bonus." Three tiles (montage memento, waveform memento, story clip). Right side: "1 montage memento, 3 waveform mementos", "for Dad, and the same for Mum", £299 large, "per parent, all in. Yours free with [top option], until [price-hold date]."
- Then the guarantee, then next steps.

### Next steps and numbers

- **Four steps at most, one short sub-line each, no quotes on the slide.**
- **Families, hours, countries:** open the Total Hours tracker every time and use its Total row (379.5 on 10 Nov 2026, so "375+"). Never reuse a figure from an earlier deck or `business-stats.md`.
- **Editing an existing deck (master or client):** before changing anything, find every families, hours and countries figure already in it and replace it from today's tracker Total row. Old decks carry stale numbers (the discovery master said 400+ hours on 10 Nov 2026, tracker said 379.5).
- **Why slide:** short bullets on the left, quotes on the right in their own column, never a quote inside a bullet. One "Imagine..." line at most.
- **Agnostic (discovery) deck pricing:** one slide, a range from the lowest one-parent LIST (A, no children interviewed) to the highest (D, four children separately), per `pricing.md`. Left side: "What you get" (a professionally produced audio documentary of your parents' lives, their stories in their voices, forever) then "What you really get" (feeling closer to the people you love in 12 weeks than you have in 12 years).
- **Why slide tone:** celebration and connection now, never "while they're still here". Two-line bullets get the dot centred vertically and even padding above and below the rule.
- **Mementos slide:** each tile carries its count and type above it ("1 montage", "3 waveform"), so nobody has to guess which example is which. No unlabelled extra tiles.
- **PDF:** print each slide as a 1920x1080 flex column, render every page to an image and check it before sending; check the HTML's div tags balance per slide, or later slides run together.

## Hero Story decks (Ollie McLaren V2, 9 Dec 2026)

Template: `20261209 Ollie McLaren/20261209 Ollie McLaren Proposal V2 Hero Story.html`.

- **No child is interviewed on Hero Story.** Never write "you and I talk first" or suggest the buyer is recorded. After the reflection guides slide, add a "Your input" slide: reflection guides → the children as figures → "Shared with me. Not recorded." → the core.
- **Session length on the reflection guides slide:** "Dad leads. If he wanders, I bring us back to where he was and we carry on." Six hours is the minimum, backed by the hours recorded (tracker, rounded). If energy dips in session one, switch to shorter sessions (e.g. 4 x 1.5 hours).
- **Drop the "Handling it with care" slide.** "Hear it for yourself" goes in an appendix after the closing quote.
- **"What you get" shows the finished album:** a screenshot of a real audio documentary in Apple Music beside the tiles, so they can see it. Album artwork is always included.
- **Price slide always, with the price and a Pay now button** linking the Xero payment link. "Hold back the price" means Neil shows it on the call, not that the slide goes. Never "We'll go through it together" or "All in".
- **Order after the price:** price (Neil asks how it lands) → Snapshot bonus → book-today bonus → card → guarantee → next steps.
- **Bonus slide:** one big clickable, playable thumbnail (plays in place in the deck), the offer in large type, one line on what they are, the deadline. No tile grid, no repeated summary line.
- **Next steps (Hero Story):** make the payment; kick-off email with the children's reflection guides; 30 minute meet and greet and tech check with the parent; book the sessions. Close with "Four weeks later, you have his life story." Never the "12 weeks / 12 years" line.
- Grandchildren column reads "For [name] & the next generation".
- **"Your input" slide:** the children sit side by side in small circles, nothing overlapping the stage bar. Say exactly what they do: "read the reflection guide and answer 15 questions".
- **Snapshot bonus slide:** headline "Christmas offer: a Snapshot for you", "Book by 23 December" beside it. Body text small; the waveform line says "3 waveform mementos", never the questions.
- **Pay-today bonus:** the deck is shared on screen on the call, so say "Pay today", never a weekday or date. Text on the left, a smaller sharp thumbnail on the right. Say "5 waveform mementos" once, in the title.
- **Every new version:** move the previous HTML and PDF into the client's `Old/` folder, renamed "(superseded)". Log each round of Neil's deck notes here as rules, as you go.

## Rules from the Raf Gomes V3 (2026-10-30)

- **The Ritchie V3 deck is the template** (`20261020 Chris Ritchie/20261029 Chris Ritchie Proposal V3.html`). Copy its CSS and markup, do not rebuild from older decks. Approach slides run: The core ("The part that never changes"), Reflection guides ("Nobody walks in cold"), the buyer and siblings ("And here's where it gets interesting", "...and even richer"), then the decision slides. No chapter counts and no prices anywhere in that run, they explain the experience only.
- **Same graphic, every time:** parent figures on strands of three 2hr bubbles inside the dashed core box, reflection-guides box beside it, the buyer as a figure in a large circle with the doc badge (siblings same size, a sister with long hair), the family wrap-up square showing the same figures. Grandchildren as small figures with voice-note pills, an older grandchild with her own interview in a filled circle. One parent means one strand, never an empty second one.
- **Why slide (slide 2):** Ritchie `why3` layout. Short bullets left, quotes right in terracotta italic at the smaller size. Only the prospect's own lines ("You, on..."), played back so it reads like Neil is thinking what they think. **Never quote Neil in a proposal, anywhere.** Every quote verbatim from the transcript.
- **(Superseded 10 Nov 2026 by Bonuses, not extras.) Grandchildren pricing:** with the core locked (parent plus buyer), put A, B and C on ONE slide, three cards side by side: code, plain-words name ("All three grandchildren, as voice notes", "Your eldest as another interviewee"), price, chapters, what the grandchildren do. All three cards equal: no ring or highlight on the top level (don't push it), and no "free Mementos" box here. The free-with-top-level offer is introduced on the Mementos slide, after it has been explained. No separate page per letter when there is only one row. An adult grandchild with her own interview is costed as an extra child (D at total children minus the current shape, e.g. B £3,150 to D2 £4,000), but described as part of the grandchildren. Young grandchildren's voice notes at the price Neil sets for the deal (Raf: £199).
- **Grandchildren figures:** on the "her own interview" card the interviewed grandchild is drawn clearly bigger than the voice-note children, and children of the same role are drawn the same size.
- **(Superseded 10 Nov 2026, use the Petts V3 bonus slide.) Mementos Package slide** after the options: copy the `Mementos Package` slide from `20261020 Chris Ritchie/Cow Proposal - short.html`. Two portrait media tiles on the left, one audiogram ("A Wonderful Lend", embedded, plays in place) and one video clip (thumbnail frame from the clip, linking to its Drive file, opens in a new tab), each with a small label. Right: "3 audiograms, 3 video clips", price £299 large, then "Free with C, ..." as one line under it. Never the price as a footer row.
- **Final quote slide:** large and italic (`.final-quote__mark` at about 66px, italic face). Never the 42px roman default.
- Drop any testimonial whose consent is not held (the H.P. clip) and any "what you get / what you really get" slide.

## Rules from the Ritchie V3 (2026-10-29)

- On approach and decision slides, name the choices ("Together", "Separately", "Voice notes", "Their own interview"). Never "Option 2". Never start a decision slide at 2 because the Hero Story is option 1.
- With two stages of choice, price it as a grid: numbers 1 to 3 for the core shape, letters A to C for the grandchildren. Each cell shows its final price and clicks through to that combination's page: code, price, chapters, who is interviewed, what the grandchildren do. The client should be able to say "2B" and land there.
- Family Documentary vs Full Chorus slides must say the difference in words: together (banter, shared scenes) vs separately (depth, nobody else in the room).
- Sibling figures in the lead bubble are the same size. A sister is drawn with long hair.
- No LIST-struck discount unless Neil asks. Wealthy, keen clients get full price.
- Where options are many, step 01 of next steps is a down payment to lock a slot, with the detail on a call next week.
- If a two-parent family, give Mum her own quote on the why slide beside Dad's. Only quotes that exist in the transcript.
- Audio testimonials sit under the option they prove (H.P.'s clip under Separately), embedded and wired to play.

## File paths (fixed — do not prompt Neil for these)

**Sales call transcripts root:**
```
/Users/neiltayloradmin/Library/CloudStorage/GoogleDrive-neil@meandmyoldman.co.uk/Shared drives/Systems/03 Sale/02 Sales Call/
```

**Three-tier offer:**
```
/Users/neiltayloradmin/Library/CloudStorage/GoogleDrive-neil@meandmyoldman.co.uk/My Drive/FounderOS/02 Offer Optimization/Offer Optimization May-26/03 Neil's Latest Offer/
```

**Rule:** use the HIGHEST version number `MMOM_3-Tier-Offer_V*.md` in that folder (V7 beats V6). The offer changes — never assume V6 is current.

**Testimonials folder:**
```
/Users/neiltayloradmin/Library/CloudStorage/GoogleDrive-neil@meandmyoldman.co.uk/Shared drives/Systems/08 Delivery & Referrals/04 Testimonials/
```

**Cost model folder:**
```
/Users/neiltayloradmin/Library/CloudStorage/GoogleDrive-neil@meandmyoldman.co.uk/My Drive/FounderOS/02 Offer Optimization/Offer Optimization May-26/03 Neil's Latest Offer/
```

---

## Step 1 — Find the client folder

List the Sales Call folders and fuzzy-match the client name argument (case-insensitive, partial match is fine):

```bash
ls "/Users/neiltayloradmin/Library/CloudStorage/GoogleDrive-neil@meandmyoldman.co.uk/Shared drives/Systems/03 Sale/02 Sales Call/"
```

Folders are named `YYYYMMDD FirstName LastName`. If multiple matches, take the most recent (highest date prefix). Note the folder date.

---

## Step 2 — Read source files (do all four in parallel)

1. **Transcript**: Find the `.md` file inside the matched folder (ignore `.gdoc` files). Read it in full.
2. **Three-tier offer**: Read the full offer doc from the path above.
3. **Testimonials**: Run `ls` on the testimonials folder, take the file with the highest date prefix, read it.
4. **Cost model**: See Step 2b — run simultaneously with the above three.

---

## Step 2b — Read the cost model for current pricing (MANDATORY)

The cost model is the single source of truth for all pricing. Always check it before drafting.

Find the latest `.xlsx` in the Cost model folder (highest version number) and read the `📊 Summary` sheet. If a `2-Parent Pricing` sheet exists, read it too (see Appendix C).

```bash
python3 -c "
import pandas as pd, os, glob
folder = '/Users/neiltayloradmin/Library/CloudStorage/GoogleDrive-neil@meandmyoldman.co.uk/My Drive/FounderOS/02 Offer Optimization/Offer Optimization May-26/03 Neil'\''s Latest Offer/'
files = sorted(glob.glob(os.path.join(folder, '*.xlsx')))
path = files[-1]
print('Reading:', path)
df = pd.read_excel(path, sheet_name='📊 Summary', header=None)
for i, row in df.iterrows():
    if i > 20: break
    vals = [str(v) for v in row if str(v) != 'nan']
    if vals: print(i, vals)
"
```

> **STOP — THESE PRICES ARE WRONG. READ THIS BEFORE GENERATING ANYTHING.**
>
> The V8 tier figures that used to sit here (Bronze £1,750, Silver £3,800,
> Gold £8,000, and the 2P set) were superseded on 4 September 2026 and
> removed on 22 September 2026. They were roughly £650 under the current
> price for the nearest equivalent option. Do not reconstruct them from
> memory, from an old proposal, or from an archived copy of this skill.
>
> **Read `knowledge/offer/pricing.md` and take every figure from there.**
> It is the only current source. Margin-check any agreed price against
> Cost Model V10 (`1vN5YckOTYgne0yppRkfm2jYBjPp1ff6ug8gWntLeS8k`).

**The current ladder, one parent (LIST, per parent):**

| Option | What they're buying | LIST | Standalone value |
|---|---|---|---|
| A | Solo, no child interview | £2,400 | £7,000 |
| B | Solo, buyer interviewed | £3,150 | £8,500 |
| C | Children batched, one session | £3,350 | £11,000 |
| D | Children individually, 2 children baseline | £4,000 | £13,000 |

Option D adds £300 per child above the baseline of 2, value uplift £1,000 per
extra child. Two-parent LIST is 2.5% off double the one-parent LIST, rounded
up to the nearest £100 — confirm the exact figure in `pricing.md` rather than
calculating it here.

**Families never see A to D.** They see Hero Story (A and B), Family
Documentary (C), Full Chorus (D), with the metal name only ever as a
sub-heading. The brand name always leads.

**Hard override rule:** If Neil's prompt explicitly states a price or option, use that. In all other cases `knowledge/offer/pricing.md` is ground truth — never this file, and never a figure remembered from a previous proposal.

**No value-stack table, anywhere.** Per Neil's 7 September decision (carried into V9): no "Total Standalone Value" / "You Save £X" table, itemised or otherwise, for any option. One number per option — the price — full stop. If you catch yourself building a line-item table of what each session/chapter is "worth," stop, that's the retired V8 pattern.

---

## Step 3 — Transcript Analysis Protocol

Run all ten steps before writing a word of the proposal. Then output the pre-flight note (Step 3c).

### 3.1 — Buyer type

Identify which type this buyer is. It determines the emotional framing for the entire proposal.

| Type | Signal | Framing emphasis |
|---|---|---|
| **Biography Buyer** | Adult child (often daughter). Initiates because the parent never will. Emotionally responsible for the family. | Fear of regret. Pre-emptive action. "You don't need anyone else's agreement." |
| **Gift Buyer** | Buying for a spouse/partner whose parent is elderly or unwell. | Gift frame. Second-person throughout ("she'll hear her mother's voice"). |
| **Health-Scare Buyer** | Diagnosis or prognosis has made the window feel suddenly real. Urgency is already live — don't manufacture it. | The window. What's at stake in six months. |
| **Regret-Avoider** | Lost a parent already. Buying this for the remaining one. Knows exactly what the alternative costs. | "You already know what the alternative feels like." |
| **Milestone Buyer** | Birthday, anniversary, or reunion as the anchor. Time pressure is a date, not a health concern. | "She turns 80 in [month]. This is the gift." |

### 3.2 — Trigger event

What brought them to Neil? Quote the exact line from the transcript where this is clearest.

Look for: a diagnosis or health scare · a recent bereavement · a milestone event · a referral · a persistent sense that time is running out.

This quote goes on Slide 3.

### 3.3 — Dream state

What do they actually want to feel or have when this is done? Listen for:
- "I just want to know..." (curiosity about a parent's inner life)
- "I wish I'd asked..." (pre-emptive regret)
- "My kids would..." (next-generation thinking)
- "We've always been close but..." (desire to go deeper)
- "He never talks about..." (frustration with surface-level access)

Quote the clearest expression. This informs Slide 5.

### 3.4 — Pain points and fears

Extract 2–3 specific fear expressions verbatim. Common patterns:
- Parent is ageing or health is changing
- The stories will be lost
- Already lost one parent and knows the regret
- Sibling relationship is strained — this feels like a way to fix it
- The parent is a "closed book" — tells anecdotes but never goes beneath the surface

**CRITICAL UPDATE #3:** Do NOT show these pain points as a separate blockers slide early in the proposal. Save them for Slide 9 (cost of delay). The narrative flow is: pain point → dream state → show offer as solution → *then* address blockers and fears.

### 3.5 — Objections

| Objection type | Transcript signal | Diagnosis |
|---|---|---|
| Price | "That's a lot", "need to think", sibling cost-splitting mentioned | Logistics problem or genuine constraint? |
| Timing | "After Christmas", "when things settle down" | Real or avoidance? Name the cost of delay specifically. |
| Parent resistance | "He won't want to", "she's quite private" | Solvable. Parents almost always come round. Use Steve Millard testimonial. |
| Sibling alignment | "Need to check with my brother/sister" | Who is the actual decision-maker? Hero Story (with the buyer's own hour) removes this blocker entirely — it never needs sibling agreement to go ahead. |
| Overwhelm | Too many options, unclear next step | Simplify the path in Slide 3. |

A price objection is almost never purely about money. Identify the real fear underneath it.

### 3.6 — Family dynamics

Map the family:
- How many adult children? Names if given.
- Who is the emotional driver (will make this happen)?
- Who is the potential blocker (sceptical sibling, reluctant parent)?
- Are both parents alive? Which is the priority?
- Are grandchildren in the picture? Ages?
- Any estrangements, sensitivities, or topics to handle carefully?

**CRITICAL UPDATE #1:** Refer to people's parents as **Mum (FirstName)** and **Dad (FirstName)** throughout all analysis and proposal copy.

Example: "Mum (Linda)" or "Dad (James)" — not "Linda" or "your mum" alone.

**Two-parent flag:** If both parents are mentioned as subjects (not just alive), flag this in Step 3c and follow Appendix C before generating.

### 3.7 — Buying signals

Strong signals (close to yes):
- "I can picture exactly how it would be"
- Asking detailed questions about process, timeline, delivery
- Mentioning a specific date or occasion
- Asking "what happens next"

Weak signals (note but don't over-weight):
- General enthusiasm without specificity
- "I'll talk to my..." without a timeline

### 3.8 — Verbatim gold

Extract every quote that should appear in the proposal verbatim. Aim for 5–8. Tag each with where it lands:
- Single best quote → Slide 2 (emotional anchor)
- Trigger event quote → Slide 3
- Fear/pain quote → Slide 9
- Close quote → Slide 12

### 3.9 — Option recommendation

State: recommended option and why · alternative if relevant · pricing flexibility notes · sensitive topics.

There is no fixed default. The recommendation follows family shape, per `pricing.md` and V9:

- **No siblings mentioned, solo buyer, wants speed over depth** → **Full Chorus** is never right here — there's no one to give it to. Recommend **Hero Story** (Option B, the buyer's own hour woven in). This is the option that removes sibling-alignment as a blocker entirely, because it never needed sibling agreement to go ahead.
- **Siblings mentioned, family wants to be recorded together, or wants the simplest ask of a busy family** → **Family Documentary** (Option C) — one joint 90-minute sibling session, same finished documentary as Hero Story, just whose voices are in it changes.
- **Siblings who don't get on well, live apart, or "we wouldn't all say the same thing in front of each other"** → **Full Chorus** (Option D) — each sibling gets a private hour, no group dynamics, nobody holding back. Don't pitch this signal, hear it; the conversation leads you there.
- **No child interview wanted at all, genuinely just the parent's own story** → the appendix fallback (Option A, "Parent's story alone"). Never a headline slide, never anchored high, never presented as the cheap option — it's the quiet minimum for a family that has actively said they want nothing else.

Whichever option is recommended, present it as a complete, standalone experience in its own right, not as a step up from something smaller or down from something bigger. Hero Story specifically is never "the cheap option" — it is the full parent's-story documentary plus the buyer's hour, full stop.

**Single price, not dual options — CRITICAL UPDATE #11:** When siblings are involved, default to ONE recommended option with separate (not joint) sibling interviews as standard when the family shape calls for Full Chorus — never present a joint-session option and a separate-session option side by side ("Option A / Option B"). Two priced options force the prospect to do maths and second-guess themselves; one option with the best structure already built in removes that friction entirely. Explain the separate-interview benefit directly: sitting down alone, before recording, to really think about what you want to know about a parent is part of the value, not just prep for it. Kept separate, no one is shaping what they say around a sibling — no groupthink. Each person prepares, reflects, shares, and listens back to their own reflections and each other's afterwards. Siblings very often name this as one of the biggest transformations of the whole experience. Only recommend the joint (Family Documentary) shape as the default if the prospect explicitly said on the call that they want to be interviewed together, or the family shape signals above point there.

### 3.10 — Testimonial selector

Match 2–3 testimonials to this prospect's situation (see Appendix A for full matching table). One per slide. Pull exact wording from the testimonials file — never paraphrase.

---

## Step 3b — Three Hormozi elements (non-negotiable)

**1. Reason Why (closing summary slide — see below)**
One sentence on why the price is what it is. Direct. No false modesty, and no standalone-value comparison (there's no value-stack table to point back to any more). Example: "I take on five family projects a month. That's not a marketing line — it's how I can promise you that every session gets my full attention, from kickoff to delivery. The price reflects that model."

**2. Bonus expiry + booking discount (closing summary slide — see below)**
Calculate today + 7 days. Format: "Bonuses included if confirmed by [DATE]." Styled callout directly below the value stack rows — same visual level as the price, not a footnote.

**CRITICAL UPDATE #7:** If Neil explicitly mentioned a bonus on the call (e.g., "if you sign within a week, I'll include Audio Story Reels"), include that bonus in the callout. Make the one-week expiry explicit and specific.

**CRITICAL UPDATE #12 — urgency discount:** Alongside (or instead of) bonus items, offer a 5% discount on the recommended tier's price if the prospect books within one week of the call/proposal date. State the discounted price only in the private note to Neil (see Step 5) — do not print the discounted number in the client-facing HTML unless Neil has explicitly said to include it there. Default assumption: show the full price in the deck, keep the discount maths in the private note so Neil can offer it verbally or by follow-up if useful, not have it undercut the anchor price on the page itself.

**3. Cost of delay + guarantee (closing summary slide — see below)**
Don't assert urgency — argue it. One honest, precise statement about what waiting actually costs. Adapt to their specific situation — if health is a factor, name it. If memory concerns were mentioned, reference them. Use their own words. The Angus Watts line ("You always assume there will be more time. Now is the time.") is the strongest closer when it fits.

**Closing summary slide — CRITICAL UPDATE #13:** Bonuses, urgency deadline, and guarantee belong together on ONE dedicated slide near the end of the deck (immediately before the final "say yes" slide), not scattered across separate slides. There's no value-stack table any more, so structure it as: what's included (short list, no pricing per line) → the bonuses and when they expire → the investment price → the guarantee. This is the last piece of resistance-removal before the close, so give it its own full slide rather than compressing it.

**Guarantee copy — always use this framing unless Neil gives a different one for this client:** "If after your first recording this doesn't feel right for any reason, a full refund is issued immediately. No questions asked." (wording set by Neil 11 Oct 2026) Pair it with the positive-spin proof stat, pulled fresh from the latest count (do not hardcode a number that will go stale): "[N] families · [N] countries · 0 guarantees invoked." Frame as 100% progressed / 0% invoked — never phrase the guarantee defensively.

---

## Step 3c — Pre-flight output

Output this before generating the HTML:

```
PROPOSAL PRE-FLIGHT — [Client Name]
──────────────────────────────────────────
Buyer type:       [type from 3.1]
Option:           [Hero Story / Family Documentary / Full Chorus / appendix fallback] — [one sentence why]
Emotional anchor: "[exact quote from 3.8]"
Trigger event:    [from 3.2]
Key objection:    [from 3.5]
Slide 3 mode:     [Re-engagement / First-time]
Testimonials:     [which ones, which slides]
Watch-outs:       [two-parent flag / sensitive topic / sibling blocker / anything unusual]
──────────────────────────────────────────
Generating proposal now.
```

**Two-parent rule:** If there is a two-parent flag, STOP after the pre-flight note and ask Neil: "Two parents were mentioned — which option, and one parent or both?" Take the two-parent figure from `pricing.md`. Wait for the answer before generating.

For all other situations: output the pre-flight note and immediately proceed to generate. No waiting.

---

## Step 4 — Generate the proposal HTML

Read `references/slide-structure.md` for the exact HTML pattern for each slide. Use 6–12 slides — include only the slides that add genuine value for this prospect's situation; omit slides where you have nothing specific to say.

Build a single self-contained HTML file:
- Inline `assets/proposal-light.css` inside a `<style>` tag in `<head>`
- Inline `assets/deck-stage.js` at the bottom of `<body>`
- Load Google Fonts via CDN: `Inter` (300,400,500,600,700), `Marcellus`, `Cormorant+Garamond` (ital,wght@0,300;0,400;0,500;1,300;1,400;1,500)

**Personalisation is not optional.** Every placeholder must be replaced with real content from the transcript.

**CRITICAL UPDATE #2:** When addressing the prospect, always write to them directly as "you." Never use their first name in body copy. The prospect is reading this—addressing them by name mid-document feels unnatural and formal. The only places their name appears are: the cover title tag ("For [Name]") and the HTML `<title>` tag.

**Slide-by-slide rules:**

- **Build-up process slides (Neil, 16 Oct 2026):** when the buyer doesn't yet know how the experience works, walk it step by step using the Sturgess flow slides (`20260909 Henry Sturgess Proposal vfinal sent.html`): the parent's core sessions first, then one slide per added voice (buyer's hour, grandchild's hour, younger grandchildren's voice notes, wrap-up), each showing what that step adds. The value of each level should be visible before the price.
- **Price display (Neil, 16 Oct 2026):** show LIST struck through, with TARGET (from `pricing.md`, 5% off, rounded to the nearest £100 above the floor) as the price.
- **Approach slides (Neil, 29 Oct 2026, Ritchie):** no price and no chapter count anywhere in the approach section. Those belong to the pricing section. The approach slides only teach the experience, step by step.
- **"What that means" builds, it never jumps.** The bens list is top-aligned (`.bens{align-self:start}`), so lines from the previous slide stay exactly where they were and the new line appears beneath. One line per benefit, two at the absolute most. Each new line names what that step adds for the buyer (together = the banter and connection; separately = depth, each parent hearing each child uninterrupted).
- **Parents are the heart, not the first step.** Never word the build-up as an order of events ("Mum and Dad first", "where it starts"). The core slide is titled "The part that never changes" and that phrase is not repeated inside the graphic.
- **Iconography:** use the Hayward deck (`20261023 Duncan Hayward/20261023 Hayward Proposal.html`) figures, child badges and titles ("And here's where it gets interesting", "...and even richer"). No lettered bubbles (C, S) for people.
- **Decision slides as you go:** after the children slides, a slide setting together vs separately side by side with one benefit each, so the buyer picks before grandchildren come up. Grandchildren get their own decision slide (voice notes played live vs a joint interview). Then a recap slide with every option numbered on one page, so Neil can say "option 2 and option 6".
- **Pricing section shape:** one slide per main option (the process graphic, its key benefit, its deliverables, its price), then the summary of all options, where Neil stops and asks what he thinks. Price the client on the call: every option combination needs a single final figure Neil can turn into a Xero payment link.
- **Testimonials need a job.** Only include one where it answers a specific doubt at that point in the deck. Never as filler between sections, and never a "what you get / what you really get" slide by default.
- **Guarantee and proof stats:** read families, countries and hours from the Total Hrs sheet (`1njqBD96T5MLP4GGAK5_PTS-dAM6wX0peIF3AWOOhZA0`) every time. Never copy them from a previous deck.
- **The deck is about the buyer.** Never give Neil's own story (his dad, his voice) a slide. One passing line at most, only if it helps.


- **Slide 1 cover** — context tag from: INTRODUCTION (first proposal after a call) · RE-ENGAGEMENT (lapsed prospect) · GIFT (buying for someone else) · MILESTONE (birthday/anniversary anchor). Add one line naming the occasion.

- **Slide 2 quote** — their exact words from the call, verbatim. Select beats that build the case for whichever option Step 3.9 actually recommended for this family — siblings, multiple children, grandchildren, family stories that belong to more than one person, or (for a Hero Story recommendation) the buyer's own relationship to the parent.

- **Slide 3 mode:**
  - **First-time:** Name their trigger event exactly as it happened ("Your Mum (Linda)'s diagnosis in March", never "a health event"). State what the window is. What changes if they wait. Close with their own words.
  - **Re-engagement:** Name the old quote. Name the specific blocker that stopped them. Show THEN vs NOW. Name what they can say yes to today.

- **Hero Story identity line** — when Hero Story is the recommendation, use somewhere in the deck (compare-note section or immediately below its price): *"Hero Story is for people ready to act now, for their parent, alone or with your own hour woven in. It is not an entry-level product — it is a complete, standalone experience."* Never present it apologetically, and never call it the cheap option.

- **Slides 5–7 Option detail(s)** — one full slide for the recommended option: what it includes, the price, the specific benefit/differentiator for this family, and one matched testimonial folded into the slide (do not give the testimonial its own slide). No value-stack table — see the rule above, one number only.

  **No forced anchor order.** There is no Gold→Bronze→Silver equivalent here and nothing to retrofit one onto. Present the recommended option on its own full slide. Only give a second option its own slide if the transcript genuinely supports a real alternative (e.g. the family is torn between Family Documentary and Full Chorus) — don't manufacture a ceiling/floor pairing just to anchor the price. Sturgess and Catlin, the reference proposals, both run on a single clearly recommended option plus the appendix mention of the solo fallback, not a three-way comparison.
  - Appendix mention: if Option A (parent's story alone, no child interview) is relevant — e.g. the prospect asked directly, or it's clearly cheaper than what they expect — mention it briefly, low-key, near the end (Slide 8 or the closing slide), never as a headline slide and never anchored against the recommendation.
  - Slide 8: Summary comparison table only if the family is genuinely weighing two real options and a side-by-side would help them decide. Default to omitting it — most proposals need one clear recommendation, not a menu.

- **Option naming:** Always show the brand name next to the price, metal only as a sub-heading if at all — never lead with the metal.
  - ✅ "Hero Story — £[see pricing.md]"
  - ✅ "Family Documentary — £[see pricing.md]"
  - ✅ "Full Chorus — £[see pricing.md]"
  - ❌ Do NOT write "Bronze / Silver / Gold — £[see pricing.md]". Those names are retired, don't use them anywhere in client-facing copy.

- **Verify inclusions against `pricing.md` before writing Slides 5–7:**
  - **Hero Story (A/B):** A is the parent's story alone, no child interview, no wrap-up. B adds the buyer's own hour, woven in, plus the family wrap-up. Never includes other siblings.
  - **Family Documentary (C):** everything in Hero Story B, except the buyer's hour becomes one shared 90-minute joint session with every sibling, plus the wrap-up. Same finished documentary — what changes is whose voices are in it.
  - **Full Chorus (D):** everything in Family Documentary, except every sibling gets their own private hour instead of the joint session. 2 children baseline, +£300 and +1 chapter per child beyond 2.

- **Closing summary slide (bonuses + guarantee)** — use figures from Step 2b for the recommended tier. Include: standalone value total, bonus items with combined value and expiry callout (explicit date), investment price, Reason Why paragraph, and the guarantee block (see Step 3b). **Payment plan line:** include only for first-contact proposals (context tag: INTRODUCTION or MILESTONE). Do NOT include for re-engagement proposals (context tag: RE-ENGAGEMENT) — lapsed prospects who walked away on price should not see a payment plan offered upfront; it signals desperation. If they ask, address it in follow-up.

- **Slide 9 cost of delay** — argued not asserted. Specific to their parent's situation. Never vague. This is where pain points from 3.4 belong — NOT shown earlier.

- **Slide 9–10 CTA buttons** — CRITICAL UPDATE #9: All CTAs are payment-focused, never "book a call."
  - Under the recommended option's price, add a button: "Start [Option Name]" or "Get [Option Name]"
  - Example: "Hero Story — £[see pricing.md] / Start Now"
  - Link to payment/booking system (Stripe, Calendly, or email reply to Neil)

- **Slide 12 close** — do NOT address the prospect by name anywhere in the body copy. They are reading this — it feels unnatural to be called by name mid-document. The cover title tag ("For [Name]") and the HTML `<title>` tag are the only places the name appears. Repeat the recommended option's button in a footer (plus the appendix option's, only if it was mentioned earlier in the deck).

**CRITICAL UPDATE #8:** Never pre-empt sales tactics in copy. Remove any line that explains *why* a constraint exists.
- ❌ "That limit isn't there to create pressure—it's just how I manage my calendar."
- ✅ Omit. Just state the limit: "Available slots: 2 this month."
- ❌ "I'm offering a discount for this week only, not to rush you, but because..."
- ✅ Omit the disclaimer. Just: "Bonuses included if confirmed by [DATE]."

**Copy rules — see Appendix B for the full list. Key rules:**
- Never use: heirloom, keepsake, preserve, legacy (avoid), precious, priceless, heavy lifting, gift of voice, process (say "experience")
- No performed emotion ("truly special", "so meaningful")
- No over-qualification ("this might be...", "perhaps...")
- Never use the prospect's name in body copy — cover tag and HTML title only
- Present price without apology

---

## Step 5 — Save and output private note

**Save to:**
```
[matched_client_folder]/[YYYYMMDD] [FirstName LastName] Proposal.html
```
where YYYYMMDD = today's date.

**Update the CRM (since 30 Nov 2026, feeds the dashboard):** once Neil says the proposal has gone, set the deal to Proposal: `update deals set stage = 'proposal', value_pence = <quoted price in pence> where id = '<deal id>'`. Then hand the follow-up to `hustle` (one Trello card, the action, the Gmail follow-up draft). If `/call-done` already logged `proposal_sent`, only the value needs setting. Never mark Won here: Won is the deposit landing.

**Output this private note in the conversation (not in the HTML):**

```
## ⚠ PRIVATE NOTE FOR NEIL — DO NOT SEND TO CLIENT

Situation read: [2–3 sentences on what's really going on with this buyer]
Pricing flexibility: [what to offer if they push back — never reduce scope]

VOC phrases used verbatim:
  - "[quote]" → Slide [X]
  - "[quote]" → Slide [X]

Sensitive topics for follow-up: [anything to tread carefully on]

One-week booking discount (5% off recommended tier, do not print in the deck unless Neil says to):
  Full price: £[X] → Discounted price if booked by [today + 7 days]: £[X × 0.95, rounded]

Fill in before sending:
  ☐ Bonus expiry date (closing summary slide): [today + 7 days, calculated]
  ☐ Availability slots (Slide 11): how many open this month
  ☐ Next available month (Slide 11): [month name]
  ☐ Booking link (Slide 12): Calendly or booking link
  ☐ Session start dates (if relevant): any specific weeks mentioned on the call
  ☐ Guarantee proof stat: confirm current family/country/invoked count before using — do not reuse a stale number
```

**Then tell Neil:**
1. Full path to the saved file
2. **To view**: double-click (opens in browser), arrow keys to navigate
3. **To send as PDF**: File → Print → Save as PDF
4. One sentence: tier recommended and why
5. One sentence: the personalisation hook you led with

---

## Appendix A — Testimonial matching

One per slide. Exact wording from testimonials file only — never paraphrase. Attribution: *"Quote."* — First name, Relationship.

| Situation | Use |
|---|---|
| Price objection / "is it worth it" | Chris Walton — *"It's not really a decision. Just go and do it."* |
| Closed-book dad | Steve Millard — *"I've cried. I've laughed uncontrollably."* |
| Siblings / family reconnection | Leah — *"It definitely brought the siblings closer together."* |
| Health scare / diagnosis | Edward Finley — *"Each episode has been its own dopamine hit of joy."* |
| Gift buyer | Chris Walton — *"they were both almost speechless"* |
| Parent as hero / milestone birthday | Frank Watts family — *"Five hours later, he was still sharing."* |
| Wanting more depth / parent never opens up | Angus Watts — *"You always assume there will be more time. Now is the time."* |
| Values the experience over the output | Axel — *"The audiobook is just a result. The whole change happened throughout."* |
| Legacy / grandchildren | Laura Frith — *"It is going to be even more important for my children."* |
| Dad reluctant, mum enthusiastic | Jennifer Millard — *"The best thing we have done in years."* |

**Best all-purpose:** Steve Millard and Chris Walton. **Health-scare contexts only:** Edward Finley. **Values experience over output:** Axel.

---

## Appendix B — Copy rules

### Never use these words
heirloom · keepsake · preserve · legacy (avoid, use sparingly if at all) · precious · priceless · heavy lifting · gift of voice · process (always say "experience")

### Never do these things
- Inspirational-quote tone
- Corporate language ("deliverables", "engagement", "touchpoints")
- Performed emotion: "this is so meaningful", "truly special", "what a journey"
- Mortality-forward messaging without hope
- Over-qualification: "this might be...", "perhaps...", "you could consider..."
- Apologise for the price or preamble before stating it
- Use the prospect's first name anywhere in the body copy — the prospect is reading this and being addressed by name mid-document feels unnatural. Name appears only in the cover tag ("For [Name]") and the HTML `<title>`.
- Explain why constraints or limits exist (no "That's not to create pressure, it's just...")

### Always do these things
- Write like Neil talks — warm, direct, plain English
- Lead with their situation, not with the offer
- State price confidently
- Use verbatim quotes in quotation marks and italics
- Match testimonials to the specific situation, not just the sentiment
- Close with their own words
- Refer to parents as Mum (FirstName) and Dad (FirstName)

---

## Appendix C — Two-parent protocol

Two-parent interest is the most common source of pricing confusion. Handle precisely.

**When the transcript indicates interest in capturing both parents:**
1. Flag it in the pre-flight note
2. Stop and ask Neil which option applies before generating
3. Use the two-parent LIST prices in `pricing.md` — never invent a bundle price, and never reuse an old V8 2P figure

**Two-parent prices:** see the "Two parents (LIST)" table in `knowledge/offer/pricing.md` — Hero Story, Family Documentary and Full Chorus (2–4 children) all have two-parent LIST figures there. With two parents, the family wrap-up runs 1.5 hours instead of 1, and on Full Chorus each child sits a second private hour (one per parent), which is why Full Chorus's price and chapter count step up more than Hero Story or Family Documentary's do.

**Starting with one parent:** If the prospect wants to start with one parent only, generate the single-parent proposal. Flag in private note: "Two-parent interest identified. Two-parent LIST is in `pricing.md`. Mention only if they ask."

**Full Chorus signal (siblings interviewed separately, the two-parent-aware version of the old "Silver+" case):** Listen for: siblings who don't get on · geographical distance · one child who seems less involved · "we wouldn't all say the same thing in front of each other." Don't pitch it — hear it. The conversation leads you there.

**Snapshot is not a proposal bolt-on (Neil, 29 Sep 2026).** Never put Snapshot in a proposal deck, a bonus slide or a price summary, even though it sits in the bolt-on table in `pricing.md`. A buyer weighing a four-figure documentary does not need a second product to think about. If the family asks about it on a call, answer conversationally from `pricing.md`. Snapshot reaches families at the end instead, as the referral reward at the handover and through the Past Clients drip.

**Additional children on Full Chorus:** baseline is 2 children. Extra children beyond 2: £300/child, per `pricing.md`. Mention conversationally only if a family has 3+ children. Never put the per-child add-on maths in the proposal itself.

---

## THIRTEEN CRITICAL UPDATES — Summary

These changes reshape the proposal to be clearer, more direct, and prospect-focused:

1. **Parent naming (Mum/Dad FirstName)** — Section 3.6, Appendix B, all copy
2. **Write to prospect as "you"** — Never use their name in body copy; appears only in cover tag and HTML title
3. **No blockers on early slides** — Move pain points to the closing summary slide; flow is pain → dream → solution → objection handling
4. **One full slide for the recommended option** — no forced multi-tier walkthrough; a comparison table is optional and only added if the family is genuinely weighing two real options
5. **Verify option inclusions against `pricing.md`** — Hero Story (A/B) never has other siblings; Family Documentary (C) is a joint sibling session; Full Chorus (D) is separate sibling sessions
6. **Add option names next to prices** — "Hero Story — £[see pricing.md]", never the metal name as the lead ("Bronze/Silver/Gold" are retired)
7. **One-week bonus expiry explicit** — If mentioned on call, include it as a dated callout on the closing summary slide
8. **Never pre-empt sales tactics** — Remove disclaimers that explain *why* a limit exists
9. **CTA is payment, not "book a call"** — Buttons link to payment/booking, not another call
10. **No forced anchor order, no value-stack table** — Present the recommended option on its own; Option A (solo, no child interview) only gets a brief low-key mention as the appendix fallback, never a headline slide
11. **Single price, not dual options** — When siblings are involved, default to one recommended option with the right interview shape (joint for Family Documentary, separate for Full Chorus) built in as standard. Never present two priced options side by side.
12. **One-week booking discount (5%)** — Offer alongside bonuses; keep the discounted number in the private note, not printed in the client-facing deck, unless Neil says otherwise.
13. **Bonuses + guarantee share one closing slide** — What's included → bonuses + expiry → investment price → guarantee, all on one dedicated slide right before the final close, not scattered across the deck.

## Track-record numbers

Families, hours and countries come from the [Total Hours, Families & Countries tracker](https://docs.google.com/spreadsheets/d/1njqBD96T5MLP4GGAK5_PTS-dAM6wX0peIF3AWOOhZA0/edit), copied into `knowledge/offer/business-stats.md`. Never quote them from memory, from an old draft or from a figure written in this file. Open the tracker, compare it with business-stats.md, and if they differ tell Neil before using either.

## Word choices (Neil, 2 Nov 2026)

In anything written as Neil, say "passed" or "passed away", never "died" or "dead": "died" is too confronting. Say "craft", never "cut", for what he does to a recording: the work is craft, art and connection, and "cut" sounds forensic and clinical. This is Neil's own wording only. Never alter a client's or prospect's verbatim quote, and an editor brief may still say "cut" for a literal edit.

## Snapshot copy

Any copy about Snapshot (a post, email, page, slide, carousel, pitch, newsletter line, DM) starts by reading `knowledge/voice/VOC_Snapshot.md` in full. Use the guests' own words from it, verbatim and attributed, for why they did it, who it is for, the price and length feedback, and how they describe it. Never invent a Snapshot quote, and never use a guest's words in client-facing copy without Neil's yes on that quote.
