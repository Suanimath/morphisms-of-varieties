"""Exact identities for the two ordinary pencils and their exceptional charts.

The tests use only the printed polynomial data and the jet operators from jets.py.
Run with Python 3.10+, SymPy 1.14 and python-flint.
"""
import sympy as sp
from jets import t,y,v,d,S,w,z,last,dm_det


def equal(a,b):
    test=sp.cancel(a-b)
    assert test==0,sp.factor(test)


def at(poly):
    return poly.subs({t:v,y:d})


def cofactors(polys):
    M=sp.Matrix([last(a)[:3] for a in polys]).T.subs({t:v,y:d})
    return tuple((-1)**j*dm_det(M[:,[i for i in range(4) if i!=j]]) for j in range(4))


def first():
    G0=(t**2*(t-1)**2-t*y**2,t*(t-1)*y-t*y**2,t*(t*t-1)*y-2*t*y**2,y**3)
    c=-v*(v-1)*(v-2*w+1)
    eG=v**3-v**2*w**2-2*v**2*w+4*v*w**2-2*v*w+v-w**2
    fG=v**2*w-2*v*w**2+v*w-v+w**2
    h=-w**2*(v-w)*(w-1)
    coef=(c,eG,fG,h)
    dd=v*(v-1)/w
    cof=[a.subs(d,dd) for a in cofactors(G0)]
    ratio=sp.factor(cof[0]/c)
    equal(ratio,v**5*(v-1)**5/w**5)
    for aa,bb in zip(cof,coef):
        equal(aa,ratio*bb)
    G=sum(a*b for a,b in zip(G0,coef))
    D=v**2-v*w**2-v*w+2*w**2-w
    dG=-eG-fG
    gG=-c-eG-2*fG
    equal(dG,-v*D)
    Q=v**2-3*v*w**2+v*w+4*w**3-4*w**2+w
    NV=(3*v**4-3*v**3*w**2-3*v**3*w-2*v**3+9*v**2*w**3-6*v**2*w**2+4*v**2*w
        -7*v*w**4+6*v*w**3-v*w+2*w**4-3*w**3+w**2)
    DV=2*v**3-2*v**2*w**2-3*v**2*w+7*v*w**3-4*v*w**2+v*w-6*w**4+7*w**3-2*w**2
    ph=(v**5-5*v**4*w**2+4*v**4*w-4*v**4+4*v**3*w**4+2*v**3*w**3-2*v**3*w**2+6*v**3*w
        -12*v**2*w**5+28*v**2*w**4-40*v**2*w**3+18*v**2*w**2-4*v**2*w
        +9*v*w**6-30*v*w**5+47*v*w**4-26*v*w**3+5*v*w**2-4*w**4+4*w**3-w**2)
    A=3*v**2*w-2*v**2-4*v*w**2+2*v*w+2*w**2-w
    B=v**3-v**2*w**2+2*v*w**3-5*v*w**2+2*v*w+2*w**3-w**2
    E=v**3-v**2*w**2-4*v**2*w+2*v**2+6*v*w**3-3*v*w**2-6*w**4+9*w**3-5*w**2+w
    alpha=w*(v-1)*(v-w**2)*A
    beta=-(v-w)**2*B
    e=w**2*(v-w)*E
    L=alpha+beta
    h0=(t*(y-t+1),t*(t-1)**2,y**2)
    coeff=sp.Matrix([alpha,beta,e])
    H=sum(a*b for a,b in zip(h0,coeff))
    row1=sp.Matrix([at(a).subs(d,dd) for a in h0])
    row2=sp.Matrix([gG*dG-3*c*h-dG**2,gG*dG-3*c*h,2*c*dG])
    cross=row1.cross(row2)
    unit=sp.factor(cross[0]/alpha)
    equal(unit,v**3*(v-1)**2/w**2)
    for aa,bb in zip(cross,coeff):
        equal(aa,unit*bb)
    equal(L,-v*D*Q)
    equal(L*h-dG*e,v*w**2*(v-w)**2*(v-w**2)*(v-2*w+1)*D)
    K=-w**2*(v-w)*(2*v-3*w+1)/(v*Q)
    equal((2*dG*e-3*L*h)/(dG*L),K)
    equal(K-1,-(v-w**2)*(v*v+v*w-3*w*w+w)/(v*Q))
    equal(at(sp.diff(H,t)).subs(d,dd),-v*(v-1)*(v-2*w+1)*NV)
    equal(at(sp.diff(H,y)).subs(d,dd),v*w*(v-1)*(v-2*w+1)*DV)
    slope=NV/(w*DV)
    tangent=sp.factor(at(last(G)[3]).subs({d:dd,S:slope}))
    equal(tangent,2*v**2*(v-1)*(v-w)**2*(v-w*w)*ph/(w*DV**2))
    equal(ph.subs(w,1),(v-1)**5)
    equal(ph.subs(v,w),w**2*(w-1)**5)
    equal(6*w**2*(w-1)**3*(2*w-1),
          -(5*v*v-5*v*w*w+4*v*w+6*w**3-17*w*w+8*w-1)*A
          +(15*v*w-10*v-6*w*w+2*w-1)*B-(2*w*w-1)*E)
    equal(v*v,-2*A+sp.Rational(3,2)*B-sp.Rational(3,2)*E+
          w*(6*v*w-2*v-9*w*w+6*w+1)*(2*w-1)/2)
    H0=y*y-t*(t-1)**2
    equal(H.subs(v,w*w),w**4*(w-1)**4*(2*w-1)*H0)
    equal(G.subs(v,w*w),-w*w*(w-1)**2*(-t*w*w+t+w*y)*H0)
    equal((G*(w-1)**2*(2*w-1)+y*H).subs(v,2*w-1),0)
    for p in (G,H):
        assert sp.cancel(p.subs(v,w)/(t*(y-t+1))).as_numer_denom()[1]==1
    param={v:sp.Rational(1,4),w:sp.Rational(1,2)}
    equal(G.subs(param),-(3*t+2*y)*H0/64)
    specialV={t:sp.Rational(1,4),y:-sp.Rational(3,8)}
    equal(last(G)[3].subs(param).subs(specialV),3*(2*S+3)*(4*S+1)/512)
    for slope,expect in ((-sp.Rational(1,4),H0),(-sp.Rational(3,2),
                          (-16*t**3+17*t**2+15*t*y-t+6*y**2)/6)):
        mm=sp.Matrix([[f.subs(specialV) for f in h0],
                      [(sp.diff(f,t)+slope*sp.diff(f,y)).subs(specialV) for f in h0]])
        vec,=mm.nullspace()
        equal(sum(a*b for a,b in zip(vec,h0)),expect)
        if slope==-sp.Rational(3,2):
            al,be,ex=vec
            lv=al+be
            d0=dG.subs(param)
            hV=h.subs(param)
            equal((2*d0*ex-3*lv*hV)/(d0*lv),-9)
            equal(lv*(-9)+ex,sp.Rational(5,2))
            equal(d0*(-9)+hV,-sp.Rational(5,16))
    R=v*v-3*v*w+v+3*w*w-3*w+1
    equal(sp.resultant(E,R,v),3*(w-1)**6*(3*w*w-3*w+1))
    equal(sp.rem(E,R,v),(w-1)**2*((3*w-2)*v-(3*w*w-3*w+1)))
    reduced_H=t*(y-t+1+(w-v)/(w*(v-1))*(t-1)**2)
    equal(at(reduced_H).subs(d,dd),0)
    reduced_slope=(2*v-w)/w
    equal(at(sp.diff(reduced_H,t)+reduced_slope*sp.diff(reduced_H,y)).subs(d,dd),0)
    equal(row2.dot(sp.Matrix([1,(w-v)/(w*(v-1)),0])),-v*v*(v-w)*E)
    equal(at(last(G)[3]).subs({d:dd,S:reduced_slope}),-2*v*(v-1)*(v-w)*(w-1)*R/w)
    print("I0* pencil equations and exceptional charts checked")


