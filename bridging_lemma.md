# The bridging lemma: from the cluster count to line decodability, hence to MCA

*2026-07-18. Status: Lemmas B1–B2 [THEOREM, elementary]; Theorem B3 combines
them with 680 Thm. 4.22 (GG25), quoted as a black box. Verified:
`experiments/verify_bridging.py` — part A exhaustive over all 17³ codewords
at p = 17 (data-structure and inequality checks across 33 lines); part B
non-trivial firing at p = 97, n = 8, where a scalar line forces
G_max = 97 > bound = 1 and the lemma's prescribed witness (the family
interpolated from a degenerate subset) covers all 97 challenges. Completes
the [pending] step of `line_decoding_lens.md` §3. Notation: 680 / GG25.*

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

  ε_mca(𝒞, δ) ≤ ( max{ N̄·⌊n/(t+1)⌋ + n·L̄ , L·(n+1) + 1 } + 1 ) / q
              ≤ (n+1)·( N̄ + L̄ + L + 1 ) / q.

*Remarks.* (i) Nothing here is conditioned on δ < Johnson: the inputs are
counting facts and Thm. 4.22, which holds for all δ (confirmed in the prize
lecture's Q&A; curves need dn+1 in place of n+1). (ii) The bound consumes
exactly the two grand-challenge quantities plus one new one: the list sizes
L, L̄ at radius δ and δ + t/n — the *list* grand challenge — and the cluster
count N̄ — the strictly line-local object this program isolated. In the
prize regime (ε* = 2⁻¹²⁸, q the line field), the conditional conclusion
ε_mca ≤ (n+1)(N̄ + L̄ + L + 1)/q is negligible precisely when the list
challenge holds at δ + t/n and N̄ is at most comparable to L̄. The census
evidence (annealed N_t, all structure in the degenerate class) is evidence
for the stronger statement N̄ ≪ L̄. (iii) The lemma is code-agnostic; RS
enters only through the census evidence and through where the window
t ∈ (k, a₀−|Z|−1] is non-empty.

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
