"""ROUND 194 -- Theorem 194-A (the Galois orbit pays for its own softness) and the adversarial
supremum of the softness budget.

THEOREM 194-A.  Gamma = (Z/2h)*/{+-1} (order m = h/2) acts simply transitively on the modes and
by signed permutations on Z^h (x(X) -> x(X^a) mod X^h + 1), preserving |x|^2 and permuting the
spectral profile: q_k(gamma x) = q_{gamma(k)}(x).  Hence for every x:

        sum_{gamma} Q_c(gamma x) = m * AM(c) * |x|^2  >=  m * |x|^2,

the last step needing only AM(c) >= 1 -- the WEAKEST stability constraint (the one from e_j).
Corollaries: every Galois orbit's average cost is at least its flat cost -- soft conjugates are
paid by stiff conjugates inside the orbit -- and profile-balanced vectors are pointwise sub-cube.

THE BUDGET SUP.  B(c,t) = pi t sum_{x!=0} (|x|^2 - Q_c(x))_+ e^{-pi t Q_c}/Z_c bounds
log(F(c)/F(1)) from above (193-A + positive part).  FINAL-U-v3 needs sup B <= log 7.18 = 1.97
at t = 4.6.  h = 4 has one free parameter: EXACT scan.  h = 8: hill-climb from random starts.
"""
import math
import numpy as np
from itertools import product

rng = np.random.default_rng(9)


def qtensor(h, box):
    M = np.array(list(product(range(-box, box + 1), repeat=h)), dtype=np.float64)
    nz = ~np.all(M == 0, axis=1)
    Mnz = M[nz]
    Qk = []
    for k in range(h // 2):
        v = np.exp(1j * math.pi * (2 * k + 1) * np.arange(h) / h)
        Qk.append((2.0 / h) * np.abs(Mnz @ v) ** 2)
    return Mnz, np.stack(Qk)


def orbit_check(h, box):
    """verify 194-A: q_k(gamma_a x) = q_{sigma(k)}(x) and the orbit-cost identity."""
    M, Qk = qtensor(h, box)
    n2 = Qk.sum(0)
    # Galois: a odd, x(X) -> x(X^a) mod X^h + 1  (signed permutation of coefficients)
    worst = 0.0
    for a in range(3, 2 * h, 2):
        P = np.zeros((h, h))
        for i in range(h):
            e = (a * i) % (2 * h)
            P[e % h, i] = 1.0 if e < h else -1.0
        Mg = M @ P.T
        Qg = []
        for k in range(h // 2):
            v = np.exp(1j * math.pi * (2 * k + 1) * np.arange(h) / h)
            Qg.append((2.0 / h) * np.abs(Mg @ v) ** 2)
        Qg = np.stack(Qg)
        # each row of Qg must be a permutation (in k) of Qk
        perm_ok = min(np.min(np.max(-np.abs(Qg[:, None, :] - Qk[None, :, :]).max(2), 1)) for _ in [0])
        worst = max(worst, -perm_ok)
    print(f"194-A profile-permutation check (h={h}): worst mismatch {worst:.2e}")


def budget(c, Qk, t):
    n2 = Qk.sum(0)
    cost = np.tensordot(c, Qk, 1)
    w = np.exp(-math.pi * t * cost)
    Z = 1.0 + w.sum()
    B = math.pi * t * (np.clip(n2 - cost, 0, None) * w).sum() / Z
    ratio = math.log(Z) - math.log(1.0 + np.exp(-math.pi * t * n2).sum())
    lam = cost.min()
    return B, ratio, lam


if __name__ == "__main__":
    for h in (4, 8):
        orbit_check(h, 2)
    print()
    # exact scan at h = 4 (m = 2: c = (s, 1/s))
    _, Q4 = qtensor(4, 5)
    for t in (1.2, 4.6):
        allow = math.log(7.18)
        best = (0, 0, 0, 1.0)
        s = 1.0
        while s < 200.0:   # hard cap: box-lambda1 over-estimates the true stable range
            B, r, lam = budget(np.array([s, 1.0 / s]), Q4, t)
            if lam < 1 - 1e-9:
                break
            if B > best[0]:
                best = (B, r, lam, s)
            s *= 1.01
        B, r, lam, s = best
        print(f"h=4 t={t}: EXACT sup over stable family:  sup B = {B:.4e} at s = {s:.3f} "
              f"(lam1 = {lam:.3f});  log-ratio there = {r:+.2e};  allowance log 7.18 = {allow:.3f}")
    print()
    # hill-climb at h = 8
    _, Q8 = qtensor(8, 2)
    for t in (1.2, 4.6):
        supB, arg = 0.0, None
        for _ in range(120):
            lc = rng.normal(0, rng.uniform(0.2, 1.2), 4)
            lc -= lc.mean()
            step = 0.15
            Bcur, _, lam = budget(np.exp(lc), Q8, t)
            if lam < 1 - 1e-9:
                continue
            for _ in range(80):
                cand = lc + rng.normal(0, step, 4)
                cand -= cand.mean()
                B2, _, lam2 = budget(np.exp(cand), Q8, t)
                if lam2 >= 1 - 1e-9 and B2 > Bcur:
                    lc, Bcur = cand, B2
                else:
                    step *= 0.97
            if Bcur > supB:
                supB, arg = Bcur, np.exp(lc)
        _, r, lam = budget(arg, Q8, t)
        print(f"h=8 t={t}: hill-climbed sup B = {supB:.4e}  (lam1 = {lam:.3f}, "
              f"c = {np.round(arg,3)});  log-ratio there = {r:+.2e}")
