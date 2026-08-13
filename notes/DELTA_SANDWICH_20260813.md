# THE δ-CURVE SANDWICH — the crystal scaffold carries the prize to the ceiling
**2026-08-13.** Brainstorm round on the elementary/beautiful chain + the principal's "δ curve
sandwich" intuition: *"there is a structure in the smooth domain that supports the prize all the
way until the ceiling."* **The intuition is correct, and half of it is already a theorem.**
Code `experiments/delta_sandwich.py`, data `notes/data_delta_sandwich.txt`. HANDOFF deliberately
not updated (per instruction).

---

## 0. The picture in one paragraph

Stop asking for the single number `δ*`. Ask for the whole **curve** `ε(δ) := q·ε_mca(δ)` and
sandwich it between two explicit branches: an **intensive crystal scaffold** `L(δ)` (n-free,
fold-invariant, explicitly constructed, *proven* lower bound) and an **extensive gas curve**
`A(δ) = C(n,j)/p^h` (the annealed count). The conjecture — the whole prize, upper and lower side
at once — is that the truth is their max:

> ### SANDWICH CONJECTURE (registered)
> For all `δ ∈ (0, 1−ρ)`:  `L(δ) ≤ ε(δ) ≤ poly(n)·(L(δ) + A(δ) + 1)`.
> **Lower half: PROVEN** (this note §1; unconditional for rungs `N ≤ 128`, almost-all fields
> beyond). **Upper half: open** — it *is* S-B″, now stated for every radius at once.
> At the level of totals the max-law is already **measured exactly (4/4)**: the threshold law
> `accidental ⟺ 2^n/p^h > 2^{n/M}` *is* "gas overtakes crystal".

Both prize sides read off the curve: the ceiling is where `max(L, A)` crosses `2^{b−128}`, the
floor is the sandwich's upper half below that point. "The structure supports the prize all the
way until the ceiling" = **the scaffold `L(δ)` stands at every `δ` below the ceiling (theorem);
the prize = nothing else stands beside it (conjecture).**

## 1. The crystal scaffold, exactly — and a self-caught error

**The rung, re-derived with its pin.** Block `m` (power of two, `m | k`), `N = n/m`, `B ⊆ μ_N`,
`|B| = r'`, `A =` preimage of `B` under `x ↦ x^m`, line `f₁ = x^j, f₂ = x^{j−m}`,
`γ_B = −e₁(B)`. Membership needs `z_A`'s term `x^{j−2m}` below `x^k`:
`h = j − k = m(r' − ρN)` and `2m > h ⟺ r' < ρN + 2`, i.e.

> **`r' = ρN + 1` is PINNED. The single-free-`γ` crystal attack exists only AT the rungs
> `δ_N = 1 − ρ − 1/N`.** (My first draft of the curve interpolated between rungs with larger
> `r'`; that violates the pin — the extra `z_A` coefficients would need `e_i(B) = 0`, an
> annealed-empty condition. Caught, corrected, recorded.)

So the **proven scaffold is a staircase**: `L(δ) = C(N(δ), ρN(δ)+1)`,
`N(δ) =` largest power of two `≤ 1/(1−ρ−δ)`, with monotonicity of `ε_mca` in `δ` filling between
rungs. The smooth envelope `log₂ L̂(δ) = H₂(δ)/(1−ρ−δ)` is **conjectural** between rungs; the
candidate realizing it is the nested-coset family (free `e₁` at the top level, coset structure
inside `B`), whose membership conditions I have *not* verified — flagged as the natural next
construction question.

**Distinctness status per rung (all rates):** `N ≤ 64` — unconditional for *every* admissible
prize field (Theorem B needs only `p > (N/2)^{N/4} ≤ 2^{80}`); `N = 128` — unconditional for
`b > 192`; `N ≥ 256` — almost all fields (Theorem C).

## 2. Intensive vs extensive — why the crystal branch is `n`-free (measured)

`log₂ L(δ) = N(δ)·H₂(δ_N)` depends only on `(ρ, δ)` and dyadic rounding — **not on `n`**
(verified: identical at `n = 2^{12}, 2^{16}, 2^{20}, 2^{24}`). The crystal curve is invariant
under the fold `n → n/2`: `N`, `r'` unchanged. **It is the fixed point of renormalization.** The
gas branch `log₂ A = nH₂(δ) − hb` is extensive. So the sandwich is *intensive scaffold vs
extensive gas*, and two clean consequences follow:

