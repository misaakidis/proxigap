# HANDOFF — safety(3) in merge/ANF coordinates (R654–R660)

**2026-08-28, final state of the arc.** Read this before touching the rung-3 line.

## The object (R654 got this wrong; R655 corrected it)

The prize configuration at conductor `2h` is a **ternary vector of length `h`** in
`ℤ[ζ_{2h}] = ℤ[x]/(x^h+1)`. Pair-freeness is **spent** identifying it with its support, so the
support is an **arbitrary** `S ⊆ ℤ/h`. Mod 2 the signs vanish and the Boolean phase is
`e₃(S) = 0` in `R_h = 𝔽₂[x]/(x^h−1) = 𝔽₂[w]/(w^h)`. Banked counts **4 / 40 / 656** at `h = 8/16/32`.

## The complete reduction (verified)

1. **Merge / node injectivity.** `S = 2A ⊔ (2B+1)`; `ℤ[ζ_{2h}] = ℤ[ζ_h] ⊕ x·ℤ[ζ_h]` gives
   `e₃ = P₃ + xQ₃`, so `e₃ = 0 ⟺ P₃ = Q₃ = 0` (R593 §2's brackets). The merge itself is a perfect
   ANF digit interleave — injective — so **collisions are a window phenomenon only**.
2. **The mod-4 kill, closed form.** With `ε_s = 1−2δ_s`, `d = Σ_{s∈D}x^s`:
   `e₃(U) ≡ 0 (mod 4)` for some sign word `⟺` `Ψ(d) = F` for some `d ∈ V_S`, where
   **`Ψ(d) = σ₃(d) + e₁d² + e₂d`** is `𝔽₂`-linear and `F = (e₃(S)_ℤ/2) mod 2`.
3. **`safety(3) ⟺ F ∉ Ψ(V_S)` for every Boolean survivor.** Sufficient outright — no deeper layer.

## Proved, all conductors

- Boolean phase ⟹ `e₁(e₂+e₁²) = σ₃(e₁)` ⟹ `e₂+e₁²` is a **unit** ⟹ `|S| ≡ 1,2 (mod 4)`.
- **`ε` annihilates `Ψ(V_S)` entirely** (abstract form: `ε(Ψd) = ε(d)(1+ε(a)+ε(b))` and the relation
  forces `ε(a)+ε(b) = 1`). So **`ε(F) = 1` kills**. [R656/R658]
- `span ⊆ (w^ν)`, `ν = min_s v(e₂(S∖s))`, so **`v(F) < ν` kills**. [R657]
- Row digits `d₀ = 0`, `d₁`, `d₂` in closed form; the 3-digit prefix collapses to ≤ 2 values. [R657/R658]
- **The `(1+i)` descent**: `(1+i) ↔ w^{h/2}`, `π` = ANF-digit truncation, and multiplying the kill
  equation by `w^{h/2}` gives *the same equation one conductor down*, relation preserved. [R658]
- **Gaussian normal form**: on the fully `i`-invariant stratum `a' = 0`, `b' = c²`, `c = e₁(S̄)`, so
  `Ψ'(x^s) = x^s·e₁(S̄∖s)²`; and `b` being a **square** is exactly what decouples the `Q`-half. [R658]
- **The imaginary hyperplane** `I = (w^{h/2}) = ker(τ−1) = im(τ−1)`, `(τ−1)² = 0` (a dual number,
  not a field); `ε(I) = 0`; orbit origin-view `Σ_k x^{3k}F = ε(F)·w^{h−1}`, so the Gaussian
  sporadics contribute **exactly zero** from the origin. [R659]
- **Artin–Schreier kernel**: `L(q) = xσ₃(q)+γq` has `ker` = a level set of the multiplicative
  `ℒ₀ = σ₃(·)/·`, governed by `Fix(σ₃)` = span of `⟨3⟩`-orbit sums, `dim = 2log₂N − 1`.
  **Valuation dichotomy**: `v(γ) ≥ 1` ⟹ `L` injective ⟹ *no certificate can exist at that node*;
  `γ` a unit ⟹ socle `∈ ker` and `ε` annihilates the image. [R660]
- **`F = H + σ₃(e₁)`**, `H` = the carry of the Boolean-phase identity; measured `σ₃(e₁)`, `H`, `F`
  all outside the image ⟹ **`codim ≥ 2`**: no single functional can be the certificate. [R660]

## Coverage, and the exact residue

| certificate | h=8 | h=16 | h=32 |
|---|---|---|---|
| `ε` (origin, level 0) | 4 | 32 | 512 |
| depth `v(F) < ν` | 0 | 0 | 64 |
| real projection `π` (= the `(1+i)` descent) | 0 | 8 | 80 |
| **total** | **4/4** | **40/40** | **656/656** |

The third row is a **rank test**, not a closed-form certificate — that is the whole remaining gap.
Ladders built only from closed-form node tests (origin/depth over the `P/Q` tree) reach
`4/4, 38/40, 634/656`.

**The 22 that resist every closed-form certificate at `h = 32` are explicit:**

| mass | shape | count |
|---|---|---|
| 10 | coset of `4ℤ/32` ∪ pair at gap 16 | 4 |
| 18 | coset of `2ℤ/32` ∪ pair at gap 16 | 4 |
| 18 | coset of `2ℤ/32` ∪ pair at gap 8 or 24 (not `i`-invariant) | 8 |
| 26 | coset of `2ℤ/32` ∪ 10-element remainder | 6 |

At `h = 16` the two survivors are `(odd class) ∪ {u, u+8}` — R590's family with the pair at gap `h/2`.

## Routes marked CLOSED (do not redo)

- **The valuation descent invariant** `v(e₃) ≤ v(e₁)+v(e₂)` is **false** (292/1500 random ternary
  configurations violate it). The two-line induction off the bracket pair does not exist.
- **`g ↦ ε(c·g)` certificates** are vacuous — `ε` is a ring hom.
- **Any single functional** — ruled out by `codim ≥ 2` (R660 §3).
- **Any certificate at a node whose multiplier is a non-unit** — `L` is injective there (R660 §2).
- **Digit functionals `digit_j` alone** — on the residue `ν = 2` while `v(F) ≥ 2`.
- `digit_{h/2}` alone certifies only 4/40 and 8/656 — it does not annihilate the rows in general.

## The two remaining routes

1. **Close the family.** The residue is now an explicit family `(subgroup coset) ∪ (small remainder)`.
   Compute `F` and `Ψ(V_S)` symbolically in `(h, i, c, u, v)` using the flatness lemma
   (`e₃(coset) = [(q−1)(q−2)/6 mod 2]·x^{3c}·w^{h−2^i}`) and show `F ∉ span` for the family at every
   `h`. This closes the residue but not safety, because —
2. **Prove the classification.** *Every collision contains a subgroup coset* — measured 0/656
   exceptions at `h ≤ 32`, unproven. With it, route 1 becomes a complete proof of safety(3); it also
   closes R590's open converse `⊆`.

**Safety(3) is not proved. The prize is not proved.** The rung-3 gap is now one explicit family plus
one classification statement, which is a much smaller object than at the start of this arc — but it
is still open, and the higher records (`j = 5,7,9`, needing 1/2/3 digit blocks) are untouched by it.

## In-session corrections owned

R654's wrong ring (§§10–12, retracted in R655); the vacuous `ε(c·g)` scan (R657); the false descent
invariant (R657); the contested "horizon = Merkle root" convention (R659 §0 — the corpus is
inconsistent, so the level convention is now stated without the word); and a scratch-only
mislabeling of `w^k` as `Σ_{j⊇k}x^j` in a diagnostic print, which briefly suggested a new certificate
that was in fact the `(1+i)` descent again. No banked script was affected — all seven still pass.
