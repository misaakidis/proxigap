# `δ_N` against sweeps #10 and #11 — the corpus's `[NOT FOUND]`s do **not** apply

*2026-07-20. Reading `lit_sweep10_Littlewood_Offord_signlayer.md` and
`lit_sweep11_condensate_joint_LO.md` against the `δ_N` question of
`fold_moment_recursion.md` §18. Verdict: **`δ_N` is strictly easier than either
sweep's target**, and the two recorded `[NOT FOUND]`s are for harder problems.*

## 1. The three objects, side by side

| | object | quantifier | forms | status |
|---|---|---|---|---|
| **sweep #10** | `N(T,z) = #{ε : Σ_{j∈T} ε_j r_j = z}` | **max over `z`**, every `T ⊆ μ_s` | one signed | *partial* — Halász/`𝔽_p` + near-random `R_k` |
| **sweep #11 B** | joint fiber of `(Σε_j r_j, Σε_j r_j²)` | max, shared `±` variables | **two signed** | **[NOT FOUND]**, "genuine absence" |
| **`δ_N` (ours)** | `S(c,c') = #{δ ∈ {±1}^{2κ} : Σδ_jρ_j = 0}` | **average over a constraint set**, at `z = 0` only | **one** signed | *not covered by either* |

## 2. Why sweep #11's `[NOT FOUND]` does not block us

Piece B asks for joint anticoncentration of `Σε_j r_j` **and** `Σε_j r_j²` in
the **same `±` variables** — two signed forms, target `poly/p²`. Recorded as a
genuine absence.

**Our second constraint is not signed.** In the parity split, `ε² = 1`, so the
even layer constrains

    Σ c_i = Σ r_i²   — a function of the MULTISET `c`, fixed *before* signs are chosen,

while the sign layer constrains `Σ ε_i r_i` (and higher **odd** power sums).
The signs are eliminated from the even form entirely. So we never face two
signed forms in shared variables:

> **The even constraint conditions the ATOMS; it is not a second LO form.**
> Sweep #11 Piece B is a strictly harder problem, and its absence is not an
> obstruction to `δ_N`.

This is the literature-side statement of the §18.3 mechanism (squares vs
linear ⟹ decoupling), and it is why `δ_N^cond` measured `≤ 0` at 10/10 points.

## 3. Why sweep #10's target is also harder than we need

Sweep #10 chases `max_z N(T,z) ≤ poly·2^{|T|}/p` **for every `T`**. We need

- **average**, not max, over the conditioned pair family;
- at the **single point `z = 0`**, not uniformly in `z`;
- with `2κ` atoms drawn from the `h = n/2` representatives.

Per the standing lesson (`fold_moment_recursion.md` §16.3 — *aggregate survives
where pointwise fails*, three for three), that difference is exactly the one
that has mattered every time.

> **(b) needs strictly less than sweep #10 was chasing.** Its "partial" verdict
> is a *stronger* result than our requirement.

## 4. The tool that does apply, and the one missing input

Sweep #10 item 1 — **Ferber–Jain–Luh–Samotij**, *J. Lond. Math. Soc.* **103**
(2021) 1334–1362 (Halász over `𝔽_p`), Thm 1.4:

    ρ_{𝔽_p}(a) ≤ 1/p + C·R_k(a)/(2^{2k} n^{2k} M^{1/2}) + e^{−M}

where `R_k(a) = #{±a_{i_1} ± … ± a_{i_{2k}} = 0}` is the **signed additive
energy of the atom multiset**. The `1/p` is exactly our annealed `4^κ/p^ω`
normalisation; the second term is the whole risk.

So `δ_N ≤ o(1)` follows from FJLS **provided**:

> **THE MISSING INPUT.** Averaged over pairs `(c,c')` with `Σc_i = Σc'_i` on
> `μ_h`, the signed additive energy `R_k(ρ)` of the atom vector
> `ρ = (rep(c), rep(c'))` is near its random value.

Sweep #10 already records that *unconditioned* subgroup atoms are fine —
`E⁺(μ_s)` is near-annealed at `s ∼ √p` (Murphy–Rudnev–Shkredov–Shteinikov,
*J. Théor. Nombres Bordeaux* **31** (2019); Heath-Brown–Konyagin, *Q. J. Math.*
**51** (2000)). **The only new question is whether conditioning on the
square-sum constraint inflates it** — and round 16 measured that it does not
(`δ_N^struct ∈ [−0.019, +0.014]`, `δ_N^cond ≤ 0` at 10/10).

## 5. Status

| claim | status |
|---|---|
| sweep #11 B `[NOT FOUND]` blocks `δ_N` | **NO** — harder problem (two *signed* forms) |
| sweep #10's target implies `δ_N` | **YES**, and it is strictly stronger than needed |
| unconditioned subgroup atoms have near-random `R_k` | **[FACT-L]** MRSS, HBK |
| conditioned atoms likewise | **[MEASURED]** rounds 15–16; **[OPEN]** as a theorem — lit: [lit_sweep18_conditioned_R_k.md](lit_sweep18_conditioned_R_k.md) (**[NOT FOUND]** published lemma; closest = KSSZ modular-root energy for *intervals*; route = Fourier + subgroup exp sums) |

**Net**: `δ_N` reduces to one conditioned additive-energy estimate, with the
Halász machinery already packaged and the unconditioned case already published.
That is a much smaller gap than the corpus's two `[NOT FOUND]`s suggested, and
it is the first time the fold programme's remaining obstruction has been a
*single citable lemma* rather than a missing theory.

## 6. The precise question for an external sweep

> Let `p` be prime, `μ_h ⊂ 𝔽_p^*` a subgroup of 2-power order `h ∼ √p`, and
> `r : μ_h → 𝔽_p` a fixed choice of square-root representatives. For `κ ≥ 3`,
> average over pairs `(c, c') ∈ μ_h^κ × μ_h^κ` subject to `Σc_i = Σc'_i`.
> Is the signed additive energy
> `R_k(ρ) = #{±ρ_{i_1} ± … ± ρ_{i_{2k}} = 0}` of the `2κ` atoms
> `ρ = (r(c_1),…,r(c_κ), r(c'_1),…,r(c'_κ))` bounded, on average, by its
> value for unconstrained `(c,c')` up to `poly` factors?

Equivalently: **does conditioning subgroup elements on a fixed sum of squares
inflate the additive energy of their square roots?** Adjacent literature to
check: averaged/on-average Littlewood–Offord (average rather than max over
coefficient vectors); additive energy of subgroups under a power-sum
constraint; anything post-2024 in the Shkredov / Konyagin / Shparlinski /
Vyugin / Murphy–Rudnev line; and whether FJLS has a stated averaged corollary.
