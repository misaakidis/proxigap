# Layer 2: how to approach it

> ## ⚠ SUPERSEDED IN PART — read `layer2_route_D_audit.md` first
>
> Route D (§6) was executed and **falsified two of this note's claims**:
>
> 1. **§1's "`√d`" is wrong.** The gap is **one factor of `d`** (`d^5 → d^{4−δ}`,
>    `prove_B2_assemble.md` §2/§6.2). `√d` was my invention, unsourced.
> 2. **§6's route C — the "highest-value action" — is Door A, already
>    `[REFUTED]`** as circular in `prove_B2_assemble.md` §3.1–3.2, §7. The
>    resonant kernel is supported on matched cosets, so `NP` **is** untwisted
>    Vinogradov on `μ_s`. **Withdrawn.**
> 3. §3's route-A refutation is **correct but a rediscovery** of §3.1, not a new
>    closure. Downgraded.
> 4. §5's `−1 ∈ ker ρ` dichotomy **stands** (different statistic from `R_3`).
> 5. The reformulation in §2 **stands** and is the note's durable content.
>
> **Layer 2 does not dissolve under audit**: `KEY = |NP|/(d^4p^{7/2})` shows no
> decay across `d = 6…40` on the prize diagonal. Live routes are the corpus's
> (`live_routes_B2.md`), not this note's.

*2026-07-19. Written in response to "then suggest how to approach Layer 2".
Layer 1's dependency list is empty (`M1_gap62_fkm_source_read.md` §11,
`A0_is_katz_tiep_family.md` §7.4bis — both now cited, not derived). Layer 2 is
the program's only open mathematics.*

**Headline (as revised): the twist/coset Fourier duality (§2) is exact and is the
durable result; the routes it suggested (§6) were wrong, and the audit that
killed them is `layer2_route_D_audit.md`.**

---

## 1. What Layer 2 asks

Layer 1 bounds each twist class `T_j(t) = Σ_a ρ^j(a)ψ(a + ta²)` individually,
with square-root cancellation, via FKM. Layer 2 needs the `2κ`-th moment
assembled from those classes to hold **uniformly in `κ`** — the corpus's
"`κ`-uniform mixing". The accounting says the shortfall between what Layer 1
gives tuple-wise and what (V) needs is **one factor of `d`** (`|NP| ≤ Bd^5p^{7/2}`
by triangle; B2_assemble needs `≪ d^{4−δ}p^{7/2}`). *[Corrected — this section
originally said `√d`, which was unsourced. See `layer2_route_D_audit.md` §D1.]*

## 2. The reformulation (verified, and it is the useful new fact)

    Σ_{j=0}^{d−1} e(mj/d) · T_j(t)  =  d · W_m(t),
        W_m(t) := Σ_{a : ρ(a) = e(−m/d)} ψ(a + ta²)

— exact, verified to `≤1.4·10⁻¹²` at `(p,d) = (41,8), (73,8), (97,16), (101,4),
(61,12)`, coset sizes `(p−1)/d` throughout
(`experiments/layer2_coset_reformulation.py`).

The `m = 0` case is the already-known collapse `Σ_j T_j = d·Σ_{a∈ker ρ}ψ(a+ta²)`,
which closes the naive "sum over twists" route. **The general `m` says more**:
the twist index `j` and the coset index `m` are **Fourier-dual**. The whole
harmonic family of the `T_j` *is* the family of coset sums.

> **So Layer 2 is not a statement about twists at all. It is a statement about
> the `d` cosets of `ker ρ`.** That is a genuine change of coordinates, and it
> makes one route obvious enough to test.

## 3. Route A — "the `√d` comes from averaging over cosets": **REFUTED**

If the coset picture is the right one, the natural hope is that summing over `m`
supplies the missing `√d`. Test
(`experiments/layer2_coset_gain.py`): compare

    M(κ) := Σ_m Σ_t |W_m(t)|^{2κ}      against    M_base(κ) := d·p·κ!·L^κ,  L := (p−1)/d

(the "each coset independently square-root-cancels, Gaussian moments" baseline).
`ratio := M/M_base`. **Route A predicts `ratio ≈ 1/√d`.**

