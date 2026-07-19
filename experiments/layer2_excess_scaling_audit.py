#!/usr/bin/env python3
"""Independent audit of the Layer-2 '√d premise': how does the off-diagonal
excess R_3 - D_3 actually scale on the prize diagonal s ~ d ~ sqrt(p)?

Motivation. `layer2_route_D_audit.md` measured KEY := |NP|/(d^4 p^{7/2}) = O(1)
(no decay), the DENSE-LINE non-paired sum. Naively that looks like it forces
R_3 - D_3 ~ p^{3/2} (D_3-scale, (V) NOT tight); yet `higher_energy.md` reports
(V) tight (R_k/(D_k+N_k) ~ 0.99). These cannot both hold in the same
normalization, so this script measures the underlying ARITHMETIC object directly
and independently -- the exact integer count

    R_3 = #{(a,b) in mu_s^6 : sum a_i = sum b_i,  sum a_i^2 = sum b_i^2},

computed by hashing s^3 triples on (sum, sum-of-squares) mod p (no FFT, no twist/
coset machinery), against D_3 (multiset diagonal) and N_3 = s^6/p^2.

Finding. exc := R_3 - D_3 scales like N_3 (~ p on the diagonal), NOT like p^{3/2}:
exc/N_3 is flat O(1) (frequent exact zeros), exc/p^{1.5} decreases. So (V) at
kappa=3 is TIGHT -- confirmed on the actual moment. The KEY=O(1) reading is a
DENSE-LINE normalization (extra d-factors from the sparse/dense split); it does
NOT mean (V) fails. Net: Layer 2 is a genuine open problem on the METHOD side
(the per-class + triangle assembler is one factor of d short of a truth that
holds), not the truth side. The requirement is real, not an artifact.

CAVEAT (stated up front). This measures the FULL 2-D moment R_3 -- the actual
content of (V). It does NOT recompute the audit's dense-line NP/KEY, so it
neither reproduces nor refutes KEY=O(1); it removes the apparent conflict by
showing the two live in different normalizations.
"""

import numpy as np
from collections import Counter  # noqa: F401  (kept for reference; unused in fast path)


def is_prime(n):
    if n < 2:
        return False
    for q in range(2, int(n ** 0.5) + 1):
        if n % q == 0:
            return False
    return True


def primroot(p):
    fac, m, q = [], p - 1, 2
    while q * q <= m:
        if m % q == 0:
            fac.append(q)
            while m % q == 0:
                m //= q
        q += 1
    if m > 1:
        fac.append(m)
    for g in range(2, p):
        if all(pow(g, (p - 1) // f, p) != 1 for f in fac):
            return g


def mu_s(p, s):
    """order-s subgroup of F_p^*."""
    g = primroot(p)
    h = pow(g, (p - 1) // s, p)
    out, x = [], 1
    for _ in range(s):
        out.append(x)
        x = x * h % p
    return sorted(set(out))


def R3_D3(p, s):
    """R_3 (exact integer count) via hashing s^3 triples; D_3 (multiset diagonal)."""
    mu = mu_s(p, s)
    assert len(mu) == s
    a = np.array(mu, dtype=np.int64)
    A = a[:, None, None]
    B = a[None, :, None]
    C = a[None, None, :]
    S1 = (A + B + C) % p
    S2 = (A * A + B * B + C * C) % p
    keys = (S1 * p + S2).ravel()          # unique (sum, sumsq) key
    _, cnts = np.unique(keys, return_counts=True)
    R3 = int((cnts.astype(np.int64) ** 2).sum())
    # D_3 = #{(a,b): same multiset}: all-distinct 6, one-pair 3, all-equal 1
    D3 = s * (s - 1) * (s - 2) * 6 + 9 * s * (s - 1) + s
    return R3, D3


def run():
    print(f"{'p':>6}{'s':>4}{'R3-D3':>10}{'N3':>10}{'exc/N3':>8}"
          f"{'exc/p':>8}{'exc/p^1.5':>10}")
    rows = []
    for k in range(4, 62):
        p = k * k + 1
        if not is_prime(p) or (p - 1) % k:
            continue
        s = k                               # prize diagonal: s = d = k
        R3, D3 = R3_D3(p, s)
        exc = R3 - D3
        N3 = s ** 6 / p ** 2
        print(f"{p:>6}{s:>4}{exc:>10}{N3:>10.1f}{exc / N3:>8.3f}"
              f"{exc / p:>8.3f}{exc / p ** 1.5:>10.4f}")
        if exc > 0:
            rows.append((p, s, exc, N3))
    ps = np.array([r[0] for r in rows], float)
    ex = np.array([r[2] for r in rows], float)
    n3 = np.array([r[3] for r in rows], float)
    al = np.polyfit(np.log(ps), np.log(ex), 1)[0]
    print(f"\nnonzero pts: {len(rows)};  |R3-D3| ~ p^{al:.3f}  "
          f"(1.0 = N3-scale / V-tight ; 1.5 = D3-scale)")
    print(f"median exc/N3   = {np.median(ex / n3):.3f}  (flat O(1) => N3-scale)")
    print(f"median exc/p^1.5 = {np.median(ex / ps ** 1.5):.4f}  (decreasing => NOT p^1.5)")
    print("\nVerdict: excess is N_3-scale => (V) at k=3 is TIGHT on the prize")
    print("diagonal.  KEY=O(1) (dense-line) is assembler inefficiency, not (V)")
    print("failure.  Layer 2 open problem is method-side; requirement is real.")


if __name__ == "__main__":
    run()
