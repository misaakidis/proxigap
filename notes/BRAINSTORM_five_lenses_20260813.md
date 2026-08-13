# BRAINSTORM — the last open problem, through five lenses
**2026-08-13.** One more round on the single open statement after the unification:
**pigeonhole-sharpness of the moment map `Φ_h(A) = (p₁(A),…,p_h(A))` on `μ_n ⊂ 𝔽_p`** — its
fibre count `f(v)` is the average `C(n,j)/p^h` for every `v` except the crystal directions.
Equivalently `m₀ = O(1)`; equivalently a *second-moment product formula*.
Code `experiments/brainstorm_five_lenses.py`, data `notes/data_brainstorm_five_lenses.txt`.

> **The convergence.** All five lenses land on the *same* object — **equidistribution of a sparse
> polynomial map over a multiplicative subgroup** — and the *same* governing literature:
> **Vinogradov's mean value + Bourgain–Glibichuk–Konyagin subgroup sums**. The sharpest single
> identification this round:
>
> > **The prize's remaining problem is a finite-field Vinogradov Mean Value Theorem for `μ_n`,
> > modulo the crystal.** `R := Σ_v f(v)² = #{(A,A') : p_i(A)=p_i(A'), i≤h}` is *exactly* the
> > Vinogradov system of degree `h` with variables restricted to `μ_n`; equidistribution is the
> > statement that its excess over the diagonal, after deleting crystal fibres, is `O(C(n,j))`.
>
> And one honest **correction to the unification note**: the "average over dilated windows" lever
> I proposed there is *void* — dilation is an automorphism of `μ_n` that fixes the crystal, so it
> re-labels the fibres without mixing them (measured: `f(0)` invariant across all `φ(n)`
> dilations). The only additive re-keying moves *off* the subgroup and breaks smoothness. This is
> not a dead end but a **structural explanation of why the bound side resists averaging** where the
> attack side (Theorem C, averaging over *fields*) did not.

---

## 1. Mathematician — `𝒟_h` is not merely MDS, it is a narrow-sense cyclic (BCH/RS) code

`𝒟_h = {v : v̂(i)=0, i=1..h}` has its zeros at `ζ¹,…,ζ^h` — **consecutive** — so it is the
**narrow-sense BCH code of designed distance `h+1`**, which for evaluation set all of `μ_n` is a
cyclic Reed–Solomon code. Three consequences the "MDS" label hid:

- **Shift-invariance is structural, not incidental.** R2's key input (`m₀` well-defined) is just
  cyclicity. Everything invariant under `A ↦ A+1` is a statement about the automorphism `x ↦ ωx`.
- **The binary minimum distance question has a name.** "Minimum weight of a `{0,1}` codeword of a
  narrow-sense RS code over `μ_{2^b}`" — and Conjecture W (it equals `M = 2^{⌈log₂(h+1)⌉}`, not the
  MDS value `h+1`) is a **Reed–Muller-tower** statement: `M` is exactly an RM minimum distance, and
  the doubling `n = 2^b` with the 2-adic descent (the `ε`-folding `1_A(β) − 1_A(β+n/2)`) is the RM
  recursion `RM(r,m) ⊃ RM(r,m−1)`. **Route:** prove Conjecture W by identifying the `{0,1}`-subcode
  of the RS code with an RM-like tower via the fold, using Griesmer/descent — this closes the "(i)"
  half of R4 and is self-contained coding theory, no arithmetic.
- **`m₀` is a "minimal codewords" count.** Minimal-support codewords of a linear code (Massey's
  secret-sharing objects) have a developed theory (Ashikhmin–Barg). Our minimal solutions are the
  minimal-support `{0,1}` codewords. **Route:** import minimal-codeword bounds — though these are
  usually lower bounds; the upper bound `m₀ = O(1)` is the hard direction.

## 2. Information theorist — `Φ_h` as a deterministic extractor; the second moment is a Rényi gap

The pushforward `μ := (Φ_h)_*(\text{Unif on weight-}j)` should have min-entropy `≈ h log₂ p`
(full) minus `O(log)`. That is exactly the statement that **`Φ_h` is a deterministic extractor for
the flat "weight-`j` subset-of-`μ_n`" source.**

- The **collision entropy** `H₂(μ) = −log Σ_v f(v)²/C² = −log(R/C²)` is what `R` measures, and
  `H₂ = H_∞` up to the crystal is precisely equidistribution. The measured `R − C(n,j)` excess
  (data §I) is the Rényi gap `H_max − H₂`.
- **Route (extractors):** the moment map is a *polynomial source* / *variety source*; Bourgain's
  and Gabizon–Raz's finite-field extractors handle sources supported on curves. The moment curve
  `γ(a) = (a,…,a^h)` is the rational normal curve — the *most* extractable variety. A
  variety-source extractor bound for the RNC intersected with a multiplicative subgroup would give
  min-entropy directly.
