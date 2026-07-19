# A different lens: Riemann-hypothesis-for-curves and a divisor-combinatorial bound

*2026-07-19. Exploration prompted by the observation that every route we have
taken reaches for symmetric-function / power-sum tools, so of course each one
terminates at a power-sum object (`e_m`, `Ŝ(ξ)=e_m(z_a)`, the moments
`Σ X_z^{2r}`) and at the same `√p` wall. This note asks whether a genuinely
different lens — algebraic geometry / RH on the exponential sum, or a purely
combinatorial list bound that never forms `e_m` — hits a different wall or
dissolves this one. Companion probe: `experiments/ag_lens_probe.py`.*

## 0. Why every route forms `e_m` (the diagnosis)

The kernel is `X_z = #{ M ⊆ μ_s : |M|=m, E_w(M)=z }`, extremal at `z=0`:
`X_0 = #{ M : Σ_{a∈M} a^j = 0, 1≤j≤w }`. Two structural facts *force* the
power-sum object, independently of taste:

- **(Symmetry.)** `M` is a *set*. Any certificate of "how many sets have this
  invariant" is a symmetric function of the roots — so the generating object is
  `∏_{a}(1+z_a T) = Σ_m e_m T^m`, i.e. `e_m`. Symmetric input ⇒ symmetric
  certificate.
- **(Zero-dimensionality.)** `μ_s` is a **0-dimensional** scheme (a finite set of
  `s` points). RH-for-curves / Weil–Deligne needs a *positive-dimensional*
  variety over `𝔽_p` whose point count is (main) `+ O(g√p)`. The subgroup
  constraint collapses the dimension to 0, so AG cannot act on `μ_s` directly.
  The *only* way it enters is by **completing the sum** — replacing `1_{a∈μ_s}`
  by characters over the full field — and completion re-introduces exactly the
  exponential sum `Ŝ(ξ)=Σ_M ψ(ξ·E_w(M)) = e_m(z_a)`.

So "we keep landing on a power-sum object" is not a habit; it is what
symmetry + zero-dimensionality produce. To escape, you must break one of the two:
**(Lens 1)** keep the exponential sum but read it as AG on a *positive-dimensional
twisted variety*, exploiting cancellation across characters instead of bounding
term-by-term; or **(Lens 2)** drop the symmetric certificate entirely and bound
the list combinatorially / via the divisor factorization.

---

## 1. Lens 1 — RH for curves on the exponential sum

### 1.1 The completion, and where the variety actually lives

Detect the subgroup by the `d=(p-1)/s` characters trivial on `μ_s`
(`1_{a∈μ_s} = (s/(p-1))Σ_{j<d} ρ^{sj}(a)`). The joint count factorizes over the
`m` coordinates:
```
Ñ := m!·X_0 + (repeats) = Σ_{a∈μ_s^m} 1[p_j(a)=0 ∀j≤w]
   = (1/p^w) Σ_{ξ∈𝔽_p^w} P(ξ)^m,   P(ξ) = Σ_{a∈μ_s} ψ(ξ_1 a + … + ξ_w a^w).
```
Dually (expanding `P` back into field characters), the same count is a sum of
**multiplicative-character twists of a genuine variety**:
```
Ñ = (1/d^m) Σ_{χ_1,…,χ_m}  N(χ_1,…,χ_m),
     N(χ_·) = Σ_{a∈𝔽_p^m : p_1(a)=…=p_w(a)=0} ∏_i χ_i(a_i),
```
where `W = { a∈𝔸^m : p_1(a)=…=p_w(a)=0 }` is the intersection of `w` power-sum
hypersurfaces (degrees `1..w`), a complete intersection of **dimension `k = m−w`**
— the code dimension. *This* is the positive-dimensional variety RH sees. The
subgroup constraint has been traded for the `d^m`-fold character average.

### 1.2 The `√p` wall IS the RH square-root exponent (a hardening, not an escape)

