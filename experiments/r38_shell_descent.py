"""R38 — attack orbit 11: is the band constraint self-similar down the tower?

VERDICT: the descent is EXACT (band width proved = floor(q/2^l)) and worth
EXACTLY ZERO bits (cost and budget are both descent-invariant, proved below).
It cannot be an induction, for three independent reasons of increasing depth:

  (1) NO CONTRACTION.  The deficit profile 9.4943 + l/2 INCREASES down the
      tower, so the "basis case" is the HARDEST rung, not the easiest.
  (2) CATEGORY CHANGE.  The descended object is a signed integer vector with
      ||c'||_inf <= 2^l, not a set pair.  The (512,2) label coincides with the
      banked task-#57 instance; the OBJECTS do not (2048 vs 1).
  (3) NO SHELL IS SEPARABLE.  The prize's annealed margin is 56.49 bits and ONE
      band row is worth log2 p = 256 bits, so every one of the 4096 rows is
      load-bearing; a deep-shell statement taken in ISOLATION is annealed-false.

Self-validates against 9.4943 / 14.9943 / 10.4943 / -56.49.
"""
from math import log2, lgamma, log

L2 = log(2)
v1 = 20
n = 2**v1
k_rs = 2**19
j = 520192
q = n - k_rs - j                 # 4096
mbar = k_rs + q
phi = n // 2
LOGP = 256.0
Lq = int(log2(q))                # 12
t_worst = min(mbar, n - mbar)    # QUANTIFIER: sup over move sides = 520192
def lc(a, b): return (lgamma(a+1) - lgamma(b+1) - lgamma(a-b+1)) / L2

print(f"n=2^{v1} q={q} phi={phi} log2p={LOGP:.0f} Lq={Lq} t_worst={t_worst}\n")