- **The honest obstacle, seen in the data:** `R`'s excess is dominated by **non-crystal** fibres
  (crystal `f(0)` is only 1.5–2.8% of `R − diag`, data §I). So the excess is *generic*
  equidistribution error, not a structured spike — which is good (no conspiracy) but means the
  bound must be genuine equidistribution, not a structural deletion.

## 3. Coding theorist / additive combinatorialist — the Vinogradov identification (the crown)

Write `N² `-style: `R = Σ_v f(v)² = #{(A,A') : p_i(A) = p_i(A') ∀ i ≤ h}`. Setting
`D = 1_A − 1_{A'} ∈ {−1,0,1}^n`, this is `#{D : Σ_a D_a a^i = 0, i = 1..h}` — the number of
solutions of the **Vinogradov system**
`Σ_r x_r^i = Σ_r y_r^i (i = 1..h)` with the `x,y ∈ μ_n` and `{−1,0,1}` selection.

> **This is Vinogradov's Mean Value Theorem, restricted to `μ_n ⊂ 𝔽_p`.** The integer VMVT is the
> Bourgain–Demeter–Guth / Wooley theorem (decoupling / efficient congruencing); the finite-field
> version (Bourgain–Demeter, and the `𝔽_p`-VMVT literature) is exactly `R`'s home.

The equidistribution we need is: `R ≤ (\text{diagonal}) + (\text{crystal}) + O(C(n,j)² / p^h)` —
the VMVT "main term = diagonal + off-diagonal" with **the crystal as the extra main term unique to
the subgroup restriction.** Two routes:

- **Decoupling.** Import `ℓ²` decoupling for the moment curve over `𝔽_p`; the subgroup restriction
  is a "sparse" input decoupling handles. This is heavy machinery but it is *the* sharp tool and it
  targets exactly `R`.
- **Efficient congruencing / self-similar descent.** Wooley's method is an *induction on the
  degree*, and our problem has a native induction: "modulo the crystal" = modulo the whole 2-tower
  of subgroups, and quotienting `μ_n` by `μ_M` (the `ε`-fold) descends the moment system to
  `μ_{n/M}` with a *smaller* `h`. **This is the one route that is natively ours** — the fold is
  already the descent step, and efficient congruencing is the same shape. Worth developing: does
  one fold reduce `(n, h)` VMVT to `(n/2, h/2)` VMVT with a controlled constant?

## 4. Cryptographer — universal hashing, the k-sum count, and why re-keying fails on the bound side

`Φ_h` is the **polynomial (Carter–Wegman) hash** `A ↦ (Σ_a a^i)_{i≤h}` — evaluation of the
subset's indicator at the `h` fixed points `ζ¹,…,ζ^h`. Polynomial hashes are *universal*, and
**universality is exactly a second-moment bound** `Pr[collision] ≤ 1/p^h`. So the tool that would
close the problem is standard — *if* the hash were keyed.

- **The lever, and its measured failure.** Re-keying by dilating the window `{1,…,h} → {u,…,uh}`
  looked like a `φ(n)`-key family (unification §4). **It is not:** dilation by `u ∈ (ℤ/n)^*` is the
  automorphism `a ↦ a^u` of `μ_n`, which *fixes the crystal*, so `f(0)` is **invariant** across all
  dilations (data §III: `avg = single-window = 6` in every cell). Galois-conjugate windows do not
  mix fibres. **The only re-keying that mixes is additive** — evaluating at `ζ^i + c`, i.e. moving
  the evaluation points off the subgroup — and that is exactly the smoothness the prize forbids.
- **Why this is informative, not just negative.** It explains the asymmetry with Theorem C: the
  *attack* side could average over **fields** (`p` free) because distinctness is a per-integer
  event; the *bound* side is at a **fixed `p`** and the only free parameter compatible with
  smoothness (the dilation) is an automorphism. So *the bound side has no free key*, and a
  second-moment proof must come from genuine equidistribution (lens 3), not from hashing generality.
- **k-sum / SIS framing.** Finding a zero-sum of the moment curve is Wagner's `k`-list problem /
  short-integer-solution `Hx = 0` with `H` the moment matrix; the birthday prediction for the
  solution count *is* `C(n,j)/p^h`. "The count matches birthday" = "the moment curve is
  `k`-sum-generic" = equidistribution again. This is the same statement in the algorithmic dialect,
  and it says the obstruction is real (a proof would be a de-randomization of generalized birthday
  for a structured input).

## 5. Geometrician — zero-sums on the rational normal curve; Cayley–Bacharach rigidity

`Σ_{a∈A} γ(a) = 0` with `γ` the moment curve is a `{0,1}`-coefficient linear syzygy among points
of the **rational normal curve** `𝒞 ⊂ ℙ^h`. The RNC is the variety of minimal degree; any `h+1` of
its points are in general position (this *is* D3/reconstruction).

