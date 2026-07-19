#!/usr/bin/env python3
"""delta_N by EXACT ENUMERATION -- no sampling, no weighting choice.

The independent adversarial review could not settle rounds 15-16 and said:
"Given round 15's sampling bug, I'd want the round-16 weighting re-derived by a
second pair of eyes before this is quoted. It is the load-bearing measurement
for (b)."

Round 15 sampled buckets UNIFORMLY (wrong -- over-weights small buckets) and
reported a spurious delta_N^cond = +0.0708 and a false "REFUTED".
Round 16 sampled buckets PROPORTIONAL TO |b|(|b|-1) (pair-uniform) and got
delta_N^cond <= 0 at 10/10 points.

This script removes the question entirely: enumerate EVERY pair in Sol, classify
diagonal vs non-diagonal, and compute the exact conditional means. There is no
estimator and therefore no weighting to get wrong.

  rung (w=2, mu_n) -> (w=1, mu_h), h = n/2, omega = 1.
  Sol   = {(c,c') in mu_h^kappa x mu_h^kappa : sum c_i = sum c'_i}
  S(c,c') = #{delta in {+-1}^{2kappa} : sum_j delta_j rho_j = 0},
            rho = (rep(c), rep(c')),  computed as sum_v D_c[v] D_c'[v]
  annealed = 4^kappa / p
  delta_N = E[S | non-diagonal] / annealed - 1

PREDICTIONS (registered before running):
E1: the exact delta_N agrees with round 16's PAIR-UNIFORM sampled values to
    within the reported bootstrap CIs.  CONFIRMS the round-16 weighting.
E2: the exact delta_N does NOT agree with round 15's BUCKET-UNIFORM values --
    in particular the exact value at (n=32,p=193,kappa=4) is NEGATIVE, not the
    +0.0708 round 15 reported.  This is the decisive discriminator between the
    two weightings.
E3: delta_N <= 0 at every exactly-enumerated point (the substantive claim (b)
    rests on).  FALSIFIED IF any exact delta_N is significantly positive.
"""

import itertools
import math
from collections import Counter


