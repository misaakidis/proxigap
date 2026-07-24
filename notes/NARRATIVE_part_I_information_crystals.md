# Part I narrative — Information Crystals

*2026-07-24. Audience: information theory / coding / proof systems.
Method (SESSION §28): derive from **IT + mathematics** only. Cross-discipline enters
only as tagged analogies that describe contributions — never as theorem premises.
Status: narrative draft for Part I.*

---

## Contribution (Part I)

We study Reed–Solomon codes on smooth multiplicative domains `μ_n ⊂ F_p^×` as
**lattice-organized codes** — alias: **information crystals** (type specimen: **code
crystal**). We classify their arithmetic structure, prove worst-case list / proximity
behavior **past the Johnson radius** (melting), and pose arithmetic self-averaging over
primes (disorder). Working artifacts instantiate the object.

Novelty is in the **theorems and conjecture**, not in inventing RS or FFT domains.

---

## One breath

An evaluation code on a cyclic domain is a deterministic channel: the source is
agreement patterns with the code; the syndrome is a bounded-capacity observation.
Information theory names the capacity and equivocation boundaries and proves that
generic entropy tools cannot upper-bound worst-case list size. The interior is
arithmetic. We grow the domain crystal, classify its Galois chemistry, prove where
the condenser melts, and ask how that melting behaves over primes.

---

## §0 Setup — IT object first

### The code
Fix a prime field `F_p` and `n | p−1` with `n = 2^k` (or more generally smooth). Let
`μ_n = ⟨ω⟩ ⊂ F_p^×` be the unique subgroup of order `n`. The **code crystal** is the
Reed–Solomon evaluation code

\[
C = \bigl\{\, (f(x))_{x\inμ_n} :\ \deg f < ρ\,n \,\bigr\}
\subset F_p^{μ_n}.
\]

This is a standard object (FRI / STARK LDE domain). We study its **information
properties** as functions of `(p,n,ρ)` and of agreement / distance.

### IT reading (foundation)
- A putative nearby word is an **adversarial source**.
- Power-sum / syndrome maps `E_w` are a **deterministic channel**.
- Worst-case list size `Λ_max` is **equivocation** of that channel.
- LIST = seedless **lossless condensing**; MCA = seeded **extraction** (LIST ⇒ MCA).
- FRI queries = channel uses; soundness bits subtract `log₂Λ_max` bit-for-bit.

**[THM, corpus]** Min-entropy chain rules yield only the trivial lower bound
`Λ_max ≥ A`. Any nontrivial upper bound must use the **arithmetic** of `E_w` on `μ_n`,
not `(H(M), |supp Z|)` alone. That fence is why Part I is arithmetic coding theory
spoken in IT vocabulary.

### Naming
**Information crystal** = lattice domain + information properties organized by the
domain’s group action.  
**Code crystal** = the RS type specimen above.  
*Analogy (optional, not a premise):* like a physical crystal, order is carried by a
lattice; unlike a mineral claim, every theorem is about `C` and `μ_n`.

---

## §1 Grow — the domain as lattice

The multiplicative group `μ_n ≅ ℤ/nℤ` is a **one-dimensional arithmetic lattice on the
circle**. Translations are dilations `x ↦ g·x`. The FRI fold `x ↦ x²` is the 2-to-1
decimation of that lattice (field-norm face of the same map on 2-power domains).

**Structural laws (G1–G4, corpus):** dilation group, fold/norm identities, conjugacy /
`f`-spine — algebraic properties of the evaluation set, stated as theorems about
`μ_n` and Galois action, not about matter.

*Analogy (optional):* the same parent ring `ℤ[ζ_n]` admits a geometric cut-and-project
shadow (quasicrystal for `n≥8`). Siblinghood is classical algebraic number theory; it
**does not** enter any soundness proof. Cite Baake–Grimm / Washington if used for
exposition only.

---

## §2 Classify — chemistry of hosts

Not all primes are equivalent hosts for the same `n`.

- **Spine:** residue degree `f = ord_n(p)`.
- **Splitting chart** of the 2-power cyclotomic tower: rows `k` (`n=2^k`), columns =
  residue classes of `p` mod `2^k`. Same column ⇒ same transform chemistry
  (NTT-friendly `p≡1`, circle `p≡−1`, ECFFT otherwise).
