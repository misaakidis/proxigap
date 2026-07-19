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
  core Lean: `Rigidity.choose_sq_le`.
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

## The wall, precisely

Every route delivers the **second moment** (annealed) but not the **max**:

- The moment ladder `M_r/flat` grows with `r` at the boundary (2.55, 30, 576 for
  r=2,4,6 when `A ≲ 1`) — the max is condensate-driven and the second moment is
  blind to it (`moment_ladder.py`).
- The MacWilliams/MDS enumerator is exponentially lossy for the ±1-restricted
  count (`A_{2d}/P_d ≍ p^{2d−w−1}/2^{2d}`).
- Cauchy–Schwarz / Littlewood–Offord lose `p^{w/2}` (primal); the dual cube is
  main-dominated only *globally* (z-summed), not at a fixed z.

So (K) is not an estimate we are missing — it is a **rigidity / ℓ∞** statement:
"a large fiber forces coset structure." The condensate side is proved poly; the
gas side (accidental vanishing sums annealed) is the irreducible core.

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
- **So the gas kernel is genuinely new mathematics.** No known route (energy,
  Vinogradov, Dickson, Littlewood–Offord, MacWilliams, Stepanov-on-the-cube, fold
  descent) reaches the max at `w = Θ(s)`; each delivers the second moment or the
  condensate, never the gas ℓ∞. Closing it requires a rigidity/ℓ∞ argument of a
  shape not present in the literature.

## Status

(K): **[open, true numerically, [NOT FOUND] in literature]**. Interior, symmetry,
condensate-poly, collision-separation, MCA-reduction, second moment, sign layer
(2-power, thin margin): **proved / reduced-to-named-tools**. Both decorrelation
halves: **2-power-forced [proved]**. The gap between second moment and max — the
rigidity core — is the whole of what remains. Feeds the LIST challenge; the MCA
challenge is reduced to it one-way and may need less.
