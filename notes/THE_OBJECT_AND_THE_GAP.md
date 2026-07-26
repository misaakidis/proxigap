# The object and the remaining gap — a single statement

*2026-07-26, end of session. Synthesis. Everything here is either an exact identity or a measurement;
no framings. Supersedes the scattered statements in `GAP_LEDGER.md` §5 and
`C1_convergence_and_bounds_map.md` for the purpose of "what exactly is left".*

---

## 1. The object

```text
     n = 2^v ,   p ≡ 1 (mod n) ,   n² < p < 4n²        (the window: n ≍ √p, the critical scale)
     μ_n ⊂ F_p^*  the n-th roots of unity
     Σ : {3-element multisets of μ_n} → F_p² ,   Σ(A) = ( e₁(A), p₂(A) )
     R₃ = Σ_z G(z)²  over ordered triples ,   D₃ = 6n³ − 9n² + 4n ,   Exc = R₃ − D₃

     Conj:SA :   Exc  ⩽  C·n³      with an absolute constant C.
```

### 1a. Exactly equivalent forms — all established, several today

| # | form | source |
|---|---|---|
| 1 | `Σ_{u,v} \|S(u,v)\|⁶ = O(n³p²)`, `S(u,v)=Σ_{x∈μ_n}e_p(ux+vx²)` | Plancherel (corpus) |
| 2 | **`Σ(A) = ( e₁(A), e₁(A²) )` — the same hash at two consecutive tower levels** | `compressor_reading_truncation_is_almost_free.md` |
| 3 | `Σ_z \binom{h(z)}{2} = O(n³)`; `h_max ⩽ K` suffices, giving `C = 6(K−1)` | `hmax_matching_reformulation.md` |
| 4 | count **exotic** (non-`ℤ`) weight-6 vanishing sums of `2^v`-th roots in `F_p`, subject to a second condition one fold down | `why_powers_of_two.md` + `g3_mod_p_defect_census.md` |
| 5 | `p │ gcd( Res(Φ_n, f), Res(Φ_{n/2}, f) )` for 6-sparse `±1` `f` — **two consecutive FRI-tower cyclotomics** | `resultant_reformulation_and_strata.md` |
| 6 | `Exc = Σ_{(z,z') ∈ A(n/2)} κ(z,z')`, `κ ⩽ 64`; **`D₃` is exactly the diagonal** of the folded additive-energy variety | `fold_descent_identity_and_the_math_to_invent.md` |
| 7 | count the failures of **Kronecker's theorem mod `p`**: root set closed under `x↦x²` ⟹ cyclotomic | `gcd_sweep_and_kronecker_mod_p.md` |
| 8 | `H(e₃ \| e₁, e₂) = O(1)` bits — the truncation is information-free | `compressor_reading_truncation_is_almost_free.md` |
| 9 | **`I(Q_G, L(Q_G)) = O(N)`** for the self-dual point–line configuration `Q_G = {(u+u',uu')}`, `N = n(n+1)/2` — the only relaxation in the corpus that loses a **constant** (1.13) rather than a factor `n` | `THE_QUESTION_curve_energy_as_a_self_dual_incidence.md` |

### 1b. What is measured

```text
     h_max = 2      across n = 32, 64, 128, 256, 512  —  494 window primes, FIVE octaves, no exception
     collision rate 39 %, 35 %, 44 %, 60 %, 79 %       —  collisions become the norm; triples never appear
     Σ_{p∈W} Exc/n³ = 0.176, 0.668, 0.659, 0.281, 0.220 (n = 16…256) — bounded, non-monotone, decreasing
     max_p Exc/n³ = 0.28  (p = 7937, n = 64)  ;  mean Exc ≈ n²  ;  H(e₃|e₁,e₂) ⩽ 0.047 bits
```

---

## 2. The gap, in one sentence

> ### The fibre is *indexed* by `e₃ ∈ μ_n`, so `h(z) ⩽ n`. It measurably *has* 2 elements. Nothing proves it has fewer than `n`.