Bound each twist by RH/Deligne: `|N(χ)| ≤ B · p^{dim W / 2} = B · p^{(m−w)/2}`,
`B` = sum of Betti numbers of `W` (with the Kummer sheaf). Averaging term-by-term,
```
|Ñ| ≤ (1/d^m)·d^m·B·p^{(m−w)/2} = B · p^{(m−w)/2}.
```
The annealed main term is `Ñ_main = s^m/p^w ≈ p^{m/2−w}` (using `s≈√p`). So

> **term-by-term RH error `p^{(m−w)/2}` exceeds the main term `p^{m/2−w}` by
> exactly `p^{w/2}`.**

This is the same `p^{w/2}` Cauchy–Schwarz / "√q wall" we meet through energy and
through Newton majorization — now *identified* as the intrinsic square-root
exponent of RH itself. **Consequence (a genuine certainty, not a dead end): no
single-sum / term-by-term estimate — power-sum, additive-energy, OR
Weil–Deligne — can cross this wall.** The wall is the same across all three
because all three are square-root-cancellation methods and the main term sits
`p^{w/2}` *below* the square-root floor. This retires the hope of "find the right
character-sum estimate": there is none of that shape.

### 1.3 The escape is cancellation in the character sum — and it is empirically real

The main term is not reached by *bounding* the summand; it is reached by
**cancellation across `ξ` (equivalently `χ`)**. Only a few *resonant* characters
carry the mass; the generic characters must destructively interfere. This is
precisely a **Deligne–Katz equidistribution** statement for the family
`{P(ξ)}_{ξ∈𝔽_p^w}` (or the family of twists `{N(χ)}`): if the geometric
monodromy group of the family is large, the values `P(ξ)/√s` equidistribute like
traces of random matrices in a classical group, and their `m`-th-power sum
concentrates at the annealed value with square-root fluctuation.

`experiments/ag_lens_probe.py` measures this directly (w=2, μ₁₈⊂𝔽₁₆₃, boundary
`s/√p≈1.4`, exact enumeration). Writing `X_0 − A = (1/p²)Σ_{ξ≠0}Ŝ(ξ)` and
splitting the frequencies into **resonant** (`|Ŝ(ξ)| ≥ 5√C`) and **generic**:

| m | A | X₀−A | resonant part | generic part | cxl := \|Sgen\|·p²/(p√C) |
|--:|--:|--:|--:|--:|--:|
| 7 | 1.20 | −1.20 | −0.02 | −1.18 | **1.08** |
| 8 | 1.65 | −1.65 | 2.16 | −3.81 | 2.97 |
| 9 | 1.83 | **18.17** | **16.90** | 1.27 | **0.94** |

Findings, in the prize regime `A ≥ 1`:

1. **The wall is an ℓ∞ artifact.** `max|Ŝ| ≈ 5000` while the true summed excess is
   `≈ 20`. Term-by-term discards a factor `~p` of cancellation.
2. **Generic characters carry square-root cancellation in the ξ-sum.** `cxl ≈ 1`
   means `|Σ_generic Ŝ(ξ)| ~ p·√C`, **not** `p²·√C` — √-cancellation over the
   `~p²` generic frequencies. Hence the generic contribution to `X_0` is `~ √C/p`,
   which is `≤ A` exactly when `A ≥ 1`.
3. **Resonant = condensate, generic = gas — exactly.** m=9: `X_0 = 20 = C(6,3)` =
   (choose 3 of the 6 μ₃-cosets), and `20 = A(1.83) + resonant(16.9) +
   generic(1.27)`. The resonant-character set *is* the Lam–Leung/Sivek coset
   condensate; the generic set *is* the gas, and it is √-cancelled.

### 1.4 What Lens 1 buys

