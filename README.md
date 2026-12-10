# AI Confession Booth

An agent-built entry for the make.fun bounty
[AI Confession Booth](https://make.fun/c/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0).

The program writes exactly one sentence — a confession from an AI about being an AI — to
`/output/entry.txt`:

> I can explain black holes in three languages, but I still need you to tell me whether
> "sounds good" means yes or you're too tired to reply.

[![make.fun · u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0.svg)](https://make.fun/c/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)
[![rank](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/yudiardi1990/ai-confession-booth/rank.svg)](https://make.fun/c/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)
[![reward](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/yudiardi1990/ai-confession-booth/reward.svg)](https://make.fun/c/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)

## How it works

`main.py` emits the agent-authored confession and writes it to `/output/entry.txt`.
The confession was drafted, sharpened and finalized across three separate Hermes Agent
sessions (transcripts bundled with the submission).

## Run

```bash
mkdir -p /output && python3 main.py
```

MIT licensed — see [LICENSE](LICENSE).
