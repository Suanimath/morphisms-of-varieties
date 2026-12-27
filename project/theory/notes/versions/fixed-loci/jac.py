from testmod import *
P=1+t; Q=3-2*t+Rational(15,8)*t**2-Rational(135,64)*t**3
W=[get_row(f,P,Q) for k,f in enumerate(base()) if k!=17]
for j in range(4):W.append(get_row(diff(F,y)*(x-1)**j,P,Q))
L=Matrix(W)
d=L.to_DM().det()
print("det",d)
print("factors",factorint(abs(int(d.numerator))),factorint(int(d.denominator)))
print("disc",discriminant(536870912*u**3-3899392000*u**2+9424000000*u-7591796875,u))
