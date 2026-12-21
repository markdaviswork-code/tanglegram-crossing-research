"""Independent certificate check from Newick, inversions and finite differences.
No imports from the solver. Accepts one JSON witness on stdin (first line).
"""
import sys
import json
from ast import literal_eval
from itertools import product
from math import comb


def orders(tree):
    labels=[]
    def walk(node,flip=None):
        if type(node)==int:
            return [node]
        assert type(node)==tuple and len(node)==2
        a,b=node
        if flip is None:
            labels.append(node)
        if node is flip:
            a,b=b,a
        return walk(a,flip)+walk(b,flip)
    standard=walk(tree)
    assert sorted(standard)==list(range(len(standard)))
    return [standard]+[walk(tree,node) for node in labels]


def verify(c):
    n=c['n']
    p=c['matching']
    assert len(p)==n and sorted(p)==list(range(n))
    L,R=[orders(literal_eval(c[key].removesuffix(';'))) for key in ('left','right')]
    assert len(L)==len(R)==n
    def score(l,r):
        inds=[r.index(p[x]) for x in l]
        return comb(n,2)-2*sum(a>b for i,a in enumerate(inds) for b in inds[i+1:])
    S=[[score(l,r) for r in R] for l in L]
    # Each pair depends on one flip per tree. A double difference is four
    # times its signed coefficient if both flips hit, zero otherwise.
    M=[]
    for i in range(1,n):
        row=[S[i][j]-S[0][j]-S[i][0]+S[0][0] for j in range(1,n)]
        assert all(x%4==0 for x in row)
        M.append([x//4 for x in row])
    assert sum(map(sum,M))==S[0][0]
    remaining=set(range(n-1))
    scoremax=0
    while remaining:
        rows={min(remaining)}
        while True:
            cols={j for i in rows for j,x in enumerate(M[i]) if x}
            more={i for i in remaining if any(M[i][j] for j in cols)}
            if more<=rows:
                break
            rows.update(more)
        remaining-=rows
        A=[[M[i][j] for j in sorted(cols)] for i in sorted(rows)]
        if len(rows)>len(cols):
            A=list(zip(*A))
        if A:
            scoremax+=max(sum(abs(sum(s*x for s,x in zip(signs,row))) for row in zip(*A))
                          for signs in product((-1,1),repeat=len(A)))
    assert comb(n,2)-scoremax==2*c['crossings']
    print('Verified',n,'leaves and',c['crossings'],'crossings')


if __name__=='__main__':
    verify(json.loads(sys.stdin.readline()))
