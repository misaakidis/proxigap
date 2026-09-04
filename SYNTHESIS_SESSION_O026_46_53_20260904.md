# SYNTHESIS — the circles, the crossing carry, and the two remaining pincers

**2026-09-04. O lane, `notes/PRIZE_PROOF_O026_20260902.md` §46–§53; harnesses `experiments/o026aq`–`o026av`.**
The most elementary form the safety half has reached in this session: one ring extension, one carry,
one linear map, one pair of digits — and, at the end, two named single-set problems. Statuses are honest
(`[P]` proved, `[M]` measured, `[open]`); a later statement wins; **safety(3) is not proved.**

---

## 0. In one sentence

> A phase member is a set of **full circles** (`⟨3⟩`-orbits of a smaller ring, pulled back) with a core of at
> most two pairs; below the eighth digit its escape is the **crossing carry** of the circles — the odd number
> of times multiplication by 3 carries each lifted circle past the horizon — and the lift freedom can only
> act on the digits `2` and `4`, so the two odd circles are read verbatim on digits `1` and `5` and no member
> of that shape is ever dark.

## 1. The objects

- `R_n = 𝔽₂[x]/(x^n−1) = 𝔽₂[w]/(w^n)`, `w = x+1`, `n = 2^m`; `σ₃ : x ↦ x³`; `c(f) = f³ + σ₃(f)`.
- **The fold is a square-zero extension**: `R_{2n} = R_n[W]/(W²)`, `W = 1 + x^n = w^n`; a lift of `g` is
  `s(g) + Wε`, and `c(s(g) + Wε) = W(γ(g) + g²ε + σ₃ε)` — the **carry** `γ(g)` and the lift operator.
- **Circles**: the `⟨3⟩`-orbits of `ℤ/n`: two per level `k ≤ m−4` (`2^k·\{1,3\}`, `2^k·\{5,7\}` mod 8), then
  `\{n/8,3n/8\}`, `\{5n/8,7n/8\}`, `\{n/4,3n/4\}`, `\{n/2\}`, `\{0\}`; `2m−1` in all. `R_n^{σ₃}` = their span.
- **Coinvariants**: `R_n/\mathrm{Im}(1+σ₃) ≅ 𝔽₂^{\text{circles}}`, the map `π` = weight parity on each circle.
- A member at conductor `h = 2n` is `S = P ⊔ C`: fibres `P = P̄ ⊔ (P̄+n)` with representative `p̄ = e₁(P̄)`, and
  a core `C`; phase = (fold) `F(p̄)\bar c₁ = \bar c₃` + (carry) `c(p̄) + p̄\bar c₂ + \bar c₃ + \text{wraps} = 0`.

## 2. The five mechanisms

**M1 — the structure theorem `[P, all N]` (§46).** `K_N = \ker(σ₃−3) = \{x^t(1 + Wδ) : δ ∈ R_n^{σ₃}\}`: every
deep member (`v(e₁) = h/2`) is a rotation of *one point plus full circles*; `|K_N| = n³/2`; the fold of a kernel
element is a rotation. Proof: the carry of a circle lift in closed form,
`γ(1+W'δ) = β₁ + W'β₂ + δ² + σ₃δ + W'(δ³ + σ₃δ)` (`β_q` the carry sets of `×3` on the lifted circle); a lift is
`c`-null iff `π(γ) = 0`; on the `+n/2`-invariant circles `π(γ)_O = a_{O'}`, because the crossing count of a
lifted circle is the sum of its representatives over `n/4`, `= 2^{M−3} ∓ 1`, **odd**; the three top circles
reduce to the universal `n = 8` computation.

**M2 — the crossing carry is the escape `[P]` (§46–§47).** Below `w⁸` the carry is linear in the circle
coordinates: `γ ≡ Γ(U) = ū₈² + σ₃(ū₈) + β₁` (the fold to `ℤ/8` kills `W'`), and the lift freedom modulo `w⁶`
is the fixed plane `V₆ = ⟨w²+w³, w⁴⟩`. Digits 1 and 5 read the two odd circles: `(γ₁, γ₅) = (a_+ + a_-, a_-)`.
Hence every mixed deep member has `d^* ≤ 5`, `≤ 1` with one odd circle, spectrum `\{0,1,3,4,5\}` (2 is
impossible by the shape of `V₆`). The digits the lift can never reach are `0, 2^k−1, 3·2^k−1` — §4's shallow
gaps and §39's exceptional depths (§49).

