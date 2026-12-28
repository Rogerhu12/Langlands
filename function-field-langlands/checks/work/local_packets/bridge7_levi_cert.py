"""Exact E7 certificates. Read-only imports and integer arithmetic.
Run in work/local_packets: python -B bridge7_levi_cert.py
"""
from pair_enum import cartan, roots, dot
from itertools import product
from fractions import Fraction as F
C = cartan("E7")
R = [r for r in roots(C) if sum(r)>0]
z = (0,2,0,0,2,0,2)
delta = tuple(sum(C[j][i] for j in [1,4,6])//2 for i in range(7))
def rank(A):
    A = [[F(x) for x in row] for row in A]
    k = 0
    for j in range(7):
        for i in range(k,len(A)):
            if A[i][j]:
                A[i],A[k] = A[k],A[i]
                for l in range(k+1,len(A)):
                    a = A[l][j]/A[k][j]
                    A[l] = [x-a*y for x,y in zip(A[l],A[k])]
                k += 1
                break
    return k
def dbl(x):
    return tuple(2*a%4 for a in x)
def van(x):
    t = [dot(r,x) for r in C]
    return [r for r in R if not dot(r,t)%4]
def test(levi,x,y,order):
    assert dbl(x)==(z if order==4 else (0,)*7)
    assert dbl(y) not in (z,(0,)*7)
    assert rank(van(x))==rank(van(y))==7
    assert dot(delta,z)%4==2
    E = [i+1 for i in range(7) if i+1 in levi]
    assert {2,5,7} <= set(E)
    diff = tuple(b-a for a,b in zip(x,y))
    assert all(dot(C[i-1],diff)%4==0 for i in E) and dot(delta,diff)%4==0
    B = [r for r in van(x) if all(i+1 in E or not r[i] for i in range(7))]
    assert rank(B)==len(E)
    print(E,"delta =",delta,"lift =",x,y,"roots =",len(van(x)),len(van(y)))
    print("common root basis rank",rank(B),"positive",len(B))
    t=[dot(c,diff) for c in C]
    print("difference root values",t,"delta =",dot(delta,diff))
test([2,5,7],(0,0,0,0,0,0,2),(0,0,0,0,1,2,3),2)
test([2,3,4,5,6,7],(2,1,0,0,1,0,1),(0,3,1,0,2,2,0),4)
