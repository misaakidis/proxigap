# The constant-term barrier is model-dependent — and why that should make us suspicious

*2026-07-21. Direct follow-up to lit sweep #30 Target B. The KSV hypothesis "`P^♯` has ≥ 2
monomials" is stated for a **given affine model**, but our curve has many models related by torus
automorphisms, and those **preserve the subgroup grid**. A one-line change of model satisfies the
hypothesis. **However**, the same argument appears to satisfy it for *every* non-monomial curve,
which would make the hypothesis vacuous — so either quantitative conditions bind, or I am
misreading it. Recorded as a **lead requiring the source paper**, not a result.*

---

## 1. The observation, verified

Our model conic and its transform under `b = B/C, c = C` (matrix `[[1,0],[−1,1]]`, `det = 1`, an
**automorphism of `μ_n × μ_n`**), cleared by `C²`:

```
    Q (b,c) = b² + bc + c² + b + c + 1        P^♯ = 1                 ONE monomial   → KSV fails
    Q₂(B,C) = B² + BC² + BC + C⁴ + C³ + C²    P^♯ = B² + BC + C²      THREE monomials → KSV holds
```

**[VERIFIED]** `Q₂` is irreducible (sympy `factor_list`), and the solution counts on `μ_n × μ_n`
agree **exactly in 12/12 cases** (`n = 8,16,32,64`; three primes each):

| `n` | `p` | `#{Q=0}` | `#{Q₂=0}` |
|---|---|---|---|
| 8 | 17, 41, 73 | 9, 6, 6 | 9, 6, 6 ✓ |
| 16 | 17, 97, 113 | 18, 9, 6 | 18, 9, 6 ✓ |
| 32 | 97, 193, 257 | 9, 12, 12 | 9, 12, 12 ✓ |
| 64 | 193, 257, 449 | 36, 21, 21 | 36, 21, 21 ✓ |

So the counting problem is genuinely unchanged, and in the new model the stated hypothesis holds.

**Cost:** bidegree `(2,2) → (2,4)`, total degree `2 → 4`.

## 2. Why this should be satisfiable for *any* curve — the vacuity concern

The transformation is not special to our conic. Under a torus automorphism the exponent vectors
transform linearly, so "lowest total degree" becomes "minimal over the support of a linear
functional `λ`", and after clearing denominators that *is* the new standard lowest-degree part.
Therefore:

> For a polynomial `P`, `P^♯` has `≥ 2` monomials in some model **iff** some linear functional
> attains its minimum on `≥ 2` support points — which happens for the functional normal to **any
> edge of the Newton polygon**, whose two endpoints are always support points.
>
> **Hence every non-monomial `P` admits a model satisfying the hypothesis.** `[DERIV]`

A published theorem does not carry a vacuous hypothesis. So one of the following holds, and I
cannot distinguish them without the paper:

1. **Quantitative conditions bind.** MV Thm 2 carries `|G| < ⅓ p^{3/4} h^{−1/4}` with `h` tied to
   degree; raising the degree (ours doubles) tightens it. KSV Thm 1.2 likely carries an analogue.
   The hypothesis would then be qualitatively satisfiable but quantitatively costly — plausible,
   and the most likely resolution.
2. **The hypothesis is stated for a normalised/reduced model**, so model-changing is not
   permitted as I assumed.
3. **I am misreading `P^♯`** — e.g. it may be defined by a specific grading rather than total
   degree, or with a further condition the sweep's summary compressed away.

**We do not have the KSV paper**, only the sweep's summary of its hypothesis. That is exactly the
[RECALLED]-vs-[VERIFIED] gap that has produced errors repeatedly today, and I am not going to
treat this as a result on the strength of a summarised hypothesis.

## 3. Status and what to ask

**Not a result. A lead with a verified computational core and an unverified legal basis.**

What is solid: the model change is an automorphism of `μ_n²`, it preserves solution counts (12/12),
the transformed curve is irreducible, and its standard lowest-degree part has three monomials.

What is not: whether KSV's theorem, with all its hypotheses, then applies at our parameters
(`|G| = n ≈ √p`, degree 4).

**Question for the external agent** — worth adding to the next sweep, and sharper than Target B as
originally posed:

> In Konyagin–Shparlinski–Vyugin (arXiv:2005.05315) Theorem 1.2, the hypothesis is that the
> lowest-degree homogeneous part `P^♯` consists of at least two monomials. This hypothesis is
> **not invariant under torus automorphisms** `(x,y) ↦ (x^a y^b, x^c y^d)`, `ad − bc = ±1`, which
> preserve the subgroup grid `G × G` and hence the solution count. Since every non-monomial `P`
> has *some* model in which `P^♯` has ≥ 2 monomials (take the functional normal to an edge of the
> Newton polygon), the hypothesis appears satisfiable for every curve.
> **(a)** Is that reading correct, or is `P^♯` defined relative to a fixed/normalised model?
> **(b)** What are the theorem's full quantitative hypotheses (conditions on `|G|`, `p`, and the
> bidegree), and how do they degrade when a model change raises the degree — e.g. `(2,2) → (2,4)`?
> **(c)** Concretely: does the theorem give a non-trivial bound for
> `B² + BC² + BC + C⁴ + C³ + C² = 0` with `(B,C) ∈ G²`, `|G| = n`, `n | p−1`, `n ≈ √p`?

If the answer to (c) is yes, `m = 4` closes uniformly in `p` at `n^{2/3}`, improving our
`O(n²)`. If no, the reason will identify precisely which quantitative condition is the real
barrier — which is more useful than the qualitative `P^♯` story we currently have.

## 4. Bearing on the A/B duality

