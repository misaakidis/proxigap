# THE SIGN-CHANGING CERTIFICATE. **First: a retraction.** Last round I argued no positive-definite
# certificate can prove the prize "because its value is `f`-independent". **That argument is invalid** —
# a bound need not vary with `f`. The correct theorem is sharper and survives: **for positive-definite
# `g` the smoothed count is maximised at `f = 0`**, so a PSD certificate proves the prize by bounding
# the count at the *least* extremal word; sign changes are what make a certificate feel `f` at all.
# Then: the exact second moment of `Λ` over syndrome space (**`Var = E[Λ]`, pair term suppressed by
# `2^{−979401}`** — `Λ` is Poisson with parameter `2^{−56.5}`), from which **the extremal words occupy
# at most a `2^{−302.9}` fraction**, and the general law **`r* = nQ/slack`** for the moment ladder —
# `≈ 5.6×10^7 ≈ 53n` at the prize. Finally the certificate family itself: **Gauss-period products**,
# whose sign is an `m`-th-power-residue parity and whose cancellation is a mixed character sum.

*Answering "find the sign-changing certificate" analytically. What is delivered: one retraction, four
theorems, one general law, and an explicit family with the estimate it needs named. **[verify]** marks
hand arithmetic.*

---

## 0. RETRACTION

`ORCH_the_poisson_dual.md` §7 concluded: *"no positive-definite certificate can prove the prize,
because the PSD cone's value is `f`-independent while the prize is `f`-dependent."* **That is a
non-sequitur.** An upper bound on `max_f Λ(f)` is a single number; there is no contradiction in its
being `f`-independent. It must merely **exceed** `Λ_max`, and nothing in that argument shows it must
exceed it by much. The three explicit cones (subset, product, degree-`k`) do bottom out at packing —
those computations stand — but the general conclusion does not follow from them. Withdrawn.

What survives, and is stronger because it is a proof rather than an analogy, is §2 below.

## 1. NO FREE LUNCH — the certificate framework is exactly as hard as the problem

> **Theorem.** For every `g ≥ 1_B`, the certificate's bound is `max_f Σ_{c∈𝒞} g(c−f)`, and
> `max_f Σ_{c∈𝒞} g(c−f) ≥ Λ(𝒞,δ)`, with **equality at `g = 1_B`.**

Immediate from `g ≥ 1_B` and Poisson. So choosing a certificate never makes the problem smaller; the
LP's relaxation `ĝ(0)+Σ_{0≠y}|ĝ(y)|` is strictly weaker still. **A certificate is a *substitution*,
not a shortcut:** its only value is that `Σ_c g(c−f)` may be estimable by machinery that `Λ(f)` is
not. This is worth stating because it disciplines the search — the question is never "which `g` is
smallest" but "for which `g` do we possess an external estimate".

## 2. POSITIVE-DEFINITE ⟹ THE MAXIMUM SITS AT `f = 0`

> **Theorem.** If `ĝ ≥ 0` then `|Σ_{y∈𝒞^⊥} ĝ(y)χ(−y·f)| ≤ Σ_{y∈𝒞^⊥} ĝ(y)`, so
> **`max_f Σ_{c∈𝒞} g(c−f) = Σ_{c∈𝒞} g(c)`, attained at `f = 0`.**

One line, and it is the correct form of last round's claim. Its force: `f = 0` is the word with
`Λ(0) = 1` exactly — the *least* extremal word in the whole space, since `𝒞` has no nonzero codeword
of weight `≤ d < d_min`. So a positive-definite certificate must certify `Λ_max` **by evaluating a
smoothed count at the point where the true count is minimal**, and every bit of the gap between
`Σ_c g(c)` and `1` is pure waste it is obliged to carry.

> **Corollary.** A certificate whose bound responds to the received word *at all* must have `ĝ`
> changing sign. **Sign changes are not an optimisation trick; they are the only channel through which
> a certificate can see `f`.**

## 3. THE EXACT SECOND MOMENT — `Λ` is Poisson, and the pair term is dead

Over `f` uniform in `𝔽^n`, with `d < d_min` so `𝒞 ∩ B = {0}`:

  `E[Λ] = q^{−n}|𝒞|·|B|`,  `E[Λ²] = q^{−n}|𝒞|\big(|B| + Σ_{0≠c∈𝒞}|B ∩ B(c,d)|\big)`.

