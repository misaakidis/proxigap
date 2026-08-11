# THE SAMPLING READING: the distance-4 hypothesis is already a theorem, and the new lens set
# (coherence / Nyquist / GF(2) / Hamming / intrinsic dimension) unifies into one picture with two sharp
# new facts. **First, on the repeated request: the distance-4 hypothesis was PROVED two rounds ago —
# Theorem 39 (`ORCH_the_distance_theorem.md`): any two distinct list elements have agreement sets
# meeting in `≤ k−1` points, so the shell-list is a constant-weight code of minimum distance
# `2(t−k+1)`, EXACTLY 4 at the shell `t = k+1`. It is not open.** The new content: **the cyclotomic
# sampling matrix `M[t,j] = ζ^{tj}` has mutual coherence EXACTLY ZERO — its columns are orthogonal, so
# `M/√(u/2)` is unitary (verified `u = 8…128`).** This is the extremal sharpening of last round's
# `δ_RIP = 0`: not merely a restricted isometry, a *global* one. By Nyquist–Shannon the `u/2` samples
# `(V(ζ^t))_t` then determine `v` with **zero aliasing over ℂ** — and **an accident is precisely
# aliasing born under reduction mod `p`**: the archimedean side is perfect, the accident lives entirely
# on the `𝔽_p` side. This proves the axis mismatch to the extreme — coherence/RIP/Nyquist are *perfect*
# on the side they see and *blind* to the side the accident is on. **And the distance theorem itself
# IS the sampling theorem: two codewords agreeing on `≥ k` points coincide (over-Nyquist determines the
# degree-`<k` signal), so `δ*` is the onset of undersampling of the error, and the list is the aliasing
# set.** The remaining lenses (GF(2), Hamming space, intrinsic dimension, LLE, vector-space model) are
# consolidated as a map — each a proved statement about the `κ`-bit register or an honest placement.
#
# **BIT-GAIN 0.0000.** No bound moves. One sharp new fact (`μ = 0` exactly), one clean reframing (the
# proximity gap is anti-aliasing), one restatement of an already-proved theorem.

*Round output on the requested lenses. **[P]** proved, **[M]** measured this round
(`experiments/sampling_reading.py`). §5 lists what is not claimed.*

---

## 0. The distance-4 hypothesis is a theorem (restated, not reproved)

Asked again to "prove the distance-4 hypothesis for general shell-lists." It is **Theorem 39**, proved
in `ORCH_the_distance_theorem.md`:

> Distinct list elements `f, g` agree with the received word on `S_f, S_g`; on `S_f ∩ S_g` both equal
> it, so `f = g` there, and `f − g` (degree `< k`, nonzero) has `≤ k−1` roots. Hence
> `|S_f ∩ S_g| ≤ k − 1`, and the shell-list is a constant-weight code of minimum distance
> `|S_f Δ S_g| ≥ 2(t − k + 1)` — **exactly 4 at the shell `t = k+1`**, attained by the pin family.

Unconditional, one line, and it removed Lemma 9's guard on that step. The new material below is the
lens set's contribution, not a re-derivation.

## 1. Mutual coherence is exactly zero **[P] [M]**

The accident channel's sensing matrix is `M[t,j] = ζ^{tj}`, rows `t` over the `u/2` primitive `u`-th
roots (`t` odd, `u = 2^κ`), columns `j = 0…u/2−1`. Its column Gram is

> `⟨\mathrm{col}_j, \mathrm{col}_{j'}⟩ = Σ_{t \text{ odd}} ζ^{t(j'-j)} = ζ^{d} Σ_{s<u/2}(ζ^{2d})^s`,
> `d = j'-j`.

`ζ^2` is a primitive `(u/2)`-th root, so the geometric sum vanishes unless `u/2 ∣ d`; for
`0 < |d| < u/2` it is **0**. Hence `⟨\mathrm{col}_j, \mathrm{col}_{j'}⟩ = 0` for `j ≠ j'`, and
`= u/2` on the diagonal:

> **`M/√(u/2)` is unitary; mutual coherence `μ = 0` exactly.**

Verified `u = 8, 16, 32, 64, 128` (off-diagonal Gram `< 10^{-12}`) **[M]**. This is the extremal case
of last round's `δ_RIP = 0`: not just an isometry on sparse vectors, a global orthogonal transform —
the best conditioning a sensing matrix can have. And the off-diagonal *vanishing pattern* is radial:
the Ramanujan sum `S(d)` is nonzero only at `d` of maximal 2-adic depth (`d = 0, u/2`), so the (absent)
coherence would be carried entirely by the deep dyadic shells — the same radial coordinate as
everything else in the program.

## 2. Nyquist–Shannon: the accident is aliasing born at reduction **[P]**

Because `M` is (a scaled) unitary, **Nyquist–Shannon sampling is exact over ℂ**: the `u/2` samples
`(V(ζ^t))_t` determine `v` with no aliasing. `V(ζ) = 0` over ℂ forces `v = 0`. So over the reals there
is *no accident channel at all* — the sampling is critical and perfect.

