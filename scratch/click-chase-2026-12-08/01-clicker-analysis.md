# Click chase: who clicked, 8 Sep to 8 Dec 2026

Source: Kit filter_subscribers (active, clicked since 8 Sep), link clicks on 18 broadcasts, Supabase contacts. Pulled 8 Dec 2026. Raw rows in `clickers.json`.

## Headline numbers

- 95 active subscribers clicked at least once in three months.
- 12 clicked a Calendly link. None of them booked from it.
- 16 clicked the Christmas page.
- 10 clicked a Snapshot link, nearly all past clients.
- 67 clicked a story, clip or podcast link. Most of these were single clicks in the week they joined (10 to 18 Sep, John O'Leary podcast).
- Three people did most of the clicking: Jason 17, Susan 16, Lisa 15. All three are US, from the 107 Questions download via John O'Leary, all three clicked Calendly, and none has ever replied.

## Links that pulled clicks (broadcasts)

| Broadcast | Link | Unique clicks |
|---|---|---|
| Melvin Edwards podcast (18 Sep) | YouTube episode | 17 |
| John O'Leary 1 (11 Sep) | YouTube, /liveinspired, Spotify, Apple, Instagram | 10, 9, 7, 7, 7 |
| a card for under the tree (13 Nov) | /christmas, LinkedIn post, Calendly 30min | 9, 9, 8 |
| A shoebox of lizards (16 Oct) | Drive clip, Calendly 20min | 9, 4 |
| Every Sunday since she was seven (9 Oct) | Conversation Playbook doc | 7 |
| "I only hear from him..." (2 Oct) | Bring It Up guide | 6 |
| Snapshot drips (2 and 8 Oct) | Snapshot video, /snapshot-f5k | 5, 5 |
| Your dad isn't going to write that memoir (23 Oct) | Calendly 20min | 4 |
| Cold wk2 to wk4, last-chance emails (Nov to Dec) | /christmas, LinkedIn | 1 to 3 each |

What this says: **people click proof**, meaning a real family on video or audio. They click Calendly when it sits under a story, not when it's the main ask. The Christmas emails in late November pulled 1 to 3 clicks each, down from 9 on 13 Nov.

## Data warnings

1. **Scanner clicks.** Some "clicks" land 15 to 60 seconds after the 07:05 send, on work email domains (plu-financial, rwjbh.org, msu.edu, gtshvac). These are probably corporate link scanners, not people. Treat a click within a minute of send on a work domain as unproven. Affects Liam, Ben Noifeld, Missy, Greg and some of Susan's.
2. **`{{affiliate_url}}`** shows up in every broadcast with up to 10 clicks. It's the Kit footer badge, not your content. It inflates click counts and should be ignored.
3. Sequence clicks (Drift, Welcome) count towards a person's total, but Kit can't break them down by link per person. Where the category is blank, the click came from a sequence email.

## Scanner test (8 Dec)

The test: a person clicks one or two links, hours later. A security scanner clicks every link in the email, including the "Built with Kit" badge in the footer that no reader clicks, usually within a minute of delivery.

13 Nov "a card for under the tree" had 4 links: Calendly, LinkedIn, /christmas, Kit badge.

| Person | Calendly | LinkedIn | /christmas | Kit badge | Last click vs 07:05 send | Verdict |
|---|---|---|---|---|---|---|
| Liam (plu-financial) | yes | yes | yes | yes | 4 Dec: 07:05:40, all 3 links incl. badge | Scanner |
| Katy (edelman) | yes | yes | yes | yes | 07:05:36 | Scanner |
| Fernando (bbdperfectstorm) | yes | yes | yes | yes | 08:07:30 | Scanner (delayed gateway) |
| David Tennant (tonbridge-school) | yes | yes | yes | yes | 07:06:32 | Scanner |
| Saadia (sevenoaksschool) | yes | yes | yes | yes | 07:08:58 | Scanner. Her school rewrites every link through url41.mailanyone.net/scanner (visible in her 23 Jun auto-reply). |
| Jason (ymcaspbc.org) | yes | yes | yes | yes | badge clicks on 13 Nov and in Calendly emails | Scanner |
| Lisa (accessdevelopment.com) | yes | yes | yes | yes | 07:27:03 | Scanner |
| Susan (msu.edu) | no | 4 Dec | no | yes | 4 Dec 07:06:18 | Scanner |
| Ben Noifeld (plu-financial) | | | | badge clicked | 4 Dec 07:05:46 | Scanner |
| Julie (gmail) | yes | no | yes | no | 13:29, six hours later | **Real person** |
| Laurel (yahoo) | yes | no | no | no | 14:13 | Real, but unsubscribed 1 Dec |
| Brian (gmail) | no | no | yes | no | 13:57 | Real |

Every Kit badge clicker since September: Heather, Susan, Lisa, Jason, Liam, Ben, Katy, Steve Millard, Geoff, Keith, Vishal, Natasha, Zoe, Heidi, Harry Tyler, Simon Pinks. Treat their click counts as noise.

**So "reached for the diary" is really one live person: Julie.** Jason, Susan and Lisa's 15 to 17 clicks are a machine. Their 23 of 23 opens probably are too.

## Draft pathways (to confirm in the Q&A)

| Pathway | Rule | People |
|---|---|---|
| A. Reached for the diary | Clicked Calendly, never booked | Jason, Susan, Lisa, Julie, Liam, Saadia, Katy, Fernando, David Tennant |
| B. Christmas lookers | Clicked /christmas, no Calendly, not a client | Reena, Susu, Brian, Christine, Serena |
| C. Watched the work | 2+ clicks on stories or podcast, no Calendly | Darce, Missy, Heather, Jody, Helen, Tricia, Greg, Tony, Jodie, Maria, Judy, Brooke, C Martin, James, BP, Scott, Ken, Rogan, Bill, Mary |
| D. Past clients: who else? | Finished, Won, Parent/Child of a client | Richard Beard, Michael and Lesley Marsh, Keith Smith, Ben Noifeld, Steve Millard, Laura and Jane Frith, Ed Finley, Emma Fletcher, Luke and Cathy McMullan, Heidi Johansson, Henrietta, Geoff, Gill Taylor, Ann Sturgess, Sam, Neil (test) |
| E. One click, long ago | Single click, September, no other signal | About 40 US 107Q sign-ups. No personal chase. They go into the v3 router. |
| Already live elsewhere | Open deal or recent 1:1 | Sapna (Warm, emailed today), Lex (Hot), Zoe (WhatsApp 25 Nov), Joanna (did it themselves), Veronique and David Tennant (lapsed), Vishal, Natasha, Su, Lucy, Jen, Jo, Linda, Alex, John, Emily, Geaspar, Lee |
