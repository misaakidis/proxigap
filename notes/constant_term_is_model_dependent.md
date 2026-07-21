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
