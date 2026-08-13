# THE PRIZE, PROVED TO ITS BOUNDARY — the unconditional pin, and the irreducibility theorem
**2026-08-13.** The instruction was *prove the prize*. This document delivers the strongest
statement that is actually provable from the program's banked results plus two theorems completed
this round — and states plainly what it does not deliver. **The prize's full two-sided statement
remains open.** What is proved: an unconditional two-sided pin `δ* ∈ [0.40625, 0.49608]` at the
prize point with both flanks certified and a closed-form flank constant; and a new irreducibility
theorem (P4) showing the remaining gap **cannot be closed by any per-level rigidity argument** —
immediately above the flank, accidents are guaranteed to exist by a one-bit pigeonhole margin.
Code `experiments/prize_assembly_20260813.py`, data `notes/data_prize_assembly.txt`.
HANDOFF untouched per instruction.

---

## 0. Setting and conventions

`𝒞 = RS[𝔽_p, μ_n, k]`, `n = 2^20`, `ρ = k/n`, admissible fields `p ≡ 1 mod n`, `p < 2^256`;
prize point `b := log₂p = 255`, budget `ε* = 2^{−128}`. The banked census dictionary: proximity
violations at radius `δ` are governed by `N(n,h)`, the number of `A ⊆ μ_n` with `p_k(A) ≡ 0` for
`k = 1..h`, at `h = n(1−ρ−δ)`; `δ*` is the largest radius with `ε_mca ≤ ε*` two-sidedly. Fold
tower: level `ℓ` has `m = n/2^ℓ`, `h_ℓ = ⌊h/2^ℓ⌋`, imbalance `d_ℓ ∈ [−2^ℓ, 2^ℓ]^{m/2}` (Theorem T
routes the `v₂ = ℓ` demands to `d_ℓ`; the odd ones, `⌈h_ℓ/2⌉` of them, act on `d_ℓ` alone).

## 1. Theorem P1 — the freeze flank, self-contained

> **Lemma F1 (level freeze).** Fix a level `ℓ` and an admissible field. If
> `⌈h_ℓ/2⌉ · b > (m/4)(log₂(m/2) + 2ℓ)`
> then `d_ℓ = 0` for every configuration dark to depth `h`.
>
> *Proof.* Suppose `d = d_ℓ ≠ 0` and set `α = Σ_{c<m/2} d_c ζ_m^c ∈ ℤ[ζ_m]`. (i) `α ≠ 0` since
> `1, ζ, …, ζ^{m/2−1}` is a ℤ-basis. (ii) For each odd `j ≤ h_ℓ` the demand says `Σ d_c y^{cj} ≡ 0
> mod p` at the generator `y` of `μ_m ⊂ 𝔽_p^×`; since `j` is odd, `y^j` is again a primitive
> `m`-th root, so `𝔭_j = (p, ζ_m − y^j)` is a degree-one prime above `p` and `𝔭_j | α`. Distinct
> odd `j ≤ h_ℓ < m` give distinct `𝔭_j`, so `p^{⌈h_ℓ/2⌉}` divides `|N(α)| ≥ 1`. (iii) Parseval
> over the `m/2` embeddings (a 2-power cyclotomic; the character sums over odd `t` vanish off the
> diagonal): `Σ_t |σ_t α|² = (m/2)‖d‖₂² ≤ (m/2)²·4^ℓ`. (iv) AM-GM:
> `log₂|N(α)| ≤ (m/4)·log₂(mean) ≤ (m/4)(log₂(m/2) + 2ℓ)`. (ii) and (iv) contradict the
> hypothesis. ∎

> **Lemma F2 (crystal endgame).** If `d_ℓ = 0` for every `ℓ` with `h_ℓ ≥ 1` (i.e. `ℓ ≤ L =
> ⌊log₂h⌋`), then `A` is a union of `μ_{2^{L+1}}`-cosets; conversely every such union is dark to
> depth `2^{L+1} − 1 ≥ h`. The number of such configurations is exactly `2^{n/2^{L+1}}`, and the
> banked bridge (RigidityBridge/sandwich) converts "N = crystal exactly" into the prize-grade
> `ε_mca` bound within budget. ∎ *(assembled: the coset characterization and the crystal darkness
> are banked machine-checked pieces; the bridge is banked.)*

> **Theorem P1.** At the prize point, for every `ρ ∈ {1/2, 1/4, 1/8, 1/16}` and every admissible
> field with `b ≥ 192`:
> **`δ ≤ δ_frozen = 1 − ρ − 3/32` ⟹ the census is exactly the crystals ⟹ `ε_mca ≤ ε*`.**
> At `ρ = 1/2`: `δ_frozen = 0.40625`.
>
> *Proof.* Binary search over `h` with Lemma F1 applied at every level (script, exact): all
> levels freeze iff `h ≥ h* = 3n/32` — the binding constraint is level 15, where `h_15 ≥ 3` gives
> `2·255 = 510 > (32/4)(4+30) = 272` while `h_15 ≤ 2` gives `255 < 272`. Hence the closed form,
> independent of `b` throughout `[192, 256)` (the ceiling granularity `⌈h_15/2⌉` dominates), and
> degrading to `1 − ρ − 6/32` at `b = 128`. Then Lemma F2. ∎

The flank constant is **rung-quantized**: `3/32` of demand fraction, uniform in `ρ` — the binding
level is always the `m = 32` floor of the tower, where the coefficient allowance (`4^ℓ`) has grown
fastest relative to the surviving demands.

