# The 680 p-quantifier, read at source — the ESCALATION-BLOCKING item resolved

*2026-07-21, late session. Answers the blocking escalation of `heights_and_the_window.md`
§7(f) / commit `4e6c52c` ("the ePrint 2026/680 p-quantifier decides whether covered strips are
challenge cells or adjacent theorems — read the 680 PDF's formal statement"). Everything here
is [VERIFIED at source] against the paper's own text; extraction: `pdftotext 2026-680.pdf`.*

---

## 0. A correction first: the local PDF is genuine

`SESSION_2026-07-21_heights.md` §Open records "local md5-named PDF is an unrelated 2023 scan
(external fetch pending)". That was true of *that session's* copy, **not of the repo's**:
the repo file `2026-680.pdf` is the genuine Arnon–Boneh–Fenzi paper — title page reads "Open
Problems in List Decoding and Correlated Agreement, Gal Arnon (Bocconi), Dan Boneh (Stanford),
Giacomo Fenzi (EPFL), July 6, 2026", abstract names the Proximity Prize, contents match the
680 structure the corpus cites (§3 list decoding, §4 MCA, §6 the toy protocol, Construction
6.9). No external fetch was needed. **[VERIFIED at source]**

## 1. The challenge statements, verbatim

**Grand MCA challenge:** "We are given a Reed–Solomon code C := RS[F, L, k] defined over some
smooth evaluation domain L ⊆ F. The code has constant rate, and in particular the rate
ρ(C) := k/|L| is one of 1/2, 1/4, 1/8, 1/16. For a given ε\*, say ε\* = 2⁻¹²⁸, determine the
largest δ\*_C ∈ [0,1] such that ε_mca(C, δ\*_C) ≤ ε\*, assuming |F| is sufficiently large so
that such a δ\*_C exists." Resolution requires "a proof that for all δ > δ\*_C we have
ε_mca(C, δ) > ε\*" — i.e. **both** the upper bound and the matching failure above it.

**Grand list decoding challenge:** same code; "for a given ε\*, say ε\* = 2⁻¹²⁸, and a
constant m, determine the largest δ\*_C such that |Λ(C^{≡m}, δ\*_C)| ≤ ε\*·|F|, assuming |F|
is sufficiently large so that such a δ\*_C exists." And: "we do not need an efficient list
decoding algorithm; we are only interested in the value of δ\*_C."

## 2. The quantifier sentence — the decisive scope statement

> "Ideally we could determine this δ\*_C for every Reed–Solomon code RS[F, L, k], namely, for
> every choice of F, L, and k. **However, we are mostly interested in determining δ\*_C when
> L ⊆ F is a smooth domain, k ≤ 2⁴⁰, and |F| < 2²⁵⁶.**"

So the "sufficiently large |F|" clause exists only to make δ\*_C well-defined (|L|/|F| < ε\*
etc.); the **declared interest box is k ≤ 2⁴⁰, |F| < 2²⁵⁶** — not the deployed 31/64-bit
fields specifically, and not unbounded p either. δ\*_C is per-code ("Ideally … for every
choice"), so a theorem holding for *some* admissible (F, L, k) inside the box is a statement
about challenge cells, not merely an adjacent asymptotic.

> **⚠ CORRECTED (same day, by the adversarial audit — `audit_norm_per_rung_PROMOTED.md` §4).**
> The §3 arithmetic below contains the corpus's recurring failure mode by name: a **units
> conflation** — the challenge's `k ≤ 2⁴⁰` is the RS *dimension*, while the theorem's `k` is the
> symmetric difference `|MΔM'| ≤ min(2m, n)` (log₂K ≈ 42.8 at ρ = 1/16), and the table below also
> **omits the ε\*-budget constraint** (`Λ ≤ 2⁻¹²⁸|F|` forces log₂p ≥ 128 + log₂(n·C(B,⌊B/2⌋))
> ≈ 172–175 bits, which binds *above* the phase threshold at mid-strip). Corrected margins:
> **~81–84 bits, not ~119** (per-rate: 84.4 at ρ=1/2 … 81.4 at ρ=1/16; γ\* = 0.082–0.084). The
> qualitative conclusion — the sharpened phase sits inside the prize box, the §8 constant does
> not — **stands**. Use the audit note's §4 table as the authority; the numbers below are kept
> for the record of what the audit corrected.

## 3. What this decides for the rigidity phase [DERIV — arithmetic below, superseded by the audit's corrected table]

Take ρ = 1/16 at the box ceiling k = 2⁴⁰, so n = 2⁴⁴, and γ in the open strip (B = 4 band,
γ ≈ 0.15):

| threshold | log₂ p needed | vs box |F| < 2²⁵⁶ |
|---|---|---|
| §8 flip recursion `(4/γ)(1 + ½log₂ n)` | ≈ 26.7 × 23 ≈ **610 bits** | **outside** (2.4× over) |
| norm-per-rung `(1/2γ)(1 + log₂ k)` [DERIV-UNVERIFIED] | ≈ 3.33 × 41 ≈ **137 bits** | **inside, ≈119 bits of margin** |

Smaller k widens the margin (at k = 2²⁰, ρ = 1/2: ≈ 70 bits needed). The m-resolved lens of
`positivity_fourth_class_and_m_lens.md` refines this further per min-weight; the flat-k row
above is the conservative reading.

**Consequence.** The ≈4× sharpening is exactly what moves the proved phase from *outside* to
*inside* the prize-declared box: if the norm-per-rung audit survives, there are challenge
cells (smooth domain, k ≤ 2⁴⁰, split p of ~140–256 bits) where `Λ_max = Λ₀ = O(1)` past
Johnson — with `Λ₀ ≪ ε*·|F|` trivially at these field sizes. Under §8's constant alone the
phase misses the box and the covered strips are adjacent theorems, exactly the distinction
the escalation asked for.

Two scope cautions that travel with this: (i) the challenges ask for the **largest** δ\*_C,
so a full resolution also needs the matching failure above δ\*_C (the corpus's KKH/Λ₀/attack
inventory is the relevant half); (ii) the deployed-field rows (2³¹, 2⁶⁴) are *inside the box*
too — the box does not privilege large p; a theorem needing 137 bits covers no 64-bit
deployment, and the phase-table rows for Goldilocks in `norm_per_rung_and_orbit_slices.md`
§2.4 remain the deployed-parameter statement.

## 4. Ledger

| item | tag |
|---|---|
| repo `2026-680.pdf` is the genuine ABF26 paper | **[VERIFIED at source]** |
| challenge statements as quoted in §1 | **[VERIFIED at source]** |
| interest box: smooth L, k ≤ 2⁴⁰, \|F\| < 2²⁵⁶; "sufficiently large" is well-definedness only | **[VERIFIED at source]** |
| list challenge: constant m, budget ε\*·\|F\|, no algorithm needed | **[VERIFIED at source]** |
| §8 constant misses the box (~610 vs 256 bits at ρ=1/16, k=2⁴⁰, γ≈0.15); norm-per-rung fits (~137 bits) | **[DERIV]** — one-line arithmetic, re-check welcome |
| norm-per-rung itself | **[DERIV-UNVERIFIED]** — audit in flight, nothing here changes that |
