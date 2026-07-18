# The line dichotomy lemma, with the reduction of ε_ll to a cluster count

*2026-07-18. Status: Lemmas 1–4 [THEOREM, elementary; exhaustively
machine-verified at p = 17 — `experiments/verify_dichotomy.py`, all
member × fiber × challenge checks across random, planted-zero, scalar, and
even lines]. Proposition 5 [FACT, arithmetic + explicit example]. §6 [OPEN].
Companion to `addressing_680.md` §6; notation as in ABF ePrint 2026/680.*

## Setting

𝔽 = 𝔽_q, 𝒞 = RS[𝔽,ℒ,k], n = |ℒ|. Fix f₀, f₁ : ℒ → 𝔽 and consider the line
g_γ := f₀ + γ·f₁, γ ∈ 𝔽 (an element of ℱ_lines). Write

  Z := {x ∈ ℒ : f₁(x) = 0},   S_γ(c) := {x : c(x) = g_γ(x)}  (c ∈ 𝒞),
  P(c) := #{x ∈ Z : c(x) = f₀(x)}   (the persistent agreement of c).

Agreement threshold a := (1−δ)n throughout; Λ_pers(θ) := {c ∈ 𝒞 : P(c) ≥ θ}.

## Lemma 1 (pointwise dichotomy)

For every c ∈ 𝒞 and x ∈ ℒ, the set {γ : c(x) = g_γ(x)} is: a single
challenge if f₁(x) ≠ 0 (namely γ = (c(x)−f₀(x))/f₁(x)); all of 𝔽 if
x ∈ Z and c(x) = f₀(x); empty otherwise.

*Proof.* c(x) − g_γ(x) = (c(x) − f₀(x)) − γ·f₁(x) is affine in γ. ∎

## Lemma 2 (agreement profile and per-codeword challenge count)

For every c ∈ 𝒞: |S_γ(c)| = P(c) + spor_γ(c), where the sporadic counts
satisfy Σ_γ spor_γ(c) = n − |Z| exactly (each x ∉ Z is counted at exactly
one challenge). Consequently, for every t ≥ 1,

  #{γ : spor_γ(c) ≥ t} ≤ (n − |Z|)/t,

and P(c) ≤ |Z| for all c, so Λ_pers(θ) = ∅ whenever θ > |Z|.

*Proof.* Immediate from Lemma 1: points of Z with c(x) = f₀(x) contribute
at every challenge; points of Z with c(x) ≠ f₀(x) never; each x ∉ Z at
exactly one. The count is Markov's inequality on a sum of indicator
masses totalling n − |Z|. ∎

## Lemma 3 (fold lines: the S-condition factors; persistent S characterized)

Let ℒ have even order with −1·ℒ = ℒ (any smooth domain), and let the line
live one level down: for a member c with coefficient split (q₀,q₁) and the
pair split (g_e, g_o) of g_γ over ℒ⁽²⁾, set A = q₀ − g_e, B = q₁ − g_o.
Fix a fiber {x,−x} over y = x². Then, identically in γ,

  A(y)² − y·B(y)² = Φ₊(γ)·Φ₋(γ),   Φ_ε(γ) := c(εx) − f₀(εx) − γ·f₁(εx),

(ε ∈ {+,−}; this is the folding identity's per-fiber trichotomy read as a
polynomial identity in γ), and the S-condition "A² = yB², (A,B) ≠ (0,0)"
holds at γ iff exactly one of Φ₊(γ), Φ₋(γ) vanishes. Hence, per
(member, fiber), the set of S-active challenges is either of size ≤ 2, or
all of 𝔽 minus at most one challenge; the latter (persistent) case holds
iff exactly one point x̃ ∈ {x,−x} satisfies

  f₁(x̃) = 0  and  c(x̃) = f₀(x̃),

i.e. iff exactly one fiber point is a persistent agreement point in the
sense of Lemma 1. (If both are, the fiber is persistent double agreement,
billed to agr⁽²⁾, not S.)

