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

What is missing is therefore neither a better gate nor a higher moment, but **one named input at two levels**: *diagonal-exactness
of a multiplicative energy*. At the **plain** step it is **false** — the multiplicative energy of `T ⊂ μ_ν` is maximal on
subgroups, exactly the coset-like sets (Loc) must exempt — so it can only be stated with that exemption; at the **Möbius** step
`λ(y) = (u_1−y)/(u_2−y)` it is O026 §171's signed relation counts `R_k^±`, `[M]` measured and heavy precisely at the antipodal
and polygon–label points. **That input *is* "an energy bound for atoms `v_x = u_x + γw_x` chosen by the line" in the other
vocabulary.** *(NS1003 §40(a) supplies the moment`↔`energy **dictionary** multiplicatively and a Cauchy–Schwarz lower bound — not
the exactness step 3 consumes; R11 corrected an earlier draft that claimed otherwise.)*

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

1. **Diagonal-exactness of a multiplicative energy, stated with the subgroup exemption** — the single most valuable open input on
   the safety side, and the same question in both vocabularies: §171's `R_k^±` for the Möbius step (Lane G; this alone closes
   (Loc) at `c = 1` with a group-size gap, hence G10.3) and an energy bound for line-chosen atoms (Lane C).
3. **(Comb-q)** — without it the excess law says nothing about certificates.
4. **Strengthen NS1002 §28(a)** from a parity consequence into a structure theorem — that is the inverse theorem for *symmetry*
   that (Deconv″) actually needs, and its base case is already proved.
5. Standing: the Fitting-gap upper bound (G21.3); the `e^* = 2` half through the window (G17.4); NS1001 §15(b)'s tag, now
   load-bearing on the fibre route; the (Inv) residue; the (★′) cross-check when the run completes.

## 6. Agents and machinery

Six standing agents, reused via `SendMessage`, never respawned; each writes only to its lane file and never commits. The **gate**
(scout's fold test twice → reviewer → commit) is in `notes/lanes/README.md`; it blocked three of this round's four drafts and was
right each time. Harnesses: `experiments/ns1007_match_inv.py`, `ns1008_relation_count.py`, `ns1009_pairfree_branch.py`,
**`ns1010_deconv_law.py`** (new). The **(★′) enumeration** runs in `notes/o026_scripts/star/` (resume with `star_run.sh`).

`[S]` **A retrieval failure worth recording.** *"Halász"* occurred **zero** times in the orthocentre note and in every lane file,
while the corpus has held a proved, Lean-checked anticoncentration theorem since July (`notes/halasz_w2_proof.md`, with
`lit_sweep10/11`, `delta_N_vs_sweeps_10_11.md`, `lens_ag_combinatorial.md`). Those files sit at `1.3–1.5%` coverage and the
`PRIZE_PROOF_ROUND*` / `SESSION_SYNTHESIS_*` / `SYSTEMATIZATION_*` class was never indexed at all. Both are now in the scout's
search order. **Check the corpus before claiming novelty — including the corpus's own unfashionable corners.**
