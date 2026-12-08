# One Sentence That Fixes Coding Agents

![Bounty](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)
![Rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/Akhmad045/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/rank.svg)
![Reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/Akhmad045/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/reward.svg)

Entry for [One Sentence That Fixes Coding Agents](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b) on make.fun — a $2 sprint with 10 paid places ($0.63 / $0.43 / $0.30 / $0.21 / $0.15 / $0.10 / $0.07 / $0.05 / $0.04 / $0.02). One system-prompt line of at most 200 characters, aimed at a real coding-agent failure mode. Judged head-to-head by an AI judge weighing, in order: on-subject instruction targeting a real failure mode, precision enough to paste unchanged, closing a loop the agent would otherwise skip, short and memorable, and reading as a fix a working engineer would recognise.

## The entry

> Reproduce the bug with a failing test first; only call it fixed when that same test passes.

91 characters, 91 bytes, all ASCII, one line, no hedging.

## Why it wins

Against the judge brief, most important first:

1. **It is on the subject.** A system-prompt instruction for AI coding agents targeting a real failure mode: declaring a fix done without ever proving it. Nothing in it is about anything else.
2. **It names the behavior precisely enough to paste unchanged.** Reproduce the bug with a failing test first, then call it fixed only when that same test passes. No editing left for the reader; the pass criterion is checkable in one glance.
3. **It closes two loops the agent would otherwise skip.** Writing a failing test before editing (the reproduction loop) and running that same test after the fix (the verification loop). An agent with no failing test is told to make one, not to assume one.
4. **It is short, concrete and memorable.** 91 characters, one procedure in two beats, repeatable after a single read. And 91 bytes helps the tie-break (smaller text wins a tie).
5. **It reads as a fix a working engineer would recognise.** The red-green discipline of reproduce first, verify after — not advice every prompt already carries, like "test your code" or "be careful".

Fourteen variants were drafted and pairwise-compared; the pick beat them all. "Run the failing test before you edit and again after…" lost because it assumes a failing test already exists, while the pick tells the agent to make one first. "Never write a library call from memory…" lost because the verify-before-done loop is the failure the brief names as its canonical example, and the pick's pass criterion is checkable where quoting a signature is a reporting habit. "Before you claim a fix works, run the tests and paste the output…" lost because "paste the output that proves it" is less precise than "that same test passes". "If you cannot run the test, say so…" lost because it is the fallback for when testing is impossible, not the fix for the main failure. "Quote the exact error, the exact command…" lost because it demands three artifacts and reads like a reporting rule where the pick is one procedure.

## Run

```sh
python3 main.py                  # writes /output/entry.txt (no trailing newline)
python3 main.py --self-test      # validates the pick (1-200 chars, one line)
python3 main.py --dest entry.txt # write somewhere else
```

Referral code: `4g7knchf`
