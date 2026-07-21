import itertools, sys, math
sys.path.insert(0,'/tmp')
from char0_mw import key, d0_of, fibres

n=16
print("=== JOB 2: complement duality  M <-> M^c  maps fibres at (m,w) to fibres at (n-m,w) ===")
print(f"{'m':>3} {'w':>3} | {'#fibres(m)':>11} {'#fibres(n-m)':>13} | partition matches under complement?")
for m in [2,3,4,5,6]:
    for w in [1,2,3]:
        if w>=m or w>=n-m: continue
        Bm=fibres(n,m,w); Bc=fibres(n,n-m,w)
        comp=lambda M: tuple(sorted(set(range(n))-set(M)))
        ok=True
        for k1,v in Bm.items():
            img=set(comp(M) for M in v)
            k2=key(next(iter(img)),n,w)
            if set(Bc[k2])!=img: ok=False; break
        print(f"{m:>3} {w:>3} | {len(Bm):>11} {len(Bc):>13} | {ok}")
print()
print("=== parameter map: m=(1-d)n, k=rho*n, w=m-k=(1-d-rho)n; complement m'=n-m ===")
print("   delta' = 1-delta ;  w'=w  =>  rho' = 2*delta+rho-1")
hdr=("rho","delta","rho_p","delta_p","gap","gap_p","locus","preserved?")
print("{:>6} {:>8} {:>8} {:>8} {:>8} {:>8} {:>9} {:>10}".format(*hdr))
for rho,lab in [(0.25,'Johnson'),(0.5,'Johnson'),(0.81,'Johnson'),(0.25,'capacity'),(0.5,'capacity'),(0.36,'interior')]:
    if lab=='Johnson': delta=1-math.sqrt(rho)
    elif lab=='capacity': delta=1-rho
    else: delta=(1-math.sqrt(rho)+1-rho)/2
    rhop=2*delta+rho-1; deltap=1-delta
    g=1-delta-rho; gp=1-deltap-rhop
    if lab=='Johnson':   chk=abs(deltap-(1-math.sqrt(rhop)))<1e-12
    elif lab=='capacity':chk=abs(deltap-(1-rhop))<1e-12
    else: chk=(1-math.sqrt(rhop)<deltap<1-rhop)
    print(f"{rho:>6.3f} {delta:>8.4f} {rhop:>8.4f} {deltap:>8.4f} {g:>8.4f} {gp:>8.4f} {lab:>9} {str(chk):>10}")
