from itertools import product
from collections import Counter
# Bourbaki E7 simple roots in the doubled orthonormal coordinates
def u(i,a=2):
 return [a*(j==i) for j in range(8)]
def add(v,w):return tuple(x+y for x,y in zip(v,w))
def dot(v,w):return sum(x*y for x,y in zip(v,w))
a=[(1,-1,-1,-1,-1,-1,-1,1), add(u(0),u(1))]+[add(u(i),u(i-1,-2)) for i in range(1,6)]
omega=add(u(6),u(7))
roots=[add(u(i,s),u(j,t)) for i in range(8) for j in range(i+1,8) for s,t in product((2,-2),repeat=2)]
roots += [r for r in product((1,-1),repeat=8) if sum(r)%4==0]
weights=[r for r in roots if dot(omega,r)==4]
def solve(b):
 from fractions import Fraction
 A=[[Fraction(x) for x in row]+[Fraction(rhs)] for row,rhs in zip(a+[omega],(*b,0))]
 for j in range(8):
  i=next(i for i in range(j,8) if A[i][j]);A[i],A[j]=A[j],A[i]
  A[j]=[x/A[j][j] for x in A[j]]
  for i in range(8):
   if i!=j:A[i]=[x-A[i][j]*y for x,y in zip(A[i],A[j])]
 return tuple(row[-1] for row in A)
print("Weights",len(weights))
for b in product((0,2),repeat=7):
 h=solve(b)
 wt=Counter(dot(r,h) for r in weights)
 m=max(wt)
 if m%2!=1 or 56%(m+1):continue
 print("".join(map(str,b)),int(m),wt[m],wt[m-2],"expected",56//(int(m)+1))
 if all(wt[j]==wt[m] for j in range(int(-m),int(m)+1,2)):
  print("possible",b,wt)

