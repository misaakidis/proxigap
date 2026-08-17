# THE PRIZE — ROUND 231 (analytic): **the node-torsionality audit — R228–230's scope was overclaimed and is corrected**: the tangent chain closes the *torsion-node* strata; adversarial nodes are general `𝔽_p`-points and re-open the gate at packing width. In compensation: **Theorem 231-B** (the stratum-free gate: budget-critical ⟺ `Λ = ℓ∘G` — R199's confluent and unbalanced debts **dissolve**, they were parametrization artifacts), the `g₁₇`-branch found, and the residual named exactly: *can the adversary profit from non-torsion apolar roots?*

**2026-08-17.** The round set out to pay R230's debt 1 (boundary strata) by tangent jets. Working
stratum-free instead revealed both a dissolution (the debt was never real) and an overclaim (the
chain's scope). Per the campaign's discipline, the correction leads.

---

## 0. Correction 231-0 — where the torsion assumption entered, and what it invalidates

R228 §0 wrote the nodes as `ρ_j = ζ^{a_j} ∈ μ_128` — imported from R226's F3 pinning — but the
nodes are the **word's** apolar roots: arbitrary elements of `𝔽_p` (R199-A takes them from an
arbitrary squarefree generator; `THE_ANSWERS` §4's own text says "16-point set `S ⊂ 𝔽_p`").
Nothing in the corpus forces them torsion. Consequences:

- **228-C/229-A/B/C stand as proved — for torsion node-sets.** The dictionary `φ_ρ(y) = ψ(s−a)`
  needs `ρ` torsion; the spin/reflection collapse and the `L`-value rank theorem are unconditional
  mathematics about that stratum.
- **230-A's union bound is valid only for torsion configurations** (only those are
  `p`-independent). The almost-all headline of R230 §3 is **withdrawn** and restated: *almost all
  admissible fields, over the torsion-node strata*. For general nodes the pair/subresultant union
  fails by ~144 bits — exactly R216 §3's pricing, which should have blocked the headline.
- The general-node gate re-opens at the unconditional counting width: packing `2^{105.2}`
  (R226-C, unaffected) against budget `2^{68}` — **≈ 37 bits**, now with the residual precisely
  localized (§3).

What survives with value: the torsion stratum contains **every attack construction in the corpus**
(C.5, the crystal tower, the band ladder — all torsion-structured), so the closed stratum is
where every known adversary lives; and the tangent chain is the template for what a proof at
general nodes must reproduce.

## 1. Theorem 231-B (proved) — the stratum-free gate; R199's boundary debts dissolve

**Claim.** In any fiber whose crystal cluster is (essentially) fully valid — the only fibers that
can approach the budget with crystal mass — the criterion functional factors through the band
residue: `Λ = ℓ ∘ G` for some linear `ℓ` on the 32-dimensional band quotient. **No Prony
representation, no squarefree/confluent or balanced/unbalanced hypothesis is used.**

*Proof.* Validity of the crystal members means `Λ` vanishes on `{(x−y₀)Q(x²) : Q` monic split
squarefree, deg 31`}`. Differences `(x−y₀)(Q−Q′)(x²)` span `(x−y₀)·(deg ≤ 30 in σ)` (vary one
root of `Q` through 33 values with the rest fixed; induct), and the monic layer fills degree 31:
`Λ` kills the whole crystal band = `ker G`; hence it factors. Spanning needs only 32
generic-position valid members against the `≥ 2^{124}`-grade available. ∎

> ### Corollary — **R230's debt 1 is gone.** The "confluent generator" and "unbalanced splits" strata were properties of a *representation* of `Λ` that the gate never needed: the stratum-free form of the fiber count is
> ### `#{T : ℓ(G_{P_T}) = 0}` — one hyperplane in `G`-space — and the gate is: **no hyperplane through `0` catches `2^{126}`-grade divisors with `G_{P_T} ≠ 0`.**
> (Fibers whose crystal is not full cannot band-factor and are subcritical by the mass telescope
> — 215-A's conclusion; its Prony-free rewrite is a listed pass, not a gap in this round's claim.)

