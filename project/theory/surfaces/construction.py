"""Exact arithmetic for the order-four construction, K7 pp. 5–13.

Algebraic identities and intersection data are tested here. Formation of
a model, smoothness of a cover and linear equivalences are separate issues.
"""
import sympy as sp
from sympy import I as i, Rational as R


t,T,x,y,r,v,A,s=sp.symbols("t T x y r v A s")
q=(4*T+1)/5
c=2*i/5
d=5*r**2-4
n=5*r**2-10*r+4
m=-5*r**2+8*r-4
a=(44-8*i)/25
b=-(24+32*i)/25
kappa=-(1+i)/2
sigma2=(1+2*i)/5


def equal(lhs,rhs=0):
    diff=sp.cancel(lhs-rhs)
    assert diff==0,sp.factor(diff)


def local(u):
    """Reduce all functions at the tacnode in Q(i)[sigma]/(sigma^2-sigma2)."""
    A0,B0=sp.cancel(u).as_numer_denom()
    def rem(p):
        return sp.rem(p,s**2-sigma2,s,domain=sp.QQ_I)
    assert rem(B0)!=0
    return rem(rem(A0)*sp.invert(rem(B0),s**2-sigma2,s,domain=sp.QQ_I))


def quartic():
    equal(m**2,(4*n**2+d**2)/5)
    equal(m-d,r*(n-d))
    equal(n+d,10*r*(r-1))
    equal(n-d,-2*(5*r-4))
    equal(q*(q-1)*(q-T),c**2*q*(T-1)**2)
    equal(((m/d+1)*(x-1))/((n/d)**2-1),-2*d*(x-1)/(5*r*(5*r-4)))
    B=v**2/q-q+1+T
    W=A*(T-1)-v**2/q-T+q+1
    # Intersect the chord through -P with the cubic.
    J=T+2*v*c*(T-1)+v**2+q**2-(1+T)*q
    equal(J,(v+c*(T-1))**2)
    equal(x*(x-1)*(x-T)-(v*(x-q)-c*q*(T-1))**2/q,(x-q)*(x**2-B*x+J))
    F=(-R(4,5)*v**4+q*((56*T+64)/25-2*A)*v**2+16*i*q**3*v/5
       +q**2*((T-1)*A**2+2*(6-T)*A/5-(68*T**2-16*T+148)/125))
    equal(F,-4*q**3*((B**2-W**2/q)/4-J)/(T-1))
    # A=g0+iota^*g0 follows from x+x'=B, s(x-x')=W.
    equal(W+B-2,A*(T-1))
    Q4=(7604*t**4+(-4192+13832*i)*t**3+(-12808-1476*i)*t**2
        +(-3268-5252*i)*t-301-984*i)
    gamma=-4096*(2912125-7038000*i)/58013916015625
    line={A:a+b*t,T:t**2}
    D=sp.discriminant(F.subs(line),v)
    equal(D,-256*R(4,5)*q.subs(T,t**2)**8*gamma*(t-kappa)**4*Q4)
    v0=-(3+i)/10
    A0=(8+4*i)/5
    pt={T:i/2,A:A0,v:v0}
    equal(kappa**2,i/2)
    equal(a+b*kappa,A0)
    residual=v**2-(3+i)*v/5+R(4,25)+31*i/50
    equal(F.subs({T:i/2,A:A0}),-R(4,5)*(v-v0)**2*residual)
    equal(sp.diff(F,v,2).subs(pt),-(16+32*i)/25)
    equal(sp.diff(F,A).subs(pt),(6-8*i)/25)
    equal(sp.discriminant(residual,v),(-8-56*i)/25)
    assert sp.expand(residual.subs(v,v0))!=0
    red=sp.Poly(Q4.xreplace({i:sp.Integer(10)}),t,modulus=101).monic()
    assert red.as_expr()==t**4+35*t**2-50*t+16
    assert int(red.discriminant())%101==66
    assert [int(red.eval(j))%101 for j in (0,1,-1,5,-5,45)]==[16,2,1,54,49,87]
    X=R(1,2)+(i-R(1,2))*s
    Y=(1-i)/4+(1+3*i)*s/4
    ell=local((Y+c*s*(kappa**2-1))/(X-sigma2))
    assert local(Y**2-X*(X-1)*(X-kappa**2))==0
    assert local(s*ell-v0)==0
    assert local(s*(2*X-ell**2+sigma2-kappa**2-1))==-1
    assert local((-1+ell**2+kappa**2-sigma2-1)/(kappa**2-1)-A0)==0
    print("E1–E7: section, chord, discriminant, residual quartic and tacnode lift checked")
    return X,Y


