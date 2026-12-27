"""Reproducible tests for HW-Cycles.tex. Requires Python 3 and mpmath.
No L-function data are inferred from these model checks.
"""
from itertools import permutations, combinations, product
from math import factorial, comb
from functools import lru_cache
import mpmath as mp


def local_test(n, beta, k):
    # F(w)=(1-w)^beta/(1-2w)^2. Scale precision to resolve the
    # branch term under the closer double pole. The determinant is
    # formed from the original coefficients, without pole subtraction.
    with mp.workdps(n // 3 + 180):
        b = mp.mpf(beta)
        a = b + 1
        c = mp.mpf(1)
        d = [mp.mpf(1)]
        for j in range(1, n + 2*k + 1):
            c = c * (j-1-b) / j
            d.append(c + 4*d[-1] - (4*d[-2] if j > 1 else 0))
        det = mp.det(mp.matrix([[d[n+i+j] for i in range(k)] for j in range(k)]))
        r = k - 2
        pole = -(mp.power(mp.mpf('0.5'), b) ** 2) * mp.power(2, 2*n+2)
        lead = pole * mp.power(n, -r*a-r*(r-1))
        for j in range(r):
            lead *= mp.factorial(j) * mp.rf(a, j) / mp.gamma(-b)
        ratio = det/lead
        assert ratio > 0
        assert abs(mp.log(ratio)) < 2*r
        assert abs(d[n+1]/d[n]-2) < mp.mpf('0.05')
        print('beta=%s n=%d k=%d d[n+1]/d[n]=%s log|det/lead|/r=%s' %
              (beta, n, k, mp.nstr(d[n+1]/d[n], 9), mp.nstr(mp.log(ratio)/r, 7)))


def covers(vertices):
    if not vertices:
        yield ()
        return
    root, *tail = vertices
    for m in range(len(vertices)):
        for sub in combinations(tail, m):
            left = [v for v in tail if v not in sub]
            for p in permutations(sub):
                # Each undirected cycle of length >= 3 is counted once.
                if len(p) >= 2 and p[0] > p[-1]:
                    continue
                for rest in covers(left):
                    yield ((root,)+p,)+rest


def graph_bipartite(max_k=5):
    # Signed cycle covers with two conjugate scalar packets, both
    # normalized to 1.  Polynomial arithmetic over integers, interpolate
    # at m=0,...,k, enough to determine degree <=k.
    for k in range(1, max_k+1):
        poly = [0]*(k+1)
        # A pair of oriented perfect matchings produces 2 choices
        # for each alternating cycle of length >= 4 and 1 for a double edge.
        # Count these two ways: a recursion removing the block of vertex 0,
        # and the permutation expansion.
        @lru_cache(None)
        def signed_impl(l):
            if not l:
                return (1,)
            p = [0]*(l+1)
            for s in range(1,l+1):
                directed = comb(l-1,s-1)*comb(l,s)*factorial(s)*factorial(s-1)
                undirected = directed//(2 if s>=2 else 1)
                for j,c in enumerate(signed_impl(l-s)):
                    p[j+1] -= c*undirected*(2 if s>=2 else 1)
            return tuple(p)
        for sig in permutations(range(k)):
            seen=set()
            c=0
            for i in range(k):
                if i not in seen:
                    c+=1
                    while i not in seen:
                        seen.add(i)
                        i=sig[i]
            poly[c]+=factorial(k)*(-1)**c
        assert tuple(poly)==signed_impl(k)
        for m in range(k+1):
            signed = sum(co*m**j for j,co in enumerate(poly))
            assert (-1)**k*signed == factorial(k)**2 * comb(m,k)
    print('Bipartite formula OK through k=%d' % max_k)


def mm(A,B):
    return tuple(tuple(sum(A[i][s]*B[s][j] for s in (0,1)) for j in (0,1)) for i in (0,1))


def tr(A):
    return A[0][0]+A[1][1]


def adj(A):
    return tuple(zip(*A))


def ring(n):
    """Hamiltonian mixed differences on complete graphs with chords.
    Real 2-by-2 matrices represent one pair of conjugate packets.
    """
    E=list(combinations(range(n),2))
    edges=[(i,i+1) for i in range(n-1)]+[(0,n-1)]
    base = {(i,j):((i+2,j-2),(1-j,i+j+1)) for i,j in E}
    A = [((1+i,2-i),(-1,3+i)) for i in range(n)]
    mu,nu = [i+2 for i in range(n)],[3*i+1 for i in range(n)]
    Id=((1,0),(0,1))
    cs=list(covers(list(range(n))))
    @lru_cache(None)
    def value(bits):
        W=[2*i-4 for i in range(n)]
        M=base.copy()
        for h,flag in enumerate(bits):
            if not flag:
                continue
            i,j=edges[h]
            W[i]+=mu[h]
            W[j]+=nu[h]
            M[i,j]=tuple(tuple(M[i,j][a][b]+A[h][a][b] for b in range(2)) for a in range(2))
        total=0
        for cover in cs:
            fac=1
            for block in cover:
                if len(block)==1:
                    fac *= W[block[0]]
                else:
                    X=Id
                    for i,j in zip(block,block[1:]+block[:1]):
                        X=mm(M[i,j] if i<j else adj(M[j,i]),X)
                    fac *= -tr(X)*(1 if len(block)==2 else 2)
            total+=fac
        return total
    mixed=sum((-1)**(n-sum(b))*value(b) for b in product((0,1), repeat=n))
    T=Id
    for X in A[:-1]:
        T=mm(X,T)
    expect=nu[-1]*mpmathfreeprod(mu[:-1])+mu[-1]*mpmathfreeprod(nu[:-1])-2*tr(mm(adj(A[-1]),T))
    assert mixed==expect
    print('Hamiltonian difference n=%d checked on %d covers, value=%d' % (n,len(cs),mixed))


def mpmathfreeprod(values):
    v=1
    for x in values:
        v*=x
    return v


if __name__=='__main__':
    graph_bipartite(8)
    for n in range(3,7):
        ring(n)
    for beta in ['0.5','-2.5']:
        for k in (5,8,11):
            local_test(k**3,beta,k)
    print('All model checks passed.')

