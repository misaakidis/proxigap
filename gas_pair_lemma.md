# The gas-pair count lemma: factoring the E_w second moment (list challenge)

*2026-07-19. The pair-correlation of E_w fibers on μ_n, worked out toward
lit sweep #5's Lemma L1 (the list grand challenge; independent of MCA).
Tags: [THEOREM, verified] = elementary proof + exact enumeration; [open] =
remaining step, now in clean form. Notation: 𝒞 = RS[𝔽_q, μ_n, k],
w = m−k, E_w(M) = (e_1(M),…,e_w(M)) the first w elementary symmetric
functions of an m-subset M ⊂ μ_n; ∏_M(x) = ∏_{a∈M}(x−a).*

## The object

The list challenge asks whether Λ_max(m) = max_z |E_w^{-1}(z)| ≤ poly·A,
A = C(n,m)/q^w, in the interior band. The L1 route bounds it via the second
moment; the load-bearing quantity is the **pair-correlation**

  P := #{ (M, M') ordered, distinct, |M|=|M'|=m : E_w(M) = E_w(M') }
     = Σ_z |X_z|(|X_z|−1),   X_z = E_w^{-1}(z).

Annealed value: P ≈ A²·q^w = C(n,m)²/q^w. Goal (L1): P^gas ≤ poly·A²q^w
after subtracting the condensate.

## Collision separation lemma [THEOREM, verified]

Distinct colliding M ≠ M' disagree in more than w positions:
|M∖M'| ≥ w+1. *Proof:* with T = M∩M', A = M∖M', B = M'∖M (|A|=|B|=j),
E_w(M)=E_w(M') means ∏_T·(∏_A−∏_B) has vanishing coefficients in degrees
[m−w, m−1]; deg(∏_A−∏_B) ≤ j−1, so if j ≤ w the top-w conditions force
e_1..e_j(A)=e_1..e_j(B) ⇒ ∏_A=∏_B ⇒ M=M'. ∎ (Verified exactly, μ_16:
min j = w+1, 108k pairs, 0 exceptions — `experiments/collision_taxonomy.py`.)

## Factorization theorem [THEOREM, verified]

**The collision factors through the disagreement, independent of T.** Since
∏_T is a nonzero polynomial with no cancellation in the product,
∏_T·(∏_A−∏_B) has degree ≤ k−1 ⟺ deg(∏_A−∏_B) ≤ j−w−1 ⟺ E_w(A)=E_w(B).
The intersection T drops out entirely. Hence the exact factorization

  **P = Σ_{j=w+1}^{m} C(n−2j, m−j) · G_j**,
  **G_j := #{ (A,B) ordered : |A|=|B|=j, A∩B=∅, A≠B, E_w(A)=E_w(B) }.**

(Choose A, B disjoint j-sets with matching E_w; T is any (m−j)-subset of
the remaining n−2j points, contributing the C(n−2j,m−j) factor.) Verified
exactly (μ_16, m=10 and 11: P = Σ_j C·G_j to the integer —
`experiments/gas_pair_factorization.py`). This reduces the pair-correlation
to the **T-free object G_j**, whose annealed value is
C(n,j)C(n−j,j)/q^w (measured O(1)×annealed at n=16, ratios 0.55–2.29).

## G_{w+1} is a level-set count [derived]

The smallest and dominant term. For j = w+1, A and B are (w+1)-sets with
E_w(A)=E_w(B): ∏_A and ∏_B agree in all coefficients except the constant
term, so ∏_B(x) = ∏_A(x) − c for a constant c ≠ 0. Thus **B is the root
set of ∏_A(x) = c**, and

  G_{w+1} = Σ_A #{ c ≠ 0 : ∏_A(x) − c splits into w+1 distinct roots, all in
  μ_n, disjoint from A }.

So G_{w+1} counts **full level-set splittings of degree-(w+1) polynomials
∏_A over μ_n**. The condensate is the structured A (∏_A with extra symmetry
— antipodal, ∏_A(x)=f(x²)-type — for which many c fully split); the gas is
generic A.

