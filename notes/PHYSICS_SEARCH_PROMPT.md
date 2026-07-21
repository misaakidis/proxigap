# Prompt: what the physics of constrained lattice systems might still have for us

*2026-07-21. Written after testing the most obvious physics-suggested hypothesis (devil's
staircase / partial commensurability) and finding it **negative**. Includes the scoping that makes
this a real question rather than a category error.*

***Executed** as lit sweep #33: [`lit_sweep33_PHYSICS_SEARCH_PROMPT.md`](lit_sweep33_PHYSICS_SEARCH_PROMPT.md). Verdict: local exact-count tech FOUND; global Fourier / config-vs-random **[NOT FOUND]**; subextensive entropy examples exist but via CLS packing, not transferable to (R★).*

---

## 0. The honest framing, first (read before using the prompt)

**Physical experiments cannot bear on our open question.** Our object has no Hamiltonian, no
dynamics, no temperature in the physical sense. The correspondence to a lattice Bose gas is exact
at the level of the **partition function** (Matsubara–Matsuda, PTP 16, 569, 1956) and nowhere
else. The open question — *are the accidental configurations rare?* — is a statement about a
specific arithmetic object (`μ_{2^v} ⊆ 𝔽_p^×`). Helium does not know about `μ_n`.

**What physics can supply is phenomenology we have not thought to look for**: known behaviours of
constrained lattice systems that have *combinatorial* content, which we can then test
arithmetically. One such test has already been run and failed (§1), which is what makes the
question worth asking properly rather than loosely.

## 1. Already tested and NEGATIVE — do not re-suggest

Commensurate–incommensurate systems (Frenkel–Kontorova, Aubry) show a **devil's staircase**:
structure at *many* commensurabilities, not one. We use only `d₀`. So: do the accidental
configurations carry *partial* coset structure at smaller `d | n`?

**[MEASURED, negative]** `n=32, m=6, w=2, p=193`, max fibre (64 members at `z=0`), mean number of
full `μ_d`-cosets contained versus the random expectation over all `m`-subsets:

| `d` | observed | random expectation | ratio |
|---|---|---|---|
| 2 | 0.500 | 0.484 | **1.03** |
| 4 | 0.000 | 0.003 | 0.00 |
| 8 | 0.000 | 0.000 | — |

**No enrichment at any sub-scale.** The accidents are structureless not only at `d₀` but at every
smaller commensurability. This is another confirmation of the counting-generic diagnosis, now at
sub-scales, and it closes the devil's-staircase idea.

---

## Copy from here — prompt for a physics-literature research agent

**Context.** We study a purely combinatorial object that is *exactly* a hard-core lattice Bose gas
in the Matsubara–Matsuda sense. Lattice sites: the `n = 2^v` points of a cyclic group. A
configuration: an `m`-subset (hard-core occupation, fixed particle number). Constraint: the first
`w` "momentum modes" of the occupation (its lowest `w` Fourier coefficients, over a finite field)
are pinned to prescribed values. We count configurations satisfying the constraint, and we want
the **maximum over constraint values** — a ground-state degeneracy at worst-case external field.

The count splits exactly into:
- a **forced** part: configurations built from full cosets of a subgroup, which satisfy the
  constraints automatically by a symmetry (they are invisible to the pinned modes);
- an **accidental** part: configurations satisfying the constraints for no structural reason.

The forced part is completely classified. **The open question is whether the accidental part is
small.** Everything we measure says it behaves exactly like a random model.

**What we are looking for — phenomena with combinatorial content:**

1. **Exact ground-state counting for constrained lattice models.** Ice-type models (Lieb's exact
   residual entropy for square ice; Pauling's estimate; six- and eight-vertex models), dimer
   models (Kasteleyn), spin ice, and other systems with *extensive ground-state degeneracy that has
   been counted exactly*. We want: what *techniques* produce exact counts of constrained
   configurations, and do any survive when the constraints are **global** rather than local?
   *(Critical: our constraints provably do not localise — every nonzero linear combination of them
   is supported on almost the whole lattice. So transfer-matrix and Bethe-ansatz methods, which
   need locality, may be structurally excluded. We want to know whether anything in this
   literature handles genuinely global constraints.)*

2. **Systems where a "forced + accidental" decomposition of the ground-state manifold has been
   made quantitative.** Not the qualitative statement that some ground states are symmetry-related
   — we have that — but any case where the number of *non-symmetry-related* ground states was
   bounded, and by what argument.

3. **Frustration and residual entropy at fixed particle number.** Our count is at fixed `m` (fixed
   filling). Are there results on ground-state degeneracy at fixed filling for hard-core lattice
   bosons, especially where the degeneracy is *sub-extensive* (polynomial rather than exponential
   in system size)? Sub-extensive residual entropy is exactly our target and is unusual in physics.

4. **Numerical/experimental evidence on whether such degeneracies are ever anomalously large.**
   QMC or ultracold-atom studies of hard-core bosons in optical lattices at commensurate fillings:
   is there any reported case where the number of constraint-satisfying configurations exceeds the
   random-model prediction by more than a bounded factor, and if so what caused it?

**Explicitly NOT wanted:**
- Anything requiring a Hamiltonian, dynamics, response functions, or temperature — our object has
  none of these.
- The devil's staircase / partial commensurability at multiple `d` — **already tested and
  negative** (see §1 above).
- Roton softening, two-fluid phenomenology, Landau criteria, supersolid transitions as *framing* —
  we have these and they are consistent; we need *counting techniques*, not more vocabulary.
- Superfluid helium-4 experiments per se. They measure a real fluid; our object is a counting
  problem.

**Output requested.** For each item: the best matching results with full citations; whether the
technique handles **global** (non-local) constraints; and an explicit "not found" where that is the
answer. Please distinguish "this paper states X" from "I infer X", and prefer an honest not-found
over a loose match.