*Proof.* A ∓ xB = c(∓x) − g_γ(∓x) by the split definitions, which is
Φ_∓(γ); the product identity follows. Each Φ_ε is affine in γ, so the
"exactly one vanishes" locus is: ≤ 2 challenges if neither is identically
zero (their roots, excluding a common root, where the fiber upgrades to
double agreement); all but ≤ 1 challenge if exactly one is identically
zero (the exception being the root of the other factor); empty-of-S if
both are ≡ 0. Φ_ε ≡ 0 iff f₁(εx) = 0 and c(εx) = f₀(εx), by Lemma 1. ∎

**Remark (FRI reading).** In FRI the line is {f_e + γ·f_o}, so f₁ = f_o
and Z = Z(f_o) = {fibers on which the committed word r satisfies
r(x) = r(−x)} — the antipodal-symmetry locus. So Lemmas 2–3 *derive* the
structured/generic split along the line rather than assuming it: persistent
agreement (the population folding cannot kill) is supported exactly on the
symmetry locus of the committed word, with mass ≤ |Z(f_o)|; everything off
that locus is sporadic and dies at rate (n−|Z|)/t per codeword. A word with
no antipodal symmetry has no persistent sector above any positive threshold;
a fully symmetric word is all persistent sector. The transcript statistic
that measures |Z(f_o)| is available from the paired reads FRI already makes.

## Theorem 4 (reduction of the line-annealed bound to a cluster count)

For t ≥ 1 define the **cluster count**

  N_t := #{c ∈ 𝒞 : ∃γ with spor_γ(c) ≥ t}   (≤ |∪_γ Λ(𝒞, 1 − t/n, g_γ)|).

Then for every T ≥ 1 and every t ≤ a:

  Pr_γ [ |Λ(𝒞,δ,g_γ)| > |Λ_pers(a−t)| + T ] ≤ N_t·(n − |Z|) / (t·T·q).

*Proof.* If c ∈ Λ(𝒞,δ,g_γ) and c ∉ Λ_pers(a−t), then P(c) ≤ a−t−1, so
spor_γ(c) = |S_γ(c)| − P(c) ≥ a − P(c) ≥ t+1; in particular c contributes
to N_t, and by Lemma 2 it does so at ≤ (n−|Z|)/t challenges. Summing,
Σ_γ #(Λ(𝒞,δ,g_γ) ∖ Λ_pers(a−t)) ≤ N_t·(n−|Z|)/t. The event implies the
γ-term exceeds T; Markov over uniform γ gives the bound. The parenthetical
bound on N_t holds because a t-cluster at γ is t agreements with g_γ. ∎

So ε_ll(𝒞,δ,T) ≤ C/q (the conjecture of `addressing_680.md` §6, with
Inv ⊇ Λ_pers(a−t)) **follows from**: N_t ≤ C·t·T/(n−|Z|) for one admissible
t. The dichotomy and the reduction are theorems; the cluster count is the
single remaining object.

## Proposition 5 (the admissible window, and why Inv is necessary)

(i) *Lower end.* For t ≤ k the count is genuinely large: any t points of
the graph of g_γ extend to q^{k−t} codewords, so N_t ≥ q^{k−t} — useless.
The window starts strictly above the dimension, t > k.

(ii) *Upper end.* For t > √ρ·n (agreement above Johnson), the per-challenge
lists at radius 1−t/n have size ≤ K = O(1) (680 Cor. 3.3), so N_t ≤ q·K:
the q-factor survives and the bound gives only Pr ≤ K(n−|Z|)/(tT)·(1/1) —
no 1/q decay. The needed statement is precisely that the union over the
line does *not* scale with q inside the window k < t ≤ a − |Z| − 1 (the
upper limit making Λ_pers empty, by Lemma 2).

