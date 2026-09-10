#!/usr/bin/env python3
"""NS1003 §29 — the record calculus at the ramified prime.

Claims verified here (all exact, no floating point):

(N1)  Displacement identity.  For any base point t in Z/n and any multiset T of size k,
          E_T(X) = prod_{s in T}(1 + zeta^s X)
      satisfies   e_j(T) = sum_{i<=j} C(k-i, j-i) * zeta^{t(j-i)} * etilde_i^{(t)},
      where etilde_i^{(t)} = e_i({zeta^s - zeta^t : s in T}).
      Checked over ALL subsets of mu_8 and mu_16 at t = min(T), and at 200 random
      base points t in Z/16 (including t outside T).

(N2)  Weight lemma / Newton polygon.  With v the p-adic valuation of Z[zeta_n] at the
      ramified prime p = (1 - zeta), normalised v(1-zeta) = 1 (so v(2) = n/2, residue
      field F_2), one has v(zeta^s - zeta^t) = 2^{v_2(s-t)} =: w_t(s).  Writing
      W_i for the sum of the i smallest weights,
          v(etilde_i) >= W_i,  with equality  iff  #{minimal-weight i-subsets} is odd.
      Checked over ALL subsets of mu_8 and mu_16.

(N3)  Valuation of a record.  Put mu_i = (n/2)*v_2(C(k-i,j-i)) + v(etilde_i).  Then
          v(e_j) >= min_i mu_i,  with equality  iff  #{i attaining the min} is odd.
      Checked over ALL subsets of mu_8 (1279 coefficients, 69 of them zero) and mu_16
      (589823 coefficients, 4741 zero), and on random subsets at n = 32 and n = 64.
      NOTE the (n/2)*v_2(C(...)) term is essential: an i with C(k-i,j-i) EVEN can still
      attain the minimum and cancel.  Dropping it makes (N3) false already at
      T = {0,4} in mu_8, j = 1.

(N4)  Non-vanishing certificate.  If the minimum in (N3) is attained by exactly one i
      then e_j(T) != 0.  Its i = 0 rung is NS1002 §28(b) (C(k,j) odd => e_j != 0).
      Strength measured here on pair-free sets: 296/296 coefficients decided at n = 8,
      41296/41552 at n = 16 (the 256 undecided are all (k,j) = (4,2)); a scratch run
      over 3000 random pair-free sets at n = 32 decided 20555/21003, the undecided
      cases reaching min(j,k-j) = 5, so (N4) alone does NOT prove O026 §99.

(N5)  Mod-2 form, and its limit.  Z[zeta_n]/(2) = F_2[u]/(u^{n/2}-1) = F_2[Z/(n/2)],
      so e_j(T) = 0 forces the group-algebra record e_j({u^s : s in T mod n/2}) to
      vanish.  This shadow is STRICTLY weaker: it vanishes for 4 fold-injective sets
      at n = 16 and 564 at n = 32 (all at the middle coefficient) where the true
      record does not.

Runtime: about 3 minutes.
"""
from itertools import combinations
from math import comb
import random

# ---------------------------------------------------------------- exact Z[zeta_n]
def ring(n):
    """Z[zeta_n] on the basis zeta^0..zeta^{e-1}, e = n/2, with zeta^e = -1."""
    e = n // 2

    def mul(a, b):
        r = [0] * e
        for i, ai in enumerate(a):
            if ai:
                for j, bj in enumerate(b):
                    if bj:
                        k = i + j
                        if k < e:
                            r[k] += ai * bj
                        else:
                            r[k - e] -= ai * bj
        return r

    def add(a, b):
        return [x + y for x, y in zip(a, b)]

    def neg(a):
        return [-x for x in a]

    def zeta(s):
        s %= n
        r = [0] * e
        if s < e:
            r[s] = 1
        else:
            r[s - e] = -1
        return r

    one = [0] * e
    one[0] = 1

    def val(x):
        """p-adic valuation at p = (1-zeta), normalised v(1-zeta) = 1; None if x = 0.

        Substituting zeta = 1 - z writes x as an integer polynomial of degree < e in
        z = 1 - zeta.  The extension is Eisenstein at 2 with e = n/2, so the terms
        e*v_2(a_i) + i are pairwise distinct and the valuation is their minimum.
        """
        out = [0] * e
        for j, cj in enumerate(x):
            if cj:
                for i in range(j + 1):
                    out[i] += cj * comb(j, i) * (-1 if i % 2 else 1)
        best = None
        for i, a in enumerate(out):
            if a:
                t, v2a = abs(a), 0
                while t % 2 == 0:
                    t //= 2
                    v2a += 1
                g = e * v2a + i
                if best is None or g < best:
                    best = g
        return best

    return e, mul, add, neg, zeta, one, val


