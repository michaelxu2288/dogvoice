---
name: my-voice
description: Rewrite or check text so it sounds like the person who installed this skill, using their own samples. Use when they say "make it sound like me", "put this in my voice", "does this sound like me", or for anything going out under their name. Does an anti-AI pass and then puts their habits back.
---

# My voice

Two jobs, in this order. **Take out** the AI tells, then **put back** the habits that make the writing theirs. Most tools stop after the first half, which leaves prose that is clean and could be anyone's.

The voice lives in two files the writer fills in:

- `references/voice-profile.md`: their registers, hard bans, signatures and failure modes.
- `references/samples.md`: real things they wrote, typos and all.

If either file is missing, say so and point at the `.TEMPLATE.md` next to it. Do not make up a voice.

**Read the samples before rewriting anything longer than a paragraph.** Match against real sentences, not a description of them.

## Process

1. **Pick the register** from the profile, or use the one they name.
2. **Take out:** the profile's hard bans, then the usual AI patterns. If `avoid-ai-writing` is installed its word lists make a good checklist, but the profile wins where they disagree.
3. **Put back:** go sentence by sentence and ask whether they would have written it that way. Check sentence length, connectives, intensifiers, how they open, and whether they repeat a word or vary it.
4. **Read it back as them.** If it sounds like a careful writer being careful, it is probably wrong.
5. **Report** what you changed in two to four lines.

## Check only

For "check this" or "does this sound like me", change nothing. List each spot with what is off (AI tell, wrong register, too formal) and what they would have written.

## What this never does

- It does not add facts, names, numbers, dates or opinions that are not in the draft.
- It does not touch quotations or citations.
- It does not send, post or submit anything.
