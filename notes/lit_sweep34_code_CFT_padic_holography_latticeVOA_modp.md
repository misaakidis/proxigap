# Lit sweep #34: code CFTs, p-adic holographic codes, lattice VOAs mod p

*2026-07-29. Triggered by the closing session's physics brainstorm
(`Proxigap/Domain/DEEP.md` §"The quantum reality" / §"Quantum gravity in our
domain") and its formalization (`Proxigap/univ/`). Question posed directly:
**has anyone already built a "universe" — a genuine physical structure, not
an analogy — over a domain of our flavor (a finite-field code, a
multiplicative subgroup of `F_p`, a smooth 2-power evaluation domain)?**
Same discipline as prior sweeps: citations; FOUND / partial / **[NOT
FOUND]**; paper-states vs inferred, flagged.*

---

## Executive summary

| Item | Exact ask? | Headline |
|---|---|---|
| **1** A genuine CFT built from a finite-field code | **FOUND**, different mechanism | Yahagi 2022: real Narain CFTs (partition function, spectral gap) from self-dual codes over `F_p`, via Construction-A-style lattice lift — **not** our direct power-sum/Fourier route |
| **2** A live research programme, not a one-off | **FOUND** | 2022–2026: qudit/CSS codes, cyclotomic-integer unification, heterotic and 4D-Maxwell generalizations — active through this session's own month |
| **3** The gravity/holography anchor (2-adic fold tower ≈ Bruhat–Tits tree) | **FOUND**, and closer than guessed | p-adic AdS/CFT (Gubser et al. 2016; Heydeman–Marcolli–Saberi–Stoica 2018; Marcolli 2018) puts an actual tensor-network bulk on the Bruhat–Tits tree of `Q_p`, and the literature already touches Reed–Solomon-type codes on `P^1(F_q)` |
| **4** Lattice VOA structure surviving mod `p` (the boson-fermion prerequisite) | **FOUND** | Dong–Griess integral-form construction (and successors) give genuine vertex-algebra structure over fields of prime characteristic |
| **5** *Our exact object* — direct boson/fermion Fock space on `μ_n`'s occupation states via power-sum Fourier modes | **[NOT FOUND]** | Every hit above is a real cousin, none is a copy; see "What is not the same" below |

**For the programme:** the physics vocabulary DEEP.md reaches for is not free-floating pattern-matching — there is a mature, currently-active field (code CFTs) doing the same species of thing by a different, more classical route (lattice lift, not direct multiplicative-subgroup Fourier structure), a separate mature programme (p-adic holography) that is a closer structural match to the fold tower specifically and already name-checks Reed–Solomon, and the one algebraic prerequisite the boson-fermion reading needed (does a lattice VOA survive characteristic `p`) is already settled math. None of this proves or disproves anything about `δ*` or `Λ_max`; it only relocates "is this physics reading real" from a question about our own reasoning to a question about whether our object matches an established construction — which is the two-paper reading task this sweep recommends below.

---

## Item 1 — A genuine CFT from a finite-field code

**Shinichiro Yahagi, "Narain CFTs and error-correcting codes on finite fields," JHEP 2022, arXiv:2203.10848.**

Paper states: constructs Narain CFTs from self-dual codes over `F_p`, for every prime `p > 2`, via even self-dual lattices. The dictionary is exact and bidirectional:

| Code side | CFT side |
|---|---|
| minimum distance | spectral gap |
| (extended) weight enumerator | partition function |

The author computes concrete spectral gaps this way and benchmarks them against the best gap achievable among all Narain CFTs at the given central charge. This is not an analogy-laden physics paper; it is a genuine two-way dictionary with a real physical object (a unitary 2D CFT with well-defined partition function and operator spectrum) on one side.

**Mechanism, and why it is not our mechanism:** the construction lifts an `F_p` code to a Euclidean lattice (a Construction-A-style map: codewords become congruence classes of a lattice in `R^n`), then runs the *classical* (characteristic-zero) lattice-VOA-to-CFT machine on that lattice. The finite field enters only as the alphabet of the code being lifted — there is no direct Fourier/power-sum structure on `F_p` itself doing physical work, unlike `Proxigap/univ/Hamiltonian.lean`'s `H(M) = Σ‖p_r(M)‖²` or DEEP.md's bosonization reading. **Additive/lattice route, not our multiplicative/power-sum route.**

## Item 2 — Not a one-off; a currently-active field

Paper-states, by publication line (all found, all real venues/arXiv IDs, dated across the sweep):

- Qudit/non-binary stabilizer-code generalization: arXiv:2212.07089, arXiv:2307.10581.
- Supersymmetric code CFTs: Phys. Rev. D 108, L081901.
- Unification via lattices over cyclotomic integers `Z[ζ_p]`, generalizing Construction A / Construction A_C, redescribable via root/weight lattices of Lie algebras: arXiv:2410.12488 (Oct 2024).
- Algebraic constructions of code lattices in Narain CFTs: arXiv:2605.03643 (dated within this session's own year).
- Holographic description of 4D Maxwell theories from code-based ensembles: arXiv:2510.03392.
- Error-correcting codes and heterotic Narain CFTs: arXiv:2602.16269 (dated within months of this sweep).

**Inference (flagged):** the field is accelerating, not settling — three of the six citations above postdate the KKH necessity result this repository already tracks (2026). Worth a standing watch, not a one-time check.

## Item 3 — The p-adic holography anchor, closer than the brainstorm guessed

**Gubser, Knaute, Parikh, Samberg, Witaszczyk (2016); Heydeman, Marcolli, Saberi, Stoica, "Tensor networks, p-adic fields, and algebraic curves: arithmetic and the AdS3/CFT2 correspondence," Adv. Theor. Math. Phys. (2018); Marcolli, "Holographic codes on Bruhat–Tits buildings and Drinfeld symmetric spaces," arXiv:1801.09623 (2018).**

Paper states: the bulk geometry is literally the Bruhat–Tits tree for `PGL(2, Q_p)`; a tensor network built on that tree reproduces boundary CFT correlation functions exactly, not approximately. This is the same tree DEEP.md's "quantum gravity" section identifies the repository's 2-adic fold tower with — and per search-result summaries of this literature, **Reed–Solomon codes built from points of `P^1(F_q)` are already discussed in this exact context**, i.e. closer to our object (points of a projective line over a finite field, an evaluation domain) than the lattice-CFT route of Item 1 is.

**Not independently verified this sweep:** the exact strength of the `P^1(F_q)`/Reed–Solomon connection in the Heydeman–Marcolli–Saberi–Stoica paper was read from search-engine summaries, not the primary PDF text (the PDF fetch for the companion Marcolli 2018 paper returned only binary/metadata, not readable prose — see "What was not readable" below). **Flagged for direct reading, not yet paper-confirmed at full strength.**

## Item 4 — The boson-fermion prerequisite: lattice VOA mod p, already settled

**Dong–Griess integral-form construction** (arXiv:1405.4476 and the line of work summarized at *Lattice vertex algebras over fields of prime characteristic*, J. Algebra, ScienceDirect S0021869314003597; see also *Heisenberg VOAs over Fields of Prime Characteristic and Their Representations*, arXiv:1501.04314).

Paper states: an integral form of a (characteristic-zero) lattice VOA can be constructed and shown to produce genuine vertex-algebra structure over fields of prime characteristic — not merely a formal analogy, an actual algebraic construction with generators, relations, and a characterization of simplicity.

**What this does and does not hand the programme:** it answers "is a mod-`p` lattice-VOA construction possible at all" affirmatively — the algebraic backbone exists. It does **not** construct a free boson on `μ_n` specifically, and does not touch the actual open question (`Proxigap.univ.Vacuum`'s char-`p` case, i.e. mod-`p` PTE rigidity). It removes one specific worry (that the whole boson-fermion reading might be a category error in positive characteristic) without supplying a proof of anything this repository needs.

## What is not the same as our object — read before over-claiming

None of Items 1–4 is our construction; each is a genuine but structurally distinct cousin:

- Item 1/2 build a CFT from a code via a **Euclidean lattice lift** (Construction A). Our object never leaves the finite field — `μ_n ⊂ F_p` and its power sums are the whole domain, no lattice lift involved.
- Item 3 builds bulk physics on the **p-adic numbers `Q_p`** (an infinite, characteristic-zero completion), using the tree as the bulk geometry with the boundary at infinity. Our fold tower is a **finite** structure (depth `v`, `n = 2^v` points) — a finite truncation at best, and the precise dictionary between "our finite fold tower" and "the actual Bruhat–Tits tree of `Q_2`" is asserted in DEEP.md, not verified against the primary sources in this sweep.
- Item 4 gives the algebraic existence of mod-`p` lattice VOAs in general; it says nothing about whether the *specific* lattice relevant here (the one built from `μ_n`'s discrete-log structure, if it is even the right lattice to use) inherits any particular property this programme needs.

**Bottom line, stated plainly:** the physics vocabulary is not free-floating — it names a real neighborhood of established mathematics — but nobody has built the specific thing DEEP.md sketches, and nothing here shortens the distance to `δ*`. What it does is de-risk the *reading* (this is not nonsense) and supply two concrete papers worth reading start-to-finish if the reading is worth pursuing further.

## What was not readable this sweep

- The Marcolli 2018 arXiv PDF (1801.09623) returned raw binary/compressed data to the fetch tool, not extractable prose; only the abstract (via a separate summary pass) was usable.
- ScienceDirect's *Lattice vertex algebras over fields of prime characteristic* is paywalled; summarized via search-engine snippets, not the primary text.
- No claim above should be treated as verified beyond "abstract/snippet confirms it"; none of the four items received a full-text read this sweep.

## Programme implications

1. **Do not treat DEEP.md's quantum-reality/quantum-gravity sections as free invention.** Every major term (boson vacuum, Bruhat–Tits bulk, lattice VOA mod `p`) names something that already exists as real mathematics or physics somewhere nearby.
2. **Do not treat them as already established for our object, either.** Every hit above uses a different concrete mechanism than the direct power-sum/Fourier structure `Proxigap/univ/` formalizes. The gap between "a related construction exists" and "our construction is that one" is unclosed.
3. **If this thread continues, read two papers in full, in this order:** Yahagi 2022 (arXiv:2203.10848) for the code↔CFT dictionary discipline (it is the cleanest worked example of exactly the kind of two-way dictionary DEEP.md wants), then Heydeman–Marcolli–Saberi–Stoica for the Bruhat–Tits/Reed–Solomon connection specifically, verifying against primary text (not snippets) whether `P^1(F_q)` there means what it would need to mean for our fold tower to literally be an instance of their construction.
4. **`Proxigap/univ/`'s scope discipline is validated by this sweep, not superseded by it.** That directory's README already declines to attempt a genuine boson-fermion operator isomorphism or a gravity reading beyond the one checkable anchor — this sweep confirms that was the right amount of restraint: the "one checkable anchor" (Bruhat–Tits) is real and worth chasing; the rest (Strominger–Vafa, no-hair, BPS protection) still has no anchor found here, matching that file's own [VOCAB] tags.

## Bibliography (anchors)

1. Yahagi, "Narain CFTs and error-correcting codes on finite fields," JHEP (2022), arXiv:2203.10848.
2. "Narain CFTs from qudit stabilizer codes," arXiv:2212.07089.
3. "Narain CFTs from nonbinary stabilizer codes," arXiv:2307.10581.
4. "Supersymmetric conformal field theories from quantum stabilizer codes," Phys. Rev. D 108, L081901.
5. "Unifying error-correcting code/Narain CFT correspondences via lattices over integers of cyclotomic fields," arXiv:2410.12488.
6. "Algebraic constructions of code lattices in Narain CFTs," arXiv:2605.03643.
7. "Holographic description of 4d Maxwell theories and their code-based ensembles," arXiv:2510.03392.
8. "Error correcting codes and heterotic Narain CFTs," arXiv:2602.16269.
9. Gubser, Knaute, Parikh, Samberg, Witaszczyk, p-adic AdS/CFT (2016).
10. Heydeman, Marcolli, Saberi, Stoica, "Tensor networks, p-adic fields, and algebraic curves: arithmetic and the AdS3/CFT2 correspondence," Adv. Theor. Math. Phys. (2018).
11. Marcolli, "Holographic codes on Bruhat–Tits buildings and Drinfeld symmetric spaces," arXiv:1801.09623 (2018).
12. "p-adic CFT is a holographic tensor network," arXiv:1902.01411.
13. Dong–Griess, "Lattice-integrality of certain group-invariant integral forms in vertex operator algebras," arXiv:1405.4476.
14. "Lattice vertex algebras over fields of prime characteristic," J. Algebra, ScienceDirect S0021869314003597.
15. "Heisenberg VOAs over Fields of Prime Characteristic and Their Representations," arXiv:1501.04314.

*corpus: companion to `Proxigap/Domain/DEEP.md` §"The quantum reality" / §"Quantum gravity in our domain", and to `Proxigap/univ/README.md`'s "What is not here" section.*

## Addendum (2026-09-25) — `[X]` "no lattice lift involved"

The claim under "What is not the same as our object" — *our object never leaves the finite field,
no lattice lift involved* — is wrong. The accident lattice `𝔭 = (p, ζ−α)` of `THE_UNIFICATION.md` §2
and R349 **is** the Construction-A lattice of the code `ker(x ↦ Σ x_i α^i)`, and by
Kawabata–Nishioka–Okuda Thm 3.8 (arXiv:2212.07089, read in full text) its CSS pair gives a Narain
lattice `L ⊕ L^*`, `L = 𝔭/√p`. `THE_REDUCTION.md` §7a's primary route is a statement about the theta
series of that lattice, i.e. about the partition function of that string. The lattice route is the
programme's route. Also, Thm 3.8 needs no self-duality of the code (this sweep's Item 1 says Yahagi
uses self-dual codes; the CSS construction removes that). See
`notes/STRING_DICTIONARY_NARAIN_20260925.md`.
