# E4: the determinant model, reduced to ONE local-Fourier computation

*2026-07-20. Both reviewers named E4 as Layer 1's linchpin — `a0_closures.md`'s
C1 and C2 both open "By E4…" while E4 itself is `[MEASURED exact; DERIV via
stationary phase — to be written]`. This note does not write E4, but it
**decomposes it into three steps, verifies two of them exactly, and reduces the
third to a single citable local-FT statement.***

## The claim (A0(3) / E4)

    det 𝓕_j = c_j · L_{χ_(j)}(t) ⊗ L_{ψ(−1/4t)}

with the wild factor **`j`-independent** — which is what makes it cancel
`κ`-vs-`κ` and yields the selection rule.

## The decomposition

### (a) Completing the square — EXACT, elementary

`a + ta² = t(a + 1/2t)² − 1/4t`; substituting `b = a + 1/2t` then `b = u/2t`:

> **`T_j(t) = ψ(−1/4t) · ρ^{−j}(2t) · M_j(1/4t)`,
> where `M_j(v) = Σ_u ρ^j(u−1)·ψ(v u²)`.**

**Verified exactly**: `max|LHS − RHS| ≤ 2.5·10⁻¹⁴` over all `t` and `j = 1..4`
at `(p,d) = (41,8), (73,8), (97,16), (193,8)`.

Sheaf-theoretically, with `𝓜_j` the sheaf of trace `M_j`:

    𝓕_j ≅ L_{ψ(−1/4t)} ⊗ L_{ρ^{−j}(2t)} ⊗ [v ↦ 1/4t]^* 𝓜_j.

### (b) The determinant of `𝓜_j` — the one step that needs citing

Taking determinants of (a) (rank 2, so the rank-1 factors square):

    det 𝓕_j = L_{ψ(−1/2t)} ⊗ L_{ρ^{−2j}(2t)} ⊗ (det 𝓜_j)(1/4t).           (★)

For (★) to produce A0(3)'s `ψ(−1/4t)`, we need **`det 𝓜_j` to have wild part
exactly `ψ(+v)`** — then `ψ(−1/2t)·ψ(+1/4t) = ψ(−1/4t)`. ✓

> **VERIFIED**: computing `det 𝓜_j = (M² + M⁽²⁾)/2` over `𝔽_{p²}`, the residue
> `det·ψ(−αv)` is multiplicative-constant **only** for `α = +1`:
>
> | `p,d` | `ψ(+v)` | `ψ(−v)` | `ψ(+v/2)` | none |
> |---|---|---|---|---|
> | 41,8 | **0.0000** | 1.2604 | 1.3875 | 1.4628 |
> | 73,8 | **0.0000** | 1.5522 | 1.5901 | 1.0104 |
> | 97,16 | **0.0000** | 0.9331 | 1.6289 | 0.5006 |
>
> (purity `‖det|−p‖ ≤ 7·10⁻¹³` throughout).

**Why this is the natural home of "stationary phase".** By §1 of
`specialist_review_layer1.md`, `𝓜_j = FT_ψ(𝓝_j)` with
`𝓝_j = [2]_*L_{ρ^j(x−1)}` — rank 2, **tame**, singular exactly at `w ∈ {0,1,∞}`
(the `w=1` singularity coming from `x=1`, where `x−1` vanishes; `w=0` from the
ramification of `[2]`).

Laumon's local Fourier transform / stationary phase says the wild part of
`FT_ψ(𝓝)` at `∞` is assembled from the **finite** singularities of `𝓝`, a
singularity at `w = a` contributing `ψ(a·v)`. Here that predicts
`ψ(1·v) = ψ(v)` from `w = 1` — **exactly what is measured** — with `w = 0`
contributing nothing wild (`a = 0`).

> **E4 reduces to: the local Fourier transform of `[2]_*L_{ρ^j(x−1)}` at its
> `w = 1` singularity contributes `ψ(v)` to the determinant, with multiplicity
> one.** That is a single standard local computation (Laumon, *Transformation de
> Fourier*, §2; or Katz, *ESDE* §7), not a `κ`- or `d`-dependent estimate.

