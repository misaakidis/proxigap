# Transfer to FRI and cryptanalysis: what the entropy picture actually buys

*2026-07-21. The crypto-facing translation of the thermodynamic framework, written **after** the
two round-2 corrections (`ENTROPY_ROUND2_CORRECTIONS.md`) so nothing here rests on the withdrawn
"freezing transition" or the `γ`↔BCS-gap pun. Structured as: what transfers exactly, what the
numbers are, and what does **not** transfer. Companion to `security_bits_ledger.md`.*

---

## 1. The one transfer that is exact and quantitative: list size is subtracted from security

List-decoding-based soundness (BCIKS shape) gives, for `t` queries at proximity `δ`,

```
    soundness error   ε  ≈  Λ_max · (1−δ)^t                (union bound over the list)
    security bits     λ  =  −log₂ ε  =  t·log₂(1/(1−δ))  −  log₂ Λ_max .
```

> **`log₂ Λ_max` is subtracted, bit for bit, from the security level.** That is the entire
> cryptographic meaning of our object: it is the adversary's *residual entropy* — the number of
> bits of freedom a cheating prover retains at the worst-case syndrome.

This is why `Λ_max = 2^{−H_∞}` (banked) is the right identity to care about: min-entropy of the
fibre distribution *is* negative security.

## 2. The condensate's cost, computed

`Λ₀` is a **lower** bound on `Λ_max` (the characteristic-zero collisions provably exist), so
`log₂Λ₀` is an **upper bound on any achievable soundness claim** — no analysis, present or
future, can claim a smaller list. With the locator correspondence `w = γn`, `m = w + k`, hence
`μ = m/n = γ + ρ`, and `B = n/d₀ ≈ 1/(2γ)`:

```
    bits lost  ≥  log₂ Λ₀  =  B · H(μ)  ≈  H(γ+ρ) / (2γ) .
```

| rate `ρ` | `γ = 1/8` | `1/16` | `1/32` | `1/64` |
|---|---|---|---|---|
| `1/2` | **3.8** | **7.9** | **16.0** | **32.0** |
| `1/4` | 3.8 | 7.2 | 13.7 | 26.7 |
| `1/8` | 3.2 | 5.6 | 10.0 | 18.7 |

(bits of soundness forfeited to the condensate alone, unconditionally)

Two readings, both useful:

- **At constant `γ` the cost is `O(1)` bits** — 4 to 8 at the gaps near our provable region.
  Real, but a rounding error against a 100-bit target. This is the cryptographic content of
  `Λ₀ = O(1)`: *the characteristic-zero part of the list is not a security problem.*
- **The cost diverges as `1/γ`.** Pushing toward capacity is not free even in the best case:
  halving the gap doubles the forfeited bits. At `γ = 1/64`, `ρ = 1/2` the condensate alone
  costs 32 bits.

**Where it breaks.** Solving `B·H(μ) = log₂ n` (the poly boundary) gives, verified by bisection
across `n = 2^20…2^32` and `ρ = 1/2, 1/4`:

```
    γ_c = H(μ) / (2 log₂ n) ,        γ_c·log₂n = 0.50  (ρ=1/2),  0.42  (ρ=1/4)   [constant]
```

which is the KKH boundary, now with an explicit constant and a security-bit derivation rather
than a construction. **Below `γ_c` the condensate alone exceeds `poly(n)` and soundness fails —
that is KKH, re-derived as an entropy budget.**

## 3. FRI folding is literally our fold — and it locates the condensate by round

FRI's commit phase folds `D → D²` each round; our fold `a ↦ a²` is the same map, and we proved
it is a **bijection** `M ↔ (M², d)` with even power sums descending verbatim
(`fold_descent_contraction.md`). The block scale `d₀ ≈ 2γn` is reached after
`log₂ d₀ ≈ log₂ n − log₂(1/(2γ))` rounds, i.e. after all but the last `log₂ B` rounds. So:

> **The condensate becomes visible only in the final `log₂ B = log₂(1/2γ)` rounds of FRI**, by
> which point the domain has collapsed to `B = O(1)` points at constant gap. Every earlier
> round is governed by the gas — the characteristic-`p` residue.

This is a decomposition of FRI soundness *by folding round*: the part we have completely
classified (and Lean-verified) lives in the last `O(1)` rounds; the open part governs the bulk.
It also explains why the condensate cannot be the difficulty: it has `O(1)` degrees of freedom
(`ENTROPY_ROUND2_CORRECTIONS.md` §1).

*Caveat: this maps our counting object onto FRI's round structure via the locator
correspondence. It is not a re-derivation of FRI's per-round soundness analysis, which also
involves proximity preservation under folding — a different statement.*

## 4. The proof-technique message: a minimum moment order that grows

From the corrected analysis, the moment order at which moments become informative is
`k* ≈ log₂ N_max ≈ log₂ n` (`N_max` = ground-state degeneracy, measured `= n`, a dilation orbit).

> Any soundness argument whose only input is the `k`-th moment with `k < k*` cannot reach the
> worst-case bound. Second-moment / Cauchy–Schwarz / large-sieve arguments sit at `k = 2`, and
> **the deficit widens as `log₂ n`** — so the technique gets *relatively worse* as deployments
> scale from `2^20` to `2^28`.