**M3 — the antipodal branch is linear in the circles `[P` from §42's decomposition`]` (§47, §48, §50).** With
`p̄ = w^{n−v}q` the carry equation is `σ₃(q) = q + q²`: a linear kernel `Q_v = W_v·R_{v/2}^{σ₃}`, so a bare-pair
member is `π^{−1}(U) ⊔ \{r, r+d\}` — full cosets over circles of `ℤ/(v/2)` plus one law pair — and its escape
target is again `Γ(U)` (the pair is invisible below `w⁸`; the `q`-binomial valuations
`E_k = w^{g(M−2^{v₂k})}·\text{unit}` and the wrap parity `λ(q^cE₃) = [c \text{ even}]` do the bookkeeping).
The pair + quarter family has kernel fibres `x^t(1+W'δ)` and an **exactly affine** equation
`e₃(S) = e₃(S₀) + W·z²\bar c₁F(δ)`, kernel = the invariant unions of classes mod `2^{J−1}`, and the six-point
skeleton identity `e₃(S₀) = z²yV³(1+z²)` makes the base member phase at every conductor. Both branches are
one family `π^{−1}(U) \triangle \{r, r+d\}`.

**M4 — the near-kernel and the fifth family `[P + M]` (§49).** Sets phase to `n − c` digits have fibre
representatives in `K_n(c)` = lifts of `K_{n/2}` with `v(γ(g) + g²ε + σ₃ε) ≥ n/2 − c`: a point plus
*near-circles* (`D \triangle 3D` in the top `c` digits), or a non-rotation kernel element cancelled to the top
when a second coinvariant lead enters the window. Letting the point and the circles rotate independently
exhausts the pair + quarter family to `h = 128`, and the misaligned members at 64 **are** §20(d)'s fifth
family: the parity classification and the antipodal fold agree on the one object born at 64.

**M5 — Newton for the core `[P]` (§51).** The fold equation is Newton's identity for the core,
`σ₃(\bar c₁)/u = w^v(\bar c₁² + e₂(\bar C) + F(p̄))`; at `v = 2` it *solves for the fibre representative* as a
function of the core, and its odd part is §39's proportionality `c''c(c') = x\,c'c(c'')` for the core's parity
halves. The two coordinate systems of the corpus — parity halves and antipodal fold — are one equation.

## 3. The chain, audited (§52–§53)

| link | status |
|---|---|
| safety(3) ⟺ `d^* < h` on phase shadows of mass `≥ 6`; lift doubling ⟹ born bound `d^* ≤ 5` on mixed members | `[P]` §2 |
| mass `≡ 2 \pmod 4`; halves of equal size-parity | `[P]` |
| both halves even, valuations `≥ 2` ⟹ `d^* ≤ 5` | `[P]` §11 |
| `\min(α,β) = 1` ⟺ `v(e₁(S)) = 2`; §50 members have `d^* = 0` at every conductor | `[P]` §20(e), §27, §50, §51 |
| **G1**: every `v(e₁) = 2` member is a §50 member (no new pair-host) | `[M]` 32 exhaustive; 64 under §42 |
| both halves odd ⟹ exceptional depths only | `[P]` §39, §49 |
| **G2**: no odd–odd member at the exceptional depths | `[M]` none at `h ≤ 32` |
| deep branch and bare-pair branch independently | `[P]` §46, §47 |

**Verdict.** No lane of the corpus — O026, `SAFETY.md`/`SAFETY_CHAIN.md`, `THE_PROOF.md`/`CHAIN.md` — has a
complete chain; the S lane's open link (completeness) shrinks by §11 to **G1 + G2**. A counterexample to
safety(3) must have `v(e₁(S)) ∈ \{1, 2\}`, and in either case its fibre representative is determined by a
core whose halves are proportional. `THE_PROOF`'s gapped-locator theorems (carry dichotomy, slack law) do not
reach phase members.

