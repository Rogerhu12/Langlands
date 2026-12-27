from collections import Counter
from itertools import combinations,combinations_with_replacement
from math import prod
from fractions import Fraction as F
def add(x,y):return tuple(i+j for i,j in zip(x,y))
def roots(A):
 n=len(A);rom={tuple(int(i==j) for j in range(n)) for i in range(n)};q=list(rom)
 while q:
  v=q.pop()
  for i in range(n):
   u=list(v);u[i]-=sum(x*y for x,y in zip(v,A[i]));u=tuple(u)
   if u not in rom:
    rom.add(u);q.append(u)
 return [r for r in rom if min(r)>=0]
def toweight(A,v):return tuple(sum(i*j for i,j in zip(row,v))for row in A)
def orbit(A,lam):
 z={lam};q=[lam]
 while q:
  x=q.pop()
  for i in range(len(A)):
   y=tuple(v-x[i]*r[i] for v,r in zip(x,A))
   if y not in z:z.add(y);q.append(y)
 return Counter(z)
def sym(V,i,ext=False):
 seq=list(V.elements());com=combinations if ext else combinations_with_replacement
 return Counter(tuple(map(sum,zip(*t))) for t in com(seq,i))
def dec(A,V):
 cr=roots(list(zip(*A)))
 def dim(lam):return int(prod(F(sum((1+x)*y for x,y in zip(lam,r)),sum(r)) for r in cr))
 P=Counter(V)
 for r in roots(A):
  f=tuple(-i for i in toweight(A,r))
  for x,y in list(P.items()):
   if y:P[add(x,f)]-=y
 reps=[(x,m,dim(x)) for x,m in P.items() if m and min(x)>=0]
 assert sum(m*n for x,m,n in reps)==sum(V.values()) and min(m for x,m,n in reps)>0
 return sorted(n for x,m,n in reps for _ in range(m))
for G,A in {"C2":[[2,-2],[-1,2]],"C3":[[2,-1,0],[-1,2,-2],[0,-1,2]],"D4":[[2,-1,0,0],[-1,2,-1,-1],[0,-1,2,0],[0,-1,0,2]],"G2":[[2,-1],[-3,2]]}.items():
 n=len(A);z=(0,)*n
 if G.startswith('C'):
  W=orbit(A,(1,)+(0,)*(n-1))
  S=sym(W,5 if n==2 else 3)
  print(G,'sym',dec(A,S),dec(A,sym(S,2)))
  U=sym(W,2,True);U[z]-=1
  if n==2:
   U=sym(U,2);U[z]-=1
 else:
  U=Counter({z:n})
  for t in roots(A):
   f=toweight(A,t);U[f]+=1;U[tuple(-i for i in f)]+=1
 print(G,'orth',dec(A,U),dec(A,sym(U,2)),dec(A,sym(U,2,True)))
