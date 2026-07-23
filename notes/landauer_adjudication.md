# Is it Landauer's principle? — final adjudication of the FRI-fold / "log p per fold" / soundness "information cost"

*2026-07-23, SYNTHESIZER. Charge (user): "Is it Landauer's principle?" — meaning the FRI fold's
"1 bit per fold" forgetting, the "log p per fold" norm-rigidity slope, and soundness's per-query/
per-fold "information cost". Merges five adversarial lens verdicts (fold-erasure, logp-rigidity,
soundness-trust, machine-accounting, at-source), each of which SURVIVED its refutation, against the
corpus's existing Landauer accounting. Method: RESEARCH_METHODOLOGY.md §4 (admissibility), §5 (PUN
GUARD).*

**Tags:** `[THM]` proved/Lean · `[MEASURED]` machine-checked numeric · `[VERIFIED]` confirmed at
primary source · `[DERIV]` exact from our objects · `[ANALOGY]` real structural parallel, no
mechanism transferred · `[PUN]` shares only a word/number, no shared mechanism · `[FENCE]` binding
refusal · `[OPEN]`.

---

## 1. One-line answer

**No — not as a physical law, and only in one place as a genuine structural analogy.** The fold's
2-to-1 forgetting is a real instance of **logical irreversibility** — the *precondition* Landauer
prices — worth exactly `log 2 = 1` bit `[THM+MEASURED]`; but **Landauer's principle proper**
(`≥ kT·ln2` joules dissipated into a heat bath) is **NOT-APPLICABLE** to the abstract FRI verifier,
which has no substrate, no temperature, and no in-place erasure event `[VERIFIED]`. The "log p per
fold" rigidity is a **PUN** (arithmetic field-size, not a merged-state count), and the per-query
"spending of certainty" is a **PUN** (dimensionless probability, not a joule). Calling any of it
"Landauer" as *verifier thermodynamics* rides the shared words erasure/irreversible/cost/fold
without the shared mechanism.

---

## 2. Three quantities, named separately (the whole finding is that they are different objects)

The word "information cost per fold" is used for **three unrelated numbers**. Only the first touches
Landauer at all, and only on its logical half.

### (A) The fold's `log 2` erasure — `[ANALOGY, GENUINE + GROUNDED]`
- **Quantity:** `log 2 = 1` bit per fold. The FRI fold `x ↦ x²` on `μ_n` (decimation
  `μ_n → μ_{n/2}`, the field norm, G4) is exactly **2-to-1** with fibre `{x, −x}`; the output
  determines the input only up to sign, so exactly 1 bit of which-preimage information is
  unrecoverable. `[THM+Lean sq_preimage_eq, twin_coset_rigidity §2, rung_theorem L123]`,
  `[MEASURED: von_neumann_monoid.py Part 3 — idempotent writes drop 1.000 bit, units 0.000, this
  run reproduced]`.
- **What is genuine:** this is *logical irreversibility*, dimensionless and substrate-free. It is
  precisely the input quantity Landauer's law is ABOUT, and it coincides — as an OBJECT, not merely
  a word — with the `ln 2` on the thermodynamic side of Ouldridge–Wolpert's DFA accounting
  (`L_c = 2 ⟹ ⟨ln L_c⟩ = ln 2`, NJP 25 123013 (2023)) `[VERIFIED source, per hologram §2]`. So the
  correspondence is a real structural parallel, not a vocabulary coincidence → **PARTIAL-ANALOGY**.
- **What FAILS:** transporting the *thermodynamic bound* onto the abstract fold (see §3).

### (B) "log p per fold" norm-rigidity — `[PUN]`
- **Quantity:** `log p` per forced syndrome zero, where **p is the FIELD SIZE / residue
  characteristic** — an *arithmetic* quantity, NOT the fold's arity and NOT a count of merged
  states. `log p ≠ log 2`, and that inequality is the entire result. In deployment
  `log₂ p ≈ 170–200`, whereas a 2-to-1 map's information ceiling is exactly `log₂ 2 = 1` bit — so
  `log p` **cannot be** the fold's erasure cost; it exceeds the erasure ceiling by ~200×.
- **Mechanism (not Landauer):** a p-adic-valuation-vs-archimedean-height floor. At each rung the
  integer norm `N = Res(Φ_{n_r}, f) ∈ ℤ` gains one factor of `p` per forced zero
  (`v_p(N) ≥ ⌈w_r/2⌉`); a nonzero integer divisible by `p^j` has `|N| ≥ p^j`, so
  `(forced zeros)·log p ≤ log|N| ≤` archimedean bound `|N| ≤ (2k_r)^{n_r/4}`. `log p` appears
  because the smallest nonzero multiple of `p` has size `p` — a soundness/rigidity budget you can
  crank up freely (bigger `p` = more rigidity), a **constraint-restriction**, not a many-to-one
  erasure. `[THM norm-per-rung, audit_norm_per_rung_PROMOTED §1; §5.2 "no equidistribution: 𝔭-adic
  valuation vs archimedean norm"]`.
