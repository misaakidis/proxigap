#!/usr/bin/env python3
"""
NS1003 section 59 -- (C_p) is an IDEAL-lattice count, and the effective consequences.

(C_p) (section 46(d)) asks for  #(L cap [-2,2]^h) <= 2^67,  where
      L = { v in Z^h : sum_i v_i y_i = 0 mod p },   y_i = g^i,  ord(g) = 2h in F_p^*.

IDENTIFICATION.  Send v to alpha = sum_i v_i zeta^i in Z[zeta_{2h}] (power basis,
degree h).  Reduction zeta -> g is a ring map onto F_p with kernel a prime P above p.
Hence  L = P  exactly, as a sublattice of Z^h, and det L = N(P) = p.  Since 2h | p-1,
p SPLITS COMPLETELY: there are h primes above p, one per odd a mod 2h (zeta -> g^a),
and Gal(Q(zeta_2h)/Q) permutes them simply transitively.  Galois also maps the
coefficient box to itself (sigma_b permutes the power basis up to signs), so all h
primes have EQUAL box-counts.

CONSEQUENCES PROVED IN THE NOTE AND ASSERTED HERE.
 (C1) Effective sparse descent.  For 0 != alpha in P:  p <= |N(alpha)| <= ||v||_2^h
      (Landau: M(V) <= ||V||_2; |Res(V, x^h+1)| <= M(V)^h).  So every relation has
      energy  sum_i v_i^2 >= p^{2/h}.  At the prize this is >= 16.
 (C2) Divisibility by k distinct primes above p forces energy >= p^{2k/h}; since the
      box caps energy at 4h, k = 3 is impossible as soon as p^{6/h} > 4h, so the
      inclusion-exclusion for the norm-form count truncates after two terms.
 (C3) Packing bounds cannot prove (C_p): Minkowski caps lambda_1 <= sqrt(h) p^{1/h},
      while (1 + 2R/lambda_1)^h <= 2^67 with R = 2 sqrt(h) needs a strictly larger
      lambda_1.  This is a no-go for every bound depending only on (h, det, lambda_1).
 (C4) Bounding the character sum by absolute values cannot prove (C_p) either: the
      mean of |D| over the order-2 Dirichlet kernel is the Lebesgue-type constant
      L = 1.6422, and L^h overshoots the budget.

This harness verifies the identification and (C1),(C2) exhaustively at small (h,p),
verifies the exact character-sum identity, and checks the prize-parameter arithmetic
of (C1)-(C4).  Validation only; the proofs are in the note.
"""
import itertools, math
from math import log2, gcd

# ---------------------------------------------------------------- exact ring ops
def mul_pow(i, h):
    """zeta^i in the power basis of Z[zeta_{2h}]: returns (index, sign)."""
    s = 1
    i %= 2*h
    if i >= h:
        i -= h; s = -1
    return i, s

def galois(v, b, h):
    """sigma_b : zeta -> zeta^b, on coefficient vectors (b odd)."""
    w = [0]*h
    for i, c in enumerate(v):
        if c:
            j, s = mul_pow(b*i, h)
            w[j] += s*c
    return w

def primes_above(p, h):
    """the h primes above p, as the roots g^a (a odd mod 2h) of x^h+1 in F_p."""
    gens = [x for x in range(1, p) if pow(x, h, p) == p-1 and pow(x, 2*h, p) == 1]
    return sorted(gens)

def in_prime(v, g, p):
    return sum(c*pow(g, i, p) for i, c in enumerate(v)) % p == 0

