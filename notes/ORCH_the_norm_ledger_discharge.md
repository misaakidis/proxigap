# THE NORM-LEDGER DISCHARGE: the `Z_j` obligation is CLOSED, for every admissible prime,
# unconditionally, by two new theorems. **Theorem A (the parity theorem): at `ρ = 1/2` the char-0
# vanishing strata are EMPTY at every rung — `σ_j(B) ≠ 0` for every `b`-subset `B ⊂ μ_u` and every
# `j` — because `b = 2^{κ−1}−1` is all-ones in binary, so `C(b,j)` is ODD for all `j` (Lucas), and a
# vanishing sum of an odd number of `2`-power roots of unity is impossible (the ring map
# `ℤ[ζ] → 𝔽_2`, `ζ ↦ 1`).** **Theorem B (the valuation bound): for every admissible `p` — including
# every norm-divisor prime — `Z_j(p) ≤ C(u,b)·log₂C(b,j)/log₂p`,** by taking the Galois-invariant
# integer `P_j = ∏_B σ_j(B) ∈ ℤ` and counting `𝔭`-valuations: each stratum member contributes `≥ 1`
# to `v_𝔭(P_j) = v_p(P_j) ≤ log_p|P_j|`. **At the prize rung `u* = 128`, `p ≥ 2^{147}`: the joint
# stratum obeys `J ≤ 2^{122.85}` (crude) or `2^{121.85}` (L²-refined), against an interior-sector
# budget slack of `2^{127.95}` — DISCHARGED with 5.1 to 6.1 bits of margin.** And an owned
# correction: my conflict-audit note overcharged the exposure by a factor `u` (the full-orbit
# contribution to `N` is `J`, not `u·J`) — the "4.7× multiplier vs 4.87-bit margin" tension was an
# artifact of that error and dissolves.

*Analytical round discharging `ORCH_the_conflict_audit.md` §1's obligation. All arithmetic
script-checked this round; the parity mechanism machine-verified at `u = 8, 16`
(`min_B|σ_j(B)| = 0.414, 0.047 > 0`). General statements first, prize instantiation after, per the
program's standing preference.*

---

## 1. THEOREM A — the parity theorem (char-0 strata are empty at `ρ = 1/2`)

**Theorem.** Let `u = 2^κ`, `B ⊂ μ_u` with `|B| = b`, and `j ∈ [0, b]` with `C(b,j)` odd. Then
`σ_j(B) ≠ 0` in `ℤ[ζ_u]`.

*Proof.* `Φ_{2^κ}(1) = 2`, so `ζ ↦ 1` defines a ring homomorphism `φ: ℤ[ζ_u] → 𝔽_2` (the residue
map at the ramified prime above 2). `σ_j(B)` is a sum of `C(b,j)` terms, each a product of `j`
elements of `μ_u`, hence each a `2^κ`-th root of unity, hence each mapping to `1`. So
`φ(σ_j(B)) = C(b,j) mod 2 = 1 ≠ 0`. ∎

*(Equivalently: every vanishing sum of `2`-power roots of unity has even length — the 2-power
Lam–Leung fact in its cheapest form — and `σ_j(B)` has odd length.)* By Lucas, `C(b,j)` is odd iff
`j ⊆ b` bitwise. **At `ρ = 1/2`, `b = u/2 − 1 = 2^{κ−1}−1` is all-ones, so EVERY `j` qualifies:
`Z_j^{char-0} = 0` at every rung of the flagship rate.** Stronger, for free: `σ_j(B)` is a UNIT at
the place 2.

**Consequences.** (i) The product `P_j` below is nonzero with no exclusions. (ii) The measured
`u=16` monomial stratum (`Z = 42` at `p = 17`) is 100% mod-`p` accident — **falsifiable
prediction: at `p ≥ 769` the 1-sparse syndrome count collapses to `0` exactly**, unless `p` lies in
the finite norm-divisor list (queued for the experimentalist's next wake; the `u=8` measurement
already showed `0` at four primes ✓). (iii) At `ρ ≠ 1/2`: `Z_j^{char-0} = 0` for all `j ⊆ b`
bitwise; the residue (`j ⊄ b`, `C(b,j)` even) is Lam–Leung-antipodal-structured and remains the
one un-discharged corner — flagged, `2^{u/2}`-scale expected, not proved.

## 2. THEOREM B — the valuation bound (accidents capped at every prime)

**Theorem.** Let `u, b, j` be as above with `C(b,j)` odd, and let `p ≡ 1 (mod u)` be any admissible
prime with `𝔭 | p` the prime of `ℤ[ζ_u]` fixed by the embedding `μ_u ↪ 𝔽_p`. Then

> **`Z_j(p) := #{B : σ_j(B) ≡ 0 mod 𝔭} ≤ C(u,b)·log₂C(b,j) / log₂ p`,**

and with the L² refinement, `≤ C(u,b)·log₂(M₂/C(u,b)) / (2 log₂ p)` where
`M₂ = Σ_B |σ_j(B)|²`.

