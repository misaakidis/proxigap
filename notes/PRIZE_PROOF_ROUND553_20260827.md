# PRIZE ROUND 553 — ***CORRECTION: the weight floor is FALSE as stated*** — the ambiguous ternary encodings include the **circular/Prouhet family**; the corrected classification (Parseval small support, the ⟨3⟩-Moore dichotomy, char-3 Frobenius freeness); Sierpiński → Hilbert placed

**2026-08-27. Horizon route, symbolic; targeting orbit incompressibility.** Chasing the user's
Sierpiński signal through the digit stream led to the ideal side — and to a **counterexample**
refuting B154(iii)/B155(iv) as stated. The correction does not touch any `[P]` item (the machine,
the recurrences, the kills all stand — the floor was marked conjectural), but it replaces the
target with the right one, and the corrected classification is sharper than the false conjecture
was. Checks: scratchpad `r553_checks.py` (all pass).

---

## 1. ***The counterexample*** `[P — verified]`

> ### `x = (1−ζ)(1+ζ²) = 1 − ζ + ζ² − ζ³`: **ternary, weight 4, σ₃-ambiguous, non-torsion.**

`(x) = 𝔮³` (`v(1−ζ) = 1`, `v(1+ζ²) = v(1−ζ^{2+h}) = 2`; `|N(x)| = 8` ✓), and `σ₃` fixes `𝔮`, so
`(σ₃x) = 𝔮³ = (x)` — **`𝔮`-power ideals with equal valuation are equal** — hence `σ₃(x)/x` is a
unit, trivially and for *every* pure-`𝔮` ternary vector. The configuration
`V = \{0, 2, 1+h, 3+h\}` is pair-free and **not** affine (`3V ≠ V + a` — difference multisets
`\{2,2,13,15,15,15\}` vs `\{6,6,7,13,13,13\}` at `n = 32`). So weight-≥4 non-torsion ambiguous
encodings exist: **B154(iii)'s weight floor and B155(iv)'s incompressibility, as stated, are
refuted.** The `j = 3` and general odd-`j` residues re-open into the corrected form below; every
`[P]` item of B153–B155 is unaffected.

## 2. What the counterexamples are: the **circular / Prouhet family**

The counterexample is a product from the `(1−ζ^c)` family that happens to be ternary. Expanding
`∏_i(1 − ζ^{c_i})` gives the `±1`-weighted subset-sum vector — **Prouhet–Thue–Morse structure**:
these are the fold tower's own kernel configurations (R431's *Prouhet rigidity* family, the
iterated-difference sets). So the ambiguous world contains **two torsion families, one per
tower**: the `⟨3⟩`-affine one (monomial twist — mass ≤ 3, B153(iii)) and the `⟨2⟩`-circular one
(pure-`𝔮` ternary products — any weight). *"Sporadics = torsion" survives, with torsion meaning
both towers.*

## 3. The corrected classification `[P as marked]`

Let `x` be ternary of weight `m` with `(x)` σ₃-ambiguous, so `(x) = 𝔟·𝔮^e` (`𝔟` odd, from
`ℤ[\sqrt{−2}]` — B153(iv)). Then:

