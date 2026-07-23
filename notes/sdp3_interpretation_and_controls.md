# How to read the SDP-3 character-positivity measurement — the warning sign, and the two decisive controls

*2026-07-23, orchestrator. The parked `⟨SDP-3⟩` (the single blocking item for the SOS/character-SDP
provability route, `sos_status_narrowed.md` §6 item 4, `sos6_sdp_levels12_vacuous.md`) was actually
RUN this session (driver `experiments/run_sdp3_decisive.py`, checkpointing so restarts can't lose it;
both this session and the parallel Opus session contributed solves). This note is the INTERPRETATION
scaffolding — what the numbers mean, the warning sign in the level-2 data, and the two controls that
decide whether the level-3 drop is arithmetic or an artifact. The raw record is
`experiments/sdp3_decisive_results.json`; this note says how to read it so the drop is not over-read
(the Track-3 lesson).*

**Tags:** `[MEASURED]` exact SDP output · `[DERIV]` interpretation logic · `[OPEN]` verdict-pending.

---

## 0. What SDP-3 tests (one paragraph)

Cell `n=16, μ_16, w=3, m=6, B=4`; the degree-`2t=6` (level `t=B−1=3`) character-truncation Lasserre
COUNT relaxation of the fibre size `|S|=G(z)` at the argmax syndrome, for `p=17` (gas ALIVE,
`Λ_max=5`) vs `p=97` (gas DEAD-ish, `Λ_max=3`, death NOT capacity-forced). The SDP is a genuine
relaxation (every constraint proved valid for the true count), so its value is an **upper bound** on
`|S|`, capped at the vacuous ceiling `U(1)=C(16,6)=8008`. **The question:** does the value at the
death prime DROP toward the true count while the alive prime stays high — the signature that
*positivity does arithmetic work*, i.e. the last unexcluded COLLECTIVE mechanism (the one
`exponent_race.md` proves is required) can actually SEE the arithmetic gas-death? A drop only at
`t=3` = enabling degree `2(B−1)` (levels 1,2 vacuous, per `nonlocalisation_theorem.md` `[THM]`) is the
clean positive signature.

## 1. The measurements so far `[MEASURED, exact]`

| cell | value | frac of ceiling (8008) | true `Λ_max` | SCS status | solve time |
|---|---|---|---|---|---|
| p97 L1 | 8008.17 | 1.000 | 3 | optimal | 3.2 s |
| p17 L1 | 8008.17 | 1.000 | 5 | optimal | 0.1 s |
| p97 L2 | 7136.70 | **0.891** | 3 | optimal | ~206 s |
| p17 L2 | 6207.97 | **0.775** | 5 | optimal | ~80 s |
| p97 L3 | 1990.49 | **0.249** | 3 | **optimal_INACCURATE** | ~12 650 s (3.5 h) |
| p17 L3 | *(solving)* | — | 5 | — | — |

**Level 1 vacuous (both = ceiling)** — correct, reproduces the non-localisation floor. **Level 3 at
the death prime drops hard** (0.25× ceiling): *looks* like the positive signal.

## 2. THE WARNING SIGN in level 2 — why the drop may NOT be arithmetic `[DERIV]`

At **level 2 the drops go the WRONG way for a death-signal:** the gas-**ALIVE** prime dropped MORE
(p17 → 0.775) than the gas-**DEAD** prime (p97 → 0.891). An *arithmetic* death-signal would have the
DEATH prime lower (closer to its smaller true count `3`), not the alive prime. So the L2 drops are
most likely **anchor/slice ARTIFACTS** — the full `U−L` PSD anchor (`anchor_psd=True`, the tightening
this driver added over the original `sos6` levels-1-2-vacuous run) tightens the bound by an amount
that depends on the coefficient multiset, NOT on the arithmetic gas-death. If the L2 drop is
non-arithmetic, then a large part of the L3 drop (p97 → 0.25) may be the SAME anchor tightening plus
non-convergence, **not** positivity seeing the arithmetic. This is the exact "measure the artifact,
not the object" trap that retracted Track-3; do not declare victory on `p97_L3 = 1990` alone.

## 3. The two decisive controls (either one settles it) `[DERIV]`

1. **`p17_L3` — the death-vs-alive comparison (running now).** If `p17_L3` stays HIGH (near ceiling)
   while `p97_L3` sits at 0.25, the drop is **death-specific = arithmetic** → the character-SDP route
   is ALIVE. If `p17_L3` drops as much or MORE than `p97_L3` (continuing the L2 pattern), the drop is
   the anchor/slice artifact → the SDP route is quiet on this channel and C1's provability narrows to
   **monodromy Layer-2 alone**. The RELATIVE comparison is robust even though the absolute values are
   `optimal_inaccurate`.
2. **No-syndrome baseline at L3 (`use_syndrome=False`).** Rerun L3 with the arithmetic (C4 syndrome
   product-of-lifts) constraints REMOVED, anchor+slice only. If that baseline also drops to ~0.25, the
   drop is entirely non-arithmetic (anchor/slice) → artifact. If it stays high and only the
   WITH-syndrome L3 drops, the drop IS the arithmetic constraint → real signal. This isolates the
   arithmetic contribution directly and is the cleaner of the two controls; run it if `p17_L3` is
   ambiguous.

## 4. The convergence caveat (binding) `[MEASURED / OPEN]`

`p97_L3` returned **`optimal_inaccurate`** — SCS did NOT converge in 3.5 h (697×697 double PSD cone,
`eps=1e-3`, `max_iters=12000`). So the ABSOLUTE value 1990 is **unreliable** as a bound; only the
QUALITATIVE "it moved well below ceiling" and RELATIVE (vs `p17_L3`, vs no-syndrome) comparisons carry
weight. A publishable verdict needs a CONVERGED solve — via a smaller tolerance-tolerant path
(symmetry reduction: block-diagonalise the 697×697 by the cyclic `C_16` × Frobenius × antipodal action
of `μ_16`, which should shrink the cone dramatically), a better SDP solver (MOSEK/Clarabel), or a
tighter formulation. Until then SDP-3 is `[OPEN — verdict pending controls + convergence]`.

## 5. Net (honest, verdict-pending)

> **`p97_L3 = 1990` (0.25× ceiling) is SUGGESTIVE of a positivity-based arithmetic drop, but NOT yet a
> verdict:** (i) the solve is `optimal_inaccurate` (unreliable absolute value); (ii) the level-2 data
> warns the drops may be anchor/slice artifacts (alive dropped MORE than death at L2); (iii) the
> decisive `p17_L3` control is still solving, and the cleaner no-syndrome L3 baseline is not yet run.
> The character-SDP remains the last live COLLECTIVE proof route for C1 (with monodromy Layer-2); this
> measurement will either keep it alive (death-specific arithmetic drop) or narrow C1's provability to
> monodromy alone (artifact). Read the two controls, not the single number.**

Cross-refs: `C1_convergence_and_bounds_map.md` §3 B.7 (the live vehicle), `sos_status_narrowed.md`,
`sos6_sdp_levels12_vacuous.md`, `nonlocalisation_theorem.md` (the level-floor `[THM]`),
`self_averaging_gate_after_two_tracks.md` (why bounded-order/concentration routes are dead — SDP is
the collective/positivity escape from that), `geometry_of_c1_and_physics_verdict.md` (the parallel
session's monodromy characterization).
