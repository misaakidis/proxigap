# PRIZE ROUND 492 — the chain rethought as source coding; the movability audit closes into the carry tree; the parity-layer theorem

**2026-08-25. Analytical only.** Rethinking the chain with R487–R491 absorbed, as an information
theorist would state it; then the next proved step: the movability audit of R491's rank law, which
turns out to *close the loop* — the staged engine and the chain's oldest language (carry tree,
positional numeral) are the same object, and the assembled anticoncentration theorem falls out in
count form.

---

## 1. The chain, rethought (source-coding form)

| step | statement | status |
|---|---|---|
| 1 | **The source.** A cheating plan is an `m`-subset = its counting measure on the dyadic tree; the trie coordinates (per-node child counts) are a bijective coordinate system; entropy `\log_2\binom nm`. | `[P]` |
| 2 | **The code.** The forced challenge is a *successive-refinement encoding* of the source: stage-`s` counts → digit band `[2^s, 2^{s+1})`, parity first; higher count digits are delayed by `h` per digit (`v(2) = h`). The verifier is the decoder, running root-first (Hensel). **Binding = unique decodability.** | `[P — B92, §2 below]` |
| 3 | **The sync bits.** Two consecutive-row Pascal entries, `β_{\text{cell}} = \binom{m−1}d`, `β_{\text{sign}} = \binom{m−2}{d−1}`, decide whether a stage emits at leading order; an off stage delays one Hasse digit (the cascade). A parity-governed, self-synchronizing stream. | `[P — B93]` |
| 4 | **Lossless on the free source** (the attack): the emitted parities alone carry `Σ_s\#\text{nodes}_s ≈ 0.82n` bits at `μ = ½`; count digits carry the rest; measured `J ≈ \binom Nr/\text{poly}` = near-losslessness. | `[P parities modulo residues; count digits O]` |
| 5 | **The conditioned source** (safety): the `a−1` conditions cut generic-stratum entropy (the same rank law read at `0`); degenerate strata renormalize `(a,w) ↦ (a+w)/2^τ` — the copy regime; landscape `\text{census}(a) ≈ \max[\min(\text{cap}, \text{family}), \text{census}(\lceil a/2\rceil, n/2)]`. | `[P mechanisms; assembly route]` |
| 6 | **The answer.** `δ^* = 1−ρ−a^*/n`, `a^*/n = γ_{\text{base}}(ρ)/A`; two-sided at bracket edges; field via (★); rate = readout depth throughout. | `[P modulo 4–5's residues]` |

Everything the program built now sits in one sentence: *FRI's challenge is an arithmetic coding of
the prover's error tree, capacity-tight; the prize is the rate–distortion point of that code, read
once at the conditioned source (safety) and once at the free source (attack).*

## 2. The movability audit — and the loop closes `[P]`

R491's rank law counted "one bit per point"; points, however, are **unlabeled**. Redo stage `s`
honestly: conditioned on coarser data, the stage-`s` datum is the vector of **left-counts**
`k_{\text{left}}(ν) ∈ \{0..k_ν\}` per depth-`s` trie node `ν` — a bijective coordinate, no
labels. Three facts, each one line:

1. **Within a node, all points have the same increment** at band precision (their finer digits are
   unrevealed, and `v(x−x′) ≥ 2^{s+1} ⟹` same `R`-evaluation mod the band). So the band-affine
   form is `F ≡ C + Σ_ν k_{\text{left}}(ν)·Δ_ν`.
2. **The band sees only the parity of each count**: `2Δ_ν` sits `h` deeper (`v(2) = h`), so within
   `[2^s, 2^{s+1})` only `k_{\text{left}} \bmod 2` is visible; the higher digits of each count are
   emitted at `+h, +2h, …` — deep, but inside the product-formula cap.
3. **The kernel is even change** — exactly R491's class-pairing, now with no overcounting:
   `\mathrm{rank}_s = \#\{ν : Δ_ν ≠ 0 \text{ in band}\}`.

> ### And the band-visible datum at stage `s` — the vector of count parities — **is the level-`s` carry word `U_s`**: a node has odd count exactly when its cell is half-used. The staged engine's parity layer *is* the carry tree; the deep count digits *are* the pair multiplicities; the certificate *is* the tree's count-numeral, written parity-first.

The chain's oldest slogans (B45 "a configuration is its carry tree", B55 "the certificate is a
positional numeral") and its newest machinery (the staged engine) are now literally the same
theorem. Nothing was parallel; it was one object seen at two magnifications.

## 3. The parity-layer theorem `[P modulo the standing residues]`

Assembling §2 across stages (bands tile, stages telescope — B92):

> ### `Q_{\text{free}}(N) ≤ 2^{−Σ_s \#\{\text{depth-}s\text{ nodes with } Δ_ν ≠ 0\} + \text{deficits}}` — **one bit of anticoncentration per active trie node**, with `Δ_ν ≠ 0` governed per node by the `β`-bits and the R487 engine, and deficits = deep coincidences (`D`-type).

Corollaries: `J(N) ≥ 2^{Σ_s\#\text{nodes} − \text{deficits}}` (the attack floor at `≈ 0.82n` for
`μ = ½`); the safety version is the same statement at value `0` on the conditioned source. The
remaining `≈ 0.18n` to full losslessness is now a *named, structured* object — **the count-digit
ranks**: whether the `+jh`-delayed digits of the per-node counts are independent (a much smaller
system: `Σ_ν ⌈\log_2 k_ν⌉ − \#ν` bits, each `h`-deep, spread across disjoint depth offsets — the
`h`-ladder makes them band-disjoint by construction, so their independence should reduce to the
same per-node nondegeneracy; owed, but shaped).

## 4. What the CS lens adds, briefly

- **Streaming**: the encoder is one pass, coarse→fine, `O(1)` state per node — the fold *is* the
  stream; the two `β`-bits are sync marks; `β = 0` stages are stuffing symbols with latency one
  Hasse digit.
- **Unique decodability**: binding mod grain = the parity stream decodes the carry tree; the deep
  count digits decode the multiplicities — Kraft-style bookkeeping is exactly the capacity
  identity `Σ\min(m, 2^s) ≈ \log\binom nm + O(m)`.
- **The conditioned source**: a linear condition on the value is, through the code, a *parity
  check on the emitted stream* — safety says the checked stream loses at least the check's
  entropy; the strata where it loses nothing are exactly where the check touches only stuffed
  symbols — the degenerate/copy strata. This is the cleanest statement of "why the strata exist"
  yet: **the copies are the positions where the parity check lands on stuffing.**

## 5. Owed

1. The count-digit ranks (§3) — the `h`-ladder system, one per-node lemma.
2. The `β = 0` Hasse cascade for the closed-form bit pair.
3. The conditioned (safety) assembly: the parity-check reading of §4 made exact — which stages the
   family conditions check, per stratum (this should re-derive B75/B76's kills as "checks landing
   on live symbols").
4. Then the capstone rewrite (`THE_DIGITAL_PROOF.md` v2) once 1–3 settle.

## Fences

§1 is a restatement with statuses. §2's three facts are proved (one line each, on top of verified
B92/B93 structure); the identification with the carry words is exact. §3 is proved modulo the
*named* standing residues (per-node `β`/nondegeneracy bits, `D`-type deficits) — the same residues
as R487/R491, not new ones. §4 is framing. **The prize is not proved.**
