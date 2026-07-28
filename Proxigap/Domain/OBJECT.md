# THE OBJECT — what it is, and what it is like

*2026-07-28, orchestrator synthesis at the end of the session that reduced the
prize to one rung. Companion to `ROUTES.md` (the attack surface) and
`GENERICITY.md` (the adjudication). This note answers a different question:
not "how do we prove it" but "what is the thing we keep measuring."*

## The object

**The cyclotomic moment-curve configuration**: the set of `n = 2^20` points

    V = { (1, x, x², …, x^{k−1}) : x ∈ μ_n }  ⊂  P^{k−1}(F),   k = 2^19,

the orbit of one point of the moment curve under the diagonal action of the
cyclic group `μ_n`, over a field with `n | |F|−1`, `|F| < 2^256`. Every
statement of the prize is a statement about this configuration:

* a **codeword** is a hyperplane-evaluation pattern of `V`;
* an **agreement set** is the incidence pattern of `V` with a hyperplane
  arrangement;
* the **list challenge** is: which incidence patterns are realizable —
  equivalently (ST20/BGM, `R2.MDS128.ONE.RUNG`), does `V` have **higher-order
  genericity MDS(ℓ)**;
* the **MCA challenge** is (machine-checked, `MCA.REDUCES.TO.SHORTENED.LIST`)
  the same question on punctured sub-configurations.

Define the **genericity depth** `gd(V)` = the largest `ℓ` such that `V` is
MDS(ℓ). CORRECTED (2026-07-28, `GDCeiling.lean` — formalization caught a
conflation of two families): in the COUNT sense (list ≤ ℓ at the ST20
radius), the coset family at `m = 4096` sits at `j = 520192` with
`C(127,64) > 127` codewords, so **count-sense `gd(V) ≤ 126` is machine-checked**
(`not_isRung_128` AND `not_isRung_127`), and the prize is NOT equivalent to a
count-rung. The prize is the **BUDGET-sense** statement at the same radius:

    no ball at j = 520192 holds ε*·|F| = 2^128 codewords,

