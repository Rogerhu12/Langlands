"""Enumerate possible relative groups with a cuspidal A-type center character."""
import numpy as np
import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form
from collections import Counter, deque
from itertools import combinations
from functools import lru_cache

def analysis(n):
    U = tuple(range(n))
    A = 2 * np.eye(n, dtype="int64")
    for i,j in [(1,3),(2,4)] + [(i,i+1) for i in range(3,n)]:
        A[i-1,j-1] = A[j-1,i-1] = -1
    Id = np.eye(n, dtype="int64")
    required = {6:{0,2,4,5},7:{1,4,6}}[n]
    P = sp.Matrix(A).inv()
    roots = {tuple(Id[0])}
    todo = deque(roots)
    while todo:
        v = np.array(todo.popleft())
        for i in U:
            z = tuple(v - (A[i]@v)*Id[i])
            if z not in roots:
                roots.add(z)
                todo.append(z)
    assert len(roots) == {6:72,7:126}[n]
    @lru_cache(None)
    def longest(I):
        w = Id.copy()
        while True:
            i = next((i for i in I if np.max(w[:,i])>0),None)
            if i is None: return w
            w = w - np.outer(w[:,i],A[i,:])

    @lru_cache(None)
    def arrows(I):
        out = []
        for j in U:
            if j in I:continue
            J = tuple(sorted(I+(j,)))
            s = longest(J) @ longest(I)
            target = tuple(sorted(np.argmax(s[:,i]) for i in I))
            assert all(np.sum(abs(s[:,i])) == 1 for i in I)
            out.append((s,target))
        return out

    def normalizers(I):
        todo = deque([(Id,I)])
        seen = {Id.tobytes()}
        nodes = {I}
        ans = []
        while todo:
            w,J = todo.popleft()
            if J == I:ans.append(w)
            for g,B in arrows(J):
                nodes.add(B)
                z = g@w
                if z.tobytes() not in seen:
                    seen.add(z.tobytes())
                    todo.append((z,B))
        return ans,nodes

    finished = set()
    label = lambda I: "".join(str(i+1) for i in I)
    for r in range(n-1, len(required)-1, -1):
        for I in combinations(U,r):
            if not required.issubset(I) or I in finished: continue
            ans, nodes = normalizers(I)
            finished.update(nodes)
            J = tuple(j for j in U if j not in I)
            assert all(x.is_Integer for x in P[:,list(J)])
            alphas = []
            for v in roots:
                a = A@v
                if not any(a[i] for i in I):
                    alphas.append(sp.Matrix([a[j] for j in J]))
            # Only A-type Levis, complement of positive rank
            if len(J)<2 or any(sum(A[i,j]==-1 for j in I)>2 for i in I): continue
            blocks=[]; todo=set(I)
            while todo:
                c={min(todo)}
                while True:
                    x={i for i in I if any(A[i,j]==-1 for j in c)}
                    if x.issubset(c): break
                    c.update(x)
                blocks.append(tuple(sorted(c))); todo.difference_update(c)
            e = 3 if n==6 else 2
            allowed=[c for c in blocks if set(c).intersection(required)
                     and (len(c)+1)%e==0 and (len(c)+1)%(e*e)!=0]
            if not allowed: continue
            permutations = [tuple(int(np.argmax(w[:,i])) for i in U) for w in ans]
            taken=set()
            for m in range(1,len(allowed)+1):
                for active in combinations(allowed,m):
                    part=frozenset(i for c in active for i in c)
                    if part in taken: continue
                    gs=[]
                    for w,z in zip(ans,permutations):
                        new=frozenset(z[i] for i in part)
                        taken.add(new)
                        if new==part:gs.append(w)
                    scalars=[i for c in active if len(c)+1==e for i in c]
                    H=P.extract(J,J).inv()*P.extract(J,list(J)+scalars)
                    l=sp.ilcm(1,*(sp.denom(v) for v in H))
                    H=hermite_normal_form((l*H).applyfunc(int))/l
                    hi=H.inv()
                    W=[hi*sp.Matrix(w[np.ix_(J,J)]).T*H for w in gs]
                    R=[hi*a for a in alphas]
                    assert all(z.is_Integer for x in W+R for z in x)
                    print('E'+str(n),label(I),'active',label(sorted(part)),'|W|',len(W),flush=True)
                    test(W,R)

def test(W,R):
    d=W[0].rows
    E=sp.eye(d)
    assert W[0]==E and len(set(map(tuple,W)))==len(W)
    Wn=np.array([np.array(x,dtype='int64') for x in W])
    key={x.tobytes():i for i,x in enumerate(Wn)}
    N=len(W)
    mul=np.empty((N,N),dtype=int)
    for i in range(N):
        mul[i,:]=[key[y.tobytes()] for y in Wn[i]@Wn]
    inv=mul.argmin(axis=1)
    conj=mul[mul,inv[:,None]]
    mats=[w-E for w in W]
    dets=[abs(int(x.det())) for x in mats]
    orders=[]
    for i in range(N):
        j=i; order=1
        while j:
            j=int(mul[j,i]);order+=1
        orders.append(order)

    def generated(H,x):
        gens=H+(x,)
        known=set(gens)
        todo=deque(gens)
        while todo:
            y=todo.popleft()
            for z in mul[y,list(gens)]:
                z=int(z)
                if z not in known:
                    known.add(z)
                    todo.append(z)
        return tuple(sorted(known))

    def membership(L):
        cols=L.cols
        if cols==0:return lambda v:False
        ii=L.T.rref()[1]
        li=L.extract(ii,range(cols)).inv()
        def inside(v):
            a=li*v.extract(ii,[0])
            return all(z.is_Integer for z in a) and L*a==v
        return inside
    def data(H):
        z=tuple(x for x in H if all(mul[x,y]==mul[y,x] for y in H))
        sizes=tuple(sorted(Counter(orders[x] for x in H).items()))
        detset=tuple(sorted({dets[x] for x in H if dets[x]}))
        return (len(H),len(z),sizes,detset)

    seen={(0,)}
    todo=deque([((0,),sp.zeros(d,0))])
    out=Counter()
    while todo:
        H,L=todo.popleft()
        # Any H' adds a double coset HxH, and only one x up to its normalizer is needed
        normal=np.nonzero(np.all(np.sort(conj[:,list(H)],axis=1)==np.array(H),axis=1))[0]
        ban=set(H)
        for x in range(1,N):
            if x in ban: continue
            ban.update(mul[conj[normal,x][:,None],list(H)].reshape(-1))
            new=generated(H,x)
            if new in seen: continue
            seen.update(map(tuple,np.sort(conj[:,list(new)],axis=1)))
            # sum of (h-1) character lattices needs only generators
            L1=hermite_normal_form(sp.Matrix(L.row_join(mats[x]).tolist()))
            inside=membership(L1)
            if any(inside(v) for v in R):continue
            todo.append((new,L1))
            if L1.cols==d:out[data(new)]+=1
    for k,v in sorted(out.items()):
        print("  ",*k,v,flush=True)
    print("  classes",sum(out.values()),flush=True)
if __name__=='__main__':
    analysis(6)
    analysis(7)
