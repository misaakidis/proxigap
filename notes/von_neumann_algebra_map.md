# Von Neumann's architecture as algebra, and the crystal dictionary

*2026-07-22. Answers the question: "is there an algebraic representation of von Neumann's
architecture, and if so can we map it to crystal symmetries/categories?" Research round:
two literature agents (citations verified online) + a corpus inventory + a verification
experiment (`experiments/von_neumann_monoid.py`, all assertions pass).*

*Tags: [VERIFIED lit] = confirmed published mathematics, not ours; [EXACT] = exact
statement checkable here; [MEASURED] = computed by the experiment; [FRAMING]/[ANALOGY] =
dictionary entry, not a theorem; [NO-BRIDGE] = we looked and there is none; [GAP] =
apparently absent from the literature (candidate sequel work).*

*Scope stamp (per what_do_we_contribute.md / rethink_and_ideas.md): everything here is
sequel / Appendix-B grade FRAMING for Part II §3 (THE ANATOMY). Nothing below is a
contribution of the paper. Prior-art fence: the corpus previously contained NO
algebraic-automata or categorical treatment of the machine (grep: no Krohn–Rhodes, no
wreath, no Turing categories anywhere in notes/) — this note introduces that layer.*

*Neighbors: symmetry_class_computer.md (the physical Neumann table),
crystal_categories_to_components.md, general_crystal_theorems_G1-G4.md (G3/G4),
point_group_placement.md, air_spacetime_crystal.md, paper2_crystallic_machine_scoping.md §3.*

---

## 0. The honest answer

YES — algebraic representations of the von Neumann architecture exist, with verified
literature. But there is **no single one**: no published formalism algebraizes the whole
machine. There are four, each capturing one organ, and they compose. Mapping them onto
crystal symmetries works exactly where the machine is REVERSIBLE and fails exactly where
it is not — and that failure is itself the sharpest statement in this note (§2, §4):
**symmetry groups cannot store**. The non-invertible part of the machine must map to the
non-invertible part of crystal mathematics (fusion, partial crystal operators, physical
defect writing, decimation) — which is precisely where our own machine's two new organs
already live (§6).

## 1. The four algebraic representations [VERIFIED lit]

