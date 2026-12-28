"""Integral coadjoint principal Whittaker pairing. ADE signs via a bipartite
lattice cocycle. Fold only automorphisms with independent vertex orbits.
All folded absolute constants checked against the root-string rule.
"""
from itertools import product
from collections import deque,defaultdict
import sys
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form

def graph(name):
    t,r=name[0],int(name[1:])
    if t=="B": base,a=graph("D"+str(r+1)); a[-1],a[-2]=a[-2],a[-1]; return base,a
    if t=="C": base,a=graph("A"+str(2*r-1)); return base,a[::-1]
    if t=="G": base,a=graph("D4"); return base,[2,1,3,0]
    if t=="F": base,a=graph("E6"); return base,[4,3,2,1,0,5]
    if t=="A": base=[(j,j+1) for j in range(r-1)]
    if t in "DE": base=[(j,j+1) for j in range(r-2)]+[(r-3 if t=="D" else 2,r-1)]
    return base,list(range(r))

def plus(u,v,k=1): return tuple(x+k*y for x,y in zip(u,v))
def neg(v): return tuple(-x for x in v)
def orbits(perm):
    o=[]
    for i in range(len(perm)):
        if any(i in u for u in o): continue
        u=[i]; j=perm[i]
        while j!=i: u.append(j); j=perm[j]
        o.append(u)
    return o

def system(name):
    edges,perm=graph(name)
    n=len(perm)
    col={0:0}
    for i,j in edges: col[j]=1-col[i]
    assert all(col[perm[i]]==col[i] for i in range(n))
    arr=[(i,j) if col[i]==0 else (j,i) for i,j in edges]
    assert set(arr)=={(perm[i],perm[j]) for i,j in arr}
    basis=[tuple(int(i==j) for j in range(n)) for i in range(n)]
    adj=[[j for j in range(n) if (i,j) in edges or (j,i) in edges] for i in range(n)]
    pos=set(basis); todo=deque(pos)
    while todo:
        v=todo.popleft()
        for i in range(n):
            if 2*v[i]-sum(v[j] for j in adj[i])==-1:
                w=plus(v,basis[i])
                if w not in pos: pos.add(w); todo.append(w)
    def sign(u,v): return (-1)**((sum(x*y for x,y in zip(u,v))+sum(u[i]*v[j] for i,j in arr))%2)
    vert=orbits(perm)
    project=lambda v:tuple(sum(v[i] for i in z) for z in vert)
    fibre=defaultdict(list)
    for v in pos:
        fibre[project(v)].append(v); fibre[project(neg(v))].append(neg(v))
    def constant(u,v):
        w=plus(u,v)
        if w not in fibre: return 0
        c={z:0 for z in fibre[w]}
        for s,t in product(fibre[u],fibre[v]):
            z=plus(s,t)
            if z in c: c[z]+=sign(s,t)
        assert len(set(c.values()))==1
        value=next(iter(c.values()))
        j=0
        while plus(v,u,-j-1) in fibre: j+=1
        assert abs(value)==j+1,(name,u,v,c,j)
        return value
    heights=defaultdict(list)
    for v in sorted(fibre):
        if sum(v)>0: heights[sum(v)].append(v)
    assert len(heights[1])==int(name[1:])
    return heights,constant

def grades(name):
    heights,c=system(name)
    for h in range(2,1+max(heights)):
        a,b=heights[h],heights[h-1]
        m=Matrix([[c(x,neg(y)) for x in a] for y in b])
        diag=smith_normal_form(m,domain=ZZ).diagonal()
        assert len(diag)==len(a) and 0 not in diag
        defects=[int(abs(z)) for z in diag if abs(z)>1]
        if defects: yield h,len(a),len(b),defects

if __name__=="__main__":
    for name in sys.argv[1:] or ("A7 B2 B3 B4 B5 B6 B7 B8 C2 C3 C4 C5 C6 C7 C8 D4 D5 D6 D7 D8 D9 G2 F4 E6 E7 E8".split()):
        print(name, list(grades(name)))
