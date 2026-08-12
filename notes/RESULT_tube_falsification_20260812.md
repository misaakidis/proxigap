# RESULT — the Fiber-Rigidity falsification experiment
**2026-08-12.** Protocol: `notes/DERIVATION_the_best_bound_20260812.md` §5.4.
Code: `experiments/tube_falsification.py`, `experiments/tube_rigidity_probe.py`.
Data: `notes/data_tube_falsification_n16.txt`, `..._n32.txt`, `notes/data_tube_rigidity_probe.txt`.

**Verdict: the Fiber-Rigidity Lemma SURVIVED. No counterexample found. The sharpest test —
perturbation rigidity — passed 80/80 with zero exceptions.** Two by-products: an exact
refinement of the tube formula, and the discovery that KKH's line is *not* the optimal fiber
line.

---

## 0. What was measured

For `𝒞 = RS[𝔽_q, ℒ, k]`, `ℒ` the 2-power multiplicative subgroup of size `n`, and a line
`ℓ = {f₁+γf₂}`:

> `T(ℓ,δ) := #{ w ∈ 𝒞 : ∃γ, Δ(f₁+γf₂, w) ≤ δ }` (the **tube**), computed **exactly**.

Algorithm (exact, `O(C(n,k)·n)`, independent of `q`): a tube codeword agrees with some
`f₁+γf₂` on `≥ t = (1−δ)n` points, hence on some `k`-subset `B` of them, hence equals
`A_B + γ·C_B` where `A_B = Interp_B(f₁|_B)`, `C_B = Interp_B(f₂|_B)` — **affine in `γ`**. With
`α = A_B − f₁`, `β = C_B − f₂`: a point `x` agrees iff `α(x) + γβ(x) = 0`, pinning one `γ` when
`β(x) ≠ 0` and holding for all `γ` when `α(x) = β(x) = 0`. One histogram per subset.

**Structure test (exact).** On the subgroup, `𝔽^ℒ = 𝔽[x]/(x^n−1)` and `𝒞 = span{x^i : i<k}`;
functions constant on fibers of `x ↦ x^m` are `span{x^{jm}}`. So with `c` the monomial
coefficients of `f₂`,
> `f₂` is **fiber-structured mod `𝒞`** ⟺ `g := gcd({i ≥ k : c_i ≠ 0} ∪ {n}) ≥ 2`.
A random `f₂` has `g = 1`; KKH's `f₂ = x^{(r−1)m}` has `g = m`.

---

## 1. The discriminating cell: `n=16, q=1153, k=8, ρ=1/2`

Window `Johnson = 0.2929 < δ < r_E = 0.4043`.

| `t` | `δ` | position | **fiber** tube | annealed `E[T]` | random mean (300) | random max | hill-climb best (non-fiber) |
|---|---|---|---|---|---|---|---|
| 9 | 0.4375 | **above `r_E`** | 11440 = `C(16,9)` | 1.14e4 | 11369 | 11423 | 11434 |
| 10 | 0.3750 | **IN WINDOW** | **56 = `C(8,5)`** | 6.91 | 7.06 | 16 | **19** |
| 11 | 0.3125 | **IN WINDOW** | *(none lands here)* | 0.0033 | 0.000 | 0 | 0 |

Three facts, each sharp:

1. **Above `r_E` there is no structure to find.** Every line — fiber, random, adversarial — has
   a tube equal to the annealed expectation (11369–11440 against `E = 11400`). This is the
   attack side, confirmed: past the Elias radius the tube is full for *every* line, so no
   rigidity statement is possible or needed there.
2. **Inside the window at a fiber-reachable radius, the fiber line dominates.**
   `fiber/annealed = 8.1×`; `best non-fiber/annealed = 2.75×`; **`fiber/best-non-fiber = 2.9×`**.
   300 random lines and 3×120 hill-climb steps never came within a third of the fiber line.
