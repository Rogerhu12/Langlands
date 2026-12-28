#!/usr/bin/env python3
"""Exact checks for the E and F root lists in Volume I, chapter 91.
Run with Python 3.9+ and no third-party packages. Nodes in print start at 1.
The routine does no enumeration of automorphic or local Langlands parameters.
"""
from collections import Counter, deque, defaultdict
from functools import lru_cache
from itertools import combinations

SUPPORTS = {
    6: "13:100000 146:011210 15:011221 2:122321 345:112221 36:112210 56:000001",
    7: "1:2234321 24:0100000 25:1123321 27:1223210 34:1224321 357:1122111 36:1122100 456:0000100 457:0000111 67:0000001",
    8: "12:13354321 13:10000000 146:01121000 17:01122221 23:22454321 24:01000000 26:11233321 27:12232100 347:11222221 35:12244321 36:11221000 45:23464321 56:23465321 67:23465421 8:23465432",
}
INNER={6:'1356',7:'257',8:None}
def lab(indices):
    return ''.join(str(i+1) for i in indices)
def pair(x,y):
    return sum(a*b for a,b in zip(x,y))
def times(m,x):
    return tuple(pair(row,x) for row in m)
def eye(n):
    return tuple(tuple(int(i==j) for i in range(n)) for j in range(n))
def subsets(U,k):
    return map(frozenset,combinations(sorted(U),k))
def strings(x):
    return tuple(map(int,x))

