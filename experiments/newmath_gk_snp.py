#!/usr/bin/env python3
"""NEW-MATH Attempt A (Gross-Koblitz / Stickelberger on S_NP): MEASUREMENT script.

Objects (conventions = scratchpad/clm_stripe_dense.py + verify_monodromy_w2_twist.py):
  T_j(t)   = sum_{a in F_p^x} rho^j(a) psi(a + t a^2),  rho of order d | p-1, psi = e_p.
  G_J(t)   = T_{j1}(t) T_{j2}(t) T_{j3}(t),  J in (Z/d)^3.
  F_3(J;K) = sum_{t in F_p^x} G_J(t) conj(G_K(t))    [dense t-line, k=3 correlation]
  sum-resonant: Sig J = Sig K (mod d)  (Q4 torus rule); paired: K a permutation of J.
  S_NP     = sum over sum-resonant NON-paired ordered pairs (J;K) of F_3(J;K).

REGISTERED PREDICTIONS (derived in notes/newmath_gross_koblitz_snp.md, BEFORE first run):
  P1 [LEMMA R]  every sum-resonant F_3(J;K) lies in Z[zeta_d]  (Galois: sigma_c fixes it);
                for d in {2,3,4,6} it is a + b*zeta_d with a,b in Z  -> exact recovery.
  P2 [LEMMA R]  S_NP, AGG, PAIRED are RATIONAL INTEGERS (full Galois stability:
                tau_u permutes classes (J;K) -> (uJ;uK), sigma_c fixes each class).
  P3 [decision channel]  if S_NP != 0 then |S_NP| >= p^{v_p(S_NP)}; measured
                |S_NP| ~ d^4 p^{3.5} < p^6 at d < p^{1/2} forces v_p(S_NP) <= 5,
                and we predict v_p(S_NP) stays SMALL/BOUNDED (targetE precedent:
                the sibling excess is a p-adic unit) => the Stickelberger floor is
                vacuous against the archimedean threshold question.
  P4 [spectrum] per-class valuations v_frakp(F_3) at the phi(d) primes above p are
                small (O(1), not growing with p); their min over NP classes bounds
                v_p(S_NP) from below only via the ultrametric (equality would mean
                NO aggregate leading-coefficient cancellation).

Output: per-(p,d) table + a JSON dump next to this script (newmath_gk_snp_out.json).
"""

import itertools
import json
import math
import os

from mpmath import mp, mpc, mpf

mp.dps = 45

HERE = os.path.dirname(os.path.abspath(__file__))


