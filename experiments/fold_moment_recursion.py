#!/usr/bin/env python3
"""Direction (b), first experiment: is there a MOMENT-LEVEL fold recursion?

HANDOFF_2026-07-19 sec.10(b) ranks this highest-EV and specifies the native
test: w must HALVE, so 4 -> 2 (not 3).  The old `fold_descent` failure was the
ell-infinity product bound (Lambda_max) -- a DIFFERENT object.  Nobody has
tried the fold at the MOMENT level.  This script does.

--------------------------------------------------------------------------
THE SPLIT (exact, elementary -- derived here, verified by F1 below)
--------------------------------------------------------------------------
Let n = 2^v, mu_n = <zeta> in F_p^*, and let the fold be a |-> a^2, which is
2-to-1 from mu_n onto mu_{n/2} = <eta>, eta = zeta^2.  Fix representatives
  rep(eta^j) = zeta^j,  j = 0..n/2-1
(one root per fibre; note no two representatives are antipodal).  Then every
a in mu_n is uniquely a = eps * rep(c) with c = a^2 in mu_{n/2}, eps = +-1.
So a kappa-tuple a in mu_n^kappa <-> (c, eps) in mu_{n/2}^kappa x {+-1}^kappa.

Power sums split by parity of the exponent, because eps^2 = 1:
  p_2(a) = sum a_i^2   = p_1(c)          <- EVEN part: power sums of c
  p_4(a) = sum a_i^4   = p_2(c)
  p_1(a) = sum eps_i r_i                 <- ODD part: SIGNED sums of the reps
  p_3(a) = sum eps_i r_i^3                  (r_i := rep(c_i))

Hence the w=4 Vinogradov system on mu_n
  R_kappa(4, mu_n) = #{(a,b) in mu_n^{2kappa} : p_j(a) = p_j(b), j=1..4}
splits EXACTLY as
  R_kappa(4, mu_n) = sum over (c,c') solving the w=2 system on mu_{n/2}
                       of  S(c,c'),
  S(c,c') := #{(eps,eps') : sum eps_i r_i = sum eps'_i r'_i  AND
                            sum eps_i r_i^3 = sum eps'_i r'_i^3 }.

The even layer is LITERALLY THE SEED (w=2 = R_kappa on the halved domain);
the odd layer is a signed-sum ("sign") layer with 2 conditions.

--------------------------------------------------------------------------
THE FALSIFIABLE RECURSION INEQUALITY
--------------------------------------------------------------------------
Diagonal bookkeeping first, since it fixes the right normalisation:
diag R_kappa(4, mu_n) = kappa! n^kappa (permutation-diagonal), while
diag R_kappa(2, mu_{n/2}) = kappa! (n/2)^kappa.  Their ratio is 2^kappa.
So the loss-free form of the rung is

    rho := R_kappa(4, mu_n) / ( 2^kappa * R_kappa(2, mu_{n/2}) )

and the recursion "R(w,mu_n) <= C * 2^kappa * R(w/2, mu_{n/2})" carries
NO diagonal loss: the 2^kappa is exactly the diagonal bookkeeping, and C = rho
is the entire content.  Iterating t rungs gives
    R_kappa(w, mu_n) <= C^t * 2^{kappa t} * R_kappa(w/2^t, mu_{n/2^t}),
and with t = log_2 w rungs (w = Theta(n) down to w = O(1), where (V) is CLOSED)
    R_kappa(w, mu_n) <= C^{log n} * n^kappa * O(1) = n^{kappa + log_2 C}.
That is exactly the poly-loss the assembler absorbs.  So:

    ** rho bounded by an absolute constant  ==>  w-growth reduces to w=O(1) **

and rho growing with n kills the recursion in this form.  This is the whole
bet, and it is one number.

--------------------------------------------------------------------------
PREDICTIONS (registered BEFORE running -- repo law, two-sided)
--------------------------------------------------------------------------
F1 [exactness, must hold or it's a bug]: the fold bijection is exact --
   R_kappa(4, mu_n) computed DIRECTLY by enumerating mu_n^kappa equals the
   fold-assembled sum_{(c,c') in Sol_2(mu_{n/2})} S(c,c').  Independent
   computations, not the same code path.

F2 [THE LIVE ONE]: rho is bounded by an absolute constant, and does not grow
   with n at fixed shape.  I predict rho in [0.5, 3] throughout, and in fact
   rho <= 1 + o(1) whenever both sides are diagonal-dominated -- reasoning:
   R(4) has MORE equations than R(2), so its non-diagonal excess should be
   relatively SMALLER, pushing rho to 1 from below.
   FALSIFIED IF: rho grows with n (any clear n^c or (log n)^c trend), or
   rho > 3 anywhere.  A growing rho kills (b) as stated and is equally
   valuable -- it would say the sign layer, not the even layer, is the
   obstruction to w-growth.

F3 [mechanism]: the per-pair sign factor S(c,c') has S = 2^kappa for generic
   (c,c') (matching signs only), with enhancement exactly at tuples with
   REPEATED entries (c_i = c_j lets (+,-) and (-,+) collide) and at the
   condensate.  Predict S_max / 2^kappa <= ~10 at tested sizes, and the
   argmax carries repeats or condensate structure.

F4 [secondary rung]: the same holds for 6 -> 3 (even j=2,4,6 -> w=3 on
   mu_{n/2}; odd j=1,3,5).  More odd conditions = more constraints = smaller
   sign layer, so predict rho(6->3) <= rho(4->2).

Note on shape: p is the SAME on both sides of the rung (mu_{n/2} < mu_n < F_p),
so the two sides sit at different "excess"; the diagonal bookkeeping above is
what makes them comparable.  We sweep p at fixed n to move through boundary
shape (n ~ sqrt p) rather than assuming one point is representative.
"""

