"""Check the structural claims of the all-size proof on sampled trees."""
from arbitrary import sample,paths
from collections import Counter
from itertools import combinations


def split(A,B):
    for (node,x),(other,y) in zip(A,B):
        assert node==other
        if x!=y:
            return node,y-x
    raise AssertionError("duplicate leaf")


def audit(n,seed):
    P=sample(n,seed)
    X,Y=paths(P,1),paths(P,2)
    D=Counter()
    for i,l in combinations(range(n),2):
        j,k=P[i][0],P[l][0]
        a,s=split(X[i],X[l])
        b,r=split(Y[i],Y[l])
        D[j,k,a,b]+=s*r
    for (j,k,A,B),z in D.items():
        if not z:
            continue
        q=2*j//5
        h=j-q
        if 'private' in (A[0],B[0]):
            assert j==k
            U,V=(A,B) if A[0]=='private' else (B,A)
            assert V[0]=='bit' and V[1]<q
            continue
        a,b=len(A[-1]),len(B[-1])
        assert q<=a<=h and q<=b<=h
        if j==k:
            assert a+b==j-1 and abs(z)==1
        else:
            assert (A[0]=='exit')==(a==h)
            assert (B[0]=='exit')==(b==h)
    return len(D)


if __name__=='__main__':
    cases=[*range(1,66),95,127,159,255,383,511]
    for n in cases:
        for seed in range(3):
            audit(n,seed)
    print('Passed',3*len(cases),'sampled tree pairs.')
