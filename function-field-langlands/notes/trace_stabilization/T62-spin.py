from collections import Counter
from itertools import product
def parts(n,m=None):
 if n==0: yield tuple(); return
 for d in range(min(m or n,n),0,-1):
  for tail in parts(n-d,d):
   yield (d,)+tail
for n in (9,16):
 for ds in parts(n):
  if any(d%2==0 and ds.count(d)%2 for d in ds):continue
  v=[w for d in ds for w in range(d-1,0,-2)]
  v += [0]*(n//2-len(v))
  for eps in ([0,1] if n%2==0 and v[-1] else [0]):
   a=Counter(sum(t*(-1)**j for t,j in zip(v,b)) for b in product((0,1),repeat=len(v)) if n%2 or sum(b)%2==eps)
   h=max(a)
   if h%4==2 and len(a)==(h//2+1) and all(a[j]==a[h] for j in range(-h,h+1,4)):
    print(n,ds,eps,h//2,a[h])