### (c) Bookkeeping — EXACT

Substituting (b) into (★): `det 𝓕_j = ψ(−1/4t) ⊗ (Kummer in t)`. **Independently
confirmed** in `specialist_review_layer1.md` §6.1: testing `det 𝓕_j·ψ(−α/t)` for
multiplicative-constancy gives spread **exactly 0.0000** at `α = −1/4`, versus
1.13–1.41 for `−1/2`, `+1/4`, and no-wild.

## Why the wild factor is `j`-independent

Immediate from the decomposition: `j` enters (a) **only** through
`ρ^{−j}(2t)` — a *tame* Kummer factor — and through `𝓜_j`'s tame part. The wild
`ψ(−1/4t)` in (★) comes from the `ψ(−1/2t)` of the square-completion and the
`ψ(+1/4t)` of `det 𝓜_j`, **neither of which sees `j`**: the square-completion
constant `−1/4t` is independent of the character, and `𝓜_j`'s wild part comes
from the *location* `w = 1` of the singularity, which is `ρ^j`-independent.

> **This is the structural reason for the `j`-independence the corpus observed
> and relies on** — it is not a coincidence of the measurement.

## Status

| step | status |
|---|---|
| (a) square-completion identity | **[THEOREM]**, elementary; verified `2.5·10⁻¹⁴` |
| (b) `det 𝓜_j` wild part `= ψ(+v)` | **[MEASURED exact]**; reduces to one local-FT computation |
| (c) bookkeeping ⟹ A0(3) | **[THEOREM]** given (a),(b); independently confirmed |
| `j`-independence of the wild factor | **[DERIV]** — structural, from (a)+(b) |

**What remains of E4 is step (b), and only its `w = 1` local contribution.**
That is a bounded, standard, citable computation — materially smaller than "a
stationary-phase derivation, to be written", and it now sits in a chain whose
other two links are exact.

**Recommended for the write-up**: present E4 as (a)+(b)+(c) rather than as a
single stationary-phase computation. The square-completion makes the
`j`-independence transparent, which is the property Layer 1 actually consumes.

**Caveat.** I have not performed the local-FT computation in (b); I have
verified its *conclusion* numerically at four `(p,d)` and identified the standard
result that should supply it. Given this session's record — three of four of my
specialist inferences were wrong while every computation held — **treat (b)'s
attribution to Laumon stationary phase as a pointer to check, not a citation to
trust.**

---

## Addendum: the elementary shortcut for (b) FAILS — the local-FT route is genuinely needed

I attempted to make step (b) elementary rather than citable, by writing the two
Frobenius eigenvalues explicitly from stationary phase:

- `u = 0` (stationary point of `g(u) = u²`) → `A(v) = ρ^j(−1)·χ₂(v)·G`, tame;
- `u = 1` (singularity of `f(u) = ρ^j(u−1)`) → `B(v) := M_j(v) − A(v)`, predicted
  to satisfy `|B| = √p` with `B(v)ψ(−v)` tame.

**Refuted at every parameter set:**

| `p,d` | `|B|/√p` range | multiplicativity spread of `B·ψ(−v)` |
|---|---|---|
| 41,8 | 0.66 – 2.62 | 6.66 |
| 97,8 | 0.21 – 2.61 | 2.33 |
| 193,8 | 0.16 – 2.69 | 13.77 |

Neither `|B| = √p` nor tameness holds.

**Why it fails, and what it teaches.** Stationary phase describes the **local
monodromy structure at `v = ∞`** — how the rank-2 sheaf decomposes as a
representation of the inertia group there. It does **not** hand you a pointwise
splitting of the trace `M_j(v) = α(v) + β(v)` into two explicit closed forms at
finite `v`. My `A(v)` is a leading-order *approximation* to one contribution, not
an eigenvalue.

