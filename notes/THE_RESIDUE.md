# The residue: every formulation we have established

*2026-07-21. Canonical statement of the one open problem, in all equivalent forms
discovered during the campaign, with status and provenance for each. Supersedes the
scattered statements in the individual attack notes. Companion to `CANON.md` (vocabulary)
and `NAME.md` (narrative).*

---

## 0. The statement, once

For `n = 2^v`, `p ≡ 1 (mod n)`, `μ_n ≤ 𝔽_p^×`, and `w = γn` with `γ` a constant:

> **(R)** `Λ_max(m,w) := max_z #{M ⊆ μ_n : |M| = m, E_w(M) = z} ≤ poly(n)`.

Everything below is a restatement of (R), a decomposition of it, or a boundary on it.

**External status of (R), established by reference audit 2026-07-21
(`audit_TR25-169.md`, against BCIKS = ECCC TR25-169 = ePrint 2025/2055).**

- **Our `Λ_max`-first framing is externally certified, not merely strategic.** Their Thm 1.9
  (unconditional, all RS codes) proves proximity gaps stop at the list-decoding radius.
  Contrapositive: *gaps beyond Johnson ⟹ list-size bounds beyond Johnson.* ⚠ **But this constrains
  the RADIUS, not the METHOD** — see Correction 20 (`yuan_zhu_syndrome_space.md`). Yuan–Zhu prove
  gaps to near-capacity for random linear/RS codes **without list decoding as the engine**, so MCA
  can be attacked directly without first proving (R★). Treating gaps as strictly downstream was a
  strategic choice justified by a misreading.
- **(R) is a *cousin* of the field authority's open conjecture, NOT a strengthening of it.**
  ⚠ *An earlier version of this bullet claimed "(R) implies BCIKS Conjecture 1.12 [THM]". That is
  **RETRACTED** — see `audit_TR25-169.md` Appendix A.0.* The elementary inequality
  `|E^{(+ℓ)}| ≥ C(|E|,ℓ)/max_z r_ℓ(z)` is correct, but the `max_z r_ℓ` in it is `Λ_max(ℓ, w=1)`
  (sum only), and by our own monotonicity theorem `Λ_max(m,1) ≥ Λ_max(m,γn)`, so a bound at
  `w = γn` gives **no** information at `w = 1`; moreover Conj 1.12 lives on subgroups of order
  `b ≤ 10 log q` while (R) lives on `μ_{2^v}` with `n ≈ √q` — **disjoint parameter ranges**. The
  two are the same pseudorandomness phenomenon read at different `w` (`A ≫ 1` vs `A ≪ 1`), which is
  why both can be true at once. Difficulty calibration by implication is therefore **withdrawn**.
  Glibichuk–Konyagin `|G|^{Ω(log ℓ)}` remains the record on Conj 1.12's own (support, `w=1`) turf.
- **Independent convergence on (R).** The third-party `rs-mca` campaign (P. Chojecki,
  LLM-driven, not peer-reviewed, ~2 months of work) states its **Conjecture 27.1 = (R)**, in our
  open window, as open. It converged on the same object, the same core, and the same barriers,
  and stopped in the same place. Its norm-relaxation ceiling is **exactly our banked `φ(n)`
  loss** — independently computed shortfalls of `2.2×10⁷` and `≈2.4×10⁷` bits at `n = 2^21`.
  `RS_disproof_v3` is **sound but not material**: it disproves the *no-slack, up-to-capacity*
  form, its own cap `g* ≈ H₂(ρ)/log₂|B|` is our saturation boundary, and at KoalaBear its floor
  is vacuous for every `γ > 0.0322` against our window `[0.0476, 0.125]` — **disjoint**, `1.48×`
  margin, short by a factor `6000` at the nearest point. Its construction is our `Λ₀` restated as
  a lower bound, already owned by `char0_general_mw.md` and `lambda0_growth.md`.
