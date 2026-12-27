"""Common centralizers of toral pairs, exact coroot coordinates."""
from itertools import product
from collections import Counter
from functools import lru_cache
import math
import sympy as sp

def cartan(name):
    kind,n=name[0], int(name[1:]); M=2*sp.eye(n)
    if kind=='E': edges=[(1,3),(2,4)]+[(i,i+1) for i in range(3,n)]
    else: edges=[(i,i+1) for i in range(1,n)]
    for i,j in edges:
        M[i-1,j-1]=M[j-1,i-1]=-1
    if kind=='G': M[1,0]=-3
    if kind=='F': M[1,2]=-2
    return sp.ImmutableMatrix(M)

def components(A):
    todo=set(range(A.rows)); comp=[]
    while todo:
        a={min(todo)}
        while True:
            b=a|{i for i in todo if any(A[i,j] for j in a)}
            if b==a: break
            a=b
        todo-=a; comp.append(tuple(sorted(a)))
    return tuple(comp)

def name(A):
    n=A.rows
    if not n: return '.'
    if len(components(A))!=1: return '+'.join(sorted(name(A.extract(c,c)) for c in components(A)))
    if n==1: return 'A1'
    det=A.det()
    if det==n+1: return 'A'+str(n)
    if det==4: return 'D'+str(n)
    if any(x==-3 for x in A): return 'G2'
    double=[(i,j) for i in range(n) for j in range(n) if A[i,j]==-2]
    if double:
        i,j=double[0]
        def end(k): return sum(bool(A[k,t]) for t in range(n))==2
        return ('B' if end(j) else 'C' if end(i) else 'F')+str(n)
    return 'E'+str(n)

def is_integral(v): return all(x.is_integer for x in v)

@lru_cache(None)
def affine(A):
    n=A.rows
    assert len(components(A))==1
    Z=sp.eye(n)
    i=next((h for h in range(n) if any(A[h,j]<-1 for j in range(n))),0)
    r=Z[:,i]; cr=Z[:,i]
    while min(A.T*r)<0:
        j=next(j for j,v in enumerate(A.T*r) if v<0)
        r=r-(A.T*r)[j]*Z[:,j]
        cr=cr-(A*cr)[j]*Z[:,j]
    assert is_integral(cr) and (r.T*A*cr)[0]==2
    assert all(k>=1 for k in r)
    roots=Z.row_join(-r)
    cors=Z.row_join(-cr)
    M=roots.T*A*cors
    vals=tuple(A.inv()[:,j]/r[j] for j in range(n))+(sp.zeros(n,1),)
    return sp.ImmutableMatrix(M),roots,cors,vals,r,cr

@lru_cache(None)
def longest(A,omit):
    n=A.rows
    w=sp.eye(n)
    while True:
        j=next((j for j in range(n) if j!=omit and min(w[:,j])>=0),None)
        if j is None: return w
        w=w-w[:,j]*A[j,:]

def perm(A,z):
    M,_,_,vertices,r,_=affine(A)
    n=A.rows
    j=next(i for i,v in enumerate(vertices) if is_integral(z-v))
    if j==n: return tuple(range(n+1))
    assert r[j]==1
    w=longest(A,j)*longest(A,-1)
    out=tuple(vertices.index(w*v+vertices[j]) for v in vertices)
    assert M.extract(out,out)==M
    return out

def orbits(p):
    todo=set(range(len(p)));ls=[]
    while todo:
        a=min(todo);o=[]
        while a in todo:
            o.append(a);todo.remove(a);a=p[a]
        ls.append(tuple(o))
    return ls

def outer(A,o,p):
    keep=tuple(i for i in range(len(p)) if i not in o)
    MM=affine(A)[0].extract(keep,keep)
    f={i:keep.index(p[k]) for i,k in enumerate(keep)}
    todo=set(components(MM)); ans=[]
    while todo:
        a=min(todo);b=a; n=0
        while tuple(sorted(b)) in todo:
            todo.remove(tuple(sorted(b)))
            b=tuple(f[r] for r in b);n+=1
        assert sorted(b)==list(a)
        pm=tuple(a.index(x) for x in b)
        d=math.lcm(*(len(r) for r in orbits(pm)))
        ans.append((str(n)+'x' if n!=1 else '')+('^'+str(d) if d!=1 else '')+name(MM.extract(a,a)))
    return ans

def enum(label):
    A=cartan(label); n=A.rows
    M,R,H,xs,r,h=affine(A)
    counts=Counter()
    for i in range(n):
        t=int(h[i])
        if t==1: continue
        k=tuple(j for j in range(n+1) if j!=i)
        L=M.extract(k,k)
        sub=H[:,k]
        assert abs(sub.det())==t
        z=sub.inv()[:,i]
        assert is_integral(L*z)
        assert math.lcm(*(int(v.q) for v in z))==t
        for d in range(2,t+1):
            if t%d: continue
            c=components(L)
            parts=[L.extract(j,j) for j in c]
            ps=[perm(b,(t//d)*z.extract(j,[0])) for j,b in zip(c,parts)]
            for os in product(*(orbits(p) for p in ps)):
                inner=[];dim=0
                for b,o,p in zip(parts,os,ps):
                    inner+=outer(b,o,p)
                    dim+=len(o)-1
                counts[name(L),d,dim,'+'.join(sorted(inner)) or '1']+=1
    print(label,sum(counts.values()))
    for k,n in sorted(counts.items()):
        print(' ',*k, n)

if __name__=='__main__':
    for label in ['G2','F4','E6','E7','E8']:
        enum(label)
