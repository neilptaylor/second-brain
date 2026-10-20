# Advisors: when Neil names one, read the whole corpus

Updated 2026-10-20. Each advisor is one folder under `~/src/advisors/` holding every source we have. Neil names the advisor, the matching skill loads, the skill reads all the sources below, never a subset. Every answer ends with one line: sources used, sources missing.

| Advisor | Skill | Folder | Sources in |
|---|---|---|---|
| Alex Hormozi | `hormozi` (YouTube slice: `alex-hormozi-youtube`) | `~/src/advisors/alex-hormozi/` | 4 books in full text, techniques checklist, Money Models digest, YouTube Jan to Oct 2026 (Steve Wade's repo via symlink) |
| Chris Donnelly | `chris-donnelly` | `~/src/advisors/chris-donnelly/` | YouTube, `docs/` (LinkedIn Bible, Lead Gen Blueprint, Outbound Templates, Lifestyle Business Playbook), `newsletters/` (Step by Step), `vault/` and `vault-text/` (cheat-sheet vault, 435 files), `searchable/` (Searchable.com public content, AIO/AEO/GEO) |
| Matt Gray | `matt-gray-youtube` | `~/src/advisors/matt-gray-youtube/` | YouTube both channels (backlog distilling), `docs/` (workshop transcript, 12 Founder OS docs, 87 Founder OS course files), about 53 of 279 videos distilled so far |
| Lara Acosta | `lara-acosta` | `~/src/advisors/lara-acosta/` | YouTube, `sessions/` (Neil's three sessions with her, full transcripts), `linkedin/` (posts added by hand) |
| Claude advisor | `claude-advisor` | `~/src/advisors/claude-advisor/` | Posts on Claude use, filtered |

Gaps are listed per advisor: Hormozi in `COVERAGE.md`, Donnelly in `lead-magnets.md`, Matt Gray and Lara in each folder's `NOTE`. Check them before claiming an advisor "has not covered" something.

Refresh: weekly `*-sync` scheduled tasks handle YouTube. YouTube rate-limits (HTTP 429) leave a few new videos for the next run. Headless `claude -p` distilling must run from Neil's own terminal, not from inside a Claude Code session, where it hangs.
