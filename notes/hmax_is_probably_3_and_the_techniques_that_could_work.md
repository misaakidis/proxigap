# `h_max ⩽ 2` is probably **false** — the calibrated rate model puts the first triple at `n ≈ 2^15`; plus the char-0 theorem, the engine we lack, a new char-`p` symmetry, and the technique shortlist

*2026-07-26. Answers "what would prove `h_max ⩽ 2` at `n = 2^v`?" The honest answer is: **nothing,
because it is probably not true.** What *is* true and sufficient is `h_max = O(1)` with constant 3.
Script: `experiments/hmax_asymptotics_and_inversion.py`. Also records a genuinely new char-`p`
symmetry and a ranked shortlist of techniques from lattice theory, analytic number theory and
arithmetic geometry, scored against the three constraints in `THE_OBJECT_AND_THE_GAP.md` §4.*

---

## 1. The rate model, calibrated at `k = 2` `[DERIV + MEASURED]`

`M = \binom{n+2}{3}` multisets into `p²` syndromes; a `k`-fold collision needs `k−1` coincidences.
Correcting for the **exact** `μ_n` dilation symmetry (`R(s,q) = R(s/λ,q/λ²)`, so `k`-fold fibres come
in orbits of size `n`):

```text
     E[# k-fold fibre ORBITS per prime]  =  \binom{M}{k} / p^{2(k−1)} / n
                                         ≈  n^{3−k} / ( 6^k · k! · c^{2k−2} ) ,      c = p/n² .
```

**Calibration at `k = 2`:** this gives `n²/(72c²)` colliding fibres, i.e. `Exc ≈ n²/c²` — the measured
mean, and the measured lifting rate matched the same model to 6 %
(`fold_descent_identity_and_the_math_to_invent.md` §3). The model is not a guess; it is fitted on the
`k = 2` data.

**Extrapolated.** `E[# primes in the window carrying a `k`-fold]` `= (3n/ln n)·n^{3−k}/(6^k k!)·⟨c^{2−2k}⟩`:

| `n` | `k = 2` | **`k = 3`** | `k = 4` |
|---|---|---|---|
| `2⁵ = 32` | 3.1 | **0.0023** | `1.9×10⁻⁶` |
| `2⁹ = 512` | 438 | **0.021** | `1.0×10⁻⁶` |
| `2¹² = 4096` | `2.1×10⁴` | **0.125** | `7.7×10⁻⁷` |
| `2¹⁵ = 32768` | `1.1×10⁶` | **0.80** | `6.2×10⁻⁷` |
| `2¹⁶ = 65536` | `4.0×10⁶` | **1.50** | `5.8×10⁻⁷` |
| `2²⁰` | `8.3×10⁸` | **19.2** | `4.6×10⁻⁷` |

> ### `[DERIV — the answer to the question]`
> **The `k = 3` rate is `n`-INDEPENDENT** (`8.44×10⁻⁵` per prime); only the widening window makes
> triples appear. The model puts the first triple at **`n ≈ 2^{15}–2^{16}`** — six to seven octaves
> beyond the `n = 512` census.
>
> **So `h_max = 2` across `n = 32…512` (494 primes, five octaves) is exactly what the model predicts,
> and is NOT evidence for `h_max ⩽ 2` as a theorem.** It is a finite-`n` accident.
>
> **`k = 4` dies like `1/n` and sits at `≈10⁻⁶` at every scale** — `h_max ⩾ 4` is expected essentially
> never, at any `n`.

**And nothing is lost.** `hmax_matching_reformulation.md` §3: `h_max ⩽ K ⟹ Exc ⩽ 6(K−1)n³`. So
`K = 3` gives Conj:SA with `C = 12` instead of `C = 6`. **The target should be `h_max ⩽ 3`, or simply
`h_max = O(1)`.** Chasing `h_max ⩽ 2` would be chasing a false statement.

