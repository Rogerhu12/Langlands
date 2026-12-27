"""Exact finite consistency checks for HW-Boundary §§2–4,7.
Python >= 3.10. Standard library only. Run with python check_boundary.py.
The tests concern finite algebra, not the analytic or geometric hypotheses.
"""
from itertools import permutations, product
from collections import Counter
from random import Random

rng = Random(1212026)


def mul(x, y):
    return tuple(x[i] for i in y)


def inv(x):
    return tuple(x.index(i) for i in range(len(x)))


def group(n, generators):
    unit = tuple(range(n))
    s = {unit}
    front = [unit]
    while front:
        x = front.pop()
        for a in generators:
            y = mul(a, x)
            if y not in s:
                s.add(y)
                front.append(y)
    return sorted(s)


def even(x):
    return sum(a > b for i, a in enumerate(x) for b in x[i+1:]) % 2 == 0


def rank_mod(rows, p):
    a = [list(r) for r in rows]
    r = 0
    for col in range(len(a[0])):
        i = next((i for i in range(r, len(a)) if a[i][col] % p), None)
        if i is None:
            continue
        a[r], a[i] = a[i], a[r]
        z = pow(a[r][col], -1, p)
        a[r] = [(x*z) % p for x in a[r]]
        for j in range(r+1, len(a)):
            c = a[j][col]
            a[j] = [(v-u*c) % p for u, v in zip(a[r], a[j])]
        r += 1
    return r


