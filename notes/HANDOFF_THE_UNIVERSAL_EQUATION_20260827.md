# HANDOFF — THE UNIVERSAL EQUATION (state and direction as of R626, 2026-08-27)

**The operative handoff for the merge-machine campaign (R586–R626).** Supersedes the working
lists of `SYNTHESIS_THE_ONE_MERGE_20260827.md` (R586–R604) and
`SYNTHESIS_THE_FOUR_LAYERS_20260827.md` (R605–R625), which remain the arc records together with
the round notes `PRIZE_PROOF_ROUND586..626` and `experiments/r586..r625_*`. `CHAIN.md` is the
banked ledger through B187; **R586–R626 are not yet banked as B-items** — that banking is a
pending task, to be done only on instruction. Scope constraint for the paper, fixed by the user:
**digital/ultrametric only — no masses, no counting, no archimedean input anywhere** (the
toolkit already satisfies this).

---

## I. The state in one paragraph

The safety side of the prize is organized as a Merkle tower over the 2-adic ball tree
(addresses = merge history, `out = 2·in + selector`; the transfer lemma = soundness of a
three-input adder STARK; FRI = register halving, AIR = carry transition). Its entire
`j = 3` residue reduces to **one equation shape at every node of the tower**,

> ### `σ₃(f) = f·K + λ·Z`

(`f` the node's indicator, `K` the local combined Frobenius carry, `λ ∈ 𝔽₂` the deep-line
defect), with one-line consequences: `σ₃` is a filtered automorphism so **`K` is a unit**; the
chain-ring split `f = w^v u` separates depth (free) from the unit equation
`K = (1+x+x²)^v·(σ₃u/u)`; and **balls are the monomial solutions** (`σ₃f/f` monomial ⟺ the
support is affine-`⟨3⟩`-invariant; `⟨3⟩` permutes cosets of every scale). The Boolean phase is
this equation's first digit (classified: co-balls with a half-ball cherry defect — complete at
`h = 16`, verified 40/192/864 at `h = 16/32/64`), the kill layer is its second digit
(`[LIN]` = the halved signed record through the folding homomorphism
`π: ℤ[ζ] → 𝔽₂[ℤ/(h/2)]`; kernel classes = the window `ρ ≡ 3β (mod 2^a)`, proved; certifier
values = ternary shadows `3c` / `3μ` / R614's law, proved/proved/measured). **Every known
stratum of the collision habitat is proved or measured dead at the second digit**; the deep
sign phase is empty on the known habitat.

## II. THE TARGET — the realization theorem

> ### **A `σ₃`-coboundary equals a carry only for affine-`⟨3⟩`-invariant supports up to one cherry; and on those, the second digit is odd.**

This single statement subsumes the three open items of the tower: the exhaustion lemma (EXH)
of R626 (both-proper children insoluble), the co-ball law's completeness beyond `h = 16`, and
the unification of the certifier value laws. **The direction:** match the two sides digit by
digit along one filtration — a coboundary's digit at scale `d` is determined by `u mod
w^{d+1}` (multiplicative side), a carry's by the support's balls at scale `d` (quadratic side);
the anti-chain forces ball structure scale by scale, the cherry (Frobenius-invisible,
half-depth) is the unique slack, spendable once. The first two digits of this matching are
already theorems (the mass sieve / digit-0 systems; the mod-8 and `[LIN]` layers). The proof
style that works, demonstrated four times (R612, R614, R624, R625): **measure the answer,
extract the structural pattern, prove guided.**

## III. The proved inventory (pointers)

**Machine:** merge biconditional (R586); addresses = merge history, ultrametric coproduct
(R607); adder STARK, carry dichotomy, five-state cheat calculus (R608–609); accounting ladder
+ general ladder theorem (`F = N−2N⁻` the only invariant line) (R610, R613).
**Equation:** the ternary collision equation `e₁(3S) = e₁(S)(e₂+e₁(2S))` ⟺ Boolean phase; unit
cofactors on the `⟨3⟩`-orbit (R616); the co-form/flatness condition with the `m³` correction
(R619–620); the universal node form (this handoff, from the R626-following distillation —
**not yet in a round note; write it up first**).
**Classification (layer 3):** co-ball law, census-complete at 16 (R615, 617); matched-depth
web: overflow equality (one-bit state), budget line, cherry slack (R621); trichotomy +
condition family `C → V → Z` stabilizes in two steps + bases (R626). **Open: (EXH).**
**Kill (layer 4):** second-digit formula `V ≡ Σδ_r/2`; folding homomorphism; closed-form
records via Gaussian binomials at `ζ` (`q^h−1 = −2`); interval record at max depth `h−1`
(R622); kernel window theorem `ρ ≡ 3β (mod 2^a)` proved (R625); family kill complete
(R590+R612+R614); complement kill (R621+R624; one flagged partition count); middle scales
measured-dead, certifier `= 3μ` (R625). **One-bracket conjecture exhaustive at `n = 32`: zero
core deaths (R611)** — on the core, single brackets never die.

## IV. Open items, in order

1. **The realization theorem** (§II) — the campaign's single remaining mathematical statement
   for terminal `j = 3`.
2. **The `3μ` value derivation** (middle scales; via the source principle — the defect's second
   record pays — and the folding homomorphism; template R624 §2).
3. **`δ_{h/2}(e₃(I)) = −(h²−4)/12`** (one R612-style partition count; completes R624).
4. **Odd records `j = 5, 7`**: Newton mod 2 gives `e₁(5S)`-type equations; the whole four-layer
   template is expected verbatim (R616 §3).
5. Outside the tower (unchanged, believed bookkeeping): the assembly document (B151's item)
   and the per-prime finite check; the banked pre-R586 ledger (B147–B187) carries that side.
6. Housekeeping: bank R586–R626 as B-items when instructed; the two flagged numerical
   confirmations are in `experiments/` patterns ready to extend.

## V. Method notes for the successor

- **Filters (proved, use as vetoes):** any argument must be Galois-equivariant (R599); the
  merge identities pin but never refute — configuration data (positivity, bottoms, distances)
  must enter (R600); parity shadows of the one death always collapse (R606, R613) — expect
  every new "mod-2 pin" to be vacuous until shown otherwise.
- **Coordinates matter more than force:** every subcase explosion in this arc signaled wrong
  coordinates, and the fix was always a reframe (merge → equation → co-form → universal form).
  If cases multiply, stop and re-coordinate.
- **Corrections ledger habit:** seven corrections were caught and owned in-arc (R605/6 pin;
  R610/13 sharpening; R611/13 F-tower; R615 converse; R619/20 `m³`; R624/25 base rule; R626
  "bounded" optimism). Verify hand algebra numerically at the first opportunity; the
  measure→pattern→prove loop is the arc's engine.
- **The vocabulary is total:** every object is simultaneously a tree operation, a protocol
  component (FRI/AIR), and a valuation statement. The paper should be written in that fused
  language; the digital-only constraint is already met.

**The prize is not proved.** Distance at handoff: the realization theorem, three bounded
derivations (items 2–4), then assembly and the per-prime computation.
