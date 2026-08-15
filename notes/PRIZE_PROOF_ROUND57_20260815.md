# THE PRIZE, RIGOROUSLY — ROUND 57: the configurations are self-stressed frameworks, and Maxwell counting explains the factor of two
**2026-08-15.** Instruction: stay in crystallography, and work over **physical properties**. The
property that governs this problem is **rigidity**, and the elementary tool for it — Maxwell's
counting rule with Calladine's correction — gives an exact law, explains the factor of two that the
corpus calls the open content of `harith_conf`, and restates the prize's question as a standard
question in rigidity theory.

> **Treat the configuration as a mechanical framework.** `s` scatterers free to slide on the ring,
> one angular degree of freedom each. The band imposes `p_r = 0` for `r = 1..w` — and **each is a
> complex equation, hence two real constraints**. Maxwell–Calladine:
>
> > `f − ss = s − C`, `f` = floppy modes, `ss` = states of self-stress, `C = 2w`.
>
> **Exact law, verified with zero failures** over every band-vanishing coset at `n = 16, 32, 64` and
> `w = 1..8`:
>
> > **`rank R = min(2w, s−1)`,  `f = max(s−2w, 1)`,  `ss = max(2w−s+1, 0)`.**
>
> **Consequence: every minimal crystal is a self-stressed framework**, with `ss = 2w − d₀ + 1 > 0` —
> always positive, because `d₀` is the least 2-power exceeding `w` and so `d₀ ≤ 2w`.

---

## 1. The rigidity matrix

Embed the sites on the unit circle, `z_j = e^{2πi·x_j/n}`, and let each slide. The constraint
`p_r = Σ_j z_j^r = 0` differentiates to

> `∂p_r/∂θ_j = i·r·z_j^r`,

so the **rigidity matrix** is `R[r,j] = i r z_j^r`, split into real and imaginary parts: `2w` rows,
`s` columns. Its kernel is the floppy modes (motions preserving the absences to first order); the
kernel of its transpose is the **states of self-stress** — linear dependencies among the constraints.

Rotation is always floppy: shifting every `θ_j` equally gives `Σ_j i r z_j^r = i r p_r = 0`. So
`f ≥ 1` and `rank ≤ s−1` for any configuration that actually satisfies the band. That single
observation is what makes the law sharp rather than an inequality.

## 2. The factor of two, explained physically

This is the round's point.

> **Singleton counts `w+1`** because it prices each vanishing coefficient as **one** constraint — it
> is a statement about a complex (or `F_p`) vector space.
>
> **Maxwell counts `2w`** because a **real configuration feels each complex constraint twice**: the
> positions are real parameters, and `p_r = 0` is two real equations.

The corpus's *"the MDS bound improved by a factor 2 for non-negative coefficients"* — the statement it
carries as `harith_conf`'s content and as an open problem — **is that doubling.** It is not really
about non-negativity; it is about the configuration being a set of *real positions*, so that each
complex reflection condition costs two degrees of freedom rather than one. R35 derived `χ = 1/2` from
the doubled Singleton bound and called the doubling unexplained; this is the explanation, and it is
the 1864 counting rule.

## 3. Why every crystal is over-braced

`d₀ ≤ 2w` always, so for the minimal crystal `s = d₀ ≤ 2w` and the law gives

> `ss = 2w − d₀ + 1 ≥ 1`.

Measured, at `n = 32`:

| `w` | `d₀` | `s = d₀` | rank | `f` | `ss` |
|---|---|---|---|---|---|
| 1 | 2 | 2 | 1 | 1 | **1** |
| 2 | 4 | 4 | 3 | 1 | **1** |
| 3 | 4 | 4 | 3 | 1 | **3** |
| 4 | 8 | 8 | 7 | 1 | **1** |
| 5 | 8 | 8 | 7 | 1 | **3** |

and larger cosets (`d > d₀`) are ordinary floppy frameworks with `ss = 0` and `f = s − 2w` exactly.

> **The minimal crystals exist *because* they are self-stressed.** They are over-constrained —
> more constraints than degrees of freedom — and an over-constrained framework can satisfy its
> constraints only if those constraints are redundant. The redundancy is the self-stress, and the
> self-stress is supplied by the centring symmetry.

## 4. And this is why counting fails

Self-stress in an over-constrained framework is a **non-generic** condition: it holds on a
positive-codimension locus in configuration space, never on a random configuration. Every solution
with `s < 2w` therefore lives on that special locus.

> A first-moment count assumes genericity and prices each constraint independently. It **cannot see a
> self-stressed configuration at all**, because self-stress is precisely the failure of the
> constraints to be independent.

That is `MILE.NO.COUNTING` — *"structure is invisible to counting"* — as a statement of mechanics
rather than of information theory, and it is the third independent derivation of it in this
investigation (R38's maximum entropy, R55's symmetry-forced absences, and now this).

## 5. The prize's question, in rigidity theory

Restated with the physical property in front:

> **Can an over-constrained framework of points on a circle be self-stressed without being
> symmetric?**

That is a standard question in the field, and the standard tool for it is the **symmetry-extended
Maxwell rule** (Fowler & Guest, 2000), which refines `f − ss = s − C` into an equation between
**characters of the symmetry group**, decomposing the floppy modes and the self-stresses by
irreducible representation. It is designed to answer exactly this: *how much of a framework's
self-stress is forced by its symmetry, and how much is accidental?*

**Registered for the next round.** It is elementary group representation theory, it is the discipline's
own tool for the discipline's own version of our question, and it has not been tried here.

## 6. Fences

The rigidity analysis is the **continuum relaxation** of the problem: it lets the sites slide freely
on the circle, whereas the actual configurations are pinned to `μ_n`. So `f` and `ss` describe the
local geometry of the real variety `{p_1 = ⋯ = p_w = 0} ⊂ (S¹)^s` at a lattice point, and the lattice
restriction is an additional constraint the count does not see. The verification is exhaustive over
band-vanishing **cosets** at `n = 16, 32, 64`, `w = 1..8` — zero failures — and cosets are the only
single-set band-vanishing configurations in characteristic zero by Theorem R-C, so that is a complete
check of the char-0 case; it says nothing about the mod-`p` sporadics of R50/R51. §2's identification
of the doubling with the real-versus-complex constraint count is an explanation of an existing
observation, not a proof of `harith_conf`. §5 is registration: Fowler–Guest is named from general
knowledge and **was not fetched or checked at source**. **The prize is not proved.**
