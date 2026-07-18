"""The uniform saving lemma (retargeted M1): the load-bearing quantity.

MCA-agent sharpening. Lambda_max = max_z X_z, X_z = #{m-subsets M of mu_n :
p_{<=w}(M) = z}, z ranging over F_p^w. The moment ladder:

  max_z X_z <= (sum_z X_z^{2r})^{1/2r}.

r=1 (second moment / pair correlation P = sum_z X_z^2) gives, by Cauchy-Schwarz,
only max_z X_z <= sqrt(P) = C(n,m)/q^{w/2} = A * q^{w/2}  (A = annealed max).
That is q^{w/2} ABOVE the annealed baseline -- the second moment pins the
TYPICAL fiber, not the max. Closing to poly*A needs the full ladder to
2r ~ w*log q / log(1/delta), and every rung rides on the UNIFORM per-character
saving

  delta := max_{xi != 0} |Shat(xi)| / C(n,m),   Shat(xi) = sum_{M} psi(xi . p_{<=w}(M)),

with the sum over m-SUBSETS (not ordered tuples). If delta < 1 uniformly in xi,
the off-diagonal mass q^w * (delta C(n,m))^{2r} drops below the main term once
2r >= w log q / log(1/delta), and max_z X_z <= poly(n,r) * A. If delta -> 1 for
some resonant xi, the ladder breaks and you fall back to A*q^{w/2}.

r=1 does NOT test delta: Parseval fixes the ell^2 average of |Shat|^2
(= q^w * P), not the sup. A single resonant character can keep P near-annealed
while breaking the ladder. So the second moment being annealed is NECESSARY,
not SUFFICIENT.

THIS SCRIPT measures the load-bearing quantity directly: delta over m-subsets,
in both regimes (large mu_n: n > sqrt p; small mu_s: index >> 1). Reports:
  - delta = max_{xi!=0} |Shat(xi)| / C(n,m)
  - the implied ladder length 2r* = ceil(w log q / log(1/delta))
  - the resonant xi achieving the max (is it structured? antipodal fold axis?)
"""
import itertools
import cmath
from math import comb, log, ceil


def setup(n):
    p = n + 1
    while not (all(p % d for d in range(2, int(p**0.5) + 1)) and (p - 1) % n == 0):
        p += 1
    for g in range(2, p):
        h = pow(g, (p - 1) // n, p)
        if len({pow(h, i, p) for i in range(n)}) == n:
            return p, [pow(h, i, p) for i in range(n)]


def bigger_field(n, mult):
    p = n * mult + 1
    while not all(p % d for d in range(2, int(p**0.5) + 1)):
        p += n
    for g in range(2, p):
        h = pow(g, (p - 1) // n, p)
        if len({pow(h, i, p) for i in range(n)}) == n:
            return p, [pow(h, i, p) for i in range(n)]


def psum(M, w, p):
    return tuple(sum(pow(a, j, p) for a in M) % p for j in range(1, w + 1))


def run(n, m, w, p, MU, regime):
    subsets = list(itertools.combinations(MU, m))
    C = len(subsets)                       # = comb(n, m)
    ps = [psum(M, w, p) for M in subsets]
    # X_z distribution and second moment
    from collections import Counter
    Xz = Counter(ps)
    P = sum(v * v for v in Xz.values())    # second moment sum_z X_z^2
    A = C / p**w                           # annealed max
    cs_bound = P**0.5                      # Cauchy-Schwarz max bound
    # uniform saving delta = max_{xi!=0} |Shat(xi)| / C
    best = (0.0, None)
    for xi in itertools.product(range(p), repeat=w):
        if not any(xi):
            continue
        s = 0j
        for z in ps:
            ph = sum(xi[j] * z[j] for j in range(w)) % p
            s += cmath.exp(2j * cmath.pi * ph / p)
        a = abs(s)
        if a > best[0]:
            best = (a, xi)
    delta = best[0] / C
    max_Xz = max(Xz.values())
    ladder = ceil(w * log(p) / log(1 / delta)) if delta < 1 else float('inf')
    print(f"[{regime}] n={n} m={m} w={w} p={p} idx={(p-1)//n}  C(n,m)={C}")
    print(f"    annealed A={A:.3g}  max_z X_z={max_Xz}  (max/A={max_Xz/A:.2f})")
    print(f"    2nd-moment P={P}  sqrt(P)=CS-bound={cs_bound:.1f}  (CS/A={cs_bound/A:.1f}, gap~q^(w/2)={p**(w/2):.1f})")
    print(f"    delta=max|Shat(xi!=0)|/C = {delta:.4f}  at xi={best[1]}  ->  ladder 2r*={ladder}")
    print()


if __name__ == "__main__":
    # small field (index small) = "large mu_n" regime relative to sqrt p is borderline;
    # true large regime uses bigger_field with n > sqrt p.
    print("=== small-field / subgroup regime (index small) ===")
    for n, m, w in [(8, 2, 1), (8, 3, 1), (8, 2, 2), (8, 3, 2)]:
        p, MU = setup(n)
        run(n, m, w, p, MU, "subgroup")
    print("=== large-mu_n regime (n > sqrt p): p just above n, mu_n ~ half the field ===")
    for n, m, w in [(10, 2, 1), (10, 3, 1), (10, 2, 2)]:
        p, MU = setup(n)
        run(n, m, w, p, MU, "large-mu")
    print("=== annealed regime (n << sqrt p): big field ===")
    for n, m, w in [(8, 2, 1), (8, 3, 2)]:
        p, MU = bigger_field(8, 40)
        run(n, m, w, p, MU, "annealed")