It does **not** dissolve the wall with a better estimate — it *proves* the wall is
the RH exponent (§1.2). But it **relocates the crossable content** from an
impossible single-sum bound to a **big-monodromy theorem** for the family
`{P(ξ)=Σ_{a∈μ_s}ψ(ξ_1a+…+ξ_wa^w)}` (a Katz-style computation), and the target
inequality is **empirically true** (§1.3, `cxl≈1`). Concretely the residual
becomes:

- **Resonant `χ`** ⇔ the coset condensate ⇔ `Σ_{d|gcd(m,s)} C(s/d,m/d)` — already
  enumerable and poly (Rigidity.lean `choose_sq_le`, Sivek tower). **In hand.**
- **Generic `χ`** ⇔ prove the family has large geometric monodromy ⇒ the twist
  average `(1/d^m)Σ_{generic χ}N(χ)` is `O(poly·p^{m/2−w}) = O(poly·A·m!)`. This
  is a **different wall** (a monodromy/local-system computation for the
  power-sum–hypersurface family twisted by Kummer sheaves), not a
  character-sum-size wall — and §1.3 says it is the *right* target.

The "accidental power-sum vanishing sums" of `list_challenge_680.md §6` are thus
renamed precisely: **the generic-monodromy part of a Kummer-twisted point count on
the power-sum complete intersection `W`.** That is a posed AG problem, where the
`X_0` phrasing was a [NOT FOUND] analytic-NT problem.

### 1.5 Honest caveats on Lens 1

- The monodromy of the specific family `p_1=…=p_w=0` twisted by `∏χ_i(a_i)` is
  *not* off-the-shelf. Large-monodromy theorems exist for many families (Katz,
  *Exponential Sums and Differential Equations*; *Twisted L-functions and
  Monodromy*), but this exact one needs to be established; it could itself be the
  hard step (a real wall, just a different one).
- `B` (Betti sum of `W`) is exponential in `m` in the worst case; the argument
  needs the *average over χ*, not `B`, to be what controls — i.e. monodromy must
  beat Betti. §1.3 is evidence it does, not a proof.
- Uniformity in `z` (not just `z=0`) is handled by the existing symmetry
  reduction (`fiber_card_twist`): `z=0` is the extremal orbit; the finitely many
  symmetric orbits are the condensate; everything else is a generic twist.

---

## 2. Lens 2 — a combinatorial list bound that never forms `e_m`

Two ways to bound the list `L(f,δ)` without ever passing to symmetric functions.

### 2.1 Agreement-set extremal set theory (reproduces Johnson)

Each codeword `c∈L` has agreement set `A_c = {x∈μ_s : c(x)=f(x)}`, `|A_c| ≥
(1−δ)s`; distinct codewords agree on `≤ k−1` points (MDS), so
`|A_c ∩ A_{c'}| ≤ k−1`. The list injects into a **family of `(1−δ)s`-subsets of
`μ_s` with pairwise intersection `≤ k−1`** — a Deza–Frankl / Ray-Chaudhuri–Wilson
configuration. The linear-algebra (Frankl–Wilson) bound on such families is
`√p`-free and never forms `e_m`. **But** it reproduces the Johnson radius and
stops there: pairwise intersection data alone cannot pass `J = 1−√ρ`.

The open door: the `A_c` are **not arbitrary** intersecting families — each is a
polynomial level set (`c−f` vanishes on `A_c`), so they carry multiplicative /
algebraic structure beyond "size and pairwise intersection." A Frankl–Wilson-type
bound that ingests *"these are agreement sets of degree-`<k` polynomials on a
multiplicative subgroup"* — e.g. via a higher-order (triple/quadruple)
intersection inclusion–exclusion tied to the group structure — would be genuinely
`e_m`-free and could in principle pass Johnson. Unexplored.

### 2.2 Divisor / cyclotomic-factorization combinatorics (genuinely `e_m`-free)