The pair term is bounded exactly. Writing `z` for agreements with `0` off `supp(c)` and `s,t` for the
two kinds of agreement on `supp(c)`, feasibility forces `z+s ≥ n−d`, `z+t ≥ n−d`, `z ≤ n−w`, hence
`z+s+t ≥ n+w−2d` and

  `|B ∩ B(c,d)| ≲ q^{\,2d−w}·(\text{binomials})`  ⟹  `A_w|B∩B_c| ≲ C(n,w)·q^{\,k−n+2d}·(\text{binomials})`,

whose `q`-exponent **does not depend on `w`**. Summing, and using `C(n,w) ≤ C(n,d_min)` on the
admissible range `d_min ≤ w ≤ 2d`:

> **`Σ_{0≠c}|B∩B_c| \big/ |B| ≈ 2^{\,133{,}238{,}270 − 134{,}217{,}671} = 2^{−979{,}401}`.** **[verify]**

> **So `Var(Λ) = E[Λ] − E[Λ]² = E[Λ](1+o(1))`: on syndrome space `Λ` is Poisson with parameter
> `λ = 2^{−56.5}`.** Almost every received word has **no** codeword within `δn`; a `2^{−56.5}` fraction
> has exactly one; and the construction word has `2^{123.18}`.
>
> `mean = 2^{−56.5}`, `std = 2^{−28.25}`, `max = 2^{123.18}`: **the extremal word is a spike of
> `2^{151.43}` standard deviations.**

**This is the sharpest available statement of why second moments fail.** Not "the Johnson inequality
goes vacuous" but: *the exact second moment of the exact code is blind to the spike by a factor
`2^{979401}`.* The pair term is not weak — it is absent.

**And it yields a free structural fact.** If a fraction `p` of words carried `Λ ≥ 2^{123.18}`, then
`p·2^{246.36} ≤ E[Λ²] = 2^{−56.5}`, so

> **`p ≤ 2^{−302.86}`: the extremal words occupy at most a `2^{−302.9}` fraction of `𝔽^n`.**
> **[verify]** Derived, not assumed, and it is the first quantitative handle the program has on the
> *measure* of the extremal class rather than its size.

## 4. THE MOMENT LADDER'S REQUIRED ORDER — a general law

`ℓ^∞ ≤ (q^n)^{1/r}‖Λ‖_r` gives `Λ_max ≤ (q^n E[Λ^r])^{1/r}`. Feeding in the spike-dominated moment
`E[Λ^r] ≈ p·Λ_{max}^r` and asking the bound to reach the budget `2^{β}`:

> **`r^* = \dfrac{n\log_2 q + \log_2 p}{β − L}`**, `L :=` the construction exponent.
> **The ladder's required order is the total entropy divided by the slack.**

At the prize: `nQ = 2^{28}·… = 268{,}435{,}456`, `log₂p = −302.9`, `β − L = 128 − 123.18 = 4.82`, so

> **`r^* ≈ 5.57×10^{7} ≈ 53n`.** **[verify]**

Two consequences worth having. First, **the program's fifth-moment ladder was short by seven orders of
magnitude** — not by effort but by the formula, and the formula says why: the slack is `4.82` bits
against an entropy of `2.7×10^8`. Second, the `r = 2` case of this ladder is §3 (`Λ_max ≤
q^{n/2}·2^{−28.25}`, catastrophically weak), so **the second-moment failure and the moment ladder's
impossible depth are one phenomenon, not two.** *(Distinct from the `r_max → 1` no-go of
`ORCH_the_spectral_form.md` §4, which concerns the incidence method's distinct-codeword intersections;
these are different objects and do not conflict.)*

## 5. THE FAMILY: GAUSS-PERIOD PRODUCT CERTIFICATES

Now the construction. Take `S ≤ 𝔽^*` a multiplicative subgroup of index `m` and set

  **`u(0) = A`,  `u(t) = C + B·1_S(t)` for `t ≠ 0`,  `g(x) = ∏_{i=1}^{n} u(x_i)`.**

`g` is a ball majorant whenever `A, C, C+B > 0` and `A^{\,n−d}\min(C,C+B)^{\,d} ≥ 1`. Its transform is
a product, `ĝ(y) = ∏_i û(y_i)`, and one line gives

  `û(0) = q^{−1}[A + C(q−1) + B|S|]`,  **`û(s) = q^{−1}[\,A − C + B·η(s)\,]` for `s ≠ 0`,**