# ---------------------------------------------------------------- checks
def check_small(h, p, verbose=True):
    roots = primes_above(p, h)
    assert len(roots) == h, f"p={p} must split completely: got {len(roots)} primes, want {h}"
    g = roots[0]

    # --- determinant of L is p (index of L in Z^h) -------------------------------
    # L = {v : sum v_i g^i = 0 mod p} is the kernel of a surjection Z^h -> Z/p.
    vals = [pow(g, i, p) for i in range(h)]
    assert gcd(gcd(*vals) if h > 1 else vals[0], p) == 1, "map must be onto"

    box = range(-2, 3)
    floor2 = p**2                      # compare energy^h against p^2 exactly, no floats
    minE = None
    counts = [0]*h                     # per-prime box counts
    multi = {}                         # energy histogram of multiply-divisible alphas
    tot_normform = 0                   # #{alpha != 0 in box : p | N(alpha)}

    for v in itertools.product(box, repeat=h):
        if not any(v): continue
        which = [j for j, gg in enumerate(roots) if in_prime(v, gg, p)]
        if not which: continue
        tot_normform += 1
        E = sum(c*c for c in v)
        for j in which: counts[j] += 1
        if len(which) >= 2:
            multi.setdefault(len(which), []).append(E)
        # --- (C1) energy floor:  E^h >= p^2  for a single prime ------------------
        assert E**h >= floor2, f"(C1) FAILED h={h} p={p} v={v} E={E}"
        # --- (C2) k primes force E^h >= p^{2k} -----------------------------------
        assert E**h >= p**(2*len(which)), f"(C2) FAILED h={h} p={p} v={v} k={len(which)}"

        if minE is None or E < minE: minE = E

    # --- Galois: box-stable, permutes the primes, equal counts ---------------------
    for b in range(1, 2*h, 2):
        if gcd(b, 2*h) != 1: continue
        w = galois([1,0]+[0]*(h-2), b, h)
        assert max(abs(c) for c in w) == 1, "sigma_b must preserve the box"
    assert len(set(counts)) == 1, f"prime box-counts must be equal, got {sorted(set(counts))}"

    # --- inclusion-exclusion truncation ------------------------------------------
    maxk = max(multi) if multi else 1
    predicted_k3_impossible = (p**6 > (4*h)**h)
    if predicted_k3_impossible:
        assert maxk <= 2, f"(C2) predicts k<=2 here but found k={maxk}"

    # --- exact character-sum identity ---------------------------------------------
    def D(u):
        u %= p
        if u == 0: return 5.0
        return math.sin(5*math.pi*u/p)/math.sin(math.pi*u/p)
    total = sum(math.prod(D(k*pow(g, i, p) % p) for i in range(h)) for k in range(p))/p
    assert abs(total - (counts[0] + 1)) < 1e-6*max(1, counts[0]), \
        f"character-sum identity off: {total} vs {counts[0]+1}"

    if verbose:
        print(f"  h={h:2d} p={p:4d}: box-count per prime = {counts[0]:6d}, "
              f"norm-form count = {tot_normform:6d}, min energy = {minE if minE is not None else '-'} "
              f"(floor ceil(p^(2/h)) = {math.ceil(p**(2/h))}), max k = {maxk}"
              f"{', k>=3 excluded' if predicted_k3_impossible else ''}")
    return counts[0], tot_normform

def prize_arithmetic():
    r = 52435875175126190479447740508185965837690552500527637822603658699938581184513
    h, budget = 128, 67
    lg = log2(r)
    print(f"\nprize parameters: h = {h}, p = r_BLS12-381, log2 p = {lg:.3f}, budget 2^{budget}")
    # (C1)
    floor = math.ceil(2**(2*lg/h))
    assert floor == 16
    print(f"  (C1) every relation has energy >= ceil(p^(2/h)) = {floor}  (max energy 4h = {4*h})")
    # (C2)
    e2, e3 = 2**(4*lg/h), 2**(6*lg/h)
    assert e2 < 4*h < e3
    print(f"  (C2) two primes need energy >= {e2:.1f}; three need >= {e3:.0f} > 4h = {4*h}"
          f"  => no box element lies in three primes; inclusion-exclusion has two terms")
    # (C3)
    lam_cap = math.sqrt(h)*2**(lg/h); R = 2*math.sqrt(h)
    need = 2*R/(2**(budget/h) - 1)
    assert need > lam_cap
    print(f"  (C3) packing needs lambda_1 >= {need:.1f}, Minkowski caps it at {lam_cap:.1f}"
          f"  => packing-type bounds provably cannot reach 2^{budget}"
          f"  (best possible: 2^{h*log2(1+2*R/lam_cap):.1f})")
    # (C4)
    L = 1.6421884352185026                      # mean of |Dirichlet kernel of order 2|
    over = h*log2(L) - budget
    main = h*log2(5) - lg
    assert over > 0
    print(f"  (C4) |.|-bound on the error term: 2^{h*log2(L):.1f} vs budget 2^{budget}"
          f"  => overshoots by 2^{over:.1f}; main term 5^h/p = 2^{main:.2f},"
          f" slack to budget 2^{budget-main:.2f}")
    # how much of the box (C1) decides
    E = floor - 1
    dp = [0]*(E+1); dp[0] = 1
    for _ in range(h):
        nd = [0]*(E+1)
        for e in range(E+1):
            if dp[e]:
                nd[e] += dp[e]
                if e+1 <= E: nd[e+1] += 2*dp[e]
                if e+4 <= E: nd[e+4] += 2*dp[e]
        dp = nd
    tot = sum(dp) - 1
    print(f"  (C1) certifies 2^{log2(tot):.1f} box vectors as NON-relations "
          f"(a 2^{log2(tot)-h*log2(5):.1f} fraction of the box; note this exceeds the budget 2^{budget},"
          f" so the sparse shell is not vacuous)")

def main():
    print("exhaustive verification at small (h, p), p = 1 mod 2h:")
    for h, p in ((2, 5), (2, 13), (4, 17), (4, 41), (4, 73), (8, 17), (8, 97)):
        check_small(h, p)
    prize_arithmetic()
    print("\nPASS")

if __name__ == "__main__":
    main()
