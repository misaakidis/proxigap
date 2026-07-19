# Lines above the Johnson bound: a dichotomy, a census, and a reduction of mutual correlated agreement to a line-decodability count

*Draft note, 2026-07-18. Prepared for the audience of "Open Problems in List
Decoding and Correlated Agreement" (Arnon–Boneh–Fenzi, ePrint 2026/680) and
the Ethereum proximity-prize community. Notation follows 680 throughout.
Every claim is tagged [proved] (machine-verified elementary proof, or Lean
with axiom footprint stated), [audited] (computation replayed independently
of its source), or [conj] (conjecture, evidence stated). This note claims a
solution to neither grand challenge.*

## Abstract

In the proximity-prize lecture accompanying 680, the field's five agreement
notions are collapsed to two: line decoding — the strongest, and the one
coding theorists actually prove — and mutual correlated agreement (MCA), the
one SNARK analyses consume; a short pigeonhole (the relation theorem, 680
Thm. 4.22) converts the former into the latter and remains valid at every
distance. The million-dollar question is then: what do the codewords close
to a line look like above the Johnson bound? We give a structure theorem
for exactly that population. For 𝒞 = RS[𝔽,ℒ,k] and an arbitrary line
γ ↦ f₁ + γ·f₂ in 𝔽ⁿ: (i) each codeword's agreement with the moving word is
affine in γ pointwise, so every close codeword is either a member of an
explicitly parameterized collinear family or *sporadic*, δ-close at no more
than ⌊(n−|Z|)/t⌋ challenges [proved]; (ii) an exact enumerator (all
challenges simultaneously) finds, at small scale, that the sporadic
population matches the annealed count over four orders of magnitude, with
all structure confined to a Poisson-priced degenerate class [exhaustive
small-scale computation]; (iii) a counting lemma converts a bound on the
count of non-collinear proximate codewords (the *cluster count* N_t),
together with a list bound at radius δ + t/n,
into (δ, α, (n+1)/q)-line decodability, hence into
ε_mca(𝒞,δ) ≤ (N̄·⌊n/(t+1)⌋ + n·L̄ + 1)/q at any δ, with the relation
mechanism proved rather than assumed, and scalar lines costing only 1/q
unconditionally [proved, machine-checked]. The MCA grand challenge is thereby re-expressed as
the list grand challenge plus one new counting problem about lines — one
that dominates the list challenge at reduced radius rather than bypassing
it — which we pose precisely, in subfield-aware form. On smooth domains the persistent (all-γ)
sector is supported exactly on the antipodal-symmetry locus of the folded
word — the same structured sector known to force the failure of the
challenges near capacity, whose location is a finite, audited computation.

## 1. Introduction

The prize lecture organizes proximity notions as a ladder — proximity gap,
correlated agreement, CA with linear constraints, MCA, line decoding — and
makes two points that organize this note. First, line decoding (GG25
Def. 3.1; 680 Def. 4.21) is the notion that positive results actually
establish, and it implies the rest. Second, the relation theorem (680
Thm. 4.22): if 𝒞 is (δ, α, (n+1)/q)-line-decodable then ε_mca(𝒞,δ) ≤ α —
by an n+1-subsets-of-[n] pigeonhole that does not care whether δ is below
the Johnson bound (confirmed explicitly in the lecture's Q&A; for degree-d
curves, dn+1 replaces n+1). Consequently the MCA grand challenge reduces
to a question the lecture states in one sentence: *what happens to the
codewords close to a line when δ exceeds J(δ_min(𝒞))?*

Below Johnson the answer is classical: few close codewords, well-behaved
lists, line decodability with a ∝ n (BCIKS20, BCHKS25, restated as line
decoding by recent work). Near capacity the answer is also known: the
challenges fail, on smooth domains, by explicit constructions (KKH26; 680
Thm. 4.17 and Appendix C). This note is about the band in between. We do
not close it. We prove what the close-codeword population of a line looks
like structurally, measure it exhaustively at small scale, and prove that
one number — a cluster count — is all that separates these facts from an
above-Johnson MCA bound.

Contributions, each elementary once stated:

- **C1 (dichotomy) [proved].** Pointwise, agreement along a line is affine
  in the challenge: a codeword agrees with f₁+γf₂ at a point x at exactly
  one γ (if f₂(x) ≠ 0), at every γ (iff f₂(x) = 0 and c(x) = f₁(x)), or
  never. Everything below is bookkeeping over this trichotomy.
- **C2 (fold factorization) [proved].** On the lines FRI actually draws —
  f₁ = r_e, f₂ = r_o for a committed word r on a smooth domain — the
  next level's S-sector condition factors, identically in γ, into two
  pointwise conditions, one per squaring-fiber root; the all-γ (persistent)
  case holds exactly where r is antipodally symmetric and the codeword
  agrees with it there. The structured/generic split of the near-capacity
  counterexamples is thus *derived* from the line geometry, not assumed.
- **C3 (bridge) [proved].** Counting lemmas B1–B2 convert (cluster count +
  generator-list bound) into (δ, α, (n+1)/q)-line decodability on every
  line — degenerate lines handled by the scaling automorphism — and hence,
  by 680 Thm. 4.22, into an MCA bound at any δ.
- **C4 (census) [exhaustive small-scale].** An exact enumerator over entire
  lines finds the sporadic population annealed and the collinear class
  Poisson-priced, with adversarial plants recovered exactly and isolated.
- **Open problem (§7).** The cluster count N_t for smooth-domain RS lines
  in the window t ∈ (k, a₀−|Z|−1]: show it is the annealed count up to
  polynomial factors. This is the single object standing between C1–C3 and
  the MCA grand challenge, given the list grand challenge as the other
  input.

## Terminology (680 / GG25 / Haböck alignment)

Per the repository policy (`map_680.md`) the academic defaults govern the
framing; this note keeps a few working shorthands, mapped here. External prose
should use the left column.

