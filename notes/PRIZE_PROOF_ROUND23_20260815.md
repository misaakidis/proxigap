# THE PRIZE, RIGOROUSLY — ROUND 23: the prize is the square-root line, and the two square roots
**2026-08-15.** A deep-reasoning analytic/geometric round, run in parallel with the structure
instrument (`experiments/prize_overnight_structure_20260815.py`, 424 jobs, 8 h). Web search was
used to place the remaining question against the function-field literature.

> **The prize is not proved.** Three things came out. (1) **The prize's threshold is not an
> arbitrary constant — it is the square-root-cancellation line**: `ε*q = 2^{127}` and
> `√q = 2^{127.5}`, so the safe half says *`B ≤ √q/√2`* (W1). (2) The whole difficulty is then one
> sentence: **the prize asks for square-root cancellation with respect to the FIELD, while the
> object's intrinsic noise is square-root with respect to the DIVISOR SET, which is exponentially
> larger** — and `√C(n,t)/√q = 2^{180683}` at the binding rate, which is *exactly* Round 19's S3
> barrier, now explained rather than measured (W2). (3) A new route with room to spare: an
> **incidence bound `B ≤ nσ/t = 2190`** — 110 bits below the target — which follows *if* a witness
> can be selected algebraically in `γ`; the obstruction is precisely the kernel's dimension (W3).

`HANDOFF.md` untouched per instruction.

---

## 1. W1 — the threshold is the square-root line

The prize fixes `ε* = 2^{−128}` and `|𝔽| < 2^{256}`; the season fixes `b = 255`. Then

> **`ε*·q = 2^{127}` and `√q = 2^{127.5}`: the safe half is exactly `B ≤ √q/√2`.**

Every previously-noticed coincidence is a shadow of this one:

- the **half-coordinate law** (`H_q(δ*) = (1−ρ) − (1 − 127/b)/n`) is the statement `ε* ≈ q^{−1/2}`
  and nothing else — the "half" is the exponent `1/2`;
- the corrected-threshold formula `η_KKH = H₂(ρ)/(b−λ)` versus `η_GV = H₂(δ)/b` has its ratio
  `b/(b−λ) = 255/127 ≈ 2` **because** `λ = b/2` (LITREVIEW §3);
- and any proof must deliver an error term of size `√q` — the Weil/Deligne scale.

That reframes the whole problem: **the safe half is a square-root-cancellation statement**, and the
right comparison class is not coding theory but the function-field literature on factorization
statistics in linear families.

## 2. W2 — the two square roots, and why every method misses by their ratio

By Round 20 T2 the count is over the divisor set: `B ≤ #{Λ ∈ Div_t : rank Ψ(Λ) = 1}`, and any
argument of the form *main term + fluctuation* over that set has, by Round 19 S3, a fluctuation of
at least `C(n/2,t/2) = √C(n,t)·2^{O(1)}` — the antipodal subfamily, which contributes with no
cancellation at the frequency `e₁`. So:

| rate | `log₂√C(n,t)` | `log₂√q` | **`√C(n,t)/√q`** | S3's measured excess |
|---|---|---|---|---|
| 1/2 | 524259.6 | 127.5 | **`2^{524132}`** | `2^{524128}` |
| 1/4 | 428554.4 | 127.5 | **`2^{428427}`** | `2^{428424}` |
| 1/8 | 290678.0 | 127.5 | **`2^{290551}`** | `2^{290548}` |
| 1/16 | 180810.7 | 127.5 | **`2^{180683}`** | `2^{180682}` |

The two columns agree to 4 bits, which identifies the barrier:

> **S3's excess *is* the ratio of the two square roots.** The prize wants `√(field)`; the object
> supplies `√(divisor set)`; and `|Div_t| = C(n,t) ≫ q`. The gap is scale-invariant — it does not
> shrink at any radius or rate, because it is the ratio of two entropies, not a constant.

**External confirmation, and it is exact.** Sawin (Duke 2021, arXiv:1809.05137) proves *square-root
cancellation for sums of factorization functions over short intervals in function fields* — and a
short interval in `𝔽_q[X]` is precisely a linear family of polynomials, i.e. our `K_γ`. The
Chebotarev-in-short-intervals results (Kurlberg et al., arXiv:1901.06751) give, for a pencil
`f(x)+a`, exactly `|{a : prescribed factorization}| = q/d + O_d(√q)`. **So the sharpest available
tool achieves precisely the square root that S3 shows is too weak.** The barrier is not a gap in
our technique: the technique exists, attains its optimum, and its optimum is `2^{180683}` short.

