from itertools import product
from fractions import Fraction
def roots(A):
 n=len(A); roots=set(tuple(int(i==j) for j in range(n)) for i in range(n))
 stack=list(roots)
 while stack:
  v=stack.pop()
  for i,row in enumerate(A):
   u=list(v);u[i]-=sum(x*y for x,y in zip(row,v));u=tuple(u)
   if u not in roots:
    roots.add(u);stack.append(u)
 return sorted(v for v in roots if min(v)>=0)
def dims(name,A):
 rs=roots(A)
 n=len(A)
 def dim(l):
  z=Fraction(1)
  for r in rs:z*=Fraction(sum(a*(b+1)for a,b in zip(r,l)),sum(r))
  assert z.denominator==1
  return int(z)
 def rec(t):
  if len(t)<n:
   for i in range(56):
    u=t+(i,)
    if dim(u+(0,)*(n-len(u)))>56:break
    rec(u)
   return
  d=dim(t)
  if d>1 and 56%d==0:print(name,d,"".join(map(str,t)))
 rec(())
for n in range(1,8):
 for s in 'ABCD':
  if (s!='A' and n<2) or (s=='D' and n<4):continue
  A=[[2*(i==j)-(abs(i-j)==1) for i in range(n)] for j in range(n)]
  # A is Cartan of coroots. Use B as C and C as B to get dimension.
  if s=='B':A[-2][-1]=-2
  if s=='C':A[-1][-2]=-2
  if s=='D':A[-1][-2]=A[-2][-1]=0;A[-1][-3]=A[-3][-1]=-1
  dims(s+str(n),A)
for n in (6,7):
 A=[[2*(i==j)-(abs(i-j)==1) for i in range(n)] for j in range(n)]
 A[0][1]=A[1][0]=A[1][2]=A[2][1]=0
 A[0][2]=A[2][0]=A[1][3]=A[3][1]=-1
 dims('E'+str(n),A)
dims('G2',[[2,-3],[-1,2]])
dims('F4',[[2,-1,0,0],[-1,2,-2,0],[0,-1,2,-1],[0,0,-1,2]])
