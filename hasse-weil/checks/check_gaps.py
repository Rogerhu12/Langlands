"""Finite checks for HW-Gaps.tex, using Python 3 and mpmath.
Uses E: y^2 = x^3 - x at odd primes. No zero or residue data are assumed.
The finite window is for testing exact identities, not asymptotic estimates.
"""
from itertools import product
from collections import defaultdict
import mpmath as m

m.mp.dps = 42


def is_prime(n):
    return n >= 2 and all(n % k for k in range(2, int(n**0.5)+1))


def tr_p(p):
    # a_p = p+1 - #E(F_p), including the point at infinity.
    squares = [0]*p
    for y in range(p):
        squares[(y*y) % p] += 1
    return p - sum(squares[(x*x*x-x) % p] for x in range(p))


def data(lo, hi):
    for p in range(3, hi+1, 2):
        if not is_prime(p):
            continue
        a = tr_p(p)
        tm, t, n = 2, a, p
        while n <= hi:
            if n >= lo and t:
                yield p, n, m.log(p)*t/n
            tm, t, n = t, a*t - p*tm, n*p


def prod_vec(uu, vv):
    return sum(u*m.conj(v) for u, v in zip(uu, vv))


def norm2(uu):
    return prod_vec(uu, uu).real


def run():
    lo, hi = 7, 49
    L = m.log(lo)/2
    d = 3
    K = 7

    def g(u):
        return 30*(u-1)**2*(2-u)**2 if 1 < u < 2 else 0

    def conv(v, i, j):
        f = lambda u: g(u)*g(v-u)*m.exp(-1j*K*(i*u+j*(v-u)))
        return m.quad(f, [max(1, v-2), min(2, v-1)])

    rows = list(data(lo, hi))
    assert tr_p(3) == 0 and tr_p(5) == -2
    assert any(p != n for p, n, c in rows)
    coef = {}
    V = {}
    for p,n,c in rows:
        if n == hi:
            continue
        v = m.log(n)/L
        h0, h1 = conv(v,0,0), conv(v,0,1)
        # A reversal or a missing modulation factor here changes the test.
        assert abs(conv(v,1,2)-h1*m.exp(-1j*K*v)) < m.mpf('1e-33')
        coef[n] = -c*h0*m.exp(-1j*K*v)/L
        if n == p:
            V[p] = [(-c*h0/L)*m.exp(-1j*K*v*i) for i in range(1,d+1)]

    assert len(V) > 2
    vlist = list(V.values())
    r = len(vlist)
    phases = [m.exp(1j*(j*j+3*j+1)) for j in range(r)]
    vec = [[phases[j]*v for v in vlist[j]] for j in range(r)]
    total = [sum(v[i] for v in vec) for i in range(d)]
    energy = norm2(total)-sum(norm2(v) for v in vlist)
    decoupled = 0
    for bits in product((0,1), repeat=r):
        s = [sum(v[i] for j,v in enumerate(vec) if bits[j]) for i in range(d)]
        other = [t-y for t,y in zip(total, s)]
        decoupled += prod_vec(s, other)
    assert abs(4*decoupled/2**r-energy) < m.mpf('1e-32')

    # Exact diagonal for the fourth moment of the (1,1) entry.
    # Group ordered pairs by their product n*m, including all prime powers.
    A = defaultdict(complex)
    for n,c in coef.items():
        for k,a in coef.items():
            A[n*k] += c*a
    target = sum(abs(a)**2 for a in A.values())
    assert target > 0
    # Evaluate the real-height integral analytically on [T,T+H].
    T = m.mpf(10)**14
    H = m.mpf(10)**12
    discrepancy = 0
    upper = 0
    for n,c in A.items():
        for k,a in A.items():
            if n == k:
                continue
            u = m.log(m.mpf(n)/k)
            term = c*m.conj(a)
            discrepancy += term*m.exp(-1j*(T+H/2)*u)*m.sinc(H*u/2)
            upper += abs(term)*2/(H*abs(u))
    assert abs(discrepancy) <= upper and abs(discrepancy.imag) < m.mpf('1e-32')
    assert upper < m.mpf('1e-6')*target
    print('Tested curve y^2=x^3-x, nonzero prime-power terms:', sorted(coef))
    print('Modulation and random splitting identities passed. Subsets:', 2**r)
    print('Fourth moment in the independent-prime model:', m.nstr(target,14))
    print('Absolute difference from the height average:', m.nstr(abs(discrepancy),7))
    print('Absolute off-diagonal bound:',m.nstr(upper,7))


if __name__ == '__main__':
    run()

