"""Number of roots orthogonal to a pair of perpendicular roots in E6--8."""
from pair_enum import roots, cartan, dot
for typ,expected in (('E6',12),('E7',26),('E8',60)):
    C=cartan(typ); R=roots(C)
    perp={a:{b for b in R if dot(b,tuple(dot(a,v) for v in C))==0} for a in R}
    n={len(perp[a]&perp[b]) for a in R for b in perp[a]}
    print(typ, n)
    assert n == {expected}