## 3. W3 — the incidence route: `B ≤ nσ/t`, and the exact obstruction

Here is a chain that *would* prove the prize with room to spare, and precisely where it breaks.

> **Proposition W3.** Suppose that for each bad `γ` a witness `Λ_γ ∈ K_γ ∩ Div_t` can be chosen so
> that the coefficients of `Λ_γ` are polynomials in `γ` of degree `≤ d`. Then
>
> > **`B ≤ n·d/t`.**
>
> *Proof.* Count incidences `I = {(γ, x) : γ bad, x ∈ μ_n, Λ_γ(x) = 0}`. Each bad `γ` contributes
> exactly `t` (its witness has `t` distinct roots, all in `μ_n`), so `|I| = B·t`. For fixed
> `x ∈ μ_n`, `γ ↦ Λ_γ(x)` is a polynomial of degree `≤ d`, not identically zero, so it has `≤ d`
> roots: `|I| ≤ n·d`. ∎

With `d = σ` — the Kronecker minimal-index bound of Round 21 U2, `Σε_j ≤ σ` — this reads

| rate | `σ` | `t` | **`nσ/t`** | target |
|---|---|---|---|---|
| 1/2 | 4113 | 520175 | **8291** | `2^{127}` |
| 1/4 | 4097 | 782335 | **5491** | `2^{127}` |
| 1/8 | 4097 | 913407 | **4703** | `2^{127}` |
| 1/16 | 2049 | 980991 | **2190** | `2^{127}` |

— the prize with **110 bits to spare**, and the first bound the season has produced whose *shape*
is far below the target rather than far above it.

> **Why it fails, exactly.** `K_γ` has dimension `t+1−σ ≈ 10^6`. The witness is
> `Λ = k_0 + Σ_j p_j x_j(γ)` with `k_0 ∈ K_0` free of dimension `t+1−2σ`, so **the witness is not a
> function of `γ`** and no algebraic selection is available. Two remarks sharpen this into a target
> rather than a wall:
> 1. the freedom is *not* harmless — adding `k_0 ∈ K_0` keeps `Λ` in `K_γ` but **throws it out of
>    `Div_t`**, so for each `γ` the witness set `K_γ ∩ Div_t` is finite, not a coset;
> 2. therefore what is needed is not canonicity but a **degree bound on the family**
>    `γ ↦ K_γ ∩ Div_t` — a selection theorem, not an estimate.

**This is the first route since Round 16 whose success would clear the target by orders of
magnitude**, and unlike every closed method it is not an estimate: it is a statement about the
algebraic dependence of a finite fibre on a parameter.

## 4. State

**Proved this round:** W1 (the threshold is `√q/√2`), W2 (the barrier equals the ratio of the two
square roots, matching S3 to 4 bits), W3 (the conditional incidence bound and the exact obstruction).

**Not proved: the prize.** Closed method classes remain closed (R15 LP, R18 moments, R19 S2/S3,
R21 tower induction). The one live route is W3's selection problem.

## 5. Round 24 registration

1. **The selection problem.** Is `γ ↦ K_γ ∩ Div_t` algebraic of bounded degree? Concretely: at
   reachable cells, for each bad `γ` record the witness and test whether the witness coefficients
   fit a polynomial in `γ` of degree `≤ σ`. *Kill criterion:* if the fitted degree grows with the
   cell rather than tracking `σ`, W3 is unusable and the last live route closes.
2. **The instrument.** `notes/data_prize_structure.jsonl` (running): the alignment probe answers
   whether bad locators are flatter than random ones — if they are, the witness family is
   constrained and W3's selection is plausible; if not, W3 is likely false.
3. **Do not re-attempt**: LP/weight enumerators; moments/union bounds; pairwise/Johnson/gcd;
   Fourier/equidistribution over `Div_t`; the tower/`Λ_o` induction.

## 6. Fences

W1 is arithmetic. W2's identification is numerical (the two columns agree to 4 bits, the residual
being the `2^{O(1)}` in `C(n/2,t/2) = √C(n,t)·2^{O(1)}`); the *interpretation* — that every method's
error is the divisor set's fluctuation — is a statement about the closed method classes, not a
theorem covering all conceivable methods. The external results (Sawin; Chebotarev in short
intervals) are cited from search summaries, **not read at source**, and are used only to say that
square-root cancellation is the known optimum for linear families; no constant of theirs is used.
W3 is a complete proof **of a conditional statement**; its hypothesis is not known to hold and §3
gives the reason it may fail. `nσ/t` uses `d = σ` from Kronecker's generic minimal-index bound.
**The prize is not proved.** `HANDOFF.md` untouched per instruction.
