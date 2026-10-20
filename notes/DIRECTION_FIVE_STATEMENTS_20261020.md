# The chain in five statements (2026-10-20)

Supersedes `notes/DIRECTION_HORIZON_LADDER_20261020.md` (same day): the same content, reorganised as five parametric statements and
written in standard terminology. A glossary at the end maps the repository's own terms to the standard ones; new text should use the
standard ones. Tags as in `AGENTS.md`: `[P]` proved, `[T]` computed exactly, `[M]` measured, `[C]` conjecture, `[D]` derived reading,
`[X]` retracted. **The prize is not proved.**

## 0. Parameters and the two quantities

Throughout: `F` a finite field with `b = log₂|F|`; `μ_N ⊂ F^×` the subgroup of `N`-th roots of unity, `N` a power of two; the
Reed–Solomon code `RS[F, μ_N, k]` of rate `ρ = k/N`; the target error `ε* = 2^{−128}`, so that the **allowance** is `ε*|F| = 2^{b−128}`.
A *line* is `{u + γw : γ ∈ F}` for two words `u, w`. For a radius `δ` write `t = ⌈(1 − δ)N⌉` for the agreement and `a = t − k ≥ 1` for the
**agreement margin** (the number of agreement positions beyond the dimension); `δ = 1 − ρ − a/N`.

Two quantities, both counts (ABF26 Def. 4.3 and Def. 2.8):

* `Λ_mca(N, a; ρ, F) := max_{u,w} #{γ : ∃ S, |S| ≥ k + a, u + γw agrees with a codeword on S, (u, w) does not agree with a pair of
  codewords on S}` — the maximal number of **bad challenges** of a line; `ε_mca(δ) = Λ_mca/|F|` exactly (`M.E0_mca_is_the_certificate_census`, Lean).
* `Λ_list(N, a; ρ, F) := max_f |{c ∈ RS : c agrees with f on ≥ k + a positions}|` — the maximal list size.

The grand challenges ask for the largest `δ` at which `Λ_mca ≤ ε*|F|` (resp. `Λ_list(C^{≡m}) ≤ ε*|F|`), per code. The campaign's instance
is `F = F_r` (BLS12-381 scalar field, `b = 254.86`), `ρ = ½`, `n = 2^{20}`. Everything below is stated for general `(N, a, ρ, b)` and
specialised only at the end.

---

## 1. The five statements

### Statement 1 — the MCA error is a count of bad challenges `[P, Lean]` ⟨any linear code⟩

`ε_mca(C, δ) = max_ℓ #bad(ℓ)/|F|` with no union bound and no square-root loss; for every linear code the bad challenges of a line are
distinct values, at most one per agreement set (`M.bridge_census_is_error`, `TerminalLean.MCA.mcaBadCount_le_ncard_witness`).
Monotone in `δ`: a bad challenge at margin `a` is bad at every margin `≤ a` (`M.one_rung`). Interleaving does not change `ε_mca`
(Jo26, Thm 4.7), and does not change the list challenge below `|F| < 2^{256}` (a random projection is injective on a list of size
`ε*|F|` when `ε*²|F| < 1`; O026 §174(a)). *Nothing to change.*

### Statement 2 — the error is monotone in the evaluation domain `[P]` ⟨any field containing μ_n⟩

**Pull-back lemma** (round note §176, harness `o026uk`). Let `n = P·n′`, `π: μ_n → μ_{n′}`, `x ↦ x^P`, and `C = RS[F, μ_n, Pk′]`,
`C′ = RS[F, μ_{n′}, k′]`. For a line `(U, W)` on `μ_{n′}` and its pull-back `(U∘π, W∘π)` on `μ_n`, and any `S₂ ⊆ μ_{n′}` with `|S₂| ≥ k′`:
agreement of `U + γW` with `C′` on `S₂` is equivalent to agreement of the pull-back with `C` on `π^{−1}(S₂)`, and likewise for joint
agreement of the pair. (Proof: the polyphase components `A_i` of a codeword `A = Σ_{i<P} X^iA_i(X^P)` that agrees with a fibre-constant
word on `P` distinct points of each of `≥ k′` fibres vanish for `i ≥ 1`.) Hence

> `Λ_mca(n, Pa; ρ, F) ≥ Λ_mca(n′, a; ρ, F)` and `ε_mca(RS[F, μ_n, ρn], δ) ≥ ε_mca(RS[F, μ_{n′}, ρn′], δ)` for every `n′ | n`, every `δ`,

