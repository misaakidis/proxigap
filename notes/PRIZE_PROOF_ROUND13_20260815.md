# THE PRIZE, RIGOROUSLY — ROUND 13: the reduction to a coset weight bound, the entropy ledger, and the exact size of what remains
**2026-08-15.** Deep-reasoning round. Instruction: the evidence should now be enough to fully
understand what is going on; the proof should come. Outcome, stated plainly at the top:

> **The prize is not proved.** What this round delivers is (a) a complete **reduction chain**
> that removes all geometry and all code-specific machinery from the safe half, leaving one
> classical statement; (b) the **entropy ledger** that explains, exactly, why `δ*` sits where it
> does; (c) the measured **completeness of the mechanism list**; and (d) a proof that the two
> generic proof strategies (pairwise/second-moment, and union-bound-over-lines) **cannot** close
> it, with the numerical size of the gap. The understanding is now complete; the missing
> ingredient is a quantitative concentration statement of a specific, named kind.

> **Theorem P-L1 (the reduction).** For every pair `(f₁,f₂)` and radius `t`:
> `B = #{γ : bad}` equals the number of directions of the 2-plane `P = span{A,B} ⊂ 𝔽^{n−k}`
> (`A,B` the syndromes of `f₁,f₂`) that lie in the **sparse cone**
> `𝒮 = {H e : wt(e) ≤ t}`, counting only components `V_T = span{h_x : x∈T}` that do **not**
> contain `P`. Equivalently: **`B` = the number of nonzero classes of `W/𝒞`, up to scaling,
> whose coset contains a word of weight ≤ t**, where `W = 𝒞 + ⟨f₁,f₂⟩` is a 2-dimensional
> extension of the Reed–Solomon code. *Proof:* γ bad ⟺ `A+γB ∈ V_T` for some `|T| = t` with
> `A ∉ V_T` (mutual ⟺ `A,B ∈ V_T` ⟺ the line lies in the component); a line not inside a
> subspace meets it in ≤ 1 point, so each `T` serves ≤ 1 slope, and each bad slope's error word
> `e = f₁+γf₂−c` has weight ≤ t. ∎ **Verified exactly** (`prize_round13b`): B(book) = sparse-cone
> directions on 3/3 cells, including B = 54 and B = 51 at `(16,8,t=6)`.
>
> **Theorem P-L2 (the entropy ledger).** Per bad slope, the adversary pays `(s−1)·log q` bits of
> linear constraint and is paid `log₂ C(n,t)` bits of witness entropy. The difference **is** the
> logarithm of the entropy floor: `log₂ C(n,t) − (s−1)·255 = log₂(qμ)`. Computed at the prize:
> **−40.9 / −77.3 / −25.7 / +106.6 bits** per rate (crude-Stirling; the banked exact ledger is
> −30.6 / −67.2 / −15.9 / +115.9). **This is why `δ*` is the GV radius**: GV is exactly where
> witness entropy equals constraint cost, and the prize's `δ*` is the same crossing shifted by
> the 128-bit allowance — a shift of `10⁻⁶` in relative radius, which is the season's
> long-standing "matched to 1e-6" observation, now explained rather than observed.

HANDOFF untouched per instruction.

---

## 1. What the reduction removes

Every layer the season built — flats, cliques, the 2s-screen, the book, the pencil, the divisor
arrangement, syzygies — collapses into P-L1. After it, no geometry remains: the safe half is

> **(SAFE) For every 2-dimensional extension `W = 𝒞 + ⟨f₁,f₂⟩` of `RS[𝔽,ℒ,k]`, the number of
> scaling-classes of `W/𝒞` whose coset contains a word of weight ≤ t* is at most `2^{127}`.**

`𝒞` itself contributes nothing (its minimum distance `n−k+1 > t`), so every low-weight word of
`W` genuinely involves `f₁` or `f₂`; the count is a **coset weight-distribution** quantity of an
`[n, k+2]` code, and its mean over extensions is exactly the entropy floor `qμ`. The prize is
therefore a **max-versus-mean statement for coset weight distributions of RS extensions at the
GV radius** — a classical-shaped question with no proximity-gap language in it.

## 2. Why the mechanism list is complete (measured, full radius sweep)

`prize_round13` swept every rate at `n=16` across the whole radius range with an adversarial
search (random ensembles + structured seeds + hill-climb + annealing):

| rate | above GV | at GV | below GV |
|---|---|---|---|
| 1/8 (k=2) | B = 97 = q | max/mean 2.7 | **max pinned at 16 = M(M−1)h** (floor → 0) |
| 1/4 (k=4) | 97 | 1.4 | max 15–16 = coset ceiling |
| 1/2 (k=8) | 97 | 1.3 | max 8,5,4,3 ≈ **t+1** (no coset level exists) |
| 3/4 (k=12) | 97 | — | max 8, 2 (planted) |

