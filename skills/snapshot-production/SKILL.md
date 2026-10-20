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
<!-- v0.25, 2026-10-20: after approval, trash the superseded folders; client transcript built from Riverside text; Ed delivered. v0.24, 2026-10-19: delivery email adds "Download it to your phone"; client transcript Doc recipe. v0.23, 2026-10-19: Neil's audio notes on Sam v1 (slow intro, smooth voice-in, grow outro, filler cuts). v0.22, 2026-10-19: clips end on the voice's last word, no fade or overlap, then the end card (clip4.py); never end on the start of a sentence he does not finish. v0.21, 2026-10-19: clips are made by Riverside's own Co-Creator, then wrapped with cards (clip4.py). v0.20, 2026-10-18: Magic Audio 45%, clips cut from the Riverside 9:16 export (clip3.py), title card 5s with voice in as it fades. v0.19: clips use Magic Audio WAV and static gain (clip2.py), measured sync. v0.18, 2026-10-17: Sam run, check pets in the household list. v0.17, 2026-10-17: start-here rules, shared stings, music from client folder, generic assembler. v0.16: Neil's email edits, no redirect links. v0.15: delivery email step, testimonial in client Clips. v0.14: cover stays internal, centre people. v0.13: Emma run delivered. v0.12: review doc and client transcript doc. v0.11: audio edit route. v0.10: internal vs client folders, approval gate. v0.9: QA lessons. v0.8: Neil's notes on Emma clips v1. v0.7: card spec and build scripts. v0.6: cutting lessons. v0.5: testimonial step, swearing rule, local build route. v0.4: Snapshot VOC added to step 1. v0.3: step 2 lessons. v0.2: trial log from Emma Fletcher step 1. v0.1: built from "Snapshot recording workflow: sharpened prompt (v2)" (Drive 154gQMVt4oko2EOb6Nln2tI0TQ3xHpYun). In trial. First run: Emma Fletcher. -->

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

