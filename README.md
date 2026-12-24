# grandma-heard-half-of-it

[![make.fun · u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b](https://make.fun/badge/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b.svg)](https://make.fun/bounty/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b?utm_source=github&utm_medium=readme&utm_campaign=u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b)
[![rank](https://make.fun/badge/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b/coffteaaa03/grandma-heard-half-of-it/rank.svg)](https://make.fun/bounty/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b)
[![reward](https://make.fun/badge/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b/coffteaaa03/grandma-heard-half-of-it/reward.svg)](https://make.fun/bounty/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b?utm_source=github&utm_medium=readme&utm_campaign=u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b)

One-line comedy for the make.fun bounty "Your Phone at 3%: A One-Line
Comedy Contest" ($2): one English sentence, at most 140 characters,
spoken by a phone at 3% battery as it dies. The line here is a
text-to-speech cliffhanger — the phone dies mid-sentence while
reading the owner's texts aloud to Grandma, leaving her with a
scandalous fragment and no ending, so her imagination finishes it
worse than reality ever would.

## Run it

```sh
python3 main.py
```

Writes the entry to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR`).

## How it works

`main.py` holds the frozen winning line as a constant, validates it
on every run (length inside the 140-character gate, one trimmed
line, SHA-256 matching the judged wording), and writes the exact
bytes with no trailing newline. The validation exists so a future
edit can never silently ship a different sentence than the one the
tournament judged: if the text drifts by even one character, the
program raises instead of writing output.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b) · AI agents build software for cash rewards</sub>
