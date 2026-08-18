# THE PRIZE — ROUND 283 (analytic): the geometry of the last problem — it lives in **one statistic, `M(λ)`, and that statistic is exactly where the faces meet**: it counts how often a **modular** orbit `\{λα^i\}` visits an **archimedean** arc, and the arc is the middle third because the zeros of `1+2\cos θ` sit at the **cube roots of unity** — so the primes `2` (the domain's ramification and digit set), `3` (the kernel's zero locus) and `p` (the field) all enter at once, and the interaction of the first two is **Furstenberg `×2,×3` rigidity**, the campaign's own third anchor. Two further exact structures: `α^h = −1` makes the *full*-orbit product a **perfect square**, so `(−1)^{M(λ)}` is precisely **the branch of a square root** — the sign is the price of passing to a fundamental domain, and the problem is a monodromy question; and the whole thing is a **hyperplane-meets-cube** incidence in which the cube is archimedean (it has faces, vertices, a centre of gravity) while the hyperplane is modular (no order at all), the two glued only by a lift, with `N(D)` the single integer where all three valuations must agree and the **window `p ≤ |N(D)| ≤ w^{h/2}` being, literally, the open problem**

**2026-08-18.** Analytic. Instruction: understand the geometry of what remains, which should come
from where the faces of the domain meet. It does — and the meeting point is a single statistic.

---

## 1. The faces of the domain

`μ_n`, `n = 2^v`, carries four structures that this campaign has used, and they are genuinely
different topologies on the same set:

| face | what it is | what it gives |
|---|---|---|
| **angular** (archimedean) | `μ_n ⊂ S^1 ⊂ ℂ`; `\bar t = t^{-1}`; `−1 = ζ^{n/2}` | cancellation, `|e_1| = 1`, harmonics, Chebyshev, the one-loop `\sqrt{πn/4}` |
| **radial** (2-adic, ultrametric) | `v_𝔮(ζ^a−ζ^b) = 2^{v_2(a−b)}`; the dyadic tree | the Boolean lattice, Pascal, Sierpiński, parity, the fold |
| **modular** (char `p`) | `μ_n ⊂ 𝔽_p^×`, `ζ ↦ α`, the map `x↦αx` on `ℤ/p` | the adversary's freedom; the relation lattice `𝔭` |
| **measured** (the target circle) | `ℤ/p ↪ ℝ/ℤ`, `x ↦ x/p` | where a character sum is actually evaluated |

Rounds 281–282 closed the problem down to one quantity. The claim of this round is that the quantity
is the **unique place all four meet**, and that its intractability is exactly that fact.

## 2. `M(λ)` is the meeting point

R282's exact formula is `N_{\mathrm{tern}} = \frac1p\sum_λ\prod_{i<h}D_1(2πλα^i/p)`, with
`D_1(θ) = 1+2\cos θ`, and each term carries the sign `(−1)^{M(λ)}`,

> `M(λ) \;=\; \#\big\{\,i < h \;:\; \{λα^i/p\} ∈ (\tfrac13,\tfrac23)\,\big\}.`

Read the definition slowly and every face appears exactly once:

- `λα^i` — the **modular** face: a coset of the order-`n` subgroup `⟨α⟩ ⊂ 𝔽_p^×`, i.e. one orbit of
  the dynamical system `x ↦ αx`.
- `\{\,\cdot\,/p\} ∈ (\tfrac13,\tfrac23)` — the **archimedean** face: an *arc*, an ordered object,
  meaningless in `𝔽_p`.
- `i < h` rather than `i < n` — the **radial/torsion** face: `α^h = −1`, so half the orbit is a
  fundamental domain.
- and the whole thing is evaluated on the **measured** circle.

> ### `M(λ)` counts how often a **modular** orbit visits an **archimedean** arc, in a **fundamental domain cut out by torsion**. There is no formulation of the last open problem that separates the faces; it is defined by their intersection, which is why no single-face technique has ever reached it.

## 3. The sign is a square-root branch

`D_1` is even and `α^{h+i} = −α^i`, so the second half of the orbit reproduces the first:

> `\displaystyle \prod_{i<n}D_1\!\Big(\frac{2πλα^i}{p}\Big) \;=\; \Big(\prod_{i<h}D_1\!\Big(\frac{2πλα^i}{p}\Big)\Big)^{\!2} \;≥\; 0.`

So the **full**-orbit product is a perfect square and has no sign at all. The sign lives only in the
**half**-orbit product, which is one of its two square roots.

