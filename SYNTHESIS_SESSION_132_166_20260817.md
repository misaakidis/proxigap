# SYNTHESIS — the geometric campaign, rounds 132–166
### All findings, insights, intuitions, and directions
**2026-08-17.** Written at context exhaustion. Continues `SYNTHESIS_SESSION_111_131_20260816.md`.
Top-level companions: `THE_REDUCTION.md` (analytic chain), `THE_ANSWERS.md` (formal answers),
`GEOMETRIC_PRIZE.md` (the frame), `INTUITIONS.md` (beliefs). Parameters: `𝒞 = RS[𝔽_p, μ_{256}, 128]`,
`ρ = 1/2`, `ε* = 2^{−128}`, `p ≡ 1 (mod 256)`, `p ≈ 2^{255}`; agreement `128+a` = rung `a`;
`δ*_{mca} = 125/256` (rung 3), `δ*_{list}(m=1) = 126/256`.

---

## 0. The headline

This session reframed the whole prize as **one rigidity question about torsion, on two dual
stages joined by the fold**, proved five unconditional theorems, closed nine routes each with a
measurement or proof, and reduced everything remaining to **two one-point-versus-average
statements** sitting at the common effectivity frontier of three fields. The prize is **not
proved**. What it now has is a map in which every closed door closed for a reason and every open
door leads to the same room, whose width is exactly one loop (2.85 bits) and one lattice spacing
(`1/256`).

**One-sentence conjectural principle:** *a torsion configuration's linear coincidences are
exactly its subgroup coincidences, up to one loop.* The crystal = the subgroup coincidences;
`ε*` is set one loop above; the two residues are the point- and variety-chiralities of the
error.

---

## 1. The unconditional theorems (what is PROVED)

| # | statement | proof mechanism |
|---|---|---|
| **132-A** | cyclotomic ideal lattices `ι(I)` are **semistable** (every rank-`j` sublattice has `det ≥ det^{j/h}`) | Grayson–Stuhler filtration is canonical ⟹ `ζ`-invariant ⟹ `O_K`-module ⟹ full rank; = **Bost Prop 6.1**. Rank-1 case = the product-formula certificate `‖r‖²≥15.83`. Sharp at the prize's own field (`√128 = 2^{3.5}` exactly). **Consequence: `p^{−1/128}𝔭` is stable ⟹ RSD applies ⟹ residual `≤ 0.0052` vs needed `6.2147`, margin 2.85 bits.** |
| **143-A** | `δ*_{mca}=125/256` two-sided, **all admissible fields outside density `2^{−101.7}`** | first moment over the prime window; divisor bound `#{P:r∈𝔭_P} ≤ ⌊64log₂m/254⌋` (its `D=0` band = the certificate) + exact `θ₃^{128}` shells + PNT + Markov |
| **151-A** | genuine Prony rank `≤ a` ⟹ list `≤ 1` at rung `a`; empty if any atom off `μ` | codeword moments vanish on the window ⟹ list = `μ`-supported atomic reps; Prony window + Vandermonde forces the atom polynomial to divide every support poly. **First all-words statement above Johnson for a fixed smooth domain.** Sharp at `r=a+1` (the C.5/R125 words). |
| **153-A** | coherent elements (`F≥66` full pairs) `≤ 2^{126.67}` | collision lemma (`c≠c′` fold together at `≤1` challenge) ⟹ a challenge off the arc with no collisions ⟹ fold embeds coherent sub-list into the level-128 list ⟹ the level-128 **trivial subset bound** `2^{126.66}`. The crystal sits at `F=65`, one pair outside. |
| **155-A** | pair-spread elements (`n₂=0`) satisfy **Kraft**: `Σ2^{−H}≤1`; count `≤ 2^{125.04}` | PD pair-kernel `(2q,q,0)`, extremal on the type-2 dual; at `ρ=1/2` every nonzero codeword has a doubled pair ⟹ `C=0` collapses the code side to `f(0)=(2q)^{128}`. |
| **fiber (166)** | `max_λ N_m(λ)=1` **exactly** for `m≤3` | a collision is a `{−2..2}`-vector of norm²`≤4m`; certificate excludes it. Tower above gated by 2-invertibility (`2d∈𝔭⟺d∈𝔭`). |

