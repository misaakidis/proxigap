# Entropy, critical temperature, and why averaging fails: a freezing transition

> **⚠ SUPERSEDED IN PART (2026-07-21) — see `ENTROPY_ROUND2_CORRECTIONS.md`.**
> Two claims below are **WITHDRAWN**: (1) the "freezing transition at `k* ≈ 12`" — it is the
> trivial asymptotic `(1/k)log₂Z = log₂Λ_max + (log₂N_max)/k`, and the sharp case merely had
> ground-state degeneracy `N_max = 1`; there is **no phase transition in `k`**, and the correct
> statement is `k* ≈ log₂N_max ≈ log₂ n`, **growing with `n`**. (2) the `γ`↔BCS-gap mapping —
> a name-pun; correctly, `1/(2γ) = B = n/d₀` is the **effective system size** (block count), so
> `log₂Λ₀ = B·H(μ)` is ordinary extensive entropy and there is no inversion. Consequence worth
> keeping: at constant `γ`, `B = O(1)`, so the condensate has **no thermodynamic limit** and
> cannot be the difficulty; the gas carries the `Θ(n)` degrees of freedom.
> **Still valid below:** `k` as inverse temperature; the entropy balance
> `γ_c = H(μ)/(2C log₂ n)`; the coding-entropy framing (GV = Johnson at one end, entropy balance
> at the other); the third-law reading (now exact: residual entropy `= log₂N_max = log₂ n`).

*2026-07-21. The superconductivity/entropy question, worked out. Two results: (1) the Rényi
order `k` **is** inverse temperature, and we **measure a freezing transition** at `k* ≈ 12` —
which converts "our methods average, the question is extremal" from a complaint into a phase
transition with a location; (2) the KKH boundary `γ_c` is derivable as an **entropy balance**
with an explicit constant, verified. Plus the coding-theory entropy connection, which is direct.
Scripts inline (see git). Companion to `ROTON_SOFTENING.md`, `seed_formula_lattice_gas.md`.*

---

## 0. Two temperature axes — do not conflate them

This has to be said first, because the corpus has been bitten repeatedly by comparing two
different quantities as one.

| axis | role | critical value |
|---|---|---|
| **`k`** (Rényi/moment order) | genuine **inverse temperature** `β`, probing a *fixed* system | freezing at `k* ≈ 12` **[MEASURED]** |
| **`γ = w/n`** (the proximity gap) | the **tuning/coupling** parameter — like pressure or doping | `γ_c ≈ H(μ)/(2C log₂ n)` (KKH) |

The phase diagram is two-dimensional, `(γ, k)`. Everything below keeps them separate.

## 1. `k` is inverse temperature, exactly

Set `E(z) = −log G(z)`. Then

```
    Z(k) = Σ_z G(z)^k = Σ_z e^{−k E(z)}
```

is a partition function at inverse temperature `β = k`; the Rényi entropies are its free
energies; and `Λ_max = max_z G(z)` is the **ground state** (`T → 0`). The min-entropy identity
already banked — `Λ_max = 2^{−H_∞}` — is precisely "the residue is a zero-temperature quantity".

## 2. The freezing transition — measured

Free energy per unit `β`, `(1/k)·log₂ Z(k)`, must decrease to `log₂ Λ_max` as `k → ∞`. Measured
(`n=32`, exact enumeration):

| `k` | 1 | 2 | 4 | 8 | 12 | 16 | 32 | truth `log₂Λ_max` |
|---|---|---|---|---|---|---|---|---|
| `m=8, p=3329` | 23.33 | 12.20 | 6.93 | 4.93 | **4.809** | **4.807** | **4.807** | **4.807** |

The free energy **plateaus exactly at the ground-state value by `k* ≈ 12`** and stays there.
That is a genuine **freezing transition** — above `β_c` the free energy is linear in `β`, the
thermodynamics is dominated by the single lowest state, and annealed ≠ quenched. This is the
Random Energy Model picture (Derrida); the corpus's own `rem_extreme_value.md` is literally REM
analysis, and independently measured the same crossover `k ≈ 8–16` at challenge density
(`random_self_reducibility_fibres.md`). Two independent routes to the same `k*`.

Note which case freezes sharply: `m = 8` (`4 | m`, so `Λ₀ = 28 = Λ_max`, a real condensate).
The pure-gas cases `m = 5,6` (`Λ₀ = 0`) converge slowly and are still drifting at `k = 32`.
**The condensate is what freezes.** That is the two-fluid split appearing thermodynamically.

## 3. This is the sharpest form of our central barrier

> **Averaging methods compute the high-temperature free energy. `Λ_max` is the zero-temperature
> ground state. A freezing transition at `β_c = k* ≈ 12` separates them.**

Below freezing annealed = quenched, so moments are computable *and* uninformative; above
freezing they coincide with the max, so they are informative *and* as hard as it. This is not a
technical shortfall — it is a phase transition in the moment index, and it explains the measured
moment-circularity onset (`k ≈ 8–16`) rather than merely restating it.

