# The bridging lemma: from the cluster count to line decodability, hence to MCA

*2026-07-18. Status: Lemmas B1–B2 [THEOREM, elementary]; Theorem B3 combines
them with 680 Thm. 4.22 (GG25), quoted as a black box. Verified:
`experiments/verify_bridging.py` — part A exhaustive over all 17³ codewords
at p = 17 (data-structure and inequality checks across 33 lines); part B
non-trivial firing at p = 97, n = 8, where a scalar line forces
G_max = 97 > bound = 1 and the lemma's prescribed witness (the family
interpolated from a degenerate subset) covers all 97 challenges. Completes
the [pending] step of `line_decoding_lens.md` §3. Notation: 680 / GG25.
Lean: machine-checked in `Proxigap/LineDecoding.lean`, standard axioms
only — B1 with sharp constants, B3's composite, B2 in a strengthened
MCA-endpoint form (scalar lines ≤ 1/|𝔽|, no list hypothesis), B4
(slope extraction, intersection cap, concentration), B5 (same-challenge
cap, triple rigidity — RS instance via `RSCode_agreement_le`), B7, B10
(translation invariance; up-to-translation kernel), and the B8 core (the
annealed benchmark `card_agree_ge_le : #{g : agr(g,u) ≥ m} ≤ C(n,m)q^{n−m}`
the per-(c,γ) generator count `card_generators_cluster_le`, and the full
half-quenched moment `sum_generators_cluster_le` — B8 is now entirely
machine-checked).  Prose-only: B6 (narrative). B9 fully Lean: `twotier_components` (`Proxigap/TwoTier.lean`) + `twotier_collapse` (`Proxigap/TwoTierCollapse.lean`).*

## Setting

𝒞 = RS[𝔽,ℒ,k] ⊆ 𝔽ⁿ (only linearity and the counting facts below are used),
q = |𝔽|, δ ∈ (0,1), a₀ := ⌈(1−δ)n⌉. For a line γ ↦ f₁ + γ·f₂ put

  Z := {x : f₂(x) = 0},  P(c) := #{x ∈ Z : c(x) = f₁(x)},
  spor_γ(c) := #{x ∉ Z : c(x) = f₁(x) + γ·f₂(x)},

so that agreement of c with the γ-th line point is P(c) + spor_γ(c), each
x ∉ Z contributes to spor at exactly one γ (dichotomy Lemma 1), and hence
Σ_γ spor_γ(c) = n − |Z| (dichotomy Lemma 2). For integers t ∈ [1, a₀−1]:

  N_t := #{c ∈ 𝒞 : ∃γ, spor_γ(c) ≥ t}   (the cluster count),
  L_pers(θ) := #{c ∈ 𝒞 : P(c) ≥ θ}      (persistent list; = 0 if |Z| < θ,
                                          and ≤ |Λ(𝒞, 1−θ/n, f₁)| always).

Recall (680 Def. 4.21): 𝒞 is (δ, α, β)-line-decodable if for every f₁, f₂
and every U: 𝔽 → 𝒞 with Pr_γ[Δ(f₁+γf₂, U(γ)) ≤ δ] ≥ α there are u₁, u₂ ∈ 𝒞
with Pr_γ[U(γ) = u₁ + γu₂] ≥ β. (680 Thm. 4.22): (δ, α, (n+1)/q)-line
decodability implies ε_mca(𝒞, δ) ≤ α.

## Lemma B1 (non-degenerate lines)

Fix a line and t ∈ [1, a₀−1]. Then for every U: 𝔽 → 𝒞, letting
G := {γ : Δ(f₁+γf₂, U(γ)) ≤ δ}: if

  |G| > N_{t+1} · ⌊(n−|Z|)/(t+1)⌋ + n · L_pers(a₀ − t),

then some u₁, u₂ ∈ 𝒞 (u₂ = 0 allowed) satisfy U(γ) = u₁ + γu₂ for at least
n+1 challenges. Consequently 𝒞 is (δ, α, (n+1)/q)-line-decodable on this
line for α := (N_{t+1}·⌊(n−|Z|)/(t+1)⌋ + n·L_pers(a₀−t) + 1)/q.

*Proof.* Partition the codewords U uses on G by their persistent mass:
𝒫 := {c : P(c) ≥ a₀ − t} and 𝒮 := its complement. |𝒫 ∩ U(G)| ≤ L_pers(a₀−t)
by definition. A codeword c ∈ 𝒮 serving γ ∈ G has spor_γ(c) ≥ a₀ − P(c) ≥
t+1; hence c is counted by N_{t+1}, and since Σ_γ spor_γ(c) = n − |Z|, it
serves at most ⌊(n−|Z|)/(t+1)⌋ challenges of G. Now suppose no pair (u₁,u₂)
matches U on n+1 challenges. In particular no *constant* family does, i.e.
every codeword appears as U(γ) at most n times; so the 𝒫-class covers at
most n·L_pers(a₀−t) challenges, the 𝒮-class at most
N_{t+1}·⌊(n−|Z|)/(t+1)⌋, and |G| is at most the stated bound —
contradiction. Since 𝒞 is linear, u₂ = 0 ∈ 𝒞 makes the constant family a
legitimate witness, so the escape clause is exactly Def. 4.21's conclusion
with β = (n+1)/q. ∎

Two readings of the hypothesis. The 𝒮-term is the open cluster count of
`dichotomy_lemma.md` §6–7 (census evidence: annealed). The 𝒫-term is a list
bound on the *generator itself*, restricted to Z: it vanishes unless
|Z| ≥ a₀ − t — i.e. unless f₂ vanishes on nearly a (1−δ)-fraction of the
domain. On FRI lines f₂ = f_o, so the 𝒫-term activates only for committed
words that are antipodally symmetric on ≈ (1−δ)n fibers: the structured
sector, once more.

## Lemma B2 (degenerate lines: f₂ = s·f₁, including s = 0)

On a line with f₂ = s·f₁, 𝒞 is (δ, α, (n+1)/q)-line-decodable for
α := (|Λ(𝒞,δ,f₁)|·(n+1) + 2)/q.

*Proof.* For γ with 1+γs ≠ 0, Δ(f₁+γf₂, U(γ)) = Δ((1+γs)f₁, U(γ)) =
Δ(f₁, U(γ)/(1+γs)), because multiplying both words by the unit (1+γs)
preserves the agreement set pointwise. So for every γ ∈ G except possibly
γ = −1/s, the codeword c_γ := U(γ)/(1+γs) lies in Λ(𝒞,δ,f₁). If
|G| ≥ αq ≥ |Λ(𝒞,δ,f₁)|·(n+1) + 2, pigeonhole gives one c₀ ∈ Λ(𝒞,δ,f₁) with
c_γ = c₀ for at least n+1 challenges; on those, U(γ) = (1+γs)·c₀ =
c₀ + γ·(s·c₀), the affine family (u₁,u₂) = (c₀, s·c₀). (s = 0 degenerates
to the constant family.) ∎

This is Proposition 5(iii) of the dichotomy lemma resolved rather than
excused: the q-scaling of the cluster count on scalar lines is harmless
because the scaling automorphism supplies the collinear witness directly,
at the price of one |Λ(𝒞,δ)| factor.

## Theorem B3 (composition: conditional MCA above Johnson)

Let t ∈ [1, a₀−1], and suppose uniformly over lines: N_{t+1} ≤ N̄ on lines
with f₂ ∉ 𝔽·f₁, and let L̄ := |Λ(𝒞, δ+t/n)| (which dominates every
L_pers(a₀−t)) and L := |Λ(𝒞,δ)|. Then by Lemmas B1–B2 and 680 Thm. 4.22:

  ε_mca(𝒞, δ) ≤ ( N̄·⌊n/(t+1)⌋ + n·L̄ + 1 ) / q.

*(Sharpened 2026-07-18, by the Lean form of B2: scalar lines cost 1/q
unconditionally — `mcaBadFrac_le_of_scalar` — so the L·(n+1) branch of the
earlier display is gone, and the L = |Λ(𝒞,δ)| input disappears from the
composite entirely.  The earlier bound was true but weaker.)*

