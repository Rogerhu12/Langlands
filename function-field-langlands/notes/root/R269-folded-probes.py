"""Additional lattice checks for R267.  No arithmetic Galois input."""
import runpy, pathlib
globals().update({k:v for k,v in runpy.run_path(str(pathlib.Path(__file__).with_name('R267-toral-pairs.py'))).items() if not k.startswith('_')})


def res(v):
    return tuple(x%1 for x in v)

def span(xs):
    zero=tuple(0 for x in xs[0])
    grp={zero}
    for v in xs:
        n=math.lcm(*(int(x.q) for x in v))
        grp={tuple((i*y+x)%1 for x,y in zip(a,v)) for a in grp for i in range(n)}
    return grp


def allroots(A):
    I=sp.eye(A.rows)
    todo=[tuple(I[:,i]) for i in range(A.rows)]
    R=set(todo)
    while todo:
        x=todo.pop()
        for i,v in enumerate(A.T*sp.Matrix(x)):
            y=list(x);y[i]-=v;y=tuple(y)
            if y not in R:
                R.add(y);todo.append(y)
    return sp.Matrix(sorted(R))

def partitions(n,b=None):
    if n==0:
        yield ()
        return
    for k in range(min(n,b or n),0,-1):
        for rest in partitions(n-k,k): yield (k,)+rest

def path(C,c):
    v=min(j for j in c if sum(C[j,i]!=0 for i in c)<=2)
    ans=[v]
    while len(ans)<len(c):
        ans.append(next(j for j in c if j not in ans and C[ans[-1],j]))
    return ans

def run(label,inner,roots,cors,x,y,A,AR,blocks):
    inner='+'.join(sorted(inner))
    if '^' not in inner: return
    C=roots.T*A*cors
    g=span([x,y])
    tag=next(t for t in inner.split('+') if '^' in t)
    if 'A' in tag: 
        n=int(tag[-1])+1
        J=next(j for j in components(C) if name(C.extract(j,j))==tag[2:])
        a=path(C,J)
        # Orthogonal complement of cocharacters in the torus
        # consisting of the block scalars and diagonal torus of SO/Sp.
        for parts in partitions(n):
            eq=[]
            i=0
            for m in parts:
                for k in range(1,(m+1)//2):
                    eq.append(roots[:,a[i+k-1]]-roots[:,a[i+m-k-1]])
                i+=m
            test(label,inner,parts,eq,g,A,AR,blocks)
    else:
        eq=[]
        if tag in ('^2E6','^3D4'):
            return
        if tag=='^2D4':
            j=next(j for j in components(C) if name(C.extract(j,j))=='D4')
            leaves=[k for k in j if sum(bool(C[k,h]) for h in j)==2]
            center=next(i for i in j if i not in leaves)
            for k in range(3):
                test(label,inner,'A2', [roots[:,leaves[k]]-roots[:,center]],g,A,AR,blocks)
                test(label,inner,'D4', [roots[:,leaves[k]]-roots[:,leaves[k-1]]],g,A,AR,blocks)
        return

def test(label,inner,parts,eq,g,A,AR,blocks):
    if not eq: return
    B=sp.Matrix.hstack(*eq)
    T=sp.Matrix.hstack(*(B.T*A).nullspace())
    extra=[AR[i,:] for i,row in enumerate((AR*A*T).tolist()) if not any(row)]
    if not extra: return
    R=sp.Matrix.vstack(*extra)*A
    kills=[sum(z%1==0 for z in R*sp.Matrix(t)) for t in g]
    blocks[(label,inner,str(parts),len(extra),min(kills))]+=1

def enum(label):
    A=cartan(label); n=A.rows
    M,R,H,xs,r,h=affine(A)
    counts=Counter(); AR=allroots(A)
    for i in range(n):
        t=int(h[i])
        if t==1: continue
        k=tuple(j for j in range(n+1) if j!=i)
        L=M.extract(k,k)
        sub=H[:,k]
        assert abs(sub.det())==t
        z=sub.inv()[:,i]
        assert is_integral(L*z)
        assert math.lcm(*(int(v.q) for v in z))==t
        for d in range(2,t+1):
            if t%d: continue
            c=components(L)
            parts=[L.extract(j,j) for j in c]
            ps=[perm(b,(t//d)*z.extract(j,[0])) for j,b in zip(c,parts)]
            for os in product(*(orbits(p) for p in ps)):
                inner=[];dim=0
                y=sp.zeros(n,1)
                roots=sp.zeros(n,0);cors=sp.zeros(n,0)
                for j,b,o,p in zip(c,parts,os,ps):
                    _,r1,h1,vs,*_=affine(b)
                    y+=sub[:,j]*sum((vs[a] for a in o),sp.zeros(len(j),1))/len(o)
                    holes=tuple(h for h in range(len(j)+1) if h not in o)
                    roots=roots.row_join(R[:,k][:,j]*r1[:,holes])
                    cors=cors.row_join(sub[:,j]*h1[:,holes])
                    inner+=outer(b,o,p)
                    dim+=len(o)-1
                run(label,inner,roots,cors,xs[i],y,A,AR,counts)
    print(label,sum(counts.values()))
    for k,n in sorted(counts.items()):
        print(' ',*k, n)

if __name__=='__main__':
    for label in ['G2','F4','E6','E7','E8']:
        enum(label)
