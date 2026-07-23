# The new way of organizing and using information crystals (judged)

*2026-07-23, machine-algebra thread, answering the user's directive: "the last not
crisp part is the crystalware, where i believe lies a new way of organizing and
using information crystals." Produced by a 6-agent workflow (wf_6875a028-500:
4 Opus clusters — Ashby, heterostructure, certified datasheets, synthesis — + fact
judge + design judge). Design judge: APPROVED with a committed winner. Fact judge:
blocked on one FATAL (fixed below, marked ⊳) + grade-splits, all applied. This note
is the operative answer; crystalware_small_section_design.md gets a banner.*

## 0. The answer

The new way of organizing and using information crystals is a DESIGN DISCIPLINE
with three instruments and one currency:

- a **card** says what each crystal IS (specify),
- a **chart** says which crystal to PICK (select),
- a **stack** says how to COMPOSE them (compose),
- and one **ledger** — the symmetry economy — prices every move.

That scaffold alone would be catalog-grade. The load-bearing addition — the thing
with no found antecedent — is the **proof-grade column**: on the arithmetic crystal
the instruments reach theorem grade. Every prior materials discipline runs
measurement → property (Ashby measures stiffness; the Materials Project computes
band gaps with error bars; datasheets-for-datasets document in prose; TQC diagnoses
topology from DFT). Crystalware's arithmetic column runs the arrow backwards:
**proof → property** — the chart's law is reciprocity, the card is checked in a
proof kernel, the certify organ's exchange rate is a derived theorem. Physical
crystals remain the empirical column; the discipline is the seam; the two-crystal
machine is the seam built.

⊳ One-coinage discipline (design judge): the section title stays **Crystalware**;
"the certified materials science of information", "information heterostructure",
"the certified column" are running-text descriptions, never capitalized named
objects. The paper's one coined term remains "arithmetic self-averaging".

## 1. The four instruments, with grades split precisely (⊳ fact judge)

