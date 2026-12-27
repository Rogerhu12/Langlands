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

def torus_check(roots,cors,x,y,A):
    g=span([x,y])
    n=A.rows
    from sympy.matrices.normalforms import hermite_normal_form
    def annihilator(mat):
        if not mat.cols: return sp.zeros(0,mat.cols)
        base=mat.nullspace()
        if not base: return sp.zeros(0,mat.cols)
        forms=sp.Matrix.hstack(*base).T
        forms=(forms*math.lcm(*(int(z.q) for z in forms))).applyfunc(int)
        return hermite_normal_form(forms).inv()*forms
    z=annihilator(annihilator(roots.T*A))
    d=annihilator(cors.T)
    def counts(f):
        return sum(is_integral(f*sp.Matrix(t)) for t in g)
    return (len(g),counts(z),counts(d),counts(A))

def enum(label):
    A=cartan(label); n=A.rows
    M,R,H,xs,r,h=affine(A)
    counts=Counter()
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
                counts[d,dim,'+'.join(sorted(inner)) or '1',torus_check(roots,cors,xs[i],y,A)]+=1
    print(label,sum(counts.values()))
    for k,n in sorted(counts.items()):
        print(' ',*k, n)

if __name__=='__main__':
    for label in ['G2','F4','E6','E7','E8']:
        enum(label)
