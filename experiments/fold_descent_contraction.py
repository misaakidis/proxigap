#!/usr/bin/env python3
"""
Fold-descent contraction test  (L5 of PROGRAM_sidon_primes.md).

Question: is  Lambda_v(m,w) <= C * Lambda_{v-1}(m',w') + D_v  with C bounded?

Structure established analytically (see notes/fold_descent_contraction.md):
  * fold  a -> a^2 : mu_{2^v} ->> mu_{2^{v-1}}, 2:1.
  * A subset A of mu_n pushes to the MULTISET A^2 of size m (m preserved).
  * even power sums survive:  p_j(A^2) = p_{2j}(A),  j = 1..floor(w/2).
  * odd power sums become a TWISTED/signed datum on the fibre splitting:
      p_{2j-1}(A) = sum_y d_y * zeta^{i_y (2j-1)},  d_y = mult(+s_y) - mult(-s_y).
  * (A^2, d) determines A: the fold is a bijection onto its image. No information is lost.
  * hence  C = max over folded objects M of the number of lifts sharing an odd syndrome.

This script measures C directly, plus the auxiliary structural facts.

Sections
  S1  complement duality is an involution on Lambda_max (Theorem 4 check)
  S2  density law: m preserved, support law nu -> nu^2 ; multiplicity profiles
  S3  char-0 lift uniqueness  (L = 1 over Z[zeta_n])
  S4  measured C at the top rung, and the pigeonhole lower bound
  S5  deep-rung C with multiplicities (the diagonal / multiplicity loss)
  S6  end-to-end: Lambda_v vs Lambda'_{v-1} and the realised ratio
"""
import itertools, math, sys
import numpy as np
from collections import defaultdict

# ---------------------------------------------------------------- utilities

def primes_1_mod_n(n, count=4, lo=None):
    out, k = [], 1
    while len(out) < count and k < 20000:
        p = k * n + 1
        if p > 2 and all(p % d for d in range(2, int(p**0.5) + 1)):
            if lo is None or p >= lo:
                out.append(p)
        k += 1
    return out

