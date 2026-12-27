"""Exact lower bounds for a distinguished neutral element, maximal root length squared 2."""
from pair_enum import cartan, roots, distinguished, solve, Q
def lower(typ):
    C=cartan(typ); n=len(C)
    scale={0:Q(1)}
    for j in range(n):
        for i in list(scale):
            for k in range(n):
                if C[i][k]:scale[k]=scale[i]*Q(C[i][k],C[k][i])
    m=min(scale.values()); lengths=[scale[j]/m for j in range(n)]
    hs=distinguished(tuple(a for a in roots(C) if sum(a)>0),n)
    def sq(h):
        v=solve(C,h)
        return sum(c*a*b for c,a,b in zip(lengths,h,v))
    return min(sq(h) for h in hs), sorted((sq(h),''.join(map(str,h))) for h in hs if sq(h)<=14)
if __name__ == '__main__':
    for t,n0,n1 in [('A',1,8),('B',2,8),('C',2,8),('D',4,8),('E',6,8),('F',4,4),('G',2,2)]:
        for n in range(n0,n1+1):
            typ=t+str(n); u,h=lower(typ)
            assert u >= 2*n
            print(typ,u,h)