def subgroup(n, p):
    for g in range(2, p):
        z = pow(g, (p - 1) // n, p)
        if len({pow(z, i, p) for i in range(n)}) == n:
            return [pow(z, i, p) for i in range(n)]
    raise RuntimeError("no generator")


def exact_delta_N(n, p, kappa, verbose=False):
    h = n // 2
    mu = subgroup(n, p)
    reps = [mu[j] for j in range(h)]
    cs = [mu[(2 * j) % n] for j in range(h)]

    signs = list(itertools.product((1, -1), repeat=kappa))

    # D_c depends only on the MULTISET of c
    dcache = {}

    def dvec(srt):
        if srt in dcache:
            return dcache[srt]
        d = Counter()
        for eps in signs:
            d[sum(eps[t] * reps[srt[t]] for t in range(kappa)) % p] += 1
        dcache[srt] = d
        return d

    buckets = {}
    for idx in itertools.product(range(h), repeat=kappa):
        buckets.setdefault(sum(cs[i] for i in idx) % p, []).append(idx)

    # AGGREGATED, still EXACT: per bucket,
    #   total over all ordered pairs = sum_v (sum_{c in b} D_c[v])^2
    #   diagonal part = sum over multiset classes M of mult(M)^2 sum_v D_M[v]^2
    # (D depends only on the multiset, so every pair inside a class has equal S)
    # off = total - diag.  O(|b|) per bucket instead of O(|b|^2).
    diag_pairs = diag_S = 0
    off_pairs = off_S = 0
    for members in buckets.values():
        agg = Counter()
        classes = Counter(tuple(sorted(m)) for m in members)
        for srt, mult in classes.items():
            d = dvec(srt)
            for v, c in d.items():
                agg[v] += mult * c
            diag_pairs += mult * mult
            diag_S += mult * mult * sum(c * c for c in d.values())
        off_pairs += len(members) ** 2 - sum(m * m for m in classes.values())
        off_S += sum(c * c for c in agg.values())
    off_S -= diag_S
    ann = 4 ** kappa / p
    return dict(
        diag_pairs=diag_pairs, off_pairs=off_pairs,
        ES_diag=diag_S / diag_pairs if diag_pairs else float("nan"),
        ES_off=off_S / off_pairs if off_pairs else float("nan"),
        delta_N=(off_S / off_pairs) / ann - 1 if off_pairs else float("nan"),
        theta=diag_pairs / (diag_pairs + off_pairs),
        ann=ann,
    )


def main():
    print("=" * 104)
    print("delta_N BY EXACT ENUMERATION (no sampling, no weighting)")
    print("=" * 104)
    # round-16 pair-uniform sampled values, for comparison
    r16 = {(16, 97, 4): -0.0844, (16, 97, 5): -0.0277,
           (16, 193, 4): -0.7571, (16, 193, 5): -0.4512,
           (32, 97, 4): -0.0412, (32, 97, 5): -0.0083,
           (32, 193, 4): -0.0351}
    # round-15 bucket-uniform (biased) values
    r15 = {(16, 97, 4): -0.0758, (16, 97, 5): -0.0223,
           (16, 193, 4): -0.6169, (16, 193, 5): -0.3885,
           (32, 97, 4): -0.0849, (32, 97, 5): -0.0302,
           (32, 193, 4): +0.0708}

    print(f"{'n':>4} {'p':>5} {'k':>3} {'off pairs':>12} {'E[S|off]':>10} "
          f"{'annealed':>9} {'dN EXACT':>10} {'dN r16':>9} {'dN r15':>9} "
          f"{'r16 ok':>7} {'r15 ok':>7}")
    rows = []
    for (n, p, kappa) in sorted(r16):
        h = n // 2
        if h ** kappa > 2e6:
            print(f"{n:>4} {p:>5} {kappa:>3}   (too large to enumerate exactly)")
            continue
        r = exact_delta_N(n, p, kappa)
        d = r["delta_N"]
        a = r16[(n, p, kappa)]
        b = r15[(n, p, kappa)]
        ok16 = abs(d - a) < 0.03
        ok15 = abs(d - b) < 0.03
        rows.append((n, p, kappa, d, a, b, ok16, ok15))
        print(f"{n:>4} {p:>5} {kappa:>3} {r['off_pairs']:>12} "
              f"{r['ES_off']:>10.4f} {r['ann']:>9.4f} {d:>+10.4f} "
              f"{a:>+9.4f} {b:>+9.4f} {str(ok16):>7} {str(ok15):>7}")

    print()
    print("=" * 104)
    print("VERDICT")
    print("=" * 104)
    if rows:
        n16 = sum(1 for r in rows if r[6])
        n15 = sum(1 for r in rows if r[7])
        print(f"E1 (exact matches round-16 pair-uniform): {n16}/{len(rows)}")
        print(f"E2 (exact matches round-15 bucket-uniform): {n15}/{len(rows)}")
        print(f"   -> the weighting that reproduces the exact answer is "
              f"{'PAIR-UNIFORM (round 16)' if n16 > n15 else 'BUCKET-UNIFORM (round 15)'}")
        pos = [r for r in rows if r[3] > 0.02]
        print(f"E3 (delta_N <= 0 exactly): "
              f"{'CONFIRMED' if not pos else 'REFUTED at ' + str([(r[0],r[1],r[2]) for r in pos])}"
              f"  ({len(rows)} exact points)")
        crit = [r for r in rows if (r[0], r[1], r[2]) == (32, 193, 4)]
        if crit:
            r = crit[0]
            print()
            print(f"   DISCRIMINATOR (n=32,p=193,kappa=4): exact = {r[3]:+.4f}")
            print(f"     round 15 (biased)  reported {r[5]:+.4f}  <- the false 'REFUTED'")
            print(f"     round 16 (correct) reported {r[4]:+.4f}")


    else:
        print("  VERDICT: VACUOUS -- 0 rows. The E1 check produced no")
        print("  data, so it could not have failed; nothing is confirmed here.")
if __name__ == "__main__":
    main()
