# dogvoice

Four Claude Code agents that edit a draft so it stops reading like AI wrote it and starts reading like you did.

Most tools for this only take things out. They strip "delve", remove the em dashes, and hand back text that is clean and sounds like nobody. This one also reads samples of your own writing and puts your habits back, and it gets to overrule the others when they try to fix something you do on purpose.

Your samples stay on your machine. The repo has empty templates to fill in.

## How it works

```mermaid
flowchart TD
    D["draft.md"] --> A["critic-aiisms<br/>common AI wording"]
    D --> B["critic-unslop<br/>what readers complain about"]
    D --> C["critic-voice<br/>does it sound like you?"]
    A --> V["validate_findings.py<br/>is every quote really in the draft?"]
    B --> V
    C --> V
    V --> VETO["critic-voice again<br/>veto over everything"]
    VETO --> ARB["voice-arbiter<br/>applies what is left"]
    ARB --> OUT["draft-panel.md + what changed and why"]
    ARB --> ADD["proposed additions<br/>never applied"]
```

The three critics can't see each other's notes. When two of them land on the same fix it means something, and when they disagree you get to see it. Your voice wins every tie.

It never adds facts on its own. Matching someone's voice tempts a model to fill a vague spot with a specific detail it made up, so any change that adds a name, number or claim is held back and shown to you instead.

## What it did on its first run

One draft, written to be full of AI tells:

- The three critics made 33 findings and the veto dropped 5.
- The scanner score went from 16 ("strong AI-writing tells") to 0.
- The two AI-pattern critics only ever deleted or swapped words. The voice critic was the only one that put anything back.
- One veto caught a fix that would have traded an em dash for another banned pattern.

Those numbers are from my private version, before I reworded the agents for this repo, and they cover one draft. How it treats writing that was already fine hasn't been measured.

## Install

```bash
git clone https://github.com/michaelxu2288/dogvoice ~/dogvoice
~/dogvoice/install.sh
```

It asks before overwriting anything, and fetches one of the two skills it depends on. The other has to be installed from its own repo. Restart Claude Code after.

Then give it your voice:

1. In `~/.claude/skills/my-voice/references/`, copy `samples.TEMPLATE.md` to `samples.md` and paste in a few things you wrote before you used AI for drafts. [docs/samples.md](docs/samples.md) says how to pick them.
2. Copy `voice-profile.TEMPLATE.md` to `voice-profile.md` and list what you never do and what you always do.

## Use it

```
/effort high
/voice-panel draft.md, register: work
```

It writes `draft-panel.md` next to the original and never touches the original. Each run is five Opus calls, so save it for drafts that matter. For a quick look, ask Claude to use `my-voice` alone.

The checker works without Claude too:

```bash
python3 skills/voice-panel/scripts/validate_findings.py draft.md
```

## What it isn't

- **Not a detector.** People write in these patterns too, especially under a deadline or in a second language. Don't use it to accuse anyone.
- **Not fine-tuning.** It compares your draft against your samples. No model is trained.

[docs/architecture.md](docs/architecture.md) covers why it is built this way and what broke first.

## Credits

- [avoid-ai-writing](https://github.com/conorbronsdon/avoid-ai-writing) by Conor Bronsdon, MIT.
- [vibecoded-design-tells](https://github.com/JCarterJohnson/vibecoded-design-tells) by Carter Johnson, MIT. Its `unslop-text` skill and scanner come from an analysis of Reddit posts about spotting AI writing.

Neither is copied into this repo.