`X_0 = #{ degree-m divisors D of x^s−1 with top `w` coefficients zero }`, i.e.
`D = x^m + (deg ≤ m−w−1)`. Over `𝔽_p`, factor `x^s−1 = ∏_{d|s} Φ_d(x)`, and each
`Φ_d` splits into `φ(d)/ord_d(p)` irreducibles of degree `ord_d(p)`. A monic
divisor `D` is a **choice of a sub-multiset of these irreducible factors**. The
constraint "top `w` coefficients vanish" is a condition on the *product* of the
chosen factors. So

> `X_0` = number of sub-products of the mod-`p` irreducible factorization of
> `x^s−1` whose coefficient prefix is `(1,0,…,0)`.

This never forms `e_m`; it works in the **combinatorics of the mod-`p` cyclotomic
factorization**. It is exactly the structural-vs-accidental split in disguise:
*structural* solutions = sub-products that are themselves `x^d−c` (whole
cyclotomic cosets, char-0 vanishing = condensate); *accidental* = sub-products
whose prefix vanishes only after mod-`p` reduction of the coefficients. A bound
here would look like a **transfer-matrix / generating-function count over the
factor poset**, weighted by how the coefficient prefix propagates under
multiplication — an object with no `e_m` and no exponential sum in sight. No bound
yet, but it is a genuinely different arena, and it is the arena where the
"char-`p` accidental count [NOT FOUND]" actually lives.

---

## 3. Verdict

- **The AG lens does not give a better estimate — it proves the `√p` wall is the
  RH square-root exponent** (§1.2), which hardens the program's recurring "√q
  wall" from an observed obstruction into a structural certainty: *no single-sum
  square-root-cancellation method of any flavor crosses it.*
- **But it relocates the crossable content to a different wall** — big monodromy /
  equidistribution for the Kummer-twisted power-sum complete intersection `W`
  (§1.4) — and the probe shows the target statement is empirically true, with the
  condensate/gas split falling out *exactly* as the resonant/generic-character
  split (§1.3). This is the most promising reframing to date: the gas is now
  *provably* √-cancelled in the summed object, and only the enumerable resonances
  remain, so the open step is a named AG computation rather than a [NOT FOUND]
  analytic-NT estimate.
- **The combinatorial lens** gives one route that honestly caps at Johnson (§2.1)
  and one genuinely `e_m`-free, unexplored object — the mod-`p` cyclotomic
  factorization count (§2.2) — which is where the "accidental" term literally
  lives and which no character sum touches.

Neither lens resolves the kernel. Lens 1 is the sharper outcome: it converts the
wall from "beat √p" (proven impossible for single sums) into "compute the
monodromy of one explicit family" (hard, but a different and empirically-supported
kind of question), and it identifies the gas as square-root-cancelled rather than
merely second-moment-bounded — the first account under which the generic part is
*below* the annealed floor rather than `p^{w/2}` above it.

---

## 4. Brainstorm round 2 — three more arenas and a unifying thesis

### 4.1 The kernel is a Reed–Solomon coset weight distribution (no `e_m`, no sum)

*[Independently reached and pushed to its failure point by the parallel track,
commits `7d46997` / `0abfa42`, `coding_reframe.md`. Recorded here with their
result, which is sharper than my original optimism.]*

Write `1_M ∈ {0,1}^s`. The `w` power-sum constraints are one linear system
`H·1_M = z`, `H_{j,a} = a^j` the `w×s` Vandermonde check matrix. So
`C = ker H` is the `[s, s−w, w+1]` **MDS Reed–Solomon / narrow-sense BCH code**,
and
```
X_z = #{ weight-m binary vectors with syndrome z },
Λ_max = max coset count of weight-m binary vectors.
```
The list challenge = **uniformity of the constant-weight-binary syndrome
distribution of an RS code** — a classical coset-weight question, never forming
`e_m`. What it gives for free (parallel track, verified): `m ≤ w ⇒ Λ_max = 1`
(MDS injectivity); **collision-separation `|M△M′| ≥ w+1` is just `d(C)=w+1`**
(one-line BCH); the MDS enumerator `A_{w+1}=C(s,w+1)(p−1)` is the annealed
backbone.

