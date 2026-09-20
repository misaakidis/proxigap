**→ Superseded for everything after §224 by `notes/HANDOFF_20260920_RANKCORE.md` (start there).**

# HANDOFF — 2026-09-20, third part (orthocentre note §205–§215, the lanes, and the counting run)

*Supersedes `notes/HANDOFF_20260920_CHAIN.md` for everything after §204 (that file still indexes §183–§204 and the working
rules; read it second). Everything is committed locally (last commit `249089df` + this file); **nothing is pushed**. Tags as in
`AGENTS.md`: `[P]` proved, `[T]` computed exactly (harness named), `[M]` measured, `[C]` conjecture, `[D]` derived reading, `[X]`
retracted — nothing is deleted, a later statement wins. Field tags `⟨any⟩ ⟨0⟩ ⟨r⟩` on every statement.*

**The prize is not proved.** Open: **(Q)** (one octave at a time: (Q_M)) with its two halves **(Rank-core)** and **(D′)**, **Step B**
(the constant), **(K)** (now read as a good-reduction hypothesis (GR_r)), **(★′)** (a computation — **running**, see §4).

## 0. Read these first, in this order

1. `notes/THE_PROOF_CHAIN_20260920.md` + `notes/fig_proof_chain.svg` — the chain (three pages). *The figure predates §205–§215;
   see §6 for what it lacks.*
2. `notes/THE_ORTHOCENTRE_THEOREM_20260918.md` **§207–§210** (the fundamental question (Q), the structural intuition, the
   two-ended induction, the chain as one zero product), then **§205–§206** (certificate matrix, rank, padding/cores),
   **§211–§213** (interleaved decoding, `μ ≠ k`, the coding frame), **§214** (the counting), **§215** (beyond RS).
3. `notes/lanes/README.md` (lane map, round log, taking-over rules), then the four lane files — state blocks first.
4. `notes/o026_scripts/star/README.md` — the operating manual of the counting run.
5. Corpus anchors unchanged (`HANDOFF_20260920_CHAIN.md` §0.3), plus O026 §137–§138, §144, §150 (block matrix, self-pierced
   twists, (A1′)), §151(c), §164–§171 — heavily overlapping with §205–§212; check them before claiming novelty.

## 1. Working rules (the user's)

As in `HANDOFF_20260920_CHAIN.md` §1, plus, from this part of the session:
- **Lane agents:** reuse, never respawn for related work; after a round of tasks **ask the lanes for insight and directions
  before assigning new tasks**; the user stopped round 2 and said **"DONT RESTART AGENTS"** — do not start or message lane
  agents without the user's explicit say-so. (Lane agents do not survive the session that spawned them; see lanes README.)
- **Experiments only when asked.** The user asked for one: the (★′) count (§4). The three toy games of §215.3 are *offers*, not tasks.
- Literature only on request; everything in §211, §213, §215 and Lane I's I6 is **quoted from memory, unverified**.
- Handoff and memory only at checkpoints (this is one); one note section + one local commit per round; never push; every
  answer says the prize is not proved; no model identifier inside notes, figures or harnesses.

## 2. What is new since §204 (all `[P]` unless marked; section in brackets)

