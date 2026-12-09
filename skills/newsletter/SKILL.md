---
name: newsletter
description: "Write newsletter emails for 'Stories That Matter' by Me & My Old Man. Use this skill whenever the user asks to write, draft, plan, or create newsletter content, email sequences, email waves, subscriber emails, or any email marketing content for the Me & My Old Man brand. Also use when the user mentions 'Stories That Matter', 'wave planning', 'email series', 'subscriber nurture', or asks to write emails that build trust with family-story audiences. Trigger even if the user just says 'write the next email' or 'plan the next wave' without explicitly mentioning newsletters."
---
<!-- 9 Dec 2026: any Kit draft is built with content_tree native blocks (get_sequence_email_schema first), never raw HTML, so Neil can edit it. Hyperlink natural words, no bare URLs. -->

# Newsletter Skill — Neil Taylor / Me & My Old Man
## Version 2.1 — August 2026
<!-- v2.8, 2026-12-07: Google Docs keep Neil's line spacing, built with scripts/md_to_gdoc_html.py (Neil: the spacing kept disappearing and cost him time). -->
<!-- v2.7, 2026-12-07: house style. Subject and preview in lower case, no full stop on the preview. Stacked lines for lists and runs of short sentences, a blank line only between beats, "Neil" on its own line (Neil, Kit Drift rebuild). -->
<!-- v2.6 — 2026-11-23: audience rule. Friday newsletter goes to everyone incl. Seg: In Progress; campaigns exclude Buyer, Won, Seg: In Progress, Seg: In Sales (Neil). -->
<!-- v2.5 — 2026-11-04: Snapshot copy must read knowledge/voice/VOC_Snapshot.md first (Neil). -->
<!-- v2.4 — 2026-11-02: added the track-record numbers rule (families, hours, countries come from the tracker, never memory). -->
<!-- v2.3, 2026-09-23: lifted the ban on "snapshot". Snapshot is now a product name, so the word is fine to use. -->
<!-- v2.2 — 2026-09-22: Replaced hardcoded families/hours figures with a pointer to knowledge/offer/business-stats.md, the new single source of truth (updated by new-client each time a client is won). -->
<!-- v2.1 — 2026-08-04: added Kit performance data (last 90 days + broadcast history) to ground the go-deeper and subject-line rules in real numbers, not just theory. Formalised the LinkedIn-to-newsletter repurposing move as an explicit step. Folded in the one genuinely useful idea from Lara Acosta's Session 3 (email as an owned, compounding asset) while explicitly rejecting her urgency/FOMO launch-sequence language, which conflicts with Neil's hard rules. -->


**Google Docs keep the line spacing.** Build any Doc of this copy with `python3 scripts/md_to_gdoc_html.py`, never one `<p>` per line. Stacked lines stay stacked, a blank line between beats becomes an empty paragraph. Export the Doc as plain text and check the gaps before sharing it. Same spacing goes into Kit: a stacked run is one paragraph with line breaks, each beat its own paragraph.

---

## What the data actually says (Kit, last 90 days, checked 4 Aug 2026)

Three findings. Use these to settle any dispute with the older guidance below.

**Opens are already excellent — the problem is clicks, and it's concentrated in one email type.** Account-wide open rate is 53.6%, well above Lara's "30-50% is good" benchmark and above most personal-brand averages. Click rate sits at 2.6%. The two best-performing individual emails this year were craft/process pieces — "Why I never start with 'how did that make you feel?'" (8.47% CTR, 116 clicks) and "The Sunday I wish I'd pressed record" (7.66% CTR, 114 clicks) — both Behind the Mic pillar, both paired with a subject line that promises an insight rather than a story. Meanwhile several pure Transformation/story emails landed at 0% clicks despite 53-58% opens: "He came to tell me about his life," "What most dads actually want for Father's Day," "I didn't know that about him," "He thought it would be a couple of hours." **The pattern: story-only emails earn the open but the go-deeper doesn't land — either it's genuinely bolted on, or a story-only email isn't the right vehicle for a click at all.** When writing a pure Transformation email, don't force the same go-deeper mechanic used elsewhere; consider whether presence alone (no click ask) is the honest job for that email.

**List growth is close to flat — this is a top-of-funnel problem, not a writing problem.** 246 subscribers, only 7 net new in 90 days (33 joined, 26 cancelled). The newsletter is retaining and engaging the people already on it; it isn't bringing new people in. That's not something a better email fixes — it's downstream of how many people see a Lead-gen LinkedIn post and comment for the resource. Keep the LinkedIn Lead-gen cadence (one/week) protected; it's now doing double duty as the newsletter's growth engine, not just LinkedIn's.

