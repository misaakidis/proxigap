# THE_BOOLEAN_CHART

> ### **CORRECTION (O024).** Darkness is **invariant under the full isometry
> group** (the target's turn anomaly is a gauge term, 656/656). So the
> certificate's blindness to the antipode is **correct behaviour**, not a gap,
> and the object called TIV in this note is a **symmetry**, not the corpus's TIV
> (whose seat is the **sign word**). The measurements stand; the TIV label and
> the "culprit" reading come off. See `notes/PRIZE_PROOF_O024_20260901.md`.
### The safety record in ANF: no QFT in characteristic two, the Möbius transform *is* the depth chart, the ultrametric energy, the fold identity in three lines — and one measured law that empties half of the pincer's induction

> ### **THIS IS THE O LANE'S CANONICAL DOCUMENT.** Current through **O018**.
> `SAFETY.md` is the normative statement; this is the O lane's. The running notes
> `notes/PRIZE_PROOF_O001…O018` and the two synthesis notes
> (`SYNTHESIS_THE_BOOLEAN_LANE`, `SYNTHESIS_THE_ONE_OCTAVE`) are **subordinate to
> this file** — where they disagree, this wins. **Part I (§§1–8)** is the chart, as
> written at O001–O002. **Part II (§§9–14)** is the certificate and TIV, O008–O018.

> **RECONCILIATION (O007–O008), read before extending this document.** This lane's
> *kill apparatus* is `SAFETY.md` §4 (the Gaussian spine, S001) and §5 (the ε and
> Depth certificates), independently re-derived here — not new. What stands as the
> lane's own is the **chart**: the Möbius/up-set transform as the depth chart (§2),
> the ultrametric energy `Δ` (§3), the fold identity (§4), the ANF census (§5), and
> §§6–7's measured laws. **O008 is the lane's one new theorem**: the spine's
> solution set is a *group* and the ε bit is a *character* of it
> (`notes/SYNTHESIS_THE_SESSION_20260901.md` §2).
**2026-09-01, O lane, round O001.** `SAFETY.md` is the normative statement,
`SAFETY_CHAIN.md` the operative chain, `SAFETY_2ADIC.md` the mechanism ledger,
`THE_FOLD.md` the fold's own laws. **This document opens the O lane: the same
objects read as Boolean functions** — sets, indicator vectors, ANF, the up-set
transform — with no ring theory, no Galois theory, no valuations named as such.
It exists because S155 closed the archimedean chart (*"darkness is a congruence
and a congruence has no archimedean size"*) and the question *"then which chart
does the residual live in, and what is the transform there?"* had no owning
document.

Statuses: `[T]` derived **and** machine-verified here · `[M]` measured only ·
`[X]` refuted · `[open]`. Harness: `experiments/o001_boolean_chart.py` — every
numbered claim below is one assertion in it. Reading rule: a later statement
wins. **The footer rule stands.**

**Depends-on:** `SAFETY.md` §1½ (the elementary form, R694); `SAFETY_CHAIN.md`
§0 (the statement) and §4 (the mass theorem); `SAFETY_2ADIC.md` §2½ (the address
ultrametric, S111) and S113 (the rung equations = up-set parities);
`notes/PRIZE_PROOF_S152` (the parity pincer); `THE_PROOF.md` §3 (the chart, the
strong antichain).

---

## 1. Two group structures on the same points, and where they agree `[T]`

The domain is `2^{κ+1}` points carrying **two** group laws: cyclic `ℤ/2^{κ+1}`
(addition with carries — the one the triple-sum uses) and Boolean `𝔽₂^{κ+1}`
(XOR — the one ANF uses). The whole two-digit theory is the gap between them.

> ### `\{a : x{+}a = x ⊕ a \text{ for all } x\} = \{0, h\}`, `h = 2^κ`.
> **The half-turn is the unique nontrivial element on which the two structures
> agree** — adding `h` flips the top bit and the carry falls off the end.
> *(Verified `κ = 1…6`.)*

Everything sign-shaped is therefore Boolean and everything sum-shaped is cyclic:
a pair-free `T ⊆ ℤ/2h` is exactly a **partial function**

> `T ⟷ (S, σ)`, `S ⊆ 𝔽₂^κ` the **shadow**, `σ : S → 𝔽₂` the **sign word**,
> `a = s + h·σ(s)` — and pair-freeness is `σ` being single-valued.

Equivalently, in one Boolean line: **`T` is pair-free ⟺ its top-bit derivative
`D_h 1_T = 1_T + 1_{T+h}` is the cylinder `1_{π^{-1}(S)}`.** The corpus's
"shadow + sign word" and "the sign is the top address bit" (`SAFETY.md` §1½) are
this, and the reason `SAFETY.md` §1's split into *phase* (support only) and
*kill* (signs) is forced: **phase is Boolean-invariant, the kill is not.**

## 2. There is no QFT here — the Möbius transform is the chart `[T]`

The archimedean move of S155 wanted a Fourier transform. In characteristic two
there is none: the Hadamard/QFT butterfly

> `H = \begin{pmatrix}1&1\\1&−1\end{pmatrix} \equiv \begin{pmatrix}1&1\\1&1\end{pmatrix} \pmod 2` — **rank 1, singular.**

Maschke fails at `p = 2` and the character basis collapses. Exactly one
butterfly survives the reduction, the unitriangular one:

> `M = \begin{pmatrix}1&0\\1&1\end{pmatrix}`, `M^{⊗κ}` = the **Möbius / ANF
> transform**. *`ANF is the QFT of characteristic two.`*

And it is not an analogy — it is the campaign's own filtration, exactly:

> ### **THE DEPTH THEOREM `[T]`.** In `R = 𝔽₂[Y]/(Y^N−1) = 𝔽₂[Z]/(Z^N)` (`Z = 1+Y`, `N = 2^v`), for any `f`,
> ### `[Z^j]\,f = Σ_i f_i\binom{i}{j} = \bigoplus_{i ⊇ j} f_i` (Lucas), so **`v(f) = \min\{j : \text{the up-set parity of } j \text{ is odd}\}`.**
> **Depth is the index of the lowest surviving Möbius coefficient.** *(Verified
> against the binomial expansion, `N = 8,16,32`.)*

So the corpus's ruler, its Pascal/Lucas machinery, S113's "rung equations = up-set
parities", and `THE_PROOF.md` §3's "every readout is the unitriangular binomial
transform" are **one transform**, and it is the Boolean one. Two immediate
readings:

- **The address ultrametric `[T]`** (S111, re-derived here in one line):
  `1 + y^d = (1+y^{odd})^{2^{v_2(d)}}` with the odd factor a unit, so
  **`v(1+y^d) = 2^{v₂(d)}`** — the depth of a pair *is* the 2-adic proximity of
  its addresses. *(Verified `κ = 2…6`, every `d`.)*
- **Phase, transformed.** `phase ⟺ v(ē₃(T)) ≥ h ⟺` **for every `j < h`, the
  number of triples of `T` whose sum (mod `2h`) contains `j` bitwise is even.**
  No ring, no valuation — a statement about `2^κ` parities of triple counts.

## 3. The ultrametric energy — the correct analogue of S155's `‖D‖²` `[T]`

S155's archimedean invariant was `Σ_σ|σ(e₃)|² = h‖D‖²`, a sum over *pairs of
positions*, and it was blind. Its 2-adic counterpart is a sum over *pairs of
points*, and it is the depth of the strong antichain's own determinant:

> ### `Δ(S) := Σ_{i<j} 2^{v₂(a_i−a_j)} = v\big(∏_{i<j}(y^{a_i}+y^{a_j})\big)` — the **ultrametric energy**, with the closed form
> ### `Δ(S) = \binom{m}{2} + Σ_{t≥1} 2^{t−1}\!\!\sum_{c ∈ ℤ/2^t}\!\binom{n_c^{(t)}}{2}`, `n_c^{(t)} = \#\{a ∈ S : a ≡ c\ (2^t)\}`.
> *(Both equalities verified, 900 sets, `κ = 3,4,5`; the determinant reading
> holds until `Δ` reaches the wall.)*

This is `THE_PROOF.md` §3's `\mathrm{Res} = ±∏(u_i+u_j)` read in the shadow ring:
**the strong antichain is the statement that this energy is finite, and `Δ` is
how much of the digit budget the configuration's own clustering has already
spent.** It is the exact object S097's pincer calls "2-adic CLUSTERING", now
with a closed form. *(Measured spectrum on the phase census: §5.)*

## 4. The fold, in three Boolean lines `[T]`

Write each point as `X_a = (1+z)^a = ∏_{b : a_b = 1}(1 + z^{2^b})` — **a point is
the product of its set bits** (Lucas/Frobenius). The bottom bit factors out:
`X_a` is a function of `w = z²` alone when `a` is even, and `(1+z)` times such a
function when `a` is odd. Split `T` by its bottom bit, halve the addresses
(`P`: evens `a ↦ a/2`; `Q`: odds `a ↦ (a−1)/2`), sort the triples by how many
odd points they use, and use `(1+z)² = 1+w`:

> ### **THE BOOLEAN FOLD IDENTITY.** `e₃(X) = A(z²) + (1+z)·B(z²)` with
> ### `A = e₃(P) + (1+w)\,e₂(Q)\,e₁(P)`, `B = e₁(Q)\,e₂(P) + (1+w)\,e₃(Q)`.
> *(Verified exactly, `κ = 2,3,4`, 1200 configurations, zero failures.)*

and therefore, reading even and odd parts of `z` separately,

> ### **THE LEVEL-BELOW CRITERION.** `phase` at conductor `2h` ⟺ `A ≡ B ≡ 0 \bmod w^{h/2}` — **two record conditions one octave down.**
> *(Verified, 6000 configurations at `κ = 3,4`, zero failures.)*

`P` and `Q` are themselves pair-free in `ℤ/h` (two points of `T` differing by `h`
have the same parity and halve to points differing by `h/2`), so the criterion is
literally *the same problem, one level below* — and it is `S152`'s parity pincer
`(D-even)/(D-odd)` with the mod-4 layer stripped: **the pincer's phase level,
derived from ANF alone, with no ring decomposition and no lift bits.**

## 5. The census in ANF coordinates `[T]`

Exhaustive over every `S ⊆ ℤ/h` (phase is sign-blind — verified, 600 shadows
unanimous across 12 sign words each):

| `h` | phase shadows | masses | `\deg\mathrm{ANF}(1_S)` | `Δ(S)` spectrum |
|---|---|---|---|---|
| 8 | **4** | 6 | **2** `= κ−1` | `28`×4 |
| 16 | **40** | 6, 10, 14 | **3** `= κ−1` | `56`×8, `116`×16, `120`×8, `200`×8 |

The `h = 16` count reproduces the corpus's own exhaustive census (*"40 members,
four families"*, S120) from a completely independent computation, and the masses
are the mass theorem verbatim (`≡ 2 \bmod 4`, minimum 6).

**The ANF degree is pinned at `κ−1`, at both conductors.** Its two halves are
readable directly off the top ANF layer:

- `a_{(1…1)} = |S| \bmod 2` — so `\deg ≤ κ−1` **is** the mass theorem's parity half;
- `a_{\hat b} = |S ∩ \{x_b = 0\}| \bmod 2 =: p_b` for the weight-`(κ−1)` monomial
  omitting variable `b` — so `\deg = κ−1` ⟺ **some bit-slice of `S` is odd.**

## 6. THE TOP-LAYER LAW `[M]` — and the even split

The slice-parity vectors `(p_0,…,p_{κ−1})` are not arbitrary. Measured:

| `h` | scope | parity vectors observed |
|---|---|---|
| 8 | exhaustive | `(0,0,1)` ×4 |
| 16 | exhaustive | `(0,0,0,1)` ×24, `(0,0,1,0)` ×8, `(0,0,1,1)` ×8 |
| 32 | 400 sampled | `(0,0,0,0,1)` ×399, `(0,0,0,1,0)` ×1 |

> ### **THE TOP-LAYER LAW `[M]`.** Every phase member has `p_b = 0` for all `b ≤ κ−3`: the top ANF layer is supported on the two monomials omitting the **top two** variables, and `\deg\mathrm{ANF}(1_S) = κ−1` exactly.

Its bottom-bit instance is the one with a consequence:

> ### **THE EVEN-SPLIT LAW `[M]`.** `p_0 = 0` on every phase member — `n₀ = |S ∩ \text{evens}|` is **even**, hence (mass even) `n₁` is **even too**: *both parity halves of a phase member have even size.*

**Falsifier run, not deferred** *(the promote-without-probe pattern has cost this
campaign three retractions; this is the probe)*. Targeted search over exactly
what the law forbids — shadows with `n₀` **odd**, `m ≥ 6`, `m ≡ 2 \bmod 4` — with
the unrestricted control rate priced beside it:

| conductor | targeted shadows | phase found | expected if the law were false |
|---|---|---|---|
| 8, 16 | **exhaustive** (8,128 at `h=16`) | **0** | — *(coverage, not evidence)* |
| 32 | 1,428,051 | **0** | `≈ 6{,}219` (control `871/200{,}000 = 0.436\%`) |
| 64 | 880,235 | **0** | `≈ 977` (control `222/200{,}000 = 0.111\%`) |

**Calibration against our own track record.** The mirror law died at `h = 32`
(S120) and the half-turn law at `h = 16` (S150) — each at the first conductor
past its evidence base. This law is exhaustive through `h = 16` and has a clean
`h = 64` run behind it: a materially better position than either had when it was
promoted, and **still `[M]`**. §6's last paragraph says exactly where the proof
is missing.

**What it would buy, and what it costs.** `S152` runs (MK) as an induction on the
minority count `n₁` and banks `n₁ = 1` as dead. If the even-split law holds then
**`n₁` is never odd**: the entire odd half of that induction is empty, the
`n₁ = 1` kill is *true but vacuous*, and the first live stratum is `n₁ = 2` —
which is already `SYNTHESIS_THE_TWO_CHARTS` §5's open item 1. So the law does not
move the frontier; it **halves the quantifier and re-prices one banked kill.**
Stated plainly because a vacuous kill in a ledger is worse than no kill.

**Where the proof is not.** The level-below criterion's depth-0 conditions are,
with `n₀, n₁` the half-sizes,

> `A(0) = \binom{n₀}{3} + n₀\binom{n₁}{2} ≡ 0` and `B(0) = \binom{n₁}{3} + n₁\binom{n₀}{2} ≡ 0 \pmod 2`,

and by Lucas (`\binom{x}{3}` odd ⟺ `x ≡ 3`, `\binom{x}{2}` odd ⟺ `x ≡ 2,3` mod 4)
**all four residue classes `(n₀,n₁) ≡ (0,2),(2,0),(1,1),(3,3) \bmod 4` pass** —
so rung 0 does not force the law, and any proof must come from deeper `w`-digits
of `A` and `B`. That is the named next target of this lane.

## 7. THE DIGIT TOWER `[T]` *(O002)* — what the `w`-digits are, and what generates them

§4 leaves phase as *"all `w`-digits of `A` and `B` vanish below `w^{h/2}`"*. Those
digits are not an unstructured list.

> ### **THE LOCALIZATION THEOREM `[T]`.** `\mathrm{digit}_i = \#\{\text{triples of }T : (a{+}b{+}c \bmod 2h) ⊇ i\} \bmod 2`, and it depends **only** on the occupancy of the residue classes mod `2^{\mathrm{bitlen}(i)}`.
> *(Immediate: `i < 2^t` constrains only bits `< t`, and a sum's bits below `t`
> depend only on the summands mod `2^t`. Verified, 2700 checks, `κ = 3,4,5`.)*

**The digits climb the 2-adic tree, one level per bit of `i`** — digit 0 reads the
mass, digits `< 2` read the parity split `(n_0,n_1)`, digits `< 4` the four
classes mod 4, digits `< 2^t` the tree at depth `t` — and phase is the whole tree
down to depth `κ`. And the tower has a generator: the fold of §4, run on the
whole record vector rather than on `e₃` alone.

> ### **THE RECORD-VECTOR FOLD `[T]`.** With `U` = evens halved, `V` = (odds−1) halved, `e_k(X) = A_k(z²) + (1+z)B_k(z²)` for `k = 1,2,3`:
> | `k` | `A_k` | `B_k` |
> |---|---|---|
> | 1 | `ē₁(U)` | `ē₁(V)` |
> | 2 | `ē₂(U) + (1{+}w)ē₂(V)` | `ē₁(U)ē₁(V)` |
> | 3 | `ē₃(U) + (1{+}w)ē₂(V)ē₁(U)` | `ē₁(V)ē₂(U) + (1{+}w)ē₃(V)` |
> *(Exact; 3600 checks, `κ = 2,3,4`, zero failures.)*

`k = 3` is §4's identity; `k = 1,2` are what closes the recursion. **The digits
are this one map iterated**: at depth `t` the state is the record vector of the
`2^t` residue classes, coupled by `(1+w)` twists. Explicitly at the bottom, with
`n_0,n_1` the half-sizes,

> `\mathrm{digit}_0` : `A(0) = \binom{n_0}{3} + n_0\binom{n_1}{2}`, `B(0) = \binom{n_1}{3} + n_1\binom{n_0}{2}`,

and digit 1 is the same expression one level down, on the four mod-4 class counts.

**Pair-freeness, at every depth `[T, one line]`.** A class mod `2^t` inside `ℤ/2h`
holds `2^{κ+1−t}` points forming `2^{κ−t}` antipodal pairs, so

> ### pair-freeness caps **every depth-`t` class count at `2^{κ−t}`** — the hypothesis, read at every level of the tree (`t = κ` gives back "the shadow is a set").

### What the digits force `[M]` — and where the even-split law actually lives

Running the digit system as a system on class-count vectors:

| depth | scope | `n₀`-odd vectors surviving |
|---|---|---|
| `t ≤ 4`, no cap, mass 6 | all class vectors | **many** — and every survivor is maximally clustered (all mass in two adjacent classes, e.g. `(…,0,1,5)`) |
| `t = κ−1`, cap `2^{κ−t}`, `κ = 4` | mass 6 / 10 | 32 of 176 / 80 of 224 survive |
| `t = κ−1`, cap `2^{κ−t}`, `κ = 4` | **mass 14** | **0 of 12 — FORCED** |

So: **the even-split law is not a bounded-depth statement.** At high mass the
digit system alone forces it one octave before the top; at masses 6 and 10 it
does not, and the survivors are exactly the maximally clustered vectors — the
regime the ultrametric energy `Δ` of §3 measures and the depth-`t` cap bounds.
**The low-mass law is a last-octave statement, and the route to it is digits
together with clustering, not digits alone.** (Mass 6 is separately closed for
*safety* by minimal-mass safety, S138; mass 10 is not.)

*(Harness: `experiments/o002_digit_tower.py`.)*

## 8. Fences

- §§1–5 are `[T]`: derived here and asserted in `experiments/o001_boolean_chart.py`;
  the census rows are exhaustive at `h = 8, 16` and the fold identity is exact,
  not sampled. None is in Lean.
- §6 is `[M]` and **nothing downstream may assume it.** It is a law about the
  *phase* level only; it says nothing about the kill digit, and the even-split
  law's consequence for `S152` is conditional on it.
- ~~The `h = 32` census row is **sampled, not exhaustive**~~ **SUPERSEDED (O016):
  the whole 656-member census is generated** (`experiments/o016_census32.py`), and
  §5's ANF-degree law (`= κ−1`, **656/656**) and §6's even-split law
  (**656/656**) are now **exhaustive at `h = 32`**, not sampled.
- `Δ(S)` is a phase-level invariant. It has **no** proved relation to darkness,
  and the S155 lesson applies verbatim: an energy resolves a weight, not a digit.
  Do not build a kill on it without a falsifier first.
- §7's forcing table is a computation over *class-count vectors*, which ignore
  realizability beyond the depth-`t` cap: a surviving vector is not a
  counterexample to anything, only an un-excluded shape.
- Nothing here moves `δ^*`, and nothing here is a safety theorem.

**Safety(3) is not proved; the prize is not proved.** What this lane adds is a
chart: the transform is Möbius, the ruler is the up-set parity, the energy is
`Δ`, the descent is one identity, and the phase census is small, exhaustive, and
now readable as Boolean functions of degree exactly `κ−1`.


---

# PART II — THE CERTIFICATE, AND TIV (O008–O018)

Everything below is `h = 32` on the **full 656-member census** unless stated.
Harnesses: `experiments/o008…o018_*.py`; each numbered claim is an assertion in one
of them.

## 9. THE MINIMAL OBJECT — the spine group and its two bits `[T]/[M]` *(O008–O011)*

`𝒦_g = {f ∈ R_g^× : σ₃(f) = f³} = ⟨x⟩ × E_g`, `E_g` elementary abelian of rank
`2(κ−2)` for `g ≥ 8` (`g = 4` exceptional, rank 1). `b₀` is a **character** of it
(O008 `[T]`); `b₁` is a **quadratic form** with alternating polarization `β`.
Census residues 0, 8, 48, 480, 4032 — reproducing S041's banked count *from
structure*.

**The collapse** `[T]`: the block-fold `π` sends the whole spine census onto the
monomials in **one step**; Frobenius is not a section.

**TIV is the symplectic plane** `[M]`: `rank β = 2`, `|rad β| = |𝒦_g|/4`, at every
conductor — κ-independent — with

> ### `β(x, f) = b₀(f) + b₀(1)` — `SAFETY.md` §5's **ε certificate is the symplectic pairing against the one-step rotation**.

Partner `y = 1 + z^{g−1}` (universal), `rad β ∩ ⟨x⟩ = ⟨x²⟩`. S111's charge vectors
`1 + z^{g−2^{j+1}} + z^{g−2^j}` are literally elements of `𝒦_g`, at the predicted
depths; the ladder's `2(κ−2)` filtration jumps are S121's `κ−2` doublets.

> **`[X]` THE ARF ROUTE IS CLOSED ON THIS STRATUM.** `b₁` has a non-zero
> *quasilinear part* on `rad β` from `g = 16` up, so it is a **singular** form of
> type `(1,s)`: **no Arf invariant**, and the Gauss-sum/Milgram non-vanishing
> template does not apply. This answers `SAFETY.md` §2's banked open task in the
> negative, and is the **second** Arf-type program to come back degenerate after
> S068.

*(Packet stratum only.)*

## 10. THE CERTIFICATE IS ONE OBJECT — one fold, one transposition `[M]/[T]` *(O012–O014)*

In char 2 on a 2-power cycle there are **no frequencies** (§2): `R_h = 𝔽₂[z]/(z^h)`
is local with a unique filtration, **depth replaces frequency**, and there are
exactly two operations — `fold` (quotient by `z^{h/2}` = truncation = down an
octave) and `× z^d` (transposition). With both:

> ### **(ONE OCTAVE)** For every phase member there is a `d < h/2` with `fold(z^d·A)` having a **zero row** where `fold(z^d·t)` is 1.
> **4/4, 40/40, 656/656, 32/32** at `h = 8, 16, 32, 64` — **exactly one fold**, κ-independent.

- **The Farkas witness is a 1×1 or 2×2 minor**, never bigger, and it is a
  **coset-sum functional** over a 2-power subgroup. S089's *"safety ⟺ some gap
  minor has odd matching parity"* gains a **size bound**; S013's *"the exit
  invariant is quadratic"* gets its sharp reading — the quadratic **is** the 2×2
  minor.
- **The octave is the kernel** `[T]`: `z̄^{h/2} = 0` in `R_{h/2}`, so `d ≥ h/2`
  folds everything to zero. The range is exactly one octave — proved, not fitted.
- **The tritone identity** `[T, prior art ROUND664]`:
  `(1 + x^{h/4})² = 1 + x^{h/2} = ker(fold)`. With `i := x^{h/4}`, `1+i` is the
  ramified prime of `ℤ[i]`. **Two tritones make an octave** — exactly two twist
  classes, never three.
- **The resonance law** `[M, 656/656]`: the untwisted probe fires ⟺ `v(e₁(S)) = h/2`.
- **The closed form** `[T]`:
  `[x̄^s] fold(z^d Ψ(e_u)) = Σ_{j⊆d}( ē₂[s−u−j] + ē₁[s−2u−j] ) + [(s−3u) mod g ⊑ d]`
  and `[x̄^s] fold(z^d t) = Σ_{j⊆d} t̄[s−j]` — two convolution sums and one submask
  test, **no search in it**. The `m` row-conditions carry only `m−1` (S111's
  dependency lemma, in closed form).
- **`[X]` The echo does not recurse**: the folded system is *not* a smaller
  member's system (0/40). (ONE OCTAVE) is **flat, not inductive** — which is why
  S144/S152 route their octave inductions through mono-parity lifts and the
  minority-parity count instead. **The second octave is strictly worse** (656 → 640).

## 11. THE CENSUS `[T]` *(O015–O016)*

`e₃(S) = 0` in `𝔽₂[x]/(x^h−1)` **is** the phase condition (cheaper than the
`2h`-ring depth test). Splitting `S = 2A ∪ (1+2B)` and using Frobenius injectivity
gives **S152's parity pincer read mod 2**, which is a **generator**:

> `(E) e₃(A) + y·m_A·e₂(B) = 0` · `(O) e₂(A)·m_B + y·e₃(B) = 0`

`R₁₆` is a **chain ring**, so division is easy: `2¹⁶+2¹⁶` work instead of `2³²`.
**656 members in under a minute**, verified six ways — including `γ ∈ im(A) = 272/656`,
`SAFETY.md` §1½'s banked full-census figure, reproduced to the member.

- `656 = 40 + 40` mono-parity `+ 576` **mixed**; the banked fold-depth spectrum
  `{1:16, 2:64, 4:576}` **is the parity split**, and its 576 is (MK)'s open domain.
- **Two targets, not one:** `A·b = γ+Q` is *darkness*; `A·d = Q` is §7's folded
  carry law. They coincide **only after one fold**, via the banked *"after one fold
  γ is gone"*. Unfolded they differ on **384 of 656**.
- **`[X]` O003's `v(e₁) ∈ {h/4, h/2}` is REFUTED**: the full spectrum is
  `{2:256, 4:64, 8:96, 16:240}`. The resonance law survives 656/656; it is a
  **binary split of a four-valued invariant**, not two tuning classes.

## 12. THE SYZYGIES `[T]/[M]` *(O017)*

`Ψ` is additive, so `Ψ(e_u)+Ψ(e_v) = Ψ(x^u+x^v)` and

> ### `ker A = ker Ψ ∩ 𝔽₂^S` — the syzygies of `A` are the kernel vectors of `Ψ` supported on `S`.

**S035 is the prior art**: `dim ker A ∈ [2,7]` with `1⃗` and `b^{(0)}` (**the parity
syzygy**, proved by the `d=0` digit lemma) always inside — reproduced 656/656, not
claimed. New here:

- **Every member has a colliding pair** `Ψ(e_u) = Ψ(e_v)` (592 with one, 64 with
  three): the column map is **never injective on `S`**.
- **The pair is always same-parity** — `(v−u)` always even, 240 at exactly `h/2`.
- It is a **third independent** syzygy on **256/656** — partial progress on S035's
  named open item, *"the excess kernel dimensions (up to 5) remain the open syzygy
  census"*.

## 13. TIV, IN THE O LANE `[T]/[M]` *(O017–O018)*

> ### `⟨3⟩ = ker χ_{−2}` **exactly** in `(ℤ/32)^×` — both are `{a ≡ 1,3 mod 8}`.

**The sampler *is* the kernel of TIV's character.** L7's *"TIV is `χ_{−2}`"* becomes
one line of finite group theory. And `−1 ≡ 7 mod 8`, so `−1 ∈ ker χ₂` (the
**certificate's** blindness) and `−1 ∉ ⟨3⟩` (the **comma**). **Two different index-2
subgroups; TIV is the direction on which both are blind.**

| group | orbits on the 656 |
|---|---|
| full isometry group `ℤ/h ⋊ (ℤ/h)^×` | **16** |
| sampler group `ℤ/h ⋊ ⟨3⟩` | **20** |

The antipode **fixes 12** and **pairs 8** → **four free-bit doublets**, and
`firing(S) = firing(−S)` on **656/656**.

> **`[C]` S059 banks the formula already** (*"the tripling flow is achiral and its
> orbits are chiral-paired"*, *"chirality is invisible mod 2"*, `[T, 2498/2498]`).
> What is the O lane's own is the exact count, the domain, and the completeness.

> ### **THE FORMULA.** `TIV(S)` = the **chirality** of `S`'s cyclic gap word modulo `⟨3⟩` — the antipode reverses the word (4/4), and a doublet is a member whose reversal is not `⟨3⟩`-equivalent to the original.

> ### **THE DOMAIN.** All **128** members carrying the free bit satisfy `S + h/2 = S`. Of the 240 half-turn-symmetric members, **128 are chiral and 112 achiral** — the symmetry is **necessary, not sufficient**. (L4: the deepest break *is* the half-turn, `⟨3⟩`'s own involution, with the antipode outside.)

> ### **AND IT IS THE ONLY CULPRIT.** Across the 16 isometry orbits the firing set takes **16 distinct values** — every fibre has size 1. The firing set is a **complete invariant of the orbit**, so the certificate's entire blindness is the antipode. **Nothing else collapses.**

**BOTH FLAGS NOW CHECKED (O021), and both are identities:**

> ### `Δ` **is a second complete invariant.** The ultrametric energy of §3 — a phase-level invariant defined at O001 — is constant on each of the 16 isometry orbits, takes 16 distinct values, and satisfies `Δ(S) = Δ(−S)` on **656/656**.

So the certificate's blindness to TIV is **not an artefact of the certificate**: an
independently defined, much simpler invariant has the *same fibres* and the *same
blindness*.

> ### The three 240s are **one set** `[T]`: `S + h/2 = S` ⟺ `v(e₁(S)) = h/2` ⟺ the colliding pair sits at `h/2` — and the untwisted probe fires **exactly** on it (240/240).

Hence O013's **resonance class**, O017's **syzygy-difference class** and §13's
**TIV-carrying locus** are the same 240 members. And the domain result sharpens to
an SPT statement: all **416** non-half-turn members are **achiral mod `⟨3⟩`**
(416/416), so **chirality occurs only on the half-turn locus** — the half-turn is
the *protecting* symmetry.

*Withdrawn (O021):* I claimed the certificate algebra's *"commutant is exactly
`⟨−1⟩`"* and read a tension with Evans/Frigerio's *"no dark state ⟺ trivial
commutant"*. That was an **over-transfer** — their commutant is an operator algebra,
this is a permutation group and its orbits. The defensible statement is about
**fibres**, above.

## 14. WHAT IS OPEN

> **(ONE OCTAVE, closed form)** For every phase member there are `s` and `d < h/2`
> with (§10's ∗) `= 0` for all `u ∈ S` and (§10's ∗∗) `= 1`.

`m−1` independent conditions on `h/2` coordinates, tuned by the resonance law, on
**≤ 32 orbit representatives** (§13's orbits, since the firing set is
orbit-constant under `ℤ/h ⋊ ker χ₂`). That is the whole of safety(3) on the
measured habitat **with no search in it** — a computation, not a census.

Beyond it, unchanged: the **non-packet stratum of (MK)** (the 576 mixed members),
and `SAFETY.md` §7's folded carry law as the campaign's named central target, of
which (ONE OCTAVE) is now the twisted, closed-form refinement. The TIV-side
question is sharp and four objects wide: **is there any probe that separates a
doublet's halves?** L6 says it must carry the `−2/3` twist; none exists in the O lane.

## 15. FENCES (PART II)

- `h = 32` is the **full census (656)**; `h = 8, 16` full (4, 40); `h = 64` is the
  mass-62 family (32). **§13's orbit counts, doublets and completeness are `h = 32`
  statements**, untested elsewhere.
- §9 is the **packet stratum only**. §§10–13 are `[M]` except where marked `[T]`.
- **(ONE OCTAVE) is a conjecture.** Verified on 656 + 44 + 32 members; not proved.
- §13's completeness says the certificate separates the **orbits**. It does **not**
  say the certificate is sufficient for safety — clearing it stays **necessary,
  never sufficient**.
- §13's chirality is a *description* of four doublets, not derived from the closed
  form; no mechanism is proved that forces chirality to be invisible.
- Corrections this lane owes are recorded at their source: O012 §1 (deep-end depth
  separation, refuted 44/44), O013 §4 (the two-class framing), O016 §5 (O003's
  `v(e₁)`), O018 §6 (the colliding-difference formula), and O017 §1 (the corpus has
  had all 700 members throughout — O015 §5's impression was wrong).

**Safety(3) is not proved. The prize is not proved.**