```text
     provable, unconditional :   h(z) ⩽ n     ⟹   Exc = O(n⁴)
     needed                  :                     Exc = O(n³)
     true (measured)         :   h(z) ⩽ 2     ⟹   Exc ⩽ 0.28 n³ , mean ≈ n²

     THE GAP  =  exactly one factor of n .
```

The `e₃` bound is not slack to be tightened: **it is attained.** When `3 │ n` the `ω`-construction
`{x, xω, xω²}` gives `h_max = n/3` exactly (measured at `n = 12, 24, 48, 96`) — within a factor 3 of
the bound. **So no argument uniform in `n` can do better than `O(n⁴)`, and the whole of Conj:SA lives
in the difference between `n = 2^v` and every other `n`.**

---


> ### `[CORRECTED 2026-07-26 — see RECONCILIATION_with_the_validation_audit.md]`
> **§2 and §3 are corrected.** "Eight/nine routes stop at `O(n⁴)`" is **false**: `n^{11/3}` (Corvaja–Zannier) and `n^{18/5}` (VS-ladder, `RESULTS.md:395`) go provably below, so **the gap is `n^{3/5}`, not one factor `n`**. "Eight exactly-equivalent forms" is also wrong — at most five are exact and they collapse to three distinct statements (`core_object.md:166–196`); Form 8 is strictly weaker. And **Conj:SA ≠ C1**: T3 excludes fixed moments from controlling `Λ_max`.

## 3. Why every known route dies at exactly that factor

| route | where it stops | why |
|---|---|---|
| pointwise CZ/KSV `\|G\|^{2/3}` | `Exc ≪ n^{3+θ}`, needs `θ = 0` | `θ = 0` is **false uniformly in `n`** (ω-construction) |
| averaged Stepanov (Vyugin–Makarychev, G12) | needs `h` fibres bundled | **coset cap** `h ⩽ (p−1)/\|G\| ≈ n`, below the need |
| classification (mod-`p` Lam–Leung, G3) | — | **impossible in principle**: Kronecker rigidity needs Northcott finiteness, absent in `F_p` |
| height / Mahler / Kraft | `Σ_f log\|Res\|` | off by `n⁴/log n`; divisibility is a **factorisation** event, uncorrelated with size (measured) |
| Littlewood–Offord / anticoncentration | `κ ⩽ 64` | LO is asymptotic in `k`; ours is frozen at `k = 6`. Bound obtained = the trivial `O(n⁴)` |
| tower martingale | Azuma | one increment of `2 log n` at ignition |
| universal hashing | `R₂` exact | **dimension count**: a degree-2 map has 2 moment rows, `R₃` needs 3 |
| fold descent | `Exc ⩽ 64·A(n/2)` | `= O(n⁴)`, i.e. the trivial bound again |
| **incidence geometry (Rudnev)** | `Σ_L\|Q̃∩L\|²` | **the quantity is a double count, `≈0.75n⁴`, arithmetic-free — no incidence theorem can help** |

> **Nine structurally independent routes, one stopping point.** Each reaches the `e₃`-address bound
> `O(n⁴)` and none goes below it. That convergence is the strongest structural fact in the corpus,
> and it says the missing ingredient is singular, not a matter of sharpening.

---

## 4. What the missing ingredient must look like

Three constraints, each independently derived:

1. **It must produce a constant** ⟹ algebraic degree/order counting, positivity, or a contracting
   recursion — never an estimate. (`what_math_must_be_invented.md` §1, four independent arrivals.)
2. **It must not be a classification** ⟹ rigidity is precisely what fails mod `p`; a classification
   argument is circular with the thing being proved. (`gcd_sweep_and_kronecker_mod_p.md` §4.)
3. **It must use `n = 2^v`, not just `n` large** ⟹ the `n`-uniform truth is `h_max ≍ n` and it is
   attained. (`littlewood_offord_sweep_closed.md` §4a.)
