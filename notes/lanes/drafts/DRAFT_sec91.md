# DRAFT for the gate — image note §91 (induction from the singularity along the fold; the two directions to infinity)

*Sent whole to Lane R. Header contract: tags and field tags on every item, `fold:` / `place:` on every `[P]`. No harness: every
`[P]` is symbolic; the `[T]` lines cite `o026fg` and `o026fe`. Nothing here is committed.*

---

## 91. Induction from the singularity along the fold: a close codeword that is not even has a free deck orbit of `M` codewords; at the singularity the refined pair count forbids it at every level over every field, and the fold carries the statement down the tower; above the singularity the count reverses; in the regime `M ≥ 2m'` a close codeword defined over the horizon field is even; at the answer point the horizon is fixed at `μ_{128}`, so the prize climbs one tower, and the hard direction (fixed level, horizon to infinity) sits at the Nyquist threshold with a bounded excess (2026-09-27; `[P]`/`[T]`/`[D]`; lane 05, with Lanes A, C, G, R on the items marked)

*Gated by Lane R (R22: commit with the fixes, applied). Asked to run the induction from the horizon and from the singularity, one fold at a time, then to target the most difficult
case and to say what happens at infinity. Setting and notation of §90: set certificates, hole-completed; `N = n/2`, `n' = n/M`,
`m' = n'/2 − 1`; a **close codeword** is a polynomial `c` of degree `≤ N − M` agreeing with `r_γ = π^*ρ_γ` on a set `A`, `|A| ≥ N + 1`.*

**91.1 The two-sheet form** `[P]` `⟨any⟩` (found independently by Lane R, R21, and Lane C, C35.1). `fold: → §81.3, §79.1 (the words as
waves), §90.3 (the sparse tail); place: → none.` `r_γ = χ·c_R` with `χ(z) = z^N = ±1` the sheet and `c_R = R_γ(z^M)`,
`R_γ(w) = n^{−1}Σ_ih_i(γ)w^{m'−i}`, itself a polynomial of degree `N − M`. So `c − c_R` vanishes on the even-sheet agreements `A_+` and
`c + c_R` on the odd-sheet ones `A_−`; if `c ≠ ±c_R` then `a_± ≤ N − M`, hence `a_± ≥ M + 1` and **every error support has at least `M`
points on each sheet.**

**91.2 The orbit principle** `[P]` `⟨any⟩` (also A40, C37). `fold: → §90.4 (the deck group acts on the list); place: → none.` The
stabiliser of `c` in the deck group is a subgroup `μ_P`, and every non-trivial subgroup of a cyclic `2`-group contains `−1`. So
> **a close codeword that is not even has trivial stabiliser: its `M` rotations `c(ηz)`, `η ∈ μ_M`, are `M` distinct close codewords
> of the same word.** (Core₂) `⟺` the deck group has no free orbit on any list; it follows from any list bound `< M`, and a list
> bound `Λ` gives `c ∈ F[z^P]` with `P ≥ M/Λ`.

**91.3 The refined overlap** `[P]` `⟨any⟩`. `fold: → the Johnson-type counts of the corpus (NS1003 §97(b); O026, the packing route, closed as saturating
at Johnson); place: → none.` For `η ∈ μ_M` not fixing `c`, `c(z) − c(ηz)` has no term in the degrees `≡ 0 \bmod M`, in
particular no constant term and no term of degree `N − M`; it vanishes on `A ∩ η^{−1}A`. Hence `|A ∩ ηA| ≤ N − M − 2`, and summing
over the orbit, with `a_y` the number of agreement points in the fibre over `y`,
> `Σ_ya_y(a_y − 1) ≤ (M − 1)(N − M − 2)` for a close codeword that is not even.

