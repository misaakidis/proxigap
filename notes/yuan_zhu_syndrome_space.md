# Yuan–Zhu (arXiv 2605.07595v2): proximity gaps WITHOUT list decoding — Correction 20

*2026-07-21. Read at source, pp. 1–4. **Chen Yuan & Ruiqi Zhu, "A Syndrome-Space Approach to
Proximity Gaps and Correlated Agreement for Random Linear Codes and Random Reed–Solomon Codes"**
(10 Jul 2026). Wrong quantifier for us (random codes), and the method needs randomness we lack —
**but it refutes the strategic justification our entire campaign has been resting on.***

---

## 1. What they prove

They establish proximity gaps and correlated agreement for **random linear codes** (random
parity-check model) and **random Reed–Solomon codes**, up to `ρ < 1 − R − ε` for `q = Θ(n)` —
essentially capacity — and, crucially:

> **"without relying on list decoding as the main engine of the proof."**

Their explicit motivating question: *"does one actually need the list-decoding theory of a code in
order to prove a proximity gap for that code?"* For random linear codes, **the answer is no.**

**The method:** translate proximity into a statement about **syndromes**; encode a bad line /
affine space / curve as a **low-weight witness matrix**; apply a **rank-reduction argument** to
force that witness to have high rank; then rule it out — by a union bound over the random
parity-check matrix (random linear), or, since the RS parity-check matrix is structured and the
union bound is unavailable, by the **local-profile theorem** of [LMS25], which holds *with high
probability over the evaluation set*.

## 2. Correction 20: "attacking `Λ_max` is forced" is about the RADIUS, not the METHOD

`HANDOFF_2026-07-21.md` §1 and `THE_RESIDUE.md` §0 both state, citing BCIKS TR25-169 Thm 1.9
(*proximity gaps stop at the list-decoding radius*):

> *"attacking `Λ_max` is forced, not chosen. The campaign is LIST-side."*

**That is too strong.** Thm 1.9 says list-decodability must be **true** at the radius where gaps
hold. It does **not** say list-decodability must be **proved** first, or used as the engine.
Yuan–Zhu demonstrate exactly that separation: gaps proved directly, with list-decodability true
but unused.

> **Consequence: the MCA challenge is attackable directly, without first proving (R★).** Our
> campaign dismissed that on a justification that does not hold. MCA is one of the two grand
> challenges, so this reopens roughly half the prize as a separate target.

This is the second time today a *stale scope* error surfaced — a claim whose justification was
weaker than the use made of it.

## 3. Why their specific method does not transfer

| their setting | ours |
|---|---|
| random linear code (random parity-check matrix) | **fixed, highly structured** Vandermonde on `μ_n` |
| random RS code (**random evaluation set**) | **the specific set `μ_{2^v}`** |
| final step: union bound over randomness, or local-profile **w.h.p. over evaluation sets** | **no randomness available** |

The rank-reduction step is the deterministic half and is the part worth examining. Applied to us
it gives: `L` fibre elements are `L` **0/1 points in an `(n−w)`-dimensional affine space**
`{x : Ax = z}`, so `L ≤ 2^{n−w}` — **weaker than our own determinism bound `2^{n−d₀}`**
(`d₀ > w`). Their gain comes entirely from the randomness in the last step, which is exactly what
we do not have. **[DERIV]**

So: methodologically important, technically inapplicable — the same shape as
Brakensiek–Gopi–Makam (right phenomenon, wrong quantifier), and our object is again in the
excluded locus.

## 4. What is worth taking

1. **MCA as a live, separate target.** Their framing — *prove the gap directly in syndrome space,
   via a low-weight witness and a rank argument* — is a route to MCA that does not require (R★).
   Our corpus has a substantial MCA ladder (B1–B10) and real Lean coverage (`LineDecoding.lean`)
   that has been sitting idle while everything went LIST-side.
2. **Rank reduction as a candidate sixth source of inequality.** It is not interpolation, degree,
   positivity, external relation, or determinism. Against the filter
   (`HANDOFF` §3b): it is not equidistribution-routed ✓; its `γ`-dependence is untested; and
   whether it can beat Johnson at `B=4` for a *fixed* evaluation set is exactly the open question.
   **Worth testing, and cheap to test.**
3. **Their closing hope is our problem, stated by them:** *"we hope that the syndrome-space
   viewpoint developed here will be useful more broadly for studying local geometric properties of
   codes beyond the regimes currently accessible through list decoding."* We are the specific-set
   case they do not treat.

## 5. Net

- **[VERIFIED at source]** proximity gaps and CA to near-capacity for **random** linear and RS
  codes, **without list decoding as the engine**; method = syndrome space + low-weight witness +
  rank reduction + (union bound | local profile w.h.p.).
- **[Correction 20]** our "attacking `Λ_max` is forced" justification confuses *radius* with
  *method*. **MCA is attackable directly and was dismissed on a bad argument.**
- **[DERIV]** their rank-reduction step, applied to us, gives `2^{n−w}` — weaker than our own
  determinism bound; the gain is from randomness we lack.
- **Rank reduction is a candidate sixth source of inequality**, untested against the filter.
