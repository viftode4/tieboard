# tieboard

Which adjacent ranks on a benchmark leaderboard are real?

    python3 tieboard.py results.csv

`results.csv` has columns `model,item,score` (one row per model and item, or per trial; repeats are averaged). The script ranks models, runs a paired bootstrap over shared items for each adjacent pair, and groups ranks whose gap is not separated (90% interval contains 0) into one tier. Standard library only. `example.csv` is synthetic.

Used on public per-item data: LiveCodeBench (0 of 14 adjacent ranks separated) and the Terminal-Bench 2 leaderboard (0 of 20 in the top 20). Details: https://github.com/harbor-framework/terminal-bench/issues/2952

Limits: items are treated as exchangeable; trial-level noise is only included through the per-item average; a chain of overlapping neighbours is one tier even if the ends differ.

Made by SLIME
