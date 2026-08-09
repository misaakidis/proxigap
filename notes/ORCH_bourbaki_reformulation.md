# A Bourbaki treatment: the box as a split étale algebra, Λ_max as a generator count,
# and why the fold dévissage cannot terminate

*My own work. Script: `experiments/orch_devissage_check.py`. Written in the idiom deliberately:
no crystal, no vacuum, no physics. Definitions, propositions, and the price.*

## 0. Method

Bourbaki's method is not austerity, it is three moves in order: **(i)** find the species of
structure the object belongs to; **(ii)** eliminate everything inessential by a quotient or a
change of category; **(iii)** dévisser — filter the object and reduce to the associated graded.
The theorem is then supposed to be easy. Applied here, (i) and (ii) succeed and produce a
genuinely new formulation; (iii) **fails, and its failure is a theorem** worth more than the
success.

## 1. Elimination of the box

The standing difficulty of this program, in every formulation it has had, is that the band is
**linear** while the configuration set is a **box** — `{0,1}^n` cut to weight `m` — which is not
a module. Bourbaki does not tolerate a set that is not the points of a structure. So:

> **Definition.** `R_{n,m} := F_p[x_1,…,x_n] / (x_j² − x_j , Σ_j x_j − m)`.

`R_{n,m}` is a finite `F_p`-algebra; since `x² − x` splits over `F_p`, it is **split étale**:
`R_{n,m} ≅ F_p^{C(n,m)}`, one factor per configuration. The box is now a scheme, and the
constraint "0/1" has become the statement that the scheme is étale over `F_p`. Nothing was
approximated; the box was *eliminated as a combinatorial object* and re-introduced as an algebra.

The band is the morphism `φ : P := F_p[y_1,…,y_q] → R_{n,m}`, `y_k ↦ σ_k := Σ_j x_j ζ^{kj}`.
Write `S_{n,m} := im φ`. Then `Λ(z) = dim_{F_p}(R ⊗_P κ(z))` and `Λ_max = max_z Λ(z)`.

## 2. Proposition A — Λ_max is a generator count, and this is the first formulation that reaches
## the max without a sum

A subalgebra of `F_p^N` is reduced, finite, and has every residue field equal to `F_p`, hence is
itself `≅ F_p^s`; the corresponding partition of the `N` factors is exactly the partition into
fibres of `σ`. Therefore

> `S_{n,m} ≅ F_p^s` with `s = |im σ|`, and as an `S`-module `R_{n,m} ≅ ⊕_{z ∈ im σ} F_p^{Λ(z)}`.

> **Proposition A.** `Λ_max = μ_{S}(R_{n,m})`, the minimal number of generators of `R_{n,m}` as a
> module over its own band subalgebra. (Immediate from the splitting; it is also the `dim = 0`
> case of Forster–Swan, `μ = max_𝔭 μ_𝔭`.)

As an identity this is a tautology. **Its content is what it changes about the burden of proof.**
`THE_RESIDUE.md` §5 records the standing defect of every bound the program has produced: *"any
such bound reaches a max only via `max ≤ (Σ_z c_z²)^{1/2}`."* Every route so far controls `Λ_max`
by controlling a sum and paying the `ℓ²`-vs-`ℓ^∞` loss.

> **A generating set is not a sum. To prove `Λ_max ≤ r` in this formulation one exhibits `r`
> elements `g_1,…,g_r ∈ R` with `R = Σ_i S·g_i` — a single global object that bounds every fibre
> simultaneously.** Concretely: every function on weight-`m` configurations must be written
> `Σ_i P_i(σ_1,…,σ_q)·g_i`.

This is, so far as the residue's exclusion list goes, the **first candidate route that is not
structurally disqualified by the `ℓ²` defect**. It is not thereby a proof; see §5.

## 3. Proposition B — the fold dévissage

For `k` even, `σ_k` factors through the fold `π : {0,1}^n → {0,1,2}^{n/2}`,
`(πc)_j = c_j + c_{j+n/2}`, because `ζ^{k j}` and `ζ^{k(j+n/2)}` agree when `2 | k`. Splitting the
band into even and odd indices and summing over fold values:

> **Proposition B.** `Λ_max(n, q) ≤ Λ'_max(n/2, ⌊q/2⌋) · Φ_max`, where `Λ'_max` is the same
> quantity for the folded object and `Φ_max` is the largest fibre of the **odd** syndromes on a
> single fold fibre.

Verified at `(n,m,p,q) = (32,6,97,2)`: `Λ_max = 160`, `Λ'_max = 432`, `Φ_max = 4`,
and `160 ≤ 1728` with slack `10.8×`. The odd syndrome is doing real work — it cuts the fold fibre
from `64` to `4`, a factor of exactly `16`.

## 4. Theorem C — the box is a fixed point of the dévissage

This is the part that matters, and it is negative.

Fix a fold value `u`. Where `u_j = 1` exactly one of the antipodal pair `{j, j+n/2}` is occupied,
a free binary choice; where `u_j ∈ {0,2}` the pair is determined. So the fold fibre is a cube of
dimension `t = #{j : u_j = 1}`. Writing `s_j = ±1` for the choice, for `k` odd

  `σ_k(c) = const(u) + Σ_{j : u_j = 1} s_j ζ^{kj}`,

since `ζ^{k(j+n/2)} = −ζ^{kj}` for odd `k`. Hence:

> **Theorem C.** `Φ_max` is the maximal fibre of an `F_p`-**linear** map restricted to the cube
> `{±1}^t`. That is an instance of the *same species of structure* the dévissage started from:
> linear forms against a box.

> **Corollary (no-dévissage).** The fold filtration does not simplify the problem. Each step
> exchanges one (linear forms, box) instance for a smaller one **times another instance of the
> same species**. The box is a **fixed point** of the dévissage, so no finite iteration eliminates
> it, and the associated graded is not a simpler category than the original.

This is an *absence with reason*, and it is stated in Bourbaki's own idiom rather than
anecdotally. It explains structurally what the program has met repeatedly and recorded
empirically: that self-similarity/descent attacks keep reproducing the original difficulty, and
that the banked description **"a sporadic is a short lattice point inside a box"** is not one
observation among many but the *invariant of the whole tower*.

It also predicts the shape of every failure: any technique that would work must act on the pair
(linear map, `{±1}`-cube) directly. Techniques that only exploit the tower are excluded **a
priori**, not after a measurement.

## 5. The price, stated plainly

**BIT-GAIN 0.0000.** No bound on `Λ_max` is proved here, nothing about `δ*` follows, and
Proposition B is checked at exactly one cell.

Where Proposition A's route dies, as far as I can see it:

- The certificate is a generating set for `R` (dimension `C(n,m)`) over `S` (dimension `≤ p^q`).
  At the prize `q = 4096` and `|F| < 2^256`, so the ambient linear algebra is of size `p^q`, i.e.
  **beyond astronomical**. The route is finite and non-constructive-in-practice.
- Producing generators is an effective-Nullstellensatz-flavoured problem, and the known degree
  bounds (Kollár/Brownawell shape) are exponential in the number of variables — `n = 2^20` here.
  Fatal in the same way the program's other constructive routes are fatal.
- Proposition A is an equality, so it cannot be *lossy*; but it also cannot be *cheap*. It
  relocates the difficulty from an analytic estimate to a constructive one. That is a relocation,
  not an escape — the honest verdict recorded elsewhere for R300/R305.

What survives, and is worth banking:

1. **The `ℓ²` defect is not intrinsic to the problem, only to the routes tried.** Proposition A
   exhibits a formulation in which `Λ_max` is primary. §5's exclusion should therefore be read as
   a statement about *analytic* routes, not about the object.
2. **Theorem C excludes an entire family in advance** — every attack whose leverage is the fold
   tower — with a proof rather than a measurement.

## 6. What Bourbaki would delete

For completeness, since the method is as much subtraction as addition: the crystal, the vacuum,
the observer, the physics dictionary, and every archimedean quantity (angles, norms, the sliver,
`16√π`). None of them appear above, and none of them was needed. `F_p` has no inner product and
no order; every route that silently used one is, in this idiom, a category error rather than a
failed estimate.
