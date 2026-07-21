# The block-product encoding, pursued: where it leads, and the meta-lesson

*2026-07-21. Follow-up to `block_product_encoding.md`. `Y_0` is characterised exactly, `B` is
pinned to `4–10` across the whole open window at deployed sizes, and the two openings are worked.
**Outcome: the encoding relocates the difficulty without reducing it** — and the reason is
general enough to be worth stating as a rule.*

---

## 1. `Y_0`, characterised

**[VERIFIED 5/5]** (`(d₀,w,p) = (4,2,97), (4,2,193), (8,4,193), (8,5,241), (16,8,353)`): the `d₀`
moment vectors `v_a = (a, a², …, a^w)`, `a ∈ μ_{d₀}`, admit **exactly one `0/1` relation** — the
all-ones relation `Σ_{a∈μ_{d₀}} v_a = 0`, which is core-invisibility.

> `Y_0 ≅ {0,1}^{d₀}` with `∅` and the full set identified — the Hamming cube embedded by the
> moment map, injectively except for that single forced identification.

So `Y_0` is **maximally dissociated given the one forced relation**: as spread as a set of subset
sums can be. Which is, restated, the counting-generic property at block level.

## 2. `B` is genuinely small

`B = 1/(2γ)` across the open window `γ ∈ (1/log n, 1/8)`:

| `n` | at `γ = 1/8` | at `γ = 1/log₂ n` |
|---|---|---|
| `2^10` | `B = 4` | `B = 5` |
| `2^16` | `B = 4` | `B = 8` |
| `2^20` | `B = 4` | `B = 10` |

**The entire open window is `B ∈ {4,…,10}` at deployed sizes.** Not merely `O(1)`
asymptotically — a small explicit constant. The summand *sets*, by contrast, have size
`2^{d₀}−1 = 2^{n/B}−1`, astronomically large.

So the residue is: **a 4-to-10-fold sumset representation problem with astronomically large,
explicitly described summands.**

## 3. Both openings worked — and both return to the start

**Opening 1 (`B = 2`) does not exist in our window.** `B = 2` means `γ ∈ [1/4, 1/2)`, far above
`1/8`. The smallest relevant case is `B = 4`, at the window's *easy* upper edge. So the
"checkable two-set intersection" I proposed is outside the problem.

**Opening 2 (`Y_0`'s structure) closes the loop.** Lifting the sumset back through the
bijection: `Σ_j D_{g^j}(y^{(j)}) = z` with `y^{(j)} ∈ Y_0` says exactly *"choose a block-free
`M` with `Σ_{a∈M} v_a = z`"* — the original count. The sumset view is the original problem in
different notation, because the reformulation is a **bijection**.

Two further routes from here were checked and land on closed ground:

- **Relation-space view.** The collisions are the `0/±1` vectors in the `(1−γ)n`-dimensional
  relation space of `{v_a : a ∈ μ_n}`. That is the **geometry-of-numbers** formulation, already
  closed: the lattice is unimodular on `(1−γ)n` free coordinates, the bound `3^{(1−γ)n}` is
  attained (`THE_RESIDUE.md` §5).
- **Additive-combinatorial view.** Bounding the representation function of a `B`-fold restricted
  sumset — exactly what lit sweep #30 Target D recorded `[NOT FOUND]`.

## 4. The meta-lesson, which is the real output

The corpus now holds **nine exact reformulations** of the same quantity — (R1)–(R8) in
`THE_RESIDUE.md` plus the block-product form — and **not one inequality**.

> **Reformulations relocate difficulty; they do not bound.** Every encoding we construct is a
> bijection, so the count is invariant by construction. A bound requires an *inequality*, and an
> inequality has to come from somewhere: interpolation (Guruswami–Sudan — capped at Johnson),
> degree/root-counting (Stepanov/Weil — capped at `m=4` by dimension), positivity (Delsarte LP —
> capped at `γ ≳ 1/8`, and `ε = poly` proved equivalent to the residue), or an external algebraic
> relation (the Parvaresh–Vardy `f_i = f^{h^i}` — definitionally absent from RS).
>
> **All four sources are exhausted.** That, and not the absence of a good encoding, is why the
> problem is open.

This corrects the framing of `target_A_is_not_enough.md` §3, which said the missing input is "an
encoding". The encoding was constructible — it took an afternoon — and it changed nothing.
**The missing input is an inequality, and there is no unexhausted source for one.**

## 5. Status

- `Y_0` characterised **[VERIFIED]**; `B ∈ {4,…,10}` across the window at deployed sizes.
- The block-product form is **exact, low-variable, and inert** — a better *statement*, not a
  better *position*.
- The honest summary of the campaign's endpoint: nine equivalent statements, eleven excluded tool
  classes, four exhausted sources of inequality, and one open count that matches its own random
  model everywhere it has been measured.
