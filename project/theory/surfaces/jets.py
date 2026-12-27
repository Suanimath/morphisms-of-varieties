"""Jet computations for K7 pp. 36–50, reconstructed from the printed formulas."""
import sympy as sp
from sympy.polys.matrices import DomainMatrix
from itertools import combinations
from math import comb
from functools import lru_cache

t,y,x,k,v,d,S,w,z,r,b=sp.symbols("t y x K v d S w z r b")
basis=tuple((a,j) for j in range(7) for a in range(13-2*j)
            if 2*a+j>=6 and 2*a+3*j<=18)
assert len(basis)==25


def choose(a,b):
    return comb(a,b) if 0<=b<=a else 0


def rows(cluster,cols=basis,B2=0,B3=0):
    @lru_cache(None)
    def coeff(a,j,p):
        # [x^p] (1+x)^a (x+B2*x^2+B3*x^3)^j
        return sum(choose(j,u)*choose(j-u,l)*choose(a,p-j-u-2*l)*B2**u*B3**l
                   for u in range(j+1) for l in range(j-u+1))
    return sp.Matrix([[choose(j,q)*coeff(a,j-q,p) if j>=q else 0 for a,j in cols]
                      for q,length in enumerate(cluster) for p in range(length)])


def center(K):
    return sp.Matrix([[choose(a,p)*K**(a-p) if q==2*a+j-6 and a>=p else 0
                       for a,j in basis] for q in range(3) for p in range(3-q)])


def last(poly):
    return [poly,sp.diff(poly,t),sp.diff(poly,y),
            sp.diff(poly,t,2)+2*S*sp.diff(poly,t,y)+S**2*sp.diff(poly,y,2)]


def minors(M,omit_row=True):
    for j in range(M.rows if omit_row else M.cols):
        m=M.copy()
        if omit_row:
            m.row_del(j)
        else:
            m.col_del(j)
        yield dm_det(m)


def dm_det(m):
    dm=DomainMatrix.from_Matrix(m)
    return dm.domain.to_sympy(dm.det())


def res(e,p):
    return sp.rem(e,p,r,domain=sp.QQ)


