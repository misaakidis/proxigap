# Positioning sweep: where the physics layer's claims actually sit in the literature

Commissioned 2026-08-01 during a physicist's-eye review, to test the three most
physics-facing claims in the layer against prior art *before* ranking them. The result
was asymmetric, and the asymmetry is the lesson: **the claim I had rated highest turned
out to be prior art from 2014, and the one I had rated as a mere gift to someone else's
programme turned out to be the only apparent novelty — with a one-line general theorem
sitting under it that nobody seems to have written down.**

Sweep it before you rank it. `[VOCAB]` **A citation is not an audit** (R108): everything
below is *located*, not verified, except where explicitly marked as checked by us.

**BIT-GAIN ON `harith`: ZERO.**

---

## 1. CO-ISOMETRIC FUNDAMENTAL TIME EVOLUTION IS INDEPENDENTLY PUBLISHED, IN A PRL

This is the strongest positioning result and it goes the *good* way.

* **Cotler & Jensen, "Isometric evolution in de Sitter quantum gravity," PRL 131, 211601
  (2023)**, arXiv:2302.06603. From JT gravity and minisuperspace Einstein gravity with
  `Λ > 0`, derived non-perturbatively via sums over baby-universe topologies, they obtain
  an evolution operator `V` with

  ```text
        V† V = 1        but        V V† = a PROJECTOR, not the identity
  ```

  and propose it as the **fundamental** evolution law — explicitly not a reduced or
  open-system description.
* **Cotler & Strominger, "The Universe as a Quantum Encoder,"** arXiv:2201.11658 (2022) —
  the antecedent hypothesis that time evolution is always *isometric but not necessarily
  unitary*, motivated by entanglement production from cosmological expansion. Covered in
  *Quanta* (Sept 2022); reception reported as mixed.

**Our structure is theirs, checked by us.** The normalised fold `S = T/√2` satisfies
`S*S = P_even` and `SS* = 1`, so `S*` is their `V`:

```text
        (S*)† (S*) = S S*  = 1          ✓ isometry
        (S*) (S*)† = S* S  = P_even     ✓ a projector, not 1
```

Identical pattern, reached from an unrelated direction. And **neither paper uses
"co-isometry," "Wold decomposition," "unilateral shift," or Cuntz/Toeplitz language**,
despite the matching structure — so the exchange is two-way: they supply physical
motivation this layer lacks, we supply the operator-theoretic classification theirs
lacks.

**Ancestor with the same two-times shape.** Misra, Prigogine & Courbage, *PNAS* 1979: a
non-unitary `Λ` intertwining a reversible K-flow with a genuinely dissipative Markov
semigroup, claimed as the *fundamental* microscopic origin of irreversibility; later
reformulated through Sz.-Nagy–Foiaş dilation theory. So the "there are two clocks, one
reversible and one not" resolution offered for the note's §6 collision is not a novelty —
it has a 1979 precedent and a literature.

**Empirical cousin.** Lax–Phillips resonance theory (Horwitz, Strauss; e.g.
arXiv:1407.6445) gives unstable-particle decay a fundamental shift-semigroup law and
**matches it against observed decay** — the only case located where one-sided-shift
dynamics touches data.

*Fence:* this is a match of **operator pattern only**. It is not evidence that the fold
is de Sitter evolution and must never be quoted as such.

*Searched and not found:* any paper using "co-isometry" in the strict operator sense
together with a fundamentality claim; any paper invoking Wold decomposition by name for
fundamental rather than effective dynamics; any physics proposal built on Cuntz/Toeplitz
dynamics. **Flagged for follow-up and not read:** Hardy, arXiv:2603.12076, whose abstract
mentions "natural coisometries."

---

## 2. THE RANK OBSTRUCTION APPEARS NOVEL — AND GENERALISES IN ONE LINE

A targeted full-text search of Barandes, arXiv:2302.10778, for the string `rank` returns
**zero matches**. His definition of indivisibility is purely a positivity/stochasticity
condition: no genuine intermediate stochastic matrix satisfies Chapman–Kolmogorov.

The surrounding field is entirely positivity- or distinguishability-based:

| witness | source |
|---|---|
| CP-divisibility violation / Choi negativity | Rivas, Huelga, Plenio, *PRL* 105, 050403 (2010) |
| trace-distance non-monotonicity (information backflow) | Breuer, Laine, Piilo, *PRL* 103, 210401 (2009) |
| entanglement negativity | Kołodyński, Rana, Streltsov, *PRA* 101, 020303(R) (2020) |
| process-tensor Markov monogamy | Milz et al., arXiv:2108.11533 |
| quasiprobability negativity (Leggett–Garg corner) | Solinas & Gherardini, *PRA* 111, 052217 (2025) |

No rank-based witness was located anywhere. **The general statement is trivial and
apparently unwritten.** Since `rank(XY) ≤ min(rank X, rank Y)`, a divisible factorisation

```text
        Γ(t₂←t₀) = Γ(t₂←t₁) Γ(t₁←t₀)      forces      rank Γ(t₂←t₀) ≤ rank Γ(t₁←t₀)
```

so **any rank increase along the two-time family witnesses indivisibility** — basis
independent, positivity-free, and cheaper to check than any negativity criterion. Our
`(Ŝ T)³` instance (rank 1 at `Γ(1←0)`, rank `n` at `Γ(3←0)`) is one witness of it.

