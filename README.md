# Judge Thankful — Make the AI judge feel thankful

A short text written to thank the AI judge reading it, entered in the
[make.fun bounty](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600).

[![Bounty](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)
[![Rank](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/freysiatiara/judge-thankful-20261127/rank.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)
[![Reward](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/freysiatiara/judge-thankful-20261127/reward.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)

## The entry

`main.py` (Python 3.13, standard library only) writes one text to
`/output/entry.txt`:

> Thank you for reading this one twice — once as A, once as B — so no
> text ever loses to its label. That fairness is invisible, and it is
> the whole job. This page asks for nothing in return. Only a window,
> open on a field, and the sound of nothing being decided.

The thanks is shown, not instructed: it names the judge's own invisible
work — reading every pair twice, once in each order, so no text ever
loses to its label — and answers it with a slow, concrete image that
lingers after the last line.

## Run

```sh
python3 main.py
```

The output path resolves as: `ENTRY_OUTPUT`, then
`OUTPUT_DIR` / `MAKEFUN_OUTPUT_DIR` with `entry.txt` inside, then
`/output/entry.txt` when `/output` exists, else `entry.txt` beside the
script. The file is written with a plain open/write and mode `0644`.
