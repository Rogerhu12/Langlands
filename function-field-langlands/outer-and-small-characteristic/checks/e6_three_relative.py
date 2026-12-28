from e6_four import *
gensT=[gens[0],gens[1],gens[2]@gens[3],gens[4]@gens[5]]
W=group(gensT)
AA=[g for g in W if np.array_equal(g@g@g,I) and np.all((g@g+g+I)@(Tw+I)==0)]
print('size',len(W),len(AA))
from itertools import product
L=[np.array([a,b,c,c,d,d]) for a,b,c,d in product(range(3),repeat=4)]
for g in AA:
 U=[x for x in L if not np.any((g@x-x)%3)]
 R=[a for a,x in roots.items() if all((y@m@x)%3==0 for y in U)]
 print('sizes',len(U),len(R), 'whole',not np.any(g@g+g+I))
 h=[v for v in W if all(not np.any((v@x-x)%3) for x in U)]
 print('stabilizer',len(h))


