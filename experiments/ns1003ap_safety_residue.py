#!/usr/bin/env python3
"""
NS1003 section 72 -- the safety half's named-prime residue is bounded by the same partial certificate.

The residue of the safety half at the base (THE_PROOF B138/B140, CHAIN.md): the free-strata (modular-only) configurations
are counted by  #{v in {0,+-1}^L : sum_i v_i omega^i = 0 in F_p} = (1/p) sum_lambda prod_{i<L} (1 + 2 cos(2 pi lambda omega^i / p)),
the number of TERNARY vectors in the prime ideal lattice 𝔭 at rank L = 128 (conductor 256), main term 3^L/p = 2^-52.
  (SB) Sub-box clique bound.  Let I be any |I| = d of the L coordinates and suppose every nonzero vector of
       L_I = 𝔭 ∩ Z^I has norm > R with R^2 + 1 > 2d.  Fix the coordinates outside I (3^{L-d} choices); the completions
       inside I have pairwise differences in L_I \\ 0, hence pairwise squared distance >= R^2 + 1, and norms <= d, so
       by Plotkin's averaging bound at most N(R, d) = floor((R^2+1)/(R^2+1-2d)) of them.  Therefore
           #(𝔭 ∩ {0,+-1}^L)  <=  3^{L-d} · N(R, d).
  With the certified radius 14 on I = [0,82) (section 62 + today):  <= 3^46 · 5 = 2^75.2;
  with |I| = 84, R = 14 (running):  <= 3^44 · 6 = 2^72.3.   Budget for the residue: 2^126.857 - 2^101.4 (pinned values).
The bound holds for ANY y_i (it uses only the lattice), so it is checked exactly on random small instances below.
"""
import sys, os, math, random, itertools

def N_plotkin(R, d): return int((R * R + 1) // (R * R + 1 - 2 * d)) if R * R + 1 > 2 * d else None

def exact_instance(L, d, q, rng):
    ys = [rng.randrange(1, q) for _ in range(L)]
    # ternary vectors in the lattice {v : sum v_i y_i = 0 mod q}
    F0 = 0
    for v in itertools.product((-1, 0, 1), repeat=L):
        if sum(a * b for a, b in zip(v, ys)) % q == 0: F0 += 1
    # box-restricted lambda_1 of L_I, I = first d coordinates (all nonzero {-2..2}^d lattice vectors)
    lam2 = None
    for u in itertools.product((-2, -1, 0, 1, 2), repeat=d):
        if any(u) and sum(a * b for a, b in zip(u, ys[:d])) % q == 0:
            n2 = sum(a * a for a in u)
            if lam2 is None or n2 < lam2: lam2 = n2
    if lam2 is None or lam2 <= 2 * d: return None
    R = math.sqrt(lam2 - 1)                       # every nonzero box vector of L_I has norm^2 >= lam2 > R^2
    bound = 3 ** (L - d) * N_plotkin(R, d)
    assert F0 <= bound, (L, d, q, F0, bound)
    return F0, bound, lam2

if __name__ == "__main__":
    rng = random.Random(3)
    print("(a) exact check of (SB) on random instances (any y_i):")
    done = 0
    for L, d in ((9, 5), (10, 6), (11, 6)):
        for _ in range(30):
            q = rng.choice([p for p in range(3 ** L // 60, 3 ** L // 6) if all(p % k for k in range(2, int(p ** .5) + 1))][::5][:200])
            res = exact_instance(L, d, q, rng)
            if res:
                done += 1
                if done <= 6: print(f"  L={L} d={d} q={q}: #(𝔭 ∩ ternary) = {res[0]} <= 3^{L-d}·N = {res[1]}  (box lambda_1^2 of L_I = {res[2]})")
    assert done >= 6
    print(f"  {done} instances, bound never violated")
    print("(b) the prize numbers (L = 128, budget for the residue 2^126.857 - 2^101.4):")
    budget = math.log2(2 ** 126.857 - 2 ** 101.4)
    for d, R, status in ((82, 14.0, "certified"), (84, 14.0, "running"), (84, 13.5, "running")):
        N = N_plotkin(R, d); b = (128 - d) * math.log2(3) + math.log2(N)
        print(f"  |I| = {d}, R = {R} ({status}): N = {N}, #(𝔭 ∩ ternary) <= 3^{128-d}·{N} = 2^{b:.1f}  vs budget 2^{budget:.3f}: "
              f"{'OK, ' + str(round(budget - b, 1)) + ' bits to spare' if b < budget else 'FAIL'}")
        assert b < budget
    print("  (the {-2..2} count would need R > 25.9 -- not available; the safety residue is the ternary count)")
    print("PASS: the safety half's modular residue at rank 128 is <= 2^75.2 from the certified radius 14 on |I| = 82")
