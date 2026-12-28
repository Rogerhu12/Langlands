"""Check N184 independently, on every standard Levi, without conjugacy reduction.
Python >= 3.10 and numpy. Matrices act on simple coroot columns.
"""
from itertools import combinations, chain
from collections import deque, Counter
from pathlib import Path
import json
import numpy as np

def dynkin(r):
    c=2*np.eye(r,dtype=np.int64)
    for i,j in [(1,3),(2,4)] + [(i,i+1) for i in range(3,r)]:
        c[i-1,j-1]=c[j-1,i-1]=-1
    eye=np.eye(r,dtype=np.int64)
    refl=[eye-np.outer(eye[i],c[i]) for i in range(r)]
    p={6:3,7:2}[r]
    # columns are fundamental-weight evaluations, kernel vector gives a central generator
    choices=np.indices((p,)*r,dtype=np.int64).reshape(r,-1).T
    ker=choices[~np.any((choices@c)%p,axis=1)]
    assert len(ker)==p
    z=ker[1]
    # Simple reflections generate all roots. The unique dominant root is highest.
    roots={tuple(eye[0])}
    todo=deque(roots)
    while todo:
        a=todo.popleft()
        for s in refl:
            b=tuple(s@a)
            if b not in roots:
                roots.add(b)
                todo.append(b)
    roots=np.array(sorted(roots),dtype=np.int64)
    assert len(roots)=={6:72,7:126}[r]
    top,=roots[np.all(roots@c>=0,axis=1)]
    # Every root occurs as an image of top, with one specific transporter.
    trans={tuple(top):(eye,eye)}
    todo=deque(trans)
    while todo:
        a=todo.popleft()
        x,y=trans[a]
        for s in refl:
            b=tuple(s@a)
            if b not in trans:
                trans[b]=(s@x,y@s)
                todo.append(b)
    assert len(trans)==len(roots)
    L=[trans[tuple(e)][0] for e in eye]
    Linv=[trans[tuple(e)][1] for e in eye]
    # W_top is the standard parabolic perpendicular to top.
    zero=np.where(c@top==0)[0]
    mats=[eye]
    seen={eye.tobytes()}
    for x in mats:
        for i in zero:
            y=refl[i]@x
            if y.tobytes() not in seen:
                mats.append(y)
                seen.add(y.tobytes())
    stab=np.array(mats,dtype=np.int64)
    assert len(stab)*len(roots)=={6:51840,7:2903040}[r]
    assert np.all(stab@top==top)
    return c,p,z,roots,L,Linv,stab

def determinant(a):
    # det via the Newton identities in integer arithmetic, in batches.
    n,k,_=a.shape
    tr=[0]
    v=np.broadcast_to(np.eye(k,dtype=np.int64),a.shape)
    e=[np.ones(n,dtype=np.int64)]
    for j in range(1,k+1):
        v=v@a
        tr.append(v.trace(axis1=-1,axis2=-2))
        num=sum((-1)**(i-1)*tr[i]*e[j-i] for i in range(1,j+1))
        assert not np.any(num%j)
        e.append(num//j)
    return e[-1]

def all_masks(r):
    c,p,z,roots,L,Linv,stab=dynkin(r)
    eye=np.eye(r,dtype=np.int64)
    # Verify every mask with nonzero M_der and at least two omitted roots.
    for I in chain.from_iterable(combinations(range(r),k) for k in range(1,r-1)):
        I=list(I)
        J=[j for j in range(r) if j not in I]
        R=roots@c
        R=R[np.all(R[:,I]==0,axis=1)][:,J]
        assert not np.any((R@z[J])%p)
        H=[]
        for j in I:
            trial=L[j]@stab@Linv[I[0]]
            # The first column in I has image j. All the others must be positive simple in I.
            if len(I)>1:
                cols=trial[:,:,I[1:]]
                simple=np.sum(np.abs(cols),axis=1)==1
                inI=cols[:,I,:].sum(axis=1)==1
                trial=trial[np.all(simple & inI,axis=1)]
            H.append(trial)
        H=np.concatenate(H)
        assert np.all(np.abs(H)<=4)
        G=H[:,J,:][:,:,J].transpose(0,2,1)
        # q^* on X^*(T), hence the transpose.
        assert not np.any((z[J]@G-z[J])%p)
        ident=np.eye(len(J),dtype=np.int64)
        found=Counter()
        remaining=G
        for m in ((6,) if r==6 else (4,6)):
            gp=np.broadcast_to(ident,remaining.shape)
            num=np.zeros_like(gp)
            for k in range(m):
                num+=(m-1-k)*gp
                gp=gp@remaining
            test=np.all(gp==ident,axis=(1,2))
            g=remaining[test]
            remaining=remaining[~test]
            num=num[test]
            if not len(g):
                continue
            M=ident-g
            d=determinant(M)
            assert np.all(d>=0)
            sel=d>0
            M=M[sel]
            num=num[sel]
            d=d[sel]
            assert np.all(M@num==m*ident)
            pre=num@R.T
            # beta is forbidden if (1-q^*)^{-1}beta is integral and kills z.
            bad=np.all(pre%m==0,axis=1) & ((z[J]@pre)%(m*p)==0)
            found.update(map(int,d[~np.any(bad,axis=1)]))
        name=''.join(str(i+1) for i in I)
        yield (name,dict(sorted(found.items())),len(H),len(R)//2)

def main():
    out={}
    for rank in [6,7]:
        data=list(all_masks(rank))
        out['E'+str(rank)]=data
        assert len(data)==2**rank-2-rank
        print('E'+str(rank),len(data),'masks  nonempty',sum(bool(count) for _,count,_,_ in data))
        print('possible positive sets',sorted(set(tuple(c) for _,c,_,_ in data)))
        bad=[(mask,c) for mask,c,_,_ in data if c and
             max(c)>=(4 if rank==6 else 5)*min(c)]
        print('exceptions',bad)
        if rank==6:
            assert not bad
        else:
            for mask,c in bad:
                i,j=map(int,mask)
                assert j==i+1 and i>=3 or (i,j) in [(1,3),(2,4)]
                assert set(c)=={6,32}
                # A2 has perpendicular root system A5, with a chain of length two.
                C,p,z,roots,*_=dynkin(7)
                S=roots[np.all((roots@C)[:,[i-1,j-1]]==0,axis=1)]
                assert len(S)==30 and np.any(S@C@S.T==-1)
    logfile=Path(__file__).with_suffix('.json')
    logfile.write_text(json.dumps(out,indent=1),encoding='utf-8')
if __name__=='__main__':
    main()