XQ=-d*(3*r-2)**2*n/(r-2)**2
YQ=-2*d*r*(r-1)*(3*r-2)*(5*r-6)*(5*r-2)*n/(r-2)**3


def lam(r0,X,Y,reduce=sp.cancel):
    def value(p):
        return reduce(p.subs(r,r0))
    D=value(d)
    slope=reduce((D**3*Y/i+value(YQ))/(D**2*X-value(XQ)))
    return reduce((slope+32/(r0-2)+48*r0-12)/((r0-2)*(5*r0-4)))


def pencil(X,Y):
    XP=m*m
    YP=R(2,5)*m*(n*n-d*d)
    XT=d*n
    YT=XT*(n-d)
    for U,V in ((XP,YP),(XT,YT),(XQ,YQ)):
        equal(V**2,-U*(U-d*d)*(U-n*n))
    slope=sp.cancel((YP-YT)/(XP-XT))
    equal(XQ,d*d+n*n-slope**2-XP-XT)
    equal(YQ,slope*(XP-XQ)-YP)
    equal(XQ.subs(r,R(4,5)),-R(16,225))
    equal(YQ.subs(r,R(4,5)),R(128,675))
    for U,degree,limit in ((XQ,4,-225),(YQ,6,-3750)):
        equal(sp.limit(U/r**degree,r,sp.oo),limit)
    ratio=sp.cancel((r-2)*YQ/XQ)
    equal(ratio.subs(r,2),32)
    equal(sp.diff(ratio,r).subs(r,2),84)
    j=R(4,5)
    equal((YQ/(R(16,25)-XQ)+32/(r-2)+48*r-12).subs(r,j))
    r0=sp.Integer(3)
    t0=(n/d).subs(r,r0)
    s0=(m/d).subs(r,r0)
    ell=-c*(t0*t0-1)/s0
    x2=ell**2+t0*t0+1-s0*s0
    y2=-ell*x2
    l0=lam(r0,0,0)
    l1=lam((-s0-1)/(t0-1),x2,y2)
    equal(l0,-R(256,77))
    equal(l1,-R(152,25))
    equal(l1,-(3*l0+8)/(l0+3))
    lp=lam(local((s-1)/(kappa-1)),X,Y,local)
    assert local(lp-(-7+i)/2+(1+3*i)*s/2)==0
    assert local((lp+2)*(lp+4)-(2+i)*(s-1))==0
    print("E8–E12: addition, pencil values and half-fibre avoidance checked")



def lattice():
    # Ordered basis h, three chains a,b,c, then two total transforms.
    G=-2*sp.eye(12)
    G[0,0]=4
    G[10,10]=G[11,11]=-1
    for j in (1,4,7):
        G[j,j+1]=G[j+1,j]=G[j+1,j+2]=G[j+2,j+1]=1
    unit=[sp.eye(12)[:,j] for j in range(12)]
    h,e1,e2=unit[0],unit[10],unit[11]
    a1,b1,c1,a2,b2,c2,a3,b3,c3=unit[1:10]
    aa=a1+a2+a3
    bb=b1+b2+b3
    cc=c1+c2+c3
    q3=a3+2*b3+c3
    E=(h-q3)/2
    theta=aa+2*bb+3*cc
    H=(h+theta)/4
    F=h-H
    def dot(x,y):
        return (x.T*G*y)[0]
    assert [dot(F,u) for u in unit]==[3]+[0,0,1]*3+[0,0]
    assert (dot(E,E),dot(E,F),dot(H,H),dot(F,F))==(0,1,-2,0)
    M12=(a1+c1+a2+c2)/2
    assert h+theta==2*(E+M12+b1+c1+b2+c2+a3+2*b3+2*c3)
    C=h-2*e1-2*e2
    T4=e1-e2
    K=e1+e2
    M1=H-e2
    assert 4*M1==C+theta+2*T4
    M2=2*M1-bb-cc-T4
    M3=3*M1-bb-2*cc-T4
    assert M3==F+aa+bb+cc-e1-2*e2
    for j,M in enumerate((M1,M2,M3),start=1):
        assert (dot(M,M),dot(K,M))==(-2-j,j)
    assert 2*M2==C+aa+cc
    assert 2*dot(K+M2,K+M2)+6==2
    assert 2*(K+M2)-aa-cc==h
    # Pullbacks from W are represented in the twice-scaled form.
    L=M1-cc/2
    assert all(dot(L,u)==0 for u in (a1,c1,a2,c2,a3,c3))
    assert 2*L==M2+bb+T4
    assert (2*dot(L,L),2*dot(K+M2,L))==(-3,1)
    print("E13–E16: all indicated numerical divisor identities and intersections checked")


if __name__=="__main__":
    pencil(*quartic())
    lattice()

