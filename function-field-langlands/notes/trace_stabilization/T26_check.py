"""Exact checks for T26 using T22_check.py. Python standard library only."""
from T22_check import root_data, dot
from itertools import product
from collections import Counter
from math import prod

cases=[
(4,2,(0,0,0,1), [(2990,-2890,2790,1564),(5972,-1203,2406,-2846)],2),
(4,2,(1,0,0,1), [(-2990,-682,2790,1564)],2),
(8,2,(0,0,0,1,0,0,1,0),[(1746,5496,2784,-9252,7677,2436,-3130,1754),(4238,2338,3298,-3934,-1353,4526,-4130,3864)],2),
(8,2,(0,0,0,1,0,1,0,0),[(2054,3788,2100,272,318,-6386,3604,4356)],6),
(8,3,(1,2,2,0,0,0,1,1),[(-1376,3416,5196,634,-2527,2210,-1614,5118)],2),
]
def simple(rs):
    add={tuple(x+y for x,y in zip(a,b)) for a in rs for b in rs}
    return sorted(set(rs)-add)

def refl(g,r):
    gr=tuple(dot(row,r) for row in g)
    d=dot(gr,r)
    assert all(2*x%d==0 for x in gr)
    u=tuple(2*x//d for x in gr)
    def action(a):
        k=dot(u,a)
        return tuple(x-k*y for x,y in zip(a,r))
    return action

def group(g,C,V):
    basis=C+V
    idx={r:i for i,r in enumerate(basis)}
    for j,r in enumerate(basis):
        if j<len(C):idx[tuple(-x for x in r)]=-j-1
    shifts=[]
    n=len(basis)
    for r in simple(C):
        op=refl(g,r)
        v=[idx[op(a)] for a in basis]
        sign=lambda k:-k-1
        shifts.append(v+[sign(v[j]) for j in reversed(range(len(C)))])
    q=[tuple(range(n))]
    seen=set(q)
    for w in q:
        for s in shifts:
            u=tuple(s[i] for i in w)
            if u not in seen:
                q.append(u)
                seen.add(u)
    return q

def det(A):
    if not A:return 1
    return sum((-1)**j*c*det([v[:j]+v[j+1:] for v in A[1:]]) for j,c in enumerate(A[0]) if c)

def check(n,m,t,us,degree):
    A,rs=root_data(n)
    x=1 if n==4 else 4
    G=[[a*(2 if n==4 and i<2 else 1) for a in row] for i,row in enumerate(A)]
    R=[r for r in rs if dot(t,r)%m==0]
    assert len(simple(R))==n and abs(det(simple(R)))==m
    C=[r for r in R if r[x]==0]
    V=[r for r in R if r[x]==1]
    assert n+2*len(C)==len(V)
    # For the two order-two orbits use T22. For order three all eligible
    # full-rank centralizers must be in the chosen W_x orbit.
    if m==3:
        q=[t];seen={t}
        for h in q:
            for i,row in enumerate(A):
                if i==x:continue
                b=tuple((a-h[i]*d)%m for a,d in zip(h,row))
                if b not in seen:
                    seen.add(b);q.append(b)
        for j in product(range(m),repeat=n):
            if not any(j) or j in seen:continue
            Rj=[r for r in rs if dot(j,r)%m==0]
            if n+2*sum(r[x]==0 for r in Rj)!=sum(r[x]==1 for r in Rj):
                continue
            assert len(simple(Rj))<n
    W=group(G,C,V)
    basis=C+V
    d=len(C)
    omitted=[]
    for u in us:
        assert all(dot(r,u)!=0 for r in R)
        assert all(dot(r,u)>0 for r in C)
        J=[i+d for i,r in enumerate(V) if dot(r,u)<0]
        assert len(J)==d
        omitted.append(J)
    def counts(test):
        c0=[i for i in range(d) if test(basis[i])]
        v0=[i for i in range(d,len(basis)) if test(basis[i])]
        if n+2*len(c0)!=len(v0):return None
        den=prod(sum(C[i]) for i in c0)
        ans=[]
        for J in omitted:
            top=0
            for w in W:
                cut=[w[i] for i in J if w[i] in v0]
                if len(cut)!=len(c0):continue
                parity=sum(1 for j in w[:d] if j<0 and -j-1 in c0)
                top+=(-1)**parity*prod(-sum(basis[i]) for i in cut)
            assert top%den==0
            ans.append(top//den)
        return tuple(ans)
    assert counts(lambda r:True)==(degree,)*len(us)
    print(n,m,t,'#R+',len(R),'degree',degree)
    if len(us)==2:
        observed=set()
        for a in product(range(2),repeat=n):
            # order two, or order four with square equal to t
            for z in (tuple(2*b for b in a),tuple(2*b+c for b,c in zip(a,t))):
                test=lambda r: dot(z,r)%4==0
                if all(test(r) for r in R):continue
                row=counts(test)
                if row is None:continue
                observed.add(row)
                assert 0 in row
        print('    all candidate fixed count pairs',sorted(observed))

if __name__=='__main__':
    assert __debug__
    for row in cases:check(*row)


