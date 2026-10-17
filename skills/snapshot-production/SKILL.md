---
name: snapshot-production
description: >
  End to end production of a Me & My Old Man Snapshot interview from a
  Riverside recording: raw transcript plus voice of customer entry, 4 to 6
  vertical clips (one is the photo-of-the-year clip), the full ~1 hour audio
  edit with Neil removed, album artwork on the shared "Snapshot" album, and a
  transcript of the final edit. Use when Neil says "snapshot for [name]",
  "run the Snapshot workflow", "produce [name]'s Snapshot", or hands over a
  Snapshot Riverside recording.
---
<!-- v0.17, 2026-10-17: start-here rules, shared stings, music from client folder, generic assembler. v0.16: Neil's email edits, no redirect links. v0.15: delivery email step, testimonial in client Clips. v0.14: cover stays internal, centre people. v0.13: Emma run delivered. v0.12: review doc and client transcript doc. v0.11: audio edit route. v0.10: internal vs client folders, approval gate. v0.9: QA lessons. v0.8: Neil's notes on Emma clips v1. v0.7: card spec and build scripts. v0.6: cutting lessons. v0.5: testimonial step, swearing rule, local build route. v0.4: Snapshot VOC added to step 1. v0.3: step 2 lessons. v0.2: trial log from Emma Fletcher step 1. v0.1: built from "Snapshot recording workflow: sharpened prompt (v2)" (Drive 154gQMVt4oko2EOb6Nln2tI0TQ3xHpYun). In trial. First run: Emma Fletcher. -->

# Snapshot production

## Start here, every run
1. Read this whole file before doing anything, including the **Trial log** at the bottom. The Trial log holds the hard-won fixes from earlier runs (word-accurate cuts, dissolves eating words, names from the form, ffmpeg hangs, folder layout). Skipping it repeats mistakes Neil has already corrected.
2. Read `knowledge/lessons.md` entries tagged snapshot-production.
3. Read the guest's form responses in their Internal folder for names and spellings.
4. Use the worked example as the pattern: `configs/emma-fletcher.json` (edit list) and the scripts in `scripts/`.

**Status: trial.** Stop after every step for Neil's OK, and log what he corrects into this file and `knowledge/lessons.md` the same turn. Remove the stop rule once a full run goes through clean.

## Inputs

Neil supplies:

1. Interviewee name (must match their sub-folder in `03 Clients - Internal`).
2. Riverside recording link. If not given, find the recording in Neil's Riverside dashboard via Chrome.
3. Any extra notes.

Already in the interviewee's folder, never re-supplied: the photo of the year, and the intro/outro music track.

Derived, not asked for:

- **Album title card**, taken from the transcript. Neil asks "how would you describe the year?" and "if it were a sitcom, what would it be called?". Their answer is the title. Format:
  ```
  [Interviewee name]
  [Year]: [Their sitcom title]
  Recorded [Month Year]
  ```
  Example (Emma Fletcher): `Emma Fletcher` / `2026: The Year of Limbo` / `Recorded October 2026`. Use their words exactly. If no clear answer exists in the transcript, ask Neil, never invent.
- **Recording month and year**: the month of the recording.

## Where things go

Two folders per interviewee in the Snapshot Shared drive, `01 Founding Five/` (local sync: `~/Library/CloudStorage/GoogleDrive-neil@meandmyoldman.co.uk/Shared drives/Snapshot/01 Founding Five/`):

1. **Internal**: `03 Clients - Internal/[Full Name]/`. Neil's working folder: the photo of the year, the music track, the prep sheet, the form responses, the raw transcript, the review copies (`Clips (for review)/`, `Audio (for review)/`), superseded versions and the landing-page testimonial. Everything Claude makes lands here first.
2. **Client**: `Clients/[Full Name] | Snapshot [Year]/` (Emma: `Clients/Emma Fletcher | Snapshot 2026/`). This is the deliverable. Neil shares this folder's Drive link with the client. Only approved files go in, copied from Internal, never edited in place. Client-facing filenames only: clips named by their title card question, `Photo of the year.mp4`, the audio edit, album cover and final transcript named cleanly. Nothing internal ever goes here: no raw transcript, no cover jpg, no "v1", "for review" or "superseded" files.

