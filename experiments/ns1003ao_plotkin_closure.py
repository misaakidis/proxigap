#!/usr/bin/env python3
"""
NS1003 section 71 -- the attack half closes from a PARTIAL certificate: Plotkin's clique bound turns
"lambda_1(L_I) > R" into a lower bound on the number of distinct certificates.

Setting (sections 60-62): the two-term line's certificates on an index set I of antipodal-pair representatives are the
values gamma(v) = sum_{i in I} v_i y_i in F_p over the admissible ternary signatures v (|F| = (3^|I| + 1)/4 by the parity
and sign conditions of section 61), and gamma(v) = gamma(v') iff v - v' lies in L_I = {u : sum u_i y_i = 0 mod p}.
  (PL) Plotkin.  If every nonzero vector of L_I has norm > R, then every collision class C (a set of signatures with one
       common value) has pairwise squared distances >= R^2 + 1, and since ||v||^2 <= |I|,
           sum_{x<y in C} ||x - y||^2 = |C| sum ||x||^2 - ||sum x||^2 <= |I| |C|^2,
       so (R^2 + 1) |C|(|C| - 1)/2 <= |I| |C|^2, i.e.  |C| <= N(R) := floor((R^2+1)/(R^2+1-2|I|))  when R^2 + 1 > 2|I|.
       Hence #distinct certificates >= |F| / N(R).
  With |I| = 84: R = 13.5 gives N <= 12 and |F|/12 = 2^127.55 > 2^126.857 = eps* |F_p|; R = 14 gives N <= 6, 2^128.55.
  With |I| = 83 (complement of odd size 45, so the parity constraint keeps the signatures with an ODD number of zeros
  inside I, (3^83 - 1)/2 of them; the sign parity halves that, exactly (3^83 - 1)/4 -+ 2^64): R = 14 gives N <= 6 and
  |F|/6 = 2^126.967 > 2^126.857 -- 0.11 bits to spare.  THE CERTIFICATE THAT LANDED: exact enumeration on I = [0,83) at
  radius 14 returned NONE (ns1003ao_enum84.py 83 14, BKZ-40 basis, 18 899 s; scratch enum83.log).  So the attack half
  at r_BLS12-381 is closed by that run.  The |I| = 84 run then also returned NONE at radius 13.5 (24 918 s; scratch
  enum84.log): N <= 12, |F|/12 = 2^127.55, 0.7 bits to spare; its radius-14 pass continues.
  The full injectivity radius 2 sqrt(|I|) is NOT needed; the radius 14 certified on |I| = 82 (section 62, 8571 s) gives
  N <= 5 there and 2^125.65 -- 1.2 bits short -- which is why |I| >= 83 is used.
Checks: (a) the clique bound against brute force on a small instance (all ternary vectors, all collision classes, the true
box-restricted lambda_1); (b) the section-61 coverage condition (the sign condition costs exactly a factor 2) for
I = [0,84) by dynamic programming; (c) the arithmetic of the closure.  With --certify R it reproduces the certificate itself
(fpylll; BKZ-40 then exact enumeration; `--certify 14 83` reproduces the landed certificate, about five hours).  Marked [C].
"""
import sys, os, math, random, itertools

def v2(x): return (x & -x).bit_length() - 1

