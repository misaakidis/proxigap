# Consequences of lit sweep #33 (physics of constrained lattice counting)

*2026-07-21. Two outcomes. **(a)** The prediction held and is now source-confirmed: locality is a
*stated* hypothesis of the entire exact-count toolkit, so our non-localisation theorem excludes a
**named** external body of technique rather than merely being awkward. **(b)** One finding cuts
*against* our own diagnosis and deserves more weight than the rest of the sweep — the physics
track record on "accidental degeneracy" is that it usually turns out to be hidden symmetry.*

---

## 1. The prediction held, and is now a source-confirmed exclusion

I predicted the sweep would return *"transfer matrix and Bethe ansatz need locality, so no."* It
did, and better than inferred:

> **Crutchfield et al., Entropy 24 (2022)** *paper-states* the transfer-matrix hypothesis: TM
> succeeds only when the configuration measure **factors over contiguous blocks of finite size**
> (finite-memory Markov), and **fails** for long-range interactions that destroy that
> factorisation.

Our `nonlocalisation_theorem.md` proves every nonzero combination of our constraints is supported
on `≥ n(1−γ)` points. So:

> **Our constraints violate the stated hypothesis of ice-model, dimer, vertex-model, transfer-matrix
> and Bethe-ansatz technology as a class.** This upgrades the non-localisation theorem from "an
> explanation of why our block-local arguments waste `1/γ`" to "a structural exclusion of an entire
> named external toolkit" — the same status as GV = Johnson or MacWilliams blindness.

Exact counts found (Lieb's square ice `W=(4/3)^{3/2}`; Kasteleyn dimers; Baxter six/eight-vertex;
spin ice) — **all local**, all excluded. Global Fourier-type pins: **[NOT FOUND]**.

## 2. The finding that cuts against us — and it should be taken seriously

**Physics "accidental" is not our "accidental", and the difference is unflattering to our
diagnosis.**

| physics | ours |
|---|---|
| accidental degeneracy = a coincidence **not protected by an *apparent* symmetry** — and historically it is *repeatedly* later explained by a **hidden** symmetry, or lifted by order-by-disorder | accidental = constraint-satisfying with **no coset/symmetry reason** — and we assert there is none |

The canonical case is the Coulomb problem: the `n²` degeneracy was "accidental" until the
Runge–Lenz vector revealed `SO(4)`. The field's track record is that *accidental usually means
"symmetry not yet found."*

> **This is a genuine counterweight to the counting-generic diagnosis.** Our position is that the
> gas is structureless; the physics precedent says such claims have a poor history.

**What we have against it**, and it is not nothing: the multiplier group of sporadics measured
`{1}` (trivial); six arithmetic predictors all null; no partial commensurability at any `d | n`
(sweep §1, measured this session); `Y_0` verified maximally dissociated (exactly one `0/1`
relation); level-set structure found to be a symmetry artefact with no inverse theorem.

So we have looked for hidden symmetry along several axes and found none. **But "we looked and
found nothing" is exactly what was said about the Coulomb degeneracy before Runge–Lenz.** > **⚠ ANSWERED, largely — see `runge_lenz_answered.md`.** The Coulomb analogy fails on a specific
> structural point: there the symmetry group was *larger than apparent*; here the char-0
> classification is **provably complete** (Lean, general `(m,w)`), so the symmetry explanation is
> exhausted *before* the gas is defined. And reduction mod `p` **cannot enlarge** the symmetry
> group — dilation and complement exist in both characteristics, Galois does not preserve the
> constraint set `{1..w}`, and `Aut(𝔽_p)` is trivial. Specialisation produces *coincidences*, not
> symmetries, and a coincidence without a group **is** an accident. Measured signature:
> **1046/1046** accidents are simple, Galois-isolated zeros with no tower structure, and the
> multiplier group is trivial. **Residual gap:** a *fibre-intrinsic* bijection not induced by a
> domain map is not excluded — and the fold `M ↔ (M²,d)` proves such objects exist here. That is
> the honest, narrowed form of the caution.

## 3. The sub-extensive examples are on the wrong side

Sub-extensive residual entropy does occur — `∝ N^{2/3}` (Haag-Fank–Mielke, arXiv:2604.19703,
flat-band bosons on the line graph of the 3D cubic lattice) and `∝ L²` in volume `L³` (field-tuned
frustrated Ising). But the mechanism in every case is **local packing geometry**: non-overlapping
compact localised states (CLS), or dimensional reduction to independent 1D choices.

> Packing non-overlapping localised states is structurally **our condensate** (disjoint
> `μ_{d₀}`-cosets), not our gas. The physics examples of countable sub-extensive degeneracy are
> all on the side we have already classified.

Polynomial degeneracy under **global** pins at fixed filling: **[NOT FOUND]** — and the sweep's
inference is that this is unusual in physics precisely because exact methods deliver either
extensive ice-rule entropy or CLS-packing entropy, never global-pin counting.

## 4. Item 4's absence is structural, not a near miss

No QMC or cold-atom work compares *configuration counts against a random-model prediction*; they
report phases, stiffness, structure factors. The sweep's reading — which I accept — is that this
comparison is **a diagnostic native to our programme**, not a standard observable. Its absence is
expected and carries no information either way.

## 5. Net

- **[Confirmed at source]** locality is a *stated* hypothesis of the exact-count toolkit
  (Crutchfield et al.), so `nonlocalisation_theorem.md` now **excludes a named external toolkit**
  as a class — upgraded in status alongside GV = Johnson and MacWilliams blindness.
- **[Caution, and the sweep's most valuable output]** physics "accidental degeneracy" has
  repeatedly turned out to be **hidden symmetry** (Coulomb → Runge–Lenz → `SO(4)`). Our
  counting-generic diagnosis is an inference from failed searches, and that inference has a known
  failure mode. Our counter-evidence (trivial multiplier group, six null predictors, no
  sub-scale commensurability, maximal dissociation) is real but is of exactly the kind that
  historically preceded a discovered symmetry.
- Sub-extensive entropy examples exist but arise from **CLS packing** — condensate-side, not gas.
- No transferable exact-count engine. The physics correspondence's remaining value is the
  Matsubara–Matsuda identity (banked) and vocabulary discipline.
