# Safety and collision resistance — three different statements, and which is which

*2026-09-12. A correction to a claim I made badly, written up because the distinction keeps
mattering and I got it wrong in a way that sounded confident. Nothing here is banked in
`corpus/`; it is a note.*

## What I said, and what was wrong with it

Asked whether crystalline safety and BLAKE3 safety are analogous, I answered that it was a
*category error*: crystalline says collisions **do not exist**, BLAKE3 says they **exist but are
hard to find**, so the two are different in kind and asking to "prove safety as BLAKE3" asks for
something unprovable.

The conclusion survives. **The reasoning was wrong, and the framing was misleading.** Both *are*
collision statements — the pushback was correct. What separates them is not the kind of claim but
one structural parameter: **whether the map compresses.** And I also conflated two distinct
crystalline objects, only one of which is about collisions at all.

## Three objects, routinely confused (I confused two of them)

**(i) `ℤ`-safety(3) / `(K1)` — a NON-VANISHING statement.**
> No pair-free `T` with `|T| ≥ 3` has `e_3(T) = 0`.

This says the record map **misses the point zero** on a structured stratum. Missing a point is not
injectivity and is not collision resistance. This is the prize-relevant statement, it is proved at
rung 3, and it is **not a collision statement at all**. Conflating it with (ii) was my main error.

**(ii) `M.collision_law` — an INJECTIVITY-MODULO-SYMMETRY statement.**
> *"the fold-hash is COLLISION-RESISTANT MODULO ITS OWN SYMMETRIES … a configuration is its Merkle
> tree of carry words; measured EXACT at the deepest strata — every class rotation-closed, and the
> fibre exactly 8 from `t ≥ 5`."* — `[MEASURED/LIVE]`, sourced to `CHAIN.md` at `c426586`.

This *is* a collision statement, and the fibre being exactly the rotation orbit means: **no
collisions beyond the symmetry.** That is genuinely stronger than anything BLAKE3 has, and it is
measured rather than assumed. `[cited, not reproduced here]`

**(iii) BLAKE3 — COLLISION RESISTANCE OF A COMPRESSING FUNCTION.**
Its node maps 64 bytes to 32. Collisions therefore **exist**, by pigeonhole, roughly `2^{256}` per
output — that is a theorem, not an open question. The security claim is only that they are hard to
find, and that is an assumption with no known route to proof.

## The parameter that actually separates them: compression

Measured here (`scratchpad/compress.py`, not committed — the numbers are below and reproduce in a
dozen lines):

| map | shape | collisions |
|---|---|---|
| crystalline **value fold** `(a,b) ↦ (a+b)/2` | **2:1, compresses** | forced, and the kernel is a linear coset — **`2000/2000` constructed on demand** |
| configuration ↦ **carry-word tree** | `n−1` internal nodes against `n` leaves — **essentially measure-preserving** | injectivity *possible*; ledger measures fibre exactly `8` = the rotation orbit |
| BLAKE3 node | **2:1, compresses** | forced by pigeonhole; hardness assumed |

So:

> **No collisions ⟺ no compression ⟺ no succinctness.**

Crystalline earns "no collisions modulo symmetry" **by not compressing**. That is exactly why it
cannot hand you a short commitment — and it is the counting bound wearing a third hat, after the
`g = 1` place count and the rank-1 Hadamard butterfly of `M.anf_is_the_transform`.

BLAKE3 pays for compression with an unprovable assumption. The two are **opposite ends of one
trade**, not two versions of one claim. That is why the analogy fails — not because one is a
theorem and the other an assumption, which is true but is the *consequence*, not the reason.

## And on the map the protocol work actually used, crystalline is worse

Every commitment design in this campaign's protocol thread used the **value fold**, which
compresses 2:1. Its collisions are not merely present; they are a linear subspace and can be
written down in closed form — `(a+δ, b−δ)` for any `δ`, confirmed `2000/2000`. On that map
crystalline is **strictly weaker than BLAKE3**, which at least makes its collisions hard to find.

This is the same object as the compensating tamper (chain Finding 30), the rank-1 butterfly
(`M.anf_is_the_transform`, `[PROVED]`), and the even-sum blind spot of the syndrome (Finding 33).
Four sightings now, one kernel.

## What this does and does not license

- **Does not** license "prove safety as BLAKE3": BLAKE3 has no provable safety, and its statement
  is about a compressing map, which crystalline's injectivity result is not.
- **Does not** license reading `ℤ`-safety(3) as collision resistance. It is a non-vanishing
  statement on a stratum, and proving it gives no hash security.
- **Does** license saying that `M.collision_law`'s fibre-`8` result is a *stronger kind* of
  statement than BLAKE3's — measured injectivity modulo symmetry, against an unproven hardness
  assumption — while being *cheaper to have*, because the map it concerns does not compress.

