# HANDOFF — 2026-09-20, fifth part (orthocentre note §241–§248: deconvolution adjudicated, the fold descent, and the central-limit reading)

*Supersedes `notes/HANDOFF_20260920_RANKCORE.md` for everything after §240 (that file still indexes §225–§240 — the contradiction
argument, (Match), the (Rank-core)↔(K) map — and should be read second; `HANDOFF_20260920_LANES.md` indexes §205–§224 and is third).
All committed locally; **nothing pushed**. Tags as in `AGENTS.md`; field tags `⟨any⟩ ⟨0⟩ ⟨r⟩`.*

**The prize is not proved.** Open: **(Loc)** `=` (MC-sharp) `=` G10.3, **(Deconv″)**, **(Comb-q)**, **(Rank-core)**,
**(D′₂-dom′)**, the **(Inv) residue** (165 pairings), **(K)**, and **(★′)** (running).

## 0. Read first

1. **§246** — what deconvolution is *not*. §245.4 retracted; the **minimal-filter lemma**; *every classical tool dies exactly at
   the unique-decoding radius, which is where the census begins*. **§246 item 0** is a convention correction that every later
   parametric statement depends on.
2. **§247** — the fold descent made into a machine: restriction of scalars, the conserved **McMillan degree**, the norm equation
   and the sheet obstruction, the **excess** `e = L−q`, the field audit, (Loc) at `c = 1`.
3. **§248** — the central-limit reading: the Littlewood–Offord signs **are** the sheet variables; the mass gate and the Halász
   sum are one moment method at two dual groups; where the method breaks.
4. Then the lane files (`notes/lanes/*.md`, state blocks first) and `notes/lanes/README.md` (the gate, the round log).

## 1. What changed, in one table

| before this round | after |
|---|---|
| deconvolution is the missing theorem (§244–§245) | **`[X]`** the pointwise form is dead: a filter of degree exactly `a` exists for **every** split locator (§246.2a) |
| the gap is the hypothesis | the **excess** `e = L−q` is — a Toeplitz rank deficiency, a Padé block, a linear-complexity plateau (§247.6, 6″) |
| §138(c)'s half-cosets are a candidate counterexample | they are **sub-extremal for incidence, sharp for the fibre theorem, the descent's fixed point** — three different facts (§246.4) |
| `t = N−a` and `t = n−N−a` used interchangeably | **the two sides of the shortening/puncturing duality**; equal only at rate `½` (§246.0) |
| (Q) needs an unnamed "`d`-point Littlewood–Offord bound" | (Q) needs **§171's diagonal-exactness for a Möbius step**, and an **energy bound for line-chosen atoms** (§248.4, 6) |
| the gate and the census are separate machineries | **one moment method at two dual groups**; they partition the obligations (§248.3) |

## 2. The obstruction, in one sentence

> **Line-dependent coefficients have no height, so the gate cannot weigh them; and no energy bound, so Halász cannot average
> them.** (§246.5 arithmetically, §248.6 in Fourier — one obstruction, two vocabularies.)

`[X]` **Superseded within the same day, by §250–§251 — read those, not this paragraph's first form.** The sentence above was
written when the single open input looked like *an energy bound for line-chosen atoms*. Both halves of that have since resolved,
and neither resolved into an energy:

- `[X]` **Retracted the same day — read §252.** *(Inv) is false in both characteristics: three incidences are three concurrent chords, which Theorem O (§0–§3) had classified all along — altitude and mirror families, `Θ(n'^3)` loci, reducing mod every prime. What is true is the multiplicity bound (Inv′) and a **transfer** ("reduction adds no loci"), the latter conditional on G19's sheet-parity descent, which was never gated. The Halász consequence below survives in both fields with constant `10ν²` for `2ν²`. §228–§230 and §232 do not exist in the note; every citation of them, including "§232's 165 pairings", dangles.*
- **The general-line half (§251).** Diagonal-exactness of the **Möbius** energy is not a new statement: `R_2 = 2ν²−ν ⟺ N(A) ≤ 2`
  for all `A` `⟺` no Möbius involution has three incidences in `Ω` `⟺` **(Inv)** — closed over `𝔽_r` (§241), *reduced* over `ℚ`
  to the twelve-term matching whose residue is §232's 165 pairings. Its exemption set is exactly three cases, which predict two
  rows of O026 §171's measured table and account for the third. Given it, **(Loc-1 sharp) `=` G10.3 closes at `d = 2` over `𝔽_r`.**
- **The arithmetic half (§250).** At rung `a` the atoms are `c_x·v(x)` on the moment curve — structure in the nodes, freedom in
  the weights — and the weights **absorb for free on `k ≤ w` distinct nodes** and **manufacture a relation at `k = w+1`**. So the
  missing input is **(WE), a node count**, not an energy or a height. C12's audit reached the same place from the other side:
  *the wall is degree, not size.*

> **Both halves now ask how many nodes carry a relation.** That is the first time the two sides of the programme have produced
> the same *shape* of question.

## 3. Verified families for (Loc), and why they matter

(Loc) — *a flat of codimension `c` holding more than `(1−δ)\binom{ν−c}{m−c}` split locators is `H_{Y_0}` up to a bounded
correction* — has its **direct half proved** (G2.2) and its `c = 1` case proved (§247.11), with a narrow window
`δ_0 = (ν−m)/(m(ν−1))`. Families checked and found **not** to be counterexamples: the **half-cosets** (§246.4), the **moment
flat** at `c = 2` (§248.2, free from `halasz_w2_proof.md`), and NS1002 §28's parity family. Each was a candidate; none survived
as an obstruction.

