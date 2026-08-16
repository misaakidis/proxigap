# THE PRIZE — ROUND 108: the Gauss periods are Cayley-graph eigenvalues — and that refutes R103/R104's targets
**2026-08-16.** Inspiration from Riemann, Schur, Ramanujan, Gowers. Ramanujan supplies an exact
identification I should have made earlier, and the identification **refutes the targets R103 and
R104 set**. This round is mostly a correction, and the correction is the useful part.

> **THE IDENTIFICATION (exact).** `K(x) = Σ_{v∈μ_n} e_p(xv)` are **precisely the eigenvalues of the
> Cayley graph `Cay(𝔽_p, μ_n)`** — `n`-regular (since `−1 ∈ μ_n`), on `p` vertices, trivial
> eigenvalue `K(0) = n`. So R103/R104's target is a **spectral gap** question, and the natural
> benchmark is Ramanujan: `|λ| ≤ 2√(n−1)`.
>
> **MEASURED: these graphs are NOT Ramanujan** — but they are far below trivial:
>
> | `n` | `p` | `max_{x≠0}\|K(x)\|` | `2√(n−1)` | ratio | trivial `n` |
> |---|---|---|---|---|---|
> | 128 | 7,297 | 31.70 | 22.54 | 1.41 | 128 |
> | **256** | **7,681** | **33.68** | 31.94 | 1.06 | 256 |
> | **256** | **7,937** | **40.00** | 31.94 | 1.25 | 256 |
>
> **AND THE GROWTH LAW KILLS R104's TARGET.** `max_x|K(x)| ≈ √(n·ln p)` (max of `p` samples of a
> `√n`-scale variable). At the prize: **`√(256·255·ln2) = 213`**, against R104's required `39`.
>
> > **R104's target `max_{m≤22}|K(mw)| ≤ 39` is FALSE at the prize.**
>
> **AND SO IS THE AVERAGE VERSION.** What `N(0)` actually needs is `avg_w |e_s(z(w))| ≤ 2^{127}`,
> not a max. Using `Pr[B(w) ≥ t√n] ≤ 22e^{−t²}` and `|e_s| ≤ C(B+s−1,s)`:
>
> > `max_t 22e^{−t²}C(16t+129,130) = 2^{170.0}` at `t = 6.50` — **43 bits short.**
>
> **I first computed this by hand as `2^{122}` and it was wrong**: I used the asymptotic
> `log₂C(16t+129,130) ≈ 130log₂t − 180`, valid only for `16t ≫ s`, at `t ≈ 8` where `16t = 128 ≈ s`
> and the binomial is in its *central* regime. The machine computation gives `2^{170}`.

---

## 1. Why the route fails, and what it says

`|e_s(z(w))| ≤ [T^s]exp(Σ_m |K(mw)|T^m/m)` **discards every phase** — it replaces `K(mw)` by
`|K(mw)|`. The truth at `λ=0` is the crystal, `2^{124.15}`; the bound gives `2^{170}`.

> **The coefficientwise domination is ~46 bits lossy, and the loss is exactly the phases.**

R90 had already located the phase structure: the `b=0` term is *phase-free* (hence the crystal), and
every `b ≥ 1` term carries a product of `c_i(w)`'s and **cancels**. R103's bound throws that
cancellation away, which is why it lands 46 bits high.

> **So R103/R104's apparent escape from the ternary criterion was illusory.** The escape used a
> phase-discarding estimate, and the estimate is too weak by precisely the amount the phases would
> supply. Retaining the phases returns to **Open 90-A**, which R91 proved **is** the ternary
> criterion. The convergence R91 identified survives this round intact.

## 2. What the Cayley-graph picture does give

**Positively:**

- **An exact reframing.** "Is the ternary criterion satisfiable?" becomes a question about the
  spectrum of an explicit `n`-regular Cayley graph on `p` vertices. That is a studied object.
- **A measured growth law.** `max_x|K(x)| ≈ √(n ln p)`: at `p = 2^{13}` it is `33.7`–`40.0` against
  a heuristic `48`; at `p = 2^{255}` it is `≈ 213`, i.e. only `17%` below the trivial `256`.
  **Worst-case Gauss-period savings vanish as `p` grows at fixed `n`** — which is the small-subgroup
  obstruction (R99) seen spectrally.
- **A measured tail, heavier than Rayleigh:**

  | `t` | 1 | 1.5 | 2 | 2.5 | 3 |
  |---|---|---|---|---|---|
  | measured `Pr[\|K\|>t√n]` (`n=256,p=65537`) | 0.316 | 0.129 | 0.051 | 0.016 | 0.0039 |
  | `e^{−t²}` | 0.368 | 0.105 | 0.018 | 0.0019 | 0.00012 |

  Rayleigh at `t ≤ 1.5`, then **8×–32× heavier**. Any argument assuming Gaussian tails for these
  eigenvalues will under-estimate.

**Negatively:** the graphs are *not* Ramanujan, so the clean benchmark is unavailable, and
Alon–Boppana says `2√(n−1)` is the best any such family could do — already only a factor `1.22`
under R104's `39`, so even a Ramanujan family would have left almost no margin.

## 3. The other three names, briefly

- **Riemann** — the square-root barrier. R101 placed the prize `0.50` bits *below* `√|𝔽|` in `γ`
  and `1.19` bits *above* the barrier in `u`. This round adds the third variable: `√|μ_n| = 16`,
  and the target `39` is `2.4×` above it. **All three barriers are within a small factor of the
  target; none is comfortably beaten.**
- **Schur** — `e_s` is one specialisation of the symmetric-function algebra, and R103 used the
  Newton (`e ↔ p`) transition. I looked for leverage in the Schur basis or Jacobi–Trudi and found
  none: the `z_j` are not a Schur-natural alphabet, and the cyclic-sieving results for symmetric
  functions at roots of unity need the arguments to *be* `μ_n`, which ours are not (they are
  `χ(wα^j)`, `p`-th roots at subgroup exponents).
- **Gowers** — `U^k` norms are the tool for *polynomial* phases, which appear only at band width
  `q ≥ 2`. R94 showed the binding rung is `q = 0`. **Higher-order Fourier does not enter.**

## 4. Fences

The Cayley-graph identification is exact. The spectral measurements are exhaustive over all `x` at
the stated `(n,p)`, but `p ≤ 65537`; the growth law `√(n ln p)` is a **heuristic** (max of `p`
weakly-dependent samples) fitted at two orders of magnitude, and the extrapolation to `p = 2^{255}`
is 240 bits — far longer than any extrapolation this session has otherwise made, so **`213` should
be read as an order of magnitude, not a value**. The refutation of R104 does not depend on the exact
constant: any `max_x|K(x)| > 39` suffices, and `40.00` was measured outright at `(256, 7937)`. §1's
"46 bits lossy" compares the bound to the crystal, which is a lower bound on the truth, so the loss
is at least that. **Two of my own targets are refuted here; the ternary criterion stands where R91
left it. The prize is not proved.**
