"""Finite combinatorial checks of L231, L236, L239. No sheaf computations."""
from itertools import combinations, permutations, product
from verify_even_flag import graph_matrices


def allowed_involutions(signs):
    left = [i for i,c in enumerate(signs) if c == 0]
    right = [i for i,c in enumerate(signs) if c == 1]
    for r in range(min(len(left),len(right))+1):
        for lx in combinations(left,r):
            for rx in permutations(right,r):
                w = list(range(len(signs)))
                for a,b in zip(lx,rx):
                    w[a],w[b] = b,a
                yield tuple(w)


def swap(w,i):
    a,b = w[i],w[i+1]
    x = list(w)
    if {a,b} == {i,i+1}:
        x[i],x[i+1] = b,a
    else:
        x[i],x[i+1] = b,a
        x = [v+(v==i)-(v==i+1) for v in x]
    return tuple(x)


def permute(w,signs,target):
    cur = list(signs)
    for j,s in enumerate(target):
        last = cur.index(s,j)
        for i in range(last-1,j-1,-1):
            assert cur[i] != cur[i+1]
            old = w
            w = swap(w,i)
            assert swap(w,i)==old
            cur[i],cur[i+1] = cur[i+1],cur[i]
            assert all(w[v]==v or cur[v]!=cur[w[v]] for v in range(len(w)))
    assert cur==list(target)
    return w


def elimination(w,signs):
    return any(signs[i]==signs[i+1] and w[i]<w[i+1] and w[i:i+2]!=(i,i+1)
               for i in range(len(w)-1))


def orth(n):
    p=(n+1)//2
    q=n-p
    target=(0,)*p+(1,)*q
    tests=surv=0
    for chosen in combinations(range(n),q):
        s=tuple(int(i in chosen) for i in range(n))
        if n>=10 and s not in (target,tuple(i%2 for i in range(n))):
            continue
        live=[]
        ordered=set()
        for w in allowed_involutions(s):
            tests += 1
            a=permute(w,s,target)
            assert a not in ordered
            ordered.add(a)
            if elimination(a,target):
                continue
            assert not elimination(w,s)
            k=sum(i!=v for i,v in enumerate(a))//2
            assert all(a[i]==(n-1-i if min(i,n-1-i)<k else i) for i in range(n))
            t=(0,)*k+(1,)*(q-k)+(0,)*(p-k)+(1,)*k
            assert permute(a,target,t)==tuple(reversed(range(n)))
            live.append(w)
        assert len(live)==q+1
        surv+=len(live)
    print('Orthogonal',n,tests,surv)


def sympl(n):
    tests=surv=0
    out={}
    for m in graph_matrices(n):
        edges=[(i,j) for i in range(n) for j in range(i+1,n) if m[i][j]]
        for s in product((0,1),repeat=n):
            if any(s[i]!=s[j] for i,j in edges):
                continue
            tests+=1
            p=sorted(range(n),key=lambda i:s[i])
            r=[max(j for j in range(n) if m[i][p[j]]) for i in p]
            if any(s[p[i]]==s[p[i+1]] and r[i]<=r[i+1] for i in range(n-1)):
                continue
            rr=[max(j for j in range(n) if m[i][j]) for i in range(n)]
            assert not any(s[i]==s[i+1] and rr[i]<=rr[i+1] for i in range(n-1))
            assert all(m[rr[i]][i]==2 and rr[rr[i]]==i for i in range(n))
            assert s not in out
            out[s]=rr
            surv+=1
    assert surv==2**n
    print('Symplectic',n,tests,surv)
def special(n):
    for d in range(1,17):
        for a in range(d):
            candidates=[tuple(j for j in range(n) if (a+j-i)%d==0) for i in range(n)]
            available=(sorted(i%d for i in range(n)) ==
                       sorted((i-a)%d for i in range(n)))
            assert available==(a==0 or n%d==0)
            if not available:
                continue
            w=[v[i//d] for i,v in enumerate(candidates)]
            assert sorted(w)==list(range(n))
            for i in range(n):
                assert (a+w[i]-i)%d==0
                if i>=d:
                    assert w[i-d]<w[i]
    print('Special linear',n,'all residue pairs through d=16')


if __name__=='__main__':
    for n in range(1,13):
        if n<=11:
            orth(n)
        if n<=8:
            sympl(n)
        special(n)
