# The ideal-norm ledger: the exact invariant, and a load-bearing error in a banked row

*My own work, continuing `ORCH_place_disagreement.md`. Scripts:
`experiments/orch_ideal_norm_common.py` (machinery + the theorem),
`experiments/orch_ideal_norm_ledger.py` (takes `m w`; run at `6 2` and `8 3`).
Exhaustive over affine orbits; the orbit closure is the exhaustiveness proof.*

## 1. The banked row got the mathematics right and the conclusion wrong at one step

The torsion scan banked this, verbatim:

> "**THE RIGHT INVARIANT IS THE CONTENT IDEAL, AND pairSep ALREADY IS IT**: band-killing at p is
> equivalent to `I := (x_1,...,x_q)` contained in `P`, whence `p | N(I)` and **`N(I)` divides
> `gcd_r N(x_r)`** — which is exactly the sweep's gcd column, so **pairSep's gcd is the
> Fitting-ideal invariant the prong proposes**, one level below the norm, and **the repo has
> been computing it all along.**"

Both halves of that are correct. The equivalence is right: band-killing at `p` ⟺ `I ⊆ P` for
some prime `P | p` ⟺ `p | N(I)`. The divisibility is right: `N(I) | gcd_r N(x_r)`.

**The conclusion does not follow from them.** A divisibility is not an equality, and it runs the
wrong way for the inference drawn. `gcd_r N(x_r)` asks each coordinate to vanish at *some* place;
`N(I)` asks them to vanish at a *common* one. The repo has been computing a **multiple** of the
right invariant — the necessary condition, not the sufficient one.

This note measures the gap.

## 2. The statement being checked

Write `p_k = Σ_{j∈S} ζ^{kj}` and `I(S) = (p_1, …, p_w) ⊆ Z[ζ₃₂]`. Split on whether `I(S) = 0`:

- `I(S) = 0` means `S` solves the band in **characteristic zero**, hence at every prime. These
  contribute `Λ₀` to `G(0)` everywhere and are not sporadic.
- For `I(S) ≠ 0`: `S` solves mod `p` ⟺ some place above `p` kills every generator ⟺
  `I(S) ⊆ P` for some `P | p` ⟺ `p | N(I(S))`.

> **`G(0)` at `p` = `Λ₀` + `#{S : I(S) ≠ 0 and p | N(I(S))}`, so `p` is *sporadically* hot
> exactly when `p` divides some nonzero ideal norm.**

`N(I) = [Z[ζ₃₂] : I]` is computed as the index of the lattice spanned by `{ζ^i p_k}`, by Hermite
normal form over `Z` (sanity: `N((1)) = 1`, `N((ζ)) = 1`, `N((1+ζ)) = 2`). Both `N(I)` and each
`N(p_k)` are invariant under the affine group `j ↦ kj+t` of order 512 — rotation multiplies `p_k`
by the unit `ζ^{kt}`, and `S ↦ kS` is the Galois action `σ_k` — so the ledger is one value per
orbit.

## 3. w = 2, at (n = 32, m = 6): the exact ledger

**1,943 orbits**, covering all `C(32,6) = 906,192` subsets. `Λ₀ = 0` here, checked directly, so
"hot" and "sporadically hot" coincide at this cell.

| | gcd of norms (what is computed) | ideal norm (what is meant) |
|---|---|---|
| distinct values | 33 | **27** |
| admissible primes (`p ≡ 1 mod 32`) | {97, 193, **257**, 353, 449, **641**, **929**} | **{97, 193, 353, 449}** |
| measured hot set | — | **{97, 193, 353, 449}** |

> **The ideal-norm ledger is exact. Zero false positives, zero false negatives, verified by
> exhaustive sweep at all seven primes. The three primes that the same-place obstruction had to
> explain by hand — 257, 641, 929 — are simply not in it.**

The two invariants differ on only **43 of 1,943 orbits** (2.2%) — rare, and decisive: those 43
are exactly the orbits carrying the three phantom primes.

## 4. w = 3, at (n = 32, m = 8): the registered prediction, confirmed

`ORCH_place_disagreement.md` §5 registered this **before** the run (commit `45bf3f7`):

> "the false-positive rate of the norm-gcd invariant should **grow with `w`**, since `w`
> conditions must share one place out of `φ(n)` while the invariant only asks each to vanish
> somewhere. At `w = 2` it is 3/7. This is falsifiable at `w = 3` on the same cell and I have
> not run it."

Population `C(32,8) = 10,518,300`, **21,283 affine orbits**:

- exact sporadically-hot set from the ideal-norm ledger: **{97}**
- set predicted by `gcd(N(p₁), N(p₂), N(p₃))`: **25 primes**, from 97 up to 7937
- distinct ledger values: **27** for the ideal norm against **104** for the gcd — the gcd ledger
  is nearly four times as coarse a partition and still gets the prime set wrong
- the two invariants differ on **726 of 21,283 orbits** (3.4%)

> **False-positive rate: 3/7 = 0.429 at `w = 2`, 24/25 = 0.960 at `w = 3`. Registered in advance,
> confirmed.**

**Two qualifiers, in the same breath.**

*`Λ₀ ≠ 0` here, and it nearly cost me the result.* At `m = 8` the cell has **`Λ₀ = 28`**
characteristic-zero solutions — verified to be exactly the `C(8,2) = 28` unions of two `μ₄`-cosets
`{j, j+8, j+16, j+24}`, each of which kills `p₁, p₂, p₃` identically. My first verification pass
was labelled "predicted-cold primes must give `G(0) = 0`" and the sweeps returned `28` at every
one of them, which reads as a flat refutation. The correct target is `Λ₀`, and against it the
sweeps agree: `p = 97` gives `G(0) = 44 = Λ₀ + 16` (**hot**), every predicted-cold prime gives
exactly `28` (**cold, zero sporadic excess**). Recorded because the mislabelled version would have
gone into the record as a kill.

*Most of the 24 are cheap.* Only **`p = 193`** has `E[N] = 10,518,300/193³ = 1.46 > 1`; the other
23 sit below the finiteness cutoff and would be cold regardless. So the failure is 24/25 *as an
invariant* and 1/25 *as unexplained coldness*. Both numbers are the result; neither alone is.

## 5. Why the gap has this shape

`N(I)` and `gcd_k N(p_k)` coincide exactly when the generators' vanishing loci are nested rather
than merely non-empty. The `w = 2` case shows why they usually are not: `p₁`'s locus is a single
place, while `p₂ = Σ ζ^{2j}` lies in `Z[ζ₁₆]`, so **its locus is a union of fibres of the degree-2
restriction `Gal(Q(ζ₃₂)/Q) ↠ Gal(Q(ζ₁₆)/Q)`** — always a pair `{k, k+16}`. The generators live at
*different levels of the tower*, so their loci are unions of blocks of different sizes, and asking
them to intersect is strictly stronger than asking each to be non-empty. As `w` grows, `w` such
loci must share one place out of `φ(n)`, and the gcd invariant never sees the sharing. That is
§4's trend, and it says the gap **widens with `q`** — the direction that matters.

**The levels are the band's own dyadic structure.** The `k`-th condition `p_k` lies in
`Z[ζ_{n/gcd(k,n)}]`, i.e. at tower level `v₂(k)` for `n` a 2-power, and
`#{k ≤ q : v₂(k) = l}` is `2048, 1024, …, 2, 1, 1` at `q = 4096` — **13 levels**, `l ≤ log₂ q`,
the same 13 dyadic rows the Lean audit was re-based onto. Recorded as an **observation, not a
lever**: the ideal-norm invariant and the banked dyadic bookkeeping index the same decomposition.
No bound follows from it here.

## 6. Standing

**BIT-GAIN 0.0000.** Two cells, `n = 32`, `q = 1`. **Nothing here bears on the prize** — it does
not bound `Λ_max` and it does not touch `δ*`.

One thing about it *does* point the right way, and it is worth stating precisely so it is not
over-read. Every previous norm-ledger result explained **excess** — where fibres are large —
which is the wrong direction for harith. The ideal norm is different in kind: because
`hot ⟺ p | N(I)` is an **equivalence**, a prime absent from the ledger is **certified cold**.
That is an absence statement, which is the shape harith wants.

**And it still buys nothing at the prize, for the reason it never does.** Certifying coldness this
way is the cutoff argument again: it works only while the ledger is small enough that some
admissible prime misses it. At the prize the entries are astronomically large and every admissible
prime divides something, so the criterion is satisfied everywhere and says nothing. Sharpening a
necessary condition into an exact one does not change that scaling. **Same shape, sharper, still
vacuous at the prize** — and non-emptiness is not size in any case, so even a perfect hotness
oracle would not bound `Λ_max`.

**Not checked at `n = 64` or `n = 128`.** The corpus's own warning applies: two results that
looked structural at `n = 32` died at `n = 64`.