# =========================================================================== #
print("=== (a1) THE BAND WIDTH, PROVED (not hand-waved) ===")
print("  Band rows of index divisible by 2^l are {2^l r' : 1 <= r' <= q/2^l}.")
print("  2^l r' <= q  <=>  r' <= q/2^l  <=>  r' <= floor(q/2^l)  (r' an integer).")
print("  So the descended band at level n' = n/2^l is EXACTLY {1..floor(q/2^l)}:")
print("  NOT q/2^l, NOT ceil(q/2^l).  Verified exhaustively:")
bad = []
for qq in range(1, 400):
    for l in range(0, int(log2(qq)) + 1):
        lhs = sorted(r // 2**l for r in range(1, qq+1) if r % 2**l == 0)
        rhs = list(range(1, qq // 2**l + 1))
        if lhs != rhs: bad.append((qq, l))
print(f"    q < 400, all l <= floor(log2 q): {len(bad)} disagreements {bad[:3]}")
print(f"    at the prize: shell l band width = floor({q}/2^l):")
print("      " + ", ".join(f"l={l}:{q//2**l}" for l in (0, 1, 10, 11, 12)))
print(f"    -> shell 11 descends to (n', q') = ({n//2**11}, {q//2**11}), "
      f"shell 12 to ({n//2**12}, {q//2**12})")

# =========================================================================== #
print("\n=== (a2) THE DESCENT IS EXACT AND DEFICIT-INVARIANT ===")
print("  Level n, row 2^l r':  sum_A zeta^(2^l r' a) = sum over x in Z/n' of")
print("  c'(x) xi^(r' x)  with xi = zeta^(2^l) primitive n'-th, n' = n/2^l, and")
print("  c' = pushforward of 1_A - 1_B.  ||c'||_inf <= 2^l, ||c'||_1 <= 2t.")
def dyadicMult(qq, l):
    """PROVED count (#75): 2^l * #{odd u : 2^l u <= q} = 2^l * ceil(floor(q/2^l)/2)."""
    return 2**l * -(-(qq // 2**l) // 2)
print(f"\n  {'l':>3} {'cost@n':>9} {'budget@n':>10} {'deficit':>9} | "
      f"{'n_prime':>8} {'q_prime':>8} {'cost@n_pr':>10} {'budget@n_pr':>12}")
for l in range(0, Lq + 1):
    npr, qpr = n // 2**l, q // 2**l
    phipr = npr // 2
    M = dyadicMult(q, l)
    cost   = 1.0 + l/2.0 + 0.5*log2(t_worst)          # at level n, row 2^l
    budget = M * LOGP / phi
    # descended: E' <= 2^l * 2t, norm over phi(n') conjugates, budget M/2^l
    costpr   = 0.5*log2(2 * (2**l * 2*t_worst))
    budgetpr = (M / 2**l) * LOGP / phipr
    assert abs(cost - costpr) < 1e-9 and abs(budget - budgetpr) < 1e-9
    if l in (0, 1, 10, 11, 12):
        print(f"  {l:>3} {cost:>9.4f} {budget:>10.4f} {cost-budget:>9.4f} | "
              f"{npr:>8} {qpr:>8} {costpr:>10.4f} {budgetpr:>12.4f}")
print("  ALL 13 SHELLS: cost@n == cost@n', budget@n == budget@n' to 1e-9.")
print("  PROOF: cost' = (1/2)log2(2 * 2^l * 2t) = 1 + l/2 + (1/2)log2 t = cost, and")
print("  phi(n') = phi(n)/2^l while the budget exponent is M/2^l -- both divide by")
print("  2^l, so budget' = budget.  THE DESCENT BUYS EXACTLY 0.0000 BITS.")

# =========================================================================== #
print("\n=== (a3) NO CONTRACTION: the basis case is the HARDEST case ===")
defs = [1.0 + l/2.0 + 0.5*log2(t_worst) - dyadicMult(q, l)*LOGP/phi
        for l in range(0, Lq+1)]
print(f"  deficit profile: l=0 {defs[0]:.4f} ... l=11 {defs[11]:.4f} "
      f"l=12 {defs[12]:.4f}")
print(f"  max = {max(defs):.4f} at l = {defs.index(max(defs))};  "
      f"min = {min(defs):.4f} at l = {defs.index(min(defs))}")
print("  An induction needs its STEP easier than its whole.  Here the deficit")
print("  INCREASES down the tower, so the innermost (basis) rungs are the")
print("  hardest.  A tower whose basis is its hardest case does not bottom out.")
print(f"  RESIDUAL WALL if every deep shell closed by other means: "
      f"{defs[0]:.4f} bits at l = 0")
print(f"  => the ENTIRE dyadic apparatus is worth {max(defs)-defs[0]:.4f} bits "
      f"(cf. R36's <= 6).")

# =========================================================================== #
print("\n=== (a4) CATEGORY CHANGE: (512,2) the label is not (512,2) the object ===")
print(f"  shell 11 descends to n'={n//2**11}, q'={q//2**11}: the SAME LABEL as the")
print(f"  banked task-#57 minimal-deficit instance -- but ||c'||_inf <= 2^11 = "
      f"{2**11}, whereas a set-pair instance has ||c||_inf = 1.")
print(f"  The l/2 = 5.5 bits between them IS that difference.  #57 is the")
print(f"  ||c||_inf = 1 CORNER of the descended problem, not the basis case.")

# =========================================================================== #
print("\n=== (b) EXACT SMALL-SCALE METHODS: closes char 0 (never open), not char p ===")
npr12 = n // 2**12
print(f"  q'=1 at n'={npr12}: sum_x c'(x) xi^x = 0 with xi^(x+{npr12//2}) = -xi^x")
print(f"  => sum_(x<{npr12//2}) (c'(x) - c'(x+{npr12//2})) xi^x = 0, and those")
print(f"  {npr12//2} = phi({npr12}) powers are a Z-BASIS of Z[xi], so")
print(f"        c'(x) = c'(x + {npr12//2})  for all x.   EXACT, one line.")
print("  Lam-Leung degenerates to precisely this.  BUT: this is CHAR 0, which")
print("  Crystal.lean already proves at every scale.  Mod p the powers are NOT")
print("  independent -- that is the entire problem -- so the classification")
print("  transfers nothing.  THE HOPE IS KILLED ON A CATEGORY POINT.")
print("\n  And it is not a finite check either:")
for l in (11, 12):
    npr = n // 2**l
    print(f"    shell {l}: candidate box (2*2^{l}+1)^{npr} = 2^"
          f"{npr*log2(2*2**l+1):.0f}  -- not finite in any usable sense")

# =========================================================================== #
print("\n=== (b2) THE DEEP SHELLS ARE NOT SEPARABLE: one row is worth 256 bits ===")
annealed = -56.49          # banked annealed(520192), bits
print(f"  banked annealed margin at the prize radius: {annealed:+.2f} bits")
print(f"  one band row contributes log2 p = {LOGP:.0f} bits of constraint")
print(f"  {LOGP:.0f} > |{annealed}| = {abs(annealed):.2f}  ->  DROPPING EVEN ONE OF THE")
print(f"  4096 BAND ROWS FLIPS THE ANNEALED COUNT POSITIVE.  Every row is")
print(f"  load-bearing; no shell is dispensable and no shell is sufficient.")
print(f"\n  {'orbit l':>8} {'#rows (v2 = l)':>15} {'constraint bits':>16} {'share':>8}")
tot = 0
for l in range(0, Lq+1):
    c = sum(1 for r in range(1, q+1) if (r >> l) & 1 == 1 and r % 2**l == 0)
    tot += c
    if l in (0, 1, 10, 11, 12):
        print(f"  {l:>8} {c:>15} {c*LOGP:>16.0f} {c/q:>8.5f}")
assert tot == q
print(f"  (total {tot} = q)   orbit 12 is 1 row = {LOGP:.0f} bits = "
      f"{1/q:.5%} of the constraint budget:")
print(f"  it can be at most {1/q:.5%} of the theorem, and it cannot be dropped.")

# =========================================================================== #
print("\n=== (c) SINGLETON STRUCTURE: it has already paid, and only once ===")
for l in (10, 11, 12):
    npr = n // 2**l
    nodd = -(-(q // 2**l) // 2)
    M = dyadicMult(q, l)
    stab = sum(1 for u in range(1, 2*npr, 2) if u % npr == 1) if npr <= 4096 else None
    print(f"  l={l:>2}: band rows at this orbit = {nodd}; M(l) = {M} = "
          f"{'q  (DOUBLED)' if M == q else 'q/2'}; conjugates of x_(2^l) = phi({npr}) = {npr//2}")
print("  The doubling needs 2^l * 1 > q/2, i.e. 2^l > q/2, i.e. l > log2 q - 1:")
print("  ONLY l = floor(log2 q), and ONLY when q is an exact power of two.")
print("  EXACTLY ONE SHELL CAN EVER GAIN, AND IT ALREADY DID (R37, +1 bit at l=12).")
print("  The 'larger symmetry' fixing x_2048 is Gal(Q(zeta_n)/Q(zeta_512)), of")
print("  order 2048 and index 256 -- which IS the descent, restated.  No new tool.")

# =========================================================================== #
print("\n=== CROSS-VALIDATION ===")
for name, got, want in [("l=0 deficit  (R36/R37 9.4943)", defs[0], 9.4943),
                        ("l=11 deficit (R37 14.9943)",     defs[11], 14.9943),
                        ("l=0 cost     (R22.1 10.4943)",   1+0.5*log2(t_worst), 10.4943),
                        ("l=12 deficit (R37 14.4943)",     defs[12], 14.4943)]:
    print(f"  {name:<34} {got:>9.4f}  vs {want:>9.4f}  "
          f"{'OK' if abs(got-want) < 5e-4 else 'MISMATCH'}")
    assert abs(got - want) < 5e-4
