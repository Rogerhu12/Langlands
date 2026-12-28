"""Compute alcove vertices and orders for simply connected simple groups."""
from fractions import Fraction
from math import lcm
from collections import deque

def cartan(tag,n):
    # a_ij = <alpha_i,alpha_j^vee>
    a=[[2*int(i==j) for j in range(n)] for i in range(n)]
    edges=[(i,i+1) for i in range(1,n)]
    if tag=='D':
        edges[-1]=(n-2,n)
    if tag=='E':
        edges=[(1,3),(2,4)]+[(i,i+1) for i in range(3,n)]
    for i,j in edges:
        a[i-1][j-1]=a[j-1][i-1]=-1
    if tag=='B':
        a[-2][-1]=-2
    if tag=='C':
        a[-1][-2]=-2
    if tag=='F':
        a[1][2]=-2
    if tag=='G':
        a[1][0]=-3
    return a

def inverse(a):
    n=len(a)
    b=[[Fraction(x) for x in a[i]]+[Fraction(i==j) for j in range(n)] for i in range(n)]
    for i in range(n):
        v=b[i][i]
        assert v>0
        b[i]=[x/v for x in b[i]]
        for j in range(n):
            if i!=j:
                v=b[j][i]
                b[j]=[x-v*y for x,y in zip(b[j],b[i])]
    return [row[n:] for row in b]

def roots(a):
    n=len(a)
    q=deque(tuple(int(i==j) for j in range(n)) for i in range(n))
    seen=set(q)
    while q:
        v=q.popleft()
        for i in range(n):
            w=list(v)
            w[i]-=sum(v[k]*a[k][i] for k in range(n))
            w=tuple(w)
            if w not in seen:
                seen.add(w)
                q.append(w)
    return seen

def get(tag,n):
    a=cartan(tag,n)
    ainv=inverse(a)
    rs=roots(a)
    highest=max(rs,key=sum)
    assert all(all(x<=y for x,y in zip(root,highest)) for root in rs)
    orders=[lcm(*(ainv[j][i].denominator for j in range(n))) for i in range(n)]
    vert=[x*y for x,y in zip(highest,orders)]
    exp=lcm(*vert)
    return len(rs),highest,orders,vert,exp

for t,start,stop,expfn in [('A',1,12,lambda n:n+1),('B',2,12,lambda n:2 if n==2 else 4),
                           ('C',2,12,lambda n:2),('D',4,12,lambda n:2 if n==4 else 4)]:
    for n in range(start,stop+1):
        res=get(t,n)
        assert res[-1]==expfn(n)
        if n in {start,stop}:print(f'{t}{n}',*res)
for t,n,N in [('E',6,72),('E',7,126),('E',8,240),('F',4,48),('G',2,12)]:
    res=get(t,n)
    assert res[0]==N
    print(f'{t}{n}',*res)
