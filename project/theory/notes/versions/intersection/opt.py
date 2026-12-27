from todd2 import *
def actual(n):
    v=list(vals(n)); c=F(n,2*(n+1))
    # inequalities average x =y−c≥0 and y'=z−2cy+c²≥0
    rows=[(y-c,z-2*c*y+c*c, t*fac(n)*F(n+1), L) for y,z,t,L,s in v]
    extra=[(-1,0,0,"MY"),(0,-1,0,"HR")]
    # variables slope1,2 and lower value
    eqs=[(x,y,F(1),z,L) for x,y,z,L in rows]+[(x,y,F(0),t,L) for x,y,t,L in extra]
    from itertools import combinations
    out=None
    for A in combinations(eqs,3):
        d=det([list(row[:3]) for row in A])
        if not d:continue
        t1,t2,u=[det([[F(row[3] if z==k else row[z]) for z in range(3)] for row in A])/d for k in range(3)]
        if t1<0 or t2<0 or (out and u<=out[-1]): continue
        if all(x*t1+y*t2+u<=t for x,y,t,L in rows):
            out=([row[4] for row in A],t1,t2,u)
    print(n,out)
for i in range(4,10):actual(i)