def primitive_root(p):
    fac, n, q = [], p - 1, 2
    while q * q <= n:
        if n % q == 0:
            fac.append(q)
            while n % q == 0:
                n //= q
        q += 1
    if n > 1:
        fac.append(n)
    for g in range(2, p):
        if all(pow(g, (p - 1) // f, p) != 1 for f in fac):
            return g


def teichmuller(x, p, pN):
    """Teichmuller lift of x mod p, in Z/p^N (fixpoint of Frobenius)."""
    z = x % pN
    for _ in range(80):
        z2 = pow(z, p, pN)
        if z2 == z:
            break
        z = z2
    return z


def vp_int(n, p, cap=60):
    if n == 0:
        return None  # infinite
    v = 0
    n = abs(n)
    while n % p == 0 and v < cap:
        n //= p
        v += 1
    return v


ZETA_RECOVER = {
    2: lambda re, im: (re, mpf(0)),
    3: lambda re, im: (re + im / mp.sqrt(3), 2 * im / mp.sqrt(3)),
    4: lambda re, im: (re, im),
    6: lambda re, im: (re - im / mp.sqrt(3), 2 * im / mp.sqrt(3)),
}


def zeta_complex(d):
    return mp.expjpi(mpf(2) / d)


def run(p, d, N=12, per_class=True):
    assert (p - 1) % d == 0 and d in ZETA_RECOVER
    n = p - 1
    g = primitive_root(p)
    pN = p ** N
    # tables
    zp = [mp.expjpi(mpf(2 * k) / p) for k in range(p)]
    zd = [mp.expjpi(mpf(2 * m) / d) for m in range(d)]
    a_of_i = [pow(g, i, p) for i in range(n)]

    # T[j][t-1] for t=1..p-1, via residue grouping: S[t][m] = sum_{i=m mod d} zp[(a+t a^2)%p]
    T = [[mpc(0)] * n for _ in range(d)]
    for tix, t in enumerate(range(1, p)):
        S = [mpc(0)] * d
        for i in range(n):
            a = a_of_i[i]
            S[i % d] += zp[(a + t * a * a) % p]
        for j in range(d):
            T[j][tix] = sum(zd[(j * m) % d] * S[m] for m in range(d))

    classes = list(itertools.product(range(d), repeat=3))
    G = {}
    for J in classes:
        G[J] = [T[J[0]][x] * T[J[1]][x] * T[J[2]][x] for x in range(n)]

    # sector aggregates (AGG) as cross-check
    AGG = mpf(0)
    for sig in range(d):
        W = [mpc(0)] * n
        for J in classes:
            if sum(J) % d == sig:
                for x in range(n):
                    W[x] += G[J][x]
        AGG += sum((w.real ** 2 + w.imag ** 2) for w in W)

    perms = {J: sorted(set(itertools.permutations(J))) for J in classes}

    PAIRED = mpc(0)
    S_NP = mpc(0)
    per_class_rows = []
    tei = teichmuller(pow(g, n // d, p), p, pN)
    zeta_c = zeta_complex(d)
    max_resid = mpf(0)
    embeds = [u for u in range(1, d) if math.gcd(u, d) == 1]

    for J in classes:
        for K in classes:
            if (sum(J) - sum(K)) % d != 0:
                continue
            F = sum(G[J][x] * G[K][x].conjugate() for x in range(n))
            if K in perms[J]:
                PAIRED += F
                continue
            S_NP += F
            if not per_class:
                continue
            a_f, b_f = ZETA_RECOVER[d](F.real, F.imag)
            a_i, b_i = int(mp.nint(a_f)), int(mp.nint(b_f))
            resid = abs(F - (a_i + b_i * zeta_c))
            max_resid = max(max_resid, resid)
            vals = []
            for u in embeds:
                emb = (a_i + b_i * pow(tei, u, pN)) % pN
                vals.append(vp_int(emb if emb <= pN // 2 else emb - pN, p, cap=N - 2))
            per_class_rows.append({"J": J, "K": K, "a": a_i, "b": b_i, "vals": vals})

    # integrality of the aggregates
    snp_int = int(mp.nint(S_NP.real))
    agg_int = int(mp.nint(AGG))
    paired_int = int(mp.nint(PAIRED.real))
    ok_int = (abs(S_NP.real - snp_int) < mpf("1e-8") and abs(S_NP.imag) < mpf("1e-8")
              and abs(AGG - agg_int) < mpf("1e-8") and abs(PAIRED.real - paired_int) < mpf("1e-8"))
    ok_identity = abs((AGG - PAIRED.real) - S_NP.real) < mpf("1e-6")

    v_snp = vp_int(snp_int, p)
    scale4 = d ** 4 * mpf(p) ** mpf(3.5)
    scale5 = d ** 5 * mpf(p) ** mpf(3.5)
    floor_gauge = (mpf(p) ** v_snp / abs(S_NP.real)) if (v_snp is not None and snp_int != 0) else None

    # per-class valuation summary
    val_summary = {}
    if per_class:
        allvals = [v for r in per_class_rows for v in r["vals"] if v is not None]
        zeros = sum(1 for r in per_class_rows for v in r["vals"] if v is None)
        hist = {}
        for v in allvals:
            hist[v] = hist.get(v, 0) + 1
        val_summary = {"hist": hist, "exact_zero_embeds": zeros,
                       "min": min(allvals) if allvals else None,
                       "max": max(allvals) if allvals else None,
                       "n_np_classes": len(per_class_rows)}

    row = {
        "p": p, "d": d,
        "S_NP": snp_int, "AGG": agg_int, "PAIRED": paired_int,
        "integral": bool(ok_int), "identity_AGG_PAIRED": bool(ok_identity),
        "max_class_resid": float(max_resid),
        "v_p_S_NP": v_snp,
        "ratio_d4": float(abs(S_NP.real) / scale4),
        "ratio_d5": float(abs(S_NP.real) / scale5),
        "p6_gt_SNP": bool(abs(snp_int) < p ** 6),
        "floor_gauge_pv_over_SNP": float(floor_gauge) if floor_gauge is not None else None,
        "class_vals": val_summary,
    }
    print(f"p={p:4d} d={d}  S_NP={snp_int}  int={ok_int} id={ok_identity} "
          f"resid={float(max_resid):.1e}")
    print(f"     v_p(S_NP)={v_snp}  |S_NP|/(d^4 p^3.5)={row['ratio_d4']:.3f}  "
          f"/(d^5 p^3.5)={row['ratio_d5']:.4f}  |S_NP|<p^6: {row['p6_gt_SNP']}  "
          f"p^v/|S_NP|={row['floor_gauge_pv_over_SNP'] if floor_gauge is not None else 'NA'}")
    if val_summary:
        print(f"     per-class v_frakp hist={val_summary['hist']}  "
              f"exact-zero-embeds={val_summary['exact_zero_embeds']}  "
              f"(NP classes: {val_summary['n_np_classes']})")
    return row


if __name__ == "__main__":
    battery = [(13, 3), (31, 3), (31, 6), (41, 2), (41, 4),
               (61, 3), (61, 4), (61, 6), (73, 2), (73, 3), (73, 4), (73, 6),
               (97, 2), (97, 3), (97, 4), (97, 6),
               (109, 3), (109, 4), (109, 6),
               (157, 3), (157, 4), (157, 6),
               (193, 3), (193, 4), (193, 6)]
    out = []
    for (p, d) in battery:
        try:
            out.append(run(p, d, per_class=(p <= 160 or d <= 4)))
        except Exception as e:
            print(f"p={p} d={d}: {type(e).__name__}: {e}")
        with open(os.path.join(HERE, "newmath_gk_snp_out.json"), "w") as f:
            json.dump(out, f, indent=1, default=str)
    print("\nwrote newmath_gk_snp_out.json")
