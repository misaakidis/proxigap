# The moment ladder, positioned against the outside world

Scan of 2026-08-01, after the Hölder transport result. It did what scans are for: **it
turned a comfortable assumption into a named open problem.**

`[VOCAB]` **A citation is not an audit** (R108). Bounds below are quoted, not verified by
us. **BIT-GAIN ON `harith`: ZERO.**

---

## 1. The object has a name and a 2024 paper

**Mansfield & Mudgal, "A Quadratic Vinogradov Mean Value Theorem in Finite Fields,"
arXiv:2310.02950, *Q. J. Math.* 75:3 (2024) 1007–1029** define, for a general set
`A ⊆ 𝔽_p`,

```text
    J_s(A) = #{ x_1..x_{2s} ∈ A :  Σ(x_i − x_{i+s}) = 0  AND  Σ(x_i² − x_{i+s}²) = 0 }
```

**That is exactly our `M_k` with `k = s`**, for a general set instead of `μ_n`. So `Exc` is
a *quadratic Vinogradov mean value*, and the relevant literature is Vinogradov/decoupling
and additive energy of multiplicative subgroups — **not** pointwise Weil bounds.

## 2. THE GENERIC ANSWER IS NOT GAUSSIAN

Their trivial bound is `J_s(A) ≪ |A|^{2s−2}`. Their elementary lower bound for
interval-type `A` is `|A|^{2s−1}/p + |A|^{2s−3}`, so the **expected true order for a
generic sparse set is `|A|^{2s−3}`**. Since `2s−3 > s` for every `s > 3`, with equality
only at `s = 3`:

> **`M_k = O(n^k)` is FALSE for generic sparse sets at every `k ≥ 4`.** Non-diagonal
> solutions dominate.

So the conditional reduction in `HOLDER.IS.A.TRANSPORT.THEOREM.IN.M` rests on `μ_n`'s
**multiplicativity suppressing a full factor of `n`** relative to a generic set of the same
size. The scan found **no theorem and no counterexample** for that. It is open.

Their proved bounds are far from it: Theorem 1.3 gives `J_s(A) ≪ |A|^{2s−2−1/9}` for
`s ≥ 3` and `|A| ≪ p^{1/2}`; Theorem 1.4 improves the saving to `1/7 − η_s` in a narrower
range. At `s = 3` that is `n^{3.889}` against the `n³` we need. And they state that even
`J_s(A) ≪ |A|^{2s−3+ε}` **remains open for general sets**. Their Corollary 1.7 is a
discrete-restriction `L⁶` bound for precisely our `S(u,v)` shape, again for general `A`.

## 3. But the measurement says `μ_n` is not generic

Over `n = 8 → 64` — an eightfold range — measured `M_4/(24n⁴)` went **0.695 → 0.992**, a
factor of **1.43**. A generic `n^{2s−3} = n⁵` law would have multiplied that ratio by
**8**.

> The data excludes `n⁵` scaling over this range by about a factor 5.6, and is consistent
> with `M_4 = Θ(n⁴)` — the Gaussian order.

The exact diagonal `D_4/24n⁴ = 0.676, 0.826, 0.910, 0.954` rises to 1 alongside, with
`Exc_4/n⁴` fluctuating at order 1 (0.28 to 2.60). So **`μ_n` empirically beats the generic
prediction by a factor of `n`** — exactly the multiplicative suppression the reduction
needs, and exactly what the literature does not know how to prove.

*The honest limit:* at `n = 64` the two candidate laws differ by only `n/24 = 2.7`, so no
single point separates them. The argument rests entirely on the ratio's **failure to
grow**.

## 4. `|Γ| ~ √p` is a known external barrier — the birthday point, from outside

**Kowalski, arXiv:2401.04756**, records that decomposing `1_H` over characters trivial on
`H` makes each piece a genuine Gauss sum of modulus **exactly `√p`**, so the crude Weil
route gives `|S| ≪ √p` unconditionally and is *"non-trivial for `|H|` a bit larger than
`√p`."* **Our `n ~ √p` sits exactly at that threshold.**

Independently, the subgroup literature treats `p^{1/2}` as the hard end:

| result | bound | range |
|---|---|---|
| Garcia–Voloch | `\|R±R\| ≫ \|R\|^{4/3}` | `\|R\| ≪ p^{3/4}` |
| Heath-Brown–Konyagin | `\|R±R\| ≫ \|R\|^{3/2}` | `\|R\| ≪ p^{2/3}` |
| Shkredov–Vyugin, arXiv:1102.1172 | `\|R±R\| ≫ \|R\|^{5/3} log^{−1/2}\|R\|` | `\|R\| ≪ p^{1/2}`, needed new Katz–Koester machinery |
| Murphy–Rudnev–Shkredov–Shteinikov, arXiv:1712.00410 | `E(A) ≪ \|A\|^{49/20}` | multiplicative doubling `≤ M`, stated for order-`O(√p)` subgroups |

**Three independent statements of one threshold:** DEEP's birthday point (derived
internally from the challenge budget), `THE_RESIDUE`'s "completed Weil vacuous," and the
external `p^{1/2}` frontier.

*Caveat:* those `E(Γ)` bounds are **one-equation** energies and are not our two-equation
object, so they do not transfer. Only Mansfield–Mudgal's `J_s` is the same object.

## 5. Confirmed absent

- No Vinogradov mean value or decoupling result with the variable restricted to a
  **multiplicative subgroup**.
- No subgroup analogue of Bourgain–Demeter–Guth or of Wooley's efficient congruencing.
- No `E_k(Γ)` bound for `k ≥ 3`. The Katz–Koester higher-energy machinery is *used as a
  tool* by Shkredov–Vyugin, but its outputs are sumset and intersection bounds, not a clean
  higher-energy inequality.

## 6. What this changes, and what to do next

Before the scan, `M_4 = O(n⁴)` read as a mild regularity statement with eight supporting
data points. After it, the same statement says **multiplicative subgroups beat generic
sparse sets by a full factor of `n` at the fourth moment** — unproved and unrefuted. That
is a better thing to have found than a mild lemma, and it locates the corpus's difficulty
inside an active external subject rather than in isolation.

Follow-up, in order:

1. **Settle whether the closed conic rung `N_sp ≤ (n−3)/12` implies `Exc_4 = O(n⁴)`.**
   Corpus-internal, no new computation.
2. **Push `M_4` to `n = 128, 256` by sampling `(u,v)` rather than exhausting `𝔽_p²`** — the
   whole question is a ratio's growth, so a sampled estimate suffices.
3. **Read Mansfield–Mudgal's method** — incidence geometry with modular hyperbolae, *not*
   decoupling — for whether multiplicativity can be inserted into it.