- **Verdict:** shares only the word "fold"/"per-fold cost" with Landauer; `log p` never counts
  merged states at any fold → **PUN** (PUN GUARD §5). It is neither the fold's genuine `log 2` nor
  the corpus's granted `log₂ Λ_max` residual entropy — it is the odd-one-out arithmetic slope with
  zero thermodynamic content.

### (C) Soundness "spending / regaining certainty" per query/fold — `[PUN]`
- **Quantity:** a **dimensionless probability and its log**, not joules. Soundness error `ε` is a
  probability; certainty is `log₂(1/ε)` bits; per query the verifier gains `+log₂(1/(1−δ))` bits
  (hypothesis-testing / channel-use increment); per fold a per-round `ε_RBR` is ADDED; over `k`
  recursion hops doubt accumulates `≈ log₂ k` bits (a UNION BOUND). Security level
  `λ = t·log₂(1/(1−δ)) − log₂ Λ_max`. Every term is a Shannon/Rényi bit. Landauer's quantity is
  `kT·ln2 ≈ 2.9e−21` J — a physical energy with units, scaled by Boltzmann's constant and an actual
  temperature. There is no `T`, no `k_B`, no joule anywhere in the soundness account.
- **Mechanism (not Landauer):** evidence accumulation + union-bound composition of error
  probabilities (min-entropy chain rule / hypothesis-testing converse, `it_lens_for_fri_starks.md`).
  Direction is **inverted**: queries make the verifier ACQUIRE information (reduce the adversary's
  residual entropy); Landauer prices DESTROYING information, and acquisition/measurement is the
  *un-costed* step in the Szilard–Bennett ledger — only a memory RESET costs, and no such cycle is
  closed in a one-shot soundness analysis.
- **Note:** the retracted "recursion regenerates certainty" stays **RETRACTED** — recursion is a
  size compactor; doubt only accumulates (`HANDOFF §4`). → **PUN** on cost/spent/erasure/bit.

---

## 3. Precondition ruling: does `kT·ln2` + heat bath apply to abstract soundness math?

**No. The physical principle is NOT-APPLICABLE.** `[VERIFIED at source: en.wikipedia.org/wiki/
Landauer's_principle; en.wikipedia.org/wiki/Reversible_computing; SEP "Information Processing and
Thermodynamic Entropy"; Landauer 1961; Bennett 1973/1982; Fredkin–Toffoli 1982; Bérut et al. Nature
483, 187 (2012) saturating kT·ln2 quasistatically]`

Landauer's `E ≥ kT·ln2` bounds **heat dissipated by a physical erasure coupled to a heat bath at
temperature T**. It requires ALL of: **(i)** a physical substrate instantiating the bit; **(ii)** a
thermal reservoir; **(iii)** a temperature `T`; **(iv)** an actual erase/reset EVENT (overwrite-in-
place). The abstract FRI verifier supplies **none**:
- **No substrate / no T.** The decode is software; `N = Res(Φ_n, f)` is an integer computed on
  paper. `our_hamiltonian.md`: "there is no temperature; `p` is a modulus, not a `β`." `[VERIFIED]`
