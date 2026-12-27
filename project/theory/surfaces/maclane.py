"""Finite group calculation for the MacLane covers (FQ pp. 17–25).

Coordinates 0..3 and 4..7 label the A and B signs. Words are put into
increasing order, paying the central commutator z at each triple-point
swap. The all-eight signed product is trivial because prod d_i=1.
No relation about an unspecified choice of lift of P is assumed.
"""
from itertools import product
from functools import lru_cache


def triple(i,j):
    return i!=j and not (i//4==j//4 and (i-j)%4==2)


@lru_cache(None)
def swap(x,y):
    return sum(triple(i,j) for i in range(8) if x>>i&1
               for j in range(i) if y>>j&1)%2


def normalize(x,z=0,r=0):
    if x>=128:
        x,z=x^255,z^swap(x,255)
    return x,z,r%4


def append_sign(x,j):
    u,z,r=x
    assert not r
    v=1<<j
    return normalize(u^v,z^swap(u,v))


one=(0,0,0)
central=(0,1,0)
rho=(0,0,1)
a=[normalize(1<<j) for j in range(4)]
b=[normalize(1<<(4+j)) for j in range(4)]


@lru_cache(None)
def rotate(x,r):
    out=one
    for i in range(8):
        if x>>i&1:
            out=append_sign(out,4*(i//4)+(i+r)%4)
    return out[:2]


def mul(g,h):
    x,s,r=g
    y,t,q=h
    u,v=rotate(y,r)
    return normalize(x^u,s^t^v^swap(x,u),r+q)


def word(*args):
    x=one
    for h in args:
        x=mul(x,h)
    return x


@lru_cache(None)
def inv(g):
    x=one
    for _ in range(32):
        if mul(g,x)==one:
            return x
        x=mul(x,g)
    raise AssertionError("Unexpected element order")


def conj(g,h):
    return word(g,h,inv(g))


delta=mul(a[0],b[0])
E=mul(a[0],rho)
u=word(*([E]*4))
d=[conj(word(*([E]*j)),delta) for j in range(4)]


def generate():
    # Characters count the occurrences of delta modulo 4 and E modulo 8.
    # The last two coordinates encode the dihedral quotient r^j s^l.
    seen={one:(0,0,0,0)}
    queue=[one]
    while queue:
        h=queue.pop()
        i,j,k,l=seen[h]
        for g,new in ((delta,((i+1)%4,j,(k+(-1)**l)%4,l)),
                      (E,(i,(j+1)%8,k,1-l))):
            h1=mul(h,g)
            if h1 not in seen:
                seen[h1]=new
                queue.append(h1)
            assert seen[h1]==new
    assert len(seen)==128 and len({x[:2] for x in seen.values()})==32
    assert {x[2:] for x in seen.values()}==set(product(range(4),range(2)))
    assert seen[central]==(2,0,2,0)
    assert word(*d)==one and u==word(*b)==word(*a)
    return seen


def lift(h,alpha,beta,gamma):
    x,z,r=h
    out=(0,z^(gamma*(r%2)),0)
    for j in range(8):
        if x>>j&1:
            i=j%4
            if j<4:
                out=word(out,b[(2-i)%4],(0,alpha,0))
            else:
                out=word(out,a[-i%4],(0,beta,0))
    return word(out,(0,0,-r%4))


def project(group):
    return {(x,r) for x,_,r in group}


def main():
    for x in range(256):
        assert swap(255,x)==swap(x,255)
    assert swap(255,255)==0
    assert all(rotate(255,r)==(0,0) for r in range(4))
    group=generate()
    for k in range(4):
        H={h for h,(i,j,_,_) in group.items() if (i+k*j)%4==0}
        assert len(H)==32 and central not in H
        Hbar=project(H)
        assert len(Hbar)==32
        # The 32 diagonal signs normalizing Hbar, among all 128 signs.
        signs=[(x,0,0) for x in range(128)]
        normal=[g for g in signs if project(conj(g,h) for h in H)==Hbar]
        assert len(normal)==32 and sum(r==0 for _,r in Hbar)==8
        assert all((g[0],0) in project(normal) for g in (delta,mul(a[2],b[0])))
        assert (mul(a[2],a[0])[0],0) not in Hbar
        # No sign following P normalizes Hbar.
        assert all(project(conj(g,lift(h,0,0,0)) for h in H)!=Hbar for g in signs)
        for choices in product((0,1),repeat=3):
            for sign in ((a[0],) if k%2 else (a[3],b[3])):
                image={conj(sign,lift(h,*choices)) for h in H}
                assert image<=group.keys() and len(image)==32
                reflection,={j for h in image for _,_,j,l in (group[h],) if l}
                assert reflection%2==1-k%2
                assert image=={h for h,(_,_,j,l) in group.items() if j==reflection*l}
                assert sum({conj(g,h) for h in image}==image for g in group)==64
        print(f"MacLane k={k}: reflection parity {1-k%2}, "
              "normalizer orders 64 (dihedral preimage), 32 (diagonal signs)")





def projective_monomials():
    """Independent check by monomial matrices with entries in mu_12.

    Take c=zeta^2. A row is recorded by its nonzero entry's exponent
    and column index. The global scalar is removed after multiplication.
    """
    indices=tuple(range(8))
    def normal(exps,perm=indices):
        return tuple((x-exps[0])%12 for x in exps),perm
    I=normal((0,)*8)
    def multiply(g,h):
        x,p=g
        y,q=h
        return normal([x[i]+y[p[i]] for i in indices],tuple(q[p[i]] for i in indices))
    def sign(bits):
        return normal([6*(bits>>j&1) for j in indices])
    def closure(generators):
        elements={I}
        todo=[I]
        while todo:
            x=todo.pop()
            for g in generators:
                y=multiply(x,g)
                if y not in elements:
                    elements.add(y)
                    todo.append(y)
        return elements

    cycle=normal((0,)*8,(3,0,1,2,7,4,5,6))
    shift=multiply(sign(1),cycle)
    P=normal((0,0,0,0,4,4,4,4),(4,7,6,5,2,1,0,3))
    B=normal((0,4,0,4,3,-1,3,-1),(0,6,2,4,5,3,7,1))
    # Check that each generator preserves the four relations on the plane
    # of squares, in Z[c]/(c^2-c+1). The first three t_i are independent.
    def plus(a,b):
        return tuple(x+y for x,y in zip(a,b))
    def times_c(a):
        return tuple(-x for x in a[3:])+plus(a[:3],a[3:])
    def scale(a,j):
        for _ in range(j%6):
            a=times_c(a)
        return a
    zero=(0,)*6
    forms=[tuple(int(i==j) for j in range(6)) for i in range(3)]+[(-1,-1,-1,0,0,0)]
    forms.extend([plus(forms[i],times_c(forms[(i+1)%4])) for i in range(4)])
    for ex,p in (cycle,P,B):
        f=[scale(forms[p[i]],ex[i]) for i in indices]
        assert plus(plus(f[0],f[1]),plus(f[2],f[3]))==zero
        assert [plus(f[i],times_c(f[(i+1)%4])) for i in range(4)]==f[4:]
    G=closure([shift,sign(17)])
    assert len(G)==64
    for group,expected in [
        (closure([shift,sign(17),multiply(sign(128),P)]),[1,1,2,2,2]),
        (closure([sign(1<<j) for j in range(7)]+[cycle,P,B]),[1]*2+[2]*3+[4]*6+[8]*2),
    ]:
        left=set(group)
        degrees=[]
        while left:
            g=next(iter(left))
            d={multiply(multiply(x,g),y) for x in G for y in G}
            assert d<=left and len(d)%len(G)==0
            degrees.append(len(d)//len(G))
            left-=d
        assert len(group)==len(G)*sum(expected)
        assert sorted(degrees)==expected
        print(f"MacLane |L|={len(group)}, |G|={len(G)}, degrees {sorted(degrees)}")



if __name__=="__main__":
    main()
    projective_monomials()