| where | statement |
|---|---|
| §205 | **certificate as an `n'×M` matrix** `𝐑_T` (rows = cliques, columns = polyphase components); periodic `⟺` rank one; geometric-series (CRT) form `V_T = Σ_yε_y(X^M)R_y(X)`; rows are the polar parts of `1/V_J`; **spread inequality** (any `k` cliques carry `≤ (k−1)M` points of a rank-`k` base; `p ≥ ke/(k−1)`); real form by the mirror, oscillation bound; **Theorem E** (rank-two base on `2e` cliques is a half-coset union). *Locator convention: `Λ_T`, i.e. the locator of `T^{-1}` (precision on §204).* |
| §206 | pull-back of every base to a **primitive** one `⟨any⟩`; real form in every rank (a trigonometric curve and a moving slab); **Theorem E_k `⟨any⟩`** (equality `p = ke/(k−1)` ⟹ clique minus one coset of `μ_{M/k}`; a rotation count replaces R⁺, so Theorem E holds over `𝔽_r`); rank-two pair count; **padding**: a base of rank `≥ 3` can contain `M/2` arbitrary points (a half-coset core one half-octave higher) — `[X]` on (Rank) as stated in §205; **cores**; `Bad(a) = ⋃_{a'≥a}Bad^{core}(a')`; **(Rank-core)** `[C]` |
| §207–§209 | **(Q)**: is every coincidence of the polygon a symmetry — one question at three coefficient rings (`ℚ`: fold lemma; a line over `ℂ`: (★)/(F); `𝔽_r`: (K)). Intuition: sum–product `+` Galois correspondence; quadratic steps with a sign torsor; exceptions are symmetric one level down or one rung up. **Two ends, two arrows**: octave of the rung `=` level of the tower `=` bit of `2`-adic precision; creation by transport, inheritance by padding; **(Q_M)** `[C]`; census `≤` a super-geometric series over the octaves above |
| §210 | a certificate is a **zero product** `E_y·R_y = 0` in every clique algebra; ranked next moves (stability of E_k by the rotation count with slack; the `(μ,k)` grading; field-free discipline; the constant of Step B) |
| §211 | **interleaved decoding**: full window `=` Metzner–Kapturowski radius `d'−2` in every octave; **three ranks** `ρ_L, μ, k` (`[X]` on §210.1); MK and RV theorems re-proved `⟨any⟩`; list size `≤ \binom{n'−ρ}{m−ρ}` (Lane G's G2.2, re-checked) — `C_1` is the list size of a rank-one burst; layer-one census `=` a line cut by the secant hyperplanes of `128` points of a rational normal curve in `ℙ^{63}` |
| §212 | **"`μ = k` on cores" is false** — counterexamples `(63,1)`, `(2,4)`; true: same depth, `μ ≤ p−e`, `k ≤ e`, **`μ + k ≤ p`**, `μ = k = 2` exactly at depth one; at rate `½` the two bounds are exchanged by self-duality |
| §213 | coding frame: rung `=` Singleton defect; monomial lines `=` twisted RS codes (Roth–Lempel at `t = 1`); ideal pencils `=` pencils of deep holes; product code with Fourier-twisted metric; **law `a^*/n ∈ [H(ρ), 2H(ρ)]/\log_2(ε\lvert F\rvert)`** given (Q_M) + Step B |
| §214 | the (★′) count: a rigorous **Hölder cut** brings the tree from `2^{54}` to `≈ 2^{39}` nodes; run in progress (§4) |
| §215 | beyond RS: census of any linear code `=` points of a line on the `t`-secant flats of the dual projective system; every group code has the tower; **(Q_gen)** `[C]`: proximity gaps up to capacity hold *modulo symmetry*; three falsifiable predictions (prime-order, binary additive, circle domains) |

*Added after this handoff was first written:* **§216** — "capacity minus symmetry" made exact: the symmetry is the critical subgroup `H^* = μ_{8192}` of the rotation group (index `128`), and `δ^* = \tfrac12 − 1/[G:H^*] − 1/n = \tfrac12 − \tfrac1{128} − 2^{-20}`, conditional on the open statements. **§217** — the proof that fits that framing: the main term `2.03\,C_1` is free for every line (no inverse theorem needed), the safety half needs only an upper bound `≤ 11.2\,C_1` on non-periodic cores; four remaining problems with verdicts and directions ((Rank-core): fundamental, `2`-adic induction with the rank as invariant; (D′₂): a domination lemma; Step B constant: finite, decisive, where the answer could fail; (K): a hypothesis on the prime).

**Corrections integrated:** chain M2 is `⟨any⟩` (Lane C); §206.4's `e ≤ 8` needs primitive period `M_1 ≥ 128` (Lane C);
**known lower bound for Step B is `2.74\,C_1`, not `2.62`** (Lane A, A5.3: O026 never reserves the label of the hole's clique) — *and then `≈ 3.97\,C_1` (§225.10: the base layer is free for every line, so the `π`-pencil is extremal; margin `3.35×`, `1.74` bits)* —
marked in the chain note, the chain handoff, §207, and the figure regenerated.

## 3. The lanes (`notes/lanes/`)

Round 1 (tasks) and round 1b (insight) are complete for G, A, C; their content is summarised in `notes/lanes/README.md`. Lane I
(coding theory) was started by the orchestrator as a file only. **Round 2 was prepared and not dispatched** (the user stopped it).
Convergent insights: the *error side is primary*; if `a^* = 8193` fails it fails through the **constant of Step B** in
characteristic 0; (K) is a *hypothesis on the prime* — a final theorem over `𝔽_r` conditional on a stratified (GR_r) is the
realistic end state; G would prove a **link dichotomy** rather than stability thresholds; A: (Rank₂) is `2`-adic in mechanism.

**Pending integrations (not done):**
1. **Audit flag (Lane A, A9.3):** O026 §164(a)'s "`π`-pencil second at `0.94`" is its layer 2 alone; if it sits on top of that
   line's own main family, the `π`-pencil is the known extremal line (`≈ 4\,C_1`, margin `≈ 3.3×`). Check before the chain note
   quotes a lower bound again.
2. Lane G, G7: the index-0 block is **not** discardable at rung `M+1` — mark at chain note T3(c).
3. Lane A, A4.3: the spread inequality is `⟨any⟩` only for carrier residues `e_0 ∈ \{0, M−1\}` (else `⟨0⟩` via a punctured-window
   lemma) — verify, then mark at §205.3. (§212.4's error-side proof of `p ≥ e+2` is `⟨any⟩` for every monomial carrier.)
4. Lane files C1–C8, G1–G12, A0–A9 were **not reviewed line by line**; only G2.2, G3 (statement), A5.3 and C's two corrections were re-checked.

## 4. The counting run — (★′) on the prize parameters (`notes/o026_scripts/star/`)

Statement: the rank-84 lattice of O026 §157 (det `r`) has no non-zero vector in `\{−2..2\}^{82}×\{−1,0,1\}^2` — the distinctness of the
`3^{82}` ternary parameters at rung `8192`, i.e. **the attack half `a^* ≥ 8193` over `𝔽_r`**. *Short-vector enumeration `=` ternary
family `=` TIV regime: one statement.* It does not touch the safety half.

- **Running since 2026-09-20 13:03**, detached (`setsid`/`nohup`), 5 threads at `nice 19`, basis `basis_bkz60v.txt` (hash
  `435dd710ec3e27db`, verified exactly by `star_prepare.py`), `145 534` jobs, Knuth estimate `2^{39.4}` nodes, no leaf expected.
  At hand-over: 6 jobs done (the first jobs are the largest: `2^{30}`–`2^{31}` nodes each, still in flight), `≈ 2×10^6` nodes/s/thread,
  deepest level reached `21`, **no lattice vector has reached a leaf**. Rough ETA 10–20 hours; trust `progress.log`, not this line.
- **State:** `run_bkz60/done.log` (append-only list of finished jobs) + `run_bkz60/inflight_*.ck` (in-job checkpoints every 5 min
  and at every stop). **Resume after a reboot/stop:** `notes/o026_scripts/star/star_run.sh [threads]`. **Stop:** `pkill -TERM -x star_count`.
  Never use `pkill -f` on script names. The run directory is git-ignored: the logs exist only on this machine.
- **Logs:** `progress.log` (one line a minute / per checkpoint), `findings.log` (every lattice vector surviving to a leaf with exact
  norm and box test — a line `!!! VECTOR IN THE BOX` refutes (★′); new deepest levels; jobs slower than 10 min), `status.json`.
- **Tests passed:** brute force on toy lattices of the same shape (8/8); interrupt-and-resume equality on a dimension-40 toy
  (`4 418 689 822` nodes, `4 035 550` leaves, identical after five interruptions).
- **When it ends with `COMPLETE` and no box vector:** record the result as `[T]` in the orthocentre note (new section), in the chain
  note (the (★′) box becomes solid, tag `⟨r⟩` `[T]`) and regenerate the figure; state the margin `TOL = 10^{-6}` and **run a second,
  independent cross-check** (e.g. `./star_count run basis_bkz40.txt run_bkz40 …`, tree `≈ 2^{41}`) before calling it certificate-grade.
  If a box vector appears: verify it by hand in exact arithmetic (`Σv_jg^{a_j} ≡ 0 mod r`), then see O026 §157(c) for the variants `P = 84, 86`.
- The machine is shared (8 cores, 15 GB with `≈ 3` GB free, other sessions active): the enumerator uses `< 200` MB; do not raise the
  thread count without checking the load.

## 5. Open statements, sharpest forms

1. **(Q_M)** `⟨0⟩` — every core at a rung in `(M, 2M]` is created on the horizon polygon of its own octave (cliques of `μ_M` minus
   carrier roots, bounded twist), up to `E_F(M)` parameters. Two halves: **(Rank-core)** (a core has full rank at its primitive
   period: `k = M_1`; first case **(Rank₂)**: no primitive rank-two base with `M_1 ≥ 4`; Lane A's form (Rank₂-W)) and **(D′)**
   (`ρ_L ≡ 1` up to a bounded set; Lane G: link dichotomy → propagation of the direction → flat census; (D′₂) for twists).
2. **Step B** — the constant: known `≥ 2.74\,C_1` (possibly `≈ 4` after the `π`-pencil audit), budget `13.28\,C_1`. A double sum over
   the triangle `2 ≤ k ≤ e`, `2 ≤ μ ≤ p−e`, `μ + k ≤ p`; by Lane I's I3.1 a base is a word of the interleaved `RS[p, p−e−1]`. Missing:
   a bound on the number of moving bases (hubs, O026 §167) one line can carry.
3. **(K) / (GR_r)** `⟨r⟩` — Lane C, C8: no vertical component of the certificate scheme at `𝔓 ∣ r` carries more than `2^{100}` parameters;
   field-free links transfer verbatim; every `⟨0⟩` link transfers iff `r` does not divide an integer produced by its proof.
4. **(★′)** — running (§4).
5. **(Q_gen)** `[C]` (§215) — not a task; a frame.

## 6. Suggested next moves (ranked; none started)

1. **Stability of Theorem E_k by the rotation count with slack** (§210.3(i)): at `p = ke/(k−1) + j` the `V_{D_y}` lie in a pencil up
   to a correction of degree `j`; field-free; first quantitative piece of (Rank-core) and first test of (Rank₂) beyond `p = 2e`.
2. The **`π`-pencil audit** and the three pending integrations of §3; then refresh the chain note §3–§5 and
   `notes/fig_proof_chain.svg` (two axes depth `×` rung, two arrows, (Q_M), (GR_r), the `⟨any⟩` re-tags, `2.74`).
3. The `(ρ_L, μ, k)` grading of Step B on short interleaved codes (Lane I, I5.2) — where lanes G and A meet.
4. On request only: the literature pass of Lane I (I6); the three toy games of §215.3; round 2 of the lanes (questions in `LANE_I_CODING.md` I4).
5. When the count finishes: §4's integration steps and the cross-check run.

## 7. Files of this part of the session

Orthocentre note §205–§215; `notes/THE_PROOF_CHAIN_20260920.md` (§2 M2 tag, §3 census correction, §5 proved cases);
`notes/fig_proof_chain.svg` + `experiments/ns1006ej_draw_chain.py` (`2.74`); `notes/lanes/` (`README.md`, `LANE_G_GEOMETRY.md`,
`LANE_A_ALGEBRA.md`, `LANE_C_ARITHMETIC.md`, `LANE_I_CODING.md`); `notes/o026_scripts/star/` (`star_count.c`, `star_prepare.py`,
`star_selftest.py`, `star_resumetest.py`, `star_run.sh`, `README.md`, `basis_bkz40.txt`, `basis_bkz60v.txt`; run directory ignored).
Commits `47bb2069` (§205) … `249089df`. Untracked on purpose: `notes/simplex_flag.txt` (the user's paste).
