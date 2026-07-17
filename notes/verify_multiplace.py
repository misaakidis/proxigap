"""Multi-place ℓ² probe for resonance log-vectors (Lemma A.5.3.9 sketch).

Fast path: norms via product of embeddings (float, rounded); Bass residual
to detect resonances. Reports L2/Linf vs sqrt(rank).

Usage: python3 verify_multiplace.py [s ...]
"""
from __future__ import annotations

import sys
from collections import defaultdict
from itertools import combinations, combinations_with_replacement

import numpy as np


def is_forced(e, s):
    for a, b, c, d in ((0, 1, 2, 3), (0, 2, 1, 3), (0, 3, 1, 2)):
        if (e[a] - e[b]) % s == s // 2 and (e[c] - e[d]) % s == s // 2:
            return True
    return False


def places(s):
    return np.arange(1, s // 2, 2)


def abs_sum(e, s, a):
    z = np.exp(2j * np.pi * a / s)
    return abs(sum(z**ei for ei in e))


def norm_float(e, s):
    """|Norm| ≈ product over odd embeddings (each conjugate pair once?).

    For K=Q(ζ_s), N_{K/Q}(α)=∏_{gcd(a,s)=1} σ_a(α). For s=2^v all odd a
    in 1..s-1; conjugates come in pairs a, s-a with equal modulus, so
    |N| = ∏_{a odd, a<s/2} |σ_a(α)|^2.
    """
    p = 1.0
    for a in places(s):
        p *= abs_sum(e, s, a) ** 2
    return p


def odd_part_approx(Nfloat):
    """Strip factors of 2 from a float norm by dividing out 2 while even-ish."""
    if Nfloat <= 0:
        return 1.0, 0
    v2 = 0
    while Nfloat > 1.5 and abs(Nfloat / 2 - round(Nfloat / 2)) < 0.05 * (Nfloat / 2 + 1):
        # crude: if close to integer divisible by 2
        Ni = round(Nfloat)
        if Ni % 2 == 0 and Ni > 0:
            Nfloat = Ni / 2
            v2 += 1
        else:
            break
        if v2 > 200:
            break
    return Nfloat, v2


def bass_M(s):
    pl = places(s)

    def f(t):
        return np.log(np.abs(2 * np.sin(np.pi * ((t * pl) % s) / s)) + 1e-30)

    cols = [f(a) - f(1) for a in range(3, s // 2, 2)]
    return np.array(cols).T, pl


def orbit_reps(s):
    seen = set()
    reps = []
    for e in combinations_with_replacement(range(s), 4):
        if is_forced(e, s):
            continue
        canon = min(
            tuple(sorted((ei * t) % s for ei in e)) for t in range(1, s, 2)
        )
        if canon not in seen:
            seen.add(canon)
            reps.append(canon)
    return reps


def analyze(s):
    M, pl = bass_M(s)
    smin = float(np.linalg.svd(M, compute_uv=False)[-1])
    Mpinv = np.linalg.pinv(M)
    rank = M.shape[1]
    f4 = 4 * np.sin(np.pi / s) ** 2
    L_theory = float(np.log(4 / max(f4, 1e-30)))

    # Precompute norms
    by = {}
    meta = {}
    for e in orbit_reps(s):
        Nf = norm_float(e, s)
        odd_f, v2 = odd_part_approx(Nf)
        odd_key = int(round(odd_f)) if odd_f < 1e15 else int(odd_f)
        by[e] = (odd_key, v2, Nf)
        meta[e] = (odd_key, v2)

    classes = defaultdict(list)
    for e, (odd, v2, _) in by.items():
        if odd > 1:
            classes[odd].append(e)

    rows = []
    for odd, v in classes.items():
        if len(v) < 2:
            continue
        for e1, e2 in combinations(sorted(v), 2):
            _, v1, _ = by[e1]
            _, v2, _ = by[e2]
            k = v2 - v1
            best = None
            for t in range(1, s, 2):
                e1t = tuple((ei * t) % s for ei in e1)
                lam = np.array([
                    np.log(abs_sum(e2, s, a) + 1e-30)
                    - k * np.log(abs(1 - np.exp(2j * np.pi * a / s)) + 1e-30)
                    - np.log(abs_sum(e1t, s, a) + 1e-30)
                    for a in pl
                ])
                c = Mpinv @ lam
                c_int = np.rint(c)
                resid = float(np.linalg.norm(lam - M @ c_int))
                if best is None or resid < best[0]:
                    best = (resid, int(np.max(np.abs(c_int))), lam, abs(k))
            resid, cinf, lam, ak = best
            if resid > 1e-3:
                continue
            Linf = float(np.max(np.abs(lam)))
            L2 = float(np.linalg.norm(lam))
            rows.append((ak, cinf, Linf, L2, L2 / max(Linf, 1e-15), resid))

    print(
        f"s={s}: rank={rank} smin={smin:.4f} f4={f4:.3e} "
        f"L_theory={L_theory:.3f} resonant≈{len(rows)}"
    )
    if not rows:
        return
    ratios = np.array([r[4] for r in rows])
    L2s = np.array([r[3] for r in rows])
    Linfs = np.array([r[2] for r in rows])
    cifs = np.array([r[1] for r in rows])
    print(f"  ||c||_inf: max={cifs.max()} mean={cifs.mean():.2f}")
    print(
        f"  L2/Linf: median={np.median(ratios):.2f} max={ratios.max():.2f} "
        f"(sqrt(rank)={rank**0.5:.2f})"
    )
    print(f"  L2: median={np.median(L2s):.3f} max={L2s.max():.3f}")
    print(f"  Linf: median={np.median(Linfs):.3f} max={Linfs.max():.3f}")
    bound_inf = rank**0.5 * L_theory / smin
    bound_L2 = L2s / smin
    print(
        f"  A.5.3.8 ||c||_2<=sqrt(r)L/smin={bound_inf:.2f}; "
        f"via measured L2: median bound={np.median(bound_L2):.2f} "
        f"max={bound_L2.max():.2f}"
    )


if __name__ == "__main__":
    for s in ([int(a) for a in sys.argv[1:]] or [16, 32, 64]):
        analyze(s)