## Build route for clips (Neil, 19 Oct 2026, replaces the local-cut route)
Riverside makes each clip (Co-Creator Magic clip from the approved sections, Neil off, Magic Audio 45%, Remove pauses and Remove filler words off), you download it, and `scripts/clip4.py` adds the title and end cards. Full steps are in the Trial log under "Clip route now (v0.21)". Never cut clips locally from an export (`clip2.py`, `clip3.py`): it was tried three times on Sam and once on Ed and Neil still found sync and sound problems. The photo clip is the exception, it needs no sync and is built with `scripts/photo.py`.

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
- **Intro music is a smooth hand-over (Neil, 19 Oct).** The music must never fade to zero before the voice comes in: duck it over about 3s to a bed (-15dB), hold the bed under the first words for about 5s, then fade it out over about 5s. A bare or sudden start is the thing to avoid; "smooth" is the brief. `assemble.py` does this when the config sets `intro_bed_db`. Start the voice on "This is [Name]...", never on a leading "Okay".
- **Ending without a sign-off:** if the guest has no sign-off line of their own, end on the last words of the last answer, with the outro music building quietly behind it (never overtaking the voice) and swelling to full 1s after the last word. `assemble.py` mode `outro_mode: swell`. Never end on small talk after Neil's "that's a wrap" (Ed: "Good, well done mate, thank you" was cut).
- Music: the single track in their folder, for intro and outro. Intro fades in slowly over 5 seconds (Neil, Sam v1), sits well under where the voice will be (about -24dB RMS against speech at -23), plays to 20 seconds, then over 5 seconds the music fades out while the voice fades in. Smooth is the rule for everything in Snapshot: slow fades, slow crescendo, nothing rushed. Outro fades in over 2 to 5 seconds very lightly under the final answer, crescendo 2 to 3 seconds after their last words, 30 to 60 seconds or to track end, slow fade to zero, 5 seconds of silence.
- **Stings:** always the same shared set, the Snapshot stings folder (Drive https://drive.google.com/drive/folders/1SXEJTkwVZkpNEjMUMDEIAh7OdlYeK3DJ, local `Shared drives/Editing/Music & Stings/New Stings Sep-26/`). Never ask Neil which stings. Prefer neutral, journey and pensive ones, never repeat one in an edit, 2.5s fade in and 3s fade out, about 10s each.
- **Music:** the single audio file in the guest's Internal folder (`03 Clients - Internal/[Name]/`) is the intro and outro track. Never ask Neil for it. `assemble.py` finds it automatically and stops if there is not exactly one.
- **Assembly:** write `configs/[first-last].json` for the guest (segments on the guest's track timeline, running order with gaps, sting choices, `OUTRO` before the sign-off, intro and outro song timings picked from the track's own lyric and loudness map), then run `scripts/assemble.py <magic-audio.wav> <out.mp3> <config.json>`. Emma's config is the worked example.
- Export the final mp3 to `03 Clients - Internal/[Name]/Audio (for review)/`; it goes to the client folder only after Neil approves.
- **Route that worked (Emma, v1):** in Riverside, open the recording with Edit, Tracks, turn Neil's track off (audio lane and transcript then show only the guest), AI tools, Magic Audio on, guest slider set to 50 by typing in the % box. Wait for the processing spinner to clear, then Export, Audio tab, WAV HD, "Export audio only"; it lands in the project's Exports tab, then Download. The WAV keeps the full recording's timeline, so word timings from the raw track still apply. Then `scripts/assemble.py` (edit list, stings, intro/outro, signature ending) renders the mp3 locally; render takes about 3 minutes.
- **Running order:** guest's recorded intro line ("Hi, this is [Name], recording my first Snapshot, season one, [date]") straight after the intro music, the answers in recorded order, and the guest's "That's a wrap" as the signature ending: last answer, music rises, 2.5s pause, sign-off, crescendo.
- **Intro music:** skip a dull opening and start where the track reaches its first chorus within about 12s (Emma: "Raise Our Voices" from 0:03). Voice in at about 18s; music gone within 3s of talking.
- **Outro:** bed under the final answer at -20dB, rising in the pause, ducked under the sign-off, then up to full (at the voice's own loudness, not under it) 2.5s after the last word.
- **Ending (Neil, Sam v1):** if the guest's last line lands, make it the last word and drop any sign-off after it; the music then grows slowly and smoothly after that word (`outro_mode: grow`, 8 second cosine ramp to -6dB, 10 second fade at the end of the track).
- **Join clean-up:** at every cut and after every sting check for a stray "uh", "yeah" or "yup" at the edge of a segment and trim it, by transcribing 3 second windows either side of the join. Neil listens for these.
- **Cut:** tech chat, the guest leaving the room, side conversations with other adults, the post-interview feedback. Keep everything else (the house style keeps about 90%).
- **QA:** transcribe the whole render, read every join, and grep for Neil's lines. A stray padding filter (`apad` with no end) hung ffmpeg for hours once; use `apad=whole_dur` plus `-t`.

### 4b. Review transcript doc (goes with the review mp3)
- **At the very top, a "Stings" list of just the timestamps, one per line, nothing else** (Neil, 19 Oct): `Stings`, then `14:05 -`, `21:04 -`. He reviews by jumping to those. The inline `STING:` lines in the body stay.
- In the same `Audio (for review)/` folder, a Google Doc transcript of the review mp3 itself, with an `[mm:ss]` timestamp at the start of each paragraph and every sting marked on its own line with its timestamp and file name (e.g. `[33:25] STING: 21 - slow-caught-in-time...`), so Neil can jump straight to the audio around each sting.
- Transcribe the exact file Neil will review, not an earlier render, or the timestamps drift.
- Name: `[Full Name] - Snapshot [Year] - full edit v1 - review transcript`.

### 4c. After approval: client files
- **Trash the superseded files (Neil, 20 Oct).** Once he approves a set, move every `v1 superseded`, `v2 superseded` ... folder for that guest (in `Clips (for review)` and `Audio (for review)`) to the Drive bin with the Drive `trash_file` tool (find the folder IDs with `search_files`, title contains 'superseded', and check the parent is this guest's folder). Reversible, not a hard delete. The approved review copies stay in Internal.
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

### Ed Finley, 18 Oct 2026 (step 1 and 2)
- **Ed delivery (20 Oct).** Final mp3 gets the cover and tags embedded (title `Ed Finley Snapshot | The One Where Kat Turned 50 - Oct 2026`, artist Ed Finley, album Snapshot, track 1 like Emma and Sam) and goes to `Clients/Ed Finley | Snapshot 2026/`, with the approved clips in `Clips/`. **Client transcript text: do not use whisper's.** Whisper small misheard names and words throughout (Acuity, Montplaisier, Wolfsky, bi-fold, "captain 50"). Use Riverside's raw transcript text instead: find each chapter's first and last words by transcribing 7s at each end of the segment from the source and fuzzy-matching them to Riverside's paragraphs (difflib on 5-word windows), then patch the few that mismatch (a repeated phrase can match the wrong end, e.g. photo and phrase chapters), fix names from the form, capitalise after full stops (Riverside leaves some lowercase), and flag unchecked names (Wolfsky, Cézo Matt, Acuity). Docs built from docx via Drive lose their fonts: select all, Merriweather from the font list, then the title Marcellus (type in the font box is unreliable, pick from the list; the recent list reorders). Delivery email drafted in Gmail with no testimonial line (none made for Ed); duration "1 hour 9 minutes".
- **Ed audio edit v3 (20 Oct, Neil's notes on v2).** (1) The intro bed must already be at its final level before the first word, not still ducking under it: set `intro_duck_lead` (0.8s) so the duck finishes before the voice, and keep the bed at one steady level (-20dB) for the whole hold. v2 was still about 5dB too loud at the first words. (2) The pause after the guest's intro line should be about 1s: measure it in the render, not the source. Silence maps at -42dB counted a breath and a click as speech (Ed's line really ended at 33.1s, not 34.1), and the next answer's "first sound" was a 0.3s mouth click before the first word. Check the real speech end and start from an amplitude envelope of the render, and set the intro tail about 0.35s, the gap about 0.35s, the next answer's pre-roll about 0.3s. (3) Drop a story's "Anyway, that's a funny little story" sign-off if Neil says so: after the sting, go straight to the next answer's first words ("I was interested in doing this snapshot").
- **Ed audio edit v2 (19 Oct, Neil's notes on v1).** (1) Intro music faded to zero before the voice and felt bare and sudden: now a bed under the first words (see Step 4). (2) Start on "This is Ed", not "Okay". (3) The pause before the first answer was about 1s too long: trim lead-in silence (the segment started 0.8s before the first word, plus a 1.0s gap). (4) A sting can go before a story's punchline sign-off ("Anyway, that's a funny little story") and keep the chuckle with the punchline. (5) Cut the guest's lead-ins to nothing: a leading "Yeah" and pause before an answer, his checking-in tag at the end of an answer ("I can't quite tell whether that was a question or whether I've completely veered off"), and a stumble before a restart ("And sleep seven, seven six, not, I'm sorry, but"). (6) A segment may start with a false start and pause before the real first words; cut to the real words ("so a phrase..."). (7) End on the last answer, no sign-off, music swelling 1s after the last word. (8) Photo clip keeps the whole answer to "So it was good" (the "four or five photos" tail is part of it); an answer is never ended on the sentence before its last point.
- **Ed audio edit v1 (19 Oct).** Route worked as written: editor, Neil off, Magic Audio 45%, Export, Download, Audio tab, WAV HD, Download audio only (402MB; the first download stalled at 115MB when the session ended, delete the .crdownload and download again from the project's Exports tab). Ed's WAV is mono 44.1kHz and keeps the recording timeline. Segment starts and ends came from silence maps (`silencedetect` -42dB) around each answer plus short-window word times, not from whisper's full-run times; Neil's questions are silence on Ed's track, so each answer is one block. Quickfire answers keep Ed's restating of the question as the opening ("The news story that everyone keeps talking about...") because Neil's question is gone. Config is `configs/ed-finley.json` (25 segments, 11 stings, 69:27). Song "Oysters In My Pocket" (Royal Otis, 162s): intro from 11.5s so the first chorus (23s) lands inside the intro, outro from 116s so the last chorus (131s) is the crescendo. Ed does not say "That's a wrap", so his sign-off is "Good, well done mate. Thank you very much. That was fun, it went really quickly." Flag to Neil: the friends and challenge answers include his brother's drinking and his father's illness.
- **Ed photo clip v4 (19 Oct).** Neil: it still started on "Uh" and ended after a sentence that was cut off. Two causes. The "Uh" was not where whisper put it: an amplitude envelope (0.05s RMS steps) showed a click at 4441.0, then "Uh" as a 0.75s loud block, then a gap, then "my". Cut in that gap, not at a whisper word time. And the photo answer had been spliced across a sentence ("it's such a special time and so having all the family together... up until 17 is just magic"), leaving "and" dangling. Photo clips are now one continuous stretch of the answer from "my photo of the year" to the end of the last full sentence ("really key in that photo", ~100s); never splice mid-sentence in a photo clip.
- **Ed clips v3 (19 Oct, Neil's notes on v2).** (1) The voice must finish before the end card: `clip4.py` no longer fades the sound out or cross-fades over the last second, it plays the full clip, holds the last frame, and only then cross-fades (1s) to the end card (3s hold). v2 lost the last word of four clips that way. (2) Riverside's own cut can land mid-word on the last word; check the last 0.3s of every download (`volumedetect`, a loud tail means a clipped word) and, if needed, append the missing tail from the editor export (locate the clip's end in the export by audio cross-correlation, then concat 0.3 to 1.1s of export picture and sound; stop where the next sentence starts, c4 picked up "And I'm" at 0.62s). (3) **Never end a clip on the start of a sentence the guest does not finish.** Ed's first clip ended "So yeah, that's the reason why", where "So" began an unfinished sentence; Neil wanted it to end on "wildly different" (about 1:05 in the carded clip). Check the last two or three words of every clip for this. (4) Photo clip: start on "my photo of the year", not on the "Uh" before it, and let him finish "really key in that photo" (the old 0.8s fade-out ate it); `photo.py` now fades only the last 0.15s. Remove ums only if it takes under two minutes, otherwise leave them.
- **Ed clips v2 (19 Oct, Riverside route, delivered for review).** Five Co-Creator Magic clips (one request each, sections quoted by first and last words) came back 49 to 58s with the standard cleanup, 65 to 73s once Remove pauses and Remove filler words were off. Each needed those two toggles switched off, Neil confirmed off in Tracks, Magic Audio 45% already inherited, then Export, Download, Download video (about 30s each). Riverside's cuts landed on every quoted first and last word; the only slip was one clipped "I" at the start of the first clip, hidden by the 1s fade-in. Sidebar clicks drift when the folder list scrolls, so locate each clip with `find` and click its ref. Photo clip stays `photo.py`.
- **Ed clips v1 (19 Oct, local cuts with `clip3.py`, superseded by the Riverside Magic clip route below).** Neil said the Riverside "upload incomplete" track can still be used: the editor export (Neil off, Magic Audio 45%, 9:16, 1080p) came out clean, 1.9GB, about 20 minutes. Magic Audio on 80 minutes took about 4 minutes. Cut points came from `w.py`-style word timing on short windows (whisper-cli `-ml 1 -sow`), which still disagrees with itself by up to 1s between windows, so re-transcribe every finished clip. Rules that still apply if a local cut is ever needed: the audio fade-in (0.3s) eats the first word, so start the first segment 0.3s before it; the last segment's fade-out (0.6s) eats the last word, so end it 0.6s after it; a segment that ends where the next word starts immediately ("time. And") needs +0.1s or the last word is clipped. `scripts/photo.py` builds the photo clip (photo full width over a blurred copy, voice fading in over 2s). Ed's photo would not read from the Drive sync (Operation not permitted), so it was fetched with drive.google.com/uc?export=download&id=... into Downloads.
- **The audience for every clip is the guest and their family, often the children.** Judge a moment by whether they will want it, not whether a stranger would follow it. Family members and in-jokes need no explaining (Neil dismissed "a viewer doesn't know who Kat is": Kat is Ed's wife and his sons know her). Never drop a clip for that reason.
- **Spot repetition and cut it unless it adds nuance.** When the guest restates a point (Ed's authenticity answer, "the boys should be true to themselves" said several ways), keep the best statement and remove the rest. Keep a repeat only if it carries a new angle. Check this across clips too: no two clips should land the same message.
- **Check the guest's own track has uploaded before promising clips.** Ed's Riverside row read "1h 19m of high-quality track available. Send upload instructions": only the mix and Neil's track were there. Neil asks the guest to upload; clips wait for it. Look at the Tracks list at the step 1 stop, not at step 2.
- Title card for Ed: "2026: The One Where Kat Turned 50" (his sitcom answer, 01:17:33), confirmed by Neil. Recorded 16 October 2026. Riverside made four Hooks and no Magic Clips for Ed.
- Names from the form: Zeph, Bobby, Joss, Kat ("Zef", "Jossy", "Cat" in the transcript). Unchecked: Wolfsky, Cézo Matt, Frankie (dog?), company names.

### Sam Ulph, 17 Oct 2026 (step 1 and 2)
- **The form's household list can include pets.** Sam's form listed "Fozzy - 3" among the family; Fozzy is the dog. Check who is a child and who is a pet against the transcript before writing ages or counts into VOC or cards.
- **Neil's notes on Sam's clips v1 (18 Oct).** (1) The audio was hollow, like a big room, and Neil expects Magic Audio on clips as well as the full edit; the local cuts had none. (2) Audio and video drifted out of sync in places and the sound dropped out; Neil must be able to trust a clip is in sync before he sees it, so measure sync and dropouts before delivery, not after. (3) Use the guest's spelling of their own words: "Starstock", not "Star Stock". (4) When the testimonial is weak, say so and drop it; Sam's was cut and he gives a written one instead.
- **Clips with Magic Audio (Sam, 18 Oct).** Run Magic Audio in Riverside first (editor, Tracks, Neil off, AI tools, Magic Audio, guest slider typed into the % box, Export, Audio, WAV HD, Export audio only, then Download from the project's Exports tab). Use 45% for Snapshot guests (Emma 50%; Sam at 60% was too strong, Neil, 18 Oct). The WAV keeps the recording's timeline (measured within 20ms of the source), so `scripts/clip2.py` takes the picture from the aligned video and the sound from the WAV. Never run `loudnorm` on a very quiet track (Sam's source was -42 LUFS): it lifted the room noise, which is what made v1 sound hollow, and pumped the level. `clip2.py` measures the segments and applies one static gain to -16 LUFS with a limiter instead.
- **Full audio edit, Sam (19 Oct).** Export the guest's track as WAV HD from the main Edit (Neil off, Magic Audio 45%, "Export audio only"), then download it from the Exports tab. Magic Audio leaves clean silence while Neil speaks, so `silencedetect=noise=-45dB:d=1.0` gives speech islands that line up with Riverside's transcript timestamps; keep or drop islands against the transcript, split a kept range wherever it contains a silence of 3s or more and rejoin with a 0.7s gap, and find mid-island starts and ends by transcribing short windows (see the cutting method above). Generate `configs/[first-last].json` from that list and render with `scripts/assemble.py`. Check every join by transcribing the render in 4 minute chunks (timestamps then stay accurate) and reading all of it; that same chunked transcript becomes the review doc. Sam's came to 77:53 with 10 stings, none further than 10 minutes apart.
- **Client transcript Doc (Sam, 19 Oct).** Build from the review transcript's text with Riverside's wording aligned over it (difflib on words), names fixed from the form, no timestamps, `***` at each sting. textutil drops fonts to Times: in Docs set the body to Merriweather 11pt (select all, size 11, then reset the title block sizes: title 30 Marcellus, subtitle 14, kicker 11), then Tools, Spelling and grammar check and accept all suggestions (Ignore on unknown names; names are the risk). Expect residual mishears, so Neil skims before the folder is shared.
- **Flag, never silently cut, the guest's sensitive passages in the review doc.** For Sam: what he said he might not want shared, things he said the children do not know, a third party's health, a named child, Neil named by the guest, and any explicit lyric in the outro track. Keep them in the v1 so Neil can decide with the guest.
- **Clip route now (v0.21, Neil's call after three rounds of sync complaints: "riverside already creates magic clips, don't over-engineer").** Let Riverside make each clip. In the guest's main Edit (Neil's track off, 9:16, Magic Audio 45%), ask Co-Creator for one Magic clip from the approved sections, quoting the first and last words of each section in order and saying "use the standard cleanup, I will switch it off myself, no need to ask". Open the new clip under Magic Clips, AI tools, turn Remove pauses and Remove filler words OFF (Riverside turns them on, and they change the words), check Neil is off in Tracks, then Export, Download, Download video (1080p HD, it renders then downloads on its own). Then `scripts/clip4.py CLIP.mp4 title.png end.png out.mp4` adds the cards: 0:00 to 0:03 title card only, no picture and no sound; 0:03 to 0:04 cross-fade to the picture while the sound fades in; the last 1s of the clip cross-fades to the end card, which then holds 3s. Transcribe every download to check the sections and that Neil never speaks. Co-Creator may ask one clarifying question (an ending that differs from Riverside's transcript): answer it and carry on. The old local-cut route (`clip.py`, `clip2.py`, `clip3.py`) is superseded by this.
- **Clip route (v0.20, superseded).** In Riverside's editor set Neil's track off, Magic Audio 45% on the guest, layout 9:16, Export video 1080p HD, then download it from the project's Exports tab (about 20 minutes to render a 90 minute recording, 2.8GB). `scripts/clip3.py` cuts the clips from that one file so Riverside's own render decides picture and sound together, at 24fps to match it. Title card holds 5s and the voice comes in about 1s before the card has finished fading, so the guest's question can be read first. Neil's note on v1 and v2: still out of sync; on Sam the Riverside render shows the same audio-to-picture relationship as the aligned track, so any remaining skew sits in the recording itself.
- **What can and cannot be measured.** The scripts can prove a finished clip matches its source: audio offset within 15ms and video within 2 frames at sample points across every clip (cross-correlation of audio, frame matching for video). They cannot prove the guest's own lip-sync, and they cannot tell a Magic Audio noise gate from a dropout. Say that plainly when handing over, and keep the Riverside clip export as the fallback.
- **Cutting method that worked (Sam, 17 Oct).** Whisper word times from a long run drift by 2 to 5 seconds, and `silencedetect` at -33dB flags quiet speech as silence, so neither is a safe cut point alone. Pick cuts by transcribing short windows of the guest's track: for an end, the earliest time where the text ending at that point finishes with the target words; for a start, the time where the text beginning there starts with them. Add 0.3s of pre-roll before the first word of the first segment and 0.2s before later ones, because the fade-in and the 0.25s dissolve eat the start of each segment. Then re-transcribe every finished clip.
- **Do not run the card scripts with `python3 -I`.** Isolated mode hides Pillow; plain `python3` has it.
- **Leave out other people's private details.** Sam's clips drop the dad-and-driving story ("the kids don't know this"), his mentor's hospital detail, a named child at school, and the brother-in-law's name.
- **Riverside's Magic Clips can pick the guest's most guarded moment.** For Sam it offered "Navigating Fatherhood in a Feisty Family Household", the stretch where he said he was unsure he would share it. Clear anything flagged like that with the guest before clipping.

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
