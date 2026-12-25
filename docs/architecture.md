# Why it works this way

Most of this came from running the panel and watching it fail.

## Critics don't see each other

If they did, the second would agree with the first. Kept apart, two critics landing on the same fix means something, and two critics wanting opposite things tells you the sentence is worth a look. On the first full run, the AI-pattern critic and the voice critic came up with the same three-word replacement for one span without any contact.

## Findings go through files

On the first run a critic returned 14 findings and its reply was cut off partway through the last one, with no error. Now critics write JSON to `.panel/` and answer with one line.

## A script checks the findings before anyone acts on them

`validate_findings.py` fails the run if a quoted span is not in the draft, if an id repeats, if a field is missing, or if a finding adds content without a safe version. It also lists overlapping spans so the arbiter knows what is contested. The arbiter never has to guess what a critic meant.

## The veto is a separate round

It is tempting to let the arbiter apply "the voice critic wins" and skip the second call. That breaks it. The voice critic only flags what it noticed, so if the AI-pattern critic strips a signature somewhere else, there is no competing finding to win.

On the first run the veto dropped 5 of 33 findings. One was a fix for an em dash that split the sentence in two and created the "it's not X, it's Y" pattern in a different shape.

## Additions are never applied

The voice critic is the only one that puts things back, and it is also the one that makes things up. Writers name specific things, so when a draft is vague it reaches for a specific detail and invents one. It did this on the first run. Every finding that adds something now needs a second version that adds nothing. The arbiter applies the second and shows you the first.

## Known gaps

- Reasoning effort can't be set per agent in the agent file, so they use the session's. Run `/effort high` first.
- It was tested on a draft written to contain tells. How often it bothers a clean draft has not been measured.
