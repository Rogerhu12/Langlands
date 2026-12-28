"""Exact rational checks of R305 and R363, using signed permutations and
central extensions. A second family uses non-real commutators on elementary
abelian groups. Reconstruct the answer from lower-rank centers, compare with
the high-rank center constructed independently. No external packages.
"""
from fractions import Fraction as Q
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

def powers(g, vectors):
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
    return m
def weight(n,p):
    if n%p:return Q(0)
    v=Q(1,p-1)
    while not n%p:
        n//=p;v+=1
    return v
def v2det(g):
    # Product of 1-z on the nonfixed part: length of each positive cycle,
    # and 2 for each negative one. Exact fixed-space cases are selected below.
    seen=set();v=0
    for i in range(len(g)):
        if i in seen:continue
        j=i+1;d=0
        while abs(j)-1 not in seen:
            seen.add(abs(j)-1);j=sg(j)*g[abs(j)-1];d+=1
        if j>0:
            while not d%2:d//=2;v+=1
        else:v+=1
    return v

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
    recovered=0; table={}; cnt=0;reconstructed=Q(0)
    for F in Flist:
        H=frozenset(x for x in A if pt(x,F));cs=centers(H)
        normal={x for x in A if stable(x,F)}
        while normal:
            y=min(normal);b=frozenset(mul(y,x) for x in H)
            assert b<=normal
            normal-=b
            tr=0;lt=0
            for x,d in cs:
                z,u=conj(y,x)
                if z in d:
                    tr+=u*d[z]
                    if fix(x)==F:lt+=u*d[z]*v2det(x)
            assert tr>=0
            count=tr*len(H)
            for (F1,b1),v in table.items():
                if len(F1)>len(F) and b1<=b:
                    # V^x contains F iff each vector in F is fixed by x.
                    if pt(reps[F1],F):count-=v
            orders=powers(y,F)
            w=sum(psi(i)*z for i,z in orders.items())
            logw=sum(weight(i,2)*z for i,z in orders.items())
            reconstructed+=logw*count-len(H)*lt
            table[F,b]=count
            if count:recovered+=w*count
            cnt+=1
    exact=len(centers(A));target=len(A)*len(e)*exact
    assert recovered==target,(kind,len(A),exact,target,recovered)
    conj.cache_clear();coc.cache_clear();inv.cache_clear()
    direct=sum(v2det(x) for x,d in centers(A) if not fix(x))
    assert reconstructed==len(A)*direct,(kind,len(A),direct,reconstructed)
    return exact,cnt,direct
runs=[]
for n in (1,2,3,4):
    A=[tuple(i*s for i,s in zip(p,sign)) for p in permutations(range(1,n+1)) for sign in product((1,-1),repeat=n)]
    reps={fix(x):x for x in A}
    for tag,a in [('sign',[x for x in A if not parity(x) and tuple(map(abs,x))==tuple(range(1,n+1))]),
           ('even',[x for x in A if chars(x)[0]==0]),('rotation',[x for x in A if chars(x)[0]==chars(x)[1]]),('full',A)]:
        for k in (['trivial','clifford','mixed']+(['vector'] if tag=='sign' else [])):
            exact,tests,v=test(a,k);runs.append((n,tag,len(a),k,exact,tests,v));print(*runs[-1])
print('verified',len(runs),'cases with',sum(x[5] for x in runs),'normalizer traces')

def check_odd(p,n,rows,tw):
    """V is a direct sum of cyclotomic modules of dimension p-1.
    Each row of rows is a linear functional on the group. Fixed spaces
    are subsets of blocks. The cocycle is realized by a skew commutator.
    """
    G=list(product(range(p),repeat=n))
    def add(x,y):return tuple((a+b)%p for a,b in zip(x,y))
    def b(x,y):
        return sum((x[i]*y[j]-x[j]*y[i])*t for i,j,t in tw)%p
    def fixed(g):
        return frozenset(i for i,row in enumerate(rows) if sum(x*y for x,y in zip(g,row))%p==0)
    f={x:fixed(x) for x in G}
    spaces=sorted(set(F for F in f.values() if F),key=len,reverse=True)
    def regular(H):
        return [x for x in H if all(b(x,y)==0 for y in H)]
    # Trace of Ad e_y on Z_H in its basis indexed by H-regular elements.
    # Both integer and log-weighted traces are fixed by Gal(Q(zeta)/Q).
    def trace_of_histogram(num):
        assert len(set(num[1:]))==1
        return num[0]-num[1]
    val=Q(0);cnt=0;table={}
    for F in spaces:
        H=[x for x in G if F<=f[x]]
        center=regular(H);todo=set(G)
        while todo:
            y=min(todo);B=frozenset(add(y,x) for x in H);todo-=B
            h=[0]*p;l=[0]*p
            for x in center:
                t=b(x,y);h[t]+=1
                if f[x]==F:l[t]+=len(rows)-len(F)
            tr=trace_of_histogram(h);lt=trace_of_histogram(l)
            D=len(H)*tr-sum(d for (F1,B1),d in table.items() if F<F1 and B1<=B)
            table[F,B]=D
            # For each nontrivial block, p-1 eigenvalues of order p.
            val+=weight(p,p)*(p-1)*len(F-f[y])*D-len(H)*lt
            cnt+=1
    direct=sum(len(rows) for x in regular(G) if not f[x])
    assert val==len(G)*direct,(p,n,tw,val,direct)
    return cnt,direct
odd=[]
for p,n in [(3,2),(3,3),(5,3),(7,2)]:
    base=[tuple(int(j==i) for j in range(n)) for i in range(n)]
    for rows in [base,base+[tuple(range(1,n+1))],base+[tuple([1]*n),base[0]]]:
        for tw in [[],[(0,1,1)],[(0,1,1),(1,n-1,1),(n-1,0,2)]]:
            cnt,d=check_odd(p,n,rows,tw);odd.append((p,n,cnt,d))
print('odd verified',len(odd),'cases with',sum(x[2] for x in odd),'normalizer traces')
print('nonzero high exponents',sum(r[6]>0 for r in runs),sum(r[-1]>0 for r in odd))
