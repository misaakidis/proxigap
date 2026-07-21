# The two-constraint spectral lemma: it does NOT hold by this route, and the range claim must be withdrawn

*2026-07-21. Settles the lemma the demoted dense-range Proposition (`tex/sections/22-dense-zone-theorem.tex`)
hangs on. Reconciles `annulus_R3_extension.md` against `fetch_OSV_Shkredov_2003.md §3`.
Numerics: `experiments/spectral_lemma_check.py` (exact FFT, moment identities verified to full
precision). **Outcome: negative.** The referee's arithmetic objection is correct and is fatal;
I prove an extremality result showing no argument in this input-class can work. Tags per discipline.*

> **LEMMA (as posed).** For `n = 2^v | p−1` with `p^{2/3+ε} < n < p^{3/4}`,
> `S := Σ_{(t,u)≠(0,0)} |P(t,u)|^6 = o(n^6)`, where `P(t,u)=Σ_{a∈μ_n}e_p(ta+ua²)`.
>
> **VERDICT: not provable by the Shkredov-adaptation route. The claimed range is empty for this
> method. The paper's range claim must be withdrawn.**

---

## 1. Reconciliation: `fetch_OSV §3` is right, `annulus_R3_extension.md §2(a)` is wrong

The two notes disagree; the disagreement is resolvable by writing both objects out.

**Shkredov's `E_3`** (`fetch_OSV §3`, Prop 18, proof skeleton step 1) is
```
E_3(Γ) = Σ_x (Γ∘Γ)(x)³ = (1/p²) Σ_{a+b+c=0} |Γ̂(a)|²|Γ̂(b)|²|Γ̂(c)|² ,
```
an **ℓ³ norm in PHYSICAL space** of the autocorrelation — equivalently a **trilinear
convolution form** in `|Γ̂|²`, with the three frequencies **constrained** (`a+b+c=0`).

**Our `R_3`** is
```
R_3 = (1/p²) Σ_{ξ∈𝔽_p²} |P(ξ)|^6 ,
```
a **pure ℓ⁶ norm in FREQUENCY space** — a single frequency raised to the sixth power, with **no
constraint coupling distinct frequencies.**

These are different sixth-moment shapes. `annulus_R3_extension.md §2(a)` asserted "`E_3 = tr` of a
Schatten-3-type functional in these eigenvalues … the `R_3` analogue is `‖P‖_6^6`" — **that step is
the error**: `E_3` is *not* `Σ_a|Γ̂(a)|^6` (that would be the one-constraint 3-fold Vinogradov, a
different object); it is the constrained trilinear sum above. The whole force of Shkredov's proof
lives in that constraint: skeleton steps 3–5 dyadically decompose the **triple** sum and close the
small-level-set part with **Stepanov-type intersection bounds** of `|Γ∩(Γ+δ)|` flavour. A pure ℓ⁶
frequency norm offers no triple sum to decompose and no intersection quantity to bound.

