"""Exact E7/0000200 computations used by L32-L34. Run python -B verify_e7_net.py.
Input: 30 weights of Lambda^2 U tensor W and E7 Bourbaki labels.
Small integer matrices in permutation reduction, then exact QQ ranks."""
from net_axis import *
from net_slice import slicebasis

def tensor(words):
    return {tuple(map(int,w)):1 for w in words.split()}

# Characteristic-candidate open witnesses, in the order in net_support.hs.
# "ijm" denotes e_i wedge e_j times w_m. All coefficients are 1.
open_nets=[
'232 240 341',
'142 340 241 232',
'340 231 142',
'122 240 131 342',
'340 042 241 132',
'241 131 340 032 142',
'132 341 022 140',
'132 042 240 231 141',
'231 141 122 032 240',
'122 240 131 042 230',
'131 230 041 142 022',
'120 141 012 242 340 031']

def verify_table():
    r=set(normalized_parts())
    assert len(r)==24
    good=[]
    assert {h for h in r if not hasodd(hspace(h))}=={h for d,h in hs}
    for (d,h),words in zip(hs,open_nets,strict=True):
        S=hspace(h)
        z=tensor(words)
        assert set(z)<=set(S)
        assert matrix(z,allroots(h),S).to_DM().rank()==len(S)
        assert pdim(z)==d
        if not hasodd(z): good.append(d)
        print(d,h,words,'odd' if hasodd(z) else '?')
    assert good==[15,19,23,24,27,28,30]
    assert coord((0,0,0,0,2,0,0))==(6,6,6,6,6,-10,-10,-10)
    for j in range(7):
        row=coord(tuple(C[i][j] for i in range(7)))
        assert row==(coroot((3,4,2)) if j==4 else T[j])
def verify_axes():
    D={
    '0000020':[(23,'042 240 132 231'),(23,'012 130 031 141 020')],
    '0001000':[(22,'340 042 241 132'),(25,'031 130 121 040 022')],
    '0010000':[(17,'341 132 242'),(27,'240 130 121 041 022')],
    '0100001':[(19,'142 340 241 232'),(26,'120 041 032 131')]}
    for d,e,u,v in axes():
        if poschar(d) not in D: continue
        for h,(j,words) in zip((u,v),D.pop(poschar(d))):
            z=tensor(words)
            S=hspace(h)
            assert set(z)<=set(S)
            assert matrix(z,allroots(h),S).to_DM().rank()==len(S)
            assert pdim(z)==j
            print('axis',h,j,words,pf(net(z)))
            if j==26:
                basis,B=slicebasis(z,u)
                assert basis==[((1,4,2),2),((2,4,1),2),((2,4,2),3),((3,4,0),2)]
                for ent,val in [((0,1,0,0),28),((1,1,-1,0),28),((1,0,0,1),28)]:
                    assert pdim(z|{t:k for (t,r),k in zip(basis,ent)})==val
                print('slice',pf(net(z|{t:k for (t,r),k in zip(basis,s.symbols("a b c d"))})))
    assert not D
if __name__=='__main__':
    verify_table()
    verify_axes()
