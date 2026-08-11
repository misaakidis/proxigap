# THE BROKEN GATE: the kill conjecture attacked — and REFUTED, by this attack, one round after I
# registered it. Then repaired into a theorem that is better than what it replaces. **Theorem 117
# (antisymmetry and parity, [P]): the negacyclic autocorrelation is antisymmetric, `\tilde A(m−d) =
# −\tilde A(d)`, `\tilde A(m/2) = 0`, so `Δ = 2Σ_{d<m/2}Q(d)^2` is ALWAYS EVEN, with the parity floor
# `Δ ≥ 2·\#\{\text{folded difference classes of odd multiplicity}\}`. The gates sharpen to
# `150/70/18`.** **Theorem 118 (THE REFUTATION, [P+M]): the registered conjecture
# `Δ_{\min}(w{=}16, m{=}128) > 19` is FALSE. Constructively: support in `2^sℤ` collapses the problem to
# the ring of size `m/2^s` with `Δ` EXACTLY preserved (the conjugate profile repeats `2^s`-fold).
# Exhaustive enumeration at the subgroup `8ℤ` (`2^{16}` sign patterns) gives min `32`; but annealing at
# the `4ℤ` level (weight `16` of `32` slots) found `Δ = 10`, VERIFIED exactly in the `m=128` ring:**
# > **a weight-16 ternary negacyclic vector with `Δ = 10 ≤ 18` exists. The kill conjecture is dead.**
# **The general-support annealer that motivated the conjecture had found `40`; the true minimum is
# `≤ 10` — a `4×` miss. Its ground states hide in measure-zero 2-adic subfamilies that random moves
# never reach. Last round's judgement "close enough that the conjecture needs a proof, not more search"
# was wrong on both counts, and I am owning it: structured search refuted it in one round.**
# **Theorem 119 (THE REPAIR — the mixed-parity theorem, [P]): every accident vector at the critical
# rung, at EVERY weight `w ≤ 128`, has support meeting BOTH parities. Proof: support `⊆ a + 2ℤ` gives
# `V = x^aW(x^2)`, so `\mathcal N(V) = \mathcal N_{64}(W)^2` up to a unit — every odd `v_q` is EVEN.
# But an accident has `v_p(\mathcal N) = 1` exactly (no double accidents at any weight, Thm 107(d)).
# Contradiction. VERIFIED on the `Δ=10` witness with exact integers: `\mathcal N_{128}(V) =
# \mathcal N_{32}(W)^4`, odd part an exact fourth power.** **So every gate-passing vector found — all
# of them on the 2-adic tower — is unconditionally NOT an accident. The frustration dichotomy is now a
# THEOREM on the tower: 2-adic structure simultaneously minimizes `Δ` and annihilates
# accident-eligibility, because it forces the norm to be a perfect power and accidents need
# `p`-valuation exactly one.**
# **Theorem 120 (the corrected conjecture, re-registered with its failure mode documented, [M]):
# `Δ_{\min} > 18` over MIXED-PARITY weight-16 vectors — the accident-eligible class. Evidence: the
# 2-adic ladder measured `8ℤ: 32` (exact), `4ℤ: ≤ 10`, `2ℤ: ≤ 32`, `\textbf{mixed:} ≤ 42`; one point
# moved off the subgroup with signs exhaustively re-optimized: `54`; genuine 2-cosets (exhaustive,
# affine-reduced): `96`; mixed-parity annealing: `48`. Everything eligible sits `≥ 42`, a `2.3×`
# margin over the gate — but that is what I said last time, and the correction this round earned is:
# the margin is an observation, not evidence of a proof.**
#
# **BIT-GAIN 0.0000. A registered conjecture killed by its own attack round, a structure theorem
# gained (mixed parity at all weights — the program's second unconditional constraint on the accident
# set after `w ≥ 16`), and the corrected conjecture registered with a documented blind spot.**

*Round output. **[P]** proved, **[M]** measured (`experiments/kill_dense16.py`: exhaustive subgroup
level; `experiments/kill_cosets.py`: exhaustive 2-coset and 4-coset families, affine-reduced;
`experiments/kill_ladder.py`: the 2-adic ladder; `experiments/kill_verify.py`,
`experiments/kill_perturb.py`: exact big-ring verification, integer norm identities, island
perturbation). Attacks the registered conjecture of `ORCH_the_glassy_rung.md` §3. No subagents used.*

---

## 1. Theorem 117 — antisymmetry, parity, and the sharpened gates **[P]**

