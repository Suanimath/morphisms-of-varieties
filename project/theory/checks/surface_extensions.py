"""Small exact tests for the central extensions in the surface chapter.

The monomial matrices use eighth-root exponents. The next two calculations
use the order-64 group with coordinates (i,l,m,n,q), and shift operators on
four-bit vectors respectively. These tests check the stated presentations
and characters. They are independent of any computer group catalogue.
"""
from functools import reduce
from itertools import product


def check_monomial_lifts():
    I=(0,0,0)
    def mul(x,y):
        e,a,b=x
        f,c,d=y
        if e:
            c,d=d,c
        return e^f,(a+c)%8,(b+d)%8
    def prod(*a):
        return reduce(mul,a,I)
    def scale(x,j):
        return mul((0,j,j),x)
    def check(row,powers):
        assert prod(*row)==I
        for x,e in zip(row,powers):
            assert prod(*([x]*e))==I
    R,T,A=(0,1,3),(1,0,0),(0,2,2)
    R2=mul(R,R)
    assert prod(T,R,T)==prod(R,R,R)
    assert prod(T,R2,T)==scale(R2,4)
    assert prod(R2,R2)==mul(A,A)==scale(I,4)
    lifts=(scale(T,4),prod(T,R,A),mul(T,R2),prod(T,R,A),mul(R2,A),mul(R2,A))
    check(lifts,[2]*6)
    H={I}
    while True:
        more=H|{mul(g,v) for g in H for v in lifts}
        if more==H:
            break
        H=more
    assert len(H)==32
    U,V=(0,0,4),T
    P=scale(mul(U,V),2)
    Q=scale(mul(V,U),2)
    check((scale(U,4),Q,P,U),(2,2,2,4))
    check((scale(V,4),)*4+(U,U),[2]*6)
    check((V,V,U,U),(2,2,2,4))
    check((I,P,I,P,V,V),[2]*6)
    print('matrix lifts and both pairs of characters checked')


def check_mixed_character():
    def mulD(x,y):
        i,j,a,b,q=x
        u,v,c,d,t=y
        return (i+(-1)**j*u)%4,j^v,a^c,b^d,q^t^(b*(u%2))
    one=(0,)*5
    R,S,A,B,Q=[tuple(int(i==j) for i in range(5)) for j in range(5)]
    def D(*ls):
        return reduce(mulD,ls,one)
    def mulP(x,y):
        u,v,e=x
        a,b,f=y
        if e:
            a,b=b,a
        return D(u,a),D(v,b),e^f
    def P(*ls):
        return reduce(mulP,ls,(one,one,0))
    vector=[S,D(S,A,B),D(S,R),D(S,R,A),B]
    assert D(*vector)==one and all(D(x,x)==one for x in vector)
    for j in (0,1):
        gens=[((R,R,0),2), ((S,D(S,B),0),0), ((A,A,0),0),
              ((B,D(R,R,B),0),0), ((Q,one,0),4), ((one,Q,0),4),
              ((one,D(R,A if j else one),1),1)]
        char={P():0}
        while True:
            length=len(char)
            for g in list(char):
                for x,t in gens:
                    y=P(g,x)
                    z=(char[g]+t)%8
                    assert char.setdefault(y,z)==z
            if len(char)==length:
                break
        assert len(char)==256
        z=(D(R,R),one,0)
        tau=gens[-1][0]
        assert char[P(z,tau,z)]==5 and all(P(z,g,z) in char for g in char)
        for (u,v,f),a in char.items():
            if f:
                continue
            i,s,k,b,q=u
            assert v[:4]==((i+2*b)%4,s,k,b^s)
            assert a==(2*i+4*(q^v[4]))%8
        print('G64 j',j,'finite quotient',len(char),'character value on tau',
              char[tau], 'after conjugation',char[P(z,tau,z)])


def check_shift_extension():
    def T(x,n):
        for j in range(n%4):
            x^=(x<<1)&15
        return x
    def step(x,y):
        a,i=x
        b,j=y
        return a^T(b,i),(i+j)%4
    def prod(*ls):
        return reduce(step,ls,(0,0))
    def inv(x):
        return T(x[0],-x[1]),(-x[1])%4
    def comm(x,y):
        return prod(x,y,inv(x),inv(y))
    zero=(0,0)
    sign=(8,0)
    pairs=0
    for a,b,p,q in product(range(0,16,2),range(1,16,2),(1,3),(0,2)):
        X,Y=(a,p),(b,q)
        C=comm(X,Y)
        U,V=comm(X,C),comm(Y,C)
        assert prod(X,X,X,X)==prod(Y,Y,Y,Y)==zero
        assert all(prod(w,w)==zero for w in (C,U,V))
        assert comm(X,U)==sign
        assert all(comm(x,y)==zero for x,y in
                   ((X,V),(Y,U),(Y,V),(C,U),(C,V),(U,V)))
        pairs+=1
    print('G256 lift tests for',pairs,'pairs')
    X,Y=(0,1),(1,0)
    assert prod(*([prod(X,Y)]*4))==prod(*([prod(Y,X)]*4))==sign
    print('Both fourth powers give the diagonal sign')

    
if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O.")
    check_monomial_lifts()
    check_mixed_character()
    check_shift_extension()
