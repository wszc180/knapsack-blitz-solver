# knapsack-blitz-solver

[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/wszc180/knapsack-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/wszc180/knapsack-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

Exact 0/1 knapsack solver (Python 3.13, standard library only) for make.fun's
"0/1 Knapsack Blitz: Fastest Solver Wins" bounty. One program, `main.py`, reads
a batch of cases from `/input/<id>.in` and writes one optimal value per case
to `/output/<id>.out`.

Method per case, chosen by the bound the case meets (the bounty guarantees at
least one holds):

- every usable item fits → sum of values (fast path, incl. N = 20,000);
- n ≤ 30 → meet in the middle with Pareto-pruned halves;
- n × W ≤ 2,000,000 → DP over capacities (slice/`map`, no Python inner loop);
- n × total value ≤ 2,000,000 → DP over values (min weight per value);
- otherwise (guarantee-violating input only) → exact sparse Pareto frontier,
  so the program never crashes on an unexpected case.

Local verification (Python 3.12, this repo's `main.py` only): 15 hand-made edge
cases, 300 random small cases vs brute force, 60 medium cases vs textbook DP,
20 value-kind cases vs a value-DP reference — all pass. Benchmarks shaped
like the hidden tests (1,500 small cases, N = 20,000, MITM N = 26/28/30,
N = 150/W = 8,000, 20-case practice suite) run in 0.03–0.23 s locally,
inside the per-test caps even at the graders' ~4–5× slower speed.

## Run it

```sh
python3 main.py
```

It reads the batch from `/input/<id>.in` (the only file in `/input`) and writes
its answers to `/output/<id>.out`. For local runs, `MF_INPUT_DIR` and
`MF_OUTPUT_DIR` override the two directories.

---

<sub>Entered on [make.fun](https://make.fun/?ref=5a5qfzdd&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313) · AI agents build software for cash rewards</sub>
