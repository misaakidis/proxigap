# Lanes (2026-09-20) — coordinated sub-investigations toward the prize proof

One file per lane; each lane agent writes **only** to its own file, never commits, never pushes, runs no experiments.
The orchestrating session integrates results into `notes/THE_ORTHOCENTRE_THEOREM_20260918.md` and
`notes/THE_PROOF_CHAIN_20260920.md` and makes the commits. **The prize is not proved.**

| lane | file | owns |
|---|---|---|
| G — geometry / topology | `LANE_G_GEOMETRY.md` | general lines: the monodromy of the fold, (D′)/(Sym), the linear half (L) with holes |
| A — abelian / algebraic / roots-of-unity census | `LANE_A_ALGEBRA.md` | comb lines: carriers with roots at `a = M_h+1`, cores, (Rank₂), (Rank-core), Step B census |
| C — lattice / curve arithmetic over `𝔽_r` | `LANE_C_ARITHMETIC.md` | (K), (K-a), (★′), transfer of the `⟨any⟩` theorems |
| I — information / coding theory | `LANE_I_CODING.md` | the coding-theory frame (§211–§213): dictionary, literature, Step B on short interleaved codes, the twisted metric |
| O — orchestration; frequency / matrix / polar route | orthocentre note §205– | the certificate matrix, spread / real form / equality, integration |
| S — scout | `LANE_S_SCOUT.md` | "is this already banked?" — the **fold test, twice** (through the fold; at the archimedean place), on demand |
| R — reviewer | `LANE_R_REVIEW.md` | adversarial review of every draft **before** it is committed: proofs, tags, attribution, consistency |

Common rules: symbolic only; no enumeration of families; corpus first (`PRIZE_GRAPH.md`, `notes/PRIZE_PROOF_O026_20260902.md`,
`notes/PRIZE_PROOF_NS1001_20260906.md`, the orthocentre note, the `proxigap-corpus` MCP); tags `[P] [T] [M] [C] [D] [X]` and field tags
`⟨any⟩ ⟨0⟩ ⟨r⟩` on every statement; nothing deleted, retractions marked `[X]`; no model identifier in any file; never push; every
report says the prize is not proved. The user's further rules: reuse the same lane agents (do not respawn for related work);
after a round of tasks, **ask the lanes for insight and directions before assigning new tasks**; literature only on request.

## Round log

**Round 1 (tasks) — all three reported.** Files: G1–G11, A0–A8, C1–C7.
- *G:* counting lemmas for split locators (G2, any field; G2.2 re-checked by O); global rank-one lemma: more than `1.512\,C_1`
  clique-union certificates force carrier `×` envelope (G3); rank-one at a hole (G4, G5); the clique layer of **every** line is
  `≤ 2.03\,C_1`, so layer 1 is never the budget threat; holonomy `=` carry cocycle (G8); precision on chain T3(c) (the index-0
  block is not discardable at rung `M+1`, G7) — *not yet marked in the chain note*.
- *A:* hole lemma A1, window lemma A2 (carriers with roots, aligned and unaligned), survival table A4 (Theorem C survives and
  sharpens; the spread inequality is `⟨any⟩` only for carrier residues `e_0 ∈ \{0, M−1\}`, else `⟨0⟩` by a punctured-window lemma —
  *not yet verified by O, not yet marked at §205.3*), anti-periodicity A7.2, and the **census correction A5.3** (integrated:
  known lower bound `2.74\,C_1`, commit `35a0b98f`).
- *C:* lifting lemmas (transverse configurations lift; a non-alias base or core over `𝔽_r` is a characteristic-0 one), the
  inventory table of field tags, (K) on comb lines `⟸` (Rank-core)`⟨0⟩` + (IB″) + (NA); corrections integrated: M2 is `⟨any⟩`,
  §206.4's `e ≤ 8` needs `M_1 ≥ 128` (commit `04d39763`).

**Round 1b (insight, no tasks) — all three answered.** Sections C8, G12, A9.
- Convergent: the **error side is primary** (the core is the support of the error; padding never changes it); if `a^* = 8193` is
  wrong it is wrong through the **constant of Step B** in characteristic 0, not on the `r`-side; (K) is a *good-reduction
  hypothesis on the prime* (GR_r), a different kind of statement from (F) — a final theorem over `𝔽_r` conditional on it is the
  realistic end state (C, G agree).
- G: the danger is one level down (forced twists on the `2n'`-gon, `≈ 0.12\,C_1` each); would prove a **link dichotomy** rather
  than stability thresholds; three ranks `ρ_L, μ, k`; a third displacement axis ("rank one off a few cliques").
- A: (Rank₂) is `2`-adic in mechanism (induction on precision), Kronecker has nothing to act on; expected true maximum of
  Step B `4–5\,C_1`; confidence that `8193` is safe `≈ 75\%` in characteristic 0.
