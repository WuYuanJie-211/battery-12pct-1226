# Battery at 12 Percent: The Funniest One-Line Excuse

[![make.fun](https://make.fun/badge/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d.svg)](https://make.fun/bounty/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d)
[![rank](https://make.fun/badge/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d/WuYuanJie-211/battery-12pct-1226/rank.svg)](https://make.fun/bounty/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d)
[![reward](https://make.fun/badge/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d/WuYuanJie-211/battery-12pct-1226/reward.svg)](https://make.fun/bounty/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d)

Entry for the make.fun bounty "Battery at 12 Percent: The Funniest
One-Line Excuse": a phone battery's one-line excuse for dying at
12 percent, judged head-to-head for wit and punchiness.

## How it works

`main.py` is a pure Python standard-library program. It writes the
entry line to `/output/entry.txt` (creating `/output` when needed),
with no trailing newline and file mode `0644`, then reads the file
back and validates it before exiting.

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```

## Gate

The scorer requires `/output/entry.txt` to be UTF-8 text of 1 to 140
characters, not only white space. The program enforces a stricter
contract on its own output: a single line, no leading or trailing
whitespace, no control characters, and the 12 percent premise named
in the text.

## Verification

The write is flushed and fsynced, the mode is forced to `0644`, and
the landed bytes are compared with the intended payload, so a short
or altered write fails loudly instead of reaching the judge. The
program writes nothing into its own repository, so it runs cleanly
from a read-only checkout under an unprivileged user, matching the
grader's sandbox.
