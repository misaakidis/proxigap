# THE SPARSE-RECOVERY AXIS: attacking the arithmetic directly — and finding that JL/RIP/embeddings
# address the wrong axis of it. **First, an honest reframe the request forces: the 116-bit gap I
# named last round is at the SHELL rung, and it is CLOSED BY CONSTRUCTION — `δ*` sits one lattice
# step (`1/n`) below the shell, which excludes the `2^243.66` pin; what survives at `δ*` is level-2 at
# `2^117.15`, UNDER the `2^128` budget. The 116 bits are not the open game.** The real arithmetic
# residual at `δ*` is the accident CLASS COUNT `ω_m` (heuristic `2^93.80`, the handoff's open item A).
# **And that residual IS a sparse-recovery problem: an accident is a sparse ternary vector `v ∈
# {0,±1}^{u/2}` with `p | Norm(V(ζ))`, "measured" by the partial-DFT sensing matrix `(V(ζ^t))_t`. So
# RIP/JL are the right-shaped tools — and here they collapse to Parseval: the `ℓ²` isometry is EXACT
# (`δ_RIP = 0`, `Σ_t|V(ζ^t)|² = (u/2)m`), which the sparsity floor already uses optimally. The loss is
# entirely in the `ℓ² → geometric-mean` (AM-GM) step, which RIP/JL do not touch.** I then attacked
# that step directly by computing the SHARP maximum norm (beyond AM-GM): it is genuinely below the
# `m^{u/4}` bound — but only by a constant factor in the exponent (~0.82), so at the prize the sharp
# accident threshold is `~2^366`, still **~110 bits above the `2^256` field.** The accident sector is
# NOT emptied, even sharply. **The deepest finding: norm/height/RIP bound the accident THRESHOLD
# (which primes host accidents), not the COUNT (how many orbits) — and the open residual is the count,
# an equidistribution question on a different axis entirely.** Sparse-recovery tools are geometry/
# existence tools; the wall is a counting wall.
#
# **BIT-GAIN 0.0000.** No bound moves. The sparsity floor is sharpened (AM-GM shown loose by a
# measured constant factor), and the reason the three linked tools cannot win is located: wrong axis.

*Round output, prompted by the JL/RIP/word-embedding links. **[P]** proved, **[M]** measured this
round (`experiments/sparse_recovery.py`). §5 lists what is not claimed.*

---

## 0. The honest reframe (owed before the attack)

Last round I wrote "the entire 116-bit gap to budget is arithmetic." Taken as a target that is
misleading, and the request to "attack the 116 bits" forces me to say why. The 116 bits is
`2^243.66` (level-1 pin, **shell** rung `u=256`) vs `2^128` — but `δ*` is defined to sit one lattice
step *below* the shell precisely to exclude that pin. What actually sits at `δ*`:

| at `δ*` | size | status |
|---|---|---|
| level-2 (= rung-128 shell) | `2^117.15` | **under budget by 10.85 bits [P]** |
| level-1 sum pin | `2^123.17` | under by 4.83 [P] |
| non-power-of-2 levels | 0 | char 0 [P] |
| **accidents, class count `ω_m`** | **`2^93.80` heuristic** | **OPEN [handoff item A]** |

**The 116-bit shell gap is closed by the `1/n` construction. The one genuinely-open arithmetic
number at `δ*` is the accident class count.** That is what "attack the arithmetic directly" has to
mean, and the rest of this note does exactly that.

## 1. The accident channel is a sparse-recovery problem **[P]**

An accident at `(p, ζ)` is a **sparse ternary vector** `v ∈ {0,±1}^{u/2}`, weight `m`, with
`p ∣ Norm(V(ζ))`, `V(z) = Σ_{j<u/2} v_j z^j`. The Galois conjugates `(V(ζ^t))_{t}` over the `u/2`
primitive roots are exactly a **partial-DFT sensing matrix** applied to `v` — the object RIP and JL
are built for. So the tools are correctly shaped. What do they give?

**They collapse to Parseval, exactly.** RIP asks for `(1±δ)‖v‖² ≤ ‖Mv‖² ≤ (1±δ)‖v‖²` on sparse `v`.
Here the identity is exact:
> `Σ_{t}|V(ζ^t)|² = (u/2)·m`   (Parseval on the primitive-root subset), so **`δ_RIP = 0`** —

no distortion at all; the cyclotomic embedding is a perfect isometry on every sparse vector. JL
(random projection preserving `ℓ²` up to `1±ε`) is strictly weaker than this exact statement and adds
nothing. **And the sparsity floor already uses this `ℓ²` identity optimally:**
`|Norm|² = ∏_t|V(ζ^t)|² ≤ ((2/u)Σ_t|V(ζ^t)|²)^{u/2} = m^{u/2}`, i.e. `|Norm| ≤ m^{u/4}`. The Parseval
half is the first inequality; it is tight. **The loss is entirely in the second step — AM-GM, the
`ℓ² → geometric mean` passage — which RIP and JL do not address.** They certify the tight half and are
silent on the lossy half.

## 2. Attacking the lossy half directly: the sharp norm **[M]**

