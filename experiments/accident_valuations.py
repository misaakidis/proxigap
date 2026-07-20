#!/usr/bin/env python3
"""
Accident valuation profiles down the Z_2 cyclotomic tower.

An accident = a non-diagonal, non-char-0 excess solution (a,b) in mu_n^6 of the R_3 system
  Sum a = Sum b, Sum a^2 = Sum b^2 (mod p), lifted to zeta in mu_n^6 subset Z[zeta_n].
Forms: F1 = Sum zeta^{a_i} - Sum zeta^{b_i},  F2 = Sum zeta^{2 a_i} - Sum zeta^{2 b_i}.

Fixed embedding 3P from the choice mu_n subset F_p^*: zeta_n |-> g (a primitive n-th root mod p).
Hensel-lift g to ghat in Z_p (ghat^n = 1, ghat = g mod p).  Then for each Galois element
sigma_t: zeta_n |-> zeta_n^t  (t in (Z/n)^*, i.e. t odd), the conjugate F(zeta^t) evaluates to
F(ghat^t) in Z_p, and v_3P(F) = v_p(F(ghat)).

VALUATION PROFILE = cumulative partial-norm valuations:
   V_j = sum_{t = 1 mod 2^{v-j}} v_p(F(ghat^t)),    j = 0..v.
 V_0 = v_3P(F) (the accident's own valuation); V_v = v_p(Norm(F)) (full norm).
The tower Q(zeta_{2^v}) sup Q(zeta_{2^{v-1}}) sup ... ; level-j norm lands in Z[zeta_{2^{v-j}}].

HYPOTHESIS: coset-concentration depth (census ill-conditioning level) = divisibility ENTRY level
  (the coarsest tower level whose partial norm already carries the full p-divisibility).
"""
import math, itertools
from collections import Counter, defaultdict


def isp(m):
    d = 2
    while d*d <= m:
        if m % d == 0: return False
        d += 1
    return m >= 2