with the `μ_P`-invariant agreement sets upstairs in bijection with the agreement sets downstairs (same `γ`). *Consequence for the
style:* every lower bound is proved on the smallest domain where its margin is visible and pulled back; **no statement needs to be
made at `n = 2^{20}`** — the deployed margin `a·n/N` is a line of bookkeeping. The subgroup domains that matter are `N ≤ 512`, `a ≤ 4`.

### Statement 3 — one polynomial per cell `[P]` ⟨any field containing μ_N⟩

For a line on `μ_N` and margin `a`, let `T ⊆ μ_N` be the **error set** (the complement of the agreement set) and
`σ_T(x) = Π_{τ∈T}(1 − τx) = Σ_j (−1)^j e_j(T) x^j` its **error-locator polynomial**, `e_j` the elementary symmetric polynomials. A
challenge `γ` is bad with agreement set `μ_N ∖ T` iff the `a`-row **syndrome window** of `σ_T` has rank one — for `a = 2` one
`2 × 2` minor `D_{N}(T)` of consecutive `e_j`, for `a = 3` the two minors of a `2 × 3` window, and so on. By the dual Jacobi–Trudi and
bialternant formulas each such minor is a Schur polynomial `s_λ(T)` and `s_λ(T)·V(T) = det F_N[T, K]`, a minor of the `N`-point DFT
matrix with row set `T` and a fixed column set `K` (an interval with holes; for the rate-½ margin-3 line the true minor is
`D_n = e_{2n}e_{2n−3} − e_{2n−4}e_{2n+1}`, holes four apart — framework §389, fold-clock §81). The challenge value `γ` is a ratio of two
such minors. Over `F_p` with `μ_N ⊂ F_p`, write `𝔭_p = (p, ζ_N − ρ_p)` for the degree-one prime of `Z[ζ_N]` above `p`; then

> `T` carries a bad challenge over `F_p` ⟺ `D(T) ∈ 𝔭_p`, and `T` carries one over **every** such field ⟺ `D(T) = 0` in `Z[ζ_N]`.

*Consequence:* every statement is made first in `Z[ζ_N]` and then reduced; the field enters **only** through one prime ideal. The
**characteristic-zero zero set** `Z₀(N, a) := {T : D(T) = 0}` is field-independent; the **excess zeros** modulo `𝔭_p` are
`{T ∉ Z₀ : D(T) ∈ 𝔭_p}`. (Chebotarev's theorem on roots of unity says `Z₀ = ∅` for prime `N`; for `N = 2^k` it is non-empty exactly for
the column shapes that are non-uniform across the cosets of some divisor — Alexeev–Cahill–Mixon 2012, Thm 9 — and the true-minor
shape is such a shape.)

### Statement 4 — the characteristic-zero zero set is orbit-patterned `[C]`, provable by one induction ⟨0⟩

Let `D_N` be the dihedral group of `μ_N` (rotations and the reflections `x ↦ cx^{−1}`), and for a subgroup `H ≤ D_N` call an error
set `T` **`H`-patterned** if, for every `H`-orbit `O`, the intersection `T ∩ O` belongs to a fixed finite list of allowed *patterns*
(subsets of `O` up to the `H`-action), the same list for every orbit. For such sets the count is a **transfer-matrix / generating
function over orbits**: `Π_O P_O(y)`, hence `≈ β^{N/|H|}` with `β` the growth constant of the pattern polynomial. The two known
families of exact zeros are of this form: unions of antipodal pairs (`H = {±1}`, the pattern list `{∅, O}`, count `C(N/2, ·)`), and the
Klein-group sets of the mixed stratum (`H ≅ (Z/2)²`, patterns `∅`, a reflection pair, an antipodal pair, the full orbit, one linear
congruence mod `N` on the antipodal choices; generating function `(1 + 3y + y²)^{N/4 − 1}`, growth `(5/4)^{N/4}`).

> **Conjecture A (structure).** For every `N` and `a`, `Z₀(N, a)` is, up to a set of size polynomial in `N`, a union of
> `H`-patterned families for subgroups `H ≤ D_N`, and the maximal count over lines is attained on an `H`-patterned family;
> consequently `Λ_mca(N, a; ρ, Q(ζ_N))` is given by an explicit orbit generating function.

