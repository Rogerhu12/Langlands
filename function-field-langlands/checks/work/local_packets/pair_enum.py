"""Enumerate distinguished commuting sl2 pairs by Levi subsets and weight counts.
Only exact integer and rational arithmetic. No class tables required.
"""
import itertools
from collections import Counter, defaultdict
from functools import lru_cache
from fractions import Fraction as Q
from math import prod
import sys

def cartan(typ):
    t, n = typ[0], int(typ[1:])
    C = [[2 if i == j else 0 for j in range(n)] for i in range(n)]
    def join(i, j, a=1, b=1):
        C[i][j] = -a
        C[j][i] = -b
    # C[i][j] = alpha_i(h_j)
    if t == 'E':
        join(0, 2)
        join(1, 3)
        for i in range(2, n-1):
            join(i, i+1)
    elif t == 'F':
        join(0, 1)
        join(1, 2, 2)
        join(2, 3)
    elif t == 'G':
        join(0, 1, 1, 3)
    elif t == 'D':
        for i in range(n-2):
            join(i, i+1)
        join(n-3, n-1)
    elif t in 'ABC':
        for i in range(n-1):
            join(i, i+1)
        if t == 'B':
            join(n-2, n-1, 2)
        if t == 'C':
            join(n-2, n-1, 1, 2)
    else:
        raise ValueError(typ)
    return tuple(map(tuple, C))

def dot(x,y):
    return sum(a*b for a,b in zip(x,y))

@lru_cache(None)
def roots(C):
    n = len(C)
    cols = list(zip(*C))
    R = set()
    delta = [tuple(int(i==j) for j in range(n)) for i in range(n)]
    todo = list(delta)
    while todo:
        a = todo.pop()
        if a in R:
            continue
        R.add(a)
        for j in range(n):
            b = list(a)
            b[j] -= dot(a,cols[j])
            if tuple(b) not in R:
                todo.append(tuple(b))
    return tuple(sorted(R))

def solve(C,y):
    n = len(y)
    A = [list(map(Q,row))+[Q(v)] for row,v in zip(C,y)]
    for i in range(n):
        s = next(j for j in range(i,n) if A[j][i])
        A[i], A[s] = A[s], A[i]
        A[i] = [x/A[i][i] for x in A[i]]
        for j in range(n):
            if j==i or not A[j][i]:
                continue
            A[j] = [x-A[j][i]*y for x,y in zip(A[j],A[i])]
    return [row[-1] for row in A]

def integer(x):
    assert x.denominator==1, x
    return int(x)

@lru_cache(None)
def distinguished(pos_roots,n):
    # For a nonnegative weighted diagram count m_0 and m_2.
    # Since m_0 = n+2r_0, a solution is distinguished.
    # All 0/1/2 diagrams are tried.
    for_zero = [tuple((j,a) for j,a in enumerate(alpha) if a) for alpha in pos_roots]
    answer = []
    for h in itertools.product((0,1,2),repeat=n):
        d = n
        for alpha in for_zero:
            w = 0
            for j,a in alpha:
                w += a*h[j]
                if w>2:
                    break
            d += 2 if w==0 else (-1 if w==2 else 0)
        if d==0:
            answer.append(h)
    return tuple(answer)

def sub(a,I):
    return tuple(a[i] for i in I)

def canonical(C,d,e):
    # Simultaneously Weyl-conjugate d to dominant, then e to
    # dominant in its stabilizer.
    d, e = list(d), list(e)
    for k in range(1000):
        j=next((i for i,(u,v) in enumerate(zip(d,e)) if u<0 or (u==0 and v<0)),None)
        if j is None:
            return tuple(d),tuple(e)
        d=[x-C[i][j]*d[j] for i,x in enumerate(d)]
        e=[x-C[i][j]*e[j] for i,x in enumerate(e)]
    raise RuntimeError('dominance')

def pairs(typ):
    C=cartan(typ)
    r=len(C)
    R=roots(C)
    assert len(R)=={'G2':12,'F4':48,'E6':72,'E7':126,'E8':240}.get(typ,len(R))
    for mask in range(1,2**r-1):
        I=tuple(i for i in range(r) if (mask>>i)&1)
        J=tuple(i for i in range(r) if not (mask>>i)&1)
        m,n=len(I),len(J)
        CI=tuple(sub(C[i],I) for i in I)
        PI=tuple(a for a in roots(CI) if sum(a)>0)
        for dI in distinguished(PI,m):
            coeff=solve(CI,dI)
            d=tuple(integer(dot(sub(row,I),coeff)) for row in C)
            f=Counter()
            for a in R:
                z=dot(a,d)
                if z in (0,2):
                    f[sub(a,J)]+=1 if z==0 else -1
            zero=(0,)*n
            assert f.pop(zero,0)+r==n
            assert all(u in (0,1) for u in f.values()),(typ,d,I,f)
            pos={a for a,k in f.items() if k and sum(a)>0}
            base=tuple(sorted(alpha for alpha in pos if not any(
                tuple(x-y for x,y in zip(alpha,beta)) in pos for beta in pos)))
            if len(base)!=n:
                continue
            P=tuple(sorted(tuple(map(integer,solve(tuple(zip(*base)),a))) for a in pos))
            for hA in distinguished(P,n):
                ht=tuple(map(integer,solve(base,hA)))
                e=tuple(0 if i in I else ht[J.index(i)] for i in range(r))
                d0,e0=canonical(C,d,e)
                if (d0,e0)>canonical(C,e,d):
                    d0,e0=canonical(C,e,d)
                yield d0,e0

def decomp(typ,d,e):
    C=cartan(typ)
    ct=Counter((dot(a,d),dot(a,e)) for a in roots(C))
    ct[0,0]+=len(C)
    b={}
    for m,n in sorted(ct):
        if m<0 or n<0:
            continue
        k=ct[m,n]-ct[m+2,n]-ct[m,n+2]+ct[m+2,n+2]
        assert k>=0
        if k:
            b[m,n]=k
    assert not b.get((0,0))
    assert sum((m+1)*(n+1)*k for (m,n),k in b.items())==sum(ct.values())
    return b

def poschar(d):
    return ''.join(str(x) if x>=0 else '('+str(x)+')' for x in d)

def summary(typ):
    C=cartan(typ)
    U=sorted(set(pairs(typ)))
    both=0
    E=0
    counts=Counter()
    for d,e in U:
        b=decomp(typ,d,e)
        if any((x+y)%2 for x,y in zip(d,e)):
            continue
        E+=1
        hiD=sum(k for (m,n),k in b.items() if 0<n<m)
        hiA=sum(k for (m,n),k in b.items() if 0<m<n)
        kD=sum(k for (m,n),k in b.items() if n==0 and m>=2)
        kA=sum(k for (m,n),k in b.items() if m==0 and n>=2)
        if not hiA*hiD:
            continue
        both+=1
        H=canonical(C,tuple(x+y for x,y in zip(d,e)),(0,)*len(C))[0]
        D=canonical(C,d,e)[0]
        A=canonical(C,e,d)[0]
        print(typ,poschar(D),poschar(A),poschar(H),'nontor' if any(x%2 for x in d) else 'central',
              'high',hiD,hiA,'low',kD,kA, 'dimV',sum(dot(r,H)==2 for r in roots(C)))
        counts[H]+=1
    print(typ,'pairs',len(U),'even',E,'two-high',both,'distinct-H',len(counts))

if __name__=='__main__':
    for typ in sys.argv[1:] or ['G2','F4','E6','E7','E8']:
        summary(typ)