def four_free():
    # Recheck (J34)-(J47), without a change-of-basis simplification.
    D=2*r**2-2*r+1
    N=r*(r-1)*(3*r**2-3*r+1)
    R=9*r**4-12*r**3+8*r**2-4*r+1
    p=6*r**3-8*r**2+4*r-1
    assert sp.Poly(p,r).is_irreducible
    assert sp.expand(4*N-(6*r**2-6*r-1)*D)==1
    assert sp.expand(-4*(r*r-r)+(2*r-1)**2)==1
    assert sp.expand(-16*N+(24*r**3-36*r**2+14*r-1)*(2*r-1))==1
    Hcols=((1,0),(2,0),(3,0),(1,1),(0,2))
    Gcols=((2,0),(3,0),(4,0),(1,1),(2,1),(3,1),(1,2),(0,3))
    HM=rows((4,),Hcols,r,b)
    GM=rows((6,2),Gcols,r,b)
    assert sp.expand(dm_det(GM)) in (sp.expand(N-D*b),sp.expand(D*b-N))
    for m,rank in ((HM,4),(GM,7)):
        # Stop once the gcd of a subset of rank-size minors is a unit away from D=0.
        val=m.applyfunc(lambda a:sp.cancel(a.subs(b,N/D)*D**6))
        g=sp.Integer(0)
        for ii in combinations(range(m.rows),rank):
            for jj in combinations(range(m.cols),rank):
                g=sp.gcd(g,dm_det(val.extract(ii,jj)))
                if g!=0 and sp.cancel(D**60/g).as_numer_denom()[1].is_number:
                    break
            if g!=0 and sp.cancel(D**60/g).as_numer_denom()[1].is_number:
                break
        assert g!=0 and sp.cancel(D**60/g).as_numer_denom()[1].is_number
    A0,A1=(r-1)**4,r**4
    H=sp.Matrix([A0,-A0-A1,A1,A0-A1,N])
    G=sp.Matrix([1-2*r,-2*(1-2*r),1-2*r,1-r-r*r,2*r*(r-1),-r*r+3*r-1,1-2*r,r*(r-1)])
    assert all(sp.cancel(u.subs(b,N/D))==0 for u in list(HM*H)+list(GM*G))
    h0,h1=A0*k+N,(A0-A1)*k
    g0,g1=(1-r-r*r)*k+r*(r-1),(1-2*r)*(k*k+k)
    assert sp.expand((1-r-r*r)*N-A0*r*(r-1)+r**3*(r-1)*(2*r-1)**2)==0
    K=r*R/((r-1)**3*(r*r+r-1))
    assert sp.cancel((2*sp.diff(g0,k)*h0-3*sp.diff(h0,k)*g0).subs(k,K))==0
    assert sp.cancel((2*g1*h0-3*h1*g0).subs(k,K)+
                     6*r**6*(2*r-1)**4*p*R/((r-1)**6*(r*r+r-1)**3))==0
    assert sp.resultant(3*r**2-3*r+1,p*R,r)==27
    B3=(r-1)/2
    KB=-108*r*r+66*r-25
    assert res(D*B3-N,p)==0 and res(sp.together(K-KB).as_numer_denom()[0],p)==0
    # The III* branch has B=t^2-t-y and b2=1.
    B=t**2-t-y
    assert sp.expand(B.subs({t:1+x,y:x+r*x*x+b*x**3})-(1-r)*x*x+b*x**3)==0
    h=rows((4,),Hcols,1,b)
    coeff=sp.Matrix([-b,2*b-1,1-b,-1,b])
    assert all(sp.expand(a)==0 for a in h*coeff)
    assert sp.gcd_list(list(minors(h,False))) in (-1,1)
    H3=sum(a*t**u*y**v0 for a,(u,v0) in zip(coeff,Hcols))
    assert sp.expand(H3.subs(b,0)-t*B)==0
    a=sp.Symbol('a')
    normal=sp.cancel((t*B**4/(a**3*(-H3.subs(b,-1/a))**3)).subs(t,k*y*y))
    assert sp.cancel(normal.subs(y,0)-k/(1-k)**3)==0
    assert sp.cancel(sp.diff(normal,k).subs(y,0)-(1+2*k)/(1-k)**4)==0
    assert sp.cancel(sp.diff(normal,y).subs({y:0,k:-sp.Rational(1,2)})-4*(2-a)/27)==0
    for a,bb,kk,target in ((sp.Integer(1),-sp.Rational(1,2),-sp.Rational(1,2),sp.Rational(27,512)),
                            (r,B3,KB,(270356596*r**2-161844953*r+61330532)/1458)):
        matrix=rows((10,6,3,1),basis,a,bb).col_join(center(kk))
        matrix=matrix[:25,:]
        if a==r:
            matrix=matrix.applyfunc(lambda u:res(u,p))
        result=res(dm_det(matrix),p)
        assert sp.expand(result-target)==0,(result,target)
        print("Four-free determinant",result)


def ordinary():
    U=rows((7,5,3,1))
    NU=sp.Matrix.hstack(*U.nullspace())
    assert sorted(set(range(25))-set(U.rref()[1]))==[15,16,18,19,20,21,22,23,24]
    assert all(a.is_integer for a in NU)
    CU=center(k)*NU
    assert sp.expand(dm_det(CU[:,:6])+k**9*(k-1))==0
    nc=[]
    for col in CU.nullspace():
        col=col.applyfunc(sp.cancel)
        den=sp.lcm([sp.fraction(a)[1] for a in col])
        nc.append(col.applyfunc(lambda u:sp.cancel(den*u)))
    NC=sp.Matrix.hstack(*nc)
    print("Ordinary pivot",sp.factor(NC[-3:,:].det()))
    assert sp.factor(NC[-3:,:].det())==k**5
    F=sp.Matrix([[t**a*y**j for a,j in basis]])*NU*NC
    F0=t**2*(y**2-t*(t-1)**2)*(t*(t-1-y)**2-k*(t**2-t-y)**2)
    assert sp.expand(F[0]-F0)==0
    return sp.Matrix([last(sp.expand(poly)) for poly in F]).T.subs({t:v,y:d})



