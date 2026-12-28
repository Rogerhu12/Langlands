"""Independent finite root and weight checks for the outer E6/D5 comparison."""
from collections import Counter
from itertools import product, combinations

def add(x,y): return tuple(a+b for a,b in zip(x,y))
def mul(k,x): return tuple(k*a for a in x)
def neg(x): return mul(-1,x)
def unit(a): return tuple(int(a==i) for i in range(6))
def theta(x): return (x[0],x[1],x[3],x[2],x[5],x[4])

edges = [(0,1),(0,2),(0,3),(2,4),(3,5)]
c,m0,m1,m2,o1,o2 = list(map(unit,range(6)))
simple = [c,m0,m1,m2,o1,o2]

def ip(x,y):
    return (2*sum(a*b for a,b in zip(x,y))
            -sum(x[i]*y[j]+x[j]*y[i] for i,j in edges))

def refl(x,a):
    assert ip(a,a)==2
    return add(x,mul(-ip(x,a),a))

def closure(basis):
    roots = set(basis)
    prev = set(basis)
    while prev:
        extra = {refl(x,a) for x in prev for a in basis} - roots
        roots.update(extra)
        prev = extra
    return roots

b = (1,0,1,1,1,1)
t = (4,2,3,3,2,2)
d5 = [b,m0,c,m1,m2]
d4 = [m0,c,m1,m2]
d3 = [c,m1,m2]

R = closure(simple)
R5 = closure(d5)
R4 = closure(d4)
assert (len(R),len(R5),len(R4))==(72,40,24)
assert all(min(x)>=0 or max(x)<=0 for x in R)
assert all(theta(x) in R for x in R)
assert [ip(x,t) for x in simple]==[0,0,0,0,1,1]
assert R5 == {x for x in R if ip(x,t)%2==0}
assert R4 == {x for x in R if ip(x,t)==0}
assert Counter(ip(x,t) for x in R)==Counter({-2:8,-1:16,0:24,1:16,2:8})

def doubled(x):
    u,v = ip(x,m1),ip(x,m2)
    x3,x4 = u+v,v-u
    x2 = 2*ip(x,c)+x3
    x1 = 2*ip(x,m0)+x2
    x0 = 2*ip(x,b)+x1
    assert x0==ip(x,t)
    return (x0,x1,x2,x3,x4)

assert all(doubled(theta(x)) == doubled(x)[:4]+(-doubled(x)[4],) for x in R)
assert {doubled(x) for x in R5} == {
    tuple(a if k==i else (b_ if k==j else 0) for k in range(5))
    for i,j in combinations(range(5),2)
    for a,b_ in product((-2,2),repeat=2)
}
assert doubled(t)==(4,0,0,0,0)

dm = add(add(add(b,m0),c),m1)
dp = theta(dm)
assert dm in R5 and dp in R5 and ip(dm,dp)==0
def q(x): return refl(refl(x,dm),dp)
assert [q(x) for x in d4] == [m0,c,m2,m1]
assert add(dm,dp)==t
assert q(t)==neg(t)
for x in R:
    y = doubled(x)
    assert doubled(q(x))==(-y[0],y[1],y[2],y[3],-y[4])
    assert q(theta(x))==theta(q(x))
    assert sum((ip(x,a) for a in (dm,dp)))==ip(x,t)

D = {x for x in R if ip(x,t)==1}
assert {doubled(x)[1:] for x in D}==set(product((-1,1),repeat=4))
assert len({frozenset([x,theta(x)]) for x in D})==8
assert all(theta(x)!=x for x in D)
def parity(x):
    y = doubled(x)
    return y[1]*y[2]*y[3]*y[4]
assert all(parity(theta(x))==-parity(x) for x in D)
assert len({(x[4],x[5],parity(x)) for x in D})==2

def spin_block(s, e):
    return {x for x in D if doubled(x)[1]==s and parity(x)==e}
for s,e in product((-1,1), repeat=2):
    A = spin_block(s,e)
    assert len(A)==4
    assert all(refl(x,a) in A for x in A for a in d3)
    B = spin_block(-s,-e)
    pairs = [(x,y) for x in A for y in B if add(x,y) in R5]
    assert len(pairs)==12
    assert len({add(x,y) for x,y in pairs})==6
    assert all(doubled(add(x,y))[1]==0 for x,y in pairs)
    assert all(add(x,y) not in R5 for x in A for y in spin_block(-s,e))

def fixed_descend(x, basis):
    assert theta(x)==x
    while x not in basis:
        a = next(a for a in basis if ip(x,a)>0)
        y = refl(x,a)
        if theta(a)!=a:
            assert ip(a,theta(a))==0
            y = refl(y,theta(a))
        assert theta(y)==y and sum(y)<sum(x)
        assert min(y)>=0
        x=y
    return x
for basis,roots in ((simple,R),(d5,R5),(d4,R4),(d3,closure(d3))):
    for x in roots:
        if min(x)>=0 and theta(x)==x:
            assert theta(fixed_descend(x,basis))==fixed_descend(x,basis)

pairs = 0
for a in range(16):
    for z in range(16):
        if (a+1)*(z+1)>16: continue
        P = list(product(range(-a,a+1,2),range(-z,z+1,2)))
        m = sum(i+j==2 for i,j in P)
        u = sum(i+j==0 and i!=a for i,j in P)
        p = sum(i+j==-2 and i==a for i,j in P)
        assert m-u==p==int(a<z and a%2==z%2)
        pairs+=1

print("E6,D5,D4",len(R),len(R5),len(R4))
print("T weights",sorted(Counter(ip(x,t) for x in R).items()))
print("Spin octets",sorted(Counter((x[4],x[5],parity(x)) for x in D).items()))
print("A3 cross bracket pairs 12 each, distinct outputs 6")
print("Two-axis weight checks",pairs)