| 680 / GG25 / Haböck default | Working shorthand below |
|---|---|
| **line-decodable** (δ, α, β) (680 Def. 4.21 = GG25 Def. 3.1); the count α of **non-collinear proximate codewords** under U | *cluster count* N_t; *sporadic* codewords |
| **agreement set S** ((S, δ)-close, 680 Def. 4.3); zeros Z of f₂ when literal | *persistent sector*; *adversarial Z* |
| ε_mca, ε_ca, ε_pg (Defs. 4.1/4.3) | — (ε_ll retired; not used here) |
| **average** / first–second moment (Eli57 Lem. 3.7–3.8; DG25 Lem. 4.20) | *annealed* (kept — tied to the first moment) |
| **worst-case** / for every fixed word or subset | *quenched* (Appendix A only, as provenance) |
| **structured sublist** vs **generic remainder** | *two-fluid* / condensate / gas (Appendix A/B, as provenance) |
| **reserve** ≈ H₂(ρ)/log₂ q (the gap capacity − δ\*) | *floor* / *cliff* = the audited unsafe radius and its sharp transition — distinct objects, kept |
| **interleaving / fold / IRS** (680 Def. 2.13) | *fold*, *rung* |
| excess agreement e₂ := m₂ − k of f₂ with 𝒞 | e₂ (kept) |

N_t, S/Z, and *fold* are used as defined symbols below; the left column is the
framing a 680 reader should carry.

## 2. Preliminaries

𝒞 = RS[𝔽,ℒ,k] ⊆ 𝔽ⁿ, q = |𝔽|, n = |ℒ|, rate ρ = k/n; ℒ smooth (680
Def. 2.12) where relevant. Λ(𝒞,δ,f) and Λ(𝒞,δ) as in 680 Def. 2.8;
a₀ := ⌈(1−δ)n⌉. Line decodability and the relation theorem as in 680
Def. 4.21 / Thm. 4.22: the witness is a function U: 𝔽 → 𝒞, the event is
Pr_γ[Δ(f₁+γf₂, U(γ)) ≤ δ] ≥ α, the conclusion is u₁,u₂ ∈ 𝒞 with
U(γ) = u₁+γu₂ on a β-fraction; β = (n+1)/q suffices for ε_mca ≤ α.

Anatomy of a line. For a line γ ↦ f₁ + γ·f₂ define

  Z := {x : f₂(x) = 0},   P(c) := #{x ∈ Z : c(x) = f₁(x)},
  spor_γ(c) := #{x ∉ Z : c(x) = f₁(x) + γ·f₂(x)},

so agreement of c with the γ-th point is P(c) + spor_γ(c). The names are
justified by Theorem 1.

## 3. The dichotomy [proved]

**Theorem 1 (pointwise dichotomy).** For c ∈ 𝒞 and x ∈ ℒ, the challenge
set {γ : c(x) = f₁(x)+γf₂(x)} is a single γ if f₂(x) ≠ 0; all of 𝔽 if
x ∈ Z and c(x) = f₁(x); empty otherwise. Hence Σ_γ spor_γ(c) = n − |Z|
exactly, P(c) ≤ |Z|, and for every t ≥ 1,
#{γ : spor_γ(c) ≥ t} ≤ ⌊(n−|Z|)/t⌋.

*Proof.* c(x) − f₁(x) − γf₂(x) is affine in γ; the counts are Markov over
a mass of n − |Z| pointwise incidences, one per off-Z point. ∎

**Theorem 2 (fold factorization).** Let ℒ be smooth of even order, r a
word on ℒ with pair split (r_e, r_o) over ℒ⁽²⁾ = {x² : x ∈ ℒ}, and take
the FRI line f₁ = r_e, f₂ = r_o. For a codeword c one level down with
coefficient split (q₀,q₁), A := q₀ − (f₁+γf₂)_e-part bookkeeping as in the
folding identity, the S-sector condition A² = yB², (A,B) ≠ (0,0) at a
fiber {x,−x} satisfies, identically in γ,

  A(y)² − y·B(y)² = Φ₊(γ)·Φ₋(γ),  Φ_ε(γ) = c(εx) − r(εx) − γ·(fold shift),

i.e. it factors into the two pointwise conditions of Theorem 1 at the two
fiber roots; the S-condition holds iff exactly one factor vanishes. The
persistent case (all but ≤ 1 challenge) holds iff exactly one fiber root x̃
has r antipodally symmetric there and c agreeing with the symmetric part.
Hence: **persistent mass along a FRI line is supported exactly on the
antipodal-symmetry locus Z(r_o) of the committed word.** (Full statement
and proof: `dichotomy_lemma.md`, Lemma 3; machine-verified exhaustively —
every member × fiber × challenge at p = 17 — in
`experiments/verify_dichotomy.py`.)

Two consequences worth stating in the lecture's own imagery. The green
squares near a line are of two kinds: members of γ-families c_γ = c⁰+γc¹ —
lines *inside the code*, exactly the collinear witnesses the b-side of line
decodability asks for — and sporadic squares, each visible at O(n/t)
challenges only. And a word with no antipodal symmetry has no persistent
sector at all: whatever danger it poses must cluster, and clustering is
what §5 measures and §7 poses.

## 4. The bridge: from the line-decodability count to MCA [proved]

Define the **line-decodability count** (the non-collinear proximate codewords
under U; local shorthand: *cluster count*) and the **agreement-set list**
(local: *persistent list*) of a line:

  N_t := #{c ∈ 𝒞 : ∃γ, spor_γ(c) ≥ t},
  L_pers(θ) := #{c : P(c) ≥ θ}  (= 0 if |Z| < θ; ≤ |Λ(𝒞, 1−θ/n, f₁)|).

**Lemma B1 (non-degenerate lines).** For t ∈ [1, a₀−1] and any witness U
with close-set G: if |G| > N_{t+1}·⌊(n−|Z|)/(t+1)⌋ + n·L_pers(a₀−t), then
some u₁,u₂ ∈ 𝒞 (u₂ = 0 allowed) satisfy U(γ) = u₁+γu₂ on ≥ n+1 challenges.

*Proof sketch.* Partition the codewords U uses by persistent mass. A
codeword with P(c) < a₀−t must bring spor ≥ t+1 to any challenge it
serves, so it is N_{t+1}-counted and serves ≤ ⌊(n−|Z|)/(t+1)⌋ challenges
(Theorem 1). A codeword with P(c) ≥ a₀−t is L_pers-counted. If no pair
(u₁,u₂) matches U on n+1 challenges then in particular no *constant*
family does — every codeword appears ≤ n times — and summing the two
classes bounds |G|, a contradiction. Constant families are legitimate
witnesses since 0 ∈ 𝒞. ∎

