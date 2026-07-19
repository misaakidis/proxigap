# State of the list-challenge kernel: one open statement, many faces

*2026-07-19. A synthesis of the smooth-domain list-decoding investigation. Every
reduction and attack in this repo converges on a single open statement; this note
states it cleanly, maps its equivalent forms, records what is proved and what is
2-power-forced, and gives the honest toolbox verdict. Nothing here is new math —
it is the map. For the audience note see `list_challenge_680.md`.*

## The one open statement

> **(K)** On the smooth domain μ_s ⊂ 𝔽_p (`s = 2^v | p−1`, `s ≈ √p`, the reserve
> boundary), the **accidental** (characteristic-p) power-sum vanishing sums of
> s-th roots of unity are annealed: after removing the structural (Lam–Leung /
> Sivek antipodal-tower) condensate, no fiber of `E_w` on `μ_s` exceeds
> `poly(s) · max(1, C(s,m)/p^w)`, for `w ≥ 2` and code dimension `k = m−w = Θ(s)`.

Everything below reduces to (K), and (K) is confirmed true numerically but
unproved, and absent from the literature (sweeps #5–#12).

## The same object, seven ways

| Face | Statement of Λ_max | Where |
|---|---|---|
| Max fiber | `max_z #{m-subsets M ⊂ μ_s : E_w(M)=z}` | `objects.md` |
| Divisors | `#{degree-m divisors of x^s−1 with fixed top-w coeffs}` | `condensate_rigidity.md` |
| Vanishing sums | accidental char-p power-sum vanishing sums of roots of unity | `condensate_rigidity.md` |
| Dickson | `#{a∈μ_s^k : D_s(B(a),C(a))=2, C(a)∈μ_s}` (w=2) | `gas_pair_lemma.md` |
| Fold-descent | coupling of a profile `w=1` fiber and a signed `w=1` fiber | `fold_descent.md` |
| RS codewords | `|C ∩ {−1,0,1}^s|` by weight (bounded-height MDS codewords) | `coding_reframe.md` |
| Dual cube | `w`-dim char sum `(1/p^w)Σ_ξ ∏_i(1+2cos(2πφ_ξ(ζ^i)/p))` | `dual_cube.md` |

They are provably the same count; each buys a different toolbox and a different
honest verdict (below).

## What is proved (and machine-checked where noted)

- **Interior (`s > w√p`):** `Λ_max ≤ A + C(w√p+m−1, m)` — Weil on the subgroup +
  Newton majorization. Lean: `Proxigap/Majorization.lean`.
- **μ_s-symmetry:** `X_z = X_{ζ⋆z}`, so the average generic fiber is exactly `A`.
  Lean: `Proxigap/Rigidity.lean`.
- **Condensate is poly:** the coset tower has `≤ d(s)·√C(s,m) = poly·max(1,A)`
  members; for `s = 2^v` it is *exactly* the Sivek antipodal tower. Vandermonde
  core Lean: `Rigidity.choose_sq_le`. **(2026-07-20)** The condensate is now
  pinned exactly (in **characteristic 0**): the condensate is `C(s/d₀, j/d₀)`,
  machine-checked in both directions on 2-power domains; over 𝔽_p this yields
  `X(0) ≥ C(s/d₀, j/d₀)`, with equality measured but unproved — `Proxigap/{Condensate, CondensateCount, ConverseBase,
  Converse}.lean`; see `condensate_findings.md`. Note this does **not** move (K):
  at `w = Θ(s)` the condensate is `O(1)` and `Λ_max` is set entirely by the gas.
- **Collision-separation = min distance:** two colliding m-subsets differ in
  `> 2w` places — a one-line BCH bound in the coding view.
- **MCA → list reduction:** machine-checked, audited faithful to 2026/680,
  standard axioms.
- **Second moment / global ±1 count:** annealed, via the dual cube (Mahler
  measure 1 + subgroup Weil). Clean, but see the wall below.
- **Sign layer (`w=1` half, `s=2^v`, FULL support):** conditionally annealed via
  Halász-𝔽_p + MRSS energy — but the `s^{−0.05}` margin is *exactly* the
  MRSS-over-HBK gap (zero margin under HBK's `s^{5/2}`), it is full-support only,
  and it is an unpublished assembly. **Not "closed"** (sweep #12 flagged my earlier
  wording as overstated).

## What is 2-power-forced (both fold-descent halves)

The fold-descent decorrelation is **false** off 2-power, by one mechanism: for an
odd prime `q | s`, the `μ_q`-coset kills `p_1,…,p_w` at once (`Σω^{ki}=0`,
`gcd(k,q)=1`), a cheap joint vanishing sum.

- **Piece A (sign layer):** condensates at non-2-power orders (μ_24 → 16×,
  μ_48 → 256×). `fold_descent.md`.
- **Piece B (bilinear):** μ_q-coset is jointly `(Σr,Σr²)=(0,0)`, super-annealed
  42×–2400×. `bilinear_2power.md`.

**Consequence:** any proof of (K) via the fold-descent *must* use `s = 2^v`
(absence of odd-prime cosets). Factorization-blind tools — Halász, subgroup
energy, additive dissociation — depend only on `|μ_s|` and would certify the
false general-`s` statement, so they cannot be the whole proof; the 2-power input
enters through the Sivek antipodal structure of char-0 vanishing sums.

## The wall was the assembler — and fixed w is now closed [major correction]

Every route delivered the **second moment** but not the **max**, and I earlier
read this as a rigidity wall requiring new mathematics. **That was wrong in an
important way, corrected by the assembler thesis** (`notes/lens_ag_combinatorial.md`,
`notes/halasz_w2_proof.md`; parallel-track commits `5d098d4`, `071bed9`;
independently validated here, `experiments/verify_halasz_w2_bound.py`,
`verify_decoupling_w2.py`):

- **The `√q`/`p^{w/2}` wall is a wall of the *assembler*, not the arithmetic.**
  The joint moment-curve energies `R_k = #{a∈μ_s^{2k} : Σa_i^j=Σb_i^j, j≤w}` are
  **diagonal-exact for `k ≤ w`** (measured; and trivially — `w` power sums pin `w`
  points). Cauchy–Schwarz (energy → ℓ∞) throws away `p^{w/2}`; the correct
  assembler, **tilted Halász / large-deviation**, keeps it.
- **Theorem (fixed `w`, constant rate `ρ`).** With `ε_a` tilted to
  Bernoulli(`q=m/s`) and the layer-cake bound from the diagonal-exact 4th moment
  `Σ_ξ|P(ξ)|⁴ = p^w R_2`, `R_2 = 2s²−s`,
  `ρ_tilt = max_z Pr[Σε_a v_a=z] ≤ 32/s² + e^{−q(1−q)s/2}`, and decoupling
  (`X_z·q^m(1−q)^{s−m} ≤ ρ_tilt`) gives
  **`Λ_max ≤ C_{w,ρ}·(p^w/s)·max(1,A)`**, i.e. `poly(s)·max(1,A)` whenever
  `p = poly(s)`. **This closes the fixed-`w`, `k = Θ(s)` max fiber** — the exact
  [NOT FOUND] of sweeps #8–#11 — with **no Weil, no `√p`**, from a single
  trivial energy identity. The proof is `w`-uniform.
- Corollary for `list_challenge_680.md`: the "needs all moments / Stepanov / fold
  descent" difficulty was **assembler-specific** (Cauchy–Schwarz / the fold). The
  fold-blind terminus (`stepanov_cube.md`) is correct *about the Stepanov route*;
  the Halász route sidesteps it entirely.

## The genuinely open part, now precisely located

The theorem's prefactor is `p^w`. It is `poly` exactly when `w` is bounded — i.e.
`δ` within `O(1/s)` of capacity (the top sliver just below KKH). For a **constant
gap to capacity** (`η = Θ(1)`, so `w = ηs = Θ(s)`, the bulk of the hard zone),
`p^w` is super-poly and the bound is vacuous. The open obstruction is now sharp
and *studied*, not amorphous:

> **Control the higher energies `R_k` for `k > w`** — where diagonal-exactness
> fails and the accidental (char-`p`) resonances first appear — well enough that
> the tilted-Halász layer-cake still returns `poly·max(1,A)` at `w = Θ(s)`.

This is a subgroup higher-additive-energy question (Vinogradov/Bourgain–Chang
territory), not a rigidity wall. It replaces "(K) is an ℓ∞ statement no tool
reaches" with "control `R_k`, `k>w`, on `μ_s`."

## Honest scope and priorities

- **Below Johnson is proved** — deployed FRI soundness does not depend on (K).
- (K) is the **above-Johnson-toward-capacity** efficiency frontier; and MCA
  plausibly needs only the average-over-challenges bound (already in hand), so
  (K) may be a pure list-grand-challenge question, not a deployed-soundness gap.
- **The Stepanov / fold route is now bounded.** Via the level-set reduction it
  closes **bounded excess `w`** (Makarychev–Vyugin, `D³|H|^{2/3}`). For the
  deployed `w = Θ(s)` it needs a fold-tower degree reduction of subgroup-curve
  counts, which is **[NOT FOUND] *and* structurally blocked**: squaring reduces
  the curve's degree only when the curve is fold-invariant, i.e. exactly on the
  condensate (`∏_A = f(x²)`) — the part already counted — and gives no leverage
  on the gas (`stepanov_cube.md`). The fold is the axis of the structure, not a
  tool against the noise.
- **Superseded (see "the wall was the assembler", below).** The Stepanov/fold
  route is blocked, but the *Halász* route is not: swapping Cauchy–Schwarz for the
  tilted-Halász large-deviation assembler closes fixed `w` outright. So the "no
  known route reaches the max" reading was assembler-specific and is corrected —
  the open part is not "new ℓ∞ mathematics" but the higher energies `R_k`, `k>w`,
  at `w = Θ(s)`.

## Status

(K): **[open, true numerically, [NOT FOUND] in literature]**. Interior, symmetry,
condensate-poly, collision-separation, MCA-reduction, second moment, sign layer
(2-power, thin margin): **proved / reduced-to-named-tools**. Both decorrelation
halves: **2-power-forced [proved]**. The gap between second moment and max — the
rigidity core — is the whole of what remains. Feeds the LIST challenge; the MCA
challenge is reduced to it one-way and may need less.
