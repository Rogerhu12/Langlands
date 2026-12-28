"""Relative Weyl necessary conditions for a fixed nonzero commutator.
The original R296 script is loaded read-only and is not run as __main__.
Coordinates in character lattices are evaluations on the simple coroots.
"""
from collections import Counter
from pathlib import Path
from runpy import run_path
import sys
import numpy as np
import sympy as sp

sys.dont_write_bytecode = True
path = Path(__file__).resolve().parents[2] / "notes" / "root" / "R296-relative-determinants.py"
base = run_path(str(path))

def inspect(state):
    name, Istr, I, J, gens, R, A = state
    r = len(J)
    p = int(sp.Matrix(A).det())
    # A z == 0 mod p, the class of a central generator in the coroot torus.
    adj = np.array(sp.Matrix(A).adjugate(),dtype=np.int64)
    z = next((a % p for a in adj.T if np.any(a % p)))
    assert not np.any(A @ z % p)
    z = z[list(J)]
    assert all(sum(a*b for a,b in zip(d,z)) % p == 0 for d in R)
    size, classes = base["group_and_classes"](r, [g[np.ix_(J,J)].T.copy() for g in gens])
    allowed = (2,4,6) if p == 2 else (3,6)
    counts = Counter()
    for w, mult in classes:
        g = sp.Matrix(w)
        if not any(g**n == sp.eye(r) for n in allowed):
            continue
        m = sp.eye(r)-g
        d = int(m.det())
        if not d:
            continue
        # beta in (1-q^*) X^*(T/Z) iff the solution is integral and kills z.
        if R:
            sol = m.inv()*sp.Matrix(R).T
            if any(all(t.is_Integer for t in sol[:,j]) and
                   sum(t*a for t,a in zip(sol[:,j],z)) % p == 0
                   for j in range(len(R))):
                continue
        counts[d] += mult
    return name,Istr, r, int(any(z)),size,len(R),dict(sorted(counts.items()))

if __name__ == '__main__':
    for name in ('E6','E7'):
        for state in base["lattices"](name):
            print(*inspect(state),flush=True)