This does **not** dissolve the duality of `sweep30_consequences.md` §2. The duality says
dehomogenising trades `dim ≥ 2` for a constant term. What this note shows is that *the constant
term itself is a coordinate artifact* — the real cost is the **degree increase** incurred when
moving to a model where the lowest-degree part is non-trivial. So the duality's honest form is:

> **`dim ≥ 2` (no count exists) ⟷ `dim 1` at higher degree (counts exist, but degrade with
> degree).** The scaling quotient trades dimension for degree, not for a constant term.

That is a cleaner statement than §2's, and it is testable: it predicts that whatever bound is
available on the curve side degrades in exactly the way that cancels the gain. Worth checking if
the quantitative hypotheses ever become available.

## 5. RESOLVED (in part) by lit sweep #31 — 2026-07-21

**[VERIFIED at source — by the external sweep agent reading the ar5iv text, not by us reading the
PDF]** (`lit_sweep31_unit_eq_subspace_RS_condenser.md`, Target 5):

- arXiv:2005.05315 **is** Konyagin–Shparlinski–Vyugin, *Polynomial Equations in Subgroups and
  Applications*. Eqs. (1.7)–(1.8): `d^♯ = min{i+j : a_ij ≠ 0}`, `P^♯ = Σ_{i+j=d^♯} a_ij X^i Y^j` —
  the **lowest-degree homogeneous part, intrinsic to the given affine model. No normalised model,
  no hidden grading.** §2's options 2 and 3 are eliminated; question (a) of §3 is answered: our
  reading was correct.
- **Option 1 stands and is confirmed as the resolution: quantitative conditions bind.** Thm 1.2
  carries `t ≥ max{h², c₀(m,n)}` and `t ≤ ½ p^{3/4} h^{−1/4}` with bound
  `Σ_i #{(u,v) ∈ G² : P_i(u,v) = 0} < 12·mn(m+n)·g·h^{2/3}·t^{2/3}` — every constant
  degree-dependent. The hypothesis is non-vacuous precisely because satisfying it via a model
  change **costs degree**, and the bound pays in degree. This is §4's A/B-duality prediction,
  now confirmed: *the quotient trades dimension for degree, and the curve bounds degrade with
  degree.*
- **Still open — question (c):** whether at bidegree `(2,4)`, `|G| = n ≈ √p`, the constants
  (`c₀(2,4)`, `g`, achievable `h`) leave a non-trivial `n^{2/3}`-type bound for our quartic.

**Status upgrade: lead → resolved-in-principle, one numeric extraction outstanding.** The vacuity
concern of §2 is discharged.

## 6. Question (c) ANSWERED YES — 2026-07-21, paper in hand

**[VERIFIED at source — we now hold the PDF, `refs/2005.05315.pdf`, and read Thm 1.2, (1.7)–(1.10),
Lemma 2.2 directly.]** Sweep #31's rendition of the hypotheses is accurate. Working through them
for our quartic `Q₂ = B² + BC² + BC + C⁴ + C³ + C²` on `G = μ_n ⊂ 𝔽_p^×`, `t = n`:

- **Absolute irreducibility, all odd `p`** `[DERIV]`: `Q₂` is quadratic in `B` with discriminant
  `Δ(C) = (C²+C)² − 4(C⁴+C³+C²) = −C²(3C²+2C+3)`, a square in `𝔽̄_p[C]` iff `3C²+2C+3` has a
  double root iff `p | 32`. Leading `B²`-coefficient is 1, so no `C`-only factor either. Hence
  `Q₂` is absolutely irreducible for **every odd `p`** — the theorem's `P ∈ 𝔽̄_p[X,Y]`
  irreducibility hypothesis holds unconditionally in our setting. (Equivalent check: the conic `Q`
  has quadric-matrix determinant `1/2 ≠ 0`, and the torus automorphism preserves absolute
  irreducibility; `B, C ∤ Q₂`.)
- **`g = 1`** `[VERIFIED]` (paper's (1.9): gcd of pairwise total-degree differences over the
  support): support degrees `{2,3,2,4,3,2}`, differences `{1,2}`, gcd 1.
- **`h = 1`** (single polynomial; `G`-independence is a pairwise condition, vacuous at `h = 1`).
- **Window**: need `½p^{3/4} ≥ t = n ≥ max{1, c₀(2,4)}`. At deployed shapes (`n ≈ √p` or smaller)
  the upper constraint is `p ≥ 16`; `c₀(2,4)` is existence-only in the statement (checked pp. 4–10;
  it is not made explicit there), a fixed constant at fixed bidegree.

**Conclusion.** For every odd `p` with `n ≤ ½p^{3/4}` and `n ≥ c₀(2,4)`:

```
    #{(B,C) ∈ μ_n² : Q₂(B,C) = 0}  <  12·2·4·(2+4)·1·1·n^{2/3}  =  576·n^{2/3},
```

and by the §1-verified count equality this bounds the original conic count on `μ_n²` too. **So
`m = 4` closes at `O(n^{2/3})`, uniformly in `p`** — improving the corpus's `O(n²)`.

**Honest caveats, attached to the number:** (i) the constant is real: `576·n^{2/3}` beats the
trivial Bézout-fibre bound `4n` only for `n > 144³ ≈ 3.0·10⁶ ≈ 2^{21.5}` — this is an
*asymptotic* improvement, vacuous at small domains; (ii) `c₀(2,4)` is not explicit (existence
only); (iii) this is the fixed-`m = 4` corner — it does **not** move (R★), whose binding
difficulty is uniformity in `m` (the variety encoding stays capped at `m = 4`; this sharpens the
cap's quality, not its location). The A/B duality reading of §4 is confirmed exactly: the model
change bought the hypothesis at the price of degree, and the degree price shows up only in the
constant `12mn(m+n)`, not the exponent — which is why the trade is a *win* here at fixed `m`.