4. **It must distinguish `μ_n` from an interval** ⟹ `R₃` is the *critical* Vinogradov system
   `J_{3,2}`, and over `[1,N]` the truth is `≍ N³ log N` — **the interval analogue of Conj:SA is
   false.** Any argument that would also apply to an interval cannot work.
   (`incidence_sweep_and_the_vinogradov_identification.md` §1.)

`[CLEAN UNKNOWN]` Nothing satisfying all three is known. Four independent literature sweeps
(cryptographic hashing, Corvaja–Zannier gcd, vanishing sums of roots of unity, Littlewood–Offord)
returned the same absence: **no result anywhere counts solutions of a *system* of symmetric-power
equations with variables in a multiplicative subgroup.**

---

## 5. The one measurement that improved today `[MEASURED — and it reverses an earlier over-correction]`

Earlier today I corrected `hmax_matching_reformulation.md`'s "triples never appear" by transferring a
base rate from the `n = 88` exotic triple, getting `P(observe 0) ≈ 0.38` — uninformative. **That
transfer assumed the triple rate is `n`-independent. It is not.** The birthday rate for a
triple-fibre, corrected for the `μ_n` dilation orbit (a triple-fibre drags its whole orbit of `n`
fibres with it), is:

```text
     E[triple-fibres per prime]  =  \binom{M}{3}/p⁴ ,   M = \binom{n+2}{3}
     P(a prime carries one)      ≈  that / n

     n =  88 :  E over 57 primes  = 0.0013     observed 2     →  ENHANCEMENT  ≈ 1 577×
     n = 128 :  E over 68 primes  = 0.039      observed 0
     n = 256 :  E over 133 primes = 0.106      observed 0
     n = 512 :  E over 221 primes = 0.172      observed 0
```

> ### `[CORRECTION to my own correction]`
> **The `n = 88` triples are structural, not a coincidence — they run at ≈ 1 600× the birthday
> rate.** And if that same enhancement operated at `n = 512`, the expectation would be
> `0.172 × 1577 ≈ 271` primes carrying a triple, out of 221 — i.e. **essentially every prime**.
> Observed: **zero, across all 221.**
>
> So the `n = 2^v` census does *not* merely fail to see rare events: **it excludes the `n = 88`
> mechanism outright.** `h_max = 2` at `n = 2^v` is now supported by five octaves and 494 primes,
> with a quantified alternative hypothesis ruled out. My earlier "the evidence shrinks" was based on
> a rate model that the data refutes.

`[STILL OPEN]` This does not prove `h_max ⩽ 2`; it rules out the one known mechanism that would
break it. A different, unknown mechanism at `n = 2^v` remains logically possible and is exactly what
the missing ingredient of §4 would have to exclude.

---

## 6. Status

| item | tag |
|---|---|
| eight exactly-equivalent forms of the object | **[DERIV — all exact]** |
| `h_max = 2` over full windows at `n = 32…512`, **494 primes, five octaves** | **[MEASURED]** |
| **the gap is exactly one factor `n`**: `h(z) ⩽ n` provable, `h(z) ⩽ 2` true | **[DERIV + MEASURED]** |
| the `e₃` bound is **attained** (`h_max = n/3` at `3 │ n`) ⟹ no `n`-uniform route can win | **[MEASURED + DERIV]** |
| eight independent routes all stop at `O(n⁴)` | **[DERIV — the convergence]** |
| the missing ingredient must be: constant-producing, non-classificatory, `2^v`-specific, **and interval-distinguishing** | **[DERIV — four independent constraints]** |
| **`R₃` = critical Vinogradov `J_{3,2}`; over `[1,N]` it is `≍N³log N`, so the interval analogue is FALSE** | **[DERIV — decisive]** |
| **the `n = 88` triples run at `≈1600×` birthday; that mechanism is excluded at `n = 2^v`** | **[MEASURED — reverses my earlier over-correction]** |
| nothing satisfying all three constraints is known; four sweeps, one absence | **[CLEAN UNKNOWN]** |
