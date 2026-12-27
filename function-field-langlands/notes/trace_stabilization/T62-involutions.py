from itertools import product
from collections import Counter
def solve(A):
 # all roots in simple coordinates. Cartan convention <alpha_i^vee,alpha_j>.
 n=len(A); roots={tuple(int(j==i) for j in range(n)) for i in range(n)}; q=list(roots)
 while q:
  r=q.pop()
  for i in range(n):
   a=list(r);a[i]-=sum(x*y for x,y in zip(r,A[i]));a=tuple(a)
   if a not in roots: roots.add(a);q.append(a)
 rs=[r for r in roots if min(r)>=0]
 allx=set(product((0,1),repeat=n));allx.remove((0,)*n)
 while allx:
  v=min(allx); cls={v};q=[v]
  while q:
   x=q.pop()
   for i in range(n):
    y=tuple((x[j]-x[i]*A[i][j])%2 for j in range(n))
    if y not in cls:cls.add(y);q.append(y)
  allx-=cls
  ev=[r for r in rs if sum(x*y for x,y in zip(v,r))%2==0];od=[r for r in rs if r not in ev]
  sim=[r for r in ev if not any(tuple(i-j for i,j in zip(r,t)) in ev for t in ev)]
  def add(a,b):return tuple(i+j for i,j in zip(a,b))
  def sub(a,b):return tuple(i-j for i,j in zip(a,b))
  highest=[r for r in od if all(add(r,t) not in roots for t in sim)]
  assert len(highest)==1
  def pair(t,r):
   if t==r:return 2
   x=r;c=0
   while (x:=sub(x,t)) in roots:c+=1
   x=r
   while (x:=add(x,t)) in roots:c-=1
   return c
  print("rep",v,"size",len(cls),"even",len(ev)*2,"odd",len(od)*2)
  print("labels", [pair(t,highest[0]) for t in sim])
  print("edges", [(i+1,j+1,pair(s,t)) for i,s in enumerate(sim) for j,t in enumerate(sim) if i!=j and pair(s,t)])
solve([[2,-1],[-3,2]])
solve([[2,-1,0,0],[-1,2,-1,0],[0,-2,2,-1],[0,0,-1,2]])
n=8
A=[[2*(i==j)-(abs(i-j)==1) for i in range(n)] for j in range(n)]
A[0][1]=A[1][0]=A[1][2]=A[2][1]=0
A[0][2]=A[2][0]=A[1][3]=A[3][1]=-1
solve(A)
