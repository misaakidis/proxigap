"""Exact exploratory carry-separation certificates for a two-hole family.

Default N=16,32,64 takes seconds; optionally pass conductors as arguments.
V={0,...,N/2-1} minus {0,N/4}; j=|V|/2. Solve divisibility by 4
as an affine binary system, then construct the quadratic next carry on its
solution space. A linear functional identically 1 certifies no 8-divisibility
for every section of V. This does not prove a uniform-in-N theorem.
See notes/BINARY_CARRY_PROOF_DIRECTION_20261112.md, section 12.
"""
import sys,itertools,random
from binary_carry_proof_audit import records,shift,valuation

def check_depth_counterexample():
 """A fixed exact witness against a uniform exclusion of 8-divisibility."""
 N=256;d=128;V=[v for v in range(d) if v not in (0,64)]
 mask=0x2eabc08cd4ed868e498db097911d2088
 T=[v+d*((mask>>i)&1) for i,v in enumerate(V)]
 E=records(T,N)[63]
 assert any(E) and all(x%8==0 for x in E) and valuation(E)==384
 print('N 256 exact nonzero witness: v_pi(e_63)=384=3d',flush=True)

def affine(rows,n):
 rows=rows[:];piv=[];k=0
 for c in range(n):
  p=next((i for i in range(k,len(rows)) if rows[i]>>c&1),None)
  if p is None:continue
  rows[k],rows[p]=rows[p],rows[k]
  for i in range(len(rows)):
   if i!=k and rows[i]>>c&1:rows[i]^=rows[k]
  piv.append(c);k+=1
 if any((r&((1<<n)-1))==0 and r>>n&1 for r in rows):return None
 a=sum(((rows[i]>>n)&1)<<c for i,c in enumerate(piv));basis=[]
 for f in range(n):
  if f not in piv:basis.append((1<<f)|sum(((rows[i]>>f)&1)<<c for i,c in enumerate(piv)))
 return a,basis

def run(N):
 assert N>=8 and N&(N-1)==0
 d=N//2;V=[i for i in range(d) if i not in (0,d//2)];m=len(V);j=m//2
 full=records(V,N);E=full[j];assert all(x%2==0 for x in E)
 def remove(poly,v,degree):
  out=[poly[0]]
  for r in range(1,degree+1):
   out.append([x-y for x,y in zip(poly[r],shift(out[-1],v))])
  return out
 deleted=[remove(full,v,j-1) for v in V]
 D=[shift(deleted[i][j-1],v) for i,v in enumerate(V)]
 D2={}
 for i,l in itertools.combinations(range(m),2):
  pair=shift(remove(deleted[i],V[l],j-2)[j-2],V[i]+V[l])
  D2[i,l]=sum((x%2)<<r for r,x in enumerate(pair))
 rows=[sum((D[i][r]%2)<<i for i in range(m))|((E[r]//2%2)<<m) for r in range(d)]
 solution=affine(rows,m)
 if solution is None:
  print("N",N,"no mod4 solutions",flush=True);return
 a,K=solution;k=len(K)
 def ev(bits):
  s=a
  for i in range(k):
   if bits>>i&1:s^=K[i]
  chosen=[i for i in range(m) if s>>i&1]
  F=E[:]
  for i in chosen:
   F=[x-2*y for x,y in zip(F,D[i])]
  quad=0
  for i,l in itertools.combinations(chosen,2):quad^=D2[i,l]
  F=[x+4*((quad>>r)&1) for r,x in enumerate(F)]
  assert all(x%4==0 for x in F)
  return sum((x//4%2)<<r for r,x in enumerate(F))
 C=ev(0);L=[ev(1<<i)^C for i in range(k)];pairs=list(itertools.combinations(range(k),2));B=[ev((1<<i)|(1<<l))^C^L[i]^L[l] for i,l in pairs]
 coeff=[C]+L+B
 signatures=[sum(((x>>r)&1)<<idx for idx,x in enumerate(coeff))
             for r in range(d)]
 sparse=[(r,) for r,x in enumerate(signatures) if x==1]
 if not sparse:
  sparse=[(r,s) for r,s in itertools.combinations(range(d),2)
          if signatures[r]^signatures[s]==1]
 # linear functional w with w*C=1, w*L=w*B=0
 sep=affine([x|((idx==0)<<d) for idx,x in enumerate(coeff)],d)
 if sep is not None:
  witness=sep[0]
  assert all(((witness & x).bit_count()%2)==(idx==0)
             for idx,x in enumerate(coeff))
 if N==64:
  assert k==24 and sep is not None and sep[0]==0x5554
 if N==128:
  assert k==52 and sep is not None and sep[0]==0x44555444
 rng=random.Random(N)
 for _ in range(12):
  t=rng.randrange(1<<k);pred=C
  for i,x in enumerate(L):
   if t>>i&1:pred^=x
  for (i,l),x in zip(pairs,B):
   if t>>i&1 and t>>l&1:pred^=x
  assert pred==ev(t)
  s=a
  for i in range(k):
   if t>>i&1:s^=K[i]
  direct=records([v+d*((s>>i)&1) for i,v in enumerate(V)],N)[j]
  assert all(x%4==0 for x in direct)
  assert pred==sum((x//4%2)<<r for r,x in enumerate(direct))
 print('N',N,'rank',m-k,'free',k,'C',hex(C),'separator',None if sep is None else hex(sep[0]),flush=True)
 print('separator freedom',None if sep is None else len(sep[1]),
       'one/two-coordinate certificates',sparse[:8],flush=True)
 if k<=12:
  zeros=0
  for t in range(1<<k):
   Q=C
   for i,x in enumerate(L):
    if t>>i&1:Q^=x
   for (i,l),x in zip(pairs,B):
    if t>>i&1 and t>>l&1:Q^=x
   assert Q==ev(t)
   zeros+=Q==0
  print('quadratic zeros',zeros,flush=True)
 return dict(N=N,d=d,V=V,j=j,offset=a,kernel=K,coeff=coeff,separator=sep)
if __name__=='__main__':
 check_depth_counterexample()
 for N in (list(map(int,sys.argv[1:])) or [16,32,64]):run(N)