1. **On crystal-governed rates the prize's answer is `n`-independent, in closed form:**
   > `δ*(ρ, b) = 1 − ρ − 1/N*`,  `N* =` first power of two with `C(N, ρN+1) > 2^{b−128}`
   > (`≈ (b−128)/H₂(ρ)`, rounded up dyadically).
2. **The phase table at the prize** (`n = 2^{20}, b = 255`):

   | `ρ` | `N*` | `log₂C(N*,·)` | `δ_rung` | `r_E` | **ceiling** | phase |
   |---|---|---|---|---|---|---|
   | 1/2 | 256 | 251.7 | 0.4960938 | **0.4960786** | 0.4960786 | **GAS** |
   | 1/4 | 256 | 205.1 | **0.7460938** | 0.7467988 | 0.7460938 | **CRYSTAL** |
   | 1/8 | 256 | 138.2 | **0.8710938** | 0.8728448 | 0.8710938 | **CRYSTAL** |
   | 1/16 | 512 | 172.8 | **0.9355469** | 0.9361568 | 0.9355469 | **CRYSTAL** |

3. **The `ρ = 1/2` cell sits ON the phase boundary.** Its two crossings differ by
   `n(1/255 − 1/256) = n/(255·256) ≈ 16` grid steps — the margin is literally `b = 255` versus
   `N* = 256`. The prize's parameters place the rate-1/2 instance at the crystal–gas phase
   transition to within `1.5×10^{−5}`. That is why it behaved as the "calibration cell" all along.

## 3. Literature — the sandwich has a solved prototype, and its failure regime is the prize

**Zhu–Wan (arXiv 1101.0289, in `refs/`), read this round.** Their Theorem 1.1 is *verbatim* the
`h = 1` sandwich: for a multiplicative subgroup `H ⊆ 𝔽_q^*` of index `m`,
> `|M_H(k,b) − C(|H|,k)/q| ≤ (2/√q)·C(√q + k + q/(mp), k)` — main term = pigeonhole, error = Weil.

**Solved — in the large-subgroup regime** (`|H| ≳ √q`; their Corollary 1.2 needs `m < c√q`). The
prize has `|H| = n = 2^{20}` against `√p ≈ 2^{127}`: **deep inside the small-subgroup regime,
where the Weil error swallows everything.** Two lessons:
- **The crystal is invisible to Weil.** In Zhu–Wan's regime the coset deviation is absorbed by
  the error term; only below `√q` does the crystal emerge as the *actual* main structure. The
  frontier of the `h=1` problem is literally `|H|` vs `√q` — the prize sits on the hard side, in
  exactly **Bourgain–Glibichuk–Konyagin's range** (`|H| = p^ε`, `ε ≈ 20/255 ≈ 0.08` — *within*
  BGK's hypotheses; the constant is what's weak).
- **The bookkeeping is importable wholesale.** Zhu–Wan/Li–Wan's *distinct-coordinate sieve*
  (inclusion–exclusion over the symmetric group, their §2) converts tuple counts to set counts
  elementarily. For `h ≥ 2` the same sieve applies to the moment system. **So the elementary chain
  is: Li–Wan sieve (glue, known) + one estimate (small-subgroup cancellation off crystal
  directions, open).** Nothing else is missing.

**Also priced this round:**
- *Croot–Lev–Pach / slice rank*: exactly the right shape (`0/1` solutions of linear conditions in
  char `p`) and the field's most beautiful recent elementary method — but its bounds degrade with
  `p`, and at `p ≈ 2^{255}` the polynomial degrees explode. Recorded as priced-out, with the
  caveat that a `p`-free slice-rank formulation of "few minimal zero-sums" would be a
  breakthrough route.
- *Chevalley–Warning / Ax–Katz quantization*: the measured "accidentals collapse to exactly 0"
  smells like `p`-divisibility of point counts; but the constraints `x^n = 1` have degree `n`,
  killing the degree hypotheses. Vacuous as stated; the smell remains.
- *Katz–Tiep (`refs/kt18_141.pdf`)*: monodromy of hypergeometric sheaves — the deep-machinery
  home of the `G(t) = Σ_{μ_n} e_p(t₁a + ⋯ + t_h a^h)` sums if BGK's elementary route stalls.

## 4. The unconditional sub-capacity scaffold — and what it does to entropic conjectures

The scaffold is not only asymptotically interesting; it stands **unconditionally, today, at every
rate**, well inside the region entropic conjectures would call safe (`data` §3):

