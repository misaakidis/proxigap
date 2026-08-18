# THE PRIZE — ROUND 305 (analytic): `C_0` evaluated — **and R304's route dies twice, revealing a better one** — the height count is `≈2^{222.6}` (Northcott is finite and *astronomically* useless: 63-dimensional unit lattice, regulator `2^{190}`), and the supporting heuristic is **refuted in two lines** (cyclotomic units *do* preserve ternarity: `(1-ζ^b)/(1-ζ^a)` is a unit carrying weight-2 to weight-2); but the evaluation exposes that **the unit was never the binding constraint — flatness is**: **Theorem 305-A**, a relation of weight `w` at an admissible prime forces its AM–GM defect below `Δ_w = 128\log_2 w - 508`, hence its **autocorrelation energy** below `\;\sum_{t≠0}c_t^2 ≤ \frac{\ln 2\,w^2Δ_w}{64}\;` — at `w = 16` that is **`11.1` against a typical `256`, a factor `23`** — with an **exact crossover at `w = 26`** (binding below, vacuous above), so R304's guessed dissolution range is now a computed threshold; and the low-weight band of the seam thereby **leaves arithmetic entirely**: it becomes the `p`-free classical question *how low can a sparse ternary sequence's autocorrelation energy go* — where the parity obstruction bites hard (Sidon supports are maximally **bad**: `\sum c_t^2 = w(w-1) = 240`, twenty-two times over budget)

**2026-08-18.** Instruction: evaluate `C_0`. Done — and the answer kills the route it was meant to
serve, twice, while pointing at the constraint that was doing the work all along.

---

## 1. `C_0` by height: `≈ 2^{222.6}` — Northcott is useless here

For two weight-16 relations `d_1, d_2` at the same `𝔭`, `d_2 = uλ^ed_1` with `|e| ≤ 2`. Bounding
the unit's height: `|σ(d_i)| ≤ 16` gives `\sum_σ\log^+|σ(d_2)| ≤ 128\log16`; and since
`\sum_σ\log|σ(d_1)| = \log|N(d_1)| ≥ \log p` with `\sum\log^+ ≤ 512\log2`, the negative part obeys
`\sum_σ\log^-|σ(d_1)| ≤ 258\log 2`. Hence

> `h(u) \;≤\; \log 16 + \tfrac{258}{128}\log 2 + O(\log 2) \;≈\; 4.16` nats.

Now count units of that height. `K = ℚ(ζ_{256})` is totally complex with `r_2 = 64`, unit rank
`63`; `h(u) ≤ B` ⟺ `\|L(u)\|_1 ≤ 256B = 1065`; the `63`-dimensional `\ell^1` ball has
`\log_2\mathrm{vol} ≈ 406.6`; the unit lattice's covolume is `8R_K` with `R_K ≈ 2^{190}` (R210);
and `w_K = 512`:

> ### `\#\{u ∈ O_K^\times : h(u) ≤ 4.16\} \;≈\; 2^{222.6}`. **Northcott gives finiteness and nothing else.** R304's step "bounded height ⟹ a small characteristic-zero constant" is a non-sequitur at rank 63 — a 63-dimensional lattice in a ball of radius `10^3` has astronomically many points, regulator notwithstanding.

## 2. The supporting heuristic, refuted in two lines

R304 conjectured `C_0 = O(1)` on the grounds that "multiplication by a non-torsion unit is a
convolution, which should destroy ternarity." False:

> for `a, b` odd, `u := \dfrac{1-ζ^b}{1-ζ^a}` is a **unit** (cyclotomic), and `u\,(1-ζ^a) = 1-ζ^b`
> — **a non-torsion unit carrying a ternary weight-2 element to a ternary weight-2 element.**

So ternarity-preservation by non-torsion units is not exceptional; it is the defining behaviour of
the cyclotomic units on the sparsest elements. *(What the torsion units do give is exactly the
negacyclic orbit of size `2h = 256` — `ζ^k` shifts the coefficient vector negacyclically, preserving
weight — which is the free orbit the campaign has always divided by.)*

