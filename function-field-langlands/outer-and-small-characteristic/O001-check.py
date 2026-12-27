"""E6/S3 checks for O001. Weights are multiplied by 3, roots unscaled."""
from itertools import combinations
from functools import lru_cache

edges = {(1,3),(3,4),(4,5),(5,6),(2,4)}
C = tuple(tuple(2 if i==j else -int((min(i,j),max(i,j)) in edges)
                 for j in range(1,7)) for i in range(1,7))
basis = tuple(tuple(int(i==j) for i in range(6)) for j in range(6))
def add(*vs): return tuple(map(sum,zip(*vs)))
def mul(a,v): return tuple(a*i for i in v)
def sub(v,w): return add(v,mul(-1,w))
@lru_cache(None)
def pair(v,w): return sum(v[i]*C[i][j]*w[j] for i in range(6) for j in range(6))
def ref(v,r): return sub(v,mul(pair(v,r),r))
def orbit(v):
    seen=set()
    todo=[v]
    while todo:
        x=todo.pop()
        if x in seen: continue
        seen.add(x)
        todo.extend(ref(x,r) for r in basis)
    return seen
R=orbit(basis[0])
omega=(4,3,5,6,4,2)
assert tuple(pair(omega,r) for r in basis)==(3,0,0,0,0,0)
W=orbit(omega)
assert len(R)==72 and len(W)==27
triples=[x for x in combinations(sorted(W),3) if not any(add(*x))]
assert len(triples)==45
def divided(v):
    assert all(t%3==0 for t in v)
    return tuple(t//3 for t in v)
for x in triples:
    assert all(pair(v,v)==12 for v in x)
    assert all(pair(u,v)==-6 for u,v in combinations(x,2))
    assert sum(all(pair(a,v)==0 for v in x) for a in R)==24
    assert set(tuple(sorted(pair(a,v) for v in x)) for a in R)=={(0,0,0),(-3,0,3)}
    for i in range(3):
        f=sub(x[(i+1)%3],x[(i-1)%3])
        assert sum(pair(a,f)==0 for a in R)==24
    assert all(a not in W for a in R)
print('root count, minuscule weights, D4 planes',len(R),len(W),len(triples))
cnt=0
for u,v0 in combinations(triples,2):
    if not set(u).isdisjoint(v0): continue
    v=tuple(next(b for b in v0 if pair(a,b)==-6) for a in u)
    assert len(set(v))==3
    d=tuple(divided(sub(u[i],v[(i+1)%3])) for i in range(3))
    e=tuple(divided(sub(u[i],v[(i-1)%3])) for i in range(3))
    assert all(a in R for a in d+e)
    assert all(pair(a,b)==0 for a in d for b in e)
    assert all(pair(a,b)==-1 for x in [d,e] for a,b in combinations(x,2))
    f=[a for a in R if all(pair(a,b)==0 for b in d+e)]
    assert len(f)==6
    assert any(pair(a,b)==-1 for a in f for b in f)
    w=tuple(mul(-1,add(u[i],v[i])) for i in range(3))
    assert all(x in W for x in w)
    def p(z): return ref(ref(z,d[2]),d[0])
    def q(z): return ref(ref(z,e[1]),e[0])
    def r(z): return p(p(q(q(z))))
    for i in range(3):
        assert p(d[i])==d[(i-1)%3] and q(e[i])==e[(i+1)%3]
        assert p(u[i])==v[(i+1)%3] and q(u[i])==v[(i-1)%3]
        assert r(u[i])==v[i]
        assert r(v[i])==mul(-1,add(u[i],v[i]))
    cnt+=1
assert cnt==720
print('ordered relabeling, two rotations and third A2 complement verified on',cnt,'pairs')
a=[(-1,-2,-2,-3,-2,-1)]+list(basis)
c=(1,6,3,5,4,2,0)
s=(0,6,2,5,4,3,1)
def act(g,v): return add(*(mul(v[i-1],a[g[i]]) for i in range(1,7)))
assert all(act(g,a[i])==a[g[i]] for g in (c,s) for i in range(7))
assert all(act(s,act(c,act(s,x)))==act(c,act(c,x)) for x in R)
assert {act(c,u) for u in W}==W and {act(s,u) for u in W}=={mul(-1,u) for u in W}
print('affine diagram and S3 sign action verified')