*Remarks.* (i) Nothing here is conditioned on δ < Johnson: the inputs are
counting facts and Thm. 4.22, which holds for all δ (confirmed in the prize
lecture's Q&A; curves need dn+1 in place of n+1). (ii) The bound consumes
exactly TWO inputs: the list size L̄ at radius δ + t/n — the *list* grand
challenge — and the cluster count N̄ — the line-local object this program
isolated (by B7, itself at least as strong as the list challenge at
radius 1 − t/n). In the prize regime (ε* = 2⁻¹²⁸, q the line field), the
conditional conclusion ε_mca ≤ (N̄·⌊n/(t+1)⌋ + n·L̄ + 1)/q is negligible
precisely when the list challenge holds at δ + t/n and N̄ is at most
comparable to L̄. The census
evidence (annealed N_t, all structure in the degenerate class) is evidence
for the stronger statement N̄ ≪ L̄. (iii) The lemma is code-agnostic; RS
enters only through the census evidence and through where the window
t ∈ (k, a₀−|Z|−1] is non-empty.

## Lemma B4 (slope extraction; cluster concentration) [THEOREM, elementary]

Let m₂ := max_{u∈𝒞} agr(f₂, u) — an invariant of f₂'s coset, since the
maximizer shifts with any codeword translation.

(i) *(Slope extraction.)* If (c₁, γ₁, S₁) and (c₂, γ₂, S₂) are clusters at
distinct challenges (S_i ⊆ ℒ∖Z the sporadic agreement sets, |S_i| ≥ t),
then u := (γ₁−γ₂)⁻¹(c₁−c₂) ∈ 𝒞 agrees with f₂ on all of S₁∩S₂; hence
|S₁∩S₂| ≤ m₂, and since |S₁∩S₂| ≥ 2t − (n−|Z|), two distinct-challenge
t-clusters force m₂ ≥ 2t − (n−|Z|).

(ii) *(Concentration.)* If 2t − (n−|Z|) > m₂, every cluster of size ≥ t
lies at a single challenge γ*, and N_t ≤ |Λ(𝒞, 1−t/n, f₁+γ*·f₂)| — a list
quantity.

(iii) *(Line decodability with no cluster hypothesis.)* If t ≤ a₀−1 and
2(t+1) − (n−|Z|) > m₂, the line is (δ, α, (n+1)/q)-line-decodable with
α = (n·L_pers(a₀−t) + 2)/q. At the top of the window (t = a₀−|Z|−1) the
condition reads m₂ + |Z| < 2a₀ − n − O(1) ≈ n(1−2δ).

*Proof.* (i) On S₁∩S₂: c₁ = f₁+γ₁f₂ and c₂ = f₁+γ₂f₂, so c₁−c₂ =
(γ₁−γ₂)f₂ there; u is a codeword by linearity. (ii) is (i) applied
pairwise. (iii) rerun B1's proof: a non-persistent codeword serves a
challenge only via a (t+1)-cluster, and by (ii) all such clusters share one
γ*; so G∖{γ*} is served by the persistent class, and if no codeword serves
n+1 challenges (constant family — a legitimate witness), |G| ≤
n·L_pers(a₀−t) + 1. ∎

*Sharpness.* The threshold constant cannot be improved: whenever
m₂ ≥ 2t − (n−|Z|), take f₂ agreeing with a codeword u on a set of that
size and plant c₁, c₂ = c₁ − (γ₁−γ₂)u; the verification script's
construction realizes this and — instructively — the planted pair
spontaneously extends to a full collinear family covering every challenge,
i.e. above the threshold the only way to populate many challenges is the
Inv class, as B5 predicts.

*Regime caveat (correction, recorded 2026-07-18 after the second lit
sweep's regime numbers prompted a re-check).* m₂ ≥ k unconditionally: any
k points of f₂ interpolate to a codeword. So the top-of-window condition
m₂ + |Z| < n(1−2δ) forces δ < (1−ρ)/2, and (1−ρ)/2 < 1−√ρ for every rate
((1−√ρ)²/2 > 0). **The concentration regime of (ii)/(iii) lies strictly
below the Johnson radius.** B4 therefore does not close any case of the
above-Johnson problem; what it does is (a) recover the classical
half-distance concentration mechanism (RVW/BCIKS-style "≤ 1 bad
challenge") inside this framework, and (b) *explain* the (1−ρ)/2 barrier:
it is exactly the trivial interpolation floor of coset agreement. Above
Johnson the surviving content of B4 is part (i) alone — distinct-challenge
clusters share at most m₂ points, i.e. are separated by ≥ (t−k) − e₂
points where e₂ := m₂ − k ≥ 0 is the generator's *excess* coset agreement
— together with B5's rigidity. The line invariant that matters above
Johnson is e₂, not m₂.

## Lemma B5 (triple rigidity) [THEOREM, elementary]

(i) Two distinct clusters at the same challenge share at most k−1 points
(degree-<k polynomials agreeing on k points are equal).

(ii) If a k-subset T ⊆ ℒ∖Z lies in cluster sets at three (or more)
pairwise-distinct challenges, then all clusters containing T at distinct
challenges belong to one affine family c = u₀ + γ·u, where u agrees with
f₂ on T: the slopes u₁ⱼ all agree with f₂ on T, hence with each other on
k points, hence are equal as codewords.

(iii) Consequently each k-subset of ℒ∖Z lies in at most one cluster per
challenge, and in clusters at more than two distinct challenges only
within a single family. Double counting gives the unconditional (but
exponentially lossy in the mid-window) family-free bound
N_t ≤ 2·C(n−|Z|, k)/C(t, k).

## Corollary B6 (the line dichotomy; the open problem narrowed)

The cluster structure of a line is invariant under codeword translation
(f₁, f₂) ↦ (f₁−w, f₂−v), c ↦ c−w−γv, which preserves all agreement sets
pointwise; so a line's difficulty is a function of the two cosets only.
Every line with f₂ ∉ 𝔽·f₁ then falls into one of two cases:

- **Far generator** (m₂ + |Z| < n(1−2δ) − O(1)): Lemma B4(iii) applies —
  line decodability with α = (n·L_pers + 2)/q, and the cluster count
  dissolves into list quantities. No open input beyond the list challenge.
- **Near generator** (m₂ + |Z| ≥ n(1−2δ) − O(1)): translating f₂ to a
  minimal-weight coset leader e (wt(e) = n − m₂) gives an equivalent line
  whose zero set has size m₂ and whose sporadic domain has size n − m₂ ≲
  2δn + |Z|. The cluster problem for such lines — generator coset-close to
  the code, pressure concentrated in the persistent/restricted-domain
  sector — is the remaining open case.

**Correction to the paragraph above (same day):** by the regime caveat in
B4, the far-generator case is *empty* above the Johnson radius (m₂ ≥ k
makes m₂ + |Z| < n(1−2δ) unsatisfiable there), and "coset weight ≲ 2δn"
holds for *every* word when δ ≥ (1−ρ)/2 — so the dichotomy narrows the
above-Johnson problem not at all. What the coset viewpoint does deliver
above Johnson: (a) the correct line invariant is the excess
e₂ = m₂ − k ∈ [0, n−k], with random generators having e₂ = O(log_q n) and
the census's annealed behavior; (b) distinct-challenge clusters are
pairwise separated by ≥ (t−k) − e₂ points (B4(i)) and triple-rigid (B5) —
any counterexample population is an almost-design of pairwise-scattered
sets carrying parallel syndromes; (c) the recursion narrative stands in
weakened form: large e₂ means the generator has unusually high agreement
with the code, and for FRI lines (f₂ = r_o) that is a proximity statement
about the odd part one fold down — a dial for the descent induction, not
a closed case. The half-distance mechanism recovering exactly δ < (1−ρ)/2
is a sanity anchor: the framework reproduces the classical regime and
locates the barrier at the interpolation floor.

Verification: `experiments/verify_concentration.py` — all 17³ codewords at
p = 17: slope/cap on ~12000 distinct-challenge pairs, concentration
wherever applicable, tightness construction, and triple rigidity fired on
hundreds of k-subsets at ≥ 3 challenges, all collinear as predicted.

## Lemma B7 (domination: cluster counts contain single-word lists) [THEOREM, one line]

For every f ∈ 𝔽^ℒ, every t, and any f₂ with Z(f₂) = ∅ and f₂ ∉ 𝔽·f: on the
line (f, f₂), every codeword of Λ(𝒞, 1−t/n, f) is a γ = 0 cluster with all
agreement sporadic, so N_t ≥ |Λ(𝒞, 1−t/n, f)|. Hence a uniform cluster
bound implies the list grand challenge at radius 1−t/n: **the cluster
problem dominates list decoding at reduced radius; it does not evade it.**
Its added value over a list bound is what B1–B3 extract from it —
sufficiency for MCA, which a list bound alone is not known to supply
(680 §5).

**Correction #3 (recorded 2026-07-18, found by self-audit via B7).** The
draft note's §7 benchmark was stated top-field-only:
N_t ≤ poly·max(1, C(n−|Z|,t)·q^{k+1−t}) with q the line field. B7 refutes
this form when 𝔽 is an extension: base-field structured words — the
audited floor's words — carry lists ≥ 2⁵⁸ at agreement t = 1116046, where
the p⁶-annealed term is astronomically below 1; since RS[𝔹,ℒ,k] ⊆
RS[𝔽,ℒ,k] for intermediate fields ℒ ⊆ 𝔹 ⊆ 𝔽, these lists are cluster
populations of extension-field lines. The benchmark must therefore be
**subfield-aware**: with A_𝔹(t) := C(n−|Z|,t)·|𝔹|^{k+1−t},

  N_t ≤ poly(n) · max(1, max over intermediate fields 𝔹 of A_𝔹(t)).

Consistency: at the audited point the floor's pigeonhole count is exactly
A_p(t)/p, below the 𝔹 = 𝔽_p term; the KKH near-capacity counts sit far
below A_p at their radius (checked in magnitude at s = 128). This is the condensate reappearing as subfield populations: the two-fluid
correction applied to our own object.

*Two-tier census (executed same day; `experiments/two_tier_census.py`).*
Over 𝔽₂₈₉ = 𝔽₁₇[θ] with base-field words, an exact decomposition makes the
second tier computable without extension enumeration: a cluster at
challenge γ₀+θγ₁ (γ₁ ≠ 0) is precisely a pair (base-line cluster at γ₀) ×
(member v of Λ(𝒞_𝔹,·,f₂)) on the shared set, and forms the affine family
u₀ + γ·v — the B4 slopes made visible, spot-verified with genuine 𝔽₂₈₉
arithmetic. Findings: random generators produce zero extension-challenge
families above the extension cutoff (P1 ✓); planted-e₂ generators elevate
them (5–6× at t = 4–5), though below the pre-registered magnitude at t = 6
(0–1 vs ~10 predicted — the estimate wrongly assumed random base clusters
align with T_u; recorded); a joint plant produces a structured family at
joint size 10 where A_𝔽(10) ≈ 1.4·10⁻¹¹ — the correction-#3 phenomenon in
vitro: eleven orders above the top-field benchmark, within poly of the
subfield-aware one.

## Lemma B8 (half-quenched moment: B7 is tight for almost all generators) [THEOREM, elementary]

Fix ANY f₁ ∈ 𝔽ⁿ and t ≥ 1.  Then, summing over all generators,

  Σ_{f₂} #{c ∈ 𝒞 : ∃γ ≠ 0, spor_γ(c) ≥ t+1} ≤ qⁿ · C(n, t+1)·q^{k−t},

i.e. E_{f₂}[off-zero cluster count] ≤ A(t+1), the annealed benchmark.
Moreover the γ = 0 cluster class is contained in Λ(𝒞, 1−(t+1)/n, f₁) for
every f₂, and Pr_{f₂}[Z(f₂) ≠ ∅] ≤ n/q.  Hence for every f₁, every s ≥ 0,
and all but a (q^{−s} + n/q)-fraction of generators f₂:

  cluster class(t+1) ≤ |Λ(𝒞, 1−(t+1)/n, f₁)| + A(t+1)·q^s,
  and L_pers(θ) = 0 for every θ ≥ 1.

*Proof.* A pair (c, γ ≠ 0) with a (t+1)-cluster forces f₂ to agree with
the fixed word (c−f₁)/γ on some (t+1)-set: at most C(n,t+1)·q^{n−t−1}
generators per pair; sum over q^k·(q−1) pairs and apply Markov.  At γ = 0
sporadic agreement is agreement with f₁ itself, off Z.  Z ≠ ∅ is a union
bound over coordinates. ∎

*Reading.* The domination lemma B7 is an **equality up to annealed slack
for almost every generator**: all quenched difficulty of the cluster count
beyond the base word's own list is confined to a q^{−s}-sparse exceptional
set of generators.  Fed into the per-line theorem (Lean:
`mcaBadFrac_le_of_line_classBounds`), for every f₁ and almost all f₂ the
line's MCA bad fraction is at most ((L₁ + A(t+1)·q^s)·⌊n/(t+1)⌋ + 1)/q
with L₁ := |Λ(𝒞, 1−(t+1)/n, f₁)| — the single-word list challenge.  For
FRI: an adversary must plant an *exceptional* odd part; characterizing the
exceptional set (large e₂ is the known entry point) is what remains of the
kernel on this slice.  This is annealed-in-f₂ — it relocates the kernel,
it does not close it: the kernel is now exactly the exceptional set's
census.  Numerics: `experiments/verify_halfquenched.py` — E ≈ 53.5 vs
A = 70 at p = 17 for both adversarial and random f₁; the γ = 0 class
equals f₁'s list exactly, every trial.

## Proposition B9 (two-tier decomposition, any extension degree) [THEOREM, elementary]

Let 𝔽/𝔹 be a field extension with basis θ₀ = 1, θ₁, …, θ_{e−1}, let
f₁, f₂ : ℒ → 𝔹 be base-valued with f₂ ∉ 𝔹·f₁ arbitrary, and let t ≥ k.
Write a codeword of RS[𝔽,ℒ,k] in components, c = Σ_j θ_j·c_j with
c_j ∈ RS[𝔹,ℒ,k], and a challenge γ = Σ_j γ_j·θ_j.  If c carries a
(t+1)-cluster at γ on agreement set S, then componentwise on S (valid
because f₁(x), f₂(x) ∈ 𝔹 makes γ·f₂(x) have components γ_j·f₂(x)):

  c₀ = f₁ + γ₀·f₂ on S    (a base-line cluster at challenge γ₀), and
  c_j = γ_j·f₂ on S for every j ≥ 1.

Since |S| ≥ t+1 > k: every c_j with γ_j = 0 vanishes identically, and all
v_j := c_j/γ_j with γ_j ≠ 0 agree pairwise on S, hence equal one codeword
v ∈ Λ(𝒞_𝔹, 1−(t+1)/n, f₂).  Therefore, unless γ ∈ 𝔹 (a base challenge),

  c = c₀ + (γ − γ₀)·v :

**every extension-challenge cluster lies on an affine family whose slope
is a member of the generator's own base-field list.** ∎

*Consequence.* The extension-field cluster problem for base-valued words
reduces to base-field data — base-line clusters and Λ(𝒞_𝔹,·,f₂) — which
*proves* the stratification behind the subfield-aware benchmark
(correction #3) instead of conjecturing it; the two-tier census
(`experiments/two_tier_census.py`) is its exhaustive quadratic-case check,
including the 𝔽₂₈₉ arithmetic spot-verification.

## Lemma B10 (translation invariance; the kernel lives on coset-leader lines) [THEOREM; Lean]

`mcaBadFrac` is invariant under translating either word of a line by a
codeword: (f₁, f₂) ↦ (f₁ − w, f₂ − v) shifts the combination by the
codeword w + γ·v and every witness shifts with it (Lean:
`mcaBadFrac_translate`, `agreesOn_sub_mem_iff`,
`pairAgreesOn_translate_iff`; exact bad-SET equality confirmed on random
and adversarial lines, `experiments/verify_translation.py`).

Why this is necessary and not cosmetic: **the kernel as previously stated
— quantified over all lines — is provably unsupplyable.**  A generator
near a codeword (f₂ = v + small) carries the family c₀ + γ·v: ≈ |𝔽|
cluster codewords at any threshold up to the generator's own agreement
with v (measured: 16 = q−1 clusters vs annealed 0.097 at p = 17).  Those
clusters are MCA-harmless — each comes with the pair witness (c₀, v), and
the measured bad set of such a line is a single challenge (the γ = 0 /
S = univ artifact; prediction amended from "empty" after the first run,
misprediction recorded in the script header).  Translation to coset
leaders removes the family entirely (measured: 0 clusters after
translating).  So the corrected supply target is:

  **LineKernel on one representative per translation class** — Lean:
  `mcaErrorLE_of_lineKernel_upToTranslation`, same sharp ε.

This also re-reads B8's exceptional set: near-codeword generators — the
large-e₂ entry point — are exactly the translation-removable part.  What
survives translation is a coset-leader generator of small support, whose
zero set is large: the pressure moves to the persistent/restricted-domain
sector, the descent shape, now with the reduction formalized.

*Attribution (lit sweep #3, `notes/lit_sweep3_mixed_coset_subset.md`).*
The single-word fact — translating a received word by a codeword preserves
its distance to a linear code — is classical folklore (standard-array /
coset-leader decoding); we claim no novelty there.  B10's claim is scoped
to: the invariance of the LINE's MCA bad set under translating either
word, the re-reading of B8's exceptional set as translation-removable,
and the Lean supply theorem `mcaErrorLE_of_lineKernel_main`.  The sweep
verified (full-text grep of BCIKS20; BCHKS25/Hab lemma inspection; GG25
and 2025–26 concurrents) that no CA/MCA/FRI soundness proof performs the
two-word translation reduction or restricts hypothesis supply to
coset-leader representatives — [NOT FOUND] as a package.

*Complementarity (review finding, same day).* Translation does NOT repair
scalar lines: on (f₁, s·f₁) with a listy base word the family
(1+γs)·Λ(δ,f₁) survives every translate (c ↦ c + w + γ·v carries the
translated line's clusters back to scaled list members).  Conversely the
scaling automorphism (B2) does not repair near-codeword generators.  The
two carve-outs are independent, and the capstone Lean theorem
`mcaErrorLE_of_lineKernel_main` includes both: scalar lines cost 1/q
unconditionally, and every non-scalar line needs the class bounds only at
some codeword translate.  **That hypothesis is the exact supply target of
the subfield-aware conjecture.**

## Lemma B2⁺ (near-code generators: proximity-loss companion to B2) [PROPOSED, elementary]

*(Naming: the MCA ladder is B1–B10; the numeral "B11" is taken by the
MDS-coset block below, so this companion to B2 is **B2⁺**. It resolves the
near-generator branch left open in B6, at the cost of a proximity loss.)*

**Definitional prerequisite — a two-radius MCA error.** Say 𝒞 has
ε_mca(𝒞, δ_in → δ_out) ≤ ε if for every line and every U: whenever a line
point f₁+γf₂ is (S, δ_in)-close to the code, the generators f₁, f₂ are both
(S′, δ_out)-close on a common S′ ⊆ S — for all but an ε-fraction of γ. The
repo's `mcaBadFrac` / `MCAErrorLE` is the single-radius case δ_out = δ_in;
B2⁺ is intrinsically two-radius (the (δ, 2δ)-CA shape already present in
`Proxigap/ProximityGap.lean`).

**Lemma.** Let f₂ have distance w/n to the code: w := n − m₂ = wt(e), where
e is a minimal coset leader and v ∈ 𝒞 with f₂ = v + e. Then on every line
with this generator,

  ε_mca(𝒞, δ → δ + w/n) = 0.

*Proof.* Translate f₂ by its near codeword v (B10 invariance,
(f₁, f₂) ↦ (f₁, e)); the MCA bad set is unchanged. Fix γ and suppose the
point f₁ + γe is (S, δ)-close to some c ∈ 𝒞, |S| ≥ (1−δ)n. On
S′ := S ∖ supp(e), of size |S′| ≥ (1 − δ − w/n)n, we have e = 0, so
f₁ = f₁ + γe = c there, and e = 0 (the zero codeword) there. Thus both
generators agree with codewords (c and 0) on the *same* set S′ of size
≥ (1 − (δ + w/n))n — they are (S′, δ + w/n)-close. This holds for every γ,
so no challenge is exceptional. ∎

*Reading.* B2⁺ is to near-code generators what B2 is to scalar generators:
a structural reduction supplying the MCA conclusion directly, here by paying
dist(f₂, 𝒞) in radius. With the ladder it gives a three-way split of the
non-degenerate lines by the generator's excess agreement e₂ := m₂ − k:

- **scalar** (f₂ ∈ 𝔽·f₁): B2 — ε_mca ≤ 1/q, no loss;
- **near-code** (small w, i.e. large e₂): B2⁺ — ε_mca = 0 at loss w/n;
- **far / generic** (small e₂ = O(log_q n)): B8 — annealed for all but a
  q^{−s} fraction.

So the class-bound kernel (B1/B3) is needed only for generators of
*moderate* excess agreement whose agreement set is subgroup-structured — the
residual middle band, smaller than "all coset-leader lines" (B10). This
resolves the near-generator branch B6 left open: it was "open" only because
the single-radius tool cannot express the proximity-loss escape. The
near-code hardness the certification probe (sweep #4) flagged is a tool
artifact, not MCA hardness. The loss w/n is small exactly when the generator
is near the code (the regime where near-code lines matter); for far
generators w/n ≈ 1−ρ is large and B2⁺ is vacuous — precisely where B8 takes
over.

*Status.* [PROPOSED] — elementary, proof above; NOT yet formalized. Lean
needs the two-radius `mcaBadFrac` / `MCAErrorLE` (single-δ at present); the
(δ, δ+loss) shape mirrors the RVW (δ, 2δ)-CA in
`Proxigap/ProximityGap.lean`. Cross-ref: `lines_above_johnson.md` §7.6.

## MDS-coset / seed slices B11–B22

*Namespace:* distinct from MCA ladder B1–B10. **Open:** constant-rate high-band
and \(W>\tau\). B22 closes bounded-\(k\) \(W=2\) at \(t=k+2\). Focus:
[`notes/Nt_attack.md`](notes/Nt_attack.md), [`objects.md`](objects.md) § Prize focus.

## Lemma B11 (weak cluster bound for \(t>m_2\)) [THEOREM, elementary]

Let \(m_2:=\max_{u\in\mathcal C}\mathrm{agr}(f_2,u)\) and \(M:=n-|Z|\). For every
integer \(t>m_2\),
\[
N_t\;\le\;\binom{M}{t}.
\]

*Proof.* If two pairs \((c_i,\gamma_i)\) with \(\gamma_1\neq\gamma_2\) both agree
with the line on the same \(T\subseteq\mathcal L\setminus Z\),
\(\lvert T\rvert=t\), then \((\gamma_1-\gamma_2)^{-1}(c_1-c_2)\) agrees with
\(f_2\) on \(T\), so \(t\le m_2\) — contradiction. Thus each \(T\) of size \(t\)
lies in at most one pair's agreement set. Therefore
\[
\sum_{c,\gamma}\binom{\mathrm{spor}_\gamma(c)}{t}
\;\le\;\binom{M}{t}.
\]
Whenever \(\mathrm{spor}_\gamma(c)\ge t\) one has \(\binom{\mathrm{spor}}{t}\ge 1\),
so the left side is at least \(\#\{(c,\gamma):\mathrm{spor}_\gamma\ge t\}\ge N_t\). ∎

*Reading.* Compare \(A_{\mathbb F}(t)=\binom{M}{t}q^{k+1-t}\): B11 is
\(N_t\le A_{\mathbb F}(t)\cdot q^{t-k-1}\). Sharp (gap 1) at \(t=k+1\) when
\(e_2=0\) (so \(m_2=k\)); loses a large \(q\)-power past the annealed cutoff
in the prize band. Does **not** close the open kernel; upgrades B4–B5 from
design constraints to a concrete \(N_t\) upper bound in the \(t>m_2\)
window. Verified: `experiments/verify_A2_partial.py`. Attack plan:
`notes/Nt_attack.md` §A.2 (seed-extension to kill the \(q\)-gap = A2.c).

## Lemma B12 (seed bound, \(e_2=0\)) [THEOREM, elementary]

Assume \(m_2=k\) (i.e. \(e_2=0\): no codeword agrees with \(f_2\) on \(k+1\)
points) and \(Z=\mathrm{supp}\) zeros of \(f_2\), \(M=n-|Z|\). Then every
\((k+1)\)-subset \(D\subseteq\mathcal L\setminus Z\) determines a **unique**
pair \((P,\gamma)\in\mathcal C\times\mathbb F\) with \(P=f_1+\gamma f_2\) on
\(D\) (full-rank \([\mathrm{Vandermonde}\mid f_2]\) by \(e_2=0\)). These seeds
partition by their extended sporadic agreement:
\[
\sum_{c\in\mathcal C}\sum_{\gamma\in\mathbb F}
\binom{\mathrm{spor}_\gamma(c)}{k+1}
\;=\;
\binom{M}{k+1}.
\]
Consequently, for every \(t\ge k+1\),
\[
N_t
\;\le\;
\#\{(c,\gamma):\mathrm{spor}_\gamma(c)\ge t\}
\;\le\;
\frac{\binom{M}{k+1}}{\binom{t}{k+1}}
\;=\;
\frac{\binom{M}{t}}{\binom{M-k-1}{t-k-1}}.
\]

*Proof.* First display: each of the \(\binom{M}{k+1}\) seeds maps to a unique
\((c,\gamma)\), and every \((k+1)\)-subset of a sporadic agreement set arises.
Second: \(\binom{s}{k+1}\ge\binom{t}{k+1}\) for \(s\ge t\), so the sum
restricted to \(\mathrm{spor}\ge t\) is \(\ge\binom{t}{k+1}\) times the number
of such pairs; rearrange. The binomial identity
\(\binom{M}{k+1}/\binom{t}{k+1}=\binom{M}{t}/\binom{M-k-1}{t-k-1}\) is
standard. ∎

*Reading.* Strictly stronger than B11: improves by
\(\binom{M-k-1}{t-k-1}\). Versus annealed
\(A_{\mathbb F}(t)=\binom{M}{t}q^{k+1-t}\), the remaining gap factor is
\[
\frac{N_t^{\mathrm{(bound)}}}{A_{\mathbb F}(t)}
\;\le\;
\frac{q^{t-k-1}}{\binom{M-k-1}{t-k-1}}.
\]
Equals \(1\) at \(t=k+1\); for \(t=k+2\) and \(q>M-k-1\) (usual RS) still
\(\gg 1\) — **does not close the prize cutoff**. At large \(t\) near
half-distance the binomial wins and the bound beats annealed (vacuous for
MCA above Johnson).  

*Coset rephrase.* As \((c,\gamma)\) varies, \(f_1+\gamma f_2-c\) runs through
the coset \(f_1+(\mathrm{RS}_k+\langle f_2\rangle)\). Hence
\(\#\{(c,\gamma):\mathrm{spor}\ge t\}\) equals the number of weight
\(\le M-t\) vectors in that coset (on \(\mathcal L\setminus Z\)). B12 is a
purely combinatorial Markov on the seed partition of that coset; the open
kernel is still the low-weight coset enumerator with the \(q^{k+1-t}\)
factor restored. Verified: `experiments/verify_A2_seed.py` (identity +
bound, \(e_2=0\) samples).

## Lemma B13 (seed bound, general \(e_2\)) [THEOREM, elementary]

Let \(m_2=\max_u\mathrm{agr}(f_2,u)\), \(M=n-|Z|\), and \(t>m_2\). Set
\(s_0:=m_2+1\). Then each \(s_0\)-subset of \(\mathcal L\setminus Z\) lies in
at most one pair \((c,\gamma)\)'s sporadic agreement set (A2.a / B11), so
\[
\sum_{c,\gamma}\binom{\mathrm{spor}_\gamma(c)}{s_0}\;\le\;\binom{M}{s_0}.
\]
Hence for all \(t\ge s_0\),
\[
N_t\;\le\;\#\{(c,\gamma):\mathrm{spor}_\gamma\ge t\}
\;\le\;
\frac{\binom{M}{s_0}}{\binom{t}{s_0}}
\;=\;
\frac{\binom{M}{t}}{\binom{M-s_0}{t-s_0}}.
\]
When \(e_2=0\) one has \(s_0=k+1\) and B13 = B12. For \(e_2>0\) the bound
is often *tighter* than B12's formula with \(k\) (larger \(s_0\)), but the
window starts only at \(t>m_2=k+e_2\), past more of the annealed cutoff.
Verified on mixed random/planted lines: inline check in session (0 fails /
200 trials at \(p=17,n=8,k=2\)).

## Attempt B14 (\(q\)-factor via per-point extension) [PARTIAL]

### B14.0 Setup (\(e_2=0\))

Each seed \(D\) (\(\lvert D\rvert=k+1\)) defines \((c,\gamma)\). For \(x\notin D\),
\(N_x:=\#\{\text{seeds not containing }x\text{ that agree at }x\}\).
Annealed \(\mathbb E[N_x]=\binom{M-1}{k+1}/q\). Empirics: mean tracks; max
mildly larger. Closing \(N_x\le O^*\bigl(\binom{M-1}{k+1}/q\bigr)\) restores
\(A_{\mathbb F}\) via \(\sum_x N_x=\sum\binom{\mathrm{spor}}{k+1}(\mathrm{spor}-k-1)\).

### B14.a Relative seed identity **[THEOREM, elementary]**

For \(e_2=0\) and any fixed \(x\in\mathcal L\setminus Z\), every \(k\)-subset
\(D_0\subseteq(\mathcal L\setminus Z)\setminus\{x\}\) determines a unique
\((c,\gamma)\) by interpolation on \(D_0\cup\{x\}\), and
\[
\sum_{\substack{(c,\gamma)\\ x\in\mathrm{Agr}(c,g_\gamma)}}
\binom{\lvert\mathrm{Agr}\rvert-1}{k}
\;=\;
\binom{M-1}{k}.
\]
Moreover
\[
N_x
\;=\;
\sum_{\substack{(c,\gamma)\\ x\in\mathrm{Agr}}}
\binom{\lvert\mathrm{Agr}\rvert-1}{k+1}
\;=\;
\frac1{k+1}
\sum_{\substack{(c,\gamma)\\ x\in\mathrm{Agr}}}
\binom{\lvert\mathrm{Agr}\rvert-1}{k}
\,\bigl(\lvert\mathrm{Agr}\rvert-k-1\bigr).
\]
*Proof.* Same partition as B12, restricted to seeds containing \(x\) (equivalently:
\(k\)-subsets of the complement of \(\{x\}\)). The second display is
\(\binom{s-1}{k+1}=\binom{s-1}{k}(s-k-1)/(k+1)\). ∎  
*Verified:* 51 \(e_2=0\) samples at \(p=17,n=8,k=2\), all \(x\).

### B14.b Extension of a fixed \(D_0\) **[THEOREM, elementary]**

For \(e_2=0\), \(x\), and \(D_0\) of size \(k\) in the complement: let
\((c,\gamma)\) be the interpolant on \(D_0\cup\{x\}\). Then
\[
n_{\mathrm{ext}}(D_0)
\;=\;
\max\bigl(0,\,\mathrm{spor}_\gamma(c)-(k+1)\bigr),
\]
and every extending \(z\) shares this same \((c,\gamma)\). (So
\(\sum_{D_0}n_{\mathrm{ext}}=(k+1)N_x\).)  
*Verified:* 590 checks, 0 failures.

### B14.c Cofactor form (equivalent)

Expanding \(\det[\mathrm{Vand}\mid f_2\mid f_1]_{D_0\cup\{z,x\}}=0\) along \(z\) gives
\(\phi(z)=A(z)+B\,f_2(z)+C\,f_1(z)\) with \(A\) of degree \(\le k-1\) and
\(B,C\) independent of \(z\). When \(C\neq0\), \(\phi(z)=0\) iff
\(f_1+\gamma_0 f_2\) agrees with \(P_0=-A/C\) at \(z\) for \(\gamma_0=B/C\) —
the same \((P_0,\gamma_0)\) as B14.b.

### B14.d Why combinatorics alone cannot restore \(q\) **[OBSTRUCTION]**

Even \(n_{\mathrm{ext}}\le1\Rightarrow N_x\le\binom{M}{k+1}/M\Rightarrow\sum_x N_x\le\binom{M}{k+1}\)
(average excess \(\le1\)) — **no \(q\)**. From B14.a, maximizing \(N_x\) given the
relative identity puts mass on large \(\lvert\mathrm{Agr}\rvert\); the extreme
\(N_x=\binom{M-1}{k+1}\) is one full-agreement pair through \(x\). Empirics at
toy scale: \(\#\{\gamma:x\in\mathrm{Agr}\}\) mean \(\approx 12/17\), \(\max\mathrm{spor}\approx5\),
\(N_x\) max \(8\) vs annealed \(\approx2\) — excess exists but not full saturation.

### B14.e Lit (2026-07-18)

Bonneau consumes low coset weights; GS/generic-RS first moments wrong ensemble;
**[NOT FOUND]** for quenched \(N_x\le O^*(\binom{M-1}{k+1}/q)\).

### B14.f Remaining kernel — **corrected** (2026-07-18)

**Extremal that kills naive \(N_x\le O^*(C/q)\).** If \(e_2=0\) and \(g_{\gamma^*}=c^*\in\mathcal C\)
for some \(\gamma^*\) (line meets the code), then every seed maps to
\((c^*,\gamma^*)\), so \(N_t=1\) for all \(t\in[k+1,M]\) while
\(N_x=\binom{M-1}{k+1}\) saturates the trivial bound. Compatible with \(e_2=0\)
(verified). So B14 cannot target annealed \(N_x\) uniformly.

**Theorem B14.i (line meets code).** **[THEOREM, elementary]**  
Assume \(e_2=0\) and \(f_2\) nowhere zero on the free set. If \(g_{\gamma^*}\in\mathcal C\)
for some \(\gamma^*\), then this \(\gamma^*\) is unique (two such force \(f_2\in\mathcal C\),
hence \(e_2=n-k\)), every \((k+1)\)-seed maps to the single pair
\((g_{\gamma^*},\gamma^*)\), and \(N_t=1\) for all \(t\in[k+1,M]\).  
*Proof.* Uniqueness of \(\gamma^*\): if \(g_{\gamma_i}=c_i\in\mathcal C\) for
\(\gamma_1\neq\gamma_2\), then \(f_2=(c_1-c_2)/(\gamma_1-\gamma_2)\in\mathcal C\).
Partition: \((g_{\gamma^*},\gamma^*)\) realizes every seed; uniqueness of the
\([V\mid f_2]\) solve on each seed forces all seeds into this one pair. ∎  
*Verified:* 3/3 constructed examples — \(N_t=1\), \(N_x=\binom{n-1}{k+1}\), \(\mathrm{npairs}=1\).

**MCA reading.** Meeting the code is the *easy* MCA case (perfect witness at
\(\gamma^*\)). The count \(N_t=1\) is absorbed by \(\max(1,A_B)\) in the
north-star conjecture. No problem for ε_mca.

## Lemma B15 (\(e_2=0\Rightarrow\) MDS) [THEOREM, elementary]

Let \(D:=\mathrm{RS}[\mathbb F,\mathcal L,k]+\langle f_2\rangle\) with \(e_2=0\) (equivalently
\(m_2=k\), so \(f_2\notin\mathcal C\)). Then \(\dim D=k+1\) and
\[
d(D)=n-k,
\]
i.e. \(D\) is MDS of type \([n,k+1,n-k]_q\).

*Proof.* Nonzero \(c\in\mathcal C\) have weight \(\ge n-k+1\). For \(\alpha\neq0\),
\(\mathrm{wt}(c+\alpha f_2)=n-\mathrm{agr}(-c/\alpha,f_2)\ge n-m_2=n-k\). Singleton
gives \(d\le n-(k+1)+1=n-k\). ∎  
*Verified:* 10/10 random \(e_2=0\) generators at \(p=17,n=8,k=2\).

*Dictionary.* Pairs \((c,\gamma)\) with \(\mathrm{spor}=s\) ↔ vectors of weight
\(n-s\) in the coset \(f_1+D\). Line meets \(\mathcal C\) ↔ \(0\in f_1+D\) (the
zero coset). Line misses ↔ nontrivial coset, weight \(W\ge1\), and
\(\max\mathrm{spor}=n-W\).

## Lemma B16 (weight-1 cosets: poly-sharp past \(k+1\)) [THEOREM]

Assume \(e_2=0\) and the coset \(f_1+D\) has weight \(W=1\) (equivalently
\(\max\mathrm{spor}=n-1\)). Then by Bonneau / Davydov–Marcugini–Pambianco
(arXiv:2101.12722, Thm 4.1), writing \(d=n-k\),
\[
B_1=1,\quad B_w=0\text{ for }w\in\{2,\ldots,d-2\},\quad B_{d-1}=\binom{n-1}{d-1},
\]
and therefore, counting pairs via residual weight \(\le n-t\):
\[
\begin{aligned}
N_{k+1}&\;\le\;1+\binom{n-1}{k},\\
N_t&\;\le\;1\qquad\text{for all }t\in[k+2,\,n-1],\\
N_n&\;=\;0.
\end{aligned}
\]
In particular, past the annealed cutoff at large \(q\) (where already
\(t=k+2\) often has \(A_{\mathbb F}(t)\ll1\)), one has \(N_t\le1=\mathrm{poly}(n)^0\).

*Proof.* Apply Thm 4.1 of [2101.12722] to the MDS code \(D\) (B15) with
parameters \((n,k_D=k+1,d=n-k)\). Agreement \(\mathrm{spor}\ge t\) iff residual
weight \(\le n-t\). For \(t\ge k+2\) one has \(n-t\le n-k-2=d-2\), so only
the \(B_1=1\) term can contribute. ∎

## Lemma B17 (no mass past \(k+1\) if \(\max\mathrm{spor}\le k+1\)) [THEOREM, elementary]

Assume \(e_2=0\) and \(d=n-k\). If \(\max\mathrm{spor}\le k+1\) (equivalently
coset weight \(W\ge d-1\)), then
\[
N_t=0\qquad\text{for all }t\ge k+2.
\]
In particular this covers all deep-hole cosets \(W=d-1\) (Bonneau Thm 4.2:
\(B_w=0\) for \(w\le d-2\), \(B_{d-1}=\binom{n}{d-1}\)) and every heavier
coset. No Bonneau input needed — only \(W=n-\max\mathrm{spor}\).

*Proof.* \(\mathrm{spor}\ge k+2\) forces residual weight \(\le n-k-2=d-2<W\),
impossible. ∎

## Lemma B18 (unique-decoding strip) [THEOREM, elementary]

Let \(D\) be MDS \([n,k+1,d]\) (B15) and \(\tau:=\lfloor(d-1)/2\rfloor\). Every
coset contains at most one vector of weight \(\le\tau\). Hence
\[
N_t\;\le\;1\qquad\text{for all }t\;\ge\;n-\tau\;=\;n-\bigl\lfloor\tfrac{n-k-1}{2}\bigr\rfloor.
\]
*Proof.* MDS unique decoding up to \(\tau\). ∎  
Useful only far above the annealed edge (large \(t\)); records the
classical half-distance ceiling.

## Lemma B19 (\(W=d-2\) near-deep-holes) [THEOREM]

Assume \(e_2=0\) and the coset has weight \(W=d-2\). Then
\(B_w=0\) for \(w\le d-3\) (definition of \(W\), or Bonneau Thm 4.5), so
\[
N_t=0\quad(t\ge k+3),\qquad
N_{k+2}\;\le\;B_{d-2}(f_1+D).
\]
*Verified (toy):* \(p=17,n=8,k=2\) (\(d=6\)): miss-code \(W=4\) samples have
\(N_5=0\) and \(N_4\le5\); among \(W=d-2\) cosets of a fixed \(D\),
\(B_{d-2}\in[1,7]\).

## Lemma B20 (weight-2 cosets: spectrum collapse) [THEOREM, elementary]

*Special case of B21 with \(W=2\).* Assume \(e_2=0\), \(d\ge 5\), coset weight \(W=2\).
Then \(B_2=1\), \(B_w=0\) for \(3\le w\le d-3\), \(N_t\le 1\) for \(t\ge k+3\), and
\(N_{k+2}=1+B_{d-2}\).

*Verified:* 300 planted \(W=2\) at \((17,8,2)\); see also `experiments/verify_B20.py`.

## Lemma B21 (weight-\(W\) spectrum collapse for \(W\le\tau\)) [THEOREM, elementary]

Assume \(e_2=0\) so \(D\) is MDS \([n,k+1,d]\) (B15). Let
\(\tau:=\lfloor(d-1)/2\rfloor\) and suppose the coset \(f_1+D\) has weight
\(W\) with \(1\le W\le\tau\). Let \(e\) be a weight-\(W\) representative
(unique by MDS unique decoding) and \(S:=\mathrm{supp}(e)\).

Then every nonzero \(c\in D\) satisfies
\[
\mathrm{wt}(e+c)\;\ge\;d-W,
\]
with equality iff \(\mathrm{wt}(c)=d\) and \(c|_S=-e|_S\). Consequently
\[
B_W=1,\qquad
B_w=0\text{ for all }W+1\le w\le d-W-1,
\]
and
\[
\begin{aligned}
N_t&\;\le\;1&&\text{for all }t\ge k+W+1,\\
N_{k+W}&\;=\;1+B_{d-W}.
\end{aligned}
\]
In particular B16 (\(W=1\)) and B20 (\(W=2\)) are the cases \(W=1,2\).

*Proof.* Write \(S=\mathrm{supp}(e)\). The zero set of \(e+c\) is
\[
\bigl(\mathrm{zeros}(c)\setminus S\bigr)
\;\cup\;
\{p\in S:c_p=-e_p\}.
\]
Let \(m:=\#\{p\in S:c_p=-e_p\}\) and \(z_S:=\#\{p\in S:c_p=0\}\).
For \(c=0\) one has \(\mathrm{wt}(e)=W\). For \(c\neq 0\), \(\mathrm{wt}(c)\ge d\) so
\(\lvert\mathrm{zeros}(c)\rvert\le k\), and each match forces \(c_p=-e_p\neq 0\), hence
\[
\lvert\mathrm{zeros}(e+c)\rvert
\;=\;
\lvert\mathrm{zeros}(c)\rvert-z_S+m
\;\le\;
k-z_S+m
\;\le\;k+W,
\]
i.e. \(\mathrm{wt}(e+c)\ge d-W\). Equality needs \(m=W\), \(z_S=0\),
\(\mathrm{wt}(c)=d\). Since \(W\le\tau\), the weight-\(W\) vector is unique, so
\(B_W=1\). No mass in \(\{W+1,\ldots,d-W-1\}\). Agreement \(\mathrm{spor}\ge k+W+1\)
means residual weight \(\le d-W-1\), hence only the \(B_W\) term. ∎

*Verified:* `experiments/verify_B21.py` — \(W\le\tau\) including \(W=3\) at
\((13,8,1)\) and \((19,9,2)\) (100/100 each); \(W\le 2\) at \((17,8,2)\).

*Reading.* For every unique-decoding coset weight, the annealed-edge count
\(N_{k+2}\) reduces to \(1+\sum_{j=0}^{W-2}B_{d-W+j}\) (high band only).
Open at \(t=k+2\): poly-bound those high coefficients, and treat
\(W>\tau\) (non-unique leaders; mid-band may be live).

## Lemma B22 (\(W=2\) high band: MDS fiber bound) [THEOREM, elementary]

Assume \(e_2=0\), coset weight \(W=2\), \(\mathrm{supp}(e)=\{i,j\}\). Then
\[
B_{d-2}
\;\le\;
\binom{n-2}{k-1},
\]
hence
\[
N_{k+2}\;=\;1+B_{d-2}\;\le\;1+\binom{n-2}{k-1}.
\]
In particular: if \(k=O(1)\) then \(N_{k+2}=\mathrm{poly}(n)\) on every weight-2
coset — closing the \(W=2\) slice at the annealed edge for bounded dimension
(e.g. FRI toy rates / short codes). At constant rate \(\rho=k/n\) the binomial
is exponential, so the prize-rate case remains open.

*Proof.* By B20, \(B_{d-2}\) counts weight-\(d\) codewords \(c\in D\) with
\(c_i=-e_i\) and \(c_j=-e_j\). Any such \(c\) has exactly \(k\) zeros, all in
\([n]\setminus\{i,j\}\).

For each \(Z'\subset[n]\setminus\{i,j\}\) with \(\lvert Z'\rvert=k-1\), MDS
projection on the \(k+1\) coordinates \(Z'\cup\{i,j\}\) yields a **unique**
\(c^*=c^*_{Z'}\in D\) with \(c^*|_{Z'}=0\), \(c^*(i)=-e_i\), \(c^*(j)=-e_j\).
This \(c^*\) is nonzero, so \(\lvert\mathrm{zeros}(c^*)\rvert\le k\). Those zeros
already include \(Z'\) and exclude \(\{i,j\}\), hence \(c^*\) has **at most one**
additional zero \(z\) in the complement. If that zero exists and
\(\mathrm{wt}(c^*)=d\), then \(c^*\) contributes to \(B_{d-2}\).

Every contributor arises this way: its zero set \(Z_*\) has size \(k\); pick any
\(Z'\subset Z_*\) of size \(k-1\). Uniqueness forces \(c^*=c\). Therefore
\[
B_{d-2}
\;\le\;
\#\{Z'\}
\;=\;
\binom{n-2}{k-1}.
\]
(Each contributor is associated to \(k\) different \(Z'\), so the bound is loose
by a factor \(k\), but of the same order.) ∎

*Verified:* `experiments/verify_B22.py` — \(B_{d-2}\le\binom{n-2}{k-1}\) on planted
\(W=2\) cosets; identity \(B_{d-2}=\) ratio-hit count for \(k\le 2\). Empirics:
\(B_{d-2}\le 3\) at tested scales (far below the binomial).

*Reading.* First nontrivial **poly(\(n\))** quenched bound on a mid-window
high-band coefficient — but only when \(k\) is bounded. Prize constant-rate
needs a \(k\)-independent (or \(n^{O(1)}\) at \(\rho=\Theta(1)\)) upgrade, or a
separate argument for \(W>\tau\).

## Corollary (annealed-edge support)

For \(t\ge k+2\), only cosets with \(W\le d-2\) can contribute to \(N_t\).
For \(t\ge k+3\), only \(W\le d-3\). Combined with B16: the \(W=1\) slice is
already \(\le1\) for all \(t\ge k+2\). Combined with B18 for
\(W\le\tau\): those slices are \(\le1\) once \(t\ge n-\tau\).
**Combined with B21:** for each \(W\le\tau\), the slice is \(\le1\) for all
\(t\ge k+W+1\). At the typical large-\(q\) annealed edge \(t=k+2\), this
fully clears \(W=1\) and reduces \(W=2,\ldots,\tau\) to high-band \(B_*\) bounds.

## Open: high-band at constant rate, and \(W>\tau\)
*(B22 closes \(W=2\) at \(t=k+2\) for \(k=O(1)\); prize \(\rho=\Theta(1)\) open)*

After B21–B22 the remaining counting targets are:
1. High-band \(\sum_{w=d-W}^{d-2}B_w\) for \(2\le W\le\tau\) with **\(k=\Theta(n)\)**
   (B22’s \(\binom{n-2}{k-1}\) is exponential at constant rate).
2. Cosets with \(W>\tau\) (non-unique leaders; mid-band may be live).

**Corrected open kernel.** \(e_2=0\), nontrivial coset, \(t\) past annealed
cutoff \(A_{\mathbb F}(t)\ll1\) (typically \(t\ge k+2\)), **constant rate**:
prove
\[
\sum_{w\le n-t}B_w(f_1+D)\;\le\;\mathrm{poly}(n).
\]
BCHKS TR25-169 / Thm 1.9 reinforces that beyond-Johnson PG needs list
control, but its hardness examples use additive domains — not an A2 tool.

## The FRI-escape probe: where committed words put the generator [conj + evidence]

For FRI the generator is f₂ = r_o, the odd part of the committed word, and
B8's exceptional set is near-codeword generators.  A probe
(`experiments/fri_escape_probe.py`; μ₁₆⊂𝔽₉₇, k=4, folded to RS[μ₈,2],
"far" = max agreement with RS[μ₁₆,4] below 8) measured where the odd part
of a far-from-code word lands:

- **Generic far words escape.** Of 400 far-from-code words, 99% have
  odd-part agreement e₂ ∈ {2,3} — the annealed value (k′=2); only 1% reach
  e₂ = 4 (the band edge), none reach e₂ ≥ 5.  So random far words have
  annealed generators: B8 applies, no kernel.
- **The exceptional set is adversarially reachable but splits.** The
  planted construction r = (random even) + x·(codeword odd) is far
  (measured max-agr 6) with e₂(r_o) = 8 exactly — but an exact-codeword
  odd part makes f₂ − v = 0, a degenerate line, handled by B2 (1/q, no
  kernel).  An adversary can also plant a *near*-codeword odd part
  (v + few errors, e₂ in the middle band 5–7) inside a far word; generic
  sampling never hits this, but it is constructible.

Honest reading: the FRI escape is a **measure statement, not a worst-case
one**.  Generic committed words never populate the dangerous band, and the
exact-codeword corner is B2-safe; but a worst-case adversary controlling
the committed word can construct far words whose odd part sits in the
middle band, and those reduce exactly to the persistent-sector problem.
The value is localization: the FRI-relevant kernel is not "all leader
lines" but a specific, low-dimensional, descent-structured family —
far even part plus near-but-not-codeword odd part — i.e. words whose odd
part is *almost decodable one level down*.  That is precisely the
recursion the descent program anticipates, now pinned to a constructible
target and a 1%-tail measure statement for the generic case.

## B2⁺ (near-codeword generator stability) — the right tool for B8's exceptional set [THEOREM, elementary; verified]

Engaging with lit sweep #4's attack plan revealed that the class-bound
kernel is the WRONG tool on its own hardest case.  Sweep #4 organizes the
residue as "near-codeword generator, agreement set unavoidably
fiber-aligned"; there the persistent class L_pers is genuinely large
(KKH-scale), so the class-bound machinery is vacuous.  But the actual MCA
bad fraction there is *zero* at a small proximity loss, by a direct
stability argument that never touches the class bounds.

**Statement.** Let the line's generator satisfy f₂ = v + e with v ∈ 𝒞 and
wt(e) = w (support E).  Then every challenge γ is MCA-good at proximity
loss w/n: if f₁+γ·f₂ agrees with a codeword c on a set S with
|S| ≥ (1−δ)n, then (f₁, f₂) agrees with the codeword pair (c − γ·v, v) on
S∖E, and |S∖E| ≥ (1−δ)n − w = (1 − (δ + w/n))n.  Hence

  ε_mca(𝒞, δ_fld = δ, δ_int = δ + w/n) = 0  on any line whose generator is
  within Hamming weight w of the code.

*Proof.* On S∖E, e = 0, so f₂ = v (a codeword) there — f₂ agrees with v on
S∖E.  And f₁ = c − γ·f₂ = c − γ·v − γ·e; on S∖E the last term vanishes, so
f₁ = c − γ·v (a codeword) on S∖E.  The pair thus agrees with (c−γ·v, v) on
S∖E of size ≥ (1−(δ+w/n))n.  Distance-to-code is invariant under adding the
codeword γ·v, which is why the shift costs nothing beyond the w error
coordinates. ∎  (w = 0, f₂ a codeword: ε_mca = 0 at zero loss.)

*Verified* (`experiments/near_codeword_generator.py`, RS[𝔽₁₇,μ₈,3]):
f₂ = codeword gives an empty bad set (0/20 trials); f₂ = codeword + wt-w
error gives an empty bad set at proximity loss w (w = 1,2,3), while at zero
loss it is 4–6 (≈ the generic baseline 3) — confirming the badness is
confined to the w error coordinates and vanishes once they are dropped.

**Why this reorganizes the kernel.** B8's exceptional set is exactly the
near-codeword generators (large e₂ ⟺ small w = n − e₂).  B2⁺ handles them
directly, at proximity loss (n−e₂)/n — SMALL precisely when e₂ is large.
So the two tools attack opposite ends:

  - **far generators** (small e₂): B8 — cluster count annealed, safe to the
    reserve;
  - **near generators** (large e₂, small w): B2⁺ — ε_mca = 0 at proximity
    loss w/n.

The class-bound kernel (cluster + persistent counts) is needed only in the
MIDDLE band — generators at moderate distance from the code that are also
structured.  B2⁺ removes the near end that the certification probe had
flagged as class-bound-hard, and shows that hardness was an artifact of the
tool, not of the MCA question.  Honest open question: whether the far
(B8) and near (B11) regimes meet, or leave a genuine moderate-distance
structured middle band — that band, not "all leader lines," is the true
residual kernel.  B2⁺ is elementary and Lean-able (a proximity-loss
companion to B2); the proximity-loss MCA scaffold is the only new
definition it needs.

## The persistent-sector list problem (named after lit sweep #3) [OPEN]

**Focus.** Primary open half = **leader genericity**: lists on non-aligned
\(Z_v=\mathrm{Agr}(f_2,v)\) vs annealed. ∩-exceptionals secondary. The
certification game is a *proof strategy* (which translate supplies class
bounds), not a third open object — true \(\varepsilon_{\mathrm{mca}}\) is
translation-invariant (B10). Aligned-\(Z\) branch settled; do not expand
further examples unless they yield a genericity lemma. Canonical:
[`objects.md`](objects.md) § Prize focus / fork #6.

After B10, the surviving difficulty on a coset-leader line splits along
the dichotomy: the sporadic side is the cluster count on leader lines
(annealed for almost all generators, B8); the persistent side is
agreement with the base word on the adversarial zero set Z of a
small-support leader — i.e. list decoding of RS *restricted to an
adversarial subset of the smooth domain*, which is no longer smooth.
Sweep #3 named the open territory; sweep #4 ([`notes/lit_sweep4_restricted_list_Z.md`](notes/lit_sweep4_restricted_list_Z.md);
680 vocab + worst-case residue vs B8/reserve) regime-checks relatives and proposes
the fiber-free genericity attack:

> **Persistent-sector list problem.** Bound the agreement list of
> RS[𝔽, μ_n, k] on adversarial Z ⊊ μ_n of size ≥ (1 − O(e₂/n))·n arising
> as zero sets of coset-leader generators, at window agreements
> t ∈ (k, √(kn)).

Known: Johnson holds on every Z (domain-agnostic); capacity holds for
*random* Z (BGM23/GZ23/AGL24 — random puncturing); structured/full
domains can be bad (BSKR, KKH).  [NOT FOUND]: any beyond-Johnson bound
for adversarial subsets of μ_n, any transfer of GM-MDS/higher-order-MDS
genericity proofs to worst-case subsets of a structured domain, and any
theorem that adversarial constant-fraction puncturing restores generic
behavior.  Both resolutions are valuable: "every leader zero set behaves
like a random puncturing" closes the sector into BGM-style territory;
a structured counterexample on some leader zero set joins the cluster
count as a prize-facing open problem.  The two named open counts —
cluster (sporadic, on leader lines) and persistent-sector list — are the
kernel's complete post-B10 decomposition.

*First probe (`experiments/persistent_sector_probe.py`, predictions
pre-registered).* μ₃₂ ⊂ 𝔽₉₇, k = 4, |Z| = 16, exact list enumeration,
300-word pools.  Random Z: every pool — including structured pullback
words — sits at the annealed benchmark (max list 1 at θ = 7 vs A = 1.22;
zero at θ = 8).  Fiber-aligned Z (the subgroup μ₁₆, or a union of four
μ₄-cosets) with ALIGNED word pools: max list 4 at θ = 7 (≈ 3–4× annealed)
and nonzero at θ = 8 where A ≈ 0.014 — while misaligned pools on the same
Z stay flat.  Direction: **structure survives coset-aligned puncturing**;
the elevation requires the joint alignment of domain and word, exactly
the smooth-domain mechanism in restricted form.  Small scale, no C.6-head
optimization of the words — a floor on the effect, not a ceiling.

*Proposition (restriction; C.6 survives fiber-aligned puncturing)
[THEOREM, proof = C.6 verbatim].* Let ψ(x) = x^m map μ_n onto G = μ_s, let
Q ⊆ G carry a family of r-subsets with common sum σ, and let
Z ⊇ ψ^{-1}(Q).  Then the restricted word u|_Z, u(x) = x^{mr} − σ·x^{m(r−1)},
agrees with the codeword c_S = u − ∏_{α∈S}(x^m − α) on all of ψ^{-1}(S) ⊆ Z
for every S in the family: the KKH mechanism survives restriction with its
agreement sets intact.  Verified exactly
(`experiments/persistent_sector_c6.py`, p = 7681, μ₃₂, k = 5, |Z| = 16,
antipodal Q): the 6 predicted C.7 members are the entire exact list at
agreement 8 on aligned Z — 2.75·10⁴ × the annealed benchmark — while the
same word lists ZERO codewords at that agreement on a random 16-subset.
So the persistent-sector problem's dichotomy is settled on one side
constructively: **fiber-aligned zero sets are bad**; puncturing does not
restore generic behavior on them.

*The sharpened form: a certification game (clarified).*  Two readings
must not be conflated.  The ATTACK surface does not vary with the
translate at all: mcaBadFrac is translation-invariant (B10), so whether a
line is actually dangerous is a property of the coset pair alone.  What
varies is CERTIFICATION: our bound machinery (cluster + persistent class
bounds) may succeed at one translate and fail at another — a translate's
zero set is an agreement set, Z_v = Agr(f₂, v), and the supplier may pick
any v in the coset.  The restriction proposition shows certification via
a fiber-aligned Z_v can be hopeless (the class bounds are genuinely large
there) even when other translates may certify the same, invariant, bad
fraction.  The open question is therefore: *does every coset pair admit
SOME translate at which the class bounds are small enough to certify the
true bad fraction?*  Structurally: translates with large Z_v risk aligned
persistent blowup; translates with small Z_v shift all weight to the
sporadic side, where B8 says almost all generators are annealed — and a
whole coset is near-code iff its leader is, so the adversary's room to
keep every translate uncertifiable is exactly the intersection of the
exceptional sets across the coset, a strong simultaneous condition that
the next probe should target.

*Game-form probe (`experiments/persistent_sector_game.py`, 2026-07-18).*
Lit (deep-hole trees / Cheng–Murray / GV coNP) classifies leader **weights**,
not fiber-alignment of zero sets — **[NOT FOUND]** for the alignment question.

1. **Average escape is real.** \(\mathbb E_v[\mathrm{agr}(f_2,v)]=n/q\), so some
   translates have tiny \(Z_v\) and push all mass to the sporadic side
   (certification route = B8). Confirmed: planted and random \(f_2\) both
   admit agr\(=0\) translates in sampling.
2. **Planted aligned near-codeword** (\(f_2=v^*\) on a fiber-aligned 16-set,
   random off it; \(p=97,n=32,k=4\)): among 20k random \(v\), the **only**
   codeword with agr\(\ge8\) is \(v^*\) itself, and its \(Z\) is fiber-aligned.
   Large-agr escapes: **0**. So an adversary **can** make every
   *large-agr* translate certification-hopeless via the restriction prop,
   while small-agr translates remain the B8 route. Matches the
   certification-game reading: uncertifiable-at-leader ≠ uncertifiable-at-all-translates.
3. **Random \(f_2\)** (40× nearest-approx): best agr \(\in\{6,7,8\}\);
   **0/40** fiber-aligned. Generic leaders look unstructured — the live
   half is whether those non-aligned leader \(Z_v\) have annealed
   persistent lists (leader genericity), and how large the exceptional
   set is on which **every** large-agr translate is aligned-bad
   (intersection-of-exceptional-sets probe target above).

*Certification probe (`experiments/certification_game.py`; predictions
pre-registered).* RS[𝔽₁₇, μ₈, 3], a₀ = 5, t = 3; eight lines (near-code
and random generators); for each, the class-bound cost Nₜ + L_pers is
minimized over ~40 codeword translates and compared to the annealed
benchmark A(t+1) at the achieved zero-set size.  Finding: the
minimum-over-translates cost sits AT the annealed scale (measured 20–38,
achieved at generic small-|Z| translates; A(4) = C(7,4) = 35 at |Z| = 1),
consistently below the identity/leader translates (33–81) where the
aligned persistent sector inflates the count.  No sampled coset pair
required a super-annealed certificate — every one admitted a certifying
translate at annealed quality, exactly the certification-game conjecture
in the affirmative at toy scale.  Honest limits: n = 8 is near-saturated
(window barely opens), and the sample cannot exhibit the intersection-of-
exceptional-sets obstruction if it is rare; a genuine test needs the
larger scale where A(t+1) ≪ q.

*Realizability caveat (probe P3).* At |Z| = n/2 the complement weight
exceeds d/2, so unique coset-leadership of the generator is not automatic
at this ratio; the right adversarial quantifier is “all **large-agr** /
certification-relevant translates bad,” not “all translates bad.”


## What this does and does not establish

It establishes: the chain
  cluster bound (open) + list bound at δ+t/n (open, = grand challenge)
    ⟹ line decodability above Johnson (B1/B2, proved)
    ⟹ MCA above Johnson (680 Thm. 4.22, quoted)
with all counting steps proved and machine-verified, and with the two open
inputs cleanly separated: one is the prize's own list challenge; the other
is N_t, for which `experiments/cluster_census.py` gives exhaustive
small-scale evidence of annealed behavior. It does not establish either
grand challenge; it re-expresses the MCA challenge as (list challenge) +
(one new counting problem about lines), and prices every other step at
elementary combinatorics.