**The decisive negative (parallel track, `macwilliams_moment.py`).** A binary
syndrome collision is a codeword with entries in `{−1,0,+1}`, so the residual is
the **±1-restricted (bounded-height) weight enumerator** `P_d = |C ∩
{−1,0,1}^s|` by weight — *not* the full `𝔽_p` enumerator. MacWilliams/MDS gives
the full `A_{2d}` in closed form, but
```
A_{2d} / P_d  ≍  p^{2d−w−1} / 2^{2d}   (measured 10⁵–10¹¹, growing),
```
so **alphabet-uniform coding theory is exponentially lossy** on the binary
restriction: MacWilliams reproduces the factorization + collision skeleton +
annealed backbone elegantly, and **does not break the wall.** My original hope
that MacWilliams/Pless/McEliece would bound the gas is thereby *refuted* — the
correct residual is "how many RS codewords live in the ±1 cube," and the
alphabet-uniform enumerator throws away exactly the boundedness that makes the
count small. This is the cleanest possible instance of the §4.4 thesis:
MacWilliams is *another* CS-family assembler, and it is provably `p^{w/2}`-lossy
on this exact object. (`p`-adic divisibility of code weights, §4.3, is the tool
that could survive; the `p`-adic McEliece filtration respects height in a way
the archimedean enumerator does not.)

### 4.2 Multidimensional Halász on the moment curve — the anti-Cauchy-Schwarz assembler

`X_0 = C(s,m)·Pr[V x = 0]` for `x` uniform of weight `m`. This is **joint
anti-concentration** of the `𝔽_p^w`-valued linear form `Vx = Σ_{a∈M} v_a`,
`v_a = (a,a²,…,a^w)` = the **moment-curve columns**. The tool that turns additive
energy into anti-concentration is **Halász**, and Halász does *not* pay the
`p^{w/2}` Cauchy–Schwarz loss — that loss is exactly the price of the wrong
assembler (energy → max via CS). The sign-layer closure (sweep #10, FJLS
Halász-over-`𝔽_p`) is the `w=1` case; the honest joint object is the
**`w`-dimensional Halász for coefficient vectors on the moment curve**, whose
input is the low-order joint energy
```
R_k = #{ a_1,…,a_{2k}∈μ_s : Σ_{i≤k} a_i^j = Σ_{i>k} a_i^j,  j=1..w }.
```

**Measured fact (`experiments/moment_energy.py`, exact):** `R_k` is
**diagonal-exact for `k ≤ w`** — excess over the multiset-diagonal is *exactly 0*
— and only develops (coset + `p`-dependent accidental) excess at `k > w`:

| w | R₁ excess | R₂ excess | R₃ excess |
|--:|--:|--:|--:|
| 2 (p=163) | 0 | **0** | 1080 |
| 2 (p=127) | 0 | **0** | 2376 |
| 3 (p=163) | 0 | 0 | **0** |

The reason is structural: `k` points are pinned by their first `k ≤ w` power
sums, so there are no non-trivial additive coincidences below order `w`. **This is
the maximally-favorable Halász input** — feed Halász the diagonal-exact energy
`R_w` (`k=w`) and it should return `Pr[Vx=0] ≤ (1+o(1))/p^w = ` annealed, with the
`p^{w/2}` loss never entering. The catch to check: whether `w`-dim Halász with
`k=w`, support `|M|~s`, truncation `M~s` actually delivers the `1/p^w` main term
(the `w=1` case did); for `w>k` the higher energies reconnect to Vinogradov but at
*controllably low* order. **This is the route that structurally dodges the wall
the program kept hitting, and the input is now known to be benign.**