import itertools
import math
import sys
from collections import Counter


def is_prime(m):
    if m < 2:
        return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if m % q == 0:
            return m == q
    d, r = m - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, m)
        if x in (1, m - 1):
            continue
        for _ in range(r - 1):
            x = x * x % m
            if x == m - 1:
                break
        else:
            return False
    return True


def subgroup(n, p):
    """mu_n inside F_p^*, as a list of powers of a fixed generator zeta."""
    for g in range(2, p):
        z = pow(g, (p - 1) // n, p)
        if len({pow(z, i, p) for i in range(n)}) == n:
            return [pow(z, i, p) for i in range(n)]
    raise RuntimeError("no generator")


def primes_for(n, count, start_mult=1):
    """primes p = 1 mod n, ascending, skipping the first start_mult-1."""
    out, k = [], 1
    while len(out) < count:
        p = n * k + 1
        if is_prime(p):
            out.append(p)
        k += 1
    return out[start_mult - 1:]


def perm_diagonal(kappa, size):
    """#{(a,b) : b is a permutation of a} for tuples from a set of given size."""
    tot = 0
    for comp in itertools.combinations_with_replacement(range(size), kappa):
        mult = Counter(comp).values()
        ways = math.factorial(kappa)
        for m in mult:
            ways //= math.factorial(m)
        tot += ways * ways
    return tot


def R_direct(kappa, dom, p, w):
    """R_kappa(w, dom) by direct enumeration of ordered kappa-tuples."""
    fib = Counter()
    for tup in itertools.product(dom, repeat=kappa):
        fib[tuple(sum(pow(a, j, p) for a in tup) % p for j in range(1, w + 1))] += 1
    return sum(v * v for v in fib.values())


def R_fold_assembled(kappa, n, p, w):
    """R_kappa(w, mu_n) assembled through the fold split, plus sign-layer stats.

    Returns (assembled_total, R_even, S_max, S_max_witness, n_even_buckets).
    Only valid for even w (w/2 even conditions, w/2 odd conditions).
    """
    assert w % 2 == 0
    zeta = subgroup(n, p)          # zeta[i] = zeta^i
    half = n // 2
    # c = eta^j with eta = zeta^2  ->  c value zeta[2j]; representative zeta[j].
    c_val = [zeta[(2 * j) % n] for j in range(half)]
    r_val = [zeta[j] for j in range(half)]

    even_w = w // 2                       # even conditions: p_1..p_{w/2} of c
    odd_exps = [e for e in range(1, w + 1) if e % 2 == 1]   # 1,3,..,w-1

    signs = list(itertools.product((1, -1), repeat=kappa))

    # bucket c-tuples by the even key; inside each bucket accumulate the
    # (c, eps) odd-key multiset.  sum over buckets of sum_v count_v^2 is
    # exactly sum_{(c,c') in Sol_even} S(c,c').
    buckets = {}
    for idx in itertools.product(range(half), repeat=kappa):
        ekey = tuple(sum(pow(c_val[i], j, p) for i in idx) % p
                     for j in range(1, even_w + 1))
        b = buckets.setdefault(ekey, [])
        b.append(idx)

    assembled = 0
    R_even = 0
    S_max, S_wit = 0, None
    for ekey, members in buckets.items():
        R_even += len(members) ** 2
        # odd-key multiset over the whole bucket
        agg = Counter()
        per_c = []
        for idx in members:
            d = Counter()
            for eps in signs:
                okey = tuple(sum(eps[t] * pow(r_val[idx[t]], e, p)
                                 for t in range(kappa)) % p
                             for e in odd_exps)
                d[okey] += 1
                agg[okey] += 1
            per_c.append((idx, d))
        assembled += sum(v * v for v in agg.values())
        # S_max over pairs, but only scan small buckets (the condensate bucket
        # is reported separately by its size)
        if len(members) <= 64:
            for (i1, d1) in per_c:
                for (i2, d2) in per_c:
                    small, big = (d1, d2) if len(d1) <= len(d2) else (d2, d1)
                    s = sum(cnt * big.get(k, 0) for k, cnt in small.items())
                    if s > S_max:
                        S_max, S_wit = s, (i1, i2)
    return assembled, R_even, S_max, S_wit, len(buckets)


def run_rung(kappa, n, p, w):
    """One rung: R_kappa(w, mu_n) vs 2^kappa * R_kappa(w/2, mu_{n/2})."""
    mu_n = subgroup(n, p)
    half = n // 2
    mu_h = [pow(a, 2, p) for a in mu_n[:half]]

    R_top = R_direct(kappa, mu_n, p, w)
    R_bot = R_direct(kappa, mu_h, p, w // 2)
    assembled, R_even_chk, S_max, S_wit, nb = R_fold_assembled(kappa, n, p, w)

    rho = R_top / (2 ** kappa * R_bot)
    d_top = perm_diagonal(kappa, n)
    d_bot = perm_diagonal(kappa, half)

    ok1 = (assembled == R_top)
    ok2 = (R_even_chk == R_bot)
    rep = (
        f"  n={n:4d} p={p:6d} kappa={kappa} w={w}->{w//2} | "
        f"R_top={R_top:12d} R_bot={R_bot:10d} | "
        f"rho={rho:7.4f} | R_top/diag={R_top/d_top:6.3f} "
        f"R_bot/diag={R_bot/d_bot:6.3f} | "
        f"S_max/2^k={S_max/2**kappa:5.2f} | "
        f"F1={'OK' if ok1 else 'FAIL'} {'' if ok2 else '(even-layer MISMATCH)'}"
    )
    print(rep, flush=True)
    return dict(n=n, p=p, kappa=kappa, w=w, rho=rho, R_top=R_top, R_bot=R_bot,
                top_over_diag=R_top / d_top, bot_over_diag=R_bot / d_bot,
                S_max=S_max, S_wit=S_wit, F1=ok1, F2=ok2)


def main():
    print(__doc__.split("PREDICTIONS")[0].strip()[:0] or "", end="")
    print("=" * 100)
    print("RUNG 4 -> 2   (the native test: w halves, domain halves)")
    print("=" * 100)
    results = []

    # sweep p at fixed n to move through boundary shape (n ~ sqrt p)
    for kappa in (2, 3):
        print(f"\n--- kappa = {kappa} ---")
        for n in (8, 16, 32):
            for p in primes_for(n, 6)[:6]:
                if p < 4 * n:
                    continue
                if n ** kappa > 40000 or (n // 2) ** kappa * 2 ** kappa > 400000:
                    continue
                try:
                    results.append(run_rung(kappa, n, p, 4))
                except Exception as e:      # noqa: BLE001
                    print(f"  n={n} p={p}: {e}")

    print()
    print("=" * 100)
    print("RUNG 6 -> 3   (secondary: more odd conditions, predict rho smaller)")
    print("=" * 100)
    for kappa in (2, 3):
        print(f"\n--- kappa = {kappa} ---")
        for n in (8, 16, 32):
            for p in primes_for(n, 4)[:4]:
                if p < 4 * n:
                    continue
                if n ** kappa > 40000:
                    continue
                try:
                    results.append(run_rung(kappa, n, p, 6))
                except Exception as e:      # noqa: BLE001
                    print(f"  n={n} p={p}: {e}")

    print()
    print("=" * 100)
    print("VERDICT")
    print("=" * 100)
    bad = [r for r in results if not r["F1"] or not r["F2"]]
    print(f"F1 (fold split exact): {'PASS' if not bad else f'FAIL on {len(bad)}'}"
          f"  [{len(results)} rungs checked]")
    for w in (4, 6):
        rs = [r for r in results if r["w"] == w]
        if not rs:
            continue
        rhos = [r["rho"] for r in rs]
        print(f"  w={w}->{w//2}: rho in [{min(rhos):.4f}, {max(rhos):.4f}]  "
              f"median={sorted(rhos)[len(rhos)//2]:.4f}")
    print()
    print("F2 verdict needs the n-trend at FIXED shape -- see the per-kappa")
    print("tables above, read down the n column at comparable R/diag.")


if __name__ == "__main__":
    main()
