from graph_coefficients import *
from flint import fmpz_mat
S = Surface()
ns = list(map(len, S.cells))

def matrix(d, cols):
    return fmpz_mat([[v.get(i,0) for i in range(d)] for v in cols])

def values(a):
    h = a.snf()
    vals = [int(h[j,j]) for j in range(min(h.nrows(),h.ncols())) if h[j,j]!=0]
    return len(vals),[v for v in vals if v!=1]

for n in (1,2,3):
    A = matrix(ns[n-1],S.boundary[n])
    B = matrix(ns[n],S.boundary[n+1])
    H,T = A.hnf(transform=True)
    assert T*A == H
    ker = [list(T[i,j] for j in range(ns[n])) for i in range(ns[n]) if all(H[i,j]==0 for j in range(ns[n-1]))]
    U = fmpz_mat(ker)
    assert (U*A).is_zero()
    print('dimension',n,len(ker),'B',values(B),flush=True)
    for h in (z,a,mul(z,a)):
        perm=S.translate(h)[n]
        delta = [[v[perm[j]]-v[j] for j in range(len(v))] for v in ker]
        C=fmpz_mat(B.tolist()+delta)
        print(h,values(C),flush=True)