| formalism | what it algebraizes | EDVAC organ (canon §3 anatomy) |
|---|---|---|
| **Krohn–Rhodes** prime decomposition: every finite transformation semigroup divides an iterated wreath product of its simple-group divisors and copies of the flip-flop monoid U₃ (Krohn & Rhodes, Trans. AMS 116, 1965; Eilenberg vol. B 1976; Egri-Nagy & Nehaniv holonomy, SgpDec) | the CONTROL ⋉ MEMORY split. U₃ = {read, set, reset} **is a 1-bit memory cell as an algebraic prime**; wreath product = the cascade in which control addresses memory | M + CC as a compound |
| **Gurevich Abstract State Machines**: a state is a first-order structure (an algebra); a step fires finitely many updates f(ā):=v; the Sequential ASM Thesis is PROVED — every sequential algorithm is step-for-step an ASM (Gurevich, ACM TOCL 1, 2000) | the MUTABLE-MEMORY STEP. A location f(ā) is an addressable cell; an update IS a destructive write; the fixed rule set is the control | CA + M per step |
| **Turing categories / partial combinatory algebras** (Cockett & Hofstra, APAL 156, 2008), and **reflexive objects** D ≅ [D→D] (Scott's D∞, 1969/72) | the STORED PROGRAM. One object T with a universal application T×T ⇀ T: programs and data are elements of the same object; dispatch = one application. Kleene's K₁ (n•m ≃ φ_n(m)) is the motivating model | the stored-program principle itself |
| **Elgot iteration theories** (Bloom & Ésik 1993; Elgot 1975): a dagger f† solving f: n → n+p; flowchart schemes; and the machine-as-coalgebra unfold (Jacobs 2016) | CONTROL FLOW: branching, sequencing, the loop back edge; "run forever" = coalgebraic unfold of one endomorphism δ: S → S | CC |

Composite judgment (agent-verified): the faithful decomposition is KR (datapath) ⋉ ASM
(step) ⋉ Turing-category (stored program) ⋉ Elgot (loops), iterated coalgebraically.

Three flagged **[GAP]**s — assembled folklore with no canonical citation found: (i) a
landmark "RAM = transformation-monoid action" paper; (ii) a single paper presenting
fetch–decode–execute as one algebraic object; (iii) a published synthesis of Landauer's
principle with KR aperiodic complexity (see §2). Gap (iii) is small, well-posed, and
plausibly ours if a real prior-art pass comes up empty — sequel grade.

Historical anchor [VERIFIED lit]: von Neumann's OWN second machine is a computer on a
crystal — the 29-state cellular automaton on the ℤ² lattice (universal construction +
universal computation; *Theory of Self-Reproducing Automata*, ed. Burks 1966). As
algebra: a ℤ²-equivariant continuous endomorphism of the shift space {0..28}^(ℤ²)
(Curtis–Hedlund–Lyndon). Founding pedigree for Part II's intro, same shelf as BFLS
"holographic proofs" = the original name for PCPs.

## 2. The group/idempotent dichotomy — why a symmetry group cannot compute

**[EXACT, textbook]** A finite monoid is a group iff its only idempotent is the identity.
A memory write w satisfies w∘w = w (writing v twice = once): a non-identity idempotent.
Therefore **any machine with writable memory has a transformation monoid that is not a
group**. The monoid splits into the group of units (register shuffles, XOR, reversible
Toffoli/Fredkin logic — the KR group layers) and the aperiodic idempotent part (write,
clear, latch — the U₃ layers). Reversible computing = restriction to the group of units.
Landauer's kT·ln2 lands exactly on the non-identity idempotents (the non-injective maps);
the group part dissipates nothing. [The Landauer↔KR stitching as one theorem: GAP.]

**[MEASURED]** `experiments/von_neumann_monoid.py` Part 1, toy LOAD/STORE/XOR/INC machine
on 8 states: full machine monoid |M| = 1116, group of units = 4, idempotents = 125; every
LOAD/STORE generator idempotent; the flip-flop U₃ realized on the mem0 bit by
`mem0 := mem1`; dropping the writes collapses the machine to a group (|M_rev| = 4). All
assertions pass.

Pun guard (mandatory): von Neumann ALGEBRAS / von Neumann REGULAR rings are unrelated to
the von Neumann ARCHITECTURE — same person, disjoint mathematics. The one honest shared
atom is the idempotent e² = e: projections in operator algebras, writes in machines, and
the trivial-irrep projector (1/|G|)Σ_R R in ℂ[P] behind Nye's count are all "settable
states" — an echo worth one clause, never a theorem. Do not cite operator algebras for
the machine.

## 3. The dictionary: machine algebra ↔ crystal algebra

Collision guard: "defect" is reserved (Amendment 4) for the exceptional collision; below,
physical lattice imperfections are always "physical defects (dislocations/domains)".

| machine side | crystal side | status |
|---|---|---|
| memory array + addressing: the address space acting on itself (regular action of an abelian translation group; DRAM row/column = ℤ_m × ℤ_n) | translation lattice T; in OUR crystals the dilation group μ_n ≅ ℤ/n [THM audited, G3] | the group iso is [EXACT]; the reading "addressing = translations" is [FRAMING] |
| reversible ALU/control ops = group of units | point group P; ours: C_n at f=1, dihedral D_n at the f=2 circle twist (point_group_placement.md) | [FRAMING] with exact group theory inside |
| whole machine = control acting on memory: KR wreath cascade | space group = extension 1 → T → G → P → 1, classified by H²(P,T) (Hiller, Amer. Math. Monthly 93, 1986; Bieberbach I–III); symmorphic ⇔ split | structural rhyme, [ANALOGY]. Honest difference: wreath products are strictly bigger than semidirect products; KR cascades ≠ space-group extensions as mathematics |
| fetch–execute composite: one point operation ∘ one program-counter increment | **nonsymmorphic screw axis** {R\|τ}: rotation ∘ fractional translation; g^f = pure translation (the pitch) | [ANALOGY]; but on our domain it instantiates exactly — next row |
| the machine cycle on OUR domain: g = (translate by 1) ∘ Frob in ℤ_n ⋊ ⟨p⟩, order n·f | g^f = pure translation with **pitch (p^f−1)/(p−1) mod n** (truncated norm exponent). f=1 (deployed, FFT-friendly): degenerate, pure translation. p ≡ −1 mod n (circle, f=2): pitch 0 — a closed ROTATION, not a screw — matching the D_n dihedral upgrade | [EXACT + MEASURED] (Part 2: n=2048, p=1217 gives an order-32 screw, pitch 1056). FENCE: per G3, Galois is NOT a symmetry of the fibre problem (it breaks the window); ℤ_n ⋊ ⟨p⟩ is the Galois-twist structure of the domain, a different exact object. The machine reading stays [ANALOGY] |
| clock | the trace is a TEMPORAL LATTICE (canon; a discrete time crystal BREAKS time translation — the clock keeps it; air_spacetime_crystal.md §7). But the literature does have the right nonsymmorphic home: **space-time groups** with time-screw and time-glide operations, 13 groups in (1+1)D (Xu & Wu, PRL 120, 096401, 2018) — "fetch–execute = a time-screw" has a verified crystallographic carrier | terminology [EXACT]; the time-screw reading [ANALOGY, citable] |
| memory writes, irreversibility | where crystal mathematics is NON-invertible (agent-ranked): (1) fusion in MTCs with quantum dimension d>1 — a d>1 anyon has no ⊗-inverse; braiding = gates, Fibonacci universal (FLW, CMP 227/228, 2002); (2) Kashiwara crystal operators e_i, f_i: partial non-invertible maps — the crystal graph IS an automaton (free monoid acting partially; plactic monoid nearby); the category of crystals is monoidal, coboundary not braided, cactus group acting (Henriques & Kamnitzer, Duke 132, 2006); (3) physical defect writing: domain walls/winding numbers as bits — π₀/π₁(G/H) labels (Mermin, RMP 51, 1979), Burgers vector ∈ T itself; FeRAM, racetrack, RSFQ flux quanta (bit = one Φ₀ = h/2e, a π₁ = ℤ integer); the LABEL is group-valued, the WRITE is dissipative; (4) quasicrystal substitution/inflation semigroups | [VERIFIED lit] for each carrier; the mapping is [FRAMING]. The key negative is [EXACT]: pure symmetry groups host no proper idempotents — **a perfect crystal cannot store; storage is broken symmetry + physical defects** |
| stored program (code = data; the universal T×T ⇀ T) | — | **[NO-BRIDGE]**. We searched. No crystal-symmetry carrier for self-application exists. The closest object, the holographic bulk→boundary isometry, is an ENCODING map, not a universal application. Say so in any table we ever publish |

## 4. "Crystal categories" — the three inequivalent senses

The question "map to crystal categories?" needs the pun dissolved first. Three unrelated
objects share the word:

1. **Kashiwara crystals** — a genuine monoidal (coboundary) category; combinatorial
   skeletons of U_q(g)-modules at q→0. Shares with geometric crystallography ONLY the
   substrate "finite reflection group acting on a lattice" (Weyl groups are the
   crystallographic Coxeter groups — the same crystallographic restriction); everything
   else is etymology (Kashiwara's own freezing metaphor).
2. **Fusion/modular tensor categories** — the "space groups of topological order":
   cohomology-classifies-phases is a real parallel (H²(P,T) for space groups;
   H^{d+1}(G,U(1)) for SPTs). This is where categorical COMPUTATION genuinely lives.
3. **Geometric crystallography** — not a category; group extensions and integral
   representations. Its restriction theorem in general dimension is [VERIFIED lit]:
   order n occurs in a d-lattice's point group iff ψ(n) ≤ d (ψ = additive totient,
   summing φ over prime powers) — the exact algebraic statement of "which cyclic orders
   a crystal can host". (Kept strictly separate from the algebraic 2^k = v₂(p−1)
   condition — the retracted pun, CORRECTION_only_math_certifies.md.)

