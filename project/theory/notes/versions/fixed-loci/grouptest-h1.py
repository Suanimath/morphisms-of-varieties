from itertools import combinations_with_replacement
from functools import reduce
from operator import xor
def go(r,lo,hi):
 N=2**r
 G=range(1,N)
 V={g:sum(1<<x for x in G if (g&x).bit_count()%2) for g in G}
 def tran(A,i):return sum(1<<(x^i) for x in G if A>>x&1)
 def pa(A):return [x for x in G if A>>x&1]
 D={}
 for n in range(lo,hi+1):
  for L in combinations_with_replacement(G,n):
   if reduce(xor,L):continue
   if reduce(int.__or__,(V[g] for g in L))!=2**N-2:continue
   A=sum(1<<x for x in G if sum(V[g]>>x&1 for g in L)>=4)
   if not A or A&6:continue
   P=tuple(sorted(set(L)))
   if all(A&V[p] for p in P): D.setdefault(A,{}).setdefault(P,L)
 print('poss',r,len(D),sum(map(len,D.values())),flush=True)
 k=0
 for A,AA in D.items():
  I=tran(A,1)|tran(A,2)
  for B,BB in D.items():
   if B&I:continue
   S=A&B
   if S.bit_count()<2:continue
   k+=1
   for P,L in AA.items():
    if not all(S&V[p] for p in P):continue
    for Q,M in BB.items():
     if any((v&3)!=3 for v in set(P)&set(Q)):continue
     if not all(S&V[p]&V[q] for p in P for q in Q):continue
     print('SUCCESS',r,L,M,pa(A),pa(B),pa(S),flush=True)
     return
 print('no',r,k,flush=True)
go(2,5,15)
go(3,5,12)
go(4,5,9)
