"""QUANTUM_ALGOS ROUND 1 -- the Ideal Lattice Challenge cost curve.

Times LLL (then optional BKZ blocks) on a challenge basis and reports the achieved root-Hermite
factor and the margin to the Approx-SVP bar d*det^(1/d).  Used to answer "can we attempt the
highest dimension?" with measurement instead of impression -- see IDEAL_LATTICE_CHALLENGE.md sec.6.

Measured on 4 cores, fplll 0.6.4, no BKZ pruning strategies:
    d=196  LLL   63 s  delta 1.02065   clears its bar 3.57x
    d=256  LLL  304 s  delta 1.02123   clears its bar 1.18x
    d=300  LLL  850 s  delta 1.02091   MISSES  (overshoots 1.66x)
so the LLL-only Approx-SVP frontier is d ~ 266, and LLL wall-clock fits ~ d^6.1.

usage: quantum_algos_ilc_dimension_ladder_20260818.py <basisfile> [blocks,comma,separated]
"""
import sys, time, math, json
import quantum_algos_ilc_challenge_20260818 as ilc
from fpylll import IntegerMatrix, LLL, BKZ, FPLLL
FPLLL.set_precision(212)
def best(A):
    b=None
    for i in range(A.nrows):
        n2=sum(int(x)*int(x) for x in A[i])
        if n2 and (b is None or n2<b[0]): b=(n2,[int(x) for x in A[i]])
    return b
path=sys.argv[1]; blocks=[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else []
B,_=ilc.parse(path); d=len(B); det=B[0][0]
rd=math.exp(math.log(det)/d); G=ilc.gh(d,det); bar=d*rd
A=IntegerMatrix.from_matrix(B)
t=time.time(); LLL.reduction(A); tl=time.time()-t
n2,v=best(A); nrm=math.sqrt(n2); delta=(nrm/rd)**(1.0/d)
print(f"{path.split('/')[-1]} d={d}: LLL {tl:.0f}s |v|={nrm:.0f} bar={bar:.0f} "
      f"margin={bar/nrm:.2f}x delta={delta:.5f} aSVP={'YES' if nrm<=bar else 'NO'}", flush=True)
res=dict(path=path,d=d,lll_seconds=tl,norm=nrm,bar=bar,delta=delta,gh=G,vec=v)
for b in blocks:
    t=time.time()
    BKZ.reduction(A, BKZ.Param(block_size=b, flags=BKZ.AUTO_ABORT|BKZ.GH_BND|BKZ.MAX_LOOPS, max_loops=4))
    c=best(A)
    if c[0]<n2: n2,v=c
    nrm=math.sqrt(n2); delta=(nrm/rd)**(1.0/d)
    print(f"   BKZ-{b}: {time.time()-t:.0f}s |v|={nrm:.0f} margin={bar/nrm:.2f}x delta={delta:.5f} "
          f"aSVP={'YES' if nrm<=bar else 'NO'}", flush=True)
    res.update(norm=nrm,delta=delta,vec=v,last_block=b)
json.dump(res, open(f'LADDER_d{d}.json','w'))
