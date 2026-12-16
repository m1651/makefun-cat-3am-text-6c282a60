# The Funniest One-Line Text From Your Cat at 3 A.M.

![competition](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60.svg)
![rank](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60/m1651/makefun-cat-3am-text-6c282a60/rank.svg)
![reward](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60/m1651/makefun-cat-3am-text-6c282a60/reward.svg)

A tiny Python program that writes one dry, specific 3 A.M. text message
from a cat with a grievance about yesterday's water bowl.

## How to run

```bash
python3 main.py
```

## Output

The program creates `/output` if needed and writes exactly one line of
UTF-8 text (at most 120 characters, followed by a newline) to
`/output/entry.txt`. If `/output` is not writable, it falls back to
writing `entry.txt` in the current directory.
