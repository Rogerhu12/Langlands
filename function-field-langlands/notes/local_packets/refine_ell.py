"""Coarse root obstruction for exceptional Levi components of corank >=4."""
from collections import deque, Counter
from itertools import combinations
from functools import lru_cache
import numpy as np
import sys

def det(A):
    # Bareiss. Python integers, divisions checked.
    m=A.tolist(); n=len(m); s=1; h=1
    if n==0: return 1
    for i in range(n-1):
        j=next((j for j in range(i,n) if m[j][i]),None)
        if j is None:return 0
        if i!=j:
            m[i],m[j]=m[j],m[i];s=-s
        for j in range(i+1,n):
            a=m[j][i]
            for k in range(i+1,n):
                v=m[i][i]*m[j][k]-a*m[i][k]
                assert not v%h
                m[j][k]=v//h
        h=m[i][i]
    return s*m[-1][-1]

def invdet(A):
    n=A.shape[0]
    d=det(A)
    if d==0:return 0,None
    adj=np.rint(d*np.linalg.inv(A)).astype(np.int64)
    assert np.array_equal(A@adj,d*np.eye(n,dtype=np.int64))
    return d,adj

def analysis(n,lo,hi):
    ids=tuple(range(n))
    Id=np.eye(n,dtype=np.int64)
    C=Id*2
    for i,j in [(1,3),(2,4)]+[(i,i+1) for i in range(3,n)]:
        C[i-1,j-1]=C[j-1,i-1]=-1
    roots={tuple(Id[0])}; todo=deque(roots)
    while todo:
        v=np.array(todo.popleft())
        for i in ids:
            z=tuple(v-(C[i]@v)*Id[i])
            if z not in roots:roots.add(z);todo.append(z)
    assert len(roots)=={6:72,7:126,8:240}[n]
    @lru_cache(None)
    def longest(I):
        w=Id.copy()
        while True:
            i=next((i for i in I if np.max(w[:,i])>0),None)
            if i is None:return w
            w=w-np.outer(w[:,i],C[i])

    def normalizers(I):
        todo=deque([I]);lifts={I:Id};lower={I:Id};gens=[]
        while todo:
            A=todo.popleft()
            for j in ids:
                if j in A:continue
                B=tuple(sorted(A+(j,)))
                w=longest(B)@longest(A)
                D=tuple(sorted(int(np.argmax(w[:,i])) for i in A))
                assert all(np.sum(abs(w[:,i]))==1 for i in A)
                if D not in lifts:
                    lifts[D]=w@lifts[A];lower[D]=lower[A]@longest(A)@longest(B)
                    todo.append(D)
                v=lower[D]@w@lifts[A]
                if not np.array_equal(v,Id) and not any(np.array_equal(v,x) for x in gens):
                    gens.append(v)
        return gens,set(lifts)
    seen=set()
    for r in range(lo,min(n-1,hi)+1):
        for I in combinations(ids,n-r):
            if I in seen:continue
            gs,nodes=normalizers(I)
            seen.update(nodes)
            if I not in {(0,1),(0,1,4,6)}:continue
            J=tuple(i for i in ids if i not in I)
            alphas=[]; fine=[]
            for v in roots:
                if max(v)<1:continue
                a=C@v
                if not any(a[i] for i in I):
                    fine.append([v[j] for j in J])
                    alphas.append([a[j] for j in J])
            labels="".join(str(i+1) for i in I)
            print("E",n,labels,"U",r,"npos",len(alphas),"ngen",len(gs),flush=True)
            gens=gs
            check(gens,np.array(alphas,dtype=np.int64).reshape(-1,r).T,np.array(fine,dtype=np.int64).reshape(-1,r).T,I,J,n)

def check(gens,R,F,I,J,r):
    Id=np.eye(r,dtype=np.int64)
    def mat(k):return np.frombuffer(k,dtype=np.int8).reshape(r,r)
    def key(w):return w.astype(np.int8,copy=False).tobytes()
    # Every matrix entry is a coefficient of a root. int8 suffices
    # for the product modulo 256, and its final lift is unique.
    pair=[]
    for g in gens:
        d,a=invdet(g)
        assert abs(d)==1
        pair.append((g.astype(np.int8),(d*a).astype(np.int8)))
    todo=deque([key(Id)]); known=set(todo)
    while todo:
        w=mat(todo.popleft())
        for g,h in pair:
            v=key(g@w)
            if v not in known:known.add(v);todo.append(v)
    print(" order",len(known),flush=True)
    II=np.eye(len(J),dtype=np.int64)
    count=0; ell=Counter(); yes=Counter()
    while known:
        k=known.pop();w=mat(k)
        count+=1
        d,a=invdet(II-w[np.ix_(J,J)].T)
        if d:
            ell[d]+=1
            if np.all(np.any((a@R)%d,axis=0)):
                e,b=invdet(II-w[np.ix_(J,J)])
                assert d==e
                fine=bool(np.all(np.any((b@F)%d,axis=0)))
                u=I[0]; orbit={u}
                for i in I:
                    u=int(w[:,u].argmax()); assert u in I
                    orbit.add(u)
                transitive=len(orbit)==len(I)
                yes[d,transitive,fine]+=1
        todo.append(k)
        while todo:
            w=mat(todo.popleft())
            for g,h in pair:
                v=key(g@w@h)
                if v in known:known.remove(v);todo.append(v)
    print(" classes",count,"ell",sorted(ell.items()),"possible",sorted(yes.items()),flush=True)
if __name__=="__main__":
    lo,hi=map(int,sys.argv[1:3])
    for n in map(int,sys.argv[3:]):analysis(n,lo,hi)
