from functools import reduce
from orbit import *
coeff=[-146484375, -45312500, 26312080, -99930, 3976200, 3024260, 33000960, -90900, -293104, -67000, -454000, 537600, -4998656, -7, -18100, 47750, -12500, 15625, 81408, -76800, 192000]
F=sum(a*f for a,f in zip(coeff,base()))
def integrality(F):
 for p in primerange(11,401):
  f=Poly(F,x,y,modulus=p)
  co=Poly(f.as_expr(),y).all_coeffs()
  if f.degree(x)!=8 or f.degree(y)!=8 or reduce(Poly.gcd,[Poly(c,x,modulus=p) for c in co]).degree()!=0:continue
  pts=[]; ir=[]
  for i in range(p):
   g=Poly(F.subs(x,i),y,modulus=p)
   if g.degree()!=8:continue
   if g.is_irreducible:ir.append(i)
   if not pts:
    for j in range(p):
     if g(j)==0 and g.diff()(j)!=0: pts.append((i,j))
   if pts and ir:print(p, ir,pts);return
if __name__=="__main__":integrality(F)
