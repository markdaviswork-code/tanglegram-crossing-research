"""Exhaust the two-box mask choices contributing to one coarse box.
Other fine boxes can be summed separately by linearity of expectation.
Translation symmetry lets the common coarse prefix be all zeros.
"""
from collections import Counter
from itertools import product, combinations


def variants(j, side_u, side_v):
    q=2*j//5
    t=j-2*q
    for x,y in product(range(2**t), repeat=2):
        yield [((side_u<<t)+(w^x),
                (side_v<<t)+(int(format(w,'0%db'%t)[::-1],2)^y))
               for w in range(2**t)]


def compare(x,y,h,H):
    y >>= H-h
    depth=h-(x^y).bit_length()
    if depth==h:
        return (h,x),1
    return (depth,x>>(h-depth)),1 if x<y else -1


def test(j,k):
    q,Q=2*j//5,2*k//5
    h,H=j-q,k-Q
    count=0
    active=False
    for u,v in product(range(2**(Q-q)),repeat=2):
        totals=Counter()
        for A in variants(j,0,0):
            for B in ([A] if j==k else variants(k,u,v)):
                count+=1
                scores=Counter()
                for a,b in (combinations(A,2) if j==k else product(A,B)):
                    U,x=compare(a[0],b[0],h,H)
                    V,y=compare(a[1],b[1],h,H)
                    if U[0]==V[0]==h:
                        assert j<k
                        continue
                    scores[U,V]+=x*y
                active |= any(scores.values())
                totals.update(scores)
        if j==k or Q==q:
            assert not any(totals.values()), (j,k)
        yield totals,count,active


if __name__=='__main__':
    count=cases=nontrivial=0
    for k in range(1,10):
        for j in range(1,k+1):
            total=Counter()
            for scores,num,active in test(j,k):
                total.update(scores)
            assert not any(total.values()), (j,k)
            cases+=1
            count+=num
            nontrivial+=active
    print(cases,'group pairs,',count,'mask/box cases,',nontrivial,'with nonzero samples. All centered.')
