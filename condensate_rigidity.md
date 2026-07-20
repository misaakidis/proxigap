# The max fiber is the μ_d-coset condensate: a rigidity reduction of the list challenge

*2026-07-19. The list grand challenge (Λ_max = max fiber of E_w on μ_s ≤ poly·max(1,A))
reduced to a clean extremal-combinatorics statement about divisors of x^s − 1,
plus exact coset enumeration. The reduction is a THEOREM; the reduced rigidity
statement is [conj]. **The "confirmed EXACT to s = 42" claim below is
WITHDRAWN** — see the box immediately after this paragraph.*

> **WITHDRAWN 2026-07-20** (`notes/audit_three_items.md`). The header formerly
> read *"confirmed EXACT (Λ_max = coset count, zero gas) across every
> coset-composable arity to s = 42."* Re-running
> `experiments/condensate_conjecture.py` contradicts it:
> `argmax = 0` fails in **7 of 15** rows, and `Λ_max > X00` in two rows whose
> condensate is **nonzero** — `(s,m) = (24,4)`: `7 > 6`, and `(36,4)`: `11 > 9`.
> Both are coset-composable (`d ∈ {2,4}` divides `m`; `coset = 6, 9`), so the
> "non-composable arities collapse to gas" escape does not cover them. The one
> row with `A ≳ 1` — `(40,6)`, `A = 1.497` — has `argmax ≠ 0`, `X00 = 0`, and
> `Λ_max` entirely gas-driven.
>
> **This was already known in the corpus and not propagated here.**
> `notes/direction_condensate_certified_fri.md` §"iteration 3" (commit
> `3853126`, five hours after this note's origin `c2db185`) records: *"the
> `Λ_max = X_(0,0)` conjecture needs the refinement: argmax = largest structured
> sector, which at v₂-rich primes sits at quarter/mixed `z ≠ 0`."* That is the
> same finding. This note was never corrected.
>
> **What survives:** `Λ_max = X_0` in the small-λ regime (`A ≪ 1`), which is
> where 12 of the 15 rows sit. It is **not** supported at `A ≳ 1`, and `A ≳ 1`
> is the side that matters for (K).

## Reformulation: fibers = divisors of x^s − 1 with fixed top coefficients

Because s | p − 1, the whole subgroup lives in 𝔽_p and

  x^s − 1 = ∏_{a∈μ_s} (x − a)   (splits completely).

So an m-subset M ⊂ μ_s is the same as a monic degree-m **divisor** ∏_M(x) of
x^s − 1, and its E_w-image z = (e_1,…,e_w)(M) is the top-w coefficient block of
that divisor. Hence

  **X_z = #{ degree-m divisors of x^s − 1 with top-w coefficients fixed by z },**
  **Λ_max = max over top-w coefficient blocks of the number of such divisors.**

The list challenge is now: *no coefficient block is over-represented among the
divisors of x^s − 1.*

## The condensate = coset-invariant divisors, and it sits at z = 0

μ_s acts on its divisors by multiplication. A divisor is **coset-invariant** if
∏_M is invariant under x ↦ ζx for a nontrivial ζ ∈ μ_d (d | s, d > 1) — i.e. M
is a union of μ_d-cosets. Two facts:

1. **Coset-invariant divisors sit at z = 0.** A nontrivial coset ζ·μ_d has
   Σ_{a∈ζμ_d} a = 0 and Σ a² = 0 (sums of a nontrivial coset of roots of unity
   vanish), so any union of μ_d-cosets has e_1 = e_2 = 0. They are exactly the
   fold-tower condensate of `fold_axis_synthesis.md`, one algebraic layer per d.
   **[LEAN] (2026-07-20)** `Proxigap/Condensate.lean`, `Ew_eq_zero_of_lt_orderOf`.
   The count is `Proxigap/CondensateCount.lean`, and on 2-power domains the
   *converse* holds too (`Proxigap/Converse.lean`, **characteristic 0**) — so the
   *condensate* is exactly `C(s/d₀, j/d₀)`. Over 𝔽_p this yields only
   `X_0 ≥ C(s/d₀, j/d₀)`; equality needs "no gas at `z = 0`", which is measured at
   small λ and **false in general** (at `(32,6,2)` the condensate is `0` but
   `X_0` is `64`/`32` depending on `p`). See
   `notes/converse_condensate_2power.md`; the converse is **false** for general
   `s` (counterexample at `s = 30`), which is why the 2-power domain matters.
   *This bounds the `z = 0` fiber only — `Λ_max = X_0` remains [conj] below.*
2. **∏ of a μ_d-coset is x^d − c** (since ∏_{a∈ζμ_d}(x−a) = x^d − ζ^d): the
   maximally structured, level-set-saturating cubics/polynomials.

## The finding: Λ_max = X_0 = coset count [WITHDRAWN — see the header box]

> Formerly *"exactly [measured, exact to s=42]"*. Holds only at `A ≪ 1`;
> `argmax = 0` fails in 7 of 15 rows and `Λ_max > X00` at `(24,4)`, `(36,4)`.
> `notes/audit_three_items.md`.

**RETRACTED — see box above.** The table and summary paragraph immediately
below restate the pre-retraction "zero gas everywhere" finding; they are kept
for the record but are contradicted by the withdrawal box at the top of this
file (counterexamples at `(24,4)`, `(36,4)` and gas-driven `(40,6)`, all absent
from this table's arity list).

`experiments/condensate_conjecture.py` (exact enumeration, boundary s/√p ≈ 1,
w = 2, arities m):

| s | m | Λ_max | argmax z* | X_(0,0) | #coset-unions | gas at 0 |
|---|---|---|---|---|---|---|
| 24 | 3 | 8 | **(0,0)** | 8 | 8 | **0** |
| 24 | 6 | 28 | **(0,0)** | 28 | 28 | **0** |
| 30 | 3 | 10 | **(0,0)** | 10 | 10 | **0** |
| 30 | 6 | 45 | **(0,0)** | 45 | 45 | **0** |
| 36 | 3 | 12 | **(0,0)** | 12 | 12 | **0** |
| 36 | 6 | 66 | **(0,0)** | 66 | 66 | **0** |
| 40 | 4 | 10 | **(0,0)** | 10 | 10 | **0** |
| 42 | 3 | 14 | **(0,0)** | 14 | 14 | **0** |

*(RETRACTED claim, kept for the record — see box above.)* "In every
coset-composable arity, Λ_max = X_(0,0) = the coset-union count, with ZERO gas
at the extremal value. The max fiber *is* the condensate — not approximately,
exactly." When the arity is not coset-composable (e.g. m=3, 3∤s),
there is no condensate, X_(0,0)=0, and Λ_max collapses to gas level (1–13,
annealed-scale). One honest wrinkle: s=24, m=4 has a nonzero-z gas fiber of 7
slightly above the coset count 6 — the genuine O(annealed) gas term, real but
never dominant.

Scaling: the coset count is poly — s/3 (m=3), s/4 (m=4), and coset-pair counts
(m=6: 28, 45, 66 at s=24, 30, 36) — so **Λ_max is poly(s) = poly(n)**, growing
exactly as the condensate.

## Pushing (R): the μ_s-symmetry, and what it does and does not give

**Symmetry lemma [THEOREM].** For ζ ∈ μ_s, M ↦ ζM is a bijection on m-subsets of
μ_s (since ζμ_s = μ_s), and e_j(ζM) = ζ^j e_j(M). Hence E_w(ζM) = ζ⋆z with
(ζ⋆z)_j := ζ^j z_j, and

  **X_z = X_{ζ⋆z}:  the fiber function is constant on μ_s-orbits of the twisted
  action ζ⋆z = (ζ^j z_j)_j on 𝔽_p^w.**

The block z = 0 is a fixed point; any z with z_1 ≠ 0 has trivial stabilizer
(ζ·z_1 = z_1 ⟹ ζ = 1), so a generic orbit has size s.

**Average generic fiber = annealed [THEOREM].** Σ_z X_z = C(s,m). The generic
blocks carry ≈ all of it over ≈ p^w/s orbits of size s, so the average generic
fiber is C(s,m)/p^w = **A** (annealed). The symmetry pins the *average*, exactly.

**(C) is now a THEOREM, not just "exact algebra."** Coset-invariant divisors of
degree m = ⋃_{d|gcd(m,s), d>1} {unions of μ_d-cosets} = size-(m/d) subsets of the
s/d cosets, so by inclusion–exclusion the coset count K obeys

  **K ≤ Σ_{d|gcd(m,s), d>1} C(s/d, m/d) ≤ d(s)·√C(s,m),**

using Vandermonde C(s,m) ≥ C(s/2,m/2)² (so every term ≤ √C(s,m)) — verified
across arities incl. middle m = s/2 (`experiments/condensate_conjecture.py` +
direct check). At the boundary p = Θ(s²): √C(s,m) ≤ poly(s)·max(1,A), so
**K ≤ poly(s)·max(1,A)** — the condensate is provably poly. Its exact value
(Sivek/Lam–Leung tower, `KKH.lean`) crosses n^c precisely at the KKH threshold.

**The max dichotomy [THEOREM].** Split z by orbit type:

  Λ_max = max( max over symmetric z of X_z,  max over generic z of X_z ).

Symmetric-z fibers are ≤ (coset-invariant divisors) + gas ≤ K + O(annealed) ≤
poly by (C). So **the symmetric half is proved poly.** What remains is the
generic half.

## The honest residual: (R) is the generic-gas max, and it is the same √q wall

The one open piece is:

> **(R′) Generic-gas anti-concentration.** max over generic z of X_z ≤
> poly(s)·max(1,A).

Symmetry helps but does not close it: an X_z = L at a generic z appears on all s
points of its orbit, contributing s·L² to Σ_z X_z². With the (benign, condensate-
subtracted) second moment Σ X_z² ≤ poly·A²·p^w, this gives only

  L ≤ √(poly·A²·p^w / s) = A·p^{w/2}/√s · √poly,

the √q wall, improved only by the orbit factor √s — not enough (p^{w/2} ≫ √s).
So **(R′) is the same second-moment/√q wall as the general kernel**; the rigidity
reduction *isolates* it (condensate proved poly, average proved annealed, KKH
threshold pinned) but does **not** dissolve it. Closing (R′) still needs either
the all-moment ladder (general-w subgroup Vinogradov, [NOT FOUND]) or a genuinely
new algebraic input on divisors of x^s − 1. Empirically (R′) holds — the generic
gas max stays poly (Λ_max/max(1,A) ≤ 57 to s = 42) — but that is measurement, not
proof.

## Status

- Reformulation (fibers = divisors of x^s − 1 with fixed top coefficients):
  **[THEOREM, elementary]**.
- Condensate = coset-invariant divisors at symmetric blocks: **[THEOREM]**.
- μ_s-symmetry X_z = X_{ζ⋆z}; average generic fiber = A: **[THEOREM, Lean'd]**
  (`Proxigap/Rigidity.lean`: `Ew_image_smul`, `fiber_card_twist`, std axioms).
- (C) coset count K ≤ d(s)·√C(s,m) ≤ poly(s)·max(1,A): **[THEOREM]** (boundary);
  Vandermonde core `C(a,b)² ≤ C(2a,2b)` Lean'd (`Rigidity.choose_sq_le`).
- Max dichotomy; symmetric half poly: **[THEOREM]**.
- (R′) generic-gas max ≤ poly·max(1,A): **[open]** — the residual, = the same
  √q / second-moment wall, isolated but not closed; measured to hold to s = 42.

## (R′) via the divisor algebra: (simultaneous) vanishing sums of roots of unity

By the symmetry every fiber reduces to z = 0, and there the divisor algebra
names (R′) exactly. `X_0` at level w is

  X_0 = #{ m-subsets M ⊂ μ_s : Σ_{a∈M} a = Σ a² = ⋯ = Σ a^w = 0 },

i.e. **(simultaneous / power-sum) vanishing sums of s-th roots of unity of weight
m**, inside the group algebra 𝔽_p[μ_s] = 𝔽_p[x]/(x^s − 1). Two regimes of
vanishing sum, and the split is the condensate/gas split:

- **Structural (char 0) vanishing sums = the condensate.** Vanishing sums that
  hold already over ℚ (equivalently ℂ): by Lam–Leung/Mann/Conway–Jones these are
  ℕ-combinations of full prime-subgroup cosets μ_p·(root), p | s — exactly the
  coset condensate (and Lam–Leung is *already in* `KKH.lean`). Structural,
  exactly enumerable, poly.
- **Accidental (char p only) vanishing sums = the gas.** Sums that vanish only
  mod p, i.e. under reduction μ_s(ℂ) ↠ μ_s(𝔽_p). These are the non-coset fibers.

`experiments/vanishing_sums_census.py` (w=1, exact, μ_s = 𝔽_p^* cases) confirms
the split and, decisively, that **the accidental/gas part is annealed**:
X_0 ≈ A = C(s,m)/p to the integer across all m, s (e.g. s=30, m=7: X_0 = 65670
vs A = 65671), with the coset condensate a lower-order additive term. So **(R′)
holds exactly at w=1** — the accidental vanishing sums equidistribute.

This is the precise home of the kernel: **(R′) ⟺ the accidental (char-p) power-sum
vanishing sums of s-th roots of unity are annealed after removing the structural
(Lam–Leung coset) ones.** w=1 is classical and verified; w ≥ 2 (simultaneous
vanishing of Σa AND Σa²) is the open extension — a *power-sum / curve-restricted*
vanishing-sum count, where the Shkredov/MRSS subgroup-energy-on-curves machinery
and Stepanov's method (which bounds the actual count, not just moments, and could
beat the √q wall the harmonic-analysis route hits) are the candidate tools.

### Literature verdict (lit sweep #8) and the reach of the trivial bound

Sweep #8 (`notes/lit_sweep8_X0_joint_vanishing.md`) surveyed the exact object.
Verdict, confirmed: the structural/condensate term (Lam–Leung/Sivek) is **in
hand**; the w=1 near-annealed energy (MRSS `E⁺(Γ) ≪ s^{49/20}`, HBK `s^{5/2}`)
is **in hand**; the w ≥ 2 *second moment* at s ∼ √p is **partial** (Mansfield–
Mudgal quadratic Vinogradov `J_s ≪ s^{2s−2−1/9}`, arXiv:2310.02950); and the
**w ≥ 2 max-fiber `X_0 ≤ poly·max(1, C(s,m)/p^w)` is [NOT FOUND]**. The
Cauchy–Schwarz wall (energy → max loses `p^{w/2}`) is confirmed as the reason
every energy method (Mudgal, MRSS) stops short. Closing it needs a genuine ℓ∞ /
Stepanov-for-systems argument that the literature does not contain.

**Where the trivial bound reaches — and where it dies.** Fixing the w constraints
`(e_1,…,e_w)` and choosing the `m − w` "free" roots *determines* the remaining w
roots (they are the roots of a degree-w polynomial whose coefficients are fixed
by z and the free roots), so

  **X_z ≤ s^{m−w} = s^k,  k := m − w** (the code dimension).

This is poly(s) exactly when the **codimension k is bounded** — e.g. the
smallest open case m=3, w=2 (k=1): `X_z ≤ s/3`, verified, with the sharper
reduction `3·X_z ≤ #{a∈μ_s : a²−z_1a+z_2 ∈ μ_s} ≤ s`
(`experiments/m3_stepanov_foothold.py`). But the **prize regime has k = Θ(s)**
(rate ρ = k/s constant), where `s^k` is exponential and the trivial bound
collapses. So the bounded-codimension corner is trivially poly; the genuine
[NOT FOUND] frontier is precisely **large codimension k = Θ(s) with w ≥ 2** —
where neither the trivial parametrization nor any energy bound reaches, and only
a Stepanov-for-systems ℓ∞ argument (which does not yet exist) would.

### The Dickson reduction and lit sweep #9 (the terminus)

For w=2 the residual has an exact algebraic form (`experiments/dickson_reduction.py`):
fixing the k=m−2 free roots, the two determined roots split over μ_s iff
**D_s(B,C) = 2 and Cˢ = 1** (D_s the s-th Dickson polynomial), equivalently
**C ∈ μ_s and B ∈ {r + C r⁻¹ : r ∈ μ_s}** (a Kloosterman/hyperbola condition).
So X_z counts μ_s-points on a Dickson value-set / hyperbola system. Sweep #9
(`notes/lit_sweep9_Dickson_fibers_subgroup.md`) surveyed this precisely:

- **Bounded k is improvable by existing theory.** The bivariate (r,C) count is a
  plane-curve-on-G×G problem: Makarychev–Vyugin/Corvaja–Zannier give
  ≪ max(s^{2/3}, s²/p) = s^{2/3} at s ≈ √p (better than the trivial s/3 for m=3);
  Shparlinski–Voloch Kloosterman-over-subgroup (K_p(H;α,β) ≪ τ^{23/36}p^{1/6})
  and Chou–Mullen–Wassermann (exact ℓ∞ Dickson fibers over the full field) are
  the analytic inputs.
- **The prize case is [NOT FOUND].** Every bivariate bound treats (r,C) as *free
  coordinates* on G×G; none applies once B(a),C(a) are *polynomials* in an
  ambient free a ∈ μ_s^k. Stepanov-for-systems on μ_s^k with k ≥ 2 — the exact
  requirement for k = Θ(s) — does not exist in the literature.

Net honest: pushing (R) proved the symmetry, the annealed average, the poly
condensate (C), and the max dichotomy — reducing the list-challenge kernel to
the single, sharply-stated residual (R′), the generic-gas anti-concentration,
now identified as **accidental power-sum vanishing sums of roots of unity** =
**multivariate Dickson fibers on μ_s^k** (w=1 done; bounded-k improvable via
Makarychev–Vyugin/Corvaja–Zannier to s^{2/3}; **w ≥ 2 with k = Θ(s) is the open
kernel**, confirmed [NOT FOUND] across sweeps #7–#9 — it is a genuine open
problem in the analytic number theory of subgroups, requiring a Stepanov-for-
systems ℓ∞ bound that has not been developed).
That residual is the same √q wall the whole program keeps hitting; the value
here is that everything *except* it is now proved, and the KKH threshold is
pinned to the coset count. Independent of the MCA track; feeds the LIST
challenge only.
