"""Exact finite-root checks for the triality plane of E6.
Coordinates are simple root coefficients, lengths squared of roots are two.
"""
from collections import Counter
from itertools import combinations
from fractions import Fraction as F
from pair_enum import cartan,roots,solve,dot
C=cartan('E6')
R=roots(C)
def add(*u): return tuple(map(sum,zip(*u)))
def scale(c,u): return tuple(c*x for x in u)
def sub(u,v): return tuple(x-y for x,y in zip(u,v))
def pair(u,v): return dot(u,tuple(dot(a,v) for a in C))
def norm(u): return pair(u,u)
def reflect(u,d): return sub(u,scale(pair(u,d),d))
W=set()
todo=[tuple(solve(C,[1,0,0,0,0,0]))]
simples=[tuple(int(i==j) for j in range(6)) for i in range(6)]
while todo:
    u=todo.pop()
    if u in W: continue
    W.add(u)
    todo.extend(reflect(u,d) for d in simples)
assert len(W)==27 and {norm(u) for u in W}=={F(4,3)}
assert {pair(x,y) for x,y in combinations(W,2)}=={F(-2,3),F(1,3)}
A=[(x,y,z) for x,y,z in combinations(sorted(W),3) if not any(add(x,y,z))]
assert len(A)==45
print('weights, planes',len(W),len(A))
for I in A:
    assert sum(all(pair(u,a)==0 for u in I) for a in R)==24
    assert {pair(x,y) for x,y in combinations(I,2)}=={F(-2,3)}
    t=[tuple(sorted(pair(x,u) for u in I)) for x in R]
    assert Counter(t)=={(0,0,0):24,(-1,0,1):48}

count=0
for X,Y in combinations(A,2):
    if not set(X).isdisjoint(Y): continue
    # Choose the simultaneous numbering with (u_i,v_{i+1})=-2/3.
    neg=[next(v for v in Y if pair(u,v)<0) for u in X]
    V=neg[-1:]+neg[:-1]
    d=[sub(u,v) for u,v in zip(X,V)]
    assert len(set(V))==3 and all(a in R for a in d)
    assert all(pair(a,b)==-1 for a,b in combinations(d,2))
    assert [reflect(reflect(u,d[1]),d[0]) for u in X]==V
    count+=1
print('disjoint pairs with rotation',count)
affine=(-(1),-2,-2,-3,-2,-1)
assert affine in R
a=[affine]+simples
p=[1,6,3,5,4,2,0]
def rho(v):
    return add(*(scale(v[i-1],a[p[i]]) for i in range(1,7)))
assert all(rho(a[i])==a[p[i]] for i in range(7))
assert all(sub(rho(x),x) in R or all(t.denominator==1 for t in sub(rho(x),x)) for x in W)
assert set(map(rho,W))==W
assert set(map(rho,R))==set(R)
for k in [0,1]:
    L=[x for x in R if int(bool(x[0] or x[5]))==k]
    def proj(x): return (pair(x,a[4]),pair(x,add(a[2],a[3],a[5])))
    def projnorm(x): return norm(add(x,rho(x),rho(rho(x))))/F(9)
    print('off-levi' if k else 'levi',Counter(projnorm(x) for x in L))
    print('projections',Counter(proj(x) for x in L))
