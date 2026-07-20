#!/usr/bin/env python3
"""
Fold efficient-congruencing well-conditioning census (Round 6, construction).

R_3 system on mu_n = <zeta> subset F_p^*, n=2^v, critical p:
    (a,b) in mu_n^3 x mu_n^3 with  sum a_i = sum b_i,  sum a_i^2 = sum b_i^2.
Coordinate a = zeta^e; its LEVEL-j COSET label = (e mod 2^j)  [coset of mu_{2^{v-j}} in mu_{2^v}].
There are 2^j level-j cosets.  Antipodal partner -a = zeta^{e + 2^{v-1}}: same level-j coset for
all j <= v-1, differs only at the top level j=v.

WOOLEY DICHOTOMY (Job 1): classify each non-diagonal (excess) solution by its coset-distribution
profile at each level j; "ill-conditioned at level j" := some level-j coset holds >=3 of the 6
coordinates.  Measure ill vs well counts per j, and test the hypothesis
    ill-conditioned == antipodal/condensate family (+ O(small)).
"""
import itertools, math
from collections import Counter, defaultdict


def isp(m):
    d = 2
    while d*d <= m:
        if m % d == 0: return False
        d += 1
    return m >= 2


def subgroup(n, p):
    for g in range(2, p):
        z = pow(g, (p-1)//n, p)
        S = [pow(z, i, p) for i in range(n)]
        if len(set(S)) == n:
            return z, S
    raise RuntimeError


def enumerate_solutions(n, p):
    """Return zeta, and dict bucket -> list of exponent-triples (e1,e2,e3) with that (sum,sum2)."""
    z, mu = subgroup(n, p)
    val = mu                       # val[e] = zeta^e mod p
    buckets = defaultdict(list)
    for e in itertools.product(range(n), repeat=3):
        s = (val[e[0]]+val[e[1]]+val[e[2]]) % p
        q = (val[(2*e[0]) % n]+val[(2*e[1]) % n]+val[(2*e[2]) % n]) % p
        buckets[(s, q)].append(e)
    return z, buckets


def profile(sixexp, n, v):
    """For the 6 exponents, return per-level max coset-multiplicity, j=1..v."""
    out = []
    for j in range(1, v+1):
        c = Counter(e % (1 << j) for e in sixexp)
        out.append(max(c.values()))
    return out


def is_antipodal(sixexp, n):
    """Does the 6-multiset split into +/- pairs (e, e+n/2)? (condensate signature)."""
    half = n//2
    c = Counter(sixexp)
    used = Counter()
    # greedily match each e with e+half
    items = sorted(c.elements())
    cc = Counter(items)
    for e in list(cc):
        # try to pair remaining copies of e with e+half
        pass
    # simplest exact test: multiset is invariant under e -> e+half
    shifted = Counter((e + half) % n for e in sixexp)
    return shifted == Counter(sixexp)


def census(n, p, verbose=True):
    v = n.bit_length() - 1               # n = 2^v
    z, buckets = enumerate_solutions(n, p)
    D3 = 6*n**3 - 9*n**2 + 4*n
    R3 = sum(len(b)*len(b) for b in buckets.values())
    excess = R3 - D3
    # census non-diagonal solutions
    ill_per_level = [0]*(v+1)            # index j
    well_per_level = [0]*(v+1)
    n_nondiag = 0
    n_antipodal = 0
    ill_and_antipodal = 0
    ill_j2 = 0                          # ill-conditioned at the finest informative level j=v-1
    for (s, q), lst in buckets.items():
        # multisets present
        if len(lst) < 2:
            continue
        for u in lst:
            su = tuple(sorted(u))
            for w in lst:
                if tuple(sorted(w)) == su:
                    continue            # diagonal (permutation) -- skip
                n_nondiag += 1
                six = list(u) + list(w)
                prof = profile(six, n, v)
                anti = is_antipodal(six, n)
                if anti:
                    n_antipodal += 1
                for j in range(1, v+1):
                    if prof[j-1] >= 3:
                        ill_per_level[j] += 1
                    else:
                        well_per_level[j] += 1
                # "ill-conditioned" verdict: concentrated at the mid/fine level j=v-1
                jt = max(1, v-1)
                if prof[jt-1] >= 3:
                    ill_j2 += 1
                    if anti:
                        ill_and_antipodal += 1
    if verbose:
        print(f"  n={n} p={p} v={v}: R3={R3} D3={D3} excess={excess} nondiag={n_nondiag}")
        if n_nondiag:
            print(f"     per-level ill(>=3 in a coset)/well, j=1..{v}:")
            for j in range(1, v+1):
                tot = ill_per_level[j]+well_per_level[j]
                print(f"       j={j} (2^{j}={1<<j} cosets): ill={ill_per_level[j]:6d} "
                      f"well={well_per_level[j]:6d}  ill-frac={ill_per_level[j]/tot:.3f}")
            print(f"     antipodal(condensate) nondiag = {n_antipodal}/{n_nondiag} "
                  f"= {n_antipodal/n_nondiag:.3f}")
            print(f"     ill-cond at j=v-1: {ill_j2};  of those antipodal: {ill_and_antipodal} "
                  f"({(ill_and_antipodal/ill_j2 if ill_j2 else 0):.3f})")
            print(f"     HYPOTHESIS  ill == antipodal:  well-cond nondiag that are NOT antipodal "
                  f"= {n_nondiag - n_antipodal - (ill_j2 - ill_and_antipodal)} "
                  f"(non-antipodal well-conditioned = the EC well-spread branch)")
    return dict(n=n, p=p, excess=excess, nondiag=n_nondiag, antipodal=n_antipodal,
                ill_j2=ill_j2, ill_and_antipodal=ill_and_antipodal,
                ill_per_level=ill_per_level, well_per_level=well_per_level)


def find_accident_primes(n, k=4):
    out = []
    p = n*n - 4*n
    D3 = 6*n**3 - 9*n**2 + 4*n
    while len(out) < k and p < n*n + 60*n:
        p += 1
        if p % n != 1 or not isp(p):
            continue
        # quick excess check via buckets
        _, buckets = enumerate_solutions(n, p)
        R3 = sum(len(b)**2 for b in buckets.values())
        if R3 - D3 > 0:
            out.append(p)
    return out


def main():
    print("="*96)
    print("FOLD-EC WELL-CONDITIONING CENSUS (Job 1)")
    print("="*96)
    for n in [16, 32, 64]:
        acc = find_accident_primes(n, 3)
        print(f"[n={n}] accident primes (excess>0): {acc}")
        for p in acc[:2]:
            census(n, p)
        print()


if __name__ == "__main__":
    main()


# ---------------- Job 2: key-inequality calibration (fold recursion) ----------------
def R3_of_subgroup(mu_vals, p):
    from collections import defaultdict
    b = defaultdict(int)
    s = len(mu_vals)
    for e in itertools.product(range(s), repeat=3):
        key = ((mu_vals[e[0]]+mu_vals[e[1]]+mu_vals[e[2]]) % p,
               (mu_vals[e[0]]**2+mu_vals[e[1]]**2+mu_vals[e[2]]**2) % p)
        b[key] += 1
    return sum(v*v for v in b.values())


def ladder(p, vmax):
    """R_3(mu_{2^m}) down the tower at fixed p; fit excess ~ s^alpha and the per-rung ratio."""
    z, mu = subgroup(1 << vmax, p)
    print(f"  fold ladder at p={p}:  s   R3        D3        excess   R3/s^3  exc/s^3  exc-ratio")
    prev = None
    xs, ys = [], []
    for m in range(2, vmax+1):
        s = 1 << m
        sub = [pow(z, (1 << (vmax-m))*i, p) for i in range(s)]   # mu_{2^m}
        R3 = R3_of_subgroup(sub, p)
        D3 = 6*s**3-9*s**2+4*s
        ex = R3-D3
        ratio = (ex/prev) if (prev and prev > 0) else float('nan')
        print(f"       {s:4d} {R3:9d} {D3:9d} {ex:8d}  {R3/s**3:6.3f}  {ex/s**3:7.4f}  {ratio:7.3f}")
        if ex > 0:
            xs.append(math.log(s)); ys.append(math.log(ex))
        prev = ex
    if len(xs) >= 2:
        na = len(xs); mx = sum(xs)/na; my = sum(ys)/na
        alpha = sum((x-mx)*(y-my) for x, y in zip(xs, ys))/sum((x-mx)**2 for x in xs)
        print(f"    => excess ~ s^{alpha:.3f}   (D_3 diagonal scales s^3; excess exponent = the key-ineq target)")
        print(f"    => R_3 = D_3 + excess ~ 6 s^3 + s^{alpha:.2f}: R_3 <= C s^3 holds iff excess exponent < 3  "
              f"({'YES' if alpha < 3 else 'NO'})")


def main2():
    print("="*96)
    print("JOB 2: KEY-INEQUALITY CALIBRATION (fold recursion, fixed p)")
    print("="*96)
    for p, vmax in [(65537, 8), (40961, 7)]:
        if isp(p):
            ladder(p, vmax)
            print()


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "job2":
        main2()