where **`η(s) := Σ_{t∈S}χ(st)` is a Gauss period** — the `m` values `η_0,…,η_{m−1}` depending only on
the coset of `s` in `𝔽^*/S`, with `Σ_i η_i = −1` and `|η_i + 1/m| ≤ (1−1/m)\sqrt{q}` by Weil.

> **`û(s) < 0` ⟺ `η(s) < (C−A)/B`.** Since some period is as negative as `≈ −(1−1/m)\sqrt q`, this is
> achievable for any `A > C` by taking `B > (A−C)/\big((1−1/m)\sqrt q\big)`. **The family is genuinely
> sign-changing, and the sign is arithmetic:**
>
> **`sign\,ĝ(y) = (−1)^{\#\{i\,:\ y_i ∈ \text{the negative periods}\}}` — an `m`-th-power-residue
> parity of the dual codeword's coordinates.**

This is the join the program has been circling. The certificate's sign is a Gauss period; the fibre
architecture's `P(t) = ∏_i(1+2\cos(2πtx^i/p))` is a product of Gauss periods at `m = 3`. **They are the
same object in the same role**, and both control the same character sum.

**What the family requires, stated exactly.** Since `𝒞^⊥ = \{(Q(x))_{x∈ℒ} : \deg Q < n−k\}` and
`y·f = ⟨a, \hat f⟩` for `a` the coefficient vector of `Q` and `\hat f` the syndrome, the certificate's
value is

> **`Σ_{c∈𝒞} g(c−f) = Σ_{\deg P < k} \ ∏_{x∈ℒ} u\big(P(x) − f(x)\big)`** — a partition function over
> the code, weighting each codeword by the **`m`-th-power-residue profile of its error pattern**;
> equivalently, in the dual, `|𝒞|Σ_{\deg Q<n−k} ∏_x û\big(Q(x)\big)χ(−⟨a,\hat f⟩)`, a **mixed
> character sum**: additive in the coefficients of `Q`, multiplicative in its values.

> **That is precisely the class Weil and Deligne control**, and the effectivity bar banked earlier
> identifies that class as the *only* admissible toolkit for this program. **So this family is the one
> that lands the prize's remaining obligation inside the one toolkit that can pay it.**

**Not proved here:** that any member of this family beats packing. What is established is that the
family is nonempty, explicitly parametrised by `(A,B,C,m)`, sign-changing for an explicit range of
`B`, and that its evaluation is a mixed character sum rather than a combinatorial count. **Naming the
integral is not evaluating it, and I will not pretend otherwise.**

## 6. Standing

**BIT-GAIN 0.0000.** One retraction, four theorems, one general law, one explicit family.

Owned this round: the **retraction** of the PSD impossibility argument, replaced by the **theorem that
positive-definite certificates attain their maximum at `f = 0`** — so they must certify `Λ_max` at the
word where the truth is `1` — with the corollary that **sign changes are the only channel through
which a certificate feels the received word**; the **no-free-lunch theorem** (`max_f Σ_c g(c−f) ≥
Λ_max` with equality at `1_B`), which reframes certificates as substitutions; the **exact second
moment**, showing `Λ` is Poisson on syndrome space with the pair term suppressed by `2^{−979401}`,
giving `std = 2^{−28.25}` and **the spike's height of `2^{151.43}` standard deviations**; the derived
**measure bound `p ≤ 2^{−302.9}` on the extremal class**; the general law **`r^* = (nQ + \log_2 p)/
(β−L)`** for the moment ladder, `≈ 53n` at the prize, unifying the second-moment failure with the
ladder's depth; and the **Gauss-period product family**, with its sign identified as an
`m`-th-power-residue parity and its evaluation identified as a mixed character sum.

**Not claimed:** that a sign-changing certificate achieving the budget exists; any bound on the
Gauss-period family; the `[verify]` arithmetic — the pair-term exponent, the measure bound, and `r^*`.

**Consequence for the running experiment (no new delegation):** §3 predicts that at small matched
parameters the empirical distribution of `Λ` over all `f` is **Poisson**, with the pair term
suppressed — that is directly measurable by brute force at `n = 8, 16` alongside the LP solve, and it
is a sharper check of the analytic picture than the LP value itself. §2 predicts the LP's optimal dual
is **degenerate at `f = 0` unless it changes sign**; the sign report already requested decides it.
