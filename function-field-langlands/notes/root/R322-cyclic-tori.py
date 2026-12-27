"""Exact integral lattices for the two exceptional cyclic centres.
Needs numpy and sympy. The Cartan matrices have Bourbaki numbering."""
import numpy as np
from collections import Counter
from sympy import Matrix
from sympy.matrices.normalforms import hermite_normal_form
from functools import lru_cache

def key(g):
    return tuple(int(x) for x in g.flatten())

def cartan(n):
    C=2*np.eye(n,dtype=np.int64)
    for i,j in [(1,3),(2,4)]+[(i,i+1) for i in range(3,n)]:
        C[i-1,j-1]=C[j-1,i-1]=-1
    return C

def roots(n):
    C=cartan(n)
    # action on coroot columns
    I=np.eye(n,dtype=np.int64)
    refl=[I-np.outer(I[:,i],C[i,:]) for i in range(n)]
    return C,refl

def centralizer(c,R):
    n=len(c)
    I=np.eye(n,dtype=np.int64)
    table={key(c):(I,I)}
    orbit=[c]
    gen={}
    for x in orbit:
        u,v=table[key(x)]
        for r in R:
            y=r@x@r
            k=key(y)
            if k not in table:
                orbit.append(y)
                table[k]=(r@u,v@r)
            else:
                g=table[k][1]@r@u
                if not np.array_equal(g,I):
                    gen[key(g)]=g
    S=[I]; D={key(I):I}; generators=[]
    for g in gen.values():
        if key(g) not in D:
            generators.append(g)
            for u in S:
                for h in generators:
                    v=u@h
                    k=key(v)
                    if k not in D:
                        S.append(v);D[k]=v
    assert len(orbit)*len(S)=={6:51840,7:2903040}[n]
    return S,generators

def powers(w):
    I=np.eye(len(w),dtype=np.int64)
    l=[I]
    v=w
    while not np.array_equal(v,I):
        l.append(v)
        assert len(l)<=64
        v=v@w
    return l

def classes(S,gen):
    todo=set(map(key,S))
    pairs=[(g,powers(g)[-1]) for g in gen]
    for w in S:
        if key(w) not in todo: continue
        todo.remove(key(w))
        cls=[w]
        for x in cls:
            for g,h in pairs:
                y=g@x@h
                k=key(y)
                if k in todo:
                    todo.remove(k)
                    cls.append(y)
        yield w,len(cls)
    assert not todo

def kernel(A):
    # right kernel over Z. Elementary unimodular row operations on [A^t | I].
    m,n=A.shape
    B=A.T.row_join(Matrix.eye(n)).tolist()
    k=0
    for j in range(m):
        for i in range(k,n):
            if B[i][j]!=0:
                B[k],B[i]=B[i],B[k]
                break
        else:
            continue
        for i in range(k+1,n):
            while B[i][j]:
                q=B[k][j]//B[i][j]
                B[k]=[a-q*b for a,b in zip(B[k],B[i])]
                B[k],B[i]=B[i],B[k]
        k+=1
    ans=Matrix(B[k:])[:,m:].T if k<n else Matrix.zeros(n,0)
    assert (A*ans).is_zero_matrix
    return ans

def cohom(c,w,z):
    n=len(c)
    I=Matrix.eye(n)
    F=I-Matrix(c.T)
    G=I-Matrix(w.T)
    D=hermite_normal_form(kernel(F.row_join(-G))[:n,:])
    admit=all(int(a)%len(powers(c))==0 for a in D.T*Matrix(z))

    X=G
    N=Matrix.zeros(n,n)
    for j,a in enumerate(powers(c)):
        if j>0:
            for b in powers(w):
                X=X.row_join(N*kernel(I-Matrix((a@b).T)))
        N+=Matrix(a.T)
    D0=hermite_normal_form(X)
    if D==D0: return 1,admit
    sol,par=D.gauss_jordan_solve(D0)
    assert sol.is_square and par.rows==0 and all(v.is_integer for v in sol)
    return abs(int(sol.det())),admit

def analyse(n,verbose=False):
    C,R=roots(n)
    I=np.eye(n,dtype=np.int64)
    c=I
    z={6:[1,0,-1,0,1,-1],7:[0,1,0,0,1,0,1]}[n]
    for i,a in enumerate(z):
        if a: c=c@R[i]
    p=len(powers(c))
    assert p=={6:3,7:2}[n] and not any((C@np.array(z))%p)
    S,gen=centralizer(c,R)
    print(n,'centralizer',len(S),flush=True)
    sizes=Counter();numbers=Counter(); exceptional=[]
    p=len(powers(c))
    for w,size in classes(S,gen):
        ind,admit=cohom(c,w,z)
        sizes[ind,admit]+=size
        numbers[ind,admit]+=1
        if ind!=1 and admit:
            assert ind==p
            # A separate central cocycle, trivial on c and z/p on w
            assert len(powers(w))%p==0
            assert not any(np.array_equal(x,c) for x in powers(w))
            rank=n-Matrix(np.vstack([I-c,I-w])).rank()
            D=hermite_normal_form(kernel(Matrix(I-w.T).row_join(Matrix(c.T-I)))[:n,:])
            assert any(int(a)%p for a in D.T*Matrix(z))
            for a in powers(c):
                for j,b in enumerate(powers(w)):
                    if j%p:
                        mat=kernel(Matrix(I-(b@a).T))
                        assert all(int(v)%p==0 for v in mat.T*Matrix(z))
            exceptional.append((len(powers(w)),rank,size))
            if verbose: print(n,len(powers(w)),ind,size,w.tolist())
    print("exceptional (order,dim fixed,size)",sorted(exceptional))
    assert len(exceptional)=={6:1,7:7}[n]
    print('classes',numbers,'elements',sizes,flush=True)
    return sizes,numbers

if __name__=='__main__':
    for n in (6,7): analyse(n,False)
