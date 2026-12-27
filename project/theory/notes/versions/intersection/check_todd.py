from fractions import Fraction as F
from math import factorial as fac
from functools import lru_cache
def partitions(n,k=None):
    if n==0:
        yield ()
    for m in range(min(k or n,n),0,-1):
        for l in partitions(n-m,m):
            yield (m,)+l
@lru_cache(None)
def T(j):
    if j<0: return 0
    return F(1) if not j else sum(F((-1)**(i+1),fac(i+1))*T(j-i) for i in range(1,j+1))
def det(A):
    a=F(1)
    for i,row in enumerate(A):
        k=next((j for j in range(i,len(A)) if A[j][i]),None)
        if k is None:return F(0)
        if i!=k:A[i],A[k]=A[k],A[i];a=-a
        p=A[i][i]
        a*=p
        for j in range(i+1,len(A)):
            if A[j][i]:
                q=F(A[j][i])/p
                A[j]=[u-q*v for u,v in zip(A[j],A[i])]
    return a
def sch(L,fun):
    return det([[fun(l-i+j) for j in range(len(L))] for i,l in enumerate(L)])
def calc(n):
    c=F(n,2*(n+1))
    v=[]
    for L in partitions(n):
        d=fac(n)*sch(L,lambda x: F(1,fac(x)) if x>=0 else F(0))
        t=sch(L,T)/d
        u=F(1,2)-F(sum(j-i for i,l in enumerate(L) for j in range(l)),n*(n-1))
        v.append((u,t,L))
    opt=min([(t,L,L) for u,t,L in v if u>=c]+[((u1-c)/(u1-u2)*t2+(c-u2)/(u1-u2)*t1,L1,L2) for u1,t1,L1 in v for u2,t2,L2 in v if u2<c<u1])
    val,L1,L2=opt
    slope=max([F(0)]+[(t-val)/(u-c) for u,t,L in v if u<c])
    assert all(t>=val+slope*(u-c) for u,t,L in v)
    print(n,opt,"slope",slope)
    return v
if __name__=="__main__":
    for n in range(2,14): calc(n)