Is there a functor from the machine to any of these? **[NO-BRIDGE as literature]** — no
such functor is published. What is honestly constructible: machine → transformation
monoid → KR decomposition; its group layers land in senses 2/3 (symmetries), its
flip-flop layers land in the non-invertible carriers of §3. That composite is a
dictionary with exact endpoints and an analogical middle — same epistemic shape as the
Neumann table, and it should be presented the same way.

## 5. Holographic side-note (for the parallel crystal-properties thread)

The corpus's one VERIFIED holographic bridge stands unchanged: our RS/MDS codes construct
the perfect tensors (AME states) that tile HaPPY codes (Pastawski–Yoshida–Harlow–Preskill,
JHEP 06, 2015; Helwig AME↔MDS), used there for ERASURE within unique decoding — the
opposite regime from our list-decoding side of the melting curve (ads_cft_connection.md
fences all apply). Two additions from this round, both fenced:

- **Hyperbolic crystallography is real and citable** [VERIFIED lit]: the {5,4} tiling's
  translation group is a nonabelian Fuchsian/surface group Γ_g; Brillouin zone = Jacobian
  torus U(1)^{2g} (Maciejko & Rayan, Sci. Adv. 7, 2021; PNAS 119, 2022). If the sequel
  ever wants "the crystal whose lattice is the holographic bulk", this is the honest
  mathematical home — a crystal whose translation group is nonabelian.
- **[SUGGESTIVE, ours, unpublished]** the architecture rhyme "virtual→physical address
  translation ≅ bulk→boundary encoding isometry" (the page table as the encoding map of
  an erasure code). Appendix-grade at most; needs a prior-art pass; do not promote.

## 6. What this buys Part II §3 (the anatomy hinge)

The canon hinge is "organs i–iv are von Neumann's; organs v–vi are this paper's." The
algebra sharpens it into one sentence:

> Organs i–iv decompose along the group/idempotent split (CA and CC live in the group of
> units and its cascade; M is the idempotent/flip-flop layer, a temporal lattice); and
> the two organs von Neumann did not have are built from the two NON-invertible maps the
> crystal itself owns — the quench (hash: many-to-one) and the fold (decimation
> μ_n → μ_{n/2} = the field norm, 2-to-1, G4 [THM Lean]).

I.e. the certifying organ is precisely NOT a symmetry of the crystal — it is the
crystal's own non-invertible endomorphism, run as an instruction. The fold's
2-to-1-ness is [EXACT]; the organ sentence is [FRAMING] and should carry that tag into
any draft.

## 7. Ranked follow-ups

1. **[concrete, cheap]** Holonomy/KR decomposition of one Crystalline round's transition
   monoid via SgpDec (GAP): measure which simple groups actually appear in our machine's
   cascade. Turns §3's rhyme into a computation.
2. **[GAP-chase]** Prior-art pass on Landauer ↔ KR aperiodic complexity (§2). If truly
   absent, a short standalone observation note; if present, cite and close.
3. **[one-liner for the sequel]** "Addressing = the regular representation of the
   translation group" — exact, pretty, zero-risk.
4. **[park]** Time-screw reading of the cycle (Xu–Wu space-time groups) — one Appendix-B
   sentence, no more.

*CORRECTION (2026-07-23, per the superspace/inflation verification pass in
names_and_the_quasicrystal_sibling.md): §3's list of non-invertible crystal-side
carriers item (4) — "quasicrystal substitution/inflation semigroups" — is WRONG for
recognizable primitive aperiodic substitutions (Ammann–Beenker included): by
recognizability the inflation map is INVERTIBLE (a homeomorphism with unique deflation)
on the tiling hull [Baake & Grimm 2013]. The genuine finite-to-one behavior in the
cut-and-project context is the torus parametrization on singular strata (window
boundary), not the substitution. Item (4) is rescoped accordingly; items (1)–(3)
(fusion d>1, Kashiwara operators, physical defect writing) stand.*

*ADDENDUM (same day, after the follow-up research round — see
hologram_memory_or_processor.md): §2's Landauer↔KR [GAP] is resolved to PARTIAL/PRIOR-ART
(DeDeo 2011 has the KR reversible/irreversible layering without thermodynamics;
Ouldridge & Wolpert 2023 have the invertible ⇔ zero-entropy-production theorem with
per-step ln-collapse cost without the algebra; only the thin expository fusion is
unclaimed — cite, don't claim). §5's address-translation analogy is KILLED at the
classical level (erasure-coded storage LBA mapping is established engineering) and demoted
to at most one credited Appendix-B clause. §7 item 2 is closed accordingly; the quantum
instance of §2's dichotomy (Eastin–Knill / holographic codes) is documented there too.*

## References introduced by this note (all agent-verified unless marked)

Krohn & Rhodes, Trans. AMS 116 (1965) 450–464 · Eilenberg, *Automata, Languages and
Machines* B (1976) · Rhodes, *Applications of Automata Theory and Algebra* (2010) ·
Egri-Nagy & Nehaniv, arXiv:1508.06345 + SgpDec · Gurevich, ACM TOCL 1 (2000) 77–111 ·
Börger & Stärk (2003) · Cockett & Hofstra, APAL 156 (2008) 183–209 · Scott, LNM 274
(1972) · Bloom & Ésik (1993) · Elgot (1975) · Moggi, Inf. & Comput. 93 (1991) · Jacobs,
*Introduction to Coalgebra* (2016) · von Neumann/Burks (1966) · Fredkin & Toffoli, IJTP
21 (1982) · Landauer, IBM J. Res. Dev. 5 (1961) · Hiller, Amer. Math. Monthly 93 (1986)
765–779 · Conway–Delgado-Friedrichs–Huson–Thurston (2001) · Kashiwara, Duke 63 (1991) ·
Henriques & Kamnitzer, Duke 132 (2006) · Bump & Schilling (2017) · Etingof–Nikshych–
Ostrik, Ann. Math. 162 (2005) · Freedman–Larsen–Wang, CMP 227 & 228 (2002) · Kitaev,
Ann. Phys. 321 (2006) · Watanabe & Oshikawa, PRL 114 (2015) · Else–Bauer–Nayak, PRL 117
(2016) · Khemani et al., PRL 116 (2016) · Xu & Wu, PRL 120 (2018) · Pastawski–Yoshida–
Harlow–Preskill, JHEP 06 (2015) · Helwig, arXiv:1306.2879 · Maciejko & Rayan, Sci. Adv.
7 (2021) & PNAS 119 (2022) · Mermin, RMP 51 (1979) · Likharev & Semenov, IEEE TAS 1
(1991) · Nye (1957) · Molien (1897).
