"""Exact root and weight checks for R41. No external dependencies."""
from collections import Counter
from itertools import product, combinations


def e8_twice():
    for i,j in combinations(range(8),2):
        for a,b in product((-2,2),repeat=2):
            v=[0]*8
            v[i],v[j]=a,b
            yield tuple(v)
    for v in product((-1,1),repeat=8):
        if v.count(-1)%2==0:
            yield v


def weight(r,h):
    val=sum(a*b for a,b in zip(r,h))
    assert val%2==0
    return val//2


def main():
    roots=list(e8_twice())
    assert len(set(roots))==len(roots)==240
    hA=(2,0,0,0,0,0,0,0)
    hD=(0,0,12,10,8,6,4,2)
    k=[r for r in roots if weight(r,hD)==0]
    assert len(k)==4
    assert all(abs(weight(r,hA))==2 for r in k)
    J=[r for r in k if weight(r,hA)==2]
    print('Twice the two resonant roots',J)
    assert tuple((J[0][i]+J[1][i])//2 for i in range(8))==hA
    # For an sl2-module, the trivial multiplicity is dim V[0] - dim V[2].
    adj=Counter((weight(r,hA),weight(r,hD)) for r in roots)
    adj[0,0]+=8
    invariants={a:adj[a,0]-adj[a,2] for a in range(-2,3)}
    assert invariants=={-2:1,-1:0,0:1,1:0,2:1}
    print('Weights on invariants for the arithmetic SL2',invariants)
    spin=Counter({j:mult for (i,j),mult in adj.items() if i==-1})
    highest={j:spin[j]-spin[j+2] for j in range(max(spin),-1,-1) if spin[j]!=spin[j+2]}
    assert sum((j+1)*r for j,r in highest.items())==sum(spin.values())==64
    assert all(j%2 for j in highest)
    print('Highest weights of the arithmetic SL2 on l[-1]',highest)
    par=2*64-4*sum(highest.values())
    assert par%2==0
    print('Parabolic H^1 dimension',par)
    assert not any(weight(r,hA)==weight(r,hD)==0 for r in roots)
    print('At a bad point: roots of the semisimple centralizer',
          sum(1 for r in roots if weight(r,hA)+weight(r,hD)==0))
    print('At a bad point: dimension of the resonance space',
          sum(1 for r in roots if weight(r,hA)+weight(r,hD)==-2))
    print('All checks passed.')


if __name__=='__main__':
    main()
