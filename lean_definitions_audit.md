# Audit: do the Lean definitions capture the right math objects for the challenge and FRI?

*2026-07-19. Correctness review of the **definitions** underlying the reduction
Lean proofs — not the proof steps (Lean's type-checker verifies those once a
module compiles), but whether each defined object actually **equals** the object
ePrint 2026/680 / FRI means, and whether any constraint was silently dropped.
Worked against the note's transcription of 680 + the prize-talk transcript
(`notes/boneh_transcript.md`); the 680 PDF 403s from this machine, so items
needing the PDF are flagged in §6. Tags: ✓ faithful; ⚠ verify against PDF;
[scope] acknowledged limitation.*

## 0. Build / axiom finding (prerequisite to any "machine-checked" claim)

`Proxigap/LineDecoding.lean` (committed `96a0a03` as "B2⁺ machine-checked") **did
not compile**: `omit [DecidableEq F] in` sat between the
`mcaBadFracProx_eq_zero_of_near_codeword` docstring and the theorem (a docstring
must be immediately followed by the declaration). No `.olean` was produced, so
the **entire line-decoding reduction was not actually machine-checked**. Fixed
(`47752e0`, omit moved before the docstring); module builds clean, 0 warnings.
Scan of all `Proxigap/*.lean` found no other instance. All reduction-spine
theorems then verify with the **standard three axioms only**
(`propext, Classical.choice, Quot.sound`) — no `native_decide`, no `sorry`:
`mcaErrorLE_of_lineKernel_sharp`, `mcaErrorLE_of_lineKernel_main`,
`mcaBadFrac_le_of_scalar` (B2), `mcaBadFracProx_eq_zero_of_near_codeword` (B2⁺),
`twotier_pairAgrees` (B9⁺), `newton_majorization`.

## 1. The objects are the right ones (Lean ↔ 680)

| Object (Lean) | 680 | Faithful |
|---|---|---|
| `relDistOn` / `relDist` (`Basic`) | Def 2.3 (`Δ_T`, `Δ`) | ✓ fractional Hamming; `T=∅ ↦ 0` convention noted |
| `RSCode F L k` (`Code`) | Def 2.11 | ✓ evaluations of `deg < k` polys; dim `k`, rate `k/n` |
| `IsSmoothDomain` (`Code`) | Def 2.12 | ✓ coset of a `2^t`-order subgroup |
| `interleave C m` = `C^{≡m}` (`Code`) | Def 2.9 | ✓ each of `m` rows a codeword, alphabet `α^m` |
| `listSize` (`Code`) | Def 2.8 (`\|Λ(C,δ,f)\|`) | ✓ |
| `ListBoundHolds` (`Challenges`) | list grand challenge | ✓ `\|Λ(C^{≡m},δ)\| ≤ ε·\|F\|` |
| `caBadFrac` / `CAErrorLE` (`Agreement`) | Def 4.1 (CA) | ✓ distance-based, thresholds `δ_fld,δ_int` |
| `mcaBadFrac` / `MCAErrorLE` (`Agreement`) | Def 4.3 (MCA) | ✓ shared-`S`, per-`γ` |
| `PairAgreesOn` (`Basic`) | `Δ_S((f₁,f₂), C^{≡2}) = 0` | ✓ |
| `zeroSet f₂` = `Z(f₂)`; `sporAgr`/`persAgr` | line dichotomy | ✓ off-`Z` at `γ` / on-`Z` |
| `LineKernel` (`LineDecoding`) | B1–B3 packaging (Thm 4.22 input) | ✓ cluster+persistent `ncard` bounds |

## 2. Subtle faithfulness points — where a dropped constraint would hide

- **MCA uses the *same* `S` for point and pair.** `mcaBadFrac` bad event is
  `∃ S, (1−δ)·n ≤ |S| ∧ AgreesOn C S (f₁+γ•f₂) ∧ ¬PairAgreesOn C S f₁ f₂` — the
  pair must fail on the **same** `S` the point is close on. This is the exact
  constraint separating MCA (strong) from CA (weak); dropping it silently
  degrades MCA into CA. **It is present.** ✓
- **`(S,δ)`-closeness is exact agreement on a large `S`, not merely `Δ(f,C)≤δ`.**
  `SCloseTo` = `|S| ≥ (1−δ)n ∧ AgreesOn`. Equivalent to distance-closeness, but
  it carries the *witness* `S` the extractor needs — the def keeps it. ✓
- **CA and MCA are genuinely different objects.** `caBadFrac` uses `CloseTo`/
  `PairCloseTo` (distances); `mcaBadFrac` uses `AgreesOn`/`PairAgreesOn` (shared
  `S`). Not conflated. ✓
