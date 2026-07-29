"""R34 — spins, frustration and molecules: the arithmetic behind ROUTES.md R34.

Three checks, all closed-form (no sampling):

  1. d0(q) <= 2q for all q, with equality iff q is a power of two — and the prize
     (q = 4096) sits AT the equality.
  2. The half-block is a MAXIMAL RADICAL: D/2 = q is exactly one below the
     unconditional move-side floor q+1 (Defect.card_sdiff_add_card_sdiff_ge).
     And the "bond" is maximally delocalised: C(D, D/2)/2 resonance structures.
  3. Bond-energy additivity FAILS on both terms.  f(t) = S(t) - E with
     E = q*log2(p) size-independent and S(t) = log2[C(mbar,t) C(n-mbar,t)]
     strictly subadditive per bond.  Validated against the banked f(2049).

Binomials via lgamma (exact comb() is too slow at n = 2^20).
"""
from math import lgamma, log, log2, comb

L2 = log(2)
n, k, j = 2**20, 2**19, 520192
q = n - k - j                 # 4096
mbar = k + q                  # 528384
LOGP = 256.0                  # log2 |F|


def d0(qq: int) -> int:
    s = 0
    while 2**s < qq + 1:
        s += 1
    return 2**s


def lc(a: int, b: int) -> float:
    """log2 C(a, b) via lgamma."""
    return (lgamma(a + 1) - lgamma(b + 1) - lgamma(a - b + 1)) / L2


def S(t: int) -> float:
    return lc(mbar, t) + lc(n - mbar, t)


D = d0(q)
print(f"n={n} k={k} j={j} q={q} mbar={mbar} D=d0(q)={D}")

# --- 1. the inequality and where the prize sits -------------------------------
assert all(d0(x) <= 2 * x for x in range(1, 100_001)), "d0 <= 2q failed"
eq = [x for x in range(1, 100_001) if d0(x) == 2 * x]
assert all((x & (x - 1)) == 0 for x in eq), "equality set is not the powers of two"
print(f"\n[1] d0(q) <= 2q for all q <= 1e5; equality set = powers of two ({len(eq)} of them)")
print(f"    prize: d0({q}) = {D}, 2q = {2*q}  ->  EQUALITY = {D == 2*q}")

# --- 2. maximal radical, and total resonance ----------------------------------
floor_side = q + 1            # Defect: |M sdiff M'| >= 2q+2  =>  each side >= q+1
print(f"\n[2] half-block D/2 = {D//2};  unconditional move-side floor q+1 = {floor_side}")
print(f"    deficit = {floor_side - D//2}   <-- the entire margin")
resonance = lc(D, D // 2) - 1.0
print(f"    balanced bipartitions of a block: C({D},{D//2})/2 = 2^{resonance:.1f}")
print("    every one gives two halves with exactly opposite band syndromes")
print("    -> no canonical bond; resonance is total")

# --- 3. free energy over block multiples --------------------------------------
E = q * LOGP
print(f"\n[3] E = q*log2 p = {E:.0f} bits, for EVERY k-block move (size-independent)")
print(f"    {'k':>4} {'t':>8} {'S (bits)':>12} {'f = S-E':>13} {'f/k':>13} {'S/k':>11}")
for kk in (1, 2, 4, 8, 16, 32):
    t = kk * D
    s = S(t)
    print(f"    {kk:>4} {t:>8} {s:>12.1f} {s-E:>13.1f} {(s-E)/kk:>13.1f} {s/kk:>11.1f}")

# validation against the banked number
f2049 = S(2049) - E
print(f"\n    validation: f(2049) = {f2049:.1f}   (banked: -1009908)")
assert abs(f2049 + 1_009_908) < 1.0

best = max(((S(t) - E), t) for t in range(1, n - mbar, 512))
print(f"    max_t f(t) = {best[0]:.2f} bits at t = {best[1]}"
      "   <- crystal's narrowest margin, block-move bookkeeping")
print("    (NOT the anchored annealed -56.49, which uses C(n,t)C(n-t,t))")

# --- 4. the SK sanity check ---------------------------------------------------
B = n // D
print(f"\n[4] B = n/d0 = {B};  triangles in K_B = {comb(B,3)}")
print("    'complete-graph-shaped' is MAXIMAL odd-cycle content — SK's own topology")
