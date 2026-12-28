"""Independent verification of the split exceptional Levi tables.
Enumerate lattice isometries on the orthogonal complement, without constructing
relative longest elements or reading any external enumeration."""
from collections import Counter
from itertools import product, permutations
from math import isqrt
from pathlib import Path
from sympy import Matrix, diag, eye, zeros, Rational
import json


def system(name):
    n = int(name[-1])
    C = 2*eye(n)
    links = [(k,k+1) for k in range(1,n)] if name=="F4" else [(1,3),(2,4)] + [(i,i+1) for i in range(3,n)]
    for i,j in links:
        C[i-1,j-1] = C[j-1,i-1] = -1
    if name == "F4":
        C[2,1] = -2
        B = diag(1,1,Rational(1,2),Rational(1,2))*C
    else:
        B = C
    assert B==B.T and B.det()>0
    roots = set()
    q = [tuple(eye(n)[:,i]) for i in range(n)]
    while q:
        a = q.pop()
        if a in roots:
            continue
        roots.add(a)
        for i,x in enumerate(C*Matrix(a)):
            if x:
                b=list(a)
                b[i]-=x
                q.append(tuple(b))
    assert len(roots)=={"F4":48,"E6":72,"E7":126,"E8":240}[name]
    return B,C,roots


def short_vectors(G,b):
    # Cauchy-Schwarz on each integer coordinate
    box=[isqrt(int(G.inv()[i,i]*b)) for i in range(G.rows)]
    for t in product(*(range(-m,m+1) for m in box)):
        v = Matrix(t)
        if v.dot(G*v)==b:
            yield v


def relatives(name,B,roots,I,J):
    n=B.rows
    d=len(J)
    assert d in (1,2)
    U=eye(n)[:,list(I)].row_join(B.inv()[:,list(J)])
    Uinv=U.inv()
    G=B.inv().extract(J,J)
    basis=eye(n)
    for pp in permutations(range(len(I))):
        if any(B[I[i],I[j]]!=B[I[pp[i]],I[pp[j]]] for i in range(len(I)) for j in range(i+1)):
            continue
        P=eye(len(I))[:,list(pp)]
        for vs in product(*(list(short_vectors(G,G[i,i])) for i in range(d))):
            H=Matrix.hstack(*vs)
            if H.T*G*H!=G or (H-eye(d)).det()==0:
                continue
            M=U*diag(P,H)*Uinv
            if not all(x.is_Integer for x in M):
                continue
            if name!="F4" and not all(x.is_Integer for x in (M-eye(n))*B.inv()):
                continue
            if not all(tuple(M*basis[:,i]) in roots for i in range(n)):
                continue
            o=next(j for j in range(1,13) if H**j==eye(d))
            assert M**o==eye(n)
            yield o, "".join(str(I[i]+1) for i in pp), [list(map(int,v)) for v in vs]


def classify(name):
    B,C,roots=system(name)
    n=B.rows
    indep="".join(str(i+1) for i in range(n))
    pos=[v for v in roots if min(v)>=0]
    cv={v:tuple(C*Matrix(v)) for v in pos}
    perp=[{i for i,t in enumerate(cv[v]) if t} for v in pos if Matrix(v).dot(B*Matrix(v))==2]
    nontriv=set()
    if name in ("E6","E7"):
        nontriv={i for i,x in enumerate(B.inv()[:,0 if name=="E6" else 6]) if not x.is_Integer}
        assert nontriv==({0,2,4,5} if name=="E6" else {1,4,6})
    counts=Counter()
    rows={}
    for mask in range((1<<n)-1):
        I=tuple(i for i in range(n) if (mask>>i)&1)
        J=tuple(i for i in range(n) if i not in I)
        label="".join(indep[i] for i in I)
        if any(s.isdisjoint(I) for s in perp):
            counts["long_perpendicular"]+=1
            continue
        assert len(J)<=2
        split = (name=='F4' and {1,2}<=set(I)) or {1,2,3,4}<=set(I)
        inner = bool(nontriv and nontriv<=set(I))
        if not split and not inner:
            counts["type_A_neutral"]+=1
            continue
        acts=list(relatives(name,B,roots,I,J))
        if not acts:
            counts["no_elliptic"]+=1
            continue
        assert len({str(a[2]) for a in acts})==len(acts)
        counts["residual"]+=1
        degrees={}
        for v in pos:
            deg=tuple(int(v[j]) for j in J)
            if not any(deg):
                continue
            e=degrees.setdefault(str(deg),[0,[]])
            e[0]+=1
            if all(tuple(x+int(i==j) for j,x in enumerate(v)) not in roots for i in I):
                e[1].append([int(cv[v][i]) for i in I])
        rows[label]=dict(split=split,inner=inner,actions=sorted(acts),degrees=degrees)
    print(name,dict(counts))
    for key,r in rows.items():
        print(" ",key, "S"*int(r["split"])+"I"*int(r["inner"]), Counter(x[0] for x in r["actions"]), [e[0] for k,e in sorted(r["degrees"].items())])
    return dict(counts=dict(counts),rows=rows)


if __name__=="__main__":
    D={t:classify(t) for t in ("F4","E6","E7","E8")}
    split={t+":"+i for t,r in D.items() for i,x in r["rows"].items() if x["split"]}
    inner={t+":"+i for t,r in D.items() for i,x in r["rows"].items() if x["inner"]}
    assert split==set("F4:123 E6:2345 E7:123456 E7:123457 E8:1234568 E8:1234578 E8:2345678 E8:234578".split())
    assert inner==set("E6:12356 E7:123457 E7:123567 E7:124567 E7:12357".split())
    assert [e[0] for k,e in sorted(D["E8"]["rows"]["1234578"]["degrees"].items())]==[48,30,16,3]
    Path(__file__).with_suffix(".json").write_text(json.dumps(D,indent=2),encoding="utf-8")
