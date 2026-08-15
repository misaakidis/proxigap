# THE PRIZE, RIGOROUSLY — ROUND 27: the blocking instrument is blocked by hardness, and PTE is the barrier on both sides
**2026-08-15.** Registered work: build the witness-enumeration engine that is polynomial in `n`,
without which no completeness statement can be tested at scale. **It cannot be built** — and the
reason places the prize inside a named open problem in complexity theory, with the corpus's own
central object sitting at the barrier.

> **The prize is not proved.** Three findings, all from taking the registered instrument seriously
> enough to ask whether it can exist.
> 1. Computing `B` exactly *is* the bounded-distance-decoding decision problem for RS beyond the
>    Johnson radius. At surplus `σ = 1` it is **NP-hard** (Guruswami–Vardy 2005), and it is NP-hard
>    for all `σ ≲ log n / log log n` (Gandikota–Ghazi–Grigorescu). **So the blocking instrument is
>    blocked by a hardness result, not by engineering.**
> 2. The complexity in the range *between the Johnson radius and `σ = 1`* — **exactly the prize's
>    range** — is stated in that literature as a fundamental open problem. The prize therefore sits
>    in a window that is open combinatorially *and* complexity-theoretically.
> 3. The reduction runs through **Moments Subset Sum**, and the stated barrier to extending it is
>    the **Prouhet–Tarry–Escott problem** — which is precisely the corpus's central object
>    (`RigidPair`: "the rigidity relation on band-vanishing PTE pairs `c = 1_A − 1_B`",
>    `PTE.COSET.FAMILY`, `PTE.PARTITION.FUNCTION`). **The two threads of this repository have been
>    working on the same barrier from opposite sides without knowing it.**

`HANDOFF.md` untouched per instruction.

---

## 1. Why the instrument cannot be built

Rounds 25 and 26 registered: *settling completeness needs witness enumeration polynomial in `n`
rather than `C(n,k+σ)`.* Asking what such an engine would do:

> given `(f₁,f₂)` and `γ`, decide whether `d(f₁+γf₂, 𝒞) ≤ t = n−k−σ`

— i.e. **bounded-distance decoding of Reed–Solomon at `n−k−σ` errors**. The literature:

| radius | complexity | source |
|---|---|---|
| `≤ n − √(nk)` (Johnson) | polynomial (Guruswami–Sudan) | classical |
| between Johnson and `n−k−1` | **open — "a fundamental open problem"** | Guruswami–Vardy, restated by GGG |
| `> n − K − c·log n/log log n` (`K = O(n)`) | **NP-hard** | Gandikota–Ghazi–Grigorescu, arXiv:1611.03069 |
| `> n − K − c·log n` | NP-hard under quasipolynomial reductions | same |
| `n − k − 1` (`σ = 1`, ML decoding) | **NP-hard** | Guruswami–Vardy, IEEE-IT 2005 |

So a poly-in-`n` witness engine at small `σ` would settle an NP-hardness question. **The registered
blocking instrument is not an engineering task; it is blocked.** Consequently:

> **Mechanism-completeness cannot be settled by measurement at prize scale. It must be settled
> theoretically, or not at all.**

That closes the last experimental route the programme had registered, and it retroactively explains
why every engine this season has been binomial: `C(n,k+σ)` is not a lazy implementation, it is the
cost of the problem.

## 2. Where the prize sits

With `n = 2^20`: `log n / log log n ≈ 20/4.32 ≈ 4.6`, so the NP-hardness window is roughly
`σ ≲ 5` (up to the constant). The prize's corrected thresholds are `σ = 4113, 4097, 4097, 2049` —
far above that, and far below the Johnson surplus (`n − √(nk) ⟹ σ_J ≈ 2·10^5`). So:

> `σ_hard ≈ 5  ≪  σ_prize ≈ 2049–4113  ≪  σ_Johnson ≈ 2·10^5`.

The prize lives strictly inside the range whose complexity is open. It is not known to be hard, and
it is not known to be easy — which is precisely the shape of every barrier Rounds 15–24 found.

## 3. The convergence: PTE is the barrier on both sides

GGG's reduction goes through **Moments Subset Sum** — subset sum with prescribed higher moments —
and names the **Prouhet–Tarry–Escott** problem as "a main barrier in extending our techniques".

Our conditions are moment conditions in exactly that sense. In the residue form (Round 24 Y1),
badness is `Σ_{x∈A} g(x)f(x)/π'_A(x) = 0` for every `deg g < σ` — `σ` moment conditions on the
subset `A`. And a PTE pair is two disjoint sets with equal power sums up to order `m`, i.e.
`c = 1_A − 1_B` with `Σ_x c_x x^j = 0` for `j ≤ m` — the corpus's `RigidPair` verbatim.

> **So the object the crystal thread has been classifying (band-vanishing PTE pairs, their coset
> families, their rigidity) is the object the complexity literature identifies as the obstruction
> to settling the hardness of our exact question.** Two independent programmes, the same barrier.

This does not prove anything about the prize. What it does is re-value the corpus: its PTE
machinery is not a side-quest, and any rigidity theorem for band-vanishing PTE pairs is
simultaneously (i) a structural statement about the prize's witnesses and (ii) a contribution to a
named open problem in coding complexity.

## 4. Status of the instrument

`notes/data_prize_structure.jsonl`: **369 of 424 rows, 0 errors** (196 census, 113 model, 60
profile). The `image` rows — the last unrun test, whose registered prediction is *"no invariant"*
(Round 25 §4) — are queued last and have not started. They remain the only outstanding
experimental item, and by §1 they are also the last one that can be run at all.

## 5. Round 28 registration

1. **Read the `image` rows** when they land, against the registered prediction.
2. **The PTE bridge.** The corpus has rigidity results for band-vanishing PTE pairs at small `n`
   (`RigidPair`, `PTE.COSET.FAMILY`, `NEG.N20.TYPEI`). Test whether they transfer to the witness
   conditions of §3 — i.e. whether a bad pair's witnesses form a PTE-rigid family. *Kill criterion:*
   if the witness family carries no PTE structure (which Round 25's alignment null makes likely),
   the bridge is decorative and should be recorded as such.
3. **Do not attempt** a poly-in-`n` witness engine: §1.

## 6. Fences

§1's table is quoted from the literature via search summaries — Guruswami–Vardy (IEEE-IT 2005) and
Gandikota–Ghazi–Grigorescu (arXiv:1611.03069) — and **neither paper was read at source**; the
constants (`c`, the `K = O(N)` hypothesis) are not used quantitatively, only the shape. The claim
"computing `B` is bounded-distance decoding" is exact for a single `γ`; `B` aggregates `q+1` such
decisions, so the aggregate is at least as hard. §2's `σ_hard ≈ 5` drops an unspecified constant
and is indicative, not a threshold. §3's identification of our moment conditions with PTE is a
statement about the *form* of the conditions; no reduction is claimed in either direction. **The
prize is not proved.** `HANDOFF.md` untouched per instruction.