and the known family reaches `2^123.17` there — 4.83 bits short, the same
sliver as everywhere. The radius arithmetic of the rung-127 framing survives
(rung 127's radius IS grid 520192); its count conclusion does not.

## The one-sentence conjecture

> **`V` is exactly as generic as its subgroup lattice permits.**

Every obstruction to genericity ever found — the coset families, KKH, the
antipodal tails, the record family, the rung-128 refutation — is derived from
the subgroup lattice of `μ_n` (unions of cosets, defects from cosets). Every
direction not aligned with the lattice measures exactly generic: pairwise
agreement is Singleton-exact (`κ = k−1`), the syndrome fibres are crystalline
with no size-2 accidents (O1 census, exact shape), the antipodal excess sits
at hypergeometric chance to 1–3 %, the fold couples at exactly universality,
the moment law is Gaussian to kurtosis ±0.07, and the only rung-2 failure ever
observed lives at the full-group degeneracy and is *provably* unrealizable one
prime later. The conjecture `δ*_C = 520192/2^20` is this sentence made
quantitative: the lattice's best obstruction is rung 128; nothing else
obstructs at 127.

## Properties (each with its session evidence)

1. **It is a group orbit** — the maximally symmetric configuration of `n`
   points on the curve. Its symmetries act by list-size *equalities*
   (`listSize_comp_perm` etc.), so symmetry alone proves nothing beyond
   transport; the content is always in what symmetry *forces*.
2. **It is arithmetically frozen.** One structural fact, three vocabularies
   (`ETALE.FRAME.EXPLANATORY`, R7.5-bis): `μ_n` is split finite étale with
   trivial Frobenius — no Galois orbits (the char-0 rigidity mechanism
   collapses mod p), no deformations (Teichmüller bijection, zero wiggle
   room), no ramification (ULA trivially true, no vanishing cycles). The
   configuration cannot be moved, averaged, or degenerated. Every classical
   lever is welded shut; the unique surviving arithmetic invariant is the
   **height** of its vanishing-sum norms (P1's door).
3. **Its low-frequency spectrum is crystalline.** Subsets with vanishing power
   sums up to `q` are exactly unions of `d₀q`-blocks (char 0, machine-checked:
   `Crystal.lean`; min-distance form at char p: `Defect.lean`; census-exact at
   accessible scale). Equivalently: the crystal is the set of `±1`
   configurations spectrally supported off the low-frequency window — the
   kernel of the syndrome map, and the extreme ray of the Delsarte cone
   (`P2.TENSOR.CLOSED.EXTREME.RAY`).
4. **It is self-similar** — a tower of 2:1 Kummer covers, `F^{μ_n} ≅ (F²)^{⊗v}`
   with the fold as contraction (`Fold.lean`, both faces machine-checked:
   `powDescend` lifts, `foldPair` projects). Its genericity depth is monotone
   along the tower (`Descent.lean`), and its own protocol (FRI) is descent
   along this tower.
5. **Every counting functional renormalizes to the square root.** Five
   independent instances of one exact map (`J` and the chance-fold law are
   inverses; folding at Johnson lands on Singleton one level down). Purity
   explains the √; nothing measured beats it; the prize statement lives
   exactly one grid step past where √-certificates end.
6. **It is boundary-tuned.** The open window exists because of two
   near-coincidences: the 2-power divisor lattice overshoots the
   second-moment-optimal block size by 3.76 % (`QUANTIZATION.PROTECTS.WINDOW`)
   and the field cap sits 4.83 bits above where the machine-checked ceiling
   would close the window (`DESCENT.DIVISOR.MONOTONE`). On any nearby
   parameter choice the problem would not exist. The object under study is a
   critical point of its own parameter space.
7. **Counting is free; radius is everything.** Rung 127 leaves `2^121` of
   slack in the budget (`R2.MDS128.ONE.RUNG`) — which is *why* every counting
   mechanism (moments at all orders, PSD in all test vectors, Lasserre level
   2, RW/FW, robustness) died: they bound the wrong quantity. The death
   certificate was a diagnosis, not a failure.
8. **It is pseudo-random by symmetry, not despite it.** The Gauss-sum analogy
   is exact in spirit: a multiplicative group paired against additive
   structure produces *exact* square-root behavior — never less (no extra
   structure to exploit), never more (no cancellation beyond √). `V` is the
   configuration-level Gauss sum: the most structured object whose every
   accessible functional is indistinguishable from the random model's. The
   legacy track measured its monodromy Gaussian (kurtosis 0); the current
   track measured its combinatorics at chance; both are the same maximality,
   unproved.

## What the object is not

Not a random configuration (its subgroup lattice obstructs at 128, where a
generic configuration would not). Not a generic-position configuration in the
BGM sense (their genericity technology — Schubert transversality at generic
or real points — does not reach the cyclotomic point; the named gap is
spectrum simplicity of the cyclotomic Gaudin model, Vicedo–Young). Not
deformable, not Galois-mobile, not degenerable (property 2). And not — on any
evidence — hiding a glass: no intermediate phase exists between its crystal
and its liquid at any accessible scale (`NOGLASS.DEFICIT.THIRTYTWO`,
`O1.CENSUS.N32.CRYSTALLINE`).

## The open invariants, in the object's own terms

* `gd(V) = 127?` — the prize. Decidable at small rungs by fixed-size rank
  computations over `ℚ(ζ)` that transfer to the prize field (in flight at
  `n′ = 128`).
* **Joint monodromy** of its twist family (A2′) — maximality measured six
  ways, proved for one sheaf (Katz–Tiep `SL₂`), open jointly. Demoted from
  the critical path (the bridge loses √ per point) but remains the object's
  deepest unproved symmetry statement.
* **Spectrum simplicity at the cyclotomic point** of the Gaudin model — the
  MTV-shaped question that would import the only known genericity-proving
  technology to `V`'s actual location.
* **The height of its vanishing sums** — the unique arithmetic invariant not
  frozen by property 2; P1's door, gated.

*corpus: `OBJECT.SUBGROUP.GENERICITY` — the one-sentence conjecture.*