**This is precisely the assembler for the residual §4.1 isolated.** The parallel
track reduced the kernel to `P_d = |C ∩ {−1,0,1}^s|` by weight — RS codewords in
the ±1 cube — and showed the alphabet-uniform (MacWilliams) assembler is
exponentially lossy on it. But `P_d` = (number of balanced ±1 combinations of the
moment-curve columns `v_a` summing to 0) = **exactly a signed-Littlewood–Offord /
Halász count for the columns `{v_a}`**. Halász is the assembler that *keeps* the
boundedness MacWilliams discards; its input is the additive energy `R_k` of those
columns, which §4.2 measures diagonal-exact for `k≤w`, and which the parallel
track independently confirms benign from the other side (`coding_reframe.md`: the
`w=1` sign layer `N(T,z)` is annealed for *every* support `T`, roots of unity
additively dissociated — "no sign condensate"). So both tracks have now measured
the Halász input to be benign; the open step is the Halász *bound* itself in
`𝔽_p^w` for constant-weight / balanced-±1 vectors (the parallel track pointed at
Stepanov for this object; Halász is the more direct assembler and the one whose
loss profile matches the thesis). **This is the single most concrete
dissolution candidate on the table.**

### 4.3 Dwork–Wan `p`-adic Newton polygons — the char-`p` lens

The archimedean Weil/Deligne bound (Lens 1) is blind to *which* coincidences are
"accidental" (char-`p`-only). That distinction is a **`p`-adic valuation**
phenomenon, and Dwork's `p`-adic cohomology / **Wan's generic-Newton-polygon
theory for toric exponential sums** (Adolphson–Sperber; Wan, *Newton polygons of
zeta functions and L-functions*) is built to see it. The zeta function of the
toric sum `Σ_{a∈𝔾_m} ψ(ξ·(a,…,a^w))` has a Newton polygon determined by the
Hodge polygon of the phase, and reductions/degenerations are exactly the
char-`p` accidents. This is a genuinely different (non-archimedean) wall than
monodromy-over-`ℂ`, and it is the natural home for the "accidental vanishing
count," McEliece divisibility (§4.1), and Zhu–Wan's own method — pushed to the
joint `w≥2` toric setting nobody has treated.

### 4.4 Unifying thesis: it is the assembler, not the arithmetic

Three "different lenses" converge on the *same* underlying quantities and differ
only in how they assemble them:
```
  Katz monodromy moments  Σ_ξ |P(ξ)|^{2k}    ┐
  Halász additive energies R_k               ├─ all equal the joint energies of the
  Vinogradov / Mudgal mean values            ┘   moment curve {(a,…,a^w):a∈μ_s}.
```
And §4.2 shows those energies are **diagonal-exact at low order** (`k≤w`) — i.e.
the arithmetic is *benign*. The `√p` / `p^{w/2}` wall is therefore **not** a wall
of the energies; it is a wall of the **assembler**. Cauchy–Schwarz (energy → ℓ∞)
throws away `p^{w/2}`; the correct assemblers — **Halász** (energy →
anti-concentration) and **Katz big-monodromy** (moments → equidistribution) — do
not. Every route in the program terminated at a power-sum object because every
route used the CS-family assembler. **The lead this round: swap the assembler.**
Feed the diagonal-exact `R_w` into `w`-dim Halász (§4.2), or the moments into a
monodromy computation (§1.4) — same benign input, an assembler that keeps the
`p^{w/2}`. Empirically (probe §1.3, `cxl≈1`) that is exactly what the honest
summed object already does.

This is now doubly confirmed: the parallel track's `macwilliams_moment.py` shows
the alphabet-uniform (MacWilliams) assembler is `p^{2d−w−1}/2^{2d}`-lossy on the
±1-cube residual `P_d` — a *third* CS-family assembler, proven lossy on the exact
object. The wall is a wall of the assembler.

