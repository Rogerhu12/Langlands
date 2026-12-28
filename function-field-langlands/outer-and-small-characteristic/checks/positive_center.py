"""Coordinates of the infinitesimal positive centralizer of a principal
coadjoint functional. Uses the existing integral root-string signs.
Run in the checks directory with python -B positive_center.py
"""
import sys
from pathlib import Path
from math import factorial
sys.dont_write_bytecode=True
sys.path.insert(0,str(Path(__file__).resolve().parent))
from coadjoint_grades import system,plus,neg

def positive_centralizer(name,p):
    H,c=system(name)
    n=max(H)
    # Sparse weighted homogeneous polynomials in the null directions.
    # Base-64 digit for every exponent suffices since total weight <= 30.
    one={0:1}
    def add(a,b,n=1):
        d=dict(a)
        for x,y in b.items():
            t=(d.get(x,0)+y*n)%p
            if t:d[x]=t
            else:d.pop(x,None)
        return d
    def mul(a,b):
        d={}
        for x,u in a.items():
            for y,v in b.items():
                t=(d.get(x+y,0)+u*v)%p
                if t:d[x+y]=t
                else:d.pop(x+y,None)
        return d
    weights=[]
    def render(poly):
        def term(m,v):
            seq=['u%d^%d'%(w,(m>>(6*i))%64) for i,w in enumerate(weights) if (m>>(6*i))%64]
            return ('%d*'%v if v!=1 else '')+'*'.join(seq)
        return '+'.join(term(m,v) for m,v in sorted(poly.items())) or '0'
    roots={a for h in range(1,n+1) for a in H[h]}
    roots|={neg(a) for a in list(roots)}
    f={a:one for a in H[1]}
    rel=[]
    coords={}
    def act(a,u):
        if not u:return
        old=dict(f)
        for beta in roots:
            if sum(beta)>=0:continue
            b=beta; coeff=1; t=one; k=0
            while plus(b,a) in roots:
                coeff*=-c(a,b); b=plus(b,a); k+=1
                assert not coeff%factorial(k)
                t=mul(t,u)
                if b in old:
                    f[beta]=add(f.get(beta,{}),mul(t,old[b]),coeff//factorial(k))
        # The root string passing through the torus contributes zero:
        # f kills t and every positive nonsimple root throughout.
    for h in range(2,n+2):
        block=H.get(h,[])
        rows=[[[(-c(a,neg(b)))%p if plus(a,b,-1) in H[1] else 0 for a in block],
               f.get(neg(b),{})] for b in H[h-1]]
        piv={}; free={}; r=0
        for i,a in enumerate(block):
            j=next((j for j in range(r,len(rows)) if rows[j][0][i]),None)
            if j is None:
                assert h not in weights
                free[i]={1<<(6*len(weights)):1}
                weights.append(h)
                continue
            rows[j],rows[r]=rows[r],rows[j]
            v=pow(rows[r][0][i],-1,p)
            rows[r]=[[(x*v)%p for x in rows[r][0]],add({},rows[r][1],v)]
            for j,row in enumerate(rows):
                if j==r or not row[0][i]:continue
                v=row[0][i]
                rows[j]=[[(x-v*y)%p for x,y in zip(row[0],rows[r][0])],
                         add(row[1],rows[r][1],-v)]
            piv[i]=r;r+=1
        for a,u in rows[r:]:
            assert not any(a)
            if u:rel.append((h,render(u)))
        sol=dict(free)
        for i,j in piv.items():
            a,u=rows[j]; v=add({},u,-1)
            for l,t in free.items():v=add(v,t,-a[l])
            sol[i]=v
        for i,a in enumerate(block):
            coords[a]=sol[i]
            act(a,sol[i])
        if not rel:assert all(not f.get(neg(b)) for b in H[h-1])
    print(name,p,weights,rel)
    return weights,rel,coords,f,render

if __name__=="__main__":
    for name in ("G2","F4","E6","E7","E8"):
        for p in (2,3,5):
            if p==5 and name!="E8":continue
            positive_centralizer(name,p)