- **`∀`-line, `∀`-δ.** `MCAErrorLE C δ ε := ∀ f₁ f₂, mcaBadFrac ≤ ε`, at every
  `δ` — matches the relation theorem holding above Johnson (no hidden `δ < J`). ✓
- **The reduction is a genuine, non-vacuous conditional.**
  `mcaErrorLE_of_lineKernel_sharp : LineKernel C δ t Nb Lb → MCAErrorLE C δ
  ((Nb·⌊n/(t+1)⌋ + n·Lb)/|F|)` — the hypothesis is a satisfiable property, so the
  theorem is not vacuously true; it says "kernel bounds ⟹ MCA bound," which is
  the reduction. ✓

## 3. The one genuine scope constraint — and it is the FRI answer

**The MCA reduction is arity-2 (lines `{f₁+γf₂}`).**

- **For FRI this is exactly right.** A FRI fold is even/odd, `f₁ = r_e`,
  `f₂ = r_o` — arity-2 — so lines *are* FRI. Nothing is missing at the object
  level for FRI.
- **The general challenge/protocol batches `>2` polynomials** via powers of a
  random `γ`, which is a **degree-`d` curve**, not a line (transcript: "curve
  decoding comes up as soon as you batch more than two words"). Curve machinery
  exists (`CurveDichotomy`, `d·n+1` replacing `n+1`) but the full curve reduction
  is less complete than the line one. [scope] — line-MCA is FRI- and
  MCA-challenge-faithful; higher-arity batching is curves.

## 4. FRI-specificity: correct by *instantiation*, not baked in

The reduction is deliberately **code-agnostic** — `MCAErrorLE` does not require
smoothness, nor that `(f₁,f₂)` be an even/odd split. This is *correct*:
MCA-for-all-lines ⊇ the specific FRI line, so instantiating with `RS` on the
smooth fold-domain yields FRI-round soundness. The FRI-specific structure (domain
closed under `x↦x²`, clusters supported on the antipodal locus) lives in
`notes/rung_theorem.md` / `Rung.lean` / `CurveDichotomy.lean` and enters at
instantiation — **not** a missing constraint. The honest consequence:

> The reduction is proved; **FRI safety additionally needs the kernel to hold for
> the smooth domain — the open conjecture.** The general `MCAErrorLE ← LineKernel`
> is machine-checked; `LineKernel` for a smooth-domain RS code is not proved.

## 5. No wrong object / dropped-constraint found

Nothing in the core definitions is a wrong object or a constraint dropped in a
way that breaks correctness. The same-`S` MCA constraint (§2) — the most
load-bearing and easiest to lose — is present; the interleaved code, list, CA,
and RS objects match their 680 definitions.

## 6. Items to verify against the actual 680 PDF (worked from the transcription)

1. **Def 4.3's exact quantifier on `S`.** We use "`∃ S` per `γ`" (matching the
   extractor's per-challenge error set and the note's transcription). This is the
   *conservative* reading (a larger bad set ⇒ a stronger guarantee), so proving
   `MCAErrorLE` this way cannot over-claim safety. If 680 instead fixes `S` to the
   nearest-codeword agreement set, confirm ours is not subtly different. ⚠
2. **The list-challenge budget field.** We use `ε·|F|` with `F` = the RS field
   (as 680 states the challenge). The protocol's actual charge is
   `|Λ|/|challenge field|` (Lemma 2.21), which may be an *extension*; ensure
   downstream instances do not silently swap `|F|` for the wrong field — exactly
   the ledger-mixing the rs-mca Paper C warns about. ⚠
3. **`C^{≡2}` distance convention** used by `PairAgreesOn` vs Def 2.9's column
   metric (a column differs if any row differs). Our `PairAgreesOn` is exact
   agreement on `S`, so `Δ_S = 0` is unambiguous; the ⚠ is only for the
   *distance* (`PairCloseTo`) side of CA, where the interleaved relDist must be
   the column metric — `PairCloseTo` uses `relDist (fun i => (f₁ i, f₂ i)) …`,
   which is the column metric. ✓ (recorded here for completeness).

## Bottom line

The math objects are the right ones and defined faithfully to 680; the
load-bearing MCA constraint (same-`S`) is present; FRI is the arity-2 line case,
correctly the general reduction instantiated. The only real scope limit is
`>2`-batching (curves). Two conventions (§6.1, §6.2) are worth a final check
against the PDF. The reduction is proved as a conditional on the kernel; the
smooth-domain kernel it instantiates against remains open.