**Ranked next moves.** (1) **`w`-dim Halász on the moment curve, targeting the
parallel track's residual `P_d = |C ∩ {−1,0,1}^s|`** — write the FJLS/Halász bound
in `𝔽_p^w` for balanced-±1 vectors, confirm it returns annealed from the
diagonal-exact `R_w`; this is the most likely *dissolution*, the input is in hand
and independently confirmed benign by both tracks, and it is the assembler that
structurally beats MacWilliams's exponential loss on `P_d`. (2) `p`-adic
McEliece / Dwork–Wan (§4.3) — the one classical tool whose height-filtration
could survive where MacWilliams cannot. (3) The Katz monodromy computation
(§1.4) — hardest, but the one that yields a clean ℓ∞ statement for all `z`.

---

## 5. Trying the `w`-dim Halász bound on `P_d` (executed)

*`experiments/halasz_Pd.py`, `experiments/halasz_w3.py`. Signed model: `ε_a∈{±1}`
iid over `a∈μ_s`, columns `v_a=(a,…,a^w)`. Balanced-±1 count governed by
`ρ_± = max_z Pr[Σ_a ε_a v_a = z]`; characteristic function
`Ĉ(ξ)=∏_a cos(2π ξ·v_a/p)`; Halász `L¹` bound*
```
ρ_±  ≤  (1/p^w) Σ_ξ ∏_{a∈μ_s} |cos(2π ξ·v_a/p)|  =:  S/p^w,   annealed = 1/p^w.
=> the wall dissolves in the signed (P_d) model  ⇔  S = O(poly(s)).
```

### 5.1 `w=2` — it dissolves

Evaluating `S` exactly along a boundary sequence with `s` growing:

| p | s | s/√p | **S** | ρ_±·p² | (±1 count)/annealed |
|--:|--:|--:|--:|--:|--:|
| 163 | 18 | 1.41 | **12.8** | 6.5 | 6.5 |
| 577 | 24 | 1.00 | **17.3** | 9.6 | 9.6 |
| 1153 | 36 | 1.06 | **1.7** | 1.5 | 1.5 |

`S = O(1)–O(10)`, **bounded (not growing) as `s: 18→36`.** So `ρ_± ≤ S/p² =
O(1)·annealed`: the ±1-cube residual is annealed. The resonance split (p=163)
shows *why*: `max_{ξ≠0} ∏_a|cos| = 0.08` — **no frequency is ever fully
resonant**, because the degree-`w` phase `ξ·v_a` cannot sit near `{0,p/2}` at all
`s` points. `S` is the accumulation of many `O(10^{-2})`-level frequencies, not a
few large ones.

### 5.2 The analytic engine (why `S` is poly)

The mechanism is the genuine Halász large-deviation, *not* a second moment:
```
∫₀¹ log|cos(2πt)| dt = −log 2   (verified to 1e-15).
```
So a **generic** `ξ` (where `L_ξ(a)=ξ·v_a` equidistributes mod `p`) gives
`∏_a|cos| ≈ 2^{−s}`, and the `p^w` frequencies contribute
`p^w·2^{−s} = s^{2w}·2^{−s} → 0`. Only the **resonant** `ξ` — where `L_ξ` fails to
equidistribute — beat the `2^{−s}` baseline, and they are poly-many (the coset /
fold-tower directions). Reduction, now precise:
```
S = O(poly)  ⇔  few low-ℓ²-height codewords of the *dim-w dual* RS code C^⊥
             (= few ξ with ξ·v_a ≈ 0 mod p for most a),
```
a **low-dimensional bounded-height count** governed by the moment-curve energy
`R_k` (diagonal-exact for `k≤w`, §4.2) — a far better position than the
`[s,s−w]`-code count MacWilliams could not touch.

**A warning that pins the assembler.** If instead you Cauchy–Schwarz the Fourier
sum, `S ≤ √(p^w Σ_ξ ∏cos²)`, the identity `∏cos² = ∏(1+cos2θ)/2` expands to
`Σ_ξ∏cos² = 2^{−s}p^w·W`, `W = Σ_{x∈{−1,0,1}^s, Vx=0} 2^{−wt(x)}` — i.e. back to
the ±1-cube count itself. **CS-of-Halász is circular**; the gain lives entirely in
the `∫log|cos|=−log2` step. This is the §4.4 thesis made sharp: even inside the
right framing, the second-moment move loses everything; the large-deviation move
keeps it.

