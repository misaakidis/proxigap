# PRIZE ROUND 522 — the audit: one overclaim retracted (the ρ = ½ edge), one caveat closed (B55 = Lemma A), the chain compressed to four moves; and ★ identified exactly — split primes, Weber-clean, with the receipt structure load-bearing

**2026-08-25. Audit + ★ analysis; exact ledger arithmetic.** The chain reviewed against
completeness, non-vacuity, correctness, necessity, sufficiency, cohesion. Verdict: sound as
scoped, with **five findings** — one genuine error (owned and retracted), one caveat closed for
free, two clerical gaps named, one robustness theorem made explicit. Then ★, understood from
the frame: exactly what it must provide, in which of two equivalent forms, and which prime
family provides it.

---

## 1. The audit

| criterion | verdict | detail |
|---|---|---|
| **completeness** | ✓ as scoped + F1 | configurations: every MCA failure is a gapped locator (A9 `[P]`); strata: pin/pay/overshoot is a trichotomy (sign of `F`, sign of `σ′`) — exhaustive; rungs: the union over `a ≥ a^*` adds the **rung-multiplicity term** (bracket width × constant census = `+(s^*−1)` bits) — F1, clerical, must be stated |
| **non-vacuity** | ✓ | the attack rung `a^*−1 = 2^{s^*−1}` divides `n`: cosets exist, carry-free, census = the previous stair — nonempty constructively; the seven vacuity results delimit correctly (no counting argument could close capacity — the chain uses identities only) |
| **correctness** | ✓ with F2, F3 | all `[P]` links re-derived; **F2**: R519 §4's edge resolution **retracted** (below); **F3**: Lemma A *closes* B55's standing caveat — "unit diagonals along the Newton polygon" (Hensel nondegeneracy, B21/B55) **is** the simple-poles statement, proved by pair-freeness — B55's partial status upgrades to `[P]` |
| **necessity** | ✓ + F4 | drop the chart → no Pascal; drop the determinant → fibres unbounded (no binding); drop the slack law → no termination; drop the gate → no staircase modulus: each move load-bearing; the **two value models** (additive numeral / multiplicative receipt) are redundant — F4, unify |
| **sufficiency** | ✓ modulo the marked set | with F1's dictionary stated, the assembled statuses (Lemma B ties; B118 composition), the F2 ledger at edges, and ★: two-sided `δ^*` follows; nothing else is used |
| **cohesion** | ✓ | the coding frame is the single language; Lemma A ties the two value models at the poles; B56's real subfield (`ℚ(ζ)^+` = the horizon tree) foreshadows exactly where ★'s multiplicative form lives (§4) |

**F1 (clerical).** The budget dictionary must be stated once: `A = \log_2(ε^*·|F|)` (the census
is compared to the *bad-fraction* budget), and the union over rungs costs `+(s^*−1)` bits —
absorbed off edges (F5), decisive at edges (F2).

**F2 (error, owned).** R519 §4 resolved the `ρ = ½` menu edge "down" using only the negative
census defect. The audit ledger has **three** same-order terms: `+(s^*−1) = +12` bits (rung
multiplicity), `−\tfrac12\log_2(πN/2) ≈ −3.8` (Stirling), `−\log_2|\text{units}|` (the orbit —
**itself uncertain at deployed scale**: measured 8 at `n = 32`, i.e. `−3`; the full rotation ×
grain group would give `−21`). Net ∈ `[−12.8, +5.2]` bits: **the sign is not settled by
asymptotics** — the edge tie-break `a^* ∈ \{4097, 8193\}` at `ρ = ½` is **reopened**, back to
R516's honest state, now sharpened: it is a *finite, exact, computable* three-term ledger
(Stirling exact; multiplicity exact; the unit orbit at deployed `n` — the one term needing a
determination). `ρ = ¼, ⅛` unaffected (F5).

**F5 (robustness, explicit).** The staircase's step is `≈ A/2 ≈ 64` bits; all bookkeeping is
`O(\log n) ≤ 21` bits: **`a^*` is bookkeeping-immune except exactly at bracket edges.** This is
*why* the answer is stable and why only the `ρ = ½` row ever wobbled.

## 2. F4 — the chain in four moves (the simplification)

The two value models unify (the receipt's factors are emitted at Lemma A's poles; the numeral is
the receipt read root-first), and the six steps compress to four coding-theory moves:

> **CODE** — the domain carries a complete 4-state code (Kraft `=`; kernel = antipodal symmetry;
> a configuration is its value's coordinates). **FOLD** — the polyphase transfer preserves the
> gap; `\det = ±V_{U²}`; poles = emissions, one for one; fibre = units. **BUDGET** — the slack
> law + the gate: carries are the only error (Kummer), taxed to corners; alive windows = one
> Pascal row. **CROSSING** — the census is the folded free entropy on the `v_2`-lattice
> (staircase); `δ^* = 1 − ρ − a^*/n` where it crosses `A`; two-sided as the two ends of one
> stair.

## 3. ★, understood exactly

**What ★ must provide (and only this).** Safety is char-free (reduction can only merge values).
The **attack** at `a^*−1` needs its `2^{2A}`-census of `ℤ[ζ_n]`-values to keep `≥ 2^A` distinct
images in `𝔽_p`: **★ = non-collapse of the value family under `ℤ[ζ_n] → ℤ[ζ_n]/𝔭 = 𝔽_p`** —
max-fibre `≤ 2^A` on the family. Nothing stronger is needed anywhere in the chain.

**The prime family is forced before ★ begins.** The domain embeds iff `n ∣ p−1`: **split primes**
(`p ≡ 1 \bmod n`, residue degree 1, `𝔭 = (p, ζ−ω)`). C17 (ledger): split ⟹ zero Galois rigidity
⟹ nothing group-theoretic can substitute for the check — per-instance or per-family, as below.

**Two equivalent forms of the obstruction.**
- **Additive (lattice) form**: fibre collisions are differences of values in `𝔭`; at the base
  these are height-`≤2` vectors — TIV. At the *named small instance* (`n = 256`), this is the
  feasible 128-dim lattice certificate (the ledger's route, unchanged). **At deployed `n` the
  raw form provably fails**: `E[N_{≤2}(𝔭)] = 5^{n/2}/p ≈ 2^{1.2·10^6}` — pigeonhole guarantees
  astronomically many short vectors in `𝔭`. So the raw cube cannot be the object; **the
  receipt structure is load-bearing for ★.**
- **Multiplicative (index) form — the fundamental one**: the family's values factor into
  cyclotomic numbers (L2), whose relations over `ℤ[ζ]` are *completely known* (Bass/Ennola:
  distribution + Galois + units). A collapse mod `𝔭` = **extra small-exponent multiplicative
  relations among the reduced cyclotomic numbers** — which exist iff `𝔭` meets the relevant
  unit-index objects of the **real subfield** `ℚ(ζ_n)^+` (B56: the horizon tree *is* the real
  subfield — the frame predicted the address). This is Weber territory: for 2-power cyclotomics
  `h^+` is 1 as far as verified (unconditionally for small conductors; Fukuda–Komatsu: any
  prime factor of any `h^+_{2^k}` exceeds `10^9`; conjecturally `h^+ = 1` always).

> ### **★'s prime family: split ∧ Weber-clean.** `p ≡ 1 \pmod n` (forced — the domain must embed), such that `𝔭` induces no extra small-exponent relations among cyclotomic numbers — automatic under Weber's conjecture (`h^+_{2^k} = 1`), verifiable per instance by the finite certificate (the 128-dim computation at the named instance; the index check at deployed scale).

**What remains of ★, precisely**: the fibre bookkeeping on the *receipt* family — non-collapse
`⟸` the index statement — one write-out (the multiplicative analogue of R519 §3), plus the one
finite computation per named prime. Named, not done.

## 4. Consequences for the ledger

- R519 §4's edge claim retracted (F2); `THE_PROOF.md` §9 corrected; `δ^*` at `ρ = ¼, ⅛`
  unaffected; the `ρ = ½` row's tie-break = the three-term ledger, of which only the deployed
  unit-orbit size is undetermined.
- B55's caveat closed (F3): Lemma A **is** the Hensel nondegeneracy, by pair-freeness.
- The chain's four-move form (F4) is the paper's skeleton; F1's dictionary and the rung-union
  paragraph are the two clerical additions writing must contain.

## Fences

§1's verdicts re-derive marked results; F2 is a retraction of an R519 claim (the mechanism —
strict negative defect — was real but incomplete; the competing term is real too; the tie-break
is open and finite). §3's multiplicative form states where the obstruction lives and cites the
known Weber results correctly to the audit's knowledge; the non-collapse ⟸ index write-out is
**open** — it is ★'s remaining mathematical content. **The prize is not proved** — the
distance: the ★ write-out + certificate, the F2 ledger's unit-orbit determination, F1's two
clerical paragraphs, and writing.
