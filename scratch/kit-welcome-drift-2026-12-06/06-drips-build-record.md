# Drips: build record (7 Dec 2026)

LIVE 7 Dec 2026. All 23 emails published, router and Booked automations on, exit automation change published. The six bold [ASSET] lines were deleted before publishing, so the copy below that still shows them is the pre-publish version. Kit is the master copy.

## What's in Kit

| Drip | Sequence | Who gets it |
|---|---|---|
| Before our call | 3002677 | Heat: Booked, any time (Booked automation 2400244) |
| In memory | 3002678 | Who: In memory |
| Hot | 3002679 | Heat: Hot |
| Warm Closed book | 3002680 | Heat: Warm + Greatest Hits or Don't Go There |
| Warm Drifted | 3002681 | Heat: Warm + Catch-Up or Between Two Worlds, or no Type + Int: Siblings / Stories and films |
| Warm Story Hunter | 3002682 | Heat: Warm + Drips and Drabs, or no Type and no sibling/films click |
| Quiet | 3002683 | Heat: Quiet |
| Cold | 3002684 | Heat: Cold |

- **Router:** automation 2400242, "v3 | Drip router (Dec-26)". Trigger Stage: Drip, waits 1 day so the heat tags land, then checks Booked (exit), In memory, Hot, Warm (split by Type, then Int: Siblings, then Stories and films), Quiet, then Cold. On.
- **Booked:** automation 2400244. Trigger Heat: Booked, removes them from the router, adds Before our call. On.
- **Exit automation 2398542:** the booked check now uses Heat: Booked (26968936), not the old Calendly tag. Published 7 Dec.
- **Tag renamed:** "Obj: Won't open up" is now "Obj: Will not open up" (26988859). Kit HTML-escapes an apostrophe inside a Liquid condition, so the old name would never match.
- **Kit's MCP can't add a remove-from-sequence step, but the builder UI has one ("Remove from email sequence", new).** For now every call link in the drips sits inside a Heat: Booked check. A booked reader sees "You're already booked in, so I'll see you on the call" instead.
- **Who snippet:** each email that says {{ who }} sets it at the top from the Who tag. With no tag, it reads "your mum or dad".
- **Poll answers** go to /my-story with UTMs. A short "thanks, got it" page on Lovable would be a better landing spot.
- **UTMs:** every site and Calendly link carries one. Logged in the UTM Link Tracker as KC13 to KC62, with Welcome and Drift included. YouTube and the Google Doc template carry no UTM.

## Clips (7 Dec)

- Clip B live in Drifted 1: Nicola, Geoff and dad at the pub, https://youtu.be/paRRrLVt7FY (tag Int: Stories and films).
- Clip C live in Story Hunter 1: the Josephides olive story, https://youtube.com/shorts/DC4i57_t1mA (tag Int: Hear the work). Replaced the Terry Willis link. Preview text now "eight hours, and one they'd never heard".
- Clip A live in Closed book 1 (10700660): Geoff to his dad, "I felt like you really warmed up, dad", 21s, https://youtube.com/shorts/HM6W7Mgx1jA (tag Int: Stories and films). Recut so Geoff fills the frame. Sits after "He told stuff he'd never told us." with the line "And here's Geoff, telling his own dad how much he'd opened up."
- All three cuts: Drive, Claude Outputs/Drip clips 2026-12-07.

## Who does what around a call (agreed with Neil, 7 Dec)

- Calendly sends every before-call email, tied to the meeting itself. Discovery calls keep their existing Brian and Noel emails (1hr, 24hr, 48hr). Making It Happen gets new clips only, so a family doing discovery then Making It Happen never sees a repeat.
- Kit only tags. Booked automation 2400244 now runs: Heat: Booked, exit the router (2400242), end. The "before we talk" email (10700650) no longer sends.
- Every live call type redirects to https://meandmyoldman.co.uk/booked with event details passed, which tags Heat: Booked via the kit-booked function: 45min and 30min Making It Happen, 1hr Discovery, 1hr Family Story Discovery, 1hr Family Discovery, 30min and 20min Family Story Discovery, 45min Warm Intros. Warm Intros lost its custom confirmation links (website, Instagram, LinkedIn) as a result; they're still saved in Calendly, just not shown.
- A call booked through the Calendly connector (create_invitee) doesn't tag. Book through the booking page instead.
- Making It Happen email 1 (1hr after booking) now uses Neil's parent testimonial montage, unlisted on YouTube 8 Dec: https://youtu.be/Ig9vummnpmE (4:09, speech ends about 2:05). Replaces the Vaughan Drive clip. LIVE in Calendly 8 Dec (Neil approved the text): automation "Making It Happen 1: parents montage (1hr after booking)", id e814160a-06bc-46f7-89df-eaca8a59a36d, on 30min and 45min Making It Happen, sent from neil@meandmyoldman.co.uk, "Watch here" hyperlinked to the YouTube clip, blank lines between paragraphs. Email 2 (24hr before) still to draft, needs a clip not used in the montage or the discovery emails.

