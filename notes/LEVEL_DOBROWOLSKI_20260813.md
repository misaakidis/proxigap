# THE LEVEL PROBLEM ATTACKED — closure, the three-place squeeze, dyadic rigidity, and the geometry of the tower
**2026-08-13.** Executes HANDOFF §4 item 1 (the Dobrowolski-shaped level attack) and answers
the round's questions: triangles/diagonals, the tower's geometry, and a wide-lens sweep.
Two new theorems (deep-scale closure; the three-place squeeze), one new exact mechanism
(dyadic rigidity, which **solves two instances completely** and explains the Fermat anomaly),
one measured discovery (the excess is *quantized*), and a geometry dictionary. Code
`experiments/level_dobrowolski_20260813.py`, data `notes/data_level_dobrowolski.txt` —
zero violations. HANDOFF untouched per instruction.

---

## 1. The Dobrowolski attack, executed — what his mechanism becomes here

Dobrowolski's proof has three moving parts: (i) the Frobenius congruence `f(x^q) ≡ f(x)^q
(mod q)` for auxiliary small primes `q`; (ii) resultant divisibility (`q^d | Res(f(x), f(x^q))`);
(iii) the archimedean/Mahler bound. Transported to the level problem
(`E ∈ ℤ[x]`, `deg E < m/2`, height ≤ `2^ℓ`, `E(w^k) ≡ 0 (mod p)` at odd `k ≤ h_ℓ`):

- **The `q = 2` Frobenius IS the fold tower.** `E(x)² ≡ E(x²) (mod 2)` is the squaring map
  between levels; iterating it is Theorem V's mod-2 law. On the domain `μ_{2^b}` the only
  "cheap" Frobenius prime is 2, and **the tower has already spent it** — that is what the tower
  *is*. (This also names the tower: it is the mod-2 Dobrowolski descent, made exact.)
- **Odd-`q` Frobenius is a dilation.** `x ↦ x^q` permutes each level (`k ↦ qk` preserves
  `v₂(k)`), i.e. acts by the dilation group — which fixes the solution census (the old void
  lever). No new leverage.
- **Consecutiveness of the vanishing points buys only BCH.** `E` vanishing at the `c` points
  `w, w³, …` of a geometric progression: the Vandermonde/Skolem argument gives support
  `> c` — the **BCH bound**. Proposition U″ (Newton on the ±1 alphabet) already gives support
  `> h_ℓ ≈ 2c`: **U″ is the binary-alphabet doubling of BCH at each level, and Conjecture MW
  is the same doubling asserted globally.** No multiplicity boost exists (no reason for
  `E'(w^k) ≡ 0`).
- **The archimedean side is Landau-attained.** Within the norm method the exponent
  `4⌈h_ℓ/2⌉/m` of Theorem S is sharp; Smyth/Dobrowolski lower bounds on Mahler measure point
  the wrong way (we need upper bounds, and Parseval+AM–GM is the truth for ±1 profiles).

**Priced conclusion:** the single-level statement is finished — its pointwise content is
Theorem S and U″, its exponent is sharp, and its remaining content is *cross-level*. The two
genuinely new outputs of the attack are below: both work by **routing around the entry-growth
no-go instead of improving the per-level exponent**.

## 2. Theorem D — deep-scale closure  **[PROVEN; verified against every census cell]**

In the telescoped recursion (`TOWER_MASSGAP` §4)

```text
    N(n, h)  =  Σ_ℓ  N_asym(n/2^ℓ, ⌊h/2^ℓ⌋)  +  crystal bottom,
```

each scale is a **fresh subset instance**: symmetric descent has *no entry growth* (`v` stays
`{0, 2^ℓ}` = a rescaled subset), so Theorem S applies at each scale's own level 0 to a clean
±1 object. Hence:

> **Theorem D.** `N_asym(m, h') = 0` whenever `p^{4⌈h'/2⌉/m} > 2·min(j', m−j')` (s-form; the
> weaker m-form replaces the right side by `m`). Equivalently, writing `s = min(j, n−j)`:
> **every scale of depth `ℓ > ℓ* := 1 + log₂ s − 2hb/n` contributes zero.** The census
> truncates from below.