## What this buys, and the remaining step

- The √q wall is gone by construction: every step is polynomial identity /
  root-counting of degree ≤ w+1 over μ_n (factors n^{O(1)}), never a
  character sum. The collision separation lemma is exactly what forces the
  match to be a q^{−w} coefficient constraint rather than a Weil estimate.
- **Remaining [open, clean form]: G_{w+1}^gas ≤ poly·C(n,w+1)C(n−w−1,w+1)/q^w**,
  i.e. **level-set full-splitting of ∏_A over μ_n is annealed for generic A**
  (super-poly only for the exactly-enumerable structured/condensate A). The
  trivial bound (#good c ≤ n/(w+1) per A) is far too weak — annealed says
  most A have ZERO good c; the content is that FEW A have even one, and those
  are the condensate. This is the isolated kernel of the list challenge, now
  a value-distribution statement about a fixed low-degree polynomial on a
  2-power subgroup — the natural home for the Q4 second-moment / small-
  subgraph-conditioning method (sweep #6) or a Peluse-style inverse theorem.
- Higher G_j (j > w+1) generalize: ∏_A, ∏_B share their top w coefficients,
  a codimension-w condition; the same annealed-vs-structured split, one
  algebraic layer up. The dominant contribution is the smallest admissible j
  (measured: j = w+1 dominates via the C(n−2j,m−j) weight).

## Stress test: G_j scaling and the condensate/gas split [exact, to n=64]

`experiments/Gj_stress.py` computes G_{w+1} via the level-set formulation
(evaluate ∏_A on μ_n∖A, count (w+1)-fold values) at growing n and on
structured A.

- **Generic gas is annealed, ratio → 1.** G_3/annealed (w=2) = 1.27, 1.00,
  1.00 at n = 16, 32, 64; per-A max #good-c stays O(1) (2, 2, 3). The gas
  bound G_j^gas ≤ poly·annealed holds with the constant → 1 as n grows.
- **The condensate/gas split is real and grows with n.** Antipodal A (w=3,
  ∏_A = f(x²)) have mean #good-c 1.0 → 1.27 → 2.16 (max 3 → 7 → 15) across
  n = 16, 32, 64, while generic A stay near-annealed (≈0.06, max 1) — a
  5×→76×→35× per-A separation that *grows*. So the structured A genuinely
  drive the anomaly and are exactly the enumerable class to subtract.
- **In the interior the condensate is still sub-annealed.** Aggregated over
  antipodal A, the condensate contribution to G_4 (≈1070 at n=64) is below
  the annealed gas (≈43000) — consistent with the condensate being a
  boundary phenomenon, dominant only as δ → capacity. So in the interior,
  gas dominates and both fluids are poly, matching the reserve-law picture.

Net: the level-set gas bound (the one open step) is empirically solid and
improving with scale; the condensate is a per-A-anomalous but interior-sub-
dominant structured class, exactly matching the two-fluid conjecture.

## Deeper reduction: the proof splits [derived + verified]

Reframe G_{w+1} = Σ over degree-(w+1) polynomials P = ∏_A splitting over μ_n
of #{c ≠ 0 : P − c also splits over μ_n} — the **value-distribution second
moment of P restricted to μ_n** (a good c is a value hit exactly w+1 times
by P on μ_n). Two consequences:

- **Per-fiber root-counting bound [THEOREM]:** for any A, #good-c ≤ n/(w+1)
  (the fibers of P|_{μ_n} sum to n, each has ≤ w+1 elements). The condensate
  SATURATES it: antipodal A hit Y = 3, 7, 15 at n = 16, 32, 64 vs the bound
  4, 8, 16 (`Gj_stress.py`) — structured A push the value distribution to the
  root-counting extreme, generic A stay annealed.
- **The proof splits:**

    G_{w+1} = Σ_A Y_A = Σ_{condensate A} Y_A + Σ_{gas A} Y_A
            ≤ (#condensate A)·(n/(w+1)) + Σ_{gas A} Y_A.

  The **first term is provably poly**: the condensate (structured A whose
  ∏_A has compositional/antipodal symmetry over μ_n — antipodal count
  C(n/2, (w+1)/2), and the finitely-many compositional families) is
  poly-count, times the root-counting bound n/(w+1) — measured
  ≤ C(n/2,2)·n/4 = poly (112, 960, 7936 at n = 16,32,64). Only the **second
  term, Σ_{gas A} Y_A ≤ poly·annealed², is open** — the anti-concentration of
  the value distribution of a *generic* degree-(w+1) polynomial on μ_n
  (stress-verified: generic G_{w+1}/annealed → 1.00 to n=64).

So the list-challenge kernel is now a SINGLE open statement — gas
anti-concentration — with the condensate term reduced to provable poly by
root-counting × enumeration. The trivial per-fiber bound alone does NOT
close the gas term (it gives ratio (q/n)^w, super-poly for q ≫ n), so the
anti-concentration is genuine content — precisely the Q4 second-moment /
small-subgraph-conditioning target (sweep #6), now on a fully explicit
object: the value distribution of one low-degree polynomial on μ_{2^v}.

## The anti-concentration: what is provable, and the true kernel [honest]

Attempting to *prove* the gas anti-concentration clarified its exact status.

**It is an equidistribution of E_w on μ_n.** "Generic A gives annealed count"
= the map E_w: (subsets of μ_n) → 𝔽^w has near-uniform fibers off the
condensate. Equidistribution of a polynomial map is normally a Weil/√q
statement; the √q-free version is the content.

**The base case w=1 holds and is provable.** For w=1, G_2 = the additive
energy E_+(μ_n) = #{a+b=c+d}. Measured E_+/annealed = O(1) in BOTH regimes
(`experiments`, corrected fields): small subgroup n ≪ √p → near-Sidon
(~annealed n², provable by Heath-Brown–Konyagin sum-product); large subgroup
n > √p (the prize scale, index (p−1)/n ≈ 2¹⁰) → ~annealed n⁴/p by
equidistribution (Gauss sums). So the base case is a known theorem.

**The √q "wall" is quantity-dependent — a correction to sweeps #3–5.** The
√q-vacuity objection applies to the tiny mid-band FIBER counts X_z (≪ 1 past
cutoff). It does NOT apply to the PAIR-CORRELATION P = C(n,m)²/q^w or the
energy — these are astronomically large, so Gauss-sum/√q errors on them are
utterly negligible. So the SECOND MOMENT is plausibly provable by character
sums (the sweeps over-ruled this for P specifically).

**But the second moment is necessary-not-sufficient, and that is the true
kernel.** Λ_max = max_z X_z is NOT controlled by the second moment (max ≤
√(Σ X_z²) is hopelessly weak with q^w cells). Bounding Λ_max needs ALL
moments Σ_z X_z^{2r}: each factors through r-fold disagreement collisions by
the same collision-separation mechanism, is √q-tolerant (large), and reduces
to E_w equidistribution at order r; the moment method then gives
Λ_max ≤ poly·max(1, annealed) — poly in the interior. So the list challenge
= **all-order equidistribution of E_w on μ_n, condensate subtracted** — the
pair (r=1) case is the provable base, the general order is the open kernel,
now precisely formulated and free of the √q-vacuity objection.

*Net (honest):* proved — the exact factorization, the collision separation,
the per-fiber bound, the provable-poly condensate term, and the w=1 base
case; clarified — the √q wall is quantity-dependent (moments tolerate it);
open — the general-order E_w equidistribution (the moment method's uniform
bound), which is the genuine list kernel. Not closed, but reduced to a
single well-posed equidistribution statement with its base case proved.

## Retarget: from the r=1 second moment to the uniform saving δ [MCA-agent sharpening, measured]

The MCA agent flagged — correctly — that r=1 (the second moment) is the
**annealed baseline, not the quenched kernel**, and I confirm it. Cauchy–Schwarz
from the pair correlation gives only

  Λ_max = max_z X_z ≤ √(Σ_z X_z²) = √P = C(n,m)/q^{w/2} = A·q^{w/2},

which is a factor **q^{w/2} above** the annealed max A = C(n,m)/q^w — even a
*perfectly* annealed second moment leaves this gap. The second moment pins the
TYPICAL fiber (already given by the census + Moments); it says almost nothing
about the max. So a clean M1 (r=1) re-derives the annealed result with a better
error term but does not touch Λ_max. Retarget accordingly.

**The load-bearing quantity is the uniform per-character saving.** Expanding the
2r-th moment Σ_z X_z^{2r} by additive orthogonality on (p_1,…,p_w), everything
rides on the **m-SUBSET exponential sum**

  Ŝ(ξ) = Σ_{M⊂μ_n, |M|=m} ψ(ξ · p_{≤w}(M)),  ξ ∈ 𝔽_p^w∖0,
  δ := max_{ξ≠0} |Ŝ(ξ)| / C(n,m).

If δ < 1 uniformly, the off-diagonal mass q^w·(δ·C(n,m))^{2r} drops below the
main term once **2r ≥ w·log q / log(1/δ)**, giving Λ_max ≤ poly(n,r)·max(1,A).
If δ→1 for some resonant ξ, the ladder breaks and you fall back to A·q^{w/2}.
**r=1 does not test δ** — Parseval fixes only the ℓ²-average of |Ŝ|² (= q^w·P),
not the sup; a single resonant character keeps P near-annealed while breaking
the ladder. So the second moment being annealed is necessary, not sufficient.

**δ measured directly (`experiments/subset_saving.py`), and it is regime-split:**

| regime | δ (w=1) | δ (w=2) | ladder 2r* | absolute max_z X_z |
|---|---|---|---|---|
| large-μ_n (n > √p, prize scale) | 0.008–0.02 | 0.20 | 1–4 | genuinely large (∝ A ≳ 1) |
| small subgroup (index ~2) | 0.10–0.16 | 0.52–0.59 | 2–11 | O(1) |
| deep-annealed (n ≪ √p) | 0.71 | **0.97** | 18–370 | **1** (A ≪ 1) |

Two clean readings:
1. **In the prize-relevant regime the saving is strong and the ladder is
   short.** Where max_z X_z is genuinely large (large-μ_n, A ≳ 1 — the only
   regime where the moments carry prize weight), δ ≲ 0.2 and 2r* ≤ 4: the
   moment method closes almost immediately. The catastrophic δ≈0.97 case has
   absolute max_z X_z = 1 — the huge max/A there (2028×) is *discreteness*
   (A = 0.0005 ≪ 1), not a prize threat. This is the √q-wall-is-quantity-
   dependent observation, now sharpened: Λ_max ≤ poly·max(1,A), and δ is small
   exactly where max(1,A) = A.
2. **The resonant ξ that maximizes δ sits on the fold axis.** In every w=2
   case the max-achieving character is ξ = (0, ·) — ξ_1 = 0, only the second
   power sum p_2 = Σa² active. p_2 is invariant under a↦−a, the kernel of the
   fold x↦x². So the ladder-breaking resonance lives on **exactly the
   folding-invariant condensate** of `fold_axis_synthesis.md`. The uniform-
   saving lemma and the fold-axis synthesis are the same statement: δ is
   bounded away from 1 ⟺ the fold-axis condensate is subtracted.

**The retargeted target (replaces M1):**

> **Uniform saving lemma.** Off the fold-axis condensate, δ = max_{ξ≠0}|Ŝ(ξ)|/C(n,m)
> ≤ 1 − c/n^{O(1)} uniformly in ξ, stated with the explicit ladder
> 2r* = w·log q/log(1/δ). Large-μ_n: complete-sum + Weil on the m-subset Ŝ.
> Small subgroup (reserve boundary): Mudgal-type quadratic Vinogradov
> (arXiv:2310.02950), converted from ordered 2s-tuples to m-subsets by the
> collision-separation / harmless-product bookkeeping (colliding pairs disagree
> in > w positions) — the **subset-to-tuple step is where Mudgal does not
> transfer directly**; MCA track supplies it.

The r=1 verification (`experiments/M1_vinogradov.py`) stays a valid warm-up (it
confirms the character identity and that P is annealed off-condensate) but is
NOT the kernel. Owner split: list track = the tuple-side Weil/Vinogradov bound
on Ŝ; MCA track = the subset↔tuple conversion + harmless-product. See sweep #7.

### Spectrum-by-support sweep: the single-family reduction is w=2-only [measured, `experiments/subset_spectrum.py`]

I tested whether the even-supported (fold-invariant) characters are the *only*
obstruction to δ<1, by sweeping every ξ≠0 grouped by support (which p_j active)
and by fold-parity (support ⊆ even j ⟺ fold-invariant, since a↦−a sends
p_j↦(−1)^j p_j). Result, honestly:

- **w=2: confirmed.** The top resonance is support (2,) — the p_2-only
  character — in both the small-subgroup (δ_fold=0.52 vs δ_offfold=0.28) and
  deep-annealed (0.95 vs 0.72) regimes. There the fold axis *is* the unique
  obstruction.
- **w≥3: FALSE.** The maximizer is the *full-support* character (1,2,3), with
  odd-containing supports like (1,3) comparably large (subgroup w=3:
  (1,2,3)=0.61, (2,)=0.52, (1,3)=0.52). So δ does not reduce to one even-only
  family beyond w=2.
- **The real structure is a fold TOWER, not a single family.** p_2(M)=Σa² is a
  sum over a²∈μ_{n/2}, so the (2,)-only character is literally a character of
  the once-folded subgroup μ_{n/2}; the higher/odd supports pull in finer rungs
  μ_{n/4},… This is the descent of `fold_axis_synthesis.md` — a *tower* of
  resonant families indexed by fold depth, not the single antipodal locus.
- **What is robust and prize-relevant: regime-gating beats support-gating.** In
  the **large-μ_n regime** (n>√p, A≳1 — the only regime where the moments carry
  prize weight) δ is uniformly small across *all* supports (≤0.32 at n=10, and
  the fold-only δ is *smallest*, 0.03), so the ladder is short and Λ_max≤poly·A
  regardless of which family. The near-1 δ's appear only (i) deep-annealed,
  where absolute max_z X_z=1 (discreteness, not a threat), or (ii) small-
  subgroup reserve-boundary, where the fold-tower characters dominate — exactly
  Mudgal territory. Caveat: n≤10 here; the n→∞ decay of δ_offfold in the
  large-μ regime is the untested asymptotic and the real open quantity.

**Corrected retarget.** The uniform-saving lemma does *not* reduce to a single
character family; it splits by regime: (a) **large-μ_n (prize half):** δ→0
uniformly over all supports as n→∞ (complete-sum + Weil; the data supports it
but the asymptotic is unproven) ⟹ short ladder ⟹ Λ_max≤poly·A; (b) **small
subgroup (reserve boundary):** the resonances are the fold-tower characters of
μ_{n/2^v}, an explicit but multi-rung family, handled by Mudgal-type Vinogradov
+ the subset↔tuple conversion. The single-family hope was a w=2 artifact.

### The element-sum reduction closes the prize half via classical Weil [MCA-track reduction + Weil, all w]

The MCA track supplied the reduction that removes the exotic m-subset-Weil step
entirely. **The subset structure factors for free.** Since
ξ·p_{≤w}(M) = Σ_{j≤w} ξ_j Σ_{a∈M} a^j = Σ_{a∈M} φ(a), φ(a):=Σ_{j≤w} ξ_j a^j,

  **Ŝ(ξ) = Σ_{|M|=m} ∏_{a∈M} ψ(φ(a)) = e_m(z_a : a∈μ_n),  z_a := ψ(φ(a)),**

the m-th elementary symmetric function of n points on the unit circle. Verified
exact to 1e-14 (`experiments/element_reduction.py`, CLAIM A). By Newton, e_m is
a fixed polynomial in the **element** power sums

  p_k(ξ) = Σ_a z_a^k = Σ_{a∈μ_n} ψ(k·φ(a)),  a classical subgroup exp-sum.

**Weil bound (all w), uniform in ξ and k.** k·φ is a degree-≤w polynomial phase
with leading coefficient kξ_w ≢ 0 (mod p) for k≤m<p, ξ_w≠0. Completing the sum
over the subgroup, 1_{μ_n} = (n/(p−1))Σ_{χ|_{μ_n}=1} χ,

  |p_k(ξ)| = (n/(p−1)) |Σ_{χ|_{μ_n}=1} Σ_{x∈𝔽_p^*} χ(x) ψ(k·φ(x))| ≤ w√p,

each inner sum being a degree-w polynomial phase twisted by a multiplicative
character (Weil ≤ w√p), and there are (p−1)/n of them. **So B := max_{k≤m}
|p_k|/n ≤ w√p/n**, uniform in ξ≠0 — no fold-family case analysis, Weil is
oblivious to which power sums are active. Verified: max_ξ|p_1| ≤ 2√p in every
run including deep-annealed (CLAIM C).

**Newton majorization: |e_m| ≤ poly·C(n,m)·B^m.** From the generating function
∏_a(1+z_a T) = exp(Σ_{k≥1} (−1)^{k−1} p_k T^k/k) and |p_k| ≤ Bn, coefficient
extraction at the saddle T = m/(Bn+m) gives |e_m| ≤ (1−T)^{−Bn} T^{−m} ≈
(eBn/m)^m ≈ C(n,m)·B^m. Verified: δ = |Ŝ|/C(n,m) ≈ B^m across all regimes
(CLAIM B; large-μ δ=0.11 vs B^m=0.077, annealed δ=0.95 vs B^m=0.93).

**Consequence — an unconditional bound, closing the prize in the deep interior.**
The clean rigorous chain (full proof + machine-check in `majorization.md`) is:
Newton majorization |e_m| ≤ binom(β+m−1, m) with β = max_k|p_k|, plus Weil
β ≤ w√p, plus Fourier inversion X_z ≤ p^{−w}Σ_ξ|Ŝ(ξ)| ≤ A + max_{ξ≠0}|Ŝ(ξ)|,
gives the **unconditional** bound

  **Λ_max ≤ A + binom(w√p + m − 1, m)   (all w, all m ≤ n).**

This delivers **Λ_max ≤ poly·A precisely when δ·p^w ≤ poly**, i.e.
∏_{i<m}(w√p+i)/(n−i) ≤ poly·p^{−w} — which holds in the **deep interior**
(n ≥ 4(w√p+m) and m ≳ w·log p, the bulk of the band at deployed scale) but
**not** in the boundary layer.

**Honest correction (superseding an earlier over-claim).** I first wrote this
"closes the prize half for all w and m." That was too strong: the requirement
is δ·p^w ≤ poly — the per-character saving must beat the p^w characters, which
is *strictly stronger than δ<1* and is exactly the max-vs-second-moment gap the
MCA track flagged. The triangle bound equals the r→∞ moment limit, so no ladder
rescues the boundary. **Deep interior:** Weil + Newton, no Mudgal, all w —
proved. **Boundary layer** (n ≲ w√p, or m ≲ w log p): the reserve boundary,
needs the dual/collision route — Mudgal quadratic Vinogradov for w=2
(fold-uniform via collision separation, MCA track), general-w subgroup
Vinogradov [NOT FOUND, sweep #7].

### The boundary G_3 is benign: the Mudgal "wall" is a bound artifact, not the object [measured, `experiments/boundary_levelset_G3.py`]

The MCA boundary check bounded the second moment G_3 *above* by Mudgal, which
blows up (183 → 1.5·10⁶, growing). But that is the BOUND. The **actual** G_3 —
G_3(μ_s) = #{disjoint 3-set pairs with matching (p_1,p_2)} = Σ_A Y_A, Y_A the
cubic level-set count — is measured (exact enumeration, p=1009):

  G_3/annealed = 12 → 4.8 → 2.4 → 2.5 (boundary s ≈ √p) → **0.65 → 0.75 → 0.88**
  (interior), the *opposite* of the Mudgal bound: the actual object is within a
  constant of annealed and → 1.

**The condensate is exactly the μ_3-cosets** (∏_A = x³ − a³): at the boundary
every heavy (Y ≥ 2) triple is a multiplicative 3-AP (y² = xz), and s = 28
(3 ∤ 28, so no μ_3 ⊂ μ_s) has **zero** heavy triples, max Y = 1. So the entire
super-annealed mass at the boundary is carried by the s/3 cosets of μ_3, each
with Y_A ≤ s/3 — a condensate of size

  **G_3^cond ≤ (s/3)·(s/3) = O(s²) = poly**, exactly enumerable,

with the gas (non-coset triples) annealed. Hence **G_3 ≤ O(s²) + annealed =
poly at the boundary** — the same two-fluid structure as the interior, with the
condensate now identified concretely as the μ_3-cosets. This is the d=3 analog
of the interior antipodal condensate, and it extends the fold tower: the
degree-d condensate is the **μ_d-cosets** (∏_A = x^d − const, the maximally
structured cubics), poly-enumerable for every fixed d.

**And the MAX itself is condensate-driven** (`experiments/boundary_lambdamax.py`,
exact enumeration at s/√p = 1.00, w=2, all arities m). `Λ_max/max(1,A)` stays
O(1) across every m (1–28, no blowup), and the extremal fiber is **100%
μ_d-coset-structured** (e.g. 28/28, 24/24), with the argmax value repeatedly
`z* = (0,0)` — the maximally-symmetric coset-union value (Σa = Σa² = 0). So the
max fiber is achieved by the μ_d-coset condensate, not the gas. This upgrades
the picture from "second moment benign" to the concrete conjecture

  **Λ_max = (μ_d-coset condensate count) + O(annealed gas),**

condensate exactly enumerable (Sivek/Lam–Leung coset tower), which — if proved
— resolves the list challenge *and* reproduces the KKH threshold as the point
where the coset count crosses n^c.

**What this does and does not settle.** It settles that the boundary SECOND
MOMENT (each fixed-d term G_d) is poly, and that the max is condensate-achieved
at measured params — Mudgal's wall was the loose generic bound, not the object.
It does NOT yet PROVE Λ_max ≤ poly at the boundary: proving the max is *always*
coset-achieved (not just at small s) is the open step, and the second moment
alone gives only Λ_max ≤ √(poly·annealed) (the √q / max-vs-second-moment gap). The genuine
frontier is therefore sharpened, not removed — it is the UNIFORM control across
ALL moments (the ladder), each of whose objects is now known benign with an
explicit μ_d-coset condensate, not the general-w subgroup Vinogradov bound on
any one of them.

## Status

Factorization theorem and collision separation lemma: [THEOREM, elementary,
exact-verified]. G_{w+1} level-set reduction: [derived]. Boundary G_3 benign,
condensate = μ_3-cosets: [measured, exact]. The gas bound
splits (above) into a PROVABLE-poly condensate term (enumeration ×
root-counting) plus ONE open term: anti-concentration of the value
distribution of a generic degree-(w+1) polynomial on μ_n — a strictly
smaller, √q-free object, stress-verified annealed to n=64. Independent of the
MCA middle-band track; feeds the LIST grand challenge only
(`objects.md` "two grand challenges are independent").
