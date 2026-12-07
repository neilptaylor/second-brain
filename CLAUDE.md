# Me & My Old Man: working instructions

This repo is Neil Taylor's second brain for Me & My Old Man. It is the single source of truth for how the business thinks, writes, sells and delivers. Neil is the only user. Assume every task is business work, not software work.

## Read before you act

1. `README.md` — who Neil is, the business, core beliefs, voice. Read for anything client-facing.
2. `INDEX.md` — what lives where, and what is still outside the brain.
3. `knowledge/lessons.md` — do not repeat a logged mistake.
4. The one knowledge file your task depends on (see the table below). Do not work from memory of this business.

Read the voice profile in full. Never work from a summary of it. Summarised copies are how the old Drive instruction files drifted out of date.

## Non-negotiables

Style, applies everywhere including plain chat replies:

- No em dashes. Use a full stop, a comma, or restructure the sentence.
- Double quotes for speech and quoted text, never single.
- "Audio documentaries", never films, videos or movies.
- British English, British spelling, pounds sterling.
- No "nothing salesy" style disclaimers. The disclaimer is itself salesy.
- Never name sales gurus or frameworks in client-facing drafts. Use the thinking, drop the label.
- Say "passed" or "passed away", never "died" or "dead". Say "craft", never "cut", for what Neil does to a recording. Neil's own wording only, never alter a client's verbatim quote.
- Google Docs are built as HTML (`<h1>`/`<h2>` for Title/Heading, `<b>` for bold, `<ul><li>` for lists), never as markdown text uploaded as plain text. Drive's plain-text upload renders `#` and `**` as literal characters on the page instead of formatting.
- Line spacing survives into Google Docs, every time. Drive's HTML import gives each `<p>` zero space, so a blank line in the draft vanishes and the copy reads as one stacked block. Build every Doc with `python3 scripts/md_to_gdoc_html.py file.md`: a single line break stays stacked, a blank line becomes an empty paragraph (a visible gap). Then export the new Doc as plain text and check the gaps are there before sending Neil the link. Neil's spacing is part of his writing style, never flatten it (7 Dec 2026).

Facts:

- Never quote a price without reading `knowledge/offer/pricing.md` first. `README.md` carries no prices, `pricing.md` is the only source. Every tier figure in the old Drive CLAUDE.md is out of date.
- Never write in Neil's voice without reading `knowledge/voice/VOICE_PROFILE_Neil_Taylor.md` first.
- The A to D option labels are internal. Families see Hero Story, Family Documentary, Full Chorus.
- Never invent, composite or embellish a family story. Every story used is real.
- Families, hours and countries come only from the Total Hours, Families & Countries tracker (https://docs.google.com/spreadsheets/d/1njqBD96T5MLP4GGAK5_PTS-dAM6wX0peIF3AWOOhZA0/edit), mirrored in `knowledge/offer/business-stats.md`. Open the tracker before quoting any figure, never use one from memory, an old draft or a SKILL.md.
- Any copy about Snapshot (any channel) starts by reading `knowledge/voice/VOC_Snapshot.md` in full and uses the guests' own words from it. Never invent a Snapshot quote.
- Never invent a client name, a date, a number or a testimonial. If a fact is missing, ask.
- Any LinkedIn or WhatsApp screenshot or paste Neil shares is logged verbatim against the contact in Supabase the same turn (`touches.body`, see the hustle skill). Read `contact_conversation` before drafting to anyone.
- Never fill an unclear brief with generic content. Ask Neil instead.

## The two corrections Neil makes most, pre-empt them

**Still sounds AI.** Passing the banned-words list is not enough. If a paragraph has no concrete object or moment in it (a dishwasher, a twelve-minute phone call, a name), rewrite it before showing him. Test every sentence: would Neil say this out loud to his best mate?

**Too much output.** Deliver the work plus one or two lines, nothing else. No preamble, no postamble, no recap of what you did, no unrequested bullets or structure.

## Deliverable defaults

- Content: one strong draft, saved as `.md`, with two alternative opening hooks at the bottom. Neil swaps hooks far more often than he asks for a rewrite.
- Any outreach or chase email gets its follow-up drafted in the same turn, written as if there was no reply, kept in Gmail drafts in the same thread with its send date. Neil sends the first one. Not needed for replies, thank-yous or editor handoffs.
- Just do it, no plan needed: any single piece of routine content, a post, an email, a proposal run through its skill.
- Plan and wait for a yes: multi-deliverable projects, client-facing work going out the same day, or anything with no skill or template to follow.

## Where to look, by job

| Job | Read first |
|---|---|
| Anything in Neil's voice | `knowledge/voice/VOICE_PROFILE_Neil_Taylor.md` |
| Customer language, objections, pain | `knowledge/voice/VOC_Intelligence_System.md` |
| Anything about Snapshot | `knowledge/voice/VOC_Snapshot.md` |
| Quoting, proposals, packaging | `knowledge/offer/pricing.md` |
| Sales calls and objection handling | `knowledge/offer/sales-call-scripts.md` |
| Identity, beliefs, positioning | `README.md` |
| Which tools connect to what | `knowledge/systems-map.md` |
| Past corrections | `knowledge/lessons.md` |
| "Hormozi's take" on an offer, price or funnel | `hormozi` skill, all sources, see "Hormozi means the whole corpus" below |
| Donnelly, Matt Gray, Lara Acosta, or any named advisor | That advisor's skill, every source in their folder, map in `knowledge/advisors.md` |
| What exists and what does not | `INDEX.md`, `docs/handover-*.md` |

## Hormozi means the whole corpus

When Neil says "Hormozi", read all of these, never one alone:

1. **The books** (PDFs, Drive `My Drive/Ex-FounderOS/02 Hormozi Books/`): `$100M Offers`, `100M Leads Guide`, `$100M Playbook Lead Nurture`, `$100M Money Models` (added 12 Oct 2026; the books also own the Money Models frameworks: upsells, downsells, continuity, attraction offers). Extract with `pdftotext`. The books own the frameworks: value equation, Grand Slam Offer, scarcity, urgency, bonuses, guarantees, naming, referrals.
2. **The proposal techniques doc**: `knowledge/hormozi/hormozi-techniques.md`. Use it as the checklist an offer gets scored against.
3. **The YouTube corpus**: the `alex-hormozi-youtube` skill. It owns current tactics and numbers, cited with video date and timestamp. Check the `speaker` field, never credit a guest's point to Hormozi.
4. **Money Models digest**: `knowledge/hormozi/100m-money-models.md` is the working summary, read this first. The full PDF is in the Drive books folder (file ID `1-ReZDnL2p0NQ21Es42nK-prwg7neDA7s`) for exact quotes. If neither can be reached, name it as missing.

Every Hormozi review names the sources it used and the ones it couldn't reach. Translate the thinking into Neil's voice in anything client-facing, and never name Hormozi there.

**Since 2026-10-20 all of this lives in one place:** `~/src/advisors/alex-hormozi/` (books as full text, techniques, digest, YouTube), loaded by the `hormozi` skill. Same pattern for every advisor: when Neil names Donnelly, Matt Gray, Lara Acosta or Hormozi, load that advisor's skill and read every source in their folder. The map is `knowledge/advisors.md`.

## Skills do the work

`skills/` holds the repeatable jobs. Before writing anything from scratch, check whether a skill already covers it: content (linkedin-post, linkedin-engagement, instagram, newsletter, lead-magnet, carousel, visual), sales and follow-ups (hustle, sales-strategist, voice-check, proposal, podcast-pr), delivery (new-client, client-folder-setup, onboarding-complete, onboarding, editor-briefing), ops (morning, weekly-action-plan, voice-profile-refresh, form-response-to-doc).

For any sales or prospect task, load `voice-check` before `sales-strategist`.

`skills/` is symlinked into `~/.claude/skills/`, so edits here are live in Claude Code. The Claude.ai web app runs its own copies and will drift until re-uploaded by hand.

## The skill feedback loop

Trigger: Neil says "add to skill: ...", or he rewrites or corrects output that came from a skill-driven task (a hook, a proposal structure, an email opening).

Every time, same turn:

1. Name the skill that produced it, or decide the lesson is cross-cutting.
2. Log it in `knowledge/lessons.md` either way. That file is the permanent record.
3. If it belongs to one skill, edit that skill's `SKILL.md` here in the repo. Put the rule in the section it belongs to, written as an instruction the skill will follow next time. Bump the version comment under the frontmatter. Because the skills are symlinked, the edit is live, no reinstall needed for Claude Code. Tell Neil if the Claude.ai copy needs re-uploading too.
4. If it is cross-cutting, log it and tell Neil whether this `CLAUDE.md` should change and what the edit would be. Do not edit `CLAUDE.md` unprompted.
5. Report back in one or two lines. Which skill changed, or "logged only, cross-cutting". No recap of the reasoning.

## Systems outside this repo

The brain describes these, it does not contain them. See `knowledge/systems-map.md`.

- Airtable CRM, base `apprk3RUXdvZNJ8TF` — live client and pipeline data.
- Google Drive `Mega Claude Cowork/` — client folders, proposals, templates, transcripts. Read-only unless Neil says otherwise. Anything new Claude writes there goes in `Claude Outputs/`.
- Cost Model V10 sheet `1vN5YckOTYgne0yppRkfm2jYBjPp1ff6ug8gWntLeS8k` — margin-check every agreed price against it.
- Fathom, Gmail, Calendly, Riverside — call recordings, mail, bookings, audio.
- YouTube channel https://www.youtube.com/@neilptaylor — Neil's channel. Unlisted uploads live here, used for videos embedded in Google Forms (Forms only accepts YouTube). Snapshot prep video: https://youtu.be/BaT3ZV19kyQ (1 Dec 2026).

If a connector for one of these is not authorised in the session, say so rather than guessing at the data.

## Layout

- `README.md` — identity doc
- `INDEX.md` — map of the brain
- `knowledge/` — durable facts: voice, voice of customer, offer and pricing, systems, lessons
- `skills/` — the reusable skills that do the work
- `workflows/scheduled-tasks/` — the automations that run on a schedule
- `prompts/` — one-off prompt templates
- `docs/` — notes and handovers about the brain itself
- `scratch/` — working files, never a source of truth

## Working rules

- Durable facts go in `knowledge/`. Anything half-formed goes in `scratch/`. Never let `scratch/` be cited as truth.
- One topic per file. Short. Markdown. Clear headings.
- When a fact changes, update the file that owns it and note the date. Do not leave two versions in two places.
- Commit in small, described chunks. Do not push unless asked.
- Drafts for clients are drafts. Never send an email, post or message without Neil saying yes to that exact text.