## 4. Two errors of mine this round, both caught by the gate

- **§245.4** was stated pointwise; it is false, and the refutation is the minimal-filter lemma. Retracted in place at §246.
- **`experiments/ns1010_deconv_law.py`** first allowed a window past `\deg(AΛ)`, counting "the polynomial ended" as a gap. The
  artefact inflated the refutation count *and* was silently absent from the competing law, so the two were not being tested on
  the same data. Fixed (`\deg A = q` exactly, window strictly interior), re-run, and the refutation survives: **315/635** at
  `n = 8`, **6302/81920** at `n = 16`, both primes. The excess form has **zero** violations, of which the informative part is
  that **154 of 175 equality cases at `n = 8` have an aperiodic `T`**. *A falsification needs one clean instance; a
  non-falsification over `n ≤ 16` is weak evidence. The sections say so.*

## 5. Next moves

1. `[X]` *Retired by §252: in characteristic `0` the classification is complete and equals Theorem O; the open items it leaves are* **(Mult-2)'s tangent case**, **the gating of G19's descent**, *and* **term (C) with a `Θ(n'^3)` locus set** *(§252 items 3, 7, 9).* — *original text:* **(Inv) over `ℚ`** — the twelve-term conductor-free matching of G18.5, residue §232's 165 pairings. By §251 it now carries the
   general-line half in characteristic `0`, so it is the single highest-value open item on the safety side.
2. **(WE)** — *no non-trivial weighted relation on more than `w` distinct nodes* (§250 item 6). The arithmetic half, and a
   node-count hypothesis of the same shape as three the programme already owns (§205.3, §212.4, `E_k`).
3. **The shifted window** (§249 item 7) — Newton with remainder, plus the loss of §65(ii)'s exact-valuation clause off the anchor.
4. **`k ≥ 3` and `d ≥ 3`** (§251 item 8) — where `σ_A` stops being an involution and the exemption is expected to become
   "some subproduct of the nodes lies on `Ω`".
5. `[X]` *(E3)'s constant is done: `8 − 16/ν`, and there is no sign — `λ(−y) = 1/λ(y)` (§252 item 6).* **Cheap checks owed:** (E3)'s constant `7.875` computed from the sign in `λ(−y) = −1/λ(y)`; ORTH §168's ruler corollary —
   name its input and window, or drop the "second route" claim at §249 item 6.
6. **(Comb-q)** — without it the excess law says nothing about certificates. *(§249 answered the other half of (Deconv″): the
   anchored case is proved, so "strengthen §28(a) into a structure theorem" is now done at the anchor and open only off it.)*
7. Standing: the Fitting-gap upper bound (G21.3); the `e^* = 2` half through the window (G17.4); NS1001 §15(b)'s tag, now
   load-bearing on the fibre route; the (Inv) residue; the (★′) cross-check when the run completes.

## 6. Agents and machinery

Six standing agents, reused via `SendMessage`, never respawned; each writes only to its lane file and never commits. The **gate**
(scout's fold test twice → reviewer → commit) is in `notes/lanes/README.md`; it blocked three of this round's four drafts and was
right each time. `[X 2026-09-20, latest]` *§253: the sheet-parity descent behind (Transfer) is invalid over `𝔽_r` (one congruence, not two), yet (Transfer)/(Inv′) are `[P]` in the single-polygon setting under `r^{4/ν} > 144` (instantiation `249.74`); the two-polygon residue is **(C-res′)**; §236 has FOUR proved steps; the 31 citations of the never-inserted §228–§230, §232 are classified (16 repointable, 6 `[C]`, 9 `[X]`) and the four drafts are preserved under `notes/lanes/drafts/` with a do-not-cite banner. Gate queue: §240.1–2, §236 rewritten, §233.3, §234, §238.3, §241.2(b). Unreviewed lane entries: A26 (tower-filter classification of the `n = 32` census), C22.* `[X 2026-09-20, later]` *Round 14 (fresh first-family lanes): the gate retracted parts of §241/§251 (→ §252), refused A25 — its conjectures (PA1)/(SST) are refuted by 34,042 exact sets at `n = 32`, 33,272 of them with no known mechanism — and left C22 ((WE) → (WE-count), Prony count) unreviewed. A second family of five standby lanes (S, R2, G2, A2, C2) exists for when a first-family lane runs out of context.* Harnesses: `experiments/ns1007_match_inv.py`, `ns1008_relation_count.py`, `ns1009_pairfree_branch.py`,
**`ns1010_deconv_law.py`** (new). The **(★′) enumeration** runs in `notes/o026_scripts/star/` (resume with `star_run.sh`).

`[S]` **A retrieval failure worth recording.** *"Halász"* occurred **zero** times in the orthocentre note and in every lane file,
while the corpus has held a proved, Lean-checked anticoncentration theorem since July (`notes/halasz_w2_proof.md`, with
`lit_sweep10/11`, `delta_N_vs_sweeps_10_11.md`, `lens_ag_combinatorial.md`). Those files sit at `1.3–1.5%` coverage and the
`PRIZE_PROOF_ROUND*` / `SESSION_SYNTHESIS_*` / `SYSTEMATIZATION_*` class was never indexed at all. Both are now in the scout's
search order. **Check the corpus before claiming novelty — including the corpus's own unfashionable corners.**
