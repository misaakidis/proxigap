# Smooth domains do not reach capacity for free: notes for STARK parameter design

> **Superseded (2026-07-18, same day, later):** this note predates the line
> dichotomy, the bridge (B1–B9), the three recorded corrections, and the
> Lean module `Proxigap/LineDecoding.lean`.  The current consolidated
> account is `lines_above_johnson.md`; the object system is `objects.md`.
> In particular §6's ε_ll is now a *secondary* object (see the declared
> fork in `objects.md`), and its "strictly weaker" positioning is
> corrected by the domination lemma (`bridging_lemma.md` B7).  Kept for
> the record; do not cite from here.

*Audience: readers of "Open Problems in List Decoding and Correlated Agreement"
(ABF, ePrint 2026/680) and STARK protocol designers. Notation follows 680
throughout: Λ(𝒞,δ,f) and Λ(𝒞,δ) (Def. 2.8), 𝒞 = RS[𝔽,ℒ,k] over a smooth
evaluation domain ℒ (Defs. 2.11–2.12), interleaved codes 𝒞^{≡m} (Def. 2.9),
ε_ca and ε_mca (Defs. 4.1, 4.3), lines ℱ_lines = {f₁+γf₂}. "Capacity" is
δ_min(𝒞) = 1−ρ+1/n, and J(δ_min(𝒞)) is the Johnson radius.*

Every claim below carries one of three tags. **[proved]** means machine-checked
in Lean 4 (axiom footprint: propext, Classical.choice, Quot.sound, plus
native_decide only where stated). **[audited]** means a finite computation we
replayed independently of its source. **[conjecture]** means exactly that, with
the evidence stated. We have tried to keep the three visibly separate; the
value of this note to a protocol designer depends on that separation.

## 1. Summary

The grand challenges of 680 ask for the largest δ*_𝒞 at which the list stays
below ε*·|𝔽| and the MCA error below ε*. For the smooth domains STARKs
actually use, we believe the answer has a specific shape, and parts of that
shape are already actionable:

1. Below capacity there is a **reserve**: a band of radii where the list
   provably exceeds the budget, so δ*_𝒞 sits at δ_min(𝒞) − Θ(1/log n).
   Theorem 4.17 [KKH26] shows the Ω(1/log n) loss is necessary. Our program's
   working conjecture is that it is also sufficient, with an explicit constant;
   what is unconditional today is a computable **floor**: a radius above which
   the list predicate certifiably fails at production parameters (§3).
2. The transition at the floor is a **cliff**, not a slope: the list grows by
   roughly log₂|𝔽| bits per single increment 1/n of δ. Practical reading: no
   affordable query or out-of-domain-sample budget converts into extra radius
   above the floor. Aggressive parameters past it are not underprovisioned;
   they are on the wrong side of a wall (§4).
3. The lists that force the reserve are not accidents. They carry the
   subgroup symmetry of ℒ (the [KKH26] / Appendix C constructions are the
   extremal examples), and this **structured sublist is invariant under FRI
   folding**, while the unstructured remainder is destroyed by fold
   randomness. An exact folding identity makes this precise and elementary
   (§5).
4. The quantifier a STARK needs may be strictly weaker than the one the grand
   challenges pose. All existing soundness analyses assume a for-all-words
   CA/MCA statement at every round; FRI's fresh per-round challenge suggests a
   **line-annealed** list bound suffices — a new, 680-style definition we
   state in §6, with a proof skeleton and small-scale numerical evidence. We
   checked the literature adversarially; nothing supplies it under another
   name.

Sections 3–6 give the substance; §7 says what a designer can rely on today;
§8 lists status and open problems.

## 2. Setting

Fix 𝒞 = RS[𝔽,ℒ,k], n = |ℒ|, ρ = k/n, with ℒ smooth. Concrete running
parameters, matching deployed systems: KoalaBear p = 2³¹−2²⁴+1, n = 2²¹,
ρ = 1/2, and the 680 budget ε* = 2⁻¹²⁸ measured for the degree-6 extension
code — by Lemma 2.21 equivalently for 𝒞^{≡6} — so the list budget is
ε*·p⁶ ≈ 2^{57.9}.

One bookkeeping identity worth making explicit: soundness statements in the
literature (e.g. 680 Lemma 6.6) charge a term |Λ(𝒞^{≡ℓ},δ)|/|𝔽|, and
extension-field batching turns base-field lists into interleaved lists via
Lemma 2.21. So "list size against ε*·|𝔽|" in the challenge's 𝒞^{≡m} form is
the quantity that actually prices proofs; everything below is stated against
it.

## 3. The floor: where the list predicate certifiably fails **[audited]**

The δ-list of a Reed–Solomon code is parameterized by agreement sets: a
codeword in Λ(𝒞,δ,f) is determined by a set S ⊆ ℒ, |S| = (1−δ)n, together
with interpolation data whose free part has w := |S|−k coordinates (the first
w elementary symmetric functions of S, equivalently its truncated power sums).
A pigeonhole over these w-tuples yields an unconditional list *lower* bound:
at agreement |S| = m₀, some fiber has size at least C(n,m₀)/p^w. The list
predicate |Λ| ≤ ε*·p^e therefore fails whenever

  log₂ C(n,m₀) + 128 > (w + e)·log₂ p,  w = m₀ − k.

