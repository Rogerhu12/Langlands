"""Compatibility of genuine labels at the exceptional F4 and G2 Hecke centers.
Coordinates H, x are doubled. A weight in the minuscule module is tabulated
in pairing with simple coroots, not as a vector in the root lattice.
"""
from exceptional_weights import *
from fractions import Fraction
def matdata(typ):
 C=cartan(typ);r=len(C)
 I=support(C)
 J=tuple(i for i in range(r) if i not in I)
 h0,params=graded_roots(C)
 return C,r,I,J,h0,params
def euclidean(typ,l):
 if typ=='E7':
  a,b,c,d=l
  b=float(b) if b%2 else b
  return (a+3*b/2+2*c+d,b/2+c+d,b/2+c,b/2)
 a,b=l
 return (b,a+b,-a-2*b)

def small_orbit(C,h):
 h0,P=graded_roots(C)
 X={h}
 todo=[h]
 while todo:
  u=todo.pop()
  for j,(k,b) in P.items():
   v=tuple(x-(u[j]-h0[j])*y for x,y in zip(u,b))
   if v not in X:X.add(v);todo.append(v)
 return tuple(sorted(X))

def minorbit(C,h,I):
 X={h}
 todo=[h]
 while todo:
  u=todo.pop()
  for j in I:
   v=move(C,u,j)
   if v not in X:X.add(v);todo.append(v)
 return tuple(sorted(X))
def diff(a,b):
 return tuple(x-y for x,y in zip(a,b))
def plus(a,b):
 return tuple(x+y for x,y in zip(a,b))

@lru_cache(None)
def minuscule(C):
 r=len(C)
 w=tuple(int(i==r-1) for i in range(r))
 return minorbit(C,w,tuple(range(r)))

def dom(C,h):
 return canonical(C,h,(0,)*len(C))[0]
@lru_cache(None)
def quadratic(C):
 r=len(C)
 return tuple(tuple(integer(6*v) for v in solve(C,tuple(int(j==i) for j in range(r)))) for i in range(r))
def norm(C,h):
 return dot(h,tuple(dot(row,h) for row in quadratic(C)))

@lru_cache(None)
def full_positions(typ,H):
 C,r,I,J,h0,P=matdata(typ)
 # Find the unique W(F4)-dominant geometric representative. Extra root values
 # are even. C^-1 positive, h0 normal to center, so partial norm bounds suffice.
 bound=norm(C,H)
 opts=[]
 def rec(u,i):
  if i==len(J):
   if dom(C,u)==H:opts.append(u)
   return
  k=J[i]
  while norm(C,u)<=bound:
   rec(u,i+1)
   u=u[:k]+(u[k]+2,)+u[k+1:]
 if all(v%2==0 for v in H):rec(h0,0)
 assert len(opts)<=1
 return small_orbit(C,opts[0]) if opts else ()

def parts(I,C):
 subg=set(I);s=[]
 while subg:
  q=[subg.pop()]
  for i in q:
   for j in sorted(subg):
    if C[i][j]:q.append(j);subg.remove(j)
  z='A' if max(sum(C[i][j]<0 for i in q) for j in q)<3 else 'DE'
  if z=='DE':
   edge=sum(C[i][j]<0 and sum(C[i][k]<0 for k in q)==1 and sum(C[k][j]<0 for k in q)==3 for i in q for j in q)
   z='D' if edge>=2 else 'E'
  s.append(z+str(len(q)))
 return ''.join(sorted(s,key=lambda a:-int(a[1])))
@lru_cache(None)
def labels(typ):
 C,r,I,J,h0,P=matdata(typ)
 token=[]
 for k in range(2**len(J)):
  M=tuple(sorted(I+tuple(j for i,j in enumerate(J) if k>>i&1)))
  if len(M)==r:continue
  MC=tuple(sub(C[i],M) for i in M)
  refl=tuple(a for a in roots(MC) if sum(a)>0)

  for hM in distinguished(refl,len(M)):
   z=solve(MC,hM)
   x=tuple(integer(dot(sub(row,M),z)) for row in C)
   n=parts(M,C)+('(a'+str(hM.count(0))+')' if 0 in hM else '')
   found=[]
   for v in minorbit(C,x,M):
    if any(v[i]!=2 for i in I):continue
    found.append(v)
   assert found,(n,M,hM);token.append((n,M,hM,x,tuple(found)))
 return tuple(token)
def candidates(typ,H):
 C,r,I,J,h0,P=matdata(typ)
 allh=full_positions(typ,H)
 for n,M,hM,x,found in labels(typ):
  v=found[0]
  for u in allh:
   d=diff(u,v)
   if any(d[i] for i in M):continue
   yield (n,M,hM,v,d)
 if H in distinguished(tuple(a for a in roots(C) if sum(a)>0),r):
  yield (typ,tuple(range(r)),H,H,(0,)*r)
@lru_cache(None)
def weight_pairs(C,d,e):
 X=Counter((dot(a,d),dot(a,e)) for a in roots(C))
 X[0,0]+=len(C)
 u=tuple(dot(row,d)//6 for row in quadratic(C));v=tuple(dot(row,e)//6 for row in quadratic(C));assert all(dot(row,u)==x and dot(row,v)==y for row,x,y in zip(C,d,e))
 Y=Counter((dot(a,u),dot(a,v)) for a in minuscule(C))
 return X,Y
@lru_cache(None)
def ranks(C,d,e):
 data=weight_pairs(C,d,e)
 allr=Counter()
 for case,X in enumerate(data):
  for (m,n),w in X.items():
   if m<0:continue
   t=w-X[m+2,n]
   assert t>=0
   if not t:continue
   for l in range(m+1):
    for h in range(l+1,m+1):
     allr[case,n-m+2*l,h-l]+=t
 return allr
def orbit_dim(C,d,e):
 return ranks(C,d,e)[0,0,1]
