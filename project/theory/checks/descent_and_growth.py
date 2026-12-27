"""Exact small tests for the descent and degree formulas.

Each test recomputes finite data from the defining permutations, equations or
incidence matrices. The tests cannot certify existence of the varieties,
flatness of a family or any asymptotic theorem. No external modules are used.
"""
from fractions import Fraction
from itertools import combinations, permutations, product
from collections import Counter


def rank(rows, p=0):
    """Row rank over Q, or over the prime field F_p when p is nonzero."""
    pivots = {}
    for row in rows:
        w = [x % p for x in row] if p else list(map(Fraction, row))
        for j, x in enumerate(w):
            if not x:
                continue
            if j not in pivots:
                pivots[j] = ([(a * pow(x, -1, p)) % p for a in w]
                             if p else [a / x for a in w])
                break
            b = pivots[j]
            for i in range(j, len(w)):
                w[i] -= x * b[i]
                if p:
                    w[i] %= p
    return len(pivots)


def check_pinching():
    """Match shifts before cancelling the translation operator (cor:symfive)."""
    z = (0, 4, -1, -2, 3)
    shifts = (-2, -1, 1, 1, 1)
    assert sorted(z) == sorted(a+b for a, b in zip(z, shifts))
    solutions = {}
    for s in permutations(range(5)):
        # The equation on a cycle is u[s[i]] = u[i] + shifts[i].
        cycle, offset = {}, {}
        ok = True
        for i in range(5):
            if i in cycle:
                continue
            j, value = i, 0
            while j not in cycle:
                cycle[j], offset[j] = i, value
                value += shifts[j]
                j = s[j]
            if j != i or value != 0:
                ok = False
                break
        if ok:
            key = tuple((cycle[i], offset[i]) for i in range(5))
            solutions[key] = s
    components = [q for q in solutions if q[0][0] != q[1][0]]
    assert len(components) == 6
    for q in components:
        assert sorted(q[2:]) == [(0,-2), (0,-1), (1,-1)]
    # A one-cycle matching can meet the two-cycle families only.
    for q in solutions:
        if q in components:
            continue
        assert len({i for i, _ in q}) == 1
        a = q[1][1]
        assert tuple((0, v) for _, v in q) in {
            tuple((0, v + a*i) for i, v in c) for c in components
        }
    edges = set()
    for i, j in combinations(range(6), 2):
        differences = set()
        possible = True
        for (a,b), (c,d) in zip(components[i], components[j]):
            if a == c:
                possible &= b == d
            else:
                differences.add((d-b)//(a-c))
        if possible and len(differences) == 1:
            edges.add((i,j,differences.pop()))
    assert Counter(d for i,j,d in edges) == Counter({0:3, -1:3})
    assert all({d for i,j,d in edges if v in (i,j)} == {0,-1}
               for v in range(6))
    reached = {0}
    for _ in range(6):
        reached.update({v for i,j,_ in edges if reached.intersection({i,j})
                          for v in (i,j)})
    assert len(reached) == 6
    print("  symmetric power",len(solutions),"matchings, six components,"
          " two sets of three pairwise meetings")

    # Mixed quadratic monomials a_i b_j survive modulo the symmetric ones.
    # Every mixed cubic must vanish. Compute ranks in the two graded pieces.
    for n in range(1, 6):
        relations = [[(i,n+i)] for i in range(n)]
        relations += [[(i,n+j),(j,n+i)] for i,j in combinations(range(n),2)]
        for degree in (2,3):
            mon = sorted({tuple(sorted((i,n+j)+tail))
                          for i,j in product(range(n), repeat=2)
                          for tail in product(range(2*n), repeat=degree-2)})
            rows = []
            for rel in relations:
                for tail in product(range(2*n), repeat=degree-2):
                    terms = Counter(tuple(sorted(m+tail)) for m in rel)
                    rows.append([terms[t] for t in mon])
            assert len(mon)-rank(rows) == (n*(n-1)//2 if degree == 2 else 0)
    print("  transverse quotient, mixed quadrics and cubics in dimensions 1 to 5")


def check_finite_actions():
    """Anticanonical and square restrictions for cor:affinefull."""
    for d in range(2, 26):
        for r in range(1,8):
            allowed = []
            for l in range(1,3):
                # Split the intersection with h between vertical components.
                # A zero index means the central component V. Positive
                # indices carry a chain label and its depth.
                types = [(0,0)] + list(product((1,2),range(1,d+2)))
                for support in product(types,repeat=l):
                    e = 2-r*l-sum(d+1-j for _,j in support)
                    if e < 0 or e % 2:
                        continue
                    sc = e//2
                    if any(sc+d*l < sum(j for a,j in support if a==i)
                           for i in (1,2)):
                        continue
                    if r==1:
                        sq = d*l*l + 2*l*sc
                        for i in (1,2):
                            for j in range(1,d+2):
                                sq -= sum(a==i and u>=j for a,u in support)**2
                        if sq:
                            continue
                    allowed.append((l,sc,tuple(j for a,j in support)))
            # This last numerical possibility is eliminated in the text by
            # counting the reducible fibers of the two rulings.
            assert set(allowed) == ({(1,0,(d,))} if r==1 else set())
    print("  ruling constraints, 2 <= d <= 25 and 1 <= r <= 7")


def check_degree_profiles():
    """Enumerate the weighted permutation examples independently."""
    mask = {0,1,3}
    sizes = []
    for s in range(1,13):
        covers = (mask.union(*({(a+b)%12 for b in mask} for a in z))
                  for z in combinations(range(1,12),s-1))
        sizes.append(max(map(len,covers)))
    assert sizes == [3,6,9,10]+[12]*8
    logs = [v-3 for v in sizes]
    assert 2*logs[3] < logs[2]+logs[4]
    assert all(logs[i+1]*i <= logs[i]*(i+1) for i in range(1,11))
    print("  C12 joint degrees, base-p logs",logs)
    # Vertices are integers modulo 4. The point group fixing zero is +/-1.
    edges = [{(i-1)%4,i} for i in range(4)]
    for q in (3,4,5,7,8,9):
        profiles = []
        for s in range(1,5):
            values = []
            for sel in combinations(range(1,4),s-1):
                orbit = {tuple((sign*i)%4 for i in sel) for sign in (-1,1)}
                gain = len(edges[0].union(*(edges[i] for i in sel)))-2
                values.append((len(orbit), q**gain))
            profiles.append(values)
        assert profiles[1] == [(2,q), (1,q*q), (2,q)]
        assert [max(b*i for b,i in row) for row in profiles] == [
            1,q*q,2*q*q,2*q*q]
        assert max(a for a,b in profiles[1])*max(b for a,b in profiles[1])>q*q
    print("  D8, disjoint degree maxima for six prime powers")


def gf_mul(x, y):
    """Multiplication in F16 = F2[t]/(t^4+t+1), polynomial bit notation."""
    a = 0
    while y:
        if y&1:
            a ^= x
        x <<= 1
        if x&16:
            x ^= 0b10011
        y >>= 1
    return a


def check_projective_line():
    inv = {a: next(i for i in range(1,16) if gf_mul(i,a)==1)
           for a in range(1,16)}
    f4 = {x for x in range(16) if gf_mul(gf_mul(x,x),gf_mul(x,x))==x}
    assert len(f4)==4
    infinity = 16
    def act(a,b,c,d,x):
        u,v = ((a,c) if x==infinity else
               (gf_mul(a,x)^b,gf_mul(c,x)^d))
        return infinity if v==0 else gf_mul(u,inv[v])
    group = {tuple(act(a,b,c,d,x) for x in range(17))
             for a,b,c,d in product(f4, repeat=4)
             if gf_mul(a,d)!=gf_mul(b,c)}
    assert len(group)==60 and all(len(set(g))==17 for g in group)
    for x in range(17):
        assert sum(g[x]==x for g in group)==(12 if x in f4|{16} else 5)
    # Compute the different via lower ramification groups at infinity.
    stab = [g for g in group if g[16]==16]
    wild = [g for g in stab if all(g[x]==(x^g[0]) for x in range(16))]
    assert (len(stab)-1)+(len(wild)-1)==14
    print("  PGL2(F4) on P1(F16), stabilizers 12 and 5, different 14")


def subsets(seq):
    return (s for i in range(1,len(seq)+1) for s in combinations(seq,i))


def check_lower_sets():
    """Compare exact maxima via all incidence matrices and via lower sets."""
    runs = 0
    for n, size in [(2,3),(3,2)]:
        box = list(product(range(size),repeat=n))
        data = []
        for S in subsets(box):
            values = set(S)
            closed = all(tuple(v-(j==i) for j,v in enumerate(u)) in values
                         for u in S for i in range(n) if u[i])
            data.append((S,closed))
        sets = list(subsets(list(range(n))))
        for hyper in subsets(sets):
            if set().union(*map(set,hyper))!=set(range(n)):
                continue
            # Only maximal faces matter for the row span.
            if any(set(I)<set(J) for I in hyper for J in hyper):
                continue
            runs += 1
            counters = [[0]*(len(box)+1) for _ in range(4)]
            for S,closed in data:
                rows = []
                for I in hyper:
                    projected = [tuple(s[i] for i in I) for s in S]
                    rows.extend([[int(v==val) for v in projected]
                                 for val in set(projected)])
                if closed:
                    h = sum(any(all(i in I or v==0 for i,v in enumerate(u))
                                for I in hyper) for u in S)
                    counters[0][h] = max(counters[0][h],len(S))
                for j,p in enumerate((2,3,5),1):
                    rho = rank(rows,p)
                    if closed:
                        assert rho == h
                    counters[j][rho] = max(counters[j][rho],len(S))
            for row in counters:
                for b in range(1,len(row)):
                    row[b]=max(row[b],row[b-1])
            assert all(row==counters[0] for row in counters)
    print("  lower-set and incidence optima on 3x3 and 2x2x2 grids for",
          runs,"covering antichains in characteristics 2,3,5")


def check_cyclic_branch():
    # A single row 1+[a] on a cyclic torsion orbit of length n has one
    # dependence. Tensor with 1+[tau] on a second orbit of length two.
    for n in range(2,41):
        rows = []
        for i,j in product(range(n),range(2)):
            support = {(i,j),(i,j^1),((i+1)%n,j),((i+1)%n,j^1)}
            rows.append([int(c in support) for c in product(range(n),range(2))])
        assert rank(rows,2)==n-1
        assert Fraction(2*len(rows),rank(rows,2))==Fraction(4*n,n-1)
    print("  cyclic branch matrices of order 2n for 2 <= n <= 40")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O.")
    check_pinching()
    check_finite_actions()
    check_degree_profiles()
    check_projective_line()
    check_lower_sets()
    check_cyclic_branch()
