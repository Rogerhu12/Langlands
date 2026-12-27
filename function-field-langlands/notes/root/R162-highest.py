"""Reproduce relative elliptic classes relevant to nonzero inner charge."""
import numpy as np
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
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

            if alphas: continue
            print("E%d"%n, label(I), J)
            wg=Counter()
            for v in roots:
                if min(v)<0:continue
                a=A@v
                if min(a[i] for i in I)<0 or all(v[i]==0 for i in J):continue
                wg[tuple(int(v[i]) for i in J), tuple(int(a[i]) for i in I)]+=1
            print(wg)
if __name__ == "__main__":
    analysis(6)
    analysis(7)
