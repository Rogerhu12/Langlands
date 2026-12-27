"""Finite calculation for T18. Python 3 and NumPy, exact integer comparisons.
Run with python T18_check.py (leave assertions enabled). No file or network I/O.
"""
from itertools import product, combinations
import numpy as np

def data(n):
    I = np.eye(n, dtype=np.int64)
    e = 2*I
    if n == 4:
        L = np.array([e[1]-e[2], e[2]-e[3], e[3], [1,-1,-1,-1]])
        i, reps = 1, [(3,10), (1,3)]
    else:
        L = np.array([e[0]+e[1], [1,-1,-1,-1,-1,-1,-1,1]]
                     + [e[j]-e[j-1] for j in range(1,7)])
        i, reps = 4, [(42,231), (179,236)]
    G = L @ L.T
    A = 2*G // np.diag(G)[:,None]
    seen = set(map(tuple,I))
    queue = list(seen)
    while queue:
        a = queue.pop()
        for j,d in enumerate(A@a):
            b = list(a)
            b[j] -= d
            b = tuple(b)
            if b not in seen:
                seen.add(b)
                queue.append(b)
    roots = np.array(sorted(r for r in seen if min(r) >= 0))
    assert len(roots) == (24 if n == 4 else 120)
    # Binary rows give all torus involutions in simple root coordinates.
    Z = np.array(list(product((0,1),repeat=n)),dtype=np.int64)
    central = (Z @ roots.T) % 2 == 0
    test = n+2*central[:,roots[:,i]==0].sum(1) == central[:,roots[:,i]==1].sum(1)
    good = set(map(int,np.flatnonzero(test))) - {0}
    triples = {tuple(sorted([a,b,a^b])) for a,b in combinations(good,2) if a^b in good}
    masks = 1 << np.arange(n-1,-1,-1)
    gens = [((Z - Z[:,j,None]*A[j]) % 2) @ masks for j in range(n) if j != i]
    sizes = []
    for a,b in reps:
        q = [tuple(sorted((a,b,a^b)))]
        triples.remove(q[0])
        for t in q:
            for s in gens:
                u = tuple(sorted(s[list(t)]))
                if u in triples:
                    triples.remove(u)
                    q.append(u)
        sizes.append(len(q))
    assert not triples
    assert sizes == ([6,1] if n==4 else [240,360])
    # A short deterministic family of regular integral chamber normals.
    p = 10007
    t = np.arange(1,p,dtype=np.int64)
    ys = [t]
    for j in range(1,n):
        ys.append(ys[-1]*t % p)
    normals = (2*np.array(ys).T - p) @ L.T
    normals = normals[np.all(normals@roots.T != 0,axis=1)]
    normals = np.vstack((normals,np.ones(n,dtype=np.int64)))
    normals = np.vstack((normals,-normals))
    return reps, i, roots, G, central, normals

def weyl(G, positives):
    n = len(G)
    I = np.eye(n,dtype=np.int64)
    gens = []
    for r in positives:
        v = 2*r@G
        d = r@G@r
        assert np.all(v % d == 0)
        gens.append(I - np.outer(r,v//d))
    group = [I]
    seen = {tuple(I.flat)}
    for w in group:
        for s in gens:
            u = w@s
            k = tuple(u.flat)
            if k not in seen:
                seen.add(k)
                group.append(u)
    return np.array(group)

def labels(G, V, C):
    # V = roots in degree two, C = positive roots in degree zero.
    assert len(C) <= 2
    assert np.array_equal(C@G@C.T, np.diag(np.diag(C@G@C.T)))
    W0 = weyl(G,C)
    assert len(W0) == 2**len(C)
    d = len(V)
    addr = {tuple(r):i for i,r in enumerate(V)}
    powers = 1 << np.arange(d)
    bits = (np.arange(1<<d)[:,None] & powers) != 0
    perms = [[addr[tuple(w@v)] for v in V] for w in W0]
    can = np.min([bits[:,perm] @ powers for perm in perms],axis=0)
    edges = [(i,addr[tuple(r+c)]) for i,r in enumerate(V)
             for c in C if tuple(r+c) in addr]
    # Every chamber can be made dominant for C using W0.
    good = np.ones(1<<d,dtype=bool)
    for i,j in edges:
        good &= ~bits[:,i] | bits[:,j]
    labels = sorted(set(can[good]))
    lookup = np.full(1<<d,-1,dtype=np.int64)
    lookup[labels] = np.arange(len(labels))
    # Necessary condition on a nonzero open-orbit Euler coefficient.
    dep = [{j for j,c in enumerate(C) if tuple(r-c) in addr or tuple(r+c) in addr}
           for r in V]
    def allowed(label):
        ids = np.flatnonzero(bits[label])
        if len(ids)>len(C):
            return False
        return all(len(set().union(*(dep[i] for i in subset))) >= k
                   for k in range(1,len(ids)+1) for subset in combinations(ids,k))
    support = np.array([allowed(label) for label in labels])
    return powers, lookup[can], support

def rows(G, roots0, X, V, powers, lookup):
    U = weyl(G,roots0)
    B = (V@U.transpose(0,2,1)).reshape(-1,len(G))
    vals = (X@B.T).reshape(len(X),len(U),len(V))
    assert np.min(np.abs(vals))>0
    indices = lookup[(vals>0)@powers]
    assert np.min(indices)>=0
    return indices

def full_rank(matrix):
    # Rank modulo 257 gives a lower bound over Q.
    a = matrix.copy() % 257
    for j in range(a.shape[1]):
        idx = np.flatnonzero(a[j:,j])
        if len(idx)==0:
            return False
        k = j+idx[0]
        a[[j,k]] = a[[k,j]]
        a[j] = a[j] * pow(int(a[j,j]),-1,257) % 257
        a[j+1:] = (a[j+1:] - a[j+1:,j,None]*a[j]) % 257
    return True

def check(batches,support):
    forced = np.zeros(len(support),dtype=bool)
    for indices in batches:
        forced[indices[~np.any(support[indices],axis=1)]] = True
    assert np.all(forced == ~support)
    new = np.zeros(len(support), dtype=np.int64)
    d = int(sum(support))
    new[support] = 1+np.arange(d)
    blocks = []
    for indices in batches:
        block = np.zeros((len(indices),1+d),dtype=np.int64)
        np.add.at(block,(np.arange(len(indices))[:,None],new[indices]),1)
        blocks.append(block[:,1:])
    assert full_rank(np.vstack(blocks))

def main(n):
    reps, i, roots, G, central, X = data(n)
    z = roots[:,i]==0
    e = roots[:,i]==1
    for a,b in reps:
        ids = (a,b,a^b)
        common = central[a]&central[b]
        V, C = roots[common&e], roots[common&z]
        assert len(V)==n+2*len(C)
        powers, lookup, support = labels(G,V,C)
        tests = [rows(G,roots[central[j]&z],X,V,powers,lookup) for j in ids]
        for pair in combinations(tests,2):
            check(pair,support)
        print(n,ids,'degrees 2 and 0+',(len(V),len(C)),
              'column count',len(support),'forced zeros',int(sum(~support)),
              'remaining rank',int(sum(support)),'for every pair')
if __name__=='__main__':
    assert __debug__
    main(4)
    main(8)

