"""Sampler for the all-size argument. Leaf i on one side matches i on the other.
The sampler illustrates the probability space. It need not find a best layout.
"""
from random import Random
from run import matching


def bits(x,n):
    return tuple((x>>i)&1 for i in reversed(range(n)))


def sample(n,seed=0):
    assert n>=1
    rng=Random(seed)
    points=[]
    for j in range(n.bit_length()):
        if not (n>>j)&1:
            continue
        q=2*j//5
        t=j-2*q
        perm=matching(q)
        for u in range(1<<q):
            for v in range(1<<q):
                X,Y=rng.randrange(1<<t),rng.randrange(1<<t)
                for i in range(1<<t):
                    a=bits(u,q)+bits(i^X,t)
                    b=bits(v,q)+tuple(s^w for s,w in zip(reversed(bits(i,t)),bits(Y,t)))
                    points.append((j,a,b,bits(perm[v],q),bits(perm[u],q)))
    return points


def paths(points,side):
    # At each prefix, any terminating groups exit in increasing j before
    # the other groups branch on their next bit. Unary vertices are suppressed.
    ends={}
    for pt in points:
        ends.setdefault(pt[side],set()).add(pt[0])
    result=[]
    for pt in points:
        j,word=pt[0],pt[side]
        steps=[]
        for a in range(len(word)+1):
            prefix=word[:a]
            for i in sorted(ends.get(prefix,())):
                steps.append((('exit',i,prefix),int(i!=j)))
                if i==j:
                    break
            if a<len(word):
                steps.append((('bit',a,prefix),word[a]))
        tail=pt[side+2]
        for a,s in enumerate(tail):
            steps.append((('private',j,word,tail[:a]),s))
        result.append(steps)
    return result


def tree(data,ids):
    if len(ids)==1:
        return str(ids[0])
    zero=[i for i in ids if data[i][0][1]==0]
    one=[i for i in ids if data[i][0][1]==1]
    for i in ids:
        data[i]=data[i][1:]
    if not zero or not one:
        return tree(data,ids)
    return '('+tree(data,zero)+','+tree(data,one)+')'


if __name__=='__main__':
    import sys
    n=int(sys.argv[1]) if len(sys.argv)>1 else 23
    s=int(sys.argv[2]) if len(sys.argv)>2 else 0
    pts=sample(n,s)
    for side in (1,2):
        print(tree(paths(pts,side),list(range(n)))+';')
