from collections import Counter

# orbit block [class C(single orth),A(orth quad),B(sympl double),dim,det,length]
# theta=1 on F2^2; wt of repeated x means total vector space cost
def block_options(n):
    for tag,t in [('C',1),('A',4),('B',2)]:
        for d in [1]+list(range(2,n//t+1,2)):
            if d==1 and tag=='B': continue
            for orbit in ([2] if d==1 else [1,2]):
                if d*t*orbit>n: continue
                dets=[0,2] if d==1 else ([0] if tag=='B' else ([1,2,3] if d==2 else range(4)))
                for det in dets:
                    if tag=='C' and d==2 and orbit==2 and det==1:continue
                    yield (tag,d,det,orbit), d*t*orbit
def profiles(n):
    opts=list(block_options(n))
    def rec(i,t,S):
        if not t:
            yield S
        for j in range(i,len(opts)):
            o,v=opts[j]
            if t<v:continue
            if o[1]==1 and any(a[1:3]==o[1:3] for a in S):continue
            yield from rec(j,t-v,S+[o])
    yield from rec(0,n,[])
def main(n,extra):
    counts=Counter()
    examples={}
    for profile in profiles(n):
        k=sum(o for t,d,b,o in profile if t!='C')
        if k==0:continue
        # distinct fixed orthogonal planes with det != theta are unique
        odd=any(d==1 for t,d,b,o in profile)
        klein=[b for t,d,b,o in profile if t!='B' and d==2 and o==1 and b!=1]
        if len(set(klein))!=len(klein): continue
        if odd and len(klein)>1:continue
        if extra=='pair':
            if any(t[1]==1 and t[2]==2 for t in profile): continue
        ps=[(t,d,b^(i*(d%2))) for t,d,b,o in profile for i in range(o)]
        ps+=([(1,1,2),(1,1,3)] if extra=='pair' else [(1,2,extra)] if isinstance(extra,int) else [])
        sw=[]; j=0
        for t,d,b,o in profile:
            if o==2: sw.append((j,j+1))
            j+=o
        if extra=='pair':sw.append((j,j+1))
        x=[j for j,(t,d,b) in enumerate(ps) if t!='B']
        
        C=sum(1<<j for j in x if ps[j][0]=='C')
        def det(X):
            z=0
            for j in x:
                t,d,b=ps[j]
                if X>>j&1:z^=(d%2)*4|b
            return z
        if det(C):continue
        X=set()
        for p in range(1<<len(x)):
            h=sum(1<<j for i,j in enumerate(x) if p>>i&1)
            if not det(h):X.add(h)
        J={sum((1<<i)+(1<<j) for i,j in sw if ((h>>i)^(h>>j))&1) for h in X}
        if extra!='z' and C in J and k%2: continue
        if len(J)==1:continue
        Y_all_paired=all(o==2 for t,d,b,o in profile if t!='C')
        if extra!='z' and J=={0,C} and Y_all_paired:continue
        kind=(k,len(X),len(J),C in J,Y_all_paired)
        counts[kind]+=1
        examples.setdefault(kind, []).append(profile)
    print(n,extra, sum(counts.values()))
    for kind,cnt in sorted(counts.items()):
        print(kind,cnt,'=',examples[kind][:18])
if __name__=="__main__":
    for n in [10]:
        for extra in ['z','pair',1,2]:main(n,extra)