| `ρ` | rung `N=64`: `δ`, list, slack `η` | rung `N=128` (`b>192`): list, `η` |
|---|---|---|
| 1/2 | 0.4844, `2^{60.6}`, 1.17% | `2^{124.1}`, 0.39% |
| 1/4 | 0.7344, `2^{50.3}`, 1.24% | `2^{101.8}`, 0.46% |
| 1/8 | 0.8594, `2^{34.7}`, 1.33% | `2^{69.1}`, 0.56% |
| 1/16 | 0.9219, `2^{22.9}`, 1.41% | `2^{44.1}`, 0.64% |

`η = (1−ρ) − H_q(δ_N)` is the entropic slack: these attacks live at `H_q(δ) ≤ 1−ρ−η` with
`η ≈ 0.5–1.4%`, i.e. **inside** the "safe" zone of any conjecture of the shape *"mca error
`≤ poly(n)/q` whenever `H_q(δ) ≤ 1−ρ−η`"* (the CS25-modified shape) — with super-polynomial
lists, **for every admissible prize field** at `N = 64` (needs only `p > 2^{80}`; the
γ-distinctness is Theorem B pointwise, no averaging).

> **Consequence (to be checked against the sources before claiming novelty):** if [CS25]'s
> modified conjectures (their entropic replacements, Conjectures 2/5) are asserted for smooth
> evaluation domains with constant `η ≲ 1%`, the `N = 64` rung refutes them unconditionally.
> **Action item:** re-read [CS25]'s exact quantifiers and [KKH26]'s stated corollaries — KKH's
> attack is the same family, and they may already note the list-decoding version; the *mca*
> version with the explicit `γ`-line and unconditional distinctness may or may not be stated.
> Do not claim priority before that check.

## 5. The dream chain, current form (each step elementary; status)

```
1. LINE → TUBE            ε_mca on a line = binary-in-gap-code count per γ-fibre      [PROVEN]
2. NEWTON = LOG           agreement sets = zero-sums of the moment map Φ_h            [PROVEN]
3. CRYSTAL IDENTITY       ∏_{μ_M}(1−azt) = 1−a^M t^M  ⟹  the scaffold L(δ):
                          staircase of rungs, r' pinned to ρN+1, n-free,
                          fold-fixed-point                                            [PROVEN]
4. SCAFFOLD = FLOOR OF ε  L(δ) ≤ ε(δ) at every δ  (Thm B pointwise N ≤ 128;
                          Thm C a.a. fields beyond)                                   [PROVEN]
5. SIEVE                  Li–Wan distinct-coordinate sieve: sets ↔ tuples,
                          elementary, imports wholesale                               [KNOWN]
6. THE ONE ESTIMATE       small-subgroup cancellation of G(t) off crystal
                          directions (BGK regime, ε ≈ 0.08; Stepanov-style
                          elementary proofs exist for larger subgroups)               [OPEN]
7. SANDWICH CLOSES        ε(δ) = Θ̃(max(L(δ), A(δ))) for all δ; both prize
                          sides read off the curve                                    [= 6]
```

The chain is now *seven moves with one gap*, and the gap is a single named analytic estimate.
Everything else — including the entire ceiling, at every rate — is elementary and done.

## 6. What the sandwich frame adds beyond restating the problem

1. **It converts the prize's two-sidedness into curve-exactness.** One conjecture, both sides.
2. **It explains the four rates as a phase diagram** (gas-governed at 1/2, crystal-governed
   below), with `ρ = 1/2` *on* the boundary to 16 grid steps — the parameters straddle the
   transition, which is presumably why the instance was chosen.
3. **It makes the crystal-branch answer `n`-free and closed-form** — a strong, falsifiable
   structural prediction: changing `n = 2^{20}` to `2^{24}` should not move `δ*` at `ρ ≤ 1/4`
   at all (while `r_E` moves at order `1/n`).
4. **It gives the full-curve statement the proof tools want.** VMVT/decoupling and BGK bounds are
   curve statements (all `δ`, all moments), not point statements; the sandwich is the shape they
   can actually prove.
5. **It locates the solved prototype** (Zhu–Wan, `h=1`, large subgroups) and therefore the exact
   frontier: subgroup size `√p`. The prize is the small-subgroup continuation of a theorem, not
   an isolated question.

**Fences.** §1's pin makes the *proven* scaffold a staircase; the smooth envelope and the
nested-coset family are conjectural. §2's `n`-freeness is exact for the constructed family, not
yet for `ε_mca` itself (that is the sandwich's open half). §4's refutation consequence is
conditional on the sources' exact quantifiers — the action item is explicit, and no priority is
claimed. The sandwich upper half inherits every difficulty of S-B″; the frame sharpens *what* to
prove, not *how hard* it is. HANDOFF intentionally not updated this round.