## 2026-09-12, later the same day — I tried to verify (ii) and could not

The note above leaned on `M.collision_law` as *"measured injectivity modulo symmetry, stronger than
BLAKE3"*, flagged `[cited, not reproduced]`. I went to reproduce it. **The substrate checks out
exactly; the claim itself is out of reach, and its stratification is not recoverable from the
documents in this repo.** That changes how much weight the lean can carry.

### The object, pinned from `experiments/n32_odd_j_20260820.c`'s header

`T ⊆ μ_32`, `|T| = 14`, ring `ℤ[ζ_32] = ℤ[x]/(x^{16}+1)`; `F_j = \{T : e_j(T) = 0\}`;
`Φ(T) = \pm e_{j+1}(T)`; image `= ` the number of distinct values.

### What I confirmed, by a reduction I derived rather than by rerunning their code

On the antipodal-pair family a pair `\{c, c+16\}` contributes
`(1+z\zeta^c)(1+z\zeta^{c+16}) = 1 - z^2\zeta^{2c}` since `\zeta^{16} = -1`. So for `T` a union of
seven pairs with representatives `S`, `E_T(z) = \prod_{c\in S}(1 - z^2\zeta_{16}^{c})` — every odd
`e_j` vanishes, and `e_{2i}(T) = (-1)^i e_i(W)` with `W \subset \mu_{16}`. That makes the whole row
computable in Python.

| | mine | banked |
|---|---|---|
| `\|F_j\|`, `j` odd | `\binom{16}{7} = 11440` | `11440` |
| `\|Φ(F_1)\|` | **`3280`** | `3280` |
| `\|Φ(F_5)\|` | **`8016`** | `8016` |
| `\|Φ(F_9)\|` | **`8496`** | `8496` |
| `\|Φ(F_{13})\|` | **`16`** | `16` |

Four for four, exact, from an independent derivation. **The numbers the fibre law sits on are
real.**

### What I could not confirm

**The fibre histogram on the family I can reach shows no `8`.**

| `j` | fibre sizes (count) |
|---|---|
| `1` | `1(1024), 3(1792), 10(448), 35(16)` |
| `5` | `1(6848), 2(832), 3(64), 4(128), 6(32), 10(64), 16(32), 55(16)` |
| `9` | `1(7232), 2(544), 3(448), 5(192), 7(64), 23(16)` |
| `13` | `715(16)` — perfectly uniform |

And the fibres are **not** rotation-invariant: `0/29` at every `j`, as they must be, since
`Φ(\zeta T) = \zeta^{j+1}Φ(T)` moves the value by a unit rather than fixing it.

**But this does not refute the claim**, because the claim is stated *"at the deepest strata … from
`t ≥ 5`"*, and the stratum profile `11440, 70560, 299648, 280960, 41728, 11776, 7168` sums to
`723280 = \|F_7\|`. Its **first entry is `11440`** — so the pair family is stratum `t = 0`, and
everything I measured is `t = 0`. Strata `t = 5, 6` have `11776` and `7168` members inside a family
of `723280`, which needs `\binom{32}{14} = 4.7\times10^8` subsets to reach: out of range here, and
the existing C program computes `\|F_j\|` and `\|Φ(F_j)\|` only — not the stratification, not the
per-stratum fibres.

**And I could not reconstruct `t`.** `CHAIN_PAPER.md` item 54 says only *"the strata are the carry
profiles"*, with `T \leftrightarrow (U^0, U^1, \dots)` and `m = \sum_b 2^b\|U^b\|`; that is
qualitative, and the seven profile counts do not pin the indexing. Guessing it would make any
"verification" worthless.

### Status, revised

`M.collision_law` is **not reproducible from the ledger as it stands**: it is `MEASURED`, its
provenance is a prose line in `CHAIN.md` at `c426586`, and there is no harness for the
stratification or the fibres. Its substrate is independently confirmed. The claim itself I can
neither confirm nor refute, so **the note's use of it above should be read as a citation with an
open reproduction, not as established support.** The comparison with BLAKE3 in this note does not
depend on it — the compression argument stands on its own — but the sentence calling it *"stronger
than anything BLAKE3 has"* is only as good as a measurement nobody can currently re-run.

## Fence

Items (i) and (iii) are definitional and I am certain of them. The compression counts and the
`2000/2000` constructed collisions are measured here at `h = 16` and are elementary. Item (ii) is
**cited from the ledger at `MEASURED`, not reproduced** — I have not re-derived the fibre-`8` result
and this note does not claim to. Nothing here touches `δ*`, `(K1)` or `(D)`, and nothing here is
banked in `corpus/`.

**The prize is not proved.**
