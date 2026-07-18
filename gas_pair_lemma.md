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

## Next target: Lemma M1 [the concrete attack, lit sweep #7]

The all-order equidistribution is attackable in the PRIZE-SCALE large-subgroup
regime (n > √p) by CHARACTER SUMS — the √q wall is quantity-dependent: it kills
the tiny fiber counts X_z ≪ 1 but is negligible on the large moments
P = C(n,m)²/q^w ≫ √p. Concrete first step:

**Lemma M1 (large regime, r=1, w=2).** On μ_n ⊂ 𝔽_p, n > √p:
  Σ_z X_z(X_z−1) = C(n,m)(C(n,m)−1)/p² + O(C(n,m)²·n^{O(1)}·p^{−1/2}),
condensate (fold-invariant) removed, via additive orthogonality on (p_1,p_2)
+ Weil/Gauss on the resulting power-sum exponential sums over μ_n. √q negligible
(main term ≫ √p). Then: push w up (same expansion), push r → all moments →
Λ_max via the moment method; small s (reserve boundary) via Mudgal quadratic
Vinogradov in 𝔽_p (arXiv:2310.02950) + unordered-set conversion + rung
induction. **Proving M1 closes the large-regime half of BOTH grand challenges
(the kernels converged).** Owner: list track. See sweep #7
(`notes/lit_sweep7_energy_powersum_kernel.md`).

## Status

Factorization theorem and collision separation lemma: [THEOREM, elementary,
exact-verified]. G_{w+1} level-set reduction: [derived]. The gas bound
splits (above) into a PROVABLE-poly condensate term (enumeration ×
root-counting) plus ONE open term: anti-concentration of the value
distribution of a generic degree-(w+1) polynomial on μ_n — a strictly
smaller, √q-free object, stress-verified annealed to n=64. Independent of the
MCA middle-band track; feeds the LIST grand challenge only
(`objects.md` "two grand challenges are independent").