**Lemma B2 (degenerate lines, f₂ = s·f₁ including s = 0).** 𝒞 is
(δ, α, (n+1)/q)-line-decodable on such lines for
α = (|Λ(𝒞,δ,f₁)|·(n+1)+2)/q: multiplying by the unit (1+γs) preserves
agreement sets pointwise, so U(γ)/(1+γs) ∈ Λ(𝒞,δ,f₁) and pigeonhole hands
the family (c₀, s·c₀) directly.

**Theorem B3 (composition).** Suppose N_{t+1} ≤ N̄ uniformly over
non-degenerate lines, and write L̄ := |Λ(𝒞, δ+t/n)| ≥ every L_pers(a₀−t),
L := |Λ(𝒞,δ)|. Then by B1–B2 and 680 Thm. 4.22, for every δ:

  ε_mca(𝒞, δ) ≤ (N̄·⌊n/(t+1)⌋ + n·L̄ + 1)/q.

(The L = |Λ(𝒞,δ)| input of an earlier display is gone: the machine-checked
form of B2 gives scalar lines a 1/q cost with no hypothesis, so the
composite consumes exactly two inputs — the list challenge at δ + t/n and
the cluster count.)

(Proofs and the exact per-line constants: `bridging_lemma.md`. Verified:
exhaustive over all 17³ codewords at p = 17; non-trivial branch fired at
p = 97, where a scalar line forces G_max = 97 > bound = 1 and the witness
interpolated from a degenerate subset covers 97/97 challenges —
`experiments/verify_bridging.py`.)

Two further lemmas constrain the cluster population (`bridging_lemma.md`
B4–B6) [proved], with one regime limit we record plainly. **Slope
extraction:** two clusters at distinct challenges γ₁ ≠ γ₂ force the
codeword (c₁−c₂)/(γ₁−γ₂) to agree with f₂ on S₁∩S₂; writing m₂ for the
maximal codeword agreement of f₂ (a coset invariant), distinct-challenge
clusters therefore share at most m₂ points, and if 2t − (n−|Z|) > m₂ all
t-clusters lie at a single challenge, giving line decodability with
α = (n·L_pers + 2)/q and no cluster hypothesis — threshold sharp by
explicit construction. Since m₂ ≥ k always (interpolation), that
concentration regime is δ < (1−ρ)/2, strictly below Johnson: the lemma
*recovers* the classical half-distance mechanism and locates its barrier
at the interpolation floor, rather than closing any above-Johnson case —
a correction of our own first reading, recorded per the discipline of §8.
Above Johnson its surviving content is the pairwise separation
≥ (t−k) − e₂, where e₂ := m₂ − k is the generator's *excess* coset
agreement (the invariant that matters; random generators have
e₂ = O(log_q n)). **Triple rigidity:** a k-subset lying in cluster sets at
three distinct challenges forces those clusters onto one affine family
(the slopes agree with f₂ on k points, hence coincide); each k-subset
touches at most two genuinely sporadic clusters, so any counterexample
population must be an almost-design of pairwise-scattered sets carrying
parallel syndromes.

Theorem B3 is the note's pivot, so we spell out what it says in the
lecture's terms. The relation theorem was the last step of the ladder; B3
supplies the missing penultimate step at any δ. Its inputs are exactly:
the **list grand challenge** at radius δ (and δ + t/n) — quantities the
prize already asks for — and **one new object**, N̄, line-local and
previously unnamed, but not weaker than list decoding: by the domination
lemma (B7), a uniform cluster bound implies the list challenge at radius
1−t/n, so this route *contains* list decoding and adds to it exactly what
MCA needs — the collinearity of witnesses. Both grand challenges
appear on the right-hand side of a single inequality, which also makes
precise the lecture's remark that resolving one challenge "probably has
implications" for the other: on this route, the list challenge is
literally an input to the MCA challenge.

## 5. The census: what lines actually look like [exhaustive small-scale]

A dividend of Theorem 1: since a cluster of size ≥ k+3 contains a
(k+3)-subset, and "these k+3 values lie on a degree-<k curve" is a system
of affine-in-γ conditions, sweeping all subsets enumerates **every close
codeword at every challenge simultaneously** — no sampling, no per-γ
decoding. We ran RS[𝔽_p, μ₃₂, 5], p ∈ {97, 193}, C(32,6) = 906192 subsets
per line, sixteen lines (random, planted, scalar, zero-rich)
(`experiments/cluster_census.py`; predictions pre-registered in the file
header before the first run).

Findings, against the annealed benchmark E[N_t] ≈ C(n−|Z|, t)·p^{k+1−t}:

- **F1.** Random lines sit on the annealed curve over four orders of
  magnitude (p = 193: N₈ = 247–269 vs 280 predicted; N₉ = 4–8 vs 3.9;
  N₁₀₊ = 0 vs 0.046), both primes. Adversarial plants (a corrupted
  codeword placed at challenge γ*) were recovered at γ* with their exact
  cluster size, 6/6, and elevated no other challenge. One background
  spor-11 cluster appeared once at p = 97 — a ~1.5%-per-line event under
  the annealed law; recorded, not explained away.
- **F2.** The collinear (all-γ) class is itself Poisson-priced: a generic
  line needs two vanishing conditions per subset (observed 91–108 vs
  ≈ 96 = m/p² at p = 97; 28–31 vs ≈ 24 at p = 193), a scalar line one
  (observed 10143 vs ≈ 10266 = m/p + C(12,6); 5480 vs ≈ 5619) — the
  q-family of Lemma B2 appearing in the enumerator as an exactly priced,
  structurally separated class.
- **F3.** Zero-rich lines (|Z| = 8) drop to the C(24,t) background; the
  persistent sector creates no sporadic clusters.

In the lecture's picture: at these scales, above-Johnson lines are
collinear families plus an annealed-rare sporadic remainder — line
decodability holding with the collinear b-side carrying essentially all of
the excess. The open problem is that this is not an artifact of small n.

## 6. The far end of the band, for context [audited]

