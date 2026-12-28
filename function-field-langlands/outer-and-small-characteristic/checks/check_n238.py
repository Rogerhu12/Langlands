"""Arithmetic checks for N238 and N241. All root-of-unity data are exponents modulo four."""
import itertools
import json
from pathlib import Path
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form

def verify(name,group,mul,inv,locals_,lift,act,phase):
    idx={g:i for i,g in enumerate(group)}
    n=len(group)
    eye=Matrix.eye(n*len(locals_))
    cols=[]
    ntests=0
    for i,(sub,h,u) in enumerate(locals_):
        assert all(mul(a,b) in sub for a,b in itertools.product(sub,repeat=2))
        for g in group:
            vals=[mul(g,a) for a in sub]
            q=sum((eye[:,n*i+idx[v]] for v in vals),Matrix.zeros(eye.rows,1))
            cols.append(q)
            assert sum(lift(h,v,u) for v in vals)%4==0
            assert xor(act(v,h) for v in vals)==0
            for a in group:
                assert (lift(h,mul(inv(a),g),u)-lift(h,g,u)-phase(a,act(g,h)))%4==0
                ntests+=1
    for g in group:
        cols.append(sum((eye[:,i*n+idx[g]] for i in range(len(locals_))),Matrix.zeros(eye.rows,1)))
        assert sum(lift(h,g,u) for _,h,u in locals_)%4==0
        assert xor(act(g,h) for _,h,u in locals_)==0
    mat=Matrix.hstack(*cols)
    diag=smith_normal_form(mat,domain=ZZ).diagonal()
    assert all(abs(x) in (0,1) for x in diag)
    return dict(name=name,group_order=n,subgroups=[len(d) for d,h,u in locals_],generators=eye.rows,
                relation_rank=sum(int(x!=0) for x in diag),quotient_rank=sum(int(x==0) for x in diag),
                torsion=[],coboundary_checks=ntests)

def xor(values):
    s=0
    for v in values: s^=v
    return s

abelian=list(itertools.product(range(2),range(2),range(4)))
a1=verify("wild A1",abelian,lambda a,b: (a[0]^b[0],a[1]^b[1],(a[2]+b[2])%4),
          lambda a:(a[0],a[1],-a[2]%4),
          [([(x,0,0) for x in range(2)],1,1),([(0,x,0) for x in range(2)],1,0),
           ([(0,0,x) for x in range(4)],0,3)],
          lambda h,g,u:u+2*h*g[0],lambda g,h:h,lambda g,h:2*g[0]*h)
assert not any(2*i%4==2 and 2*j%4==0 and (i+j)%4==0 for i,j in itertools.product(range(4),repeat=2))
assert a1["quotient_rank"]==13

small=list(itertools.product(range(2),repeat=3))
a1c=verify("wild A1 with a quadratic constant field extension",small,lambda a,b: tuple(x^y for x,y in zip(a,b)),
           lambda a:a,
           [([(x,0,y) for x,y in itertools.product(range(2),repeat=2)],1,0),
            ([(0,x,y) for x,y in itertools.product(range(2),repeat=2)],1,0)],
           lambda h,g,u:2*h*g[0],lambda g,h:h,lambda g,h:2*g[0]*h)
assert a1c["quotient_rank"]==5


def dot(a,b):return (a&b).bit_count()%2
def lin(m,x):return (m[0] if x&1 else 0)^(m[1] if x&2 else 0)
def mult(g,h):
    x,m=g;y,n=h
    return (x^lin(m,y),tuple(lin(m,t) for t in n))
aff=[(x,m) for x in range(4) for m in itertools.permutations((1,2,3),2)]
identity=(0,(1,2))
inverse={g:next(h for h in aff if mult(g,h)==identity) for g in aff}
def action(g,h):
    a,b=inverse[g][1]
    return dot(h,a)+2*dot(h,b)
def subgroup(u):
    n=(1,3) if u==1 else (3,2)
    return [(x,m) for x in (0,u) for m in ((1,2),n)]
d4=verify("affine S4",aff,mult,lambda g:inverse[g],
          [(subgroup(1),1,0),(subgroup(2),2,0),([(x,(1,2)) for x in range(4)],3,0)],
          lambda h,g,u:u+2*dot(inverse[g][0],h),action,lambda g,h:2*dot(g[0],h))
assert d4["quotient_rank"]==31
data=[a1,a1c,d4]
Path(__file__).with_suffix(".json").write_text(json.dumps(data,indent=2)+"\n",encoding="utf-8")
print(data)
