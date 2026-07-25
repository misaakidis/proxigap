import sys, statistics
from pathlib import Path
sys.path.insert(0, str(Path('experiments').resolve()))
from c1_chebotarev_oddpart import classify, is_prime_odd, iter_orbit_reps
from c1_chebotarev_char0_lib import fD_of
from c1_pi_newton import norm as pnorm

print("Ceiling arithmetic (elementary): |Res(Phi_m,f)| = prod_{j prim}|f(zeta^j)| <= H^phi(m),")
print("H = sum|f_e| <= 6 for a 3+3 multiset difference.  Fold OK needs q | Res(Phi_{n/2},f).\n")
print(f"{'n':>4} {'phi(n/2)':>9} {'ceiling 6^phi':>16} {'window max 4n^2':>16} {'slots = ceil/4n^2':>19}")
for n in (16,32,64,128):
    ph=n//4; ceil=6**ph; win=4*n*n
    print(f"{n:>4} {ph:>9} {ceil:>16} {win:>16} {ceil//win:>19}")

n=16; lo,hi=n*n,4*n*n
tot=ge=zero=0; rats=[]
for ms,ms2 in iter_orbit_reps(n):
    c=classify(ms,ms2,n)
    if c is None: continue
    o=int(c["odd"])
    if not (is_prime_odd(o) and lo<=o<=hi): continue
    if c["kind"]!="both": continue
    f=fD_of(ms,ms2); R=abs(pnorm(f,n//2)); tot+=1
    if R==0: zero+=1; continue
    rats.append(R/o)
    if R>=o: ge+=1
print(f"\nn=16 window-both reps: {tot}   (Res=0: {zero})")
print(f"  |Res(Phi_8,f)|/q :  median {statistics.median(rats):.3f}  max {max(rats):.2f}  min {min(rats):.4f}")
print(f"  |Res| >= q at all (NECESSARY for q|Res):  {ge}/{tot}  ({100*ge/tot:.1f}%)")
print(f"  => at n=16 only {100*ge/tot:.1f}% of window-both reps even clear the size bar,")
print(f"     and those must land exactly on a multiple of q. Hence 0/{tot} is expected.")
