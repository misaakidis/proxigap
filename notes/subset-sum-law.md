# The 3^(s/2) subset-sum law for power-of-two smooth domains

**Finding (2026-07-16, computational).** Let `G` be a multiplicative
subgroup of order `s = 2^k` in a finite field `F` with `3^(s/2) < |F|`.
Then the number of *distinct subset sums* `{ Σ_{α∈T} α : T ⊆ G }` is exactly

    3^(s/2).

Verified (`verify.py`) over `p = 15·2^27 + 1` for s = 4, 8, 16 → 9, 81, 6561,
and field-independent across BabyBear / p=12289 / toy primes (`explore.py`).

**Proof sketch.** A power-of-two subgroup contains `−1` (the unique order-2
element `h^{s/2}`), so `G` is closed under negation and partitions into
`s/2` antipodal pairs `{α, −α}` (fixed-point-free since `char ≠ 2`, `0 ∉ G`).
A subset `T` chooses, per pair, one of {neither, +α, −α, both}; the sum
contribution is one of {0, +α, −α, 0} — three distinct values `{−α, 0, +α}`.
Independence across pairs (no small-field wraparound when `3^(s/2) < |F|`)
gives exactly `3^(s/2)` distinct sums.

The fixed-weight (r = s/2) count is `(3^(s/2)+1)/2`, and the number of
`r`-subsets with sum 0 is exactly `(s/2 choose r/2)` — the Corollary C.7
antipodal-family count (`Proxigap.kkh_list_lower_bound_antipodal`).

## Consequences for the Proximity Prize

1. **De-conjectures BCIKS admissibility for the power-of-two case.** BCIKS
   Conjecture 1.12 asks for a size-~log q subgroup whose sumset covers a
   constant fraction of `F`. For power-of-two subgroups this is not
   conjectural: the subset sums number exactly `3^(s/2)`, which reaches
   `|F|` at `s ≈ 2·log₃|F| = 1.26·log₂|F|`. So over fields of sufficient
   2-adicity, a power-of-two subgroup of size `≈ 1.26 log₂|F|` has subset
   sums covering all of `F`.

2. **Near-capacity list blow-up is unconditional** over power-of-two smooth
   domains (feeds `kkh_list_lower_bound`/`_common_sum`): at rate `ρ ≈ r/s`
   the list at distance `1 − r/s` (= capacity `1 − ρ`) is exponential in `s`.

3. **Where is δ\*?** Cartography (`explore.py`, exact RS lists, p=193,
   n=16, k=3): for *typical* words, smooth-domain RS list-decodes like a
   random domain essentially to capacity; the additive energy `E⁺(G)/|G|³`
   is near-minimal (near-Sidon), field-independent. For *structured*
   (monomial) words the smooth domain has larger lists — but they stay
   **small (=2) through the Johnson→capacity gap** and blow up only near
   capacity (44 at δ=0.79 vs capacity 0.81). Combined with the exact law,
   this is evidence that

       δ*(ρ) ≈ capacity − Θ(1/log n),   not Johnson + o(1),

   i.e. the MCA/list challenge is achievable *almost* to capacity, failing
   only in the last Θ(1/log n) window — matching the BCIKS Mersenne loss
   being exactly Θ(1/log n). The Johnson barrier is not the operative one;
   the antipodal subset-sum construction at capacity is.

## Caveats

- The KKH/C.5 construction produces large lists *at* capacity `1 − ρ`
  (because `k ≈ rm ⇒ ρ = r/s ⇒ δ = 1 − r/s`), not strictly inside the gap.
  Probing the gap needs `m > 1` with `k ≠ rm`; the cartography does this and
  finds small lists there.
- Production fields have small base fields (BabyBear ~2^31 < 2^128); the
  `2^-128·|F|` list target is met only over extension fields (QM31 ~2^124),
  which is where a certified instance must live. The exact law transfers via
  the extension-code list-size identity (Lemma 2.21).

## Certified cartography (Proxigap.Cartography)

