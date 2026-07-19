# Reply to reviewers: what changed after the specialist pass

*2026-07-20. Response to the Lean-track review ("Layer 1 is a theorem modulo
write-up leans on unwritten E4"; "the FKM verbatim fit is the real linchpin and
it's expert-review-pending") and to the second reviewer's P6/admissibility
findings. Their diagnosis was right; here is what the follow-up work did to each
point.*

## 1. "The FKM fit is the single point of failure, expert-review-pending"

**Acted on directly**: I read FKM's source rather than the corpus paraphrase, and
then attacked the fit as a specialist would (`M1_gap62_fkm_source_read.md`,
`specialist_review_layer1.md`).

**What the source read established** (this is the part the corpus did not have):

- Prop. 1.1's quotation in `lit_sweep16_validation_fkm_fit.md` is **verbatim
  correct**;
- the **multi-sheaf case is covered** — FKM §2's Def. 2.1 ("generous tuple") +
  Lemma 2.4 + Thm 2.10. The corpus had only Prop. 1.1, which is *conditional*;
  the §1 corollaries are single-sheaf, so this was a genuine hole;
- **"bountiful" is not required.** Def. 1.2 demands `G_geom = SL_r` exactly, which
  our non-trivial determinant violates. §2 needs only "generous", whose
  condition (2) is satisfied by `SL₂ ⊂ GL₂` with `𝔰𝔩₂` simple — FKM confirm this
  in Example 2.3(3) ("`G_0` **containing** `SL_r`");
- **A0's cross-moment computations are exactly FKM's Remark 2.2 checks** — the
  prescribed practical form of Def. 2.1(4). That programme was well-aimed, not
  ad hoc;
- **Thm 2.10 *is* our tensor** `⊗(𝓕_i^{⊗m_i} ⊗ D(𝓕_i)^{⊗n_i})`, and with `𝒢`
  trivial it yields the parity criterion. So the Goursat argument is **citable**,
  not something to reconstruct.

**What the specialist attack found.** Three probes, and after correction, **zero
surviving problems**:

| probe | outcome |
|---|---|
| `G_geom ⊇ SL₂` — attacked via the `FT([2]_*)` structure that manufactures Salié sheaves | **attack failed** (`M₄ ≈ 2` uniformly incl. `j = d/2`) |
| `det 𝓕_j` off by a factor 2 | **refuted** — see §2 |
| `j = d/2` needs `ξ`-relative normality | **withdrawn** — that clause is `r ≥ 3`; we are rank 2 |

**Revised position on your linchpin**: the fit's *statement* is correct, the
multi-sheaf hypothesis has a published home, and three attempts to break the
hypotheses failed. **What remains is bookkeeping, not a gap** — specifically a
determinant square-root twist to land formally in the self-dual `Sp₂` branch.
That is a materially different situation from "plausible, unverified", though it
still is not a specialist's signature.

## 2. "E4 is the linchpin and it isn't written" — its *form* is now confirmed

You are right that `a0_closures.md`'s C1 and C2 both open "By E4…" while E4 is
`[MEASURED exact; DERIV via stationary phase — to be written]`, and that "modulo
write-up" was carrying it.

**I flagged E4 as likely *wrong*, then computed it and was refuted.** From
completing the square, `ψ(−1/4t)` is a rank-1 factor of the *whole rank-2 sheaf*,
so `det(𝓛⊗𝓗) = 𝓛^{⊗2}⊗det𝓗` suggested the determinant's wild part should be
`ψ(−1/2t)`, not A0(3)'s `ψ(−1/4t)`. Computed via `det = (T² + T⁽²⁾)/2` over
`𝔽_{p²}`:

| `p,d` | `α = −1/4t` | `−1/2t` | `+1/4t` | no wild |
|---|---|---|---|---|
| 41,8 | **0.0000** | 1.3380 | 1.1887 | 1.3380 |
| 97,16 | **0.0000** | 1.4148 | 1.3324 | 1.4148 |

(spread of `f(t₁)f(t₂)/f(t₁t₂)`, which is constant iff the model holds; purity
`‖det|−p‖ ≤ 8·10⁻¹³` throughout.)

> **A0(3)/E4's stated form is CONFIRMED**, and the selection rule derived from it
> stands. `det FT([2]_*L)` supplies the compensating `ψ(+1/4t)`.

**So E4 still needs writing — but the risk profile has changed**: it is no longer
"unwritten *and* unverified", it is "unwritten, with its stated form
independently confirmed and one specialist attack on it refuted."

**A possibly easier route than stationary phase**: `specialist_review_layer1.md`
§1 shows `𝓕_j ≅ (rank-1 twist) ⊗ FT_ψ([2]_*L_{ρ^j(x−1)})`. Determinants of
Fourier transforms have known formulas (Katz/Laumon), so E4 may follow from those
rather than from a stationary-phase computation. **Recommend trying that first.**

## 3. "Commit subjects run ahead of the ledgers"

Accepted without reservation, and it applies to my own changelog worse than to
the ones you reviewed. Git history cannot be rewritten, so
`fold_moment_recursion.md` §19.2 now carries a **correction table** mapping each
over-strong commit subject to its corrected status — e.g. `cac7042` *"the √p wall
is CLEARED"* → **retracted**; `5ae1552` *"FKM's hypothesis holds"* → **retracted**.

Independent confirmation that this was the right worry: an adversarial review of
my direction-(b) work found **round 6 entirely vacuous** — `R_top = D_top`
exactly at all 12 points, making `slack ≤ 1` a forced identity — plus six further
overstatements. All corrected in §20. Its summary matches yours: *"the
computations hold; the interpretations are where the errors are."*

## 4. On the second reviewer's P6 finding

I agree with the diagnosis and did **not** retag unilaterally: `properties_of_V.md`
is shared, the finder searched the tracked corpus and knows whether the locator
correspondence `f = −S_z` has a written proof, and they offered to either retag
or write it. **My view: retag to `[MEASURED]` now**, and treat the locator
correspondence as a genuine (short) obligation — it is the bridge from (V)'s ℓ∞
consequence to the actual list challenge, so "provable" really does need to
become "proved."

## 5. What I'd flag back

**My own reliability in this exchange.** Of three specialist findings, **two were
wrong** (the determinant, and §5's consequence), both interpretive errors, while
every underlying computation held. That is consistent with the pattern you
identified. **Weight the structural observations above the inferences**: the
`FT([2]_*)` identification, the GOS rank proof, and the exact involution identity
`T_{d/2}(−t) = χ₂(−1)conj(T_{d/2}(t))` are the parts worth keeping.

**Your offer (item 4) is well-targeted.** Machine-checking the paired-class
`√(p−1)` norm identity would harden exactly the base case an expert checks first,
and it is now more valuable than before: §6.1's determinant computation and the
`M₄` monodromy check are both *numerical* corroborations of A0, so a Lean'd
control on the same objects would be the natural third leg.