> **Verdict (Job 1).** `fetch_OSV_Shkredov_2003.md §3` is correct: *"Does not extend cleanly …
> replacing the expansion by a 2D Weyl/Vinogradov mean over `(t,u)` is a different argument."*
> `annulus_R3_extension.md §2(a)`'s "the operator/eigenvalue scaffold transfers" is **retracted**.
> The advantage claimed there (exact `R_2` instead of Shkredov's energy bound) is real but
> irrelevant, because the functional it would feed does not exist in our setting — see §2.

---

## 2. The referee's objection is correct, and it is fatal: an extremality theorem

The referee notes that crude interpolation gives `R_3 ≪ n⁴p^{−2η}`, which is `o(n⁶/p²)` only for
`n ≫ p^{1−η}`, far above `p^{3/4}` — so the strength must come from the operator argument. **It
cannot.** The proposed bootstrap's entire input set is: the 2nd moment, the 4th moment, and a
pointwise bound. Against that input set, crude interpolation is *extremal*.

> **Proposition (extremality of interpolation).** Put `X_ξ = |P(ξ)|² ≥ 0` over the `p²` frequencies.
> Suppose only that
> ```
> Σ_ξ X_ξ = p² n      (Parseval, exact)
> Σ_ξ X_ξ² = p²(2n²−n) (= p²R_2, exact — the "advantage")
> X_ξ ≤ M²  for ξ ≠ (0,0)   (any pointwise bound)
> ```
> Then `sup Σ_{ξ≠0} X_ξ³ = M² · Σ_{ξ≠0} X_ξ² · (1+o(1))` — the crude bound is **attained**.
>
> *Proof.* Write `w_ξ = X_ξ²∈[0,M⁴]`, `A = Σ_{ξ≠0}w_ξ`. Then `Σ X³ = Σ w^{3/2}` and `t↦t^{3/2}` is
> convex on `[0,∞)`, so its maximum over the polytope `{0≤w≤M⁴, Σw=A}` is attained at an extreme
> point: `k=⌊A/M⁴⌋` coordinates at the cap `M⁴`, the rest at `0`, with value `k·M⁶ = A·M²`. This
> configuration is compatible with the first-moment constraint: it uses `Σ X = k M² = A/M²` of the
> budget `p²n`, and `A/M² ≤ p²n ⟺ M² ≥ Σw/Σ X ≈ 2n`, which holds with enormous room (measured
> `M² / 2n ≈ 4–5`, §4); the residual first-moment mass is placed at `X→0`, contributing `o(1)` to
> the second and third moments. ∎

> **Corollary.** *No* argument — spectral, operator-theoretic, dyadic, or otherwise — whose only
> inputs are the exact 2nd and 4th moments and a pointwise maximum can beat
> `S ≤ M²·Σ_{ξ≠0}|P|⁴`. In particular the exactness of `R_2` buys **nothing** here: the bound is
> already sharp with `R_2` exact.

Consequently the Lemma via this route is **equivalent** to the pointwise condition
```
M²·p²(2n²−n) = o(n^6)   ⟺   M = o(n²/p).
```
(The same threshold arises from the sharper level-set route: Chebyshev on the exact 4th moment gives
`S ≤ ∫6λ⁵ min(p², 2p²n²/λ⁴)dλ ≈ 2.8 p²n³ + 6p²n²M²`. The first term is the correct "Gaussian" main
term `≍ p²n³` — which is `o(n^6)` exactly when `n ≫ p^{2/3}` — and the second is again the crude
tail, needing `M = o(n²/p)`. So even the optimal use of the 4th moment leaves the same gap.)

---

## 3. Both cutoffs, derived (Job 3)

**Lower cutoff — what the computation actually gives.** With OSV `M ≤ n·p^{−η₂(ε)}`, valid for
`n ≥ p^{3/7+ε}`, and `η₂(ε) = 7ε/27` (`fetch_OSV §2`), write `n = p^α`. Admissibility forces
`ε ≤ α − 3/7`, so the best available saving is `η₂ = (7α−3)/27`. The requirement `M = o(n²/p)` is
`n ≫ p^{1−η₂}`, i.e.
```
α > 1 − (7α−3)/27   ⟺   27α > 30 − 7α   ⟺   34α > 30   ⟺   α > 15/17 ≈ 0.8824 .
```
> **The interpolation route proves the Lemma for `n > p^{15/17+δ}` and for no smaller `n`.**
> This is *strictly inside* the range `n ≥ p^{3/4+ε}` that **B2_weak already covers** by the
> independent `G_tame`/triangle route. The route therefore contributes **nothing new**, and in
> particular says **nothing at all** in `(p^{2/3}, p^{3/4})`.

**Upper cutoff — not derived, and in the wrong direction.** The referee is right that `n < p^{3/4}`
is counterintuitive. It is **not** derived from any computation for our object: it is inherited
verbatim from the hypothesis of Shkredov's Prop 18 (`p^{1/2} ≪ |Γ| ≪ p^{3/4}`), which is *his*
range for *his* object. Our computation has **no upper cutoff**: the requirement is a *lower* bound
`n ≫ p^{1−η}`, and the estimate strictly improves as `n` grows (larger subgroup ⟹ larger `η₂(ε)`
admissible ⟹ easier). The stated interval is thus an artifact of transplanting a hypothesis along
with a theorem that does not transplant.

**The separate (correct) necessary condition, with its constant.** Independently of any method, the
*conclusion* `R_3 = (1+o(1))N_3` requires `N_3 ≫ D_3`:
```
n^6/p² ≫ 6n³ − 9n² + 4n   ⟺   n ≫ 6^{1/3} p^{2/3} ≈ 1.817 · p^{2/3}.
```
Note the constant: the honest crossover is `1.82 p^{2/3}`, not `p^{2/3}`. This matters at any finite
`p` — see §4, where `n=64, p=257` sits at `n = p^{0.749}` (nominally *inside* the advertised range)
yet has `N_3/D_3 = 0.68 < 1`, so the advertised conclusion is already false there.

> **Net on the range:** the method's range is `α > 15/17`; the statement's necessary range is
> `α > 2/3` (with constant `6^{1/3}`); the advertised range `(2/3, 3/4)` is **disjoint from the
> method's range** and therefore **empty for this argument**.

---

## 4. Numerics (`experiments/spectral_lemma_check.py`, exact)

| `n` | `p` | `n=p^α` | `Σ|P|²` vs `p²n` | `Σ|P|⁴` vs `p²(2n²−n)` | `M` | `n²/p` | `M/(n²/p)` | `N_3/D_3` |
|---|---|---|---|---|---|---|---|---|
| 64 | 257 | 0.749 | exact ✓ | exact ✓ | 23.7 | 15.9 | **1.5** | 0.68 |
| 64 | 449 | 0.681 | exact ✓ | exact ✓ | 26.7 | 9.1 | **2.9** | 0.22 |
| 128 | 769 | 0.730 | exact ✓ | exact ✓ | 32.2 | 21.3 | **1.5** | 0.60 |
| 128 | 1153 | 0.688 | exact ✓ | exact ✓ | 35.6 | 14.2 | **2.5** | 0.27 |
| 256 | 3329 | 0.684 | exact ✓ | exact ✓ | 52.5 | 19.7 | **2.7** | 0.25 |

- **The exact moment inputs are confirmed** (`Σ|P|²=p²n`, `Σ|P|⁴=p²(2n²−n)` to full precision).
- **The pointwise condition fails already for the TRUE maximum**: `M/(n²/p) = 1.5–2.9 > 1` and not
  decreasing. The Lemma's requirement is `M = o(n²/p)`; the *actual* max is a constant factor
  *above* the threshold. OSV's guarantee is far weaker still (`n·p^{−1/54} = 57.7, 113, 220` vs the
  true `M = 23.7, 32.2, 52.5`), i.e. OSV is `3–11×` short of even the true max, which is itself
  `1.5–2.9×` short of what is needed.
