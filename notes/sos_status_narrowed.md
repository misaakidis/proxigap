# SOS/Lasserre route status after slice-invariance: narrowed to one filter-2-adjacent channel, not closed

*2026-07-21, sos agent. Settles the charge: is the SOS route killed, sufficient, or open after the
slice-invariance unification (`norm_per_rung_and_orbit_slices.md` sec 1)? Companions:
`nonlocalisation_theorem.md` (the SOS-degree floor, [THM]), `delsarte_lp.md` (the level-2 shadow +
certified-dual growth), `eps_polynomial_attack.md` (LP hypothesis = residue), `collar_bound_and_collective_routes.md`
(the height budget the cell flips across), `positivity_fourth_class_and_m_lens.md` sec 1 (which
commissioned the decisive cell). Experiment: `experiments/sos_level_probe.py` (NEW). All
`[MEASURED]` rows are its exact output this day. `[DERIV]` unless marked.*

**One-line verdict.** SOS survives every recorded impossibility *by type* and is the last
unexcluded class, but this session narrows it sharply and settles the direction questions in the
charge: (1) slice-invariance does **not** derive an SOS-degree floor and does **not** bar SOS at
the enabling level — it is an impossibility on the *height* route only, cutting in the necessary
direction; (2) the certified-dual growth caveat is about the *level-2* LP as a function of gamma,
not the level-`t` hierarchy, so it does not preempt the experiment; (3) direct computation of the
commissioned cell shows the arithmetic gas-death is **pure mod-p integer-lift merging with no
exact-linear shadow**, which *kills the integrality encoding* and leaves the character-SDP at
degree `2(B-1)` as the single channel that could see it — and that channel is filter-2-adjacent.

---

## 1. The four `1/gamma`'s are two numbers, not one; slice-invariance floors only the height one

`norm_per_rung` sec 1 lists four `1/gamma` waste factors and calls them "one number". For the SOS
question the identification must be split, because it conflates two objects:

| appearance | value | object it floors | status |
|---|---|---|---|
| height threshold (slice-invariance) | `1/(2gamma)` | **exponent of `p`** in the per-pair norm route | [DERIV], Parseval+AM-GM, re-slicing-robust |
| SOS localisation degree (non-localisation) | `2(B-1) ~ 1/gamma` | **certificate degree** of a block-localising Positivstellensatz | [THM] sec 1 + [DERIV] quadratic |

These differ by a factor 2 and bound **different currencies**. The slice-invariance derivation
(`harvest/size <= gamma` for every Galois-stable `T`; `log2 p > (1/(2gamma))log2(nk/|T|)`) is an
impossibility statement *about the height route*: no Galois-stable re-slicing of the resultant
beats exponent `1/(2gamma)`. It says nothing about certificate degree, and there is **no derivation
in the corpus transferring the height floor to an SOS-degree floor.** So, answering the charge's
work-item 1 precisely:

> **The SOS-degree floor `1/(2gamma)` is NOT "now derived" from slice-invariance.** What is derived
> is (a) the *height*-exponent floor `1/(2gamma)` [slice-invariance, DERIV], and separately (b) the
> *localisation*-degree floor `2(B-1) ~ 1/gamma` [non-localisation, THM] — a factor 2 apart, on
> different objects. The "one number four ways" is a true narrative unification (the cell flips
> across both at once, sec 4) but not a proof that one floor implies the other.

**Necessity vs sufficiency, and the direction of the cut.** Non-localisation [THM] makes level
`Theta(1/gamma)` **necessary** — but only for a certificate that *localises to a block*: it proves
the degree-`< (B-1)d0` truncation of any constraint combination carries no block-localising
information. It is silent on non-localising certificates. Slice-invariance cuts in the same
(impossibility / lower-bound) direction on the height side, and — this is the load-bearing point —
**is silent on SOS sufficiency**. It removes exactly one hope: that a cleverer Galois-stable
sub-slice lets a height-style argument win below `1/(2gamma)`. It does **not** bar SOS at level
`2(B-1)` from succeeding. `nonlocalisation` sec 3 caveat (iii) says the same from the other side:
it was never shown that localisation at degree `2(B-1)` *yields* a bound, only that the obstruction
lifts there. **Sufficiency at the enabling level is wide open, and untouched by slice-invariance.**

## 2. The certified-dual caveat is the level-2 shadow of the same obstruction, not a preemption

