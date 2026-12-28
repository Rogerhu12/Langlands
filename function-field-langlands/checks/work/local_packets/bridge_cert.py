'''Standalone E8 fixed-point certificates in simple-root evaluation coordinates.'''
from itertools import product
from math import gcd
C=[[2*int(i==j)for j in range(8)]for i in range(8)]
for i,j in [(1,3),(2,4),(3,4),(4,5),(5,6),(6,7),(7,8)]:
    C[i-1][j-1]=C[j-1][i-1]=-1
theta = (2,3,4,6,5,4,3,2)
unit = lambda j:tuple(int(i+1==j)for i in range(8))
def root_action(x,r):
    k=sum(a*b for a,b in zip(x,r))
    return tuple(x[i]-k*sum(C[i][j]*r[j]for j in range(8))for i in range(8))
def act(x,word,m):
    for j in word:
        x=root_action(x,unit(int(j))if int(j)else theta)
    return tuple(a%m for a in x)
for i,j,m,word,t in [
    (2,7,3,'7654231435468765423145',(2,0,2,2,2,2,2,1)),
    (3,6,4,'6542314357654231435687654234',(2,3,3,3,3,3,3,2)),
]:
    assert theta[i-1]==theta[j-1]==m
    coxeter=''.join(str(k)for k in range(9)if k!=i)
    assert act(unit(j),word,m)==t
    assert act(unit(i),coxeter,m)==unit(i)
    assert act(t,coxeter,m)==t
    assert gcd(m,t[-2],t[-1])==1
    print(m,coxeter,t,'OK')
