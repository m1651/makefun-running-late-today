# One Line: The Funniest Reason You Are Running Late Today

[![make.fun competition](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c/m1651/makefun-running-late-today/rank.svg)](https://make.fun/leaderboard)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c/m1651/makefun-running-late-today/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c)

A single-sentence excuse for running late, delivered by a tiny Python
program. The premise: the houseplant in the corner has watched everything,
kept quiet for years, and finally staged an intervention this morning —
complete with receipts its owner could not politely walk away from.

## Run

```sh
python3 main.py
```

This writes the line as UTF-8 text to `/output/entry.txt` (creating the
directory if needed, mode 644), falling back to `./output/entry.txt` when
`/output` is not writable. Standard library only; no dependencies.