**Vulnerability + specificity is still the single best-performing combination.** The highest all-time open/click pairing in the account is "I've been too scared to send this for 11 months" (75.3% open, 16.85% CTR). This matches the LinkedIn analytics finding almost exactly — personal, specific, slightly risky material outperforms polished or seasonal content in both channels.

---

## Before you write a single word

1. **Read the voice profile.** Open `About Me/VOICE_PROFILE_Neil_Taylor.md`. Not as a checklist — as a sensibility. You are writing as a poet who learned business mechanics, not a marketer who learned to be emotional.

2. **Read the LinkedIn skill** (`About Me/skills/linkedin-post/SKILL.md`) for the shared voice rules and four content pillars. The newsletter and LinkedIn share the same emotional architecture. LinkedIn expands into newsletter; newsletter can spark LinkedIn.

3. **Know which mode you're in.** There are three distinct newsletter jobs — a Wave (multi-email series with a narrative arc), a Single Email (standalone weekly), or a Subject Line / Preview Text session. Each has its own rules.

---

## THE BUSINESS PURPOSE — NEVER FORGET THIS

The newsletter is **not entertainment**. It has a commercial role.

Every email must do three things:

1. **Build trust** — give something genuinely worth reading, no purchase required
2. **Build credibility** — demonstrate depth, real family stories, lived experience
3. **Move one step further** — via a single, natural, low-friction go-deeper offer

**A go-deeper element is non-negotiable in every email.** Not a hard sell. Not a command. A door, clearly labelled, standing open at the end of an email worth reading.

### The key metrics

- **Open rate** — driven by subject line quality and sender trust. Track every send. A falling open rate is an early warning. Fix the subject line first, then check send frequency.
- **Click rate** — driven by the go-deeper offer and how naturally it flows from the email. Low click rate = the offer didn't earn the click, or it didn't feel like the right next step for that email's emotional arc.
- **Reply rate** (secondary) — high reply rate = deep resonance. "Hit reply and tell me one thing" is the invite. Replies are the proof of trust.

When drafting: write the subject line with open rate in mind. Write the go-deeper with click rate in mind. Write the body with reply rate in mind.

### Go-deeper options (rotate — choose the one that fits the email's emotional logic)

| Option | When it fits |
|--------|-------------|
| **Lead magnet** (107 questions) | Any email about what to ask / voice loss / where to start / the parent who thinks they have nothing to say |
| **Recent podcast appearance** | When the episode covers the same theme — link with one line of context |
| **A specific LinkedIn post** | When the email references content Neil has already published |
| **A Reel or clip** | When there's a short video that deepens the same insight |
| **Discovery call** | When the email lands on transformation / readiness / "I want this for my family" |
| **Waiting list** | When capacity is limited or a new cohort is coming |

### How to write the go-deeper so it doesn't feel bolted on

It must grow from the email's closing line — not arrive as a separate sales note.

> **Email ends on "you still have time" → lead magnet is the first step:**
> "If you want to start — I made a list of 107 questions to ask your parent while you still can. They're free: [link]"

> **Email ends on transformation → discovery call is the natural door:**
> "If you want this for your family, the way to start is a 30-minute conversation. Calendar here: [link]"

> **Email references a specific post or Reel:**
> "I posted about this on LinkedIn last week — the comments thread is worth a look: [link]"

**Position:** after the body has landed, before the sign-off. One sentence or two. Link-bearing. Never a header. Never a bullet list of benefits.

**Never:** put it in the opening or middle of the email. Never repeat it twice. Never make it the subject of the email — it's the last thing said, not the reason for writing.

---

## The LinkedIn-to-Newsletter handoff

The most natural creative flow: a LinkedIn post sparks the newsletter.

**How it works:**
- A LinkedIn post (Pillar 1–4) lands well — it names something, earns replies, resonates
- That post is the seed. The newsletter takes the same truth and goes deeper
- LinkedIn is the hook. The newsletter is the room you walk into after
- The go-deeper offer in the newsletter can loop back to that LinkedIn post, a Reel, or a podcast that covers the same ground

**Repurposing, as a concrete step (do this before writing from scratch):** When Neil is short an idea for the week's email, check the last 1-2 weeks of LinkedIn posts for the one that earned the most saves/comments/reposts. That post is the seed — don't reuse it verbatim. LinkedIn is the idea compressed for scroll; the newsletter unfolds the same truth across mixed paragraph lengths, with room to earn the reader before asking anything of them. This is the single fastest route to a strong email when the well feels dry, and it means most weeks don't require a new idea, just an unfolding of one that already proved itself.

