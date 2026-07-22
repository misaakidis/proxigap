# Fiat–Shamir is a quench: the precise correspondence, and where it stops

*2026-07-22, research agent. Develops `crystal_lessons_security.md` lesson 7, flagged
[HEURISTIC]. Companions: `pq_security_lens.md` (shell/core split), `it_lens_for_fri_starks.md`
(worst-vs-average), `stark_playbook.md` items 10/13 (grinding, per-round accounting),
`glass_reading_of_self_averaging.md` (glass = non-self-averaging), `gas_death_capacity_law.md`
(the quenched=annealed measurement over primes). Canon terms per Amendments 4–6
(quenched/annealed, glass, decimation step, layer, round). Rust ground truth:
`rust/crystalline/src/{transcript,fri}.rs` (challenges = SHA-256 of roots+syndromes per layer).*

---

## 0. VERDICT — read first

> **The metaphor is correct and now precise, but its physics is not the one lesson 7 guessed.**
> Fiat–Shamir *is* a quench: it replaces the interactive verifier's **live (annealed) randomness
> — fresh each round** — with a **quenched** challenge, `hash(transcript)`, disorder the prover
> itself lays down. The danger, however, is **not "freezing into a glass" in the self-averaging
> (typical-value) sense**. It is the adversary doing a **best-of-`B` ground-state search** in the
> frozen landscape (GRINDING / STATE-RESTORATION). The right physics object is an **energy
> barrier**, and the crypto notion that controls it is **round-by-round (RBR) soundness**, which
> is exactly a **no-metastable-state (Lyapunov/monotone) condition**.