This inequality and its consequences appear in a concurrent manuscript
(rs-mca, not peer-reviewed); we replayed its arithmetic independently. For
KoalaBear at n = 2²¹, ρ = 1/2, e = 6: the largest minting agreement is
m₀ = 1116046, i.e. the predicate fails for all

  δ ≥ 1 − 1116046/2²¹ = 0.467828…,

a reserve of 0.0322 ≈ 2⁻⁵ below capacity. The analogous Mersenne-31 row
(e = 4, budget 2⁻¹⁰⁰) gives m₀ = 1116022. Both integers reproduce to printed
precision from the inequality alone; the replay is in our audit note, and a
self-testing calculator recomputes them by bisection (§7). Fitting the
reserve to c/log₂ n at this single audited point gives c ≈ 0.68 — the
candidate constant in the tightness conjecture for Theorem 4.17. We stress
the tag: the floor is audited arithmetic; the c/log n *law* is a conjecture.

Two honest caveats. The floor certifies failure of the *list* challenge — the
necessary condition under any MCA claim at that radius — while the concurrent
manuscript's direct MCA rows rest on one further, not yet replayed, layer.
And Mersenne-31 has no multiplicative smooth domain (2-adicity 1); the circle
transport of its row is likewise not yet replayed.

## 4. The cliff **[audited arithmetic, elementary]**

Differentiating the minting inequality in m₀: each unit step of agreement
changes the margin by log₂ p + log₂(m₀/(n−m₀)) ≈ 31.2 bits at the parameters
above. The audited margins show it directly: +9.16 bits at m₀ = 1116046,
−22.01 bits one step later. The transition from "predicate holds" to
"predicate fails by a wide margin" completes within about 1.5 agreement
steps, i.e. within ±O(1/n) of radius.

This has two design consequences. First, δ*_𝒞 is operationally sharp — the
grand challenge's threshold is crossed essentially at a point, so a
certificate for a specific (𝔽, ℒ, ρ, δ) is meaningful; there is no wide gray
zone. Second, the exchange rate between soundness budget and radius is
hopeless near the floor: 100 extra bits of budget (more queries, more
out-of-domain samples, a larger extension) buy roughly three steps of 1/n in
radius. Above the floor a protocol is not "a few bits short"; below it,
spending bits to *push* δ upward is the one thing bits cannot buy. They buy
security margin at fixed δ, which is what they should be spent on.

## 5. What folding preserves and what it kills **[proved, elementary]**

Write the coefficient split of a codeword ĉ(X) = q̂₀(X²) + X·q̂₁(X²) and the
word split f(x) = f_e(x²) + x·f_o(x²) over ℒ⁽²⁾ = {x² : x ∈ ℒ}. Setting
A = q₀ − f_e and B = q₁ − f_o (functions on ℒ⁽²⁾), a three-case check per
squaring fiber {x,−x} gives, for every f and every codeword c:

  n·(1−Δ(f,c)) = 2·#{y : A(y) = B(y) = 0} + S(f,c),
  S(f,c) = #{y : A(y)² = y·B(y)², (A,B) ≠ (0,0)}.

The first term is agreement of the pair word (f_e,f_o) with a codeword of the
interleaved code IRS[𝔽,ℒ⁽²⁾,k,2] (Def. 2.13) — folding is exactly the
paper's own "s-interleaving = s FFTs of size n/s", run in reverse. The
S-term is the residue: fibers where exactly one of the two points agrees.

The identity separates the two populations in the list. Codewords whose
agreement sets respect the {x,−x} pairing (the [KKH26]/Appendix C words —
note −1 ∈ ℒ for any smooth ℒ of even order, so the pairing is intrinsic)
descend coherently: their structure survives every round, no matter the fold
challenge. This is the sublist that forces the reserve of §3, and no
randomization inside the smooth-domain category removes it — multiplicative
shifts and monomial twists all commute with x ↦ −x. Agreement that does
*not* respect the pairing is billed to S, and S is what a fresh fold
challenge attacks. In this light FRI works *because* its randomness kills
the unstructured population, and has a floor *because* it cannot touch the
structured one. A small observation with possible protocol value: a FRI
verifier already reads both f(x) and f(−x) for every consistency check, so
the statistics that would expose structured cheating words are present in
every transcript at zero extra queries.

## 6. The line-annealed question: the kernel a STARK actually needs **[conjecture]**

Every soundness analysis we could find — BCIKS20, BCHKS25, the round-by-round
treatments, STIR/WHIR-style MCA, 680's own Lemma 6.6 — quantifies over all
words at every round: the round randomness selects a good challenge *under* a
for-all-words CA/MCA hypothesis. We verified this at the level of quantifier
structure, not abstracts. But in FRI the word entering round i+1 is not
adversarial-fresh: it is f_e + γ·f_o for the verifier's uniform γ — a point
on a *line* in the sense of ℱ_lines. The natural weakening, in the exact
style of Definitions 4.1/4.3:

