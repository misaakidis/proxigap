"""Almost-all-f moment probe (s_census_pricing §7 / DIRECTION primary).

Fiber class r = f(x^t) on mu_n; T(s0) = # mixed (q0,q1) with S >= s0
against r at threshold a. Average over disorder f.

PREDICTIONS (recorded before first run, 2026-07-18):
  Toy: n=16, m=8 (rate 1/2), t=4 (fiber x^4), a=10, s0=4
  (E-lemma floor a-2(m1-1)=10-2*3=4 for m1=floor((m-2)/2)+1=4? wait:
   m=8 => m0=4, m1=3; a-2(m1-1)=10-4=6 — use s0 from E-lemma:
   agr^(2) <= m1-1 = 2 for deg q1 <=1? For m=8, deg q0<=3, deg q1<=2,
   so m1-1=2, S >= a - 2*(m1-1) = 10-4 = 6.
   Rate-half note used m1-1=3 for m=8? Check: floor((8-2)/2)=3 => deg q1<=3,
   m1-1=3, S>=10-6=4. Use that convention matching verify_rate_half.)

  P1: E_f[T(s0)] is O(1) or <<1 at a=10 for p in {97,193} (near-critical;
      subcritical a=11 should give E[T]≈0 — already S-empty FACT-C).
  P2: Var/mean^2 = E[T^2]/E[T]^2 - 1 is not >>1 (mild concentration),
      OR T is mostly 0/1 with a thin tail.
  P3: Distinct-cell S-hit indicators average <= 2/p over f
      (independence sketch for inter-cell conditions).

Claim tag: [FACT-C] only if exhaustive over listed (q0,q1) via the
same mixed enumerator as rate_half / rung_curve; else downgrade.
"""
from __future__ import annotations

import sys
import time
from collections import Counter
from itertools import combinations, product

import numpy as np

sys.path.insert(0, "notes")
from verify_rung32 import build_domain, interp_coeffs  # noqa: E402

N = 16
M = 8
T_POW = 4  # fiber r = f(x^4)


def m0_m1(m: int):
    return (m + 1) // 2, m // 2  # deg<=m0-1, deg<=m1-1


def e_lemma_s0(a: int, m: int) -> int:
    _, m1 = m0_m1(m)
    return a - 2 * (m1 - 1)


def lam_mixed_S(r, D, p, m, a):
    """Return list of S values for mixed members at threshold a."""
    n = len(D)
    idx = {x: i for i, x in enumerate(D)}
    inv2 = pow(2, p - 2, p)
    Dh = sorted({x * x % p for x in D})
    sq = {}
    for x in D:
        sq.setdefault(x * x % p, x)

    # pair split
    re, ro = {}, {}
    for x in D:
        y = x * x % p
        xm = (p - x) % p
        re[y] = (int(r[idx[x]]) + int(r[idx[xm]])) * inv2 % p
        ro[y] = (int(r[idx[x]]) - int(r[idx[xm]])) * inv2 % p

    m0, m1 = m0_m1(m)
    Ss = []
    for S in combinations(range(n), a):
        xs = [D[i] for i in S[:m]]
        ys = [int(r[i]) for i in S[:m]]
        c = interp_coeffs(xs, ys, p, m)
        ok = True
        for i in S[m:]:
            v = 0
            for cf in reversed(c):
                v = (v * D[i] + cf) % p
            if v != int(r[i]):
                ok = False
                break
        if not ok:
            continue
        # odd coeffs: indices 1,3,5,... 
        odd = any(c[j] % p for j in range(1, m, 2))
        if not odd:
            continue  # even sector
        # recover q0,q1 from c: c(x)=q0(x^2)+x q1(x^2)
        q0 = [0] * m0
        q1 = [0] * m1
        for j, cf in enumerate(c):
            if j % 2 == 0:
                q0[j // 2] = cf % p
            else:
                q1[j // 2] = cf % p
        Sc = 0
        for y in Dh:
            q0y = 0
            for cf in reversed(q0):
                q0y = (q0y * y + cf) % p
            q1y = 0
            for cf in reversed(q1):
                q1y = (q1y * y + cf) % p
            if q1y == 0:
                continue
            if ((re[y] - q0y) ** 2 - y * q1y * q1y) % p == 0:
                Sc += 1
        Ss.append(Sc)
    return Ss


def sample_fiber(D, p, rng):
    f = {}
    r = np.zeros(len(D), dtype=np.int64)
    for i, x in enumerate(D):
        key = pow(int(x), T_POW, p)
        f.setdefault(key, int(rng.integers(0, p)))
        r[i] = f[key]
    return r, f


def run(p=97, a=10, n_f=40, seed=11):
    s0 = e_lemma_s0(a, M)
    print(
        f"almost-all-f: p={p} n={N} m={M} a={a} s0={s0} "
        f"(E-lemma) n_f={n_f}",
        flush=True,
    )
    rng = np.random.default_rng(seed)
    D = build_domain(p, N)
    Ts = []
    S_hists = Counter()
    t0 = time.time()
    for i in range(n_f):
        r, _ = sample_fiber(D, p, rng)
        Ss = lam_mixed_S(r, D, p, M, a)
        T = sum(1 for s in Ss if s >= s0)
        Ts.append(T)
        for s in Ss:
            S_hists[s] += 1
        if (i + 1) % 10 == 0 or i == 0:
            print(
                f"  f={i+1}/{n_f} last T={T} running mean="
                f"{sum(Ts)/len(Ts):.3f} [{time.time()-t0:.0f}s]",
                flush=True,
            )
    Ts = np.array(Ts, dtype=float)
    mean = float(Ts.mean())
    second = float((Ts ** 2).mean())
    frac0 = float((Ts == 0).mean())
    print(
        f"RESULT p={p} a={a} s0={s0}: E[T]={mean:.4f} E[T^2]={second:.4f} "
        f"frac(T=0)={frac0:.3f} maxT={int(Ts.max())} "
        f"S-hist={dict(sorted(S_hists.items()))} [{time.time()-t0:.0f}s]",
        flush=True,
    )
    return dict(mean=mean, second=second, frac0=frac0, Ts=Ts, S_hists=S_hists)


if __name__ == "__main__":
    p = int(sys.argv[1]) if len(sys.argv) > 1 else 97
    a = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    nf = int(sys.argv[3]) if len(sys.argv) > 3 else 40
    run(p=p, a=a, n_f=nf)
