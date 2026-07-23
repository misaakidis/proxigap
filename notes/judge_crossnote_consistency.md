# Cross-note consistency audit — the δ* deliverable set (two correction waves)

*2026-07-23, adversarial CONSISTENCY auditor. Charge: NOT a re-derivation. Each note's internal
arithmetic was already judged; this audit hunts only for DISAGREEMENTS BETWEEN the eight δ* notes —
a number, tag, or conditionality claim that says X in one note and not-X in another. Method per
`RESEARCH_METHODOLOGY.md` §2–§6. No note edited; no commit.*

Set audited: `fri_deployment_benchmark.md`, `methods_comparison_table.md`, `ethstark_absolute_bits.md`,
`fri_das_repricing.md`, `circle_covered_strip_transfer.md`, `descent_e2_dial_attempt.md`,
`benchmark_section_draft.md`, `round_synthesis_fri_compressor_transformations.md`.

---

## VERDICT: INCONSISTENCIES-FOUND — 2 real (1 MEDIUM, 1 LOW-MEDIUM), 1 LOW advisory

The quantitative spine is consistent everywhere (all δ* bits/query, δ*/δ_J, recovery %, DAS, and
circle strip numbers reproduce across notes and match the task's reference values). The
disagreements are **status/conditionality tags left stale by the second correction wave**, not
number conflicts:

- **[MEDIUM] `ethstark_absolute_bits.md` still frames the e₂-dial fold-transfer as an OPEN,
  dischargeable "highest-value FRI-native open task."** Every sibling (source `descent_e2_dial_attempt.md`
  + 5 others) says that route is **resolved-NEGATIVE / "not turnable" / no FRI-native shortcut**. The
  note is anchored to wave-1 ("consistent with F1") and never picked up the wave-2 resolution.
- **[LOW-MEDIUM] `fri_deployment_benchmark.md` §8 (2nd caveat bullet) says the circle transfer is
  "unwritten."** Its own §6/§7/§8-ledger and `circle_covered_strip_transfer.md` say it **is written**
  (2026-07-23). §3/§4 tables also still show raw `N/A(circle)` without the §6 budget-strip update.
- **[LOW advisory] Two correctly-labeled "+bits" headlines** for the same ethSTARK 100-bit proven
  point: **+25** (clean δ_J=0.5, n=2²⁰) vs **+37/realizes +21** (ethSTARK slack δ_J=0.417, n=2²²). Not
  a contradiction (each names its baseline), but the campaign has no single headline number.

---

## Disagreement table

| # | note A says X | note B says Y | which is right | exact fix | severity |
|---|---|---|---|---|---|
| **1** | `ethstark_absolute_bits.md` §4 (link 3) + §6 followup (b): the fold transfer is "**[OPEN]** … covered **only under the unproven child-rate degree-capping descent (the e₂-dial)**"; "**if the descent lemma … is discharged … §3 becomes an unconditional** … the **single highest-value FRI-native open task**." Correction-guard pins it to "consistent with `fri_deployment_benchmark.md` F1" (wave-1). | `descent_e2_dial_attempt.md` (verdict + §2.5 + §4): the e₂-dial is "**not turnable**," **resolved-NEGATIVE**, worst-case fold line escapes **both** [THM] sectors, "**no FRI-native shortcut**." Same in `fri_das_repricing.md` (§0 rail 1, §6.2, ledger), `circle_covered_strip_transfer.md` (F6, §6.1, taxonomy, fence #2), `methods_comparison_table.md` (header + reading #2), `benchmark_section_draft.md` (B.2/B.3), `round_synthesis` (§2.1). | **B** (descent_e2 is the later, judged, second-wave position; commits e73991f/7a95cf0 "RESOLVED NEGATIVE, airtight"). | In `ethstark_absolute_bits.md`: relabel the fold transfer from "OPEN / covered only under the unproven e₂-dial descent" to "**resolved-NEGATIVE for FRI-native shortcuts** (`descent_e2_dial_attempt.md`) — gated on the general arithmetic self-averaging conjecture, no FRI-native route." Rewrite §6 followup (b): the e₂-dial is **not** dischargeable; the only path to unconditional is proving general self-averaging (not a FRI-native lemma). Update the correction-guard cross-ref from F1 to the wave-2 resolution. Numbers unchanged. | **MEDIUM** |
| **2** | `fri_deployment_benchmark.md` §8 (2nd caveat bullet): "The circle-STARK transfer (f=2 twisted covered strip for Stwo/M31) is **unwritten** … the covered-strip statement over the circle domain is **not** [written]." Plus §3/§4 tables still read `N/A(circle)` / "transfer to the circle domain is **not written**." | Same note §6 fence #5 + §7 open-items + §8 tag-ledger: the transfer "is **now WRITTEN** (`circle_covered_strip_transfer.md`, 2026-07-23) … abstract circle code carries a Goldilocks-budget strip [THM-grade list size]." And `circle_covered_strip_transfer.md` **is** that written transfer (prices the N/A cell as budget-strip (0.169,0.207)). Confirmed by `methods_comparison_table.md` T5† and `round_synthesis` §2.2. | **B** (the circle transfer is written; commit 7a95cf0 updated "sec 8 resolution paragraph + fence 5 + ledger" but **missed** the §8 caveat bullet and the §3/§4 table cells). | In `fri_deployment_benchmark.md`: delete/rewrite the §8 2nd bullet to "written; extends purchase to Stwo as an abstract-code budget-strip, deployed x-line transport-conditional (`circle_covered_strip_transfer.md`)." Update §3/§4 `N/A(circle)` cells to the budget-strip entry per the circle note's suggested §7 wording. | **LOW-MEDIUM** |
| **3** | `round_synthesis` §1 + `fri_deployment_benchmark.md` §3/ledger: headline "**+25 proved LIST-bits** (δ*=0.578 vs **δ_J=0.5**, clean, n=2²⁰)" at the ethSTARK 100-bit/s=104 proven point. | `ethstark_absolute_bits.md` §0/§3 + `methods_comparison_table.md` T6 + `benchmark_section_draft.md` B.1: at the **same** 100-bit/s=104 point, "**+37** (realizes +21 at e=3)" (δ*=0.561 vs **δ_J=0.417**, ethSTARK slack m=3, n=2²²). | **Both** — different Johnson baseline (clean vs ethSTARK-slack) AND different n (2²⁰ vs 2²²); each note correctly labels its δ_J and n, so no arithmetic conflict. | Advisory only: no fix required for correctness. For the paper abstract, pick ONE headline and name its baseline (recommend the ethSTARK-own-units "~30% fewer queries," which is baseline-robust, over a "+N bits" number that swings with the Johnson choice). | **LOW** |

---

## Per-axis findings (the 6 checks)

**Axis 1 — Johnson baseline. CONSISTENT.** The set deliberately carries two Johnson baselines,
each labeled at every use:
- **Clean Johnson** `½log₂(1/ρ)` (b/q 0.5/1.0/1.5/2.0; δ_J=0.5 at ρ=1/4) — used by `benchmark_section_draft.md`
  B.0, `methods_comparison_table.md` **T5**, `fri_deployment_benchmark.md` §3, `fri_das_repricing.md` §1,
  `round_synthesis` §1. Recovery-of-gap: ~18% (ρ=1/2) / ~24–27% (ρ=1/4) / ~19% (ρ=1/8) / ~5–7% (ρ=1/16) —
  identical across all four notes that quote it.
- **ethSTARK slack Johnson** `√ρ(1+1/2m)`, m=3 (0.778 b/q; δ_J=0.417) — used by `benchmark_section_draft.md`
  B.1, `methods_comparison_table.md` **T6**, `ethstark_absolute_bits.md`. Queries-saved 28/29/31%.
- methods_comparison uses clean in T5 and slack in T6 **by design** (generic table vs ethSTARK-own-units);
  each table names its baseline. No note quotes a recovery/% without naming which Johnson. No sibling uses a
  different baseline than its peers for the *same* quantity. ✓

**Axis 2 — headline gain + conditionality tag. INCONSISTENT on the FRI-native-shortcut sub-tag
(finding #1); magnitudes consistent.** The three headline magnitudes are each internally consistent:
"~30%" is always the ethSTARK queries-saved number; "15–27% recovery" is always the clean-Johnson
gap fraction; "+25 bits" (clean) vs "+37 bits" (slack) is the labeled two-baseline pair (advisory #3).
The list-size-[THM] and self-averaging-gated tags are consistent everywhere. The **FRI-native-shortcut**
sub-tag is NOT: 6 of 8 notes say "resolved-NEGATIVE / no FRI-native shortcut"; `ethstark_absolute_bits.md`
says "OPEN, awaiting the e₂-dial descent." No note implies deployability — all state Johnson remains
today's honest proved soundness radius. (Secondary: `fri_deployment_benchmark.md` body §0.3/§5.3/§6.3
still uses wave-1 "still-OPEN … covered only under the unproven descent" language, but its §8 appends
the RESOLVED-NEGATIVE block, so that note is internally reconciled as a before/after ledger — unlike
ethstark, which has no resolution anywhere.)

**Axis 3 — δ* / δ_J numbers. CONSISTENT (all labeled).** δ*=0.561 / δ_J=0.417 always appear together
in ethSTARK-slack/n=2²² contexts (`ethstark_absolute_bits`, methods T6, benchmark B.1, descent_e2's
ethSTARK example); δ*=0.578 / δ_J=0.5 always together in clean/n=2²⁰ contexts (fri_deployment §3,
round_synthesis §1). The n=2²⁰↔δ*=0.578 vs n=2²²↔δ*=0.561 split is always labeled by n. Cross-check of
the reference bits/query grid: **0.573/1.244/1.751/2.092 @61-bit and 0.591/1.272/1.791/2.142 @Goldilocks**
reproduce **exactly** in both `fri_deployment_benchmark.md` §3 and `methods_comparison_table.md` T5;
`benchmark_section_draft.md` B.2 uses 1.244 (ρ=1/4, 61-bit) consistently; `fri_das_repricing.md` uses the
same `−log₂(ρ+γ*)` formula at DAS domain sizes (different n, correctly labeled). No mispaired (δ*, δ_J).

**Axis 4 — circle claim status. CONSISTENT except finding #2.** Every note that scopes the circle
carries the judged form — 62-bit budget = [THM-grade LIST size] on the **abstract** code
`RS[F_{p²},μ_n,k]`; deployed Stwo x-line numbers **transport-conditional/unaudited**; soundness
self-averaging-gated; NOT deployed-THM: `methods_comparison_table.md` T5 (row shows (0.169,0.207)† with
the transport-conditional footnote — NOT overstated), `round_synthesis` §2.2, `benchmark_section_draft.md`
B.3 ("the circle hatch is not narrow … but transport-conditional/unaudited"), `fri_deployment_benchmark.md`
§6/§7/§8-ledger. The strip endpoints (0.169, 0.207) at ρ=1/2, n=2²⁰ agree everywhere. The **only**
discrepancy is finding #2: `fri_deployment_benchmark.md` §8 bullet 2 + §3/§4 tables are stale ("unwritten"
/ "N/A(circle)").

**Axis 5 — DAS status. CONSISTENT.** All notes agree: PeerDAS/EIP-7594 is **1D, n=2¹³, EMPTY** at
ρ=1/2 (thin ρ=1/4 revival only); the 31-bit revival is **FUTURE full-2D-danksharding COLUMN** (k=256,
n=2⁹, δ*=0.338 vs δ_J=0.293, **+15.5%**), roadmap/KZG-based, **not deployed, not the row**. Reproduced
identically in `fri_das_repricing.md` (source), `methods_comparison_table.md` T7, `benchmark_section_draft.md`
B.3, `round_synthesis` §2.3. No note calls the revival deployed; no note confuses column with row.

**Axis 6 — C1 relocation. CONSISTENT — no contradiction.** Commits f3041f4 + 16da0f1 (fixed-word
Λ_max=Λ₀ now [THM] at prize-box scale; C1 residual = high-degree line sector) are already reflected by
every δ* note's conditionality split: the **list-size / fixed-word** bound is [THM] and the **conditional /
open** part is exactly the **high-degree fold (self-averaging)** sector. `benchmark_section_draft.md` B.7
cites f3041f4 explicitly ("fixed-word Λ_max=Λ₀ is [THM] at prize-box scale, residual = the high-degree line
sector") and B.4 lists Λ_max=Λ₀ as "the one figure with no asterisk." `descent_e2_dial_attempt.md` §1
treats the fixed-word list as "discharged by norm rigidity R1"; `fri_deployment_benchmark.md` §8 keeps the
fixed-word half [THM] with the high-degree fold open. Nothing in descent_e2 or the benchmark's §8
contradicts the relocation — no note claims the fixed-word list is still open, and none needs a
conditionality update it is missing.

---

## Ledger note
Findings #1 and #2 are both **wave-2-staleness**: the second correction wave (descent resolution +
circle transfer, commits e73991f/7a95cf0) propagated into 6–7 notes but left `ethstark_absolute_bits.md`
on the wave-1 "OPEN e₂-dial" framing (#1) and left two spots in `fri_deployment_benchmark.md` (§8 bullet 2;
§3/§4 tables) on the pre-circle-note "unwritten/N/A" framing (#2). Neither changes a single number; both
misstate research STATUS. Fix by relabeling, not recomputing.