def second():
    q=(t*(t-1)**3,t*(t-1)*(-t+y+1),y**2-t*(t-1)**2,t*(-t+y+1)*(t+y-1))
    delta=(-d*d*(-d+v-1)**2,-2*d*(v-1)**2*(-d*d+v*(v-1)**2),
           -v*v*(v-1)**2*(-d+v-1)**2,(v-1)**2*(-d+v*v-v)**2)
    unit=sp.factor(cofactors(q)[0]/delta[0])
    equal(unit,v*(v-1))
    for aa,bb in zip(cofactors(q),delta):
        equal(aa,unit*bb)
    dc=sum(a*b for a,b in zip(q,delta))
    equal(dc.subs(d,0),v*v*(v-1)**4*(t-1)*y**2)
    alpha=-delta[1]
    beta=d*(-d+v-1)*(-d*d*v-2*d*d+d*v*v-d*v+2*v**3-4*v*v+2*v)
    E=delta[2]
    H=alpha*t*(y-t+1)+beta*t*(t-1)**2+E*y**2
    equal(at(H),0)
    dd=v*(v-1)/w
    slope=(3*v*v-w*w)/(2*v*w)
    K=-w*w*(v-w)**2/(v*(2*v*v-3*v*w*w-2*v*w+v+4*w**3-2*w*w))
    equal(at(sp.diff(H,t)+slope*sp.diff(H,y)).subs(d,dd),0)
    equal((-E/(3*(-sum(delta))-2*(alpha+beta))).subs(d,dd),K)
    equal(at(last(dc)[3]*sp.diff(H,y)**2).subs({d:dd,S:slope}),
          -2*v**8*(v-1)**15*(v-w)**2*(v-w**2)*(v-2*w+1)**2*((v+w)**2-4*v)/w**10)
    for vv,ratio in ((w,(-t+y+1)/2),(w*w,-(t-w*w)/(w*w)),(2*w-1,1-t)):
        equal((dc-ratio*H).subs(d,dd).subs(v,vv),0)
    param={v:z*z,w:2*z-z*z}
    Dz=7*z*z-22*z+7
    equal(dd.subs(param),-z*(z-1)*(z+1)/(z-2))
    equal(K.subs(param),4*(z-2)**2/Dz)
    equal(slope.subs(param),-(z*z+2*z-2)/(z*(z-2)))
    print("I1* pencil equations checked")


if __name__=="__main__":
    first()
    second()
