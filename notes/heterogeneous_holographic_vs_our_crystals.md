# Heterogeneous holographic codes (2504.10386) vs our formulas and understanding

*2026-07-23, machine-algebra thread. Answers: "how does Steinberg–Fan–Eisert–Feld–Jahn–Cao
compare with our formulas and understanding?" Full text of theirs read (see
hologram_memory_or_processor.md §3); citation pass by a verification agent. Tags as
usual; the fence discipline of ads_cft_connection.md governs throughout.*

## 0. One-paragraph answer

No formula transfers in either direction — they solve quantum erasure fault tolerance,
we prove classical worst-case list-decoding soundness; same broad code family, opposite
regime (the standing fence). But the comparison yields two EXACT contact points and one
genuinely well-posed open question that touches our spine quantity f: (1) their departure
from perfect tensors is FORCED by alphabet arithmetic — qubit perfect tensors do not
exist at their sizes — which strengthens our verified "our codes ARE the perfect tensors"
bridge with a converse: MDS/perfect-tensor holography lives ONLY on the large-alphabet
(our F_p) side; (2) their non-Clifford capability is a p-adic weight-divisibility
property of evaluation codes (Ax/triorthogonality), and the cyclic-code version of that
theory (McEliece via Gauss sums/Stickelberger) is organized by exactly the ⟨p⟩-orbit
structure our f measures — same toolkit as our v=1 law, different quantity; whether f
governs transversal-T availability on μ_n domains is a clean open question, ours to ask.
Their result also constructively confirms (not just exemplifies) the §2 dichotomy of
hologram_memory_or_processor.md: universality is bought by uniting two DIFFERENT finite
protected groups with switching maps belonging to neither.

## 1. The fence first (no formula transfer)

| theirs | ours |
|---|---|
| quantum stabilizer codes, qubit alphabet | classical RS codes over F_p, alphabet p |
| ERASURE channel, unique-decoding regime; threshold 19.2% vs capacity 50% | worst-case LIST decoding PAST Johnson; melting curve, Λ_max |
| fault-tolerance thresholds (per-qubit loss rate) | proximity gaps ε_pg ≤ ε_ca ≤ ε_mca (soundness error) |
| distance scaling of one logical qubit (> √n) | worst-case list size of the whole code (Λ_max) |
| layers amplify DISTANCE (concatenation) | decimation steps amplify RIGIDITY (log p per fold, norm rigidity THM) |

Their 19.2%/50% numbers and our melting-curve constants live on different phase diagrams;
comparing them numerically would be a category error. The only shared shape is the
tower/RG structure (their layer-by-layer gate pushing, our G4 fold tower) — [ANALOGY],
one line, no more.

## 2. Exact contact 1: the alphabet-forced perfect-tensor split

Facts (verification pass, see refs): AME(4,2) does not exist; AME(7,2) does not exist;
qubit AME states exist ONLY for n ∈ {2,3,5,6}. HaPPY could be perfect-tensor-tiled
because its seed is the ⟦5,1,3⟧ tensor = AME(6,2) — the LAST qubit perfect tensor.
Steane (8 legs) and QRM (16 legs) tensors CANNOT be perfect: no AME(8,2), no AME(16,2).

Consequence [EXACT, from standard facts]: any qubit holographic code big enough to carry
Steane/QRM-style transversal structure is NECESSARILY non-MDS/non-perfect — their
heterogeneity is not merely a gate-motivated choice, it is forced by the nonexistence of
qubit perfect tensors beyond 6 legs. The MDS ⇒ perfect-tensor route (our VERIFIED
bridge: RS/MDS constructs AME for large alphabets) is available ONLY where the alphabet
grows with the leg count — i.e., on OUR side of the fence, F_p with p large.

Promotable sentence (upgrade for the Appendix-B bridge, user to adopt): "Reed–Solomon/
MDS codes construct the perfect tensors of holographic codes, and only they can: qubit
perfect tensors stop at six legs, so large-alphabet evaluation codes are the unique
source of exactly-perfect holography; qubit holographic computing (Steinberg et al.
2025) proceeds precisely by giving up perfection for transversal structure."

## 3. Exact contact 2 → grounded rhyme → open question: magic = p-adic divisibility

- Their T gate exists because of a WEIGHT-DIVISIBILITY property of the underlying
  classical evaluation codes: the ⟦15,1,3⟧ QRM construction rests on the [15,4,8]
  simplex code = SHORTENED RM(1,4) (verification pass corrected our draft's "punctured";
  punctured RM(1,4) is [15,5,7]); all nonzero simplex weights are 8, i.e. ≡ 0 mod 2³ —
  an instance of triorthogonality (Bravyi–Haah); RM weight divisibility in general is Ax's theorem; the CSS-T
  literature characterizes transversal-T CSS codes by exactly such classical conditions.
- The cyclic-code version of weight-divisibility theory is McEliece's theorem: every
  weight of a p-ary cyclic code is divisible by p^{λ−1}, where λ = the minimum number of
  nonzeros (with repetition) whose product is 1 — proven via Gauss sums, whose p-adic
  valuations Stickelberger's theorem computes as base-p digit sums. The combinatorics is
  organized by the standard "cyclotomic cosets" = p-Frobenius orbits mod n — the ⟨p⟩-orbit structure
  whose orbit sizes are what our residue degree f measures. (Collision guard respected:
  those Frobenius orbits are NOT our μ_{d₀}-cosets.)