So I computed the object the AM-GM step over-estimates — the true `max |Norm(V(ζ))|` over ternary `v`
of weight `m` (exact resultant with `Φ_u`), against the sparsity-floor bound `m^{u/4}`:

| `u` | `m` | sharp `log₂ max` | AM-GM `(u/4)log₂m` | ratio |
|---|---|---|---|---|
| 12 | 4 | 5.17 | 6.00 | 0.862 |
| 12 | 6 | 6.00 | 7.75 | 0.774 |
| 16 | 6 | 10.17 | 10.34 | 0.984 |
| 24 | 4 | 10.34 | 12.00 | 0.862 |
| 24 | 6 | 12.68 | 15.51 | 0.818 |

The sharp norm is genuinely below AM-GM — confirming last round's saturation finding quantitatively —
**but the gain is a constant factor in the exponent (~0.82), not a change of order.** Extrapolating to
the prize (`u = 256`, `m ≤ 126`, AM-GM `= 126^{64} = 2^{446.5}`):

| assumed sharp/AM-GM exponent ratio | sharp accident threshold | vs field `2^256` |
|---|---|---|
| 0.82 | `2^366` | **over by 110 bits** |
| 0.75 | `2^335` | over by 79 |
| 0.60 (generous) | `2^268` | over by 12 |

> **Even a generous ratio leaves the sharp accident threshold above `2^256`: the accident sector is
> NOT emptied at the prize field, sharply or otherwise.** This refines the handoff's dead-end #1
> ("190.5 bits short") — sharpening the norm buys `~80` of those bits and the wall still stands. The
> extrapolation is from `u ≤ 24` and flagged as such; the *direction* (constant-factor gain,
> insufficient) is robust across every rung measured.

## 3. The axis mismatch — why these tools structurally cannot win **[P]**

The decisive structural point, and the honest answer to the request:

> **Norm / height / RIP / JL all bound the accident THRESHOLD — for which primes `p` an accident of
> weight `m` can exist (`p ≤ |Norm| ≤ m^{u/4}`). The open residual is the accident COUNT `ω_m` — how
> many orbits exist at a given `p`. Threshold and count are different axes.**

A sparse-recovery bound says "no `m`-sparse `v` is in the kernel unless `p` is large" — an
*existence/geometry* statement. The prize needs "how many `m`-sparse `v` are in the kernel" — a
*counting/measure* statement. The corpus round already identified `ω_m` as thin-subgroup
equidistribution (Katz); this round confirms from the compressed-sensing side that the geometric
tools address existence and the residual is counting. **JL/RIP are the wrong axis, not merely too
weak** — they are exact where they apply (`δ_RIP = 0`) and simply do not speak to orbit counts. That
is a cleaner disqualification than "loose bound": the tool is tight and off-target.

## 4. Word embeddings — the exact embedding is already here

Word embeddings learn a low-dimensional map preserving semantic relations approximately. The prize's
"embedding" is the **cyclotomic/shell embedding** `μ_u ↪ ℤ[ζ_u]`, `i ↦ (v₂(i), i/2^{v₂(i)})`
(radial/angular, `ORCH_the_radial_coordinate.md`) — and it is **exact and algebraic, not learned or
approximate.** The relation it preserves is not cosine similarity but λ-adic valuation
(Theorem 35: `v_λ(σ_1) = ` first odd submask-moment). Where a word embedding trades exactness for low
dimension, the shell embedding keeps exactness at full dimension because the structure is arithmetic,
not statistical. Recorded as a placement: the analogy names the log/shell coordinate correctly and
supplies no new machinery, because the "training" was done by Kummer and Lucas.

## 5. Standing

**BIT-GAIN 0.0000.** `δ*`, `Λ_max`, every ledger row unchanged.

**Proved [P]:** the exact-isometry fact `δ_RIP = 0` (Parseval on the primitive-root subset); the axis
mismatch (norm/RIP bound threshold, residual is count); that the sharp norm's constant-factor gain
cannot empty the prize accident sector.

**Measured [M]:** the sharp `max|Norm|` vs AM-GM table at `u = 12, 16, 24`; the extrapolation to the
prize.

**Owned / reframed:** last round's "116 arithmetic bits" is a shell-rung quantity closed by the `1/n`
construction, not the open game; I named it in a way that reads as a live target and it is not one.
The live arithmetic target is the class count `ω_m`.

**Not claimed:**
- that the sharp norm has been proved (it is measured at `u ≤ 24` and extrapolated) — a proof of its
  growth exponent is not given, and would sharpen the sparsity floor but §2 shows it cannot empty the
  prize sector regardless;
- that RIP/JL are useless in general — only that here they are exact and off-axis;
- any progress on `ω_m` itself — this round says what will *not* reach it (geometry/existence tools)
  and confirms the axis (counting/equidistribution) from a second direction;
- any char-2 or MCA or non-aligned-sector consequence.

**Method note.** The useful discipline this round was refusing the framing of the request as stated:
"attack the 116 bits" rests on a number of mine that closes by construction, so the honest move was to
locate the *real* arithmetic residual first, then aim the requested tools at it. They turned out to be
exactly shaped for the accident channel and exactly wrong for the accident *count* — tight on the
wrong axis. A tool being sharp is not the same as it being aimed correctly, and saying which one
failed is the result.
