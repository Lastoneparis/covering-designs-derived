import sys, numpy as np, itertools, re, os
from math import comb
def check(path):
    v,k,t,b = map(int, re.findall(r'(\d+),(\d+),(\d+)=(\d+)', os.path.basename(path))[0])
    B=[list(map(int,l.split())) for l in open(path) if l.strip()]
    assert len(B)==b, ('count',len(B),b)
    for x in B: assert len(x)==k and len(set(x))==k and min(x)>=1 and max(x)<=v, x
    assert len(set(tuple(sorted(x)) for x in B))==b, 'dup'
    A=np.sort(np.array(B,dtype=np.int64)-1,axis=1)
    pat=np.array(list(itertools.combinations(range(k),t)),dtype=np.int64)
    C=np.zeros((v+1,t+1),dtype=np.int64)
    for n in range(v+1):
        for r in range(t+1): C[n,r]=comb(n,r)
    seen=np.zeros(comb(v,t),dtype=bool)
    for i in range(0,b,64):
        S=A[i:i+64][:,pat]            # (m, C(k,t), t) sorted subsets
        rank=sum(C[S[...,j],j+1] for j in range(t))  # combinadic
        seen[rank.ravel()]=True
    unc=int((~seen).sum())
    print(f"C({v},{k},{t}) b={b} t-subsets={comb(v,t)} uncovered={unc} {'OK' if unc==0 else 'FAIL'}",flush=True)
for p in sys.argv[1:]: check(p)
