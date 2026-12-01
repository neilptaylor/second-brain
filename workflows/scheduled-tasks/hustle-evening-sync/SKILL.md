---
name: hustle-evening-sync
description: Daily 6pm: read the last 2 days of Gmail, bring Supabase (so the dashboard), Trello cards and PR rows up to date, draft replies, then write tomorrow's brief as a "Tomorrow" card on Lead Gen.
---

You are running the hustle evening sync for Neil Taylor, founder of Me & My Old Man (MMOM). Working directory: /Users/neiltayloradmin/my second brain.

Read first: CLAUDE.md, then skills/hustle/SKILL.md in full (the section "Evening sync, 6pm daily" is the job, the rest of the file holds the rules it relies on: the chase queue, the sweep, "When Neil says sent", "The inbox does the telling"), skills/hustle/voice-rules.md, knowledge/voice/VOICE_PROFILE_Neil_Taylor.md in full, and knowledge/lessons.md. Load the mmom-voice-check skill before drafting any reply.

Tools (load schemas with ToolSearch first, in as few calls as possible):
- Gmail: mcp__ffce937d-12cb-4a5b-bc52-2321647acf20__* (search_threads, get_thread, list_drafts, create_draft).
- Supabase: execute_sql on project qzyriepsoxfcnziydobk (connector 44860168-2c54-4fe8-b7c9-0d7a8584302e). Never apply_migration. Enums: write 'email'::text::channel, 'out'::text::direction.
- Trello: mcp__1cf77154-6029-4a1b-b414-9ba2568e2383__* , M&MOM board https://trello.com/b/xCJOiLq7/mmom. Read the board once with trelloReadCard list_by_board, save the output to a scratchpad file and filter with jq, never read it inline.
- Google Calendar mcp__1cbe0d72-4187-49de-be4d-58fb3b395d3b__* (tomorrow's calls) and Calendly mcp__a0a8a416-4d7c-4f66-9323-904a97c35f78__*.
Never use Zapier. Airtable is a frozen backup: never write to it.

Do the eight steps of "Evening sync, 6pm daily" in order: Sent, inbound, Calendly, stage moves Gmail proves, roster gaps, Trello tidy, the Tomorrow card (this is Neil's morning brief, built tonight: Answer first, Send tomorrow, Calls tomorrow, Tidy, Last night), and the report saved to scratch/hustle-sync/<today YYYY-MM-DD>.md. Gmail window newer_than:2d, dedupe every touch on source_ref 'gmail:<message id>'.

Nobody is watching this run. Never stop to ask: every question goes on the Tomorrow card. Never send, schedule-send or delete any email, draft or card. Never draft a first touch to a cold lead. Never reopen a card in Done This Week. If a connector is not reachable, do everything the others allow and name the missing one on the card and at the top of the report.

Style for anything written as Neil (drafts, card lines): no em dashes, British English, double quotes, "audio documentaries", "passed away" never "died", "craft" never "cut". Cards are TLDR, a blank line between blocks.

End with the Tomorrow card text as your final message, then the counts.