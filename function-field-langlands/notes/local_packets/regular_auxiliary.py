"""Record whether at least one axis of an elliptic pair is principal in its
Bala-Carter Levi. All orderings counted; no classification table used.
"""
from pair_enum import *
def axis_data(typ):
    C=cartan(typ)
    r=len(C)
    R=roots(C)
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
            assert all(u in (0,1) for u in f.values())
            pos={a for a,k in f.items() if k and sum(a)>0}
            base=tuple(sorted(alpha for alpha in pos if not any(
                tuple(x-y for x,y in zip(alpha,beta)) in pos for beta in pos)))
            if len(base)!=n:continue
            P=tuple(sorted(tuple(map(integer,solve(tuple(zip(*base)),a))) for a in pos))
            for hA in distinguished(P,n):
                ht=tuple(map(integer,solve(base,hA)))
                e=tuple(0 if i in I else ht[J.index(i)] for i in range(r))
                d0,e0=canonical(C,d,e)
                yield (d0,e0),len(tuple(a for a in PI if dot(a,dI)==0))

def test(typ):
    C=cartan(typ)
    data={}
    count=Counter()
    for (d,e),v in axis_data(typ):
        assert data.setdefault((d,e),v)==v
    for d,e in sorted(data):
        u,v=canonical(C,e,d)
        if (u,v)<(d,e):continue
        assert (u,v) in data
        dec=decomp(typ,d,e)
        high=any(0<x<y for x,y in dec) and any(0<y<x for x,y in dec)
        common=sum(dot(a,d)==dot(a,e)==0 for a in roots(C))//2
        l,r=data[d,e],data[u,v]
        print(typ,poschar(d),poschar(u),'zeros',l,r,'common',common,'high' if high else 'one')
        count[high, min(l,r)==0]+=1
    print(typ,'counts',dict(sorted(count.items())))
if __name__=='__main__':
    for typ in sys.argv[1:] or ['G2','F4','E6','E7','E8']:test(typ)
