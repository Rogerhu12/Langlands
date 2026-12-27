"""Enumerate spin-fourteen sign patterns, with a nonzero A axis."""
import itertools
def xor(v):
    a=0
    for i in v:a^=i
    return a
def enum(limit):
    # blocks (kind, dimension of Weil constituent, determinant, paired)
    # x: symplectic with size-two Deligne, y: orthogonal with sizes 3 and 1
    # f: orthogonal with size 1. beta=1
    choices=[]
    for k in 'xyf':
        for n in (1,2,4,6,8,10,12,14):
            if n==1:
                if k!='x':
                    choices+=[((k,n,d,1),(k,n,d^1,1)) for d in (0,2)]
                continue
            for d in ([0] if k=='x' else [1,2,3] if n==2 else range(4)):
                if k=='x' or n!=2 or d==1: choices+=[((k,n,d,0),)]
                if not(k!='x' and n==2 and d==1):choices+=[((k,n,d,1),)*2]
    def rec(j,left,a):
        if left==0:
            yield a
            return
        for i in range(j,len(choices)):
            c=choices[i]
            k,n,d,sw=c[0]
            n1=n*{'x':2,'y':4,'f':1}[k]*len(c)
            if n1>left: continue
            if n==1 and any(v[1:3]==(1,d) for v in a):continue
            yield from rec(i,left-n1,a+c)
    out={}
    for data in rec(0,limit,()):
        act=sum(n*(2 if k=='x' else 4) for k,n,d,p in data if k!='f')
        if act==0:continue
        rel=[];active=[];perm=[]; v=0
        for j,(k,n,d,p) in enumerate(data):
            w=2 if k=='y' else 1
            if k!='f':active.append(((1<<w)-1)<<len(rel))
            start=len(rel)
            for z in range(w):
                rel.append(d+4*(n%2))
                perm.append((start+(w if not v else -w)*p)+z)
            v^=p
        assert not v
        def syndrome(a):return xor(d for i,d in enumerate(rel) if a>>i&1)
        allsign=(1<<len(rel))-1
        if syndrome(allsign): continue
        def action(a):return sum(((a>>i)&1)<<perm[i] for i in range(len(rel)))
        V={a for a in range(1<<len(rel)) if not syndrome(a)}
        if len(V)<=8:continue
        def span(v):
            r={0}
            for x in v:r.update({y^x for y in r})
            return r
        m=span([allsign]+[x^action(x) for x in V])
        if len(m)<=2:continue
        b=span([allsign]+[x^action(x) for x in active])
        if b==m: continue
        if any(xor(y) in m for e in range(1,len(active)+1,2)
                for y in itertools.combinations(active,e)):continue
        out[data]=(len(V)//2,len(m)//2,len(b)//2)
    print(limit,len(out))
    for data,info in out.items():
        print(' '.join('%s%d.%d%s'%(k,n,d,'*' if p else '') for k,n,d,p in data),info)
if __name__=='__main__':enum(14)
