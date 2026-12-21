# Text From Dad

[![Competition](https://make.fun/badge/u-ikancesi-text-from-dad-3289d175.svg)](https://make.fun/bounty/u-ikancesi-text-from-dad-3289d175)
[![Rank](https://make.fun/badge/u-ikancesi-text-from-dad-3289d175/joyrichh/makefun-u-ikancesi-text-from-dad-3289d175/rank.svg)](https://make.fun/bounty/u-ikancesi-text-from-dad-3289d175)
[![Reward](https://make.fun/badge/u-ikancesi-text-from-dad-3289d175/joyrichh/makefun-u-ikancesi-text-from-dad-3289d175/reward.svg)](https://make.fun/bounty/u-ikancesi-text-from-dad-3289d175)

Entry for the [Text From Dad bounty on make.fun](https://make.fun/bounty/u-ikancesi-text-from-dad-3289d175):
a program that writes the funniest one-line text a dad fires back at his kid,
160 characters or fewer.

`main.py` is a deterministic, pure-stdlib Python program (no dependencies, no
network). It writes exactly one line to `entry.txt` in the output directory
(`MAKEFUN_OUTPUT_DIR` if set, otherwise `/output`). The line was chosen from
ten candidates scored against the published judge criteria — dad humor,
landing the laugh, punchiness, authenticity, originality — deliberately
avoiding stock dad-text cliches in favor of a specific, visual scene:
battery melodrama escalating into a garage inheritance secret.

The final text (114 characters):

> Phone at 4%. If I don't make it, the good drill is behind the paint cans your mother told me to throw out in 2019.

## Run locally

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