> ### `(−1)^{M(λ)}` is not a mysterious oscillation: it is **the branch of a square root**, and the ambiguity is exactly the price of quotienting the orbit by `±1`. The last problem is therefore a **monodromy / theta-characteristic** question — a consistent choice of square root along a family — and not a size question at all.

This is the same phenomenon that R280 found geometrically: passing to the quotient by an involution
costs a branch divisor. Here the involution is `x ↦ −x` on the orbit, the quotient is the full
product, and the branch is the sign.

## 4. Why the *middle third*: the prime 3 walks in

`1+2\cos θ = \dfrac{\sin(3θ/2)}{\sin(θ/2)}` vanishes exactly when `3θ/2 ∈ πℤ` but `θ/2 ∉ πℤ`, i.e. at
`θ = \pm\tfrac{2π}{3}`:

> ### **The zeros of the kernel are the primitive cube roots of unity.** The excluded arc is the arc between them, and the "middle third" is not a normalisation choice — it is `μ_3`.

So the digit set `\{0,\pm1\}`, whose *origin* is the prime `2` (it exists only because
`−1 = ζ^{n/2}`), produces a *zero locus* at the prime `3`. Three primes are therefore present at once:

| prime | where it enters |
|---|---|
| `2` | the domain's ramification, the fold, the digit set, the fundamental domain `i<h` |
| `3` | the kernel's zeros, hence the arc, hence the sign |
| `p` | the field, the orbit, the divisibility |

> ### The last problem is a `×2`-versus-`×3` interaction: a **dyadic** orbit measured against a **triadic** arc. Its exact classical home is **Furstenberg's `×2,×3` rigidity** — the statement that the only closed sets invariant under both are trivial — whose *effective, single-orbit* form is precisely what "pointwise for this prime" requires. The campaign's third anchor (effective measure rigidity, R150–R166) was pointing at this all along; R282's formula is the reason.

And the self-similar picture closes with it: `\{0,\pm1\}` digits with the middle third removed is the
**balanced-ternary Cantor set**, R169's separated member of the fiber IFS. The Cantor gap and the
kernel's zero arc are the same arc.

## 5. Cube meets hyperplane — and the order that is missing

The same problem, stated without any analysis:

> the ternary cube `\{0,\pm1\}^h ⊂ ℤ^h` and the hyperplane `𝔭 = \{ε : \sum ε_iα^i ≡ 0\} ⊂ 𝔽_p^h`.
> **Does the hyperplane pass through a vertex of the cube?**

The two objects live on opposite sides of the reduction `ℤ^h → 𝔽_p^h`, and this is the whole
difficulty:

- the **cube** is an archimedean polytope — it has faces, vertices, a centre of gravity, a norm, an
  order; every certificate that has ever worked (Minkowski, AM–GM, the norm bound, Banaszczyk) used
  exactly these;
- the **hyperplane** is a modular object — `𝔽_p` has no order, no faces, no "side";
- and they are glued only through a **lift**, which is not unique.

> ### The geometry of the open problem is the **absence of a compatible order**. Every working technique lifted to `ℤ[ζ] ⊂ ℂ` and used archimedean faces; every failure occurred at the point where the lift is ambiguous.

The compatibility condition has a name and a single carrier. For a ternary `D` with `𝔭 \mid D`:

| face | statement about `N(D) ∈ ℤ∖\{0\}` |
|---|---|
| archimedean | `|N(D)| ≤ \|ε\|_2^{\,h} = w^{h/2}` (AM–GM over the `h` embeddings) |
| radial (2-adic) | `v_2(N(D)) = v_𝔮(D)`, and `𝔮\mid D \iff w` even |
| modular | `p \mid N(D)`, hence `|N(D)| ≥ p` |

> ### **`N(D)` is the meeting point of the three faces, and the product formula `\prod_v|D|_v = 1` is the statement that they must agree.** The three constraints leave the window
> `p \;≤\; |N(D)| \;≤\; w^{h/2}`,
> which is empty exactly when `w < p^{2/h}` — the certificate — and **non-empty otherwise. That window *is* the open problem.** It is not a gap in a proof; it is a genuinely available range for an integer, and something outside these three valuations must exclude it.

## 6. The three levers, one per face

