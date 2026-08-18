# SYNTHESIS — ROUNDS 273–302 (2026-08-18): the sphere-packing session

**Scope.** One session, thirty rounds, four arcs: the kissing/Leech arc (R273–276), the seam
localization (R277–283), the subcritical re-gating (R284–288), and the horizon/S2 program
(R289–302). Also delivered: `SHAPES_OF_THE_PRIZE.md`, `LECTURES_ON_THE_PROXIMITY_PRIZE.md`,
`notes/NOTE_THE_RUNG_20260818.md`, `GEOMETRIC_PRIZE.md` §§15–21, and two verified experiments
(`prize_round275_hyperplane`, `teaching_lab_n16`). Regime: analytic-only except the two authorized
runs (R275, the teaching lab). Companion syntheses: `SYNTHESIS_TERMINAL_226_272_20260818.md` and
earlier. **The prize is not proved.**

---

## 0. Where the prize stands after this session (exact)

**Both attack sides**: proved, executable, unchanged.

**The structured given-field gate (G2's downstairs avatar)** — rebuilt end to end:
- old chain: Banaszczyk (convexity) → supercritical Gaussian budget `ρ_q ≤ 6.2147` at `q = 0.5052`
  → RSD (margin 2.85 bits);
- new chain (**Theorem 287-A**): weight domination (R111's own `q`) → derivative crossing
  (`(2q)^h = 3.760`, the entire supercritical excess bought for 1.91 bits by `w ≤ h`) → **ternary
  Banaszczyk by triangle inequality** at the Plancherel point `x = \tfrac12` →
  **Open 287-B**: `\sum_{ε∈𝔭∖0\ \text{tern}} 2^{-w(ε)} ≤ 0.918` — subcritical, all terms positive,
  mean over primes `2^{-127}`. **RSD is out of the chain.**
- **Theorem 288-A** (five lines): `|N(D_ε)| ≤ 128^{64} = 2^{448} < 2^{508}`, so every nonzero
  ternary vector is a relation for **at most one admissible prime, to the first power**. Hence: no
  ternary relations at all outside density `2^{-46.2}` (gate closes with 0.94 bits to spare,
  Banaszczyk- and RSD-free); 287-B holds outside density `2^{-113.0}` — 11 bits past 143-A, in
  five lines.

**The all-words half (rung 1, then all rungs)** — the session's main construction:
- **the rung-1 program (S2)** is specified and mostly proved: three conservation laws (**memory**
  290-A, **chords** 298-A, **pencils** 299-A with the base-subtracted Markov of 301), the
  **census** (295-A: the extremal functionals are exactly the two-point evaluations, and the large
  ones are R280-A's degenerate branch divisors — one classification, two ends), the corrected atom
  (**279-B′**: `|R| ≤ m\binom nm/n`, two equality cases trading memory against multiplicity), the
  **Avoidance Lemma** form (one bit above trivial — the same bit as R274's product-class-=-half),
  the **parity–chirality payment** (full dodgers are square inversions and carry their own fixed
  point), and the reductions: **Lemma X collapsed into Lemma M** (accidents are fed only by
  mixtures, 298), **M became a budget** (blending destroys; only rung-2 bases fund overshoot, 299),
  and the flag acquired its canonical form (**the rank**: minimal evaluations = Prony rank = R147's
  border rank on the dual side; rank 1 trivial, rank 2 extremal, **rank ≥ 3 never beats rank 2** is
  S2's final compression, 300).
- **Theorem 302-A: the ladder collapsed.** `Z_a(W) = \bigcap_q Z_1(q(S)W)` over `\deg q < a`, so
  `|Z_a| ≤ \min` over an `(a{-}1)`-plane of *modified words*, and rung-`a` extremality forces that
  whole plane into the rung-1 zoo. **There is no rung-2 or rung-3 program** — only the rung-1
  program, a finite classification of linear families inside its zoo, and per-rung 288-B codeword
  bookkeeping.

**The seam** — named, localized, and given its final form:
- **281-C**: the crystal is classified *unconditionally in characteristic zero* (Theorem 281-A/B:
  two lines; `|e_1| = 1` on the circle; Open 174-A′ proved at the archimedean place), and the
  adversary's **only** escape is `𝔭 \mid (\text{a nonzero height-one element})`. **The two gates
  were never two.**
- **282**: the count in closed form — an average of Dirichlet kernels along one geometric orbit;
  the sign is the **middle-third parity** `M(λ)`; every failed method bounded the absolute value.
- **283**: the middle third is `μ_3` (the kernel is `Φ_3` on the circle); the sign is a
  **square-root branch** (monodromy, not size); the problem is the `×2,×3` seam; the window
  `p ≤ |N(D)| ≤ w^{h/2}` *is* the problem; the geometry is **the absence of a compatible order**.
- **284**: it is a **Lee–Yang transition** — positivity exactly for fugacity `x ≤ \tfrac12`
  (= Plancherel, R285; = Perron–Frobenius boundary, R286), the campaign's `q = 0.5052` sitting
  `0.0052` past criticality (which retro-explains R156-A/R158 structurally).
- **300–301**: the wall's final name is **the selection problem** — every conservation law gives an
  exact total and a Markov "how many", never "which"; both of the prize's quantifiers (all words,
  given field) **converge on one selection: the prime** (a clean prime leaves nothing for any word
  to load); and **301-A**: for a concrete `(p,α)`, cleanliness is one finite certified computation
  — ternary exclusion in one 128-dim ideal lattice, the deployed post-quantum ring, in the easy
  direction, expected to succeed with `2^{-52}`-grade room. *The certificate the prize needs and
  the hardness assumption of ring-lattice cryptography are the same lattice, opposite directions.*

**Untouched this session**: S4 — the MCA class framing and the `+3.32` ledger (design `≤ 0.65`,
landing `≥ 1.22`); the upstairs shell-`≥2` form (R278 §5's first-shell credit) beyond its statement.

## 1. The theorem arcs

**Arc 1 — kissing (R273–276).** Leech priced: the magic-function half is *forbidden* (an LP
certificate cannot go below its LP's optimum; ours is 40.95, truth 12) and aimed at the wrong end
of the Hermite axis (`ℤ^{128} = 1 < \tilde𝔭 ≈ e^γ ≪ BW_{128} = 8`); the transferable half is deep
holes (CPS) — and Barnes–Wall is *ours by construction*: `BW_{2^m}` is the tensored butterfly over
`ℤ[\sqrt2] = ℤ[ζ_8]^+`, the fold's lattice side. The combinatorial floor (Graham–Sloane):
`≥ 108.62` of the cliff's 116.66 bits are invisible to every combinatorial method — **realizability
is the content**. R275 (exhaustive, 3 instances × 7 primes): the rung-1 maximum is *exactly* the
product class; rung 2 collapses to 1. The kissing question answered in three layers: the true
kissing numbers **cancel** (`N_1(\tilde𝔭) = N_1(ℤ^h) = 2h`, free torsion orbits); the gap is the
**higher shells** (`M_m`); and `τ(BW_{2^m}) = \prod(2^i{+}2)` = **the number of real stabilizer
states** — the kissing toolbox was correct in species and aimed one shell too low.

**Arc 2 — the seam localized (R277–283).** The descent machinery: determination map, Möbius
involutions, branch divisors (`Ψ` is the branch-divisor map into `\mathrm{Sym}^2ℙ^1`), Theorem
280-A (the two attack mechanisms are the two degenerate centres of gravity: antipodal or polar),
Lemma 278-C (the only symmetric character is `e_m` — "one free condition = one rung" proved in two
lines), and the unconditional char-0 classification 281-A/B by pure cancellation. Then the exact
character formula, the sign, the prime 3, the monodromy, the missing order.

**Arc 3 — subcritical (R284–288).** The Gibbs/Lee–Yang identification; Hensel and the two shadows
(the relation set is a cut-and-project model set with a `p`-adic window; `x = \tfrac12` is its
diffraction); the Fermat boundary (`Φ_{2^v}(2)` prime exactly for `n ≤ 32` — **the prize sits past
the last Fermat prime**, which is the concrete form of "no canonical instance"); Theorem 287-A and
288-A (the re-gated gate and the one-prime theorem).

**Arc 4 — the horizon and S2 (R289–302).** The horizon identities (syndrome-blindness — max = mean
as an identity; the 2-sparse partition function `\prod(1+xt) = 1-x^n`; the perfect monopole —
Newton coordinates, complementation = negation; Lemma 289-A: all cyclotomic factors have weight
`≤ 2` iff `n = 2^v`, and the *first* failure `Φ_3` **is** the seam's kernel); the memory recursion
and the whole S2 suite (above); the Berlekamp–Massey identification (290-A is BM's counting
shadow; the rung-`a` list is a census of `μ_n`-rooted shift registers predicting the committed
stream for `a` steps); the ladder collapse.

## 2. The corrections (all owned in ≤ 1 round)

1. **273-A refuted** at `n = 8` (`A(8,4,5) = 8 > 7`) — no exact saturation for a CPS argument.
2. **"The packing bound is weak" corrected** to "the packing *problem* is the wrong problem"
   (SHAPES §14.1 rewritten): the bound is tight to 1–9 bits; the answer is 108 bits away.
3. **R275's first run** counted agreement sets, not codewords (`21/7/1` = R133's ceiling,
   rediscovered by walking into it).
4. **278-A's set-level equality false** (eval functionals; the descent's degenerate locus is the
   dual RNC = the shift's spectrum); repaired at the codeword level as **288-B** (`u = u_A`).
5. **R290's "S2 self-contained" corrected** (292-C): the tower is triangular.
6. **The `2^{63}` telescoping slip** (R294): an apparent disproof of the phase class, caught by
   checking the bound against the known extremal before believing it.
7. **279-B not universal** (295): corrected to 279-B′, which has *two* equality cases.
8. **The pencil Markov must subtract the base** (301): the printed form was vacuous at crystal
   bases.

## 3. The laws added this session

- **Law 13 (the floor).** The combinatorial category has an unconditional floor `108.62` bits above
  the allowance; only realizability-aware (arithmetic) arguments can reach the prize.
- **Law 14 (cancellation over magnitude).** The true statements are vanishing-sum classifications;
  any step through absolute values re-derives the mean (proved at the formula level: the sign
  `(-1)^{M(λ)}`).
- **Law 15 (the criticality line).** Positivity, Plancherel, Perron–Frobenius, and the model-set
  diffraction all end at fugacity `\tfrac12` = `β_c = \log 2` = one bit per coordinate; the
  campaign's budgets sat `0.0052` past it, and the derivative crossing buys the excess for
  `h\ln(2q)` nats.
- **Law 16 (one vector, one prime).** Height-one objects of degree `< h` serve at most one
  admissible prime (norm window `2^{448} < 2^{508}`).
- **Law 17 (transfer laws don't transfer suprema).** The horizon supplies every law, mean, and
  `L^2` exactly; differentiation kills constants; the maximum is the one thing no conservation law
  carries — **the selection problem**, the wall's final name.
- **Law 18 (the ladder is one program).** Higher rungs are bases of linear families of rung-1
  problems; extremality upstairs is rigidity downstairs.

## 4. Measurements and verifications

- **R275** (authorized run): exhaustive over all words at `(8,4,\tfrac12)`, `(16,12,\tfrac34)`,
  `(32,28,\tfrac78)` × 7 primes — rung-1 max `= C(n,m)/n` exactly, every maximiser a product
  class; rung-2 max `= 1`; the rank-1 Hankel mechanism identified.
- **Teaching lab**: `715 = C(16,9)/16` at `p = 1153` *and* `p = 97` — prime-independent, one
  codeword per surviving subset (R125's measurement recovered as a closed form).
- The stabilizer-count identity verified `m = 1..8`; the constants of 287/288/293/301 are
  displayed arithmetic; 291-B audited the equality case to the constant (with the factor-2 trap
  recorded).

## 5. The vocabulary settled

**Rung** = `η·n` (the literature's gap-to-capacity, quantised; [ABF26] audited: no name, both `η`
conventions, `t` overloaded, the half-open-interval wrinkle). **Places and shadows** (retire
"face"): one parent ring, its completions, their images; the product formula is the compatibility.
**The seam**: the single remaining arithmetic statement, in whichever clothing (sparse relation /
middle-third parity / Lee–Yang bias / chirality sum / accident / *which prime*). **The selection
problem**: the quantifier gap of a conservation law. **The zoo**: the two-point-evaluation
functionals; **the census**: their classification; **dodgers, links, pencils, bases**: as defined
in R296–299.

## 6. What remains (the complete list)

1. **Lemma D** — the chirality balance to `48.8\%` tolerance (conditional-on-clean bookkeeping;
   exact at full loading).
2. **Lemma M's flag pass** — the rank-induction selection step; plus the planes-in-the-zoo
   classification (302-B) and per-rung codeword bookkeeping (288-B at rungs `≥ 2`) — all
   finite/mechanical in shape.
3. **The seam** — pointwise: Open 287-B for the given prime; equivalently the haystack membership;
   for a concrete field, **301-A's certified ternary-exclusion computation** (when computations
   resume). For the challenge's full field-family: 143-A/288-A almost-all + per-field certificates.
4. **S4** — the MCA class framing (the one object the ladder collapse does not cover) and the
   `+3.32` ledger: design `≤ 0.65` (SDP's only home), landing `≥ 1.22` (arithmetic).
5. **Upstairs** — the shells-`≥ 2` form of (G2) with the first-shell credit; the Clifford-sandwich
   idea (R273/276) unpriced.
6. **Writing passes** (deferred by standing instruction): `THE_ANSWERS.md` §4; unify the census
   and branch-divisor classifications into one statement; the `t`-collision pass.

## 7. The closing understanding

The session began by asking whether the Leech lattice's methods could close the prize and found
the famous half forbidden and the humble half — classify the deep holes — to be the whole
downstairs problem. It ended with the ladder of rungs collapsed onto a single rung-1 program whose
extremals are two-point evaluations at the boundary and the domain, whose conservation laws are
exact, and whose sole remaining difficulty has one name in every costume: *which one* — which
prime divides, which member is large, which `λ` biases. Selection is arithmetic; for the given
field it is one certified lattice computation in the ring post-quantum cryptography runs on; for
all fields it is the wall the campaign has faced since round 111, now stripped of every removable
layer. The margin of the prize is `\sqrt{πn/4}` — one Gaussian prefactor, four bits, one loop —
and everything this session proved says the designers placed it exactly where no average can
reach and only the instance itself can answer.

**The prize is not proved.**
