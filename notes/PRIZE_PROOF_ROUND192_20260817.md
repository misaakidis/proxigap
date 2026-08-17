# THE PRIZE — ROUND 192: the candidate final statements, worked and backtracked — **Theorem 192-A** (the CRT transfer recursion, exact and type-preserving), the crystal decomposes through it **as Vandermonde**, and R188's "vacuous-downstairs" guess is corrected: **there is no degenerate branch**

**2026-08-17.** Asked to work directly on candidate final statements and backtrack. Both halves'
finals are stated, one new theorem proved, and the backtrack at `n = 16` both confirmed the
scaffold and corrected the guessed mechanism.
Measurements: `experiments/prize_round192_transfer_20260817.py`.

## 1. Where we are heading: the two final statements

> **FINAL-U (given field).** `F(c) + F(1/c) ≤ 2F(1)` for stable dual pairs in the dispersion
> family (191-B), needed at one temperature (`t′ = 4.6` after the 191-A dualisation) with factor
> 7.18 of room; plus the non-principal extension of 189-A. *Proved so far: the reformulation
> (189-A), the wall (188-A), the local case with exact constant (190-A), the cold-side WLOG
> (191-A).*
>
> **FINAL-D (all words).** The fold-transfer recursion bounds the split-locus incidence count,
> with the crystal as its multiplicative fixed point (this round's 192-A + the alignment lemma
> below); its sharp form is 174-A′.

## 2. Theorem 192-A (proved) — the transfer recursion

CRT splits `Xⁿ−1 = (X^{n/2}−1)(X^{n/2}+1)`, hence `T = T⁻ ⊔ T⁺` and `c(P) = c(P⁻) ∗ c(P⁺)`, so
the incidence form is **bilinear**: `ℓ_W(P) = ⟨c(P⁻), u(P⁺)⟩` with
`u_r(P⁺) = Σ_s c_s(P⁺)·W_{r+s+1}`. Therefore

> ### `count_v(W; d) = Σ_b Σ_{P⁺ ∈ Div_b(X^{n/2}+1)} count_{v−1}(u(P⁺); d−b)`
> — **exact, and type-preserving**: the inner problem is the *same* incidence problem one fold
> level down, with the pushed linear form `u(P⁺)`. ∎ (One paragraph: CRT bijection + bilinearity.)

Verified at `n = 16`: transfer total = direct count, `35 = 35` (crystal) and `1 = 1` (random).

## 3. The backtrack — one confirmation, one correction, one identity

**Correction of R188 §4.** The guessed mechanism was a *dichotomy*: each `P⁺` either makes the
constraint "vacuous downstairs" (degenerate, contributing the full `C(n/2, d−b)`) or recurses.
Measured: **zero degenerate `P⁺` — for the crystal `W` as much as for random `W`.** Every induced
functional is nonzero; the crystal does not operate by killing the constraint. (`b = 7` gives
eight nonzero-constant functionals — automatic misses — the only non-generic behaviour seen.)

**The confirmation, sharper than the guess.** The crystal's 35 distributes through the recursion
as small *inner crystal counts* at even `b` only:

| `b` | aligned `P⁺` | inner count each | contribution |
|---|---|---|---|
| 0 | 1 | 1 | 1 |
| 2 | 4 (= `C(4,1)`, the antipodal pairs) | 3 (= `C(3,2)`) | 12 |
| 4 | 6 (= `C(4,2)`) | 3 (= `C(3,1)`) | 18 |
| 6 | 4 (= `C(4,3)`) | 1 (= `C(3,0)`) | 4 |

> ### `35 = Σ_k C(4,k)·C(3,3−k)` — **Vandermonde's convolution**, the same hinge identity R182 found joining the LO second moment to the lattice count, now appearing as the crystal's *own decomposition through the fold recursion*. The recursion sees the crystal as crystal × crystal: the extremal is the multiplicative fixed point, exactly as FINAL-D requires — but through **alignment of small inner counts**, not through degeneracy.

**The lemma FINAL-D actually needs (restated by the data):** for any `W`, the `P⁺` whose induced
functionals `u(P⁺)` are *simultaneously near-extremal* at level `v−1` number at most
`C(n/4, k)`-many per size — an **alignment bound on the pushed forms**. Both halves of the prize
now end at the same word: upstairs, the unbalanced dual pairs must not proliferate (191-B's
defect sum); downstairs, the aligned `P⁺` must not exceed the antipodal family. **R168's clique
theme is the terminal obstacle on both stages.**

## 4. The 191-B pair-defect wall, priced

Attempting FINAL-U directly: for fixed `x`, the dual pair has `A + B = Σ(c_k+1/c_k)q_k ≥ 2w`,
and for fixed sum the pair maximises at the stability boundary `A = 1`, giving
`P_x ≤ e^{−πt} + e^{−πt(2w+E_x−1)}`. Summed naively this allows every pair with `w ≥ 2` a defect
`≈ e^{−πt}` — divergent. **The loss is exactly the count of unbalanced pairs**, i.e. of `x` whose
`q`-profile aligns with the spread of `c` — the same counting that R189 proved cannot be done
shell-wise and R191 showed cannot be done geodesically. So 191-B's proof must bound *aligned
vectors*, not all vectors: the two-point structure localises the difficulty but does not remove
it. (Recorded so the failure is priced, per campaign practice.)

## 5. The assembled skeleton, with labels

```
GIVEN FIELD:  189-A (proved) → 191-A dualise to t=4.6 (proved) → 190-A local (proved)
              → [OPEN: 191-B / deep vertices = alignment of unbalanced pairs]
              → 188-A endpoint (proved) → factor ≤ 7.18 ⟹ residual ≤ 6.2147
              → [OWED: non-principal extension; h⁻ = 2^63.18]
ALL WORDS:    172 criterion (proved) → 192-A recursion (proved)
              → [OPEN: alignment bound on pushed forms ⟹ Vandermonde is the max]
              → 183 Sperner layer base (proved) ⟹ crystal is the fixed point ⟹ 174-A′
BOTH:         the open steps are one species — bounded alignment — R168's clique,
              upstairs and downstairs.
```

## Fences

192-A is proved (the identity is a partition of `T` by its odd part plus bilinearity) and
verified at one `n`, one prime, two `W`. §3's Vandermonde decomposition is measured at `n = 16`
for one crystal; the "aligned `P⁺` = antipodal divisors" reading matches the counts exactly but
the inner-count values (`3 = C(3,2)` etc.) are observed, not derived here. §4 is an honest
failure analysis, not a result. §5's skeleton labels are as argued in the cited rounds. **No
bound moved. The prize is not proved — both halves now terminate at a single named obstacle:
bounded alignment.**