> **Consequence: step (b) cannot be shortcut this way.** The wild part of
> `det 𝓜_j` is a statement about local monodromy at `∞`, and extracting it
> requires the local Fourier transform machinery (Laumon) — precisely the
> "stationary phase" the corpus's E4 entry names. **The citation is load-bearing,
> not a convenience.**

This is a **useful negative**: it rules out the cheap route and confirms E4(b)
needs the real tool. The decomposition (a)+(b)+(c) above stands; only my hope of
avoiding the local-FT citation is withdrawn.

**Tenth instance of the session pattern**: the computation was fine (`|B|` and
the spreads are correct numbers), the *interpretation* — that stationary phase
yields a pointwise eigenvalue splitting — was wrong.

---

## Addendum 2: the correct citation chain for step (b), located but not extracted

Following the failed shortcut, I went after the literature for step (b). What I
established:

**The right tool is Laumon's stationary phase**, and the modern computational
reference is:

> **Lei Fu, "Calculation of `ℓ`-adic Local Fourier Transformations",
> *manuscripta mathematica* (2010); arXiv:math/0702436.**
> Abstract: *"We calculate the local Fourier transformations for a class of
> `Q̄_ℓ`-sheaves. In particular, we verify a conjecture of Laumon and Malgrange
> ([18] 2.6.3)."* Introduction: *"To study the local behavior of the global
> Fourier transformation, Laumon [18] discovered the **stationary phase
> principle** and introduced local Fourier transformations. All these
> transformations are defined by cohomological functors and are **rarely
> computable**. However, in [18] 2.6.3, Laumon and Malgrange give conjectural
> formulas … In this paper we calculate local Fourier transformations for a more
> general class … we prove the conjecture of Laumon and Malgrange. It turns out
> that to get the correct result, the conjectural formulas of Laumon and
> Malgrange have to be **slightly modified**."*

**Citation chain for E4(b), corrected:**

1. **Laumon**, *Transformation de Fourier, constantes d'équations fonctionnelles
   et conjecture de Weil*, Publ. IHÉS 65 (1987) — the **stationary phase
   principle** and the local FTs `𝔉^{(0,∞′)}`, `𝔉^{(∞,0)}`, `𝔉^{(∞,∞′)}`;
2. **Fu**, arXiv:math/0702436 — **explicit computation** of those local FTs,
   which is what a write-up would actually cite for the `w = 1` term.

This **supersedes my earlier guess** ("Laumon §2; or Katz *ESDE* §7"), which was
a plausible-sounding pointer I had not checked. *(Note also Fu's warning that the
Laumon–Malgrange formulas needed modification — a reason not to quote a
conjectural form from memory.)*

**What I did NOT do**: extract the verbatim statement. Fu's introduction and
notation pages do not carry the stationary-phase decomposition; it is in the body,
and the useful form for us — *"a tame sheaf with a finite singularity at `w = a`
acquires, in `FT_ψ`, a wild part `L_{ψ(av)}` at `∞`"* — remains **stated by me,
not sourced by me.**

> **Honest terminus.** E4 step (b) needs one local computation whose tool is now
> correctly identified and whose reference is a real, located paper — but the
> statement itself must be read from that paper (or from Laumon) by whoever
> writes E4. I have taken it as far as identification.

## Final status of E4

| step | status |
|---|---|
| (a) square-completion | **[THEOREM]**, exact, verified `2.5·10⁻¹⁴` |
| (b) `det 𝓜_j` wild part `= ψ(+v)` | **[MEASURED exact]** at 4 `(p,d)`; tool identified (Laumon SP / Fu); **statement not sourced** |
| (b′) elementary shortcut for (b) | **REFUTED** (Addendum 1) |
| (c) bookkeeping ⟹ A0(3) | **[THEOREM]** given (a),(b); independently confirmed |
| `j`-independence | **[DERIV]**, structural |

**Net for the reviewers who named E4 the linchpin**: it is no longer one opaque
unwritten derivation. It is a three-step chain with two steps exact, the third
verified numerically and reduced to a single named local computation with a
located reference — and one cheap route ruled out so nobody retries it.

---

## Addendum 3: step (b) is now SOURCED — Laumon Prop. 2.3.3.1(iii)

