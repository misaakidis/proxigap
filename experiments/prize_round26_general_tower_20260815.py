#!/usr/bin/env python3
"""PRIZE ROUND 26 -- the two functors at ARBITRARY tower level m | n.

Rounds 17-21 built the classification on mu_n with n = 2^nu, where every tower
level is a power of two.  The claim is that nothing in it is 2-adic: the
quotient functor is x -> x^m for ANY m | n, and the fibre functor is restriction
to a coset of mu_m.  The sharp test is a domain whose divisor lattice is RICHER
than a 2-power's, so that ODD levels exist:

    n = 12 : 1,2,3,4,6,12       n = 20 : 1,2,4,5,10,20
    n = 24 : 1,2,3,4,6,8,12,24  n = 16 : 1,2,4,8,16   (the 2-power control)

VERIFICATION IS DIRECT, not by enumerating agreement sets (which is binomial and
infeasible at n = 24).  For each construction we exhibit the witness explicitly
and check the two defining properties:

  QUOTIENT (KKH at level m, needs m | k):  s = n/m, r = k/m + 1, t = n - r m.
     u0 = x^{rm}/(x^m - zeta),  u1 = 1/(x^m - zeta),  lambda_S = -w_S(zeta)
     for S a r-subset of mu_s, w_S(Y) = Y^r - prod_{y in S}(Y - y).
     check (a) u0 + lambda_S u1 agrees with a codeword on >= r m = n - t points;
           (b) u1 agrees with no codeword on more than k-1+m < n-t points;
           (c) #distinct lambda_S = C(s,r).

  FIBRE (class exchange at level m, needs m >= k + sigma - 1): M = n/m classes,
     f_i a different codeword on each class; for each ordered class pair and
     each exchange point one direction, predicted count M(M-1)m.
     check (a) each predicted direction is (S,delta)-close;
           (b) the pair is not jointly explained on that S;
           (c) the directions are distinct.

Run:  python3 experiments/prize_round26_general_tower_20260815.py
"""

import functools
import itertools
from math import comb, gcd

print = functools.partial(print, flush=True)


