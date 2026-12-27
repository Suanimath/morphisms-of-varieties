"""Exact arithmetic check for the signature table in integral-mixed-four.tex.

For a signature (2,2,m,n) a choice of active conjugacy classes
contributes w/k for each class size k. A zero weight denotes an
inactive index. A missing class size is recorded as zero. All
feasible sums are enumerated in nondecreasing order of denominators,
allowing every permutation of the weights. The recursion uses
rational arithmetic only and has depth at most four.
"""
from fractions import Fraction as F


def expand(value, weights, start=1):
    """Yield every ordered assignment. Entries are indexed by name."""
    if not value:
        yield {name: 0 for name in weights}
        return
    if value < 0 or not weights:
        return
    # The least denominator among remaining nonzero terms is bounded
    # by the total remaining weight divided by the residual value.
    stop = int(sum(weights.values()) / value)
    for name, weight in weights.items():
        reduced = {j: w for j, w in weights.items() if j != name}
        for k in range(start, stop + 1):
            if weight > k * value:
                continue
            for tail in expand(value - weight / k, reduced, k):
                yield {name: k, **tail}


def candidates(m,n):
    q = F(1,4)
    alpha, beta = F(1,m), F(1,n)
    value = (1-alpha-beta)**2
    weights = {'x':q, 'y':q, 'u':alpha**2}
    if n % 2 == 0:
        weights['v'] = beta**2
    for sizes in expand(value,weights):
        i,j = sorted((sizes['x'],sizes['y']),key=lambda k: (k == 0, k))
        if j != 1:
            yield i,j,sizes['u'],sizes.get('v',0),'loops'
    # A cross match coexisting with a zero vector requires M={m,n}.
    if (m & -m) == (n & -n) > 2:
        for mode,w in [('cross',2*alpha*beta),('both',(alpha+beta)**2)]:
            for sizes in expand(value,{'x':q,'y':q,'u':w}):
                k = sizes['u']
                if not k:
                    continue
                i,j = sorted((sizes['x'],sizes['y']),key=lambda k: (k == 0, k))
                if j != 1:
                    yield i,j,k,k,mode


def check():
    if not __debug__:
        raise SystemExit("Run Python without -O. This calculation uses assertions.")
    signatures = {(4,n) for n in range(4,17,2)} | {(6,6)}
    signatures |= {(m,n) for m in range(4,19,2) for n in range(3,12,2)}
    possibilities = {}
    for m,n in sorted(signatures):
        solutions = sorted(set(candidates(m,n)))
        if not solutions:
            continue
        possibilities[m,n] = len(solutions)
        print((m,n), len(solutions))
        for i,j,u,v,mode in solutions:
            if (m,n)==(4,4):
                continue
            if (m,n)==(4,3):
                assert i in (2,3)
            elif (m,n)==(4,5):
                assert (i,j)==(1,5)
            elif (m,n)==(4,6):
                assert (i,j)==(2,2) or (i==1 and (j in range(2,6) or 1 in (u,v)))
            elif (m,n)==(4,8):
                assert i==1 and j in range(2,6)
            elif (m,n)==(4,12):
                assert i==u==v==1
            elif (m,n)==(6,3):
                assert (i,j) in ((1,0),(2,2))
            elif (m,n)==(8,3):
                assert i==1 and (u==1 or j==6)
            elif (m,n)==(12,3):
                assert (i,j)==(1,3)
            else:
                raise AssertionError((m,n,i,j,u,v,mode))
    assert possibilities == {(4,3):4, (4,4):32, (4,5):1, (4,6):22,
                             (4,8):6, (4,12):2, (6,3):2, (8,3):2, (12,3):1}
    print("SIGNATURE TABLE PASSED")


if __name__ == '__main__':
    check()