class E:
    def __init__(self,n):
        self.n=n
        self.U=frozenset(range(n))
        self.I=eye(n)
        edges={(1,3),(2,4)}|{(j,j+1) for j in range(3,n)}
        self.C=tuple(tuple(2 if i==j else -int((min(i,j),max(i,j)) in edges)
                    for j in range(1,n+1)) for i in range(1,n+1))
        roots=set(self.I)
        todo=list(roots)
        while todo:
            x=todo.pop()
            for i,y in enumerate(times(self.C,x)):
                a=list(x)
                a[i]-=y
                t=tuple(a)
                if t not in roots:
                    todo.append(t)
                    roots.add(t)
        if len(roots)!={6:72,7:126,8:240}[n]:
            raise ArithmeticError(n)
        self.roots=frozenset(roots)
        self.weights={v:times(self.C,v) for v in self.roots}
        assert all(pair(v,w)==2 for v,w in self.weights.items())

    def support(self):
        certs=[]
        for row in SUPPORTS[self.n].split():
            key,v=row.split(':')
            v=strings(v)
            assert v in self.roots
            jj=frozenset(i for i,x in enumerate(self.weights[v]) if x)
            assert lab(sorted(jj))==key
            certs.append(jj)
        all_supports={frozenset(i for i,x in enumerate(w) if x)
                      for w in self.weights.values()}
        assert set(certs)=={s for s in all_supports if not any(t<s for t in all_supports)}
        assert all(any(t<=s for t in certs) for s in subsets(self.U,3))
        survivors=[]
        for d in range(1,self.n+1):
            for J in subsets(self.U,d):
                I=self.U-J
                perpendicular=any(all(w[i]==0 for i in I) for w in self.weights.values())
                assert perpendicular==any(t<=J for t in certs)
                if not perpendicular:
                    assert d<=2
                    survivors.append(I)
        return survivors

    @lru_cache(None)
    def longest(self,I):
        # Columns are images of the simple roots. Multiply on the right.
        columns=self.I
        for step in range(len(self.roots)//2+1):
            i=next((i for i in sorted(I) if max(columns[i])>0),None)
            if i is None:
                return columns
            columns=tuple(tuple(a-self.C[i][j]*b for a,b in zip(col,columns[i]))
                          for j,col in enumerate(columns))
        raise ArithmeticError(I)
    def compose(self,u,v):
        rows=tuple(zip(*u))
        return tuple(times(rows,c) for c in v)
    @lru_cache(None)
    def arrows(self,I):
        return [self.compose(self.longest(I|{j}),self.longest(I)) for j in sorted(self.U-I)]
    def rel(self,I):
        todo=deque([(I,self.I)])
        seen={self.I}
        group=[]
        while todo:
            J,w=todo.popleft()
            if J==I:
                group.append(w)
            for a in self.arrows(J):
                t=self.compose(a,w)
                if t in seen:
                    continue
                seen.add(t)
                nxt=frozenset(self.I.index(t[i]) for i in I)
                assert len(nxt)==len(I)
                todo.append((nxt,t))
        return group

    def elliptic(self,I):
        other=sorted(self.U-I)
        assert 0<len(other)<=2
        group=self.rel(I)
        relative=Counter()
        for w in group:
            a=tuple(tuple(w[j][k] for k in other) for j in other)
            tr=sum(a[i][i] for i in range(len(a)))
            if len(a)==1:
                det=1-tr
            else:
                det=1-tr+(a[0][0]*a[1][1]-a[0][1]*a[1][0])
            if det==0:
                continue
            assert det>0
            p=w
            order=1
            while p!=self.I and order<=6:
                p=self.compose(p,w)
                order+=1
            assert order in (2,3,4,6)
            act=lab(self.I.index(w[i]) for i in sorted(I))
            relative[order,det,act]+=1
        return group,relative

    def grades(self,I):
        other=sorted(self.U-I)
        data=defaultdict(list)
        for v,w in self.weights.items():
            if min(v)<0:
                continue
            grade=tuple(v[i] for i in other)
            if max(grade)==0:
                continue
            top=all(tuple(a+b for a,b in zip(v,self.I[i])) not in self.roots for i in I)
            if top:
                assert all(w[i]>=0 for i in I)
                data[grade].append(''.join(str(i+1)*w[i] for i in sorted(I)) or '-')
            else:
                data[grade]
        assert all(len(v)==1 for v in data.values())
        return ', '.join(f"{''.join(map(str,g))}={d[0]}" for g,d in sorted(data.items()))

def check_e(n):
    e=E(n)
    good=e.support()
    results={}
    print('E'+str(n),'roots',len(e.roots),'proper subsets',2**n-1,'no perpendicular root',len(good))
    for I in sorted(good,key=lambda i:lab(sorted(i))):
        s=lab(sorted(I))
        outer=all(j in s for j in '2345')
        inner=INNER[n] is not None and set(INNER[n])<=set(s)
        if not (outer or inner):
            continue
        g,c=e.elliptic(I)
        results[s]=(outer,inner,bool(c))
        info=' '.join(f"{i}/{d}/{a}*{m}" for (i,d,a),m in sorted(c.items()))
        print(f"I={s} fork={int(outer)} charge={int(inner)} rel={len(g)} ell=[{info}]")
        print("  weights "+e.grades(I))
    return results

def check_f():
    # All entries use twice the simple root in the orthonormal realization.
    simple=[(0,2,-2,0),(0,0,2,-2),(0,0,0,2),(1,-1,-1,-1)]
    long=[tuple(int(i==j)+s*int(i==k) for i in range(4))
                   for j,k in combinations(range(4),2) for s in (-1,1)]
    assert len(long)==12
    exceptions=[]
    for a in range(4):
        for I in subsets(range(4),a):
            if any(all(pair(simple[i],x)==0 for i in I) for x in long):
                continue
            if len(I)>=2 and not {1,2}<=I:
                continue
            exceptions.append(lab(sorted(I)))
    assert exceptions==['123']
    print('F4 proper subsets 15; non-A or corank >=3 without perpendicular long root',exceptions)

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Checks require Python assertions.")
    check_f()
    all_e={n:check_e(n) for n in (6,7,8)}
    split={n:sorted(s for s,(f,h,r) in d.items() if f and r) for n,d in all_e.items()}
    charged={n:sorted(s for s,(f,h,r) in d.items() if h and r) for n,d in all_e.items()}
    print('Split non-A',split)
    print('Nonzero charge',charged)
    assert split=={6:['2345'],7:['123456','123457'],8:['1234568','1234578','2345678','234578']}
    assert charged=={6:['12356'],7:['123457','123567','12357','124567'],8:[]}
    print('All checks passed. Legend for ell: order / det(1-r) / images of I * count.')