- Our v=1 law (mod-p² separation at half threshold) is ALSO a p-adic valuation statement
  about character/norm sums on μ_n. Same toolkit — p-adic valuations of character sums
  over evaluation domains — different quantity (their: codeword weights licensing magic
  gates; ours: collision norms licensing rigidity). [GROUNDED RHYME — do not fuse.]
- The magic route exists on the large-alphabet side too: qudit (prime-dimension)
  magic-state distillation with vanishing overhead exponent from algebraic code
  constructions (Krishna–Tillich, PRL 123, 070507, 2019, arXiv:1811.08461; companion
  punctured-polar-codes paper arXiv:1811.03112 — verification pass corrected our draft's
  title/id conflation of the two) — so
  "additive branch = magic, multiplicative branch = no magic" would be FALSE; do not
  claim it. What is genuinely open and well-posed:

  **[OPEN, ours to ask]** For CSS codes built from evaluation codes on OUR domains μ_n
  ⊂ F_p^×, do the transversal-T / triorthogonality divisibility conditions depend on the
  residue degree f = ord_n(p)? …

  **→ CLOSED 2026-07-24 (`f_vs_transversal_T_probe.md`).** Vacuous in the stated model:
  `μ_n ⊂ F_p^×` ⇒ `n|p−1` ⇒ `f=1`. Measured: hydrogen `(8,17)` admits prime-qudit
  transversal non-Clifford at `f=1`. McEliece p-adic weight divisibility does not transfer
  to CSS-T criteria. Broadened cyclic/subfield version remains sequel-grade (defining sets
  / Schur–Minkowski; `f` alone insufficient).

## 4. Placement in our frames [FRAMING]

- G2 (additive vs multiplicative dichotomy): both their seeds are Boolean-cube/RM-family
  evaluations — the ADDITIVE branch in our classification; HaPPY's perfect tensors come
  from the multiplicative/MDS branch. Qubit holographic COMPUTING (their result) is an
  additive-branch phenomenon; exactly-perfect holographic MEMORY is multiplicative-branch.
  (With §3's caveat: magic is not exclusive to the additive branch.)
- The dichotomy (hologram_memory_or_processor.md §2): their construction is the
  constructive case — two seed codes, two DIFFERENT finite protected (transversal)
  groups, universality generated only by the union plus switching maps that belong to
  neither group. Eastin–Knill intact per layer; Cree et al. evaded by hypothesis
  violation. Our understanding predicted the SHAPE of any such result (protected
  substrate + non-protected passage); it did not and could not predict the construction.
- Machine anatomy: nothing changes. Their processor is still built from protection
  (organs-v/vi-like structure) plus non-protected operations; our certifying organ
  remains the non-invertible fold/query — a different machine for a different guarantee
  (their: computation survives erasure; ours: a claimed computation is certified).

## 5. What to adopt (ranked) and what not

1. Adopt the §2 converse sentence into the Appendix-B perfect-tensor bridge (small,
   exact, strengthens an already-VERIFIED item). User/orchestrator to ratify.
2. Log the §3 OPEN question (f vs transversal-T divisibility on μ_n) in the sequel
   ideas ledger — it is the one place their mathematics and our spine quantity might
   genuinely meet.
3. Do NOT import thresholds, distance scalings, or FT machinery into any soundness
   statement; the §1 fence stands.
4. Do NOT claim the additive/multiplicative magic split (§3 caveat).

## References for this note

All agent-verified this round (9 confirmed, 2 corrected — corrections applied in the
body above): Higuchi & Sudbery, Phys. Lett. A 273, 213 (2000), quant-ph/0005013 [no
AME(4,2)] · Huber–Gühne–Siewert, PRL 118, 200502 (2017), arXiv:1608.06228 [no AME(7,2)]
· Scott, PRA 69, 052330 (2004) [n ≥ 8 excluded via Rains-type shadow bounds ⇒ qubit AME
iff n ∈ {2,3,5,6}] · Pastawski–Yoshida–Harlow–Preskill, JHEP 06 (2015) 149 [HaPPY seed
= ⟦5,1,3⟧ encoding tensor = AME(6,2)] · Bravyi–Kitaev, PRA 71, 022316 (2005) [15-to-1
distillation; logical T = physical (T†)^⊗15] · Bravyi–Haah, PRA 86, 052329 (2012),
arXiv:1209.2426 [triorthogonality] · Ax, Amer. J. Math. 86, 255–261 (1964); Katz, Amer.
J. Math. 93, 485–499 (1971) [divisibility] · McEliece, "Weight congruences for p-ary
cyclic codes," Discrete Math. 3, 177–192 (1972) [p^{λ−1}; λ = min nonzeros with product
1] · Rengaswamy–Calderbank–Newman–Pfister, IEEE ISIT 2020, arXiv:2001.04887 + IEEE
JSAIT 1(2), 499–514 (2020), arXiv:1910.09333 [CSS-T]; Camps-Moreno et al.,
arXiv:2312.17518 [algebraic characterization] · Krishna–Tillich, PRL 123, 070507
(2019), arXiv:1811.08461 + arXiv:1811.03112 · Steane, PRL 77, 793 (1996) & 78, 2252
(1997); Gottesman, Caltech PhD thesis (1997) [transversal Cliffords] · Stickelberger
via Washington, *Introduction to Cyclotomic Fields*, GTM 83, §6.