Plus the attack sides (both challenges, every field, executable) and the **rung-4 conditional**
(141-A: `N₄ ≤ 2^{65.5}` under RSD, Jo26-free, margin 61.5 bits, via the two-level Theorem A with
the level-2 factor certificate-killed at `2^{−57.9}`).

---

## 2. The geometric frame (the organizing insight)

- **Two stages.** Downstairs (char `p`): the syndrome space is binary forms of degree 127, the
  domain is a **torsion arc on the rational normal curve** in `ℙ^{127}`, MDS = "the RNC is an
  arc". Upstairs (char 0): `𝔭 ⊂ ℤ[ζ_{256}]` is an ideal lattice whose short vectors are **flat
  Littlewood polynomials pinned to a Clifford torus**. `𝔭` = the kernel of the comparison map
  between the geometric circle `μ_n⊂ℂ` and the arithmetic circle `μ_n⊂𝔽_p`.
- **One ring.** `RS_k` is an ideal of `𝔽_p[ℤ/n]`; `𝔭` an ideal of `ℤ[ζ_n]`; both are reductions
  of `ℤ[x]/(x^n−1)`, split by `p≡1 (mod n)`. The prize is one question — *how many sparse
  elements can an ideal coset contain* — on both sides.
- **The fold is everything at once:** a covering of rational normal curves `RNC_{127}→RNC_{63}`;
  a block-spin RG step; a 2-adic odometer; an FFT butterfly with a randomized twiddle; a
  nilpotent additive cellular automaton. **Its exactness downstairs is Maschke** (2 invertible
  mod `p`); **upstairs 2 is the unique ramified prime** — so every rigidity fact lives at 2.
  *One line: the prize lives in the gap between the tower's 2-cohomology in char 0 (certificates)
  and its vanishing in char `p` (free folding for the adversary).*
- **The two attack mechanisms** (the classification the safety half must complete): **hide rank
  at the boundary of the torus `{0,∞}`** (one rung per pole-order unit — R147 border-rank
  stratification; the C.5/fiber family; angular/torsion-valued) or **pull families back along
  the covers** (the crystal; radial; zero angular content). In FFT terms these are the two
  twiddle-invariances: torsion-valued angular content vs none.
- **The crystal is, simultaneously:** a Bose condensate (occupation `2^{124.15}` of one
  mid-dimensional flat), the Sperner/Erdős extremal of a Littlewood–Offord problem = **Pascal's
  middle layer** of the folded increments, the CA's transient-tree fixed point, and an initial
  segment of the bit-reversal (Sierpiński) order. `ε* = 2^{−128}` sits one **one-loop**
  determinant `√(πn/4)=2^{3.83}` above it; 2.85 bits survive.

---

## 3. Littlewood–Offord: the unifying classical frame

**Both terminal statements are max-fiber problems.** Upstairs: `N_m(λ)` = max fiber of weight-`m`
signed subset-sums of the geometric progression `{αⁱ} mod p` — *exactly* Littlewood–Offord.
Downstairs (general-position strata): subset-**product** fibers of Möbius-twisted torsion values
— the sparse-regime multiplicative LO. In this frame:

- **Erdős's theorem** (max fiber `≤ C(n,n/2)`, extremal = equal increments) **is the crystal** —
  the `±` pairing makes increments cancel in pairs, extremal fiber `C(128,65)`.
- **Halász's inequality** takes a dispersion hypothesis — and **the certificate IS that
  hypothesis** (no relations of weight `<16` ⟹ low `ℓ`-fold energies vanish), already proved,
  perfect at the levels the inequality consumes.