*Proof engine (one induction).* Frenkel's proof of Chebotarev's theorem reduces modulo the ramified prime `(1 − ζ)`, where every root
of unity becomes `1`, and descends `(1 − ζ)`-adically; it uses that a polynomial of degree `< N` over the residue field has fewer
roots at a nonzero point than nonzero coefficients. At `N = 2^k` the residue field is `F_2` and that lemma fails exactly for
polynomials in `x²` — the Frobenius square, i.e. the pull-back of Statement 2 — with Lucas's theorem (`(1 + x)^m` has `2^{s₂(m)}`
nonzero coefficients) as the correct replacement. So `Z₀` is the set of fixed points of Frenkel's descent at order `2^k`, and
Conjecture A is to be proved by **one induction on `k`** through the `(1 − ζ)`-adic filtration (the framework's "turns"; the torsion-coset
criterion of fold-clock §83 is its all-levels form, Laurent's theorem the reason only torsion cosets can appear), with the sporadic
zeros (dimension-one torsion cosets, §85.3) as the base case. This single induction is meant to replace the separate lemmas now in
the repository (pairing lemma, two-singles lemma, reflection quadruples, mixed-stratum law, layer bounds, linear/quadratic types).

*Refutation test:* a line on `μ_N`, `N ≤ 64`, whose bad-challenge count exceeds every `H`-patterned family's by more than a polynomial
factor. Cheap; to be run before the proof is attempted.

### Statement 5 — the reduction modulo `𝔭_p` adds no more than an explicit exceptional set allows `[P]` on patterned lines, `[C]` in general ⟨all `p ≡ 1 (mod N)` outside `E`⟩

For each cell `(N, a)` define the **exceptional set** `E(N, a) ⊂ {p ≡ 1 (mod N)}` as the primes at which some characteristic-zero
nonzero quantity of the cell lies in `𝔭_p`. Three facts, all parametric:

* **Lower bounds (attacks) transfer with an explicit `E`.** On an `H`-patterned family the challenge value is a signed sum of roots
  of unity, so two challenges coincide modulo `𝔭_p` iff a vector of an explicit box of `Z[ζ_N]` lies in `𝔭_p`; by the trace form and
  AM–GM, a nonzero box vector of height `h` lies in at most `log₂N(α)/b ≤ (N/4)·log₂(2h²·…)/b` degree-one primes of `b` bits, so
  `|E|` is bounded by (box size)·(that count). For the rate-½ margin-2 line at `N = 256`: `|E_att ∩ [2^{252}, 2^{256})| ≤ 2^{193.6}`
  against `2^{229.4}` admissible primes, density `≤ 2^{−35.9}`; `r ∉ E_att` is the certified lattice enumeration
  (`M.star_prime_distinctness_at_bls12_381`). (Reviewed 2026-10-20; harness owed.)
* **Upper bounds whose only field input is a finite list transfer the same way.** The linear-type layer bound at `N = 256`
  (`M.census_linear_type_layer_bound`) uses as field input only finitely many characteristic-zero nonzero minors and differences;
  its `E_lin` has density `≤ 2^{−139}`. The coordinate line's bound (`M.conjugacy_lever_coordinate_line`, the multi-place norm bound)
  has `E = ∅`.
* **Excess zeros in general.** For a fixed line defined over `Z[ζ_N]`, Markov's inequality over the primes in a window gives
  `#{T ∉ Z₀ : D(T) ∈ 𝔭_p} ≤ 2^{126}` for all but a `2^{−103.8}` fraction of admissible primes (`M.mass_theorem_horizon_average`); this is
  **per line**, and since the adversary chooses the line after the prime it does not give a statement for all lines.

> **Conjecture B (reduction).** For every cell `(N, a)` and every `H`-patterned line, the number of excess zeros modulo `𝔭_p` is at
> most `√|X|` (`X` the family) for `p ∉ E(N, a)`, with `E` explicit; and if Conjecture A holds in the strong form "every line whose
> count is within the allowance of the maximum is `H`-patterned", this is the whole field half.

Under A + B the threshold radius is **computed**: `δ*(ρ, b) = max{1 − ρ − a/N : Λ_mca(N, a) ≤ 2^{b−128} for every N}` with `Λ_mca`
from the orbit generating functions, and the instance theorem is "Conjecture A (a characteristic-zero theorem) + `r ∉ E` (a finite
certificate)". Without A, Statement 5 falls back to the conditional theorem: safety at the instance ⟸ one conjectured square-root
bound on the excess zeros of the true minor at `r` (fold-clock §65, stated on the true minor).

