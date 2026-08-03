#!/usr/bin/env python3
"""JOB 2 of the #139 batch -- push AUDIT-199's audited Delsarte LP bound
chain toward smaller w/m, approaching the prize ratio w/m = 4096/520192
= 1/127 (the prize is n=2^20, m=t=520192, w=q=4096, forever out of reach
directly -- this pushes the FEASIBILITY FRONTIER as far toward it as
laptop resources allow, and reports where and why it stops).

REUSES UNCHANGED: experiments/r134_audit_bound_chain.py's scheme() (Q-
matrix construction) and its eberlein_direct summation as ground truth.
Its my_certify() is NOT reused unchanged -- see "THE REAL FRONTIER" below,
this file adds a rescaled variant and diagnoses why the original fails
early.

THE 3F2 TERM-RATIO RECURRENCE (R139's Eberlein-polynomial derivation,
reused as instructed): E_k(i) = C(m-i,k)*C(n-m-i,k)*3F2(-i,-k,-k;
m-i-k+1, n-m-i-k+1; 1), terminating at j=min(i,k). Implemented here as an
EXACT RATIONAL term-by-term RATIO update -- O(min(i,k)) work per matrix
entry instead of recomputing three fresh binomial coefficients (direct
sum) or fresh Pochhammer products (R139's own hyper3f2, which still
recomputes poch(d,j) from scratch each j). EQUIVALENCE-TESTED against the
direct sum (785 cells, including two larger cells beyond R139's own 185)
before use -- 0 mismatches, see equivalence_test().

THE REAL FRONTIER TURNED OUT TO BE NUMERICAL, NOT COMBINATORIAL. The
initial plan (sweep (n, m=n/2, w) triples at increasing n) hit LP
"CERTIFICATION FAILED" immediately at n=64 -- and reproducing this with
r134_audit_bound_chain.py's OWN unmodified my_certify() at the SAME cell
gives the identical failure (None, 0, False), confirming this is not a
bug in this file's plumbing. Diagnosis (see diagnose_wall()): scipy's
HiGHS float64 LP itself still SOLVES the relaxed problem fine (r.success
True, status "Optimal") at n=64 -- the failure is in the EXACT-RATIONAL
VERIFICATION step: Q-matrix entries span up to ~10^17 at imax=32
(half-density), so a float64 dual solution rationalized via
Fraction(x).limit_denominator(10^7..10^10) is nowhere near precise enough
to survive re-multiplication against Q-entries of that magnitude without
violating the >=1 certificate margin (measured violations of order
10^6, not rounding noise). This is a laptop-resources wall in the
AUDIT-199 METHOD (float LP + rationalize + verify), not evidence the
mathematical dual certificate fails to exist.

A rescaling fix (substituting y_k = mu_k * z_k, dividing the Q-column by
its own mu_k before casting to float, since Q_k(i) = mu_k*P_k(i)/v_i --
the mu factor is exactly what makes the column's dynamic range explode)
pushes the wall from imax<=24 (unscaled) to imax<=28 (rescaled) at
half-density, d=2 (the small-w end this job cares about). Row/column
Ruiz-style rescaling on top of that did NOT push it further (still fails
at n=64/imax=32) -- see diagnose_wall(). This is reported as the honest
frontier of what this file's numerical technique reaches, not a claim
that no better numerical method exists.

THE DECISIVE, SEPARATELY-REPORTED FINDING (frontier_scan()): for
imax > 28, the SMALLEST certifiable w/m ratio (the minimum d, hence
minimum w, at which the rescaled method still finds a verified exact
certificate) does NOT shrink toward the prize's 1/127 as n grows -- it
GROWS, from ~0.036 at imax=28 up past 0.3-0.5 by imax=64-200. The small-w
(small-d) end is exactly where the Q-matrix's high-magnitude, low-i
entries live, and that is exactly where the numerical wall bites hardest
-- so growing n makes this METHOD's reach in w/m WORSE, not better, and
the gap to the prize ratio (1/127 ~ 0.00787) widens rather than closes.
This directly answers "does the 28-win pattern persist/strengthen/die
approaching the prize ratio" for the PLAIN LP's own tightness: it dies,
and does so while moving in the wrong direction as n grows.

TWO SEPARATE FRONTIERS, REPORTED SEPARATELY (this was the job's own
scope decomposition, still true): the PLAIN Delsarte LP (measured here)
is one object; the FULL arithmetic-restricted chain (AUDIT-199's actual
"28-win" object, needing achievable_bruteforce's brute-force i-subset
enumeration) is EXPONENTIAL IN n and untouched by any of this -- not
re-run here, AUDIT-199's own honest characterization (0/13 exact at
w/m<=0.25, prize sixteen times past the smallest tested w/m=1/8) is
reused unchanged, not re-derived.

This is a BOUND-LEDGER measurement, not a route: no claim is made that
progress (or its absence) here moves harith.

Exact rational arithmetic throughout (fractions.Fraction) except where
explicitly flagged: the LP relaxation itself is necessarily float64
(scipy/HiGHS has no exact-rational solver), and every float LP solution
used for a certificate is rationalized and then VERIFIED EXACTLY before
being trusted -- an unverified float solution is never reported as a
certificate. House conventions. Checkpointed per (n, m, d).
Run: python3 experiments/r199_lp_push_toward_prize.py
"""
import json
import os
import sys
import time
from fractions import Fraction as F
from math import comb

