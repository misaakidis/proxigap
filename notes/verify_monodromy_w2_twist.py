#!/usr/bin/env python3
"""w=2 monodromy template, first move (monodromy_w2_problem.md / monodromy_setup.md).

Executes the elementary end of the template: the twist decomposition
P = (1/d) Sum_j T_j,  T_j(xi) = Sum_{a in F_p^x} rho^j(a) e_p(xi_1 a + xi_2 a^2),
rho = chi^s of order d = (p-1)/s, and shows HOW the subgroup moments R_1, R_2
emerge from twist interference — then measures the first genuinely cohomological
object (k=3 non-paired twisted sums).

PREDICTIONS (registered before first run; Q1-Q4 are derived, Q5 is the test):
  Q1 [THM] Gauss closed form: for xi_2 != 0,
      T_0(xi) = chi2(xi_2) * g_psi * e_p(-xi_1^2/(4 xi_2)) - 1,
      chi2 = Legendre, g_psi = quadratic Gauss sum.  (Rank-1 sheaf: the j=0
      "monodromy" is abelian/elementary.)
  Q2 [THM] pair correlation: (1/p^2) Sum_xi T_j conj(T_j') = (p-1) delta_{jj'}
      exactly (orthogonality; two power sums pin two field points).
      => R_1 = (1/d^2) * d * (p-1) / 1 ... = (p-1)/d = s.
  Q3 [THM] fourth order: F(j1,j2;j1',j2') := (1/p^2) Sum_xi T_j1 T_j2 conj(T_j1' T_j2')
      = (p-1)^2 [d(j1,j1')d(j2,j2') + d(j1,j2')d(j2,j1')] - (p-1) d(j1+j2, j1'+j2')
      (d(x,y) = 1 iff x=y mod d), whence R_2 = (1/d^4) Sum F = 2s^2 - s EXACTLY.
      The subgroup diagonal D_k IS twist-pairing resonance; the -s is the
      sum-resonance overcount. No geometry yet: k <= w is 0-dimensional.
  Q4 [THM, torus selection rule] scaling (a,b) -> (ta,tb) preserves the matching
      variety and multiplies the twist by rho^{Sig j - Sig j'}(t); hence every
      F_{2k} = 0 unless Sig j = Sig j' (mod d).  Verified k = 1,2,3.
  Q5 [TEST — the monodromy signature] k=3: the matching variety in (F_p^x)^6 has
      dim 4; paired j-tuples carry the main term ~(p-1)^3, and the NON-paired
      sum-resonant tuples are pure error: predict |F3| <= C * p^2 (square-root
      cancellation p^{dim/2}, Weil II) with modest C (<= 10), i.e. a measured
      gap paired ~ p^3 vs non-paired ~ p^2. This is the quantity a Katz-style
      big-monodromy theorem must control for all k — here we measure it.

Domains: (p,s) = (41,20) d=2, (97,32) d=3.
"""

import itertools
import math

import numpy as np

def isprime(x):  # stdlib replacement; sympy not installed here
    if x < 2:
        return False
    i = 2
    while i * i <= x:
        if x % i == 0:
            return False
        i += 1
    return True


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