**The apolarity structure of `ℓ`** (new bookkeeping): full-mass skeletons are exactly
`G_K ∈ Ann(F_ℓ) = (g_a, g_b)`, `a + b = 33`, `a ≤ 16` — the binary-form apolar ideal (R147's own
lemma, now applied *inside* the band quotient). The main stratum is `g_a = S` squarefree of
degree 16 (recovering 215-B's planting law as the Vandermonde range `deg G_K ≤ 15` forces
`S | G_K`), and there is a **second branch never analyzed before this round**: skeletons of size
`ς ≥ 35` can be full-mass through `g_b = g₁₇` (`G_K` a multiple of the degree-17 co-generator)
without vanishing on `S`. Both branches are instances of one statement — `deg gcd(G_K, g) ≥
16`-grade entanglement with the fiber's apolar polynomial — i.e. **R215 §4's gcd gate was, all
along, the correct general form**, and the planting law its main-stratum shadow.

## 2. Theorem 231-A (proved, one line) — no pair co-plants everywhere

For distinct `±`-free `K ≠ K′` the ratio `F_e(w) = ∏_{y}((w−y)/(w+y))^{e_y}` (`e = ` the signed
difference vector) has divisor `Σ_y e_y([y] − [−y]) ≠ 0` on `ℙ¹`, hence is nonconstant: the
co-planting locus of any pair is a finite root set, and `F_e(−w) = F_e(w)^{−1}` pairs it. ∎
(Weak — the degree bound it gives is vacuous against `deg G ≤ 31` — but it is the general-node
analogue of the pairing kernel, and the first fact any future argument will cite.)

## 3. The residual, named exactly

```
CLOSED (char 0 + almost all p):  every fiber whose apolar roots are torsion — including
                                 every attack construction the corpus contains.
OPEN (the residual):             fibers with non-torsion apolar roots: the gate is the
                                 projective dispersion of the explicit cloud {G_{P_T}} ⊂ P^31
                                 against adversarial hyperplanes; unconditional width
                                 105.2 − 68 ≈ 37 bits; sharpest pair form = the char-0 gcd
                                 gate (R215 §4): deg gcd(G_K, G_K') ≤ 15 over ℚ(ζ) for
                                 far-apart ±-free skeletons.
```

The strategic content of the correction: **every mechanism the campaign has ever found — fold
covariance, boundary hiding, coset structure, the ladder — is torsion-structured, and the
torsion stratum is now a theorem.** A winning adversary at general nodes would have to profit
from placing apolar roots *off* the torsion set, abandoning every known mechanism; the
campaign's Law 5 (measured truth far inside bounds) says the truth is that they cannot — but
that is a belief with a 37-bit proof gap, not a theorem. Candidate tools for the residual, in
order: (i) the height/Bilu structure of `G_K`-roots (bounded height, equidistributed near
`|σ| = 1` — non-torsion roots are *rigid as a population* even if individually free);
(ii) the recursion of the `G`-cloud through the fold (each skeleton's completion slice is the
half-size cloud — the telescope with the torsion base now proved); (iii) the `g₁₇`-branch's own
arithmetic (its existence may *cost* the adversary elsewhere — un-examined).

## Fences

231-0 is a scope correction, not a retraction of any proof: every theorem of R226–229 stands as
stated once "nodes" is read as "torsion nodes"; the withdrawn item is R230 §3's assembly (and
its debt list, superseded by §3 above). 231-B's spanning argument is complete modulo the
one-line induction (33 values per root — available, `|μ_128| = 128 ≫ 33`); the non-band-factor
case cites 215-A whose Prony-free rewrite is a flagged pass. The apolarity bookkeeping (`a ≤ 16`,
the `g₁₇`-branch threshold `ς ≥ 35`) is exact for binary forms of degree 31. 231-A is complete.
**No bound moved. The prize is not proved. The torsion half of the adversary's world is closed;
the non-torsion half is 37 honest bits wide, and it is now the entire downstairs problem.**
