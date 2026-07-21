#!/usr/bin/env python3
"""
Nsp_prime_dependence.py -- HOW DOES N_sp DEPEND ON p, AT FIXED n AND m?

m = 4, w = 2 route (R7): normalise a = 1; an orbit is (b,c,d) in mu_n^3 with
1+b+c+d = 0 and 1+b^2+c^2+d^2 = 0.  Eliminating d gives the plane conic

      Q(b,c) = b^2 + b c + c^2 + b + c + 1 = 0,      d = -1-b-c

and  T := #{(b,c) in mu_n^2 : Q = 0, d in mu_n, |{1,b,c,d}| = 4},
     N_sp = (T - 6) / 24.

STAGE 1 verifies this against (i) brute force over all C(n,4) subsets, and
(ii) the values recorded in notes/rem_extreme_value.md 13.1/10.
STAGE 2 scans many primes per n.
STAGE 3 does m = 5, 6 by meet-in-the-middle direct enumeration.

Usage:  python3 experiments/Nsp_prime_dependence.py [stage1|stage2|stage3]
"""
import sys, json, math, random, itertools
from collections import defaultdict

import numpy as np
from sympy import isprime, factorint

random.seed(20260721)

SCRATCH = "/tmp/claude-1000/-home-marios-source-proxigap/3d7131ea-18f8-4c82-8e7f-ca88a2937155/scratchpad"


# ---------------------------------------------------------------- arithmetic