**Approval gate (for now):** Neil reviews in Internal. Copy to the client folder only after he says yes to that exact set. Once a full run passes without changes, Neil plans to drop the gate and have Claude deliver straight to brief. Until he says so, the gate stays.

Create either folder if it is missing. Every file is new, never an overwrite: move superseded review copies into a `v1 superseded/` subfolder.

## Tools

Work in Riverside through Chrome (Neil is on Pro: editor, Magic Clips, Magic Audio, multitrack, media library). If a step genuinely cannot be done in Riverside, name it and stop before falling back to anything else.

## Build route for clips (agreed with Neil, 16 Oct 2026)
Download the guest's own track from Riverside (Gill row, Download, Aligned video; it takes a few minutes to generate) plus Transcript, Subtitles - SRT. Cut locally with ffmpeg, snapping cut points to word timings from whisper-cli (`~/whisper_models/ggml-small.en.bin`). The guest's own track means no Neil, by construction. Riverside's own clip editor stays for review only.

## Hard rule

Neil's face and voice appear nowhere, at any moment, in any deliverable. Check each one against the speaker labels and report "checked, clean" or the exact timestamp of any bleed.

## Steps

### 1. Raw transcript and voice of customer
- Download the Riverside transcript. Save as a Google Doc (built as HTML) and `.md`. Speaker labels kept, filler kept, no rewriting.
- Pull the title card answer (see Inputs) and confirm it with Neil at the step 1 stop.
- Add to `knowledge/voice/VOC_Snapshot.md`, every run: what they say about why they are doing Snapshot, why their perspective matters, why now. Verbatim quotes with name and timestamp, under the existing themes (add a theme only if nothing fits), update the patterns section, add a source log row.
- Also add to `knowledge/voice/VOC_Intelligence_System.md`, tagged as a **Snapshot interviewee** (not a life-story client). They think like the ICP: nostalgic, reflective, in the messy middle, aware life is moving fast, caring about family and people. Verbatim phrases only.