- **⚠ The unrestricted capacity conjecture is now FALSE — and our regime is the salvage.**
  Diamond–Gruen (ePrint 2025/2010, rev. 2026-02-13) disprove the BCIKS (J. ACM '23) capacity
  conjecture. Their counterexample families have **`ρ → 0`, `δ → 1`**, and they explicitly propose
  restricting the conjecture *"to families whose relative rates are bounded from below by a
  positive constant"* — i.e. **exactly our constant-rate setting**. Three reasons it does not
  touch (R): our `ρ` is constant (`1/2, 1/4, 1/8`); their proposed restriction *is* our regime;
  and their object is **ball coverage** (the proximity-gap side), whereas (R) is the **list-size**
  side, related by TR25-169 Thm 1.9 in the direction *gaps ⟹ list bounds*, so a gap failure does
  not imply a list failure. **Consequence: (R) is strictly STRONGER than their salvaged Conjecture 5.1.**
  Their amendment requires the relative shortfall `η` bounded below by a constant too, and
  `η = γ` — so it covers only the constant-`γ` end of our window, which by our monotonicity
  theorem is the *easy* end and follows from the `γ ≍ 1/log n` end they exclude. Their
  counterexample needs `k, h = o(√n)` (both `ρ` and `γ` at `o(n^{−1/2})`), and is **domain-blind**
  — it uses only the MDS property, an instance of MacWilliams blindness.
  `[VERIFIED at source: diamond_gruen_verified.md]`
- **Their positives stop at Johnson** (Thm 1.5's hypothesis is literally `γ ∈ (0, 1−√ρ)`); the
  improvement is in the exception *count*, never the radius. Nothing external currently reaches
  into the open window.

## 1. The parameter region

| region | status | source |
|---|---|---|
| `δ < 1 − √ρ` (Johnson) | **PROVED** | classical; our Plotkin argument **re-derives by a different route** the constant `(1−δ−ρ)/((1−δ)²−ρ)` — ⚠ it is **not** a sharpening, see below |
| ~~`γ ≳ 1/8` (one octave past Johnson)~~ | ⚠ **VACUOUS — do not count as coverage.** `ε = poly(n)` was **proved equivalent to the residue** (`eps_polynomial_attack.md`), so this row is conditional on the goal itself | Delsarte LP, certified dual, `2n−2` exactly, `n ≤ 1024` |
| `γ > √ρ − ρ` (Johnson) — **the true unconditional frontier**: `0.207` at `ρ=1/2`, `0.250` at `ρ=1/4` | **PROVED** | classical |
| `max(H/log₂p, H/(2log₂n)) ≲ γ ≲ 1/8` | **OPEN — this is the residue** | ⚠ **CORRECTED** — see below |
| `γ = o(1/log n)` (KKH strip) | **FALSE** | KKH; independently re-derived by our `Λ₀ = 2^{(H(ρ)/2)(1/γ)}` |

The open window is bounded on both sides by results we can derive from our own
classification, which is the strongest internal consistency check the campaign produced.

> **⚠ CORRECTION 17 (2026-07-21, `window_boundary_corrected.md`).** The low end had been quoted
> throughout as `1/log n`. There are **two** lower boundaries and the active one is the larger:
> **saturation** `γ ≥ H(μ)/log₂p` (set by the *field* size; below it `A > 1` and even the counting
> heuristic predicts a large `Λ_max`) and **condensate** `γ ≥ H(μ)/(2log₂n)` (set by the *domain*
> size; KKH). Saturation binds ⟺ `p < n²`. **[VERIFIED]** at `μ=1/2`: BabyBear/KoalaBear/M31
> (`p=2^31`) are **saturation-limited** for `n = 2^16…2^24` (`γ_sat = 0.0323` vs
> `γ_cond = 0.031…0.021`); Goldilocks (`p=2^64`) is **condensate-limited**. The window is widest at
> `p ≈ n²`, and both deployed families miss that optimum in opposite directions.
>
> **CORRECTION 18 (`window_both_ends.md`) — the HIGH end was also wrong.** The `γ ≳ 1/8` row above
> is **vacuous**. The true unconditional frontier is **Johnson, `γ > √ρ − ρ`** (`0.207` at `ρ=1/2`).
> So the honest open window at deployed parameters is `(0.032, 0.207)` — **width factor ≈ 6–8×,
> against the 2.5× the corpus had been claiming.** The open problem is roughly **three times
> wider** than stated, wrong in both directions.
>
> **Near-term milestone that follows:** the strip `γ ∈ (1/8, √ρ−ρ) ≈ (0.125, 0.207)` is
> unconditionally open and the corpus wrongly believed it covered. By monotonicity, an
> unconditional bound at *any* `γ` below `√ρ−ρ` would be the first crack in the Johnson threshold —
> a far more modest target than the residue at `γ ≈ 0.032`.

> **⚠ CORRECTION (2026-07-21) — the Plotkin "sharpening" is not one.** The Johnson row above
> previously claimed our Plotkin re-derivation *sharpens* the corpus constant from
> `(1−δ)/((1−δ)²−ρ)` to `(1−δ−ρ)/((1−δ)²−ρ)`. That comparison was made against the wrong Lean
> lemma. `Proxigap/Bracket.lean:88` `johnson_RS_listBound` **already proves** the numerator
> `(1 − (k−1)/n) − δ = 1 − δ − (k−1)/n`, i.e. the Plotkin numerator. The weaker `(1−δ)` numerator
> appears only in `ParameterCard.lean:59`, which deliberately trades it away for the clean rate
> `ρ = k/n`. `rem_extreme_value.md:1198–1200` flagged this exact risk ("I have not read the Lean
> source"); the check had not been done. The Plotkin argument also does **not** move the radius
> (withdrawn at `rem_extreme_value.md:1112–1115, 1161`). Deployed value: **0 bits** — see
> `security_bits_ledger.md` §3.1.

**The window collapses to a single threshold.** `Λ_max(m,w+1) ≤ Λ_max(m,w)` **[THM:** the
`(w+1)`-st power-sum constraint refines the fibres of the `w`-th, so fibres nest**]**.
Therefore proving (R) at the low endpoint `γ ≈ 1/log n` proves it at every larger `γ`, and the
Delsarte-LP region `γ ≳ 1/8` is the *weakest* point of the window, unextendable downward. (R)
is equivalent to the single statement `γ*(n,C) = O(1/log n)`. This gives **no** leverage on
uniformity in `m`, which remains the binding difficulty.

**Complement duality.** `m ↔ n−m` is a genuine fibrewise involution on `Λ_max`, via `z ↔ −z`
**[THM, from `p_j(μ_n) = 0` for `j ≤ w < n`; 15/15 exhaustive]**. Its fixed point is `m = n/2`,
which is where `N_sp` is measured to peak — the maximum sits at the self-dual point.

## 2. Equivalent formulations of (R)

Each is an exact reformulation; the equivalences are proved, not analogies.

**(R1) Fibre count.** As stated in §0. Equivalent to worst-case Reed–Solomon list size by
the locator correspondence `Λ_max(m) = max_z |E_w^{-1}(z)|` **[THM, Lean]**.

**(R2) Divisors in a flat.** `M ↦ σ_M` identifies `m`-subsets with monic degree-`m`
divisors of `X^n − 1`; sharing the top `w` symmetric functions means lying in a common
affine `(m−w)`-flat of coefficient space. So (R) = *how many monic degree-`m` divisors of
`X^n − 1` lie in a fixed `k`-flat*, `k = m − w`.

**(R3) Restricted sumset representation.** In power-sum coordinates the transition is
`(p_1,…,p_w) ↦ (p_1+x, …, p_w+x^w)`, so with `P = {(x,…,x^w) : x ∈ μ_n} ⊆ 𝔽_p^w`,
`G(z) = #{m-subsets of P summing to z}`. (R) = *bound the representation function of a
restricted sumset*. `P` is a **perfect Sidon set** (`B_2[1]`), verified exhaustively;
(R) is the `B_m[·]` question for `P`.

**(R4) Constant-weight code.** Each fibre is a binary constant-weight code: length `n`,
weight `m`, minimum distance `≥ 2(w+1)` **[THM: `|M \ M'| ≥ w+1` from the factorization
`f_M − f_M' = f_{M∩M'}(f_S − f_{S'})`]**. (R) = *bound the size of that code*.

**(R5) BCH low-weight codewords.** For differences: `δ = 1_M − 1_{M'}` is ternary,
balanced, and its mod-`p` DFT vanishes on `w+1` consecutive frequencies — i.e. a low-weight
codeword of the **split** `p`-ary BCH code with defining set `{g^0,…,g^w}`. (R) = *bound
the number of ternary near-minimum-weight codewords*. "Split" (roots in the base field,
since `n | p−1`) is the unusual feature: the classical literature is extension-field.

**(R6) Cyclotomic divisibility.** A sporadic collision requires the fixed degree-1 prime
`𝔭` to divide every syndrome `S_j(δ) = Σ_{i∈A} ζ^{ij} − Σ_{i∈B} ζ^{ij} ∈ ℤ[ζ_n]`,
`j = 1..w`, with `(S_1,…,S_w) ≠ 0` in char 0 **[THM]**. (R) = *how often one fixed prime
divides all `w` syndromes of a structured cyclotomic integer*.

**(R8) Half-window odd-frequency lift uniqueness.** The fold `a ↦ a²` is a *bijection*
`M ↔ (M², d)` with `d` the signed fibre-difference vector **[THM]**. Even power sums descend
verbatim (`p_{2j}(M) = p_j(M²)`); odd power sums become moments of `d` against **odd
frequencies on a half-window** of `ℤ/n`. In characteristic zero the lift is unique from the
`j=1` condition alone (`deg Φ_n = n/2` beats the half-window), recovering `Λ = Λ₀` **[THM,
matches the Lean char-0 theorem]**. Hence: *every mod-`p` sporadic is exactly a failure of
half-window odd-frequency lift uniqueness.* This is sharper than (R5) — split BCH, **odd**
defining set, half support — and is the most refined statement of the residue we have.
Caveat: the mod-`p` lift multiplicity is **measured to match the counting heuristic to within
a percent**, so whatever exploits (R8) will not be a counting argument.

**(R7) Subgroup point count.** For fixed small `m` the conditions cut an explicit variety;
at `m = 4` (after dilation, one root set to 1) it is the plane conic
`b² + bc + c² + b + c + 1 = 0`, and `N_sp = (T−6)/24` with `T` the number of
`μ_n × μ_n` points on it. (R) at fixed `m` = *points of a curve on a subgroup grid*.

## 3. The decomposition (what is proved, what is left)

**[THM, Lean at general `(m,w)`: `Proxigap/CharZeroGeneral.lean`]** Collisions in
characteristic zero are exactly `μ_{d_0}`-coset exchanges, `d_0` = least power of two
exceeding `w`. Hence

```
    Λ_max  =  Λ₀  +  gas ,        Λ₀ = C(n/d₀, m/d₀) ≤ 2^{1/γ}
```

with `Λ₀ = O(1)` at constant gap **[PROVED]**, and the **gas** = mod-`p` sporadic
collisions = the residue. At the distinguished fibre `z = 0`:

```
    G(0) = Λ₀ + Σ_orbits |O| .
```

**CORRECTION (2026-07-21).** This note previously asserted the stronger `G(0) = Λ₀ + n·N_sp`,
i.e. that sporadics always arrive in *complete* `μ_n`-orbits. That is **false for `m ≥ 6`**:
sporadic orbits can have nontrivial dilation stabiliser (orders 2, 4, 8 observed), so orbits
are short. Counterexample `n=64, m=6, p=193`: `(G−Λ₀)/n = 33.5`, not an integer. The relation
does hold at `m = 4`, where the `μ₂`-stable 4-sets are exactly the condensate. Any argument in
the corpus that assumed complete orbits at `m ≥ 6` must be re-checked.

So (R) reduces to: **bound `N_sp` (equivalently the gas) by `poly(n)`, uniformly in `m`.**

**SHARPENED (2026-07-21, `seed_size_at_the_maximum.md`).** The seed formula
`G(z) = Σ_{seeds S: p(S)=z} C(B−t(S), (m−|S|)/d₀)` **[THM, w-general]** discharges *every* stratum
with a full `μ_{d₀}`-block: a seed of size `s` admits `≤ C(n,s) = n^s` choices and `≤ Λ₀ = O(1)`
completions, so all strata `s < m` are polynomial whenever `s = O(1)`. The `s = m` stratum has
completion count exactly `1`. Hence:

> **(R) ⟺ `#{M : |M| = m, M contains no full μ_{d₀}-coset, E_w(M) = z} ≤ poly(n)`, uniformly.**

The gas is therefore not "the non-condensate" but precisely the **block-free stratum**. This is a
cleaner statement, not an easier one — block-free configurations are `99.7%` of all configurations
at the measured parameters, so no counting slack is gained. **[MEASURED]** the maximum is
nonetheless enriched in *small* seeds by up to `≈210×` (and is `100%` condensate at `m=4`, where
the condensate is `0.0%` of configurations).

## 4. Sufficient statements (any one of these closes it)

| statement | strength needed | status |
|---|---|---|
| `N_sp ≤ poly(n)` uniformly in `m` | the residue itself | open |
| `ε = poly(n)` (off-multiple spectral mass) | ⚠ **EQUIVALENT, not weaker** (corrected 2026-07-21) | open; equivalent to the residue — `eps_polynomial_attack.md` §3 |
| ternary near-min BCH codeword count `≤ poly(n)` | = (R5) | open, [NOT FOUND] in literature |
| `#(μ_n × μ_n ∩ conic) ≤ poly` uniformly | = (R7), fixed `m` only | `m=4` closed: `Λ_max = O(n²)` uniformly in `p` **[THM]**. The sharper `O(n^{7/4})` was crossover-specific and is withdrawn as a uniform claim. Route is **provably vacuous for every `m ≥ 5`** |

> **⚠ CORRECTION (2026-07-21) — `ε = poly(n)` is NOT a weaker target.** This table previously
> tagged it "weaker — LP tolerates it linearly". The linear tolerance is real, but the target is
> **logically equivalent to the residue**: `(⇐)` `ε(F) ≤ Σ_{i≥1} a_i = L−1 ≤ Λ_max−1`
> unconditionally, and `(⇒)` the LP gives `Λ_max ≤ (2n−2)(1+0.47ε)`. Both directions hold, so
> `ε = poly(n) ⟺ Λ_max = poly(n)`. `delsarte_lp.md` §8.1 already contained direction `(⇐)` as its
> "cannot self-bootstrap" caveat; the two halves had not been put together. Consequence: **no
> sub-problem strictly weaker than the residue with a demonstrated deployed payoff is currently
> known.** Full argument and the `p_min` re-measurement: `eps_polynomial_attack.md`.

## 5. Excluded tool classes (each with a structural reason, not a failed attempt)

| class | why it cannot work |
|---|---|
| moment methods | interpolation is extremal against `{2nd, 4th, max}` (convexity) |
| exponential sums | degree `Θ(n)` at challenge parameters; completed Weil vacuous for every `w ≥ 1` |
| geometry of numbers | lattice is unimodular on `(1−γ)n` free coordinates; bound `3^{(1−γ)n}`, and it is attained |
| combinatorial / packing | GV threshold coincides **exactly** with Johnson (proved identity) |
| spectrum-constrained LP | tight at `2n−2`; certified dual shows degree grows with `n` for `r ≥ 3` |
| difference-set / Galois | `p ≡ 1 (n)` ⟹ splits completely ⟹ Frobenius trivial; self-conjugacy impossible; multiplier group of sporadics measured `{1}` |
| Chebotarev / reduction | sporadics are genuinely char-`p`; no char-0 configurations exist to reduce (Conway–Jones: `n = 2^v` has no cube roots of unity) |
| averaging over `p` | Fubini-circular; norm relaxation loses exactly `φ(n)` |
| restricted sumsets | direction mismatch: bounds support from below, we need max from above |
| Sidon / `B_h[g]` structure | `B_2[1] ⇏ B_m[f(m)]`: matching bounds, attained by Singer/Bose–Chowla and by the full parabola over `𝔽_q`. Non-trivial exactly when `γ ≳ 1/log p` — i.e. capped at the KKH boundary. Total purchase: a factor `(n−m)²/2` |
| general information theory (min-entropy chain rules) | **[THM]** `H_∞(X\|Z) ≥ H_∞(X) − log\|supp Z\|` gives exactly `Λ_max ≥ A` — the trivial saturation bound, and a *lower* bound. Upper-bounding `max_z` requires excluding concentration, but the chain rule is **tight for concentrated maps**, so no inequality in `(H(M), \|supp Z\|, H(Z))` can do it. Any upper bound must consume the arithmetic of `E_w`, not its information profile (`INFORMATION_THEORY_LENS.md` §2) |
| entropy method (Shearer / Han) | **[DERIV]** applied to (R4) it sees **only** the distance property of the constant-weight code, and distance-only bounds cap **exactly** at Johnson (our proved GV = Johnson identity). Block-conditioned variants become a recursion on blocks, closed by the recursion-class theorem |
| random self-reduction / worst-to-average | **[THM]** RSR needs a group acting transitively on the instance space. The only symmetry is `μ_n` dilation — order `n` acting on `p^w` instances, so orbits cover `n/p^w = 2^{−Θ(γn log n)}`. There is no candidate group at all (contrast discrete log: `Z_{p−1}` on `𝔽_p^×`, transitive). Neither direction — Ajtai's nor its converse — is available |
| distinguished/generic fibre decomposition | distinguished ⟺ `e_j = 0` for all **odd** `j ≤ w` (`Stab(z) = μ_{gcd(n,g)}`). The locus is a linear subspace `D_2` of size `p^{⌊w/2⌋} = n^{γn}` — superexponential, not poly. Worse, `D_2` *is* the full instance space at redundancy `w/2`, which by monotonicity is a **strictly harder** problem: the decomposition moves work the wrong way along the one axis where we have monotonicity. Affordable only at `w = O(1)`, inside the KKH strip where (R) is **false** |
| moment methods, second reason (sharper than convexity) | **[MEASURED]** for `A ≲ 1`, `Σ_z G(z)^k = (1+o(1))·N_max·Λ_max^k` already by `k ≈ 8–16`. So any `k`-th moment bound sharp enough to yield `poly(n)` **is** a bound on `Λ_max` up to `N_max^{1/k} = O(1)`. At `k=2` the ratio is `0.002–0.03`, so low moments are genuinely not circular — **the circularity switches on exactly at the order where the bound becomes useful.** Independently matched by `k* > 128` when `A ≲ 1` |
| ℓ² / spectral / operator methods (incl. Shkredov `T^g`) | any such bound reaches a max only via `max ≤ (Σ c_z²)^{1/2}`, and `Σ c_z² ≥ 2^k` from the `f=0` term alone ⟹ **bound `≥ 2^{n/4}` against a truth of `O(1)`**. Measured loss 3.9× → 138× over `n = 16..32` |
| the λ / signed-rung programme | `λ(−1) = (−1)^{n/2} = +1` for `v ≥ 2`, so λ is **trivial on the fold fibre** and factors through `a ↦ a²`. `P` and `Q` are both exactly even in `t`: the whole `(P,Q)/S_k/F/Φ_T/SIGNED_k` apparatus is a function on `μ_n/{±1}` — **the fold is quotiented away before the machinery starts.** The programme's own recorded wall ("the involution carries sign `+1`, no negation — reality, not vanishing") *is* this blindness stated in its own language. Its failure to find a negating symmetry is a theorem, not bad luck |
| fold / RG descent on the tower | lift multiplicity matches the counting heuristic to within a percent (no arithmetic rigidity); `Σ log₂ C_u ≈ n/p^γ` needs `γ log₂ p ≳ log₂ n` against a truth needing `≳ 1`. Loss factor = number of rungs; the diagonal is re-paid at each. One rung worsens the quantity, 18/18 |
| λ-rings / Adams operations / Witt ghost congruences | **[R306]** the identification is exact — "first `w` power sums agree" *is* "`ψ¹…ψ^w` agree", and the multiset→power-sum map *is* the ghost map, whose injectivity fails in char `p`. **It dies at Newton, not at the identification:** `m·e_m = Σ(−1)^{i−1}e_{m−i}p_i` recovers the multiset from `(p₁..p_m)` whenever `p > m` (checked at 7937, 1153, 65537), and every banked regime has `p ≥ n²` against `m ∈ {4,6,8}` — **so there is no ghost-map failure at all.** A sporadic is a *truncation* failure (`w` observed against `m` unknowns), which fails over `ℚ` too. Dwork's first congruence binds index 1 to index `p`, exceeding `w = 2` by 3968× at the outlier cell. And the syndrome ring is `𝔽_p` with `p` odd, where **2 is a unit**, so the ghost map is an isomorphism there — the place-2 asymmetry that made the framing look new is exactly why it fails. ⚠ *Note the pre-registered kill MISSED*: `ψ^k` does **not** factor through the fold as `λ` does — `p_k(σS) = (−1)^k p_k(S)`, so odd Adams operations are fold-**anti**-invariant, carrying the very sign the λ programme's own wall says it could not find. This is **not** that programme in new clothes |
| Lorentzian polynomials / matroid Hodge theory (AHK, Brändén–Huh, Mason, Anari et al.) | **M-convex support is a *necessary* condition for Lorentzian**; M-convexity is the distance-2 exchange property; but **(R4) [THM]** gives fibre minimum distance `≥ 2(w+1) ≥ 4`. So the fibre's support is M-convex **iff `\|fibre\| ≤ 1`** — the conclusion, not a hypothesis. Same circularity shape as the banked slice-rank kill, three lines from a THM already in §2, and it closes the whole family at once. The indirect route (log-concavity **in `m`**) attacks the **wrong axis**: the max in (R) is `max_z`, not `max_m`, and what it would buy is already owned by the complement-duality involution [THM] |
| module-theoretic / homological invariants (Tor, flatness, elementary divisors, rank, annihilator) | **[REFUTED, not merely vacuous.]** The syndrome map's `w×w` minors are `ζ^{i+j}(ζ^j − ζ^i)`, whose norms are powers of 2 (computed exactly: `{2, 4, 16, 256, 65536, 2^32}`, none zero), so every minor is a **unit at every admissible prime**: the Fitting ideal is the unit ideal at `P`, the SNF is trivial, and `Tor₁(coker, R/P) = 0` **unconditionally**. **The module is flat at every admissible prime while harith is open — so harith is not a flatness statement.** Also refuted at the source: a real sporadic at `p = 7937` has image in `Z[ζ]⊗𝔽_p` **nonzero in 6 of 32 coordinates**, so a sporadic is *not* an element of `ker(M ⊗ 𝔽_p)` — the operation that makes sporadics is **localization at a prime `P` of `Z[ζ_n]`, not base change `Z → Z/p`**. Band-killing is **not a rank defect**; both kernels have full expected dimension and the entire content is that a `{−1,0,1}`-**box** meets a covolume-`p` lattice in a nonzero point (R299). **Boxes are invisible to every invariant in this family**, and every such invariant is a *total*, failing banked constraint (2). Prong A of R20 closed this negatively already, with a trade-off theorem: multiplicity collapses `q/2 = 2048 → 1` while the archimedean cost is multiplied by 1293 — **both ends move the wrong way** |
| arithmetic dynamics | **excluded class #18 (fold / RG descent) renamed** — our fold *is* `x ↦ x²` on `μ_n`. It degenerates the same way Manin–Mumford does over `F̄_p`: for `z ↦ z²` the preperiodic points are exactly the roots of unity, so **every** point of the domain is preperiodic and the classification separates nothing |
| analytic torsion (Ray–Singer) | **dead on definition, three THM-graded reasons, not on track record.** `THE.FINITE.PLACE.HAS.NEITHER.ORDER.NOR.ANGLE` (THM) proves via Jordan–von Neumann that `Q_p` carries no inner product, hence no Hodge Laplacian; there is no spectrum requiring meromorphic continuation; and Cheeger–Müller identifies the analytic side with **Reidemeister torsion**, whose face R299 proves **empty** (cycle rank 0), with R126 proving no deformation-invariant sees the sporadic sector |
| cyclic polytopes / Upper Bound Theorem (shelling) | the removal map `ν(x) = (x,…,x^w)` **is the moment curve** and `ν(μ_n)` is `n` points on it — so the banked "perfect Sidon set `B₂[1]`" lives on the rational normal curve, and the convex-geometric shadow is the **cyclic polytope**. UBT bounds a **maximum by exhibiting the extremal object, via shelling, with no averaging step** — the one classical max-bound that escapes this table's "reaches a max only via a sum" defect. **It dies anyway:** UBT and Gale's evenness condition are statements about *convex hulls* and *cyclic order*, and `𝔽_p` has neither. Recorded so the appeal is not rediscovered |

## 6. Measured truth (exact enumeration unless noted)

- `Λ_max ∈ {1,2}` at `w = Θ(n)`; `Λ_max ≈ max(A, Λ₀)` throughout.
- `N_sp` at `m=4` is now **understood in closed form** and the earlier "no growth in `n`" was
  an artefact of sampling only large `p`. **[THM]** `Q(b,c) = c² + (b+1)c + (b²+b+1)` is monic
  in `c`, so `T ≤ 2n` and `N_sp(n,4,p) ≤ (n−3)/12` **uniformly in `p`** — a genuine quenched
  bound, and nearly sharp. **[MEASURED]** `N_sp ≈ Poisson(ρ)` with `ρ = n³/24p²`, verified over
  four decades of `ρ`; at `n = 65536, p = 65537` the density null predicts `2730.58` and the
  measurement is `2730`. So the `p`-dependence is **pure density, not arithmetic**: the
  large-`N_sp` primes are the *small* ones (`sup_p N_sp = Θ(n)` when `n+1` is a Fermat prime),
  not primes in any special class.
- ~~`N_sp ≤ 2` at `m = 5, 6`~~ — **REFUTED (`newton_obstruction_audit.md`)**, an `n ≤ 32`
  artefact of the same "small-sample cap" kind as the five `p_min` errors. At `n = 64, m = 6`:
  the density term reaches `N_sp = 33` (tracking the null `C(n,m)/(n p²)` to ~7%), **and a
  large-`p` arithmetic outlier gives `N_sp = 3` at `p = 7937 ≈ 1.94 n²` — 161× the density
  null, at a prime nearly twice `n²`** (well inside the "safe" large-`p` regime the old sample
  lived in). The counting-generic term scales `~n/m!` at fixed density, so **no constant cap
  exists asymptotically**; the honest object is `max(density term, arithmetic outlier)`. `Λ₀ = 0`
  at `m = 5, 6` still holds (pure-gas fibres). Breaks no theorem — `N_sp` here is exactly the
  open (R7). **Note: the `p = 7937` outlier is the first sign of genuine arithmetic (non-density)
  structure in `N_sp` at large `p`, absent at `m = 4` — i.e. the `m`-dependence showing teeth
  precisely where the residue lives.**
- `ε` (off-multiple mass): `0` when `d₀ | m`, else `1.25–7.71`; `O(1)` in all cases.
- Generic tail empty at `C = 3` (18/18 cases); the max is attained at distinguished
  fibres, not generic ones.

## 7. What is NOT the residue (recorded to prevent regression)

The `w = 2` object `R_3(μ_s) ≤ Cs³` at `s ≈ √p` — the campaign's original target — sits at
`δ = capacity − 2/n` with rate `ρ = 1/n`, a **degenerate corner** that does not bear on the
challenge (`degree_capacity_dichotomy.md`). Its own residue (`max|W| ≪ √(n log n)`, the
mixed subgroup sum) is a real and interesting open problem, but closing it would not close
the challenge. Do not re-derive the challenge from it.

---

## 8. Addendum — session R517–R538 (2026-08-26)

*Appended, not rewritten: §§0–7 stand. This session produced two further equivalent forms, one
new mechanism, and a diagnosis of why the general theorem is out of reach. Where a form below is
a cousin of an existing one, it says so.*

**(R9) Integral vs modular-only meeting.** Building runs leaves → root, verifying root → leaves,
and they meet at every rung. For a **clean** build the meetings are **integral** — the verifier's
descent reproduces the builder's numeral digit by digit as an identity in `ℤ[ζ]`, no reduction
anywhere. For a **dirty** build they are **modular-only** — the two sides agree mod `𝔭` and would
not agree over `ℤ`. **(R) = bound the values whose meeting is modular-only.** Explains two
measured facts: the clean census is exactly `p`-independent (255 / 8 / 25 at every prime tested,
B135), and every integral instrument — determinant, Bellman, fold, slack law — is *structurally*
blind to the residue (B131). Cousin of **(R6)**; the new content is the build/verify reading and
the blindness it explains. `⟨R538, B141⟩`

**(R10) Norm divisibility, with a derived bound.** An accident at `p` ⟺ `p \mid N(v)` for a
nonzero ternary `v`; **the norms are a fixed finite `p`-independent set determined by the ring**,
so accidents are pure divisibility of a precomputed list. Parseval (`Σ_σ|σ(v)|^2 = L·w`) plus
AM-GM give `|N(v)| ≤ w^{L/2}`, **verified attained** (ratio `1.0000`; `w{=}2→2^4`, `w{=}3→3^4`,
`w{=}7→7^4` at `L{=}8`). Three consequences: **`w ≥ p^{2/L}` — the weight floor, derived**;
`p > L^{L/2}` ⟹ **zero accidents**; and **AM-GM equality ⟺ spectral flatness**, so *large primes
need flat vectors* — which is why flatness kept appearing. Not previously in this file.
`⟨R534, B137⟩`

**The answer point, without any census.** The builder controls the leaves and nothing above (the
fold forces every rung), and his leverage on the certificate is exactly that choice — the codeword
and quotient are invisible to `γ`. So freedom is horizon-only and cost is per-rung:
`a^*−1 = n/\log_2|F|`. Agrees with the structured-census and list routes — three independent
derivations of one rung. `⟨R538, B141⟩`

**Why no general theorem — two independent obstructions** (`⟨R537, B140⟩`). By orthogonality the
count is `\frac1p\sum_λ\prod_i(1+2\cos(2πλω^i/p))`, whose error is governed by **Gauss sums over
the multiplicative subgroup `μ_N`**. (i) At the answer point `N = p^{1/32}`, while nontrivial
subgroup bounds need `|G| > p^{δ}` with `δ ≈ 1/4` — far outside the known range. (ii) `𝔭 ⊂ ℤ^L`
⟹ `𝔭^* ⊇ ℤ^L` ⟹ `λ_1(𝔭^*) ≤ 1` ⟹ smoothing `η_ε(𝔭) ≳ 1.3`, above the ternary cube's
per-coordinate spread of `1` — **the volume heuristic is not justified.** This is adjacent to §5's
"exponential sums" and "geometry of numbers" rows but is a *different* reason: small-subgroup, and
smoothing. It also explains why our own accident estimates are erratic at every measurable scale.

**What is NOT blocked.** Per instance the question has density `128\log_23/256 = 0.79 < 0.9408` —
low-density subset-sum, decided by **one BKZ run at rank 128**, cheaper classically than by any
quantum method. **Honest final form: the dichotomy** — MCA holds at `δ^*` unless the named prime
admits a short ternary vector at rank 128, and that is decidable per instance.

**⚠ Tension to resolve before the paper.** (R8) records that the mod-`p` lift multiplicity
"is measured to match the counting heuristic to within a percent". B137 records that toy-scale
*accident counts* are erratic against the same kind of heuristic (0 where 21 predicted, 32 where 3
predicted). Different quantities — lift multiplicity vs accident count — but the two statements
should be reconciled before either number is quoted.