(iii) *Scalar lines.* If f₁ = s·f₀ then g_γ = (1+γs)·f₀ and, for
u ∈ Λ(𝒞,δ,f₀), the codewords c_{γ₀} := (1+γ₀s)·u each carry a cluster of
size ≈ a at their own γ₀: N_t ≈ q·|Λ(𝒞,δ,f₀)| for all t ≤ a. The q-factor
is real here, so no unconditional cluster bound exists; but |Λ(𝒞,δ,g_γ)| is
constant along a scalar line (scaling is a code automorphism), so the line's
own invariant list absorbs it — this is exactly the Inv term of ε_ll, now
shown necessary, not just convenient.

## 6. What remains open, exactly

**Cluster count (open).** For 𝒞 = RS[𝔽,ℒ,k] over smooth ℒ, δ in the band
between Johnson and the floor, and a non-degenerate line (f₁ ∉ 𝔽·f₀):
show N_t = O(t·T/n) — in effect O(1) — for some t ∈ (k, a − |Z| − 1].
Equivalently: the union list over one line, at super-dimension agreement,
counted after removing each codeword's persistent mass, does not grow with
q. The planted-word experiments (`experiments/pencil_anneal.py`: a bad word
placed at one challenge never elevates any other, 8/8 lines) are consistent
with N_t = O(1) off the degenerate cases.

Relations: this is a line-local member of 680's §5 family (list ⇄ agreement
transfers, Thms 5.1–5.3). [Updated after B7:] it is NOT weaker than list
decoding — the domination lemma (`bridging_lemma.md` B7) shows a uniform
cluster bound implies the single-word list challenge at radius 1 − t/n;
its added value is MCA-sufficiency. The nearest named relative is
line-decoding (680 Def. 4.21), which controls a different event (proximity
of line points, not list mass above the persistent sector).

Lean targets, in order: Lemma 1 (trivial), Lemma 3 via the existing rung
trichotomy (`Proxigap/Rung.lean` in progress on the parallel track), Lemma 2
and Theorem 4 (Finset counting; no new mathematics).

## 7. Exact cluster census at n = 32 (2026-07-18)

`experiments/cluster_census.py` enumerates **every** cluster of size ≥ 6 at
**every** challenge simultaneously (a 6-subset lies on a degree-<5 curve iff
an annihilator functional vanishes — affine in γ by Lemma 1 — so the
C(32,6) = 906192 subsets sweep the whole line exactly). RS[𝔽_p, μ₃₂, 5],
p ∈ {97, 193}; 12 random/planted lines and 4 structured lines total.

Findings, against the annealed prediction E[N_t] ≈ C(n−|Z|, t)·p^{6−t}:

1. **Random lines sit exactly on the annealed curve** over four orders of
   magnitude (p = 193: N₈ = 247–269 vs 280 predicted; N₉ = 4–8 vs 3.9;
   N₁₀₊ = 0 vs 0.046), for both primes. No beyond-annealed cluster appeared
   in six random lines; across six planted lines the plant reappeared at its
   challenge with its exact size (spor = 12 at γ* = 17, 6/6) and elevated no
   other challenge; one background spor-11 cluster appeared once at p = 97
   (a ~1.5%-per-line event under the annealed law — consistent, noted for
   honesty).
2. **The degenerate (all-γ) subset class is itself Poisson-predictable**: a
   random line needs two vanishing conditions, giving ≈ C(32,6)/p² such
   subsets (observed 91–108 vs 96 at p = 97; 28–31 vs 24 at p = 193); a
   scalar line needs one, giving ≈ C(32,6)/p + C(12,6) (observed 10143 vs
   ≈ 10266 at p = 97; 5480 vs ≈ 5619 at p = 193) — the q-family of
   Proposition 5(iii) shows up in the enumerator exactly as the structural
   C(12,6) term plus one-condition Poisson background, all confined to the
   degenerate class that Inv absorbs. The zero-rich line (|Z| = 8) drops to
   the C(24,t) background as predicted; the persistent sector creates no
   sporadic clusters.

This sharpens the open problem to a quantitative form: **N_t ≤ poly ·
max(1, C(n−|Z|,t)·q^{k+1−t}) off the degenerate class** — i.e. the cluster
count of a smooth-domain RS line is (conjecturally) the annealed count, with
all structure quarantined in the exactly-priced degenerate/Inv class.
