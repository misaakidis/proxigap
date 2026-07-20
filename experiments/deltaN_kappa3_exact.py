"""EXACT delta_N at kappa = 3 -- Target E's arity.

fold_moment_recursion.md section 21's exact enumeration is at kappa = 4,5.  Target E
is kappa = 3 (notes/targetE_is_deltaN.md), where the corpus's only point,
14.5's (16,257,3) = -1.000, is VACUOUS.  This supplies the missing arity.

Method (section 21's): bucket tuples by the even-system value sum c_i, then per
bucket aggregate the signed-sum distributions.  For a bucket with members t,
    total_S = sum_x ( sum_t N_t(x) )^2 ,
and the diagonal part is the same sum restricted within each multiset class.
That is O(h^kappa * 4^kappa) instead of O(h^{2 kappa}) -- at h = 64 the pair
count is 6.8e10, unreachable directly.

Reports the non-diagonal pair count (the vacuity discriminator), delta_N, and
Target E's quantity LO = E[S|Sol,nd]/4^kappa against its requirement C/s.
"""
import sys, itertools
sys.path.insert(0, "experiments")
from collections import defaultdict, Counter
from vacuity import Harness, require_prime

KAP = 3

def setup(p, n):
    g = next(a for a in range(2, p)
             if pow(a, n, p) == 1 and all(pow(a, n // q, p) != 1 for q in {2}))
    h = n // 2
    return [pow(g, j, p) for j in range(h)], [pow(g, 2 * j, p) for j in range(h)], h

def exact(p, n):
    R, C, h = setup(p, n)
    signs = list(itertools.product([1, -1], repeat=KAP))
    buckets = defaultdict(list)
    for t in itertools.combinations_with_replacement(range(h), KAP):
        # multiplicity of the ordered tuples in this multiset class
        mult = 1
        cnt = Counter(t)
        from math import factorial
        mult = factorial(KAP)
        for v in cnt.values(): mult //= factorial(v)
        buckets[sum(C[i] for i in t) % p].append((t, mult))
    tot_off_S = 0; tot_off_pairs = 0; free_S = 0; free_pairs = 0
    for key, members in buckets.items():
        agg = Counter(); per_class = []
        for (t, mult) in members:
            N = Counter()
            for sg in signs:
                N[sum(s * R[i] for s, i in zip(sg, t)) % p] += 1
            for x, c in N.items(): agg[x] += c * mult
            per_class.append((N, mult))
        total = sum(v * v for v in agg.values())
        diag = sum(sum((c * mult) ** 2 for c in N.values()) for (N, mult) in per_class)
        npairs = sum(m for _, m in members) ** 2
        ndiag = sum(m * m for _, m in members)
        tot_off_S += total - diag; tot_off_pairs += npairs - ndiag
    # free reference: all ordered pairs, unconditioned
    allN = Counter()
    for t in itertools.product(range(h), repeat=KAP):
        for sg in signs:
            allN[sum(s * R[i] for s, i in zip(sg, t)) % p] += 1
    free_S = sum(v * v for v in allN.values()); free_pairs = (h ** KAP) ** 2
    return tot_off_S, tot_off_pairs, free_S / free_pairs

H = Harness("exact delta_N at kappa=3 (Target E's arity)",
            informative="non-diagonal pairs admit at least one sign completion")
H.expect("p=97,n=16")     # the known-informative row from notes/targetE_is_deltaN.md

print(f"{'p':>6}{'n':>5}{'h':>4}{'off pairs':>14}{'off S':>14}"
      f"{'E[S|Sol,nd]':>13}{'E[S|free]':>11}{'delta_N':>10}{'LO':>10}{'LO/(1/s)':>10}")
for (p, n) in [(97,16),(193,16),(257,16),(97,32),(193,32),(449,32),
               (193,64),(449,64),(769,64),(257,128),(769,128)]:
    if (p - 1) % n: continue
    require_prime(p)
    offS, offP, Efree = exact(p, n)
    Esol = offS / offP if offP else 0.0
    dN = (Esol / Efree - 1) if (Efree and offP) else float('nan')
    LO = Esol / 4 ** KAP
    H.row(f"p={p},n={n}", informative=(offP > 0 and offS > 0), ok=(dN <= 0.05),
          data={"delta_N": f"{dN:+.4f}", "offS": offS})
    print(f"{p:>6}{n:>5}{n//2:>4}{offP:>14}{offS:>14}{Esol:>13.5f}{Efree:>11.5f}"
          f"{dN:>+10.4f}{LO:>10.5f}{LO*n:>10.3f}"
          + ("" if offS else "   <-- VACUOUS"), flush=True)
raise SystemExit(H.report(verbose=False))
