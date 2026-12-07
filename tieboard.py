#!/usr/bin/env python3
"""tieboard: which adjacent ranks on a benchmark leaderboard are real?
Input CSV with columns model,item,score (score per item, 0..1; repeat rows per trial are averaged).
Usage: python3 tieboard.py results.csv [--b 2000] [--alpha 0.1]
Method: paired bootstrap over items. For each pair of adjacent ranks it resamples the items the two models
share and reports the interval on the score difference. Ranks whose interval to the row above contains 0
are grouped into one tier. Stdlib only."""
import csv, random, sys
from collections import defaultdict
def main(path, B=2000, alpha=0.1, seed=1):
    S = defaultdict(lambda: defaultdict(list))
    for r in csv.DictReader(open(path)):
        S[r['model']][r['item']].append(float(r['score']))
    M = {m: {i: sum(v)/len(v) for i, v in d.items()} for m, d in S.items()}
    order = sorted(M, key=lambda m: -sum(M[m].values())/len(M[m]))
    rnd = random.Random(seed)
    print('rank tier model                                    score  gap_to_next  CI')
    tier = 1
    for k, m in enumerate(order):
        sc = 100*sum(M[m].values())/len(M[m])
        line = f'{k+1:>4} {tier:>4} {m:<40} {sc:6.1f}'
        if k+1 < len(order):
            n = order[k+1]; items = sorted(set(M[m]) & set(M[n]))
            d = [M[m][i]-M[n][i] for i in items]; N = len(d)
            bs = sorted(sum(d[rnd.randrange(N)] for _ in range(N))/N for _ in range(B))
            lo, hi = bs[int(alpha/2*B)], bs[int((1-alpha/2)*B)-1]
            line += f'  {100*sum(d)/N:6.1f}  [{100*lo:.1f},{100*hi:.1f}] ({N} items)'
            if lo > 0: tier += 1   # next row is separated from this one
        print(line)
if __name__ == '__main__':
    a = sys.argv[1:]; main(a[0], int(a[a.index('--b')+1]) if '--b' in a else 2000, float(a[a.index('--alpha')+1]) if '--alpha' in a else .1)
