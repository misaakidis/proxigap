# THE PRIZE — ROUND 140: the two-level Theorem A at rung 4 (exact, verified), the nome law `q_t = 2^{−1/(t−2)}`, and the correction to "backing off doesn't help": one rung back is the sweet spot

**2026-08-16.** The backtracking round. The fold factorizes the rung-4 class count exactly; the
level-2 factor is certificate-killed; the outer sum carries a computable nome; and the resulting
ladder table shows the unconditional gap is **not** uniform: it shrinks from 99.6 bits at the last
rung to **67 bits** one rung back — the smallest gap in the programme — before blowing up again at
rung 5. R130's "deeper rungs are worse" compared `t = 3` to `t = 5` (the `μ_4` level) and never
tested `t = 4`; this round fills that gap and revises the verdict.

> **A. TWO-LEVEL THEOREM A (rung 4; exact; verified cell-by-cell at `n = 16`, `p = 17, 97, 113`).**
> For `|S| = s` with `p₁(S), p₂(S)` pinned, writing `u` = the ternary pair-vector, `f` = the
> full-pair indicator on `Z(u)`, `β = α²`:
> ### `N(λ₁,λ₂) = Σ_{u: syn_α(u) = λ₁} #{f binary on Z(u), |f| = (s−k(u))/2, syn_β(f) = κ(u,λ₂)}`
> — the inner count is a **level-down fixed-weight class count over `𝔭₂ ⊂ ℤ[ζ_{128}]`**, whose own
> antipodal structure is the pairing `i ↔ i+64` (`β^{i+64} = −β^i`). Decomposition `==` brute
> force at all three primes (max classes 17, 4, 3 — matching the earlier DP measurements).
>
> **B. THE LEVEL-2 FACTOR IS CERTIFICATE-KILLED (exact shell counts of `ℤ^{64}`).**
> `𝔭₂` has certificate `p^{2/64} = 250.5` (Theorem 132-A rank-1 for `ℚ(ζ_{128})`), and
> ### `Σ_{m ≥ 250} N_m^{ℤ^{64}}·q^m ≤ 2^{−57.9}` at `log₂(1/q) = 0.985`
> — **no arithmetic input beyond the certificate**: the level-down residual is unconditionally
> negligible, because halving the dimension squares the certificate exponent. (At `log₂(1/q) = 0.5`
> it is `2^{64.4}` — not killed; the nome matters, which is exactly §C.)
>
> **C. THE NOME LAW.** The outer weight is `g(k) = C(⌊(128−k)/2⌋, ⌊(131−k)/4⌋)`; measured ratio
> per unit `k`: `0.7015` against `2^{−1/2} = 0.7071` — the rung-4 outer sum is a theta at nome
> `q₄ = 2^{−1/2}`. Generally the rungs carry
> ### `q_t = 2^{−1/(t−2)}` (`t=3: 0.500`, `t=4: 0.707`, `t=5: 0.794`)
> — the same law R130 found for `d`-levels (`q_d = 2^{−1/ν(d)}`), now derived from the two-level
> factorization: each extra pinned power sum halves the deviation cost per unit norm.
>
> **D. THEOREM B AT RUNG 4.**
> ### `N₄(λ₁,λ₂) ≤ C(63,32)·√2·(1 + 2^{−57})·ρ_{q₄}(𝔭)`, `q₄ = 2^{−1/2}`.

---

## 1. The backtracking table (the round's deliverable)

| rung | `δ` | requirement on the residual | proved unconditionally | **gap** | RSD-conditional margin |
|---|---|---|---|---|---|
| `t=3` | `125/256` | `ρ_{0.505}(𝔭) ≤ 2^{2.85}` | `2^{102.46}` (R119) | **99.6** | 2.85 bits |
| **`t=4`** | **`124/256`** | **`ρ_{0.707}(𝔭) ≤ 2^{66.83}`** | `2^{133.8}` (coprime at that nome) | **67.0** | **65.3 bits** (`N₄ ≤ 2^{61.7}`) |
| `t=5` | `123/256` | outer lattice becomes `𝔭𝔭₃` (det `p²`, cert 250) at `q₅ = 0.794` | counting: `≈ 2^{237}` | ≫ | ~66 bits (RSD on `𝔭𝔭₃`, `s = 0.233`, `ρ ≈ 0`) |