| `d` | 4 | 8 | 8 | 12 | 16 | 25 |
|---|---|---|---|---|---|---|
| `(p,d)` | (101,4) | (41,8) | (73,8) | (61,12) | (97,16) | (151,25) |
| `ratio`, `κ=2` | 0.956 | 0.900 | 0.944 | 0.900 | 0.892 | 0.901 |
| `ratio`, `κ=3` | 0.837 | 0.725 | 0.879 | 0.726 | 0.785 | 0.799 |
| **`1/√d` (predicted)** | **0.500** | **0.354** | **0.354** | **0.289** | **0.250** | **0.200** |

`ratio` is **flat in `d`** (0.89–0.96 at `κ=2` across `d = 4…25`) where the route
requires it to fall like `d^{−1/2}`. Not a near miss — no trend at all.

> **Coset averaging supplies nothing.** Route A is closed.

*Note added after D1.* Route A was framed against the wrong target (`√d` rather
than one factor of `d`). **The refutation survives the correction a fortiori**:
`ratio` is flat in `d`, so coset averaging supplies no power of `d` at all —
neither `d^{1/2}` nor `d^1`. And per D3, §3.1 of `prove_B2_assemble.md` explains
why: the cosets are scaling-equivalent, each carrying the same `R_3` as `μ_s`.

**Regime check** (per `fold_moment_recursion.md` §12.2's taxonomy — the pre-flight
I now owe every claim):
- **`κ=1` is a tautology and is excluded from the table above.** The `t`-sum
  forces `a² = b²`, leaving `ψ(a−b)`; the `a=b` term gives exactly `d·p·L =
  M_base(1)`, so `ratio = 1 + O(coset sum/L)` is a forced identity. Measured
  `0.9896–1.0000`, as it must be. **`κ = 2,3` carry the content.**
- The measurement *is* in the informative regime for the `√d` question: `d` is
  the varying parameter and it varies over 6 values.

## 4. What the experiment cannot see (stated before it is used)

Pushing `κ` to 8, `max_m/base` is **non-monotone** — it peaks near `κ≈4` and
falls back (`(97,16)`: 1.87, 2.91, 3.74, 4.00, 3.63, 2.85, 1.96, 1.21). That
turnover is **saturation against the trivial bound `|W_m| ≤ L`**, not signal:
once `κ ≳ L` the baseline `κ!L^κ` overtakes the true moment.

> **This experiment therefore cannot test `κ`-uniformity.** Doing so needs `L`
> large (⟹ `d` small); the `√d` question needs `d` large. At fixed `p` these pull
> opposite ways. **Any `κ`-uniformity claim from this family of computations
> would be a regime artifact.** Flagged now so it is not claimed later.

The `√d` refutation in §3 is unaffected — it lives at `κ = 2,3 ≪ L`.

## 5. A new dichotomy, found en route: `−1 ∈ ker ρ`

The per-coset spread `max_m / min_m` splits sharply, and **not by `d`**:

| condition | spread at `κ=3` |
|---|---|
| `−1 ∉ ker ρ` (⟺ `L` odd) | `1.00 – 1.75` |
| `−1 ∈ ker ρ` (⟺ `L` even) | `5.98 – 168.0` |

**13/13** across `(41,4/8), (73,4/8), (61,6/12), (97,16/32), (151,15/25/50),
(89,8/11)`. The equivalence is elementary: `−1 ∈ ker ρ ⟺ d | (p−1)/2 ⟺ L` even,
and then every coset is stable under `a ↦ −a`.

Two things worth recording:

1. **This is the `±1` identification again — the twelfth recurrence.** It is the
   same object as `M1_gap62_fkm_source_read.md` §9's involution finding, FKM
   Example 2.3(3)'s `a_i = ±a_j` obstruction, and the exact identity
   `T_{d/2}(−t) = χ₂(−1)·conj(T_{d/2}(t))`. That it controls the coset-sum
   distribution too is new.
2. **The spread is driven by the floor collapsing, not by a coset blowing up**:
   at `(97,16)`, `max/base` goes `1.87 → 3.74` over `κ=1,2,3` while `min/base`
   goes `0.520 → 0.062`. For Layer 2 only the *max* matters, and the max is
   mild. **This is mildly good news, but see §4 — I am not claiming
   `κ`-uniformity from it.**

## 6. Where to go next, ranked

### ~~C (recommended first)~~ **WITHDRAWN — this is Door A, already `[REFUTED]`**

> **Do not pursue.** `prove_B2_assemble.md` §3.1 proves the resonant kernel is
> supported on matched cosets and degenerates there to a pure counting weight
> `d^5`; §3.2 concludes the route is circular; §7 records it as `[REFUTED]`.
> Asking for the joint law of the coset-sum vector *is* asking for Vinogradov on
> `μ_s`. Retained below only as a record of the error. See
> `layer2_route_D_audit.md` §D2.

