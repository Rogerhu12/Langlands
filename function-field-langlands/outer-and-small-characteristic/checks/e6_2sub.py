from itertools import combinations
import numpy as np
from sympy.matrices.normalforms import smith_normal_form
from sympy import Matrix,ZZ
r=6
edges=[(0,1),(0,2),(0,3),(2,4),(3,5)]
def q(x):
 return (x.bit_count()+sum(((x>>i)&1)*((x>>j)&1) for i,j in edges))%2
def b(x,y): return q(x)^q(y)^q(x^y)
def trans(v,x):return x^(v*b(v,x))
anis=[v for v in range(64) if q(v)]
ts=[[trans(1<<i,x) for x in range(64)] for i in range(6)]
def enlarge(U,x):return tuple(sorted(set(U)|{u^x for u in U}))
def orb(U):
 seen={U}
 pending=[U]
 while pending:
  cur=pending.pop()
  for s in ts:
   y=tuple(sorted(s[u] for u in cur))
   if y not in seen:
    seen.add(y)
    pending.append(y)
 return seen
def complement(U):return [x for x in range(64) if all(not b(x,u) for u in U)]
def wreath(S):
 T=tuple(S)
 gens=[[trans(t,x) for x in range(64)] for t in S]
 init=tuple(1<<i for i in range(6))
 seen={init}
 pending=[init]
 while pending:
  cur=pending.pop()
  for s in gens:
   y=tuple(s[u] for u in cur)
   if y not in seen:
    seen.add(y)
    pending.append(y)
 return seen
def semiroots():
 seen=set()
 for i in range(6):
  seed=(0,)*i+(1,)+(0,)*(5-i)
  seen.add(seed)
 pending=list(seen)
 while pending:
  a=pending.pop()
  for i in range(6):
   c=list(a)
   c[i]=-a[i]+sum(a[j] for j in range(6) if (j,i) in edges or (i,j) in edges)
   d=tuple(c)
   if d not in seen:
    seen.add(d)
    pending.append(d)
 return {sum((a[i]%2)*(1<<i) for i in range(6)):a for a in seen if max(a)>0}
roots=semiroots()
def structure(R):
 rem=set(R)
 sizes=[]
 while rem:
  a=rem.pop()
  pending=[a]
  s=0
  while pending:
   v=pending.pop()
   s+=1
   for y in list(rem):
    if b(v,y):
     pending.append(y)
     rem.remove(y)
  sizes.append(s)
 return sorted(sizes)
def orbitIter():
 cur={(0,)}
 h=0
 while cur:
  nxt=set()
  for U in cur:
   for x in range(1,64):
    if x not in U: nxt.add(enlarge(U,x))
  h+=1
  if h>6:return
  cur=set()
  while nxt:
   u=min(nxt)
   o=orb(u)
   nxt-=o
   cur.add(u)
   yield u,o
def main():
 for u,o in orbitIter():
  d=len(u).bit_length()-1
  pts=set(u)&set(anis)
  fix=51840//len(o)
  for i in u:
   if i:fix//=sum(1 for j in u if j and q(i)==q(j)) if False else 1
  comp=complement(u)
  R=[x for x in anis if x in comp]
  walls=structure(R)
  M=Matrix([roots[x] for x in R])
  s=smith_normal_form(M,domain=ZZ)
  tor=[abs(n) for n in s.diagonal() if abs(n)>1] if R else []
  rank=M.rank()
  gro=len(wreath(R))
  print('d',d,'U',u,'num',len(pts),'rad',len(set(comp)&set(u)),'H',walls,'c',6-rank,'tor',tor,'|W(H)|',gro,'Stab',fix,'quot',fix//gro)
if __name__=='__main__':main()