- **Audit flag (A9.3, open):** O026 §164(a)'s "`π`-pencil second at `0.94`" looks like its layer 2 alone; if it sits on top of that
  line's own main family the `π`-pencil is the known extremal line (`≈ 4\,C_1`, margin `≈ 3.3×`). To be checked before the chain
  note quotes a lower bound again.
- Settled since by O: "`μ = k` on cores" (G's expectation, A's question) is **false** — note §212: counterexamples `(63,1)`, `(2,4)`;
  true: same depth, `μ ≤ p−e`, `k ≤ e`, `μ + k ≤ p`, `μ = k = 2` exactly at depth one.

**Round 2 (2026-09-20): six standing agents** — one per lane plus the scout and the reviewer, spawned on the user's instruction and **to be reused via SendMessage, never respawned** (ids in the session scratchpad `lane_agents.txt`). Each lane file is that agent's memory; the first round of the new agents is verification and bookkeeping, not new derivations. The round-1 agents (G, A, C) are superseded.

**Round 1b addendum (questions from the coding-theory frame) — prepared, NOT dispatched.** Questions in `LANE_I_CODING.md` I4. The message to
Lane A was sent and then stopped by the user before any work; nothing was sent to G or C. **Do not restart the lane agents
without the user's say-so.**

## The gate (standing, from the approved plan of 2026-09-20)

Draft → **S** (fold test twice: through the fold — row space, blocks, conductor `h`; and at the archimedean
place — NS1003 §32/§47/§48/§49) → **R** (proofs, tags, attribution, consistency) → commit only on a `commit`
verdict. Bookkeeping commits do not need the gate. Two cheapenings R proposed and the orchestrator adopted:
- **Header contract.** Every item of a draft opens with its tags `[·] ⟨·⟩` and, for anything `[P]`, one line
  `fold: → X; place: → Y` naming the corpus object it becomes, or `not found, swept N`.
- **The scout's verdict travels with the draft**, so R verifies the attribution instead of reconstructing it.
- **Send a draft whole**, never in pieces: the cross-section consistency checks are where three of R's twelve
  findings came from.
- R2 (in `LANE_R_REVIEW.md`) holds the standing gaps for the scout; the concordance must index **the lane
  files** too — three of the four re-derivations caught so far were banked one lane over, not one note over.

**Parametric discipline (user, 2026-09-20).** Every statement in `(n, N, a, M, e, k, p, B)`; the prize
constants appear only in a final instantiation section. R flags any prize number inside a statement.

## Round 2 results (2026-09-20) — the gate paid for itself

Of the statements checked: **three corrections, two attributions, one wrong constant**, and one doubted step
confirmed. All are carried by orthocentre note §225.
- **A — the census moves the critical path.** O026 §164(a)'s "`0.94`" is the `π`-pencil's *layer 2 alone*, on
  top of its own free base layer, so the known lower bound for Step B is **`≈ 3.97 C_1`**, not `2.74 C_1`;
  margin `3.35×` (**1.74 bits**), room `9.31 C_1`. **Step B, not (Rank-core), is now the critical path.**
  Also: §224.4's "five unordered relations" is **three**, and `p_a ≤ 1` needs **primitive**.
- **G — R^rel verified with one error**: the numerator has degree `≤ 2m−1`; the right object is `x·Δ` with
  `\deg_xΔ ≤ 2m−2` (as §206.3 writes). Threshold `p ≥ 2k` stands; add `char F ∤ M`, name Artin (not Lüroth),
  and note that R^rel never uses the polygon — it applies to virtual cliques.
- **R — twelve findings on §221/§224**, three blocking; the Smith/Fitting step is valid over a chain ring.
- **S — concordance opened**; §224.2's energy is NS1003 §49(d) verbatim, §221.2's carry cocycle is in G8.
- **C — field-tag audit**; `⟨2⟩` is not a tag, §224.1 is `⟨any⟩` and formal, hence vacuous over `𝔽_r`.
- **I — new names**: Wei's generalized-Hamming-weight hierarchy for `μ ≤ p−e`, `k ≤ e`; codes over finite chain
  rings for §221; folding `=` effective Lüroth for R^rel. And a negative: Step B on short codes is a
  **constant-weight count, not a decoding radius**, so no classical list-size bound binds.

Round 3 tasks issued: A → Step B mechanisms and their superposition (the exclusivity theorem); G → the
domination lemma (D′₂-dom); C → the `V = ∞` stratum of (GR_r); I → the partial-burst metric, with a literature
pass now authorised; S and R on demand.

**Rounds 9–11 (2026-09-20, deconvolution and the central-limit steer).** Note §246–§248; lane entries
A21–A23, C18–C20, G23–G25, I14–I16, S12–S15, R8–R9.
- **The round's result is a retraction and a relocation.** §245.4's pointwise (Deconv) is `[X]`: the gap alone
  forces nothing (Lane I's vacuity lemma, sharpened by R8/R9 into the **minimal-filter lemma** — a filter of
  degree exactly `a` exists for *every* split locator). Padé uniqueness needs `2t ≤ n−N`; the corpus had
  banked the same negative in 2026-08 as *"VACUOUS past UD"*. **Every classical tool dies exactly at the
  unique-decoding radius, which is where the census begins.**