### 2. Clips (4 to 6, vertical 9:16)
- Judge Riverside's Magic Clips first: on point, standalone, the strongest moments? Two lines of judgement.
- Excellent: use them, interviewee-only layout or cut to their track. Any clip that cannot be made Neil-free is dropped and replaced.
- Weak: say so and choose clips from the transcript instead.
- Every clip gets a title card (the question, or the story they respond to) and a matching end card. Both fade in and out.
- Name each file with exactly the title card question, nothing else: `Who has been in your corner this year?.mp4`. Photo clip: `Photo of the year.mp4`. Testimonial: `Snapshot Testimonial - 16x9.mp4`.
- **Cards (house style, v0.7 draft for Neil's review)**: cream `#f6efe1`, charcoal `#2d2926`, rust `#bf5700`. Kicker "SNAPSHOT" (DM Sans SemiBold, tracked, rust), short rust rule, headline in Lora (the question), "Interviewee name" in Lora Italic, "RECORDED [MONTH YEAR]" in DM Sans. End card = same layout, name as headline, "RECORDED [MONTH YEAR]" only. The year title ("2026: The Year of Limbo") never goes on short clips; it is saved for the title and end cards of the full audio edit. Fonts in `~/Library/Fonts/MMOM/`. `scripts/cards.py` renders them.
- **Build**: `scripts/clip.py` = title card 3.5s, fade in, crossfade 0.6s into the cut, 0.25s dissolves between segments, crossfade into the 4s end card, fade out; audio -16 LUFS. 9:16 crop is 405x720 from the guest's 1280x720 track, x≈470 for Emma (check a frame per clip, x=430 when a child is on her lap). `scripts/probe.sh` checks the words at each cut.
- **QA the whole clip, not the start.** Re-transcribe every finished file end to end. The v1 photo clip carried a stray "the bin" after the last line that a start-only check missed. Each 0.25s dissolve eats the last word of the outgoing segment, so set segment ends about 0.25s after the last word (Emma v2 lost "everything" and "Julia" that way).
- **File size**: every clip at 10MB or under (Neil found the 30 to 60MB files slow to open in QuickTime). Render 9:16 at 720x1280 (the 405px crop has no more detail than that), bitrate sized to the duration, AAC 128k.
- **Title card questions are Neil's to set.** Draft them from the question actually asked, but expect Neil to rewrite them (Emma: "How do you feel about this year?", "Who would you like to hear do this at your age?", "Why is doing this important to you?").
- **Never cut the context a line depends on.** The testimonial lost "Chris is recording his songs to leave something for his children", which is what "it makes me panic" responds to. Keep the set-up with the punchline.
- **Whole answers over single anecdotes.** For the "who's been in your corner" answer, cover every friend named (Emma: Rachel, Petra, Julia, Jess), the best line from each, about 2 minutes.
- **Clip length**: Emma's clips came out 50 to 80 seconds. Expect each to need 2 to 3 internal cuts.

- Swearing stays in. It is their real voice (Neil, Emma run).

### 2b. Landing-page testimonial (16:9, ~30 to 50 seconds)
- Ask Neil at every briefing: "Was there a testimonial moment? Roughly where?" Also scan the transcript yourself for the moment they say why doing this matters (Emma: 01:18 to 01:22, the closing "why" answer).
- Cut it into one sharp testimonial from the guest's own video track: their face, 16:9, no Neil. Lift the strongest lines and drop the asides. Never reorder words inside a sentence.
- Name: `[Interviewee] - Snapshot Testimonial - 16x9.mp4`. For review, then it goes on the Snapshot landing page.

### 3. Photo-of-the-year clip (vertical 9:16, counts as one of the clips)
- The answer where they describe the feelings their photo of the year brings up.
- Use both halves of their answer: what the photo is, then what it captures and why.
- Their photo on screen the whole time, voiceover fades in over 2 seconds. Photo plus voice, no face footage, no cards.

### 4. Full audio edit (~1 hour)
- Follow the audio house style spec exactly: https://docs.google.com/document/d/14rxJZ3nJIZ7n7Ip_E3kB2wCbpUOeDAqy/edit
- Neil's track removed, not muted.
- Keep the children. Background noises and the guest talking to their child ("no more chocolate") stay in: they capture the guest at that age with a child that age (Neil, Emma run). Cut only long gaps where the guest has left the room.
- Each response starts clean: no breath-in, no clipped first word.
- Magic Audio touch-up at 50%.
- Music: the single track in their folder, for intro and outro. Intro fades in over 2 seconds, plays 15 to 25 seconds, crossfades to voice. Outro fades in over 2 to 5 seconds very lightly under the final answer, crescendo 2 to 3 seconds after their last words, 30 to 60 seconds or to track end, slow fade to zero, 5 seconds of silence.
- **Stings:** always the same shared set, the Snapshot stings folder (Drive https://drive.google.com/drive/folders/1SXEJTkwVZkpNEjMUMDEIAh7OdlYeK3DJ, local `Shared drives/Editing/Music & Stings/New Stings Sep-26/`). Never ask Neil which stings. Prefer neutral, journey and pensive ones, never repeat one in an edit, 2.5s fade in and 3s fade out, about 10s each.
- **Music:** the single audio file in the guest's Internal folder (`03 Clients - Internal/[Name]/`) is the intro and outro track. Never ask Neil for it. `assemble.py` finds it automatically and stops if there is not exactly one.
- **Assembly:** write `configs/[first-last].json` for the guest (segments on the guest's track timeline, running order with gaps, sting choices, `OUTRO` before the sign-off, intro and outro song timings picked from the track's own lyric and loudness map), then run `scripts/assemble.py <magic-audio.wav> <out.mp3> <config.json>`. Emma's config is the worked example.
- Export the final mp3 to `03 Clients - Internal/[Name]/Audio (for review)/`; it goes to the client folder only after Neil approves.
- **Route that worked (Emma, v1):** in Riverside, open the recording with Edit, Tracks, turn Neil's track off (audio lane and transcript then show only the guest), AI tools, Magic Audio on, guest slider set to 50 by typing in the % box. Wait for the processing spinner to clear, then Export, Audio tab, WAV HD, "Export audio only"; it lands in the project's Exports tab, then Download. The WAV keeps the full recording's timeline, so word timings from the raw track still apply. Then `scripts/assemble.py` (edit list, stings, intro/outro, signature ending) renders the mp3 locally; render takes about 3 minutes.
- **Running order:** guest's recorded intro line ("Hi, this is [Name], recording my first Snapshot, season one, [date]") straight after the intro music, the answers in recorded order, and the guest's "That's a wrap" as the signature ending: last answer, music rises, 2.5s pause, sign-off, crescendo.
- **Intro music:** skip a dull opening and start where the track reaches its first chorus within about 12s (Emma: "Raise Our Voices" from 0:03). Voice in at about 18s; music gone within 3s of talking.
- **Outro:** bed under the final answer at -20dB, rising in the pause, ducked under the sign-off, then up to full (at the voice's own loudness, not under it) 2.5s after the last word.
- **Cut:** tech chat, the guest leaving the room, side conversations with other adults, the post-interview feedback. Keep everything else (the house style keeps about 90%).
- **QA:** transcribe the whole render, read every join, and grep for Neil's lines. A stray padding filter (`apad` with no end) hung ffmpeg for hours once; use `apad=whole_dur` plus `-t`.

### 4b. Review transcript doc (goes with the review mp3)
- In the same `Audio (for review)/` folder, a Google Doc transcript of the review mp3 itself, with an `[mm:ss]` timestamp at the start of each paragraph and every sting marked on its own line with its timestamp and file name (e.g. `[33:25] STING: 21 - slow-caught-in-time...`), so Neil can jump straight to the audio around each sting.
- Transcribe the exact file Neil will review, not an earlier render, or the timestamps drift.
- Name: `[Full Name] - Snapshot [Year] - full edit v1 - review transcript`.

### 4c. After approval: client files
- The approved mp3 and a client-facing transcript doc share one title: `[Full Name] Snapshot | [Year title] - [Mon Year]` (Emma: `Emma Fletcher Snapshot | The Year of Limbo - Oct 2026`). Both are copied to the client folder.
- Client transcript doc: no timestamps, no sting file names. The year title on the cover. Lead-magnet branding from `skills/lead-magnet/references/google-doc-design-template.md`: headings Marcellus `#A85639`, body Merriweather `#2B2420`, italic subtitle `#5A5048`, divider `#D8CFC2`. Break it into mini chapters: wherever there is a sting, a centred `***` with generous space before and after, so the page never feels cramped. Line height 1.5 or more, short paragraphs.
- The transcript text is the final-edit transcript from step 6. It replaces the separate step 6 doc for the client.

### 5. Album artwork
- Use the `album-artwork` skill and its fonts. Audio is the step 4 final mp3.
- Photo of the year, the title card from Inputs, "Recorded [Month Year]" as subheading.
- Album "Snapshot", artist the interviewee, one track. Each new Snapshot interviewee adds a track to the same album.

### 6. Transcript of the final edit
- Transcribe the final mp3 itself, not the raw recording. Google Doc and `.md` in their folder. Matches what a listener hears, no Neil lines.

### 7. Delivery email (last step, after the client folder is complete)
- Gmail draft to the guest using `templates/delivery-email.md`, with the client folder link, the audio duration and the follow-up Calendly link. Draft only: Neil shares the folder and sends it himself. Links must be bare drive.google.com URLs, never google.com/url?q= redirects.
- The landing-page testimonial goes into the client `Clips/` folder as `Testimonial clip (only with your OK).mp4`, because the email asks for their OK. Use it publicly only once they say yes.

## Deliverables checklist
- Raw transcript (Doc and `.md`), plus entries in both VOC files
- 4 to 6 vertical clips with title and end cards, including the photo-of-the-year clip
- Final audio edit (mp3), plus the review transcript doc with sting timestamps
- After approval: mp3 and branded client transcript doc, both titled `[Full Name] Snapshot | [Year title] - [Mon Year]`, in the client folder
- Album cover
- Transcript of the final edit (Doc and `.md`)

## Dropped for now
- Audio plus waveform clip.

## Trial log
Corrections from each run go here as rules, newest first.

### Emma Fletcher, 16 Oct 2026 (step 1)
- **Where the files live.** Riverside workspace "Snapshot", project "Emma Fletcher Snapshot" holds every Snapshot recording (Emma, Sam Ulph, Ed Finley), named `[Name] Snapshot [YYYYMMDD]`. Pick the recording by name, not by project.
- **Drive folder** (renamed 16 Oct to `03 Clients - Internal/[Name]/`). Copy files there with `cp -n` (never overwrite). The folder already holds the photo of the year (jpg), the music track (m4a), the prep sheet and the form responses.
- **Guest track name may not be the interviewee's.** Emma's track was labelled "Gill". Ask Neil to confirm, then relabel the speaker in the transcript.
- **Transcript download**: recording card, Transcript row, Download, Transcript. Lands in `~/Downloads` as `[name]-snapshot-[date].txt`. The card says "Transcribing..." in page text even when it is Ready, so check the button, not the label.
- **Google Doc route that works**: build HTML, convert to `.docx` with `textutil -convert docx`, copy into the synced folder, open `docs.google.com/document/d/[id]/edit`, File, Save as Google Docs. Then delete the temp `.docx`. Drive's "Open with Google Docs" is not offered for `.html`.
- **Title card question**: Neil asks "how would you describe the year". Emma's answer: "year of limbo" (raw transcript line ~299). Search for "year of", "sitcom", "call it" if the exact phrase moves.
- **Magic Clips vs Hooks (step 2)**: Riverside's Made for You tab lists Magic Episodes, Magic Clips and Hooks for the whole project. For Emma it made only Hooks (6, 10s to 68s, titled "Gill ..."), no Magic Clips; Ed got the Magic Clips. Hooks open as 9:16 with the guest's video only, but the audio lane is the mixed "Neil and Gill" track, so check for Neil's voice before using any. Clips under ~20s are fragments, drop them.
- **Riverside picks themes, not moments.** Its hooks favoured house-move logistics and missed the strongest lines. Always build the shortlist from the transcript first, then see which hooks happen to match.
- **Cutting (Emma clips)**: whisper-cli word times drift by up to ~1s on a long extract, and silence-snapping can land inside a neighbouring word. Re-transcribe a 3-second window at each candidate cut to confirm the first and last words, then re-transcribe the finished file as the final check (it also proves no Neil lines). Cuts on the guest's own track carried no Neil audio. Photo is 4:3 landscape, so the 9:16 frame is the photo full-width over a blurred, darkened copy of itself. Loudness -16 LUFS. Magic Audio not applied to local cuts yet.
- **Output folder**: clips for review go in `03 Clients - Internal/[Name]/Clips (for review)/`; approved clips are copied to the client folder.
- **Names come from the form, not the transcript.** Read `[Name]: Your Snapshot form responses` first and fix every name in client-facing text from it. Riverside and whisper wrote Emma's children as "Mary" and "Baron"; the form says Miri and Beren (also Rachael, Nonna, Tonbridge vs Tunbridge Wells). British spellings too: Mum, Mummy.
- **Sign-off takes:** guests often do several takes of the opening and closing lines with chat in between. Use the cleanest single "That's a wrap" and cut everything after it (Neil cut "Season one over" and the eyebrows aside on Emma).
- **Client folder layout (Emma, approved):** `[Full Name] Snapshot | [Year title] - [Mon Year].mp3` (cover and ID3 tags embedded: title, artist = guest, album "Snapshot", track 1), the transcript Google Doc with the same title, and a `Clips/` subfolder with the clips named by their question and `Photo of the year.mp4`. The raw transcript and review files stay Internal. The testimonial is copied to `Clips/` as `Testimonial clip (only with your OK).mp4`.
- **Album cover:** embedded in the mp3 only. The cover jpg is saved Internal, never in the client folder. Centre the people in the frame: set `--crop-x` (0 left, 0.5 centre, 1 right) and check a render before embedding (Emma: 0.55 centred all three children). `skills/album-artwork/scripts/make_cover.py --title "[Full Name]" --subtitle "[Year]: [Year title]" --credit "Snapshot  ·  Recorded [Month Year]"` on the photo of the year.
- **Google Doc from long text:** build HTML, `textutil -convert docx`, copy into the synced folder, open in Docs, File, Save as Google Docs, then delete the docx. Saves sending 100KB of text through the connector. textutil keeps colours but drops the fonts to Times: in the new Doc, select all and pick Merriweather, then select the title and pick Marcellus (already in Neil's My fonts).
- **Photo-of-the-year answer** sits around the "photo of the year" prompt (Emma: raw lines 428 to 475). Use it for step 3.