*References downloaded to `../refs/`: `laumon_1987_transformation_de_fourier.pdf`
(Publ. IHÉS 65, via Numdam), `fu_local_fourier_transformations.pdf`
(arXiv:math/0702436), `FKM_study_in_sums_of_products.pdf`.*

### The stationary-phase decomposition, located

**Laumon, Publ. IHÉS 65 (1987), Proposition 2.3.3.1(iii)** (article p. 161):

> `F'_{η̄_{∞'}} ≃ ⊕_{s∈S} Ind^{G_{∞'}}_{G_{s×_k∞'}}( R^{−1}Φ_{η̄_{∞'}}(pr̄^*(α_1K) ⊗ 𝓛(x.x')[1])_{(s̄,∞̄')} )`
> `⊕ R^{−1}Φ_{η̄_{∞'}}(pr̄^*(α_1K) ⊗ 𝓛(x.x')[1])_{(∞̄,∞̄')}`

**This is the statement E4(b) needs.** The local monodromy of `FT_ψ(K)` at `∞'`
decomposes as a direct sum **indexed by `S`, the finite singular points of `K`**,
plus one term from `x = ∞`.

**Where the `ψ(sx')` twist comes from**: the factor `𝓛(x.x') = L_{ψ(xx')}` in each
summand, localised at `x = s`. Near `x = s`, `xx' = sx' + (x−s)x'`, so the
`s`-summand carries `L_{ψ(sx')}` — the Artin–Schreier twist by the **location**
of the singularity.

**§2.4** (article p. 162) then defines the local Fourier transformations
`𝔉^{(0,∞')}`, `𝔉^{(∞,0')}`, `𝔉^{(∞,∞')}` used to evaluate each summand, and
**Fu (arXiv:math/0702436)** computes them explicitly for the relevant class of
sheaves.

### Applied to our case

`𝓝_j = [2]_*L_{ρ^j(x−1)}` is **tame** with `S = {0, 1}` (finite singularities).
By 2.3.3.1(iii):

- the `s = 1` summand carries `L_{ψ(1·v)} = L_{ψ(v)}` — **wild, Swan 1**;
- the `s = 0` summand carries `L_{ψ(0·v)} = 𝟙` — **no wild part**.

So `𝓜_j = FT_ψ(𝓝_j)` has breaks `(1, 0)` at `∞`, and
**`det 𝓜_j` has wild part `ψ(v)`** — matching the measurement (spread `0.0000`
at `α = +1`, versus 0.93–1.63 for every alternative).

### Honest scope of this upgrade

| | before | now |
|---|---|---|
| tool | guessed ("Laumon §2 or Katz *ESDE* §7") | **located: Laumon Prop. 2.3.3.1(iii), §2.4; Fu for explicit local FTs** |
| statement | "stated by me, not sourced by me" | **the decomposition over finite singularities is quoted** |
| the `ψ(sx')` twist | asserted | **derived** from the `𝓛(x.x')` factor localised at `s` — standard, but *my* derivation, not a quotation |
| rank/multiplicity at `s=1` | asserted | **still to be evaluated** via §2.4 / Fu |

> **Net**: step (b)'s *structural* claim is now sourced to a specific proposition
> in a downloaded paper. What remains is evaluating the `s = 1` summand's rank
> (should be 1) via the local FT — a bounded computation with both the framework
> (Laumon §2.4) and the explicit formulas (Fu) now in `refs/`.

**This removes "the reference is unobtainable" as an obstacle.** E4 is a
write-up task with all sources in hand.

---

## Addendum 4: step (b) DERIVED — the local structure at `S = {0,1}`

*With Laumon in hand, the remaining evaluation is elementary. This completes
E4(b) modulo three standard inputs, all named.*

### The two summands