Below GV the maximum **does not track the vanishing floor** — it sits exactly on the structured
ceilings the season proved (`M(M−1)h`, and `t+1` where no coset level exists — the rate-1/2
exclusion of Round 7 visible again). At GV the maximum exceeds the floor by 30–170%, i.e. by a
**fluctuation**, not a mechanism: `max ≈ floor + O(√floor)` at the crossing (e.g. rate 1/2,
s=2: floor 55.6, mean 54.9, max 71 ≈ mean + 2σ under an adversarial search of ~4·10³ lines).
Extrapolated to the prize: `max ≈ 2^{115.9} + 2^{72} + 2^{25} < 2^{127}` — **safe with 11.1 bits
to spare at the binding rate**, and 142–194 bits at the other three.

## 3. Why the two generic proof strategies cannot close it (both proved dead this round)

- **All pairwise/second-moment methods die at `2δ > 1−ρ`.** Two bad slopes force
  `(γ−γ′)f₂ = c_γ − c_{γ′}` on `S_γ ∩ S_{γ′}` (size ≥ n−2t): usable only when `2t ≤ n−k`. At the
  prize `2t ≈ 2(1−ρ)n ≫ (1−ρ)n`. This is the season's saturation barrier, now seen to be the
  reason *all* correlation-based routes (including Round 9's syzygy accounting) are structurally
  blocked, not merely inconvenient.
- **Union-bound-over-lines cannot work, quantitatively.** Catches at distinct slopes are exactly
  pairwise independent (P-J1) and in fact **r-wise independent up to `r ≈ 2(n−k)/s ≈ 1400`** —
  beyond that the constraint system exceeds the ambient rank and dependencies (syzygies) are
  forced. The `r`-th-moment tail then gives `Pr[B ≥ 2^{127}] ≤ 2^{−89,000}` at the prize, while
  the union over all `q^{2(n−k)} = 2^{2.7×10⁸}` lines needs `2^{−2.7×10⁸}`. **Required
  independence order ≈ 4×10⁶; available ≈ 1.4×10³.** The gap is a factor ~3000 in the exponent
  and is not closable by sharpening constants — it is a structural feature of the rank ceiling.

**Correction to Round 9.** Its "price of badness" (`B` slopes force `≈ 2^{139}` syzygies) is
**not a barrier**: the syzygy dimension is forced by dimension counting alone
(`dim Syz_r = max(0, rs − (n−k) + |∩T_i|)`, so syzygies appear automatically once `r > (n−k)/s`).
The identity is real; its use as an obstruction was wrong, and the round-9 framing is retracted
here.

## 4. What remains, exactly

One statement, in its most economical form:

> **(★) For every 2-dimensional RS extension, the number of low-weight cosets exceeds its mean
> by at most a factor `2^{11.1}` (at rate 1/16; `2^{142}`–`2^{194}` suffice at the other rates).**

Everything else is proved. (★) is not a soft statement: it is a genuine concentration bound at
the GV radius, and the two natural routes to it are blocked above. The three viable-looking
attacks, in order of promise:
1. **MacWilliams/dual route.** `W^⊥` is a codimension-2 subcode of the MDS dual `𝒞^⊥`, whose
   weight distribution is known exactly. Then `A_W(w)` = (MDS mean) + Krawtchouk-weighted
   deviations, and the deviations are character sums over an MDS code — a Delsarte-LP-shaped
   problem with exact input data. (Started this round; the exhaustive coset-rigidity probe R3
   did not finish inside its budget — flagged, re-queued.)
2. **MDS coset rigidity.** If the number of weight-≤t words in a coset of an MDS code depends
   only on the coset's leader weight, the list function is universal and the max is computable.
   Undecided here; this is the cheapest decisive experiment left.
3. **Arc/sparse-cone incidence.** `𝒮` is the union of the spans of `t`-subsets of a rational
   normal curve's `n` points; bounding a 2-plane's directions inside it is a clean incidence
   question about arcs, where the general-position property (`any n−k` columns independent) is
   the only structure and is exactly what makes the answer `q^{1−s}`-thin.

## 5. Round 14 registration

(i) Decide **MDS coset rigidity** exhaustively at a feasible cell (small `q`, not 97 — the
budget lesson from R3). (ii) Compute the **Krawtchouk deviation** for 2-dimensional extensions
at small instances and measure its max/mean — the direct numerical proxy for (★). (iii) If both
are inconclusive, build the overnight instrument aimed at (★) alone: max over extensions of the
low-weight coset count, at the largest reachable `(n,k,s)`, with the fluctuation model as the
null.

## 6. Fences

P-L1 is a complete proof and is verified exactly at three cells (identity, not sampling). P-L2's
prize-scale numbers use a crude Stirling-free binomial log and land ~10 bits from the banked
exact ledger; the identity itself is exact, the arithmetic is indicative. The mechanism-
completeness table is `n=16, q=97` across four rates with a bounded adversarial search — a
**lower** bound on the true max in each cell, never an upper bound. The extrapolation in §2 is a
model, not a theorem. §3's two impossibility statements are proofs about *methods* (the
saturation identity, and the rank-ceiling bound on independence order), not about the prize. R3
did not complete and its cell is re-queued. **The safe half of the prize remains open, now as
statement (★).** **The prize is not proved.** HANDOFF untouched per instruction.
