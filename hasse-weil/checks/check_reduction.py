"""Exact finite checks of HW-Reduction, sections 3--7, and RM-Probes, section 5.
Run with Python 3.10+ (no third-party modules, no -O). These checks test the
algebra in finite models. They do not verify the geometric or analytic inputs.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import gcd, lcm
from random import Random

if not __debug__:
    raise RuntimeError("run without -O so that assertions are enabled")

rng = Random(2026122712)


def tame_orbit():
    # For every Galois conjugate of a primitive residue character, Frobenius
    # has orbit length k. Include residue cardinalities that are not primes.
    count = 0
    for q in (2, 3, 4, 5, 7, 8, 9, 11, 13, 16, 25):
        for k in range(2, 17):
            mod = q**k - 1
            for a in range(1, 26):
                if gcd(a, mod) != 1:
                    continue
                orbit = {a * pow(q, i, mod) % mod for i in range(k)}
                assert len(orbit) == k and (a * q**k - a) % mod == 0
                count += 1
    return count


def finite_descent():
    # I = ((C_7 semidirect C_3) x C_2), I_0=C_2. Frobenius acts by 3 on
    # C_7; elements are ((a,b,c),j). The degree quotient C_M is enlarged
    # until Frob^M=1 and delta^(M/n)=1. In a smaller quotient, taking the
    # cyclic subgroup naively can create spurious inertia.
    tests, fixed_counts = 0, set()
    inertia = list(product(range(7), range(3), range(2)))
    I0 = {(0, 0, 0, 0), (0, 0, 1, 0)}
    for n in range(1, 10):
        M = 42 * n
        t = tuple(pow(3, j, 7) for j in range(M))

        def mul(x, y):
            a, b, c, i = x
            e, f, g, j = y
            return ((a + 2**b * t[i] * e) % 7,
                    (b + f) % 3, c ^ g, (i + j) % M)

        def inv(x):
            a, b, c, i = x
            return ((-a * pow(2, -b, 7) * t[-i]) % 7, -b % 3, c, -i % M)

        for a, b, c in inertia:
            delta = (a, b, c, n)
            powers = [(0, 0, 0, 0)]
            for j in range(M // n):
                powers.append(mul(delta, powers[-1]))
            # The sum of an orbit in C7 vanishes after 42 terms, even
            # when the multiplier is 1, since 7 divides 42.
            assert powers[-1] == powers[0]
            H = {mul(h, x) for h in I0 for x in powers}
            assert {x for x in H if x[-1] == 0} == I0
            assert len(H) == M // n * len(I0)
            assert M * len(inertia) // len(H) == n * 21
            # Representatives for all cosets D/H. A conjugation may act
            # nontrivially on inertia. It must preserve delta modulo I_0
            # for each coset contributing to the induced trace.
            reps = [(x, y, 0, i) for i in range(n) for x in range(7)
                    for y in range(3)]
            if a == 1 and b == c == 0:
                assert len({mul(x, h) for x in reps for h in H}) == 42 * M
            fixed = []
            for x in reps:
                d = mul(mul(inv(x), delta), x)
                if d in H:
                    fixed.append(d)
                    assert mul(d, inv(delta)) in I0
            assert fixed and all(x[-1] == n for x in fixed)
            fixed_counts.add(len(fixed))
            # A finite permutation representation, with noncommuting
            # inertia and Frob, descends across all contributing cosets.
            def trace(x):
                a, b, _, j = x
                return sum((a + 2**b * t[j] * u) % 7 == u for u in range(7))
            assert sum(map(trace, fixed)) == len(fixed) * trace(delta)
            bprime = (n + 1) * n * 21
            assert all(n % (f * bprime) for f in (1, 2, 3, 11))
            tests += 1
    assert len(fixed_counts) > 2
    return tests, sorted(fixed_counts)


def signed_permutation(n):
    p = list(range(n))
    rng.shuffle(p)
    return (tuple(p), tuple(rng.choice((-1, 1)) for _ in range(n)))


def compose(x, y):
    p, s = x
    q, t = y
    return tuple(p[j] for j in q), tuple(t[i] * s[j] for i, j in enumerate(q))


def inverse(x):
    p, s = x
    q = tuple(p.index(i) for i in range(len(p)))
    return q, tuple(s[j] for j in q)


def character(x):
    p, s = x
    return sum(s[i] for i, j in enumerate(p) if i == j)


def conv(f, g):
    a = [0] * (len(f) + len(g) - 1)
    for i, x in enumerate(f):
        for j, y in enumerate(g):
            a[i + j] += x*y
    return a


def charpoly(x):
    # Each signed cycle contributes T^length minus its sign.
    p, s = x
    free = set(range(len(p)))
    pol = [1]
    while free:
        i = min(free)
        length, sign = 0, 1
        while i in free:
            free.remove(i)
            length, sign, i = length + 1, sign * s[i], p[i]
        pol = conv(pol, [-sign] + [0] * (length - 1) + [1])
    return pol


def recover():
    cases = 0
    for d in range(1, 12):
        unit = tuple(range(d)), (1,)*d
        for _ in range(24):
            a, b, x, y = (signed_permutation(d) for _ in range(4))
            c = conv(charpoly(a), charpoly(b))
            assert abs(c[0]) == 1 and len(c) == 2*d+1
            # Compare two trace sequences tr(X A^j)-tr(Y B^j). No
            # commutativity between the two matrices in either trace.
            actual = {0: character(x)-character(y)}
            for sign in (-1, 1):
                h, k = unit, unit
                step = (a, b) if sign == 1 else (inverse(a), inverse(b))
                for j in range(1, 2*d+12):
                    h, k = compose(h, step[0]), compose(k, step[1])
                    actual[j*sign] = (character(compose(x, h))
                                      - character(compose(y, k)))
            pred = {j: actual[j] for j in range(2, 2*d+2)}
            for j in range(1, -2*d-12, -1):
                pred[j] = -sum(c[i]*pred[j+i] for i in range(1, 2*d+1)) // c[0]
            for j in range(2*d+2, 2*d+12):
                pred[j] = -sum(c[i]*pred[j-2*d+i] for i in range(2*d))
            assert actual == pred
            cases += 1
    return cases


def saturation():
    # Values are multiplicities of conjugate PAIRS (weight 2 per copy)
    # or fixed roots (weight 1). Raw labels A and T distinguish the
    # one-dimensional unramified and two-dimensional special summands.
    tests = 0
    for true in product(range(3), repeat=4):
        weights = (1, 2, 2, 4)
        degree = sum(x*w for x, w in zip(true, weights))
        possible = []
        for measured in product(range(4), repeat=4):
            left = degree - sum(x*w for x, w in zip(measured, weights))
            if left < 0:
                continue
            # left represents arbitrary unnoticed summands.
            if all(y >= x for x, y in zip(true, measured)):
                possible.append((measured, left))
            tests += 1
        assert possible == [(true, 0)]
    # Unprojected orbit sums can hide redistribution at unchanged degree.
    assert sum((1, 1)) == sum((0, 2)) and (1, 1) != (0, 2)
    return tests


def slopes():
    # Compare the slope inequality against all small Newton polygons lying
    # above the quotient's Hodge polygon, allowing rational slopes.
    from itertools import combinations_with_replacement
    vals = [Q(k, 6) for k in range(7)]
    tested, eq = 0, 0
    for h in range(1, 6):
        for m in range(h+1):
            hodge = [Q(0)]*(h-m) + [Q(1, 2)]*m + [Q(1)]*(h-m)
            for newton in combinations_with_replacement(vals, len(hodge)):
                if sum(newton) != sum(hodge):
                    continue
                if any(sum(newton[:i]) < sum(hodge[:i])
                       for i in range(1, len(hodge))):
                    continue
                full = newton + (Q(1, 2),)*m
                bound = sum(min(s, 1-s) for s in full)
                assert m <= bound <= h
                if m == h:
                    assert set(full) == {Q(1, 2)}
                eq += int(m == bound)
                tested += 1
    return tested, eq


if __name__ == "__main__":
    print("Primitive tame orbits:", tame_orbit())
    print("Local subgroups and possible numbers of fixed cosets:", finite_descent())
    print("Two-sided trace recurrence tests:", recover())
    print("Candidate multiplicity comparisons:", saturation())
    print("Newton polygon tests and equality cases:", slopes())

