# THE EUCLIDEAN CEILING: the whole triangle/cone/moment family provably caps at Johnson — and
# `1 − √ρ = 0.29289` is EXACTLY the lower end of our bracket. So the answer to "can we prove it this
# way" is NO, with a two-line proof. But the reformulation pays twice: the prize's margin over
# capacity is exactly `q = 4096`, and the real target is renamed **non-genericity of `μ_n`**.

*My own reasoning round on the question: unique decoding, lattices, curves, Euclidean relations,
cones/ellipses/triangles, entropy, MCA. I take it seriously and follow it to its ceiling. The
negative in §3 is the round's main result; §5 is where I would now put the effort. Numbers marked
**[verify]** are hand-derived; the scan in §6 is delegated.*

---

## 1. The dictionary, stated exactly

`Λ(C^{≡m}, δ)` counts points of an affine line `L = {u + zv : z ∈ F}` in `F^n` that are `δ`-close to
`C`, when not all are. Three radii bound the picture, at `ρ = 1/2`:

| radius | value | meaning |
|---|---|---|
| unique decoding `(1−ρ)/2` | `0.25` | one codeword, triangle inequality |
| **Johnson `1 − √ρ`** | **`0.2928932`** | the Euclidean/second-moment threshold |
| **the prize `δ*`** | **`0.49609375`** | `= 1/2 − 1/256` |
| capacity `1 − ρ` | `0.5` | above this, lists are unbounded |

> **The banked bracket `[0.29289, 0.498046875)` is exactly `[1 − √ρ, 1 − ρ − 1/512)`.** Its **lower end
> is the Johnson bound** — what geometry proves — and its upper end is `δ_{512}`, what the coset
> construction refutes. **The prize is precisely the gap between the best Euclidean lower bound and
> the best algebraic upper bound.** The user's question is whether the left endpoint can be pushed
> by Euclidean means. §3 says it cannot.

## 2. Curves: the problem IS a ruled surface

Fix a candidate codeword `c` and set `a = u − c`. Then `u + zv` agrees with `c` at coordinate `i`
exactly when `z = −a_i/v_i =: z_i(c)`. So

> **agreement`(u + zv, c) = ` the multiplicity of `z` in the multiset `Z(c) = {−(u_i − c_i)/v_i}`.**

Since `Σ_z mult = n`, and a bad `z` needs multiplicity `≥ (1−δ)n > n/2`, **each codeword serves at
most one bad `z`, so `z ↦ c_z` is injective** — the trivial but load-bearing fact.

Equivalently, and this is the "curves" reading: the data is `n` disjoint lines
`ℓ_i = {(x_i, u_i + t v_i, t)} ⊂ 𝔸³` — a **ruled surface** — and we are hunting pairs `(c, z)` with
`deg c < k` whose graph at height `z` meets many of the `ℓ_i`. Proximity-gap-on-a-line is
**list decoding of a ruled surface**, and Guruswami–Sudan's machinery (interpolate, then factor) is
the natural attack. Two honest caveats: I expect this is essentially how BCIKS already argue, so I
claim it as a clarifying reformulation and not as new; and GS itself is the **lattice-points-under-a-conic**
count (the `(1, k)`-weighted-degree staircase, whose area gives the `√ρ`) — so the conic the question
asks about is already inside the Johnson constant, not a route past it.

## 3. THE CEILING: Johnson is the second moment, and every higher moment is worse

Let `T_z` be the agreement set of `w_z` with `c_z`, `γ := 1 − δ`, and `d_i := #{z ∈ B : i ∈ T_z}`, so
`Σ_i d_i ≥ |B| γ n`. For ordered `r`-tuples, `Σ_i d_i^r = Σ_{tuples} |T_{z_1} ∩ … ∩ T_{z_r}|`, and by
the power-mean inequality some `r`-tuple has

  `|T_{z_1} ∩ … ∩ T_{z_r}| ≥ γ^r n`.

Two thresholds can be asked of that intersection.

**(a) Does it determine the codewords?** Needs `γ^r n ≥ k = ρn`, i.e. `γ^r ≥ ρ`.
At `r = 2` this is `γ ≥ √ρ` — **that is the Johnson bound, arrived at as a second moment.** The
"ellipse" is the quadratic form; the "triangle" is `r = 2`. And since `γ < 1`, `γ^r` **decreases** in
`r`:

> **The moment ladder runs the wrong way.** `r = 3` would need `γ ≥ ρ^{1/3}`, i.e. `δ ≤ 0.2063` —
> *worse* than Johnson. **`r = 2` is the optimum of the entire family**, so no amount of higher-order
> intersection counting improves on `1 − √ρ`. **[verify]**

**(b) Does it certify the line is close?** Correlated agreement needs a common set of size `≥ γn`,
not `≥ ρn`. But `γ^r n ≥ γn ⟺ r ≤ 1`. **So for every `r ≥ 2` the guaranteed intersection is strictly
smaller than what the conclusion requires**, and the deficit is geometric in `r`. The certificate can
never come from intersection counting; it has to come from identifying `û, v̂` algebraically and then
proving *global* agreement — which is exactly the extra step in the published proofs.

