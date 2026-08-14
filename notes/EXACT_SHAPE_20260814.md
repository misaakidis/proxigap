# THE EXACT SHAPE: one classical story — vanishing sums of roots of unity — with six faces
**2026-08-14.** Requested: a pure derivations round on structures, symmetries/antipodals,
topology, projective geometry, stabilizers, energy/entropy/orbits, and primes — the exact shape,
no statistics, no counting tricks. Delivered: the recognition that **every structured object the
program has measured is a face of one classical subject — vanishing sums of roots of unity and
torsion points on subvarieties of tori** — plus five new exact derivations, two of them verified
against witness data this round (`notes/data_exact_shape_checks.txt`). The p=97 richness
adjudication (`15de7d2`: CAT richness does *not* track accident status) is consistent with, and
explained by, the picture below: the coset law and the accident spectrum are *different faces*
(torsion geometry vs. reduction arithmetic) of the one story, so neither should predict the
other pointwise. HANDOFF untouched.

---

## 0. The dictionary (the round's thesis, in one table)

| Program object (measured/proved) | Classical face | Exact statement |
|---|---|---|
| `char0(M)`, comb, "floor is the fold" | **Lam–Leung** | vanishing `±1` sums of `M`-th roots; for `M = 2^a` minimal relations = antipodal pairs |
| CAT: witness set = one `μ_g`-coset + O(1) pts | **Laurent / Ihara–Serre–Tate** (toric Manin–Mumford) | torsion points on a curve in `G_m` lie in finitely many torsion cosets + finite set |
| γ-coset law (bad slopes = one `μ16`-coset) | same theorem, other projection | torsion structure of the incidence surface in `G_m²`, γ-direction |
| the "+1 exceptional point" at `k=2` | **Mann / Conway–Jones** | non-degenerate 4-term vanishing sums have ratio order dividing 6 |
| accident spectrum, `P_max`, finite audits | **Liouville** at the ideal `𝔭` | split primes with `ℓ∞`-minimum 1 in the power basis (§2) |
| orbit quantization `M \| A(p)` | **integral-domain freeness** (§3) | `(ζ^k−1)` is injective on `ℤ[ζ]` — no case analysis at all |
| gas/accidents = char-p-only coincidences | **reduction of Mann mod p** | the mod-p failure set of a char-0 classification, height-bounded |

The rest of the note derives each new row.

## 1. Projective/torsion geometry: the CAT proof skeleton is Mann's theorem

At `k = 2` with a monomial pencil, an agreement point is a domain element `x ∈ μ_n` where
`f₁ + γf₂ − c` vanishes, i.e. a **4-term vanishing sum** `λ₁x^a + λ₂x^b + λ₃x + λ₄ = 0` with
fixed coefficients. Classify by degeneracy, exactly:

- **Degenerate solutions** (a proper sub-sum vanishes). For 4 terms the only proper pattern is
  2+2 (no 1-term vanishes, so 3+1 is impossible): two two-term cancellations
  `λᵢx^{eᵢ} = −λⱼx^{eⱼ}`, each forcing `x^{eᵢ−eⱼ} = const`. There are exactly **3 pairings**
  (`{a,b}{1,0}`, `{a,1}{b,0}`, `{a,0}{b,1}`), and each confines `x` to a **coset of
  `μ_g`, `g = gcd(Δe, n)`** — the measured "one `μ_g`-coset", with the pairing selected by `γ`.
- **Non-degenerate solutions.** Mann's theorem (rational coefficients, char 0): all ratios of
  the four root-of-unity parts have order dividing `Π_{p ≤ 4} p = 6`. So a non-degenerate
  agreement point satisfies `x^{Δe} ∈ μ_6`-type constraints — a **bounded exceptional set**,
  uniformly in `n` and the field. The measured "+ exactly 1 point" sits inside Mann's ≤ 6.

So the CAT shape — *coset plus bounded exceptions* — is not an empirical regularity: it is the
degenerate/non-degenerate dichotomy of vanishing sums, and in char 0 this is a complete proof
strategy for T1 at `k = 2`. For general sparse words it is Laurent's theorem (torsion points on
a subvariety of a torus lie in finitely many torsion cosets contained in it): **the witness-set
law and the γ-coset law are the two coordinate projections of the same torsion-coset structure
on the incidence surface in `G_m²`.** The one genuinely open leg is the transfer mod p: Mann and
Laurent are char-0 theorems, and their mod-p failure set is — by definition — our accident
sector, governed by the same Liouville bound per configuration (finite, auditable). *The two
halves of the program (CAT structure; accident spectrum) are literally the two halves of
reducing one classical theorem mod p.*

