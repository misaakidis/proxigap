# Current state and next action (handoff)

*Snapshot of the Proximity Prize campaign at its live frontier, written after O026 §§77–124.
Read `LANDING.md` for the problem as the field states it, `PRIZE_GRAPH.md` for the scoreboard,
`notes/PRIZE_PROOF_O026_20260902.md` for the round's numbered results (every claim tagged
`[P]`/`[T]`/`[M]`/`[C]`/`[X]`, every section ending with a status line), and
`THE_BOOLEAN_CHART.md` §16 for one bullet per result. 2026-09-06.*

## The whole thing in six lines

1. **The prize** (`LANDING.md` §1.1): for `RS[𝔽, μ_n, k]` on a smooth domain, rate `ρ ∈ {½, ¼, ⅛, 1/16}`,
   `ε* = 2^{−128}`, determine the largest `δ*` with `ε_mca ≤ ε*` **and** prove `ε_mca > ε*` above it. Two-sided; exact.
2. **Safety(3) is proved over `ℤ`** for every prime power (O026 §§79, 86; `THE_GEOMETRIC_PROOF.md`,
   `THE_BAND_THEOREM.md`): a fold-injective set never has a silent triple record. Three places, five steps. O1 is closed.
3. **The answer point moved one bracket** (O026 §115): the two-term line `x^{k+M} − x^{n−M}`, `x^k` is pierced by every
   `μ_M`-periodic set with one sign condition, census `3^{n/2M}/(n/M)`; at the menu it attacks rung 8192, so
   **`a* = 2^{s*}+1 = 8193`, `δ* = 0.49219`** at rate ½, not THE_PROOF §9's `4097`. Exact over `ℤ[ζ]` (§116 Galois shells).
4. **The periodic side of O2 is closed** (§116): the lines pierced by every `μ_M`-periodic set form a `(2M+1−a)`-dimensional
   space, empty beyond rung `2M`, with the two-term line the only census-bearing direction. No line of any shape moves the bracket
   on periodic sets. Ground truth for **every** line at conductor 16 over `𝔽_97`, `𝔽_113`, rates ½ and ¼ (§118): the periodic
   family is extremal, the residue `≤ 3`.
5. **What remains of the safety half** is one conjecture over `ℤ[ζ]` plus two residues mod `p`: **(O2ℤ)** the gap theorem for
   augmented multisets (§117(d)), reduced for coordinate lines to (L1) classify sets with one silent record and (L2) count them by
   `N^{O(1)}3^{N/4}` (§119); **(O2𝔭)** the per-line residue; **(O3)** cleanness of `(p, ζ_256 − g)`, one computation of cost
   `≈ 2^{84}` (§108). The attack half at the corrected point is `[P mod ★]`, ★ = distinctness at the same prime ideal.