Each ordered support pair `(i,j)`, `i > j`, difference `δ`, contributes `+ε_iε_j` to `\tilde A(δ)` and
`−ε_iε_j` to `\tilde A(m−δ)` (the wrap passes through `ζ^m = −1`). Hence

> **`\tilde A(m−d) = −\tilde A(d)`, `\tilde A(m/2) = 0`, and `Δ = 2Σ_{d=1}^{m/2−1}Q(d)^2 ∈ 2ℤ`**,
> `Q(d) := \tilde A(d)`; and since `Q(d) ≡ N(d) \bmod 2` (`N(d)` = pairs in folded class `d`),
> **`Δ ≥ 2·\#\{d : N(d)\ \text{odd}\}`.**

The distance-`m/2` self-cancellation of Thm 115 is the `d = m/2` case. Gates: `151/71/19 → 150/70/18`.

## 2. Theorem 118 — the refutation **[P + M]**

**The collapse.** If `\mathrm{supp}(v) ⊆ 2^sℤ`, then `V(x) = W(x^{2^s})` with `W` in the ring of size
`m' = m/2^s`, and the conjugate profile of `V` is the profile of `W` repeated `2^s`-fold — so the
variance, i.e. `Δ`, is *exactly preserved*. Structured supports live in strictly smaller, sometimes
exhaustible worlds:

| level | problem | search | **min `Δ`** |
|---|---|---|---|
| `8ℤ` | dense `±1` negacyclic, length 16 | **exhaustive** (`2^{16}`) | **32** (512 states; spectrum `32,64,96,…`) |
| `4ℤ` | weight 16 of 32 | annealed, 32 runs | **10** *(12 more runs: `10,12,12,12,14,…`)* |
| `2ℤ` | weight 16 of 64 | annealed | 32 |
| 2-coset `16ℤ∪(a{+}16ℤ)`, `a∈\{1,2,4\}` | affine-reduced, **exhaustive** signs | | 96 |
| 4-coset of `32ℤ`, all 330 affine classes | **exhaustive** signs | | 32 (only at the subgroup) |

**The witness.** `W` at `m' = 32`: support/signs
`\{0^+,1^-,8^-,9^-,13^+,14^-,15^+,16^-,17^-,21^-,22^-,25^-,26^-,27^+,29^+,30^+\}`, embedded as
`V(x) = W(x^4)` at `m = 128`, **exact big-ring `Δ = 10`** (independent `O(w^2)` integer routine).

> ### THE REGISTERED CONJECTURE IS FALSE
> `Δ_{\min}(16, 128) ≤ 10 < 19`. The `t=3` gate (`Δ ≤ 18`) is passable by ternary vectors.

**The post-mortem, owned.** The conjecture rested on a general-support annealer reaching `40` and a
"`2×` gap". The true minimum is `≤ 10`: the annealer missed by `4×` because the flat states concentrate
on 2-adic subfamilies of measure zero in support space (probability a random 16-set lies in `4ℤ`:
`\binom{32}{16}/\binom{128}{16} ≈ 2^{-32}`), which single-point moves essentially never enter. **Glassy
landscapes defeat naive annealing precisely when the ground states are symmetric — and I converted a
search artifact into a registered conjecture with one round of hesitation instead of the required
adversarial search of structured families.** The banked lesson is the search-side twin of the regime
rule: *before trusting a search-based floor, enumerate the symmetric subfamilies the search cannot
reach.*

*(Also measured, a small surprise with a use later: the flatness optimum over levels is NON-monotone —
`32, 10, 32` at `8ℤ, 4ℤ, 2ℤ` — with the sweet spot at half-density `16`-of-`32`, where support freedom
and ring smallness balance.)*

## 3. Theorem 119 — the repair: the mixed-parity theorem **[P]**

> **Every accident vector at the critical rung — at every weight `w ≤ 128` — has support meeting both
> parities.**

*Proof.* Suppose `\mathrm{supp}(v) ⊆ a + 2ℤ`. Then `V(ζ) = ζ^aW(ζ^2)` with `W` ternary in the ring of
size 64, so `\mathcal N(V) = \mathcal N(ζ^a)·\mathcal N_{64}(W)^2 = ±\mathcal N_{64}(W)^2`: **every odd
prime valuation of `\mathcal N(V)` is even.** But an accident satisfies `p \mid \mathcal N` with
`p^2 ∤ \mathcal N` — Thm 107(d)'s no-double-accident argument needs `w ≥ p^{4/m} = 236 > 128`, so it
covers *every* weight — i.e. `v_p(\mathcal N) = 1`, odd. Contradiction. ∎