**The key shift:**
- LinkedIn: one idea, compressed, formatted for scroll
- Newsletter: one story, unfolded, formatted for reading
- LinkedIn closes with a hard CTA (Save / Repost / Comment / Follow). Newsletter closes with a soft go-deeper — a door, not a command.

**What doesn't transfer:**
- The one-line paragraph format. Newsletter uses mixed paragraph lengths.
- The hard CTA mechanics. Newsletter CTAs are softer: a link, a question, a gentle invite.
- The hook compression. Newsletter can earn the reader across 600 words before asking for anything.

---

## The three modes

### MODE 1: SINGLE WEEKLY EMAIL

One email. Standalone. Part of ongoing trust-building.

**Purpose:** Maintain presence. Deepen connection. Give something worth reading. Always leave one clear door open.

**Structure (the natural arc):**
1. **Scene** — a specific, domestic, recognisable moment. Never an abstraction. Always the thing itself.
2. **Underneath** — what's actually going on beneath the surface. The drift. The thing unsaid.
3. **Try this** (optional) — one small, specific action. One human thing.
4. **Go deeper** — one natural, earned offer. See above. Position just before the sign-off.
5. **Tease** (optional) — a single line pointing toward next week's email.
6. **P.S.** — the most important moment in the email. Neil's most vulnerable material lives here. Not a sales hook — the quiet thing said after stepping back from the mic.

**Format:**
- Subject line: specific, domestic, slightly unfinished. "We talk about the dishwasher." Not: "5 ways to connect with your parent."
- Preview text: completes or deepens the subject. Under 90 characters.
- Opening: "Hey," — always lowercase, always a comma
- Body: mixed paragraph lengths. Long builds pressure, short drops the floor.
- Go deeper: brief, natural, after the body close and before "Neil". One or two lines with the link.
- Sign off: "Neil" — just that.
- P.S.: always. Carries the emotional weight.

---

### MODE 2: WAVE (MULTI-EMAIL SERIES)

A themed sequence of 4–6 emails with a shared through-line. Each stands alone but accumulates meaning. The Drift series is the gold standard.

**What makes a wave work:**
- One coherent theme, named precisely
- Emotional escalation: Email 1 names the problem softly. Email 5 earns the invitation to act.
- Go-deeper offers escalate across the wave: Emails 1–3 → lead magnet / content. Emails 4–5 → discovery call / waiting list.
- The CTA doesn't arrive fully until the arc has been earned.

**Wave architecture:**

| Email | Job | Emotional note | Go deeper |
|-------|-----|---------------|-----------|
| 1 | Name the thing | "That's my family" | Lead magnet or related content |
| 2 | Reframe the thing | "I hadn't seen it that way" | Lead magnet or podcast |
| 3 | Show what's underneath | "I wonder if my parents..." | Related post or Reel |
| 4 | Unexpected dimension | "I didn't see that coming" | Podcast or related content |
| 5 | The invitation | "Someone has to go first" | Discovery call, warm and clear |
| Bridge | Transition | Exhale | Waiting list or soft re-invite |

**Spacing:** Day 0 (welcome), Day 3, 10, 17, 24, 31. Then bridge. Then weekly.

---

### On the welcome sequence specifically

**Correction, 4 Aug 2026:** the Welcome Series is not a single email — it's Email 0 ("The moment I knew I had to do this," Kit id 2590996, 59.1% open / 22.7% click) chained straight into **The Drift** sequence (Kit id 2666400, 9 emails, Feb 2026 build, 53.2% open / 3.89% click average), which is Neil's real Day-1-onward welcome flow. Full breakdown in `Claude Outputs/VOC Research/MMOM_Kit-Performance-Analysis_2026-08-04.md`.

Don't treat "build a welcome sequence" as a from-scratch task — it already exists and mostly works. What the data actually shows: opens hold steady across all 9 Drift emails (49-63%, no real drop-off), but clicks collapse on emails 3 ("What your mum would say about you"), 4 ("I thought this was about Dad's stories. I was wrong."), and 9 ("Two Chats: Tears & Chuckles") — all three read as pure reflection with no clear reason to click through, the same pattern the regular newsletter shows on story-only sends. Email 5 ("Someone has to go first") is the strongest performer in the sequence on both metrics — it's the direct-invitation email, arriving after four scene-setting emails, and it's proof the earn-then-ask structure works when Neil does it. There's also a genuinely empty, unpublished placeholder sitting between Email 0 and Drift Email 1 (subject still reads "Write a compelling subject...") — the single easiest fix available, since it's not a writing problem, just an unfinished draft.

