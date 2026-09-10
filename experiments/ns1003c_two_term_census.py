#!/usr/bin/env python3
"""NS1003 §31 — the census of the two-term family is a distinct-subset-sums count,
and the answer point in closed form for all four prize rates.

(a) The certificate is a subset sum.  For T a union of mu_M-cosets, T = union over
    y in Y of y*mu_M,
        E_T(X) = prod_{y in Y} prod_{u in mu_M} (1 + yuX) = prod_y (1 - (-1)^M y^M X^M),
    so E_T is a polynomial in X^M and
        e_M(T) = -(-1)^M sum_{y in Y} y^M = -(-1)^M e_1(Yhat),   Yhat = Y^M  subset of mu_N,
    N = n/M.  O026 §115(b)'s certificate gamma = -(-1)^M e_M(T) is therefore exactly the
    SUBSET SUM of Yhat in mu_N.  Verified here exactly over Z[zeta_n].

(b) Hence the census is the number of DISTINCT SUBSET SUMS of mu_N.  Over Qbar,
    Lam-Leung says two subsets have the same sum iff their signed difference is
    antipodally balanced, so the sum depends only on the ternary state of each antipodal
    pair (y only / -y only / balanced):
        all subsets:              3^{N/2}
        subsets of size s:        census(h,s) = sum_{u >= d, u = d mod 2} C(h,u) 2^{h-u},
                                  h = N/2, d = |h - s|
    Both verified exhaustively at N = 4, 8, 16.  The maximum, at s = h, is (3^h+1)/2.

(c) The answer point.  At rung a = 2M the pierced family is the coset unions of size
    t = n - k - a, i.e. |Yhat| = t/M, and the sign condition costs a factor at most N.
    The rung is attacked iff the census exceeds eps*|F|.  For n = 2^20 and the menu's
    field (BLS12-381 scalar, |F| ~ 2^254.857, eps* = 2^-128, budget 2^126.857):

        rate 1/2 : last attacked rung 8192, a* = 8193, delta* = 0.4921865
        rate 1/4 : last attacked rung 8192, a* = 8193, delta* = 0.7421865
        rate 1/8 : last attacked rung 8192, a* = 8193, delta* = 0.8671865
        rate 1/16: last attacked rung 4096, a* = 4097, delta* = 0.9335928

    The rate-1/2 row reproduces the corpus's answer point (PRIZE_GRAPH.md, O026 §115(d)).
    The other three rows are new: the prize asks for all four rates.

    Every delta* is far above the Johnson radius J(1-rho) = 1 - sqrt(rho) -- 0.4922 vs
    0.2929 at rate 1/2 -- so the attack side already answers [ABF26]'s headline question.

This is the ATTACK half only: it upper-bounds delta*.  Equality needs the safety half.
Runtime: a few seconds.
"""
from math import comb, lgamma, log, log2, exp, sqrt

LN2 = log(2)


# ---------------------------------------------------------------- exact Z[zeta_n]
def ring(n):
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
    return e, mul, add, zeta, one


def records(T, n):
    e, mul, add, zeta, one = ring(n)
    E = [one[:]] + [[0] * e for _ in T]
    k = 0
    for s in T:
        k += 1
        for i in range(k, 0, -1):
            E[i] = add(E[i], mul(E[i - 1], zeta(s)))
    return E


# ---------------------------------------------------------------- census
def census(h, s):
    if s < 0 or s > 2 * h:
        return 0
    d = abs(h - s)
    return sum(comb(h, u) << (h - u) for u in range(d, h + 1, 2))


