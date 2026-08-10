# THE POWER SAVING: the whole remaining prize is **a power saving of `0.188`** in `Σ_t P(t)`. Derived
# here: `T(1) = E|1+2cosθ| = 1/3 + 2√3/π = 1.43599` in closed form, giving the ℓ¹ bound
# `X_p ≲ T(1)^m = 2^{66.82}` — `8.3` bits better than the energy floor. Clean primes exhibit
# `p^{−0.2615}` cancellation; the prize needs `p^{−0.1883}` from every prime; **the gap is `0.073` in
# the exponent.** Also, stated baldly: we currently hold **no nontrivial unconditional bound on `X_p`
# at all.**

*Continuing the fibre architecture, which the descent round argued is the only viable machinery.
Two corrections of my own bookkeeping, one new constant, one reformulation that changes the currency
of the problem. **[verify]** marks hand arithmetic.*

---

## 1. Bookkeeping first: two moments that are not the same moment

I have been sloppy between two objects and they differ by everything:

- **`N_k` (per-prime)** `= #{k`-tuples of ternary vectors with `Σ ±v_j ≡ 0 mod p}`; Hölder on the
  exact sum gives `X_p + 1 ≤ N_k^{1/k}`. At the prize the *annealed* `N_5 = 3^{5m}/p = 2^{758.85}`,
  whose fifth root is `2^{151.77}` — **already over budget**. So the per-prime Hölder ladder cannot
  reach `2^{128}` even at its annealed value. **[verify]**
- **`M_k` (family)** `= Σ_p X_p^k`, the object the banked architecture actually uses (`M_5 ≤ 2^{640}`
  ⟹ `X_max ≤ 2^{128}`). This is the fibre-profile moment, and by At-Most-One-Prime it counts
  `5`-tuples of ternary vectors whose norms share their largest prime factor.

**The ladder is a family ladder, not a per-prime one.** Recorded because the two readings differ by
`24` bits at `k = 5` and I had them merged.

## 2. The sum-bound route is vacuous — stated so it is not retried

Quinary norms satisfy `|N(σ_u)| ≤ 512^{64} = 2^{576} < p^3`, so each carries **at most two** family
primes, giving `Σ_p Q_p ≤ 2·9^m`. Feeding that into `X_p ≤ √Q_p`:

  `X_max ≤ √(2·9^m) = √2·3^m = 2^{203.37}` — **worse than the trivial `X_p ≤ 3^m = 2^{202.87}`.**

> **So it gives nothing.** And more importantly, checking it forced the honest audit: **we hold no
> nontrivial unconditional bound on `X_p`.** The energy bound `√Q_p = 2^{75.12}` needs `Q_p` near its
> mean; the packing bounds are astronomically weak; the gates bound `λ_1`, not the count. Every
> number we quote for `X_p` is model-based. That should be said plainly rather than carried
> implicitly.

## 3. NEW: the ℓ¹ bound and the constant `T(1) = 1/3 + 2√3/π`

From the exact identity `X_p + 1 = (1/p)Σ_t P(t)`, the triangle inequality gives
`X_p ≤ (1/p)Σ_{t≠0}|P(t)| + 3^m/p`. Under Myerson's equidistribution (the orbit coordinates become
independent uniform angles), `Σ_{t≠0}|P(t)| ≈ p·T(1)^m` with `T(1) := E_θ|1 + 2cos θ|`.

**Closed form, derived.** `1+2cosθ ≥ 0` exactly on `|θ| ≤ 2π/3`, so

  `T(1) = (1/2π)[(4π/3 + 2√3) − (2π/3 − 2√3)] = (2π/3 + 4√3)/(2π) = 1/3 + 2√3/π = 1.435995…`

> **`X_p ≲ T(1)^{128} = 2^{66.82}`** — **`8.3` bits better than the energy floor `2^{75.12}`**, and by
> a completely different route (first absolute moment, not second). **[verify]**

*(The scanner reported `Var(log|1+2cosθ|)` unpublished; `T(1)` is the companion constant and is the
one that actually bounds the fibre. Note `E[log|·|] = 0` while `log T(1) = 0.3618` — the Jensen gap
of the unit, and the entire reason the ℓ¹ bound exceeds `1`.)*

## 4. THE REFORMULATION: the prize is a power saving of `0.188`

Now compare what the sum must do against what its terms permit.

