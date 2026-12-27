"""Elementary root checks for L360--364. Standard Bourbaki E diagrams."""
from collections import deque
from itertools import combinations

def verify(n,label):
    nodes=range(1,n+1)
    E=[(1,3),(2,4)]+[(i,i+1) for i in range(3,n)]
    neighbors={i:[j for j in nodes if (i,j) in E or (j,i) in E] for i in nodes}
    def coroot(a,i): return 2*a[i-1]-sum(a[j-1] for j in neighbors[i])
    def dot(a,b):return sum(a[i-1]*coroot(b,i) for i in nodes)
    roots={(1,)+(0,)*(n-1)}
    queue=deque(roots)
    while queue:
        a=queue.popleft()
        for i in nodes:
            b=list(a); b[i-1]-=coroot(a,i); b=tuple(b)
            if b not in roots:roots.add(b); queue.append(b)
    assert len(roots)=={7:126,8:240}[n]
    R={a for a in roots if min(a)>=0 and all(not coroot(a,int(i)) for i in label)}
    indec=sorted({a for a in R if not any(tuple(i-j for i,j in zip(a,b)) in R for b in R)})
    edges=[(i+1,j+1) for i,j in combinations(range(len(indec)),2) if dot(indec[i],indec[j])]
    print(n,label,len(R),[''.join(map(str,a)) for a in indec],edges)
for n,I in [(7,"1257"),(8,"23457"),(7,"257"),(8,"2345"),(8,"1")]:verify(n,I)
