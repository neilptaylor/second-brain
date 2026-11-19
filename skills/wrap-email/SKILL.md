---
name: wrap-email
description: Drafts the "That's A Wrap!" email that hands a Me & My Old Man family their finished ebook, chapters and mementos, as a Gmail draft with the ebook PDF attached and linked. Use when Neil says "wrap email for [family]", "send the ebook to [family]", "it's a wrap email", "final handover email", or right after the ebook skill has built a family's That's A Wrap PDF. Gift only: the referral ask goes separately (see ebook v2.1 and later).
---

<!-- v1.0 — 2026-11-18: built from the Bests' "That's A Wrap!" email (21 Oct 2026) and the Tillett wrap email (18 Nov 2026). Referral section dropped from the email, per the 18 Nov decision to keep asks separate. -->

# That's A Wrap email

The email that delivers the finished work. It hands it over and says thank you. Nothing else.

## Before drafting

1. Read `knowledge/voice/VOICE_PROFILE_Neil_Taylor.md` in full.
2. The ebook PDF must exist (built by the `ebook` skill) and be in `Shared drives/Families/[Family]/`. Get its Drive file ID with the Drive connector's `search_files` (`title contains '[Family] That'`). Link to `.../file/d/<id>/view`.
3. Count from the folders, never from memory: chapters in `04 Stories`, mementos in `05 Mementos`, split into photo montages, audio mementos and audio clips (`.mp3` files are audio clips; `.mp4` waveform pieces are audio mementos; photo slideshows are montages). Check the split against the ebook's mementos page.
4. Addressee list and order: same as the ebook's "Dear ..." line.
5. Find the family's previous emails (Gmail `search_threads`) for the recipients' exact addresses and anything Neil promised ("I will email again on Wednesday with the final handover").

## Shape (Bests, 21 Oct 2026, minus the referral section)

Subject: `That's A Wrap!`

- **Dear [names],**
- One line tying it to the handover call, then the count: "here is the complete body of work: [n] chapters of [parent]'s life story, and [n] mementos alongside them ([breakdown])."
- "Everything is in the e-book [here](link) and attached, with instructions on getting it all onto your phone and keeping it safe." Add the artwork line only if artwork was added after their first listen: "Every chapter now has its own cover, so if you downloaded them before, please download them again."
- One line saying the mementos are coming on WhatsApp too, so they're easy to pass round.
- One line of real moments, a run of chapter-title phrases (never invented): "From squirrels at tea and a runaway donkey to midnight mangoes, Mogadon and being happy, it's been a privilege to hear it all."
- Close: "I hope these last few months have been as reflective and as joyful for you as they have been for me." / "All my very best, / Neil", with the Gmail signature on.

## Never in this email

- The referral ask, the /refer page, Snapshot, offer terms or a deadline. They go in the separate WhatsApp 2 to 3 days later (ebook skill, page 12 note, and the family's `scratch/[family]-handover-asks-*.md`).
- Testimonial or consent asks. Same separate message.
- Anything flagged-and-denied ("no pressure", "no need to reply").

## Draft it

Gmail `create_draft` to every family address, `includeSignature: true`, `htmlBody` with a plain `body` alternative, and the PDF attached as a file reference (`sha256:<hash>:<absolute path>`, filename `[Family] That's A Wrap.pdf`, `application/pdf`). New thread, not a reply. Never send. Neil sends it.

No follow-up draft: this is a delivery email, not outreach.

## Tell Neil

The draft link, the counts used, and the date of the separate ask (2 to 3 days later), with its Trello card if logged.