| quantity | value |
|---|---|
| `Σ_{t≠0}\|P(t)\|` (no cancellation) | `≈ p·2^{66.82} = 2^{322.32}` |
| `Σ_{t≠0}P(t)` **needed** for `X_p ≤ 2^{18.7}` | `≈ p·2^{18.7} = 2^{274.20}` |
| `Σ_{t≠0}P(t)` **observed** at a clean prime (`X_p = 0`) | `p − 3^m ≈ p = 2^{255.50}` |

> **Required cancellation: `2^{274.20−322.32} = 2^{−48.12} = p^{−0.1883}`.**
> **Cancellation clean primes actually exhibit: `2^{255.50−322.32} = 2^{−66.82} = p^{−0.2615}`.**
>
> **The entire remaining prize is a power saving of `0.1883` in `Σ_t P(t)`, uniformly over the family
> — and clean primes already deliver `0.2615`. The gap is `0.073` in the exponent.** **[verify]**

Three things this buys, and they are why it is worth the round:

1. **The currency is now standard.** "Power saving `θ`" is the native unit of exponential-sum
   theory. Square-root cancellation is `θ = 1/2`; we need `θ = 0.188`, **well under half of
   square-root**. The problem stops being "beat a `56`-bit gap" and becomes "obtain a modest power
   saving", which is the kind of statement Weil/Deligne/Burgess machinery is built to produce — and
   which, per the effectivity bar, is the one admissible toolkit.
2. **It prices the difficulty honestly in both directions.** Full square-root cancellation would give
   `X_p ≤ 3^{m/2}/√p = 2^{−26.3}` — far *below* `1`, i.e. massively more than needed. We need only
   `38%` of square-root.
3. **It localizes the obstruction.** The sum has `p−1` terms of typical size `T(1)^m`; the needed
   saving is uniform over the whole family, so this is again a `∀`-statement — the quantifier barrier
   in its final and cleanest form.

## 5. What the conservation law does not do

For completeness, an honest negative I checked before relying on it. `∏_{t≠0}P(t) = 1` gives
`Σ_{t≠0}log|P(t)| = 0`. Maximising `ΣP(t)` subject to that and `|P| ≤ 3^m` allows `a` cosets at full
height with the rest at `s < 1`: `a·3^m ≈ pX_p` needs `a = 2^{71.33}`, and the balancing
`|log_2 s| = 202.87·2^{−184.17}` is utterly negligible. **The constraint is satisfiable, so the
conservation law alone forbids nothing.** It is a rigidity on the geometric mean and the prize lives
in the arithmetic mean; only the *tail profile* (the large-deviation rate, i.e. `Var(λ) = π²/9` and
its Legendre transform) can bite.

## 6. Standing

**BIT-GAIN 0.0000** on `δ*`; the per-prime model bound improves `75.12 → 66.82`, and the obligation is
restated in a new currency.

Owned this round: the separation of the **per-prime `N_k`** from the **family `M_k`** ladders, with
the observation that the per-prime Hölder ladder is over budget by `24` bits even annealed; the
**vacuity of the `Σ_p Q_p` route** and the resulting honest audit that **no nontrivial unconditional
bound on `X_p` exists**; the closed form **`T(1) = 1/3 + 2√3/π = 1.435995`** and the resulting **ℓ¹
bound `X_p ≲ 2^{66.82}`**, `8.3` bits under the energy floor by an independent route; the
**power-saving reformulation** — the prize is `θ = 0.1883` uniformly, clean primes give `0.2615`, gap
`0.073` — putting the obligation in the native currency of the one admissible toolkit; and the
checked negative that the conservation law alone forbids nothing.

**Not claimed:** `T(1)^m` as a theorem (it is Myerson-equidistribution, which is ineffective — the
effectivity bar applies to *this* step and it is now the precise place where effectivity is needed);
the `[verify]` arithmetic; and any bound that survives without the equidistribution input.

**Queued for the experimentalist (batch live, not interrupted):** measure `Σ_t|P(t)|/(p·T(1)^m)` at
`m = 8, 12, 16` — does the ℓ¹ norm track `T(1)^m`? — and measure the realized power saving
`θ(p) = log(|Σ_t P(t)|/Σ_t|P(t)|)/log p` across the sweep, with its distribution and worst case.
**`θ` is now the single number the program is about.**
