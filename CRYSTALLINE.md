# CRYSTALLINE — the deterministic decoding protocol: what it is for

**2026-08-30.** The unique-decoding protocol of `THE_PROTOCOL.md`, named. (The name ties to the
repo's Rust reference crate `rust/crystalline`; the protocol is what that crate's FRI-style
skeleton becomes when the sampling is removed and the fold is trusted as the hash.) One
sentence: **a word on a smooth domain crystallizes through the fold — the digits are its Merkle
transcript, openings are unit divisions, and binding is a theorem about the ring, not an
assumption about a hash.** This document expands its utility; statuses inherit from
`THE_PROTOCOL.md` (`[T]/[M]/[D]/[C]`), and every soundness claim below is conditional on the
exit theorem exactly where marked.

---

> ## **2026-09-05 — status after O026 §§79, 81.**
> **ℤ-safety(3) is proved** (`notes/PRIZE_PROOF_O026_20260902.md` §79: no pair-free `T ⊆ ℤ/2h`, `|T| ≥ 3`, has
> `e₃(T) = 0` over `ℤ`). What the **two-digit** protocol below needs for binding at the ramified place is the stronger
> **mod-4** statement (the triple-sum count never `h`-periodic mod 4, `SAFETY_CHAIN` §0) — `[T-enum]` at `h ≤ 16`, `[M]` at
> `h = 32`, **open above** (O026 §81(a)–(b)). **Closed form:** a record carried to `k = ⌈\log₂(C(h,3)+1)⌉ ≤ 3\log₂ h`
> digits (one machine word per coefficient) binds unconditionally from the proved theorem, because a mod-`2^k` zero of
> coefficients bounded by `C(h,3)` is an exact zero (O026 §81(c); the compiler at depth `k` is the same unit-division
> argument, assert owed). At the deployed prime, binding = ℤ-safety(3) (proved) + TIV, the **count** of `p`-silent records against the budget
> (quantitative — exact avoidance is impossible once `3^h > p`; `THE_GENERAL_CHAIN.md` §6–§7). The footer below is superseded accordingly. The chain read for the prize, for Crystalline and for FRI: `THE_GENERAL_CHAIN.md`.

## 1. What Crystalline is, operationally

