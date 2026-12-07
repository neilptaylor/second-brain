# Clip library for first outreach, 7 Dec 2026

Draft. Built from the live /clip page (opened in a browser 7 Dec) and Drive file names and folders. No clip content was taken from scratch. I have not watched the clips, so the "covers" column comes from titles, folders and the VOC file. Anything marked **check** needs Neil.

## What exists now

**Live /clip:** one Drive embed, "Standing the Test of Time (WhatsApp)" (`1EdXifkfXSlKDQ8IbKdwq71LvdEUhoNTl`). Abel and Keith Smith. Heading "A clip from one of the documentaries", two buttons (book a 30 minute chat, homepage). No way to show a different clip.

| # | Clip (Drive) | Who speaks | Angles it covers | Consent |
|---|---|---|---|---|
| 1 | Standing the Test of Time (WhatsApp) `1EdXif…` | Abel Smith (son) on Keith (dad) | Son, dad. Keith's "I could love them even more" (VOC) is the answer to a "what's the point" dad, **if** it is in the clip | **Check**, live already so likely yes |
| 2 | Clip A, Griffiths, Geoff on dad warming up `1vKAzy…` (Drip clips folder) | Geoff Griffiths (son) on Vaughan | Son, dad, guarded dad who softened (heart bypass, VOC) | **Check**. Geoff's Snapshot is F5, the documentary is not |
| 3 | Clip B, Griffiths, Nicola on Geoff and dad at the pub `1eP4BY…` | Nicola Griffiths (daughter) | Daughter, dad, siblings | **Check** |
| 4 | Clip C, Josephides, the olive story nobody had heard `17ZQWw…` | Josephides family | Cyprus. Trickier past: Eleni on her dad's childhood ("pulled out of it… very abusive environment", VOC). Daughter | **Check**, sensitive |
| 5 | Tillett set (folder `1g4wzc…`): Mum's Letter From Bombay, Ice From India, Be Happy, Squirrels at Tea Time, The A to Z, I Ran Out of Hypnotics, A Cat With Nine Lives | Tillett family | Mum, India. Best "mum" option found | **Check** |
| 6 | Siblings Montage Testimonial Dec-26 `1ISu31…` | Siblings (family not in the file name) | Sibling who needs convincing | **Check** |
| 7 | Delphine Dumont Testimonial Dec-26 `12gdY6…` | Delphine (Axel in VOC on "tying the knot again") | Siblings, big age gap | **Check** |
| 8 | Jessica Noifled Testimonial Dec-26 (captioned) `1h-RTF…` | Jessica | Unknown, **check** | **Check** |
| 9 | Can You Press My Button, Please `1S-6Uv…`, Standing Room Only `1pgCbh…` | Best family (from folder/lessons) | Dad (Colin, health scare), **check** | **Check** |
| 10 | Snapshot clips and What They Say v3 (Emma, Ed, Geoff, Edd, Laura, Sam) | F5 guests | Snapshot only, not a parent documentary | **Cleared** (Founding Five) |

Out: "H's Perspective" audiogram (voice masked, H.P. consent not held, lesson 30 Oct). "Family, Love & Decisions" `1EewjY…` (retired 1 Dec).

YouTube @neilptaylor: not audited, no connector reached it this session. **Check** for unlisted uploads before building.

## Gaps

- **Mum told by a son.** Tillett covers mum, but no clip found of a son on his mum.
- **Welsh, South African, American.** No clip found with a confirmed nationality beyond Cyprus and India. Do not label any clip Welsh from a surname. Neil to name the families (tracker has 16 countries).
- **Shy or private parent.** Nothing tagged for it. Geoff's "warmed up" may serve, **check**.
- **"What's the point" parent.** Only Keith's quote, and I can't confirm it is in clip 1.
- **Consent.** Founding Five consent covers Snapshot only. Every documentary family above needs a yes, per the 13 Oct rule (confirm per family before a story goes in an email).

## Recommended shortlist (7)

| Key | Clip | Send to |
|---|---|---|
| `dad-son` | 1 Smith | Sons, default for rugby mates |
| `dad-softened` | 2 Griffiths A | Dad who keeps it in, "he won't open up" |
| `dad-daughter` | 3 Griffiths B | Daughters, families with several kids |
| `mum` | 5 Tillett, Mum's Letter From Bombay | Anyone asking about mum, Indian heritage |
| `hard-past` | 4 Josephides C | Parent with a rough childhood, Cypriot or Greek families |
| `siblings` | 6 Siblings Montage | The sibling who needs convincing |
| `what-point` | gap, make from Keith Smith's recordings | "Dad says what's the point" |

Nationality clips (Welsh, South African, American) get added only when Neil names a family that has consented.

## How /clip serves them

One page, a `c` parameter picks the clip, no `c` keeps today's Smith clip.

`https://meandmyoldman.co.uk/clip?c=dad-son&utm_source=email&utm_medium=email&utm_campaign=sales-chase&utm_content=<name>-<MMDD>-clip`

Example: `?c=dad-daughter&utm_source=email&utm_medium=email&utm_campaign=sales-chase&utm_content=coogs-1208-clip`. An unknown key falls back to Smith. Each clip gets its own one-line intro under the heading.

## Draft Lovable prompt (not sent)

> On the /clip page only, make the clip selectable by a URL parameter `c`. Keep the layout, heading style, both buttons and the footer exactly as they are.
>
> Add a small lookup in the page code, key to {Drive file ID, intro line}:
> - `dad-son`: 1EdXifkfXSlKDQ8IbKdwq71LvdEUhoNTl, intro [Neil to write]
> - `dad-softened`: 1vKAzyRatnssbQ6mN07wh5uQWZg8ak1pZ, intro [Neil]
> - `dad-daughter`: 1eP4BY59pMNluY0LCHTAHSCEeXQcsyUpv, intro [Neil]
> - `mum`: [Drive ID of Mum's Letter From Bombay], intro [Neil]
> - `hard-past`: 17ZQWwobuSSuNvVOt2IQVSpuvQMX03IVc, intro [Neil]
> - `siblings`: 1ISu31_YZfgXe8EIMQ3roqSrsc3vDeZyC, intro [Neil]
>
> Read `c` from the query string. If it matches a key, embed `https://drive.google.com/file/d/<ID>/preview` in the existing player and show its intro line under the heading. If `c` is missing or unknown, show the current clip (1EdXifkfXSlKDQ8IbKdwq71LvdEUhoNTl) and the current intro. Leave every other query parameter (the utm_ tags) untouched in the URL so analytics still records them, and carry them on to the "Book a 30 minute chat" link. Do not add a menu or list of other clips to the page. Do not change any other page. Save as a draft, do not publish.

Before this goes to Lovable: each Drive file must be set to "anyone with the link", consent confirmed for each family, and intros written in Neil's words.