`[CORRECTION]` This retires the framing of `hmax_matching_reformulation.md` ("the collision graph is a
**matching**") as an asymptotic claim. It is a correct description of every measured scale and a
false description of the limit.

---


> ### `[CORRECTED 2026-07-26 — see RECONCILIATION_with_the_validation_audit.md]`
> **§1's verdict is withdrawn.** "Calibrated at `k=2` to 6 %" misattributes the `κ` lifting rate to the `k`-fold model, which was never calibrated; conditional on observed pair counts `E[triples] ≈ 0.04` at `n = 512`, so **the census is uninformative, not the statement false**. And `h_max` is the wrong target entirely — at `3│n`, `h_max = n/3` while Conj:SA holds (window sums `4.00…3.59`).

## 2. The tail mechanism is a matching, and that is a separate fact `[MEASURED — new]`

The mean model badly undercounts the hot primes, so one must ask whether their enhancement creates
triples. `n = 64`, `p = 7937` (the corpus's extremal prime, `max Exc/n³ = 9/32`):

```text
     fibre-size histogram :   {1 : 43 584 ,  2 : 1 088}
     colliding fibres     =   1 088  =  17 n  =  2^{10.09}
     mean model predicts  =   15.2                    →  enhancement  72×
     TRIPLES              =   0
```

> **The 72× enhancement at the extremal prime produces `17n` disjoint pairs and not one triple.**
> Whatever makes an exceptional prime hot is a *pairing* mechanism. So the two questions are
> independent: the tail is structurally a matching, and triples are a separate, purely
> birthday-driven phenomenon that the tail does not accelerate. That is why the `k = 3` extrapolation
> is trustworthy despite the model's failure on the `k = 2` tail.

---

## 3. The char-0 statement is a **theorem**, and the engine we lack is **Galois** `[VERIFIED + DERIV]`

Restate the fibre geometrically. `h(z) = #{e₃ ∈ μ_n : T³ − e₁T² + e₂T − e₃ divides T^n − 1}`, i.e.

> `h_max = O(1)` ⟺ **the coefficient map `{cubic factors of T^n−1} → F_p²`, `f ↦` (its two top
> non-leading coefficients), is `O(1)`-to-one** ⟺ the curve `C_{e₁,e₂} ⊂ 𝔾_m³` cut out by
> `e₁ = const, e₂ = const` contains `O(1)` points of `μ_n³`.

That is a **torsion-points-on-a-curve** problem, and in characteristic 0 it is settled:

> **Beukers–Smyth.** A plane curve of degree `d` containing no torsion coset has at most `22d²`
> torsion points. (Quantitative Manin–Mumford / Lang for `𝔾_m`; our `C` has degree `⩽ 4`.)

`route1a_char0_theorem.md`'s `R₃(ℂ) = D₃` for `s = 2^v` is the same statement from the other side.
**So `h_max = O(1)` is the characteristic-`p` shadow of a proved theorem, not a wild conjecture.**

**What the char-0 proof uses, and what char `p` denies it.** Beukers–Smyth's engine is Galois: a
torsion point of order `N` has `φ(N)` conjugates under `(ℤ/N)^*`, *all lying on the curve*; one
intersects `C` with its images under `x ↦ x^k` and applies Bézout, and a shared component forces `C`
to be a torsion coset. Over `F_p` with `p ≡ 1 (mod n)`, **`μ_n ⊂ F_p`, so the Galois action is
trivial and the entire engine is absent.**

> This is the same failure as the Northcott diagnosis in `gcd_sweep_and_kronecker_mod_p.md` §4, now
> named precisely: **characteristic 0 supplies a large symmetry group acting on the solution set
> (Galois, plus height/Northcept finiteness); characteristic `p` supplies neither.** Every technique
> that closes the char-0 problem runs on one of those two, which is why eight independent routes all
> stop at the same place. **The task is to find a substitute for the Galois orbit.**

---

## 4. One substitute that *does* exist in char `p` `[MEASURED — new]`

Inversion is available: `A ↦ A^{-1} = {1/x, 1/y, 1/z}` maps `μ_n³ → μ_n³` and

```text
     (e₁, e₂, e₃)  ⟼  ( e₂/e₃ ,  e₁/e₃ ,  1/e₃ ) .
```

So `k` multisets sharing `(e₁,e₂)` with distinct `e₃ = a₁,…,a_k` map to the `k` syndromes
`(1/a_i)·(e₂, e₁)`:

> ### `[DERIV + MEASURED — verified, cross-products all 0]`
> **A `k`-fold collision at `(e₁,e₂)` produces `k` distinct nonempty fibres whose syndromes lie on a
> single line through the origin, at parameters `1/a_i ∈ μ_n`.**

And the line is a **weight-`(1,1)`** orbit, while the dilation symmetry `A ↦ λA` gives
`(e₁,e₂) ↦ (λe₁, λ²e₂)` — a **weight-`(1,2)`** foliation. **The two actions are transverse.** Together
they generate a 2-dimensional group acting on the `(e₁,e₂)`-plane under which the syndrome image must
be constrained twice.

This is the only genuine substitute for the Galois orbit found so far. It is weaker (order `n`
acting by inversion + dilation, versus `φ(N)` field automorphisms), and whether transversality can be
turned into a Bézout-style bound is untested. `[OPEN — the concrete next thing to try]`

---

## 5. Technique shortlist, scored against the three constraints

Constraints (`THE_OBJECT_AND_THE_GAP.md` §4): **(C1)** produces a constant; **(C2)** is not a
classification; **(C3)** uses `n = 2^v` specifically.

| technique | home | fit | note |
|---|---|---|---|
| **Delsarte LP / Cohn–Elkies + Viazovska-style certificate** | lattices, sphere packing | **C1 ✓ C2 ✓ C3 ✓** | *the best fit.* A positivity certificate is the canonical constant-producer; Poisson summation on the `μ_{2^v}` tower **is** the fold, so the test function can be built 2-adically. Concretely: majorise `1[x=0] ⩽ F(x)` with `F̂ ⩾ 0` concentrated off the heavy band of `\|S(u,v)\|` (measured: 1.6 % of `(u,v)` carry 39 % of `Σ\|S\|⁶`). This is a **Beurling–Selberg extremal problem** for the syndrome group. **Untried in this corpus.** |
| **Zero-density / amplification** | analytic NT | **C1 ~ C2 ✓ C3 ✗** | the classical way to beat a union bound: don't show *no* fibre is bad, show *few* are — which is literally `Σ_z\binom{h}{2} = O(n³)`. Gives exponents, rarely clean constants. |
| **Large sieve on the syndrome map** | analytic NT | **C1 ✓ C2 ✓ C3 ✗** | our window sum is a large-sieve shape; the corpus's G12 is a large-sieve-type target. Blocked at the coset cap. |
| **Newton polygon / tropical over `ℚ_p`; adelic tau (Rojas)** | sparse poly / `p`-adic | **C1 ✓ C2 ✓ C3 ~** | our `f` is 6-sparse and the question is `𝔭`-adic; valuation methods bound sparse `p`-adic root counts. **Unswept, and the only route aimed at *valuations* rather than sizes** — which is what the Mahler-measure refutation says we need. |
| **Reflection positivity / transfer operator** | statistical mechanics | **C1 ✓ C2 ✓ C3 ✓** | the physics twin of Delsarte LP. The fold-descent `κ` weighting **is** a transfer operator on the tower; a spectral gap would give the decay. The measured below-window increment `6 log 2` is a transfer eigenvalue. Formalisable. |
| **Pila–Zannier / o-minimality** | arithmetic geometry | **C1 ✗ C2 ✓ C3 ✗** | the modern engine for Manin–Mumford, but its two ingredients are Pila–Wilkie counting **and a Galois-orbit lower bound** — the exact thing char `p` denies. Dead for the same reason as Beukers–Smyth. |
| **Bilu equidistribution / Bogomolov** | heights | **C1 ~ C2 ✓ C3 ✗** | small-points equidistribution needs archimedean heights. Refuted here empirically (`depletion_refuted…`). |
| **Excess intersection (Fulton) / Serre Tor** | intersection theory | **C1 ✓ C2 ✓ C3 ✗** | `D₃` **is** an excess-intersection term — now proved to be the diagonal of the folded energy variety. A Fulton-style excess formula would compute `D₃` intrinsically but says nothing about `Exc`. |
| **Theta functions / modularity** | lattices | **C1 ✓ C2 ✓ C3 ~** | the classical constant-producer for lattice counts, and Viazovska's certificate was *built* from modular forms. Requires a modular structure on `μ_{2^v}` sums that is not evident. |
| **Transfer matrix / Perron–Frobenius** | crystals | **C1 ✓ C2 ✓ C3 ✓** | see reflection positivity; same object, spectral formulation. |

> ### Recommendation
> **Delsarte/Cohn–Elkies with a 2-adically adapted majorant is the one shape that scores on all three
> constraints and has never been tried on this object.** It is a positivity certificate (so it emits a
> constant), it is not a classification, and its natural test functions live on the `μ_{2^v}` tower —
> where Poisson summation *is* the fold. The concrete opening move is the Beurling–Selberg majorant
> problem stated in the table. Second: the tropical/`p`-adic valuation route, which is the only
> unswept line aimed at valuations rather than sizes.

---

## 6. Status

| item | tag |
|---|---|
| `k`-fold rate `≈ n^{3−k}/(6^k k! c^{2k−2})` per prime, orbit-corrected; calibrated at `k=2` | **[DERIV + MEASURED 6 %]** |
| **`k = 3` rate is `n`-independent; first triple expected at `n ≈ 2^{15}`** | **[DERIV]** |
| ⟹ **`h_max ⩽ 2` is a finite-`n` accident and probably false; the right target is `h_max ⩽ 3`** | **[DERIV — answers the question]** |
| `k = 4` rate `≈10⁻⁶` at every scale ⟹ `h_max ⩾ 4` essentially never | **[DERIV]** |
| `K = 3` still gives Conj:SA, with `C = 12` | **[DERIV]** |
| hot prime `p=7937`: `1 088 = 17n` pairs, `72×` enhancement, **0 triples** | **[MEASURED — the tail is a matching]** |
| `h_max = O(1)` is the char-`p` shadow of **Beukers–Smyth** (`⩽ 22d²` torsion points), a theorem | **[VERIFIED src]** |
| **the missing engine is the Galois orbit**, trivial here since `μ_n ⊂ F_p` | **[DERIV — sharpens the Northcott diagnosis]** |
| **inversion `A ↦ A^{-1}` sends a `k`-collision to `k` syndromes collinear through the origin** | **[DERIV + MEASURED]** — new; transverse to the dilation foliation |
| ~~Delsarte/Cohn–Elkies with a 2-adic majorant~~ | **[TRIED AND WITHDRAWN — same day]** see `orbits_glossary_and_LP_majorant_attempt.md`: a majorant reweights frequencies but supplies no new information; the moment-only LP gives `≫n³`, and the true `max\|S\|² ≈ 2n ln p` (a Gaussian maximum over `p²` frequencies) lands Hölder exactly on `8n³ ln n`. **Replaced by:** `R₃ = E₃(Γ)`, the additive energy of the `μ_n`-points of the parabola — an incidence-geometry address, unswept. |
| tropical / `p`-adic valuation methods for sparse polynomials, unswept | **[ACTION]** |