- **`N_3/D_3 < 1` at every accessible point**, including `n=p^{0.749}`: the advertised conclusion is
  false there because of the `6^{1/3}` constant.
- **The window is nearly untestable at enumerable `p`**: `(6^{1/3}p^{2/3}, p^{3/4})` contains *no*
  power of two at `p=3329`, and exactly one for `p = 12289, 65537, 786433, 5767169` (`n = 1024,
  4096, 16384, 65536`) — all requiring `p²`-sized grids beyond exact enumeration. So the claimed
  range was never numerically checked, and cannot easily be.

---

## 5. What must change in the paper

1. **Withdraw** the dense-range Proposition as stated (`22-dense-zone-theorem.tex`). The range
   `p^{2/3+ε} < n < p^{3/4}` is not established by this or any argument in this input-class.
2. **Replace** with the statement that *is* banked: `R_3 = (1+o(1))(D_3+N_3)` for `d ≤ p^{1/4−ε}`,
   i.e. **`n ≥ p^{3/4+ε}`** — B2_weak, via the independent `G_tame`/triangle (monodromy) route
   (`prove_B2_assemble.md §2`). That is a genuine unconditional dense-range theorem; it is simply a
   different theorem, in a different (higher) range, proved by different means.
3. **State the annulus as open.** `(p^{2/3}, p^{3/4})` is uncovered — exactly as
   `live_routes_B2.md` recorded all along ("neither B2_weak nor MM; **[OPEN]** even for power
   saving"). `annulus_R3_extension.md` should be marked **RETRACTED** on this point, and
   `osv_missing_input_II.md §6`'s "makes the anchor extension unconditional" likewise.
4. **Downstream (important): the field-design section changes.** `23-consequences-and-field-design.tex`
   currently uses the `p^{2/3}` threshold. With the correct threshold `p^{3/4}`, the provable bands
   revert to the pre-extension numbers of `anchored_ladder_field_design.md`: e.g. BabyBear
   `2^{24}–2^{27}` (not `2^{21}–2^{27}`), KoalaBear `2^{24}` only, Goldilocks still none. The
   "provable-domain field" candidates (`3·2^{30}+1`, `9·2^{33}+1`, `3·2^{36}+1`) survive but with
   the narrower `v > (3/4)log₂p` criterion, not `v > (2/3)log₂p`.
5. **The `6^{1/3}` constant** should appear wherever the `p^{2/3}` crossover is stated: the honest
   threshold is `n > 6^{1/3}p^{2/3}`.

## 6. What would actually be needed (for the record)

The missing ingredient is precisely the analogue of Shkredov's skeleton **step 5** — a
Stepanov-type intersection bound — in the two-constraint/parabola setting. For our object that is a
bound on conic–grid intersections `#\{(x,y)∈μ_n×μ_n : (x−y)(x+y+c)=δ\}` (equivalently the level
sets of the quadratic form on `μ_n×μ_n`), which `lit_sweep20 §1B` records as **[NOT FOUND]**:
pointwise `≪|H|^{1/2}` for an irreducible conic at `|H|∼√p` is open (SoTA is the `2/3`-type
Stepanov bound), and the `L²`-pencil version is not in the literature either. Until such an input
exists, the Lemma has no route: by §2 the moment-plus-max input class is exhausted, and by §1 the
constrained-trilinear structure Shkredov exploits is absent.

## 7. Status

| item | verdict |
|---|---|
| Prop 18 transfers to the two-constraint setting | **NO** — different functional (`fetch_OSV §3` right; `annulus §2(a)` **RETRACTED**) |
| Crude interpolation beatable by an operator argument | **NO** — extremality Proposition, §2 |
| Exact `R_2` gives an advantage here | **NO** — the bound is sharp with `R_2` exact |
| Referee's arithmetic objection | **CORRECT and fatal** |
| Range the method actually gives | `n > p^{15/17+δ}` — subsumed by B2_weak, adds nothing |
| Upper cutoff `p^{3/4}` | **not derived** — inherited from Shkredov's hypothesis; no upper cutoff exists for our object |
| Lower cutoff | method: `p^{15/17}`; statement-necessity: `n > 6^{1/3}p^{2/3}` (unrelated) |
| Advertised range `(p^{2/3},p^{3/4})` | **empty for this method — withdraw** |
| Annulus `(p^{2/3},p^{3/4})` | **OPEN** (as `live_routes_B2.md` always said) |
