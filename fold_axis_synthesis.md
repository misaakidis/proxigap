# The fold is the axis: both grand challenges have the same folding-invariant core

*2026-07-19. A synthesis across the two grand challenges (LIST and MCA),
FRI-native. The claim: the hard core of BOTH challenges is the
folding-invariant sublist, and the fold map x ↦ x² is the structural axis
of the entire prize. Tags as elsewhere; the coincidence of the two
condensates is definitional/proved, the shared gas anti-concentration is
[conj], stress-verified.*

## The observation

The two grand challenges are logically independent as quantities (LIST:
Λ_max(m); MCA: ε_mca(𝒞,δ); `objects.md`). But their two-fluid
decompositions have the *same condensate*:

- **List condensate** (`gas_pair_lemma.md`): the m-sets / polynomials that
  saturate the value-distribution bound are those with ∏_A(x) = f(x²) — i.e.
  A closed under x ↦ −x. Verified: μ₄-cosets (∏_A = f(x⁴), fold-invariant to
  depth 2) saturate the per-fiber bound n/(w+1) for EVERY such A, μ₂
  (antipodal) is intermediate, generic is annealed — a clean hierarchy
  tracking fold depth (`experiments/Gj_stress.py` + fold-depth test).
- **MCA condensate** (`dichotomy_lemma.md` Thm 2, Lean): the persistent
  sector of a FRI line is supported *exactly* on the antipodal-symmetry
  locus of the committed word — words fixed by x ↦ −x.

x ↦ −x is the kernel of the fold x ↦ x². So **both condensates are the
folding-invariant sublist**, and both gases are folding-*generic*. This is
not a coincidence to be explained; the two structured sublists are literally
the same set of symmetry-carrying objects, seen through two different
quantities.

## The synthesis

**The fold map x ↦ x² is the structural axis of the prize.** Along it:

| | folding-invariant (condensate) | folding-generic (gas) |
|---|---|---|
| what it is | ∏ = f(x²) / antipodal-symmetric; exactly countable (Sivek/Lam–Leung antipodal tower) | everything else |
| LIST (Λ_max) | saturates value-dist bound n/(w+1); the KKH sublist | annealed C(n,m)/q^w |
| MCA (ε_mca) | the persistent sector; the KKH counterexamples | B8 annealed / B2⁺ / B10 |
| under FRI folding | INVARIANT by construction (survives every round) | KILLED by fresh fold randomness |
| where it dominates | only at the boundary δ = capacity − Θ(1/log n) (reserve law) | throughout the interior |

So the entire prize, across both challenges, reduces to two things about the
fold axis:
1. **The folding-invariant condensate** — exactly countable (antipodal /
   μ_{2^j}-coset tower), saturating the root-counting bound, and — by the
   reserve law — dominant only at the Θ(1/log n) boundary.
2. **The folding-generic gas** — one anti-concentration statement (generic =
   annealed), the SAME open kernel for both challenges (LIST gas: value
   distribution of a generic degree-(w+1) polynomial on μ_n annealed; MCA
   gas: B8, cluster count annealed), stress-verified to n=64 on the LIST
   side, census-verified on the MCA side.

## Meaning for FRI

FRI's fold is not merely the efficiency mechanism (radix-2 FFT / recursion)
— it is the exact axis of the prize's hardness:

- **FRI's own randomness attacks the gas.** Each round draws a fresh fold
  challenge; the folding-generic gas is exactly what fresh randomness kills.
  The adversary's committed word is fixed before the challenge, so it cannot
  adaptively concentrate on the gas. What survives folding is, by definition,
  the folding-invariant condensate.
- **The condensate is what FRI cannot fold away — and it is exactly
  countable.** The surviving sublist is the antipodal/μ_{2^j}-invariant
  tower, whose size is the Sivek/Lam–Leung count (already formalized,
  KKH.lean), and which — by the reserve law capacity − δ* = H₂(ρ)/log q — is
  poly throughout the interior and only reaches n^c at the boundary.
- **Hence the FRI-relevant residual is the descent of the condensate.** A
  word far from the code has (generically) a folding-generic odd part (the
  FRI-escape probe: 99% of far words), so B8 applies and the round is sound.
  The exceptional committed words are exactly those whose odd part is
  folding-invariant-structured — and folding-invariance is preserved down the
  tower, so the same condensate reappears one level down. The FRI kernel is
  the descent of a single exactly-countable object, not an amorphous middle
  band.
- **The reserve is the price of a small field, not of structure.** capacity −
  δ* = H₂(ρ)/log q: enlarging q (resolution) shrinks the reserve toward the
  Singleton 1/n; the folding-invariant condensate is a second-order
  correction on top. FRI pays Θ(1/log q) of proximity for keeping q
  polynomial (FFT-friendly), and that — not the condensate — is the leading
  term in the proof-size gap the prize is about.

## Status

Coincidence of the two condensates (= folding-invariant sublist):
[definitional + verified — μ_{2^j} saturation hierarchy, and MCA persistent =
antipodal locus is Lean]. The shared gas anti-concentration: [conj],
stress-verified to n=64 (LIST) / census (MCA). The synthesis reframes the
prize as ONE anti-concentration (folding-generic = annealed) plus ONE
exactly-countable, boundary-confined, folding-invariant condensate — with the
fold map x ↦ x² as the common axis. Both grand challenges, and FRI soundness,
live on it.
