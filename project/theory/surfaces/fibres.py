"""Enumerate all marked Kodaira placements in K7, pp.29–35.

Python 3.10+, no extra packages. Graphs and intersection forms are read
from the mathematical descriptions, without author-supplied list files.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations,product
from fractions import Fraction


def add(*vectors):
    return tuple(map(sum,zip(*vectors)))


def scale(x,n):
    return tuple(n*a for a in x)


def dot(x,y):
    return x[0]*(y[1]-2*y[0])+x[1]*y[0]-sum(a*b for a,b in zip(x[2:],y[2:]))


S,f,*e = [tuple(int(i==j) for j in range(10)) for i in range(10)]
e = [None]+e
P = (2,4)+(-1,)*8
C = e[2]
T = (6,12,-3,-3,-3,-3,-4,-3,-2,-1)
def sub(x,*ys):
    return add(x,*(scale(y,-1) for y in ys))
Af,Am,An,J,U,V,N = (sub(f,e[3],e[4]),S,sub(f,e[1],e[2]),sub(e[1],e[2]),
                    sub(e[5],e[6]),sub(e[7],e[8]),sub(e[3],e[4]))
marks=(Af,Am,An,J,U,V,N)
basis=(P,C,T)+marks


def inverse():
    rows=[[Fraction(dot(b,v)) for v in (S,f,*e[1:])]+[Fraction(i==j) for j in range(10)]
          for i,b in enumerate(basis)]
    det=1
    for i in range(10):
        j=next(j for j in range(i,10) if rows[j][i])
        if j!=i:
            rows[i],rows[j]=rows[j],rows[i]
            det*=-1
        pivot=rows[i][i]
        det*=pivot
        rows[i]=[a/pivot for a in rows[i]]
        for j in range(10):
            if j!=i and rows[j][i]:
                rows[j]=[x-rows[j][i]*y for x,y in zip(rows[j],rows[i])]
    assert abs(det)==16
    assert all((8*a).denominator==1 for row in rows for a in row[10:])
    return tuple(tuple(int(8*a) for a in row[10:]) for row in rows)


inv=inverse()


def histories():
    root=add(scale(P,15),scale(C,4),scale(T,6),scale(Af,3),scale(Am,6),
             An,scale(J,2),scale(U,7),scale(V,3),scale(N,4))
    assert root==scale((9,17,-4,-4,-4,-5,-4,-5,-3,-3),8)
    start=(An,C,J,Af,N,e[4])
    states=[(start,())]
    for k in range(5,9):
        new=[]
        for B,H in states:
            options=[(f,)]+[(b,) for b in B if b!=C]
            options.extend((b,c) for b,c in combinations(B,2) if C not in (b,c) and dot(b,c)>0)
            for chosen in options:
                if k%2==0 and e[k-1] not in chosen:
                    continue
                transformed=tuple(sub(b,e[k]) for b in chosen)
                if any(dot(b,b)<-2 or dot(b,T)<0 for b in transformed):
                    continue
                B2=tuple(b for b in B if b not in chosen)+transformed+(e[k],)
                new.append((B2,H+(chosen,)))
        states=new
        assert len(states)==[1,1,4,5][k-5]
    out={}
    for B,H in states:
        assert set((An,C,J,Af,N,U,V))<=set(B)
        if H[2]==(f,):
            label=1 if len(H[3])==1 else 4
        else:
            label={(e[4],):8,(sub(f,e[5]),):11,(e[6],):14}[H[2]]
        out[label]=B
    assert set(out)=={1,4,8,11,14}
    assert sub(e[4],e[7]) in out[8] and sub(f,e[5],e[7]) in out[11]
    assert add(T,S,U,Af,N,sub(e[4],e[7]),V)==(7,13,-3,-3,-3,-4,-3,-4,-2,-2)
    assert add(An,Af,U,V,S,sub(f,e[5],e[7]))==(1,3,-1,-1,-1,-1,0,-1,0,-1)
    print("Conic histories [1,1,4,5], equations (20),(28),(29) verified")
    return out


def graph(name,cost,mu,edges,multi=False):
    n=len(mu)
    G=[[-2 if i==j else 0 for j in range(n)] for i in range(n)]
    for a,b in edges:
        G[a][b]+=1
        G[b][a]+=1
    assert all(sum(x*y for x,y in zip(row,mu))==0 for row in G)
    return name,cost,tuple(mu),tuple(tuple(row) for row in G),multi


def graphs():
    for n in range(2,12):
        edges=[(i,(i+1)%n) for i in range(n)]
        yield graph(f"I{n}",n,[1]*n,edges,True)
        if n in (2,3):
            yield graph("III" if n==2 else "IV",n+1,[1]*n,edges)
    for n in range(6):
        edges=[(i,i+1) for i in range(n)]+[(0,n+1),(0,n+2),(n,n+3),(n,n+4)]
        yield graph(f"I{n}*",n+6,[2]*(n+1)+[1]*4,edges)
    for name,cost,center,arms in (("IV*",8,3,((2,1),)*3),
                                  ("III*",9,4,((2,),(3,2,1),(3,2,1))),
                                  ("II*",10,6,((3,),(4,2),(5,4,3,2,1)))):
        mu=[center]
        edges=[]
        for arm in arms:
            prev=0
            for z in arm:
                edges.append((prev,len(mu)))
                prev=len(mu)
                mu.append(z)
        yield graph(name,cost,mu,edges)


def placements(G,mask):
    labels=([0,1,2] if mask&1 else [])+[i for i in range(3,7) if mask&(1<<(i-2))]
    if len(labels)>len(G):
        return
    def place(mapped):
        pos=len(mapped)
        if pos==len(labels):
            yield dict(zip(labels,mapped))
            return
        key=labels[pos]
        for i,row in enumerate(G):
            if all(row[j]==int(key<3 and old==key-1) for old,j in zip(labels,mapped)):
                yield from place(mapped+[i])
    yield from place([])


@lru_cache(None)
def coins(masses,degree):
    if degree==0:
        return 0
    if degree<0:
        return -1000
    return max((1+coins(masses,degree-m) for m in masses),default=-1000)


def enriques(mu,marked,m):
    left=tuple(sorted({mv for i,mv in enumerate(mu) if i not in marked.values()}))
    Cint=sum(mu[v] for label,v in marked.items() if label in (2,3))
    Tint=sum(mu[v] for label,v in marked.items() if label in (4,5))
    if coins(left,2//m-Cint)<0:
        return None
    mx=coins(left,4//m-Tint)
    if mx<0:
        return None
    return 4-mx-sum(label in (4,5) for label in marked)


@lru_cache(None)
def candidates(edges,conic):
    out=[]
    for c,t in product(range(4),range(7)):
        v=(0,c,t)+edges
        coords=tuple(sum(x*y for x,y in zip(row,v)) for row in inv)
        if any(x%8 for x in coords):
            continue
        b=tuple(x//8 for x in coords)
        assert tuple(dot(b,z) for z in basis)==v
        if dot(b,b)==-2 and all(a==b or dot(a,b)>=0 for a in conic):
            out.append(b)
    return tuple(out)


def rational(mu,G,mp,conic):
    placed={v:marks[j] for j,v in mp.items()}
    opts=[]
    for i,row in enumerate(G):
        if i in placed:
            entries=(placed[i],)
        else:
            entries=candidates(tuple(row[mp[k]] if k in mp else 0 for k in range(7)),conic)
        if not entries:
            return []
        opts.append(entries)
    return opts


def pack(options):
    solutions=[]
    def rec(todo,need_multi,E,c,t,taken):
        if E<0 or c<0 or t<0 or need_multi<0:
            return
        if todo==0:
            if need_multi==0:
                solutions.append(taken)
            elif c>=2 and t>=4:
                solutions.append(taken+("formal",))
            return
        first=todo&-todo
        for key,(mask,name,m,cost,rc,rt) in options.items():
            if mask&todo==mask and mask&first:
                rec(todo^mask,need_multi-(m==3),E-cost,c-rc,t-rt,taken+(key,))
    rec(31,1,11,3,7,())
    return solutions


def check_forced_pencils(case,options,packs):
    """Extract actual marked summands, including all reducible G representatives."""
    if case==4:
        @lru_cache(None)
        def euler(mask):
            if not mask:
                return 0
            return min(cost+euler(mask^subset)
                       for subset,_,_,cost,_,_ in options.values() if mask&subset==subset)
        assert euler(31)==12
        return
    W=sub(e[6],e[7])
    types=Counter()
    for family in packs:
        key,=[key for key in family if key!="formal" and options[key][1].endswith("*")]
        _,name,m,_,_,_=options[key]
        assert m==1
        types[name]+=1
        fixed=Counter(dict(key))
        if case==1 and name=="I1*":
            needed={S:2,Af:1,An:1,U:1,V:1}
            degree=2
            expected=(2,5,-1,-1,-1,-1,-2,-1,-2,-1)
        elif case==1 and name in ("I0*","I4*"):
            needed={J:1,U:1,V:1,N:1}
            degree=2
            expected=(3,6,-2,-1,-2,-1,-2,-1,-2,-1)
        elif case==14 and name=="I1*":
            needed={W:2,J:1,N:1,U:1,V:1}
            degree=2
            expected=(3,6,-2,-1,-2,-1,-2,-2,-1,-1)
        else:
            assert case==14 and name=="III*"
            needed={J:2,Af:3,S:2,An:1,V:3,W:2,U:1}
            degree=4
            expected=(1,2,-1,0,0,0,-1,-1,-1,0)
        fixed.subtract(needed)
        assert all(weight>=0 and weight%degree==0 for weight in fixed.values())
        assert add(*(scale(vec,weight//degree) for vec,weight in fixed.items()))==expected
    assert types=={1:{"I0*":2,"I1*":5,"I4*":2},14:{"I1*":2,"III*":2}}[case]


def main():
    conics=histories()
    cases=(1,4,14)
    stats=Counter()
    opts={case:{} for case in cases}
    raw=1
    compressed={(0,True,0,2)}
    cheap=set()
    count=0
    for name,cost,mu,G,multi in graphs():
        for mask in range(1,32):
            for mp in placements(G,mask):
                count+=1
                for m in ((1,2) if multi else (1,)):
                    rt=enriques(mu,mp,m)
                    if rt is None:
                        continue
                    raw+=1
                    compressed.add((mask,m==2,cost,rt))
                    weight=4*(mask&1)+2*(mask>>1).bit_count()
                    if cost<weight:
                        cheap.add((name,mask,m,cost,rt))
                for case in cases:
                    lists=rational(mu,G,mp,conics[case])
                    if not lists:
                        continue
                    stats[case,"candidate"]+=1
                    for xs in product(*lists):
                        if any(dot(xs[i],xs[j])!=G[i][j]
                               for i,j in combinations(range(len(G)),2)):
                            continue
                        total=add(*(scale(x,n) for x,n in zip(xs,mu)))
                        if total==P and multi:
                            m=3
                        elif total==scale(P,3):
                            m=1
                        else:
                            continue
                        stats[case,"complete"]+=1
                        rc=3-sum(dot(C,x) for x in xs)
                        rt=6-sum(dot(T,x) for x in xs)
                        key=tuple(sorted(zip(xs,mu)))
                        if key not in opts[case] or cost<opts[case][key][3]:
                            opts[case][key]=(mask,name,m,cost,rc,rt)
    print("Placements",count,"Enriques",raw,len(compressed),sorted(cheap))
    assert count==36186 and raw==42495 and len(compressed)==519
    assert {(a,b) for a,b,_,_,_ in cheap}=={
        ("I1*",19),("I3*",23),("I3*",27),("I5*",31),("III*",23),("III*",27)}
    assert all(m==1 and rt==2 for a,b,m,cost,rt in cheap)
    results={}
    for case in cases:
        solutions=pack(opts[case])
        check_forced_pencils(case,opts[case],solutions)
        line=(stats[case,"candidate"],stats[case,"complete"],len(opts[case])+1,len(solutions))
        print(case,line)
        assert line=={1:(236,168,23,9),4:(132,88,13,0),14:(116,56,12,4)}[case]
        results[case]=(opts[case],solutions)
    return results


if __name__=="__main__":
    main()
