"""Enumerate all highest weights with dimension at most 248, using doubled Euclidean weights."""
from fractions import Fraction
from math import prod
from itertools import combinations

def small_reps(tp, n, bound):
    weights = [[2*int(i <= j) for i in range(n)] for j in range(n-1 if tp=='B' else n-2)]
    if tp=='D':
        weights.append([1]*(n-1)+[-1])
    weights.append([1]*n)
    rho = [sum(v) for v in zip(*weights)]
    def data(a):
        h = [sum(e * f for e, f in zip(a, v)) for v in zip(*weights)]
        x = [e + f for e,f in zip(h, rho)]
        dim = prod(Fraction(x[i]**2 - x[j]**2, rho[i]**2 - rho[j]**2)
                   for i,j in combinations(range(n),2))
        if tp == 'B':
            dim *= prod(Fraction(e,f) for e,f in zip(x,rho))
        assert dim.denominator == 1
        cas = Fraction(sum(b*b - a*a for a,b in zip(rho,x)),4)
        index = dim * cas / (n * (2*n+(1 if tp=='B' else -1)))
        return (int(dim),index)
    def run(prefix):
        k = len(prefix)
        if k == n:
            yield tuple(prefix), data(prefix)
        else:
            value = 0
            while data(prefix+[value]+[0]*(n-1-k))[0] <= bound:
                yield from run(prefix+[value])
                value += 1
    return sorted(run([]), key=lambda p:p[1])

for tp,n in [('D',5),('B',7)]:
    print(tp,n)
    for a,(d,i) in small_reps(tp,n,248):
        print(a,d,i)