## 4. The two pincers, in their sharpest form

- **G1.** A core `\bar C ⊂ ℤ/n` with `v(e₁(\bar C)) = 2`, halves proportional with one half of valuation 1,
  determines `F(p̄) = e₂(\bar C) + w⁴u² + (1+w²+w⁴)u^{σ₃−1}`; the carry equation is then affine in the last
  `n/2 − 1` digits of `p̄`. To prove: only the pair ⊔ quarter cores admit a solution. This is §11's case (I)
  pincer for one small set. Its known solutions are the lifts of the sixteen base hosts (§27) and die at
  digit 0.
- **G2.** Units `a, b` (odd halves) with `r(a) = y\,r(b)` at a common exceptional depth, and the `e₂`
  constraint `r(a) = e₂(A) + y\,e₂(B)` on the actual sets. The unit equation has solutions from depth 12; the
  set constraint is what must fail. In circle coordinates the fibre representatives lie in a near-kernel
  `K(c)` of tolerance `c = n − \text{depth}`, an affine condition (§49).

Next concrete steps, in order (§54–§55): **search G2 at `h = 64`** (odd–odd members; never searched — the one
computation that could change the chain); the affine core condition of G1 solved digit by digit; the `e₂` constraint
of G2 at a common exceptional depth (the kernel-halves case is closed, §54).

## 5. Two readings

**Optics / physics.** The fold is a square-zero extension: phase is the first-order cancellation at the
origin, the carry is the second-order term — a holonomy. Going once around a circle under `×3` picks up an
odd winding (the 2-adic sum `2^{M−2}(2^{M−3} ∓ 1)`), quantised, on its own orbit; the orbits are independent
coordinates of the coinvariants, so windings never cancel across circles. Rotation toggles only `\{0\}`; the
lift freedom is `1 + σ₃`, invisible to the parity and starting at depth 2 with leads `\{2,4\}`.

**Coding.** The escape is a coset-leader depth against the rank-2 code `V₆`; a dark member would be a
codeword; the odd circles are never in the code. The sets are Prouhet–Tarry–Escott-like antichains under
negation; the Frobenius doubles depth (lifts), the triple-angle identity `e₃ = (1−i)(σ₃μ − μ³)/3` is the
deep branch's whole arithmetic.

**Addendum (O026 §57, 2026-09-04).** The split into halves is exact: `e₃(S) = 0` ⟺ `c(a) = aẼ` and `y\,c(b) = bẼ`
with `Ẽ = e₂(A) + y\,e₂(B)`; mass `≡ 2 \pmod 4`, halves of equal parity, `α + β` odd, and `\mathrm{Im}L \bmod w⁶` in closed
form on the shallow stratum are `[P]`. G1 is now the evaluation of four explicit carry functionals on the `(1, 2j)` members.
The leads law mod `w⁸` is 8-local in its inputs but not in its truth (half of the local vectors violate it). Harness
`o026ax_split_operator.py`.

**Continued in `SYNTHESIS_SESSION_O026_54_70_20260904.md`** (the odd/even split, both directions, the prime 3, Teichmüller avoidance, and the five targets that would close the proof).

## 6. Harnesses (all pass)

`o026aq_structure_proof.py` (M1, M2) · `o026ar_bare_pair_branch.py` (M3, bare pairs, `h ≤ 256`) ·
`o026as_pair_quarter_affine.py` (pair + quarter, affine, `h ≤ 256`) · `o026at_near_kernel.py` (M4, leads to
`n = 128`, fifth family) · `o026au_pair_quarter_closed_form.py` (skeleton identity, kernel law, every `t` to
`n = 128`) · `o026av_core_proportionality.py` (M5, census + families).

---

**Safety(3) is not proved; the prize is not proved.** What this session banked is the shape of every member
the corpus has ever seen — circles, a core of at most two pairs, and a crossing carry read on two digits — and
the reduction of the remainder to two single-set pincers.
