# The chain in five statements (2026-10-20)

Supersedes `notes/DIRECTION_HORIZON_LADDER_20261020.md` (same day): the same content, reorganised as five parametric statements and
written in standard terminology. A glossary at the end maps the repository's own terms to the standard ones; new text should use the
standard ones. Tags as in `AGENTS.md`: `[P]` proved, `[T]` computed exactly, `[M]` measured, `[C]` conjecture, `[D]` derived reading,
`[X]` retracted. **The prize is not proved.**

> **Revision (same day, evening), after the reviewer lane's audit.** Corrected: the single true minor `D_n` belongs to the margin-2
> cell, not margin 3 (margin 3 is a 2×3 window, two minors — framework §392.4); Statement 3 is stated for pull-back lines, with the
> general-line form given separately; the pull-back lemma transports lower bounds only, so safety must still be stated at every
> level; the Klein family's challenge value is a chord-product ratio, not a signed sum of roots of unity (the lattice form of
> Statement 5 holds for the pairing family only); "patterned" is defined with per-orbit-type pattern lists **and** a finite abelian
> charge (the global congruence); Conjecture A carries explicit growth constants; Conjecture B is normalised by all error sets of
> the cell; the count table is split into MCA and list columns, `(128, 3)` reads `2^{68.52}`; `terminal-lean` has leaves at agreement
> 129 and 130 only (a 131 arm must be added); citations §174(b)/§175 fixed; "nothing list-specific is open" withdrawn. The earlier
> text is not kept inline (this is a direction note, not a result note); the review is in the session record.

## 0. Parameters and the two quantities

Throughout: `F` a finite field with `b = log₂|F|`; `μ_N ⊂ F^×` the subgroup of `N`-th roots of unity, `N` a power of two; the
Reed–Solomon code `RS[F, μ_N, k]` of rate `ρ = k/N`; the target error `ε* = 2^{−128}`, so that the **allowance** is `ε*|F| = 2^{b−128}`.
A *line* is `{u + γw : γ ∈ F}` for two words `u, w`. For a radius `δ` write `t = ⌈(1 − δ)N⌉` for the agreement and `a = t − k ≥ 1` for the
**agreement margin** (the number of agreement positions beyond the dimension); `δ = 1 − ρ − a/N`. (This is the round note's "rung"
convention, rung = gap + 1; NS1003 §65 counts window length instead — spine §8.) The dihedral group of `μ_N` is written `Dih_N`.

Two quantities, both counts (ABF26 Def. 4.3 and Def. 2.8):

* `Λ_mca(N, a; ρ, F) := max_{u,w} #{γ : ∃ S, |S| ≥ k + a, u + γw agrees with a codeword on S, (u, w) does not agree with a pair of
  codewords on S}` — the maximal number of **bad challenges** of a line; `ε_mca(δ) = Λ_mca/|F|` exactly (`M.E0_mca_is_the_certificate_census`, Lean).
* `Λ_list(N, a; ρ, F) := max_f |{c ∈ RS : c agrees with f on ≥ k + a positions}|` — the maximal list size.

The grand challenges ask, per code, for the largest `δ` at which `Λ_mca ≤ ε*|F|` (resp. `Λ_list(C^{≡m}) ≤ ε*|F|`). The campaign's instance
is `F = F_r` (BLS12-381 scalar field, `b = 254.86`), `ρ = ½`, `n = 2^{20}`. Everything below is stated for general `(N, a, ρ, b)` and
specialised only at the end.

---

## 1. The five statements

### Statement 1 — the MCA error is a count of bad challenges `[P, Lean]` ⟨any linear code⟩

`ε_mca(C, δ) = max_ℓ #bad(ℓ)/|F|` with no union bound and no square-root loss; for every linear code the bad challenges of a line are
distinct values, at most one per agreement set (`M.bridge_census_is_error`, `TerminalLean.MCA.mcaBadCount_le_ncard_witness`).
Monotone in `δ`: a bad challenge at margin `a` is bad at every margin `≤ a` (`M.one_rung`). Interleaving does not change `ε_mca`
(Jo26, Thm 4.7), and does not change the list challenge below `|F| < 2^{256}` (a random projection is injective on a list of size
`⌊ε*|F|⌋ + 1` when `ε*²|F| + ε* < 2`, for every `m`; O026 §174(a)). *Nothing to change.*

