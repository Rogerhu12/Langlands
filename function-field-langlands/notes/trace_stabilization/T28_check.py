"""Class collisions under the auxiliary flag tests of T28. Python standard library."""
from itertools import permutations, product
from functools import lru_cache

@lru_cache(None)
def mul(a,b):
    return tuple(a[j] for j in b)
@lru_cache(None)
def inv(a):
    return tuple(a.index(i) for i in range(len(a)))
def conj(g,a):
    return mul(mul(g,a),inv(g))
def closure(n,X):
    q=[tuple(range(n))]
    seen=set(q)
    for a in q:
        for x in X:
            b=mul(a,x)
            if b not in seen:
                seen.add(b)
                q.append(b)
    return frozenset(seen)
def classes(S):
    todo=set(S)
    reps=[]
    while todo:
        a=todo.pop()
        orbit=frozenset(conj(g,a) for g in S)
        todo.difference_update(orbit)
        reps.append(orbit)
    return reps

def show(a):
    cs=[];todo=set(a)
    while todo:
        i=min(todo)
        orbit=[i]
        todo.remove(i)
        while a[i]!=orbit[0]:
            i=a[i]
            todo.remove(i)
            orbit.append(i)
        if len(orbit)>1:cs.append(''.join(str(j+1) for j in orbit))
    return '.'.join(cs) or '1'

def check(n):
    D=list(permutations(range(n)))
    # T22_check verifies all subgroups on at most 5 letters are two-generated.
    H={closure(n,(a,b)) for a in D for b in D}
    counts=[0,0,0]
    while H:
        A=H.pop()
        H.difference_update(frozenset(conj(g,a) for a in A) for g in D)
        S={s for s in D if all(conj(s,a)==a for a in A)}
        # Use only conjugacy in D and a second test when a in A has order 2.
        def signature(s):
            c=[min(conj(g,s) for g in D)]
            for a in sorted(A):
                if a==D[0] or mul(a,a)!=D[0]:continue
                T=[g for g in D if conj(g,a)==a]
                c.append(min(conj(g,u) for g in T for u in (s,mul(s,a))))
            return tuple(c)
        by={}
        for cl in classes(S):
            s=min(cl)
            key=signature(s)
            by.setdefault(key,[]).append(s)
        counts[0]+=1
        counts[1]+=len(classes(S))
        counts[2]+=len(by)
        for k,parts in by.items():
            if len(parts)==1:continue
            print(n,'A',sorted(map(show,A)),'S size',len(S),'fused',list(map(show,sorted(parts))))
            for s in parts:
                for t in parts:
                    Z=closure(n,(t,))
                    assert any(conj(g,s)==t and all(mul(conj(g,a),inv(a)) in Z for a in A) for g in D)
    print('n',n,'subgroups up to conjugacy, S classes, joint classes',counts)
if __name__=='__main__':
    for n in (3,4,5):check(n)