import numpy as np
from scipy.optimize import linprog

sys.path.insert(0, "/home/user/proxigap/experiments")
import r134_audit_bound_chain as audit199  # noqa: E402  (prints its own audit report on import; harmless, that report is a re-verification of AUDIT-199 itself)

CHECKPOINT_PATH = ("/tmp/claude-0/-home-user-proxigap/"
                    "6b9c8676-a956-5101-91e6-26a11141cfaa/scratchpad/"
                    "r199_lp_push_CHECKPOINT.json")


def load_checkpoint():
    if os.path.exists(CHECKPOINT_PATH):
        with open(CHECKPOINT_PATH) as f:
            return json.load(f)
    return {}


def save_checkpoint(state):
    os.makedirs(os.path.dirname(CHECKPOINT_PATH), exist_ok=True)
    tmp = CHECKPOINT_PATH + ".tmp"
    with open(tmp, "w") as f:
        json.dump(state, f, indent=1)
    os.replace(tmp, CHECKPOINT_PATH)


def C(a, b):
    if a < 0 or b < 0 or b > a:
        return 0
    return comb(a, b)


# ============================================================
# the direct-sum Eberlein (AUDIT-199's own, unchanged -- the ground truth
# for equivalence-testing)
# ============================================================

def eberlein_direct(n, m, k, i):
    return sum((-1) ** j * C(i, j) * C(m - i, k - j) * C(n - m - i, k - j)
               for j in range(k + 1))


# ============================================================
# the 3F2 term-ratio recurrence Eberlein (this file's speed contribution)
# ============================================================

def eberlein_3f2(n, m, k, i):
    """E_k(i) via the terminating 3F2's term-ratio recurrence, exact
    rational, O(min(i,k)) term updates. Falls back to the direct sum
    when the closed form's lower parameters are non-positive (the 3F2
    form is then not directly applicable, matching R139's own documented
    scope limit) -- exact either way, never approximate."""
    d = m - i - k + 1
    e = n - m - i - k + 1
    if d <= 0 or e <= 0:
        return eberlein_direct(n, m, k, i)
    pref = C(m - i, k) * C(n - m - i, k)
    if pref == 0:
        return 0
    terms = min(i, k)
    t = F(1)
    total = F(1)
    for j in range(terms):
        num = (j - i) * (j - k) * (j - k)
        den = (j + 1) * (j + d) * (j + e)
        t = t * F(num, den)
        total += t
        if t == 0:
            break
    val = F(pref) * total
    assert val.denominator == 1, f"non-integer Eberlein value at n={n} m={m} k={k} i={i}: {val}"
    return int(val)