def subgroup(n, p):
    for g in range(2, p):
        z = pow(g, (p-1)//n, p)
        S = [pow(z, i, p) for i in range(n)]
        if len(set(S)) == n:
            return z, S
    raise RuntimeError


def lift_root(g, n, p, K):
    """Hensel-lift g mod p to ghat mod p^K with ghat^n = 1."""
    mod = p**K
    x = g % mod
    for _ in range(2*K.bit_length() + 4):
        fx = (pow(x, n, mod) - 1) % mod
        fpx = (n * pow(x, n-1, mod)) % mod
        x = (x - fx * pow(fpx, -1, mod)) % mod
    assert pow(x, n, mod) == 1 and x % p == g % p
    return x


def vp(y, p, K):
    m = p**K
    y %= m
    if y == 0:
        return K            # >= K (saturated)
    c = 0
    while y % p == 0:
        y //= p; c += 1
    return c


def conj_vals(aexp, bexp, mul, ghat, n, p, K):
    """v_p(F(ghat^t)) for all odd t (Galois group), F built with exponents*mul (mul=1:F1, 2:F2)."""
    mod = p**K
    out = {}
    for t in range(1, n, 2):
        s = 0
        for e in aexp:
            s += pow(ghat, (t*mul*e) % n, mod)
        for f in bexp:
            s -= pow(ghat, (t*mul*f) % n, mod)
        out[t] = vp(s, p, K)
    return out


def profile(vals, n, v):
    """cumulative partial-norm valuation V_j = sum over t = 1 mod 2^{v-j}."""
    prof = []
    for j in range(0, v+1):
        modj = 1 << (v - j)               # t = 1 mod 2^{v-j}
        prof.append(sum(vv for t, vv in vals.items() if (t - 1) % modj == 0))
    return prof


def concentration_depth(aexp, bexp, n, v):
    """census ill-conditioning: deepest level j with max coset multiplicity >= 3."""
    six = list(aexp) + list(bexp)
    depth = 0
    for j in range(1, v+1):
        c = Counter(e % (1 << j) for e in six)
        if max(c.values()) >= 3:
            depth = j
    return depth


def entry_level(vals, n, v):
    """coarsest tower level j whose partial norm V_j already equals the full norm V_v
       (i.e. all p-divisibility has 'entered' by level j)."""
    prof = profile(vals, n, v)
    full = prof[v]
    for j in range(0, v+1):
        if prof[j] == full and full > 0:
            return j
    return v


def get_accidents(n, p, limit=None):
    z, mu = subgroup(n, p)
    buckets = defaultdict(list)
    for e in itertools.product(range(n), repeat=3):
        s = (mu[e[0]]+mu[e[1]]+mu[e[2]]) % p
        q = (mu[(2*e[0]) % n]+mu[(2*e[1]) % n]+mu[(2*e[2]) % n]) % p
        buckets[(s, q)].append(e)
    acc = []
    for (s, q), lst in buckets.items():
        ms = set(tuple(sorted(u)) for u in lst)
        if len(ms) < 2:
            continue
        reps = {}
        for u in lst:
            reps.setdefault(tuple(sorted(u)), u)
        rl = list(reps.values())
        for i in range(len(rl)):
            for j2 in range(len(rl)):
                if i == j2:
                    continue
                acc.append((rl[i], rl[j2]))
                if limit and len(acc) >= limit:
                    return z, acc
    return z, acc


import cmath


def F_complex(aexp, bexp, mul, n):
    z = cmath.exp(2j*cmath.pi/n)
    return sum(z**((mul*e) % n) for e in aexp) - sum(z**((mul*f) % n) for f in bexp)


def main():
    K = 25
    print("="*104)
    print("ACCIDENT VALUATION PROFILES down the Z_2 tower  (fixed embedding 3P; K=%d)" % K)
    print("  Hypothesis: coset-concentration depth == divisibility ENTRY level")
    print("="*104)
    print(f"  {'n':>3} {'p':>6} {'v2(p-1)':>7} {'#acc':>5} | "
          f"{'v3P(F1)':>8} {'vpN(F1)':>8} {'#vanish':>7} | {'v3P(F2)':>9} {'vpN(F2)':>9} | "
          f"{'TypeA(F2=0c0)':>13} {'TypeB':>6} | {'conc.depth set':>15} {'entry(F1) set':>13} {'match':>6}")
    for n, p in [(16, 257), (16, 337), (32, 1217), (32, 1249), (64, 4481), (64, 4673), (128, 16001)]:
        if not isp(p) or (p-1) % n:
            continue
        v = n.bit_length() - 1
        v2 = 0; pp = p-1
        while pp % 2 == 0:
            pp //= 2; v2 += 1
        z, acc = get_accidents(n, p)
        if not acc:
            continue
        _, mu = subgroup(n, p)
        ghat = lift_root(mu[1], n, p, K)
        s_v0f1 = set(); s_vnf1 = set(); s_nv = set(); s_v0f2 = set(); s_vnf2 = set()
        s_cd = set(); s_el = set(); tA = tB = 0; match = 0
        for aexp, bexp in acc:
            v1 = conj_vals(aexp, bexp, 1, ghat, n, p, K)
            v2c = conj_vals(aexp, bexp, 2, ghat, n, p, K)
            s_v0f1.add(v1[1]); s_vnf1.add(sum(v1.values()))
            s_nv.add(sum(1 for t in v1 if v1[t] >= 1))
            s_v0f2.add(v2c[1]); s_vnf2.add(sum(v2c.values()))
            cd = concentration_depth(aexp, bexp, n, v); el = entry_level(v1, n, v)
            s_cd.add(cd); s_el.add(el); match += (cd == el)
            if abs(F_complex(aexp, bexp, 2, n)) < 1e-9:
                tA += 1
            else:
                tB += 1
        print(f"  {n:>3} {p:>6} {v2:>7} {len(acc):>5} | "
              f"{str(sorted(s_v0f1)):>8} {str(sorted(s_vnf1)):>8} {str(sorted(s_nv)):>7} | "
              f"{str(sorted(s_v0f2)):>9} {str(sorted(s_vnf2)):>9} | {tA:>13} {tB:>6} | "
              f"{str(sorted(s_cd)):>15} {str(sorted(s_el)):>13} {match}/{len(acc)}")
    print()
    print("  v3P=valuation at the fixed prime; vpN=valuation of the full norm; #vanish=# vanishing conjugates.")
    print("  v3P(F2)=%d (=K) means F2=0 in CHAR 0 (all conjugates vanish, vpN=phi(n)*K): TYPE A." % K)
    print("  Type A = char-0 even layer (sum c=sum c' in Z[zeta_{n/2}]) x mod-p sign completion (the fold's Sol).")
    print("  HYPOTHESIS: entry(F1) is uniformly 0 (simple Galois-isolated zero) != concentration depth 1..4  => REFUTED.")


if __name__ == "__main__":
    main()
