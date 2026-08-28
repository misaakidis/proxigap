# THE PRIZE — ROUND 646 (2026-08-28): THE j = 5 TEST — the mechanism is generic in the record: same invariance law, same norm-born eigenvector at the involution conductor, same birth chain; SAFETY(5) EXHAUSTIVE AT h ≤ 32 (all 17,688 collisions killed)

**Scripts:** `experiments/r646_census5.rs` (the complete `2^32` j = 5 census, 3.4 s),
`experiments/r646_j5.py` (all claims asserted). The round runs the prediction made in the
physics brainstorm (impurity/resonance picture): the sporadic mechanism should depend only
on the multiplier's degeneracy schedule, and `ord(5 mod 2^k) = 2^{k−2}` matches `3`'s — so
j = 5 should replicate the entire R643 structure. It does.

---

## 1. THE PREDICTION CONFIRMED [P + exhaustive]

- **Invariance law, verbatim:** for `Γ₅ = ⟨σ₅⟩`-invariant `g`, with `D₅(f) := σ₅(f) + f⁵`
  (the canonical `T⁵`-coordinate's pure part): **invariant + even ⟺ D₅-eigenvector** —
  exact at conductors 8 (31/63) and 16 (127/255), the same proof shape (`D₅(g) = g(1+g⁴)`;
  odd size ⟹ non-unit).
- **The norm, verbatim:** `q₅ = w·σ₅(w)`, support `{0,1,5,6} = {0} ∪ {1,5} ∪ {6}` (a
  ⟨5⟩-orbit union at the involution conductor 8), satisfies `D₅(q₅) = q₅` — an eigenvector
  with twist 0, born exactly where the mechanism says (`5² = 25 = 1 + 8·3`: involution at 8,
  ord doubling above — the same resonance schedule as 3).
- **The birth chain, verbatim:** j = 5 collisions: **0 at h = 8, 132 at h = 16, 17,688 at
  h = 32** (exhaustive `2^32` Gray sweep); minimal size `2j = 10` (as j = 3's was 6); the
  one-sided members at 32 are exactly the 132+132 pullbacks of the h = 16 census plus
  344+344 complete-sibling decorations — the recursion closes on the nose.

## 2. SAFETY(5) EXHAUSTIVE AT h ≤ 32

> ### Every one of the 132 (h = 16) and 17,688 (h = 32) j = 5 collisions is **killed mod 4** (`E/2 ∉ im Φ₅`, rows `D_s = x^s e₄ + x^{2s}e₃ + x^{3s}e₂ + x^{4s}f + x^{5s}` — R633's j-uniform form; `E` computed with the `x^h = −1` wraps). Zero failures.

The first complete verification of the second odd record at any conductor. With R638:
**safety holds exhaustively for both records j = 3, 5 on the full `2^32` space.**

## 3. What is DIFFERENT at j = 5 [measured — the next campaign's data]

The Boolean phase is much richer: 16,736 of 17,688 are both-proper (94% vs j = 3's 59%);
**odd sizes occur** (128 members at `|S| = 19` — j = 3's `|S| ≡ 2 (4)` law is a j = 3 fact);
both-odd children occur (1,024 at `(v_A, v_B) = (0,0)`); the depth-parity law `a+b` odd is
NOT universal (`(3,3)`, `(0,0)` present); affine ⟨5⟩-invariance is rare among both-proper.
The j = 5 sibling system has three-term components
(`e₅(A) + ζ'e₃(A)e₂(B) + ζ'²e₁(A)e₄(B)`, etc.), so its branch calculus is richer — the
classification is a rerun of R638–R645's program with the same tools, not new tools.

## 4. What this means

The mechanism (R643) passes its first out-of-sample test: nothing in the
birth–propagation–kill story was specific to 3 except the degeneracy schedule, and 5 shares
it. The conjecture this sharpens: **for every odd record j, the sporadic sector is born of
`ord(j mod 2^k)`-degeneracies via norm-type invariants `w·σ_j(w)`, and dies at the second
Witt digit by the same non-lifting principle.** (For j with a different 2-adic schedule —
e.g. `j ≡ ±1 mod 8`, where `ord` is smaller — the birth conductors shift accordingly; `7 ≡
−1 (mod 8)` is the next test and the first with a genuinely different schedule.)

## 5. Open, in order

1. `j = 7` — **CORRECTION (owned, next round):** the first push said "`ord(7 mod 2^k) = 2`
   at every level", which is false (`7 ≢ −1 mod 32`). Truth: `v₂(7²−1) = 4`, so `ord = 2`
   at BOTH 8 and 16, then `2^{k−3}`. The corrected prediction is sharper: at 8, `σ₇` is
   INVERSION and the norm degenerates to a monomial (`w·σ₇(w) = x⁻¹w²` — the cube germ);
   the genuine mixed norm `{0,1,7,8}` is born at conductor 16, one level above 3/5's, so
   the j = 7 norm-family's first both-proper collisions should appear only at `h = 64` —
   beyond the census. Falsifiable at h ≤ 32: the census should lack a norm-born sector.
2. The j = 5 classification campaign (the R638–R645 program rerun; the both-odd and
   odd-size sectors are new territory).
3. Unchanged from the synthesis: base constants as Fermat quotients; fixed-origin
   completeness; the web `ε(W)` law; the mod-3 face.