- **Mass:** `log p` scales rigidity margins (see melting).
- **Noble columns:** hosts of deployed FRI fields (BabyBear-class, Mersenne-31-class).
- **Exceptionals:** measured in-column anomalies for list/proximity — classified, not
  explained by class-group folklore (NO-BRIDGE).

*Pedagogical alias only:* “periodic table of information crystals.” Formal name:
**splitting chart**. The clustering is classical (Dirichlet / Chebotarev /
FFT-friendly design); the contribution is the atlas that ties columns to **list /
proximity chemistry**, not a new clustering of primes.

---

## §3 Melt — past Johnson

### Clean face (cited, not new)
Within unique decoding / MDS erasure, enough symbols reconstruct uniquely. This is
classical coding; FRI security *within* Johnson uses that face. Physics holographic
codes (HaPPY) use the same MDS face for perfect tensors — **footnote**: shared object,
opposite regime (Appendix-B one paragraph).

### Melting (contribution)
Past the Johnson radius, worst-case list size and proximity gaps are no longer
controlled by generic IT packing. Part I proves / structures:

| Result | Content | Status (ledger) |
|--------|---------|-----------------|
| **T1** Norm rigidity | Each FRI decimation step contributes a full `log p` of rigidity | `[THM]` |
| **T2** v=1 half-threshold | Mod-`p²` separation at half the T1 threshold on the measured locus | `[THM/DERIV]` |
| **T4** Degree-stratified cluster | Unconditional proximity / MCA past Johnson in the low-degree sector | `[THM]` (high-degree gated on C1) |
| Related | Degree / fold / cluster hierarchy as the melting curve | corpus |

**IT gloss:** melting is when the RS condenser ceases to be lossless in the worst case;
`log₂Λ_max` is residual equivocation subtracted from soundness.
**Security gloss:** `λ ≈ t·log₂(1/(1−δ)) − log₂Λ_max`.

*Analogy (optional):* “melting” names loss of holographic license (few samples ⇒ whole).
Not a thermodynamic phase transition of matter; not a black-hole horizon.

---

## §4 Disorder — primes as an ensemble

Fix the domain family; vary the prime host.

- **Annealed:** average list / proximity behavior over primes in a column.
- **Quenched:** worst prime in the ensemble.
- **C1 (conjecture):** arithmetic self-averaging — quenched `Λ_max` tracks annealed;
  no glass phase of atypical hosts beyond a sparse exceptional set.
- Exceptionals: measured, discriminator known; open to prove the ensemble law.

C1 is the gate past the frozen strip: unconditional theorems freeze above melting;
deployed boxes past that strip need C1 (or per-prime certificates).

*Analogy (optional):* disordered systems / self-averaging in statistical mechanics —
vocabulary only; the conjecture is arithmetic.

---

## §5 Artifacts

- **Diamantane:** syndrome / compression face of the crystal (working register).
- **Crystalline:** prover / AIR face (working register).

They show the object is operable in software. They are not the definition of an
information crystal and not a claim of new hardware.

---

## §6 What Part I is not

- Not a discovery of RS, FRI, or FFT-friendly primes.
- Not a materials or optical computing paper.
- Not AdS/CFT, Lloyd cosmology, or QHM foundations.
- Not “we invented holographic machines” (zkVMs already implement the architecture).

Part I = **IT vocabulary + arithmetic theorems** about when lattice-organized RS codes
on smooth domains remain sound under list / proximity stress.

---

## Arc checklist (Part I)

- [ ] Open with the RS/`μ_n` code and the condenser/equivocation reading  
- [ ] State the IT impossibility fence (why arithmetic is forced)  
- [ ] Grow: lattice/`μ_n` structure (G1–G4)  
- [ ] Classify: splitting chart + `f`-spine  
- [ ] Melt: T1–T5 ledger in IT gloss; clean MDS face cited only  
- [ ] Disorder: C1 + exceptionals  
- [ ] Artifacts: one paragraph  
- [ ] Analogies: footnotes / remarks, tagged, never in proof trees  

---

## Close

*We take a standard lattice-organized code, name its information properties in the
language of channels and condensers, prove that generic information theory cannot
finish the soundness problem, and supply the arithmetic melting theory — and the
ensemble conjecture — that begins to finish it.*
