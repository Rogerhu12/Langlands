"""Sections 56 and 57. Integer checks, in twice the Euclidean coordinates for E7."""
from fractions import Fraction as Q
from itertools import combinations, product
from collections import Counter, defaultdict

def ip(x,y):
    return sum(a*b for a,b in zip(x,y))
def unit(n,i):
    return tuple(int(j==i) for j in range(n))
def add(x,y):
    return tuple(a+b for a,b in zip(x,y))
def scale(k,x):
    return tuple(k*a for a in x)

def check_affine(n,perm,expected):
    C=[[2*int(i==j) for j in range(n)] for i in range(n)]
    for i,j in [(0,2),(1,3)]+[(i,i+1) for i in range(2,n-1)]:
        C[i][j]=C[j][i]=-1
    def pair(x,y):
        return ip([ip(row,y) for row in C],x)
    roots=set()
    base=[unit(n,j) for j in range(n)]
    pending=base.copy()
    while pending:
        v=pending.pop()
        if v in roots:
            continue
        roots.add(v)
        for u in base:
            pending.append(add(v,scale(-pair(u,v),u)))
    assert len(roots)=={6:72,7:126}[n]
    highest=max(roots,key=sum)
    assert all(sum(v)<sum(highest) for v in roots if v!=highest)
    aff=[scale(-1,highest)]+base
    assert all(pair(a,b)==pair(aff[perm[i]],aff[perm[j]])
               for i,a in enumerate(aff) for j,b in enumerate(aff))
    edges={i:{j for j in range(n+1) if pair(aff[i],aff[j])==-1} for i in range(n+1)}
    def label(comp):
        ranks=[len(edges[i]&comp) for i in comp]
        if max(ranks)<=2: return 'A'+str(len(comp))
        assert ranks.count(3)==1
        t=next(i for i in comp if len(edges[i]&comp)==3)
        arms=[]
        for j in edges[t]&comp:
            prev,k=t,1
            while (edges[j]&comp)-{prev}:
                prev,j=j,next(iter((edges[j]&comp)-{prev}))
                k+=1
            arms.append(k)
        return {(1,1,1):'D4',(1,2,2):'E6'}[tuple(sorted(arms))]
    covered=set()
    for orbit,target in expected.items():
        o={orbit[0]}
        while o!={perm[v] for v in o}:
            o|={perm[v] for v in o}
        assert o==set(orbit)
        covered|=o
        remain=set(edges)-o
        types=[]
        while remain:
            comp={min(remain)}
            while any(edges[v]&(remain-comp) for v in comp):
                comp|=set().union(*(edges[v]&remain for v in comp))
            types.append(label(comp))
            remain-=comp
        assert sorted(types)==sorted(target.split())
        print('E'+str(n),orbit,sorted(types))
    assert covered==set(edges)

check_affine(7,[7,6,2,5,4,3,1,0],{(0,7):'E6',(1,6):'D4 A1 A1',
                              (3,5):'A2 A2 A2',(2,):'A7',(4,):'A3 A3 A1'})
check_affine(6,[1,6,3,5,4,2,0],{(0,1,6):'D4',(2,3,5):'A1 A1 A1 A1',(4,):'A2 A2 A2'})

R=set()
for i,j in combinations(range(8),2):
    for a,b in product((-2,2),repeat=2):
        R.add(add(scale(a,unit(8,i)),scale(b,unit(8,j))))
R.update(t for t in product((-1,1),repeat=8) if sum(t)%4==0)
assert len(R)==240
R={v for v in R if v[6]==v[7]}
u=(0,0,0,0,2,0,1,1)
assert len(R)==126 and ip(u,u)==6 and {ip(u,v) for v in R}=={-4,0,4}
A={v for v in R if ip(u,v)==0}
assert len(A)==72
fixed=lambda v:v[:4]
f4=Counter(fixed(v) for v in A)
assert Counter((ip(q,q),m) for q,m in f4.items())=={(8,1):24,(4,2):24}
for q,n in f4.items():
    if n==2:
        a,b=[r for r in A if fixed(r)==q]
        assert ip(a,b)==0 and a[4:]==tuple(-z for z in b[4:])
walls=defaultdict(set)
for r in R:
    walls[fixed(r)].add(Q(ip(u,r),8)%1)
for q,m in walls.items():
    assert m=={8:{Q(0)},4:{Q(0),Q(1,2)},0:{Q(1,2)}}[ip(q,q)]
assert set(walls)==set(f4)|{(0,)*4}
print('E7 slice, projected squared lengths x4 and offsets',
      Counter((ip(q,q),tuple(sorted(a))) for q,a in walls.items()))
weights=set()
todo=[u]
while todo:
    v=todo.pop()
    if v in weights: continue
    weights.add(v)
    for r in R:
        m=ip(r,v)
        assert m in {-4,0,4}
        if m: todo.append(add(v,scale(-m//4,r)))
assert len(weights)==56
for v,w in combinations(weights,2):
    if ip(v,w)==-6: continue
    assert abs(ip(v,w))==2
    assert add(v,scale(-ip(v,w)//2,w)) in R
print('E7 minuscule weights',len(weights),'axes',len(weights)//2)
