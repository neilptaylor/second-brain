# /clip page: the clip library

Owner of how meandmyoldman.co.uk/clip works and which clips it can show. Update this file every time a clip is added, swapped or retired. Started 7 Dec 2026.

## How it works (once the Lovable change is live)

One page. A `c` parameter in the link picks the clip. No `c`, or an unknown one, shows the default (Smith).

`https://meandmyoldman.co.uk/clip?c=<key>&utm_source=email&utm_medium=email&utm_campaign=sales-chase&utm_content=<name>-<MMDD>-clip`

The UTM tags still record who clicked. Pick the clip that matches the person you're writing to.

## Live clips

| Key | Clip | Family | Send it to | Hosted | Consent |
|---|---|---|---|---|---|
| (default) `dad-son` | Standing the Test of Time | Abel and Keith Smith | Sons, rugby mates, default | Drive `1EdXifkfXSlKDQ8IbKdwq71LvdEUhoNTl` | Live already |
| `mum` | I Ran Out of Hypnotics | Tillett | Anyone talking about their mum | YouTube unlisted `9V5dj7xngOE` (uploaded 7 Dec) | Approved by Neil 7 Dec |
| `dad-softened` | Geoff on his dad warming up (Clip A, 22s) | Griffiths | Anyone whose dad won't open up | YouTube unlisted `sB8-gZfzMz4` | Neil, 7 Dec: everyone he has supplied has consented |
| `dad-daughter` | Nicola on Geoff and their dad at the pub (Clip B, 17s, landscape) | Griffiths | Daughters, families with several kids | YouTube unlisted `L__0ITm9m5g` | Neil, 7 Dec: everyone he has supplied has consented |
| `sarah` | Sarah, in her own words (1 min) | In memory | Kit Drift D1 P.S., "Who: In memory" tag | YouTube `acCqlvpRNJk` | Neil, 7 Dec: everyone he has supplied has consented |
| `jessica` | Jessica on the family trips (1 min 40) | Ronen's family | Kit Drift D2 | YouTube `U7cG2oH5e6k` | Neil, 7 Dec: everyone he has supplied has consented |
| `siblings` | Siblings Montage (1 min) | Several families | Kit Drift D3 | YouTube `8ZlRqI6IfYw` | Neil, 7 Dec: everyone he has supplied has consented |

The `c` parameter went live 7 Dec 2026 (Lovable commit 7dc7c09). Kit Drift D4 uses plain `/clip` (Abel and Keith).

Rows `mum`, `dad-softened`, `dad-daughter` are briefed to Lovable, not yet live: [brief](https://docs.google.com/document/d/1d11heTpajDP6xXqsNO1HlzRl7dGKA9CingmK-RUyYpI/edit). Griffiths audio is quiet (about -22 LUFS) but clean.

## Not in use

- Mum's Letter From Bombay (Tillett): Neil said no, 7 Dec.
- H's Perspective audiogram: no consent.
- Family, Love & Decisions: retired 1 Dec.

## Next candidates (need Neil's consent yes first)

- `hard-past`: Josephides olive story. On YouTube unlisted as "Josephides - the (hilarious) story no had heard". Parked by Neil 7 Dec.
- `what-point`: not made yet, from Keith Smith's recordings.
- Nationalities (Welsh, South African, American): Neil to name families.

## Adding a clip, step by step

1. Neil confirms consent for that family. Log it in the table above.
2. Check the audio: `ffmpeg -i clip.mp4 -af ebur128=peak=true -f null -`. Aim for AAC 48kHz, 128kbps or higher, around -16 to -19 LUFS, peaks below -1 dB.
3. Upload to YouTube @neilptaylor as **Unlisted**, not made for kids. Play it back on YouTube to check the sound.
4. Add a row to the table above with the YouTube ID.
5. In Lovable, add the key, YouTube ID and one-line intro to the clip list on /clip only. Publish.
6. Test `/clip?c=<key>` and the default `/clip`.

## Source files

- Review copies: `scratch/clip-library-2026-12-07/`
- Research that started this: `scratch/clip-library-2026-12-07.md`
