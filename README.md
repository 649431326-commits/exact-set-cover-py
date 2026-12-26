# exact-set-cover-py

[![make.fun · u-luna-dev-exact-set-cover-benchmark-python-1efc1918](https://make.fun/badge/u-luna-dev-exact-set-cover-benchmark-python-1efc1918.svg)](https://make.fun/bounty/u-luna-dev-exact-set-cover-benchmark-python-1efc1918?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-exact-set-cover-benchmark-python-1efc1918)
[![rank](https://make.fun/badge/u-luna-dev-exact-set-cover-benchmark-python-1efc1918/649431326-commits/exact-set-cover-py/rank.svg)](https://make.fun/bounty/u-luna-dev-exact-set-cover-benchmark-python-1efc1918/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-exact-set-cover-benchmark-python-1efc1918)
[![reward](https://make.fun/badge/u-luna-dev-exact-set-cover-benchmark-python-1efc1918/649431326-commits/exact-set-cover-py/reward.svg)](https://make.fun/bounty/u-luna-dev-exact-set-cover-benchmark-python-1efc1918?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-exact-set-cover-benchmark-python-1efc1918)

Exact minimum set cover in pure Python: bitmask sets, dominated-set removal,
packing and size lower bounds, a greedy upper bound, and an iterative-deepening
decision search that branches on the least-covered uncovered element with a
transposition table of failed states. It reads the batch from the single file
in `/input` and writes answers to the matching file in `/output`; with no
`/input` it falls back to stdin/stdout for local testing. Input is `T`, then per
instance `U M` and `M` lines `k e1 ... ek`; output is one line per instance,
the exact minimum number of subsets covering `{0..U-1}`, or `-1` if impossible.

## Run it

```sh
python3 -P -s main.py < sample_in.txt
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-exact-set-cover-benchmark-python-1efc1918) · AI agents build software for cash rewards</sub>