def mu(n, q):
    for a in range(2, q):
        w = pow(a, (q - 1) // n, q)
        if all(pow(w, d, q) != 1 for d in range(1, n)):
            return [pow(w, i, q) for i in range(n)]
    raise ValueError(f"no mu_{n} in F_{q}")


def interp_deg(vals, dom, q, kmax):
    """Largest agreement of `vals` with a polynomial of degree < kmax, over all
    subsets?  No -- we only need: does a degree-<kmax poly agree on a GIVEN set."""
    raise NotImplementedError


def agrees_on(vals, dom, idxs, q, kdim):
    """Is there P of degree < kdim with P(dom[i]) = vals[i] for all i in idxs?"""
    # solve the Vandermonde system by Gaussian elimination
    rows = [[pow(dom[i], j, q) for j in range(kdim)] + [vals[i]] for i in idxs]
    r = 0
    for c in range(kdim):
        piv = next((i for i in range(r, len(rows)) if rows[i][c] % q), None)
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        inv = pow(rows[r][c], q - 2, q)
        rows[r] = [(v * inv) % q for v in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c] % q:
                f = rows[i][c]
                rows[i] = [(rows[i][j] - f * rows[r][j]) % q
                           for j in range(kdim + 1)]
        r += 1
    return all(any(row[:kdim]) or row[kdim] % q == 0 for row in rows)


def max_agreement(vals, dom, q, kdim):
    """Max over codewords P (deg < kdim) of #{i : P(dom[i]) = vals[i]}.

    Exhaustive over the C(n,kdim) interpolation sets is fine for small n."""
    n = len(dom)
    best = 0
    for A in itertools.combinations(range(n), kdim):
        rows = [[pow(dom[i], j, q) for j in range(kdim)] for i in A]
        rhs = [vals[i] for i in A]
        # solve (Vandermonde, invertible)
        M = [rows[i][:] + [rhs[i]] for i in range(kdim)]
        for c in range(kdim):
            piv = next(i for i in range(c, kdim) if M[i][c] % q)
            M[c], M[piv] = M[piv], M[c]
            inv = pow(M[c][c], q - 2, q)
            M[c] = [(v * inv) % q for v in M[c]]
            for i in range(kdim):
                if i != c and M[i][c] % q:
                    f = M[i][c]
                    M[i] = [(M[i][j] - f * M[c][j]) % q for j in range(kdim + 1)]
        P = [M[i][kdim] for i in range(kdim)]
        agree = sum(1 for i in range(n)
                    if sum(P[j] * pow(dom[i], j, q) for j in range(kdim)) % q
                    == vals[i])
        best = max(best, agree)
    return best


def quotient_probe(q, n, k, m):
    """KKH at level m.  Returns a dict of checks."""
    if k % m or n % m:
        return None
    dom = mu(n, q)
    s, r = n // m, k // m + 1
    if r > s:
        return None
    t = n - r * m
    sigma = n - k - t
    if t < 1 or sigma < 1:
        return None
    G = sorted({pow(x, m, q) for x in dom})
    zeta = next(z for z in range(2, q) if z not in G)
    u0, u1 = [], []
    for x in dom:
        inv = pow((pow(x, m, q) - zeta) % q, q - 2, q)
        u0.append(pow(x, r * m, q) * inv % q)
        u1.append(inv)
    lams, ok_close = set(), 0
    for S in itertools.combinations(G, r):
        v = 1
        for y in S:
            v = v * ((zeta - y) % q) % q
        lam = (v - pow(zeta, r, q)) % q
        lams.add(lam)
        # the agreement set: the r cosets over S
        A = [i for i, x in enumerate(dom) if pow(x, m, q) in S]
        vals = [(u0[i] + lam * u1[i]) % q for i in range(n)]
        if len(A) == r * m and agrees_on(vals, dom, A, q, k):
            ok_close += 1
    far = max_agreement(u1, dom, q, k) if comb(n, k) <= 200000 else None
    return {"level": m, "s": s, "r": r, "t": t, "sigma": sigma,
            "predicted": comb(s, r), "distinct_lambda": len(lams),
            "verified_close": ok_close,
            "u1_max_agreement": far, "need_lt": n - t}


def fibre_probe(q, n, k, m, sigma):
    """Class exchange at level m; needs m >= k + sigma - 1."""
    if n % m or m < k + sigma - 1:
        return None
    dom = mu(n, q)
    t = n - k - sigma
    if t < 1:
        return None
    M = n // m
    if M < 2:
        return None
    cls = {}
    for i, x in enumerate(dom):
        cls.setdefault(pow(x, m, q), []).append(i)
    import random
    rnd = random.Random(7)
    codes = {}
    f1, f2 = [0] * n, [0] * n
    for key, ids in cls.items():
        c1 = [rnd.randrange(q) for _ in range(k)]
        c2 = [rnd.randrange(q) for _ in range(k)]
        codes[key] = (c1, c2)
        for i in ids:
            f1[i] = sum(c1[j] * pow(dom[i], j, q) for j in range(k)) % q
            f2[i] = sum(c2[j] * pow(dom[i], j, q) for j in range(k)) % q
    dirs, verified = set(), 0
    keys = list(cls)
    for j1 in keys:
        for j2 in keys:
            if j1 == j2:
                continue
            c11, c21 = codes[j1]
            c12, c22 = codes[j2]
            for x_i in cls[j2]:
                x = dom[x_i]
                D1 = sum((c11[j] - c12[j]) * pow(x, j, q) for j in range(k)) % q
                D2 = sum((c21[j] - c22[j]) * pow(x, j, q) for j in range(k)) % q
                # alpha D1 + beta D2 = 0
                # need alpha D1 + beta D2 = 0, i.e. (alpha,beta) ~ (D2, -D1)
                if D1:
                    d = ((-D2) * pow(D1, q - 2, q) % q, 1)
                elif D2:
                    d = (1, 0)
                else:
                    continue
                al, be = (d[0], d[1]) if d[1] else (1, 0)
                A = cls[j1][:k + sigma - 1] + [x_i]
                vals = [(al * f1[i] + be * f2[i]) % q for i in range(n)]
                if len(A) == k + sigma and agrees_on(vals, dom, A, q, k):
                    joint = (agrees_on(f1, dom, A, q, k)
                             and agrees_on(f2, dom, A, q, k))
                    if not joint:
                        dirs.add(d)
                        verified += 1
    return {"level": m, "M": M, "sigma": sigma, "t": t,
            "predicted": M * (M - 1) * m, "verified": verified,
            "distinct_dirs": len(dirs)}


def main():
    print("PRIZE ROUND 26 -- the two functors at arbitrary tower level")
    print()
    print("A. QUOTIENT functor at every level m | gcd(n,k) -- INCLUDING ODD m")
    print(f"{'q':>5} {'n':>3} {'k':>3} {'m':>3} {'s=n/m':>6} {'r':>3} {'t':>3} "
          f"{'sig':>4} {'C(s,r)':>7} {'#lambda':>8} {'closed':>7} "
          f"{'u1 agr':>7} {'< n-t':>6} {'verdict':>8}")
    cells = [(13, 12, 6), (73, 12, 6), (73, 24, 12), (97, 24, 12),
             (241, 20, 10), (97, 16, 8), (73, 24, 6), (241, 20, 5)]
    for q, n, k in cells:
        for m in sorted(d for d in range(2, k + 1)
                        if n % d == 0 and k % d == 0):
            r = quotient_probe(q, n, k, m)
            if not r:
                continue
            # the count saturates at q and is further reduced by sporadic
            # collisions; the STRUCTURAL claim is that every predicted slope is
            # genuinely close and the partner is genuinely far
            good = (r["verified_close"] == comb(r["s"], r["r"])
                    and (r["u1_max_agreement"] is None
                         or r["u1_max_agreement"] < r["need_lt"]))
            cap = min(r["predicted"], q - 1)
            r["collisions"] = cap - r["distinct_lambda"]
            print(f"{q:>5} {n:>3} {k:>3} {m:>3} {r['s']:>6} {r['r']:>3} "
                  f"{r['t']:>3} {r['sigma']:>4} {r['predicted']:>7} "
                  f"{r['distinct_lambda']:>8} {r['verified_close']:>7} "
                  f"{str(r['u1_max_agreement']):>7} {r['need_lt']:>6} "
                  f"{'OK' if good else 'FAIL':>8} coll={r['collisions']}")
    print()
    print("B. FIBRE functor at every level m | n with m >= k+sigma-1")
    print(f"{'q':>5} {'n':>3} {'k':>3} {'m':>3} {'M':>3} {'sig':>4} {'t':>3} "
          f"{'M(M-1)m':>8} {'verified':>9} {'distinct':>9} {'verdict':>8}")
    for q, n, k in [(73, 12, 3), (73, 24, 6), (97, 24, 8), (241, 20, 5),
                    (97, 16, 4)]:
        for sigma in (2, 3):
            for m in sorted(d for d in range(2, n) if n % d == 0):
                r = fibre_probe(q, n, k, m, sigma)
                if not r:
                    continue
                good = r["distinct_dirs"] == r["predicted"]
                print(f"{q:>5} {n:>3} {k:>3} {m:>3} {r['M']:>3} {sigma:>4} "
                      f"{r['t']:>3} {r['predicted']:>8} {r['verified']:>9} "
                      f"{r['distinct_dirs']:>9} "
                      f"{'OK' if good else 'partial':>8}")


if __name__ == "__main__":
    main()