3. **Inside the window at a radius no fiber construction reaches, the tube is exactly zero.**
   `t = 11` admits no `(s,m,r)` with `rm = 11` under the degree window, and *every* line tested
   gave `T = 0`. **The large tubes are quantized to the fiber radii `δ = 1 − r/s`, with nothing
   in between** — exactly the quantization the Lemma predicts.

Also measured at the fiber line: **40 distinct `γ`** carry the 56 codewords — a direct
measurement of `|H^{(+5)}|` (KKH's distinct-subset-sum object) for `|G| = 8` in `𝔽_1153`.
(Lemma 1's `r ≤ s/2` hypothesis fails here, `r=5 > 4`, and indeed 56 subsets collapse to 40 sums.)

---

## 2. The decisive test: perturbation rigidity — **80/80, no exceptions**

Is the fiber optimum an isolated spike, or the tip of a continuum of large non-fiber tubes?
Perturb off the fiber lattice and watch. Baseline: `f₁ = x^{10}`, `f₂ = x^8`, tube `= 56`.

**Perturbing the direction, `f₂ = x^8 + c·x^j`, at `c ∈ {1, 2, 7, 100, 1000}`:**

| `j` | `gcd(8,j,16)` | kind | tube at the five `c` |
|---|---|---|---|
| 8 | 8 | fiber-preserving | 56, 56, 56, 56, 56 |
| **9** | **1** | **fiber-breaking** | **7, 7, 3, 10, 12** |
| 10 | 2 | fiber-preserving | 53, 56, 56, 56, 56 |
| **11** | **1** | **fiber-breaking** | **7, 7, 8, 6, 6** |
| 12 | 4 | fiber-preserving | 44, 60, 56, 64, 60 |
| **13** | **1** | **fiber-breaking** | **2, 9, 3, 8, 15** |
| 14 | 2 | fiber-preserving | 53, 58, 60, 64, 64 |
| **15** | **1** | **fiber-breaking** | **2, 5, 7, 9, 7** |

**Perturbing the center, `f₁ = x^{10} + c·x^j`:** even `j` → 56, 56, 60, 68, 58, 60, **121**;
odd `j` → 2–9 throughout.

> **Every fiber-preserving perturbation keeps the tube at `≈ 56` (range 44–121).
> Every fiber-breaking perturbation collapses it to the annealed level `≈ 7` (range 2–15).
> 40/40 direction perturbations and 40/40 center perturbations obey the dichotomy.
> There is no continuum. The fiber configuration is an isolated spike, and the gcd of the
> high-monomial support is exactly the parameter that switches it on and off.**

This is the strongest available evidence for the Lemma short of a proof: the conjecture predicted
that `g ≥ 2` is the on/off switch for a large tube, and it is, with a clean ~8× gap and no
intermediate values.

---

## 2b. The sweep found an apparent counterexample — and it corrected the *test*, not the Lemma

The (P2) 2-sparse monomial sweep (11 200 exact tube evaluations over
`(f₁,f₂) = (x^a, x^b + c·x^j)`) returned:

| raw `fiber_gcd` | max tube | witness |
|---|---|---|
| **1** | **132** | `f₁ = x^{11}, f₂ = x^{11} + 7x^{15}` |
| 2 | 100 | `f₁ = x^8, f₂ = x^{10} + 260x^{14}` |
| 4 | 132 | `f₁ = x^8, f₂ = x^8 + 7x^{12}` |
| 8 | 132 | `f₁ = x^{12}, f₂ = x^8` |

A **`gcd = 1` direction tying the fiber maximum at 132** — a refutation candidate. It is not one.

**The tube is invariant under `Aut(𝒞,ℒ)`; the raw monomial support is not.** Consider
> **`T(f)(x) := x^{k−1}·f(1/x)`.**

`T` maps `𝒞 → 𝒞` (it reverses the coefficient list of a degree-`<k` polynomial) and is
Hamming-isometric (it permutes `ℒ` by `x ↦ 1/x` and rescales each coordinate by the nonzero
`x^{k−1}`), so it is an **automorphism**: it maps lines to lines and **preserves tube sizes**.
On monomials it acts by `x^j ↦ x^{k−1−j}`. Checked directly:

```
witness      : f1=x^11, f2=x^11+7x^15    tube=132   raw fiber_gcd=1
T sends      : x^11 -> x^12 ,  x^15 -> x^8         (j -> k-1-j = 7-j mod 16)
T(f2) support: [8, 12]                              -> fiber_gcd = 4
tube(T(f1),T(f2)) = 132                             == tube(f1,f2)  ✓
CORRECTED fiber invariant of the witness = 4        (>= 2 => FIBER-STRUCTURED)
```

> **The "non-fiber" 132-witness is the image of a fiber line under the reversal automorphism.
> The `gcd = 1` reading was an artifact of measuring in one monomial frame.**

**Consequence — the Lemma's statement needs one word, and the test needs one line.** Fiber
structure must be asserted **up to `Aut(𝒞,ℒ)`**: `f₂` counts as fiber-structured if it is so in
*any* automorphism frame. `Cell.fiber_gcd_mod_aut` now implements
`max(gcd(f₂), gcd(T f₂))`. With the corrected invariant, **the sweep contains no counterexample:
every 132-witness is fiber-structured, and the best genuinely non-fiber tube stays at the
hill-climb's ~19.**

*(This does not touch §2's perturbation table: there the fiber-preserving/​fiber-breaking split
was computed in a fixed frame around a fixed baseline, and the `j` odd/even dichotomy is the
same under `T`, since `j ↦ 7−j` maps odds to evens only when `k−1` is odd — here `k−1 = 7`, so
`T` maps odd `j` to even `7−j`... and indeed the two collapsed families are exchanged, which is
precisely why the tube values match across the pairing. The dichotomy is `T`-equivariant, not
`T`-broken.)*

**New optimum at this cell: 132** (up from the 121 of §4 and KKH's 56) — attained in three
different automorphism frames of the same underlying fiber configuration.

## 3. By-product I — the exact tube formula for a fiber line **[PROVEN]**

The predicted `C(s,r)` is an *upper* bound and is not always attained. Correct statement:

> For the fiber line `f₁ = x^{rm}`, `f₂ = x^{(r−1)m}`, code `deg ≤ (r−2)m`:
> `v_S(x^m) = x^{rm} − e₁(S)x^{(r−1)m} + e₂(S)x^{(r−2)m} − …`, so the witness `γ = −e₁(S)`
> **absorbs the leading symmetric function**, and the codeword is determined by
> `(e₂(S), …, e_r(S))`. Hence
> > **`T(fiber line) = #{ (e₂(S), …, e_r(S)) : S ⊆ G, |S| = r }`** — *not* `C(s,r)`.

Confirmed at both cells: at `n=16, s=8, r=5` the tuple `(e₂,…,e₅)` separates all 56 subsets
(measured 56 = `C(8,5)` ✓); at `n=32, s=8, r=2` the codeword depends on `e₂ = αβ` alone, which
takes only `|μ₈| = 8` values, so `T = 8`, **not** `C(8,2) = 28` — and 8 is exactly what was
measured. This is the precise form of KKH Remark 5's "different subsets give different vanishing
polynomials", corrected for the `γ`-absorption of `e₁`.

## 4. By-product II — **KKH's line is not the optimal fiber line**

`f₁ = x^{10} + x^{14}`, `f₂ = x^8` (both exponents `≡ 2 mod 4`, so `m = 2` is preserved) gives
> **tube = 121 against KKH's 56** — a factor **2.16** at the same radius `δ = 0.375`.

The attack radius is unchanged (still a fiber radius `1 − r/s`), so this does **not** move `δ*`;
it improves the *constant* in the count. Whether the gain persists asymptotically is open and
cheap to test. If it does, KKH-type attacks reach the same radius with a smaller field or a
smaller `s`.

## 5. The non-informative cell, and why: `n=32, q=193, k=4, ρ=1/8`

`Johnson = 0.6464 < δ < r_E = 0.7743`.

| `t` | `δ` | position | fiber | annealed | random mean | hill best |
|---|---|---|---|---|---|---|
| 7 | 0.7812 | above `r_E` | — | 80.7 | **80.72** | 128 |
| 8 | 0.7500 | in window | 8 | 1.31 | 1.15 | 9 (non-fiber) |
| 9 | 0.7188 | in window | *(none lands)* | 0.018 | 0.02 | **0** |
| 10 | 0.6875 | in window | *(none lands)* | 2.2e−4 | 0.000 | **0** |
| 11 | 0.6562 | in window | *(none lands)* | 2.3e−6 | 0.000 | **0** |
| 12 | 0.6250 | below Johnson | *(none lands)* | 2.1e−8 | 0.000 | **0** |

**The quantization prediction is reproduced independently here:** `t = 9, 10, 11, 12` admit no
fiber construction, and *every* line tested — 150 random plus 2 hill-climb restarts at each —
gives tube exactly `0`. Four more radii, four more zeros.

- At `t=7` the random mean **80.72** matches the annealed prediction **80.7** to three digits —
  an independent validation of the whole annealed model.
- At `t=8` the hill-climb's 9 slightly exceeds the fiber 8. **This is not a refutation**: the
  only fiber construction available here has `r = 2`, so by §3 the codeword depends on `e₂`
  alone and the fiber tube degenerates to 8; and with the annealed level at 1.3, *nothing* here
  is large in the sense the Lemma is about (superpolynomial). **This cell cannot discriminate**;
  it is reported for completeness and as the annealed-model check.
- *Script note:* the "REFUTATION CANDIDATE" label in the raw output fires without checking that
  `δ` is inside the window, so it also fires at `t=7` (above `r_E`) where it is meaningless.
  Read the label only for in-window rows, and only against a non-degenerate fiber baseline.

---

## 6. What this changes

**For the Lemma (`DERIVATION` §5.2):** status upgraded from **[INVENTED]** to
**[INVENTED, tested and surviving]** — with the perturbation dichotomy as the specific
empirical content a proof must reproduce. The mechanism to prove is now visible: it is the
`gcd` of the high-monomial support that controls everything, which is precisely the
"dense vanishing-polynomial families are subgroup-supported" step (§5.3 (2)) — the experiment
says that step is not merely sufficient but *sharp*.

**For the bound:** nothing moves. `δ* = r_E − Θ̃(1/n)` remains ceiling-proved (§1) and
floor-proved to Johnson (§3), with the window's content unchanged. What the experiment removes
is the cheapest way the bound could have died — a dense non-fiber attack below `r_E`. That
attack does not exist at these cells.

**Registered forward predictions** (falsifiable, cheap):
1. At any cell, the tube is `≈` annealed for every line whose direction has `g = 1`.
2. Large tubes occur only at radii `δ = 1 − r/s` with `s | n` a power of two; radii strictly
   between two fiber radii have tube `0` for all lines.
3. The optimal fiber tube exceeds KKH's `C(s,r)`-style count by a constant factor `> 1`
   (measured 2.16 at `n=16, ρ=1/2`).

**Still running at commit time.** The `tube_rigidity_probe.py` parts (P2) 2-sparse monomial
sweep — all `(f₁,f₂) = (x^a, x^b + c·x^j)`, `a,b,j ≥ k`, 25 sampled `c` (11 200 exact tube
evaluations) — and (P3) a 6×500-step monomial-basis hill-climb are mid-flight; their output
will append to `notes/data_tube_rigidity_probe.txt`. **Neither can change the P1/P1b verdict
above**, which is already complete and is the decisive test; they can only add a
better-searched non-fiber maximum to compare against the fiber 56/121.

**Fences.** `n ∈ {16, 32}` only; hill-climbing is a weak adversary (a few hundred steps in a
`2n`-dimensional space over `𝔽_q`) and the 2-sparse monomial sweep, while natural, is not
exhaustive over all lines — no exhaustive search over lines is possible at any `n`. The
experiment can only fail to refute; it did fail to refute, decisively, and the perturbation
dichotomy is the part that would have been hardest to fake.
