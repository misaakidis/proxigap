import math
exec(open('experiments/r79_matched_gamma_sweep.py').read().split("if __name__")[0])
print("t-variation at fixed (n,q) -- does the threshold move with occupancy t?", flush=True)
for n,q in [(16,2),(16,3)]:
    print(" n=%d q=%d (gamma=%.4f):"%(n,q,q/n), flush=True)
    for t in (2,3,4,5,6,7):
        if 2*t>n: continue
        th,seen=thr(n,q,t,cap=30000)
        print("   t=%d occ=%.3f : thr p=%s log2 p=%s"%(t,t/n,th if th else "none",
              ("%.3f"%math.log2(th)) if th else "nan"), flush=True)
