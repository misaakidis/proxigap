"""Two-fluid decomposition of the LIST challenge in the INTERIOR band
(lit sweep #5; Lemma L1). Independent of the MCA middle-band work.

Object: E_w fibers on m-subsets of mu_16 = F_17^* (n=16, k=8, rho=1/2).
  X_z = #{ M subset mu_16 : |M|=m, (e_1(M),...,e_w(M)) = z },  w = m-k.
  Lambda_max(m) = max_z X_z = the max fiber = worst-case list.
  A(m) = C(16,m) / 17^w   (average fiber = annealed list).
Interior band J(delta_min) < delta < capacity: agreement
  m in (k, n*sqrt(rho)) = (8, 11.3) -> m in {9,10,11}, w in {1,2,3}.
(m=8 is capacity edge; m>=12 is below Johnson, easy.)

Two-fluid conjecture (L1): Lambda_max(m) <= (exact condensate count) +
poly(n)*A(m). The condensate = antipodally/vanishing-sum-structured M
(Sivek/Lam-Leung; here M closed under x->-x has e_odd = 0). Test whether
(a) the LARGE fibers are all condensate-fed, and (b) the GAS (max fiber
receiving NO condensate subset) tracks poly*A(m).

Full enumeration (C(16,11)=4368 max) -> exact, no sampling.

PREDICTIONS (pre-registered):
 P1 m=9 (w=1, A~673): Lambda_max close to A (deep interior, near capacity
    edge -> lists still large; condensate not yet dominant). Report ratio.
 P2 m=10,11 (A=27.7, 0.89): the fibers with X_z >> A are exactly the
    antipodal-symmetric ones (e_1=0 sector); the GAS max (over fibers with
    no antipodal subset) stays O(poly)*A, i.e. small.
 P3 the antipodal subsets concentrate in the e_odd=0 sector (Sivek);
    removing that sector, the residual histogram is ~annealed (Poisson).
"""
import itertools
from collections import Counter

p, n, k = 17, 16, 8
g = 3
xi = pow(g, (p - 1) // n, p)
MU = [pow(xi, i, p) for i in range(n)]   # mu_16 = F_17^*
assert len(set(MU)) == n
NEG = {x: (p - x) % p for x in MU}       # x -> -x (antipodal partner)

def esym(M, w):
    """first w elementary symmetric functions of M mod p (via poly product)."""
    # coeffs of prod (X - a): e_0=1, e_1=-sum, ... ; return (e_1..e_w) signed
    poly = [1]  # coefficients low->high of prod (X - a); poly[j] = coeff X^j
    for a in M:
        new = [0] * (len(poly) + 1)
        for j, cf in enumerate(poly):
            new[j] = (new[j] - a * cf) % p     # -a * X^j
            new[j + 1] = (new[j + 1] + cf) % p  # X^{j+1}
        poly = new
    d = len(poly) - 1  # = |M|
    # e_i(M) = (-1)^i * coeff of X^{d-i}
    out = []
    for i in range(1, w + 1):
        ei = poly[d - i] * ((-1) ** i) % p
        out.append(ei % p)
    return tuple(out)

def is_antipodal(M):
    S = set(M)
    return all(NEG[x] in S for x in M)

for m in (9, 10, 11):
    w = m - k
    fibers = Counter()
    fibers_gas = Counter()   # only non-antipodal subsets
    antip_count = 0
    for M in itertools.combinations(MU, m):
        z = esym(M, w)
        fibers[z] += 1
        if is_antipodal(M):
            antip_count += 1
        else:
            fibers_gas[z] += 1
    total = sum(fibers.values())
    A = total / p ** w
    Lmax = max(fibers.values())
    Lmax_gas = max(fibers_gas.values()) if fibers_gas else 0
    # e_odd = 0 sector (condensate lands here for antipodal M)
    e1_zero = sum(v for z, v in fibers.items() if z[0] == 0)
    print(f"m={m} w={w}: total={total} A(avg fiber)={A:.2f}  "
          f"Lambda_max={Lmax} ({Lmax/A:.1f}x A)  "
          f"gas_max(non-antipodal)={Lmax_gas} ({Lmax_gas/A:.2f}x A)  "
          f"#antipodal-M={antip_count}")
    # where does Lambda_max sit? is it e_1=0 (condensate sector)?
    zmax = max(fibers, key=fibers.get)
    print(f"      argmax fiber z={zmax}  e_1={'0 (condensate sector)' if zmax[0]==0 else 'nonzero'}"
          f"   e1=0 sector holds {e1_zero} subsets ({100*e1_zero/total:.1f}%)")
