"""Exact internal checks for QM-Fourfolds. Python 3.10+, standard library only.

This checks finite representation identities and multiplicity computations.
It does not test potential automorphy, local-global compatibility or analytic
continuation. Run with 'python check_qm.py' and assertions enabled.
"""
from collections import Counter
from itertools import combinations
from math import comb
from random import Random

if not __debug__:
    raise SystemExit("Please rerun without -O so that assertions are enabled.")


def mul(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def tensor(a, b):
    return [[x*y for x in rowa for y in rowb] for rowa in a for rowb in b]


def trace(a):
    return sum(row[i] for i, row in enumerate(a))


def det2(a):
    return a[0][0]*a[1][1] - a[1][0]*a[0][1]


def ext_traces(a):
    # Sum all principal minors by direct subset expansion, so no eigenvalue
    # computation, diagonalizability, or choice of square roots is needed.
    n = len(a)
    d = [0]*(n+1)
    for k in range(n+1):
        for cols in combinations(range(n), k):
            partial = {0: 1}
            for i in cols:
                nxt = Counter()
                for mask, prod in partial.items():
                    for j in cols:
                        if (mask >> j) & 1 or a[i][j] == 0:
                            continue
                        s = (-1)**((mask >> (j+1)).bit_count())
                        nxt[mask | (1 << j)] += prod*a[i][j]*s
                partial = nxt
            d[k] += sum(partial.values())
    return d


def induce(a, b, swap):
    z = [0]*len(a)
    if swap:
        return [z+row for row in a]+[row+z for row in b]
    return [row+z for row in a]+[z+row for row in b]


def asai(a, b, swap):
    # (a x b) after a possible interchange of the two tensor entries.
    m = tensor(a, b)
    n = len(a)
    if swap:
        m = [[row[n*j+i] for i in range(n) for j in range(n)] for row in m]
    return m


def sym2(a):
    return trace(a)**2-det2(a)


def convolution(a, b):
    c = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i+j] += x*y
    return c


def matrix_checks():
    rng = Random(920412)
    def random_two():
        while True:
            a = [[rng.randint(-4, 4) for _ in range(2)] for _ in range(2)]
            if det2(a):
                return a

    nonzero_sign_tests = 0
    for _ in range(60):
        a, b, t, u = [random_two() for _ in range(4)]
        w, v = tensor(a, t), tensor(b, u)
        for r, tau, module in [(a, t, w), (b, u, v)]:
            d, e = det2(r), det2(tau)
            x = trace(r)*trace(tau)
            assert ext_traces(module) == [
                1, x, sym2(r)*e + d*sym2(tau), x*d*e, (d*e)**2]
        for swap in (False, True):
            lhs = ext_traces(induce(w, v, swap))
            pred = convolution(ext_traces(w), ext_traces(v))
            if swap:
                pred = [0]*9
                for j, x in enumerate(ext_traces(mul(w, v))):
                    pred[2*j] = (-1)**j*x
                    if j in (1, 3) and x:
                        nonzero_sign_tests += 1
            assert lhs == pred
            z = trace(asai(a, b, swap))
            t_ind = 0 if swap else det2(a)+det2(b)
            assert ext_traces(induce(a, b, swap))[2] == t_ind + (-1)**swap*z
            rhs = (sym2(mul(a, b)) + det2(mul(a, b)) if swap else
                   sym2(a)*sym2(b)+det2(a)*det2(b)+
                   sym2(a)*det2(b)+det2(a)*sym2(b))
            assert z*z == rhs
    assert nonzero_sign_tests > 80
    print("120 split/swap matrices passed, including", nonzero_sign_tests,
          "nontrivial odd-block sign checks")


