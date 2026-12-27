"""Determinants of relative normalizers preserving possible central data.
All computations are in integers. The action is on the character lattice
of the abelianization, using simple coroot coordinates on the dual.
"""
from collections import Counter,deque
from functools import lru_cache
from itertools import combinations
from math import gcd
import numpy as np
import sympy as sp

def lattices(name):
    n=int(name[1:])
    U=tuple(range(n))
    A=2*np.eye(n,dtype="int64")
    edges=([(1,3),(2,4)]+[(i,i+1) for i in range(3,n)]) if name[0]=="E" else [(i,i+1) for i in range(1,n)]
    for i,j in edges:A[i-1,j-1]=A[j-1,i-1]=-1
    # A[i,j]=<alpha_i, alpha_j^vee>
    if name=="F4":A[1,2]=-2
    Id=np.eye(n,dtype="int64")
    roots={tuple(r) for r in Id};todo=deque(roots)
    while todo:
        v=np.array(todo.popleft())
        for i in U:
            z=tuple(v-(v@A[:,i])*Id[i])
            if z not in roots:
                roots.add(z);todo.append(z)
    assert len(roots)=={"F4":48,"E6":72,"E7":126,"E8":240}[name]
    @lru_cache(None)
    def longest(I):
        w=Id.copy()
        while True:
            i=next((i for i in I if np.max(w[:,i])>0),None)
            if i is None:return w
            w=w-np.outer(w[:,i],A[i,:])
    @lru_cache(None)
    def arrows(I):
        out=[]
        for j in U:
            if j in I:continue
            J=tuple(sorted(I+(j,)))
            s=longest(J)@longest(I)
            target=tuple(sorted(int(np.argmax(s[:,i])) for i in I))
            assert all(np.sum(abs(s[:,i]))==1 for i in I)
            out.append((s,target,longest(I)@longest(J)))
        return out
    done=set()
    for r in range(n-2,0,-1):
        for I in combinations(U,r):
            if I in done:continue
            J=tuple(j for j in U if j not in I)
            frames={I:(Id,Id)}; queue=deque([I]); full={}
            while queue:
                B=queue.popleft();f,fi=frames[B]
                for g,C,gi in arrows(B):
                    h=g@f
                    if C not in frames:
                        frames[C]=(h,fi@gi);queue.append(C)
                    else:
                        w=frames[C][1]@h
                        full[w.tobytes()]=w
            done.update(frames)
            Istr=''.join(str(i+1) for i in I)
            if name=='E8' and len(I)==1:continue
            gs=[w for w in full.values() if not np.array_equal(w,Id)]
            # Ensure that a root commutes with M_der, including in F4.
            R=[]
            for z in roots:
                if min(z)<0:continue
                a=np.array(z)@A
                if any(a[i] or tuple(np.array(z)+Id[i]) in roots for i in I):continue
                R.append(tuple(int(a[j]) for j in J))
            yield name,Istr,I,J,gs,R,A

def group_and_classes(d,gens):
    E=np.eye(d,dtype='int64')
    gens={g.tobytes():g for g in gens if not np.array_equal(g,E)}
    gens=list(gens.values())
    inv=[np.array(sp.Matrix(g).inv(),dtype="int64") for g in gens]
    assert all(np.array_equal(g@gi,E) for g,gi in zip(gens,inv))
    facts={E.tobytes():E}; queue=deque([E])
    while queue:
        w=queue.popleft()
        for g in gens:
            x=w@g; k=x.tobytes()
            if k not in facts:facts[k]=x; queue.append(x)
    seen=set();out=[]
    for k,w in facts.items():
        if k in seen:continue
        orbit={k};queue=deque([w])
        while queue:
            x=queue.popleft()
            for g,gi in zip(gens,inv):
                z=(g@x@gi).tobytes()
                if z not in orbit:orbit.add(z);queue.append(facts[z])
        seen.update(orbit);out.append((w,len(orbit)))
    assert sum(c for w,c in out)==len(facts)
    return len(facts),out

def inspect(state,extra=False):
    name,Istr,I,J,gs,R,A=state
    d=len(J)
    W,C=group_and_classes(d,[g[np.ix_(J,J)].T.copy() for g in gs])
    ok=Counter();full=Counter()
    E=sp.eye(d)
    for g,count in C:
        M=E-sp.Matrix(g)
        det=int(M.det())
        if not det:continue
        assert det>0; full[det]+=count
        if R:
            H=M.inv()*sp.Matrix(R).T
            if any(all(t.is_Integer for t in H[:,j]) for j in range(len(R))):continue
        ok[det]+=count
    print(name,Istr,"W",W,"R",len(R),"all",dict(sorted(full.items())),"ok",dict(sorted(ok.items())),flush=True)
    return ok
if __name__=="__main__":
    for name in ("F4","E6","E7","E8"):
        for state in lattices(name):inspect(state)
