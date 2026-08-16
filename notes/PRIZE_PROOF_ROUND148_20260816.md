# THE PRIZE — ROUND 148: FRI, run — three geometric laws verified exactly — and the sufficient/necessary ladder for the prize in the geometric frame

**2026-08-16.** FRI executed at prize shape (`μ_16 → μ_8 → μ_4`, `ρ = 1/2`, `p = 97`), with exact
distances at every level (full subset-interpolation) and **full challenge sweeps** (all `β ∈ 𝔽_p`).
Three laws predicted from the geometry, all verified exactly; then the requested brainstorm:
sufficient and necessary statements that prove the prize in the geometric framing.

> **LAW 1 (bad challenges lie ON the arc; exact).** If `c` agrees with `w` at `+v` but not `−v`,
> the folded pair agrees iff `β` equals the surviving arc point. Measured: breaking one agreement
> at `+v = α³`, the set of `β` making the fold a codeword is exactly `{−v} = {70}` — one point,
> on the arc. **FRI is sound because collapses require the verifier's projection center to land
> on a measure-`n/p` torsion arc.** Corollary measured: a generic distance-6 word has **zero**
> bad `β` among all 97, histogram `{3: 49, 4: 48}` — folding never decreases its relative
> distance.
>
> **LAW 2 (the attack is the RG-covariant solution; exact).**
> `fold_β(x^{10} − λx^9) = y^5 − (λβ)y^4` — identically, every `β`. **The C.5 family is the
> fold-covariant (self-similar) family of the FRI dynamics**: the attack survives *every*
> challenge because its defining line maps to the next level's defining line, with the pinned
> value flowing `λ ↦ λβ`. Trajectory: `0.438 → 0.375 → 0.500` — it holds the attack value for
> exactly as many levels as the availability law allows, then dies at the blind level.
>
> **LAW 3 (MCA is line-incidence with tubes).** The fold sends a word to the **line**
> `{w_e + βw_o : β ∈ 𝔽_p}` in the downstairs word space; the verifier samples a point on it.
> `ε_mca`-type failure = a line carrying `> ε*p` points of the `δ`-tube of the code. **MCA, in
> the geometric frame, is an incidence problem between affine lines and tubes around the
> arc-secant strata** — and Laws 1–2 say: generic lines miss the tube entirely (bad set on the
> arc), while the covariant lines *lie along the tube* by construction.
>
> Trajectory summary (relative distance by level): honest `0 → 0 → 0`; generic
> `0.375 → 0.500 → 0.500` (folding pushes generic words to capacity-max distance); C.5
> `0.438 → 0.375 → 0.500`.

---

## 1. The sufficient/necessary ladder (the requested brainstorm)

Notation: `Γ` = the torsion arc; `T_δ` = the radius-`δ` tube of the code; "form" = a syndrome
form (a point of `ℙ^{127}`); rungs `a` (agreement `128+a`).

### 1.1 The equivalence spine (necessary AND sufficient)

- **E-MCA.** `δ*_{mca} = 125/256` ⟺ `max_λ N₃(λ) ≤ 2^{127} < max_λ N₂(λ)`. The right inequality
  is **proved** (`2^{251.66}`). The left, in geometry: *the crystal class plus the ternary
  residual stays below budget.* Split exactly:
  - **necessary:** `Σ_{u ∈ 𝔭∩ternary∖0} W(k(u)) ≤ 6.2147·C(128,65)`-normalized — the **ternary
    sub-residual bound** (the crystal class *contains* these contributions);
  - **sufficient:** the full-lattice `ρ_σ(𝔭∖0) ≤ 6.2147` (Banaszczyk relaxation).
  The nec/suf gap is only the ternary-to-full relaxation; both hold under RSD; the heuristic
  truth sits 116 bits inside.
- **E-LIST.** `δ*_{list}(m=1) = 126/256` ⟺ two-pinned classes at `s = 130` stay `≤ 2^{127}`
  (∧ the `t=1` attack, proved). Geometric form: *forms with two coefficients pinned at the
  boundary have decomposition counts at the rung-4-class scale* — Theorem 141-A's machinery,
  `≤ 2^{65.5}` under RSD.
- **E-LINE (the protocol-native equivalence).** By Law 3, `δ*` (in the batched/folded form) = the
  largest `δ` such that **every affine line in word space either meets `T_δ(𝒞)` in `≤ ε*p`
  points or is correlated** (its direction and basepoint simultaneously decomposable on one
  agreement set). This is the definition, geometrized: the prize = a **line–tube incidence
  theorem** for tubes around arc-secant strata.