def subgroup_gen(p, n):
    """A generator h of the order-n subgroup of F_p^* (n a power of two)."""
    assert (p - 1) % n == 0
    e = (p - 1) // n
    while True:
        x = random.randrange(2, p)
        h = pow(x, e, p)
        if pow(h, n // 2, p) != 1:      # order exactly n, since n = 2^v
            return h


def mu_list(p, n):
    h = subgroup_gen(p, n)
    S = [1]
    x = h
    while x != 1:
        S.append(x)
        x = x * h % p
    assert len(S) == n
    return S


def sqrt_mod(D, p):
    """All square roots of D mod p (Tonelli-Shanks).  [] if non-residue."""
    D %= p
    if D == 0:
        return [0]
    if pow(D, (p - 1) // 2, p) != 1:
        return []
    if p % 4 == 3:
        r = pow(D, (p + 1) // 4, p)
    else:
        q, s = p - 1, 0
        while q % 2 == 0:
            q //= 2
            s += 1
        z = 2
        while pow(z, (p - 1) // 2, p) != p - 1:
            z += 1
        M, c0, t, r = s, pow(z, q, p), pow(D, q, p), pow(D, (q + 1) // 2, p)
        while t != 1:
            i, tt = 0, t
            while tt != 1:
                tt = tt * tt % p
                i += 1
            b2 = pow(c0, 1 << (M - i - 1), p)
            M, c0 = i, b2 * b2 % p
            t = t * c0 % p
            r = r * b2 % p
    return [r, (-r) % p]


# ------------------------------------------------------- m = 4 via the conic

def T_conic(p, n, S=None):
    """T = #{(b,c) in mu_n^2 : Q(b,c)=0, d=-1-b-c in mu_n, |{1,b,c,d}|=4}.

    O(n log p): for each b, solve the quadratic in c.
    Also returns T_raw = #{(b,c) in mu_n^2 : Q = 0}  (no d-membership, no
    distinctness) so we can see how much the extra conditions actually cut."""
    if S is None:
        S = mu_list(p, n)
    Sset = set(S)
    inv2 = (p + 1) // 2
    T = 0
    T_raw = 0
    for b in S:
        D = (-3 * b * b - 2 * b - 3) % p
        for rt in set(sqrt_mod(D, p)):
            c = (-(b + 1) + rt) * inv2 % p
            if c not in Sset:
                continue
            T_raw += 1
            d = (-1 - b - c) % p
            if d not in Sset:
                continue
            if len({1, b, c, d}) != 4:
                continue
            T += 1
    return T, T_raw


def nsp_m4(p, n, S=None):
    T, T_raw = T_conic(p, n, S)
    assert (T - 6) % 24 == 0, f"T={T} not = 6 mod 24 at n={n}, p={p}"
    return (T - 6) // 24, T, T_raw


def nsp_m4_bruteforce(p, n):
    """Direct: count 4-subsets of mu_n with p1 = p2 = 0, subtract Lambda_0 = n/4,
    divide by n.  O(n^4) -- only for n <= 64."""
    S = mu_list(p, n)
    cnt = 0
    for M in itertools.combinations(S, 4):
        if sum(M) % p:
            continue
        if sum(x * x for x in M) % p:
            continue
        cnt += 1
    lam0 = n // 4                      # mu_4-coset exchanges: n/4 of them
    assert (cnt - lam0) % n == 0, (p, n, cnt, lam0)
    return (cnt - lam0) // n, cnt


def nsp_m4_numpy(p, n):
    """Independent O(n^2) numpy count of the same T (overflow-safe for p < 3e9)."""
    S = np.array(mu_list(p, n), dtype=np.int64)
    B = S[:, None]
    C = S[None, :]
    val = ((B * B) % p + (B * C) % p + (C * C) % p + B + C + 1) % p
    hit = np.argwhere(val == 0)
    Sset = set(int(x) for x in S)
    T = 0
    for i, j in hit:
        b, c = int(S[i]), int(S[j])
        d = (-1 - b - c) % p
        if d in Sset and len({1, b, c, d}) == 4:
            T += 1
    return T


# --------------------------------------------------------- prime generation

def primes_1_mod_n(n, lo, hi, count, exclude=()):
    """Random primes p = 1 mod n in [lo, hi]."""
    out = []
    seen = set(exclude)
    klo = max(1, (lo - 1) // n)
    khi = (hi - 1) // n
    if khi <= klo:
        return out
    tries = 0
    while len(out) < count and tries < 400 * count:
        tries += 1
        k = random.randint(klo, khi)
        p = k * n + 1
        if p in seen:
            continue
        if isprime(p):
            seen.add(p)
            out.append(p)
    return sorted(out)


def smallest_primes_1_mod_n(n, count):
    """The COUNT smallest primes p = 1 mod n.  These are the density-critical ones."""
    out = []
    k = 1
    while len(out) < count:
        p = k * n + 1
        if isprime(p):
            out.append(p)
        k += 1
    return out


# ============================================================ STAGE 1: verify

RECORDED = {
    # from notes/rem_extreme_value.md 10.2 table (G(0,0) = Lambda_0 + n*N_sp)
    (64, 193): 0, (64, 257): 0, (64, 449): 0, (64, 577): 0,
    (64, 641): 0, (64, 769): 0, (64, 1153): 0, (64, 1217): 0,
    (128, 257): 1, (128, 641): 1, (128, 1409): 1,
    (128, 769): 0, (128, 1153): 0, (128, 2689): 0, (128, 3329): 0, (128, 3457): 0,
}


def stage1():
    print("=" * 78)
    print("STAGE 1  --  verify the conic formula N_sp = (T-6)/24")
    print("=" * 78)

    print("\n(1a) conic vs BRUTE FORCE over all C(n,4) subsets")
    print(f"{'n':>5} {'p':>8} {'N_sp conic':>11} {'N_sp brute':>11} {'G(0,0)':>8} "
          f"{'Lam0+n*Nsp':>11} {'ok':>4}")
    allok = True
    for n in (16, 32, 64):
        for p in smallest_primes_1_mod_n(n, 6) + primes_1_mod_n(n, 2000, 20000, 3):
            a, T, _ = nsp_m4(p, n)
            b, cnt = nsp_m4_bruteforce(p, n)
            pred = n // 4 + n * a
            ok = (a == b) and (pred == cnt)
            allok &= ok
            print(f"{n:>5} {p:>8} {a:>11} {b:>11} {cnt:>8} {pred:>11} {'OK' if ok else 'FAIL':>4}")
    print(f"  --> brute-force agreement: {'ALL OK' if allok else 'FAILURES PRESENT'}")

    print("\n(1b) conic vs independent numpy O(n^2) grid count of T")
    ok2 = True
    for n in (32, 64, 128, 256):
        for p in smallest_primes_1_mod_n(n, 3) + primes_1_mod_n(n, 10**5, 10**6, 2):
            _, T, _ = nsp_m4(p, n)
            T2 = nsp_m4_numpy(p, n)
            ok2 &= (T == T2)
            print(f"  n={n:>4} p={p:>9}  T_sqrt={T:>5}  T_numpy={T2:>5}  "
                  f"{'OK' if T == T2 else 'FAIL'}")
    print(f"  --> numpy agreement: {'ALL OK' if ok2 else 'FAILURES PRESENT'}")

    print("\n(1c) conic vs values RECORDED in notes/rem_extreme_value.md")
    ok3 = True
    for (n, p), rec in sorted(RECORDED.items()):
        a, T, _ = nsp_m4(p, n)
        m = (a == rec)
        ok3 &= m
        print(f"  n={n:>4} p={p:>6}  recorded N_sp={rec}  computed N_sp={a}  "
              f"{'OK' if m else 'MISMATCH'}")
    print(f"  --> recorded agreement: {'ALL OK' if ok3 else 'MISMATCHES PRESENT'}")

    print("\nSTAGE 1 VERDICT:", "conic formula TRUSTED" if (allok and ok2 and ok3)
          else "*** FORMULA NOT VERIFIED -- DO NOT TRUST STAGE 2 ***")
    return allok and ok2 and ok3


# ====================================================== STAGE 2: prime scan

def prime_features(p, n):
    f = factorint(p - 1)
    return {
        "p": p,
        "v2": f.get(2, 0),
        "three_divides": 1 if (p - 1) % 3 == 0 else 0,
        "p_mod_3": p % 3,
        "p_mod_12": p % 12,
        "five_divides": 1 if (p - 1) % 5 == 0 else 0,
        "seven_divides": 1 if (p - 1) % 7 == 0 else 0,
        "k": (p - 1) // n,
        "logp_over_logn": math.log(p) / math.log(n),
        "largest_pf": max(f),
        "omega": len(f),
    }


def stage2(vs=(5, 6, 7, 8, 9), per_decade=28, out=None):
    print("=" * 78)
    print("STAGE 2  --  N_sp(m=4) over MANY primes p = 1 mod n, for n = 2^v")
    print("=" * 78)
    results = defaultdict(list)
    for v in vs:
        n = 1 << v
        # (i) the smallest admissible primes -- the density-critical regime
        ps = smallest_primes_1_mod_n(n, 40)
        # (ii) decades from ~n^1 up to 1e9
        for e in range(3, 10):
            lo, hi = 10 ** e, 10 ** (e + 1)
            if hi < n:
                continue
            ps += primes_1_mod_n(n, max(lo, n + 1), hi, per_decade, exclude=ps)
        # (iii) extra sampling right around the crossover p ~ n^{3/2}
        cx = int(n ** 1.5)
        ps += primes_1_mod_n(n, max(n + 1, cx // 4), cx * 4, per_decade, exclude=ps)
        ps = sorted(set(ps))
        print(f"\nn = {n}: {len(ps)} primes, p in [{ps[0]}, {ps[-1]}]")
        for p in ps:
            a, T, Traw = nsp_m4(p, n)
            row = prime_features(p, n)
            row.update({"n": n, "N_sp": a, "T": T, "T_raw": Traw})
            results[n].append(row)
        arr = np.array([r["N_sp"] for r in results[n]])
        print(f"   N_sp: max={arr.max()} mean={arr.mean():.3f} "
              f"nonzero={(arr > 0).sum()}/{len(arr)}  hist={np.bincount(arr).tolist()}")
    if out:
        with open(out, "w") as fh:
            json.dump({str(k): v for k, v in results.items()}, fh)
        print(f"\nwritten to {out}")
    return results


# ============================================ STAGE 3: m = 5, 6 by enumeration

def g00_mitm(p, n, m, S=None):
    """#{m-subsets M of mu_n : sum x = 0 and sum x^2 = 0}, meet-in-the-middle."""
    if S is None:
        S = mu_list(p, n)
    h = n // 2
    A, B = S[:h], S[h:]

    def table(X, k):
        """dict key -> count, key = (s1, s2) packed."""
        d = defaultdict(int)
        for C in itertools.combinations(X, k):
            s1 = sum(C) % p
            s2 = sum(x * x for x in C) % p
            d[s1 * p + s2] += 1
        return d

    tot = 0
    for j in range(0, m + 1):
        if j > len(A) or m - j > len(B):
            continue
        TA = table(A, j)
        TB = table(B, m - j)
        if len(TA) > len(TB):
            TA, TB = TB, TA
        for key, ca in TA.items():
            s1, s2 = divmod(key, p)
            want = ((-s1) % p) * p + ((-s2) % p)
            cb = TB.get(want)
            if cb:
                tot += ca * cb
    return tot


def lambda0(n, m, w=2):
    d0 = 4                              # least power of two exceeding w = 2
    if m % d0:
        return 0
    return math.comb(n // d0, m // d0)


def stage3(ns=(32, 64), ms=(4, 5, 6), nprimes=40):
    print("=" * 78)
    print("STAGE 3  --  m = 5, 6 by direct meet-in-the-middle enumeration")
    print("=" * 78)
    out = defaultdict(list)
    for n in ns:
        ps = smallest_primes_1_mod_n(n, 20)
        ps += primes_1_mod_n(n, 10 ** 3, 10 ** 5, nprimes // 2, exclude=ps)
        ps += primes_1_mod_n(n, 10 ** 5, 10 ** 7, nprimes // 2, exclude=ps)
        ps = sorted(set(ps))
        for m in ms:
            print(f"\nn={n} m={m}  Lambda_0={lambda0(n, m)}  ({len(ps)} primes)")
            rows = []
            for p in ps:
                S = mu_list(p, n)
                g = g00_mitm(p, n, m, S)
                l0 = lambda0(n, m)
                num = g - l0
                nsp = num / n
                rows.append({"p": p, "n": n, "m": m, "G00": g, "lam0": l0,
                             "N_sp": nsp, "integral": (num % n == 0),
                             "three_divides": 1 if (p - 1) % 3 == 0 else 0})
                if m == 4:
                    chk, _, _ = nsp_m4(p, n, S)
                    assert abs(chk - nsp) < 1e-9, (n, m, p, chk, nsp, g)
            out[(n, m)] = rows
            arr = np.array([r["N_sp"] for r in rows])
            bad = [r["p"] for r in rows if not r["integral"]]
            print(f"   N_sp: max={arr.max():g} mean={arr.mean():.3f} "
                  f"nonzero={(arr > 0).sum()}/{len(arr)}"
                  + (f"  NON-INTEGRAL at p={bad[:5]}" if bad else "  (all integral)"))
            t3 = np.array([r["three_divides"] for r in rows])
            if t3.any() and (~t3.astype(bool)).any():
                print(f"   3|p-1 : mean N_sp={arr[t3 == 1].mean():.3f} (n={int(t3.sum())})"
                      f" | 3 nmid p-1: mean N_sp={arr[t3 == 0].mean():.3f} "
                      f"(n={int((1 - t3).sum())})")
    return out


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "stage1"
    if which == "stage1":
        stage1()
    elif which == "stage2":
        stage2(out=f"{SCRATCH}/nsp_stage2.json")
    elif which == "stage3":
        stage3()