Concretely for a proof engineer: do not attempt to close the capacity gap with a second-moment
argument. This is not a heuristic — it is why every such attempt in this corpus capped at
Johnson, and the corpus contains a dozen of them.

## 5. The condensate tax creates an interior optimum — closer to capacity is NOT always better

An earlier draft of this note ended "zero deployed bits, nothing here moves a deployed
parameter." That is right about our **positive** results (Johnson constant, LP, monotonicity,
`m=4` — see `security_bits_ledger.md`) and **wrong** about §2, which is a *negative* result with
real deployment consequence. Working it through:

```
    t(γ)  =  ( λ + H(ρ+γ)/(2γ) ) / log₂(1/(ρ+γ))          [queries for λ bits, δ = 1−ρ−γ]
```

The numerator diverges as `γ → 0` (condensate tax) while the denominator saturates at
`log₂(1/ρ)`. So `t(γ)` has an **interior minimum**. At `λ = 100`:

| `ρ` | optimal `γ` | optimal `δ` | tax at optimum | `t` with tax | `t` ignoring tax |
|---|---|---|---|---|---|
| `1/2` | `1/26` | 0.461 | 12.8 bits | **126** | 112 |
| `1/4` | `1/28` | 0.714 | 12.0 bits | **62** | 55 |
| `1/8` | `1/38` | 0.849 | 11.8 bits | **41** | 37 |

And pushing past the optimum *costs* queries: at `ρ=1/2`, `γ=1/64` needs **138** queries versus
**126** at the optimum — over-aggressive proximity is self-defeating, because the list you must
union-bound over grows faster than the per-query yield.

**Two deployable statements:**

1. **There is an optimal proximity parameter, and it is not "as close to capacity as possible."**
   It sits `γ ≈ 1/26…1/38` below capacity (`δ` about 0.015–0.04 short), with a condensate tax of
   ~12 bits at the optimum — remarkably stable across rates.
2. **The conjectured factor-2 saving is partly pre-spent.** Johnson (`ρ=1/2`) needs `t ≈ 200`;
   naive capacity gives `t = 100` (the factor 2); the optimum *accounting for the condensate*
   gives `t = 126`. **Realizable saving ≈ 1.6×, not 2×.** The ledger's factor 2 is the right
   ceiling but not the achievable number.

**Caveats, and they matter.** `Λ₀` is a *lower* bound on `Λ_max`, so this is the **best case** —
the gas (open) can only push `t` up. The accounting assumes the standard list-decoding soundness
form `ε ≈ Λ_max(1−δ)^t`; real FRI analyses carry additional terms (commit-phase soundness,
proximity-gap error). And `Λ₀` is nonzero only when `d₀ | m`; since `d₀ ≈ 2γn` and the admissible
`m` range is `Θ(n)` wide, such `m` exist in range, but the tax is attached to those weights
rather than to every `m`. The optimum's location also depends on `λ` (computed here at 100).

## 6. What does NOT transfer — stated explicitly

To prevent the physics vocabulary from being read as more than it is:

1. **`k` (Rényi order) is not a protocol parameter.** No verifier, prover, or attacker tunes it.
   It is a device for probing the fibre distribution in analysis. It is *not* the query count
   `t` (which enters as `(1−δ)^t`, a different dependence), and it is *not* the batching
   parameter. There is no "temperature" knob in FRI.
2. **None of this is an attack.** Every statement above is about *counting* and about *which
   proof techniques can work*. Nothing here bounds an adversary's computational cost, and
   "approaching criticality" does not mean "computationally easier to break."
3. **The `γ < γ_c` failure is a counting/existence statement**, not an efficient attack — KKH
   and Kambiré *construct* the bad instances (Kambiré unconditionally, via quantitative Linnik,
   with bad primes `p < n^A`), which is a very different thing from an efficient adversary
   against a deployed system.
4. **The condensate cost of §2 is a lower bound on the list**, hence a ceiling on provable
   soundness — not a demonstration that current deployments have lost those bits. Existing
   analyses use *upper* bounds on list size; §2 says how good such an upper bound could ever be.

## 7. Net

| item | status |
|---|---|
| `log₂Λ_max` subtracted bit-for-bit from security | **exact, and the core transfer** |
| condensate cost `H(γ+ρ)/(2γ)` bits, table in §2 | **[DERIV, verified]** — 3.8 bits at `γ=1/8`, 32 at `γ=1/64` |
| `γ_c = H(μ)/(2log₂n)`, `γ_c log₂n` constant at 0.50 / 0.42 | **[VERIFIED]** — KKH as an entropy budget |
| condensate visible only in last `log₂B = O(1)` FRI rounds | **[DERIV]**, via the proved fold bijection |
| minimum moment order `k* ≈ log₂ n`, growing | **[MEASURED]** — retires second-moment approaches |
| deployed security improvement from our *positive* results | **zero** (unchanged) |
| *design* consequence of the condensate tax | **interior optimum** `γ≈1/26…1/38`; realizable saving **1.6×**, not 2× (§5) |
| any attack, or any statement about adversary runtime | **none** |