By Laumon 2.3.3.1(iii), the local monodromy of `𝓜_j = FT_ψ(𝓝_j)` at `∞'` is

    ⊕_{s ∈ S} [ L_{ψ(sv)} ⊗ 𝔉^{(0,∞')}(local structure of 𝓝_j at s) ]   ⊕  (term at x=∞),

with `S = {0, 1}` since `𝓝_j = [2]_*L_{ρ^j(x−1)}` is tame with those finite
singularities.

**At `s = 1`.** The two preimages under `x ↦ x² = w` are `x = ±1`, and `[2]` is
**étale** there (`2·1 ≠ 0` for odd `p`), so `𝓝_j` splits locally:

- at `x = +1`: `L_{ρ^j(x−1)}` is tame with Kummer monodromy `ρ^j` — **ramified**;
- at `x = −1`: lisse — **unramified**, so it contributes **no vanishing cycles**.

Hence the `s=1` summand is `L_{ψ(v)} ⊗ 𝔉^{(0,∞')}(𝓛_{ρ^j})`. Since
`𝔉^{(0,∞')}` of a **tame rank-1** sheaf is again **tame of rank 1** (equivalently:
the Fourier transform of a Kummer sheaf is a Kummer sheaf times a Gauss sum,
`Σ_x χ(x)ψ(xv) = χ̄(v)·g(χ)`), this summand is

> **rank 1, wild, with wild part exactly `L_{ψ(v)}` — Swan 1.**

**At `s = 0`.** Here `L_{ρ^j(x−1)}` is *lisse* (`0−1 = −1 ≠ 0`), but `[2]` is
**ramified** (branch point). So locally `𝓝_j ≅ [2]_*(𝟙) ≅ 𝟙 ⊕ 𝓛_{χ₂}` up to the
scalar `ρ^j(−1)`. The `𝟙` part is unramified (no vanishing cycles); the `𝓛_{χ₂}`
part is tame ramified. So the `s=0` summand is
`L_{ψ(0·v)} ⊗ 𝔉^{(0,∞')}(𝓛_{χ₂}) = 𝟙 ⊗ (tame rank 1)`:

> **rank 1, TAME — no wild part.**

### The conclusion

Total rank `1 + 1 = 2` ✓ (matching `𝓜_j`'s rank, hence `𝓕_j`'s). Breaks at `∞`
are `(0, 1)`, so

    det 𝓜_j = (tame) ⊗ (L_{ψ(v)} ⊗ tame) = L_{ψ(v)} ⊗ (tame),

> **`det 𝓜_j` has wild part exactly `ψ(v)`** — which is step (b), and with (a)
> and (c) gives `det 𝓕_j = L_{ψ(−1/4t)} ⊗ (Kummer)`, i.e. **A0(3)/E4**. ∎

### Why the earlier shortcut failed, explained

Addendum 1's pointwise split failed **for exactly the reason this derivation
succeeds**: 2.3.3.1(iii) decomposes the **local monodromy at `∞'`**, not the
trace function at finite `v`. The structure (`rank 1 tame` ⊕ `rank 1 wild`) is
what determines `det`'s wild part; it does **not** license writing
`M_j(v) = A(v) + B(v)` in closed form. Both of my numerical findings are
consistent with this: `det`'s wild part **is** `ψ(v)` (verified), and the
pointwise split **fails** (verified).

### The three inputs, all named

1. **Laumon Prop. 2.3.3.1(iii)** — the decomposition over finite singularities
   *(quoted, `refs/laumon_1987_transformation_de_fourier.pdf` p. 161)*;
2. **`𝔉^{(0,∞')}(tame rank 1) = tame rank 1`** — standard; concretely the Gauss-sum
   identity `Σ_x χ(x)ψ(xv) = χ̄(v)g(χ)`. *(Laumon §2.4 / Fu for the general local
   FT; the rank-1 tame case is classical.)*
3. **The local structure of `𝓝_j` at `w = 0, 1`** — elementary, computed above
   (étale at `s=1`, branch point at `s=0`, `[2]_*𝟙 ≅ 𝟙 ⊕ 𝓛_{χ₂}`).

### Status of E4, final

| step | status |
|---|---|
| (a) square-completion | **[THEOREM]**, exact |
| (b) `det 𝓜_j` wild part `= ψ(v)` | **[DERIVED]** — Addendum 4; verified numerically at 4 `(p,d)` |
| (c) bookkeeping ⟹ A0(3) | **[THEOREM]** given (a),(b) |
| `j`-independence | **[DERIV]**, structural — and now *visible*: `j` enters only the tame Kummer at `x=+1`, never the location `s=1` |

> **E4 is derived, not merely measured.** What a referee would still want: the
> `𝔉^{(0,∞')}` normalisation checked against Laumon §2.4/Fu (I used the classical
> Gauss-sum form), and the vanishing-cycle bookkeeping written out. Neither is a
> gap in the argument — they are the write-up.

**Caveat, given this session's record.** This is *my* derivation from a quoted
proposition plus elementary local geometry. Three of my four prior specialist
inferences were wrong. The parts to check hardest: that unramified summands
contribute no vanishing cycles (used twice), and the `𝔉^{(0,∞')}` rank-1 claim.
The *conclusion* is independently confirmed numerically, which is why I state it
as derived rather than conjectural.

---

## Addendum 5: Katz–Tiep (`refs/10325400.pdf`) — what it does and does not give us

**Katz & Tiep, *Hypergeometric sheaves and finite symplectic and unitary
groups*.** Constructs hypergeometric sheaves whose geometric monodromy groups are
the **finite** groups `Sp_{2n}(q)`, `SU_n(q)`, `GU_n(q)`.

### It does NOT resolve the Goursat dependency

Checked directly: **the string "Goursat" does not occur.** Its `[Ka-ESDE]`
citations are all §§8–9 (hypergeometric sheaves: 8.2.1, 8.2.7, 8.4.7, 8.4.13,
8.8.1-2, 9.3.1) — **not** ESDE §1.8 / p. 24 where "Goursat-adapted" is defined.
That dependency remains unobtainable here.

### Where it *is* relevant: the finite-monodromy branch of A0(2)

A0(2) must exclude `G_geom` finite. Katz–Tiep is the state of the art on when
finite monodromy **does** occur for this kind of sheaf, so it is the right place
to check that exclusion against — and it **supports** it: their finite groups
occur in **high rank** (`q^n`, or `MAB − A − B`). At **rank 2** the finite
possibilities are only the classical projective list (cyclic, dihedral, `A₄`,
`S₄`, `A₅`), which is exactly what the corpus's argument handles — an order-`p`
element with `p ≥ 7` forces cyclic or dihedral, and both are excluded
(irreducibility; the dihedral test).

> **Note for the ledger**: "wild ⟹ not finite" would be **false** (`L_ψ` is wild
> with monodromy `ℤ/p`). The corpus's argument does not use that — it uses the
> order-`p` element against the finite projective classification. Worth stating
> explicitly in the write-up, because the wrong version is tempting.

### A lead worth checking: is `𝓜_j` a hypergeometric sheaf of type (2,1)?

Addendum 4 derived that `𝓜_j = FT_ψ([2]_*L_{ρ^j(x−1)})` has, at `∞`, breaks
`(0, 1)` — one tame rank-1 piece and one wild rank-1 piece of Swan 1 — and is
singular at `v = 0` (indeed `M_j(0) = Σ_u ρ^j(u−1) = 0`).

**A Katz hypergeometric of type `(n,m) = (2,1)` has exactly that profile**: rank
2, lisse on `𝔾_m`, tame at `0`, and at `∞` slope `1/(n−m) = 1` with multiplicity
`n−m = 1` plus a tame part of rank `m = 1`.

> **If `𝓜_j` is hypergeometric of type (2,1)**, then ESDE ch. 8 supplies its
> determinant, purity and local monodromy **directly** — an alternative and
> probably cleaner route to E4 than Laumon's local FT. The relevant citations
> would be `[Ka-ESDE, 8.8.1-2]` (autoduality/determinant) and `[8.4.13]`
> (purity), both of which Katz–Tiep uses in exactly this way.

**Status: UNVERIFIED LEAD.** The profile match is suggestive, not a proof of
identification — one would need to exhibit `𝓜_j` as a multiplicative convolution
of Kummer sheaves with named characters. Given that three of four of my prior
specialist inferences were wrong, **I am recording this as a lead to check, not a
claim.** It does not affect Addendum 4's derivation, which stands on Laumon
independently.

---

## Addendum 6: the lead CONFIRMED — `𝓜_j`'s Mellin transform in closed form

*Addendum 5 flagged "is `𝓜_j` hypergeometric of type (2,1)?" as an unverified
lead. It is settled affirmatively, by an elementary computation.*

### The Mellin transform, derived and exact

    Σ_{v≠0} χ(v)·M_j(v) = Σ_u ρ^j(u−1)·Σ_{v≠0} χ(v)ψ(vu²)
                        = g(χ) · Σ_u ρ^j(u−1)·χ̄²(u)

using `Σ_v χ(v)ψ(va) = χ̄(a)g(χ)`. The second factor is a **Jacobi sum**: writing
`ρ^j(u−1) = ρ^j(−1)ρ^j(1−u)`,

> **`Mellin(𝓜_j)(χ) = ρ^j(−1) · g(χ) · g(χ̄²)·g(ρ^j) / g(χ̄²ρ^j)`.**

**Verified**: `max|Mellin − g(χ)·J| ≤ 1.1·10⁻¹³` over **all** `χ`, at
`(p,d) = (41,8), (73,8), (97,16)`. Moduli: `|Mellin| = p` generically, dropping
to `√p` exactly at the degenerate characters.

### What this settles

**A ratio of Gauss sums in `χ` is precisely the Mellin signature of a
hypergeometric sheaf.** So the Addendum-5 lead is **confirmed**: `𝓜_j` is of
hypergeometric type. The appearance of `χ̄²` rather than `χ̄` is the `[2]`-Kummer
structure — i.e. `𝓜_j` is a **Kummer pullback/pushforward of a hypergeometric
sheaf**, exactly the operation Katz–Tiep's abstract describes (*"Suitable Kummer
pullbacks of these sheaves yield local systems on `𝔸¹`"*).

### A third route to E4

Determinants of hypergeometric sheaves are determined by their Gauss-sum data
(`[Ka-ESDE, 8.8.1-2]`; Hasse–Davenport). So E4 now has **three independent
routes**:

1. **Laumon local FT** — Addendum 4, derived;
2. **Direct computation** — §6.1, `det = (T²+T⁽²⁾)/2` over `𝔽_{p²}`, verified;
3. **Mellin/Jacobi** — this addendum: read the determinant off the Gauss-sum
   product, entirely elementarily.

**Route 3 is the most elementary** and needs no local-FT machinery at all. It is
also the one that connects to the corpus's existing Jacobi layer
(`jacobi_kernel_w2.md`, "Mellin kernel `M_j = g(ρ^jχ²)g(χ̄)`"). **Those two
formulas should be reconciled** — mine is the Mellin of `𝓜_j`, the corpus's is
stated for its own kernel, and they differ by the `ψ(−1/4t)·ρ^{−j}(2t)` twist and
the inversion `t ↦ 1/4t` of (a). *I have not done that reconciliation.*

### Status

| claim | status |
|---|---|
| `Mellin(𝓜_j)(χ) = ρ^j(−1)g(χ)g(χ̄²)g(ρ^j)/g(χ̄²ρ^j)` | **[THEOREM]**, elementary; verified `1.1·10⁻¹³` |
| `𝓜_j` is of hypergeometric type (Kummer-pulled-back) | **[DERIVED]** — was an unverified lead |
| E4 via Gauss-sum determinant bookkeeping | **[ROUTE]**, not carried out |
| reconciliation with `jacobi_kernel_w2.md` | **[OPEN]**, and cheap |

> **This is the cleanest thing to hand to whoever writes E4**: a one-line
> elementary derivation of the Mellin transform, from which the determinant
> follows by Gauss-sum bookkeeping — no Laumon, no vanishing cycles, no local
> Fourier transforms.