#### ~~Reframe the outreach ask as joint equidistribution of the coset-sum vector~~

Since the `√d` is not in the `m`-average (§3), it must be in how the `d` coset
sums **co-vary as `t` runs**. The object is the vector

    W(t) := (W_0(t), …, W_{d−1}(t)) ∈ ℂ^d,   t ∈ 𝔽_p,

and the needed statement is a **joint equidistribution law for `W(t)`**, with
control uniform in `d`.

This matters because it **fixes the defect sweep #16 identified**. That sweep
found the best precedent to be Katz's *Witt II* (joint laws of power-tuples) but
recorded it as **"wrong ambient"**. The reformulation says what the right ambient
is: not a tuple of powers, but the **Fourier transform along the twist lattice of
a single hypergeometric family** — and Layer 1 already tells us each component's
monodromy is `SL₂` (Katz–Tiep Rem. 10.2.5). A joint law for `d` such components,
with their `Σj ≡ 0` selection rule, is a well-posed Katz-style question.

> **Action**: rewrite the circulation document's Layer 2 ask in these terms. It
> changes the ask from "we need some mixing statement" to "we need the joint
> equidistribution law for the Fourier-dual coset-sum vector of a rank-2
> hypergeometric family, uniformly in `d`" — which is answerable, or citably
> not. **This is the highest-value action and it is cheap.**
>
> **First experiment**: measure whether `W(t)/√L` equidistributes in `(ℂ)^d`
> against the product Sato–Tate-ish law, and specifically whether the *joint*
> law factorizes. Route A's flat `ratio ≈ 1` is weak evidence that it nearly
> does — which would mean the `√d` is genuinely absent and §D applies.

### ~~D~~ **DONE — see `layer2_route_D_audit.md`. It did not dissolve the problem.**

#### ~~Audit whether the shortfall is actually required~~

Route A's refutation has a second reading: perhaps the coset sums really are
"independent to leading order", the moments really are `≈ M_base`, and **the
`√d` requirement is an artifact of a lossy step upstream**, not a truth about the
sums.

This program has been here before. `fold_moment_recursion.md` round 6 was
**entirely vacuous** because `R_top = D_top` was a forced identity; the scorecard's
"high rate" claim was refuted because I had used `w = n−k` for `w = m−k`. **A
requirement that measurement says is not there deserves an audit of its
derivation before more effort goes into supplying it.**

> **First experiment**: trace the `√d` back through the accounting to the exact
> inequality that introduces it, and check that inequality numerically at the
> same `(p,d)` points. If it is tight, `√d` is real and route C is the work. If
> it is lossy, Layer 2 may be smaller than believed. **Do this before C if the
> trace is short.**

### B (hardest, do last). Conductor control in the twist basis, uniform in `κ`

State the ask directly: apply FKM tuple-wise to the `2κ`-fold tensor over tuples
obeying `Σ j_i ≡ 0 (mod d)` (there are `d^{2κ−1}` of them), and control the
**conductor's growth in `κ`**. Layer 1 gives each tuple square-root cancellation;
`κ`-uniformity is exactly the statement that the conductor does not eat it.

> **First experiment**: compute the conductor of the `2κ`-fold tensor as a
> function of `κ` for small `d` and check polynomial vs exponential growth. This
> is well-defined and needs no new theory — but it is the most work, and routes
> C and D may make it unnecessary.

## 7. Honest summary

| claim | status |
|---|---|
| coset reformulation `Σ_j e(mj/d)T_j = d·W_m` | **verified exactly**, 5 points, `≤1.4e−12` |
| Route A (`√d` from coset averaging) | **REFUTED** — ratio flat in `d`, 6 points, `κ=2,3` |
| `−1 ∈ ker ρ ⟺ L` even ⟺ large coset spread | **verified** 13/13; elementary proof given |
| per-coset max is mild while min collapses | **observed**, `κ ≤ 3` only |
| `κ`-uniformity | **NOT tested** — §4, out of regime; no claim made |
| `√d` is genuinely required | **UNAUDITED** — route D |

**One sentence.** The twist/coset Fourier duality is exact and closes the obvious
route, but in closing it it identifies the precise object Layer 2 is about — the
joint law of the coset-sum vector — which is both a sharper outreach ask than
the program has had and a reason to re-audit whether the `√d` being chased is
real.
