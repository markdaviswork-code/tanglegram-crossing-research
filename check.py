"""Direct enumeration, using linear leaf orders and inversions only."""
from run import certificate
from itertools import product
from math import comb


def layouts(seq):
    if len(seq)==1:
        yield seq
        return
    m=len(seq)//2
    for a,b in product(layouts(seq[:m]),layouts(seq[m:])):
        yield a+b
        yield b+a


def best_right(seq):
    if len(seq)==1:
        return 0,seq
    m=len(seq)//2
    x,a=best_right(seq[:m])
    y,b=best_right(seq[m:])
    ab=sum(i>j for i in a for j in b)
    ba=m*m-ab
    return (x+y+ab,a+b) if ab<=ba else (x+y+ba,b+a)


def check(k):
    c=certificate(k)
    p=c['matching']
    n=1<<k
    best=comb(n,2)
    num=0
    for left in layouts(list(range(n))):
        num+=1
        ranks=[0]*n
        for i,x in enumerate(left):
            ranks[p[x]]=i
        score,order=best_right(ranks)
        if score<best:
            best=score
            assert sum(x>y for i,x in enumerate(order) for y in order[i+1:])==best
    assert num==2**(n-1) and best==c['crossings']
    print(n,num,best)


if __name__=='__main__':
    for k in range(1,5):
        check(k)