### Statement 2 — attacks are monotone in the evaluation domain `[P]` ⟨any field containing μ_n⟩

**Pull-back lemma** (round note §176, harness `o026uk`). Let `n = P·n′`, `π: μ_n → μ_{n′}`, `x ↦ x^P`, and `C = RS[F, μ_n, Pk′]`,
`C′ = RS[F, μ_{n′}, k′]`. For a line `(U, W)` on `μ_{n′}` and its pull-back `(U∘π, W∘π)` on `μ_n`, and any `S₂ ⊆ μ_{n′}` with `|S₂| ≥ k′`:
agreement of `U + γW` with `C′` on `S₂` is equivalent to agreement of the pull-back with `C` on `π^{−1}(S₂)`, and likewise for joint
agreement of the pair (the polyphase components `A_i` of a codeword agreeing with a fibre-constant word on `P` distinct points of each
of `≥ k′` fibres vanish for `i ≥ 1`). Hence

> `Λ_mca(n, Pa; ρ, F) ≥ Λ_mca(n′, a; ρ, F)` and `ε_mca(RS[F, μ_n, ρn], δ) ≥ ε_mca(RS[F, μ_{n′}, ρn′], δ)` for every `n′ | n`, every `δ`,

with the `μ_P`-invariant agreement sets upstairs in bijection with the agreement sets downstairs (same `γ`). The list version
(codewords agreeing with `f` on `S₂` pull back injectively) is one line and is owed as a banked statement.

*Consequence for the style — lower bounds only.* Every attack is made on the smallest domain where its margin is visible and pulled
back; the deployed margin `a·n/N` is a line of bookkeeping. **Safety is not transported:** an upper bound at `μ_{2^{20}}` must hold for
every line there, and only pull-back (one-class) lines descend to a subgroup domain (framework §392.1/§394), each level leaving a
pair-poor top stratum. The reduction of safety to subgroup domains is therefore not a lemma but the strong form of Conjecture A below
(the old L1: every line rich enough to matter is, up to a carrier factor, a pull-back line).

### Statement 3 — one polynomial per cell `[P]` for pull-back lines; the general-line form ⟨any field containing μ_N⟩

For a line on `μ_N` and margin `a`, let `T ⊆ μ_N` be the **error set** (complement of the agreement set, `|T| = N/2 − a` at rate ½) and
`σ_T(x) = Π_{τ∈T}(1 − τx) = Σ_j (−1)^j e_j(T)x^j` its **error-locator polynomial**. The challenge `γ` is bad with agreement set `μ_N ∖ T`
iff the `2 × a` matrix of the line's two syndromes multiplied by `σ_T` and read in the top `a` positions has rank **exactly one** (rank
zero is correlated agreement, excluded by Def. 4.3).

* *Pull-back (one-class) lines.* The syndromes reduce to elementary symmetric polynomials of `T` (complement identity `σ_Tσ_{T^c} = 1 − x^N`),
  so the condition is the vanishing of `a − 1` fixed `2 × 2` minors in consecutive `e_j(T)`: **margin 2 — one minor**; at `N = 256`,
  rate ½, on 126-subsets, the one-class line's minor read through the polyphase rows is `D_n = e_{2n}e_{2n−3} − e_{2n−4}e_{2n+1}`
  (framework §389; the "model minor" `e_ne_{n−3} − e_{n−2}e_{n−1}` of §§381–383 is not it). **Margin 3 — two minors** of a `2 × 3` window
  on 125-subsets (framework §392.4, the deployed margin 8193). By dual Jacobi–Trudi and the bialternant formula each minor is a Schur
  polynomial `s_λ(T)` and `s_λ(T)·V(T) = det F_N[T, K]`, a minor of the `N`-point DFT matrix with a fixed column set `K` (an interval
  with holes; for `D_n` the holes are four apart). The challenge value is a ratio of two such minors.
