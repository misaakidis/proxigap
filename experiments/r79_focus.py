import itertools, collections, math
from fractions import Fraction
exec(open('experiments/r79_matched_gamma_sweep.py').read().split("if __name__")[0])
print("MATCHED-gamma lines (cells that HAVE collisions), t = 4:", flush=True)
print("  gamma=1/16 : (n,q) = (16,1),(32,2),(64,4)", flush=True)
print("  gamma=1/32 : (n,q) = (32,1),(64,2)", flush=True)
for n, q in [(16,1),(32,2),(64,4),(32,1),(64,2),(64,1)]:
    th, seen = thr(n, q, 4, cap=40000)
    print("   n=%2d q=%d gamma=%-5s : thr p=%s log2 p=%s"
          % (n, q, str(Fraction(q,n)), th if th else "none>40k",
             ("%.3f"%math.log2(th)) if th else "nan"), flush=True)
print(flush=True)
print("t-variation at n=16, q=2 (gamma=1/8):", flush=True)
for t in (3,4,5,6):
    th, seen = thr(16, 2, t)
    print("   t=%d : thr p=%s log2 p=%s" % (t, th if th else "none",
          ("%.3f"%math.log2(th)) if th else "nan"), flush=True)