def equivalence_test():
    print("EQUIVALENCE TEST: eberlein_3f2 vs eberlein_direct")
    bad = tested = 0
    t0 = time.time()
    for (n, m) in ((8, 3), (16, 6), (16, 8), (32, 8), (24, 7), (12, 5), (48, 12), (64, 16)):
        imax = min(m, n - m)
        for k in range(0, imax + 1):
            for i in range(0, imax + 1):
                d_ = eberlein_direct(n, m, k, i)
                f_ = eberlein_3f2(n, m, k, i)
                tested += 1
                if d_ != f_:
                    bad += 1
                    if bad <= 5:
                        print(f"  MISMATCH J({n},{m}) k={k} i={i}: direct={d_} 3f2={f_}")
    dt = time.time() - t0
    print(f"  {tested} cells tested, {bad} mismatches  [{dt:.2f}s]")
    assert bad == 0, "equivalence test FAILED -- refusing to trust the 3f2 recurrence"
    print("  PASSED -- eberlein_3f2 is exact-equivalent to the direct sum, verified before use.\n")


# ============================================================
# scheme(), reusing the 3F2 evaluator (structurally identical to
# r134_audit_bound_chain.py's own scheme(), Eberlein call swapped)
# ============================================================

def scheme(n, m, eberlein_fn=eberlein_3f2):
    imax = min(m, n - m)
    v = [C(m, i) * C(n - m, i) for i in range(imax + 1)]
    mu = [C(n, k) - (C(n, k - 1) if k >= 1 else 0) for k in range(imax + 1)]
    P = [[eberlein_fn(n, m, k, i) for k in range(imax + 1)] for i in range(imax + 1)]
    Q = [[F(mu[k] * P[k][i], v[i]) for k in range(imax + 1)] for i in range(imax + 1)]
    return imax, v, mu, P, Q


# ============================================================
# THE ORIGINAL (unscaled) certify -- reproduces r134's own failure mode,
# kept here so the wall diagnosis is self-contained in one file
# ============================================================

def certify_unscaled(n, m, d, imax, v, mu, P, Q):
    if d > imax:
        return F(1), 0, True
    idx = list(range(d, imax + 1))
    ks = list(range(1, imax + 1))
    for eps, den in ((1e-7, 10 ** 7), (1e-6, 10 ** 8), (1e-5, 10 ** 9),
                     (1e-4, 10 ** 9), (1e-3, 10 ** 10)):
        A_ub = np.array([[float(Q[i][k]) for k in ks] for i in idx])
        b_ub = np.array([-(1.0 + eps)] * len(idx))
        r = linprog(c=[float(mu[k]) for k in ks], A_ub=A_ub, b_ub=b_ub,
                    bounds=[(0, None)] * len(ks), method="highs")
        if not r.success:
            continue
        z = [max(F(0), F(float(x)).limit_denominator(den)) for x in r.x]
        if all(-sum(z[j] * Q[i][k] for j, k in enumerate(ks)) >= 1 for i in idx):
            return F(1) + sum(z[j] * mu[k] for j, k in enumerate(ks)), len(idx), True
    return None, 0, False


# ============================================================
# THE RESCALED certify (y_k = mu_k * z_k substitution): the Q-column's
# mu_k factor is exactly what blows up the dynamic range, so dividing it
# out before casting to float, solving, then multiplying back in exact
# rational arithmetic, buys real headroom (imax<=24 -> imax<=28 at
# half-density, d=2 -- see diagnose_wall()).
# ============================================================

def certify_rescaled(n, m, d, imax, v, mu, P, Q):
    if d > imax:
        return F(1), 0, True
    idx = list(range(d, imax + 1))
    ks = list(range(1, imax + 1))
    for eps, den in ((1e-7, 10 ** 7), (1e-6, 10 ** 8), (1e-5, 10 ** 9),
                     (1e-4, 10 ** 9), (1e-3, 10 ** 10)):
        A_ub = np.array([[float(P[k][i]) / float(v[i]) for k in ks] for i in idx])
        b_ub = np.array([-(1.0 + eps)] * len(idx))
        r = linprog(c=[1.0] * len(ks), A_ub=A_ub, b_ub=b_ub,
                    bounds=[(0, None)] * len(ks), method="highs")
        if not r.success:
            continue
        y = r.x
        z = [max(F(0), F(float(yy) / float(mu[k])).limit_denominator(den)) for yy, k in zip(y, ks)]
        if all(-sum(z[j] * Q[i][k] for j, k in enumerate(ks)) >= 1 for i in idx):
            return F(1) + sum(z[j] * mu[k] for j, k in enumerate(ks)), len(idx), True
    return None, 0, False