**Definition.** For T ≥ 0, the line-annealed list error of 𝒞 at distance δ is
  ε_ll(𝒞,δ,T) := max over f₁,f₂ of Pr over γ ← 𝔽 [ |Λ(𝒞,δ,f₁+γ·f₂)| > Inv(f₁,f₂,δ) + T ],
where Inv(f₁,f₂,δ) is the γ-invariant list of the line: its structured
sublist (§5), plus the whole list when f₂ ∝ f₁ (a scalar line rescales one
word, so |Λ| is constant along it — and in FRI this degenerate case means
the committed word already carried that list one level up; nothing
amplifies).

**Conjecture.** For RS over smooth ℒ in the band between Johnson and the
floor, ε_ll(𝒞,δ,T) = O(1)/|𝔽| for modest T.

The dichotomy behind this is now a theorem (`dichotomy_lemma.md`, machine-
verified exhaustively at small scale): along a line, each codeword-point
agreement condition is affine in γ — active at one challenge, or at all of
them, and the persistent case holds exactly at zeros of f₂ where the
codeword agrees with f₁. On fold lines the S-condition factors through the
folding identity into two such affine conditions, one per fiber root, so
persistent S-mass is supported exactly on the antipodal-symmetry locus of
the committed word — the structured/generic split is derived, not assumed.
The reduction is also a theorem: ε_ll ≤ N_t·n/(t·T·q), leaving exactly one
open object, the cluster count N_t (codewords whose sporadic agreements
pile up at a single shared challenge). Small-scale evidence (p = 97, one fold level,
exhaustive over all p³ census members): random lines match the all-words
average; a bad word planted at one challenge γ* never elevated any other
challenge in eight of eight trials; the two exceptional line types behave
exactly as Inv predicts.

If the conjecture holds, round-by-round soundness could charge each round
Inv + T against the *line through the committed word* instead of the global
|Λ(𝒞^{≡ℓ},δ)| — with Inv exactly countable. This would be a §5-of-680-style
connection (list decoding ⇄ agreement notions), made line-local: strictly
weaker than the grand challenges, possibly strong enough for protocols. We
checked adversarially for prior art under other names (line-restricted second
moments, derandomized averaging, invariance testing, moment subset-sum
counting); the specific statement appears to be unclaimed.

## 7. What a designer can use today

Three verdict bands are unconditional now, and one is honest advisory. We
packaged them as a small self-testing calculator (`linter/stark_lint.py` in
our repository) whose every printed number traces to a named artifact:

- **δ ≤ δ_min(𝒞)/3**: batch soundness error ≤ (n·δ+1)/|𝔽| — Theorem 4.8
  [AHIV17]; our Lean form proves (n+1)/|𝔽| for any linear code **[proved]**.
- **δ < J(δ_min(𝒞))**: list bound (1−δ)/((1−δ)²−ρ), field-independent, and —
  because two interleaved codewords may differ in a single row, so 𝒞^{≡m}
  has the same distance as 𝒞 — the *same constant for every interleaving
  arity m*: the grand list challenge in its own 𝒞^{≡m} form, answered
  affirmatively below Johnson **[proved]**. This certifies the list side;
  the unconditional protocol-error number above remains deep-regime only.
- **δ ≥ the §3 floor**: the list predicate fails; parameters here are broken,
  not aggressive **[audited]**.
- **Between Johnson and the floor**: nothing unconditional exists in either
  direction — this band *is* the open problem. The calculator prints
  δ_min(𝒞) − 0.68/log₂ n as a design target, flagged as conjecture.

The floor also yields a free regression suite: the structured words are
constructive, so implementations running aggressive δ can be tested against
generated adversarial words rather than folklore.

## 8. Status ledger and open problems

Proved (Lean, standard axioms): the folding identity and its iteration; the
below-Johnson list bounds for all interleaving arities; the deep-regime batch
soundness number; the equivalence of the per-round S-form kernel with the
max-fiber form (the direction protocols need holds by rung induction).
Audited: the KoalaBear and M31 list-row floors, to printed precision,
independently of their source. Conjectured, with stated evidence: the
structured-plus-generic decomposition with its c/log n law; the line-annealed
bound of §6.

Open, in what we believe is increasing order of value to this community:
(i) replay of the direct MCA rows at the floor, closing the gap between the
list and MCA challenges there; (ii) the root-clustering count behind ε_ll,
even at one fold level; (iii) a round-by-round soundness proof for a
FRI-style protocol charging Inv + T per round — which would decouple STARK
soundness in the open band from the grand challenges entirely, while making
the reserve and its cliff the permanent, quantified boundary of safe
parameters.

---

*Artifacts: Lean development (zero sorry; theorem names cited above), audit
note with the replayed floor arithmetic, the parameter calculator with
self-test, and the line-annealing experiment script. All in the repository
accompanying this note.*