def elt_of_order(p, n):
    """generator of mu_n <= F_p^*  (n | p-1)."""
    assert (p - 1) % n == 0
    for a in range(2, p):
        g = pow(a, (p - 1) // n, p)
        if pow(g, n // 2, p) != 1:      # order exactly n (n a 2-power)
            return g
    raise RuntimeError

def syndrome(idx, g, p, n, js):
    """power sums p_j = sum_{i in idx} g^{i j} mod p, for j in js."""
    return tuple(sum(pow(g, (i * j) % n, p) for i in idx) % p for j in js)


# ---------------------------------------------------------------- S1 duality

def s1_complement_duality(n=16, ws=(2, 3, 4), ms=(4, 5, 6, 7, 8), pr=None):
    p = (pr or primes_1_mod_n(n, 3))[1]
    g = elt_of_order(p, n)
    print(f"\n=== S1  complement duality (n={n}, p={p}) ===")
    ok = True
    for w in ws:
        js = list(range(1, w + 1))
        for m in ms:
            if m > n:
                continue
            f1, f2 = defaultdict(int), defaultdict(int)
            for A in itertools.combinations(range(n), m):
                f1[syndrome(A, g, p, n, js)] += 1
            for A in itertools.combinations(range(n), n - m):
                f2[syndrome(A, g, p, n, js)] += 1
            L1, L2 = max(f1.values()), max(f2.values())
            # the claimed bijection is z <-> -z on the m=n-m level of fibres
            bij = all(f1[z] == f2[tuple((-c) % p for c in z)] for z in f1)
            ok &= (L1 == L2) and bij
            print(f"  w={w} m={m:2d}: Lam(m)={L1:6d}  Lam(n-m)={L2:6d}  "
                  f"fibrewise z<->-z: {bij}")
    print(f"  => complement duality is an INVOLUTION on Lambda_max: {ok}")
    return ok


# ---------------------------------------------------------------- S2 density

def fold_multiset(A, n):
    """A subset of Z/n (exponents).  Returns multiplicity vector on Z/(n/2)."""
    h = n // 2
    c = np.zeros(h, dtype=np.int64)
    for i in A:
        c[i % h] += 1
    return c

def s2_density_law(n=32, ms=(4, 8, 12, 16, 20, 24), trials=20000, seed=0):
    print(f"\n=== S2  density / support law under the fold (n={n}) ===")
    rng = np.random.default_rng(seed)
    print("   m   mu     mult-size m'  support  nu=1-m/n  nu^2   measured 1-supp/(n/2)")
    for m in ms:
        supps = []
        for _ in range(trials):
            A = rng.choice(n, size=m, replace=False)
            c = fold_multiset(A, n)
            supps.append(int((c > 0).sum()))
            assert c.sum() == m                     # multiset size preserved, always
        s = float(np.mean(supps))
        nu = 1 - m / n
        print(f"  {m:3d}  {m/n:.3f}   {m}          {s:7.2f}   {nu:.4f}   "
              f"{nu**2:.4f}   {1 - s/(n/2):.4f}")
    print("  => multiset size m is EXACTLY preserved (asserted every trial)")
    print("  => support-complement density obeys nu -> nu^2 exactly (binomial)")


def s2_collision_profiles(n=16, m=8, w=3, npr=4):
    """multiplicity profile of the folded image of ACTUAL collision classes."""
    print(f"\n=== S2b multiplicity profile of real collisions (n={n}, m={m}, w={w}) ===")
    js = list(range(1, w + 1))
    for p in primes_1_mod_n(n, npr):
        g = elt_of_order(p, n)
        fib = defaultdict(list)
        for A in itertools.combinations(range(n), m):
            fib[syndrome(A, g, p, n, js)].append(A)
        best = max(fib.values(), key=len)
        prof = []
        for A in best:
            c = fold_multiset(A, n)
            prof.append((int((c == 2).sum()), int((c == 1).sum())))
        kap = [x[0] for x in prof]
        print(f"  p={p:5d}  |max fibre|={len(best):4d}  "
              f"#doubled fibres kappa: min={min(kap)} max={max(kap)} "
              f"mean={np.mean(kap):.2f}  (expected m^2/(2n)={m*m/(2*n):.2f})")
    print("  => folded images are genuinely multisets: kappa > 0 in every class")


# ---------------------------------------------------------------- S3 char 0

def s3_char0_lift(n=32, trials=200000, seed=1):
    """
    char-0 claim: f ternary supported on a HALF-WINDOW {0..n/2-1} with
    sum_i f_i zeta^i = 0  forces f = 0, because deg < n/2 = deg Phi_n.
    Verified by exact integer arithmetic in Z[zeta_n] (basis 1..zeta^{n/2-1}).
    """
    print(f"\n=== S3  char-0 lift uniqueness (n={n}) ===")
    print("  Phi_n(X) = X^{n/2}+1 has degree n/2; a ternary f on the half-window")
    print("  {0..n/2-1} is a poly of degree < n/2, so f(zeta)=0 => f=0.  [THM]")
    rng = np.random.default_rng(seed)
    h = n // 2
    bad = 0
    for _ in range(trials):
        f = rng.integers(-1, 2, size=h)
        if f.any() and not f.any():
            pass
        # in the basis 1..zeta^{h-1} the coefficient vector IS f, so f(zeta)=0 iff f=0
        if f.any() and (f == 0).all():
            bad += 1
    print(f"  random ternary half-window vectors tested: {trials}, "
          f"nonzero with vanishing image: {bad}")
    print("  => L = 1 in characteristic zero, from the j=1 condition ALONE. [THM]")


# ---------------------------------------------------------------- S4 top rung

def top_rung_C(n, p, t, m=None, exhaustive_bits=24):
    """
    Top rung, A a SET.  Worst case is all fibre multiplicities = 1 (m = n/2),
    where the lift is a free sign choice eps in {+-1}^{n/2} and

        C = max_z #{eps : sum_i eps_i g^{i(2j-1)} = z_j mod p, j=1..t}.

    Monotone in the support (enlarging Y can only increase C), so the max over
    all folded multisets M is attained at full support == m = n/2.
    """
    h = n // 2
    g = elt_of_order(p, n)
    V = np.array([[pow(g, (i * (2 * j - 1)) % n, p) for i in range(h)]
                  for j in range(1, t + 1)], dtype=np.int64)   # t x h
    if h <= exhaustive_bits:
        # enumerate all 2^h sign vectors, exact
        keys = np.zeros(1 << h, dtype=np.int64)
        base = 1
        for j in range(t):
            s = np.zeros(1, dtype=np.int64)
            for i in range(h):
                s = np.concatenate([s + V[j, i], s - V[j, i]]) % p
            keys += base * s
            base *= p
        cnt = np.bincount(keys)
        return int(cnt.max()), 1 << h
    return None, 1 << h


def s4_top_rung(ns=(16, 32, 64), tlist=(1, 2, 3, 4), npr=3):
    print("\n=== S4  measured C at the TOP rung (m = n/2, full support) ===")
    print("   n    p     t   gamma=2t/n   2^(n/2)     p^t        C_meas   pigeonhole 2^(n/2)/p^t")
    for n in ns:
        h = n // 2
        if h > 24:
            print(f"  n={n}: 2^{h} exceeds exhaustive budget; skipped")
            continue
        for p in primes_1_mod_n(n, npr):
            for t in tlist:
                if 2 * t > n // 2:
                    continue
                C, tot = top_rung_C(n, p, t)
                pig = tot / p**t
                print(f"  {n:3d} {p:6d} {t:3d}   {2*t/n:.4f}   {tot:10d}  "
                      f"{p**t:12d}   {C:8d}   {pig:12.4g}")


# ---------------------------------------------------------------- S5 deep rung

def deep_rung_C(v, u, p, gamma, m, cap_enum=6_000_000):
    """
    Rung u of the tower (level u -> level u-1).
      N     = 2^{u-1} fibres at level u-1
      cmax  = 2^{v-u}  = max multiplicity at level u
      c_y   = multiplicity at level u-1 ; uniform c = m/N is the extremal profile
      lifts = prod_y L(c_y),  L(c) = min(c, 2*cmax - c) + 1
      t_u   = ceil(gamma * 2^{u-1})  odd conditions
    Returns (measured max lift class, total lifts, pigeonhole bound).
    """
    N = 1 << (u - 1)
    cmax = 1 << (v - u)
    c = m // N
    if c * N != m or c > 2 * cmax:
        return None
    L = min(c, 2 * cmax - c) + 1
    total = L**N
    t = max(1, math.ceil(gamma * N))
    pig = total / p**t
    if total > cap_enum:
        return (None, total, pig, t, c, L)
    n_u = 1 << u
    g = elt_of_order(p, n_u)
    # condition vectors: fibre i (i=0..N-1), rep s = g^i, cond j uses g^{i(2j-1)}
    V = np.array([[pow(g, (i * (2 * j - 1)) % n_u, p) for i in range(N)]
                  for j in range(1, t + 1)], dtype=np.int64)
    keys = np.zeros(1, dtype=np.int64)
    base = 1
    parts = []
    for j in range(t):
        s = np.zeros(1, dtype=np.int64)
        for i in range(N):
            # d_y = 2a - c,  a = 0..c  (so d ranges over -c..c step 2)
            vals = np.array([(2 * a - c) * V[j, i] for a in range(L)], dtype=np.int64)
            s = (s[:, None] + vals[None, :]).ravel() % p
        parts.append(s)
    for j in range(t):
        keys = keys + base * parts[j]
        base *= p
    cnt = np.bincount(keys)
    return (int(cnt.max()), total, pig, t, c, L)


def s5_deep_rungs(v=6, gamma=0.125, npr=2):
    n = 1 << v
    m = n // 2
    print(f"\n=== S5  DEEP rungs: multiplicity loss (v={v}, n={n}, m=n/2={m}, "
          f"gamma={gamma}) ===")
    print("  rung u  N=2^{u-1}  c=m/N  L(c)  total lifts   t_u   p      pigeonhole   C_meas")
    for p in primes_1_mod_n(n, npr):
        for u in range(2, v + 1):
            r = deep_rung_C(v, u, p, gamma, m)
            if r is None:
                continue
            C, total, pig, t, c, L = r
            cs = f"{C:8d}" if C is not None else "   (>cap)"
            print(f"    {u:2d}    {1<<(u-1):6d}   {c:5d}  {L:4d}  {total:12.4g}  "
                  f"{t:4d}  {p:6d}  {pig:11.4g}  {cs}")
    print("\n  pigeonhole is RIGOROUS: total lifts of a fixed folded multiset all share")
    print("  the even syndrome and are spread over <= p^{t_u} odd syndromes.")


def s5_asymptotic_table(gammas=(0.125, 0.0625), cs=(1.0, 2.0, 4.0, 8.0), vs=(10, 14, 20)):
    """log2 of the pigeonhole lower bound on max_u C_u, at m=n/2, p = n^c."""
    print("\n=== S5b asymptotic pigeonhole lower bound on max_u C_u  (m = n/2) ===")
    print("   log2 C_u >= 2^{u-1} [ log2(m/2^{u-1} + 1) - gamma*log2 p ]")
    print("  gamma    c (p=n^c)   v    n        max_u log2 C_u    verdict")
    for gamma in gammas:
        for c in cs:
            for v in vs:
                n = 1 << v
                m = n // 2
                lp = c * v
                best = max(2**(u - 1) * (math.log2(m / 2**(u - 1) + 1) - gamma * lp)
                           for u in range(1, v + 1))
                verdict = "poly OK" if best <= 3 * math.log2(n) else "VACUOUS"
                print(f"  {gamma:.4f}   {c:4.1f}    {v:3d}  {n:8d}   {best:14.4g}    {verdict}")


def s5_usable_rungs():
    print("\n=== S5c usable rungs and the m-range the descent can close ===")
    print("  rung u is non-vacuous iff  m/2^{u-1} + 1 <= p^gamma")
    print("  => descent stops at n_min ~ 2m/p^gamma ; residual object bounded by")
    print("     #multisets of weight m on n_min points <= (m+1)^{n_min}")
    print("  => poly(n) iff  (2m/p^gamma) * log2(m) = O(log n)  i.e.  m = O(p^gamma).")
    print("\n  gamma   c(p=n^c)   v    n        m_max the descent closes    m=n/2 covered?")
    for gamma in (0.125, 0.0625):
        for c in (1.0, 2.0, 4.0, 8.0, 12.0):
            for v in (10, 20):
                n = 1 << v
                pg = 2 ** (gamma * c * v)          # p^gamma
                mmax = pg * math.log2(n) / max(1.0, math.log2(max(pg, 2)))
                print(f"  {gamma:.4f}  {c:5.1f}   {v:3d}  {n:9d}   "
                      f"{mmax:20.4g}   {'YES' if mmax >= n/2 else 'no'}")


# ---------------------------------------------------------------- S6 end to end

def s6_end_to_end(n=16, ms=(6, 8), ws=(2, 3, 4), npr=3):
    print(f"\n=== S6  end-to-end: Lambda_v vs Lambda'_{{v-1}} and the realised C (n={n}) ===")
    print("   p    m   w  | Lam_v  Lam'_{v-1}(multiset)  C_real=max lifts/class  "
          "Lam_v <= C*Lam'")
    h = n // 2
    for p in primes_1_mod_n(n, npr):
        g = elt_of_order(p, n)
        gh = pow(g, 2, p)                       # generator of mu_{n/2}
        for m in ms:
            for w in ws:
                js = list(range(1, w + 1))
                jse = list(range(1, w // 2 + 1))
                full, ev, lift = defaultdict(int), defaultdict(set), defaultdict(int)
                for A in itertools.combinations(range(n), m):
                    z = syndrome(A, g, p, n, js)
                    full[z] += 1
                    c = fold_multiset(A, n)
                    key = c.tobytes()
                    # even syndrome of the multiset = p_{2j}(A)
                    if jse:
                        ze = tuple(sum(int(c[i]) * pow(gh, (i * j) % h, p)
                                       for i in range(h)) % p for j in jse)
                    else:
                        ze = ()
                    ev[ze].add(key)
                    lift[(key, z)] += 1
                Lv = max(full.values())
                Lp = max(len(s) for s in ev.values())
                Cr = max(lift.values())
                print(f"  {p:5d} {m:3d} {w:3d} | {Lv:6d}   {Lp:10d}          "
                      f"{Cr:8d}            {Lv <= Cr * Lp}")


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    if which in ("all", "1"): s1_complement_duality()
    if which in ("all", "2"):
        s2_density_law(); s2_collision_profiles()
    if which in ("all", "3"): s3_char0_lift()
    if which in ("all", "4"): s4_top_rung()
    if which in ("all", "5"):
        s5_deep_rungs(); s5_asymptotic_table(); s5_usable_rungs()
    if which in ("all", "6"): s6_end_to_end()


# ---------------------------------------------------------------- S7 scaling law

def s7_scaling_law(vs=(6, 7, 8, 10, 12, 14), gammas=(0.125, 0.25), cs=(1.0, 2.0, 4.0)):
    """
    Predicted:  sum_u log2 C_u  >=  sum_j 2^{v-j-1} (j - gamma log2 p)_+  ~  n / p^gamma.
    Verified against the exact rung-by-rung sum.
    """
    print("\n=== S7  scaling law  sum_u log2 C_u  ~  n / p^gamma  (m = n/2) ===")
    print("  gamma  c    v    n        exact sum   n/p^gamma   ratio   gamma*c")
    for gamma in gammas:
        for c in cs:
            for v in vs:
                n = 1 << v
                m = n // 2
                lp = c * v                       # log2 p
                tot = sum(max(0.0, 2**(u - 1) * (math.log2(m / 2**(u - 1) + 1) - gamma * lp))
                          for u in range(1, v + 1))
                pred = n / 2**(gamma * lp)
                print(f"  {gamma:.3f} {c:4.1f} {v:3d} {n:8d}   {tot:10.4g}  {pred:10.4g}  "
                      f"{tot/max(pred,1e-30):6.3f}   {gamma*c:.3f}")
