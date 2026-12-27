
from sympy import *
from collections import defaultdict
x,y,t,u=symbols("x y t u")
def base(b=8):
 for m in range(0,b+1,2):
   for i in range(0,m+1,2):
    yield x**i*y**m+(x**m*y**i if m!=i else 0)
   for i in range(1,m-1,2):
    yield x**i*y**(m-1)-x**(m-1)*y**i
def get_row(f,P,Q,k=3):
 A=Poly(f.subs({x:P,y:Q+u}).expand(),t,u)
 return [A.nth(i,j) for j in range(k) for i in range(4*(k-j))]
def get_eq(pars):
 xx,yy,h1,h2,h3=[Rational(a) for a in pars]
 P=xx+t;Q=yy+h1*t+h2*t**2+h3*t**3
 A=Matrix([get_row(f,P,Q) for f in base()]).T
 V=A.nullspace()
 print("d",len(V),flush=True)
 for v in V:
  L=v.to_DM().to_field().to_Matrix()
  V=L*ilcm(*[a.q for a in L])
  print("coefficients",list(V),flush=True)
  F=sum(a*f for a,f in zip(V,base()))
  print("factor",factor(F),flush=True)
  B=F.subs({x:P,y:Q+t**4*u}).expand()
  print("cluster",factor(B.coeff(t,12)),flush=True)
  R=discriminant(F,y)
  print("discriminant",factor(R),flush=True)
  return F
if __name__=="__main__":
 F=get_eq([1,3,-2,"15/8","-135/64"])
