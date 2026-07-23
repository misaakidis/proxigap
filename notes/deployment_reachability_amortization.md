# Does FRI's multi-round structure rescue the open fold sector? — and is there a reachable attack?

*2026-07-23, orchestrator. Charge (the "deployment-reachability" direction): the per-round fold
sector is OPEN (`descent_e2_dial_attempt.md`, judge-reviewed: the folding-vulnerable line
`{wt(e_o)/n > γ}` is high in both dual coordinates, evades both [THM] escape sectors, gated on
self-averaging, no FRI-native shortcut). This note asks the two PROTOCOL-LEVEL questions that
per-round analysis does not: (Q1) does the multi-round FRI structure rescue soundness even when one
round's proximity gap is un-provable? (Q2) is there a reachable ATTACK, or only a proof-gap? Extends
the parallel agent's per-round negative to the whole protocol. Companions: `fri_deployment_benchmark.md`
(R1-R4, the (c)-column conditionality), `descent_e2_dial_attempt.md` (the per-round negative),
`FRI_TRANSFER.md` §1,§3 (the soundness chain), `cluster_count_covered_cells_degree_stratified.md` §3.*

**Tags:** `[DERIV]` protocol-structure reasoning (assumption flagged) · `[MEASURED]` from the corpus
numerics · `[HEURISTIC]` · `[OPEN]` · `[FLAG]` needs source-verification against BCIKS/DEEP-FRI.

---

## 0. Verdict

> **Q1 — NO, amortization does not rescue it.** FRI soundness is a UNION of per-round proximity gaps
> (plus query soundness). A cheating prover needs only ONE round where folding launders its far word
> into a close one; after that round every later fold is honest and the final low-degree check passes.
> One un-provable round breaks the union, and BCIKS-style correlated-agreement batching acts WITHIN a
> round, not ACROSS rounds — there is no across-round tool that beats the union. So the per-round
> openness is GENUINE at the protocol level: the deployed (c)-column conditionality is not an artifact
> of per-round bookkeeping. `[DERIV, assumption in §1 flagged for source-check]`
>
> **Q2 — but there is NO reachable attack; the conditionality is a PROOF-GAP, not a vulnerability.**
> Every measurement puts the worst-case high-degree cluster count at `N̄ = O(n)` (the 680 adversarial
> template: `N̄ = 18 = O(n)`, MCA error at the harmless `n/|𝔽|` floor; no super-poly at `n ≤ 64`). The
> open `ε_pg` for the folding-vulnerable line is un-PROVABLE, but empirically SMALL — i.e. self-averaging
> appears to HOLD, we just cannot prove it. Deployment status, stated honestly: **conditionally sound,
> gated on an evidence-supported conjecture, with no known attack, and the multi-round structure does
> not remove the gate.** `[MEASURED evidence + honest framing]`

---

## 1. Q1: the multi-round structure and why the union is the ceiling

