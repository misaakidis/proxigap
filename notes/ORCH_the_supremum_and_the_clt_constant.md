# The challenge has no largest δ*, the uniform reading has no content, and the conservation
# constant is exactly a central-binomial point mass: `λ·2^m = 2/P[Bin(B,½)=B/2] = √(2πB)`

*My own adjudication of five links. Script: `experiments/orch_sup_and_the_clt_constant.py` — both
results are exact, not approximated. Coverage checked first: `p-adic modular form`, `slope
decomposition`, `Hasse invariant` are at **zero files**; `Coleman` 7, `overconvergent` 1,
`monotone convergence` 6, `Poisson` 176, `supremum` 228.*

---

## 1. WELL-POSEDNESS: "the largest `δ*`" does not exist, and our headline fails the paper's own test

`Λ(C, δ)` counts codewords at Hamming distance `≤ δn`, so it depends on `δ` only through
`⌊δn⌋`: **`Λ(C,δ) = N(⌊δn⌋)`, a step function constant on each `[j/n, (j+1)/n)`.** `N` is
monotone non-decreasing, so if `j*` is the largest radius under budget then

  **admissible set `= [0, (j*+1)/n)` — half-open.**

Computed at the prize (`j* = 520192`, `n = 2^20`):

| candidate `δ` | `⌊δn⌋` | admissible? | "all `δ` above are inadmissible"? |
|---|---|---|---|
| `j*/n = 0.496093750` — **the corpus's headline** | 520192 | **yes** | **NO** |
| `(j*+½)/n = 0.496094227` | 520192 | yes | no |
| `(j*+1)/n = 0.496094704` — the supremum | 520193 | **no** | yes |

> **No real number satisfies both halves of [ABF26]'s own resolution criterion** (*"specifying a
> `δ*_C` along with a proof that for all `δ > δ*_C` we have `|Λ| > ε*|F|`"*). The admissible values
> are not maximal; the maximal value is not admissible. **The supremum exists and is not attained.**

This is not a defect in the mathematics — it is a defect in the *statement*, of exactly the kind
this repository exists to catch. Two consequences, both actionable:

- **Our headline `δ* = 520192/2^20` is admissible but is not "the largest `δ`".** Anything up to
  (not including) `520193/2^20` is equally admissible. A submitted resolution that writes
  `δ*_C = 520192/2^20` is answering a question the paper did not quite ask.
- **The well-posed object is the integer `j*`** — *"the largest radius `j*` with `N(j*) ≤ ε*|F|"* —
  or equivalently the supremum `(j*+1)/n` stated with a **strict** inequality. `P0` must say this
  once, in a remark, and then use the grid. It costs one paragraph and removes a real ambiguity.

**Where the monotone-limit link bites.** In the tower `n → 2n`, the grid refines and one could hope
to define `δ*` as a monotone limit. On the class family this is trivial: last round's
`n`-independence says `δ*_class(n)` is **constant**, so the limit is the constant and nothing is
gained or lost by refining. The sup/attainment defect is therefore a per-`n` grid artifact that
survives the limit rather than being cured by it.

## 2. AND THE UNIFORM READING CURES IT BY EMPTYING THE PROBLEM

`Challenges.lean` quantifies over all large `F` **and all smooth `L`**, so `n` varies and the grid
becomes dense — which does fix §1. I flagged that over-quantification two rounds ago as a
discrepancy; **it is a discrepancy that repairs one defect and creates a worse one.**

Fix `δ < δ_min = 1 − ρ` and let `|F| → ∞`. The budget `ε*|F| → ∞`. Now check every limitation the
paper lists:

| limitation | behaviour at fixed `δ < δ_min` as `|F| → ∞` |
|---|---|
| class family / **Thm 3.15 (KKH26)** | radius `1 − ρ − c/s` forces `s ≤ 1/(δ_min−δ)`; list `≈ 2^{H₂(ρ)s/d₀(c)}` — **bounded** |
| **Elias/Cor 3.8** | exponent `n(ρ − 1 + H_q(δ))`, and `H_q(δ) → δ` as `q → ∞`, so exponent `< 0` — **vacuous** |
| **Thm 3.12 (BKR06), Thm 3.13 (GHSZ02)** | domain is all of `F_q` / `F_p` — **not smooth**, excluded by Def 2.12 |
| **Thm 3.14 (JH01)** | list size `j`, a constant — **bounded** |
| Thms 3.10, 3.11 | general / random linear codes, not smooth RS |

> **No known limitation refutes any `δ < δ_min` under the uniform reading.** Every known family has
> size bounded once `δ` is fixed, while the budget grows without limit. So under
> `Challenges.lean`'s quantifiers the *known* ceiling is capacity itself, and the entire limitations
> literature — the whole of §3.2, including the result the realignment identified as our own family —
> becomes vacuous.