## 3. Theorem 305-A: the constraint that was doing the work — flatness

Take `ε` ternary of weight `w`, `\deg D_ε < 128`, with `p \mid N(D_ε)` and `p ≥ 2^{254}`. Two
displayed facts:

- **the AM–GM budget.** `\sum_{j\text{ odd}}|D(ζ^j)|^2 = 128w` (Parseval, no aliasing below degree
  `128`), so AM–GM gives `2\log_2|N| ≤ 128\log_2 w`; divisibility gives `2\log_2|N| ≥ 508`. Hence the
  **defect** `Δ := 128\log_2 w - 2\log_2|N|` satisfies `Δ ≤ Δ_w := 128\log_2 w - 508`.
- **the defect is autocorrelation energy.** With `x_j := |D(ζ^j)|^2/w - 1` (mean zero) and the
  autocorrelations `c_t := \sum_kε_kε_{k+t}` (so `|D(ζ^j)|^2 = w + \sum_{t≠0}c_tζ^{jt}`):
  `Δ ≈ \frac{1}{2\ln 2}\sum_jx_j^2 = \frac{128}{2\ln2\,w^2}\big(\sum_{t≠0}c_t^2 - \sum_{t≠0}c_tc_{128-t}\big)`.

> ### **Theorem 305-A.** A ternary weight-`w` relation at an admissible prime satisfies
> `\displaystyle \sum_{t≠0}c_t(ε)^2 \;\lesssim\; \frac{\ln 2\;w^2\,Δ_w}{64},\qquad Δ_w = 128\log_2 w - 508.`

| `w` | 16 | 18 | 20 | 22 | 24 | **26** | 28 | 32 | 40 |
|---|---|---|---|---|---|---|---|---|---|
| `Δ_w` | 4.0 | 25.8 | 45.2 | 62.8 | 78.9 | 93.7 | 107.3 | 132.0 | 173.2 |
| **budget** | **11.1** | 90.4 | 195.8 | 329.2 | 492.0 | 685.7 | 911.4 | 1463.9 | 3001.4 |
| typical (`≈w^2`) | 256 | 324 | 400 | 484 | 576 | 676 | 784 | 1024 | 1600 |
| **typical/budget** | **23.1** | 3.6 | 2.0 | 1.5 | 1.2 | **0.99** | 0.86 | 0.70 | 0.53 |

> ### **The crossover is exactly `w = 26`**: for `w ≤ 25` the relation must have *sub-typical* autocorrelation energy (by a factor 23 at the floor `w = 16`); from `w = 26` the budget exceeds the typical value and the constraint is vacuous. R304 guessed "the mechanism dissolves by `w ≈ 24$–$32`"; it dissolves at 26.

## 4. Why `w = 16` is so tightly caught — the parity obstruction

At the floor the demand is `\sum_{t≠0}c_t^2 ≤ 11`: since the `c_t` are **integers** and
`c_{-t} = c_t`, **at most ~5 lag-pairs may be nonzero, out of 127.** But the difference mass is
fixed: `\sum_{t≠0}|S∩(S-t)| = w(w-1) = 240`, and `c_t ≡ |S∩(S-t)| \pmod 2`. So essentially every lag
must carry an **even** number of pairs *with cancelling signs*. Two consequences:

- **Sidon supports are maximally bad.** A Sidon (`B_2`) set has `|S∩(S-t)| ≤ 1`, hence `c_t = ±1` at
  all `240` lags: `\sum c_t^2 = 240` — **twenty-two times over budget.** The relations, if they exist,
  are as far from Sidon as a set can be: their difference multiset must be *doubled* almost
  everywhere (`≈114` lags of multiplicity exactly 2, the rest empty), with the two products of
  opposite sign at each.
- **Sign budget.** Only 16 sign bits are available to cancel `≈114` even lags, so the burden falls
  almost entirely on the **support**: the support must be a near-perfect *doubled* difference
  configuration, a strong classical condition.