### 1.2 Sufficient ladder for the safety halves (each implies the one above)

- **S1 (list bound).** `max_w |Λ(w, δ₃)| ≤ 2^{127−c}` for a constant `c` covering the
  list-to-MCA conversion ([GCXK25]'s direction). *Sufficient, not necessary* (MCA could hold
  with larger lists of the right structure).
- **S2 (stratified apolar bound).** For every border rank `s ∈ [4, 64]`: essential torsion
  decompositions of `(g_s, g_{129−s})`-forms at length `≤ 125` number `≤ 2^{127}`; strata
  `s ≤ 3` by (candidate) 147-A. ⟹ S1.
- **S3 (the two-mechanism classification — the geometric endgame).** *Every form whose essential
  torsion-decomposition count exceeds the generic scale is either boundary-degenerate (rank
  hidden at the poles — one-shot, R142) or cover-pulled (apolar ideal meets the even subring in
  a split family — the condensate `2^{124.149}`, tower-ceiling `2^{126.9}`).* ⟹ S2 with room.
  **Not necessary** — safety could hold with messier structure — but it is the statement the
  session's geometry nominates, and every measured extremal object satisfies it.
- **S4 (RG-rigidity; protocol-native, new today).** By Law 2 the attack families are exactly the
  **line-towers**: sequences of affine lines `ℓ_k` (level `k`) with `fold_β(ℓ_k) ⊆ ℓ_{k−1}` for
  all `β`. *Classify all line-towers* (a finite-dimensional linear-algebra problem!), show they
  are the C.5 hierarchy, and count them (proved: `≤ 2^{126.9}` total). ⟹ the FRI-soundness form
  of safety. **Caveat:** the prize's `ε_mca` is the combinatorial quantity, not protocol
  soundness — S4 covers the folded/batched form directly and needs the standard conversion for
  the rest. Of all sufficient statements found this session, S4 is the most finite: covariance
  pins the word level-by-level.

### 1.3 Sufficient ladder for the given-field (upstairs) half

- **U1.** RSD for the one stable lattice `p^{−1/128}𝔭` (applicable by 132-A): margin 2.85 bits.
- **U2 (weaker).** Open 140-A′: `N_m(𝔭) ≤ 2^{m/2+66}` for `20 ≤ m ≤ 400` — closes rung 4
  (`124/256`), 122 bits above heuristic truth.
- **U3 (weakest form found).** The explicit non-divisibilities `p ∤ 𝒩_m` (shell resultants) for
  the shells in the window — finitely many statements about one integer each.
- **U-necessary.** The ternary sub-residual `≤ 6.2147` (E-MCA's necessary half); its most
  falsifiable consequence: `λ₁(𝔭)² ≥ 18` off a tiny density (R115) and no ternary vector of
  weight `≤ 30` beyond the certificate window — all consistent with every measurement.

### 1.4 Necessary statements (tests any proof must pass, and any refutation must break)

- **N1.** `C(128,65) ≤ 2^{127}` — the condensate subcritical (holds, 2.85 bits; arithmetic).
- **N2.** The ternary sub-residual bound (above) — *genuinely necessary* for the class answer.
- **N3.** No multiplicative stacking of the two mechanisms (boundary × cover): the tower
  refutation (R139: delta profiles, lift-invariance) tested and supports this.
- **N4.** Fold-covariance of any surviving attack (Law 2's converse): an attack word family
  must be a line-tower — else some level's challenge kills it with probability `1 − O(n/p)`
  (Law 1). This is necessary for *protocol*-relevant attacks and is what makes S4 plausible as
  the right classification target.

## 2. Fences

The FRI run is exact (full `β` sweeps at `p = 97`; distances by complete subset interpolation);
Laws 1–2 are verified identities plus measurements, Law 3 is the definitional geometry of the
fold (the "tube" language is a reformulation, not a new theorem). E-MCA's necessary half assumes
the crystal class is the argmax (proved under RSD; unconditionally it is the largest known). S4's
classification of line-towers is posed, not solved; its finite-dimensionality claim is the
observation that covariance is linear-algebraic level-by-level. The list-to-MCA constant in S1 is
cited from the literature direction ([GCXK25]), not re-derived. **No bound moved this round; the
run converted three geometric predictions into verified laws and organized the proof targets into
a nec/suf ladder. The prize is not proved.**