**91.4 The singularity tower** `[P]` `⟨any⟩`. `fold: → §62 (the singularity solved: one full coset and a free defect, one bad γ per
horizon point), core §15 step 2; here re-proved on the error side with the fold as the induction; place: → none.` At `n' = 4`
(`N = 2M`): `Σ_ya_y ≥ 2M + 1` on four fibres gives `Σ_ya_y(a_y − 1) ≥ M(M − 1)` by convexity, against `(M − 1)(M − 2)` from 91.3. So,
for `R_γ ≢ 0` (at `m' = 1`, `γ = −1` with `x = ζ^j` is §62.1's degenerate line and `γ = −1` with `x ≠ ζ^j` has no close codeword),
**at the singularity every close codeword is even, at every level `M ≥ 2`, over every field containing `μ_n`.** By
the fold lemma (§90.4) `c = c'(z²)` with `c'` a close codeword at `(n/2, M/2)`, again at the singularity; by induction `c ∈ F[z^M]`.
Shorter, by 91.1: `a_+ + a_− ≤ 2(N − M) = N < N + 1` unless `c = ±c_R`; so the close codewords are `±c_R`, and the agreement is a whole
sheet plus the fibres over the zeros of `R_γ` on the other sheet — one bad `γ` per horizon point. The result is §62.1's statement; new here are the
proof on the error side, every field containing `μ_n`, the radius `N − 1`, and that **the absence of small-field extras at `(32, 8)`
is now a theorem**. `[T]`: no extra at six primes (`o026fe`), every core one full fibre (`o026fg`).

**91.5 Above the singularity the count reverses** `[P]`. With `|A| = N + 1` the convexity bound is
`M²(m'+1)/2 − Mm' − 1 + O(1/m')` and 91.3 allows `M²m' − Mm' − 2M + 2`; the difference is `M²(1 − m')/2 + 2M − 3` (with integers `+ 2M − 2`; the same sign),
positive iff `m' = 1`. For `m' ≥ 3` **this** count of agreement pairs does not exclude a free orbit; the barrier (§89.1) says no count
can. The reason it works at the singularity and nowhere else (Lane R, R22): there the hole-completed code has rate `1/4`, its
Johnson radius is `n/2`, and `N − 1` is the last radius inside it; at `m' = 3` the Johnson radius is `0.388\,n`. 91.4 is the closed
Johnson route used at its edge. There is no fold
between horizons: the word of the horizon `μ_{2n'}` restricted to one sheet is a single polynomial `±c_R`, not the two-sheeted
word of `μ_{n'}` (§62.4: carrier lines do not form a tower in that direction).

**91.6 The regime `M ≥ 2m'`** `[P]` `⟨0⟩`, conditional. `fold: → G9, orthocentre §203.2 (Galois orbits of polygon points over the
horizon field), §86; place: → none.` Let `γ, ζ^j ∈ F_h = ℚ(ζ_{2n'})` — the first is (H), the second a twist-stable line — and let `c` have its coefficients in `F_h`. On an antipodal class with
exactly one agreement point `z`, `z = (r_γ(z) − c_e(z))/g(z²)` with `c = c_e + z\,g(z²)`, so `z ∈ F_h(z²)`; for a `2`-power root of unity this
forces `z ∈ μ_{2n'}`, which has `n'` antipodal classes. A close codeword that is not even has at least `M + 3` such classes (§90.4,
R20). So
> **if `M + 3 > n'`, i.e. `M ≥ 2m'`, a close codeword with coefficients in the horizon field is even.**
More generally the agreement set of such a codeword is a union of Galois orbits over `F_h`: the points of odd index come in
cosets of `μ_{M/2}`. **Not proved:** that a close codeword has its coefficients in `F_h`. The Galois group of the octave permutes
the list, so this is again a statement about orbits on the list. `(32, 4)` is outside the regime (`4 < 6`); `(64, 8)` is inside.

**91.7 The horizon at the answer point does not depend on `n`** `[P]` from the scoreboard's formula, under three hypotheses.
`fold: → PRIZE_GRAPH (the answer point a^* = 2^{s^*} + 1, s^* = ⌈\log_2(cn/A)⌉, c = \log_23/2, A = \log_2(ε^*|𝔽|); its line B141, "a^*−1 = n/\log_2|𝔽| —
horizon-only"), O026 §145 (one field statement at conductor 256), §62 and §45 (the crossing); the sentence "the horizon is fixed for
every n" was not found stated; place: → none.` **Hypotheses:** rate `1/2` (the scoreboard's table has `a^* = 4097` at rate `1/16`); `A` fixed,
i.e. one field and one `ε^*`; and the answer point itself, which the scoreboard calls bracketed, not pinned, until (O5). Then
`cn/A = n/160.08`, so `2^{s^*} = n/128` for every `n = 2^m`, `m ≥ 8` — in general the horizon is `2^{⌊\log_2(A/c)⌋}`: **at the answer point
`M = n/128` and the horizon is `μ_{128}`, `m' = 63`, whatever `n`.** As `n → ∞` the prize climbs the tower over one fixed horizon;
`M ≥ 2m' = 126` from `n = 2^{14}` on. If (Core) holds, the list at every level is the pull-back of the list at level `2`, a fixed finite
problem at conductor `256` (O026 §145).

**91.8 The two directions to infinity, and the hardest case** `[D]`.
- *Fibre to infinity, horizon fixed* (`M → ∞`): the free orbit has `M` members, the Galois group of the octave has order `M/2`, 91.6
  applies. Every tool strengthens.
- *Horizon to infinity, level fixed* (`M = 4`, `n' → ∞`): the pair count fails by `≈ M²m'`, 91.6 fails, the twist group on the polygon
  has order `2`, and `≈ 2^n` agreement sets are constrained by `M − 1 = 3` equations, each a determinant of size `≈ n/2`. The
  evaluation word is the reproducing kernel of the code at the half-point `x` moved to the upper half band by `χ`; the codeword
  lives in the lower half band; the agreement required is `N + 1` and interpolation gives `N − M + 1` for free. **The excess is `M`,
  bounded, while the density tends to `1/2`, the Nyquist threshold**: no argument that sees densities sees the statement. This is
  the most difficult case as mathematics; `(32, 4)` is its smallest member and the only conductor with data.
- *For the prize* the difficulty is at the bottom of its tower: level `2` over `μ_{128}` (where (Core₂) is false, the dense cores of
  §78.4 have no closed form, the census must be right to `2`–`3` bits, and accidents have one minor), and the levels `4, …, 64` over
  `μ_{128}`, which are in the regime `M < 2m'` and through which the fold induction passes.

**91.9 A measurement by stabiliser** `[T]`/`[D]` (scratch run `stabiliser_types.py`; level `4`, `n = 32`; the **set** `S` is classified,
not its error support). Round 7 of the lanes predicts three rates for small-field extras whose codeword is not even: `1/q` for
accidents of the base, `q^{−(M/2−1)}` when fixed by one reflection, `q^{−(M−1)}` for the trivial stabiliser. On the line `j = 3`, which
has no reflection, rung `4`: extras with no symmetry `282, 19, 13, 6, 5, 1` at `q = 97, 193, 257, 353, 449, 577` against
`\binom{32}{12}/q³ = 247, 31, 13, 5.1, 2.5, 1.2`. On the twist-condition line `j = 6`: at rung `5` every extra is fixed by a reflection
lift or of even type; at rung `4` the extras with no symmetry number `300, 137, 24, 55, 7, 11`, of which about `21` per rung-`5`
extra (`5, 4, 0, 2, 0, 0` of them) are paddings — an estimate, not a count — leaving `≈ 195, 53, 24, 13, 7, 11`, several times the
prediction at the larger primes. Unexplained there. A set of `15` points cannot be fixed by `a ↦ k − a` with `k` odd, so at rung `4` a
reflection-fixed extra is a `14`-point support with one padding point. The right test classifies the error support.

No open item changes. Nothing here bounds anything at the prize parameters. **The prize is not proved.**