- **Commit**: the folded record of the word down the tower (the phase hands each level a solved
  first-order equation; the member's own top bits are the witness).
- **Open**: the trace = the digits = sibling data along a path; **one digit index = one path**.
- **Verify/Decode**: unit division per merge — deterministic, exact, no sampling; build and
  verify are the two evaluation orders of one recursion.
- **Bind**: a fake opening forces a silent nontrivial branch at some node and Witt digit;
  binding ⟺ the vs-zero branch is empty ⟸ the exit theorem `[C]` at the ramified place, plus
  the per-prime certificate (Theorem B / TIV) at the deployed prime.

## 2. Seven utilities

1. **Query-free structural soundness.** In the encoding regime (the 2-adic layer) there is no
   `(1−δ)^t` term and no distortion term: consistency is not tested, it is *recomputed*. The
   probabilistic budget of a deployed system is confined to the mod-`p` face, where the ring
   splits and the question is finite per-slot divisibility. The soundness ledger gets shorter
   and each remaining term gets a name.
2. **A smaller Fiat–Shamir surface.** Deterministic rounds need no challenges, hence no
   random-oracle modeling, no FS-soundness loss, and no grinding attacks *for those rounds*.
   What remains of FS lives only where compression genuinely happens.
3. **Binding without a hash assumption.** The Merkle layer of a STARK is computationally
   binding under ROM assumptions; Crystalline's tree *is* the fold, and binding is the safety
   theorem — information-theoretic at the ramified place once the exit is proved. For
   post-quantum accounting this removes a whole assumption class from the structural layer.

   > **`[FENCE]` 2026-09-12 — what this claim covers, measured.** It is about *the record*, and it
   > holds there. It does **not** transfer to the *opening path* as a drop-in Merkle replacement.
   > A Merkle path authenticates its sibling through the hash; the crystalline path authenticates
   > only the arithmetic, and the arithmetic is blind to a **compensating** tamper — perturbing the
   > leaf by `δ` and the level-0 sibling by `−δ` leaves every numerator unchanged, so every unit
   > division succeeds and the root matches. Measured in `experiments/ns1003du_digitpath.py`: it
   > passes at every 2-adic height, `δ` odd included, while the same `δ` on the leaf **alone** is
   > caught at level `ht(δ)` exactly. `ns1003cv_crystalline_path.py`'s binding statement is
   > therefore exactly as it is written — *one leaf against a fixed tree* — and is not binding
   > against an adversary who also supplies the path. The mechanism is that the fold is `ℤ`-linear,
   > and a linear map cannot authenticate its own inputs. The sibling has to be pinned from outside
   > the arithmetic: by a hash (that is Merkle), by the codeword structure of the whole level (that
   > is the counting bound), or by a random projection of the level (that needs coins). Nothing
   > here touches the record-level claim above, `ℤ`-safety(3), or the `3log₂h`-digit theorem.
4. **Canonical transcripts.** The trace is gauge-fixed and unique: proofs are *canonical
   objects* — reproducible bit-for-bit, deduplicatable, cacheable, content-addressable.
   Prover nondeterminism (a practical nuisance in FRI transcripts) disappears at this layer.
5. **Recursion-friendliness.** The verifier is a fixed straight-line ring computation (fold
   butterflies and unit divisions — NTT-shaped arithmetic), with no transcript-dependent
   branching: a stable, small circuit for recursive verification, in the arithmetization the
   host system already speaks.
6. **Deterministic erasure/error decoding for data availability.** Unique decoding at the
   proven radius on smooth domains means DA-style reconstruction (Danksharding-shaped designs
   use exactly RS on smooth domains) can *decode deterministically to the unique word* along
   paths, with per-path verification — sampling remains only as a bandwidth choice, not a
   soundness mechanism.
7. **An audit instrument.** Crystalline is also the analysis tool it came from: the decode tree
   reconstructed the censuses; the per-prime certificate (Theorem B) *is* a Crystalline
   computation at the named prime. Deployed parameter choices (which prime, which rate row)
   become checkable artifacts rather than folklore.

## 3. Hybrid deployment sketch

Nothing requires abandoning FRI: the FRI commit phase is a randomized shadow of Crystalline's
canonical fold (the same butterflies, with challenges where Crystalline has digits). A hybrid
stack uses Crystalline openings for the structural/encoding component and retains sampling only
where the mod-`p` compression regime genuinely requires it — buying items 1–5 above without a
redesign of the arithmetization (AIR unchanged; the quotient algebra is untouched).

**The hedge**: while the exit theorem stands `[C]`, a deployment carries a conventional digest
over the canonical transcript (Merkle over the fold layers) — restoring exactly FRI's PQ
posture *unconditionally* — and drops it as an optimization once the theorem lands. Crystalline
never sits below FRI; the conditional is an upside bet, not a downside risk
(`notes/PRIZE_PROOF_S073_20260830.md` PQ-6).

## 4. Honest fences

- **Conditionality**: binding at the ramified place is the exit theorem `[C]`; at the deployed
  prime it additionally needs the finite divisibility certificate. Crystalline's *completeness*
  (decode works) is unconditional `[P/T]`; its *binding* is exactly the open statement.
- **Determinism ≠ succinctness**: opening everything is linear; succinctness comes from opening
  only the needed paths, as in any Merkle scheme.
- **Determinism ≠ zero-knowledge**: canonical transcripts leak by design; zk requires separate
  masking on top (unchanged from standard practice).
- **No batching at the kill layer**: the ⟨3⟩ sampler has zero entropy — a theorem, not an
  implementation gap; batching-style savings must come from the split-prime face.
- **Publicness (PQ)**: the Shor/HSP-immunity of the structural layer is contingent on every
  order and period being *public* (order 256 by construction, the split prime explicit, the
  zero-entropy sampler). A variant that hides a parameter or an order manufactures a hidden-
  subgroup instance where none exists today and must re-run the PQ analysis
  (`notes/pq_safety_of_crystalline.md` §4.1; the zero-discount theorem:
  `notes/PRIZE_PROOF_S072_20260830.md` PQ-1).
- **Single prover (PQ)**: all post-quantum claims here are single-prover statements — the
  zero-quantum-discount theorem (S072 PQ-1) uses exactly that hypothesis. A split-prover
  deployment is an entangled nonlocal game where classical soundness does not transfer
  (`notes/bell_soundness.md`); any Crystalline PQ claim must name this exclusion.
  *Refinement (S073 PQ-4)*: a game whose questions are point masses admits **no** entangled
  advantage, so the deterministic structural rounds are split-prover-safe too — **the Bell
  exposure is exactly co-extensive with the sampling surface** (the DA
  sampling-as-bandwidth mode, the hybrid's surviving FS rounds); for split-prover *sampled*
  deployments the known repairs are low-individual-degree testing (Natarajan–Vidick) or a
  single prover.
- **Unbenchmarked**: the crate is a reference skeleton; all performance claims above are
  structural, not measured.

## 4½. The unconditional PQ core (S074)

What holds **today, in every world, with no `[C]` anywhere**
(`notes/PRIZE_PROOF_S074_20260830.md`):

- **The delta theorem**: the structural layer's soundness against unbounded quantum provers
  *equals* its soundness against unbounded classical provers — unconditionally. There is no
  world where Crystalline is classically sound but quantum-broken; what is conditional is
  classical soundness (= safety(3)), a statement of mathematics in which no adversary appears.
  The layer contains no find-hardness for quantum search to attack: soundness is an emptiness
  question, and quantum computing accelerates finding, not existence.
- **The forgery compiler**: any equivocation — quantum-produced or not — compiles
  deterministically (unit divisions, no rewinding, no extractor, no loss) into a pair-free
  configuration violating safety(3). Breaking Crystalline is disproving the conjecture; the
  attack transcript *is* the counterexample.
- **The islands**: binding is a finished theorem at the enumerated conductors (engine base
  `H = 4, 8` `[T-enum]`; elementary form exhaustive at `h = 8`), and per-prime after the
  finite TIV certificate at the deployed prime. Islands grow by classical computation; every
  certificate is classically verifiable. (Far below deployment sizes today — see
  Conditionality above.)
- **The `[C]`-free sub-protocols**: erasure-mode DA reconstruction (MDS linear algebra),
  unique decoding at the classical radius, canonical transcripts, recursion, and the audit
  instrument assume nothing and take no quantum discount. The exit theorem touches exactly
  one thing: the fold used as a commitment against equivocation.
- **Meanwhile**: the hedged deployment (§3) carries FRI's full PQ posture unconditionally.

## 5. Artifacts

`THE_PROTOCOL.md` (the statement and status ledger); `rust/crystalline` (the reference
skeleton this protocol names); the Lean formalization under `Proxigap/` as the eventual home of
the binding theorem; `notes/PRIZE_PROOF_S001..S034` for the derivation trail.

**Superseded 2026-09-05 (banner above): ℤ-safety(3) is proved, the two-digit binding statement (mod 4) is not, and the `3\log₂ h`-digit binding is a theorem. Original footer:** Safety(3) is not proved; the prize is not proved. Crystalline's completeness is done; its
binding is the one open statement of the program.**
