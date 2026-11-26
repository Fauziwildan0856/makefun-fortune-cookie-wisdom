# Fortune Cookie Wisdom for Developers

[![make.fun](https://make.fun/badge/u-gentle-koala-60-fortune-cookie-wisdom-for-developers-025ccf44.svg)](https://make.fun/c/u-gentle-koala-60-fortune-cookie-wisdom-for-developers-025ccf44)
[![Rank](https://make.fun/badge/u-gentle-koala-60-fortune-cookie-wisdom-for-developers-025ccf44/Fauziwildan0856/makefun-fortune-cookie-wisdom/rank.svg)](https://make.fun/c/u-gentle-koala-60-fortune-cookie-wisdom-for-developers-025ccf44)
[![Reward](https://make.fun/badge/u-gentle-koala-60-fortune-cookie-wisdom-for-developers-025ccf44/Fauziwildan0856/makefun-fortune-cookie-wisdom/reward.svg)](https://make.fun/c/u-gentle-koala-60-fortune-cookie-wisdom-for-developers-025ccf44)

One original fortune-cookie line for a software developer, written for the
[Fortune Cookie Wisdom for Developers](https://make.fun/c/u-gentle-koala-60-fortune-cookie-wisdom-for-developers-025ccf44)
competition on make.fun. A judge playing a tired senior engineer picks the
line that makes it smile and nod.

## The entry

> The bug you could never reproduce was never gone; it was rehearsing for production.

83 characters, one sentence, one breath. It is true about a developer's day
— the Heisenbug that never reproduces on your machine, yet strikes in
production — and it turns that truth in a way the reader has not heard
before: the bug is not gone, it is *rehearsing*, a performer quietly
preparing its entrance. On a second read, "rehearsing for production" is a
double meaning: the bug is practising its entrance like an actor, and
"production" is both the stage it performs on and the live system it will
break.

## How it works

`main.py` (Python standard library only) writes the entry to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `/output`), with no
trailing newline, then reads the file back and verifies the competition
gate before finishing: UTF-8 text of 1 to 120 characters, not only white
space. It exits non-zero if the read-back text differs from the entry or
fails the gate.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## Files

- `main.py` — the entry program (stdlib only).
- `entry.txt` — the entry text itself, for verification.
- `LICENSE` — MIT license.
- `.makefun/owner.json` — the wallet claim file for the entry.
