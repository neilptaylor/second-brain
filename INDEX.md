# Index

## In the brain

| Area | Path | What it holds |
|---|---|---|
| Identity | `README.md` | Who Neil is, beliefs, customer, voice |
| Voice | `knowledge/voice/VOICE_PROFILE_Neil_Taylor.md` | Master voice profile and brand rules |
| Voice of customer | `knowledge/voice/VOC_Intelligence_System.md` | VoC intelligence system |
| Voice of customer, Snapshot | `knowledge/voice/VOC_Snapshot.md` | Why Snapshot interviewees want it captured, verbatim, added to every run |
| Offer | `knowledge/offer/pricing.md` | Confirmed per-parent ladder, Sept 2026 |
| Christmas 2026 offer | `knowledge/offer/christmas-2026-offer.md` | Who gets what, 23 December deadline, referral rules |
| Lessons | `knowledge/lessons.md` | Every correction Neil has made, logged as rules |
| Systems | `knowledge/systems-map.md` | Which tool connects to what |
| Sales funnel tracking | `knowledge/sales-funnel-tracking.md` | Discovery, sales call and win definitions, /call-done, dashboard numbers |
| Skills | `skills/` | 23 skills: content, sales, delivery, ops |
| Automations | `workflows/scheduled-tasks/` | 22 scheduled tasks |

## Skills by job

**Content** — linkedin-post, linkedin-engagement, instagram, newsletter, lead-magnet, carousel, visual, alex-hormozi-youtube

**Sales** — hustle (sales, lead gen and network follow-ups), sales-strategist, voice-check, proposal, podcast-pr

**Delivery** — new-client, client-folder-setup, onboarding-complete, onboarding, editor-briefing, VukFinance (pay and log Vuk's invoices)

**Ops** — morning, weekly-action-plan, voice-profile-refresh, form-response-to-doc

## Still living outside the brain

These are the next things to pull in or decide about.

- **Claude.ai synced skills** at `~/.claude/skills/synced/...` — as of 22 Sep 2026 every skill in `skills/` is symlinked into `~/.claude/skills/`, so Claude Code runs the repo copy and edits here are live. The Claude.ai web app still runs its own synced copies and will drift until they are re-uploaded by hand.
- **Drive Cowork folder** `Google Drive/My Drive/Mega Claude Cowork/` — as of 22 Sep 2026 its CLAUDE.md and lessons log are frozen pointers to this repo, and the 34 lessons were imported to `knowledge/lessons.md`. It stays the home for assets: `About Me/`, `Projects/`, `Templates/`, `Proposals/`, and `Claude Outputs/` for anything Claude writes there. Skills there are still duplicated and will drift.
- **Airtable CRM** `apprk3RUXdvZNJ8TF` — live operational data. Stays in Airtable, but the brain should hold a schema note.
- **client-handover skill** at `~/.claude/skills/client-handover` — local only, not synced, not yet copied.
- **Advisor corpora** at `~/src/advisors/` — one folder per advisor (Hormozi, Chris Donnelly, Matt Gray, Lara Acosta) holding books, YouTube, docs, vault and lead magnets, kept current by weekly scheduled tasks (`workflows/scheduled-tasks/*-sync`). Map of what each holds and which skill to use: `knowledge/advisors.md`. Reference libraries, not Neil's own thinking.
- **HyperFrames video skills** — general tooling, probably does not belong in the brain.
- **Google Docs** — warm leads playbook, sales scripts, JournoRequest tracker, music library and image bank sheets. Referenced, not mirrored.