def test_cyclic_induction(G):
    """Check summation of Ind_C theta is regular, and joint spanning.
    A nonvanishing maximal minor modulo 241 also witnesses rank in char 0.
    """
    p = 241
    gen = next(x for x in range(2, p)
               if len({pow(x, i, p) for i in range(p-1)}) == p-1)
    e = tuple(range(len(G[0])))
    conj = {g: [mul(mul(inv(x), g), x) for x in G] for g in G}
    reps = sorted({min(a) for a in conj.values()})
    assert reps[0] == e
    cyclic = {}
    for g in G:
        x, powers = e, []
        while x not in powers:
            powers.append(x)
            x = mul(x, g)
        cyclic[frozenset(powers)] = powers
    rows = []
    for C in cyclic.values():
        m = len(C)
        assert (p-1) % m == 0
        root = pow(gen, (p-1)//m, p)
        pos = {x: j for j, x in enumerate(C)}
        reg = [0]*len(reps)
        for a in range(m):
            row = []
            for i, g in enumerate(reps):
                t = sum(pow(root, a*pos[h], p) for h in conj[g] if h in pos)
                t = t*pow(m, -1, p) % p
                row.append(t)
                reg[i] = (reg[i]+t) % p
            rows.append(row)
        assert reg == [len(G)]+[0]*(len(reps)-1)
    assert rank_mod(rows, p) == len(reps)
    return len(cyclic), len(reps), len(rows)


def test_tags(k):
    """Include empty supports, repeated roots and the weight-two tags.
    All phase comparisons are equalities in Z/l.
    """
    modulus = 2147483647
    m = 12
    z = [rng.randrange(modulus) for _ in range(m)]
    H = [(i, a) for i in range(m) for a in (0, 1)]
    tag = {(i, a): (k**a*z[i]) % modulus for i, a in H}
    t0 = {(r, a): Counter(rng.randrange(5) for _ in range((r+3*a) % 5))
          for r in range(m//2) for a in (0, 1)}
    T = {(i, a): t0[(i//2, a)] for i, a in H}
    known = Counter()
    source = {}
    differences = {(tag[h]-tag[l]) % modulus: (h, l)
                   for h in H for l in H if h != l}
    assert 0 not in differences and len(differences) == len(H)*(len(H)-1)
    for h in H:
        for x, n in T[h].items():
            point = (tag[h]+x) % modulus
            assert point not in source
            source[point] = h, x
            known[point] += n*(1+h[1])
    for x, y in product(source, repeat=2):
        diff = (x-y) % modulus
        if diff in differences:
            h, l = differences[diff]
            assert source[x][0] == h and source[y][0] == l
            assert source[x][1] == source[y][1]
    # All possible preimages of each known spectrum, filtered by its copy.
    for h in H:
        l = (h[0] ^ 1, h[1])
        common = (Counter({(x-tag[h]) % modulus: n for x, n in known.items()}) &
                  Counter({(x-tag[l]) % modulus: n for x, n in known.items()}))
        assert common == Counter({x: n*(1+h[1]) for x, n in T[h].items()})
    return len(differences)


def test_loss(count):
    """Generate grids with precisely the allowed collision patterns.
    Test the positive-part inequality; also exhibit failure of signed addition.
    """
    strict = 0
    for case in range(count):
        d, np = rng.randrange(2, 20), rng.randrange(1, 6)
        true, grid = [], [(-1, 0)]
        for p in range(np):
            spec = Counter(rng.randrange(0, 5) for _ in range(d))
            true.append(spec)
            grid += [(p, a) for a in spec for _ in range(3)]
        m = len(grid)
        probs = []
        missing = 0
        for p in range(np):
            choices = set(true[p]) | {0}
            choices.update(10+j for j in range(1, m) if grid[j][0] != p)
            obs = Counter(rng.choice(tuple(sorted(choices)))
                          for _ in range(rng.randrange(0, d+1)))
            missing += sum((true[p]-obs).values())
            probs.append(obs)
        arch = Counter(rng.randrange(m+1) for _ in range(rng.randrange(d+1)))
        orders = []
        for j, (q, a) in enumerate(grid):
            ord_j = arch[j]
            for p in range(np):
                phase = 0 if j == 0 else a if p == q else 10+j
                ord_j += probs[p][phase]-true[p][phase]
            orders.append(ord_j)
        loss = 2*max(d-orders[0], 0) + sum(max(-x, 0) for x in orders[1:])
        assert loss >= d-arch[0]+missing
        strict += loss > d-arch[0]+missing
    # True roots {a,b}, observed {b,b}. Both are nonidentity phases.
    # Signed sum on their 3+3 assigned heights vanishes despite a missing root.
    orders = [-1]*3+[1]*3
    assert sum(orders) == 0 and sum(max(-x, 0) for x in orders) == 3
    return strict


def test_square(count):
    """Orthogonal character coordinates: two dimension-d actual representations,
    and arbitrary signed corrections in degrees >d. Includes a cancellation test.
    """
    def norm(a):
        return sum(x*x for x in a)

    for _ in range(count):
        d = 2*rng.randint(1, 16)
        sizes = list(range(1, d+1))
        def honest():
            n = d
            c = [0]*(d+4)
            while n:
                j = rng.randint(1, n)
                c[j-1] += 1
                n -= j
            assert sum(j*x for j, x in zip(sizes, c)) == d
            return c

        r, v = honest(), honest()
        correction = [0]*d+[rng.randint(-20, 20) for _ in range(4)]
        target = [x+y for x, y in zip(r, correction)]
        defect = norm([x-y for x, y in zip(v, target)]) - norm(correction)
        assert defect == norm([x-y for x, y in zip(v, r)])
        assert defect == 0 if v == r else defect >= 2
    # Orders of q modulo q^m-1 used by the two auxiliary irreducibles.
    for q, m in product([2, 3, 4, 5, 7, 8, 9, 11, 13, 25], range(3, 35)):
        assert next(i for i in range(1, m+1) if pow(q, i, q**m-1) == 1) == m


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Do not run with python -O. Checks use assert.")
    cases = {"C1": [(0,)], "C2": group(2, [(1, 0)]),
             "C6": group(6, [(1, 2, 3, 4, 5, 0)]),
             "S3": list(permutations(range(3))),
             "D8": group(4, [(1, 2, 3, 0), (0, 3, 2, 1)]),
             "A4": [x for x in permutations(range(4)) if even(x)],
             "S4": list(permutations(range(4))),
             "A5": [x for x in permutations(range(5)) if even(x)]}
    for name, G in cases.items():
        print(name, "subgroups/classes/induced rows:", test_cyclic_induction(G))
    print("ordered nonzero differences:", sum(test_tags(k) for k in [2, 3, 5, 7, 25, 61]))
    print("loss trials 5000, strict:", test_loss(5000))
    test_square(10000)
    print("10000 square identities, 320 auxiliary degrees: OK")