def specialize(M,ctx,sub,columns=None):
    # All denominators are products of the specified chart units.
    from functools import reduce
    vars=(v,d,k,S)
    polys=[[sp.Poly(M[i,j],*vars,domain=sp.ZZ) for j in range(M.cols)]
           for i in range(M.rows)]
    den=[max(p.degree(xi) for row in polys for p in row) for xi in vars]
    def evalpoly(p):
        out=ctx.constant(0)
        for powers,coef in p.terms():
            term=ctx.constant(int(coef))
            for (u,f),a,bmax in zip(sub,powers,den):
                term=term*u**int(a)*f**int(bmax-a)
            out += term
        return out
    mat=[[evalpoly(p) for p in row] for row in polys]
    def primitive(row):
        g=reduce(lambda a,b:a.gcd(b),row)
        return [a//g for a in row],g
    content=[]
    if columns:
        common=ctx.constant(1)
        for (_,f),a in zip(sub,den):
            common*=f**int(a)
        for i in range(4):
            for j in range(3):
                x=mat[i][j]*columns[j]
                mat[i][j]=x//common
                assert mat[i][j]*common==x
    else:
        for _ in range(2):
            pairs=[primitive(row) for row in zip(*mat)]
            mat=[row for row,g in pairs]
            content.extend(g for row,g in pairs)
    def det3(a,b,c):
        return (a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])
                +a[2]*(b[0]*c[1]-b[1]*c[0]))
    return [det3(*(mat[i] for i in range(4) if i!=j)) for j in range(4)],content


def flpoly(poly,vars):
    return sp.Poly.from_dict({tuple(map(int,k)):int(v) for k,v in poly.to_dict().items()},
                             *vars,domain=sp.ZZ)


def check_factors(good,fs):
    for poly in fs:
        assert not poly.is_zero()
        while not poly.is_constant():
            g=poly.gcd(good)
            assert not g.is_constant(),poly.factor()
            poly=poly//g


