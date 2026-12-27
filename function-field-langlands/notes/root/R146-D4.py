"""E8, a D4 plus a subset I of its orthogonal D4.
Matrices in Cartesian coordinates act on columns and are stored doubled.
All characters of the abelianization are integral in bases 'rows'."""
import numpy as np
from collections import Counter
from itertools import permutations, product, combinations
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form
E=np.eye(4,dtype=int); a,b,c,d=E
roots=[s*E[i]+t*E[j] for i,j in combinations(range(4),2)
              for s,t in product([1,-1],repeat=2)]
def reflect(v):
    return 2*E-4*np.outer(v,v)//(v@v)
gens=[reflect(x) for x in (b-c,c-d,d,a-b-c-d)]
def key(m):return tuple(map(int,m.flat))
def mul(x,y):return x@y//2
def group():
    seen={key(2*E):2*E}
    todo=[2*E]
    while todo:
        g=todo.pop()
        for x in gens:
            y=mul(x,g)
            if key(y) not in seen:seen[key(y)]=y;todo.append(y)
    assert len(seen)==1152
    return seen
def order(g):
    h=g
    for i in range(1,25):
        if np.array_equal(h,2*E):return i
        h=mul(g,h)
def graph(g):
    # classes of short weights modulo D4
    vals=[2*a,a+b+c+d,a+b+c-d]
    def cls(x):
        if not any(x%2):return 0
        return 1+(sum(x)%4!=0)
    return ''.join(str(int(cls(mul(g,z)))) for z in vals)
def getmat(g,rows):
    f=Matrix(rows); z=Matrix(g)*f.T/2
    u=(f*f.T).inv()*f*z
    assert f.T*u==z and all(t.is_integer for t in u)
    return u
G=group()
def classify(I,rows,pointwise=True):
    H={k:g for k,g in G.items() if (all(np.array_equal(mul(g,r),r) for r in I) if pointwise else {tuple(mul(g,r)) for r in I}=={tuple(r) for r in I})}
    print('I=',len(I),'|W|=',len(H))
    B=Matrix(rows)
    long=[v for v in roots if all(v@alpha==0 for alpha in I)]
    coords=[(B*B.T).inv()*B*Matrix(v) for v in long]
    remaining=set(H)
    while remaining:
        g=H[min(remaining)]
        conj={key(mul(mul(h,g),h.T)) for h in H.values()}
        remaining-=conj
        w=getmat(g,rows)
        m=Matrix.eye(w.rows)-w
        if m.det()==0:continue
        sm=smith_normal_form(m,domain=ZZ)
        killed=[i for i,v in enumerate(coords) if all(t.is_integer for t in m.inv()*v)]
        if not killed:
            print('  I action', 'fixed' if all(np.array_equal(mul(g,r),r) for r in I) else 'swap', 'size',len(conj),'ord',order(g),'graph',graph(g),'K',tuple(map(abs,sm.diagonal())),'w',list(map(list,w.tolist())))
        else:
            print(' x size',len(conj),'ord',order(g),'graph',graph(g),'K',tuple(map(abs,sm.diagonal())),'killed',len(killed))
if __name__=='__main__':
    classify([], [a-b,b-c,c-d,c+d])
    classify([a-b],[a+b,c-d,c+d])
    classify([a-b,b-c],[a+b+c-d,2*d],False)
