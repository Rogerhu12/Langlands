"""Exact finite checks for the cyclic Dieudonne lattice in RM-Probes.
Run with Python 3 and SymPy. No input files or network access are needed.
Only the displayed algebra and example are tested here.
"""
from itertools import product
import sympy as s

t, a, r = s.symbols("T a r")
eye = s.eye(2)
j = s.Matrix([[0, 1], [-1, 0]])
primes = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)

def cc(p, x):
    return s.Matrix([[0, -p], [1, x]])

def cycle(matrices):
    result = s.zeros(2 * len(matrices))
    for i, x in enumerate(matrices):
        k = (i + 1) % len(matrices)
        result[2*k:2*k+2, 2*i:2*i+2] = x
    return result

def reduced(expr, p):
    return s.rem(s.expand(expr), r*r - p, r)

def matrix_zero(m, p):
    assert all(reduced(z, p) == 0 for z in m)

def test_distinct(p, n):
    b = cc(p, 1)**(n-1)
    assert b[1, 1] % p == 1
    x = (a - b[0, 1] + p*b[1, 0]) / b[1, 1]
    assert all(v.q % p for v in s.Poly(x, a).all_coeffs())
    c = cc(p, x)
    assert c[1, 0] == 1 and c.det() == p
    assert c.T * j * c == p*j
    z = b*c
    assert s.expand(z.trace() - a) == 0
    assert s.expand(z.det() - p**n) == 0
    if n <= 6:
        mat = cycle([c]+[cc(p, 1)]*(n-1))
        q = mat.charpoly(t).as_expr()
        assert s.expand(q - (t**(2*n) - a*t**n + p**n)) == 0
        jj = s.diag(*([j]*n))
        assert mat.T * jj * mat == p*jj

def test_double(p, n, sign):
    c = cc(p, 0)
    if n % 2:
        x, y = c, cc(p, r)
        z = s.Matrix([[-r, 0], [-1, -r]])
        sequence = [x, y, z] + [c, -c]*((n-3)//2)
        root = sign * p**(n//2) * r
    else:
        sequence = [c, -c] * (n//2)
        root = sign * p**(n//2)
    sequence[-1] *= sign
    result = eye
    for b in sequence:
        assert b[1, 0] in (1, -1)
        matrix_zero(b.T*j*b - p*j, p)
        result = b*result
    matrix_zero(result-root*eye, p)
    if n <= 5:
        f = cycle(sequence)
        matrix_zero(f**n - root*s.eye(2*n), p)
        assert reduced(f.charpoly(t).as_expr() - (t**n-root)**2, p) == 0

def test_smallest_odd_example():
    # Restrict scalars Z[sqrt(2)] to Z via the basis (1,sqrt(2)).
    g = cycle([cc(2, 0), cc(2, r), s.Matrix([[-r, 0], [-1, -r]])])
    matrix = s.zeros(12)
    mult_r = s.Matrix([[0, 2], [1, 0]])
    for i, k in product(range(6), repeat=2):
        z = g[i, k]
        matrix[2*i:2*i+2, 2*k:2*k+2] = z.subs(r,0)*eye+z.coeff(r)*mult_r
    assert matrix.charpoly(t).as_expr() == s.expand((t**6-8)**2)
    assert matrix**3 == 2*s.diag(*([mult_r]*6))
    # Trace form with b = 1/(2 sqrt(2)) from the inverse different.
    b = s.Matrix([[0, 1], [1, 0]])
    form = s.kronecker_product(s.diag(j, j, j), b)
    assert form.det() == 1 and matrix.T*form*matrix == 2*form
    from sympy.matrices.normalforms import smith_normal_form
    smith = smith_normal_form(matrix, domain=s.ZZ)
    assert sorted(abs(z) for z in smith.diagonal()) == [1]*6+[2]*6

if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without Python's -O flag.")
    for p, n in product(primes, range(1, 17)):
        test_distinct(p, n)
        if n >= 2:
            for sign in (-1, 1):
                test_double(p, n, sign)
    test_smallest_odd_example()
    print("OK: 192 distinct-root cases, 360 double-root cases, p=2 integral rank-12 example.")

