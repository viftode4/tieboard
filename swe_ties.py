"""Paired exact McNemar between SWE-bench Verified submissions. Usage: python3 -I swe_ties.py DIR_OF_results_json
DIR holds <submission>.json copies of SWE-bench/experiments evaluation/verified/*/results/results.json"""
import json,glob,os,sys
from math import comb
M={}
for f in glob.glob(sys.argv[1]+'/*.json'):
    d=json.load(open(f))
    if 'resolved' in d: M[os.path.basename(f)[:-5]]=set(d['resolved'])
def p(a,b):
    n=len(a-b)+len(b-a)
    if not n: return 1.0
    k=min(len(a-b),len(b-a)); return min(1,2*sum(comb(n,i) for i in range(k+1))/2**n)
R=sorted(M,key=lambda m:-len(M[m])); T=R[:40]
print('adjacent separated p<.05:',sum(p(M[T[i]],M[T[i+1]])<.05 for i in range(39)),'of 39')
print('first rank significantly below rank 1:',next(j+1 for j in range(1,len(R)) if p(M[R[0]],M[R[j]])<.05))
