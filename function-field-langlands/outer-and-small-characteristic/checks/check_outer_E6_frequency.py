"""E6, node orbits as in O066. Exact integral checks for N115ff."""
from collections import Counter
from itertools import product
import numpy as np

I=np.eye(6,dtype=np.int64)
C=2*I
for a,b in [(0,1),(0,2),(0,3),(2,4),(3,5)]:
    C[a,b]=C[b,a]=-1
s=[I-np.outer(I[i],C[i]) for i in range(6)]
d=I[[0,1,3,2,5,4]]
orbit=[[0],[1],[2,3],[4,5]]
def key(m): return tuple(m.flat)
def closure(seed,mult):
    seen={key(x):x for x in seed}
    todo=list(seed)
    while todo:
        g=todo.pop()
        for f in mult:
            y=f@g
            if key(y) not in seen:
                seen[key(y)]=y
                todo.append(y)
    return list(seen.values())

G=closure([I],[s[0],s[1],s[2]@s[3],s[4]@s[5]])
roots=closure(list(I),s)
assert len(G)==1152 and len(roots)==72
def det(A):
    if len(A)==0: return 1
    return sum(int(x)*(-1)**i*det(np.delete(A[1:],i,axis=1)) for i,x in enumerate(A[0]) if x)

def order(a):
    y=np.eye(len(a),dtype=np.int64)
    z=y
    for i in range(1,25):
        z=a@z
        if np.array_equal(z,y): return i
    raise ValueError("large order")
def action(g,free,sgn=1):
    return np.array([[g[a[0],b[0]]+(sgn*g[a[0],b[1]] if len(b)==2 else 0)
        for b in free] for a in free],dtype=np.int64)
def inspect(j):
    hold=[i for l,orb in enumerate(orbit) if j&(1<<l) for i in orb]
    free=[orb for l,orb in enumerate(orbit) if not j&(1<<l)]
    neg=[orb for orb in free if len(orb)==2]
    R=[r for r in roots if np.array_equal(r,d@r) and all((C@r)[i]==0 for i in hold)]
    N=[g for g in G if {key(g[:,i]) for i in hold}=={key(I[i]) for i in hold}]
    kept=[]
    eliminated=Counter()
    for g in N:
        u=action(g,free)
        minus=action(g,neg,-1)
        h=det(np.eye(len(u),dtype=np.int64)-u)
        if not h:continue
        if neg and order(minus)%3:
            eliminated['anti']+=1
            continue
        if 6%order(u):
            eliminated['order']+=1
            continue
        kept.append((g,u,minus,h))
    print(f'j {j:>2} normalizer {len(N):>4} long {len(R):>2} elliptic at nonzero frequency',Counter((h,order(u)) for g,u,v,h in kept),dict(eliminated))
    return R,N,kept
if __name__=='__main__':
    assert [x for x in product(range(3),repeat=6) if not np.any(C@np.array(x)%3)] == [
        (0,0,0,0,0,0), (0,0,1,2,2,1), (0,0,2,1,1,2)]
    expected=[{(4,6):32,(9,3):16},{(2,6):8},{(2,6):8},
              {(1,6):2,(3,3):2}]+[{}]*8+[
              {(3,3):2,(4,2):1},{(2,2):1},{(2,2):1}]
    for j in range(15):
        R,N,kept=inspect(j)
        out=Counter()
        for g,u,minus,h in kept:
            if h==1 and R:
                E=np.eye(len(u),dtype=np.int64)
                assert not np.any(u@u@u+E)
                assert not np.any(u@u@u@u+u@u+E)
                continue
            out[(h,order(u))]+=1
        assert out==expected[j],(out,expected[j])
    print("all determinant filters agree")
