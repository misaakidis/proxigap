# THE PRIZE, RIGOROUSLY — ROUND 67: targeted — one theorem that closes a family, and the exact statement that remains
**2026-08-15.** The closing round of the arc, aimed at the prize itself. It produces one new
theorem, composes every reduction into a single remaining statement, and maps every route with its
exact shortfall.

> **THEOREM R-K.** For every `K ≥ 2`, the `K`-tuple (binomial-moment) bound on a list is
>
> > **`|Λ(𝒞,δ,f)| ≤ [n(1−δ) − (k−1)] / [n(1−δ)² − (k−1)]`**, valid whenever the denominator is
> > positive — i.e. exactly when **`δ < 1 − √((k−1)/n)`, the Johnson radius.**
>
> **The threshold contains no `K`.** No higher moment, for any `K`, reaches past Johnson: the
> `K`-dependence cancels out of the condition entirely. *Verified to 12 decimals at all four prize
> rates for `K = 2, 3, 10⁶`, and sound against brute-forced lists.*
>
> **This closes the whole moment family with one calculation** — R59 §5's `t`-body ladder, the
> corpus's `TRIPLE.MOMENT.SPLIT`, and `NOGLASS.DEFICIT.THIRTYTWO`'s `31.998×` were three instances
> of one fact. Together with R59's Theorem R-T (**the complete metric SDP has dual value exactly
> Johnson**), the two largest families of attempts are now closed by theorems rather than by a list
> of failures, and both land on the same constant.

---

## 1. Theorem R-K, proved

Let `c_1,…,c_K ∈ Λ(𝒞,δ,f)`, with agreement sets `S_i` and `a_x := #{i : c_i(x) = f(x)}`.

**(a)** Count disagreeing pairs coordinate by coordinate. Two codewords that agree with `f` at `x`
agree with each other there, so

> `Σ_{i<j} d(c_i,c_j) = Σ_x #{i<j : c_i(x) ≠ c_j(x)} ≤ Σ_x [ C(K,2) − C(a_x,2) ]`.

**(b)** `𝒞` is MDS, so every pair is at distance `≥ d_min = n−k+1`:

> `Σ_{i<j} d(c_i,c_j) ≥ C(K,2)(n−k+1)`.

**(c)** `Σ_x a_x = Σ_i |S_i| ≥ K(1−δ)n`, and `C(·,2)` is convex, so
`Σ_x C(a_x,2) ≥ n·C(K(1−δ), 2)`.

Combining, `n(1−δ)(K(1−δ) − 1) ≤ (K−1)(k−1)`, which bounds `K` exactly when
`n(1−δ)² − (k−1) > 0`. ∎

**The condition contains no `K`.** Hence:

| `ρ` | Johnson `1−√((k−1)/n)` | threshold at `K=2` | `K=3` | `K=10⁶` |
|---|---|---|---|---|
| 1/2 | 0.292893893163 | 0.292893893163 | 0.292894 | 0.292894 |
| 1/4 | 0.500000953675 | 0.500000953675 | 0.500001 | 0.500001 |
| 1/8 | 0.646447958108 | 0.646447958108 | 0.646448 | 0.646448 |
| 1/16 | 0.750001907356 | 0.750001907356 | 0.750002 | 0.750002 |

## 2. The exact statement that remains

Composing every reduction this programme has established:

> **The attack half is settled.** `δ*` is bounded above by the minimum of the Elias radius
> (`0.4961 / 0.7468 / 0.8728 / 0.9362`) and the best explicit construction (R60 §4:
> `0.496094 / 0.746094 / 0.871094 / 0.935547` — the GREM binding level). Both computed exactly.
>
> **The safety half reduces, machine-checked, to one statement.** By the corpus's
> `MCA.REDUCES.TO.SHORTENED.LIST`, `ε_mca(𝒞,δ) ≤ n·L_b/|𝔽|` with `L_b` a list bound for a
> **shortened** RS code on `Z(f₂) ⊆ μ_n`. With `n = 2^20` and `|𝔽| = 2^256` the budget is
> `L_b ≤ 2^108`. So:
>
> > **It suffices to prove `|Λ(RS[𝔽, Z, k], δ)| ≤ 2^108` for every subset `Z ⊆ μ_n` of the relevant
> > size, at `δ` past the Johnson radius.**
>
> **And `Z` is an arbitrary evaluation set** — which is precisely the case the literature *can* do:
> [AGL24] reaches capacity for a *random* `n`-subset, [GG25] Thm 4.15 likewise for MCA. **The gap is
> derandomisation**, which [ABF26] §7.6 names as an open direction.

That is the whole of the open half, in one line, with its own literature attached.

## 3. Every route, with its exact shortfall