**Verdict: neither reading is clean, and the repo should say so.** Per-code (the paper's) is
**ill-posed at the endpoint**; uniform (the Lean's) is **well-posed and, as far as current
technology reaches, contentless**. The statement that is both well-posed and non-trivial is the
third one:

> **Per code, on the grid: determine the largest integer `j*` with
> `|Λ(C^{≡m}, j*/n)| ≤ ε*·|F|`.** This is what the corpus has actually been computing all along.

## 3. THE CONSERVATION LAW IS AN IDENTITY, AND ITS CONSTANT IS A LOCAL-CLT POINT MASS

Last round I reported `λ(p)·2^{m(p)} = 2^{4.83} = 28.4` numerically and called it a conservation
law. The Stirling-via-Poisson link is the right pointer: it is an **identity**, and the constant is
a central binomial probability.

  `λ(p) = 2^{256}/p` (annealed abundance), `2^{m(p)} = ε*|F| / C(127,64) = p/(2^{128}·C(127,64))`.

  `λ · 2^m = (2^{256}/p) · p/(2^{128} C(127,64)) = 2^{128}/C(127,64)`.

**`p` cancels identically** — that is the whole reason the product is conserved: abundance scales as
`1/p` and the budget as `p`. And with `C(B−1, B/2) = ½·C(B,B/2)`:

> ### `λ(p) · 2^{m(p)} = 2^B / C(B−1, B/2) = 2 / P[Bin(B,½) = B/2] ~ √(2πB)`,
> `B` = block count. At `B = 128`: exactly `28.414704`, against `√(2π·128) = 28.359262` — the
> asymptotic is right to `0.2 %`, and the table (`B = 8…512`) shows the ratio converging as
> `1 + O(1/B)`.

> **The `4.83`-bit margin and the Poisson abundance are the same normalisation seen from two
> sides.** Stirling's constant *is* a local-CLT point mass (that is the content of the linked
> derivation: `P[Poisson(n) = n] ≈ 1/√(2πn)` gives `n! ≈ √(2πn)(n/e)^n`), and here the same factor
> appears once as the margin and once as the sporadic count. The conservation law is not a
> coincidence of the prize parameters — **it holds at every block count, with the constant `√(2πB)`.**

Two things this buys, and one it does not:

- It **removes a free parameter from the §3 heuristic** of `ORCH_the_road_to_publication.md`: the
  break threshold is not fitted, it is `√(2πB)`.
- It gives the margin a **name that generalizes**: the prize's slack is `log₂√(2πB)` bits — the cost
  of pinning a particle number in a local CLT, the same `3.83 + 1` the Fermi-gas ledger found.
- It **does not** make the Poisson model of §3 true. The identity is exact; the *use* of it —
  that `t` sporadics compose multiplicatively — remains the flagged assumption.

## 4. p-adic modular forms — one good name, one kill with a reason

**Zero corpus coverage**, and the fit is closer than the earlier modular-forms round.

**The name (worth taking).** Serre's `p`-adic modular forms are `p`-adic limits of classical forms;
the space is strictly larger than the classical one, and everything interesting lives in the excess.
That is exactly our sporadic sector:

> **a sporadic is a non-classical relation** — one that exists `p`-adically (mod `p`) but has no
> characteristic-zero antecedent. `C(127,64)` is the classical part; the falsifier is the excess.

**The kill (decisive, and it is about which prime).** The one powerful tool in the theory is
Coleman's slope decomposition: overconvergent forms of finite `U_p`-slope form finite-dimensional
spaces. If an analogue applied, finite-dimensionality would *bound the sporadic sector* — precisely
what we need. It does not apply:

> **`U_p` must be the correspondence at the residue characteristic. Our fold is degree 2, and
> `p` is odd** (`2^{20} | p−1` forces it). So the fold is a `T_ℓ` with `ℓ = 2 ≠ p` — a prime-to-`p`
> Hecke operator, which has **no slope theory and no finite-dimensionality statement**. The same
> mismatch kills the weight-space picture: `p`-adic weight space is `Z_p`, our tower is `2`-adic.

This is the corpus's banked "two clocks" (the fold at 2, the field at `p`) appearing as a concrete
obstruction to a named, powerful theorem — which is a better form for it than an analogy. And it
explains why `Coleman` appears 7 times in the corpus with nothing built on it.

## 5. Power series — banked, and the interesting property is absence

The generating functions here are `∏_α (1 + z·e_p(tα))` and `[y^m]∏(y − α)` — **polynomials, not
series**. There is no radius of convergence, no analytic continuation, no singularity analysis: the
standard power-series toolkit is about the boundary behaviour of an infinite object and ours is
finite. Banked in the circle-method row; the honest addition is one line, that the *finiteness* is
why generating-function asymptotics have never given anything here.

## 6. Standing

**BIT-GAIN 0.0000.** No bound moves. §1 and §2 are statements about the problem statement; §3 is an
identity about known quantities; §4–§5 are adjudications.

Owned: a **well-posedness defect in the boxed challenge** — the admissible set is half-open, the
supremum is not attained, no real number meets both halves of the paper's own resolution criterion,
and **our own headline value fails its second half** (with the fix: state the integer `j*`, or the
sup with strict inequality); the **complementary defect in the Lean reading** — it repairs the grid
by making every known limitation vacuous, checked family by family against §3.2, so the reading that
is both well-posed and non-trivial is per-code-on-the-grid; the **upgrade of the conservation law
from a number to an identity**, `λ·2^m = 2/P[Bin(B,½)=B/2] ~ √(2πB)`, with `p` cancelling
identically and the constant identified as a local-CLT point mass; a **new name for the sporadic
sector** (non-classical `p`-adic forms, zero prior coverage); and a **kill with a reason** for the
one powerful tool in that theory — Coleman slopes need `U_p` at the residue characteristic and our
fold is `T_2` with `2 ≠ p`.

**Not claimed:** that the Poisson composition model is true (unchanged, still flagged); that
`δ*_uniform = δ_min` (only that *no known limitation* refutes anything below capacity there — the
upper direction is exactly the open problem); and nothing about `L2`, whose exhaustive census is
still running.