* *General lines.* The `a − 1` conditions are `Σ_{i<j} p_{ij}M_{ij}(T) = 0` with `M_{ij}(T)` the `2 × 2` minors of the `a × (N/2)` matrix
  "multiply by `σ_T`, read the top `a` coefficients" — each a Schur polynomial — and `p_{ij}` the Plücker coordinates of the
  2-dimensional syndrome subspace of the line (fold-clock §10.9). A pull-back line has one nonzero `p_{ij}`.

Over `F_p` with `μ_N ⊂ F_p`, write `𝔭_p = (p, ζ_N − ρ_p)` for the degree-one prime of `Z[ζ_N]` above `p`. For a fixed line defined over
`Z[ζ_N]`: `T` carries a bad challenge over `F_p` ⟺ the conditions hold in `Z[ζ_N]/𝔭_p`; over **every** such field ⟺ they hold in `Z[ζ_N]`.
So every statement about a fixed line is made first in `Z[ζ_N]` and then reduced; the field enters **only** through one prime ideal.
The **characteristic-zero zero set** `Z₀(line)` is field-independent; the **excess zeros** modulo `𝔭_p` are the error sets in
`Z(line) mod 𝔭_p ∖ Z₀(line)`. (Chebotarev's theorem on roots of unity says `Z₀ = ∅` for prime `N` and one-class lines; for `N = 2^k` a
column shape admits exact zeros iff it is non-uniform across the cosets of some divisor — Alexeev–Cahill–Mixon 2012, Thm 9, as read
by lane I `[D]` — and the shapes of margins `≥ 2` are such shapes.)

### Statement 4 — the characteristic-zero zero set is orbit-patterned `[C]`, provable by one induction ⟨0⟩

**Definition (patterned family).** Fix `H ≤ Dih_N`. The `H`-orbits on `μ_N` fall into finitely many *types* (size and stabiliser). A
**pattern list** assigns to each orbit type a finite set of allowed intersections `T ∩ O` (subsets of `O` up to the stabiliser), and a
**charge** is a homomorphism from the pattern choices to a finite abelian group `G` (e.g. the sum of signed offsets mod `N`). The
`H`-patterned family `𝓕(H, patterns, charge, g₀)` is the set of `T` whose intersection with every orbit is an allowed pattern and whose
charge is `g₀`. Its count is a coefficient of a **generating function over orbits**, `Π_O P_{type(O)}(y, χ)` extracted at the character
`χ` of `G`, hence `≈ β_H^{N/|H|}` up to a factor `|G|^{−1}·poly(N)`. Both known families of exact zeros are of this form: the pairing
family (`H = {±1}`, patterns `{∅, O}` with a sign, charge `ΠY = −ε_L` i.e. a congruence mod `N/2` — O026 §157(b)), and the Klein family
(`H ≅ (Z/2)²` generated by the antipode and one reflection, patterns `∅` / a reflection pair / an antipodal pair / the full orbit, charge
the sum of signed offsets of the antipodal pairs mod `N` — the draft's "pin"; generating function `(1 + 3y + y²)^{N/4 − 1}`, growth
`(5/4)^{N/4}`).

> **Conjecture A (structure), refutable form.** There are constants `c(a)` (expected `c(a) ≤ a`) such that for every `N = 2^k` and every
> line defined over `Q(ζ_N)`, `|Z₀(line)| ≤ N^{c(a)}·max_{H, patterns, charge} |𝓕|`, the maximum over patterned families contained in
> `Z₀` of some pull-back line; and (strong form) every line with `|Z₀(line)| ≥ N^{−c(a)}·Λ_mca(N, a; Q(ζ_N))` is, up to a carrier factor, a
> pull-back line whose zero set is a union of patterned families. A refutation is a line at one `N ≤ 64` violating the inequality.