6. **Pencils (§123).** The prize quantifies over pairs; §§109–122 treated second word `x^k` only. Free-row pencils realize every
   pierced set as a distinct bad `γ` (census = family size `C(N, r)`, fibre one). At the menu: rungs `4097…8191` attacked by `≈ 2^{254}`,
   rung `8192` by `2^{195}`, rung `8193` has census `C(128,62) ≈ 2^{124.2}`. **The answer point `8193` stands with 3.8 bits of margin,
   not 33; the safety proof must be exact and fibre-free** (the corpus's own accounting, `keystone_must_be_exact`).
7. **Kummer and the first pencil theorem (§124).** A silent window avoids the binary submasks of `t`: at rung `2^s+1`, rate ½, only the
   coordinate lines `x^{k+m}` with `m ≡ 0 \pmod{2^{s+1}}` are pierced (31 lines at the menu). The free-row pencil `⟨(1+X), X^2(1+X)⟩` is
   pierced *exactly* by its class (`5005` sets at `(32,16,3)`, census `2059 = \#\{e_1(Y)\}`, fibre `2.4`): (SPLIT‴) proved for `M = 2`, rung 3.
   The complete census of silence at conductor 32 (`1{,}099{,}351` sets): `99.0\%` of windows `≥ 2` are §120(c)'s block structure; the
   full-like terminal family (`|Y| = 16`, `e_8 = 0`) has `196{,}234` sets and `163{,}425` certificates, above `2^{N/2}`.
8. **The prize is not proved.** Every document says so in its last line; a later statement wins.

## The live frontier: O2ℤ, the gap theorem

The mechanism is settled and verified from the horizon (conductors 16–64): a line is a weight on the circle; a set pierces it
when the weighted configuration on the agreement set is silent at frequencies `1..a−1`; silence at a 2-power conductor is a
vanishing sum of roots of unity, hence antipodal pairing (Lam–Leung); for periodic sets the window halves at the base (§111,
§119(b)); the terminal object is a single silent record whose solutions are "periodic part + mirror defects" (§119(c)); the census
of every line is governed by the size of that terminal family, which is the staircase `3^{N/4}` up to a polynomial (§119(d)).

### NEXT ACTION (the sharp checkpoint)
**Work (SPLIT) symbolically (O026 §121).** Piercing is the recurrence `Σ_u v_u s_{m−u} = 0` of the locator `V_T` on the line's sequence at
`a−1` positions; the annihilators form a two-generated module `{A u_1 + B u_2}` (Hankel kernel; the window `t+a−1 < 2t` is why it is not an
ideal); the census is the number of completely split members, counted by the predicted `x^k` slot. Target: **(S1) structure from
abundance** — more split members than the budget forces a periodic part on all but a negligible census (Galois closure of the pierced
family for rational `u_1, u_2`; the vanishing-sum principle on the coefficients of `V_T − V_{T'} ∈ Ann_{<t}`; the power-sum criterion:
`V` splits over `μ_n` iff its Newton sequence is the DFT of a 0/1 vector) — then **decimate the recurrence** (§121(e): filter by the defect
locator, decimate mod `M`, each decimated sequence annihilated by the base locator; a descent on lines with no product-gap
obstruction) down to **(S2) the terminal price** at rung `≤ 2` (the binomial classes of §120(b)). **Sharpened (§122):** the pair `(u_1,u_2)` is the apolar ideal of the line's binary form; two pierced sets with distinct certificates
have `|T ∩ T'| ≤ t − a` (the bracket `a ≤ 2M` is this distance bound on the periodic family); the energy-defect theorem gives
antipodal symmetry up to `O(√t)` points from a silent low record, so lines with a low-record coefficient descend; **the blind spot is the
unit rows** — relations between records through roots of unity, which no place sees quantitatively. (S1) is now: *abundance carries a
unit relation*. Build the unit-relation calculus over `ℤ[ζ]`: the syzygies of the records under rotation, reflection and duality (proved
directions: shell theorem, mirror theorem), and the inverse statement that a unit relation forces the symmetry up to a free defect.
Symbolic derivations only; no experiments or counts (instruction of 2026-09-06).

Do **not** re-derive: Kummer pinning and the rung-3 pencil theorem (§124), the row algebra (§115(b)), the periodic-line classification (§116(a)), the shell theorem (§116(b)), the
augmentation principle (§116(e)), the duality collapse (§117(a)), the mirror theorem (§120(b)), the recurrence form and the
decimation of the recurrence (§121(a), (e)) — all `[P]`.
On the residue: a BKZ run is a search, not a certificate (§120(a)); do not launch the `2^{68}`–`2^{84}` enumeration.

## What is proved and harnessed (do not redo)

| result | where | harness |
|---|---|---|
| ℤ-safety(3), every prime power | O026 §§79, 86; `THE_GEOMETRIC_PROOF.md` | `experiments/o026ce_geometric_proof.py` |
| unit criterion, rigidity of 12, alignment `[M]` | §§97–98 | `o026cg_alignment.py`, `o026ch_unit_criterion.py` |
| TIV count in the dense regime; sparse-regime audit; ideal-lattice form | §§101–104 | `o026ck`–`o026cn` |
| one bracket up certified by Minkowski; per-prime residues | §§106–107 | `o026cp`, `o026cq` |
| O2 in closed form; fold → conic; integral/modular dichotomy; trace of a unit; Barker | §§109–114 | `o026cs`–`o026cx` |
| two-term lines, answer point `a* = 8193` | §115 | `o026cy_two_term.py` |
| periodic side of O2 closed; Galois shells; ground truth `(16,8,4)/𝔽_17` | §116 | `o026cz_periodic_lines.py`, `o026cz_ground_truth16.py`, `o026cz_ternary32.py` |
| reciprocal lines; silent middle record; gap theorem stated | §117 | `o026da_reciprocal.py` |
| ground truth, every line, `𝔽_97`/`𝔽_113`, rates ½ and ¼ | §118 | `o026db_ground_truth_pairs.py` |
| the descent; terminal family at `N = 16, 32` | §119 | `o026dc_descent.py` |
| lattice cost reconciled; terminal family at `N = 64`; mirror theorem; decimation | §120 | `o026dd_terminal64.py` |
| the annihilator module; (SPLIT); decimation of the recurrence | §121 | none (symbolic, by instruction) |
| apolarity; distance `⟹` bracket; energy-defect theorem; the unit rows | §122 | none (symbolic, by instruction) |
| the pencils: Bezoutian form, free-row pencils, fibre-free census, 3.8-bit margin | §123 | none (symbolic, by instruction) |

Lean (`Proxigap/`): the reduction MCA ⇒ list kernel, interior/Newton majorization, the `R_2 = 2s²−s` energy — std axioms,
0 sorry. Root `Proxigap.lean` is shared; do not commit it without sync.

## Corrected / do-not-repeat

- THE_PROOF §9 / CHAIN_PAPER Theorem B / PRIZE_GRAPH §1 answer point `a* = 2^{s*−1}+1` — **one bracket too optimistic** (§115).
- "Two-term lines do not beat the coordinate line" (§109/§112) — true only at conductor 16, `[X]` as a statement (§115(c)).
- "The coordinate line is not extremal at ρ = ½" (§110(b)) — a modular accident at `p = 97`, retracted (§112).
- "No pair-free set is flat" (§97) — false at `n = 2, 3, 7` (Barker), retracted; the sporadics are Barker sequences (§114).
- The naive 2-gap lemma "`e_u = e_{u+1} = 0 ⟹ μ_2`-periodic" — false with defects (§119(a)); the gap theorem is about census.
- §119's (L2) bound `N^{O(1)}3^{N/4}` on the terminal family — **false** at `N = 64` (§120(b)); the family is binomial, `2^{0.52N}`.
- "One BKZ run decides the residue" (corpus) — a search guarantee, not a certificate; BKZ-40 does not even reach the Gaussian heuristic in dimension 128 (§120(a)).
- Every margin computed on `x^k` lines (§§119–122: "33 bits", "`2^{67}` vs `2^{128}`") — **`[X]`**: pencils leave 3.8 bits (§123). The ground truths of §116(c), §118 tested `x^k` lines only.
- The certified enumeration for O3 at BLS12-381 `r` costs `≈ 2^{84}` nodes on a BKZ-40 basis — do not launch it (§108 addendum).
- No sup-norm Fourier bound certifies TIV-freeness in the prize's sparse regime (§103); the 3-adic unit laws were retracted
  at larger conductors (§§71–74).

## Scope discipline

The Johnson bound is proved, so deployed FRI/STIR soundness is not at stake; the open core is the above-Johnson-to-capacity
frontier at the exact answer point. Work symbolically first; measure only what has no closed form; run every census from the
horizon (the smallest conductor where the phenomenon is visible) before stating a closed form. Every new result: a numbered
section before `## AUDIT` in the round note, an audit row, a chart bullet, a passing harness in `experiments/`, then commit and
push (`AGENTS.md`). Retractions stay in the text with `[X]`; nothing is deleted.

## Reading order

`LANDING.md` → `PRIZE_GRAPH.md` (§1 answer point, §1½ the safety proof, §2 the graph) → `THE_GEOMETRIC_PROOF.md` →
`THE_BAND_THEOREM.md` → `notes/PRIZE_PROOF_O026_20260902.md` §§109, 115–119 → `THE_GENERAL_CHAIN.md` (the ledger) →
`THE_BOOLEAN_CHART.md` §16. Older tracks (`cover_note.md`, the monodromy execution, `SAFETY_2ADIC.md`) are superseded where
they conflict; a later statement wins.
