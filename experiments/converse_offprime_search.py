# Fast exact vanishing test: precompute X^k mod Phi_n as integer vectors.
# sum_k c_k zeta^k = 0  <=>  sum_k c_k * red[k] = 0  (vector identity over Z).
import sympy as sp
from itertools import combinations
X = sp.symbols('X')

def reductions(n):
    Phi = sp.Poly(sp.cyclotomic_poly(n, X), X)
    d = Phi.degree()
    red = []
    for k in range(n):
        r = sp.rem(sp.Poly(X**k, X), Phi)
        co = r.all_coeffs()[::-1]
        co = [int(x) for x in co] + [0]*(d - len(co))
        red.append(co)
    return red, d

def run(n, jmax, wmax=2):
    found_any = []; dropped = []
    red, d = reductions(n)
    divs = [x for x in range(2, n+1) if n % x == 0]
    def psum_zero(M, i):
        acc = [0]*d
        for a in M:
            for t, val in enumerate(red[(i*a) % n]):
                acc[t] += val
        return not any(acc)
    def inv(M, dd):
        st = n//dd; S = set(M)
        return all(((a+st) % n) in S for a in S)
    print(f"--- n={n} (primes {sorted(sp.primefactors(n))}) ---", flush=True)
    for w in range(1, wmax+1):
        for j in range(1, jmax+1):
            from math import comb
            if not H.feasible(f"n={n},w={w},j={j}", comb(n, j), 2e7):
                dropped.append((w, j))   # logged as DROPPED, never silently skipped
                continue
            A = [M for M in combinations(range(n), j) if all(psum_zero(M,i) for i in range(1,w+1))]
            # previously `if not A: continue` -- rows with no vanishing sets were
            # silently dropped, so "no counterexample" could mean "nothing tested".
            bad = [M for M in A if not any(inv(M,dd) for dd in divs if dd > w)]
            # No per-row verdict: the classification is an EXISTENTIAL over
            # (w,j) -- "some (w,j) exhibits a counterexample" -- so a row with no
            # counterexample is not a failure.  Verdict is emitted per n, below.
            if bad: found_any.append((w, j, len(bad)))
            H.row(f"n={n},w={w},j={j}", informative=bool(A), ok=None,
                  data={"vanishing": len(A), "not-invariant": len(bad)},
                  stratum=f"n={n}")
            if not A: continue
            flag = "  <-- COUNTEREXAMPLE" if bad else ""
            print(f"  w={w} j={j}: vanishing={len(A):6d}  not-invariant={len(bad):5d}{flag}", flush=True)
            for M in bad[:3]: print(f"      {M}", flush=True)
    # one verdict per n, at the right quantifier
    ps = sorted(sp.primefactors(n)); rad = 1
    for q in ps: rad *= q
    holds_expected = (len(ps) == 1) or (len(ps) == 2 and rad == n)
    ok = (len(found_any) == 0) == holds_expected
    # A NULL result is informative only if the search was exhaustive.  Finding a
    # counterexample is always informative; finding none, with configurations
    # dropped for cost, is not -- at n=105 only j<=4 was reachable, while at
    # n=30 the first counterexample appears at j=5.
    inf = bool(found_any) or not dropped
    H.row(f"n={n}", informative=inf, ok=(ok if inf else None),
          data={"class": "holds" if holds_expected else "fails",
                "counterexample-rows": len(found_any), "dropped": len(dropped)})
    print(f"  => n={n}: predicted {'HOLDS' if holds_expected else 'FAILS'}, "
          f"observed {len(found_any)} counterexample row(s), {len(dropped)} config(s) "
          f"dropped for cost  "
          + ("OK" if (inf and ok) else
             ("INCONCLUSIVE -- null result but search truncated" if not inf
              else "*** MISPREDICTED ***")), flush=True)

import sys; sys.path.insert(0, "experiments")
from vacuity import Harness
H = Harness("converse off 2-power domains",
            informative="at least one vanishing set exists to test invariance on")
H.expect("n=30", ok=True)   # control: n=30 is in the "fails" class and
#                                   n=30 is in the "fails" class and MUST produce
#                                   a counterexample; if it stops doing so the
#                                   search has gone blind.
# n=105 with j up to 9 is C(105,9) ~ 1.2e12 -- this script previously HUNG there.

run(30, 10, 2)
run(105, 9, 1)
raise SystemExit(H.report(verbose=False, allow_vacuous_strata=True))