The recorded caveat (`nonlocalisation` sec 3(i), `positivity_fourth_class` sec 1.2): the corpus's
certified-dual work found "usable LP degree grows with `n` for `r >= 3`" — feared to be the SOS
degree-growth reappearing. **It is not the same experiment.** In `delsarte_lp.md` the parameter
`r = #allowed distance classes = min(m,n-m)/d0 ~ 1/(4gamma)..1/(2gamma)` indexes **gamma**, while
the relaxation stays the two-point (degree-2, Johnson-scheme) LP. So sec 7.2's finding is:

> the **fixed level-2** relaxation degrades quasipolynomially (`n^{Theta(log n)}`, second differences
> `+1.08` at `r=3`, `+0.70` at `r=4`) **as gamma decreases** — while `r=2` (`gamma~1/8`) is
> certified `2n-2` exactly to `n=1024`.

This is precisely what non-localisation predicts (level 2 cannot localise below `gamma~1/8`), and it
does **not** show that the level-`2(B-1)` hierarchy at *fixed* gamma fails — a different SDP. So the
caveat resolves: applies to the **spectrum-constrained LP only**, not the SOS hierarchy; it is
corroborating evidence that level 2 is insufficient, not evidence against the enabling level.

**But it carries a real numerical warning.** The level-2 value's `n^{Theta(log n)}` growth equals
(i) the certificate size of a level-`Theta(log n)` SOS on `n` variables and (ii) the shape of
`exponent_race`'s one-factor-log-n gap (`p > n^{Theta(log n)}` vs `p > n^H`). The `log n` appears as
LP-value-growth, as SOS-certificate-degree, and as the height shortfall — **one object three ways.**

## 3. Concrete formulation, and the honest win condition at `gamma ~ 1/log n`

Clean finite formulation (`positivity_fourth_class` sec 1.1): `Lambda_max = max clique of the
same-syndrome relation` on the weight-`m` slice of `{0,1}^n`. The relation is an equivalence, so the
graph is a disjoint union of cliques and Lovasz `theta` computes `Lambda_max` **exactly** — useless
as stated. Content enters by **relaxing the relation**: Lasserre at level `t` (moment matrix over
degree-`<= t` multilinear monomials), imposing the syndrome only through its degree-`<= 2t`
truncations (products of `<= 2t/w` constraint polynomials). Then:

- **level `< B-1` is provably vacuous** — non-localisation [THM] gives that the degree-`< 2(B-1)`
  truncation localises nothing; matches the `r <= 2` poly cap of the LP from the opposite side.
- **enabling level `t = B-1`** (degree `2(B-1)`; here `B=4`, degree 6) is the first that reaches the
  `(B-1)d0` degree a block-localising consequence needs. This is the open level.

Win condition, stated honestly: at the residue endpoint `gamma ~ 1/log n`, `B-1 ~ log n`, so the
moment matrix over degree-`<=(B-1)` monomials has size `n^{Theta(log n)}` — the certificate is
**quasipolynomial**. Therefore SOS at the enabling level can *only ever be a proof, never a
computation*, and it certifies `poly` only if the SDP **value** drops to poly at that level. The
open miracle is a value drop, not a size miracle; the certified-dual shadow (sec 2) is
suggestive-negative on exactly this.

## 4. The commissioned experiment: what degree-6 positivity actually confronts

Cell `n=16, w=3, m=6, p in {17,97}` (`B=4`, enabling degree 6, `Lambda_0=0`, gas alive at `p_min=17`,
dead-ish at 97, death **not** capacity-forced). `[MEASURED, sos_level_probe.py]`:

| p | Lambda_max | argmax inner-dist | eps | collar s* |
|---|---|---|---|---|
| 17 (p_min) | **5** | `{0:1, 4:2.4, 5:0.8, 6:0.8}` | **1.6** | **2** (slack) |
| 97 | **3** | `{0:1, 4:2}` | **0** | **0** (collar edge) |