### Making It Happen email 1, draft (8 Dec)

Subject: will they want to do it?

Hi {{invitee_first_name}},

Thanks for booking in.

By this stage most people have one question left, and it's rarely about dates or money. It's "Will Mum or Dad actually want to do it?"

So rather than me answering that, here are some parents who've done it. Four minutes. Best with a cuppa.

Watch here: https://youtu.be/Ig9vummnpmE

One of them says "I wouldn't have talked about all this stuff if you hadn't been provoking me." Another went home and started asking their own mum questions. She's 94. That's how they found out their dad sold a coat in the coldest winter on record to pay for her to give birth.

See you on {{event_date}}.

Neil

P.S. If a brother or sister should be on the call too, just forward them the invite. It's much easier when everyone hears it first hand.

## Adding the assets later

Each asset goes back in as a new line (with its link) in the spot named below, in Kit's editor. Republish the email after.

| Asset | Email | Where it goes |
|---|---|---|
| 45-sec call video | Before our call 1 (10700650), Hot 1 (10700657) | After "Bring a cuppa." |
| Clip A: a son or daughter surprised a guarded parent opened up | Closed book 1 (10700660) | After the bold quote "He told stuff he'd never told us." |
| Clip B: a parent or two siblings on what changed between them | Drifted 1 (10700663) | After Colin's "But now they can, and now they have." |
| Clip C: 60 secs from a family other than Abel and Keith | Story Hunter 1 (10700666) | Replaces the Terry Willis podcast link |
| Apple Music chapters screenshot, with the family's OK | Story Hunter 3 (10700668) | After "sitting as an album on their phone next to their music." |

## The emails

Kit is the master copy. In Quiet email 2, each answer in Kit also has one lead-in line before its link (for example "My Conversation Playbook is a gentle way in."). Those lines are not in this record.

### Before our call

**Email 1, day 1.** Subject: before we talk. Preview: bring a cuppa.

Hey,

Thanks for booking in. I'm looking forward to it.

Here's what the 30 minutes are.

You tell me a bit about your family. I ask a few questions. I tell you how it works and what it costs, so you're not left guessing.

There's nothing to prepare. Bring a cuppa.