def sl2_dimensions(m):
    # Character of the full exterior algebra of m copies of H^1.
    # A state is (exterior degree, first torus weight, second torus weight).
    c = Counter({(0, 0, 0): 1})
    for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]*(2*m):
        extra = Counter()
        for (k, i, j), t in c.items():
            extra[k+1, i+dx, j+dy] += t
        c.update(extra)
    for k in range(8*m+1):
        assert sum(t for (h, _, _), t in c.items() if h == k) == comb(8*m, k)
    def trivial(k):
        return c[k, 0, 0]-c[k, 2, 0]-c[k, 0, 2]+c[k, 2, 2]
    assert all(trivial(k) == 0 for k in range(1, 8*m, 2))
    direct = [trivial(k) for k in range(0, 8*m+1, 2)]
    one = [comb(2*m, k)*comb(2*m+1, k)//(k+1) for k in range(2*m+1)]
    assert direct == convolution(one, one)
    return direct


def trace_moments(d):
    c = Counter({(0, 0): 1})
    moments = [1]
    for _ in range(d):
        nxt = Counter()
        for (i, j), t in c.items():
            for x, y in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                nxt[i+x, j+y] += 2*t
        c = nxt
        moments.append(c[0, 0]-c[2, 0]-c[0, 2]+c[2, 2])
    return moments


def check_clebsch_gordan():
    available = {(i, 0) for i in range(5)} | {(0, i) for i in range(5)}
    available.update([(1, 1), (1, 2), (2, 1)])
    def char(a, b):
        return Counter({(i, j): 1 for i in range(-a, a+1, 2)
                        for j in range(-b, b+1, 2)})
    for a in range(5, 8):
        for b in range(8-a):
            assert (a-4, b) in available
            x = Counter()
            for i, j in char(4, 0):
                for u, v in char(a-4, b):
                    x[i+u, j+v] += 1
            for h in range(1, a-3):
                x.subtract(char(a-2*h, b))
                assert 0 < a-2*h+b < a+b
            assert x == char(a, b)
    print("All degree 5 to 7 high-weight reductions passed")


if __name__ == "__main__":
    matrix_checks()
    check_clebsch_gordan()
    assert sl2_dimensions(1) == [1, 6, 11, 6, 1]
    assert sl2_dimensions(2) == [1, 20, 140, 420, 602, 420, 140, 20, 1]
    for copies in (1, 2, 3, 4):
        print("Tate ranks after defining all endomorphisms, power", copies,
              sl2_dimensions(copies))
    assert trace_moments(7) == [1, 0, 8, 0, 160, 0, 4480, 0]
    print("Moments of the connected compact group, degrees 0..7", trace_moments(7))


def mixed_class_ranks(m):
    # Directly integrate the trace on the exterior algebra in the four
    # components using Weyl constant terms. In the two interchanging
    # components det(1+z M) = det(1-z^2 AB), with AB Haar and J^2=1.
    total = Counter()
    for exchange in (0, 1):
        for reflection in (0, 1):
            c = Counter({(0, 0, 0): 1})
            lines = []
            for k in range(2*m):
                s = (-1)**(reflection*(k % 2))
                for w in (-1, 1):
                    if exchange:
                        lines.append((2, w, 0, -s*s))
                    else:
                        lines.extend([(1, w, 0, s), (1, 0, w, s)])
            for inc, dx, dy, s in lines:
                extra = Counter()
                for (degree, i, j), count in c.items():
                    extra[degree+inc, i+dx, j+dy] += s*count
                c.update(extra)
            for i in range(8*m+1):
                total[i] += c[i, 0, 0]-c[i, 2, 0]-c[i, 0, 2]+c[i, 2, 2]
    assert all(total[i] == 0 for i in range(1, 8*m+1, 2))
    assert all(x % 4 == 0 for x in total.values())
    return [total[2*i]//4 for i in range(4*m+1)]


if __name__ == "__main__":
    # Quadratic splitting and level-3 multiplier tests for (-1,209).
    assert 209 == 11*19 and 209 % 4 == 1
    for q in (11, 19, 29):
        assert pow(5, (q-1)//2, q) == 1
    for q in (11, 19):
        assert pow(q-1, (q-1)//2, q) == q-1
    assert (1-209) % 3 == 2
    assert mixed_class_ranks(1) == [1, 2, 5, 2, 1]
    assert mixed_class_ranks(2) == [1, 6, 43, 110, 167, 110, 43, 6, 1]
    print("Ranks with the two independent quadratic actions",
          mixed_class_ranks(1), mixed_class_ranks(2))