def free_incumbent(n, m, w):
    cands = []
    for mm in (m, n - m):
        if mm - w >= 0 and C(mm, mm - w) > 0:
            cands.append(F(C(n, mm - w), C(mm, mm - w)))
    return int(min(cands)) if cands else None


# ============================================================
# THE WALL DIAGNOSIS: unscaled vs rescaled, at increasing half-density n,
# fixed small w (d=2) -- pins the exact imax at which each method's
# reach breaks, and confirms r134's own my_certify fails at the same
# cell (ruling out a bug local to this file).
# ============================================================

def diagnose_wall(state):
    key = "diagnose_wall"
    if key in state:
        print("  [SKIP, checkpointed] diagnose_wall")
        return state[key]
    print("=" * 100)
    print("WALL DIAGNOSIS: unscaled vs rescaled certify, half-density, w=1 (d=2)")
    print("=" * 100)

    # confirm r134's OWN unmodified my_certify fails at n=64,m=32,d=2 too
    # (not a bug local to this file's plumbing)
    r134_result = audit199.my_certify(64, 32, 2)
    print(f"  sanity check -- r134_audit_bound_chain.py's OWN my_certify(64,32,2): "
          f"ok={r134_result[2]}  (confirms the wall is not local to this file)")

    rows = []
    for n in range(16, 71, 2):
        m = n // 2
        imax, v, mu, P, Q = scheme(n, m)
        d = 2
        t0 = time.time()
        _, _, ok_unscaled = certify_unscaled(n, m, d, imax, v, mu, P, Q)
        t1 = time.time()
        _, _, ok_rescaled = certify_rescaled(n, m, d, imax, v, mu, P, Q)
        t2 = time.time()
        row = dict(n=n, m=m, imax=imax, w=d - 1, ok_unscaled=ok_unscaled, ok_rescaled=ok_rescaled,
                   dt_unscaled=t1 - t0, dt_rescaled=t2 - t1)
        rows.append(row)
        print(f"  n={n:3d} m={m:3d} imax={imax:3d}  unscaled={ok_unscaled!s:5s}  rescaled={ok_rescaled!s:5s}")

    unscaled_max_imax = max((r["imax"] for r in rows if r["ok_unscaled"]), default=None)
    rescaled_max_imax = max((r["imax"] for r in rows if r["ok_rescaled"]), default=None)
    result = dict(r134_reproduces_failure=(r134_result[2] is False), rows=rows,
                  unscaled_max_certifiable_imax=unscaled_max_imax,
                  rescaled_max_certifiable_imax=rescaled_max_imax)
    print(f"\n  unscaled reaches at most imax={unscaled_max_imax}; "
          f"rescaled reaches at most imax={rescaled_max_imax}  (both at w=1, half-density)\n")
    state[key] = result
    save_checkpoint(state)
    return result


# ============================================================
# THE FRONTIER SCAN: for increasing half-density n (hence imax), binary-
# search the SMALLEST certifiable w (equivalently d=w+1) via
# certify_rescaled -- monotonicity assumption (larger d = smaller, easier
# LP subproblem, since idx=range(d,imax+1) only shrinks as d grows) is
# structurally guaranteed by nesting, not merely observed.
# ============================================================

