"""R113 CHECK 3 -- (a) locate DEEP's arithmetic error; (b) test whether the
'fifth half' is prize-specific (R76's defining property) or universal;
(c) Patterson totals on the DIFFERENCE configuration, the actual harith object;
(d) the two-sided coexistence test, #163 low-k data + #172 high-k data."""
import math, json, itertools
from fractions import Fraction

n=2**20; q=4096; t=n//2-q
def l2c(N,k): return (math.lgamma(N+1)-math.lgamma(k+1)-math.lgamma(N-k+1))/math.log(2)

print("--- (a) where DEEP's 2.49 bits went ---")
th=Fraction(t,n); thf=float(th)
H2=-(thf*math.log2(thf)+(1-thf)*math.log2(1-thf))
corr=0.5*math.log2(2*math.pi*n*thf*(1-thf))
print(f"  theta = t/n = {th} = {thf:.12f}")
print(f"  H2(theta) EXACT to 12 d.p. = {H2:.12f}   (DEEP used 0.999958)")
print(f"  n*H2 = {n*H2:.4f}   (DEEP wrote 1048531.9, error {1048531.9-n*H2:+.2f})")
print(f"  Stirling correction -0.5*log2(2 pi n th(1-th)) = {-corr:.4f}  (DEEP used -10.3)")
print(f"  n*H2 - corr = {n*H2-corr:.4f}  vs exact log2C = {l2c(n,t):.4f}")
print(f"  => DEEP's H2 was high by {0.999958-H2:.3e}; times n = {(0.999958-H2)*n:+.2f} bits."
      f"  THAT IS THE WHOLE ERROR.")

print("\n--- (b) is the 'fifth half' prize-specific or universal? ---")
print("  R76's halves 1/3/4 all reduce to D = 2q and FAIL off-prize (q=3000, 4095).")
print("  test log2 C(N/2, T/2) / log2 C(N,T) at prize and OFF prize:")
for (N,T,lab) in [(2**20, 2**19-4096,'PRIZE'), (2**20, 2**18,'off: t/n=1/4'),
                  (2**20, 3*2**17,'off: t/n=3/8'), (2**18, 70000,'off: n not prize'),
                  (12000, 3000,'off: n not a 2-power')]:
    r=l2c(N//2,T//2)/l2c(N,T)
    print(f"    {lab:<22} n={N:<8} t={T:<8} ratio = {r:.8f}")
print("  the ratio -> 1/2 for EVERY (n,t): it is the extensivity of the binomial")
print("  entropy at fixed density theta, applied to an index-2 subgroup.")

print("\n--- (c) Patterson totals on the DIFFERENCE configuration ---")
ok=True
for nn in (8,16):
    for tt in (2,3):
        for A in itertools.combinations(range(nn),tt):
            rest=[x for x in range(nn) if x not in A]
            for B in itertools.combinations(rest,tt):
                c=[0]*nn
                for x in A: c[x]=1
                for x in B: c[x]=-1
                P=[sum(c[x]*c[(x+u)%nn] for x in range(nn)) for u in range(nn)]
                if P[0]!=2*tt or sum(P)!=0: ok=False
print(f"  for every disjoint pair (A,B), |A|=|B|=t, c = 1_A - 1_B:")
print(f"    P(0) = 2t  and  sum_u P(u) = 0, exhaustively at n=8,16, t=2,3 -> {ok}")

print("\n--- (d) the two-sided coexistence test ---")
d=json.load(open('/home/user/proxigap/experiments/results_eps_fine_sweep.json'))
QUANT=0.9377495412756814   # the level spacing quoted by R103.4
print("  #163, 6 seeds/k -- integer level m = round(gap_ratio/quantum):")
for row in d['primary_instance']['table']:
    k=row['k']
    if k>5: continue
    ms=sorted(round(v/QUANT) for v in row['gap_ratio_values'])
    lev=sorted(set(ms)); spread=(max(lev)-min(lev)) if lev else 0
    hole = [x for x in range(min(lev),max(lev)+1) if x not in lev] if lev else []
    print(f"    k={k} eps={row['eps']:.5f}  m-values {ms}  distinct {lev}  "
          f"interior holes {hole}")
print("  #172, 200 seeds/k (from the banked histograms):")
h={3:{0:1,1:3,2:28,3:95,4:7,5:3,6:6,7:38,8:18,12:1},
   4:{0:66,1:30,2:18,3:65,4:11,6:4,7:4,8:2},
   5:{0:112,1:44,2:13,3:26,4:5}}
for k in (3,4,5):
    print(f"    k={k}: {h[k]}")
print("  #163 bands: eps_c bracket 0.09-0.13 -> k in {3,4};"
      " full crossover eps 0.09-0.25 -> k in {3..8}")
