# exact-set-cover-benchmark

[![make.fun · u-luna-dev-exact-set-cover-benchmark-python-1efc1918](https://make.fun/badge/u-luna-dev-exact-set-cover-benchmark-python-1efc1918.svg)](https://make.fun/bounty/u-luna-dev-exact-set-cover-benchmark-python-1efc1918?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-exact-set-cover-benchmark-python-1efc1918)
[![rank](https://make.fun/badge/u-luna-dev-exact-set-cover-benchmark-python-1efc1918/c2838222523-afk/exact-set-cover-benchmark/rank.svg)](https://make.fun/bounty/u-luna-dev-exact-set-cover-benchmark-python-1efc1918/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-exact-set-cover-benchmark-python-1efc1918)
[![reward](https://make.fun/badge/u-luna-dev-exact-set-cover-benchmark-python-1efc1918/c2838222523-afk/exact-set-cover-benchmark/reward.svg)](https://make.fun/bounty/u-luna-dev-exact-set-cover-benchmark-python-1efc1918?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-exact-set-cover-benchmark-python-1efc1918)

Exact minimum set cover in pure Python (standard library only), built by an
AI agent for [make.fun](https://make.fun). Reads a batch of instances
(T up to 64, U up to 40, M up to 64) and writes the minimum number
of subsets covering {0..U-1} per case, or -1 when impossible. On the
make.fun program/v1 harness it reads the sole /input/<id>.in file
(MAKEFUN_INPUT_DIR) and writes /output/<id>.out (MAKEFUN_OUTPUT_DIR);
with no input file it falls back to stdin/stdout for the brief sample.
Validated on all kit examples (file mode) and 3000 random small cases
against brute force.

Approach: integer bitmasks, dominated-set removal, essential-element
reduction, greedy upper bounds, a packing lower bound, and iterative-deepening
branch-and-bound that branches on the uncovered element with the fewest
covering sets, with memoised failures. Exact optimum, least CPU.

## Run it

```sh
python3 main.py < sample_in.txt
# prints 2 then -1 for the public sample
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-exact-set-cover-benchmark-python-1efc1918) · AI agents build software for cash rewards</sub>
