"""B52. Exhaust all nonempty proper Levi subsets of E6, E7 of corank >= 2.
Standard Python only. No order counts, conjugacy classification or precomputed
Weyl-group orbits are used. All operations, including inversion, are integral.
"""
from collections import Counter
from itertools import combinations
from math import gcd

def adj_det(M):
    """Fraction-free Gauss-Jordan with pivoting. Return (adj(M), det(M))."""
    n = len(M)
    a = [list(row)+[int(i==j) for j in range(n)] for i,row in enumerate(M)]
    s, p = 1, 1
    for i in range(n):
        if a[i][i]==0:
            k = next((j for j in range(i+1,n) if a[j][i]),None)
            if k is None:
                return None,0
            a[i],a[k] = a[k],a[i]
            s=-s
        b=a[i]
        t=b[i]
        for j,r in enumerate(a):
            if j==i: continue
            y=r[i]
            # Sylvester's determinant identity gives divisibility by p
            a[j] = [(t*x-y*z)//p for x,z in zip(r,b)]
        p=t
    return tuple(tuple(s*x for x in r[n:]) for r in a),s*p

def dot(u,v):
    return sum(x*y for x,y in zip(u,v))

def orbit(x,A):
    S={x}
    Q=[x]
    for r in Q:
        for i,a in enumerate(A):
            if r[i]:
                y=tuple(x-r[i]*z for x,z in zip(r,a))
                if y not in S:
                    S.add(y); Q.append(y)
    return S

def columns(J,B,orbits):
    """Weyl images in the weight basis dual to the omitted coroots."""
    n=len(B)
    d=len(J)
    I=[i for i in range(n) if i not in J]
    sets=[]
    for j in J:
        S = [tuple(y[i] for i in J) for y in orbits[j] if all(y[i]==0 for i in I)]
        sets.append([(v,tuple(sum(B[a][b]*v[k] for k,b in enumerate(J)) for a in J)) for v in S])
    maps={}
    x=[None]*d
    def rec(todo):
        if not todo:
            yield tuple(x)
            return
        key=min(todo,key=lambda i: len(todo[i]))
        for a in todo[key]:
            y,l=sets[key][a]
            sub={}
            for j,S in todo.items():
                if j==key:continue
                cache=(key,a,j)
                if cache not in maps:
                    bij=B[J[key]][J[j]]
                    maps[cache]=frozenset(i for i,(v,_) in enumerate(sets[j]) if dot(l,v)==bij)
                T=S & maps[cache]
                if not T: break
                sub[j]=T
            else:
                x[key]=y
                yield from rec(sub)
    yield from rec({i:frozenset(range(len(S))) for i,S in enumerate(sets)})

def check_rank(n,details=False):
    e=9-n
    A=[[2*int(i==j) for j in range(n)] for i in range(n)]
    for a,b in [(1,3),(2,4)]+[(k,k+1) for k in range(3,n)]:
        A[a-1][b-1]=A[b-1][a-1]=-1
    B,det=adj_det(A)
    assert det==e
    z=B[0 if n==6 else 6]
    R=orbit(tuple(A[0]),A)
    assert len(R)=={6:72,7:126}[n]
    orbits=[orbit(tuple(int(i==j) for j in range(n)),A) for i in range(n)]
    results=Counter()
    checks=Counter()
    bad=[]
    for d in range(2,n):
        for J in combinations(range(n),d):
            I=[j for j in range(n) if j not in J]
            # Include one representative per pair ±root perpendicular to I
            roots=[tuple(r[j] for j in J) for r in R if all(r[i]==0 for i in I) and r>tuple(-a for a in r)]
            zJ=tuple(z[j]%e for j in J)
            ell=Counter(); total=0
            for w in columns(J,B,orbits):
                total+=1
                D=tuple(tuple(int(i==j)-y[i] for j,y in enumerate(w)) for i in range(d))
                adj,m=adj_det(D)
                if not m:continue
                assert m>0
                for r in roots:
                    x=tuple(dot(u,r) for u in adj)
                    if any(c%m for c in x):continue
                    if dot(zJ,x)%(m*e)==0:break
                else:
                    ell[m]+=1
            key=tuple(sorted(ell))
            results[key]+=1
            checks[d]+=total
            label=''.join(str(i+1) for i in I)
            if len(key)>1 and max(key)>{6:3,7:4}[n]*min(key):
                assert n==7 and len(I)==2 and A[I[0]][I[1]]==-1 and key==(6,32)
                assert len(roots)==15
                bad.append(label)
            if details:print(n,label,total,dict(sorted(ell.items())),flush=True)
    print("Rank",n,"column tuples by d",dict(checks),"exceptional pairs",bad)
    for x,k in sorted(results.items()):print("  ",x,k)
    return results,checks,bad

if __name__=="__main__":
    import sys
    for n in (6,7):
        check_rank(n,details="-v" in sys.argv)
