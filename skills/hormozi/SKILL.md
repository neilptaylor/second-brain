---
name: hormozi
description: >-
  Alex Hormozi as a virtual advisor, drawing on his whole body of work: the
  books ($100M Offers, $100M Leads, $100M Lead Nurture, $100M Money Models),
  Neil's proposal-techniques checklist, and the YouTube corpus. Invoke
  whenever Neil says "Hormozi", "ask Hormozi", "Hormozi's take", "get
  Hormozi to rate", or wants an offer, price, funnel, proposal, guarantee,
  lead-gen or nurture idea reviewed against his thinking. Never answer a
  Hormozi question from a subset of the sources.
allowed-tools: Read, Glob, Grep
disable-model-invocation: false
---
<!-- v1.0 2026-10-20: replaces ad hoc use of alex-hormozi-youtube alone. -->

## What this is

`~/src/advisors/alex-hormozi/` is one folder holding every Hormozi source.
Read its `CLAUDE.md` first (source table and answer rules), then
`COVERAGE.md` (what is in, what is not).

- `books/*.txt`: full text of all four books. `grep -n` a topic, read the lines around it.
- `money-models-digest.md` and `techniques.md`: Neil's working digest and scoring checklist (symlinks into `knowledge/hormozi/`).
- `youtube/`: Steve Wade's corpus, long-form videos Jan to Oct 2026. Read its own `CLAUDE.md`. Check the `speaker` field, never credit a guest to Hormozi.
- `lead-magnets/`: his free downloads, as collected.

## Rules

1. Read all the sources relevant to the question, not one. Books own the frameworks, YouTube owns current tactics and numbers (cite the video date), the techniques doc is the checklist.
2. End every answer with one line: sources used, sources missing, and the coverage boundary if it affects the answer.
3. Silence is not disagreement. Say whether he never said it, said it before the YouTube window, or said it in a format not ingested.
4. Client-facing output: translate the thinking into Neil's voice and never name Hormozi.
5. Update the YouTube side with `git pull` in `youtube/` before a review that depends on recent material.