def run(p, s, kmax=3):
    assert isprime(p) and (p - 1) % s == 0
    d = (p - 1) // s
    g = primitive_root(p)
    print(f"\n=== p={p}, s={s}, d={d} ===")
    # T_j on the full grid: T[j, x1, x2]
    t = np.arange(p - 1)
    a = np.array([pow(g, int(ti), p) for ti in t])
    x = np.arange(p)
    E1 = np.exp(2j * np.pi * np.outer(a, x) / p)            # (p-1, p)
    E2 = np.exp(2j * np.pi * np.outer((a * a) % p, x) / p)  # (p-1, p)
    T = np.empty((d, p, p), dtype=complex)
    for j in range(d):
        w = np.exp(2j * np.pi * j * t / d)                   # rho^j(g^t)
        T[j] = np.einsum("t,tp,tq->pq", w, E1, E2)

    # decomposition sanity: (1/d) Sum_j T_j == P over mu_s
    mu = sorted({pow(g, d * i, p) for i in range(s)})
    A1 = np.exp(2j * np.pi * np.outer(np.array(mu), x) / p)
    A2 = np.exp(2j * np.pi * np.outer(np.array([m * m % p for m in mu]), x) / p)
    P = A1.T @ A2
    assert np.allclose(T.mean(axis=0), P, atol=1e-7)
    print("decomposition (1/d)Sum T_j = P: PASS")

    # Q1: closed form for T_0
    leg = np.array([0] + [pow(v, (p - 1) // 2, p) for v in range(1, p)])
    leg = np.where(leg == p - 1, -1, leg).astype(float)
    gauss = sum(leg[v] * np.exp(2j * np.pi * v / p) for v in range(1, p))
    inv4 = pow(4, -1, p)
    ok = True
    for x2 in range(1, p):
        inv = pow(x2, -1, p)
        pred = leg[x2] * gauss * np.exp(2j * np.pi * (-(np.arange(p) ** 2) * inv4 * inv % p) / p) - 1
        ok &= np.allclose(T[0, :, x2], pred, atol=1e-6)
    print(f"Q1 T_0 Gauss closed form (all xi_2 != 0): {'PASS' if ok else 'FAIL'}")

    # Q2: pair correlations
    C2 = np.einsum("jpq,kpq->jk", T, T.conj()) / p ** 2
    pred = (p - 1) * np.eye(d)
    print(f"Q2 (1/p^2)Sum T_j conj(T_k) = (p-1)I: "
          f"{'PASS' if np.allclose(C2, pred, atol=1e-6) else 'FAIL'} "
          f"(max dev {np.abs(C2 - pred).max():.2e})")

    # Q3: fourth order, exact formula and R_2 assembly
    def dd(u, v):
        return 1.0 if (u - v) % d == 0 else 0.0
    okF, R2 = True, 0.0
    for j1, j2, k1, k2 in itertools.product(range(d), repeat=4):
        F = (T[j1] * T[j2] * T[k1].conj() * T[k2].conj()).sum() / p ** 2
        Fpred = (p - 1) ** 2 * (dd(j1, k1) * dd(j2, k2) + dd(j1, k2) * dd(j2, k1)) \
            - (p - 1) * dd(j1 + j2, k1 + k2)
        okF &= abs(F - Fpred) < 1e-4 * max(1, abs(Fpred))
        R2 += F.real
    R2 /= d ** 4
    print(f"Q3 F formula (pairings - sum-resonance): {'PASS' if okF else 'FAIL'}; "
          f"R_2 assembled = {R2:.4f} vs 2s^2-s = {2*s*s-s}")

    # Q4 + Q5: k=3 spectrum
    sel_ok, cls = True, {"paired": [], "sumres": []}
    for jj in itertools.product(range(d), repeat=6):
        j, k = jj[:3], jj[3:]
        F = (T[j[0]] * T[j[1]] * T[j[2]]
             * T[k[0]].conj() * T[k[1]].conj() * T[k[2]].conj()).sum() / p ** 2
        if (sum(j) - sum(k)) % d != 0:
            sel_ok &= abs(F) < 1e-4 * (p - 1) ** 2
            continue
        paired = any(all((j[i] - k[perm[i]]) % d == 0 for i in range(3))
                     for perm in itertools.permutations(range(3)))
        cls["paired" if paired else "sumres"].append(abs(F))
    print(f"Q4 selection rule (F=0 unless Sig j = Sig j' mod d): "
          f"{'PASS' if sel_ok else 'FAIL'}")
    pa, sr = np.array(cls["paired"]), np.array(cls["sumres"])
    print(f"Q5 k=3 spectrum: paired  n={len(pa)}  max={pa.max():.3g}  "
          f"~(p-1)^3={float((p-1)**3):.3g}")
    if len(sr):
        print(f"              non-paired sum-resonant n={len(sr)}  "
              f"max={sr.max():.3g}  mean={sr.mean():.3g}  p^2={p*p}  "
              f"max/p^2 = {sr.max()/p**2:.2f}")
    else:
        print("              (d too small for non-paired sum-resonant tuples)")


if __name__ == "__main__":
    for (p, s) in [(41, 20), (97, 32)]:
        run(p, s)
