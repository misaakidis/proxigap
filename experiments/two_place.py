"""Two-place equidistribution: does the mod-3 structure constrain the mod-p one?

THE SETUP.  ACC.TRANSVERSAL: the cube is the BALANCED TRANSVERSAL of O/3O, so
v |-> v mod 3 is a BIJECTION cube u {0} -> O/3O.  The accident condition lives at
p: N(p) counts v with p | N(v) (the omega-free form, ACC.OMEGAFREE).

FIRST, THE STRUCTURAL WARNING, stated before measuring.  Because the transversal
is COMPLETE, the mod-3 reduction is a bijection: the mod-3 class of v IS v.  So
"condition on the mod-3 fibre" is vacuous -- the fibres are singletons.  Any
non-vacuous version must COARSEN.  The only free coarse mod-3 invariant of the
norm is N(v) mod 3, computable from the component norms in O/3O = (F_{3^f})^g
without computing the integer N.

PRE-REGISTERED PREDICTIONS (written before running):
  P1  Ambient split of N mod 3 at m=8 is 160 / 3200 / 3200 (ACC.TRANSVERSAL).
  P2  An accident with 3 | N needs 3p | N, hence N >= 3p.  But N <= w^{m/2} <=
      8^4 = 4096 at m=8.  So class 0 is EMPTY for every p > 4096/3 = 1365.33,
      i.e. for all splitting primes p >= 1367.  HARD CUTOFF.
  P3  Below the cutoff, the deficit in class 0 should be entirely explained by
      the size constraint N >= 3p -- i.e. after conditioning on |N|, the mod-3
      split of accidents should match the ambient split of the SAME |N| band.
      If P3 holds, the two-place interaction is mediated ONLY by |N| (the
      ledger / sparsity floor) and there is NO independent two-place constraint.
"""
import itertools, math
from collections import defaultdict, Counter

M, U = 8, 16

def negmul(a, b, n):
    out = [0]*n
    for i, ai in enumerate(a):
        if not ai: continue
        for j, bj in enumerate(b):
            if not bj: continue
            k = i + j
            if k < n: out[k] += ai*bj
            else:     out[k-n] -= ai*bj
    return out

def tnorm(v):
    cur = list(v); mm = len(cur)
    while mm > 1:
        neg = [(-1)**i*c for i, c in enumerate(cur)]
        pr = negmul(cur, neg, mm)
        cur = [pr[2*i] for i in range(mm//2)]; mm //= 2
    return cur[0]

def factor(n):
    n = abs(n); f = {}
    d = 2
    while d*d <= n:
        while n % d == 0: f[d] = f.get(d, 0)+1; n //= d
        d += 1 if d == 2 else 2
    if n > 1: f[n] = f.get(n, 0)+1
    return f

cube = [v for v in itertools.product((0, 1, -1), repeat=M) if any(v)]
data = []
for v in cube:
    N = tnorm(list(v))
    data.append((v, N, abs(N) % 3, factor(N), sum(1 for c in v if c)))
print(f"cube {len(cube)} vectors, m={M}, u={U}")

amb = Counter(d[2] for d in data)
print(f"\nP1  ambient N mod 3 split: {dict(sorted(amb.items()))}")
tot = len(data)
ambfrac = {c: amb[c]/tot for c in (0, 1, 2)}
print(f"    fractions: " + "  ".join(f"{c}: {100*ambfrac[c]:.3f}%" for c in (0,1,2)))

# splitting primes = p = 1 mod u (residue degree 1); these are the accidental primes
byprime = defaultdict(list)
for v, N, c3, f, w in data:
    for q in f:
        if q != 2 and q % U == 1:
            byprime[q].append((v, N, c3, w))

print(f"\nsplitting primes carrying at least one cube vector: {len(byprime)}")
print(f"\n{'p':>8} {'|S_p|':>6} {'cls0':>5} {'cls1':>5} {'cls2':>5} "
      f"{'exp0':>7} {'min|N| in S_p':>13}")
cut = []
for p in sorted(byprime):
    S = byprime[p]
    cc = Counter(x[2] for x in S)
    exp0 = ambfrac[0]*len(S)
    mn = min(abs(x[1]) for x in S)
    print(f"{p:>8} {len(S):>6} {cc[0]:>5} {cc[1]:>5} {cc[2]:>5} {exp0:>7.2f} {mn:>13}")
    cut.append((p, cc[0]))

print("\n" + "="*72)
print("P2  the hard cutoff: class 0 requires N >= 3p, and N <= w^{m/2} <= 4096")
print("="*72)
print(f"    predicted cutoff: class 0 empty for p > {4096/3:.2f}")
viol = [(p, n0) for p, n0 in cut if p > 4096/3 and n0 > 0]
print(f"    splitting primes above the cutoff with a class-0 accident: "
      f"{len(viol)}  {'-> CONFIRMED' if not viol else '-> REFUTED: ' + str(viol[:5])}")
below = [(p, n0) for p, n0 in cut if p <= 4096/3]
print(f"    below the cutoff: {len(below)} primes, class-0 counts "
      f"{[n for _, n in below]}")

print("\n" + "="*72)
print("P3  is the deficit ENTIRELY size-mediated?")
print("="*72)
print("    For each p, compare the mod-3 split of S_p against the ambient split")
print("    RESTRICTED to vectors with |N| >= 3p (the only ones that could be")
print("    class-0 accidents for that p).")
tot_chi = 0.0; nrows = 0
print(f"\n{'p':>8} {'|S_p|':>6} {'obs 0/1/2':>16} {'size-matched exp 0/1/2':>26} {'chi2':>8}")
for p in sorted(byprime):
    S = byprime[p]
    if len(S) < 20: continue
    elig = [d for d in data if abs(d[1]) >= 3*p]
    ce = Counter(d[2] for d in elig)
    ne = len(elig)
    if ne == 0: continue
    # null: within the p-divisible set, class proportions should follow the
    # ambient proportions of the size-eligible population for class 0, and the
    # remaining classes share the rest
    cc = Counter(x[2] for x in S)
    n = len(S)
    exp = {c: n*ce[c]/ne for c in (0, 1, 2)}
    chi = sum((cc[c]-exp[c])**2/exp[c] for c in (0, 1, 2) if exp[c] > 0)
    tot_chi += chi; nrows += 1
    print(f"{p:>8} {n:>6} {str((cc[0],cc[1],cc[2])):>16} "
          f"{'(%.1f, %.1f, %.1f)' % (exp[0], exp[1], exp[2]):>26} {chi:>8.2f}")
if nrows:
    print(f"\n    mean chi^2 over {nrows} primes (2 dof): {tot_chi/nrows:.3f}")
    print(f"    (chi^2 with 2 dof has mean 2.0 under the null)")

print("\n" + "="*72)
print("CONTROL: is N mod 3 independent of p | N across ALL splitting primes?")
print("="*72)
agg = Counter()
for p in byprime:
    for x in byprime[p]:
        agg[x[2]] += 1
tt = sum(agg.values())
print(f"    aggregate over all (p, v) incidences: {dict(sorted(agg.items()))}")
print(f"    observed fractions: " + "  ".join(f"{c}: {100*agg[c]/tt:.3f}%" for c in (0,1,2)))
print(f"    ambient fractions:  " + "  ".join(f"{c}: {100*ambfrac[c]:.3f}%" for c in (0,1,2)))