**Citation flag:** Mann 1965, Conway–Jones 1976, Laurent 1984, Ihara–Serre–Tate (curves case)
are cited from memory here and must be source-verified before any formal use — next lit round
should fetch Mann and Conway–Jones alongside Cho26a/b.

## 2. The accident spectrum's exact shape: an `ℓ∞` shortest-vector locus

Fix `M = 2^a`, and identify `w ∈ {−1,0,1}^{M/2}` with the ternary polynomial `W(x) = Σ w_c x^c`.
Then, exactly:

> `p` is an accident prime of `(M,1)` ⟺ `p ≡ 1 (mod M)` and `p | Res(Φ_M, W)` for some ternary
> `W ≠ 0` ⟺ the split prime ideal `𝔭 = (p, ζ − ω) ⊂ ℤ[ζ_M]`, written in **power-basis
> coordinates** (where it is an integer lattice of index `p` in `ℤ^{φ(M)}`), contains a nonzero
> vector of `ℓ∞`-norm 1.

**The accident spectrum is an `ℓ∞ shortest-vector locus**: `Spec(M) = {p split :
λ₁^{ℓ∞}(𝔭) = 1}`, and `P_max(M)` is the largest split prime whose ideal still touches the
ternary cube.* The resultant form `Res(Φ_M, W)` makes the finiteness a one-line height bound
(`|Res| ≤ (M/2)^{φ(M)/2}`) and connects the spectrum to the classical arithmetic of cyclotomic
resultants. No counting anywhere: which primes appear is a lattice-geometry question about which
ideals reach the cube.

**The `p = 17` structure, resolved to a single object (verified this round):** the antisymmetric
class at 17 — the one nonzero `t(p)` in the whole `M = 16` spectrum — is exactly **one
signed-shift orbit of one cube vertex**, the Littlewood polynomial with coefficients
`(−1,−1,−1,1,−1,−1,1,−1)`. Vertices (`ℓ∞ = 1` with *full* support) are the deepest points of the
cube; only the smallest split prime, whose ideal is densest, reaches them. The `A(17) = 3600`
anomaly is, in the end, one polynomial.

## 3. Stabilizers, redone: the true action is free — the exception was a coordinate artifact

Yesterday's Orbit Theorem needed a case analysis (`(M/2, −1)` twisted stabilizers). In the ideal
picture it evaporates. Multiplication by `ζ` preserves both the ideal `𝔭` (it's an ideal) and
the ternary cube (in the power basis it acts as the **signed shift** — the companion matrix of
`x^{M/2} + 1`: shift with a sign flip at the wrap; the antipodal map is `ζ^{M/2} = −1`). For any
`k ≢ 0 (mod M)`, `ζ^k − 1` is a nonzero element of the integral domain `ℤ[ζ]`, so
`ζ^k v = v ⟹ v = 0`:

> **The `⟨ζ⟩`-action (order `M`) on nonzero ideal-cube vectors is free — by integrality alone,
> no aperiodicity argument, no case split.** Hence `M | (per-ideal witness count)` always.

The η-level antisymmetric exception is now revealed as pure bookkeeping of the 2-to-1 covering
`η ↦ ±w`: on the object that matters (the ideal-lattice vector), freeness is unconditional. The
full symmetry group of the total accident variety (union over the `φ(M)` primes above `p`) is
the **holomorph** `ℤ/M ⋊ (ℤ/M)^×` (order `M·φ(M)` = 128 at `M=16`): the `ℤ/M`-part acts within
each ideal (freely), the Galois part permutes the ideals — which is exactly the banked "Galois
orbit quantization", now with its group named.

## 4. The fold as spectral inheritance: the odd sector carries everything (new theorem, verified)

> **Theorem (even-support exclusion).** Every accident witness at `(16,1)` has at least one odd
> position in its support. *Proof:* if `supp(w)` is even, `W(x) = v(x²)` with `v` ternary of
> degree `< 4`, so `W(ζ_16) = v(ζ_8) ∈ ℤ[ζ_8]` and `Norm_{ℚ(ζ16)}(W) = (Norm_{ℚ(ζ8)}(v))²`. The
> `M = 8` norm image is `{1,2,4,8,9}` (yesterday's computation), whose prime divisors are
> `{2,3}` — no prime `≡ 1 (mod 16)` divides a square of these. ∎

Verified: **0 even-only witnesses among all 864 witnesses at all 11 primes.** The general
principle: *the fold embeds the `(M/2)`-cell's spectrum into the even sector of the `M`-cell, so
each cell's genuinely new spectrum is entirely odd-sector-borne* — and since `M = 8` is empty,
the whole `M = 16` spectrum lives in the odd sector. This is the exact-shape counterpart of the
season's "the odd sector is the program": here it is a theorem about where accidents *can* live.

More generally the **energy levels are indexed by Galois symmetry type**: a witness fixed by a
subgroup `H ≤ Gal` has `Norm = (subfield norm)^{|H|}`, so symmetric witnesses inherit the
(smaller, often empty) spectra of subfield cells, and the top of the spectrum — the large
accident primes — requires Galois-generic witnesses. The spectrum is stratified by stabilizer,
exactly, before any counting.

## 5. Topology: why 2-powers are clean — the relation module vanishes

The vanishing lattice `L_M = ker(ℤ^M → ℤ[ζ_M])` has rank `M − φ(M)`. Two exact computations:

- **`M = 2^a`:** the `M/2` antipodal-pair vectors `e_c + e_{c+M/2}` have pairwise-disjoint
  supports (independent) and count exactly `M − φ(M) = M/2`; and any vanishing `v` satisfies
  `v_c = v_{c+M/2}` (the reduced sum runs over a power basis), so they **span with index 1: a
  lattice basis, zero relations.** The intersection poset of the fold arrangement is a **chain**
  — Möbius-trivial, contractible nerve — which is *why* the comb ledger is exact with no
  inclusion–exclusion and why every 2-power computation this season came out clean.
- **`M = pq` (distinct odd primes):** comb generators number `p + q`, the rank is
  `pq − (p−1)(q−1) = p + q − 1`, so the relation module has rank exactly **1** — the single
  relation `Σ(p-combs) = Σ(q-combs) = all-ones`. ∎

The super-multiplicativity of `T(m)` (`T(15) = 146,854 ≫ T(3)·T(5)`) is the quantitative shadow
of this nontrivial relation module — the divisor poset of composite `m` is a product of chains
with genuine topology, and its relations are the "cross-terms" the closed form `T(m)` absorbs.
(The exact identity between `T(m)` and the relation module's contribution is *not* derived here
— flagged as open, not assumed.) **Smoothness of the prize domain = contractibility of the
periodic sector's poset.** That is the topological content of Definition 2.12's extremality.

## 6. Energy and entropy, exactly

The energy is the integer `E(w) = |Norm(W(ζ))| = |Res(Φ_M, W)|` — not a statistic. Its logarithm
is the archimedean action `Σ_σ log|W(ζ)|_σ`, and the Burg deficit `D = log(AM/GM)` of
`{|W|²_σ}` is the exact functional measuring how far a witness sits below the flat
(equal-modulus) configuration — zero iff `|W|` is constant across embeddings. The two exact
sentences that replace all the statistics:

1. **The spectrum is the prime-divisor image of the energy map**, stratified by Galois symmetry
   type (§4): `Spec(M) = ⋃_strata {p ≡ 1 (M) : p | E(w), w in stratum}`, each stratum's image
   controlled by its own (subfield) height bound.
2. **Entropy enters only as dimension**: the cube `{−1,0,1}^{M/2}` is the configuration space;
   its `log₂ 3`-per-coordinate size against the ideal's covolume `p` decides *density* (Pillar
   IV, the one asymptotic pillar) — but every individual accident is an exact lattice incidence,
   and the whole spectrum is finite before any densities are invoked.

## 7. What this round changes, and fences

**Changes.** (i) T1/CAT now has a named classical proof skeleton (Mann → degenerate cosets +
bounded exceptions; Laurent for the general shape) instead of a measurement plus a gcd-trick
sketch — the open leg is precisely the mod-p transfer, and that leg is the accident sector
itself, already instrumented. (ii) The Orbit Theorem simplifies to integral-domain freeness —
the version worth formalizing. (iii) Two new exact theorems banked and verified: even-support
exclusion (all accidents are odd-borne) and the `p=17` single-vertex-orbit identification.
(iv) The spectrum has an intrinsic geometric definition — `ℓ∞`-minimum-1 locus of split ideals —
independent of any enumeration.

**Fences.** Mann/Conway–Jones/Laurent citations are from memory and must be source-verified
before formal use (explicitly queued for the next lit round). The Mann skeleton proves a char-0
statement; the mod-p CAT remains open pending the transfer leg. §5's `T(m)`-vs-relation-module
link is qualitative beyond the two proved computations. Nothing here proves the prize; this
round names the shapes so the remaining open legs are statements *about identified classical
objects* rather than about our own measurements. HANDOFF untouched per instruction.