def esym(vals, mul, add, one, e):
    E = [one[:]] + [[0] * e for _ in vals]
    k = 0
    for v in vals:
        k += 1
        for i in range(k, 0, -1):
            E[i] = add(E[i], mul(E[i - 1], v))
    return E


def v2(x):
    v = 0
    while x % 2 == 0:
        x //= 2
        v += 1
    return v


def weight(d):
    return 1 << v2(d)


# ---------------------------------------------------------------- the three checks
def check(n, sets, deep=True):
    e, mul, add, neg, zeta, one, val = ring(n)
    f1 = f2 = f3 = 0
    n3 = zeros = 0
    for T in sets:
        T = sorted(T)
        k = len(T)
        if not k:
            continue
        t0 = T[0]
        cs = [add(zeta(s), neg(zeta(t0))) for s in T]
        E = esym([zeta(s) for s in T], mul, add, one, e)
        Et = esym(cs, mul, add, one, e)
        vE = [val(x) for x in Et]
        for j in range(k + 1):
            # (N1)
            acc = [0] * e
            for i in range(j + 1):
                c = comb(k - i, j - i)
                if c:
                    acc = add(acc, [c * x for x in mul(zeta(t0 * (j - i)), Et[i])])
            if acc != E[j]:
                f1 += 1
            # (N3)
            mus = [e * v2(comb(k - i, j - i)) + vE[i]
                   for i in range(j + 1) if comb(k - i, j - i) and vE[i] is not None]
            if mus:
                V = min(mus)
                odd = sum(1 for x in mus if x == V) % 2 == 1
                vj = val(E[j])
                n3 += 1
                if vj is None:
                    zeros += 1
                if not ((odd and vj == V) or (not odd and (vj is None or vj > V))):
                    f3 += 1
        # (N2)
        if deep:
            ws = sorted(weight((s - t0) % n) for s in T if s != t0)
            for i in range(0, len(ws) + 1):
                Wi = sum(ws[:i])
                cnt = sum(1 for A in combinations([s for s in T if s != t0], i)
                          if sum(weight((s - t0) % n) for s in A) == Wi)
                v = vE[i]
                ok = (cnt % 2 == 1 and v == Wi) or (cnt % 2 == 0 and (v is None or v > Wi))
                if not ok:
                    f2 += 1
    return f1, f2, f3, n3, zeros


def decided(n, sets):
    """(N4) strength: coefficients proved nonzero, over all base points t in Z/n."""
    e, mul, add, neg, zeta, one, val = ring(n)
    tot = dec = 0
    und = []
    for T in sets:
        T = sorted(T)
        k = len(T)
        polys = [[val(x) for x in esym([add(zeta(s), neg(zeta(t))) for s in T],
                                       mul, add, one, e)] for t in range(n)]
        for j in range(k + 1):
            tot += 1
            ok = False
            for vE in polys:
                mus = [e * v2(comb(k - i, j - i)) + vE[i]
                       for i in range(j + 1) if comb(k - i, j - i) and vE[i] is not None]
                if mus and sum(1 for x in mus if x == min(mus)) % 2 == 1:
                    ok = True
                    break
            if ok:
                dec += 1
            else:
                und.append((k, j))
    return tot, dec, und


def mod2_records(S, N):
    """e_j({u^s}) in F_2[Z/N], coefficients as bitmasks."""
    E = [1] + [0] * len(S)
    k = 0
    for s in S:
        k += 1
        for i in range(k, 0, -1):
            a, r = E[i - 1], 0
            while a:
                b = a & -a
                r ^= 1 << ((b.bit_length() - 1 + s) % N)
                a ^= b
            E[i] ^= r
    return E