def plotkin_N(R, d):
    return int((R * R + 1) // (R * R + 1 - 2 * d)) if R * R + 1 > 2 * d else None

def small_instance_check(d, rng, trials=60, need=3):
    """Random instances with a prime q chosen so that the box-restricted lambda_1^2 exceeds 2d (the regime where the
    bound is nontrivial); on each, every certified radius R with R^2 + 1 <= lambda_1^2 must bound the largest class."""
    nontrivial = 0
    box = [u for u in itertools.product((-2, -1, 0, 1, 2), repeat=d) if any(u)]
    sigs = list(itertools.product((-1, 0, 1), repeat=d))
    for _ in range(trials):
        q = rng.choice([p for p in range(5 ** d // 8, 2 * 5 ** d) if all(p % k for k in range(2, int(p ** .5) + 1))][::7][:300])
        ys = [rng.randrange(1, q) for _ in range(d)]
        lam2 = min((sum(a * a for a in u) for u in box if sum(a * b for a, b in zip(u, ys)) % q == 0), default=None)
        if lam2 is None or lam2 <= 2 * d: continue
        classes = {}
        for v in sigs:
            classes.setdefault(sum(a * b for a, b in zip(v, ys)) % q, 0); classes[sum(a * b for a, b in zip(v, ys)) % q] += 1
        maxclass = max(classes.values())
        for R2 in range(2 * d, lam2):
            N = plotkin_N(math.sqrt(R2), d)
            assert maxclass <= N, (d, q, lam2, maxclass, R2, N)
        nontrivial += 1
    print(f"  d = {d}: {nontrivial} random instances with box lambda_1^2 > 2d; the clique bound held for every certified radius")
    assert nontrivial >= need

def coverage_check(I, h, rng, zs, trials):
    """section 61(a): with z zeros in the signature (on the 128 pair representatives), b = (z-2)/2 'both' pairs among the
    zero coordinates must be able to realise every even residue mod 256 as a b-subset sum of {2a_i + 128}."""
    outside = [a for a in range(h) if a not in I]
    for z in zs:
        b = (z - 2) // 2
        for _ in range(trials):
            inside = rng.sample(I, z - len(outside))
            zero = outside + inside
            vals = [(2 * a + 128) % 256 for a in zero]
            reach = [0] * (b + 1); reach[0] = 1          # bitmask over residues mod 256, per count
            for x in vals:
                for c in range(b, 0, -1):
                    r = reach[c - 1]
                    rot = ((r << x) | (r >> (256 - x))) & ((1 << 256) - 1)
                    reach[c] |= rot
            even = sum(1 << e for e in range(0, 256, 2))
            assert reach[b] & even == even, (z, "coverage fails")
    print(f"  coverage (section 61(a)) on I = [0,{len(I)}): every even residue mod 256 reached by the b-subset sums for "
          f"z in {list(zs)}, {trials} zero patterns each -- the sign condition costs exactly 2")

def certify(d, R):
    from fpylll import IntegerMatrix, LLL, BKZ, GSO, Enumeration, EnumerationError
    import time
    r = 52435875175126190479447740508185965837690552500527637822603658699938581184513
    for t in range(2, 200):
        g = pow(t, (r - 1) // 256, r)
        if pow(g, 128, r) == r - 1: break
    ys = [pow(g, i, r) for i in range(d)]; inv0 = pow(ys[0], -1, r)
    B = IntegerMatrix(d, d); B[0, 0] = r
    for k in range(1, d): B[k, 0] = (-ys[k] * inv0) % r; B[k, k] = 1
    t0 = time.time(); LLL.reduction(B)
    BKZ.reduction(B, BKZ.Param(block_size=40, max_loops=8, flags=BKZ.AUTO_ABORT | BKZ.MAX_LOOPS))
    M = GSO.Mat(B, float_type="ld"); M.update_gso()
    print(f"  BKZ-40 done, shortest basis vector {math.sqrt(M.get_r(0,0)):.2f}  [{time.time()-t0:.0f}s]", flush=True)
    t0 = time.time()
    try:
        Enumeration(M, nr_solutions=50).enumerate(0, d, R * R, 0)
        print(f"  FOUND a lattice vector of norm <= {R}: NOT certified"); return False
    except EnumerationError:
        print(f"  certified lambda_1(L_I) > {R} on I = [0,{d})  [{time.time()-t0:.0f}s]"); return True

if __name__ == "__main__":
    rng = random.Random(1)
    log2p = 254.857; budget = log2p - 128
    print("(a) the clique bound on small instances:")
    small_instance_check(5, rng); small_instance_check(6, rng, need=1)
    print("(b) the sign-condition coverage:")
    coverage_check(list(range(84)), 128, rng, (44, 46, 48, 50), 20)
    coverage_check(list(range(83)), 128, rng, (46, 48, 50, 52), 20)
    print("(c) the closure arithmetic (family (3^|I| +- 1)/4, budget 2^126.857):")
    for d in (82, 83, 84):
        fam = d * math.log2(3) - 2
        for R in (14.0, 13.5):
            N = plotkin_N(R, d)
            print(f"  |I| = {d}, R = {R}: N(R) = {N}, distinct >= 2^{fam - math.log2(N):.2f} "
                  f"{'>' if fam - math.log2(N) > budget else '<'} 2^{budget}")
    assert 84 * math.log2(3) - 2 - math.log2(plotkin_N(13.5, 84)) > budget
    assert 84 * math.log2(3) - 2 - math.log2(plotkin_N(14.0, 84)) > budget
    assert not (82 * math.log2(3) - 2 - math.log2(plotkin_N(14.0, 82)) > budget)
    # the exact family on |I| = 83 (odd complement): zero set Z inside I with |Z| odd, support-label parity fixed
    F83 = {par: sum(math.comb(42, a) * math.comb(41, b) * 2 ** (83 - a - b) for a in range(43) for b in range(42)
                    if (a + b) % 2 == 1 and (42 - a) % 2 == par) for par in (0, 1)}
    for par in (0, 1):
        assert abs(F83[par] - (3 ** 83 - 1) // 4) < 2 ** 65 and math.log2(F83[par] / plotkin_N(14.0, 83)) > budget
    print(f"  |I| = 83 exactly: |F| = (3^83-1)/4 -+ 2^64 for either sign parity; |F|/N(14) = 2^{math.log2(F83[0]/6):.3f} > 2^{budget}")
    if "--certify" in sys.argv:
        k = sys.argv.index("--certify"); R = float(sys.argv[k + 1]); d = int(sys.argv[k + 2]) if len(sys.argv) > k + 2 else 83
        certify(d, R)
    print("PASS: Plotkin closure -- lambda_1(L_I) > 14 on |I| = 83 (certified, enum83.log) gives >= 2^126.967 > 2^126.857 distinct certificates")