*Proof.* Set `P_j := ∏_{|B|=b} σ_j(B)`. Every factor is nonzero (Theorem A), so `P_j ≠ 0`. The
Galois group of `ℚ(ζ_u)/ℚ` permutes the `b`-subsets of `μ_u` and satisfies
`τ(σ_j(B)) = σ_j(τB)`, so `P_j` is Galois-fixed: `P_j ∈ ℤ`, `|P_j| ≥ 1`. Each stratum member
contributes `v_𝔭(σ_j(B)) ≥ 1` and every factor is an algebraic integer (`v_𝔭 ≥ 0`), so
`Z_j(p) ≤ v_𝔭(P_j)`. Since `P_j ∈ ℤ` and `p` is unramified, `v_𝔭(P_j) = v_p(P_j) ≤ log_p|P_j|`.
Finally `|P_j| = ∏_B|σ_j(B)|` in any one embedding, bounded by `C(b,j)^{C(u,b)}` (triangle
inequality per factor), or by `(M₂/C(u,b))^{C(u,b)/2}` (AM–GM on `|σ_j|²`). ∎

**Remarks.** (i) The bound is uniform over ALL admissible `p` — norm-divisor primes included; the
adversary can choose which strata to populate but cannot beat the total valuation budget of a fixed
integer. (ii) The nonvacuity threshold `log₂ p > log₂C(b,j) ≈ b − ½log₂b` **derives the scaling law
of the banked empirical crossover `q* ≈ 2^{u/2+1}`** (both linear in `b = u/2`, matching to
`O(log u)` bits) — the pigeonhole crossover is a height/valuation phenomenon, now with a proof-side
counterpart. (iii) Measured bonus: at `u = 16`, `M₂/(C(u,b)C(b,j)) = 0.363` (off-diagonal
NEGATIVE) — the L² constant is conservative; not extrapolated to `u = 128`, noted only.

## 3. THE DISCHARGE — general form, then the prize

**General.** The spread theorem's interior sector (`c_1 = c_{b+1} = 0`) obeys
`N(c) ≤ spread(c)·C(u,b)/u + J(c)` where `J` is the joint vanishing stratum — a union of torus
orbits contained in `Z_j` for each supported `j`. By Theorems A + B, for any rate with the
supported `j`'s bitwise-contained in `b` (all `j`, at `ρ = 1/2`):

> **`N(c) ≤ (b−2)·C(u,b)/u + C(u,b)·log₂C(b,⌈b/2⌉)/log₂ p` for every syndrome and every admissible
> prime.** The second term is below the first whenever `log₂ p ≳ u·log₂C(b,b/2)/(b·u)`-ish — at
> `ρ = 1/2`, roughly `log₂ p ≳ u` — and the budget statement needs only the sum under `ε*|𝔽|`.

**Prize instantiation** (`u* = 128`, `b = 63`, `p ∈ [2^{147}, 2^{256})`):

| quantity | value |
|---|---|
| spread term `b·C(u,b)/u` | `2^{123.13}` |
| interior budget slack `2^{128} −` spread term | `2^{127.95}` |
| `J` bound, crude (`C·log₂C(63,31)/147`) | `2^{122.85}` |
| `J` bound, L² | `2^{121.85}` |
| **margin** | **5.10 / 6.10 bits** |

> **The `Z_j` obligation is DISCHARGED: the spread-theorem budget bound at the `δ*` rung holds for
> EVERY admissible prime — generic, norm-divisor, or adversarially chosen — with ≥ 5.1 bits to
> spare. The chain's `p`-uniformity is now complete at `ρ = 1/2`: no exceptional-prime channel
> remains.** Note the arithmetic coincidence that makes it work: the bound bites because
> `log₂ p ≥ 147 > 128 = u` — the prize's own field floor (from Lemma 4.16's existence threshold)
> is what closes its own exceptional-prime question.

## 4. OWNED CORRECTION to the conflict audit

`ORCH_the_conflict_audit.md` §1 priced the obligation as "`Z_j` inflation `< 4.87` bits" and
flagged the old track's `4.7×` multiplier as eating half the margin. **That arithmetic overcharged
by a factor `u`:** the full-orbit contribution to `N` is `J` (each stratum subset counted once),
not `u·J`. The true slack is `2^{127.95}`, the discharge margin is 5–6 bits, and the `4.7×`
multiplier comparison is moot at any magnitude near it. Banner added to the audit note.

## 5. Standing

**BIT-GAIN 0.0000** on banked bounds, but the chain hardens structurally: **the last prime-side
conditional on the spread theorem's budget statement is removed at `ρ = 1/2`.** The remaining open
perimeter of the whole upper half, restated: the sharp shell value (exact Pair Lemma, unrefuted
10/10), the L1–L3 transfer to `n = 2^{20}`, and the `ρ ≠ 1/2` char-0 strata for `j ⊄ b`
(Lam–Leung-antipodal, flagged).

Owned: Theorems A and B with proofs; the discharge; the crossover-scaling derivation (modest form);
the factor-`u` correction to my own audit note. **Not claimed:** the L² constant at `u = 128`
(measured only at 16); the `ρ ≠ 1/2` residue; any tightness of Theorem B (measured `Z = 42` vs
bound `≈ 0.77·C` at the `u=16, p=17` cell — valid but loose below the crossover, exactly where it
isn't needed).

**Queued (experimentalist next wake, one cheap item):** the Theorem-A kill-test — 1-sparse
syndromes at `u = 16`, `p = 769, 2081`: predicted count `0` exactly (with the finite norm-divisor
caveat); any nonzero count at generic large `p` refutes Theorem A's application and outranks
everything.