- **Inverse LO** (Tao–Vu, Nguyen–Vu): a beyond-crystal fiber forces the increments into a
  generalized arithmetic progression — sum-product territory; the structured case terminates at
  the **cyclotomic-unit lattice** (index `h⁻=2^{63.18}`), which is *also* where the upstairs unit
  rigidity lives. **The two chiralities meet in the cyclotomic units.**

---

## 4. The placement — three anchors, one frontier

The prize sits at the **common effectivity frontier of three fields**:

| anchor | field | the shared edge |
|---|---|---|
| RSD / reverse Minkowski | lattices | pointwise theta vs the proven Hecke average |
| effective Laurent / Manin–Mumford | unlikely intersections | effective coset counts vs qualitative finiteness |
| effective measure rigidity at zero entropy | ergodic theory | the notoriously ineffective case |

The problem couples a **zero-entropy** 2-adic system (the fold/doubling) with a
**positive-entropy** multiplicative system (mod `p`); an attack is a resonance; Furstenberg
**disjointness** says joinings are confined to algebraic invariants — and the session's
family-level classification (crystal + fiber = the only invariants) is exactly that, proved
elementarily. **The frontier passes between the prize's last two rungs, one lattice spacing
wide:** rung 4 (`124/256`, 122 bits slack) is a theorem-in-waiting for lossy effective
mathematics; rung 3 (`125/256`, the answer, 2.85 bits) needs a **sharp-stability** theorem that
would be a first in any of the three fields. The LO route is precisely the **intersection of the
three anchors' effective fragments** — circumnavigating the frontier, never crossing it.

---

## 5. The closures (what is DEAD, and why — each a load-bearing negative)

1. **Crystal tower conjecture** — refuted: extremal profiles are deltas, lifts preserve them
   (measured, R139). Single-crystal picture stands.
2. **Positivity beyond Kraft** — product certificates: proved impossible (156-A); general
   pair-profile certificates: **limit-cone infeasible for `n≥48`** (R158), the cone generated by
   Pascal's `(1,−2,1)`. The Kraft theorem (155-A) is the method's *entire* yield.
3. **Collision-moment hierarchy** — void at **all orders** `r`, `r=2` (Johnson) always best
   (144-B, two lines).
4. **Algebra-fiber Prony `r≤13`** — refuted: mod-`g` products are **Möbius transforms** of
   torsion, generate no small subgroup (R159). `r=a+1` is the front line, not extensible.
5. **Word-space compression / symmetrization** — refuted categorically: lists are global in the
   word, compression is local; measured defects all-negative on the extremal (R165). Naive
   symmetrization also dies at rung 1 (even words have empty rung-1 lists, R161).
6. **Multi-pairing rescue** — closed by the exact identity `Σ_ξ F_ξ(A) = C(131,2)` (R153).
7. **Incidence formulation of safety** — degenerate: max is the trivial ceiling, attained on the
   code (R133).
8. **Second moment / Freiman / Cohn–Elkies / modular / averaging-over-α / fold-telescope** —
   all closed earlier with reasons (carried from `SYNTHESIS_111_131`).

**The pattern:** every elementary "count-and-bound" method has been exhausted with a proof or
measurement of its limit. What remains is irreducibly a **sharp/effective** statement.

---

## 6. Intuitions (belief, with confidence)

- **[high]** The answers are `125/256` and `126/256`; the crystal is the unique extremal up to
  symmetry; the true margin is the one-loop `2^{3.83}`, 2.85 bits surviving. Evidence: the
  designed-coincidence texture (`n≈log₂|𝔽|`, MacWilliams fixed rate `ρ=1/2`, `p≈2^n`, `ε*` one
  loop up, list-margin `=C(128,64)/2` exactly), and that every probe found structure.
- **[high]** Rung 4 (`124/256`) is provable with current mathematics — two independent chains
  (sparse Halász downstairs; frames/forbidden-flatness upstairs) converge on 140-A′, both with
  only elementary-shaped missing links, inside 122 bits of slack.
