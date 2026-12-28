"""Independent verification of exceptional cyclic classes used by R322.
Both generator images are retained throughout. Compatible with SymPy >=1.12.
"""
from collections import Counter
from functools import lru_cache
from itertools import product
from math import lcm,prod
from pathlib import Path
import json
from sympy import Matrix, eye, zeros, ZZ, factorint
from sympy.matrices.normalforms import smith_normal_form
import numpy as np

def matrix_key(m):
    return tuple(map(int,m.flat))

def integer_kernel(A):
    key=(A.rows,A.cols,tuple(map(int,A)))
    return integer_kernel_internal(key)

@lru_cache(maxsize=None)
def integer_kernel_internal(key):
    r,n,seq=key
    M=Matrix(r,n,seq)
    L=zeros(n,0)
    for v in M.nullspace():
        L=L.row_join(v*lcm(*[int(x.q) for x in v]))
    if not L.cols:
        return L
    J=list(L.T.rref()[1])
    index=int(abs(L[J,:].det()))
    assert index
    # A prime dividing the index of the column span in its primitive closure
    # divides every full-size minor, in particular the chosen one.
    for p in factorint(index):
        while True:
            F=[[int(x)%p for x in row] for row in L.tolist()]
            dep=None
            for j in range(L.cols):
                k=next((i for i in range(j,n) if F[i][j]),None)
                if k is None:
                    dep=j
                    break
                F[j],F[k]=F[k],F[j]
                t=pow(F[j][j],-1,p)
                F[j]=[(t*x)%p for x in F[j]]
                for i in range(n):
                    if i!=j and F[i][j]:
                        t=F[i][j]
                        F[i]=[(u-t*v)%p for u,v in zip(F[i],F[j])]
            if dep is None:
                break
            col=L[:,dep]-sum((F[i][dep]*L[:,i] for i in range(dep)),zeros(n,1))
            assert all(int(x)%p==0 for x in col)
            L[:,dep]=col/p
    assert M*L==zeros(r,L.cols)
    return L

def roots(n):
    C=2*eye(n)
    for i,j in [(1,3),(2,4),(3,4),(4,5),(5,6)]+([(6,7)] if n==7 else []):
        C[i-1,j-1]=C[j-1,i-1]=-1
    # use the character and not cocharacter representation
    R=[eye(n)-C[:,j]*eye(n)[j,:] for j in range(n)]
    I={6:(1,3,5,6),7:(2,5,7)}[n]
    c=eye(n)
    for i in I:
        c=R[i-1]*c
    z=Matrix(([1,0,-1,0,1,-1] if n==6 else [0,1,0,0,1,0,1]))
    p=9-n
    assert all(int(x)%p==0 for x in C*z)
    assert c**p==eye(n) and c!=eye(n)
    return [np.asarray(r,dtype=np.int64) for r in R[::-1]],np.asarray(c,dtype=np.int64),p,z

def powers(x):
    h=[np.eye(len(x),dtype=np.int64)]
    while True:
        t=h[-1]@x
        if np.array_equal(t,h[0]):
            return h
        assert len(h)<50
        h.append(t)

def representatives(n,c,gens):
    # conjugacy orbit followed by a Schreier tree
    one=np.eye(n,dtype=np.int64)
    walk=[c]
    conjugators={matrix_key(c):(one,one)}
    C={matrix_key(one):one}
    loops=[]
    for x in walk:
        f,fi=conjugators[matrix_key(x)]
        for g in gens:
            y=g@x@g
            key=matrix_key(y)
            if key not in conjugators:
                conjugators[key]=(g@f,fi@g)
                walk.append(y)
            u=conjugators[key][1]@g@f
            if matrix_key(u) in C:
                continue
            loops.append(u)
            graph=list(C.values())
            for r in graph:
                for t in loops:
                    a=t@r
                    k=matrix_key(a)
                    if k not in C:
                        C[k]=a
                        graph.append(a)
    assert len(walk)*len(C)=={6:51840,7:2903040}[n]
    print(n,len(walk),len(C),flush=True)
    assert all(np.array_equal(y@c,c@y) for y in C.values())
    while C:
        _,w=C.popitem()
        cl=[w]
        for r in cl:
            for t in loops:
                k=matrix_key(t@r@powers(t)[-1])
                if k in C:
                    cl.append(C.pop(k))
        yield min(cl,key=matrix_key),len(cl)

