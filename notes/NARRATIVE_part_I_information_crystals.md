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

## §2 Classify — periodicity as an information-theoretic law

### Three senses of “periodic” (IT-native)

| Sense | Meaning | Tag |
|-------|---------|-----|
| **(i) Object** | `μ_n` is a cyclic group — the code’s sites have period `n` | EXACT |
| **(ii) Law** | Symmetry / transform / fold chemistry of the code recur as exact functions of `p` with period `2^k` | `[THM]` — the load-bearing periodicity |
| **(iii) Table format** | Splitting chart laid out like a periodic table | Pedagogical alias only |

Sense (ii) is why periodicity belongs in an **information theory** paper: the
*information properties* of the evaluation code — which FFT you get, which fold
tower, which circle vs NTT chemistry, which `f`-spine controls capacity-like
margins — are **periodic in the host prime**. Parameter design is not a scatterplot
of primes; it is a periodic law on residue classes.

### The splitting chart (formal name)

Rows `k` (`n=2^k`); columns = residue classes of `p` mod `2^k`.

- **Spine:** `f = ord_n(p)` constant on a cell.
- **Chemistry (fixed by cell):** NTT (`p≡1`), circle (`p≡−1`), ECFFT (interior).
- **Mass (scales margins):** `log p` — enters melting / norm rigidity, not chemistry.
- **Fingerprint `(ε,t)`:** trajectory of `f` up the tower (atlas contribution).
- **Noble columns:** deployed FRI hosts (BabyBear-class ≈ `+1`; Mersenne-31-class ≈ `−1`).
- **Exceptionals:** in-column anomalies for list/proximity — placed, not class-group explained.

**Classical prior art (cite, don’t claim):** Chebotarev = Dirichlet for this tower;
“FFT-friendly” / 2-adicity already names the noble `p≡1` column; Circle STARKs the
`p≡−1` side.

**Ours (the atlas):** turn Frobenius classes into **list / proximity / transform
chemistry** — chemistry vs mass, isotope reading (`p=17` ∼ BabyBear, same column,
different mass), exceptionals as anomalies.

*Pedagogical alias, once:* “periodic table of information crystals.” Theorems say
**splitting chart**.

### Full section draft

See `notes/NARRATIVE_information_crystal_periodicities.md` — prior art vs atlas
(chemistry/mass, fingerprint, exceptionals, isotopes, C1 per column), IT reading,
FRI/STARK payoff.

### Why IT cares

- **Channel family is periodic:** same residue class ⇒ same structural blind spots /
  fold algebra of the syndrome channel (not the same `Λ_max` number — mass still
  scales).
- **Field design = chart lookup:** choose column for chemistry, mass for security
  margin — replaces folklore “pick a big FFT-friendly prime” *for soundness chemistry*
  (FFT-friendly itself remains prior art).
- **Ensemble statements (C1) are per-column:** self-averaging is natural on a
  Dirichlet class, not over all primes mixed.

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

Fix the domain family; vary the prime host **within a chart column**.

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

## §5 How this informs FRI / STARK

Part I is not abstract coding in a vacuum: the object *is* the FRI/STARK LDE medium.

| Finding | FRI / STARK payoff |
|---------|-------------------|
| IT fence (no generic upper bound on `Λ_max`) | Explains why field/domain arithmetic — not Shannon packing alone — decides security past Johnson |
| `log₂Λ_max` as equivocation | Makes the security formula `λ = t·log₂(1/(1−δ)) − log₂Λ_max` an IT identity, not a fudge |
| **T1** norm rigidity (`log p` per fold) | Prices each FRI layer: bigger `p` buys rigidity per decimation; justifies mass in field choice |
| Melting curve / clusters past Johnson | States when MCA / proximity claims are unconditional vs C1-gated — what a STARK may assert without ensemble hypotheses |
| Frozen strip | Region where list is condensate-exact; deployed parameters often sit past it → need C1 or certificates |
| Splitting chart / periodicity | Field design: pick noble column for NTT or circle chemistry; scale `log p` for margins; avoid known exceptionals |
| Isotope reading | `p=17` toy and BabyBear share chemistry — smallest machine predicts the large host’s *kind* |
| C1 | If true: security transfers across primes in a column (annealed design); if false: must certify per prime |
| Exceptionals | Concrete blacklist / special-case for parameter linters |
| Artifacts (Diamantane / Crystalline) | Compress and prove on the same object the theorems discuss |

**One paragraph for the FRI reader:** *Deployed FRI already runs on our code crystals.
Information theory shows why generic entropy bounds cannot finish past-Johnson
soundness. We supply the arithmetic melting theory that begins to finish it, a
periodic atlas for choosing hosts, and an ensemble conjecture for when a column’s
typical prime is safe. The security ledger is then: queries buy `t·log₂(1/(1−δ))`;
equivocation spends `log₂Λ_max`; each fold spends half the domain and buys `log p`
rigidity; chemistry is periodic in `p mod 2^k`.*

---

## §6 Artifacts

- **Diamantane:** syndrome / compression face of the crystal (working register).
- **Crystalline:** prover / AIR face (working register).

They show the object is operable in software. They are not the definition of an
information crystal and not a claim of new hardware.

---

## §7 What Part I is not

- Not a discovery of RS, FRI, or FFT-friendly primes.
- Not a materials or optical computing paper.
- Not AdS/CFT, Lloyd cosmology, or QHM foundations.
- Not “we invented holographic machines” (zkVMs already implement the architecture).
- Not a new Mendeleev law for primes (columns are classical; the atlas is ours).

Part I = **IT vocabulary + arithmetic theorems** about when lattice-organized RS codes
on smooth domains remain sound under list / proximity stress — and a **periodic
parameter law** for the hosts FRI already uses.

---

## Arc checklist (Part I)

- [ ] Open with the RS/`μ_n` code and the condenser/equivocation reading  
- [ ] State the IT impossibility fence (why arithmetic is forced)  
- [ ] Grow: lattice/`μ_n` structure (G1–G4)  
- [ ] **Periodicity / classify:** three senses; splitting chart; IT motive for field design  
- [ ] Melt: T1–T5 ledger in IT gloss; clean MDS face cited only  
- [ ] Disorder: C1 + exceptionals (per column)  
- [ ] **FRI/STARK payoff section** (mandatory for IT/crypto readers)  
- [ ] Artifacts: one paragraph  
- [ ] Analogies: footnotes / remarks, tagged, never in proof trees  

---

## Close

*We take the lattice-organized code that FRI already runs on, name its information
properties in the language of channels and condensers, prove that generic information
theory cannot finish past-Johnson soundness, exhibit a periodic law for host chemistry,
and supply the arithmetic melting theory — and the ensemble conjecture — that begin to
finish the soundness problem STARKs actually face.*
