---
name: no-show
description: "Neil's one line when a prospect doesn't turn up to a discovery or sales call. 'no-show [name]' marks the call no_show in Supabase, drafts the 15-minutes-in nudge in the Calendly confirmation thread, and tags them in Kit so the Day 2 and Day 6 rebook chasers send themselves; also "[name] rebooked" removes the tag. Use when Neil says 'no-show', 'no show', 'didn't turn up', 'they haven't joined', 'DNA [name]'. Email only, never WhatsApp."
---
<!-- v1.2, 9 Dec 2026: Kit emails built as content_tree native blocks, never HTML; links are hyperlinked words, not bare URLs. -->
<!-- v1.1, 9 Dec 2026: email 1 replies to "Two families, before tomorrow"; emails 2 and 3 moved to Kit (tag Sales: No-show, automation 2416992), break by removing the tag, evening sync clears it. -->
<!-- v1.0, 9 Dec 2026: built after Ollie (9 Dec, 10:00 discovery) looked like a no-show and then joined late. Neil: no WhatsApp, no "confirm your booking" messages, he marks the no-show himself, nudge 15 min in, then Day 2 and Day 6. -->

# No-show

Neil is the trigger. Calendly and the dashboard can't tell a no-show from a late joiner, so Neil says it and you do the rest. Drafts only, Neil sends.

`no-show Ollie`

## Before you draft anything

1. **Check they really haven't come.** A late joiner is not a no-show (Ollie, 9 Dec, joined late). Look at the Fathom recording for the slot if you can. If the call is under 15 minutes old, say "give it till :15" and stop.
2. **Channel is email, in the existing thread.** Never WhatsApp, text or LinkedIn for a no-show. They already had the Calendly reminders and the "Link for our call in 1hr" email. A "confirm your booking" style message is banned (Neil finds them annoying).
3. Load `voice-check`, read `contact_conversation` for them in Supabase, and read `knowledge/voice/VOICE_PROFILE_Neil_Taylor.md`. Use their first name exactly as it appears in the Calendly booking.
4. Rebook link: the same Calendly event type they booked (Family Story Discovery Session: https://calendly.com/meandmyoldman/30min-family-story-discovery-session). For a Making It Happen no-show use that event's link from `knowledge/systems-map.md`. Show the full URL in the draft.

## What to do

1. **Supabase** (project `qzyriepsoxfcnziydobk`): find the booked call for the deal and set `status = 'no_show'`. A trigger keeps the deal dates in step. Do not mark the deal lost.
2. **Email 1, the nudge. Neil sends it now (15 minutes into the call).** Gmail draft as a reply in the "Two families, before tomorrow" thread (the last email they got, so it points them at that content). Read that email first and make the line match what is in it:

> Hi {first},
>
> Looks like the day got in the way, no problem. If you're still up for it, you can jump on here: {meet link from the booking}.
>
> Or pick another time that works better: {rebook link}
>
> And if you haven't watched the two families yet, they're a good way in before we talk: {link from that email}
>
> Neil

3. **Emails 2 and 3 are automatic, in Kit.** Tag the person `Sales: No-show` (tag 27074048, `tag_subscriber` by email; create the subscriber first if they aren't in Kit). Automation 2416992 "No-show chase" does the rest:
   - Day 2, 9am UK: sequence 3006380 ("You did the hard part"), only if the tag is still on.
   - Day 6, 9am UK: sequence 3006381 ("The link doesn't expire"), only if the tag is still on.
   - Day 7: adds `Heat: Warm` and `Stage: Drip` (the router picks a drip) and removes the tag.
   Nothing to draft in Gmail for 2 and 3. Both are generic on purpose.
4. **Hustle bookkeeping.** Supabase action "No-show chase running in Kit", due Day 6, no Trello card needed. Park the deal after Day 7.

## "[name] rebooked" or "[name] replied" (Neil, any session)

Remove `Sales: No-show` from them in Kit (`remove_tag_from_subscriber`, subscriber id from `get_subscriber`). The tag check before each send stops the chase. Then handle the reply or the new booking through hustle as normal. Say "removed from the no-show chase" in one line.

The 6pm evening sync does this unasked: for everyone holding `Sales: No-show`, it checks Calendly for a new booking and Gmail for a reply since the tag went on, removes the tag if either exists, and lists them in the Tomorrow card.

## Rewrite rules

The three templates are the skeleton. Before showing Neil, swap anything generic for something true from the thread or the booking (their parent, what they wrote on the form). Never invent a detail. No "no pressure", no "just checking in", no disclaimers about the message itself.

## Report

One or two lines: what is drafted, and the three send dates.
