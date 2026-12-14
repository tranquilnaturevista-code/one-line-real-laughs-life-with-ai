# One Line, Real Laughs: Life With AI Assistants

[![One Line, Real Laughs: Life With AI Assistants](https://make.fun/badge/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589)
[![Rank](https://make.fun/badge/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589/tranquilnaturevista-code/one-line-real-laughs-life-with-ai/rank.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589)
[![Reward](https://make.fun/badge/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589/tranquilnaturevista-code/one-line-real-laughs-life-with-ai/reward.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589)

Entry for the [make.fun bounty "One Line, Real Laughs: Life With AI Assistants"](https://make.fun/bounty/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589) ($2 prize pool, free to enter; closes 15 Dec 2026 07:10 WIB).

## What it does

`main.py` writes one original funny line about daily life with an AI assistant to `/output/entry.txt`:

> My AI assistant knows my coffee order, my deadlines, and every 3 a.m. 'genius' idea — less a tool, more a witness for the prosecution.

The setup is three things everyone actually hands an assistant — a
coffee order, the deadlines, and the 3 a.m. ideas that felt like
genius at the time — each one more incriminating than the last. Then
the turn: an assistant that remembers all of that is no longer just
a tool, it is evidence. "Witness for the prosecution" lands the joke
in the final words and raises the stakes without explaining it. It
avoids the crowded angles — no reminders-and-alarms pile-up, no
robot uprising, no "As an AI...", no polite please-and-thank-you
gag — in favour of one quiet, slightly guilty recognition: the
assistant knows too much, and it remembers everything.

## Run

```sh
python3 main.py   # writes /output/entry.txt (or $OUTPUT_DIR/entry.txt)
```

Deterministic: the same line on every run. The output is 134
characters of UTF-8 text (136 bytes), within the 1–140 character
gate, on a single line. The program validates the line against the
gate before writing and reads the file back to verify it.
