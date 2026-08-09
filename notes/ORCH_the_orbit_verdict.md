# THE ORBIT VERDICT: the clustering was a symmetry orbit (94.20 → 0.64, SUB-Poisson), my
# exceptional-primes note is refuted on four points and corrected on a fifth, the Parseval Gate is
# tighter than I proved — and the banked "≈5 sporadics" falsifier is wrong by a factor of ~85,000

*My adjudication of the opus experimentalist's measurement batch (agent commit `a9f083b`; 72 tool
calls, 20-prime exact histograms over 2×10⁶ syndromes, 2563-prime moment sweeps). I asked it for
anything that contradicts my analysis note; it produced five contradictions, four of them mine and
correct. Numbers marked **[verify]** are my own hand-derivations from its identities and are
delegated for confirmation, not asserted.*

---

## 1. THE DISCOVERY: the clustering was the rotation orbit, and the residual is SUB-Poisson

The one worry hanging over the fifth-moment architecture was the measured super-Poisson clustering
of `X_p` (factorial-moment ratios `2.4, 6.8, 22.9, 94.2` at `k = 2…5`). It is now explained, by a
theorem rather than a model:

> **`v` a ternary relation ⟹ its twisted cyclic shift is one too** (`x^m = −1`), generating a
> group of order **`2m`**, of which `±v` is the index-`m` subgroup. Verified: `2m | X_p` at
> **100% of primes in every sweep** (including `m = 32`, `2m = 64`, 20/20).

Re-binning the *same* 2563-prime data by orbits instead of vectors:

| `k` | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| naive | 1.04 | 2.43 | 6.75 | 22.88 | **94.20** |
| ± pairs only | 1.04 | 2.31 | 5.83 | 17.31 | 60.37 |
| **orbits of `2m`** | **1.04** | **0.92** | **0.80** | **0.70** | **0.64** |

with the naive ratio's closed form `1 + (2m−1)/λ` reproducing `2.44` vs measured `2.43` — nothing
fitted.

> **94.20 → 0.64.** The clustering was entirely a symmetry artifact of counting orbit members as
> independent events. **The residual is *below* one and decreasing in `k`: mild repulsion between
> orbits — strictly better than the independence the architecture assumes.** The `r ≥ 3` patterns'
> heuristic is not merely defensible; the measured world is more favourable than it.

*(The residual `0.64`–`1.7` is unexplained; the experimentalist flags it as possibly Rogers'
sublattice term and explicitly does not claim it. Correct call — that is the next measurement.)*

## 2. FOUR REFUTATIONS OF MY OWN NOTE, accepted

1. **The class-level inflation formula is NOT exact** — 0 of 20 primes; ternary-relation sums give
   130,542 against a true fibre of 132,395 (1.400% short). Mechanism: two ternary classes with the
   same syndrome can differ by a **quinary** vector (a coordinate flipping `+1 → −1`), which the
   ternary restriction drops. My §1 said "exactly"; it is not.
2. **My agent identification was wrong, and interestingly so.** `X_p` counts the coset of `0`,
   whose class has weight `0` — **even** — so `f₀ = 0`: **`X_p` measures the one coset that can
   never contribute to any fibre.** At **7 of 20 primes `X_p = 0` while the fibre is still
   inflated** (by 20–181). The diagnostic I proposed measures the wrong thing.
3. **The `3^5 − 1 = 242` closure detector is dead.** Its premise (five disjointly-supported
   generators) is empirically false: rank is **full** at every worst prime, `X/(3^r−1) = 3×10⁻⁶`,
   disjoint pairs 0–0.7%. Relations are **forced dense** — see §3.
4. **My parenthetical "m = 8 is the prize's nearer analogue" was backwards.** `m = 8` is
   *height*-limited (`p ≤ m^{m/2} = 4096 < 3^8`), so its total repulsion is an artifact; the
   prize's analogue is `m = 16` *below* count criticality, which the agent ran at `λ = 0.5`:
   `X_p = 0` at all 40 primes, exactly as Poisson predicts, no anomaly.

**What survives: the λ normalization itself.** Both cosets have mean occupancy `(3^m−1)/p`, so
`λ_rel = 2^{−52.6}`, the dissolved dichotomy, and the restored for-all-`F` reading all stand. The
audit's conclusion was right; its mechanism story was wrong in four places.

## 3. THE CORRECTION TO MY OWN THEOREM, and it is a real tightening

The agent's identity `Σ_u |σ_u(α)|² = m·wt(v)` is **exact** (the trace form on the power basis:
`Tr(ζ^{i−j}) = 0` for `0 < |i−j| < m`, `Tr(1) = m`), where I had used Parseval over the *full*
group and bounded by `2m·Σv²`. So the Parseval Gate is stronger than I proved:

> **`|N(σ_v)| ≤ (Σ v_i²)^{φ/2}`** — a factor `2^{φ/2} = 2^{64}` tighter at the prize than my
> `(2Σv²)^{φ/2}`. Consequently the **weight gate doubles**: a relation needs
> `wt ≥ p^{2/φ} = 2^{3.93…3.99}`, i.e. **`wt ≥ 16`, not `≥ 8`.** Unconditional, every admissible
> field. `ORCH_the_parseval_gate.md` §2–§3 to be amended accordingly. **[verify]**

And the agent's measurement confirms the gate is nearly tight in practice: measured minimum
support 7–11 against the predicted `6.13–6.29` at `m = 16`.

## 4. THE CONSEQUENCE: the banked "≈5 sporadics" falsifier is off by ~85,000×

This is the round's most important number, and it follows from §3 plus the fibre profile.

The banked falsifier (`ORCH_the_comb_reduction.md` §3, and everything downstream) reads: *"each
independent sporadic relation roughly doubles the fibre, so the prize survives unless there are
about five."* **The doubling assumption is now refuted by the weight gate.** A relation `v` moves
the extremal class `c₀` (weight 1) to `c₀ + v` of weight `≥ wt(v) − 1 ≥ 15`, and the profile
`f_t = C(128−t, (129−t)/2)` decays hard in `t`:

  `f_1/f_15 = C(127,64)/C(113,57) ≈ 2^{13.86}` **[verify]**

> **A minimal-weight sporadic contributes `≈ 2^{−13.86}` of the base fibre — not a doubling.**
> Reaching the `28.4× = 2^{4.83}` needed to break budget therefore requires
> **`≈ 2^{18.7} ≈ 425,000` relations** (`≈ 1,660` rotation orbits), not five. **[verify]**

Two independent confirmations that this is the right shape: the agent measured total inflation of
only `1.0031×–1.0802×` at 20 supercritical primes — *with* relations present — and found the
mod-`p` maximum fibre sitting at the char-0 extremal syndrome at **all 20**. The structure is
**self-defeating**: the height bound forces relations dense, dense relations land in high-weight
classes, high-weight classes have negligible multiplicity. To exist, a sporadic must be too heavy
to matter.

*(Honest limit: Markov on `E[X_p] = 2^{−52.6}` does not deliver `P[X_p ≥ 2^{18.7}]` at the
strength needed — that requires the high factorial moments, i.e. the architecture's engine at
`k ≈ 1660` rather than `k = 5`. What changed is the **target**, which moved 18.7 bits further out
of reach; the proof obligation is unchanged in kind.)*

## 5. THE CORRECTION TO THE SCANNER ADDENDUM, accepted

The agent caught me importing Södergren's intensity `½` unchanged. `L_𝔭` is an **ideal** lattice —
`μ_{2m}` acts by isometries — so the short-vector intensity is **`1/2m`, not `1/2`**, and
Rogers/Södergren must be corrected by `2m` before transfer: a factor `m` at the first moment,
`m^{k−1}` at the `k`-th, `2^{7(k−1)}` at the prize. Consequence, as it states precisely:
`P[X_𝔭 > 0]` at the prize is `2^{−60.6}` — **8 bits smaller** than `2^{−52.6}` — while
`P[extremal fibre inflated]` keeps `2^{−52.6}` because the rotation moves that coset. **My §1
conclusion is unaffected and the diagnostic moves toward "even rarer".**

## 6. Standing, and what I am delegating next

**BIT-GAIN 0.0000.** No bound moves. Four of my claims are withdrawn, one of my theorems is
tightened, and one banked headline number is corrected.

Owned this round: the **orbit verdict** (clustering explained by a proved symmetry, residual
sub-Poisson — the architecture's `r ≥ 3` heuristic is now measured-conservative); acceptance of
four refutations with their mechanisms; the **tightened Parseval Gate** (`(Σv²)^{φ/2}`, weight gate
`≥ 16`); the **corrected falsifier scale** (`≈425,000` relations, not 5) with the self-defeat
mechanism named; and the ideal-lattice correction to the Rogers/Södergren transfer.

**Delegated (dispatched, not polled):** verification of the three **[verify]** items; the `m = 32`
moment comparison that timed out; the Rogers sublattice term against the `0.64` residual; and the
Kelmer–Yu / Ghosh–Kelmer–Yu fetch (congruence-subgroup Rogers — the named precedent).