The no-go's `4^ℓ` entry-growth ledger afflicts only asymmetric-then-descend paths; the
recursion descends *before* the first asymmetry, where folding is free. Prize profile
(`n = 2^{20}`, `b = 255`, data §D): at `δ_B` all but one scale is closed (recovering the height
flank within one bit — the odd-half loss and the difference-vector gain cancel); mid-strip
**5–6 of ~15 scales are closed unconditionally**; at `r_E` none are. The open problem is now
finitely many shallow scales, each an `N_asym` with the heavy-`S` floor.

Small-scale check: the predicate is never contradicted; where it does not fire, asymmetry may
still vanish (truth stronger) — and §3 explains several of those zeros exactly.

## 3. Dyadic rigidity — two instances solved exactly, the Fermat anomaly explained

At `p = 65537 = 2^{16}+1`: `2^{16} ≡ −1`, so `ord_p(2) = 32` and **`μ_32 = {±2^k : k < 16}`
exactly** (verified as sets). A subset-sum `≡ 0 (mod p)` lifts to a signed dyadic integer of
absolute value `≤ 2^{16}−1 < p`, hence vanishes **in ℤ**, hence (uniqueness of signed dyadic
digits) is the zero vector: every `h = 1` solution is symmetric. Recursively (`μ_16 = ⟨4⟩`,
base-4 digits), the whole tower is rigid:

> **At `p | 2^{m/2}+1` with `2^{m/2} ≤ p` (equivalently `ord_p(2) = m`), the `(m, h)` instance
> has ZERO accidentals at every `h`: the solution set is exactly Theorem A's crystals.**

Confirmed exactly: `N(32, 65537, h) = 65535 / 255 / 255` for `h = 1/2/3` — the crystal counts
on the nose. Same mechanism proves the previously unexplained zero at `(16, 257)`
(`2^8 ≡ −1 (mod 257)`). **The Fermat-prime sign puzzle is resolved:** the domain there has a
global small-height ℤ-model, so *zero-sum* accidentals are annihilated (digit uniqueness)
while *energy* coincidences are amplified (dyadic carry identities like
`2^{k+1} − 2^k = 2^{k−1} + 2^{k−1}` — exactly the measured `E_+` spike). Energy up, zero-sums
down, one cause. The §6-hazard of the HANDOFF gets its mechanism: `v₂(p−1)` was a proxy;
the real phase variable is **the height of the smallest multiplicative ℤ-model of the domain**
(`ord_p(2)`, and more generally `ord_p(q)` for small `q`). Rigid fields: dyadic closure
reaches `m ≤ 2log₂p ≈ 510` — four scales deeper than Theorem S's `m log₂ m ≤ 4⌈h'/2⌉b` — but
only on the `ord_p(2) = m` fiber. (Prize-relevant curiosity: prime factors of Fermat numbers
`F_t`, `t ≥ 20`, are `≡ 1 (mod 2^{t+2})`, hence admissible fields where deep scales are
dyadically rigid.)

## 4. Proposition SV — the three-place squeeze  **[PROVEN; verified, 0 violations]**

For an asymmetric-at-top solution with difference vector `d` (level `ℓ`, `α = E(ζ_m)`,
`N = |N(α)|` = the negacyclic determinant of `d`): `p^{c}` and `2^{v₂(N)}` both divide `N`,
and the archimedean bound caps it, so

> `c·log₂ p  +  v₂(N)  ≤  (m/4)·log₂ ‖d‖₂²`,   `c = ⌈h_ℓ/2⌉` —

**the places 2, p, ∞ of the product formula in one inequality.** `v₂(N)` is exactly Theorem
V's computable quantity (the negacyclic determinant's 2-valuation, given by the tree-mask
law). Consequence: heavy asymmetric sets must be **2-adically incoherent** — a difference
vector whose support has crystal-like mod-2 fold structure inflates `v₂(N)` and dies below
the S-threshold. Verified on all 10 496 asymmetric solutions at `(32, 786433, h=1)` and all
128 at `(32, 12289, h=2)`: zero violations; realized `v₂(N)` reaches 5 and 10 with minimum
slack 9.99 and 13.09 bits — the 2-adic place already bites on real solutions.

## 5. The measured discovery — the excess is quantized

The asymmetric counts where accidentals exist are **not gas**:

| cell | asym | annealed | ratio | `\|S\|` histogram |
|---|---|---|---|---|
| `(32, 12289, h=1)` | 341 248 | 349 492 | 0.976 | broad (annealed-like) |
| `(32, 786433, h=1)` | 10 496 | 5461 | **1.922** | **8: 8192, 10: 2048, 13: 256** |
| `(32, 12289, h=2)` | 128 | 28 | **4.50** | **12: 128** |

The excess sits in **exact powers of two** at three sharp support values — structured orbit
families, not fluctuations. `ord_p(2) = 3·2^{17}` at 786433 rules out plain dyadic coherence;
the correlation on this (small) sample: the two excess primes have `3 | p−1`, the two rigid
primes have `p−1` a pure 2-power. **Registered measurable for a next round:** identify one
`|S| = 8` family explicitly (print its exponent multiset; test whether the families are
dilation×negation orbits of a single identity, and whether `μ_3`-related structure mod `p`
is the carrier). If these families admit a closed form, the `h' = 1` scale gets an exact
census term instead of a bound — the sandwich's method (classify, then count) reaching the
top scale.

