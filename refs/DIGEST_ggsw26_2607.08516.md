# DIGEST — Goyal, Guruswami, Sun & Wootters, *Locality of Curve-Decoding and Improved Proximity Gaps*

**arXiv 2607.08516v1 [cs.IT]**, 9 July 2026, 35 pp.
Local copy `refs/arxiv_2607.08516v1.pdf`. Read from `pdftotext -layout`.
Authors: Rohan Goyal, Venkatesan Guruswami, Yihang Sun, Mary Wootters — i.e. `[GG25]`'s authors
plus Sun and Wootters. This is the **positive-side** counterpart to `[CS25]`'s negative side.

---

## 1. What the paper does

`[GG25]` established near-optimal proximity gaps for **subspace-design codes** and, more weakly, for
**random ensembles** (random linear codes, RS codes with **random evaluation points**, Gallager
LDPC). The random-ensemble parameters were worse and **degraded as the curve degree `ℓ` grew**.
This paper removes that gap:

> **Theorem 1.2 (informal).** Fix `ℓ ∈ ℕ`, `η > 0`. Let `C ⊆ 𝔽_q^n` be a random linear code, random
> Reed–Solomon code, or random LDPC code of rate `R ∈ (0,1)`. Then with probability ≥ 2/3, `C` has
> `(ℓ, 1 − R − 2η, ε)` proximity gaps with respect to degree-`ℓ` curves, provided
> `ε·q ≥ nℓ(1−R)/η + O(ℓ²/η³)`.

So: **capacity-approaching proximity gaps, error `ε = O(nℓ(1−R)/(ηq))` — linear in `n`, linear in
`ℓ`** — matching what `[GG25]` got for subspace-design codes.

**The mechanism is a black-box transference:** "Any progress on subspace design codes will
automatically lead to analogous progress for these random ensembles."

## 2. The technique — and why it is the interesting part

The engine is the **Local Coordinate-wise Linear (LCL)** framework of `[LMS25]`/`[BCDZ25]`,
generalized here to a **row-span constrained** version. The point:

- **curve-decodability implies proximity gaps**, but curve-decodability is *not* obviously a vanilla
  LCL property, so prior work used a **proxy** property — that proxy is exactly where the parameter
  loss came from;
- casting curve-decodability **directly** as a row-span-constrained LCL property removes the proxy
  and the loss.

They also prove an **equivalence theorem** for these generalized LCL properties between Gallager's
random LDPC ensemble and random linear codes (extending `[LMS25]`, based on `[MRRZ+21]`), which is
what carries the result to LDPC.

Assembly (their §5, from §1.2): `[GG25]` gives curve-decodability for subspace-design codes → §3
shows random ensembles behave like subspace-design codes for any row-span-constrained LCL property →
§4 shows curve-decodability is such a property → §5 works out parameters (Theorems 5.3, 5.6, 5.10).

Ingredients quoted from `[AGG+25]`: Theorem 5.1 (random **linear** codes are
`(1 − R − 3η/2, (1−R)/η)`-list-decodable when `q ≥ 2^{Ω(1/η²)}`, `n ≥ Ω(1/η)`) and Theorem 5.4
(random **RS** codes, same list-decoding conclusion when `q ≥ n·2^{Ω(1/η²)}`).

## 3. Relation to this program — read carefully, because it is a near-miss

**The result does NOT apply to the prize.** Every positive statement here is for **random evaluation
points**; the prize fixes `ℒ` **smooth** — a multiplicative coset of a 2-power subgroup, the most
structured domain there is. The prize paper's own §7 direction 6 is exactly *"Derandomizing the
Reed–Solomon results… Can one impose structure on `ℒ` and keep them?"*, and this paper does not
answer it — it improves the *parameters* of the random case, not its *derandomization*.

**And our phase diagram explains why the gap is not a technicality.** In `ACC.PHASE` terms:

| | random `ℒ` | smooth `ℒ` (the prize) |
|---|---|---|
| gas (annealed covering) | same | same — it is arithmetic-free |
| crystal (coset/comb families) | **absent**: random points have no sublattice, so no useful family | **present**: `ACC.EXTFAMILY`'s extinction tower exists |

> Random evaluation points **have no crystal phase**. That is precisely why capacity-approaching
> positive results are available there and not for `μ_n`. GGSW26 is a strong result about a code
> family whose only obstruction is the gas — which is exactly the family whose obstruction our
> measurement (`ACC.CONCENTRATION`) says is Poisson and well-behaved.

**Two transferable items.**

1. **The row-span-constrained LCL framework is a general tool**, explicitly offered as such ("we hope
   that this generalization may find other applications"). Whether *smooth* domains satisfy a
   row-span-constrained LCL property is, as far as this digest can tell, **open and askable** — and
   it is the sharpest version of the derandomization question the prize paper poses. If smoothness
   were LCL-compatible, the transference would carry `[GG25]` to the prize's own code.
2. **The `ε ≈ nℓ(1−R)/(ηq)` shape confirms the `Θ(n/q)` scaling** the prize paper's Table 1 rows 2–3
   report, now up to capacity for random ensembles — so the *only* thing separating the prize's
   flagship from a solved problem is the structure of `ℒ`, not the rate, not the curve degree, not
   the alphabet.

## 4. Standing

**Not read closely:** all proofs (§§3–5), the precise statements of Theorems 5.3/5.6/5.10, the LCL
definitions, and the `[MRRZ+21]`-based equivalence. This digest reports the abstract, §1.2's
assembly description, Theorem 1.2 (informal), Remark 1.3, and the two `[AGG+25]` inputs verbatim or
near-verbatim; everything in §3 above is our commentary and is labelled as such.

**Citation key introduced:** `[GGSW26]`.
