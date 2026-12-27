"""Check the extra determinant-2 test in E8 with Levi 1257."""
from pathlib import Path
from runpy import run_path
from itertools import combinations
from collections import Counter,deque
import numpy as np
import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form
f=run_path(str(Path(__file__).with_name('R296-relative-determinants.py')))
def run():
    name,number,I,J,gs,R,A=next(x for x in f['lattices']('E8') if x[1]=='1257')
    assert np.array_equal(A[np.ix_(I,I)],2*np.eye(4,dtype='int64'))
    P=sp.Matrix(A).inv()
    E=np.eye(8,dtype='int64')
    members={E.tobytes():E}; queue=deque([E])
    while queue:
        x=queue.popleft()
        for g in gs:
            y=g@x
            if y.tobytes() not in members:
                members[y.tobytes()]=y;queue.append(y)
    assert len(members)==384
    det2=[g for g in members.values() if (sp.eye(4)-sp.Matrix(g[np.ix_(J,J)])).det()==2]
    print("ambient",len(members),"det 2",len(det2))
    print("permutations",Counter(tuple(int(np.argmax(g[:,i]))+1 for i in I) for g in det2))
    for m in range(1,5):
        for B in combinations(I,m):
            X=P.extract(J,J).inv()*P.extract(J,J+B)
            l=sp.ilcm(*[int(sp.denom(x)) for x in X])
            H=hermite_normal_form((l*X).applyfunc(int))/l
            Hi=H.inv()
            R1=Hi*sp.Matrix(R).T
            assert all(x.is_Integer for x in R1)
            n=ok=0
            for g in det2:
                if set(int(np.argmax(g[:,i])) for i in B)!=set(B):continue
                w=Hi*sp.Matrix(g[np.ix_(J,J)]).T*H
                assert all(x.is_Integer for x in w)
                n+=1
                F=(sp.eye(4)-w).inv()*R1
                if any(all(x.is_Integer for x in F[:,j]) for j in range(F.cols)):continue
                ok+=1
            print(''.join(str(i+1) for i in B),n,ok)
if __name__=='__main__':run()
