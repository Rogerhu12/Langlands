"""Check coarse determinant screen, and root chains that obstruct small fixed groups."""
from pathlib import Path
from runpy import run_path
import numpy as np
from collections import Counter
p=Path(__file__).resolve().parent
f=run_path(str(p/'R296-relative-determinants.py'))
def chain(R,A,J,k):
    B=np.zeros((len(R),8),dtype='int64');B[:,list(J)]=np.array(R)
    V=B@np.array(f['sp'].Matrix(A).inv(),dtype='int64') # E8 only
    assert np.array_equal(V@A,B)
    def find(path):
        if len(path)==k:return path
        for i in range(len(V)):
            cor=list(B[i]@V[path].T)
            if not path or cor==[0]*(len(path)-1)+[-1]:
                y=find(path+[i])
                if y:return y
    path=find([])
    assert path
    for i in range(k):
        for j in range(i,k):
            assert tuple(sum((B[t,list(J)] for t in path[i:j+1]))) in R
    return [tuple(map(int,V[i])) for i in path]
if __name__=='__main__':
    out=[];numbers=Counter()
    for name in ('F4','E6','E7','E8'):
        for x in f['lattices'](name):
            numbers[name]+=1
            ok=f['inspect'](x)
            if ok and max(ok)>4*min(ok):
                out.append((name,x[1],tuple(sorted(ok))))
                if x[1] in ('12','13','123','1356'):
                    c={'12':5,'13':5,'123':2,'1356':1}[x[1]]
                    print('positive chain',x[1],chain(x[5],x[6],x[3],c))
    print('checked',numbers)
    print('excesses',out)
    assert {(a,b) for a,b,_ in out}=={('E8',b) for b in ('12','13','123','1356','1257')}
