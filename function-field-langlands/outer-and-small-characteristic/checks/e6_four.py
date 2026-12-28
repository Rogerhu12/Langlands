from e6_2sub import *
from collections import Counter
M=Matrix([[2 if i==j else -1 if (i,j) in edges or (j,i) in edges else 0 for i in range(6)] for j in range(6)])
v=M.inv()*Matrix([0,0,1,1,0,0])
z=tuple(int(a)%4 for a in v)
zero=(0,)*6
I=np.identity(6,dtype=np.int64)
m=np.array(M.tolist(),dtype=np.int64)
gens=[I-np.outer(I[i],m[i]) for i in range(6)]
def add4(x,y):return tuple((a+b)%4 for a,b in zip(x,y))
def neg4(x):return tuple((-a)%4 for a in x)
def dbl(x):return tuple(2*(a%2) for a in x)
def lift(x):return tuple(2*((x>>i)&1) for i in range(6))
def core(x):return sum((a%2)*(1<<i) for i,a in enumerate(x))
def vec2(x):return sum((a//2)*(1<<i) for i,a in enumerate(x))
def act(g,x):return tuple(int(a) for a in (g@x)%4)
def worb(v):
 start={v:I}
 pending=[v]
 while pending:
  x=pending.pop()
  for g in gens:
   y=act(g,x)
   if y not in start:
    pending.append(y)
    start[y]=g@start[x]
 return start
orb4=worb(z)
t=dbl(z)
def reflection(a):
 v=np.array(a)
 return I-np.outer(v,v@m)
def gensorth(E):
 return [reflection(r) for r in roots.values() if all((x@m@r)%4==0 for x in E)]
def group(S):
 seen={tuple(I.reshape(-1)):I}
 pending=[I]
 while pending:
  x=pending.pop()
  for s in S:
   y=s@x
   h=tuple(y.reshape(-1))
   if h not in seen:
    seen[h]=y
    pending.append(y)
 return list(seen.values())
Tw=np.eye(6,dtype=np.int64)[[0,1,3,2,5,4]]
Wz=group(gensorth([z]))
Wzt=[g@Tw for g in Wz]
def valid(U):return all(dbl(u)==zero or u in orb4 for u in U)
def extend(U,x):
 U1=set()
 for a in U:
  for _ in range(4):
   U1.add(a); a=add4(a,x)
 return frozenset(U1)
def sort4(U):return sorted((len(set(dbl(x) for x in U)),len(U)))
def subgroups():
 validlift=[y for y in [lift(i) for i in range(64)] if add4(z,y) in orb4]
 zlift=[y for y in orb4 if dbl(y)!=t and all((a in orb4) for a in (add4(z,y),add4(z,neg4(y)),add4(t,y),add4(z,dbl(y))))]
 Z=frozenset([z,neg4(z),t,zero])
 cur={Z}
 print('validlift',len(validlift),'Zlift',len(zlift), 'Wz',len(Wz))
 seen=set()
 while cur:
  U=cur.pop()
  if U in seen:continue
  old={frozenset(act(g,u) for u in U) for g in Wz}
  seen|=old
  cur-=old
  yield U
  for x in validlift+zlift:
   if x in U:continue
   V=extend(U,x)
   if valid(V) and V not in seen:
    cur.add(V)
def details(U):
 S=[x for x in U if dbl(x)==zero]
 n=sum(1 for x in S if q(vec2(x)))
 r=[a for a,x in roots.items() if all((y@m@x)%4==0 for y in U)]
 st=[g for g in Wz if all(act(g,u)==u for u in U)]
 ct=[g for g in Wzt if all(act(g,u)==u for u in U)]
 H=group(gensorth(U))
 D=[x for x in st+ct if all(min(x@roots[a])>=0 for a in r)]
 M=Matrix([roots[x] for x in r])
 s=smith_normal_form(M,domain=ZZ)
 tor=[abs(n) for n in s.diagonal() if abs(n)>1] if r else []
 tot=Matrix([list(m@roots[x]) for x in r]+[list(row) for g in D for row in g-I])
 Dsize=0 if tot.rank()<6 else int(np.prod(list(smith_normal_form(tot,domain=ZZ).diagonal())))
 print('ord',len(U),'2S',len(S),n,'R',structure(r),'tor',tor,'Δ',len(st)//len(H),len(ct)//len(H),'c',6-tot.rank(),'Dsize',abs(Dsize),'pairs', sorted(vec2(x) for x in S),str([y for y in U if dbl(y) not in [zero,t]])[:60])
 return r,D
if __name__=='__main__':
 print(v,z,t,len(orb4))
 for U in subgroups():
  details(U)