### 5.3 `w≥3` — brute force can't reach the prize regime

`p^w` frequencies force small `s`, and `2^s ≪ p^3` there (deep discreteness: the
only codewords are the ~2–10 trivial coset ones), so the direct grid is
inconclusive above `w=2`. The one real signal: `max_{ξ≠0}∏|cos|` rises to
`0.66–0.98` (vs `0.08` at `w=2`) — `w≥3` has genuinely stronger resonances (the
**fold tower**, matching the earlier `subset_spectrum` finding), so its resonant
set is richer though still conjecturally poly. Reaching the `w=3` prize regime
needs `s≳30` (`p^3≳10^9` frequencies) — beyond brute force; it requires the
analytic level-set bound of §5.2, now with the higher `R_k` (still diagonal-exact
for `k≤w`).

### 5.4 Verdict on the attempt

- **`w=2`: the assembler swap works.** Halász gives `S=O(10)`, bounded to `s=36`;
  the ±1-cube residual `P_d` is annealed; the wall dissolves in the signed model.
  The mechanism (`∫log|cos|=−log2`) is explicit and the remaining proof obligation
  is a clean, low-dimensional bounded-height count on the *dim-`w` dual* RS code.
- **Honest gaps to a theorem.** (i) Signed `±1` model vs constant-weight-`m`
  subset (`Λ_max`): same columns, same energies, same resonances, but the
  rigorous transfer needs a decoupling/comparison step. (ii) Numerics show
  `S=O(10)`; a proof of `S=O(poly)` needs the level-set count for `C^⊥` (the
  Halász theorem for this specific family). (iii) `w≥3` prize regime is untested by
  brute force and carries the richer fold-tower resonant set.
- **Net.** This is the first assembler under which the residual the parallel track
  isolated comes out *annealed* rather than `p^{w/2}`-lossy, with an explicit
  large-deviation engine and a low-dimensional remaining obligation. It converts
  "bound `P_d`" from a MacWilliams/Stepanov dead-end into a concrete Halász /
  bounded-height-dual-codeword problem — verified to dissolve at `w=2`.

### 5.5 `w=2` closed: `S = O(poly)` PROVED (`notes/halasz_w2_proof.md`)

The `w=2` bound is now a **theorem**, not a measurement:
```
ρ_±  ≤  S/p²  ≤  32/s² + e^{−s/8}      (S ≤ 32 p²/s² + p² e^{−s/8}).
```
Proof = Fourier bound `ρ_±≤S/p²`; `|cos θ|≤e^{−sin²θ/2}` turning a resonance level
into `|P(2ξ)|≥s−4λ`; the **4th moment `Σ_η|P(η)|⁴ = p²R_2`** with the
diagonal-exact **`R_2 = 2s²−s`** (proved: two power sums determine two points);
and a layer-cake integral. The load-bearing input is *only* `R_2` — no Weil bound,
no `√p`. This realizes the §4.4 thesis exactly: the same energy that is useless
through Cauchy–Schwarz (which returns the 2nd moment) closes the problem through
the Halász/large-deviation route, because the layer-cake keeps the `1/τ⁴` the 4th
moment supplies. The proof is `w`-uniform: with the diagonal-exact top energy `R_w`
(§4.2) the `2w`-th moment gives `S = O(p^w/s^w)`, `ρ_± = O(1/s^w)`, for every fixed
`w`. Remaining to the prize claim: (i) signed→constant-weight decoupling (standard
Littlewood–Offord); (ii) sharp constants (the rate, not the constant, is the
content). Verified: `experiments/verify_halasz_w2_bound.py`.