**Label change:** lesson 7 **[HEURISTIC] → [ANALOGY-PRECISE]** (dictionary §2, every row
[VERIFIED at source]) **+ one restated [PROP]** (§3, the energy-barrier identity, grounded in
Block–Garreta ASIACRYPT'23).

**Single strongest finding.** The annealed→quenched security gap **is** an energy barrier of
height **`log₂ B`** bits, where `B` is the grinding budget (re-rolls / random-oracle queries).
This is not analogy-by-vibes: it is the exact reading of the FS soundness theorem
`ε_FS ≤ B·ε_RBR + O(B²/2^κ)` (Block–Garreta) [VERIFIED], and grinding-as-defense
(ζ bits of proof-of-work at cost `2^ζ`, ethSTARK) is **engineering that barrier's height**
[VERIFIED]. EXP 1 measures the barrier slope with a real hash oracle: **0.92 bits lost per
doubling of `B`** (predicted 1.0; deficit is Monte-Carlo saturation).

**Where the parallel to C1 BREAKS, treated head-on (§4).** In C1 (`gas_death_capacity_law.md`)
**nature** chooses the disorder (the prime `𝔭`) and self-averaging asks *typical ≈ worst* — an
**average**/variance statement. In FS the **adversary** chooses the disorder (it re-rolls) and
optimises — a **max**/extreme-value statement. Same quenched-vs-annealed skeleton, opposite
operation (average vs max), opposite chooser (nature vs adversary). So the FS "no-glass"
condition is **not** `Var/E² → 0`; it is **RBR soundness** (a worst-case-over-states bound). The
asymmetry *is* the whole story, and it is the same worst-case/average-case split that runs
through the corpus (lesson 5: self-averaging = the worst-to-average reduction; here we are on the
worst-case side, so no averaging rescues you).

**Admissibility.** The dictionary table (§2) is admissible **for Appendix B only** — a precise,
cited security-lens analogy, not a theorem about `μ_n`. **Nothing new enters the paper body.**
The one sentence with body-adjacent content is already the paper's subject: FS soundness against
an adversary who *chooses* the committed word is governed by the **worst-case** list size
`Λ_max`, not the average — which is why the paper is about `Λ_max` and why C1 (its
self-averaging) is the security-relevant conjecture.

---

## 1. The two quenches (they are separable, and only one touches C1)

A cheating prover's FS attack has two distinct optimisation stages. Keeping them apart is what
dissolves the confusion in lesson 7.

| | **Quench Q1 — which disorder** | **Quench Q2 — grinding the frozen challenge** |
|---|---|---|
| adversary move | commit to the **worst-case far word** (chosen once) | **re-roll** the transcript `B` times, keep the best challenge |
| physics | choosing the worst quenched **sample** | best-of-`B` **ground-state search** in a frozen landscape |
| controlled by | worst-case list size **`Λ_max`** | **RBR soundness** error `ε_RBR` |
| "no-glass" condition | `Λ_max ≈ Λ_avg` (**arithmetic self-averaging = C1**) | RBR soundness holds (**energy barrier `log₂B`**) |
| chooser | adversary (⇒ **worst-case**, not average) | adversary (⇒ **max over `B`**) |
| corpus home | `gas_death_capacity_law.md`, the whole paper | Block–Garreta; ethSTARK grinding; `pq_security_lens.md` §3a |

Q1 is where the C1 parallel lives — but because the **adversary** picks the word, the governing
quantity is `Λ_max` (worst), and self-averaging is what would make the worst word no better than
typical. Q2 is the grinding energy barrier and is **independent of C1** — it is a property of the
protocol's RBR structure, not of the prime ensemble.

The Crystalline transcript realises both surfaces literally: `challenge()` squeezes the fold
`γ` per layer and `challenge_index()` squeezes the query positions, all from
`SHA256(roots ‖ Diamantane-syndromes)` (`rust/crystalline/src/transcript.rs`). Grinding = varying
anything absorbed (a salt/nonce, or a re-commit) to reshape those squeezes.

---

## 2. THE DICTIONARY [ANALOGY-PRECISE] — every crypto notion ↔ its physics counterpart

Each row's crypto side is [VERIFIED at source] this session unless marked. The physics side is
the corpus's disordered-systems vocabulary (Amendment 4 winners).

| # | crypto notion | physics counterpart | anchor |
|---|---|---|---|
| 1 | **Interactive verifier randomness** (fresh coins each round) | **annealed** disorder (thermal, re-drawn each step) | canon (Amendment 4); interactive-proof standard |
| 2 | **Fiat–Shamir** challenge `= hash(transcript)` | **quench**: disorder frozen into a single configuration, *laid down by the sample itself* | canon; FS transform (Canetti et al. 2018/1004) [VERIFIED] |
| 3 | **Grinding** (re-roll commitments/nonce to reshape the frozen challenge) | **best-of-`B` ground-state search / aging** in the frozen landscape | ethSTARK (grinding ζ bits at cost `2^ζ`) [VERIFIED]; folklore re-roll attack [VERIFIED] |
| 4 | **State-restoration attack** (BCS'16: restore an earlier transcript state, re-roll from there) | **basin-hopping**: reset to a saved configuration and search a different downhill path | Ben-Sasson–Chiesa–Spooner TCC'16; Holmgren 2019/1261 [VERIFIED] |
| 5 | **Round-by-round soundness** (a "doomed" predicate on transcript prefixes: false ⇒ empty doomed; doomed ⇒ doomed after any prover move w.p. ≥ 1−ε_RBR) | **no metastable state**: "doomed" is a **monotone / Lyapunov function** — every path out of the false basin only stays doomed; no trap to hop into | Canetti et al. STOC'19; Holmgren 2019/1261 (**RBR ⟺ state-restoration soundness**) [VERIFIED] |
| 6 | **Failure of RBR soundness** (an escapable intermediate state) | a **metastable basin** = the **glass**: a frozen configuration the search can ride to a false accept | KRS 2025/118 exhibits exactly this for FS-of-GKR [VERIFIED] |
| 7 | **Security-bits deduction for grinding** = `log₂B` (FS error `≤ B·ε_RBR`) | **energy-barrier height**: gaining δ bits of advantage costs `2^δ` work — climb a barrier of height δ | Block–Garreta ASIACRYPT'23 (`ε_FS ≤ Q·ε_RBR + 3(Q²+1)/2^κ`) [VERIFIED] |
| 8 | **Grinding defense** (impose ζ bits of PoW before query selection) | **raising the barrier** by ζ: effective budget `B → B/2^ζ` | ethSTARK Eq. 18 [VERIFIED, corpus `pq_security_lens.md`] |
| 9 | **Quantum grinding** (Grover on the PoW nonce: ζ → ζ/2) | barrier **halved** by quantum search — the shell discount | DFMS multi-round FS-QROM `O(q²)`, Grover-optimal [VERIFIED, corpus `pq_security_lens.md`] |
| 10 | **Adversary CHOOSES the committed word** (worst-case config) | picking the **worst quenched sample**; governed by `Λ_max` | `it_lens_for_fri_starks.md` §2 (worst-case is arithmetic) |
| 11 | **`Λ_max ≈ Λ_avg` over the prime ensemble** (C1) | **self-averaging** = the quench lands in a **fluid, not a glass** | `glass_reading_of_self_averaging.md`; `gas_death_capacity_law.md` [MEASURED] |

**Reading of the key rows.** Rows 5–7 are the spine. RBR soundness (row 5) says the "doomed"
label is a **monotone**: a false statement dooms the empty transcript, and no prover message
un-dooms a doomed prefix except with probability ε_RBR. In physics that is precisely the
statement that the free energy has **no metastable minimum** away from the true basin — every
move away from truth only digs the doom deeper. When such a monotone **fails to exist** (row 6),
there is an escapable metastable state — a **glass** — and best-of-`B` search finds it; KRS's
"How to Prove False Statements" builds exactly this for FS-compiled GKR. The barrier height
(row 7) is then the exact price: `B` re-rolls buy `log₂B` bits and no more, *because* the monotone
caps the per-move escape probability at ε_RBR.

---

## 3. THE ENERGY-BARRIER PROPOSITION [PROP, restatement]

> **Prop (FS-quench = energy barrier).** Let Π be a public-coin interactive protocol with
> round-by-round soundness error `ε_RBR` (the annealed protocol). Its Fiat–Shamir compilation
> `FS[Π,H]`, `H` a random oracle, has soundness error against a `B`-query (grinding-budget-`B`)
> prover
> `ε_FS ≤ B·ε_RBR + 3(B²+1)/2^κ`  (Block–Garreta, ASIACRYPT'23) [VERIFIED at source].
> Equivalently, in security bits, the **annealed → quenched loss is**
> `λ_annealed − λ_FS ≈ log₂B` (the first term dominates until the `B²/2^κ` collision floor).

**This is the whole quench, quantified.** The annealed protocol's per-round soundness `ε_RBR` is
the fresh-randomness (thermal) guarantee. Freezing the randomness (the quench) hands the prover a
best-of-`B` search whose only gain is the multiplicative factor `B` — an **additive `log₂B`-bit
energy barrier**, height set by how much work the prover will spend. RBR soundness is what makes
the barrier *exist*: absent the monotone, `ε_FS` is not `B·ε_RBR` but can jump to 1 (KRS glass).

**Not a new theorem.** This is Block–Garreta re-read in disordered-systems language; the content
is theirs. Its value here is that it **pins lesson 7's metaphor to an exact inequality** and
identifies the physics object (barrier, not glass-by-default). Labeled [PROP, restatement], not
[THM].

**Grinding is deliberately adding barrier.** A deployment imposing ζ PoW bits replaces `B` by
`B·2^{−ζ}`, i.e. **raises the barrier by ζ** (row 8); ethSTARK's `λ ≥ min{ζ+R·s, log₂|K|}−1`
(Eq. 18) is barrier-height bookkeeping. Quantum: Grover halves the achievable barrier per unit
work, ζ → ζ/2 (row 9) — the shell discount of `pq_security_lens.md`, now with a physical name.

---

## 4. WHERE THE C1 PARALLEL BREAKS (the asymmetry, head-on)

Lesson 7 gestured at "quench → glass" by analogy to C1's quenched-vs-annealed over primes. The
structural skeleton **is** parallel — both are quenched-vs-annealed gaps over a disorder ensemble
(challenges here, primes in C1). But three differences make the FS "no-glass" condition a
*different object* from C1's self-averaging, and pretending otherwise would be the dishonest move:

1. **Chooser: adversary vs nature.** C1's disorder (the prime) is drawn by nature; self-averaging
   asks whether the *typical* draw behaves like the average. FS's disorder (the frozen challenge)
   is laid down by the prover's own transcript and then **re-rolled by the adversary**. The
   adversary optimises; nature does not.

2. **Operation: max vs average.** Because the adversary optimises, the FS-relevant statistic is an
   **extreme value** (best-of-`B`), not a typical value. Self-averaging (`Var/E² → 0`) is a
   statement about the *bulk* of the distribution; grinding lives in the *tail*. The two are
   controlled by different features — variance vs large-deviation rate.

3. **Governing quantity: `Λ_max` vs `Λ_avg`.** Quench Q1 (the committed word) is a worst-case
   choice, so FS soundness is set by `Λ_max`, the **worst** list size. C1 self-averaging is the
   claim `Λ_max ≈ Λ_avg`; if it holds, the worst word is no better than typical and Q1 buys the
   adversary nothing — *then* the quench is a fluid. If C1 fails (a glass), some committed word has
   anomalously many collisions and both quenches compound. So **C1 is the Q1 no-glass condition**,
   but it enters through the **worst case** (adversary picks), not through the average.

**The clean statement of the asymmetry.**

> FS's "no-glass" is a **worst-case-over-states** condition (RBR soundness for Q2; `Λ_max` control
> for Q1) because the **adversary chooses**. C1's "no-glass" is a **typical-over-samples**
> condition (`Var/E² → 0`) because **nature chooses**. They are the two sides of the corpus's own
> worst-case/average-case axis (lesson 5, the Ajtai worst-to-average reduction). FS sits on the
> worst-case side; therefore averaging never saves it, and the correct safety certificate is the
> monotone (RBR), not the variance (self-averaging).

This is why lesson 7's "does quenching induce a glass phase?" has a precise answer: **for Q2, iff
RBR soundness fails** (KRS shows it can, for a bad protocol/circuit); **for Q1, iff arithmetic
self-averaging (C1) fails** — and C1 is exactly the paper's conjecture. Two different glasses, two
different certificates. Neither is "the quench automatically glasses."

---

## 5. THE EXPERIMENT [MEASURED] (`experiments/fiat_shamir_grinding.py`)

Two cheap Monte-Carlo measurements (n ≤ 1024, ~20 s total, real SHA-256 oracle for the grinding).

**EXP 1 — the energy barrier (Q2), primary result.** A far word agreeing on a fraction `a=½` of
`n=256`, `t=8` queries (annealed soundness `λ = t·log₂(1/a) = 8` bits). A grinding prover tries
`B` nonces, each squeezing `t` query positions from `SHA256(nonce)`, accepted if any nonce lands
all `t` in the agreement set. Security bits `λ(B) = −log₂ P_accept(B)` vs `log₂B`:

- **Measured barrier slope = 0.92 bits lost per doubling of `B`** (analytic prediction 1.0; the
  0.08 deficit is Monte-Carlo saturation near `P_accept → 1`). Confirms `λ_FS ≈ λ_annealed − log₂B`
  — the Block–Garreta `B·ε_RBR` factor, as a barrier. [MEASURED, clean]

**EXP 2 — the glass diagnostic (Q1), secondary/suggestive.** Self-averaging statistic
`R = Var/E²` of surviving relative agreement across a far-word ensemble, under actual folding
`μ_n → μ_{n/2} → …`, for two ensembles at matched error weight:
- **generic** (random support = the *gas*): `R ≈ 0.25`, `max/mean ≈ 1.5`.
- **condensate** (one full `μ_s`-subgroup coset, antipodal / fold-invariant per `stark_playbook`
  C.12): `R ≈ 0.91`, `max/mean ≈ 1.9` at `n=256`.

The condensate ensemble is **~4× less self-averaging (glassier)** at fixed `n` — the worst-case
word is measurably heavier-tailed, exactly the `Λ_max`-vs-`Λ_avg` story. **Honest caveat:** the
`n`-sweep does **not** cleanly separate the two asymptotically (generic `R` stays ≈0.25 flat, not
shrinking; condensate `R` is noisy, 0.29–1.05) — the crude antipodal-cancellation toy does not
concentrate like the real list size. So EXP 2 is **suggestive at fixed `n`, not an asymptotic
demonstration** of fluid-vs-glass. That matches the corpus's actual status: Q1 self-averaging is
**C1, a conjecture**, not something a toy settles. Raw JSON in scratchpad
(`fiat_shamir_grinding.json`).

---

## 6. What this buys, and what it does not

- **Buys (Appendix B):** lesson 7 becomes a **precise, cited dictionary** (§2) with a
  proposition-shaped centre (§3). The security-lens claim "FS is a quench" is now defensible and
  attached to real theorems (Block–Garreta, Holmgren, KRS, ethSTARK), with the physics object
  correctly identified (energy barrier + RBR-monotone, not automatic glass). It sharpens
  `pq_security_lens.md`'s shell/core split: **grinding is a barrier the shell erects; Grover
  lowers it; the arithmetic core (Q1, `Λ_max`) takes no grinding discount because it is a count,
  not a search** (consistent with `pq_security_lens.md` §3a).
- **Does not buy (paper body):** no new statement about `μ_n`. FS soundness being governed by
  `Λ_max` is the paper's existing subject; the FS framing is a restatement, not a new theorem. The
  glass-vs-fluid question for Q1 **is** C1 and is not advanced here.
- **Honest limit:** the correspondence is a **reading**, not a reduction — it transports no
  technique. Per corpus analogy discipline it is recorded at [ANALOGY-PRECISE] strength (dictionary
  cited to source) plus one [PROP, restatement], and no stronger.

---

## 7. Ledger

| # | claim | tag |
|---|---|---|
| 1 | FS replaces annealed (fresh-per-round) coins with a quenched `hash(transcript)` challenge | [ANALOGY-PRECISE] |
| 2 | RBR soundness ⟺ state-restoration soundness (Holmgren 2019/1261) | [VERIFIED at source] |
| 3 | FS[Π,H] sound if Π RBR-sound and H correlation-intractable (Canetti et al.) | [VERIFIED at source] |
| 4 | `ε_FS ≤ B·ε_RBR + 3(B²+1)/2^κ` (Block–Garreta ASIACRYPT'23) ⇒ loss = `log₂B` bits = barrier height | [VERIFIED at source] → [PROP, restatement] |
| 5 | KRS 2025/118 "How to Prove False Statements": explicit FS-of-GKR false proof = a realised glass | [VERIFIED at source] |
| 6 | ethSTARK grinding: ζ bits at cost `2^ζ` = raising the barrier; Eq. 18 accounting | [VERIFIED, corpus] |
| 7 | RBR soundness = "doomed" monotone/Lyapunov = no metastable state | [ANALOGY-PRECISE] |
| 8 | Asymmetry: FS no-glass is worst-case-over-states (adversary picks); C1 is typical-over-samples (nature picks); max vs average | [DERIV] |
| 9 | EXP 1: grinding barrier slope 0.92 bits/doubling of `B` (pred. 1.0), real hash oracle | [MEASURED] |
| 10 | EXP 2: condensate ensemble ~4× glassier (R=0.91 vs 0.25) at fixed n; n-trend inconclusive | [MEASURED, suggestive] |
| 11 | Admissible Appendix B only; nothing new to the paper body | [DERIV] |

## Sources (this session)
- Canetti–Chen–Holmgren et al., *Fiat–Shamir From Simpler Assumptions*, ePrint 2018/1004; STOC'19 RBR/correlation-intractability line. [VERIFIED]
- Holmgren, *On Round-By-Round Soundness and State Restoration Attacks*, ePrint 2019/1261 (RBR ⟺ SR-soundness). [VERIFIED]
- Block, Garreta, et al., *Fiat–Shamir Security of FRI and Related SNARKs*, ePrint 2023/1071, ASIACRYPT'23 (`Q·ε_RBR + 3(Q²+1)/2^κ`). [VERIFIED]
- Khovratovich–Rothblum–Soukhanov, *How to Prove False Statements: Practical Attacks on Fiat–Shamir*, ePrint 2025/118. [VERIFIED]
- StarkWare, *ethSTARK Documentation v1.2* (grinding ζ, Eq. 18) — via corpus `pq_security_lens.md` [VERIFIED, corpus].
- Ben-Sasson–Chiesa–Spooner, *Interactive Oracle Proofs*, TCC'16 (state-restoration soundness). [VERIFIED via 2019/1261]
