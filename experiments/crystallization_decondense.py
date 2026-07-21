"""
KP / cluster-expansion indicator: is the deviation from Poisson ENTIRELY the commensurate
condensate, leaving the incommensurate (interior) sector clean Poisson?

For w=2 the commensurate strata are the axes {p1=0} and {p2=0} (z=0, and the dilation/
antipodal-structured lines). We compute cumulants of the value distribution (i) over ALL
fibres and (ii) over the INTERIOR only (p1!=0 and p2!=0), and compare the interior max to
the Poisson prediction. Poisson interior (kappa_k/mean ~ 1, max ~ Poisson) => the gas does
not crystallize incommensurately => cluster expansion converges off the condensate.
"""
import numpy as np, itertools, math
from crystallization_probe import roots_of_unity, poisson_max_pred

def analyze(n, m, p, chunk=1_000_000):
    x = roots_of_unity(n, p); x2 = (x * x) % p
    counts = np.zeros(p * p, dtype=np.int64)
    it = itertools.combinations(range(n), m)
    while True:
        blk = list(itertools.islice(it, chunk))
        if not blk: break
        a = np.array(blk, dtype=np.int64)
        s1 = x[a].sum(1) % p; s2 = x2[a].sum(1) % p
        counts += np.bincount(s1 * p + s2, minlength=p * p)
    G = counts.reshape(p, p)                        # G[p1, p2]
    # interior = p1 != 0 and p2 != 0
    interior = G[1:, 1:].ravel()
    axes_max = max(int(G[0, :].max()), int(G[:, 0].max()))
    def cum(v):
        v = v.astype(np.float64); mu = v.mean()
        c = [np.mean((v - mu) ** k) for k in range(7)]
        k2 = c[2]; k3 = c[3]; k4 = c[4] - 3*c[2]**2
        k5 = c[5] - 10*c[3]*c[2]; k6 = c[6] - 15*c[4]*c[2] - 10*c[3]**2 + 30*c[2]**3
        return mu, (k2/mu, k3/mu, k4/mu, k5/mu, k6/mu)
    A = counts.sum() / (p*p)
    mu_all, k_all = cum(counts)
    mu_in, k_in = cum(interior)
    pm_in = poisson_max_pred(interior.mean(), interior.size)
    imax = int(interior.max())
    print(f"\n=== n={n} m={m} p={p}  A={A:.3g} ===")
    print(f"  global max   = {int(counts.max())} at {'z=0' if counts.argmax()==0 else divmod(int(counts.argmax()),p)}")
    print(f"  axes max     = {axes_max}   (commensurate strata p1=0 or p2=0)")
    print(f"  INTERIOR max = {imax}   Poisson-pred(interior) = {pm_in}   ratio={imax/max(1,pm_in):.2f}")
    print(f"  cumulants k_k/mean  ALL     : " + " ".join(f"{v:8.2f}" for v in k_all))
    print(f"  cumulants k_k/mean  INTERIOR: " + " ".join(f"{v:8.2f}" for v in k_in))
    return dict(n=n,m=m,p=p,A=A,imax=imax,pm_in=pm_in,axes_max=axes_max,k_in=k_in)

if __name__ == "__main__":
    for (m, p) in [(8,2113),(8,3329),(8,6529),(6,1153),(6,2113),(5,1153),(5,2113)]:
        analyze(32, m, p)