**An accident is aliasing that appears only under reduction mod `p`.** `V(ζ) ≡ 0 (mod 𝔭)` with
`V ≠ 0` is a collision the exact ℂ-sampling forbids; it exists because `ℤ[ζ] → 𝔽_p` folds the perfect
frame onto a smaller field where distinct `v`'s alias. This is the sharpest statement of the axis
mismatch from `ORCH_the_sparse_recovery_axis.md`: **the archimedean side (coherence, RIP, Nyquist) is
not merely tight but *perfect*, and it is perfectly blind to the accident, which is a mod-`p`
phenomenon with no ℂ shadow.** The bridge between the two — where aliasing is created — is exactly the
reduction map `v_λ = v₂ ∘ Norm` (bitmask round §2). Coherence/Nyquist tools live upstream of the bridge
and cannot see across it.

**The distance theorem is the sampling theorem, on the code side.** `RS[𝔽, ℒ, k]` samples a degree-`<k`
(k-"bandlimited") polynomial; `k` samples are the critical rate. Two codewords agreeing on `≥ k` points
share a Nyquist-complete sample set, hence coincide — that is exactly `|S_f ∩ S_g| ≤ k−1`, and the
distance `2(t−k+1)` is the anti-aliasing margin. **`δ*` is the onset of undersampling of the error, and
the list `Λ(w, δ*)` is the aliasing set.** The proximity gap is an anti-aliasing statement: it asserts
the aliasing set stays small until a sharp undersampling threshold.

## 3. The lens map — GF(2), Hamming, intrinsic dimension, and the rest

| lens | what it gives | status |
|---|---|---|
| **GF(2)** | residue field `ℤ[ζ]/λ = 𝔽₂`; every unit `≡ 1`, so shared λ-layers cancel (`1+1=0`) — the engine of Thms 19, 25, 34, 36 | proved, banked |
| **Hamming space** | support indicators in `𝔽₂^u`; the distance theorem is a Hamming-distance statement; pin family = Graham–Sloane code | Thm 38–39 |
| **mutual coherence** | `μ = 0` exactly — cyclotomic frame is orthogonal; perfect incoherence | **§1, new [P]** |
| **Nyquist–Shannon** | exact sampling over ℂ; accident = aliasing at reduction; `δ*` = undersampling onset | **§2, new [P]** |
| **vector-space model** | support-as-indicator; agreement = inner product `⟨1_{S_f}, 1_{S_g}⟩`; the distance theorem bounds this cosine | placement |
| **intrinsic dimension** | the pin family is `~2^{u−log₂u}` points in `{0,1}^u` — intrinsic dimension `≈ u−1` (the checksum removes one), consistent with the perfect-hash entropy `I = log₂u` | placement, consistent |
| **LLE / nonlinear dim. reduction** | the fold descent `E = Π·C_e`, `O = Π·C_o` is an *exact linear reconstruction* one rung down — a locally-linear embedding that is exact, not learned | placement |

The through-line, stated once: the archimedean lenses (coherence, Nyquist, RIP, JL, LLE, vector-space
cosine) all describe the **ℂ side**, where the structure is *perfect* — orthogonal frame, exact
sampling, zero distortion. Every open residual (`ω_m`, the accident count) lives on the **`𝔽_p` side**,
reached only through the reduction map. The binary reading's machinery is the collection of bridges
between the two sides: `v_λ = v₂∘Norm` (the metric bridge), the carry principle (the arithmetic
bridge), the submask transform (the Boolean bridge). **The lenses in this request are all upstream of
those bridges; they certify the source is perfect and stop at the crossing.**

## 4. Why this matters for the attack

It is a negative result with a positive edge. **Negative:** it explains, at the extreme (`μ = 0`,
exact Nyquist), why an entire family of natural tools — everything in compressed sensing and
dimensionality reduction — cannot reach the accident count: they are perfect on the wrong side of the
reduction. That closes a whole direction cleanly rather than leaving it as "untried." **Positive:** it
confirms, independently, that the residual is a *mod-`p`* counting phenomenon, sharpening the case that
the right instrument is arithmetic (large sieve over primes, `ORCH_the_count_window.md` reading B) and
not geometric. The two rounds now agree from opposite directions: sparse-recovery said "count, not
threshold"; sampling says "aliasing at reduction, invisible upstream." Both point at the same door.

## 5. Standing

**BIT-GAIN 0.0000.** `δ*`, `Λ_max`, every ledger row unchanged.

**Proved [P]:** `μ = 0` exactly (the cyclotomic frame is orthogonal); the Nyquist/anti-aliasing
reading of the distance theorem and of `δ*`; the aliasing-at-reduction characterization of accidents.

**Measured [M]:** the orthogonality (off-diagonal Gram `< 10^{-12}`, `u = 8…128`); the Ramanujan-sum
vanishing pattern.

**Restated, not new:** the distance-4 hypothesis (Theorem 39, already proved — the request was
answered two rounds ago).

**Not claimed:**
- any bound on `ω_m` — this round, like its two predecessors, says what will *not* reach it
  (geometric/sampling tools) and why (they are perfect upstream of the reduction);
- that the intrinsic-dimension / LLE / vector-space readings supply machinery — §3 marks them
  placements;
- any char-2 field result, MCA, or non-aligned-sector consequence.

**Method note.** Three rounds of linked tools — sparse recovery, sampling, dimensionality reduction —
have now all landed on the same verdict from different sides: the archimedean description is perfect
and the residual is a reduction-mod-`p` phenomenon. When independent lenses converge on the same wall,
the convergence is itself information: it says the wall is real and names which side of the reduction
map the proof must be written on. That is worth more than any single lens's partial credit would have
been.
