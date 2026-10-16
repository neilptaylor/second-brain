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
<!-- v0.4, 2026-10-16: Snapshot VOC added to step 1. v0.3: step 2 lessons. v0.2: trial log from Emma Fletcher step 1. v0.1: built from "Snapshot recording workflow: sharpened prompt (v2)" (Drive 154gQMVt4oko2EOb6Nln2tI0TQ3xHpYun). In trial. First run: Emma Fletcher. -->

# Snapshot production

**Status: trial.** Stop after every step for Neil's OK, and log what he corrects into this file and `knowledge/lessons.md` the same turn. Remove the stop rule once a full run goes through clean.

## Inputs

Neil supplies:

1. Interviewee name (must match their sub-folder in `03 Clients`).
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

Drive `03 Clients/[Interviewee name]/` (parent folder https://drive.google.com/drive/folders/1Jk3Udf0ojnKAY3j-htCXF1qL9cYoeES5). Create the sub-folder if missing. Every file is new, never an overwrite.

## Tools

Work in Riverside through Chrome (Neil is on Pro: editor, Magic Clips, Magic Audio, multitrack, media library). If a step genuinely cannot be done in Riverside, name it and stop before falling back to anything else.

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
- Name: `[Interviewee] - Clip 01 - [short slug].mp4`.

### 3. Photo-of-the-year clip (vertical 9:16, counts as one of the clips)
- The answer where they describe the feelings their photo of the year brings up.
- Their photo on screen the whole time, voiceover fades in over 2 seconds. Photo plus voice, no face footage.

### 4. Full audio edit (~1 hour)
- Follow the audio house style spec exactly: https://docs.google.com/document/d/14rxJZ3nJIZ7n7Ip_E3kB2wCbpUOeDAqy/edit
- Neil's track removed, not muted.
- Each response starts clean: no breath-in, no clipped first word.
- Magic Audio touch-up at 50%.
- Music: the single track in their folder, for intro and outro. Intro fades in over 2 seconds, plays 15 to 25 seconds, crossfades to voice. Outro fades in over 2 to 5 seconds very lightly under the final answer, crescendo 2 to 3 seconds after their last words, 30 to 60 seconds or to track end, slow fade to zero, 5 seconds of silence.
- Stings between responses from https://drive.google.com/drive/folders/1SXEJTkwVZkpNEjMUMDEIAh7OdlYeK3DJ, 2 to 3 second fades in and out, never dropped in at level.
- Export the final mp3 to their folder.

### 5. Album artwork
- Use the `album-artwork` skill and its fonts. Audio is the step 4 final mp3.
- Photo of the year, the title card from Inputs, "Recorded [Month Year]" as subheading.
- Album "Snapshot", artist the interviewee, one track. Each new Snapshot interviewee adds a track to the same album.

### 6. Transcript of the final edit
- Transcribe the final mp3 itself, not the raw recording. Google Doc and `.md` in their folder. Matches what a listener hears, no Neil lines.

## Deliverables checklist
- Raw transcript (Doc and `.md`), plus entries in both VOC files
- 4 to 6 vertical clips with title and end cards, including the photo-of-the-year clip
- Final audio edit (mp3)
- Album cover
- Transcript of the final edit (Doc and `.md`)

## Dropped for now
- Audio plus waveform clip.

## Trial log
Corrections from each run go here as rules, newest first.

### Emma Fletcher, 16 Oct 2026 (step 1)
- **Where the files live.** Riverside workspace "Snapshot", project "Emma Fletcher Snapshot" holds every Snapshot recording (Emma, Sam Ulph, Ed Finley), named `[Name] Snapshot [YYYYMMDD]`. Pick the recording by name, not by project.
- **Drive folder** is the Shared drive `Snapshot/01 Founding Five/03 Clients/[Name]/`, synced locally at `~/Library/CloudStorage/GoogleDrive-neil@meandmyoldman.co.uk/Shared drives/Snapshot/01 Founding Five/03 Clients/[Name]/`. Copy files there with `cp -n` (never overwrite). The folder already holds the photo of the year (jpg), the music track (m4a), the prep sheet and the form responses.
- **Guest track name may not be the interviewee's.** Emma's track was labelled "Gill". Ask Neil to confirm, then relabel the speaker in the transcript.
- **Transcript download**: recording card, Transcript row, Download, Transcript. Lands in `~/Downloads` as `[name]-snapshot-[date].txt`. The card says "Transcribing..." in page text even when it is Ready, so check the button, not the label.
- **Google Doc route that works**: build HTML, convert to `.docx` with `textutil -convert docx`, copy into the synced folder, open `docs.google.com/document/d/[id]/edit`, File, Save as Google Docs. Then delete the temp `.docx`. Drive's "Open with Google Docs" is not offered for `.html`.
- **Title card question**: Neil asks "how would you describe the year". Emma's answer: "year of limbo" (raw transcript line ~299). Search for "year of", "sitcom", "call it" if the exact phrase moves.
- **Magic Clips vs Hooks (step 2)**: Riverside's Made for You tab lists Magic Episodes, Magic Clips and Hooks for the whole project. For Emma it made only Hooks (6, 10s to 68s, titled "Gill ..."), no Magic Clips; Ed got the Magic Clips. Hooks open as 9:16 with the guest's video only, but the audio lane is the mixed "Neil and Gill" track, so check for Neil's voice before using any. Clips under ~20s are fragments, drop them.
- **Riverside picks themes, not moments.** Its hooks favoured house-move logistics and missed the strongest lines. Always build the shortlist from the transcript first, then see which hooks happen to match.
- **Photo-of-the-year answer** sits around the "photo of the year" prompt (Emma: raw lines 428 to 475). Use it for step 3.
