# `[X]` The boundary order is `(2D)` — already in the repo, and the layer I was proving is already a theorem

*2026-09-17. A scope correction, found by searching before continuing. No new mathematics survives
here except §4. **Two of today's last three results are below the frontier.***

---

## 1. The boundary is `(2D)`, and my collapse is a **seventh** re-derivation

`THE_CORNER_LAYER_20260917` derived `S_1 = C + w^{h/2}D` with `C` section-free, and called the
residue "the boundary order". That decomposition is **canonical in the repo**:

> `SAFETY.md:564` — **`e₃(S) = w^{g}·( C + Ψ(d) )`**, `C` = the middle-band wrap carry.
> *Canonical:* R638, R675. ***Re-derivations (six):*** R586, R593, R607/R608, R637, R639, R654, R673.

`SAFETY.md:622` gives `Ψ(d) = σ₃(d) + e₁d² + e₂d` — my `D` — and `:638` gives `v(Ψ(d)) ≥ v(d)+1`
("**Ψ strictly deepens**") with an explicit gain formula. My `C = Σ_{w≠w'}x^{w+2w'} = f³ + σ₃(f)` is
`e₃(W) + e₁(W)e₂(W)` by Newton in characteristic 2 — the same object in the same vocabulary.

**So today's collapse is the seventh re-derivation of a banked identity.** R639's own commit message
already says *"third derivation of B170/B172's terminal system"*. The corpus has been recording this
pattern for a year.

## 2. The parametric route is refuted, by the corpus's own stated criterion

`corpus/LOG.md:4646` — `Q.orbit_count_of_L_32` was called *"the single most informative number in
this whole plan"*, with the criterion attached in advance:

> *small and wall-pair-or-decimation ⟹ the induction closes `(2D)`; **growing ⟹ `(2D)` has no
> parametric proof**.*

**Measured: `|L_32| = 656` in 16 affine orbits, eleven neither a wall pair nor a decimation, and the
orbit count grows `1, 4, 16`.** Both halves fail. `M.two_digit_binding_2D` now reads **census, not
theorem**.

And the corner at `j = 3` **is** that locus: `A_3^V ≡ 0` in `𝔽_2[x]/(x^h−1)` is exactly
`L_h = \{V : e_3(V) = 0\}`. So `THE_CORNER`'s `j=3` stratum is `L_h`, measured at 4 elements (`h=8`)
and growing as `4^{k−3}` orbits.

## 3. The decisive fact: `(K1)` at `j = 3` is **already a theorem**

> **Safety(3) is proved** on every regular `p^a`-gon — O026 §§77–79, `THE_GEOMETRIC_PROOF.md`,
> `THE_BAND_THEOREM.md`. `corpus/APPROACH.md:117`, `SYNTHESIS_SESSION_O026_88_102:122`.

The open layers are **`j ≥ 4`** — `Q.safety_j`: *"Is safety(`j`) true for `j ≥ 4`?"*, whose `buys`
field reads *"the whole safety half of the prize, not just rung 3."*

> ### So `THE_PERIODIC_CORNER_PROVED` and `THE_CORNER_LAYER` prove, on a sub-family, a layer that is already a theorem in full generality. Both are **below the frontier**.

## 4. What survives

- **`THE_CORNER_20260917` is unaffected.** Its reduction — `e_j(U) = 0 ⟹ A_j^V ≡ 0 \bmod 2`, off-corner
  is free, and the chain-ring reading — is stated and proved **for every `j`**. Only the `j = 3`
  *specialisation* was redundant.
- **And it points where to go**: the measured corner at `h = 16` sits at **`j ∈ \{3,4\}`**. With
  `j = 3` a theorem, **`j = 4` is where the live corner is.** That is where the machinery of
  `ns1003ez`/`ns1003fa` should be aimed — at `j = 4` the leading binomial is `\binom{m}{2}`, which is
  *not* automatically even, so the odd-binomial argument may fire there where it could not at `j=3`.
- **One small addition that is not a re-derivation**: the boundary is `𝔽_2`-**linear**. With
  `Φ(g) := R_0^2 g + σ_3(g)` (linear, since `σ_3` is a ring automorphism) one has `D = Φ(R_1)` and
  `C = Φ(R_0)`, so at `\mathrm{ord}_w(C) = h/2` the question is whether `C' := C/w^{h/2}` lies in
  `\mathrm{im}\,Φ` modulo `w^{h/2}` — a **rank** question, not an enumeration over sections.
  Verified `C' ∉ \mathrm{im}\,Φ` at all three boundary families (`|\mathrm{im}\,Φ| = 4, 8, 4` of `2^3`).

## 5. The lesson, again

Today produced: one real refutation (`(RSC)`), one genuinely new unconditional gate (the Klein
gate), one general reduction (the corner), **and two results below the frontier**. The two that
missed both came from continuing symbolically *without re-searching after the target moved*. The
search that caught it took one grep.

**`STATE.md`'s instruction — read `THE_BOOLEAN_CHART.md` and `corpus/views/ATLAS.md` before naming a
tool as a lane's own — is the correct response, and I did not follow it for two rounds.**

## Fence

§§1–3 are citations, verified at source. §4's linear form is checked on the three boundary families
only. Nothing here is retracted as *false*: `ns1003ez` and `ns1003fa` pass and their statements hold;
they are **redundant**, not wrong.

**The prize is not proved.**
