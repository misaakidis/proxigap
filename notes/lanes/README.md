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