def compare(n,c,w,p,z):
    cp=list(map(Matrix,powers(c)))
    wp=list(map(Matrix,powers(w)))
    m=len(wp)
    assert len(cp)==p
    X,Y=cp[1],Matrix(w)
    # Commutator subgroup and cyclic tests as relations on both dual columns
    rel=(eye(n)-Y).col_join(X-eye(n))
    rel=rel.row_join(sum(cp,zeros(n,n)).col_join(zeros(n,n)))
    rel=rel.row_join(zeros(n,n).col_join(sum(wp,zeros(n,n))))
    for a,b in product(range(p),range(m)):
        if a+b==0:
            continue
        Xg=cp[a]*wp[b]
        N=integer_kernel(eye(n)-Xg)
        M=sum(cp[:a],zeros(n,n)).col_join(cp[a]*sum(wp[:b],zeros(n,n)))
        rel=rel.row_join(M*N)
    d=(eye(n)-X).row_join(eye(n)-Y)
    assert (d*rel).is_zero_matrix
    cyc=integer_kernel(d)
    is_allowed=all(int(x)%p==0 for x in z.T*cyc[:n,:])
    diag=smith_normal_form(rel,domain=ZZ)
    nonzero=[abs(int(diag[j,j])) for j in range(min(diag.shape)) if diag[j,j]]
    assert len(nonzero)==cyc.cols
    ind=prod(nonzero)
    is_independent=not any(np.array_equal(c,j) for j in powers(w))
    if ind>1 and is_allowed:
        assert is_independent and ind==p
        assert m%p==0
        assert all(int(x)%p==0 for x in z.T*rel[n:,:])
        assert any(int(x)%p for x in z.T*cyc[n:,:])
    witnesses=[list(map(int,cyc[:,i])) for i in range(cyc.cols) if int((z.T*cyc[n:,i])[0])%p]
    return dict(
        w_pullback=w.tolist(),order=m,fixed_rank=int(n-d.rank()),smith=nonzero,
        index=ind,admissible=is_allowed,independent=is_independent,
        lambda_witness=witnesses[0] if witnesses else [],
        cycle_basis=[list(map(int,row)) for row in cyc.tolist()])

def run(n):
    R,c,p,z=roots(n)
    tally=Counter(); interesting=[]; cert=[]
    for w,size in representatives(n,c,R):
        rec=compare(n,c,w,p,z)
        rec["size"]=size
        cert.append(rec)
        m,r,ind,allow,indep=(rec[k] for k in ("order","fixed_rank","index","admissible","independent"))
        assert not allow or indep
        tally[(allow,ind,indep)]+=1
        if allow and ind>1:
            interesting.append((m,r,size))
    print('classes',sum(tally.values()),'allowed',sum(k for (a,_,_),k in tally.items() if a))
    print(tally)
    print('survivors',sorted(interesting),flush=True)
    assert sorted(interesting)=={6:[(3,0,4)],7:[(2,0,3),(2,1,36),(4,0,36),(4,0,72),(4,1,144),(6,0,96),(8,0,288)]}[n]
    return dict(c_pullback=c.tolist(),z_num=list(map(int,z)),denominator=p,
                classes=sorted(cert,key=lambda row:row['w_pullback']))

if __name__=='__main__':
    certificate={str(n):run(n) for n in (6,7)}
    filename=Path(__file__).resolve().parent/"R322-certificate.json"
    data=json.dumps(certificate,separators=(",",":"),sort_keys=True).encode("ascii")+b"\n"
    if filename.exists():
        assert filename.read_bytes()==data
        print("certificate verified")
    else:
        filename.write_bytes(data)
        print("certificate generated")