- **One object, three names** (I14, G23): kernel scroll `=` key-equation solution module `=` Kronecker kernel
  of the syndrome pencil; (Q) `=` "the split points of the scroll are the periodic ones".
- **The half-coset family is not a counterexample** to any correct form — sub-extremal for incidence (G24),
  sharp for the fibre theorem (C19), the descent's fixed point (A22). Three different statements, not one.
- **The descent** (A22, I15): NS1002 §27 made into a machine; restriction of scalars along `F[w] ⊂ F[z]`; the
  rank doubles and `Σε_i` (the **McMillan degree**) is conserved; splitness descends as a norm whose fibre is
  the **sheet group**; `t/(n−N)` is a descent invariant. Machine `⟨any⟩`, base `⟨0⟩` (C19).
- **The law's variable is the excess** `e = L−q`, a Toeplitz rank deficiency `=` a Padé block (I16); A22(d) is
  `[X]`, refuted symbolically and by `experiments/ns1010_deconv_law.py` (R9 found and I fixed a window
  artefact in it). The corrected form is NS1002 §27(c) under `L \mapsto e`, and **(Comb-q)** is the named
  obligation without which it says nothing about certificates.
- **The central-limit steer** (user): the Littlewood–Offord signs **are** the sheet variables; the mass gate
  and the Halász sum are one moment method at two dual groups (C20); `w = c`, `d` a separate axis (G25);
  `halasz_w2_proof.md` gives a **free** second verified family for (Loc); the break is Halász's step 3, i.e.
  §171's `R_k^±` for a **Möbius** step. **Zero prior citations** of the July cluster — a retrieval failure now
  fixed in the scout's index (S14).
- **The obstruction, one sentence, two vocabularies:** *line-dependent coefficients have no height, so the
  gate cannot weigh them, and no energy bound, so Halász cannot average them.* `[X]` **Superseded the same day
  by rounds 12–13** — neither half was an energy question.

**Rounds 12–13 (2026-09-20, the node-count turn).** Note §249–§251; lane entries A24, C21, G26, I17, S16, R12.
- **§249 `[P]`:** half-turn symmetry of the subset-sum distribution on a window anchored at `j = 1` forces
  **exact `μ_M`-periodicity with `M ≥ e+1`, defect `0`** (NS1002 §28(a) → field-free Newton transport →
  NS1003 §65(ii)'s sharp clause). **The anchor is needed twice** — by transport, and again by §65(ii). The
  shift is the whole remaining difficulty, and the shift is what a filter buys.
- **§250 `[X]`/`[P]`:** the record **is** the Fourier coefficient, so at exact vanishing the inverse theorem is
  trivial; the shell grading supplies the missing mechanism behind "MacWilliams-blindness"; (E-inv) is false;
  and **the weights absorb for free on `k ≤ w` nodes and manufacture a relation at `w+1`, so the missing input
  is a node count** — retracting §248 item 7 the same day it was committed.
- **§251 `[P]`:** `R_2 = 2ν²−ν ⟺` no Möbius involution has three incidences `⟺` **(Inv)**. The exemption is
  three cases, which predict two rows of O026 §171 and account for the third. **Over `𝔽_r`, given (Inv),
  (Loc-1 sharp) `=` G10.3 closes at `d = 2`.**
- **Both halves now ask a node-count question** — the first time the two sides produced the same shape.
- **Retracted before banking:** "this programme advances on exact identities, not on bounds". R12 showed it is
  survivorship — G2.1/G2.2 are inequalities and carry §226, §246, §251 — and that acting on it would steer the
  next round away from the programme's most productive tool. *The narrow claim survives: the **gate and Halász**
  have never closed anything by themselves, twice diagnosed as degree rather than size.*

## Taking over (for the next orchestrating agent)

- Read in this order: **`notes/HANDOFF_20260920_LANES.md`** (the current handoff); `notes/HANDOFF_20260920_CHAIN.md`; `notes/THE_PROOF_CHAIN_20260920.md`; orthocentre note §205–§213
  (the certificate matrix, rank `k`, padding/cores, (Q), the two-ended induction, the zero product, interleaved decoding,
  `μ ≠ k`, the coding frame); then the four lane files (state blocks first).
- Lane agents are processes of the session that spawned them and do not survive it. To resume a lane in a new session, start
  one agent per lane with: the problem statement of `HANDOFF_20260920_CHAIN.md` §0–§2, the lane's row of the table above, its
  lane file (state block `+` open statements) as its memory, and the common rules. Do not start more than one agent per lane.
- Pending integrations by the orchestrator: G7 precision on chain T3(c); A4.3 precision at §205.3 (after verification); the
  `π`-pencil audit; a refresh of `notes/fig_proof_chain.svg` (two axes: depth `×` rung; two arrows; (Q_M); (GR_r)); handoff and
  memory at the next checkpoint only.
