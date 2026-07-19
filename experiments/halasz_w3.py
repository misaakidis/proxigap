import numpy as np, math
from halasz_Pd import subgroup

def halasz_general(p, s, w):
    """S = sum_xi prod_a |cos(2pi xi.v_a/p)|, v_a=(a,...,a^w). w in {2,3}."""
    G=subgroup(p,s)
    shape=(p,)*w
    grids=np.indices(shape)               # w arrays of shape p^w
    absprod=np.ones(shape); cosprod=np.ones(shape)
    tp=2*math.pi/p
    for a in G:
        val=np.zeros(shape,dtype=np.int64)
        ap=1
        for j in range(w):
            ap=(ap*a)%p                    # a^{j+1}
            val=(val+grids[j]*ap)%p
        cs=np.cos(tp*val)
        absprod*=np.abs(cs); cosprod*=cs
    S=absprod.sum(); q=np.fft.ifftn(cosprod).real; rho=q.max()
    A=absprod.copy(); A.flat[0]=0.0
    return dict(S=S, rho_over_ann=rho*p**w, maxoff=A.max(),
                pm1=(2.0**s)*q.flat[0], pm1_ann=(2.0**s)/p**w)

print("w=3 Halasz L1 sum S (dissolves iff S poly in s):")
print(f"{'p':>5} {'s':>3} {'w':>2} {'s/p^(1/2)':>9} {'S':>9} {'rho*p^w':>8} {'maxoff':>7} {'pm1/ann':>8}")
for p,s,w in [(37,6,3),(73,9,3),(73,12,3),(163,18,3)]:
    o=halasz_general(p,s,w)
    print(f"{p:>5} {s:>3} {w:>2} {s/math.sqrt(p):>9.2f} {o['S']:>9.2f} {o['rho_over_ann']:>8.2f} "
          f"{o['maxoff']:>7.3f} {o['pm1']/o['pm1_ann']:>8.2f}")