---

## 2. The count table (the object the five statements are about)

`Λ(N, a)` at rate ½ over `F_r` (allowance `2^{126.857}`); lower bounds are attacks, upper bounds are safety; by Statement 2 every row is
also a row of the deployed code at margin `a·2^{20}/N`.

| `(N, a)` | `δ = ½ − a/N` | deployed margin | lower bound | upper bound | status |
|---|---|---|---|---|---|
| `(256, 2)` | `0.4922` | `8192` | `3^{82} = 2^{129.97}` (monomial line `x^{k+M} + εx^{n−M}, x^k`; distinct mod `𝔭_r` by lattice enumeration) | — | **attacked** `[P]` |
| `(256, 3)` | `0.4883` | `12288` | Klein-patterned family `≥ 2^{143.08}/s` `[C]`; its membership rule exact on 68 000 samples, no collisions in 68 000, per-orbit law confirmed at `N = 128` `[M]`; exact distinct count at `N = 64` running | coset-union part `2.03·C₁`; linear-type part `≤ 11.42·C₁`; patterned families with `≥ 3` reflection pairs uncounted | **decisive, open** |
| `(256, a ≥ 4)` | `≤ 0.4844` | `≥ 16384` | not examined | — | open |
| `(128, 3)` | `0.4766` | `24576` | Klein family `≈ 492·C₁(64) = 2^{68.8}` | — | far below allowance `[M]` |
| `(512, 1)` | `0.498` | `2048` | list `C(255, 128) = 2^{250.7}` (antipodal unions, KKH26 Cor. C.7) | — | attacked (list) `[P]` |
| all cells with `δ ≤ 0.293` | Johnson | — | — | field-free | **safe** `[P]` |

The threshold radius is the first `δ` from the top with no attacked cell at or above it *and* a safety bound for every line at it;
today that is Johnson unconditionally, and the candidate above Johnson is wherever the `(256, a)` column goes quiet — at most
`0.4883` if the `(256, 3)` count holds.

---

## 3. What the five-statement form removes

* The three lemmas L1/L2/L3 and the margin table: replaced by one function `Λ(N, a)` with a lower and an upper bound per cell. L1
  ("rich lines are pull-backs of subgroup lines") is a corollary of Conjecture A; L2 is the orbit generating function; L3 is Statement 5.
* The list challenge as a second problem: the list is the same table read one column over (`|Λ_list(RS[k+1], u)| = Σ_γ |Λ_list(RS[k], u + γx^k)|`,
  O026 §175), and interleaving is free (Statement 1).
* The instance-shaped stratifications — O026 "layers" (number of unpaired sheets), linear/quadratic pencil "types", free-row/ideal
  pencils, model versus true minor: replaced by the symmetry group `H` of the error set, which is multiplicative over orbits and
  parametric in `N`.
* Lattice certificates "at `r`": each is the one line `r ∉ E(N, a)`, computed once per cell.
* Names: cite cells `(N, a)`, the five statements, and corpus ids; not section numbers or letters.

## 4. Style rules

1. Every statement carries `(N, a, ρ, b)` explicitly and a place tag ⟨any⟩ / ⟨0⟩ / ⟨p ∉ E⟩ / ⟨r⟩; a statement without `(N, a)` is bookkeeping.
2. From the general to the special: any linear code → RS on a 2-power subgroup → characteristic zero → all primes outside `E` → the instance.
3. From the smallest domain up: `N = 16, 32` exactly (minutes), then the induction on `k`; computation checks a cell, it is never the argument.
4. One ring (`Z[ζ_N]`), one prime ideal (`𝔭_p`), one induction (on `k`, through the `(1 − ζ)`-adic filtration), one exceptional set per cell.
5. Attacks before safety: a lower bound that lowers the threshold gets its decisive computation within a day, before any safety work
   above it (the Klein family waited fifteen days).
6. Reviewer gate and harness gate on everything, the orchestrator's own derivations included.
7. Lean follows the same skeleton: `terminal-lean` is already per-cell at `N = 256` (obligations at agreement 129/130/131 = cells
   `(256, 1), (256, 2), (256, 3)`); formalise Statement 2 once and parametrise the cell, and the deployed statement is a corollary.
   `Proxigap/Challenges.lean`'s uniform predicates are a different, degenerate statement (Lemma 4.16 at a small-index smooth domain);
   the faithful per-code statements are `Proxigap.Domain.IsMCADeltaStar` / `IsDeltaStar` (grid versions for the "largest δ" clause,
   Remark 4.2), named with the paper's regime in `Proxigap/PerCodeChallenge.lean` (added 2026-10-20).