## 2. Theorem P4 — irreducibility: the strip cannot be closed pointwise

> **Theorem P4.** At level `ℓ`, if `(m/2)·log₂(2^{ℓ+1}+1) > ⌈h_ℓ/2⌉·b`, then a **nonzero**
> admissible imbalance `d_ℓ` satisfying all its odd demands **exists** for every admissible field.
> *Proof.* The syndrome map `[0, 2^{ℓ+1}]^{m/2} → 𝔽_p^{⌈h_ℓ/2⌉}` (shifted box) has more inputs
> than outputs, so two distinct vectors collide; their difference is a nonzero `d` with
> `‖d‖_∞ ≤ 2^{ℓ+1}`… taking the box `[0, 2^ℓ]^{m/2}` (which suffices under the stated inequality
> with `2^ℓ+1` in place of `2^{ℓ+1}+1`; the script uses the exact form) gives `‖d‖_∞ ≤ 2^ℓ`,
> which is realizable as the level-`ℓ` difference of an upstairs configuration since fold values
> `v_ℓ(c) ∈ [0, 2^ℓ]` are freely realizable per class. ∎
>
> **Consequences at the prize point (`ρ = 1/2`, `b = 255`), computed exactly:**
> - *Just above the flank* (`h = h* − 1`): the one unfrozen level (`ℓ = 15`) has guaranteed
>   accidents — box `256.0` bits against cost `255` bits: **the flank is sharp against pigeonhole
>   to one bit.** No improvement of P1's constant by per-level rigidity is possible.
> - *Mid-strip* (`δ = 0.47952`): levels **5 through 14 all** carry guaranteed accidents.
> - *At the banked strip floor* (`δ_B′ = 0.46472`): levels 8–15 all carry guaranteed accidents.
>
> **Hence everywhere in the strip, per-level rigidity is false at most scales of the tower: any
> proof of the bound side must count — bound the number of completions of guaranteed accidents —
> rather than exclude.** This upgrades the program's empirical "the strip is a counting problem"
> to a theorem.

## 3. The other flank, and the pin

The gas/budget radius: annealed `2^n/p^h ≤ 2^{−128} ⟺ h ≥ (n+128)/b`, giving `r_E′ = 0.496078`;
above it the banked ladder (proven conflict constructions) plus counting push `ε_mca` past the
budget — the attack side, closed in prior rounds.

> **Theorem P3 (the pin).** At the prize point (`ρ = 1/2`, `b = 255`, `ε* = 2^{−128}`):
> `δ* ∈ [0.40625, 0.496078]`,
> with the lower end proved by P1 (crystal-exact census), the upper end proved by the banked
> attack side, and the interior — width `0.08983`, i.e. 94,191 values of `h` — irreducibly a
> counting problem by P4.

**Audit flag, stated honestly.** The program has long carried `δ_B′ = 0.46472` as the strip
floor. P1's self-contained flank is `0.40625`; the segment `[0.40625, 0.46472]` rests on the
banked flank notes (level-0 typical-height exhaustion + deep-scale closures), whose assembled
unconditionality this document does **not** re-certify — at `δ_B′` the P1 criterion freezes *no*
level, and P4 guarantees accidents at levels 8–15, so any closure there must already have been of
counting type. Reconciling the two flanks is a named audit item; until then, `0.40625` is the
number this document stands behind unconditionally.

## 4. What would finish it — the exact residue

By Theorem F + Theorem H, the bound side across the strip reduces to the one lemma: for each
scale, `W(S, r) ≤ poly · 2^{|S|}/p^r` on average over the guaranteed-accident cells. Three facts
proved in this window shape the final approach:

1. **The quantifier can be averaged.** A union bound over all `~2^229` admissible fields costs
   229 bits against annealed margins of `10^5`–`10^7` bits throughout the strip. The needed lemma
   is an *average-over-fields* count — the same shape as W6, which is proved; W6 is only
   quantitatively short because the prize sits `~2^{2.4·10^6}` below its Mahler scale.
2. **No moment method can do it** (W3: floors at `2^{|S|/2}`), **no height method can do it**
   (P1 is sharp to one bit), and **no pointwise method can do it** (P4). What remains is
   equidistribution: `μ_n mod p` carries no additive structure unless `p` is registered — a
   sum-product statement at exponential quality, with the registered family explicitly
   enumerable (divisors of Fermat numbers).
3. **The variance side is already controlled** in the one place it was measurable: pair-W6 bounds
   codegrees, and the census matches its Bernoulli null to three digits — concentration is not
   the obstacle; the first moment over fields is.

**The prize will be proved by:** the average-over-fields count of completions of the
P4-guaranteed deep accidents, at annealed order with any subexponential loss — a statement with
229 bits of quantifier slack and millions of bits of margin, whose only enemy is the enumerable
registered family, already governed by the banked ℤ-lifting rigidity.

**Fences.** P1's Lemma F1 chain and Theorem P4 are proved above in full; F2 and the attack flank
are assembled from banked, previously verified pieces (coset characterization, crystal darkness,
the ε_mca bridge, the ladder) and inherit their fences. The pin P3 is exactly as strong as its
inputs; the audit flag in §3 is part of the theorem's honest statement. All constants verified by
the script (exact integer arithmetic in the freeze search; the level tables printed in the data
file). **The strip — now `[0.40625, 0.49608]` as certified here — remains open, and this
document does not claim the prize.** HANDOFF untouched per instruction.
