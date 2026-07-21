# MCA in syndrome space: the reformulation, and why the naive rank argument gives nothing

*2026-07-21. First work on the MCA challenge since Correction 20 reopened it. Translating MCA into
syndrome space gives a clean reformulation that is **genuinely a different object from `Λ_max`** —
a line-versus-sparse-set intersection question. The naive version of Yuan–Zhu's rank argument is
then worked and found **vacuous for us**, for a reason worth recording.*

---

## 1. MCA in syndrome space

A line is `u + r·u'`, `r ∈ 𝔽_p`. Its point is `δ`-close to `C` iff the coset leader weight of its
syndrome is `≤ δn`. Since `H(u + r u') = H(u) + r·H(u')`, the syndromes of the line form a **line
in syndrome space**:

```
    L  =  { s + r·s' : r ∈ 𝔽_p } ⊆ 𝔽_p^w ,      s = H(u),  s' = H(u') .
```

Writing `S_δ = { syndromes whose coset leader weight is ≤ δn } ⊆ 𝔽_p^w`:

> **The bad challenges are exactly `{ r : s + r s' ∈ S_δ }`, so**
> ```
>       ε_mca   ≈   max over lines of   |L ∩ S_δ| / p .
> ```
> **MCA = bound the intersection of a line with the low-weight-syndrome set.**

Two things make this worth having:

- **It is a different object from `Λ_max`.** `Λ_max` is the max *fibre* of the syndrome map;
  `|L ∩ S_δ|` is how often a *line* meets a sparse set. Neither is a restatement of the other.
- **`S_δ` has small density in our regime.** `|S_δ|/p^w = Pr_u[d(u,C) ≤ δn]` — precisely
  Diamond–Gruen's ball-coverage quantity — and at constant `ρ` it is
  `≈ 2^{nH(δ) − γn log₂p}`, small exactly when `γ > H(δ)/log₂p`. **That is the same saturation
  boundary as the LIST side** (`window_boundary_corrected.md`), which is a good consistency check:
  both challenges have the same field-limited floor.

So MCA asks: **can a line meet `S_δ` much more often than a random line would?**

## 2. The naive rank argument, worked — and it is vacuous

Yuan–Zhu's engine: bad challenges give low-weight witnesses whose syndromes span few dimensions;
force the witness matrix to high rank; rule that out. Transcribed:

1. Bad `r_1,…,r_L` give `e_i` with `wt(e_i) ≤ δn` and `H(e_i) = s + r_i s'`.
2. Those syndromes lie in `span{s,s'}`, of dimension `≤ 2`, so `rank(HE^⊤) ≤ 2`.
3. Hence `dim( C ∩ rowspace(E) ) ≥ rank(E) − 2`, since `C = ker H`.
4. `dim C = k = ρn`, so `rank(E) ≤ ρn + 2`.
5. *If* the `e_i` were independent, `L = rank(E) ≤ ρn + 2` — which at `p ≫ n` would give
   `ε_mca ≤ (ρn+2)/p ≈ 2^{−12}` at deployed parameters, i.e. **MCA proved.**

**Step 5 fails, and not marginally.** Each `e_i = (u + r_i u') − v_i` with `v_i ∈ C`, so **every
`e_i` lies in `span{u,u'} + C`, a space of dimension `≤ ρn + 2`.** Their rank is therefore bounded
by `ρn+2` *automatically*, independently of the argument — step 4's conclusion is a tautology, and
it says nothing about `L`. **[DERIV]**

> The rank bound is free; the content would have to come from the *low-weight* structure, and
> that is precisely where Yuan–Zhu spend their randomness (union bound, or local-profile w.h.p.).
> We have none, so the argument transcribes but does not bite.

This is worth recording because the argument *looks* like it proves MCA in five lines, and the
failure is a one-line observation that is easy to miss.

## 3. What remains

The reformulation survives and is the useful output:

> **`ε_mca ≈ max_L |L ∩ S_δ| / p`**, with `S_δ` of density `≈ 2^{nH(δ)−γn log₂p}`.

Against the filter (`HANDOFF` §3b): this is not equidistribution-routed ✓; its `γ`-dependence
enters only through the density of `S_δ`, not through a block decomposition, so it does **not**
obviously inherit the `Θ(γn)` collapse that kills block-local arguments — **the first candidate
with a plausible claim on criterion 1.** Whether it beats Johnson at `B=4` is untested.

**Concrete next questions**, in order:
1. What is the structure of `S_δ`? It is the union of `|C|` Hamming balls' worth of syndromes —
   highly structured, and the structure is the code's.
2. Can a line be *tangent* to that structure — i.e. is there an algebraic reason a line could meet
   many balls? (This is the `μ_n`-specific question, and where the arithmetic must enter.)
3. Does the corpus's idle MCA ladder (B1–B10, `LineDecoding.lean`) already contain bounds on
   `|L ∩ S_δ|` under a different name? **Check before deriving anything new** — that ladder was
   built for the LIST→MCA bridge and may contain reusable pieces.

## 4. Net

- **[DERIV]** MCA in syndrome space = `max_L |L ∩ S_δ|/p`; a genuinely different object from
  `Λ_max`.
- **Consistency check passed:** `S_δ`'s density is small exactly above the same saturation
  boundary `γ > H/log₂p` that bounds the LIST side.
- **[DERIV]** the naive rank transcription is **vacuous** — `rank(E) ≤ ρn+2` holds automatically
  because every `e_i ∈ span{u,u'} + C`. The content must come from low-weight structure, which is
  where Yuan–Zhu spend randomness we lack.
- The reformulation is the **first candidate that does not obviously inherit the `Θ(γn)`
  collapse.** Worth pursuing, starting by auditing the existing MCA ladder.