## 5. Immediate work

1. The exact distinct count of the Klein-patterned family at `N = 64`, margin 3 (running), then its generating function at `N = 128`;
   this settles `(256, 3)` and with it the threshold candidate.
2. Fill `(256, a)` for `a = 4, 5` with the same machinery; restate the parametric law `δ*(ρ, b)`.
3. Run Conjecture A's refutation test at `N ≤ 64`.
4. Bank the explicit `E_att`, `E_lin` with a harness; fix `Proxigap/Challenges.lean`; update `terminal-lean`'s obligation status
   (T4 is refuted by the `(256, 2)` attack; the live arm is safety at agreement 131, now challenged).
5. Then the induction for Conjecture A, with the sporadic zeros as base case and the Klein family as the first non-trivial check.

---

## 6. Glossary — repository terms → standard terms

| repository term | standard term used here |
|---|---|
| rung `a` (= gap + 1), "agreement `κ + a`" | **agreement margin** `a = t − k`, agreement `t = k + a`, radius `δ = 1 − ρ − a/N` |
| answer point `δ*`, `a* = 8193` | **threshold radius** `δ*_C` (ABF26), deployed margin `a·n/N` |
| budget `B`, `ε*|F|` | **allowance** `ε*|F| = 2^{b−128}` |
| census, certificate census, E0 | **count of bad challenges**; `ε_mca = max_ℓ #bad/|F|` |
| certificate, hole set `T` | **bad challenge** `γ` with its **agreement set** `S` and **error set** `T = μ_N ∖ S` |
| locator `V_T`, records `e_j` | **error-locator polynomial** `σ_T`, its coefficients = **elementary symmetric polynomials** `e_j(T)` |
| window, window minor, model/true minor | **syndrome window**; a **Schur polynomial** `s_λ(T)` = a **minor of the DFT matrix** `F_N[T, K]` with column set `K` |
| horizon, horizon polygon, level `N` | **subgroup domain** `μ_N`, the subcode `RS[F, μ_N, ρN]` |
| fold, polyphase rows, sheets | **pull-back along the power map** `x ↦ x^P`; **polyphase components**; the **fibre** of the squaring map (antipodal pair `{x, −x}`) |
| carrier line, one-class line, pencil | **pull-back line** (a line on `μ_n` pulled back from `μ_{n′}`); a line `u + γw` |
| clique layer, clique union | **coset-union error sets** (unions of fibres of `π`), the `μ_P`-invariant stratum |
| twist, singles, mirror pair, Klein orbit, mixed stratum, pin rule | error sets that are **`H`-patterned** for `H ≤ D_N` (dihedral group); the Klein-group family; one **linear congruence** on the orbit choices |
| exact half / field half; accidents | **characteristic-zero zero set** `Z₀` / **excess zeros modulo** `𝔭_p` |
| the prime `𝔭_r`, (★′) | the **degree-one prime** `(r, ζ_N − ρ_r)` of `Z[ζ_N]`; **distinctness of challenge values modulo `𝔭_r`** (a short-vector statement in the ideal lattice) |
| turns, first/second turn, 2-adic ladder | the **`(1 − ζ)`-adic filtration**; **Frenkel's descent** at order `2^k`; **Lucas's / Kummer's theorems** |
| subtorus criterion, special subtori | **torsion cosets** (Laurent's theorem, Manin–Mumford for tori) |
| mass theorem, averaged theorem | **first-moment (Markov) bound averaged over primes in a window** |
| conjugacy lever | **multi-place norm bound** (product formula + AM–GM over embeddings) |
| crystal prime | **generalised Fermat prime** `y^{N/2} + 1` |
| (H) | the conjectured **square-root bound on the excess zeros** modulo `𝔭_r` |
| (SP1), (SP2) | **Conjecture A** (structure), **Conjecture B** (reduction) |
| horizon ladder | the **count table** `Λ(N, a)` |
| general-first | **from the general to the special** |

**The prize is not proved.** What is proved is Statements 1–3 and the instance cells marked `[P]`; Statements 4–5 are the work.
