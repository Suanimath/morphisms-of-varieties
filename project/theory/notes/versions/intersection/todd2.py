from check_todd import *
def skew(L,mu):
    n=sum(L)-sum(mu)
    if n<0: return 0
    mu=tuple(mu)+(0,)*(len(L)-len(mu))
    if any(mu[i]>l for i,l in enumerate(L)) or len(mu)>len(L):return 0
    return fac(n)*det([[F(1,fac(v)) if (v:=l-i+j-mu[j])>=0 else F(0) for j in range(len(L))] for i,l in enumerate(L)])
def vals(n):
    for L in partitions(n):
        d=skew(L,())
        s=lambda m:skew(L,m)/d
        t=sch(L,T)/d
        y=s([1,1])
        z=s([2,2])+s([2,1,1])+s([1]*4)
        yield (*[F(x) for x in (y,z,t)],L,s)
if __name__=='__main__':
 for y,z,t,L,s in vals(6):
    print(''.join(map(str,L)), y,z, t*fac(6),*[s([k]) for k in (2,3,4,5,6)])
