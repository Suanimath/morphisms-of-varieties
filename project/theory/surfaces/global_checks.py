"""Exact reconstructions from the printed formulas of revised-manuscript.pdf.

Dependencies: Python 3.10+, SymPy 1.14 and verify.py (same directory).
This file does not run or import any of the manuscript's external programs.
"""
import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form, smith_normal_form
from itertools import product
from functools import lru_cache
from verify import Roots


class Twelve(Roots):
    """Use Z[z]/(z^4 - z^2 + 1)."""
    def __init__(self):
        self.m = 12
        self.n = 4
        self.one = self.z(0, 144)

    @lru_cache(None)
    def z(self,k,c=1):
        k %= 12
        if k < 4:
            return tuple(c if i == k else 0 for i in range(4))
        return self.add(self.z(k-2,c),self.z(k-4,-c))

    def mul(self,x,y):
        return self.add(*(self.z(i+j,a*b)
                          for i,a in enumerate(x) for j,b in enumerate(y)))


def mixed():
    r = Twelve()
    sol = [(a,b,c) for a,b,c in product(range(4),repeat=3)
           if a+b+c==3 and r.add(*(r.scale(r.point((4,3+4*j),1),count)
                                    for j,count in enumerate((a,b,c))))==r.one]
    assert sol == [(2,0,1)]
    def trace(k,m):
        if k == 0:
            return r.scale(r.one, 8 if m else 1)
        if k % 3 == 0:
            terms = [r.elliptic(3*k,m)] + [r.point((3,9), k//3, m)]*3
        elif k % 4 == 0:
            terms = [r.scale(r.elliptic(4*k,m), 2)]
            terms += [r.point((4,8), k//4, m)]*4 + [r.point((4,11), k,m)]
        else:
            terms = [r.point((4,3),k,m)]*2 + [r.point((4,11),k,m)]
        if k % 2 == 0 and k % 4:
            terms += [r.point((2,6),k//2,m)]*2
        return r.add(*terms)
    assert all(trace(k,0)==r.one for k in range(12))
    assert r.fourier([trace(k,2) for k in range(12)]) == (1,0,1,1,1,1,1,0,1,1,0,0)
    print("Mixed order: 11 holomorphic identities, weights (0,2,3,4,5,6,8,9)")


def k3():
    G = -2*sp.eye(20)
    for offset in (0,10):
        for i,j in ((0,1),(0,2),(2,3),(1,4),(5,6),(6,7),(8,9)):
            G[offset+i,offset+j] = G[offset+j,offset+i] = 1
    G[0,11]=G[11,0]=G[10,1]=G[1,10]=1
    w=sp.Matrix([3,4,10,5,2,3,6,9,4,8]*2)
    n=w/12
    T=hermite_normal_form((12*sp.eye(20)).row_join(w))/12
    N=T.T*G*T
    assert G.det()==-20736 and T.det()==sp.Rational(1,12) and N.det()==-144
    assert (n.T*G*n)[0]==-4 and all(a.is_integer for a in G*n)
    assert all(a.is_integer for a in N) and all(a%2==0 for a in N.diagonal())
    assert [abs(a) for a in smith_normal_form(N, domain=sp.ZZ).diagonal()]==[1]*18+[12,12]
    assert sp.Poly(N.charpoly().as_expr()).count_roots(0,sp.oo)==1
    e=[sp.eye(20)[:,j] for j in range(20)]
    delta=(e[5]+e[7]+e[15]+e[17])/2
    assert (delta.T*G*delta)[0]==-2
    def residue(v):
        return tuple(a%1 for a in v)
    def q(v):
        return (v.T*N*v)[0]%2
    # Generate the complete discriminant group from dual basis vectors.
    generators = N.inv().columnspace()
    zero=(0,)*20
    seen,stack={zero},[zero]
    while stack:
        v=sp.Matrix(stack.pop())
        for u in generators:
            a=residue(u+v)
            if a not in seen:
                seen.add(a)
                stack.append(a)
    assert len(seen)==144
    assert {r for r in seen if q(sp.Matrix(r))==0}=={zero,residue(T.inv()*delta)}
    U=e[0]+e[3]+e[5]+e[7]
    alpha=(U-e[10]-e[13]-e[15]-e[17])/2
    assert all(a.is_integer for a in T.inv()*alpha)
    assert (alpha.T*G*alpha)[0]==-4
    swap=sp.zeros(20)
    for i in range(20):
        swap[(i+10)%20, i]=1
    assert swap*alpha==-alpha and swap*n==n
    assert all(a.is_integer for a in (sp.eye(20)-swap)*T)
    assert any(not a.is_integer for a in alpha)
    for (u,v,z),det in zip(((5,9,7),(7,5,1),(1,3,1)),(784,144,16)):
        assert sp.Matrix([[-1,u,v],[u,-1,z],[v,z,-1]]).det()==det
    print("K3: det M=-20736, det N=-144, sign=(1,19), A_N=C12^2, unique nonzero isotropic class")
    print("K3: alpha integral in N, anti-invariant, square -4, outside (1-iota)N")


def elliptic_product():
    x,y=sp.symbols("x y")
    triples=((-1,x,1),(x+1,x-1,-2),(1-x,x+1,-2))
    def matrix(degree, params):
        num,den,c=params
        mult=sp.Integer(c)**(degree//2)
        return sp.Matrix(degree+1,degree+1,lambda i,j:
                         sp.expand(num**j*den**(degree-j)).coeff(x,i)/mult)
    even=[matrix(4,t) for t in triples]
    odd=[matrix(2,t) for t in triples]
    for a,b,c in (even,odd):
        assert a*a==b*b==c*c==sp.eye(a.rows) and a*b==c
    p=[(x+x**3)*(1-y**2)+(x**4-1)*y,
       (1-x**4)*(1-y**2)-4*(x+x**3)*y]
    q=[(x**2-1)*(y+y**3)+x*(y**4-1),
       (1-x**2)*(1-y**4)+4*x*(y+y**3)]
    for even_first in (True,False):
        a,b=(even,odd) if even_first else (odd,even)
        ops=(sp.kronecker_product(a[0],b[0]),
             sp.kronecker_product(a[1],b[2])*(-1 if even_first else 1),
             sp.kronecker_product(a[1],b[1])*(1 if even_first else -1))
        mat=sp.Matrix.vstack(*(op-sp.eye(15) for op in ops))
        assert mat.rank()==13
        u,v=sp.symbols("u v")
        terms=[]
        for z in (p if even_first else q):
            A,B=(4,2) if even_first else (2,4)
            coeffs=sp.Matrix([sp.expand(z).coeff(x,i).coeff(y,j)
                              for i,j in product(range(A+1),range(B+1))])
            assert mat*coeffs==sp.zeros(45,1)
            offset_u,offset_v=(8,5) if even_first else (5,8)
            terms.append(-sum(sp.expand(z).coeff(x,i).coeff(y,j)*u**(offset_u-2*i)*v**(offset_v-2*j)
                              for i,j in product(range(A+1),range(B+1))
                              if offset_u+offset_v-2*(i+j)<=3))
        assert sp.expand(terms[0]-(u*u*v-v**3 if even_first else -u**3-u*v*v))==0
        assert sp.Poly(terms[1],u,v).coeff_monomial(v if even_first else u)!=0
    print("Elliptic product: invariant dimensions 2,2; cubic subspace <u^2v-v^3,-u^3-uv^2>")


if __name__=="__main__":
    mixed()
    k3()
    elliptic_product()