**The soundness structure `[DERIV, FLAG — verify vs BCIKS 2020 / DEEP-FRI at source].** FRI on `f₀`
over `μ_n`, rounds `i = 0..r` (`r ≈ log₂(n/k)`). Adaptively: commit `f_i`, receive `α_i`, commit
`f_{i+1}`. Two soundness ingredients, standard shape:
- **query soundness** — the verifier's consistency queries catch any `f_{i+1}` that disagrees with the
  honest fold `fold(f_i, α_i)` on a constant fraction of points;
- **the proximity gap (per round)** — bounds `Pr_{α_i}[ fold(f_i, α_i) is δ'-CLOSE | f_i is δ-FAR ] ≤ ε_pg`.

**Why the far word must be laundered by folding.** Suppose `f₀` is `δ`-far and the prover wants to
pass. At each round it may commit any `f_{i+1}`; if it commits a codeword-close `f_{i+1} ≠ fold(f_i,α_i)`
it is caught by query soundness (they differ on a constant fraction). So the ONLY way past is for the
HONEST fold to itself become close: `fold(f_i, α_i)` is `δ'`-close for the drawn `α_i`. Once that
happens at some round `i*`, `f_{i*+1}` is close, every subsequent fold of a close word stays close, and
the final low-degree check passes. **The cheat = "one lucky fold laundering far → close."**

**Union, and why it is the ceiling.** `Pr[cheat] ≤ Σ_{i} ε_pg^{(i)} + (query error)`. For the
folding-vulnerable line (high-weight odd part, `wt(e_o)/n > γ`), `ε_pg^{(i)}` is exactly the open
high-degree-sector object (`cluster_count …md` §3): un-provable, gated on self-averaging. **A single
un-provable term makes the union un-provable** — the other rounds' provable-small gaps cannot
compensate an unbounded term. `[DERIV]`

**No across-round tool beats the union.** The one lever stronger than a union — BCIKS correlated
agreement / batched proximity gaps — is used to batch MANY functions folded by the SAME challenge
WITHIN a round (interleaved FRI; and 680 Thm 4.7 makes interleaved MCA FREE). It does not batch the
SEQUENTIAL, independently-challenged rounds of the fold tower. There is no known "global" FRI soundness
argument that avoids a per-round (or per-round-batched) proximity gap. So the union is the ceiling, and
one open round is genuinely fatal to a proof. `[DERIV, FLAG]`

**Consequence.** The per-round negative (`descent_e2_dial_attempt.md`) is not softened by the protocol:
the deployed `(c)`-column stays conditional on self-averaging. The hope that "the multi-round structure
catches what one round misses" is **[RETRACTED as a rescue]** — it is true that a far word is usually
caught at SOME round, but the proximity gap is exactly the tool that proves "usually," and it is the
thing that is open.

**One genuine softening, honestly small `[HEURISTIC]`.** The adversary needs the laundering fold at a
round where the CURRENT word is far AND its odd part is high-weight. If the high-weight-odd-part
condition could be shown to hold at only `O(1)` of the `r ≈ log n` rounds for any far `f₀` (the other
rounds having low-weight odd parts, which ARE in the non-vacuous near-codeword [THM] sector — `[A-3]` of
the descent note), the un-provable terms in the union would be `O(1)` in number, not the barrier's
being their COUNT but their SIZE. This does NOT help: even one un-provable term of unbounded size breaks
the union. So round-count does not matter; the SIZE of a single open `ε_pg` does. `[HEURISTIC — confirms
the negative]`

## 2. Q2: reachability — proof-gap, not vulnerability

The open `ε_pg` being un-provable is not the same as its being large. The evidence that it is SMALL
(self-averaging holds, no attack exists):
- **Worst-case measured `N̄ = O(n)`, no super-poly.** The 680 adversarial template (`f₂` = indicator of
  an `m`-set, `d₂ ≈ n−1`, the canonical high-degree adversary): `N̄ = 18 = O(n)` at `n=16`, MCA error at
  the harmless `680 Thm 4.9` `n/|𝔽|` floor (`cluster_count …md` §4-5). Across three in-phase past-Johnson
  cells at different rates, `N̄` stays `O(1)`–`O(n)`; the gas is measurably killed in-phase vs the `p=97`
  controls. `[MEASURED, exhaustive, n≤32-64]`
- **Annealed benchmark `𝔼_{f₂}[N̄] ≤ A(t+1) ≪ 1` is Lean (B8).** The gas is dead in expectation over
  generators; the open part is only the worst-case-over-`f₂` deviation. `[THM, LEAN]`
- **Adversarial parameter mining found no attack.** Planted-defect fields are effectively impossible and
  the defender wins (`adversarial_parameter_mining.md`). `[MEASURED]`

**Scale caveat (binding).** `n ≤ 64` cannot separate `poly(n)` from `O(1)`; the persistence of
`N̄ = O(n)` to deployed `n` IS the self-averaging conjecture. So "no known attack" is honest evidence,
NOT a proof of security. `[OPEN]`

**Honest deployment status.** A deployed FRI/STARK past Johnson in the covered strip is: sound for
scalar / near-codeword / low-degree (`≲0.8t`) generator lines UNCONDITIONALLY (`[THM]`, Lean bridge);
for the folding-vulnerable line, sound CONDITIONAL on self-averaging, with strong measured evidence, no
known attack, and (this note) no rescue from the multi-round structure. The dependency is one named,
falsifiable, evidence-supported conjecture — the same one gating the whole campaign.

## 3. What this closes and what it leaves

- **Closes (negatively):** the "amortization / multi-round rescue" hope (Q1). The per-round openness is
  the protocol's openness. `[DERIV]`
- **Clarifies:** the conditionality is a proof-gap with no known attack, not a vulnerability (Q2).
  `[MEASURED + framing]`
- **Leaves open (unchanged):** self-averaging itself — now confirmed to be the sole gate at BOTH the
  per-round and protocol levels. The remaining routes are the campaign's named ones (second-moment /
  Lemma A2 — in flight; degree-6 character-SDP; big-monodromy Layer-2), plus the direct worst-case
  computation of the now-precisely-characterized open family `{wt(e_o)/n > γ}`.
- **`[FLAG]` for the FRI-source expert (parallel agent):** confirm §1's soundness structure (union of
  per-round proximity gaps + query soundness; no across-round batching tool) against BCIKS 2020 /
  DEEP-FRI at source. The negative rests on that structure being the standard one.
  **RESOLVED 2026-07-23 — AFFIRMATIVE, `[VERIFIED src]` (`multiround_union_soundness_audit.md`).**
  The union structure is verified: ethSTARK Thm 3 = `[BCI+20 Thm 8.3]` (BCIKS 2020/654) has
  commit-phase error `∝ (Σᵢ tᵢ)/q` — an explicit sum over the r folding rounds — and BCIKS
  correlated-agreement batching is WITHIN-round (the fold line is the `l=1` interleaved case), not
  across the r independently-challenged rounds; no published tool beats the union. §1's negative
  holds. **Strengthened:** the folding-vulnerable condition `wt(e_o)/n > γ` is the same inequality
  as the descent §2.5 near-codeword vacuity and holds at EVERY far round in-strip, so the open
  sector is reached at the FIRST fold — the §1 `[HEURISTIC]` "O(1) open rounds" hedge is moot; the
  barrier is one open term's SIZE, not its count. **One outstanding check (honest):** the 2026
  past-Johnson works 2026/858 (threshold-halving) and 2026/861 (action-orbit) were read at
  snippet-level only (Cloudflare); the snippets show per-round composition at a conservative sub-δ*
  radius, so they do not appear to close our sector, but a full read is the last step before
  asserting "open at δ*" with certainty.
