# PRIZE ROUND 507 — the pinning lemma: at one fold the certificate is (one scalar) × (the carry resultant), and the fold lemma becomes a two-equation completion problem

**2026-08-25. Analytical/symbolic.** Executing the fold lemma's open case (`u ≥ 3` at one fold of
the lowest rungs) by direct elimination. The window **pins**: the certificate factors exactly as a
single level-down scalar times an explicit twist built from the carry word's **resultant** — and
the difference between rung 4's measured exactness and rung 3's measured leak becomes a
degrees-of-freedom count in a completion problem. One sharp falsifiable prediction falls out.

---

## 1. The elimination at `(a, u) = (4, 4)` `[P — hand algebra, double-checked]`

Window `w_k := V_{d/2−k}` (the shared level-down locator's coefficients), carry data
`ε_i = e_i(U)`, channels `A_U = y² + ε_2y + ε_4`, `B_U = −(ε_1y + ε_3)`. The system (B108's
split, `d` even):

```
(I₁)  ε₄w₀ + ε₂w₁ + w₂ = 0        (A-channel gap, top)
(I₂)  ε₄w₁ + ε₂w₂ + w₃ = 0        (A-channel gap, bottom)
(II)  ε₃w₁ + ε₁w₂ = 0             (B-channel gap)
 γ  = ∓(ε₃w₂ + ε₁w₃)              (the certificate)
```

`ε_1 ≠ 0` (pair-free), so `(II)` and `(I₂)` eliminate `w_2, w_3`, and:

> ### `γ = ±\dfrac{w_1}{ε_1}\,\big(ε_3² − ε_1ε_2ε_3 + ε_1²ε_4\big) = ±\dfrac{w_1}{ε_1}\,\mathrm{Res}(A_U, B_U)`

— **the certificate is one level-down scalar times the carry pair's resultant** (which by B81/B83
is `±∏_{i<j}(u_i+u_j)`, the product of pairwise sums). `(I₁)` survives as a condition on `V` (it
does not enter `γ`).

## 2. The same at `(a, u) = (3, 3)` `[P]`

`A_U = −(ε_1y + ε_3)`, `B_U = y + ε_2`; one condition per channel; certificate on the `A`-channel:

> ### `γ = ∓\dfrac{V_s}{ε_1}\,·\,ε_3\,·\,\mathrm{Res}(A_U, B_U)`.

**Same shape.** In both cases the window is pinned to a line and

> ### **The pinning lemma** (these instances; general `a` by the same elimination): on each stratum of one fold, the certificate is `(\text{one level-down window scalar}) × (\text{an explicit twist of the carry word})`, and the twist always carries the **resultant** `∏_{i<j}(u_i+u_j)`.

Two immediate payoffs: the flatness/quantization story becomes one formula — *the twist's
valuation is the carry word's 2-adic self-proximity* (`v(\mathrm{Res}) = Σ 2^{v_2(Δ)}`, B81) — and
the fold lemma reduces to a **membership question for products** `\{scalar × twist\}` in the base
value set.

## 3. The completion problem — and the leak explained by counting unknowns `[P for the count]`

For the stratum's value `w·t` (scalar `w`, twist `t`) to lie in the base set, one must **complete**
the shared locator `V` (mass `(m−u)/2`) to a base configuration `V′` (mass `=` the copy's) whose
window absorbs the twist: append `(u − u_{\min})/2` level-down points, subject to **two**
equations — preserve the base gap, hit the value. Count:

| case | appended points | equations | status |
|---|---|---|---|
| `a = 4, u = 4` | `2` | `2` | **exactly determined** → solvable → **exactness** ✓ (R504) |
| `a = 3, u = 3` | `1` | `2` | **overdetermined** → generically unsolvable → **the leak** ✓ (R504) |
| `a = 3, u = 5` | `2` | `2` | exactly determined → absorbable |

> ### The measured rung-4 exactness and rung-3 leak are a **degrees-of-freedom count**: the completion problem has `(u−u_{\min})/2` unknowns on `μ_N` against two equations. The boundary layer is exactly where the count is short.

**Falsifiable prediction:** rung 3's 64 new values (R504) come from the `u = 3` stratum **only**;
the `u = 5` stratum's values (family 101,888) all lie in the `u ≤ 3`-augmented set. One re-run of
the stored data decides. *(Queued; this round is analytical.)*

## 4. What remains of the fold lemma, precisely

1. **The general pinning lemma**: the elimination of §§1–2 at general `(a, u)` — the window has
   `a` slots, `a−1` conditions, one degree of freedom; the twist is an explicit minor/resultant
   expression of the carry channels (the Sylvester structure, B84, supplies it). Mechanical
   elimination, to be written once for all `(a, u)`.
2. **The completion theorem**: the two-equation system in `(u−u_{\min})/2 ≥ 2` appended points is
   solvable **over `μ_N`** — the on-domain solvability of a small polynomial system (one linear
   "value" equation after the move identity, one "gap" equation). This is where smoothness must
   pay: `μ_N` is a group, the equations are `μ_N`-equivariant, and grain reduces the target to
   one coset. *The single remaining mathematical statement of the telescope.*
3. The `a = 3` boundary term is then *computed*, not bounded: it is the cokernel of the
   one-unknown completion — finite, explicit, part of the base evaluation.

## Fences

§§1–2 are exact hand eliminations (each re-derived twice); §3's count is exact and its
predictions match R504's measured pattern, with the stratum attribution of the 64 new values a
queued check, and "generically unsolvable" at one unknown an honest gloss (the exceptional
solvable cases only shrink the leak). §4.2 is the open statement. **The prize is not proved.**
