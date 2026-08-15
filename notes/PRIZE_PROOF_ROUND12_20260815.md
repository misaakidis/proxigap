# THE PRIZE, RIGOROUSLY — ROUND 12: the Fermat-factor theorem, Möbius-blind syzygies, and the unified occupancy law
**2026-08-15.** Round 12, per registration — and the methodology is now codified in
`notes/METHODOLOGY.md` for continuation in new sessions. One registered target became a proved
theorem in one line; one registered expectation is **refuted and corrected** (with a proof of
why it had to fail); one model law unifies the two mechanisms' arithmetic; and the spanning
window gets its honest size.

> **Theorem P-K1 (the repeated-exponent 3-term law / Fermat-factor chain).** For an odd prime
> `p` and `m ≥ 1`: the multiset 3-term vanishing sum `1 + 2ζ = 0` with `ζ ∈ μ_{2^m}(𝔽_p)`
> exists ⟺ `ord_p(2) = 2^{j+1}` for some `j ≤ m−1` ⟺ **`p` divides the Fermat number `F_j`**.
> *Proof.* `1+2ζ = 0 ⟺ ζ = −1/2`; `ζ ∈ μ_{2^m} ⟺ 2^{2^m} ≡ 1 ⟺ ord(2)` is a 2-power
> `2^a ≤ 2^m`; and `ord(2) = 2^a (a ≥ 1) ⟺ 2^{2^{a−1}} ≡ −1 ⟺ p | F_{a−1}`. ∎
> Hence every Fermat-number factor is `(3, 2^{j+1})`-sporadic — **the summit chain climbs the
> Fermat factors** — and conversely every repeated-exponent 3-term sporadic is a Fermat factor.

Verified 6/6 on the complete (3,32) list (`97, 193, 353, 449`: odd-part orders, distinct-only;
`257, 65537`: 2-power orders, repeated — exact match), and the chain witnesses at `641, 6700417`
(n=64) and `274177` (n=128) are literally `ζ = −1/2` with `ord(2) = 64, 64, 128`. Round 3's
registered "degenerate branch" is now a theorem; Round 11's corrected concentration law has its
proof for the repeated branch. The **distinct-exponent** sporadics (`{97,193,353,449}` at n=32)
remain the unclassified arithmetic residue. **The prize is not proved.** HANDOFF untouched.

---

## 1. Correction: syzygies are Möbius-blind (registered γ-coupling refuted)

Round 10/11 registered the 4-term syzygy law expecting slope-coupling ("the γ-assignments start
coupling to the divisor lattice"). Measured: on a fixed quadruple, the 4-term syzygy dimension
is **constant over all 94 values of γ₄** — no jumps, none even at special cross-ratios. And the
derivation says it had to be so, to first order: the syzygy space `{Σλ_i = 0, Σγ_iλ_i = 0}`
is **invariant under affine maps of the slope tuple** (`Σ(aγ_i+b)λ_i = aΣγλ + bΣλ`), and
**Möbius-equivariant** with compensating scalar actions on the modules (diag scalings carry
`span{1,γ}` to `span{1,γ′}` exactly when `γ ↦ γ′` is Möbius) — so `dim Syz_r` depends only on
the module lattice and at most `r−3` cross-ratio invariants, and generically not even those.
Control: the 3-term dimension is `max(0, n−k−|∪T_i|)` at every slope draw (6/6, as P-I1c
proves). The **cluster law** at r = 4 is exact and slope-independent: a quadruple with common
module dimension `d = 2` carries syzygy dimension exactly `4 = 2d` at every assignment.

**Consequence for Route I (important, negative):** syzygy capacity is largely *slope-blind*,
so "consistent self-determined slopes" is a weaker constraint than hoped — the counting must
lean on the lattice (which slopes cannot rescue), not on slope-consistency. Kill-criterion
progress: the 4-term law did not exceed the budget, but it also did not add the slope rigidity
Route I wanted. The route narrows to pure lattice/packing capacity.

## 2. The unified occupancy law (model law, fitted)

Round 11's two-mechanism picture compresses into one formula:

> **`B ≈ q·(1 − e^{−(μ+ν)})`** — with `μ = C(n,t)q^{−s}` (entropy load) and
> `ν = M(M−1)h/q` (structured crossing-candidate load).

Fitted against ten overnight rows spanning both mechanisms and three families: **10% mean
relative error** — including the collision-loss regime (registered target (iii): the ceiling's
66–72% attainment at (32,4) is just birthday collisions of `M(M−1)h` candidates among `q`
pages: predicted 65.0/61.1 vs measured 69/63; at (16,4): 14.8 vs 12–16). Both mechanisms load
the same `q` pages and B is the occupancy of the combined load. Model law, not a theorem — but
it is now the season's single quantitative description of every adversary it has ever measured.

## 3. The spanning window, honestly sized

Registered hope: bad configurations compress to small spanning subfamilies. Measured on the
descended adversary (B = 70, rank 59 = 2L−1 saturated): a **random-order** spanning prefix is
the whole family (`m₀ = 70` — increments spread thin; no free compression), while **greedy**
selection finds a spanning subset of **19** (3.7×; information floor `⌈rank/s⌉ = 10`). The
cokernel reduction (configuration → line) therefore costs a greedy search, and the window is
real but not tiny: `10 ≤ m₀ ≤ 19` here. Registered correction to Round 10's Route-I sketch.

## 4. Methodology codified

`notes/METHODOLOGY.md` now records the round loop (sync check → derive-before-computing →
register predictions → dedicated verification → anomaly protocol (≥10× re-runs) → instrument
honesty → house-format note with fences → commit/push), the naming scheme, the standing
constraints, and a state-of-play section to be updated each round. New sessions onboard by
reading LANDING.md → round notes in order → METHODOLOGY.md.

## 5. Round 13 registration

(i) **The distinct-exponent residue**: classify `{97, 193, 353, 449}`-type (3, 2^k) sporadics —
the last unexplained arithmetic in the 3-term tower (candidate: norm-form analysis of
`x + x^{-1}` orbits; kill-criterion: if they resist a one-parameter law, bank the lists as-is).
(ii) **Lattice capacity**: with slopes ruled out as a constraint (Möbius-blindness), bound the
packing polynomial `P_m` for the divisor lattice directly at small m — the surviving Route-I
bottleneck. (iii) **Prove the occupancy law's structured half** (crossing candidates ≈ uniform:
derive the birthday distribution of `γ(w_0,x) = −a/b` values from the descended data).
(iv) Corpus banking of Rounds 5–12 claims when corpus work resumes.

## 6. Fences

P-K1's proof is complete as written (three equivalences, each one line); verified on every
prime the season has touched. The Möbius-equivariance argument is a proof; "generically not
even cross-ratios" is measured (one quadruple, full γ₄-sweep), not proved. The occupancy law is
a fitted model (10% over 10 rows; desc16 worst at 20%) with a mechanistic rationale, not a
theorem. The greedy spanning number 19 is one adversary's measurement; the 10–19 window is
instance-specific. K2's first cluster test in the main script was vacuous (d = 0) and is
superseded by the follow-up (d = 2, exact). **The safe half of the prize remains open — the
lattice capacity of long syzygies below GV, now known to be slope-blind.** **The prize is not
proved.** HANDOFF untouched per instruction.