**[ASSET: 45-second call video, recorded 7 Dec. Delete this line if it isn't in yet.]**

One thing to think about before we speak: who in the family would be first to say yes?

Hit reply and tell me who you're thinking of. A name is plenty.

Neil

P.S. If the time stops working, the link in your Calendly confirmation lets you move it. No need to explain.

---

### In memory

**Email 1, day 1.** Subject: a record of a voice. Preview: Colin had everything else.

Hey,

Colin Best lost Doreen. When we spoke, he said this:

"I've got loads and loads of photographs, loads and loads of pictures, going right back. But not a record of a voice."

I think about that line a lot. When my dad passed away, his voice was the first thing to start fading for me.

You told me you've already lost someone. I'm sorry.

Here's what I'd want someone to tell me. The people who knew them are still here.  
A brother.  
An aunt.  
The friend from the old job with the story you've never heard.

Their memories can still be recorded. In their voices.

**So one question, and I'd really like to know: who's still around who knew them?**

Hit reply. A name is enough.

Neil

---

**Email 2, +3 days.** Subject: for children he'd never meet. Preview: Sarah's story.

Hey,

Last year a wife asked me to do something I'd never done before.

Her husband had passed away. Their children would never meet him. She wanted them to know who he was anyway.

So we recorded the people who loved him. Each of them adding a piece he can't add himself.

{% if subscriber.tags contains "Int: In memory audio" %}You've already heard Sarah in her own words. This page has the rest of it, and how it works when the person has already passed away.{% else %}Sarah tells it better than I can. This page has her story, and how it works when the person has already passed away.{% endif %}  
→ [Read Sarah's story](https://www.meandmyoldman.co.uk/in-memory?utm_source=kit&utm_medium=email&utm_campaign=drip-in-memory&utm_content=im2-sarah)

Neil

P.S. There's no rush with any of this. Grief keeps its own timetable.

---

**Email 3, +4 days.** Subject: the only one left. Preview: in her own words.

Hey,

I want to share something a client said at the start of her mum's recording. I've changed her name.

"One of my greatest regrets in life is I never ask my grandparents and also my father about their family and their childhood and their passions. And I wish with all my heart that I had done that. And so that is my biggest regret in life. And I'm determined for it not to happen again with mommy. And mommy is the only one left to tell these stories."

And when it was all done:

"And the boys, your stories, I just loved hearing all three of our different perspectives on growing up in the same family, which was hilarious."

Harriet, on her mum's audio documentary

She'd missed the chance once. She wasn't going to miss it twice.

If there's someone still here whose stories you'd hate to lose, I'd love to talk it through. Thirty minutes, at your pace. Nothing to decide on the call.

{% if subscriber.tags contains "Heat: Booked" %}You're already booked in, so I'll see you on the call.{% else %}→ [Book a time to talk](https://calendly.com/meandmyoldman/30min-family-story-discovery-session?utm_source=kit&utm_medium=email&utm_campaign=drip-in-memory&utm_content=im3-call){% endif %}

Neil

P.S. If you're not ready, that's fine. Reply instead and tell me about the person you lost. I read every one.

---

### Hot

**Email 1, day 1.** Subject: what the 30 minutes are. Preview: you had a look.

Hey,

You had a look at my calendar the other day. Then life got in the way. Happens to all of us.

So here's what the 30 minutes actually are.

You tell me about {{ who }}. I ask a few questions. I explain how it works and what it costs.

No slides. Bring a cuppa.

**[ASSET: 45-second call video, recorded 7 Dec. Delete this line if it isn't in yet.]**

If one of the times works, grab it.

{% if subscriber.tags contains "Heat: Booked" %}You're already booked in, so I'll see you on the call.{% else %}→ [Pick a time](https://calendly.com/meandmyoldman/30min-family-story-discovery-session?utm_source=kit&utm_medium=email&utm_campaign=drip-hot&utm_content=hot1-call){% endif %}

Neil

---

**Email 2, +2 days.** Subject: one question. Preview: takes one click.

Hey,

One question, and one click to answer it.

**What would make now the right time to record {{ who }}?**

→ [A birthday coming up](https://www.meandmyoldman.co.uk/my-story?utm_source=kit&utm_medium=email&utm_campaign=drip-hot&utm_content=hot2-birthday)  
→ [A health scare](https://www.meandmyoldman.co.uk/my-story?utm_source=kit&utm_medium=email&utm_campaign=drip-hot&utm_content=hot2-health)  
→ [I'm ready, just busy](https://www.meandmyoldman.co.uk/my-story?utm_source=kit&utm_medium=email&utm_campaign=drip-hot&utm_content=hot2-busy)  
→ [Christmas](https://www.meandmyoldman.co.uk/my-story?utm_source=kit&utm_medium=email&utm_campaign=drip-hot&utm_content=hot2-christmas)

Click the one that fits. Or reply and tell me in your own words.

Neil

---

**Email 3, +3 days.** Subject: the right time. Preview: about what you told me.

Hey,

{% if subscriber.tags contains "Time: Birthday" %}You mentioned a birthday coming up. A daughter called Claire did this for her mum, and said something I've never forgotten: "I think she probably misses out a lot on being told how amazing she is." A birthday is a good reason to finally tell them.{% elsif subscriber.tags contains "Time: Health" %}You mentioned a health scare. I'm sorry, that's a lot to carry. I'll be honest about why it matters to me. When my dad passed away, there were so many things I hadn't asked him. I don't want that for you.{% elsif subscriber.tags contains "Time: Busy" %}You said you're ready, just busy. That's most of us. It's why the recordings happen online, around your diary, and I do the heavy lifting. Your part is turning up and talking.{% elsif subscriber.tags contains "Time: Christmas" %}You said Christmas. If you've just had one where the stories came out in drips round the table, then everyone went home, you'll know the feeling. The next one comes round fast.{% else %}There's rarely a perfect time. There's now, and there's later, and later has a habit of filling up.{% endif %}

I take on five families a month, so the diary does fill. If you'd like one of the spots, the first step is 30 minutes with me.

{% if subscriber.tags contains "Heat: Booked" %}You're already booked in, so I'll see you on the call.{% else %}→ [Book your 30 minutes](https://calendly.com/meandmyoldman/30min-family-story-discovery-session?utm_source=kit&utm_medium=email&utm_campaign=drip-hot&utm_content=hot3-call){% endif %}

Neil

---

### Warm Closed book

**Email 1, day 1.** Subject: not the type. Preview: what I hear first.

Hey,

When people first tell me about {{ who }}, I hear some version of the same thing.

They're not the type. They won't open up. They'll just tell the same five stories.

And then we sit down. Somebody from outside the family asks the questions. And something shifts.

One son put it simply afterwards:

**"He told stuff he'd never told us."**

**[ASSET: Clip A, a son or daughter surprised a guarded parent opened up, 30 to 60 secs, with its link. Until it's in, the quote above carries it.]**

It's rarely that they won't talk. It's that nobody has asked them properly. Or the person asking is the one they've spent forty years being a parent to.

Neil

---

**Email 2, +3 days.** Subject: what's stopping you?. Preview: one click.

Hey,

**Quick one. What's stopping you from asking {{ who }}?**

→ [They won't open up](https://www.meandmyoldman.co.uk/my-story?utm_source=kit&utm_medium=email&utm_campaign=drip-warm-closed&utm_content=wc2-wont-open-up)  
→ [The siblings won't agree](https://www.meandmyoldman.co.uk/my-story?utm_source=kit&utm_medium=email&utm_campaign=drip-warm-closed&utm_content=wc2-siblings)  
→ [The price](https://www.meandmyoldman.co.uk/my-story?utm_source=kit&utm_medium=email&utm_campaign=drip-warm-closed&utm_content=wc2-price)  
→ [The timing's not right](https://www.meandmyoldman.co.uk/my-story?utm_source=kit&utm_medium=email&utm_campaign=drip-warm-closed&utm_content=wc2-timing)  
→ [I don't know where to start](https://www.meandmyoldman.co.uk/my-story?utm_source=kit&utm_medium=email&utm_campaign=drip-warm-closed&utm_content=wc2-where-to-start)

Click the one that's true. I'll send you something useful on it.

And whichever you pick, this is yours: my Conversation Playbook. It's free, and it's how I'd start if I were you.  
→ [Get the Conversation Playbook](https://www.meandmyoldman.co.uk/conversationplaybook?utm_source=kit&utm_medium=email&utm_campaign=drip-warm-closed&utm_content=wc2-playbook)

Neil

---

**Email 3, +3 days.** Subject: I'll talk to them first. Preview: if that helps.

Hey,

{% if subscriber.tags contains "Obj: Will not open up" %}You said they won't open up. I hear that more than anything else, and here's what I've learned: the quiet ones often have the most to say. They just need someone who isn't their child doing the asking.{% elsif subscriber.tags contains "Obj: Siblings" %}You said the siblings won't agree. It's rarely that they disagree. It's that nobody has heard the same thing at the same time. I'm happy to talk to all of you together, so you have.{% elsif subscriber.tags contains "Obj: Price" %}You said the price. Fair enough. It's a real amount of money, and I'd rather tell you straight than dance round it. On a call I'll tell you exactly what each option costs, and you decide with the numbers in front of you.{% elsif subscriber.tags contains "Obj: Timing" %}You said the timing's not right. Then don't rush it. It's still worth knowing what's involved, so when the time comes you're not starting from scratch.{% elsif subscriber.tags contains "Obj: Where to start" %}You said you don't know where to start. That's the easiest one to fix. You start by talking to me for 30 minutes, and you leave knowing exactly what happens next.{% else %}Whatever's in the way, it's usually smaller than it looks from the outside.{% endif %}

And here's something I offer anyone with a parent who's "not the type". I'm happy to have a chat with them first. No recording. Just so they know who I am before anyone asks them anything.

{% if subscriber.tags contains "Heat: Booked" %}You're already booked in, so I'll see you on the call.{% else %}→ [Book 30 minutes with me](https://calendly.com/meandmyoldman/30min-family-story-discovery-session?utm_source=kit&utm_medium=email&utm_campaign=drip-warm-closed&utm_content=wc3-call){% endif %}

Neil

---

### Warm Drifted

**Email 1, day 1.** Subject: now they can. Preview: something Colin said.

Hey,

Families don't fall out. They drift.  
A busy year, then another.  
A group chat that's mostly birthdays and photos of the dog.

Colin Best said this to me after his family's recording:

"I don't think they would ever have said the things that they said without having had this opportunity, really."

And then:

**"But now they can, and now they have."**

**[ASSET: Clip B, a parent or two siblings on what changed between them, 30 to 60 secs, with its link. Until it's in, Colin's words carry it.]**

That's what a recording does that a phone call can't. Everyone hears the same stories at the same time. And then you've all got something to talk about.

Neil

---

**Email 2, +3 days.** Subject: the weekly family call. Preview: a template to steal.

Hey,

Something small you can do this week, no me required.

I made a Weekly Family Call template. It's a Google Doc. Copy it, and you've got a reason to ring that isn't the weather.  
→ [Get the Weekly Family Call template](https://docs.google.com/document/d/1V9KN6avJ__b6RvkeWYa-6ONQ5WaGUOsVRCWfbkROd6M/edit?usp=sharing)

Then forward this email to a sibling. Two of you is a plan. One of you is a nice idea.

Neil

P.S. If you try it, reply and tell me which question you used. I'm collecting the good ones.

---

**Email 3, +3 days.** Subject: nobody has to fly. Preview: somewhere for the calls to go.

Hey,

{% if subscriber.tags contains "Type: Between Two Worlds" %}You live a long way from home. The visits are so packed nobody sits down. Here's the thing: it's all recorded online. Nobody has to fly. They stay on their own sofa, and the stories come to you.{% elsif subscriber.tags contains "Type: Catch-Up" %}You already talk every week. That's more than most. This gives those calls somewhere to go. Instead of "how's work", you're asking about the house they grew up in.{% else %}Whatever's kept you apart, it doesn't need everyone in one room. It's all recorded online, so nobody has to fly.{% endif %}

If you'd like to know how it works, I'll walk you through it in 30 minutes. Bring a sibling if you like.

{% if subscriber.tags contains "Heat: Booked" %}You're already booked in, so I'll see you on the call.{% else %}→ [Book 30 minutes](https://calendly.com/meandmyoldman/30min-family-story-discovery-session?utm_source=kit&utm_medium=email&utm_campaign=drip-warm-drifted&utm_content=wd3-call){% endif %}

Neil

---

### Warm Story Hunter

**Email 1, day 1.** Subject: all at once. Preview: the jacket story.

Hey,

You've heard the stories.  
A bit at Christmas.  
A bit at a funeral.  
Never all at once.

That's the gap I work in. The whole thing, in order, in their own voice.

I talked about it on Terry Willis's podcast. If you've only got a few minutes, start at 33 minutes in, the jacket story.  
→ [Listen from the jacket story](https://www.youtube.com/watch?v=21DyjC-4IU4&t=1980s)

**[ASSET: Clip C, 60 secs from a family other than Abel and Keith. When it's in, it replaces the podcast link.]**

Neil

---

**Email 2, +3 days.** Subject: what's stopping you?. Preview: one click.

Hey,

**Quick one. What's stopping you from asking {{ who }}?**

→ [They won't open up](https://www.meandmyoldman.co.uk/my-story?utm_source=kit&utm_medium=email&utm_campaign=drip-warm-story&utm_content=ws2-wont-open-up)  
→ [The siblings won't agree](https://www.meandmyoldman.co.uk/my-story?utm_source=kit&utm_medium=email&utm_campaign=drip-warm-story&utm_content=ws2-siblings)  
→ [The price](https://www.meandmyoldman.co.uk/my-story?utm_source=kit&utm_medium=email&utm_campaign=drip-warm-story&utm_content=ws2-price)  
→ [The timing's not right](https://www.meandmyoldman.co.uk/my-story?utm_source=kit&utm_medium=email&utm_campaign=drip-warm-story&utm_content=ws2-timing)  
→ [I don't know where to start](https://www.meandmyoldman.co.uk/my-story?utm_source=kit&utm_medium=email&utm_campaign=drip-warm-story&utm_content=ws2-where-to-start)

Click the one that's true. I'll send you something useful on it.

Neil

---

**Email 3, +3 days.** Subject: what you end up holding. Preview: chapter one, press play.

Hey,

{% if subscriber.tags contains "Obj: Will not open up" %}You said they won't open up. I hear that more than anything else, and here's what I've learned: the quiet ones often have the most to say. They just need someone who isn't their child doing the asking.{% elsif subscriber.tags contains "Obj: Siblings" %}You said the siblings won't agree. It's rarely that they disagree. It's that nobody has heard the same thing at the same time. I'm happy to talk to all of you together, so you have.{% elsif subscriber.tags contains "Obj: Price" %}You said the price. Fair enough. It's a real amount of money, and I'd rather tell you straight than dance round it. On a call I'll tell you exactly what each option costs, and you decide with the numbers in front of you.{% elsif subscriber.tags contains "Obj: Timing" %}You said the timing's not right. Then don't rush it. It's still worth knowing what's involved, so when the time comes you're not starting from scratch.{% elsif subscriber.tags contains "Obj: Where to start" %}You said you don't know where to start. That's the easiest one to fix. You start by talking to me for 30 minutes, and you leave knowing exactly what happens next.{% else %}Whatever's in the way, it's usually smaller than it looks from the outside.{% endif %}

Here's what a family ends up holding. Their audio documentary in chapters, each with its own artwork, sitting as an album on their phone next to their music.

**[ASSET: screenshot of a family's chapters in Apple Music, with their OK]**

You press play on chapter one, and there they are.

{% if subscriber.tags contains "Heat: Booked" %}You're already booked in, so I'll see you on the call.{% else %}→ [Book 30 minutes](https://calendly.com/meandmyoldman/30min-family-story-discovery-session?utm_source=kit&utm_medium=email&utm_campaign=drip-warm-story&utm_content=ws3-call){% endif %}

Neil

---

### Quiet

**Email 1, day 1.** Subject: what's in the way?. Preview: one click.

Hey,

You've been reading my emails for a few weeks now. Thank you.

**Can I ask you one thing? What's stopping you from asking {{ who }}?**

→ [They won't open up](https://www.meandmyoldman.co.uk/my-story?utm_source=kit&utm_medium=email&utm_campaign=drip-quiet&utm_content=q1-wont-open-up)  
→ [The siblings won't agree](https://www.meandmyoldman.co.uk/my-story?utm_source=kit&utm_medium=email&utm_campaign=drip-quiet&utm_content=q1-siblings)  
→ [The price](https://www.meandmyoldman.co.uk/my-story?utm_source=kit&utm_medium=email&utm_campaign=drip-quiet&utm_content=q1-price)  
→ [The timing's not right](https://www.meandmyoldman.co.uk/my-story?utm_source=kit&utm_medium=email&utm_campaign=drip-quiet&utm_content=q1-timing)  
→ [I don't know where to start](https://www.meandmyoldman.co.uk/my-story?utm_source=kit&utm_medium=email&utm_campaign=drip-quiet&utm_content=q1-where-to-start)

One click. That's all.

Neil

---

**Email 2, +3 days.** Subject: about what you said. Preview: the short answer.

Hey,

{% if subscriber.tags contains "Obj: Will not open up" %}You said they won't open up. I hear that more than anything else, and here's what I've learned: the quiet ones often have the most to say. They just need someone who isn't their child doing the asking.  
→ [Get the Conversation Playbook](https://www.meandmyoldman.co.uk/conversationplaybook?utm_source=kit&utm_medium=email&utm_campaign=drip-quiet&utm_content=q2-playbook){% elsif subscriber.tags contains "Obj: Siblings" %}You said the siblings won't agree. It's rarely that they disagree. It's that nobody has heard the same thing at the same time. I'm happy to talk to all of you together, so you have.  
→ [Get the Weekly Family Call template](https://docs.google.com/document/d/1V9KN6avJ__b6RvkeWYa-6ONQ5WaGUOsVRCWfbkROd6M/edit?usp=sharing){% elsif subscriber.tags contains "Obj: Price" %}You said the price. Fair enough. It's a real amount of money, and I'd rather tell you straight than dance round it. On a call I'll tell you exactly what each option costs, and you decide with the numbers in front of you.  
→ [See the Snapshot](https://www.meandmyoldman.co.uk/snapshot?utm_source=kit&utm_medium=email&utm_campaign=drip-quiet&utm_content=q2-snapshot){% elsif subscriber.tags contains "Obj: Timing" %}You said the timing's not right. Then don't rush it. It's still worth knowing what's involved, so when the time comes you're not starting from scratch.  
→ [See the Snapshot](https://www.meandmyoldman.co.uk/snapshot?utm_source=kit&utm_medium=email&utm_campaign=drip-quiet&utm_content=q2-snapshot){% elsif subscriber.tags contains "Obj: Where to start" %}You said you don't know where to start. That's the easiest one to fix. You start by talking to me for 30 minutes, and you leave knowing exactly what happens next.  
→ [Get the Conversation Playbook](https://www.meandmyoldman.co.uk/conversationplaybook?utm_source=kit&utm_medium=email&utm_campaign=drip-quiet&utm_content=q2-playbook){% else %}Whatever's in the way, it's usually smaller than it looks from the outside.  
→ [Get the Conversation Playbook](https://www.meandmyoldman.co.uk/conversationplaybook?utm_source=kit&utm_medium=email&utm_campaign=drip-quiet&utm_content=q2-playbook){% endif %}

Neil

---

**Email 3, +3 days.** Subject: the smallest step. Preview: one hour, about your year.

Hey,

If a whole family documentary feels like a lot right now, there's a smaller way in.

It's called a Snapshot. One hour, you and me, on the story of your year. About an hour of audio back within 7 days.

Emma did one. Afterwards she wrote:

**"Because the details fade, memories distort- one day you'll want to remember how you felt in that season. Your kids will. Capture it. Forever."**

A Snapshot is £249. And if you book a documentary for {{ who }} within a month of it, the full £249 comes off.  
→ [See the Snapshot](https://www.meandmyoldman.co.uk/snapshot?utm_source=kit&utm_medium=email&utm_campaign=drip-quiet&utm_content=q3-snapshot)

Neil

P.S. Geoff did it the other way round. He'd done his dad's first: "the reason I did this was because we had done the one with dad and I saw the value of talking through things and guided conversations."

---

### Cold

**Email 1, day 1.** Subject: twelve minutes. Preview: and not one real thing said.

Hey,

A while back I spoke to my mum.

We talked for twelve minutes. I know it was twelve because I checked afterwards, wondering where the time went.

The kids' health.  
The weather.  
If the boiler man had been.  
A dishwasher making a noise it didn't used to make.  
A letter from the energy company she wasn't sure about.  
Then I was at pick-up.

Twelve minutes. Not one real thing said.

What I didn't tell her: I'd been thinking about her a lot.  
About her brother's health.  
About the stories she told at the dinner table when I was nine.  
About the fact that I don't actually know what her twenties were like.

And because of what I do now everyday, I realise it's this natural drift.

Nobody has stopped loving each other. Life just gets full.

After hundreds of hours of recording families, I've noticed every family tells its story in one of five ways.

Nobody chose theirs. It just happened while everyone was busy.

**Which one sounds like home?**  
→ [Catch-Up](https://www.meandmyoldman.co.uk/family/catch-up?utm_source=kit&utm_medium=email&utm_campaign=drip-cold&utm_content=cold1-catch-up): we talk all the time, we just never get past "how's work" and "how's Dad's hip"  
→ [Greatest Hits](https://www.meandmyoldman.co.uk/family/greatest-hits?utm_source=kit&utm_medium=email&utm_campaign=drip-cold&utm_content=cold1-greatest-hits): five stories at every dinner, and I still don't know where he grew up  
→ [Between Two Worlds](https://www.meandmyoldman.co.uk/family/between-two-worlds?utm_source=kit&utm_medium=email&utm_campaign=drip-cold&utm_content=cold1-between-two-worlds): I live far away from home, and the visits are so packed, we never talk  
→ [Drips and Drabs](https://www.meandmyoldman.co.uk/family/drips-and-drabs?utm_source=kit&utm_medium=email&utm_campaign=drip-cold&utm_content=cold1-drips-and-drabs): a tidbit at Christmas, a fragment at a funeral, never the full picture  
→ [Don't Go There](https://www.meandmyoldman.co.uk/family/dont-go-there?utm_source=kit&utm_medium=email&utm_campaign=drip-cold&utm_content=cold1-dont-go-there): the stories are all in there, we've just never found a way to hear them

Click the one that fits. You'll get a short page on that pattern, and the one question that tends to open it up.

Neil

P.S. Next time you ring, skip the dishwasher. Try: "Tell me something about your life I don't know." Then count to five before you say anything.

---
