---
name: voice-panel
description: "Run the four-agent panel on a piece of writing. Three critics (common AI patterns, reader-reported tells, and the writer's own samples) read it separately, the voice critic gets a veto over all of it, and an arbiter applies what is left and shows the disagreements. Use for 'run the panel', 'voice panel', or when a draft that matters should lose its AI tells and sound like its writer. Slower and pricier than running one skill."
---

# voice-panel

Three critics read the same draft **separately**, so they can't anchor on each other. A fourth agent combines them under a fixed order of priority.

| Agent | What it knows | What it catches |
|---|---|---|
| `critic-aiisms` | the `avoid-ai-writing` word lists | common AI vocabulary and phrasing |
| `critic-unslop` | `unslop-text`, built from Reddit threads about spotting AI writing | what readers complain about: em dashes, flat rhythm, flattery |
| `critic-voice` | the writer's samples | whether it still sounds like them |

`critic-voice` breaks ties. A draft with no tells that sounds like nobody is still a failure.

## Input

A file path. If you were given pasted text, save it to a file first, because the critics report line numbers and the arbiter needs something stable to edit. Ask which register to use if it isn't clear, and pass it to `critic-voice`.

## Steps

Findings travel on **disk**, because long JSON gets cut off in agent replies. Each critic writes to `<dir-of-input>/.panel/` and answers with one line.

**1. Three critics, at the same time.** Send them in one message. Tell none of them about the others.

```
Agent(critic-aiisms, "DETECT-ONLY.   File: <path>. Register: <reg>.")
Agent(critic-unslop, "Scan then read. File: <path>. Register: <reg>.")
Agent(critic-voice,  "MODE: ANALYZE.  File: <path>. Register: <reg>.")
```

**2. Validate.** This checks that every quoted span is really in the draft and writes `.panel/merged.json`. Fix anything it reports before going on.

```bash
python3 ~/.claude/skills/voice-panel/scripts/validate_findings.py <path>
```

**3. Veto.**

```
Agent(critic-voice, "MODE: VETO. File: <path>. Register: <reg>. Findings: .panel/merged.json.
                     Write verdicts to .panel/C-vetoes.json, one for every id.")
```

Don't skip this to save a round. Critic C only flags what it noticed, so without a veto the other two quietly remove habits nobody defended.

**4. Arbitrate.**

```
Agent(voice-arbiter, "File: <path>. Findings and vetoes are in .panel/.
                      Give the change list, the conflicts and the final text.")
```

## What to show the writer

Show the conflicts and the **Proposed additions** as well as the final text. Additions are never applied, because a voice pass likes to fill a vague spot with a specific detail it made up. The writer decides what goes in.

The final text goes in a new file next to the original. The original is never overwritten.

## When not to use it

Five Opus runs is a lot for a short message. For a quick check, use `avoid-ai-writing` in detect mode, `unslop-text`, or `my-voice` alone.