## 6. Triangles and the diagonals

The diagonals do point at triangles — at exactly one place. The top surviving scale
(`ℓ = ⌊log₂ h⌋`, `h_ℓ = 1`) carries a **single odd-moment condition**: a signed subset-sum
`Σ ± a = 0` in `μ_m`. Its minimal objects of support 3 are the **GV triangles** `u+v+w = 0`
(Stepanov's home turf, `O(m^{5/3})`, elementary-adjacent); support-4 irreducibles are the
additive-energy quadruples; the general hierarchy is Konyagin's `T_d(Γ) ≪ |Γ|^{2d−2+2^{1−d}}`
— the one cell of the tower where the existing small-subgroup literature applies *verbatim*.
For `h_ℓ ≥ 2` no literature exists (the lit review's verdict), but the elementary floor is
also better there (U″ = doubled BCH). So the honest map: **triangles close the bottom of the
top scale; Newton/BCH floors every scale; heights close the deep scales (Theorem D); the
open region is the shallow scales' large-|S| counts** — plus the §5 families, which are the
first evidence that even those may be classifiable rather than merely boundable. There is
also a second triangle in the round: the **place triangle** `{2, p, ∞}` of Proposition SV —
the proof-side geometry mirroring the object-side one.

## 7. The geometry of the tower — the dictionary

- **Wavelets / Littlewood–Paley.** The tower is the dyadic multiresolution of `μ_{2^b}`;
  `d_ℓ` are the Haar detail coefficients; **Theorem T says the moment conditions are diagonal
  in the Haar basis** — frequency `k` with `v₂(k) = ℓ` lives in detail space `W_ℓ`. Crystal =
  all details vanish below the gap depth (band-limited from below). The gap `[1, h]` is an
  *interval* (archimedean ball) split across *dyadic* blocks — the two geometries of the
  ultrametric note meeting in the conditions themselves.
- **Isogeny/functor.** Squaring is the `[2]`-isogeny of `𝔾_m`; the pushforward splits as
  `[2]_*𝒪 = 𝒪 ⊕ L` (invariant/anti-invariant line bundles), and the tower iterates it:
  **Theorem T is the statement that the moment functor is graded by the iterated even/odd
  pushforward decomposition.** The deck transformation is the antipode; the mixed cell is a
  section stuck between the two summands.
- **Dynamics/mirror.** Exponents double (`e ↦ 2e`): the spatial tower is the doubling map's
  symbolic dynamics. Frequencies halve: the dual tree. **DFT exchanges the two trees** — the
  self-duality of `μ_{2^b}`; crystals are the self-dual points (comb ↦ comb). Each original
  condition `p_k = 0` sits on one dual-tree orbit `{odd·2^ℓ}`, one condition per level — the
  frequency tree's shadow of the gap interval is the `⌈h/2^ℓ⌉` profile.
- **Lattices.** The level lattice `{E : E(w^k) ≡ 0 (p), k ∈ K}` is a **partial-Vandermonde
  (PASS/PV-Knap-type) lattice** over the 2-power cyclotomic. Theorem S is a proven lower
  bound `λ₁² ≥ p^{4|K|/m}` on its first minimum for `K` = an odd interval; char-0 rigidity
  says it has *no* ±1 vectors at all; the counting question is its theta series in small
  balls. Flag: check the PASS/Vandermonde-SIS literature for theta-series results (and
  conversely, whether our λ₁ bound and rigidity are new there — possible export).
- **Energy/entropy.** The equipartition identity (each fold level carries exactly `n` of the
  2-adic pair energy) now pairs with the mass gap (each asymmetric level carries `≥ p^{2h/n}`
  of ℓ₂ mass) — **budget per shell, floor per shell**. Entropy chain rule along the
  filtration: `log N = Σ_ℓ H(d_ℓ | v_{ℓ+1})` — the counting form of the tower. The
  **graded transversality conjecture** (new, refines S-B″): for every scale,
  `log N_asym(n/2^ℓ, h_ℓ) ≤ max(0, annealed_ℓ) + O(log n)`. Theorem D proves its deep
  scales (where the right side is 0); the crystal branch is its exact bottom; fold-balance
  is its typical-case form. This is the sharpest statement of the remaining problem.
- **Knots.** The tower supplies the concatenation structure a Kesten pattern argument needs
  *scale by scale* (levels concatenate; antipodal pairs insert at any level). Still a
  candidate, now with the right monoid named: the tower monoid, not the flat solution monoid.
- **Inversions.** Antipode (`a ↦ −a`) generates the tower; mirror (`a ↦ a^{−1}`) commutes
  with it and gives a *second* grading on each level — but the gap `[1,h]` is not
  mirror-stable in frequency, so conditions do not split along it. Parked.

## 8. What survives this round (ranked)

1. **Theorem D (deep-scale closure)** — unconditional truncation of the census; 5–6 scales
   closed mid-strip; matches `δ_B` at full truncation. The first result that moves *inside*
   the strip pointwise, by routing around the entry-growth no-go.
2. **Dyadic rigidity** — two instances solved exactly (65537, 257 families), the Fermat sign
   puzzle resolved (digit uniqueness vs carry identities), and a new phase variable for
   Theorem C's exceptional sets: the height of the domain's smallest ℤ-model.
3. **Proposition SV** — the three-place squeeze; 2-adic coherence now costs archimedean room;
   verified with real bite (`v₂` up to 10 on realized solutions).
4. **The quantized excess** (§5) — the top scale's accidentals look classifiable; registered
   measurable with a concrete first step.
5. **The graded transversality conjecture** (§7) — the tower-refined S-B″; its deep scales
   are now theorems.

**Fences.** Theorem D and Prop SV are proved above (D is Theorem S + the recursion, both
already proven; SV adds only coprimality of the places) and verified with zero violations;
dyadic rigidity is a complete elementary proof for `ord_p(2) = m ≤ 2log₂p`, confirmed
exactly on two families. §5's family structure and the `3 | p−1` correlation are *measured on
two primes* — not a theorem, registered for identification. §7 is a dictionary: T's Haar
diagonality and the pushforward grading are exact restatements; the PASS-lattice export and
the Kesten route are flagged candidates pending literature checks. The strip's shallow scales
remain open; the prize remains open. HANDOFF untouched per instruction.