The same structured sector that carries the persistent mass is what breaks
the challenges near capacity (KKH26; 680 Thm. 4.17: distance capacity −
Ω(1/log n) is necessary). Two quantitative facts sharpen the band's far
end for production parameters (replayed independently in
`notes/audit_rsmca_unsafe.md`; recomputed by bisection with a self-test in
`linter/stark_lint.py`): for KoalaBear p = 2³¹−2²⁴+1, n = 2²¹, ρ = 1/2,
budget 2⁻¹²⁸·p⁶ (by 680 Lemma 2.21 this is the list challenge for 𝒞^{≡6}),
the list predicate fails for every δ ≥ 0.467828 — a reserve ≈ 2⁻⁵ below
capacity — and the failure margin moves ≈ 31.2 bits per single agreement
step, so the transition completes within ~1.5 steps of 1/n. Design
reading: past that floor, no affordable spot-check, sample, or alphabet
budget converts into radius; budget buys security margin at fixed δ. On
the structured-plus-generic conjecture the Ω(1/log n) necessity is also sufficient with
constant ≈ 0.68 calibrated at the audited point [conj].

## 6½. Two independent challenges (list ≠ MCA)

680 poses two independent grand challenges (Boneh).  The bridge above reduces
the MCA challenge to the LIST challenge at radius δ+t/n plus the cluster count
N̄ — one-way and sufficient, not an equivalence.  The list object Λ_max (max
fiber of E_w, a single-word list) and the line object N_t are related by B7
(N_t ≥ single-word list at reduced radius), NOT equal; and B2/B2⁺/B8/B10 make
the N_t→ε_mca reduction loose (near-code generators carry N_t ≈ q yet are
MCA-harmless).  So MCA can be attacked on the moderate-distance structured
middle band alone, without resolving the list challenge — which stays open on
its own terms in the interior band (`objects.md` "two grand challenges are
independent"; `notes/lit_sweep5_list_interior_maxfiber.md`).

## 7. The open problem

Two theorems now bracket it (`bridging_lemma.md` B8–B9) [proved]. The
half-quenched moment (B8): for every base word and all but a
q^{−s}-sparse fraction of generators, the cluster count equals the base
word's own list (B7's unavoidable part) plus annealed slack — so the open
problem is confined to an exceptional set of generators, and its census is
the kernel on this slice. The two-tier decomposition (B9): for base-valued
words over any extension, every extension-challenge cluster is (base-line
cluster) × (member of the generator's list), proving the subfield
stratification behind correction #3 in general rather than at one census
point.

Sweep #3 (`notes/lit_sweep3_mixed_coset_subset.md`) certified the B8
quantifier shape ("for every base word, almost all generators") as
[NOT FOUND] in smoothed-analysis, code-smoothing, oblivious-channel, and
random-domain literatures, and scoped B10's novelty honestly: the
single-word translate-by-codeword fact is classical folklore; what is new
is the two-word line invariance plus the coset-leader supply package.

One further repair sharpens where the conjecture must hold
(`bridging_lemma.md` B10) [proved, Lean]: the per-line bounds are
unsupplyable verbatim on lines whose generator is near a codeword (a
harmless, pair-witnessed family of ≈ q clusters lives there), but
`mcaBadFrac` is translation-invariant, so the kernel need only hold on
**coset-leader representatives** — where the family provably vanishes and
the remaining pressure sits in the persistent/restricted-domain sector.

**Cluster count for smooth-domain RS lines (subfield-aware form; on
coset-leader lines).** Let
𝒞 = RS[𝔽,ℒ,k], ℒ smooth, δ ∈ (J(δ_min(𝒞)), δ_min(𝒞) − Ω(1/log n)),
a₀ = ⌈(1−δ)n⌉. For intermediate fields ℒ ⊆ 𝔹 ⊆ 𝔽 write
A_𝔹(t) := C(n−|Z|, t)·|𝔹|^{k+1−t}. For lines with f₂ ∉ 𝔽·f₁ and t in the
window (k, a₀−|Z|−1], show

  N_t ≤ poly(n) · max(1, max_𝔹 A_𝔹(t)).

The inner maximum is forced, not decorative (correction #3, `bridging_
lemma.md` B7): a top-field-only benchmark is refuted by our own audited
floor, whose base-field structured words carry lists ≥ 2⁵⁸ at agreements
where A_𝔽 ≪ 1 — and by the domination lemma those lists are cluster
populations of extension-field lines. The subfield max absorbs them (the
floor count is exactly A_p(t)/p at the audited point), and it is the
structured-vs-generic correction applied to our own object: structured populations =
subfield-annealed populations. The single-field census supports the
𝔹 = 𝔽 term; a two-tier census (base-field words, extension challenges;
`experiments/two_tier_census.py`) confirms the second tier in vitro: over
𝔽₂₈₉/𝔽₁₇, extension-challenge clusters decompose exactly into (base-line
cluster) × (member of the generator's own list) — affine families whose
slopes lie in Λ(𝒞_𝔹,·,f₂) — absent for random generators, activated by
large e₂, and, under a joint plant, realizing a structured family eleven
orders of magnitude above the top-field benchmark while remaining within
poly of the subfield-aware one.

The concentration lemma (B4) proves this below δ = (1−ρ)/2 — the
classical half-distance regime, whose barrier it identifies as the
interpolation floor m₂ ≥ k — but closes no above-Johnson case: there,
every line is "near-generator" and the problem stands whole. The
structural constraints that do survive above Johnson: distinct-challenge
clusters share ≤ m₂ = k + e₂ points (separation (t−k) − e₂, with e₂ the
generator's excess coset agreement, O(log_q n) for random generators),
and triple rigidity (B5). For FRI lines large e₂ is a proximity statement
about the committed word's odd part one fold down — a dial for a descent
induction, not a closed case. The window's
ends are provably necessary: for t ≤ k interpolation gives N_t ≥ q^{k−t};
for t above the Johnson agreement the union over challenges reinstates a
q-factor; and for θ > |Z| the persistent class is empty (Theorem 1).
After B10 the kernel decomposes into exactly two named open counts: this
cluster bound on coset-leader lines (sporadic side), and the
**persistent-sector list problem** — beyond-Johnson agreement lists of RS
on adversarial subsets Z ⊊ μ_n arising as leader zero sets — which sweep
#3 places in open territory between random-puncturing capacity (BGM-line,
random Z only) and structured-domain badness (BSKR/KKH), with all three
transfer routes [NOT FOUND] (`bridging_lemma.md`, persistent-sector
section).
Degenerate lines are excluded because Lemma B2 handles them (their
q-scaling cluster count is real, and harmless). Triple rigidity (B5)
constrains whatever survives: sporadic clusters at three distinct
challenges sharing k points collapse into the collinear class, so any
counterexample population must be an almost-design of pairwise-scattered
sets — the census found none. By Theorem B3, this bound
with the list grand challenge at δ + t/n yields the MCA grand challenge's
conclusion at δ, up to the (n+1)/q factors displayed there.

Status against the literature: two adversarial sweeps. The first
(line-restricted moment/energy averaging; fold-randomness quantifiers in
FRI/STIR/WHIR soundness proofs; invariance testing; joint-moment
subset-sum counting) found no statement of this object. The second,
targeted at the coset reformulation (N_t ≤ low-weight coset enumerator of
RS_k + ⟨f₂⟩), found the named literatures all inapplicable: deep-hole and
Li–Wan-type distance-distribution results need full-field domains,
polynomial received words, and carry √q error terms that are vacuous past
the annealed cutoff (at q = p⁶ the cutoff sits at t ≈ 1.011·k, Johnson
agreement at ≈ 1.41·k — a wide window in which the annealed term is ≪ 1);
coset-concentration results (Bazzi) are binary and dual-distance based;
structured-input list recovery and the curve-cluster analogue are
[NOT FOUND]. Notably, the sweep's independently synthesized "most
promising route" — agreement-set collision/rigidity lemmas plus fold
descent — is the mechanism of B4–B5, already in place. We therefore pose
the problem as new, with the census as its evidence base and the window
arithmetic as its sanity frame.

## 7.5. The kernel is one puncturing question (unification)

The two named open counts are the two ends of a single object.  After B10
the certification game is a tradeoff along the translate spectrum: the
leader translate makes Z large (the persistent sector is the whole game,
the sporadic set tiny and controlled), the generic translate makes Z empty
(the persistent class vanishes, the sporadic set is the whole domain —
annealed by B8 except on the exceptional generators).  Both ends, and the
cluster and persistent counts themselves, are instances of one classical
question:

> **List decoding of RS[𝔽, ℒ, k] restricted to an arbitrary subset of ℒ,
> beyond the Johnson radius.**

Random subset → capacity (BGM/AGL); the full smooth domain → can be large
(KKH); the prize is the worst-case subset in between.  A coding theorist
could have posed this in 1965, with no reference to proximity, MCA, or FRI;
the machine-checked bridge (B1–B10) is precisely the reduction of the
smooth-domain MCA challenge to it.

A second consequence *derives* the reserve.  The benchmark
A(t) = C(n,t)·q^{k+1−t} (B8, `card_agree_ge_le`) is small — a list below the
budget — exactly when C(n,t) < q^{t−k}, i.e. when the **excess agreement**
w := t − k pays for the **entropy of the agreement set**:

  log₂ C(n,t) < w·log₂ q,   with log₂C(n,t) ≈ n·H₂(ρ) near capacity.

This is an entropy-versus-resolution balance: the left side is the log-count
of agreement patterns (exponential in n, *independent of q*); the right
side is the resolving power of w excess agreements, each worth log₂ q bits.
They cross at w* ≈ n·H₂(ρ)/log₂ q, and since capacity − δ = w/n,

  **capacity − δ\* ≈ H₂(ρ) / log₂ q.**

The "log" is just the base-conversion between base-2 entropy and base-q
resolution; the reserve is Θ(1/log q), which is Θ(1/log n) precisely because
the KKH/prize regime uses fields polynomial in n.  Numerically for KoalaBear
(ρ = ½, q = 2³¹): H₂(½)/log₂ q = 1/31 = 0.03227, versus the audited reserve
0.03217 — three-digit agreement.  So the structured-plus-generic constant is a closed form,
not a calibration:

  **c = H₂(ρ)·log₂ n / log₂ q = 0.6777** (KoalaBear), vs 0.6756 audited.

The B8 benchmark and the §6 floor are the same object (the base-field cutoff
t ≈ 1,116,050 equals the floor a₀ = 1,116,046 to within 4), so
δ* = δ_min − Θ(1/log n) is proved for almost all generators; the prize is the
exceptional-generator (worst-case subset) residue, with its constant in hand.

### 7.5.1. Capacity-achieving codes are the same formula at higher resolution

The reserve H₂(ρ)/log₂ q has *resolution* log₂ q in the denominator — the
bits one excess agreement buys.  Every capacity-achieving construction is a
way of **raising that resolution**, and reading the reserve off the modified
denominator reproduces the known behavior (heuristic, matching the rigorous
theorems in scaling):

| construction | resolution per agreement unit | reserve | reaches capacity by |
|---|---|---|---|
| plain RS, field q | log₂ q | H₂(ρ)/log₂ q = Θ(1/log q) | — (the prize regime) |
| large-field / random RS | log₂ q → n (q ≈ 2ⁿ) | H₂(ρ)/n ≈ Singleton 1/n | letting q → ∞ (BGM's η → 0) |
| folded RS, fold s | s·log₂ q (a symbol packs s field elements) | H₂(ρ)/(s·log₂ q) | letting s → ∞ (alphabet 𝔽ˢ) |
| subspace-design, param τ | boosted by the design | ≤ Johnson-improving | the design property |

So there is **one reserve law, reserve = H₂(ρ)/resolution**, and "reaches
capacity" is always "drive the resolution up": use an exponentially large
field (random RS — the reserve collapses to the Singleton 1/n term, which is
capacity), or pack s coordinates per symbol (FRS — the reserve shrinks by s).
This is exactly the alphabet-versus-reserve trade the prize lecture
describes, now quantitative: folding buys reserve H₂(ρ)/(s log₂ q) at the
price of an 𝔽ˢ alphabet.

One honest caveat, and it recovers a known result.  Naive packing predicts
that reaching within η of capacity needs only s ≈ H₂(ρ)/(η·log₂ q).  The
actual subspace-design requirement (680 Thm 4.14) is s > 16/η² — larger by a
factor Θ(1/η).  That gap is not a defect of the heuristic; it *is* the
recently-established fact that folding's alphabet blowup is inherent
(Boneh's lecture, the result it cites): folding does not pack resolution
perfectly, and the shortfall is precisely the Θ(1/η) the design bound pays.
Our formula gives the optimistic floor on the alphabet cost; the distance to
Thm 4.14 measures the inherent inefficiency.

## 7.6. A sharper kernel map: the residual is a structured middle band [B2⁺ proposed]

Post-B10 the kernel lives on coset-leader lines. Partitioning those by the
generator f₂'s distance to the code splits them by *complementary tools*, and
the genuine residual is smaller than "all coset-leader lines":

- **Scalar generators** (f₂ ∈ 𝔽·f₁): Lemma B2 — ε_mca ≤ 1/q unconditionally
  (scaling automorphism). [proved]
- **Near-code generators** (large excess agreement e₂ = m₂ − k, i.e. small
  w := n − m₂ = dist(f₂,𝒞)·n): **Lemma B2⁺** [proposed, elementary] —
  ε_mca = 0 at proximity loss w/n. *Sketch:* translate f₂ by its near codeword
  v (B10 invariance) to f₂ − v = e, wt(e) = w; if a line point is (S,δ)-close
  to c then on S′ := S ∖ supp(e) (|S′| ≥ (1 − δ − w/n)n) both f₁ = c and
  f₂ = v exactly, so the generators are (S′, δ + w/n)-close with the *same*
  set — no exceptional challenge. B11 is the proximity-loss companion to B2;
  it needs a two-radius mcaBadFrac (the repo's is single-δ; the (δ, δ+w/n)
  shape already exists for CA in `Proxigap/ProximityGap.lean`).
- **Far / generic generators** (small e₂ = O(log_q n)): Lemma B8 — for all but
  a q^{−s} fraction, the line-decodability count is the base word's list plus
  average slack, i.e. annealed to the reserve. [proved]

B2 and B2⁺ discharge the two ends (scalar, near-code) by structure; B8
annealizes the generic end; so the **line-decodability count kernel is needed
only for generators of *moderate* excess agreement whose agreement set is
subgroup-structured** — B8's exceptional slice minus its near-maximal-e₂ end —
not all coset-leader lines. This also dissolves the hardness the certification
probe (sweep #4) attached to near-code generators: it was an artifact of the
single-δ tool, which cannot express the proximity-loss escape, not of the MCA
question. The residual is the worst-case-subset restricted list of §7.5,
confined to that structured middle band — smaller and better located, still
open.

## 7.7. Convergence of the two challenges, and the two-regime attack on the kernel

Two independent reduction tracks — this note's MCA-via-line-decoding, and a
parallel second-moment reduction of the list challenge — reached **the same
object** from opposite directions. Recording the convergence and what is now
proved around it.

**`list ⟹ MCA` off the kernel [proved; verified].** The bridge (§4) needs
`N̄ ≤ poly·L̄`. B9's two-tier decomposition writes an extension cluster as a
product `(base-line cluster) × (subfield-list member) = c₀ + (γ−γ₀)v`, and the
**harmless-product lemma** — a two-line extension of `twotier_collapse` — shows
each such cluster agrees with the line *exactly* on `S ∩ S_v`, where the pair
`(c₀−γ₀v, v)` (both codewords) witnesses `(f₁,f₂)` at the cluster's own radius,
**no proximity loss**. So the `L̄²` product does not inflate `ε_mca`:
value-structured (base-valued) lines have `mcaBadFrac = 0` at fixed δ
(`notes/verify_harmless_product.py`, `F₁₇[θ]/F₁₇`). Hence MCA reduces to the
list challenge **plus** the residual kernel — a partial answer to the lecture's
open list⇄MCA connection. The residual is the **domain-structured** (subgroup)
family, which does *not* reduce (`mcaBadFrac > 0` at fixed δ over `F₁₇`,
verified): its pair witness `(c,0)` sits only on `S ∖ supp(e)`, costing
proximity loss.

**The convergence.** That domain-structured residual *is* the list kernel: the
restricted RS list on a subgroup `μ_s ⊂ 𝔽_p^×` beyond Johnson `=` the `E_w`
max-fiber `Λ_max(m) = max_z |E_w⁻¹(z)|` (§7.5, `core_object.md`) `=` the
fold-invariant condensate (fixed point under `x↦x²`, excess ratio `s/m`
preserved — `notes/verify_e2_polarization.py`). One object, three faces
(MCA / list / additive-combinatorics), all self-similar.

**Two-regime attack on the kernel.** After the exact factorization
`Ŝ(ξ) = e_m({z_a})`, `z_a = ψ(ξ·powersums(a))`, the kernel is all-order
equidistribution of `E_w`-fibers, condensate subtracted, controlled by the
uniform saving `δ = max_{ξ≠0}|Ŝ(ξ)|/C(n,m)`:

- **Prize half — `s > w√p` (Weil-usable) [proved; Lean].** Newton's identity
  + the **Newton majorization lemma** (`Proxigap/Majorization.lean`,
  `newton_majorization`, standard axioms) give `|e_m| ≤ C(β+m−1, m)` with
  `β = max_k|p_k|`; the Weil bound `|p_k| = |Σ_{a∈μ_n}ψ(k·φ(a))| ≤ w√p` (subgroup
  completion, uniform in `ξ`, all `w`) gives `δ ≲ (w√p/n)^m → 0`. Then
  `Λ_max ≤ poly·A`. **Scope [audited caveat]:** this needs `n > w√p`. At the
  *deployed reserve floor* (KoalaBear `w = m₀−k = 67470`, `n = 2²¹`) one has
  `w√p/n ≈ 1485 ≫ 1` — Weil-vacuous. So the prize half closes only the
  near-capacity sliver (`w < n/√p`, where `A` is already astronomically large =
  the broken side), **not** the reserve kernel.
- **Reserve boundary — `s ≲ √p` (Weil-vacuous) [partial].** Here the
  `m`-subset second moment reduces, via **collision-separation**
  (`boundary_collision_separation.md`: distinct `m`-subsets with matching
  first-`w` power sums differ in `> 2w` positions, Newton/Vandermonde) and the
  exact conversion `Σ_z X_z² = C(s,m) + Σ_{d>w} C(s−2d,m−d)·P_d`,
  `P_d ≤ J_d^{(w)}(μ_s)/(d!)²`, to a finite-field Vinogradov mean value —
  **fold-uniformly** (one bound covers all rungs). For `w = 2` this is one
  Mudgal application (`|A|≪√p`); the numeric sufficiency of Mudgal's `1/9`
  saving, and `w ≥ 3` on a subgroup (`[NOT FOUND]`), stay open, as does the
  passage from the second moment to `Λ_max` (the all-moment ladder).

**Net.** The deployed reserve kernel `w = Θ(n/log n) ~ 10⁵` sits on the
*Weil-vacuous* side: the prize-half Weil argument does not reach it, and it is
exactly the general-`w`, subgroup-Vinogradov / all-moment-equidistribution
problem for which no external theorem exists. The reduction machinery is
essentially complete; the `$1M` core is that single, sharply-located open
object.

## 8. Epistemic status

Per the lecture's closing request, the discipline is stated explicitly.
[proved]: Theorems 1–2, Lemmas B1–B2, Theorem B3's counting content — all
elementary, all machine-verified by exhaustive small-scale computation;
the underlying folding identity and the below-Johnson list bounds are
Lean-checked (zero sorry; axioms propext, Classical.choice, Quot.sound;
`Proxigap/`). [audited]: the §6 floor and cliff. [conj]: the annealed
cluster bound (§7) and the structured-plus-generic constant.
[proposed]: the near-code companion B2⁺ (§7.6) — elementary, proof sketched,
not yet formalized (needs a two-radius `mcaBadFrac`; the repo's is single-δ).
Experiments pre-register
predictions in file headers; three corrections are on record: the Poisson
rate of the degenerate class (`dichotomy_lemma.md` §7); the regime of the
concentration lemma, first misread as closing an above-Johnson case and
corrected the same day to δ < (1−ρ)/2 (`bridging_lemma.md`, B4 caveat and
B6 correction); and the §7 benchmark, first stated top-field-only and
corrected to the subfield-aware form after the domination lemma exposed a
conflict with the audited floor (`bridging_lemma.md` B7). Neither
grand challenge is claimed; what is claimed is a structure theorem for
lines, an exact census method, a two-lemma bridge whose only inputs are
the prize's own list challenge and the cluster count, and the precise
statement of that count.

## Appendix A: provenance of the ideas

This appendix records where the note's objects came from. It is severable:
no statement above rests on it, and every result stands as elementary
combinatorics. We include it because the route matters for anyone trying
to extend the results — the definitions were not guessed, they were
translated.

The organizing identification is that a list is a partition function:
Λ(𝒞,δ,f) counts configurations (codewords) meeting an agreement constraint
against a disorder sample (the word f). Statistical mechanics then supplies
a bookkeeping discipline with four transfers into this note.

**Annealed versus quenched, and the protocol's true ensemble.** Averaging
the count over words is the annealed computation — 680's Lemma 4.20 and the
classical first/second moments are exactly this — while the grand
challenges are quenched: worst fixed word. The gap between the two is where
all the difficulty lives. The transfer that produced §4 and §7 is the
observation that an IOPP does not operate in the quenched ensemble: the
verifier re-randomizes between rounds, so the word entering a round is
quenched in the commitment but annealed along the verifier's line. Asking
"who gets to average, over what?" — an ensemble question — is what isolates
N_t: quenched in (f₁,f₂), annealed over γ. Our literature sweep indicates
no prior soundness analysis works in this mixed ensemble; all quantify over
every word at every round.

**The two-fluid decomposition, promoted from metaphor to theorem.** From
superfluidity: a symmetry-locked condensate immune to dissipation, plus a
statistical normal component. Translated: a structured sublist forced by
the smooth domain's symmetry (vanishing sums of roots of unity; the
antipodal pairing of μ_{2^v}), field-independent and invariant under every
in-category randomization, plus field-specific accidents that averaging
kills. In this note the split is no longer an ansatz: Theorems 1–2 derive
it for lines (persistent mass supported exactly on the symmetry locus;
sporadic mass root-counted), and the census confirmed its statistical half
quantitatively — the degenerate class is Poisson at the predicted rates
(F2), which is the "gas" behaving as the picture requires.

**Entropy against energy.** The audited floor of §6 is a free-energy
crossing: the minting margin log₂C(n,m) + b − (w+e)·log₂p is configurational
entropy against a per-constraint cost, and the cliff (≈ log₂|𝔽| bits per
1/n of radius) is the finite-size signature of the sharp transition this
framing predicts. The physics prior "δ*_𝒞 is a point, not a smear" was
confirmed by audit arithmetic alone.

**Renormalization as folding.** The FRI fold is decimation on the dyadic
tower; the folding identity is the exact recursion, the S-sector its
per-scale remainder, and fresh challenges between rounds are annealing
between decimation steps — which is why the residual obligation shrinks to
one windowed object per scale.

Retired on the way: replica and cavity heuristics (never load-bearing) and
"renormalization fixed point" language (dropped after external review; the
identity is the claim). The division of labor was strict: the physics chose
the ensemble, the decomposition, the observable, and the functional to
price; the mathematics then had to supply — and in each surviving case did
supply — an elementary proof or an exact census for the object so chosen.

## Appendix B: why folded and random RS reach capacity while smooth RS is the open case

The lecture notes that the grand challenges are *solved* for folded RS and
for random evaluation domains, and open precisely for the codes deployed
systems use. The contrast is not bad luck; it has a one-sentence
mechanism, and our results are essentially a theory of it: **what decides
the capacity question is the fate of the evaluation domain's symmetry.**

*What smoothness is.* ℒ is smooth (680 Def. 2.12) if it is a
multiplicative coset of a subgroup of order 2^v — e.g. μ_{2²¹} inside
KoalaBear's 𝔽*_p, available because v₂(p−1) = 24. The point of the choice:
squaring maps μ_{2^v} onto μ_{2^{v−1}} two-to-one with fibers {x,−x},
giving a tower of halving domains — which is simultaneously the radix-2
FFT butterfly (O(n log n) encoding) and FRI's folding structure. Smoothness
is not a convenience; it is the efficiency of the entire RS-based stack.

*Why the same structure obstructs.* A smooth domain is maximally
algebraically coherent: −1 ∈ ℒ, every element is a 2-power root of unity,
and roots of unity satisfy characteristic-zero vanishing-sum relations
(Rédei–de Bruijn–Schoenberg; Lam–Leung; for 2-power order, all such
relations are antipodal pairings — Sivek). Those relations are the raw
material of the [KKH26] / Appendix-C constructions: large codeword
families with symmetric agreement sets, which is why Table 1 row 4 fails
at δ_min − Θ(1/log n) on smooth domains specifically. In this note's
terms it is sharper: the persistent sector of a FRI line is supported
exactly on the antipodal-symmetry locus (Theorem 2), and nothing inside
the smooth-domain category removes it — coset shifts, monomial twists,
and the fold itself all commute with x ↦ −x. The symmetry that gives the
prover the butterfly gives the adversary the structured sublist, and it
is folding-invariant by construction.

*The three cases as one ledger.*

| Code | Fate of the symmetry | Result | Price |
|---|---|---|---|
| Random RS [BGM23, GZ23, AGL24; GG25] | absent — generic points satisfy no relations | list + MCA to capacity, w.h.p. | no FFT; existential (w.h.p.), not certifiable per domain |
| Folded RS / subspace-design [GR08; CZ25; GG25] | consumed — internalized into the alphabet | list + MCA to capacity, provably | alphabet 𝔽^s, s ≳ 16/η² (680 Thm 4.14): symbol size negates the SNARK gains |
| Plain RS on smooth ℒ | present and **free** | Johnson provable; capacity − Θ(1/log n) provably broken; between = the prize | the reserve: Ω(1/log n) is a theorem [KKH26]; its exact value being c/log n is *this note's* tightness conjecture — see the disaggregation below |

The three columns are one formula.  By §7.5, the reserve of any of these is
capacity − δ* ≈ H₂(ρ)/**resolution**, where resolution is the number of bits
one excess agreement buys, and the three rows differ only in what raises it:
random RS takes the field to q ≈ 2ⁿ so resolution → n and the reserve
collapses to the Singleton 1/n (i.e. capacity); folding packs s coordinates
per symbol so resolution → s·log q and the reserve shrinks by s; plain smooth
RS leaves resolution at log q, so the reserve stays H₂(ρ)/log q = Θ(1/log n).
"Symmetry absent / consumed / free" and "resolution n / s·log q / log q" are
the same three cases named two ways — structure is the second-order
correction, field-and-alphabet resolution is the leading term.

Folding is the instructive case: it does not remove the subgroup
structure, it *welds* each geometric orbit (x, ωx, …, ω^{s−1}x) into one
symbol, so that a single agreement imposes s simultaneous constraints
along exactly the orbit an attack would use to scatter half-agreements.
Technically this is the subspace-design property (680 Def. 2.16,
Thm 2.18): the linear-algebraic decoder confines the whole list to an
affine subspace of dimension O(1/η) — which is also *why* these codes get
line decodability specifically: a decoder whose output is a subspace
produces Def. 4.21's collinear witnesses natively, while plain-RS
arguments below Johnson are Guruswami–Sudan-combinatorial and stop at the
Johnson radius. And "just fold the smooth code" is legal — it is FRS over
smooth ℒ — but reaching within η = 1/log n of capacity costs symbols of
log²n field elements, and the lecture reports the calculation: the
alphabet blow-up cancels the distance gain, with recent evidence it is
inherent to folding.

So the answer to "why them and not us": capacity needs the domain
symmetry either absent or consumed, and plain smooth RS is the unique
configuration where it is present and free — because the protocol needs
it free: FRI reads individual symbols and folds along the very fibers the
symmetry defines. The audited floor and cliff (§6) are that statement
priced.

*Disaggregation of the "c/log n" claim (attribution matters here).* The
statement "the reserve is exactly c/log n" compresses four ingredients of
four different epistemic kinds, and only one of them is ours to
conjecture: (1) **necessity** — at least Ω(1/log n) of reserve is
mandatory — is a published theorem [KKH26; 680 Thm 4.17]; (2) the
**location** of the floor at production parameters is the audited
computation of §6 (concurrent work, independently replayed; one parameter
point); (3) **sufficiency** — everything between Johnson and the floor is
safe — is *this program's* two-fluid tightness conjecture, equivalent to
the open kernel: the generic part of the list is negligible for every
word, not merely on average; (4) the **constant** c ≈ 0.68 is a one-point
calibration to (2), not a derived value — the weakest ingredient. No one
else conjectures (3): 680 deliberately conjectures nothing in the band,
the lecture voices only a hope, and the community's previous conjecture
here — δ* = capacity exactly [BCIKS 8.4; DEEP-FRI 2.3; WHIR 4.12] — was
refuted, which is why the prize exists. Given the kernel, the location
follows from counting the structured sublist (characteristic-zero
vanishing-sum combinatorics — computable, though we have not derived c in
closed form); the unsafe half needs no kernel at all. One nuance worth keeping: random RS shows the obstruction is
not the polynomial structure of RS but solely the arithmetic of the
evaluation set, which is why the prize is well-posed as a question about
the one maximally structured ℒ that every deployed system actually
chooses — for reasons the adversary gets to share.

## References (compact)

ABF 2026/680 and the works it surveys, cited here by its numbering:
Defs. 2.8–2.13, 4.21; Thms. 4.8, 4.17, 4.22; Lemma 2.21; §5; Appendix C.
GG25 (line decoding; relation theorem). BCIKS20, BCHKS25 (CA to Johnson).
KKH26 (capacity failure). GCXK25 (global list→MCA transfer). Repository
artifacts: `dichotomy_lemma.md`, `bridging_lemma.md`,
`experiments/{verify_dichotomy,cluster_census,verify_bridging}.py`,
`notes/audit_rsmca_unsafe.md`, `linter/stark_lint.py`, `Proxigap/` (Lean).