- **Route (Cayley–Bacharach).** CB-type theorems constrain which subschemes of points on a curve
  can fail to impose independent conditions on hypersurfaces of a given degree. A `{0,1}` zero-sum
  of `s < 2h` points that is *not* a union of `μ_M`-orbits would be an "unexpected" special
  configuration on the RNC. **Conjecture (geometric form of W + rigidity):** below the counting
  threshold, the only `{0,1}` linear syzygies of the RNC over `μ_n` are supported on complete
  `μ_M`-orbits (= intersections with the subgroup-fixed hyperplanes). This is a rigidity statement
  about the RNC's secant/syzygy structure intersected with a multiplicative subgroup.
- **p-adic Newton-polygon face.** The gap of length `h` in `z_A(x)` is a Newton-polygon condition;
  the crystal solutions are the ones whose Newton polygon is a single slope (roots of `x^M − c`).
  A Newton-above-the-vertices / Dwork-style argument might force the polygon to be pure below
  threshold — an arithmetic-geometry route to W distinct from the RM tower of lens 1.

---

## 6. Character-sum bridge — all five meet at subgroup exponential sums (measured)

Fourier-expanding the fibre count,
`f(v) = p^{−h} Σ_{t} e_p(−t·v)·S(t)` with `S(t) = Σ_{|A|=j} e_p(t·Φ_h(A))`, and `S(t)`
factorises through the **one-variable subgroup exponential sum**

> **`G(t) = Σ_{a∈μ_n} e_p(t₁a + t₂a² + ⋯ + t_h a^h)`.**

Deviation of `f` from flat is controlled by `|G(t)|` for `t ≠ 0`. **Measured (data §II): the
directions with the largest `|G(t)|` are exactly the coset-periodic ones** — every top-6 direction
at `p = 97, 641` has `t₁ = 0` and `f_t(x) = t₂x²` constant on `μ₂`-cosets (period `M = 2`). So:

> **the crystal directions ARE the non-cancelling directions of `G`.** Pigeonhole-sharpness ⟺
> `G(t)` has square-root cancellation off the crystal directions.

This is precisely the regime of **Bourgain–Glibichuk–Konyagin** (and Heath-Brown–Konyagin,
Bourgain–Chang) bounds on exponential sums over multiplicative subgroups — the literature the L2
note already flagged for the *attack* side, now doing double duty on the *bound* side. **Honest
caveat (also in the data):** at `n = 16` the cancellation is weak (`max|G| ≈ 11–14` vs `n = 16`,
and it *grows* with `p`) because the relevant subgroup `μ_M` is tiny; BGK cancellation is an
asymptotic-in-subgroup-size phenomenon, so small `n` cannot exhibit it. The prize's `n = 2^{20}`
is where it would bite — which is also why no small exhaustive check can confirm or refute the
route.

---

## 7. Ranked routes, with status

| # | route | lens | what it would close | status / cost |
|---|---|---|---|---|
| **1** | **finite-field VMVT for `μ_n`** via decoupling or efficient congruencing | coding/additive | S-B″ directly (`R` excess `= O(C)`) | **heaviest, sharpest**; the fold *is* the congruencing descent — develop that |
| **2** | **BGK square-root cancellation** of `G(t)` off crystal directions | character sums | pigeonhole-sharpness pointwise | measured to have the right shape; import BGK; needs `n` large |
| **3** | **RM-tower / Griesmer** for the binary min distance `= M` | coding | Conjecture W = the "(i)" half of R4 | self-contained; **the most likely near-term win** |
| **4** | **Cayley–Bacharach / Newton-polygon rigidity** of the RNC | geometry | W + "only orbits below threshold" | speculative; a second, independent route to W |
| **5** | **variety-source extractor** for RNC ∩ subgroup | info theory | min-entropy of the pushforward | reframes as known extractor problem |

**The single most valuable next step** is route 3 (prove min binary weight `= M`), because it is
(a) self-contained coding theory, (b) the measured-true "(i)" half of R4, and (c) exactly the
factor-two that makes `C(128,64) = 2^{124}` fit the `2^{127}` budget. Combined with the *disjoint*
half of R4 — which route 1 or 2 would supply — it gives `N_j = C(n/M, j/M)` exactly, i.e. the
prize. Route 1 is the deep one and the fold-as-congruencing observation is the untried idea most
worth a dedicated round.

**Fences.** All of §§1–6 are reframings and route proposals, not results. The Vinogradov
identification (§3) is exact as an identity for `R`; whether known VMVT bounds suffice at prize
scale, restricted to `μ_n`, is open. The character-sum measurement (§6) confirms *shape* at
`n = 16` only, and the note is explicit that small `n` cannot show BGK cancellation. The dilation
correction (§4) is proved (automorphism ⟹ `f(0)` invariant) and verified. Conjecture W and the
rigidity conjecture (§5) remain measured, not proved.