Three readings:

1. **Backing off ONE rung shrinks the unconditional gap by 32.6 bits** (99.6 → 67.0): the target
   relaxes by 64 bits (crystal `C(128,65) → C(63,32)`) while the nome degradation costs only ~31
   (the coprime bound moves `2^{102.5} → 2^{133.8}`). **Rung 4 is the sweet spot.**
2. **Backing off TWO rungs overshoots**: at `t=5` the outer lattice gains the enormous certificate
   250 but the nome `0.794` is too warm — the counting bound explodes to `2^{237}`. R130's verdict
   was correct for `t=5` and is now mechanised; it simply never applied to `t=4`.
3. **Conditionally, everything `t ≥ 3` closes under RSD** with margins 2.85, 65.3, ~66, … — the
   deeper rungs are conditional afterthoughts; the entire conditional tension is at `t=3`.

## 2. The shell form of the rung-4 target (how weak the needed statement is)

`ρ_{0.707}(𝔭) ≤ 2^{66.8}` is implied by the shell bounds
### `N_m(𝔭) ≤ 2^{m/2 + 66}` for all `m ≲ 400`,
which sits **~122 bits above the heuristic truth** (`ρ_{0.707}^{true} ≈ 2^{−55}` for a typical
prime — the peak of `N_m^{ℤ}q₄^m/p` at `m ≈ 185`). Even `2^{130}` vectors at norm 126 would be
tolerable. Coverage today: Candidate 137-A covers `m ≤ 17` (`N_{16} ≤ 2^{56}` vs needed `2^{74.8}`
✓) and fails from `m ≈ 20` (`2^{85.6}` vs needed `2^{76.8}`); kissing/units cover nothing past 31;
the frozen zone `[20, 126]` at this warmer nome is again the whole problem — but the requirement
per shell is now `2^{m/2+66}` instead of essentially-nothing, which is the weakest statement the
programme has ever needed. **Open 140-A: prove `N_m(𝔭) ≤ 2^{m/2+66}` for `20 ≤ m ≤ 400`.**

## 3. Honesty and placement

- The `max_λ N` framing is the programme's established `ε_mca` surrogate (LANDING C.5–C.7 families
  are these classes); the all-words safety quantifier is untouched by this round (it lives in
  R139's fold-induction boundary lemma).
- Rung 4's conditional closure (`2^{61.7}`, margin 65.3 bits) is not new in kind — R130 knew
  deeper rungs close under RSD — but the two-level machinery makes it exact, and the 65-bit margin
  at `δ = 124/256` is now a *theorem modulo RSD* with all constants explicit.
- The measured per-unit ratio `0.7015` vs the clean `0.7071` reflects floor effects in `g(k)`;
  the bound uses the measured ratio direction conservatively (larger nome = weaker claim).

## 4. Fences

§A is verified exactly at three primes, `n = 16` (`s = 11`), all classes; the prize-scale form is
the same algebra with `h = 128` — no step depends on `n = 16`. §B's kill is an exact big-integer
computation over all `ℤ^{64}` shells `m ∈ [250, 700]` (tail beyond 700 is dominated and was
checked to be decreasing); it bounds the level-2 factor for the *ternary level-down deviations*;
the full level-down Theorem A/B mechanics mirror R111's and are asserted, not re-proved. §C's law
is derived from the binomial ratios and matches R130's independent `d`-level law. §D carries a
`√2` from the `k ≥ 1` parity shift and the `(1+2^{−57})` from §B. §1's `2^{133.8}` is the R119
coprime bound recomputed at `σ₄ = 3.011` (`θ(0.841) = 4.258`); the `t=5` row's counting bound is a
peak estimate from exact `ℤ^{128}` shells, not optimised. §2's "shells ≤ 400 suffice" truncates
where `2^{m/2+66}q₄^m` decays; the heuristic-truth figure uses the R138 shell counts. **No
unconditional bound on the prize is closed. The prize is not proved.**