**Verified on the witness with exact integers:** `\mathcal N_{32}(W) = 13422610210522922242 = 2·(odd)`,
`\mathcal N_{128}(V) = \mathcal N_{32}(W)^4` exactly, odd part an exact fourth power. (A float
fourth-root check first said "no" — 251-bit integers exceed double precision; the integer check says
yes. Small bug, caught before it propagated; same hygiene as the overflow bug this round, which briefly
produced `Δ = 0`, an impossibility Thm 110 flagged instantly — the proved floors are functioning as
instrumentation.)

**Consequences.**
- **All gate-passing vectors found this round are unconditionally not accidents.** Every `Δ ≤ 18`
  vector known lives on the 2-adic tower; the tower is banned.
- **The frustration dichotomy is now a theorem on the tower** rather than a measured tendency: 2-adic
  support structure forces `\mathcal N` to be a perfect power (split-smooth, in the observed cases),
  and accidents need `v_p = 1`. Flatness and accident-eligibility exclude each other *exactly* where
  flatness is cheapest.
- This is the program's **second unconditional structure theorem** on the accident set, after the
  weight floor `w ≥ 16` — and it is weight-uniform, which the floor is not.

## 4. Theorem 120 — the corrected conjecture **[M, registered]**

> **Conjecture (v2): `Δ_{\min} > 18` over weight-16 ternary negacyclic vectors of MIXED-PARITY
> support** — the accident-eligible class, by Thm 119.

Evidence, all from this round's searches: mixed-parity annealing `48`; the `Δ=10` champion with one
point moved to an odd slot `42`; one-point-off-subgroup with signs exhaustively re-optimized `54`
(uniform over all 64 odd destinations — the flat island's eligible boundary is level); genuine
2-cosets `96`. Best eligible: **`42`**, a `2.3×` margin over the gate.

**Statement of confidence, calibrated by this round:** the same sentence written last round about a
`2×` margin died in one attack. What is different now: (i) the eligible class *excludes the tower*,
which is where every failure of the v1 conjecture lived, and the collapse mechanism that generated
those counterexamples cannot produce eligible vectors at all; (ii) the structured families are now
exhausted, not sampled. What is not different: no lower-bound technique is known (LABS), and
"annealing plus exhausted subfamilies" is evidence of type [M], not [P]. Registered as a target, not
leaned on.

## 5. Standing

**BIT-GAIN 0.0000** on the wall.

**Proved [P]:** Thm 117 (antisymmetry, `Δ` even, parity floor, gates `150/70/18`); Thm 118's collapse
mechanism (`Δ` exactly preserved under `V = W(x^{2^s})`); Thm 119 (mixed parity at all weights, via
squared norms vs `v_p = 1`).

**Refuted — my own registered conjecture, one round old:** `Δ_{\min}(16,128) > 19`. Constructive
counterexample `Δ = 10` at the `4ℤ` level, verified exactly. The `t=3` gate does not kill its
sub-stratum by sequence-combinatorics alone.

**Measured [M]:** the 2-adic ladder (`32` exact / `10` / `32` / mixed `42`); the subgroup spectrum
quantized in `32ℤ`; 2-coset and 4-coset exhaustions (`96`; `32` only at the subgroup); the flat
island's eligible boundary (`54`, level across destinations); the exact norm identities on the witness.

**Registered:** conjecture v2 (`Δ_{\min}^{\text{mixed}} > 18`), with the v1 failure mode written into
its statement.

**Owned:** the v1 conjecture's evidentiary basis was a search artifact; the "needs a proof, not more
search" line was exactly backwards; two implementation bugs (uint32 overflow → `Δ = 0` impossibility;
float root-check at 251 bits) were caught by the program's own proved floors before propagating.

**Not claimed:** that v2 is safe (its predecessor lasted one round); that `10` is `Δ_{\min}(16,128)`
(it is the best found; the true minimum may be `2`); that the mixed-parity theorem moves the wall
(the accident mass sits at typical weight with typical `Δ ≈ 240`, far from all gates).

**Method note.** "Attack the kill conjecture" produced the best possible outcome for a conjecture that
was false: a fast, constructive refutation from the attack's *first* structural idea (the 2-adic
collapse), followed by a repair that is stronger than the original target — the mixed-parity theorem
holds at every weight, unconditionally, while the dead conjecture would have killed one quarter of one
weight stratum. The sequence subgroup-exhaustion → shallow-island → ladder → witness also produced the
round's real discovery, which is that flatness and accidenthood are not just in tension but provably
disjoint on the entire 2-adic tower. The wall's adversary, if it exists, must be flat *without* the
only flatness mechanism this program has found.