*Proof engine (one induction) `[D]`.* Frenkel's proof of Chebotarev's theorem reduces modulo the ramified prime `(1 − ζ)`, where every
root of unity becomes `1`, and descends `(1 − ζ)`-adically; it uses that a polynomial of degree `< N` over the residue field has fewer
roots at a nonzero point than nonzero coefficients. At `N = 2^k` the residue field is `F_2` and that lemma fails for polynomials in
`x²` (`(x+1)^{2^j} = x^{2^j} + 1`) — the Frobenius square, i.e. the pull-back of Statement 2 — with Lucas's theorem (`(1 + x)^m` has
`2^{s₂(m)}` nonzero coefficients) as the quantitative replacement (`M.digital_theorem`, the Lucas gate). The reading `[C]`: `Z₀` is the
set of configurations that pass every level of this descent, so Conjecture A is to be proved by **one induction on `k`** through the
`(1 − ζ)`-adic filtration (the framework's "turns"), with Laurent's theorem giving the structure (torsion points of a hypersurface lie on
finitely many torsion cosets), the torsion-coset criterion of fold-clock §83 classifying the positive-dimensional cosets (the orbit
families), and the sporadic zeros (dimension-one cosets, §85.3) as the base case. This single induction is meant to replace the
separate lemmas now in the repository (pairing lemma, two-singles lemma, reflection quadruples, mixed-stratum law, layer bounds,
linear/quadratic types). The exotic zoo at `N = 16` (§82: six seven-point sets with balanced pairwise sums and no symmetry) is the
known warning: if such sporadic zeros grow exponentially in `N`, the first clause fails and only the strong form's "maximum" clause can survive.

### Statement 5 — the reduction modulo `𝔭_p` adds no more than an explicit exceptional set allows `[P]` on the pairing family and two safety strata, `[C]` in general ⟨all `p ≡ 1 (mod N)` outside `E`⟩

For each cell `(N, a)` define the **exceptional set** `E(N, a) ⊂ {p ≡ 1 (mod N)}` as the primes at which some characteristic-zero
nonzero quantity of the cell lies in `𝔭_p`. Three facts:

* **The `(256, 2)` attack transfers with an explicit `E`.** On the pairing family the challenge value is `γ = e₁(Y)`, a signed sum of
  roots of unity, so two challenges coincide modulo `𝔭_p` iff a nonzero vector `α` of the box `{−2..2}^{82}×{−1,0,1}²` lies in `𝔭_p`. The
  power basis is trace-orthogonal, so `Σ_σ|σα|² = (N/2)‖α‖²` and by AM–GM `log₂|N(α)| ≤ (N/4)·log₂((N/2)·‖α‖²/(N/2)·…)`, concretely
  `≤ 64·log₂330 = 535.44` bits; a nonzero `α` therefore lies in at most two degree-one primes of `≥ 252` bits, and with `2^{192.57}` boxes
  up to sign, `|E_att ∩ [2^{252}, 2^{256})| ≤ 2^{193.6}` against `2^{229.43}` admissible primes: density `≤ 2^{−35.9}` (prime count by
  PNT in progressions `[D]`, the rest `[P]`, reviewed; harness owed). `E_att` is defined through prime ideals, hence Galois-closed:
  **the attack holds at every `p ∉ E_att` for every identification `g`; at `r` it holds for the certified `g₀`**
  (`M.star_prime_distinctness_at_bls12_381`). This linear form is **specific to families whose challenge value is a signed sum**; the
  Klein family's value is a chord-product ratio (draft §58.1), and its `E` is not derived.
* **Two safety strata whose only field input is a finite list transfer the same way.** The linear-type layer-2 carrier stratum at
  the deployed margin 8193 (`M.census_linear_type_layer_bound`, `≤ 11.42·C₁`) uses as field input a finite list (`≥ 8` statements:
  collinear triples, pair-plane lines, `τ`-fibres and their reflection identification, `e₁(c) ≠ 0`, `B_c(y) ≠ 0`, distinct `E`-points,
  charge cosets) of characteristic-zero nonzero elements of height `≤ 72^{128}`; its `E_lin` has density `≤ 2^{−139}` and `r ∉ E_lin` is
  the banked run. The coordinate line's bound (`M.conjugacy_lever_coordinate_line`, multi-place norm bound) has `E = ∅` but only from
  deployed margin `39 088` (`δ ≤ 0.4627`), one line and its reversal.
* **Excess zeros in general.** For a fixed one-class line at the horizon level (`N = 256`, one minor), Markov's inequality over the
  primes in a window gives `#excess ≤ 2^{126}` for all but a `2^{−103.8}` fraction of admissible primes (`M.mass_theorem_horizon_average`,
  holds_when: horizon level only); this is **per line**, and since the adversary chooses the line after the prime it is evidence, not a theorem for all lines.

> **Conjecture B (reduction).** For every cell `(N, a)` and every line of Conjecture A's strong form, the excess zeros modulo `𝔭_p`
> number at most `√|X|`, `X` the set of **all** error sets of the cell (at `(256, 2)`, `√|X| = 2^{125.8}` — fold-clock §65), for every
> `p ∉ E(N, a)` with `E` explicit. (A count of error sets bounds the distinct bad challenges from above, one challenge per set.)
> **Conjecture B′ (multiplicativity), the hope that makes B finite:** on a patterned family the minors factor over the orbits into
> local factors of bounded height — the prototype is the arc closed form, fold-clock §80, a product of `q`-integers with 2-power norm —
> so that a minor lies in `𝔭_p` only when one of finitely many small algebraic integers does, and `E` is a finite explicit list.

Under A (strong) + B the threshold radius is **computed**: `δ*(ρ, b) = max{1 − ρ − a/N : Λ_mca(N, a) ≤ 2^{b−128} for every N}` with
`Λ_mca` from the orbit generating functions plus the excess allowance; the instance theorem is "Conjecture A (a characteristic-zero
theorem) + `r ∉ E` (a finite certificate)". Without A, the field half falls back to the conditional theorem: safety at the instance
⟸ the square-root bound on the excess zeros of the two margin-3 minors at `r`, for all lines (the old L3 in its true-object form).