**At the prize the ladder has already collapsed.** `γ = 0.50390625`, so `γ² = 0.2539 < ρ = 0.5`:
**even `r = 2` fails to determine a codeword.** Solving `γ^r ≥ ρ` gives `r ≤ 1.0113` — **only the
trivial first moment survives.** **[verify]**

> **VERDICT on the question as asked: no. The Euclidean family — triangle inequality, cones, caps,
> conics, intersection moments of every order — is capped at `1 − √ρ = 0.29289`, which is the bottom
> of our bracket. The entire prize lives strictly above the ceiling of these tools, and the ceiling
> is not a gap in our ingenuity: it is `r = 2` being the maximum of `γ^r`.**

That is worth having as a *theorem-shaped negative*. It also retroactively explains something: our
fifth-moment architecture could never have been a moment of *agreement sets* — it had to live in the
arithmetic of `σ_v` mod `𝔭`, a different space entirely, where the moments do not degrade.

## 4. What the reformulation does pay: the margin is exactly `q`

`γn = 528384` and `k = 524288`, so

> **`(1 − δ*)n − k = 4096 = q`, exactly.**

Every word in the list is over-determined by precisely `q` symbols — `q` redundant conditions beyond
the interpolation threshold. **That is the same `q` as the condition-spectrum frame** (`q = n−k−j`
polynomial conditions on the agreement set), now with a geometric reading: `q` is the codimension of
the list problem, and `δ → 1−ρ` is `q → 0`. The two frames the program has been running in parallel
are the same frame. The prize sits at `q = 4096`, `12` bits of over-determination, against a `128`-bit
budget.

**Entropy, in the same units.** The staircase gives `Λ_u = C(u/2 − 1, ρu/2)`, i.e. about
`(u/2)·H(ρ)` bits of coset entropy. Setting that equal to the `128`-bit budget gives
`u_c ≈ 2·128/H(ρ) = 256` at `ρ = 1/2`, refined by the exact binomial to the banked `u_c = 268`.
**The budget and the exponent conspire to land within `5%` of a dyadic grid point** — which is the
whole origin of the `4.83`-bit sliver, restated as entropy rather than as arithmetic.

## 5. WHERE I WOULD PUT THE EFFORT INSTEAD: non-genericity of `μ_n`

The question's real payoff is that it forces the right rephrasing. Recent work (Brakensiek–Gopi–Makam
and successors) shows that **generic** Reed–Solomon codes — random evaluation points over a large
field — are list-decodable **to capacity** with small lists, characterized by *higher-order MDS*
conditions `MDS(r)`: rank conditions on intersections of the subspaces spanned by coordinate subsets.
Those are, literally, "triangle conditions in the Grassmannian" — the geometry the question is
reaching for, in the form where it is known to reach capacity.

Our evaluation domain is not generic. It is a **smooth multiplicative subgroup** `μ_n`, `n = 2^{20}`.
And our coset staircase is a *witness* to that:

> **The coset family is a certificate that the STARK domain violates higher-order MDS. `Λ_u` is a
> measurement of exactly how far `μ_n` is from generic. The prize is therefore not "is RS
> list-decodable here" — generically it is, to capacity — but "quantify the non-genericity of a
> dyadic multiplicative subgroup."**

That reframing is worth more than anything in §2–§4, because it says the answer must be a statement
about `μ_{2^{20}}` specifically, and it names a literature with exact conditions to test our family
against. It is also consistent with everything the program already knows: the coset construction, the
dyadic forcing from ABF26 Def 2.12 smoothness, and the `2`-power rigidity that keeps recurring.

## 6. Standing

**BIT-GAIN 0.0000.** No bound moves. One tool family is closed with a proof, two frames are merged,
one target is renamed.

Owned this round: the identification of the **bracket's lower end as the Johnson bound**, so the prize
is exactly the gap between the Euclidean lower bound and the algebraic upper bound; the
**multiplicity reformulation** (`agreement = mult` in `Z(c)`, hence `z ↦ c_z` injective) and the
**ruled-surface** reading of proximity-gap-on-a-line, both offered as clarifications rather than as
new; **the Euclidean ceiling** — Johnson *is* the second moment, `γ^r` decreases so `r = 2` is the
family optimum, and at the prize even `r = 2` fails (`r ≤ 1.0113`); the observation that
correlated agreement needs `γn` not `ρn`, so intersection counting can never supply the certificate at
any order; the identity **`(1−δ*)n − k = q = 4096`**, merging the geometric and condition-spectrum
frames; the entropy restatement `u_c ≈ 2·128/H(ρ)`; and the renaming of the target as **the
non-genericity of `μ_n` in the higher-order-MDS sense**.

**Not claimed:** novelty for §2 (I expect the ruled-surface view is the published technique); the
higher-order MDS statements, which are recalled from memory and are **delegated for verification at
source** — nothing in §5 should be used until that scan returns; and any bound whatsoever.

**Delegated (dispatched, not polled):** sonnet scanner — Brakensiek–Gopi–Makam higher-order MDS /
`MDS(r)` / GM-MDS, Guo–Zhang and Brakensiek–Dhar–Gopi on RS achieving list-decoding capacity, with
exact hypotheses (which evaluation sets, what field size, what list size), and specifically whether
**any published result treats a multiplicative subgroup or other structured evaluation domain** — that
is the one question whose answer changes what we do next.