**Quantitatively**, at `k = 2` — where every Cauchy–Schwarz / second-moment / large-sieve
argument in the corpus lives — the free energy reads **12.195 against a truth of 4.807**: wrong
by a factor `2.5` *in the exponent*. Every such method is deep in the unfrozen phase. That is
why they all capped at Johnson, and it is a structural reason, not an accident of technique.

## 4. The critical temperature from an entropy balance — with explicit constant

`Λ₀ = C(n/d₀, m/d₀)` with `n/d₀ ≈ 1/(2γ)` and `m/n = μ`, so

```
    log₂ Λ₀  ≈  H(μ) · n/d₀  =  H(μ)/(2γ)        i.e.   log₂Λ₀ · γ → H(μ)/2 .
```

**[VERIFIED]** `log₂Λ₀·γ = 0.383 → 0.456 → 0.485` as `γ = 1/16, 1/64, 1/256` at `μ=1/2`
(`H/2 = 0.5`), and **independent of `n`** across `n = 2^14, 2^18, 2^22` — the scale-free
signature of a critical point. (Also matches at `μ=1/4`: `→ 0.406 = H(1/4)/2`.)

Polynomial means `log₂Λ₀ ≤ C log₂ n`, hence

```
    γ_c  =  H(μ) / (2C·log₂ n) .
```

**The KKH boundary is an entropy balance: the transition sits where the coset-packing entropy
per unit gap equals `log n`.** This is the `T_c` analogue — in BCS, `T_c` balances condensation
energy against thermal entropy; here `γ_c` balances condensate entropy `H(μ)` against `log n`.
(Structural inversion worth noting: in BCS the condensate grows as the gap *opens*; here `Λ₀`
grows as the gap `γ` *closes*.)

## 5. Coding-theory entropy — yes, directly, and it is already load-bearing

The answer to "does capacity point to coding-theory entropy" is yes, and it is not an analogy:

- **capacity** `1−ρ` is a Shannon-entropy statement;
- **Gilbert–Varshamov** is `R_GV = 1 − H(δ)`, pure binary entropy;
- we **proved** `GV threshold = Johnson threshold` exactly **[THM, banked]**;
- `Λ₀`'s growth exponent is `H(μ)` — *the same binary entropy* (§4).

So coding-theoretic entropy already governs **both** ends of our window: the provable end
(Johnson = GV, entropy identity) and the refuted end (`γ_c`, entropy balance). **The residue is
exactly the gap between two entropy-determined boundaries** — which is a satisfying place to
find oneself, and it says any proof must be entropy-accounting of a kind finer than either
boundary uses.

**Third-law framing.** As `T → 0`, `S → log(ground-state degeneracy) = log Λ_max`. The third law
says residual entropy vanishes; systems like ice violate it with *extensive* residual entropy.
So: **residue ⟺ residual entropy is `O(log n)`, not `Θ(n)`** — no residual entropy per site.
Crystallization = extensive residual entropy = third-law violation.

## 6. The lesson for cryptanalysis — stated conservatively

What follows **safely**:

1. **A minimum moment order for any moment-based soundness proof.** Any argument whose only
   input is the `k`-th moment with `k < k*` provably cannot reach the worst-case bound: it
   computes the annealed value, and below freezing that differs from the quenched truth. `k*`
   is measurable (`≈ 12–16` here). Second-moment techniques sit at `k = 2`, off by 2.5× in the
   exponent. **This tells a proof engineer the minimum order they must control before starting.**
2. **Security margin = distance from criticality.** `γ_c` is a genuine critical point; deploying
   near it means operating where the condensate entropy is comparable to `log n` and `Λ₀`
   diverges. The security-ledger's factor-2 query gap is, in these terms, the distance from the
   critical point.
3. **The soundness break at `γ < γ_c` has an entropy accounting**: a cheating prover has
   `2^{H(μ)/2γ}` coset-structured options at one syndrome. This re-derives KKH's regime as
   thermodynamics rather than construction.

What does **not** follow, and I flag it to prevent over-reach: none of this is an *attack* or a
statement about algorithmic cost. It is about counting and about which proof techniques can
work. "Near criticality" does not here mean "computationally easier to break" — no such claim is
supported.

## 7. Net

- **[MEASURED]** freezing transition at `k* ≈ 12`; the **condensate** is what freezes.
- **[DERIV, VERIFIED]** `γ_c = H(μ)/(2C log₂ n)` — the KKH boundary as an entropy balance,
  scale-free in `n`.
- **[Framing, sharpest yet]** the averaging barrier is a *phase transition in the moment index*,
  which explains the `k ≈ 8–16` circularity rather than restating it, and quantifies the `k=2`
  deficit at 2.5× in the exponent.
- **[THM, banked + new reading]** both ends of the open window are entropy-determined
  (GV = Johnson at one end, entropy balance at the other); the residue is the gap between them.
- **Caveat:** the freezing measurement is at `w = 2` (degenerate corner), but the crossover `k*`
  independently matches `rem_extreme_value.md` / `random_self_reducibility_fibres.md` at
  challenge density `A ≲ 1`, so the location is corroborated at the right parameters.