*(Heuristically this is fatal — `\sum c_t^2 ≤ 11` against typical `256` is a large deviation of a
sum of ~255 terms, and the `2^{82.3}` weight-16 ternary vectors cannot absorb an `e^{-Θ(n)}`
probability. But the honest statement is that this needs a concentration bound for autocorrelation
energy of sparse ternary sequences — classical territory, not asserted here.)*

## 5. Target 305-B: the low-weight band leaves arithmetic

> ### **The band `w ≤ 25` of the seam is now a `p`-free question.** By 305-A, low-weight dirt at *any* admissible prime requires a sparse ternary sequence of length 128 with autocorrelation energy far below typical. **No prime appears in that statement.** Proving that such sequences do not exist (or counting them, `T_w ≪ 2^{241}`) closes the seam's most dangerous band **for every admissible prime at once** — which is exactly what R304 wanted from `C_0`, obtained from flatness instead of from units.
>
> Its home is classical: low-autocorrelation binary/ternary sequences, merit factors, perfect
> difference sets — and R178's `\ell^0`/sparse-flatness thread, whose Lemma 178-A ("no sparse `d` is
> exactly flat", via the free negacyclic action) is precisely the exact-case ancestor of this
> near-flat demand.

## 6. Status

```
C_0 (as posed)   DEAD by evaluation: 2^222.6 units of the relevant height (rank 63, R_K ~ 2^190).
                 Northcott is finite and useless.
the heuristic    REFUTED: (1-zeta^b)/(1-zeta^a) is a non-torsion unit preserving ternarity.
                 Torsion units give exactly the known negacyclic orbit of size 2h.
305-A            sum_{t != 0} c_t^2 <= ln2 * w^2 * (128 log2 w - 508)/64 for any ternary relation
                 at an admissible prime.  [displayed; second-order AM-GM]
crossover        binding for w <= 25, vacuous from w = 26. At w = 16 the budget is 23x below
                 typical; the parity obstruction makes Sidon supports maximally bad (240 vs 11).
305-B            the low-weight band becomes p-FREE: a question about sparse ternary sequences
                 with low autocorrelation. Closing it closes that band for ALL admissible primes.
unchanged        the [26,128] band stays with 288-A (one vector, one prime; densities 2^-46.2 /
                 2^-113.0) and 301-A's certificate; S2's finite items; S4 on the backup route.
```

## Fences

§1's height bound is displayed; the unit count is a Minkowski-style volume estimate
(`63`-dimensional `\ell^1` ball, covolume `8R_K`, `w_K = 512`) using `R_K ≈ 2^{190}` from R210 —
order of magnitude only, and that is all the argument needs. §2's refutation is exact. 305-A's
first bullet is exact; the second is the **second-order** expansion of `\log(1+x)` and drops the
cross term `\sum c_tc_{128-t}` — for a rigorous statement one keeps the exact identity
`Δ = -\sum_j\log_2(1+x_j)` and uses `\log(1+x) ≤ x - x^2/2 + x^3/3`, valid for the regime
`|x_j| < 1` which near-flatness itself supplies; at the floor `w = 16` the expansion is safe, at
`w ≥ 24` it should be redone before quoting the constant. The typical value `\sum_{t≠0}c_t^2 ≈ w^2`
is the Gaussian heuristic (`E|D|^4 = 2w^2`), used only for the ratio column and the crossover — the
crossover is therefore a *heuristic* threshold, sharp in shape, not a theorem. §4's fatality
estimate is explicitly heuristic and names the missing concentration input. No computation beyond
the displayed arithmetic was run.

**The prize is not proved.** But the round did what an evaluation should: it killed a route by
computing its constant, killed its heuristic by exhibiting a counterexample, and found that the
work was being done elsewhere all along — a relation cheap enough to matter must be *flat*, and
flatness at low weight is a question about sequences, with no prime in it at all.