If asked to improve the welcome flow: look at emails 3, 4, and 9 first (add a natural go-deeper, or accept they're pure-presence emails and stop expecting a click from them), fill or delete the empty placeholder, and don't rebuild what's already working in emails 1, 2, 5, 6, 7.

---

### MODE 3: SUBJECT LINE + PREVIEW TEXT

When Neil needs options before sending. Produce 3–5 variants, different approaches — not just different words.

**Subject line principles:**
- Specific and domestic beats clever and abstract
- Slightly unfinished creates itch
- Never a listicle headline for regular newsletters
- Under 50 characters preferred for mobile

**House style (Neil, 7 Dec 2026):** subject and preview are all lower case, and the preview has no full stop: "we talk about the dishwasher" / "that's the level we're at". This applies to broadcasts, sequences and drips.

**Good examples:**
- "We talk about the dishwasher" / "That's the level we're at." ✓
- "A dream about a green tweed jacket" / "It came out of nowhere. Four hours in." ✓
- "Someone has to go first" / "It's probably you. And that's a good thing." ✓

---

## The five content pillars

**Pillar 1: The Drift** — The natural pull-apart. Nobody stopped loving each other; life just got full.

**Pillar 2: The Questions** — The mechanics of depth. What to ask. How to listen.

**Pillar 3: The Transformation** — Real moments from real sessions. The green tweed jacket. The sibling connection nobody saw coming.

**Pillar 4: The Now** — Gentle urgency without alarm. The window is open; it doesn't announce when it's closing.

**Pillar 5: Behind the Mic (email-only)** — The craft of this work. What Neil notices in a session. The art of listening. This pillar lives in the newsletter, never LinkedIn.

---

## Soft sells — how to do it right

**The go-deeper offer IS the soft sell** — it just doesn't announce itself as one. One per regular weekly email. The explicit discovery call ask doesn't fully land until Email 5 of a wave or in seasonal sequences — but it's always available as the natural door for readers who are ready.

**What a Neil go-deeper looks like:**
> "If you want to start — the 107 questions are free: [link]"
> "If this is where you are, the calendar is here: [link]"
> "I talked about this on [podcast] last month: [link]"

**What it never looks like:**
- "Stop reading and book the call."
- "2 spots left. Don't let another Christmas pass."
- Checkmark lists of benefits
- Urgency language on a £4,800 emotional experience (unless scarcity is genuinely real)

---

## The tone guardrails — the Christmas audit

Patterns to avoid:

**Pattern 1: The countdown to catastrophe** — "Christmas 2024: you think 'I should ask.' Christmas 2028: Dad's gone." Fear without hope as destination.

**Pattern 2: The maths framing** — "Let me show you some uncomfortable maths." Signals "I am now persuading you."

**Pattern 3: The command close** — "Stop reading and book the call." Neil's audience responds to being seen, not commanded.

**Pattern 4: Emoji-heavy formatting** — One emoji in a P.S. as a rare touch. Never as visual structure.

**Pattern 5: "I'm trying to wake you up"** — Neil is peer-to-peer. The moment he sounds like a coach delivering a wake-up call, it stops being Neil.

---

## Voice mechanics for email

**Opening:** Scene-first. Never a framing device.

**Paragraph rhythm:** Long builds pressure, short drops it. Bold sparingly — for real emphasis only.

**Line spacing (Neil, 7 Dec 2026, his writing style):** a list, or a run of short sentences, sits on stacked lines with no gap between them. A blank line goes only between beats. "Neil" sits on its own line with a blank line either side. In Kit, build a stacked run as one paragraph with line breaks inside it, never as separate paragraphs.

```
The kids' health.
The weather.
If the boiler man had been.
Then I was at pick-up.

Twelve minutes. Not one real thing said.
```

**The try-this action:** One per email maximum. Specific, low-barrier, doable this week.

**The go-deeper:** Comes after the body has earned it. One or two sentences. Link-bearing. No header. No benefit list. Just an open door.

**The P.S.:** Neil's most vulnerable material. An engagement ask, a soft re-invitation, or the most personal moment of the whole email. In a wave Email 5 the P.S. can carry the CTA — but even then, it's earned.

---

## Hard rules — never break these

### Banned words and phrases
Never use: preserve, legacy (mostly), heirloom, keepsake, treasure, for posterity, process (say "experience"), "stopped me cold," "stopped me in my tracks," "gold" (as exclamation), "sit with," achieved, "hold space for," "audiobook" (say "audio documentary"), "how it landed"

### Banned punctuation
**No em dashes (—).** This is Neil's anti-AI writing policy. Replace with: commas for parenthetical asides, periods for sentence breaks, colons before elaboration. Restructure if needed. Never use an em dash anywhere in copy, subject lines, preview text, or P.S. lines.

### Banned moves
- Never use fear without hope — fear is the doorway, never the destination
- Never composite or fictionalise family stories
- Never point fingers — always "we," never accusatory "you"
- Never lead with the product
- Never use American-style hard-sell cadence
- Never include the go-deeper offer more than once per email
- Never put the go-deeper in the opening or middle — only after the body has landed
- Never sell before earning trust

### Biographical facts
- Neil's dad (Patrick) passed March 2021. Son born six days later, middle name Patrick. Son is 5.
- Neil's mum is alive, 75, recently moved, in "brilliant nick."
- Neil lives near Barcelona. Audience is UK-based.
- Hours/families/countries figures live in `knowledge/offer/business-stats.md` — always read it fresh, never reuse a remembered number. Experience costs £4,800.
- The newsletter is called Stories That Matter.

---

## What to produce

### For a single email brief:
```
Subject: [the subject line]
Preview: [preview text]

[The email, formatted as it would appear in an inbox]

---
Email type: [standalone / wave position]
Pillar: [which pillar this serves]
Emotional arc: [what the reader should feel at the start vs. end]
Try-this action: [the one specific thing, if used]
Go deeper: [which funnel element, the link placeholder, and why it fits this email's arc]
Click target: [lead magnet URL / Calendly / podcast / specific post — placeholder if not known]
P.S. note: [what the P.S. is doing and why]
Suggested swaps for Neil: [2–3 specific places to replace with real detail]
```

### For a wave plan:
```
Wave name:
Through-line: [one sentence]
Emotional arc: [Email 1 → Email 5]
Go-deeper escalation: [what funnel offer each email carries]
Spacing: [Day 0/3/10/17/24/31]

[For each email:]
Email [N] — [title]
Subject / Preview / Job / Scene or story / Try-this / Go deeper / Tease / P.S.
```

### For subject lines only:
Five variants, three approaches, recommended choice with brief reason.

---

## The litmus test

> "Does this sound like something Neil would actually send — or does it sound like an AI imitating a thoughtful newsletter writer?"

- Is there a specific, domestic, recognisable detail in it?
- Does it make the reader feel something, or explain why they should feel something?
- Could it be forwarded to a sibling?
- **Does the go-deeper feel earned, or bolted on?** If bolted on — the email hasn't earned it yet, or it's the wrong offer for this email's arc. Rewrite it.
- Does the reader feel understood, or sold to?

**The go-deeper test:** Read the last 3 lines including the offer. Does it feel like one human saying "if you want to go further, here's how"? Or does it feel like a conversion sequence? If the latter — rewrite it.

The soul comes from Neil. The structure comes from here. Leave room for him to make it his.

## Track-record numbers

Families, hours and countries come from the [Total Hours, Families & Countries tracker](https://docs.google.com/spreadsheets/d/1njqBD96T5MLP4GGAK5_PTS-dAM6wX0peIF3AWOOhZA0/edit), copied into `knowledge/offer/business-stats.md`. Never quote them from memory, from an old draft or from a figure written in this file. Open the tracker, compare it with business-stats.md, and if they differ tell Neil before using either.

## Word choices (Neil, 2 Nov 2026)

In anything written as Neil, say "passed" or "passed away", never "died" or "dead": "died" is too confronting. Say "craft", never "cut", for what he does to a recording: the work is craft, art and connection, and "cut" sounds forensic and clinical. This is Neil's own wording only. Never alter a client's or prospect's verbatim quote, and an editor brief may still say "cut" for a literal edit.

## Snapshot copy

Any copy about Snapshot (a post, email, page, slide, carousel, pitch, newsletter line, DM) starts by reading `knowledge/voice/VOC_Snapshot.md` in full. Use the guests' own words from it, verbatim and attributed, for why they did it, who it is for, the price and length feedback, and how they describe it. Never invent a Snapshot quote, and never use a guest's words in client-facing copy without Neil's yes on that quote.


## Who gets what (Neil, 23 Nov 2026)

- **Friday newsletter** (stories, what Neil has been up to, credibility, podcast appearances): send to the whole list, including Seg: In Progress. New clients should get it.
- **Campaigns** (Black Friday, Christmas, anything asking for the next step down the funnel): exclude Buyer, Won, Seg: In Progress and Seg: In Sales. Say so in the broadcast description so the exclusion is set in Kit's UI.