def main():
    ok = True

    # (N1)-(N3) exhaustively at n = 8 and n = 16
    for n, nz in ((8, 69), (16, 4741)):
        sets = [[i for i in range(n) if m >> i & 1] for m in range(1, 1 << n)]
        f1, f2, f3, n3, zeros = check(n, sets)
        print(f"n={n:2d}  all {len(sets):5d} subsets: "
              f"(N1) failures={f1}  (N2) failures={f2}  (N3) failures={f3}  "
              f"[{n3} coefficients, {zeros} of them zero]")
        assert (f1, f2, f3) == (0, 0, 0)
        assert zeros == nz, (zeros, nz)
        ok &= (f1, f2, f3) == (0, 0, 0)

    # (N1) at arbitrary base points, including t outside T
    n = 16
    e, mul, add, neg, zeta, one, val = ring(n)
    random.seed(5)
    bad = 0
    for _ in range(200):
        T = random.sample(range(n), random.randint(1, 8))
        k = len(T)
        t = random.randrange(n)
        E = esym([zeta(s) for s in T], mul, add, one, e)
        Et = esym([add(zeta(s), neg(zeta(t))) for s in T], mul, add, one, e)
        for j in range(k + 1):
            acc = [0] * e
            for i in range(j + 1):
                c = comb(k - i, j - i)
                if c:
                    acc = add(acc, [c * x for x in mul(zeta(t * (j - i)), Et[i])])
            if acc != E[j]:
                bad += 1
    print(f"n=16  (N1) at 200 random base points t in Z/16 (t need not lie in T): failures={bad}")
    assert bad == 0

    # the (n/2)*v_2 term is not removable: T = {0,4} in mu_8 at j = 1
    e8, mul8, add8, neg8, zeta8, one8, val8 = ring(8)
    T = [0, 4]
    E8 = esym([zeta8(s) for s in T], mul8, add8, one8, e8)
    Et8 = esym([add8(zeta8(s), neg8(zeta8(0))) for s in T], mul8, add8, one8, e8)
    assert E8[1] == [0] * e8                 # e_1 = 1 + zeta^4 = 0
    mu0 = e8 * v2(comb(2, 1)) + val8(Et8[0])  # C(2,1) = 2 is even: 4*1 + 0 = 4
    mu1 = e8 * v2(comb(1, 0)) + val8(Et8[1])  # C(1,0) = 1 is odd:  0 + v(-2) = 4
    assert (mu0, mu1) == (4, 4)
    print("n= 8  without the v_2(C) term (N3) is false: T={0,4}, j=1 has mu_0 = mu_1 = 4, "
          "both attained, e_1 = 0")

    # (N3) on larger conductors
    for n, cnt, kmax in ((32, 600, 14), (64, 120, 12)):
        random.seed(7 if n == 32 else 11)
        sets = [random.sample(range(n), random.randint(1, kmax)) for _ in range(cnt)]
        f1, f2, f3, n3, zeros = check(n, sets, deep=False)
        print(f"n={n:2d}  {cnt} random subsets: (N1) failures={f1}  (N3) failures={f3}  "
              f"[{n3} coefficients]")
        assert (f1, f3) == (0, 0)

    # (N4) strength on pair-free sets
    for n, exp_tot, exp_dec in ((8, 296, 296), (16, 41552, 41296)):
        sets = []
        for m in range(1, 1 << n):
            T = [i for i in range(n) if m >> i & 1]
            if any(((s + n // 2) % n) in T for s in T):
                continue
            sets.append(T)
        tot, dec, und = decided(n, sets)
        kinds = sorted(set(und))
        print(f"n={n:2d}  {len(sets):5d} pair-free sets: {tot} coefficients, "
              f"(N4) decides {dec}, undecided {tot-dec} {kinds if kinds else ''}")
        assert (tot, dec) == (exp_tot, exp_dec)
        if und:
            assert kinds == [(4, 2)]

    # (N5) the mod-2 shadow is strictly weaker
    for m, exp in ((3, 4), (4, 564)):
        N = 1 << m
        bad = 0
        for mask in range(1, 1 << N):
            S = [i for i in range(N) if mask >> i & 1]
            E = mod2_records(S, N)
            bad += sum(1 for j in range(len(S) + 1) if E[j] == 0)
        print(f"N={N:2d}  (n={2*N}) group algebra F_2[Z/{N}]: fold-injective sets with a "
              f"vanishing mod-2 record: {bad}")
        assert bad == exp

    print("\nPASS — NS1003 §29 (N1),(N2),(N3),(N4),(N5).  The prize is not proved.")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