*Fence:* the **theorem** is certain — one line of linear algebra. The **novelty** rests
on a single scan and needs a proper priority check before any publication claim.

---

## 3. THE CHAR-`p` SEPARATION IS PRIOR ART. SCOPE IT DOWN.

I had rated "interference does not need the Born square; only *probability* needs an
ordered field" as the sharpest thing here for a physics audience. It is prior art, from
2014, published.

* **Hanson, Ortiz, Sabry & Tai, "Discrete Quantum Theories," *J. Phys. A* 47 (2014)
  115305**, arXiv:1305.3292. An inner product satisfying conjugate symmetry (A) and
  sesquilinearity (B) but **not** positive-definiteness (C) still recovers unitary
  operators "and thus much of the relevant structure of Hilbert spaces," while "the
  failure of condition C plays havoc with the traditional notions of ordered
  probabilities" — C failing in *every* finite field because addition wraps around.
  That is exactly the separation, stated in the right order-theoretic terms.
* **Schumacher & Westmoreland, modal quantum theory**, arXiv:1010.2929 (2010): keeps
  superposition, interference, entangled states, no-cloning, and exclusion of local
  hidden variables — but has **no inner product at all**, so loses *more* than we do
  (also probabilities, orthogonal bases, unitary evolution, mixed states, the dagger).
  Follow-ups: arXiv:1010.5452, arXiv:1204.0701, arXiv:2304.13561, arXiv:2310.04397;
  third-party Willcock & Sabry arXiv:1102.3587.
* **Chang, Lewis, Minic & Takeuchi, Galois-field QM**, arXiv:1205.4800 (2012): their
  "probability" degenerates to possible/impossible, and **CHSH stays at the classical
  bound 2** — "quantum-ness does not necessarily require violation of the CHSH bound."
  A useful external precedent that a *no-Bell* model can still be non-classical, which
  is directly relevant to this layer's no-entanglement results.
* Distinct and *not* relevant to the order question: Vourdas's "Galois quantum systems"
  (*J. Phys. A* 40 (2007) R285), where only phase space is over `GF(p^ℓ)` and amplitudes
  stay complex.

**What remains ours is not the separation but the attained equality:**
`|supp| · |supp 𝓕| = n` exactly, field-agnostic, with no inequality and no limit anywhere
in the proof (`Domain/SelfDual.lean`). No source located states the Donoho–Stark bound
*attained* over an arbitrary field.

---

## 4. The one route to a measurement, and its honest state

`R70` already banks the Vladimirov/hierarchical-Laplacian spectrum with eigenvalues
`p^{α(1−γ)}` (Kozyrev's wavelet identification, sourced verbatim). Relaxation kinetics
follow from a banked spectrum, so this is cheap.

* Avetisov, Bikulov, Kozyrev, Osipov, *J. Phys. A* 35(2) 177 (2002), cond-mat/0106506;
  Avetisov, Bikulov, Osipov, *J. Phys. A* 36(15) 4239 (2003), cond-mat/0210447 — the
  p-adic (Vladimirov) master equation yields **stretched-exponential (KWW), power-law,
  and logarithmic** decay as special cases: the three empirically known relaxation laws
  from one formalism.
* Bikulov & Zubarev, *Physica A* (2021), arXiv:2006.09867 — targets the Frauenfelder-group
  CO-myoglobin rebinding data, claiming a fit across 60–300 K and `10⁻⁷–10² s`.
* The underlying measurement: Austin, Beece, Eisenstein, Frauenfelder, Gunsalus,
  *Biochemistry* 14(24) 5355 (1975) — CO/O₂ rebinding to myoglobin, 40–350 K,
  nonexponential at 40–160 K, fit to the **power law** `N(t) = (1+t/t₀)^{−n}`.
* Avetisov & Bikulov, "Are proteins ultrametric?", arXiv:0804.4551.

**The critical caveat, and it is ours to exploit rather than to inherit:** the scan found
**no quantitative fit statistic** in this literature — no `χ²`, no parameter-count
comparison against a classical multi-well model. The claims located are qualitative
("complete description," "surprisingly accurate"). So the p-adic model's advantage over a
classical landscape is *not* established. Since our tower fixes `n = 2^v` and the
multiplicities, it makes a **parameter-constrained** prediction rather than a free fit —
which is exactly the discriminating test the existing literature is missing. That is a
better contribution than another fit.

*Confirmed absent from this corpus before this sweep:* Avetisov, Bikulov, protein
conformational dynamics, stretched exponential, anomalous diffusion, subdiffusion,
relaxation kinetics.

### One kill worth re-examining, not reversed here

The corpus killed Derrida GREM as "decorative (R3)". But **Parisi ultrametricity is now a
theorem** — Panchenko, *Annals of Mathematics* 177 (2013) 383, arXiv:1112.1003; with
Talagrand, *Annals of Mathematics* 163 (2006) 221 for the free-energy formula. The kill
rested on the replica method's non-rigour at a time when that was still the situation.
Re-checking it is a separate task and **a citation alone must not reverse a kill.**

---

## What the sweep says about method

The two ratings I got wrong were wrong in *opposite* directions, and both were rated
before any search. Sweep first, rank second. This is the same failure mode the handoff
note's §8 documents four instances of, appearing in a new place: not overreach about what
a theorem *says*, but overreach about what a theorem is *worth*.
