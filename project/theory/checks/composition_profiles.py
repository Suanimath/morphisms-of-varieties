"""Small exact checks of composition, independent of computer algebra packages.

The two tableau algorithms use opposite diagram conventions.  The module
test exhausts actual subspaces over F_2.  The polynomial count uses prime
field points only and makes no assumption that generic counts in the
geometric parameter spaces are attained there.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product
from math import prod
from frobenius_profiles import signature


def trim(x):
    return tuple(i for i in x if i)


def parts(total, slots, upper=None):
    if total == 0:
        yield ()
    elif slots > 0:
        high = min(total, upper) if upper is not None else total
        for first in range(high, 0, -1):
            for tail in parts(total-first, slots-1, first):
                yield (first,) + tail


def transpose(x):
    return tuple(sum(a >= i for a in x) for i in range(1, max(x, default=0)+1))


def size_stat(x):
    return sum(i*k for i, k in enumerate(x))


@lru_cache(None)
def tableaux(a, b, c):
    """Ordinary LR fillings of row shape c/a with content b."""
    if sum(a)+sum(b) != sum(c) or len(a) > len(c):
        return 0
    a = a + (0,)*(len(c)-len(a))
    if any(x > y for x,y in zip(a,c)):
        return 0
    order = [(i,j) for i,row in enumerate(c) for j in range(row-1,a[i]-1,-1)]
    used = [0]*len(b)
    placed = {}

    def count(i):
        if i == len(order):
            return 1
        row, col = order[i]
        top = placed.get((row-1,col), -1)
        right = placed.get((row,col+1), len(b)-1)
        result = 0
        for value in range(top+1, right+1):
            if used[value] == b[value] or (value and used[value-1] <= used[value]):
                continue
            placed[row,col] = value
            used[value] += 1
            result += count(i+1)
            used[value] -= 1
            del placed[row,col]
        return result
    return count(0)


@lru_cache(None)
def chains(a, b, c):
    """Column-height sequences with the field-theoretic rank inequalities."""
    if sum(a)+sum(b) != sum(c) or len(a) > len(c):
        return frozenset()
    content = transpose(b)
    output = set()
    initial = a + (0,)*(len(c)-len(a))
    if any(x > y for x,y in zip(initial,c)):
        return frozenset()

    def extend(i, current, last_heights, path):
        if i == len(content):
            assert current == c
            output.add(path)
            return
        options = [j for j in range(len(c)) if current[j] < c[j]]
        for indices in combinations(options, content[i]):
            nxt = tuple(v+(j in indices) for j,v in enumerate(current))
            if any(x < y for x,y in zip(nxt,nxt[1:])):
                continue
            heights = sorted(nxt[j] for j in indices)
            if i and any(x <= y for x,y in zip(heights,last_heights)):
                continue
            extend(i+1, nxt, heights, path+(trim(nxt),))
    extend(0, initial, (), (a,))
    return frozenset(output)


def check_tableaux(limit=10):
    count = 0
    valid = 0
    for d in range(limit+1):
        for left in range(d+1):
            for a,b,c in product(parts(left,4),parts(d-left,4),parts(d,4)):
                count += 1
                number = tableaux(a,b,c)
                assert len(chains(a,b,c)) == number, (a,b,c,number)
                if not number:
                    continue
                valid += 1
                n = len(c)
                excess = size_stat(c)-size_stat(a)-size_stat(b)
                x = (a+(0,)*n)[:n]
                y = (b+(0,)*n)[:n]
                top = tuple(i+j for i,j in zip(x,y))
                assert excess >= 0 and (excess == 0) == (top == c)
                if not excess:
                    assert number == 1
    assert tableaux((2,1),(2,1),(3,2,1)) == 2
    print(f"LR rules agree on {count} triples, {valid} allowed")


def check_rectangles(limit=5):
    cases = 0
    for n, r in [(2,1), (3,1), (3,2), (4,2)]:
        ell = n-r
        for total in range(limit+1):
            for i in range(total+1):
                for a,b in product(parts(i,n),parts(total-i,r)):
                    aa = a+(0,)*n
                    for s in range(i+1):
                        for c in parts(total-s,r):
                            test = False
                            support = False
                            for beta in parts(s,ell):
                                pair = sum(tableaux(eta,beta,a)*tableaux(eta,b,c)
                                           for eta in parts(i-s,r))
                                beta_padded = beta+(0,)*(ell-len(beta))
                                for shift in (1,2):
                                    q = shift + max(b+c,default=0)
                                    d = tuple(q+v for v in beta_padded)+c
                                    number = tableaux((q,)*ell+b,a,d)
                                    assert number == pair, (n,r,a,b,c,beta,d)
                                    cases += 1
                                test |= bool(pair)
                            for eta in parts(i-s,r):
                                pad = eta+(0,)*r
                                if all(aa[j] >= pad[j] >= aa[j+ell] for j in range(r)):
                                    support |= bool(tableaux(eta,b,c))
                            assert test == support, (a,b,c,r)
    print(f"Rectangular and two-stage rules agree on {cases} truncations")


def f2_planes(n, r):
    """All r-planes of F_2^n via reduced row echelon bases encoded as integers."""
    for pivots in combinations(range(n),r):
        free = [(i,j) for i,x in enumerate(pivots) for j in range(x+1,n)
                if j not in pivots]
        for mask in range(1<<len(free)):
            rows = [1<<x for x in pivots]
            for bit,(i,j) in enumerate(free):
                if (mask>>bit)&1:
                    rows[i] |= 1<<j
            yield tuple(rows)


def bitrank(vectors):
    pivots = {}
    for x in vectors:
        while x:
            i = x.bit_length()-1
            if i not in pivots:
                pivots[i] = x
                break
            x ^= pivots[i]
    return len(pivots)


def nilpotent_checks(limit=6):
    nplanes = stable = all_chains = 0
    for d in range(limit+1):
        planes = [w for r in range(d+1) for w in f2_planes(d,r)]
        for c in parts(d,d):
            # Right shift, killing the last vector of each nilpotent chain.
            mask = (1<<d)-1
            offset = 0
            for width in c:
                mask ^= (1<<offset)
                offset += width

            def image(w):
                return tuple((x&mask)>>1 for x in w)

            vs = [tuple(1<<i for i in range(d))]
            for _ in range(max(c, default=0)):
                vs.append(image(vs[-1]))
            seen = set()
            for w in planes:
                nplanes += 1
                if bitrank(w+image(w)) != len(w):
                    continue
                stable += 1
                current = w
                path = []
                multiplicities = []
                while True:
                    ranks = [bitrank(power+current) for power in vs]
                    path.append(transpose(tuple(x-y for x,y in zip(ranks,ranks[1:]))))
                    h = bitrank(current)
                    if not h:
                        break
                    current = image(current)
                    multiplicities.append(h-bitrank(current))
                a = path[0]
                b = transpose(multiplicities)
                item = (a,b,tuple(path))
                assert item[2] in chains(a,b,c), (a,b,c,item)
                seen.add(item)
            expected = {(a,b,path) for h in range(d+1)
                        for a,b in product(parts(d-h,d),parts(h,d))
                        for path in chains(a,b,c)}
            assert seen == expected, (c,expected-seen)
            all_chains += len(seen)
    print(f"Nilpotent modules over F_2, {nplanes} planes, {stable} stable, "
          f"{all_chains} different prescribed sequences realized")


def gauss(n,r,p):
    if not 0 <= r <= n:
        return 0
    return prod(p**n-p**j for j in range(r)) // prod(p**r-p**j for j in range(r))


def check_pairs(p):
    n=2
    matrices = [tuple(tuple(row[i*n:(i+1)*n]) for i in range(n))
                for row in product(range(p),repeat=n*n)]
    profile = {mat:trim(reversed(signature(n,1,mat,p)[0])) for mat in matrices}
    counts = Counter()
    for f,g in product(matrices,repeat=2):
        # The arrays describe x^[p] - F x, and likewise G.
        c0 = [[-sum(g[i][l]*f[l][j] for l in range(n)) % p
               for j in range(n)] for i in range(n)]
        data = tuple(tuple(y for j in range(n)
                           for y in (c0[i][j],(g[i][j]+f[i][j])%p))
                     for i in range(n))
        c = trim(reversed(signature(n,2,data,p)[0]))
        a,b = profile[f], profile[g]
        assert tableaux(a,b,c)>0
        counts[data,a,b,c] += 1
    for (data,a,b,c), number in counts.items():
        if size_stat(c) == size_stat(a)+size_stat(b):
            assert number <= gauss(4-sum(c),2-sum(b),p)
    if p == 2:
        # Enumerate all invariant 2-planes in each 4-dimensional companion
        # and compare every fiber with direct polynomial composition.
        expected = Counter()
        low = (1,4)
        complements = [w for w in f2_planes(4,2) if bitrank(w+low)==4]
        for data in product(product(range(2),repeat=4),repeat=2):
            vectors = tuple(sum(t<<j for j,t in enumerate(row)) for row in data)
            by_basis = (2, vectors[0], 8, vectors[1])
            images = [0]*16
            for i in range(1,16):
                images[i]=images[i&(i-1)]^by_basis[(i&-i).bit_length()-1]
            for w in complements:
                if bitrank(w+tuple(images[v] for v in w)) == 2:
                    expected[data] += 1
        observed = Counter()
        for (data,a,b,c), number in counts.items():
            observed[data] += number
        assert observed == expected
    print(f"p={p}, two degree-p maps of the plane, {sum(counts.values())} pairs, "
          f"{len(set(key[0] for key in counts))} composites over the prime field")


def lengths():
    count=0
    for p in (2,3,5):
        for c in range(1,13):
            for b in range(c+1):
                for d in range(c+1):
                    length = sum(p**(h*(c-d-b+h))*gauss(d,h,p)*gauss(c-d,b-h,p)
                                 for h in range(max(0,d+b-c),min(b,d)+1))
                    assert length == gauss(c,b,p)
                    count+=1
    print(f"Gaussian length sums checked for {count} degree choices")


if __name__ == "__main__":
    check_tableaux()
    check_rectangles()
    nilpotent_checks()
    check_pairs(2)
    check_pairs(3)
    lengths()
    print("All composition checks passed.")