def i1(M):
    from flint import fmpz_mpoly_ctx
    ctx=fmpz_mpoly_ctx.get(["z"])
    Z,=ctx.gens()
    one=ctx.constant(1)
    Dz=7*Z**2-22*Z+7
    sub=((Z*Z,one),(-Z*(Z-1)*(Z+1),Z-2),(4*(Z-2)**2,Dz),(-Z**2-2*Z+2,Z*(Z-2)))
    columns=((Z-2)**4*Dz,(Z-2)**3*Dz**3,(Z-2)**3*Dz**4)
    delta,_=specialize(M,ctx,sub,columns)
    gg=delta[0]
    for a in delta[1:]:
        gg=gg.gcd(a)
    target=64*Z**14*(Z-3)**6*(Z-2)*(Z-1)**17*(Z+1)**12*(3*Z-1)*Dz**2
    assert gg==target,gg.factor()
    print("I1* exact gcd (J32) verified")
    polys=[flpoly(a//gg,(z,)).set_domain(sp.QQ) for a in delta]
    c=sp.Rational(1,36531648)
    U,V,g=sp.gcdex(polys[0],polys[1])
    rhs=sp.Poly(1,z,domain=sp.QQ)-c*polys[2]
    # The printed (J33) uses a constant third coefficient.
    factor=rhs.exquo(g)
    A=U*factor
    B=(rhs-A*polys[0]).exquo(polys[1])
    assert A*polys[0]+B*polys[1]+c*polys[2]==1
    print("I1* exact Bezout (J33), degrees",A.degree(),B.degree())
    assert (A.degree(),B.degree())==(27,25)
    # Compare independently reconstructed coefficients against all integers printed
    # on pp.49–50. No intermediate matrix or supplementary code is read.
    import re
    import subprocess
    from pathlib import Path
    import os
    pdf=Path(os.environ.get("K7_PDF",Path(__file__).resolve().parents[2]/"revised-manuscript.pdf"))
    raw=subprocess.check_output(["pdftotext","-layout","-f","49","-l","50",str(pdf),"-"],
                                text=True)
    L=int(re.search(r"L = (\d{30,})\.",raw).group(1))
    printed=[(int(i),int(a)) for i,a in re.findall(r"^\s*(\d+):\s*(-?\d{20,})",raw,re.M)]
    expected=[(i,L*poly.nth(i)) for poly in (A,B,sp.Poly(c,z)) for i in range(poly.degree()+1)]
    assert len(printed)==55 and printed==expected, (len(printed),expected[:2])
    print("All 55 printed integer coefficients agree")


def i0(M):
    from flint import fmpz_mpoly_ctx
    ctx=fmpz_mpoly_ctx.get(["v","w"])
    V,W=ctx.gens()
    one=ctx.constant(1)
    Q=V**2-3*V*W**2+V*W+4*W**3-4*W**2+W
    NV=(3*V**4-3*V**3*W**2-3*V**3*W-2*V**3+9*V**2*W**3-6*V**2*W**2+4*V**2*W
        -7*V*W**4+6*V*W**3-V*W+2*W**4-3*W**3+W**2)
    DV=2*V**3-2*V**2*W**2-3*V**2*W+7*V*W**3-4*V*W**2+V*W-6*W**4+7*W**3-2*W**2
    ph=(V**5-5*V**4*W**2+4*V**4*W-4*V**4+4*V**3*W**4+2*V**3*W**3-2*V**3*W**2+6*V**3*W
        -12*V**2*W**5+28*V**2*W**4-40*V**2*W**3+18*V**2*W**2-4*V**2*W
        +9*V*W**6-30*V*W**5+47*V*W**4-26*V*W**3+5*V*W**2-4*W**4+4*W**3-W**2)
    sub=((V,one),(V*(V-1),W),(-W**2*(V-W)*(2*V-3*W+1),V*Q),(NV,W*DV))
    delta,content=specialize(M,ctx,sub)
    good=V*(V-1)*W*Q*DV*(V-W)*(V-W**2)*(V-2*W+1)
    check_factors(good,content)
    factors={int(f.degrees()[0]):f for f,p in delta[3].factor()[1] if int(f.degrees()[0]) in (3,5)}
    A,B=factors[3],factors[5]
    assert delta[3]==-V**2*W*(V-1)*(V-W)**2*(V-W**2)**2*(V-2*W+1)*Q**2*A*B
    # Our extra primitive content normalization removes a constant 64 in (J17).
    p3=216*W**3-216*W**2+51*W+1
    p4=81*W**4-513*W**3+234*W**2-18*W-5
    p5=81*W**5-27*W**4+72*W**3-27*W**2+16*W+1
    RA=ph.resultant(A,0)
    RB=ph.resultant(B,0)
    assert RA==W**6*(W-1)**10*(3*W+1)*p3
    assert RB==W**8*(W-1)**20*(2*W-1)*(3*W+1)**2*p4*p5
    # The three nonlinear cases of J21 follow from one further ordinary resultant.
    assert ph.resultant(delta[0],0).gcd(p3*p4*p5).is_one()
    # The linear cases of J21 do not require any other minor.
    for F,values in ((A,(v**3,(v-1)**2,v-1,1)),(B,(v**4,(v-1)**4,v-1,v))):
        for a,H in zip((0,1,-sp.Rational(1,3),sp.Rational(1,2)),values):
            def value(f):
                return sp.Poly(flpoly(f,(v,w)).as_expr().subs(w,a),v,domain=sp.QQ)
            g=value(ph).gcd(value(F))
            assert sp.expand(g.as_expr()-H)==0
            assert value(good).rem(g).is_zero
    print("I0* exact J17 up to constant, J18 and all ten eliminations of J21 verified")


def removable():
    v0,d0,K0,s0=sp.Rational(1,4),-sp.Rational(3,8),-9,-sp.Rational(3,2)
    Vmat=sp.Matrix([last(t**i*y**j) for i,j in basis]).T.subs({t:v0,y:d0,S:s0})
    mat=rows((7,5,3,1)).col_join(center(sp.Integer(K0))).col_join(Vmat)
    assert dm_det(mat[:25,:])==sp.Rational(90801677109375,2199023255552)
    print("Removable point determinant 90801677109375/2199023255552")

if __name__=="__main__":
    M=ordinary()
    i0(M)
    i1(M)
    removable()
    four_free()