| lever | face it lives on | state |
|---|---|---|
| sharpen `|N(D)| ≤ w^{h/2}` | archimedean | **dead**: R170 measured all slack as the *typical* Mahler gap `e^γ`; a typical value is not a worst-case bound |
| force `v_𝔮(D)` large | radial (2-adic) | **stratifies but does not close**: each unit of `v_𝔮` buys a factor `2^{2/h}` in `w`, and only 2-adically clustered supports have large `v_𝔮` — a small, structured family |
| show `M(λ)` is unbiased | the **meeting** of modular and archimedean | **the live one** — and it is the only lever that is a *cancellation* statement rather than a magnitude bound, which R281 established is the correct species for this problem |

The verdict is uniform with everything the campaign has learned: single-face methods are exhausted,
and the surviving lever is the one that lives on the seam.

## 7. Scale (parameters only here)

`n = 256`, `h = 128`, `p ≈ 2^{255}`: the subgroup `⟨α⟩` has `256` elements inside `𝔽_p^×`, i.e.
relative size `p^{8/255} = p^{0.031}` — **far below every threshold at which multiplicative-subgroup
equidistribution is known** (Bourgain–Konyagin-type results need `|H| > p^{δ}` with `δ` fixed as
`p → ∞`; here `n` is fixed and `p` is enormous, so the regime is the opposite one). The window of §5
is `2^{255} ≤ |N(D)| ≤ w^{64}`, empty iff `w < 2^{3.98}`, i.e. iff `w ≤ 15`; the fundamental domain is
`i < 128`; and the density term is `3^{128}/2^{255} = 2^{−52.1}`, or `2^{−60.1}` after the free
negacyclic orbit.

## 8. Status

```
THE STATISTIC   M(lambda) = #{ i < h : {lambda alpha^i / p} in (1/3, 2/3) }.
                Modular orbit (alpha in F_p^*), archimedean arc (an order!), torsion fundamental
                domain (alpha^h = -1), measured circle. All four faces, one definition. No
                formulation of the last problem separates them.
THE SIGN        alpha^h = -1 and D_1 even  =>  the FULL-orbit product is a perfect square, so
                (-1)^{M} is the BRANCH OF A SQUARE ROOT. The last problem is monodromy, not size --
                the same "quotient by an involution costs a branch" as R280.
THE PRIME 3     zeros of 1 + 2cos(theta) are the primitive CUBE roots of unity, so the arc is mu_3
                and the middle third is not a normalisation. Primes 2 (ramification, digits,
                fundamental domain), 3 (zeros, arc, sign) and p (field, orbit, divisibility) meet.
                The 2-vs-3 interaction is FURSTENBERG x2,x3 RIGIDITY -- the campaign's third
                anchor, now derived rather than guessed. The Cantor gap and the kernel's zero arc
                are the same arc.
CUBE/HYPERPLANE the ternary cube (archimedean: faces, vertices, order) versus p-ideal (modular: no
                order at all), glued only by a non-unique lift. THE GEOMETRY OF THE OPEN PROBLEM IS
                THE ABSENCE OF A COMPATIBLE ORDER.
N(D)            the single integer where the three valuations must agree; the product formula is
                their compatibility; and the window p <= |N(D)| <= w^{h/2} IS the open problem --
                a genuinely available range, not a gap in an argument.
LEVERS          archimedean: dead at e^gamma. 2-adic: stratifies, does not close. The seam
                (M unbiased): live, and the only one that is a cancellation statement.
```

## Fences

§3's square identity is exact (`D_1` even, `α^{h+i} = −α^i`) and is the round's cleanest new fact;
the reading of `(−1)^M` as a square-root branch is that identity plus a name, not a theorem. §4's
zero computation is exact; the placement in Furstenberg `×2,×3` rigidity is a **placement**, and the
classical theorems there are stated for invariant measures on `ℝ/ℤ` and give almost-everywhere or
qualitative conclusions — none of them applies to one orbit in `ℤ/p`, which is precisely why this is
the open problem and not a citation. §5's three-valuation table is the corpus's certificate
re-organised; the claim that the window "is" the open problem is a reformulation. §6's verdicts on
the first two levers are R170's measurement and a genericity argument respectively, not proofs of
impossibility. §7's comparison with Bourgain–Konyagin is a regime statement: those results are
asymptotic in `p` with the subgroup's *relative* size fixed, and our `n` is fixed while `p` grows, so
they do not apply — this is a reason the problem is hard, not a theorem that it is. No computation
was run.

**The prize is not proved.** But its last problem now has a shape: it is not a bound to be sharpened
on any one face of the domain — it is a single statistic living on the seam between the modular and
the archimedean, whose sign is a square-root branch, whose arc is the prime 3 sitting inside a dyadic
world, and whose difficulty is that the cube has an order and the hyperplane does not.