**Card (SPECIFY).** Physical crystals: measured cards (GST: which side of the
melting curve it froze on; catalog rows). Arithmetic crystals: Lean-checked cards
WITH TRUST-BASE STAMP —
- compiled today: `Proxigap/Instances/KoalaBear.lean` (⊳ proves L.card = 128 and
  that all its elements are 128th roots of unity via filter-count; orderOf ω = 128
  is asserted in a docstring, not proved — describe as "the 128-element group of
  128th roots"), `Instances/F97.lean`, `ParameterCard.lean`. ⊳ Trust base stamped
  per entry: norm_num/decide = pure kernel; native_decide = kernel + ofReduceBool
  compiler trust (even F97's "≤12" rewrites via a native_decide-certified domain
  fact — say so on the card).
- ⊳ BabyBear/Goldilocks/M31 fingerprint cards: DESIGN TARGETS, drafted, UNCOMPILED
  (no toolchain in container; native_decide feasibility at 2^27 unknown). Any
  demonstration pair uses a COMPILED card (KoalaBear or F97) beside GST.

**Chart (SELECT).** The splitting chart as the selection map: LAW proved
(reciprocity — [THM, classical]; symmetry data a function of p mod 2^k); per-field
fingerprints recomputed [MEASURED, 0 mismatches]; per-field Lean cards pending —
⊳ phrase as "law proved, cards pending". The Ashby move ("pick your element, then
an isotope heavy enough for the melting curve") with the EXACTNESS FENCE printed
verbatim: **only the certify index is derived — log p of rigidity per erased bit
of record; the store/clock/route/compute indices are borrowed measured FOMs
[ANALOGY]**. ⊳ FATAL FIXED: the certify index is [THM] at promoted-note level
(audit_norm_per_rung_PROMOTED.md), its statement machine-PINNED in
`Proxigap/NormPerRung.lean` via proof_wanted — **NOT kernel-checked**; the words
"kernel-checked"/"Lean-proved" are reserved for the compiled instance files.
⊳ One chart maximum in the paper: the corpus-native "rigidity held vs cost to
commit" frontier, with the explicit note that only the certify point's coordinates
are proved. (The memory chart Δ-vs-E_w stays [FRAMING]: ⊳ Δ ≳ 60 is the
superparamagnetic/MRAM retention metric; Flash's 3.1 eV is a tunneling-limited
band offset, arithmetically ≈120 kT but a different measured quantity; DRAM's
64 ms is junction leakage, not barrier hopping — axes need per-family
re-derivation before any common ordinate.)

**Stack (COMPOSE).** A deployed prover as a stack: silicon substrate / arithmetic
crystal (BabyBear) / record (trace, LDE) / certificate (fold tower) — a real
layering [EXACT as description]. Interfaces priced by the ledger, MIXED GRADES
(⊳ split): analog→digital quantization = the exact three-line
quantization-certificate lemma; record→verifier = the proximity gap — the fold
interface, the one THEOREM-GRADE interface; record→commitment (quench/Merkle) =
[ANALOGY, ledger-only]. ⊳ SA/C1 stays the BULK-side example at [CONJECTURE] —
"all novel theorems are interface theorems" is FALSE; the surviving line, at
[ANALOGY]: "the theorems that turn a record into a certificate are interface
laws." Kroemer capped at two sentences + one citation in the section: "Often, it
may be said that the interface is the device." (Nobel lecture, Rev. Mod. Phys. 73,
783 (2001); ⊳ wording confirmed in secondary sources, verify page at source before
print; the dictum is NOT in the 1983 Surface Science 132, 543 paper — checked.)

**Ledger (PRICE).** ⊳ Register split binding (per the Landauer/Schumacher
adjudication, commit 69fa847): the fold's two costs live in different registers
and are never summed — the {±1} sign ambiguity is 1 LOGICAL bit per point
(geometric log 2), while the lossy projection g_α = f_e + α·f_o drops (k/2)·log p
FIELD bits per round; "spend half the record" refers to the latter. The symmetry
economy: reversible organs on unbroken symmetry,
irreversible on breaking it; per FRI rung spend half the record, buy log p of
rigidity [THM, promoted; statement pinned]. ⊳ "The ledger charges at every
interface" carries the mixed-grade footnote or is dropped. Phase-problem line
always with the homodyne caveat (recovers phase with error bars — still a
measurement, never a certificate); never drifts toward the retracted "only
mathematics certifies".

## 2. What is genuinely new (scoped ⊳: search-negative, [FRAMING], scope stamp)

The compound organization PLUS the proof-grade column: (i) a materials-style
property card whose entries carry kernel/compiler-checked proofs — no measured or
computed precedent found (Gebru et al., "Datasheets for Datasets",
arXiv:1803.09010: prose; Materials Project/MGI: DFT with error bars; TQC: computed
diagnosis — 2017 formalism arXiv:1703.02050; 2019 screening Nature 566, 480,
26,938 → 7,385; 2022 Science update 96,196 ⊳ each number with its own paper);
(ii) a selection chart whose law is a reciprocity theorem where every Ashby chart
is empirical; (iii) a certify-organ index that is derived, not measured. Scope
stamp: web + journals searched; patents and non-English literature not searched —
"we found no antecedent", never "none exists".

Prior-art fence (⊳ complete): Ashby — Acta Metall. 37(5), 1273–1293 (1989),
Overview No. 80; *Materials Selection in Mechanical Design* (5th ed. 2017).
Ashby-method imports into microelectronics exist but never for the information
function: ⊳ Srikar & Spearing, J. MEMS (2003) — MEMS structural materials; the
2009 Materials & Design heat-sink paper. Nikonov–Young, Proc. IEEE 101, 2498
(2013) + JXCDC (2015): ⊳ logic circuits only (NAND2-class + 32-bit adder in 2013;
INVFO4/ALU in BCB v3), one energy-vs-delay plane, descriptive benchmarking — vs
organ-indexed, index-based, prescriptive selection.

## 3. The section (structure judged, ~3 pages, 5 subsections)

1. **The discipline, with the lineage.** One paragraph: cards/charts/stacks priced
   by one ledger; galena 1901 → provers on BabyBear as evidence computing was
   always crystal-growth; thesis: on the arithmetic crystal the discipline reaches
   proof grade. Catalog cited once as the empirical-column appendix.
2. **The law — symmetry economy and the anatomy** (moved from Part II): organs in
   crystals; units cascade / idempotent writes / quench + fold; the per-rung
   exchange rate [THM, promoted; pinned].
3. **The chart — selection.** Splitting chart [law THM]; noble columns = the balls
   around ±1; industry mined both; FRI walks the rows; the Ashby move with the
   exactness fence; one chart (rigidity vs cost-to-commit).
4. **The proof-grade column, performed as the shine-light-through computer.**
   Read / compute / certify; phase-problem fence (+ homodyne caveat); the
   two-crystal machine as the worked stack (light proposes, F_p disposes;
   certifying organ BUILT — air.rs, 27 tests green; one organ running, an
   architecture); the three instruments at their true grades: compiled cards
   (KoalaBear/F97, trust-stamped), law-proved chart (cards pending), derived
   certify index (statement pinned).
5. **Close, one line.** Crystalware is the economy, not the parts list — and its
   one new column is the proved one.

## 4. One-sentence and one-paragraph forms (grades correct, print-ready)

One sentence: *Crystalware is the design discipline of information crystals — a
card says what each crystal is, a chart says which to pick, a stack says how to
compose them, and one symmetry ledger prices every move — and its genuinely new
column is that on the arithmetic crystal the instruments reach proof grade: the
card's numbers are checked in a proof kernel (trust base stamped), the chart's law
is reciprocity where Mendeleev's was empirical, and the certify organ's exchange
rate — half the record for log p of rigidity per rung — is a derived theorem.*

One paragraph: the synthesis agent's winner paragraph, with ⊳ grade corrections:
"...its chart is Artin reciprocity [law proved, per-field cards pending], its card
is checked in the Lean kernel [KoalaBear/F97 compiled, trust base stamped], its
composition rate is a norm-rigidity theorem [paper-proved, statement pinned] —
properties proved, not measured."

## 5. Judge ledger

Fact judge (approved=false → all fixed ⊳): FATAL "kernel-checked ledger" reworded
(proof_wanted = statement-only; kernel-checked reserved for compiled instances);
EXACT lists split by Lean status; BabyBear card marked DRAFT/UNCOMPILED; store-
chart physics fenced (superparamagnetic Δ vs tunneling vs leakage); Nikonov–Young
circuits corrected; KoalaBear orderOf docstring vs proved facts; Kroemer quote
sourcing status; TQC numbers per-paper; Srikar–Spearing added. Design judge
(approved=true): winner committed (discipline + proof-grade column); grades split
in the printed sentence; SA stays [CONJECTURE] bulk example; heterostructure
capped at two sentences; one-coinage enforced; novelty as search-negative;
phase-problem with homodyne caveat; size discipline (~3 pages, 5 subsections, one
chart) binding.

## Provenance

Workflow wf_6875a028-500 (6 agents, ~587k tokens). Corpus: crystalware_small_
section_design.md (bannered to here), part_two_object_first_restructure.md,
periodic_table_meaning_and_lean.md, audit_norm_per_rung_PROMOTED.md,
Proxigap/{NormPerRung,ParameterCard,Instances/KoalaBear,Instances/F97}.lean,
rust/crystalline/src/air.rs. External anchors verified by fact judge: Ashby 1989 +
book editions; Nikonov–Young 2013/2015; Kroemer RMP 73, 783 (2001); Gebru
arXiv:1803.09010; TQC 2017/2019/2022; Srikar–Spearing 2003.