def log2_census(h, s):
    """log2 of census(h, s), stable for h up to 2^19."""
    if s < 0 or s > 2 * h:
        return None
    d = abs(h - s)
    if d > h:
        return None

    def lt(u):
        return lgamma(h + 1) - lgamma(u + 1) - lgamma(h - u + 1) + (h - u) * LN2

    peak = max(d, h // 3)
    sd = max(1.0, sqrt(h * (1 / 3) * (2 / 3)))
    lo = max(d, int(peak - 60 * sd) - 4)
    hi = min(h, int(peak + 60 * sd) + 4)
    if (lo - d) % 2:
        lo += 1
    us = range(lo, hi + 1, 2)
    if not us:
        return None
    mx = max(lt(u) for u in us)
    return (mx + log(sum(exp(lt(u) - mx) for u in us))) / LN2


def answer_point(n, rho, budget):
    k = int(rho * n)
    best = None
    rows = []
    for mu in range(1, 20):
        M = 1 << mu
        a = 2 * M
        if a > n - k or (n - k - a) % M:
            continue
        N = n // M
        h = N // 2
        s = (n - k - a) // M
        lg = log2_census(h, s)
        if lg is None:
            continue
        lg -= log2(N)
        rows.append((a, h, s, lg))
        if lg > budget:
            best = max(best or 0, a)
    return best, rows


def main():
    # ---- (a) the certificate is a subset sum
    for n, M in ((16, 4), (32, 4), (32, 8), (16, 2)):
        e, mul, add, zeta, one = ring(n)
        N = n // M
        reps = list(range(n // M))            # coset representatives, exponents
        import itertools
        bad = 0
        for r in range(1, min(N, 5) + 1):
            for Y in itertools.combinations(reps, r):
                T = sorted((y + j * (n // M)) % n for y in Y for j in range(M))
                E = records(T, n)
                lhs = E[M]                                     # e_M(T)
                rhs = [0] * e
                for y in Y:
                    rhs = add(rhs, zeta(y * M))
                sgn = -1 if M % 2 == 0 else 1                  # -(-1)^M
                rhs = [sgn * x for x in rhs]
                if lhs != rhs:
                    bad += 1
        print(f"n={n:3d} M={M}: e_M(coset union) = -(-1)^M e_1(Y^M)  --  mismatches: {bad}")
        assert bad == 0

    # ---- (b) distinct subset sums
    for m in (2, 3, 4):
        N = 1 << m
        e, mul, add, zeta, one = ring(N)
        allsums = set()
        bysize = {}
        for mask in range(1 << N):
            s = [0] * e
            for i in range(N):
                if mask >> i & 1:
                    s = add(s, zeta(i))
            t = tuple(s)
            allsums.add(t)
            bysize.setdefault(bin(mask).count("1"), set()).add(t)
        assert len(allsums) == 3 ** (N // 2), (N, len(allsums))
        for sz, st in bysize.items():
            assert len(st) == census(N // 2, sz), (N, sz, len(st), census(N // 2, sz))
        print(f"mu_{N:2d}: distinct subset sums = {len(allsums)} = 3^{N//2}; "
              f"size-restricted counts match census(h,s) for all {len(bysize)} sizes")

    # ---- log-space evaluator agrees with the exact one
    worst = 0.0
    for h in (4, 8, 16, 32, 64, 128):
        for s in range(0, 2 * h + 1, max(1, h // 8)):
            c = census(h, s)
            if c:
                worst = max(worst, abs(log2_census(h, s) - log2(c)))
    print(f"log-space census evaluator vs exact: max |delta log2| = {worst:.2e}")
    assert worst < 1e-6

    # ---- (c) the answer point
    n = 1 << 20
    budget = 126.857
    expect = {"1/2": (8192, 8193), "1/4": (8192, 8193),
              "1/8": (8192, 8193), "1/16": (4096, 4097)}
    print(f"\nn = 2^20, eps* = 2^-128, |F| = r_BLS12-381 ~ 2^254.857, budget = 2^{budget}")
    print(f"{'rate':>6} {'k':>8} {'last attacked':>14} {'a*':>7} {'delta*':>11} "
          f"{'Johnson':>9} {'log2 census at a*-1':>20}")
    for rho, name in ((0.5, "1/2"), (0.25, "1/4"), (0.125, "1/8"), (0.0625, "1/16")):
        a, rows = answer_point(n, rho, budget)
        astar = a + 1
        delta = 1 - rho - astar / n
        lg = [r[3] for r in rows if r[0] == a][0]
        print(f"{name:>6} {int(rho*n):>8} {a:>14} {astar:>7} {delta:>11.7f} "
              f"{1-sqrt(rho):>9.4f} {lg:>20.2f}")
        assert (a, astar) == expect[name], (name, a, astar)
        assert delta > 1 - sqrt(rho)          # far above Johnson

    # the menu instance reproduces the corpus
    a, rows = answer_point(n, 0.5, budget)
    assert a == 8192
    assert abs((1 - 0.5 - 8193 / n) - 0.49219) < 1e-5
    lg8192 = [r[3] for r in rows if r[0] == 8192][0]
    lg16384 = [r[3] for r in rows if r[0] == 16384][0]
    print(f"\nmenu instance: census 2^{lg8192:.2f} at rung 8192 (attacked, margin "
          f"{lg8192-budget:.1f} bits) and 2^{lg16384:.2f} at 16384 (safe by "
          f"{budget-lg16384:.1f} bits)")
    assert lg8192 > budget > lg16384

    print("\nPASS — NS1003 §31 (a), (b), (c).  This is the attack half only. "
          "The prize is not proved.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