| route | verdict | the number |
|---|---|---|
| **metric / Euclidean / tensegrity SDP** | **closed** | dual value **is** `1−√ρ` (R59 Thm R-T) |
| **`K`-tuple moments, every `K`** | **closed** | threshold **is** `1−√ρ` (Thm R-K, this round) |
| **list bound ⟹ MCA** ([GCXK25]) | **closed** | `1−√(1−(1−ρ)) = 1−√ρ`: the loss maps capacity **onto** Johnson (R59 §6) |
| **character sums** (Weil/Deligne) | **gated** | calibrated at `√p = 2^128`, object is `2^20` — **108 bits short** |
| **heights / char-0 transfer** | **gated** | needs `log p ≳ 21φ(n) ≈ 1.1×10⁷`, have 255 — **43 000×** |
| **automata / transfer matrix** | **gated** | `p^w = 2^1020` states for a `2^20` object — **1000 bits over** (R65) |
| **the domain's own dynamics** | **closed** | Rule 60 is nilpotent; centre-column linear complexity **1** vs Rule 30's **33** (R64) |
| **spin-glass / replica** | **closed** | no coupling distribution to interpolate in (R60 §2) |
| **crystallography** | **closed 3×** | R43 (its bound *is* Johnson), R49, R56 |

**Six of the nine land on `1−√ρ` or on a calibration mismatch.** The Johnson wall is not one
obstruction met repeatedly; it is the common value of three genuinely independent optimisations —
an SDP dual, a moment threshold, and a reduction's loss — and that coincidence is now proved rather
than observed.

## 4. What has margin

Only three things in the whole map are not closed or gated, and all three avoid needing
pseudorandomness:

1. **The 114-bit slack route** (corpus `R11.OPINIONS.EV.REVIVAL`). Compare the max to the
   *annealed max*, not to the mean: annealed `Λ_max ≈ 2^{13.9}` against a budget of `2^128`.
   **A proof allowed to lose `2^114` needs nothing from §3's gated rows.** This is the only target
   in the programme with three orders of magnitude of headroom, and it is the one I would spend the
   next round on.
2. **`τ`, the fold survival time** (R65 §4). An `O(n log n)` order parameter for the crystal/gas
   split, needing no group theory and no exhaustive enumeration. At the largest cell measured its
   enrichment over random is **1.05×** — no condensation. **Scale it**: a cell where the enrichment
   grows with `n` is the condensation the safety half must exclude; a cell where it stays at 1 is
   the safety half's content, measured.
3. **The rounding gap** (R66 §4). The open residue of R-C′ is exactly `w+2 ≤ s ≤ d₀−1` — the values
   between the classical quadrature bound `w+1` and its rounding to a divisor of `n`. Finite, at
   most `w−2` sizes per `w`, with `s = w+2` already reduced to trinomials (R48). **This settles the
   attack side's completeness, not the safety half** — worth saying plainly, because it is easy to
   mistake for progress on the open half.

## 5. Status

**The prize is not proved.** What this arc produced, stated without inflation:

- **two theorems that close families** — R-T (the metric world is exactly Johnson) and R-K (every
  moment order is exactly Johnson);
- **one exact identity** that explains the literature's Johnson ceiling from the reduction side
  (capacity ↦ Johnson under the proximity loss);
- **the information-theoretic bound identified as Maxwell's rule in field-units** (R59), verified to
  machine precision against the published Elias radii;
- **the band decomposed into its two ingredients** — classical quadrature exactness plus a
  divisibility rounding — with the open residue shown to be exactly the rounding gap (R66);
- **the automaton named** (Rule 60), the crystal identified as a row of Pascal mod 2, and the fold
  identified as Rule 90 (R63);
- **five self-corrections**, including withdrawing R58 §5's novelty claim and re-scoping R59 §3.

## 6. Fences

§1's proof is complete and elementary; step (a)'s inequality is an upper bound that ignores
coincidences among codewords that *disagree* with `f`, so R-K is not claimed tight, only
`K`-independent in its threshold — which is the whole point. The brute-force check covers only
`n ≤ 8`, `k ≤ 3`, and confirms soundness (bound ≥ actual), not tightness. §2's reduction is quoted
from the corpus as machine-checked; I have not read its Lean. The `2^108` budget uses
`|𝔽| = 2^256`; at `2^255` it is `2^107`. §3's gated rows quote figures from
`R11.OPINIONS.EV.REVIVAL` (carried `[REFUTED]` — its seeds were refuted, the gate is the durable
part) which I did not re-derive; the automata row is arithmetic on one construction, not a theorem
about all automata. §4.1's `2^{13.9}` and 114 bits are quoted, not re-derived. §4.2's `1.05×` is one
cell of four, and the other three disagree with it. §4.3's identification of the residue with the
rounding gap is a re-description of proved results, not a new theorem.