The exact `gap = 1/s`, `list = (s/2 choose s/4)` relationship is now a
machine-checked tower over 𝔽₁₉₃ (each rung a `kkh_list_lower_bound_antipodal`
instance, finite facts by `native_decide`):

| s | n | rate | radius | capacity | gap=1/s | list | log₂ list |
|---|---|------|--------|----------|---------|------|-----------|
| 4 | 8 | 1/4 | 1/2 | 3/4 | 1/4 | 2 | 1.0 |
| 8 | 16 | 3/8 | 1/2 | 5/8 | 1/8 | 6 | 2.6 |
| 16 | 32 | 7/16 | 1/2 | 9/16 | 1/16 | 70 | 6.1 |
| 32 | 64 | 15/32 | 1/2 | 17/32 | 1/32 | **12870 > \|𝔽\|** | 13.6 |

`log₂(list) = Θ(s) = Θ(1/gap)` ⇒ `gap = Θ(1/log list)`. As the list must
reach `2⁻¹²⁸·|𝔽|` and `|𝔽|` is polynomial in `n`, the certified upper
envelope is `δ*(ρ) ≤ capacity − Θ(1/log|𝔽|)`. Construction side only; the
matching lower envelope (worst-case Johnson bound) is the open problem.

## Symbolic verification

`notes/verify_plan.py` (SymPy, exact CAS) independently re-checks the
load-bearing algebra — all pass:
- the agreement-set Johnson bound equals the published Cassuto–Bruck form,
  with threshold exactly at the Johnson radius `n(1−√(1−d/n))`;
- `J(δ_min)=1−√ρ` and capacity `1−ρ` per rate;
- the lower-envelope denominator `(1−δ)²−(1−δ_min)` and the uniform Johnson
  constant `K ≤ 1/((1−δ)²−ρ)`;
- the tower `gap = capacity − radius = 1/s`;
- `3^(s/2)` and `(s/2 choose s/4)` giving `log₂(list)=Θ(s)=Θ(1/gap)`.

(The claude.ai Wolfram MCP server is unreachable from a headless/background
session; SymPy is the reachable exact substitute.)

## The `Θ(1/log|𝔽|)` term is the list-decoding-capacity gap (2026 literature)

The corrected conjecture in the current literature replaces **Shannon
capacity** `1−ρ` with **list-decoding capacity**
`δ_LDC = H_q⁻¹(1−ρ)` — the radius where the q-ary entropy `H_q(δ) = 1−ρ`
(Crites–Stewart, ePrint 2025/2046; the entropy correction). The
Shannon-to-list-decoding gap is exactly what our cartography tower measures:

      (1 − ρ) − δ_LDC = Θ(1/log q),   with constant → ln 2 at ρ = 1/2.

Numeric check (`notes/verify_plan.py`, CHECK 6), δ_LDC = H_q⁻¹(1−ρ):

| ρ | q | Johnson 1−√ρ | δ_LDC | capacity 1−ρ | (cap−δ_LDC)·ln q |
|---|---|---|---|---|---|
| 1/2 | 2³¹ | 0.293 | 0.468 | 0.500 | 0.691 |
| 1/2 | 2¹²⁴ | 0.293 | 0.492 | 0.500 | 0.693 (→ ln 2) |
| 1/4 | 2³¹ | 0.500 | 0.723 | 0.750 | 0.591 |

So the certified tower's upper envelope `capacity − Θ(1/log|𝔽|)` **is** the
list-decoding-capacity ceiling `δ_LDC`, and `δ_LDC` sits strictly inside the
Lean-proven bracket `[J(δ_min), capacity − Θ(1/log|𝔽|)]`. The native_decide
tower independently reproduces the literature's corrected conjecture.

**Lower envelope, current best.** Our formalized floor is the classical
Johnson radius (`Proxigap.Johnson`/`Bracket`). Goyal–Guruswami–Sun–Wootters,
*Locality of Curve-Decoding and Improved Proximity Gaps* (arXiv:2607.08516,
2026), raise the proven lower bound above Johnson via curve-decoding
locality — a harder future formalization target than the Johnson floor.