- **[medium]** RSD will be proved for **cyclotomic-stable** lattices before the general case, via
  the frame/profile-variance structure (the `ζ`-symmetry gives semistability *and* the circulant
  frames). Caveat: HMTVZ local maxima live in the general case — the orbit structure may exclude
  them, or may not.
- **[medium]** The sharp constant (rung 3) is an **inverse-LO stability** theorem in
  increment-space — the extremal pairing is a property of the fixed increments, immune to the
  compression obstruction. It is frontier-grade in all three fields.
- **[belief, unprovable by current means]** The exceptional set of 143-A is actually **empty**;
  every admissible field has `δ*=125/256`. Heuristic distance to a violation is astronomical —
  which is exactly what pointwise problems are made of.
- **The three trusted numbers:** 2.85 bits (the margin, real — nothing stacks); `2^{−101.7}` (the
  density, believed to be truly 0); `h⁻ = 2^{63.18}` (the class number — in the final constants
  of **both** halves, via the cyclotomic units).

---

## 7. Directions, ranked (for whoever continues)

1. **The fiber tower (elementary, now).** Extend R166: `max_λ N_m(λ)` for `m=4,5,…` via the
   2-invertibility-gated collision supply; feed the low-shell counts (certificate + Jensen) into
   a sparse-Halász induction; target `N_m(𝔭)≤2^{m/2+66}` (140-A′) ⟹ **rung 4 unconditional**.
   The single most actionable thread.
2. **Cyclotomic-stable RSD (upstairs, elementary-geometric).** Quantitative forbidden flatness
   (profile variance `≥ c·m²·(AM–GM gap)`) + the Welch/frame sum rule (measured near-tight) ⟹
   shell bounds without units/class-group. Chain 2 of R161.
3. **Inverse-LO stability (the sharp constant).** Nguyen–Vu-type: which fibers of the fixed
   torsion increment system are near-maximal, at `(1+2^{−2.85})` precision. The only route to
   `125/256`; increment-space.
4. **Footprint / slice-rank (untried, cheap).** Croot–Lev–Pach/Ellenberg–Gijswijt degree
   counting on the interpolable-set counts `N_j(w)` (point counts of the apolarity variety);
   constants are binomial tails (Pascal). One-day first experiment. R161 Chain 6.
5. **Effective Laurent for the general-position downstairs system** — coset families are
   *excluded* by general position, the regime where char-0 finiteness is strongest; effective
   counts could beat ESS's general bounds. R159.
6. **Subagent tasks queued** (none may spawn until the user authorizes): the "first above
   Johnson for a fixed smooth domain" priority check on 151-A; the exact RSD-conjecture
   quantifiers at source; the sparse-regime Halász/LO literature (does it exist in embryo?);
   corpus fixes flagged long ago (audit_TR25-169 §3 vs yuan_zhu; [GR06] Thms 6.10/6.13).

---

## 8. Methodology that worked (for continuity)

Exact small-parameter computation → extract an identity → verify → extrapolate with a stated
asymptotic; every round ends "the prize is not proved"; every claim carries fences (scope +
uncertainty). **Refutations were as valuable as proofs** — nine closures, each with a measured or
proved reason, are what make the map trustworthy. Two self-corrections this session worth
remembering as pattern: the `r≤7` fiber overclaim (collision vectors aren't ternary) and the
compression lemma (global-vs-local category error) — both caught by *insisting on the exact
statement and measuring it* rather than trusting the heuristic. The fold/coefficient-domain
change of variables (R149) and the Littlewood–Offord reframing (R160) were the two moves that
unlocked the most; when stuck, **change the ring you compute in.**

**The prize is not proved.** Its final form: two one-point-versus-average statements — RSD (or
140-A′) upstairs, inverse-LO stability downstairs — everything else theorem, at a frontier three
fields share, one loop and one lattice-spacing wide.