- **(a) Small support** `[P]`: every odd prime `p ∣ N(𝔟)` satisfies **`p ≤ m`.** (Ideal norms give
  `p^d ∣ N(x)` with `d = φ(n)/2`; Parseval is exact — `Σ_σ|σx|² = φ(n)·m`, verified — and AM-GM
  gives `|N(x)| ≤ m^d`. This is R534's banked move, reused.)
- **(b) The ⟨3⟩-Moore dichotomy** `[P structure]`: if `3 ∉ ⟨p⟩ ⊆ (ℤ/n)^×`, then `𝔭 ∣ x` forces the
  `m`-sparse reduction `x̄ ∈ 𝔽_p[X]` to vanish on the **full `⟨3⟩`-orbit of a primitive `n`-th
  root of unity — `n/4` distinct zeros against `m ≤ n/4` coefficients** (pair-free capacity!): the
  `⟨3⟩`-Moore matrix `(ω^{3^t c_l})` must be column-rank-deficient. Full rank — a per-prime,
  finite, exact question, equivalent to nonvanishing of char-`p` Gauss-type sums over `⟨3⟩` —
  **excludes `p` from the support.**
- **(c) The tower's own prime is free** `[P]`: for ternary `f`, `f(X)³ ≡ f(X³) \bmod 3`
  (coefficients are Frobenius-fixed; verified), so at `p = 3` — and any "3-covered" `p` with
  `3 ∈ ⟨p⟩` — the orbit conditions collapse to Frobenius conjugacy: **one** condition, not `n/4`.
  Ambiguity at the `⟨3⟩`-tower's own prime is cheap by design.
- **(d) The pure-`𝔮` branch is unconditionally ambiguous**: `σ₃` fixes `𝔮`, so every `𝔮`-power
  ternary vector qualifies — this **is** the circular family of §2.

> ### **Corrected target (incompressibility, right form).** Ambiguous ternary encodings = {affine-torsion (mass ≤ 3)} ∪ {circular/Prouhet (`𝔮`-power)} ∪ {small-`𝔟` parts: `p ≤ m`, and only `3`-covered or Moore-defective primes}. The odd-`j` residue closes iff **the machine's *specific* cofactors (`ε = e_1(πU) − e_2(U)`, the `R_A/R_B` data, the norm-difference identity `u_A − ζ_hu_B = N(s)`) cannot be realized by circular or small-`𝔟` sheets at the surviving masses** — a structured, finite-flavoured question per family, no longer an abstract unit question.

## 4. The Sierpiński → Hilbert dictionary (the user's signals placed)

- `ℤ[ζ]/𝔮^h ≅ 𝔽₂[w]/(w^h)` **as rings** (`2 ∈ 𝔮^h`): up to depth `h`, digit streams are honest
  `𝔽₂`-polynomials; the mod-2 digit stream of a ternary encoding is the **subset-zeta transform of
  its support** — the Sierpiński matrix `[bits(d) ⊆ bits(c)]` — and this transform is an
  **involution mod 2**: the first `h` digits recover the support exactly (signs live at depth
  `≥ h` — the different). *The encoding is digit-bijective: Hilbert-curve behaviour; B135's
  injectivity is its statement.*
- `σ₃` acts on digit streams as the **substitution automaton `w ↦ w + w² + w³`** — the cellular
  automaton; the ambiguity equation mod `𝔮^h` is `F(w+w²+w³) = E(w)F(w)` in `𝔽₂[w]/(w^h)`.
- The circular family is the **self-touching set of the Sierpiński curve** — the fold's
  self-similar kernel, where the curve's injectivity degenerates by design; and at a prime where
  the Moore ranks are full (the "TIV-free" behaviour), the odd support collapses and the curve is
  Hilbert — **"Sierpiński becomes Hilbert at a TIV-free prime"**, now a precise statement:
  ambiguity at `p` requires either the tower's own Frobenius (`3`-covered) or a Gauss-sum
  vanishing (a TIV-type event at `p`).

## 5. Fences

§1 is a proved refutation (pure symbol-work + verification). §3(a), (c), (d) are proved; (b)'s
*structure* is proved (the rank reduction), while full Moore rank per prime is the open finite
question — and only finitely many primes (`p ≤ m`, non-3-covered) ever need it. §3's
classification refines, and does not contradict, B153(iv)'s factorization. The `j = 3` residue
(`m ≡ 2 (4)`, `m ≥ 10`) and the general odd residue now read: **sheets circular / small-`𝔟`**,
against the machine's explicit cofactors — open. **The prize is not proved.**

## 6. Next

**(a)** Run the `j = 3` machine's norm-difference identity against **circular sheets**: a Prouhet
sheet's unit ratio is an explicit product of cyclotomic units, so `u_A − ζ_hu_B = N(s)` becomes an
explicit identity in cyclotomic units vs a relative norm — digit-analyzable; **(b)** the Moore
ranks for the finitely many small non-3-covered primes at conductor 256 (exact, per-prime);
**(c)** re-state the safety half's conditional form with the corrected classification.
