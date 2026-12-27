"""Mixed product quotients with q=0 and q=1.

Generate signed cellular chains from the monodromy data. Compute the image
orders twice, first by integral Smith diagonals and then over each finite
ring by unit pivots. All calculations use only the standard library.
"""
from itertools import product
from math import gcd
from graph_coefficients import Group, Curve, combine, add, diagonal, log_image


def mixed(curve, phi, d, shift):
    """Two copies of the curve with (u,phi(u)) and twisted exchange.

    The exchange is (x,y) -> (y,d*x). The involution to be tested
    acts on the two factors by the entries of shift.
    """
    group = curve.group
    mul, act = group.mul, curve.act
    assert phi(d) == d
    assert all(mul(phi(phi(x)),d) == mul(d,x) for x in group.G)
    assert all(phi(mul(x,y)) == mul(phi(x),phi(y)) for x,y in product(group.G,repeat=2))

    def translate(pair, u):
        x,y = pair
        return act(u,x),act(phi(u),y)

    def swap(pair):
        x,y = pair
        return y,act(d,x)

    def action(pair):
        x,y = pair
        return act(shift[0],x),act(shift[1],y)

    oriented, cells, boundary, delta = {}, [], [], []
    for r in range(5):
        representatives = []
        for i in range(max(0,r-2),min(r,2)+1):
            for pair in product(curve.cells[i],curve.cells[r-i]):
                if pair in oriented:
                    continue
                for u in group.G:
                    normal = translate(pair,u)
                    for q,sgn in ((normal,1),(swap(normal),(-1)**(i*(r-i)))):
                        assert q not in oriented, "nonfree cellular orbit"
                        oriented[q] = len(representatives),sgn
                representatives.append(pair)
        cells.append(representatives)
        columns, difference = [], []
        for index,(x,y) in enumerate(representatives):
            col = {}
            for w,c in curve.boundary[x].items():
                j,sign = oriented[w,y]
                add(col,j,sign*c)
            for w,c in curve.boundary[y].items():
                j,sign = oriented[x,w]
                add(col,j,sign*c*(-1)**x[0])
            columns.append(col)
            j,sign = oriented[action((x,y))]
            v = {index:-1}
            add(v,j,sign)
            difference.append(v)
        for j,pair in enumerate(representatives):
            a,s = oriented[action(pair)]
            assert oriented[action(representatives[a])] == (j,s)
            for u in group.G:
                p = translate(pair,u)
                assert oriented[action(p)] == (a,s)
                assert oriented[action(swap(p))] == (a,s*(-1)**(pair[0][0]*pair[1][0]))
        boundary.append(columns)
        delta.append(difference)
        if r:
            for col,v in zip(columns,difference):
                assert not combine(boundary[r-1],col)
                assert combine(columns,v)==combine(delta[r-1],col)
    sizes = list(map(len,cells))
    assert len(oriented) == sum(map(len,curve.cells))**2
    assert sum((-1)**i*k for i,k in enumerate(sizes))*2*len(group.G)==curve.euler**2
    return sizes,boundary,delta


def regular():
    """H=D4 x C2^2. Normal form r^i s^l a^m b^n."""
    def mul(x,y):
        i,l,m,n=x
        j,b,c,e=y
        return (i+(-1)**l*j)%4,l^b,m^c,n^e
    def phi(x):
        i,l,m,n=x
        return (i+2*n)%4,l,m,n^l
    H = Group(product(range(4),range(2),range(2),range(2)),mul)
    vect = ((0,1,0,0),(0,1,1,1),(3,1,0,0),(3,1,1,0),(0,0,0,1))
    return mixed(Curve(H,vect),phi,(1,0,1,0),((2,0,0,0),H.e))


def irregular(a,k=1):
    """H=C_{2^a} x C_{2^{a+1}}, with 2k simple branch points on the base."""
    n=2**a
    def mul(x,y):
        return (x[0]+y[0])%n,(x[1]+y[1])%(2*n)
    def phi(x):
        return -x[0]%n,(2*x[0]+x[1])%(2*n)
    H = Group(product(range(n),range(2*n)),mul)
    d, gamma = (0,1),(n//2,0)
    vect = ((1,0),d)+(gamma,)*(2*k)
    return mixed(Curve(H,vect,1),phi,d,(gamma,gamma))


def smith(cols):
    r,s,_ = diagonal(cols)
    return r,s


def image_order(info,power):
    rank,ds = info
    return rank*power-sum(gcd(d,2**power).bit_length()-1 for d in ds)


def analyze(example,expected_chains,torsion):
    counts,boundary,delta=example
    assert counts==expected_chains
    print("Chain ranks",counts)
    bd=list(map(smith,boundary))
    assert bd[2][1]==bd[3][1]==torsion
    assert not bd[1][1] and not bd[4][1]
    answer=[]
    for i in (1,2,3):
        left,right=boundary[i],boundary[i+1]
        offset=counts[i-1]
        block=[dict(c) for c in left]
        for c,v in zip(block,delta[i]):
            c.update({offset+k:q for k,q in v.items()})
        block.extend({offset+k:q for k,q in c.items()} for c in right)
        info=smith(block)
        assert info[0]==bd[i][0]+bd[i+1][0]
        print("Degree",i,"nonunit Smith entries of block",info[1])
        values=[]
        for power in range(1,6):
            a,b,c=[image_order(s,power) for s in (bd[i],bd[i+1],info)]
            assert [a,b,c]==[log_image(M,2,power) for M in (left,right,block)]
            values.append(c-a-b)
        answer.append(values)
    return list(zip(*answer))


def main():
    a=analyze(regular(),[16,160,512,560,196],(2,2,2,8))
    assert a==[(0,2,0),(0,0,0)]+[(1,2,1)]*3
    print("Regular mixed case, exponents 1 through 5",a)
    for l in (1,2):
        a=analyze(irregular(l),[m*4**(l-1) for m in (4,32,80,64,16)],(4,))
        assert a==[(0,0,0)]+[(2-l,2,2-l)]*4
        print("Mixed irregular case",l,"exponents 1 through 5",a)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Run without -O.")
    main()