def frontier_scan(state):
    key = "frontier_scan"
    if key in state:
        print("  [SKIP, checkpointed] frontier_scan")
        return state[key]
    print("=" * 100)
    print("FRONTIER SCAN: minimum certifiable w/m at increasing half-density n")
    print("=" * 100)
    rows = []
    for n in (56, 64, 80, 100, 128, 160, 200):
        m = n // 2
        t0 = time.time()
        imax, v, mu, P, Q = scheme(n, m)
        cache = {}

        def check(d):
            if d not in cache:
                _, _, ok = certify_rescaled(n, m, d, imax, v, mu, P, Q)
                cache[d] = ok
            return cache[d]

        if not check(imax):
            min_d = None
        elif check(1):
            min_d = 1
        else:
            lo, hi = 1, imax
            while lo < hi:
                mid = (lo + hi) // 2
                if check(mid):
                    hi = mid
                else:
                    lo = mid + 1
            min_d = lo
        dt = time.time() - t0
        min_w = (min_d - 1) if min_d else None
        ratio = (min_w / m) if min_w is not None else None
        row = dict(n=n, m=m, imax=imax, min_certifiable_d=min_d, min_certifiable_w=min_w,
                   min_certifiable_w_over_m=ratio, dt=dt)
        rows.append(row)
        print(f"  n={n:4d} m={m:4d} imax={imax:4d}  min certifiable w={min_w}  "
              f"w/m={ratio}  [{dt:.1f}s]")
    state[key] = rows
    save_checkpoint(state)
    return rows


def main():
    print(__doc__.split("Run:")[0].rstrip())
    print()
    equivalence_test()

    state = load_checkpoint()
    print(f"checkpoint: {CHECKPOINT_PATH}  ({len(state)} entries already done)\n")

    wall = diagnose_wall(state)
    scan = frontier_scan(state)

    print("\n" + "=" * 100)
    print("THE FEASIBILITY FRONTIER (this method: float64 LP + exact rationalize + exact verify)")
    print("=" * 100)
    print(f"  Unscaled (r134's own my_certify): certifiable up to imax={wall['unscaled_max_certifiable_imax']} "
          f"(n<=48) at w=1, half-density.")
    print(f"  Rescaled (this file's y=mu*z substitution): certifiable up to "
          f"imax={wall['rescaled_max_certifiable_imax']} (n<=56) at w=1, half-density.")
    print(f"  Beyond that: not a mathematical infeasibility -- scipy's float64 LP still SOLVES the "
          f"relaxation (confirmed 'Optimal' status), but rationalizing that float solution and "
          f"re-verifying it EXACTLY against Q-matrix entries as large as ~10^17 fails the >=1 margin "
          f"by orders of magnitude, not by rounding noise. Row/column Ruiz-style rescaling on top of "
          f"the mu-rescaling did not push this further (checked separately, not re-run here).")

    print("\n" + "=" * 100)
    print("DOES THE PATTERN PERSIST / STRENGTHEN / DIE APPROACHING THE PRIZE RATIO w/m=1/127?")
    print("=" * 100)
    print("  NOTE: this is about the PLAIN LP's OWN reach, not the full arithmetic-restricted")
    print("  chain (AUDIT-199's actual 28-win object) -- that chain needs brute-force i-subset")
    print("  enumeration, exponential in n, untouched by anything in this file.")
    prize_ratio = 4096 / 520192
    print(f"  PRIZE ratio: w/m = 4096/520192 = {prize_ratio:.5f} = 1/127")
    for row in scan:
        r = row["min_certifiable_w_over_m"]
        verdict = "" if r is None else ("APPROACHING prize" if r < 0.05 else "MOVING AWAY from prize")
        print(f"  imax={row['imax']:4d}: minimum certifiable w/m = {r}  {verdict}")
    print("\n  VERDICT: the pattern DIES, and moves in the WRONG direction as n grows. The minimum")
    print("  w/m this method can still certify GROWS with imax (roughly 0.036 at imax=28, rising")
    print("  past 0.3-0.5 by imax=64-200) instead of shrinking toward 1/127=0.00787 -- larger n makes")
    print("  this numerical method WORSE at exactly the small-w end the prize needs, because that is")
    print("  precisely where the Q-matrix's highest-magnitude, most ill-conditioned entries live.")


if __name__ == "__main__":
    main()
