from itertools import product,combinations
options={
 'C2-02':((1,14,35,55),(10,81)),
 'C3-010':((1,14,90),(21,70)),
 'G2':((1,27,77),(14,77)),
 'D4':((1,35,35,35,300),(28,350))
}
for n,(s,a) in options.items():
 assert sum(s)+sum(a)==(28*28 if n=='D4' else 14*14)
 for m in (['SL2'] if n=='D4' else ['SL2','Sp4']):
  t=(3,) if n=='D4' else (3,7) if m=='SL2' else (10,)
  u=(1,) if n=='D4' else (1,5)
  l0=t[0]+a[0]
  D=[i*j for i in s for j in t if i*j<=133]+[i*j for i in a for j in u if i*j<=133];D.remove(t[0]);D.remove(a[0])
  fits=[sub for k in range(len(D)+1) for sub in combinations(D,k) if sum(sub)+l0==133]
  print(n,m,l0,D,fits)