I did **not** fabricate a character-SDP number (the encoding is filter-2-adjacent and a subtly-wrong
SDP is exactly the corpus's retraction failure mode). Instead I computed the structural fact that
decides *what any degree-6 certificate can see* — the **encoding fork**:

> Each fibre member satisfies `S_j(M) = sum_{i in M} a_i^j == z_j (mod p)`, i.e. `S_j(M) = z_j + p*k_j`
> over `Z`. So a fibre is a disjoint union, over integer-lift vectors `K=(k_1,k_2,k_3)`, of
> **exact-linear pieces** `{x in slice : sum_i a_i^j x_i = z_j + p*k_j over Z}`. Any real (SOS /
> integrality-encoding) certificate of bounded degree sees only the exact-linear structure; it is
> blind to members merged into one fibre *only because their lifts differ*.

Result `[MEASURED]`: **at p=97 every size-3 argmax fibre splits into 3 separate lift-pieces of size
1** — the three members share a fibre *only mod p*, with no exact-linear coincidence. At p=17 the
size-5 fibres carry real-linear pieces up to size 3 but are still mostly mod-p merged. Therefore:

- **The integrality/exact-linear encoding is provably blind to the arithmetic death** (relaxing the
  lift `y_j` to real is vacuous, as the corpus already flagged; the death has no exact-linear
  shadow to certify against). This *kills one of the two standard encodings by direct computation.*
- **Only the character encoding represents the merging** — and its LP projection is the vacuous
  Delsarte row (`delsarte_lp`), so the death-seeing content routes through exactly the sqrt-p /
  pincer channel filter 2 flags. SDP `>` LP, so not strictly dead, but this is the sharp new
  tension: SOS sees the death *only* through the F2-adjacent channel.

The collar budget flips at the same place (`s*: 2 -> 0`, matching `eps: 1.6 -> 0`), and the SOS
enabling degree is 6 — the height mechanism and the positivity level probe the **same** transition,
confirming `norm_per_rung` sec 1's unification while (sec 1 above) neither derives the other.

## 5. Filter verdict and the collective connection

- **F1** partial pass: enabling degree `~ 1/gamma -> log n`, so it escapes the `Theta(gamma n)` death
  of block-local arguments; but certificate size `n^{Theta(log n)}` (quasipoly), poly only on a value drop.
- **F2** split: positivity by type is not equidistribution, and the integrality encoding avoids
  characters — but that encoding is now shown blind to the death, and the only death-seeing encoding
  (character) has the vacuous Delsarte LP projection. F2-adjacent risk, isolated to one channel.
- **F3** pass at level 2 (Delsarte `2n-2` beyond Johnson); unknown at the interior enabling level.
- **ROOT** candidate pass — products of `>= B-1` constraints exceed the rank-1 per-constraint shadow;
  but the info it must recover (mod-p lift-merging) is the Fourier dual of the collapsed rank-1
  object, recoverable only through the character channel: ROOT and F2 pull against each other here.

**Collective connection (programme question).** An SOS certificate at level `t` is collective *by
type* — a whole-fibre pseudo-measure, not per-pair — so the "joint counting barred by moment
impossibilities" wall does not reach it (a dual object, not a moment). Its currency is certificate
degree, and at the endpoint the enabling degree `2(B-1) ~ 2*(1/(2gamma)) ~ log n` is exactly twice
the reciprocal of the height floor exponent and exactly the one-factor-log-n gap. **So SOS is the
corpus's leading candidate for the missing collective factor `log n`** — realised as certificate
degree rather than height exponent — *if* its value drops to poly at the enabling level. The
lift-decomposition adds a fresh obstruction hint: the collective object SOS must certify has no
bounded-degree real representative outside the pincer-adjacent channel, which is where any "collective
log n" would have to be extracted.

## 6. Net, and the single decisive open experiment

1. **[DERIV]** Slice-invariance does not derive the SOS-degree floor and does not bar SOS at the
   enabling level; it is a height-route impossibility (necessary direction), silent on SOS
   sufficiency. Necessity of level `Theta(1/gamma)` is non-localisation [THM], for localising
   certificates only.
2. **[DERIV]** The certified-dual growth caveat is the level-2 LP's gamma-dependence, not the
   level-`t` hierarchy; corroborates "level 2 insufficient", does not preempt level `2(B-1)`.
3. **[MEASURED]** The commissioned cell's gas-death is pure mod-p lift-merging with no exact-linear
   shadow — the integrality encoding is dead by computation; only the character-SDP at degree 6
   could see it, and that is F2-adjacent.
4. **The single decisive open experiment (unchanged, now sharply scoped):** the degree-6
   *character-truncation* Lasserre count SDP at this cell. Moment matrix `Sum_{i<=3} C(16,i) = 697`
   pre-reduction; symmetry-reduce by the dilation x rotation group (`~ n*phi(n)`); validate `>= true
   count` (5 at p=17, 3 at p=97). Read-out: value at p=97 dropping toward `Lambda_0`-scale while
   p=17 stays at gas-scale = first sighting of a sixth source. No drop = the last unexcluded class
   dies. The structural work here shows the SDP must do genuinely arithmetic work at degree 6 (there
   is no linear-algebraic shortcut), so a positive sighting would be a real fifth-source cousin — and
   a null result is equally permanent. Re-run at `n=32` before leaning on any positive sighting.