- **Non-injective ≠ erasure (Bennett).** Any many-to-one function is computable by a reversible
  machine that retains history and dissipates nothing; the Landauer cost is incurred *only* at a
  step that actually discards/resets a bit. `[VERIFIED source: "a non-injective function itself
  doesn't inherently require energy dissipation — only erasing the history needed to recover inputs
  does"]` Logical and thermodynamic reversibility are **independent** ("logically irreversible but
  thermodynamically reversible" is possible).
- **No reset event.** The FRI verifier never overwrites `μ_n` in place; decimation
  `μ_n → μ_{n/2}` is a **RELATION between commitments**, not a physical memory reset — so no
  erasure event exists to price, even at the Bennett/computation level.

Therefore: the thermodynamic bound would attach ONLY to a *specific physical device* chosen to
realize the fold by irreversibly discarding the preimage bit while coupled to a bath — a **SEQUEL /
analogy-ledger object**, never a statement about the mathematical fold or the soundness argument.
Even there it is not forced (Bennett: reversible retention dissipates nothing), and the literal
floor is `~2.9e−21` J/K — ~20 orders below any real cost, thermodynamically negligible even where a
substrate exists; the corpus's "demands a floor" is **RETRACTED** (`ethereum_single_crystal_
directions.md D12`; Landauer framing tagged HEURISTIC, `machine_fluids_and_water.md L28`). `[VERIFIED
corpus]`

---

## 4. What the corpus already established (machine side) — and whether it settles this

The corpus has TWO separate, fenced Landauer uses, both already graded; neither settles "it IS
Landauer's principle" thermodynamically, and this adjudication changes neither.

- **Machine side** (`von_neumann_algebra_map.md §2` + `von_neumann_monoid.py` Part 3, cb7e017):
  each non-invertible **idempotent** generator (LOAD/STORE, `w∘w = w`, the U₃ flip-flop erasing
  PRIOR STATE) drops exactly **1.000 bit**; **unit** generators (INC, XOR0) drop **0.000**.
  `[MEASURED, reproduced this run]` + `[EXACT textbook: a finite monoid is a group iff its only
  idempotent is the identity]`. Scoped honestly as "a toy O–W-type accounting, not a new result."
- **Soundness / decode side** (`johnson_landauer_residual_entropy.md`): past the Johnson radius the
  decode is many-to-one; `log₂ Λ_max` is the residual entropy — simultaneously (i) the coding
  list-size, (ii) the min-entropy `H_∞`, (iii) security bits lost, and (iv) the residual
  ground-state entropy `S₀/(k_B ln2)` of a *genuine* circulant Dirichlet spin Hamiltonian
  (`S₀ = k_B ln Λ_max`, Pauling residual entropy). This identity is `[DERIV]`, tight.

**Is the machine's idempotent erasure the SAME object as the FRI fold's?** **No** `[FENCE]`. The
machine writes are **idempotent projections** (erasing prior state); the fold is a **non-idempotent
2-to-1 group endomorphism** (the norm, erasing which-preimage). They coincide only in the NUMBER
`log 2` (both happen 2-to-1), never in algebraic type, erasure event, or currency — treating the
shared "1 bit" as a shared mechanism would be a PUN, and the corpus explicitly refuses it
(`johnson_landauer §4`: "two different applications of the same principle; cross-reference, do not
conflate"; `von_neumann §6`).

**Does the corpus settle the question?** It settles that both sides share only Landauer's
**structural antecedent** (logical irreversibility ⟹ entropy), with currency = **soundness bits,
never joules** — the binding `[FENCE]`: "No literal heat… do not claim the prover or verifier
dissipates `kT·ln2`." It does **not** claim the thermodynamic law applies. Related meta-verdicts,
all standing: **Landauer × Krohn–Rhodes = PARTIAL / PRIOR-ART** (DeDeo 2011 = KR layering, no
thermodynamics — his "dissipation" explicitly non-thermal, footnote 17; Ouldridge–Wolpert 2023 =
invertible ⇔ zero-EP with per-step collapse cost, no semigroup; fusion is thin — cite, don't claim);
the **flip-flop-layer-count ⟹ per-step erasure-cost bound is KILLED** (`hologram §5` — KR counts
GROUP layers, the true bound is `log` preimage-island collapse; no theorem relates them).

Sharpening (not a correction): even the surviving structural antecedent — irreversibility ⟹ entropy
— is **Szilard/Shannon's**, not distinctively Landauer's; the uniquely-Landauer content is exactly
the absent `kT` bridge. The machine's "1.000 bit" is a Shannon-entropy contraction of the uniform
prior under a 2-to-1 map (predates Landauer, zero thermodynamic content); `S₀ = k_B ln Λ_max` is
Boltzmann's `S = k_B ln W` relabel, a counting identity.

---

## 5. PUN-GUARD bottom line (what to take away)

1. **`log 2` (the fold)** — genuine **logical irreversibility**, exactly 1 bit, and a genuine
   *shared object* with Ouldridge–Wolpert's `ln 2`. This is Landauer's **precondition**, not
   Landauer's principle. `[ANALOGY — cite-don't-claim; PARTIAL-ANALOGY]`
2. **`log p` (norm rigidity)** — a p-adic-valuation-vs-archimedean **soundness slope** (field-size
   arithmetic, no bath, no state count); `log p ≠ log 2`, exceeds the 2-to-1 erasure ceiling by
   ~200×. Shared word only. `[PUN]`
3. **soundness probability (per query/fold)** — dimensionless **hypothesis-testing + union-bound
   bits**, direction inverted (acquisition, not erasure). Shared words only. `[PUN]`
4. **The physical bound `kT·ln2`** — **NOT-APPLICABLE** to the abstract verifier (fails
   preconditions i–iv; Bennett: non-injective ≠ erasure; decimation is a commitment relation). It
   applies only to a hypothetical physical device (SEQUEL grade), where it is neither forced nor
   non-negligible. `[VERIFIED / FENCE]`
5. **The one `[DERIV]` object** — `log₂ Λ_max = S₀/(k_B ln2)`, the residual ground-state entropy of
   a real spin Hamiltonian — is genuine but **fenced**: currency = soundness bits; "erasing it costs
   `kT·ln2`" stays `[ANALOGY]` pending physical instantiation. Not a license to read per-query/
   per-fold cost as thermodynamic.

**One sentence for the paper (admissibility rule, §4):** the name "Landauer" is admissible only as
framing for the fold's logical irreversibility (exact `log 2`) and the decode's residual entropy
(`log₂ Λ_max`, currency = soundness bits) — **never** as a dissipation result about the prover, the
verifier, the fold, or the "log p" rigidity. Stated as verifier thermodynamics, "it IS Landauer's
principle" is a **PUN** and is REFUTED.
