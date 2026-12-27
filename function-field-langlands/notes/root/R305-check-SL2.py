"""Exact tests for R305. No external packages.
Representations are signed permutations with the indicated axes. A cocycle
test is specified by a central extension with two elements per fibre.
The trace of each normalizer coset is computed by counting signed orbits
of primitive central class sums, independently of the inversion formula.
"""
from itertools import product, permutations
from functools import lru_cache

def psi(n):
    p, r = 2, n
    while p*p <= n:
        if n%p==0:
            r=r//p*(p+1)
            while n%p==0:n//=p
        p+=1
    if n>1:r=r//n*(n+1)
    return r

def psi_from_powers(g, vectors):
    # Koszul-free exact multiplicities via dim Fix(g^d | F).
    order=1; h=g; e=tuple(range(1,len(g)+1))
    while h!=e:order+=1;h=mul(h,g)
    m={}
    for d in range(1,order+1):
        if order%d:continue
        p=e
        for i in range(d):p=mul(p,g)
        # since F is g-invariant, it has a signed basis permuted by g
        basis={v:i+1 for i,v in enumerate(vectors)}
        basis.update({tuple(-a for a in v):-i-1 for i,v in enumerate(vectors)})
        a=tuple(basis[apply(p,v)] for v in vectors)
        m[d]=len(fix(a))-sum(z for i,z in m.items() if d%i==0)
        assert m[d]>=0
    return sum(psi(i)*z for i,z in m.items())

def sg(i):return 1 if i>0 else -1
def mul(a,b):return tuple(sg(x)*a[abs(x)-1] for x in b)
def apply(a,v):
    o=[0]*len(a)
    for i,j in enumerate(a):o[abs(j)-1]=sg(j)*v[i]
    return tuple(o)
@lru_cache(None)
def fix(g):
    n=len(g); seen=set();vv=[]
    for i in range(n):
        if i in seen:continue
        v=[0]*n; j=i+1
        while abs(j)-1 not in seen:
            seen.add(abs(j)-1);v[abs(j)-1]=sg(j);j=sg(j)*g[abs(j)-1]
        if j==i+1:vv.append(tuple(v))
    return tuple(vv)
def stable(g,F):
    basis=set(F)|{tuple(-a for a in v) for v in F}
    return all(apply(g,v) in basis for v in F)
def pt(g,F):return all(apply(g,v)==v for v in F)
def signbits(g):return sum((1<<i) for i,x in enumerate(g) if x<0)
def parity(g):
    return sum(abs(x)>abs(y) for i,x in enumerate(g) for y in g[i+1:])%2
def chars(g):return signbits(g).bit_count()%2, parity(g)
def test(A,kind):
    A=frozenset(A);e=tuple(range(1,len(next(iter(A)))+1))
    @lru_cache(None)
    def inv(x):return next(y for y in A if mul(x,y)==e)
    @lru_cache(None)
    def coc(x,y):
        # signed permutation lift in Cl_n semidirect S_n; coordinate
        # generators anticommute and square to one. Order the generators.
        if kind=='vector':
            a,b=signbits(x),signbits(y)
            return (-1)**sum((a>>i&1)*(b&((1<<i)-1)).bit_count() for i in range(len(x)))
        if kind=='mixed':return (-1)**(chars(x)[0]*chars(y)[1])
        if kind=='clifford':
            left=[i for i,a in enumerate(x) if a<0]
            right=[j for j,a in enumerate(y) if a<0]
            perm=[abs(inv(y)[i])-1 for i in left]+right
            return (-1)**sum(a>b for k,a in enumerate(perm) for b in perm[k+1:])
        return 1
    @lru_cache(None)
    def conj(y,x):
        z=mul(mul(y,x),inv(y))
        return z,coc(y,x)*coc(z,y)
    Flist=sorted(set(fix(x) for x in A if fix(x)),key=len,reverse=True)
    def centers(H):
        unseen=set(H);cs=[]
        while unseen:
            x=min(unseen)
            o=set(conj(g,x) for g in H); d=dict(o);unseen-=set(d)
            if len(d)==len(o):cs.append((x,d))
        return cs
    recovered=0; table={}; cnt=0
    for F in Flist:
        H=frozenset(x for x in A if pt(x,F));cs=centers(H)
        normal={x for x in A if stable(x,F)}
        while normal:
            y=min(normal);b=frozenset(mul(y,x) for x in H)
            assert b<=normal
            normal-=b
            tr=0
            for x,d in cs:
                z,u=conj(y,x)
                if z in d:tr+=u*d[z]
            assert tr>=0
            count=tr*len(H)
            for (F1,b1),v in table.items():
                if len(F1)>len(F) and b1<=b:
                    # V^x contains F iff each vector in F is fixed by x.
                    if pt(reps[F1],F):count-=v
            w=psi_from_powers(y,F)
            table[F,b]=count
            if count:recovered+=w*count
            cnt+=1
    exact=len(centers(A));target=len(A)*len(e)*exact
    assert recovered==target,(kind,len(A),exact,target,recovered)
    conj.cache_clear();coc.cache_clear();inv.cache_clear()
    return exact,cnt
runs=[]
for n in (1,2,3,4):
    A=[tuple(i*s for i,s in zip(p,sign)) for p in permutations(range(1,n+1)) for sign in product((1,-1),repeat=n)]
    reps={fix(x):x for x in A}
    for tag,a in [('sign',[x for x in A if not parity(x) and tuple(map(abs,x))==tuple(range(1,n+1))]),
           ('even',[x for x in A if chars(x)[0]==0]),('rotation',[x for x in A if chars(x)[0]==chars(x)[1]]),('full',A)]:
        for k in (['trivial','clifford','mixed']+(['vector'] if tag=='sign' else [])):
            exact,tests=test(a,k);runs.append((n,tag,len(a),k,exact,tests));print(*runs[-1])
print('verified',len(runs),'cases with',sum(x[5] for x in runs),'normalizer traces')