---

## 2. The count table (the object the five statements are about)

Rate ½ over `F_r`, allowance `2^{126.857}`. Lower bounds are attacks, upper bounds are safety; by Statement 2 every lower bound is also a
lower bound for the deployed code at margin `a·2^{20}/N`. Two columns, since margin 1 is trivial for MCA (every `(k+1)`-set gives a
bad challenge) but not for the list.

| `(N, a)` | `δ = ½ − a/N` | deployed margin | **MCA** lower bound | **MCA** upper bound | **list** lower bound | status |
|---|---|---|---|---|---|---|
| `(256, 2)` | `0.4922` | `8192` | `3^{82} = 2^{129.97}` — the pull-back of the 256-gon line `X^{129} + εX^{255}, X^{128}`; distinct mod `𝔭_r` by lattice enumeration | — | `≥` the same | **attacked** `[P]` (this refutes `terminal-lean`'s T4) |
| `(256, 3)` | `0.4883` | `12288` | Klein family `≥ 2^{143.08}/s` `[C]`; membership rule exact on 68 000 samples, no collisions in 68 000, per-orbit law confirmed at `N = 128` `[M]`; exact distinct count at `N = 64` running | — (partial strata only, at the deployed margin: coset-union `2.03·C₁`, linear-type layer 2 `≤ 11.42·C₁`) | | **decisive, open** |
| `(256, a ≥ 4)` | `≤ 0.4844` | `≥ 16384` | not examined | — | | open |
| `(128, 3)` | `0.4766` | `24576` | Klein family `≈ 492·C₁(64) = 2^{68.52}` | — | | far below allowance `[T]`/`[M]` |
| `(512, 1)` | `0.498` | `2048` | trivial | — | antipodal unions `C(255, 128) = 2^{250.67}` (KKH26 Cor. C.7) | attacked (list) `[P]`; dominated by the product-word list attack at deployed margin 8191 (O026 §175) |
| all cells with `δ ≤ 0.2929` | Johnson | — | — | field-free | — | **safe** `[P]` |

The threshold radius is the first `δ` from the top with no attacked cell at or above it *and* a safety bound for every line at it;
today that is Johnson unconditionally. The candidate above Johnson is wherever the `(256, a)` column goes quiet — at most `0.4883` if
the `(256, 3)` count holds.

---

## 3. What the five-statement form removes

* The three lemmas L1/L2/L3 and the margin table: replaced by one function `Λ(N, a)` with a lower and an upper bound per cell. L1
  ("rich lines are pull-back lines") is the strong form of Conjecture A; L2 is the orbit generating function; L3 is Statement 5.
* The list challenge as a second problem: the list is the same table read one column over (`|Λ_list(RS[k+1], u)| = Σ_γ |Λ_list(RS[k], u + γx^k)|`,
  O026 §174(b)), and interleaving is free (Statement 1). What stays list-specific: list safety at margin `a − 1` follows from CA safety of
  the **neighbouring code** `RS[k − 1]` at margin `a` (CS25 Thm 5.3; O026 §175), which is open as a statement about that code.
* The instance-shaped stratifications — O026 "layers" (number of unpaired sheets), linear/quadratic pencil "types", free-row/ideal
  pencils, model versus true minor: replaced by the symmetry group `H` of the error set, which is multiplicative over orbits and
  parametric in `N`.
* Lattice certificates "at `r`": each is the one line `r ∉ E(N, a)`, computed once per cell.
* Names: cite cells `(N, a)`, the five statements, and corpus ids; not section numbers or letters.

## 4. Style rules

1. Every statement carries `(N, a, ρ, b)` explicitly and a place tag ⟨any⟩ / ⟨0⟩ / ⟨p ∉ E⟩ / ⟨r⟩; a statement without `(N, a)` is bookkeeping.
2. From the general to the special: any linear code → RS on a 2-power subgroup → characteristic zero → all primes outside `E` → the instance.
3. From the smallest domain up: `N = 16, 32` exactly (minutes), then the induction on `k`; computation checks a closed form, it is never the argument.
4. One ring (`Z[ζ_N]`), one prime ideal (`𝔭_p`), one induction (on `k`, through the `(1 − ζ)`-adic filtration), one exceptional set per cell.
5. Attacks before safety: a lower bound that lowers the threshold gets its decisive computation within a day, before any safety work
   above it (the Klein family waited fifteen days).
6. Reviewer gate and harness gate on everything, the orchestrator's own derivations and direction notes included (this note needed 24 fixes).
7. Lean follows the same skeleton: `terminal-lean` is per-cell at `N = 256` with leaves at agreement 129 (O1/T1, T2) and 130 (T3–T5)
   = cells `(256, 1)` and `(256, 2)`; T4 (safety at 130) is refuted by the `(256, 2)` attack, so an arm at agreement 131 (cell `(256, 3)`)
   must be **added**; formalise Statement 2 once and parametrise the cell. `Proxigap/Challenges.lean`'s uniform predicates are a
   different, degenerate statement (Lemma 4.16 at a small-index smooth domain); the faithful per-code statements are
   `Proxigap.Domain.IsMCADeltaStar` / `IsDeltaStar` (grid versions for the "largest δ" clause, Remark 4.2), named with the paper's regime
   in `Proxigap/PerCodeChallenge.lean`.

## 5. Immediate work

1. The exact distinct count of the Klein family at `N = 64`, margin 3 (running), then its generating function at `N = 128`;
   this settles `(256, 3)` and with it the threshold candidate.
2. The generating functions per margin `a = 2, 3, 4, 5` derived from the window equations (which patterns satisfy them identically on
   an orbit type), verified at `N = 16, 32` — a closed form, not a table; the crossing at `b = 254.86` is its corollary.
3. Conjecture A's refutation test at `N ≤ 64` in the explicit-constant form (running); Conjecture B/B′ at `N = 16, 32` across all
   primes `≡ 1 (mod 16)` up to `2·10^6` (running).
4. Bank the explicit `E_att`, `E_lin` with a harness; bank the list version of Statement 2; add the 131 arm to `terminal-lean`.
5. Then the induction for Conjecture A, with the sporadic zeros as base case and the Klein family as the first non-trivial check.

---

## 6. Glossary — repository terms → standard terms

| repository term | standard term used here |
|---|---|
| rung `a` (= gap + 1), "agreement `κ + a`" (round-note convention; NS1003 §65 counts window length) | **agreement margin** `a = t − k`, agreement `t = k + a`, radius `δ = 1 − ρ − a/N` |
| answer point `δ*`, `a* = 8193` | **threshold radius** `δ*_C` (ABF26), deployed margin `a·n/N` |
| budget `B`, `ε*|F|` | **allowance** `ε*|F| = 2^{b−128}` |
| census, certificate census, E0 | **count of bad challenges**; `ε_mca = max_ℓ #bad/|F|` |
| certificate, hole set `T` | **bad challenge** `γ` with its **agreement set** `S` and **error set** `T = μ_N ∖ S` |
| locator `V_T`, records `e_j` | **error-locator polynomial** `σ_T`, its coefficients = **elementary symmetric polynomials** `e_j(T)` |
| window, window minor; model/true minor | **syndrome window** (the line's syndromes against `σ_T`); for pull-back lines a **Schur polynomial** `s_λ(T)` = a **minor of the DFT matrix** `F_N[T, K]`; the true minor `D_n` is the margin-2 one-class minor, the model minor is not the prize's |
| horizon, horizon polygon, level `N` | **subgroup domain** `μ_N`, the subcode `RS[F, μ_N, ρN]` |
| fold, polyphase rows, sheets | **pull-back along the power map** `x ↦ x^P`; **polyphase components**; the **fibre** of the squaring map (antipodal pair `{x, −x}`) |
| carrier line `c(X)·U(X^M)`, one-class line `X^r·(pull-back)`, pencil | **pull-back line** times a **carrier factor** `c(X)` (`deg c < M`, its roots are punctures); a line `u + γw` |
| clique layer, clique union | **coset-union error sets** (unions of fibres of `π`), the `μ_P`-invariant stratum |
| twist, singles, mirror pair, Klein orbit, mixed stratum, pin rule | **`H`-patterned** error sets for `H ≤ Dih_N` with a **charge** (a finite abelian constraint on the orbit choices); the Klein family; its pin = the charge |
| exact half / field half; accidents | **characteristic-zero zero set** `Z₀` / **excess zeros modulo** `𝔭_p` |
| the prime `𝔭_r`, (★′) | the **degree-one prime** `(r, ζ_N − ρ_r)` of `Z[ζ_N]`; **distinctness of challenge values modulo `𝔭_r`** (a short-vector statement in the ideal lattice, for signed-sum values) |
| turns, first/second turn, 2-adic ladder | the **`(1 − ζ)`-adic filtration**; **Frenkel's descent** at order `2^k`; **Lucas's / Kummer's theorems** |
| subtorus criterion, special subtori | **torsion cosets** (Laurent's theorem, Manin–Mumford for tori) |
| mass theorem, averaged theorem | **first-moment (Markov) bound averaged over primes in a window**, per fixed line |
| conjugacy lever | **multi-place norm bound** (product formula + AM–GM over embeddings) |
| crystal prime | **generalised Fermat prime** `y^{N/2} + 1` |
| (H) | the conjectured **square-root bound on the excess zeros** modulo `𝔭_r`, over all error sets of the cell |
| (SP1), (SP2) | **Conjecture A** (structure), **Conjecture B / B′** (reduction / multiplicativity) |
| horizon ladder | the **count table** `Λ(N, a)` |
| general-first | **from the general to the special** |

**The prize is not proved.** What is proved is Statements 1–2, Statement 3 for pull-back lines, and the instance cells marked `[P]`;
Statements 4–5 are the work.
