# THE_BOOLEAN_CHART

> ### **THIS IS THE O LANE'S CANONICAL DOCUMENT.** Current through **O026**.
> `SAFETY.md` is the normative statement; this is the O lane's. The running notes
> `notes/PRIZE_PROOF_O001…O024` and the two synthesis notes
> (`SYNTHESIS_THE_BOOLEAN_LANE`, `SYNTHESIS_THE_ONE_OCTAVE`) are **subordinate to
> this file** — where they disagree, this wins. **Part I (§§1–8)** is the chart, as
> written at O001–O002; **Part II (§§9–15)** is the certificate, O008–O024; **§16** is the
> radial law of the kill, O026.
> This file states **what stands**. The rounds' corrections, retractions and dead
> candidates live in `notes/PRIZE_PROOF_O0*.md`, not here.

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
- The `h = 32` census is **exhaustive**: all 656 members are generated
  (`experiments/o016_census32.py`, §11). §5's ANF-degree law (`= κ−1`) and §6's
  even-split law both hold **656/656** there.
- `Δ(S)` is a phase-level invariant, and a **complete invariant of the isometry
  orbit** (§13). It still has **no** proved relation to darkness, and the S155
  lesson applies verbatim: an energy resolves a weight, not a digit.
- §7's forcing table is a computation over *class-count vectors*, which ignore
  realizability beyond the depth-`t` cap: a surviving vector is not a
  counterexample to anything, only an un-excluded shape.
- Nothing here moves `δ^*`, and nothing here is a safety theorem.

**Safety(3) is not proved; the prize is not proved.** What this lane adds is a
chart: the transform is Möbius, the ruler is the up-set parity, the energy is
`Δ`, the descent is one identity, and the phase census is small, exhaustive, and
now readable as Boolean functions of degree exactly `κ−1`.


---

# PART II — THE CERTIFICATE (O008–O024)

`h = 32` on the **full 656-member census** unless stated. Harnesses
`experiments/o008…o024_*.py`; each numbered claim is an assertion in one of them.

## 9. THE MINIMAL OBJECT — the spine group and its two bits `[T]/[M]`

`𝒦_g = {f ∈ R_g^× : σ₃(f) = f³} = ⟨x⟩ × E_g`, `E_g` elementary abelian of rank
`2(κ−2)` for `g ≥ 8` (`g = 4` exceptional, rank 1). `b₀` is a **character** of it
`[T]`; `b₁` is a **quadratic form** with alternating polarization `β`. Census
residues 0, 8, 48, 480, 4032 — S041's banked count, *from structure*.

**The collapse** `[T]`: the block-fold `π` sends the whole spine census onto the
monomials in **one step**; Frobenius is not a section.

**The kill form's plane** `[M]`: `rank β = 2` and `|rad β| = |𝒦_g|/4` at every
conductor — κ-independent — with

> ### `β(x, f) = b₀(f) + b₀(1)` — `SAFETY.md` §5's **ε certificate is the symplectic pairing against the one-step rotation**.

Partner `y = 1 + z^{g−1}` (universal), `rad β ∩ ⟨x⟩ = ⟨x²⟩`. S111's charge vectors
`1 + z^{g−2^{j+1}} + z^{g−2^j}` are elements of `𝒦_g` at the predicted depths, and
the ladder's `2(κ−2)` filtration jumps are S121's `κ−2` doublets.

> **`[X]` The Arf route is closed on this stratum.** `b₁` has a non-zero
> *quasilinear part* on `rad β` from `g = 16` up, so it is a **singular** form of
> type `(1,s)`: no Arf invariant, and the Gauss-sum/Milgram non-vanishing template
> does not apply. This answers `SAFETY.md` §2's banked open task in the negative,
> and is the second Arf-type program to come back degenerate after S068.

*Packet stratum only.*

## 10. THE CERTIFICATE IS ONE OBJECT — one fold, one transposition `[M]/[T]`

There are **no frequencies** here (§2): `R_h = 𝔽₂[z]/(z^h)` is local with a unique
filtration, **depth replaces frequency**, and there are exactly two operations —
`fold` (quotient by `z^{h/2}` = truncation = down an octave) and `× z^d`
(transposition). With both:

> ### **(ONE OCTAVE)** For every phase member there is a `d < h/2` with `fold(z^d·A)` having a **zero row** where `fold(z^d·t)` is 1.
> **4/4, 40/40, 656/656, 32/32** at `h = 8, 16, 32, 64` — **exactly one fold**, κ-independent.

- **The Farkas witness is a 1×1 or 2×2 minor**, never bigger, and it is a
  **coset-sum functional** over a 2-power subgroup. S089's *"safety ⟺ some gap
  minor has odd matching parity"* gains a **size bound**; S013's *"the exit
  invariant is quadratic"* gets its sharp reading — the quadratic **is** the 2×2
  minor.
- **The octave is the kernel** `[T]`: `z̄^{h/2} = 0` in `R_{h/2}`, so `d ≥ h/2`
  folds everything to zero. The range is exactly one octave.
- **The tritone identity** `[T, prior art ROUND664]`:
  `(1 + x^{h/4})² = 1 + x^{h/2} = ker(fold)`. With `i := x^{h/4}`, `1+i` is the
  ramified prime of `ℤ[i]`. Two tritones make an octave — exactly two twist classes.
- **The resonance law** `[M, 656/656]`: the untwisted probe fires ⟺ `v(e₁(S)) = h/2`
  ⟺ `S + h/2 = S` (§13).
- **The closed form** `[T]`:
  `[x̄^s] fold(z^d Ψ(e_u)) = Σ_{j⊆d}( ē₂[s−u−j] + ē₁[s−2u−j] ) + [(s−3u) mod g ⊑ d]`,
  `[x̄^s] fold(z^d t) = Σ_{j⊆d} t̄[s−j]` — two convolution sums and one submask
  test, **no search in it**. The `m` row-conditions carry only `m−1` (S111's
  dependency lemma).
- **`[X]` The echo does not recurse**: the folded system is *not* a smaller
  member's system (0/40), so (ONE OCTAVE) is **flat, not inductive** — which is why
  S144/S152 route their octave inductions through mono-parity lifts and the
  minority-parity count instead. **The second octave is strictly worse** (656 → 640).

## 11. THE CENSUS `[T]`

`e₃(S) = 0` in `𝔽₂[x]/(x^h−1)` **is** the phase condition (cheaper than the
`2h`-ring depth test). Splitting `S = 2A ∪ (1+2B)` and using Frobenius injectivity
gives **S152's parity pincer read mod 2**, which is a **generator**:

> `(E) e₃(A) + y·m_A·e₂(B) = 0` · `(O) e₂(A)·m_B + y·e₃(B) = 0`

`R₁₆` is a **chain ring**, so division is easy: `2¹⁶+2¹⁶` work instead of `2³²`,
and the 656 members come out in under a minute — verified six ways, including
`γ ∈ im(A) = 272/656`, `SAFETY.md` §1½'s banked full-census figure, reproduced to
the member. *(The S lane has had all 700 members since S035; what is new is the
explicit generator.)*

- `656 = 40 + 40` mono-parity `+ 576` **mixed**; the banked fold-depth spectrum
  `{1:16, 2:64, 4:576}` **is the parity split**, and its 576 is (MK)'s open domain.
- **Two targets, not one:** `A·b = γ+Q` is *darkness*; `A·d = Q` is §7's folded
  carry law. They coincide **only after one fold**, via the banked *"after one fold
  γ is gone"*. Unfolded they differ on 384 of 656.
- `v(e₁)` spectrum on the full census: `{2:256, 4:64, 8:96, 16:240}`.

## 12. THE SYZYGIES `[T]/[M]`

`Ψ` is additive, so `Ψ(e_u)+Ψ(e_v) = Ψ(x^u+x^v)` and

> ### `ker A = ker Ψ ∩ 𝔽₂^S` — the syzygies of `A` are the kernel vectors of `Ψ` supported on `S`.

**S035 owns the window**: `dim ker A ∈ [2,7]` with `1⃗` and `b^{(0)}` (**the parity
syzygy**, proved by the `d=0` digit lemma) always inside — reproduced 656/656.
Added here:

- **Every member has a colliding pair** `Ψ(e_u) = Ψ(e_v)` (592 with one, 64 with
  three): the column map is **never injective on `S`**.
- **The pair is always same-parity** — `(v−u)` always even, 240 at exactly `h/2`.
- It is a **third independent** syzygy on **256/656** — partial progress on S035's
  open item, *"the excess kernel dimensions (up to 5) remain the open syzygy census"*.

## 13. THE ISOMETRY GROUP — what it identifies, and why that is harmless `[T]/[M]`

**Darkness is invariant under the full isometry group** `ℤ/h ⋊ (ℤ/h)^×` `[M, 656/656]`.
The columns are equivariant; the target is not — that is S035's **turn anomaly** —
but the discrepancy is a **gauge term**:
`t(aS) + σ_a(t(S)) ∈ im A(aS)` and `t(S+r) + ρ_{3r}(t(S)) ∈ im A(S+r)`, every
member, every tested `a` and `r`.

> ### So `S` is dark ⟺ `aS + r` is dark, for every odd `a` — including the antipode — and every `r`.

The census has **16 orbits** under the full group and **20** under the sampler
group `ℤ/h ⋊ ⟨3⟩` (`⟨3⟩ = ker χ_{−2}` **exactly**, both being `{a ≡ 1,3 mod 8}`);
the antipode fixes 12 sampler-orbits and pairs 8, so the two counts differ by four
doublets. That difference is **chirality** — S059 `[T]` banks it: *"the tripling
flow is achiral and its orbits are chiral-paired"*, *"chirality is invisible mod 2"*.
The doublets live entirely on the half-turn-symmetric locus, and

> ### `S + h/2 = S` ⟺ `v(e₁(S)) = h/2` ⟺ the colliding pair sits at `h/2` — **one set, 240 members** — and the untwisted probe fires exactly on it.

Of those 240, 128 are chiral and 112 achiral; all 416 non-symmetric members are
achiral. **Two independent complete invariants** of the 16 orbits exist: the
(ONE OCTAVE) firing set, and `Δ` (§3) — and both satisfy `f(S) = f(−S)` on
656/656.

> ### **This blindness is correct, not a gap.** Darkness is constant on isometry orbits, so a certificate need not distinguish within one. **(ONE OCTAVE) has no known blind spot that matters.**

Structural reasons the antipode is invisible to everything here: every
isometry-invariant function is **even** and the antipode class is **odd**; `det`
mod 2 is permutation-invariant, so **no determinantal certificate can see it**;
valuations are automorphism-invariant, so the radial chart cannot
(`v(e₁,e₂,e₃) = (16,0,32)` on both halves of every doublet). The **angular** chart
does carry it — the bispectrum `Ŝ(j)Ŝ(k)\overline{Ŝ(j+k)}` is rotation- and
`⟨3⟩`-invariant and its imaginary part **negates exactly** under the antipode — but
only as a *relative sign*, which any unordered signature destroys.

**This is not the corpus's TIV.** `SAFETY.md` puts TIV's seat in the **sign word**
(*"the sign word = the spin word = TIV's seat"*) — the datum quantified over
(`dark ⟺ ∃b`), not a symmetry of the shadow. In this lane the sign word's freedom
is `b ↦ b + ker A` (§12); no identification of the O-lane TIV is established.

## 14. WHAT IS OPEN

> **(ONE OCTAVE, closed form)** For every phase member there are `s` and `d < h/2`
> with §10's (∗) `= 0` for all `u ∈ S` and (∗∗) `= 1`.

`m−1` independent conditions on `h/2` coordinates, tuned by the resonance law, over
**16 orbit representatives** (darkness and the firing set are both orbit-constant).
That is the whole of safety(3) on the measured habitat **with no search in it**.

Beyond it: the **non-packet stratum of (MK)** (the 576 mixed members); `SAFETY.md`
§7's folded carry law, of which (ONE OCTAVE) is the twisted closed-form refinement;
and the identification of the O-lane's sign-word gauge with the corpus's TIV.

## 15. FENCES (PART II)

- `h = 32` is the **full census (656)**; `h = 8, 16` full (4, 40); `h = 64` is the
  mass-62 family (32). §13's orbit counts, doublets and completeness are **`h = 32`
  statements**.
- §9 is the **packet stratum only**. §§10–13 are `[M]` except where marked `[T]`.
- **(ONE OCTAVE) is a conjecture.** Verified on 656 + 44 + 32 members; not proved.
- §13's completeness says the certificate separates the **orbits**. Clearing it
  stays **necessary, never sufficient** for safety.
- Bispectrum figures are numerical (float, rounded), not exact arithmetic.
- Nothing in Part II exhibits or excludes a dark member at any conductor.

## 16. THE RADIAL LAW OF THE KILL `[P]/[M]` *(O026)*

For a shadow `S` and sign word `b`, the **kill depth** is `kd(b) = v(e₃(U_b)) − h =
v_z(F(b))`, `F(b) = (e₃/2) \bmod 2`; since `F(b) = A·b + t` (§1½ of `SAFETY.md`), the
**escape depth** `d*(S) = \max_b kd(b) = \max\{d : t ∈ \mathrm{im}A + (z^d)\}` is exact
linear algebra (= S050's class depth). **Safety(3) ⟺ `d* < h` on every member.**
Harness `experiments/o026_radial_escape.py`.

- **Fold axes and the orthocentre (round note §362, `o026zzzzzzyc`) `[P]`+`[T]`:** diameters meet at the centre, the two axes fold onto one, and every altitude triple of the `32`-gon folds to a non-concurrent triple. The affine symmetry group is a `2`-group, so the Platonic rotation groups do not explain the symmetric, mirror, periodic, or orbit-pencil families. The prize is not proved.
- **Unlikely intersections (round note §392, `o026zzzzzy28`) `[P]`+`[T]`+`[C]`:** relations at a pole are the shifted-label curve meeting subgroups of the torus; two or more is an unlikely intersection, so by Bombieri–Masser–Zannier the structured poles form a finite set of bounded height. Accidents at a prime are vertical, supported where two resultant norms share the prime; that common part is almost always 1. The prize is not proved.
- **Phase dependence (round note §391, `o026zzzzzy27`) `[P]`+`[T]`+`[X]`:** the weighted swap count is exactly the character average of `∏(1 + cos φ_y)`, i.e. the dependence of the shifted labels' phases. The fold recursion discards the wing difference and is retracted. A bad pole needs linearly many independent relations at one scale. The prize is not proved.
- **Energy and square root (round note §390, `o026zzzzzy26`) `[P]`+`[T]`:** fibre² ≤ energy = diagonal × (1 + Σ_s m_s 2^{−2s}), exactly, at the fixed prime (Parseval). The prize budget is one bit above the square root of the diagonal, so a pole is safe once its weighted swap count is below 3.12, uniformly in swap length. The prize is not proved.
- **Northcott–Liouville (round note §389, `o026zzzzzy25`) `[P]`+`[T]`:** bad poles are shadows of small algebraic points: Northcott counts them, Liouville separates them mod `r`, and the budget `D·h` is fold-invariant. 4-swaps are sealed at `r` for `n ≤ 32`; heavy poles are characteristic-0 kernels; accidents of rank `k` cost `k − 1` resultants. The prize is not proved.
- **The swap gas (round note §388, `o026zzzzzy24`) `[P]`+`[T]`+`[C]`:** at a pole, swaps are a characteristic-0 cluster plus a Poisson ideal gas; the structure share falls from 7.41 (3-swaps) to 0.04 (5-swaps), but 4-swap clusters double per level. A Landau-type count bounds accidents per Galois orbit by `⌊B/log₂ r⌋`. The prize is not proved.
- **3-swap census at r (round note §387, `o026zzzzzy23`) `[T]`:** every 3-swap pole on `μ_256` computed exactly mod `r`; 0 accidents among 56 million swaps (the control prime shows the chance rate). For 3-swaps, `r` behaves exactly as characteristic 0 at every level. The prize is not proved.
- **Light cone and seal (round note §386, `o026zzzzzy22`) `[P]`+`[T]`:** over `F_r` the polygon lives on the hyperbola `uv = 1`; the group law is the light cone and the 3-swap pole is a Laguerre slope. A 3-swap coincidence at `r` is a light-cone area in the prime lattice; small areas cannot be divisible by `r`, so through level 128 `r` behaves exactly as characteristic 0. Only the last fold can leak. The prize is not proved.
- **3-swap poles are phases (round note §385, `o026zzzzzy21`) `[P]`+`[T]`+`[X]`:** `β = Δ*/Δ`; coincidences are real ratios `Δ'/Δ ∈ K⁺`; per-pole multiplicity ≤ 5 (the 50 was a rotation-class count); descent along the fold is exactly the `σ`-stable poles, and the remaining heavy poles have no symmetry. The prize is not proved.
- **Angular/radial split (round note §384, `o026zzzzzy20`) `[P]`+`[T]`+`[C]`:** the discrete log splits into the 2-adic torus (angular, dyadic rigidity) and the odd torus (radial, which the fold permutes). At chiral poles the radial part is exactly as discriminating as the full group; reflections are purely angular. The remaining lemma is radial anti-concentration. The prize is not proved.
- **Fibre recursion and chirality (round note §383, `o026zzzzzy19`) `[P]`+`[T]`+`[X]`+`[C]`:** fibres are Johnson-scheme codes whose distances are swaps. A recursion with partition gives `2^{118.7}` at the heaviest pole, and the bound is unconditional for ≥ 72% of poles. 3-swap multiplicities saturate at 50 and are Galois-equivariant. Only achiral (half-label) poles admit reflection collisions. The prize is not proved.
- **Descent and fibre form of (B′) (round note §382, `o026zzzzzy18`) `[P]`+`[T]`+`[X]`+`[C]`:** in characteristic 0, rich lines of split locators are folds (Bézout plus cubing). (B′) reduces exactly to a theta bound `Θ ≤ 2^{37.9}` on the swap lattice. At `r`, 3-swaps are ≤ 50 and the half-label fibre is `2^{115}`. The remaining step is an inverse Littlewood–Offord bound. The prize is not proved.
- **Lagrangian pathlines (round note §381, `o026zzzzzy17`) `[P]`+`[T]`:** treating the challenge as time, straight pathlines are flat classes and curved ones are births. A pathline carries at most `ε·n/t` colours, and power maps attain it. Bending the orbit pencil with any third pole kills it (502 → ≤ 2). The prize is not proved.
- **Lüroth hulls and swap census (round note §380, `o026zzzzzy16`) `[P]`+`[T]`:** a family costs its rung measured in its Lüroth hull `F(g)`, minus one, tight on every family. Collision energy is the swap census: excess only at reflection fixed points and short-swap roots. The prize is not proved.
- **Torus coherence at r (round note §379, `o026zzzzzy15`) `[P]`+`[T]`:** `r − 1` is fully smooth. Two-label cyclotomic ratio conditions generate all of `F_r^*` (no coherence), while the group law has index `2^{246.86}`. What remains of (B′) is energy at the Weil scale. The prize is not proved.
- **Heard-row pricing (round note §378, `o026zzzzzy14`) `[P]`+`[T]`:** every line splits into heard-row classes. A rich class needs `⌊a/M⌋ − 1` linear conditions in every fold hull, minimal rich classes are unique per core, and the conditions are pole-moment Hankel kernels (group law = poles `{0, ∞}`). The prize is not proved.
- **Restricted flatness (round note §377, `o026zzzzzy13`) `[T]`+`[X]`+`[C]`:** §376's scroll conjecture fails as stated. A curved line can carry 56 colours at `n = 16` because its restriction to a fold flat is flat. The orbit attack is rigid, and unstructured excess is local. Conjecture: every non-local colour lies on a flat restriction to a cheap flat. The prize is not proved.
- **Kronecker flatness (round note §376, `o026zzzzzy12`) `[P]`+`[T]`+`[C]`:** the tensor criterion is a Hankel pencil. Witnesses are split locators on its Kronecker scroll, inside a flat `Π` of codimension `ρ − D`. Random lines are curved, the orbit pencil is flat (`D = 1`), and the group law is one linear condition on locators. Conjecture: curvature never helps. The prize is not proved.
- **Pivot root budget (round note §375, `o026zzzzzy11`) `[P]`+`[T]`:** two-fibre neighbours lie in the kernel of a 3-column fold matrix. At rank one the kept points are roots of one polynomial of degree `< M`, a total shortfall of at most `M − 1` that is sharp at `n = 64`. One pivot carries at most `2^{58.35}` colours. The prize is not proved.
- **Exact folded pole code (round note §374, `o026zzzzzy10`) `[P]`+`[T]`:** the merged pole orders and infinity cutoff determine an exact smaller RS code for a fixed-core, complete-fibre chart, preserving noncorrelation. The prize is not proved.
- **Anchored four-fibre count (round note §373, `o026zzzzzy09`) `[P]`+`[T]`:** auxiliary colours give a support family above budget with no short swaps through size fifteen. Interpolation through one common `k−M` core bounds the four-fibre family by 2,752 challenges. The prize is not proved.
- **Fourier defect and deletion stars (round note §372, `o026zzzzzy08`) `[P]`+`[T]`:** selection commutators measure distance to full fibres. Short swaps align interpolants, and at the three-block boundary active two-fibre deletions around a witness form stars. The prize is not proved.
- **Galois and rotation half-orbits (round note §371, `o026zzzzzy07`) `[P]`+`[T]`:** the branch swap pairs product classes, and a complete half-orbit on an even-order pole line forces one antipodally closed domain half. The prize is not proved.
- **Folded locator matrix (round note §370, `o026zzzzzy06`) `[P]`+`[T]`:** the interpolation boundary has dimension `a`. The matrix of locator multiplication gives exact fibre ranks and extracts complete fibres as its common scalar factor, with selected evaluation directions retained for partial fibres. The prize is not proved.
- **Non-origin pole swaps (round note §369, `o026zzzzzy05`) `[P]`+`[T]`:** a record-changing short swap pins one starting point by rescaling the pole coordinates. At 256 labels, all swaps through size eleven fit within 1/1500 of the prize budget in this chart. The prize is not proved.
- **Weighted reflection specialization (round note §368, `o026zzzzzy04`) `[P]`+`[T]`:** removing full pairs bounds the pole collisions of singleton comparisons, and weighting the components gives the fixed-product ratio budget for more than 95% of pole pairs for each nonsquare reflection parameter. The prize is not proved.
- **Reflection swap components (round note §367, `o026zzzzzy03`) `[P]`+`[T]`:** augmenting strict rows by `Y` preserves their obstructions. At fixed product and raw pole ratio every two-root swap uses the same reflection and the components are indexed by singleton records. The prize is not proved.
- **Affine locator quotient (round note §361, `o026zzzzzy02`) `[P]`+`[T]`:** clearing the denominator puts the pole and leading-coefficient tests in one quotient. Two generic poles preserve collinearity, and the common core bounds a split locator line by 63 at `L=256,T=131`. The prize is not proved.
- **Parity-resolved chord Euler product (round note §359, `o026zzzzzy01`) `[P]`+`[T]`:** parity retains the challenge normalization across fixed orientations. A two-chord fourth-moment bound excludes new coincidences of products up to sign through four moving factors. The prize is not proved.
- **Line arrangement for moving chords (round note §358, `o026zzzzzy00`) `[P]`+`[T]`:** each selection gives a line with reciprocal-product slope and sum-over-product intercept. The lines remain distinct at the prize prime through 32 moves. The prize is not proved.
- **Cyclotomic slope of one occupancy exchange (round note §357, `o026zzzzzzxz`) `[P]`+`[T]`:** phase-corrected Galois relabeling preserves signed record weights. At level 256, 33 slope models suffice up to inversion, and slope five has an exact local transfer. The prize is not proved.
- **Nine-state signed record transfer (round note §356, `o026zzzzzzxy`) `[P]`+`[T]`:** for the multiplier `1+ζ+ζ⁻¹`, pairing coefficients from opposite ends yields exact weighted counts across the dyadic tower. Sparse equality transfers at the prize prime. The prize is not proved.
- **Half-size signed mirror record (round note §355, `o026zzzzzzxx`) `[P]`+`[T]`:** reflection determines the odd half from the even half, and real multiplication acts there by `BA−C bar(A)`. At the split prime the relative norm merges both signs. The prize is not proved.
- **Two mirror replacements (round note §354, `o026zzzzzzxw`) `[P]`+`[T]`:** a competing pair collides for at most one fixed sum. At the prize prime more than 98.75% of fixed orientations in the fixture separate all 684 options. The prize is not proved.
- **One mirror replacement (round note §353, `o026zzzzzzxv`) `[P]`+`[T]`:** the challenge is a fractional linear function of the replacement dipole. It is injective with a nonzero fixed mirror sum and constant with none. Two moving pairs give a product-fibre equation. The prize is not proved.
- **Real-subfield norm for mirror sheets (round note §352, `o026zzzzzzxu`) `[P]`+`[T]`:** a common cyclotomic factor puts the signed mirror sums in the real subfield. At the prize prime this excludes additional collisions within a pinned skeleton with fixed antipodal choices. The prize is not proved.
- **Polyphase reduction (round note §366, `o026zzzzzzyg`) `[P]`+`[T]`:** after normalising on the defect, any line is dominated per defect by a rank-1 label line, so polyphase rank above 1 never helps; (G) is reduced to the spread-support part. The prize is not proved.
- **The mechanism (round note §365, `THE_MECHANISM_20261204.md`, `o026zzzzzzyf`) `[P]`+`[T]`:** pricing holds for every pole configuration (confluent Vandermonde); the answer point is the optimum of the block economy, the attack at `3M − 1` is proved, and safety at `a* = 3M_c` (12288 at BLS12-381) holds modulo geometric completeness (G) and incoherence (I). The prize is not proved.
- **Residue coherence (round note §364, `o026zzzzzzye`) `[P]`+`[T]`+`[D]`:** a condition costs log₂ of the smallest torus coset holding its values; the group law is the one coherent condition, and degenerate configurations collapse onto it. The prime enters through the subgroup lattice of its torus (Fermat: all tower; Mersenne: circle group; BLS12-381: 2-adicity 32, odd part ≈ `2^{223}`). The prize is not proved.
- **Butterfly accidents (round note §363, `o026zzzzzzyd`) `[T]`+`[M]`:** the prime keeps the geometric sign and loses the Galois sign one bit per fold; at level 256, one butterfly beyond the norm's reach, lost-sign accidents occur at chance rate `1/p`, as at level 128. The prize is not proved.
- **Group-law economy (round note §361, `o026zzzzzzyb`) `[P]`+`[T]`+`[D]`:** the cheap block is the domain's group law (product on `μ_n`, sum on additive subspaces); rung = `M·(blocks) − 1`, priced by base and challenge fields. It reproduces 12287 (BLS12-381) and 8703 (koalaIRS12) and predicts 49151 for the binary profile. The prize is not proved.
- **Pole energy (round note §360, `o026zzzzzzya`) `[P]`+`[M]`+`[C]`:** the counting step splits into exact dihedral families (largest above 12287 is `2^{123.1}`, 3.73 bits under budget) and a generic part where pole values never collide (`E = #U` at `L ≤ 64`). Conjecture B in energy form would give safety for orbit-type lines at 12288. The prize is not proved.
- **Pole-aware heard rows (round note §351, `o026zzzzzzxt`) `[P]`+`[T]`:** for orbit-type lines (simple poles, low polynomial parts, core reduction) every family bad at rung `a` pays `⌈(a+1)/M⌉ − 3` field-valued conditions, so §349's three blocks are all that is free in this class. The prize is not proved.
- **Three blocks (round note §350, `o026zzzzzzxs`) `[D]`+`[T]`+`[C]`:** the rung is `M·b − 1`, with blocks priced as core and pole free, product `log₂ L` bits and coefficients `log₂|F|` bits. At the label horizon no construction buys a fourth block; the conjectured answer point is `a* = 12288`. The prize is not proved.
- **Orbit pencil (round note §349, `o026zzzzzzxr`) `[P]`+`[T]`:** a line with a free pole `α` off the tower, `f_2 = −R/(z−α)`, attacks rung `3M − 1` with one product condition. At BLS12-381 (`M = 4096`) rung 12287 is attacked, so the answer point 8193 is retracted `[X]` and `δ* ≤ 0.488282`. The prize is not proved.
- **Galois averaging (round note §348, `o026zzzzzzxp`) `[P]`+`[T]`:** for any power-map-invariant family, every prime above `r` sees the same accidents, bounded by the orbit norms. This gives exactness up to level 128, at most one accident per orbit at 256 and a `1.33 %` density above. Births need the norms themselves. The prize is not proved.
- **Cubic line capacity (round note §347, `o026zzzzzzxo`) `[P]`+`[T]`:** near-CA sets through a core lie on a line of cubic locators. At level 128 the prize prime adds no collinearity (`108^{32} < r`), and the census gives at most three, so layer-one doubles give mean completions `≤ 1.129`, inside the `1.560` of (H2). The prize is not proved.
- **Unbalanced tensor pencils (round note §346, `o026zzzzzzxn`) `[P]`+`[T]`:** one extra exceptional deletion gives an explicit locator pencil. The prize-prime mixed/even involution bound recovers two constant and one reflection deletion from the same core. The prize is not proved.
- **Coupled phase tensor (round note §345, `o026zzzzzzxm`) `[P]`+`[T]`:** the selector sees the coarse and checkerboard components of a joint phase field. The checkerboard energy bounds bias that can be invisible to the marginals. The prize is not proved.
- **Excluded-phase interaction (round note §344, `o026zzzzzzxl`) `[P]`+`[T]`:** single-filter contributions cancel from the record bias. Forcing bounds either the joint exclusion bias or the number of retained phases. The prize is not proved.
- **Fold selector correlation (round note §343, `o026zzzzzzxk`) `[P]`+`[T]`:** selector bias is the sum of detail correlations. The two phase filters can enforce complementary dyadic balances and give an exactly uniform record. The prize is not proved.
- **Fold-time energy tensor (round note §342, `o026zzzzzzxj`) `[P]`+`[T]`:** the coarse tensor and the positive detail tensor add to the fine tensor. Antiperiodic Green functions bound the accumulated fold detail. The prize is not proved.
- **Torsion fibre pole budget (round note §341, `o026zzzzzzxi`) `[P]`+`[T]`:** endpoint orders bound the rotation-collision square sum. Full torsion fibres with endpoint orders summing above the degree force a power map up to output coordinates. The prize is not proved.
- **CA puncture cover (round note §340, `o026zzzzzzxh`) `[P]`+`[T]`:** one joint agreement set containing all joint witnesses gives an exact union of punctured CA sets for MCA. Detached slopes have binomial multiplicity. The prize is not proved.
- **Final phase norm (round note §339, `o026zzzzzxg`) `[P]`+`[T]`:** the final quadratic norm gives a signed interference loss. Two rational inequalities reduce the scalar remainder to 34,152 triples, which all pass. The prize is not proved.
- **Subfield trace inequalities (round note §338, `o026zzzzzxf`) `[P]`+`[T]`:** retained autocorrelations tighten the cyclotomic norm bound at every dyadic level. Only 99,156 normalized triples still need scalar checks, which all pass. The prize is not proved.
- **Cross-ratio closure and dyadic chords (round note §337, `o026zzzzzxe`) `[P]`+`[T]`:** projective closure is the ratio of two chord products. Dyadic distances give the exact ramified valuation off the tied distance matrices and rule out 25,047 above-energy configurations. The prize is not proved.
- **Cyclotomic norm cut (round note §336, `o026zzzzzxd`) `[P]`+`[T]`:** trace energy and ramification rule out modular collinearity for all but 333,684 of 128,024,001 normalized mixed triples. Exact checks eliminate the remainder at the prize prime. The prize is not proved.
- **Least biharmonic action (round note §335, `o026zzzzzxc`) `[P]`+`[T]`:** two observed reflection values determine the minimum-energy Green response and a bound on the remaining selected peak. The signed cross term matters. The prize is not proved.
- **Defect charge under forcing (round note §334, `o026zzzzzxb`) `[P]`+`[T]`:** odd relative phase coefficients bound the selector's multiplicity on the defect sumset even after forced labels filter the rotations. The prize is not proved.
- **Biharmonic reflection profile (round note §333, `o026zzzzzxa`) `[P]`+`[T]`:** the fine profile is bilinear in the two symmetry defects. A cyclic quartic Green function gives exact bounds from the coset mean or a profile value. The prize is not proved.
- **Balanced deletion recovery (round note §332, `o026zzzzzz`) `[P]`+`[T]`:** equal numbers of constant and reflection deletions recover both evaluation supports. Six of each pay only the ordinary-charge deficit. The new mixed range fits under the reference allowance with the completed reflection tree. The prize is not proved.
- **Two-reflection correlation plane (round note §331, `o026zzzzzy`) `[P]`+`[T]`:** Bessel bounds the two centered empty-pair counts in an autocorrelation ellipse. Four occupancy cells and a residue coefficient retain the exact binary constraints and product record. The prize is not proved.
- **Reflection forest overlap (round note §330, `o026zzzzzx`) `[P]`+`[T]`:** translation orders give alternating cycles at five scales. The shared charge permits 22 or 19 exceptions at 26 empty pairs, with the covered classes below `11.199931·C_1`. The prize is not proved.
- **Joint support and twist images (round note §329, `o026zzzzzw`) `[P]`+`[T]`:** Boolean coefficients preserve compatibility of the support and twist. The product tag has a reciprocal complement symmetry. The prize is not proved.
- **Singleton selection with forced labels (round note §328, `o026zzzzzv`) `[P]`+`[T]`:** singleton labels determine the product-law reflection. Integer coefficients count supports with arbitrary forced labels, and Boolean coefficients count their distinct sums in each fiber. The prize is not proved.
- **Product record rotation (round note §327, `o026zzzzzu`) `[P]`+`[T]`:** rotating one label class transports the selected empty-pair profile to a fixed reflection on invariant families. The pure pinned product pencil has exact mean weight `977262/3175`. The prize is not proved.
- **Opposite-reflection overlap (round note §326, `o026zzzzzt`) `[P]`+`[T]`:** four-cycles give the common-charge histogram and allow more exceptions outside the middle empty-pair range. The covered states and the 14/14 class together give fewer than `11.199525·C_1` labels. The prize is not proved.
- **Joint ordinary charge (round note §325, `o026zzzzzs`) `[P]`+`[T]`:** track the pinned mate and charge through ordinary cores even with one exceptional deletion. The zero-or-one class and the 14/14 compressed class together give fewer than `11.176913·C_1` labels. The prize is not proved.
- **Pinned pair and Johnson positivity (round note §324, `o026zzzzzr`) `[P]`+`[T]`:** the pin and the evaluation-family distance improve the 14/14 label bound to `0.025439·C_1`. Either cutoff can be lowered to 13 while the covered classes fit the reference allowance. The prize is not proved.
- **Fixed-size orbit count (round note §323, `o026zzzzzq`) `[P]`+`[T]`:** count only admissible orbit occupancies and retain the sum and product jointly. Supports with at least 14 exceptional deletions of either type give fewer than `0.054833·C_1` distinct labels. The prize is not proved.
- **Forced evaluation points (round note §322, `o026zzzzzp`) `[P]`+`[T]`:** different same-type representations need at least 60 even labels in their union. Packing those sets and counting occupancy states compatible with their forced labels bounds supports with at least 21 exceptional deletions of either type by `0.891202·C_1` distinct labels. The prize is not proved.
- **Mixed deletion overlap (round note §321, `o026zzzzzo`) `[P]`+`[T]`:** four core moments recover the constant deletion, the reflection deletion, and the odd record. The weight with multiplicity `c(U)i(U)` is below `293.346557·C_1` over every split field. The prize is not proved.
- **Mixed record involutions (round note §320, `o026zzzzzn`) `[P]`+`[T]`:** a non-reflection involution has at most two even-to-odd pairs at the prize prime. All-ordinary supports fit below `11.135425·C_1`. Thirty constant or reflection deletions force a single short evaluation representation and label compression. The prize is not proved.
- **Product-fibre uniqueness (round note §319, `o026zzzzzm`) `[P]`+`[T]`:** fixed-product swaps span the interior locator coefficients. Two different records holding on 65% of their slices force extreme moments and the compressed odd-record label bound. The prize is not proved.
- **Involution tails (round note §318, `o026zzzzzl`) `[P]`+`[T]`:** the two-pair determination bounds free involution pairs without a prime census. The odd-record weight is at most `11.017941·C_1` for every one-odd capture size in the absence of small even captures. In a small even-capture pencil many witnesses share challenge labels. The prize is not proved.
- **Capture propagation (round note §317, `o026zzzzzk`) `[P]`+`[T]`:** exact deletion charges and a Vandermonde bound on new mixed collisions put the odd-record weight below `11.2·C_1` for smallest one-odd captures with `0–3` or at least 33 even labels, provided there is no small even capture. The prize is not proved.
- **Genus and Bézout (round note §316, `o026zzzzzj`) `[P]`+`[T]`:** a birational plane quartic allows at most three pointed completions. The conic double covers would give separate quadric cones through a degree-five space curve, so Bézout bounds their share by `1/72`. With cubic record capacity this bounds the varying odd-record layer by `10.981758·C_1` for pencils without the specified small captures. The prize is not proved.
- **Odd record (round note §315, `o026zzzzzi`) `[P]`+`[T]`:** the completion and the odd record are the two roots of one quadratic, so their disjoint cosets allow at most one choice per base for a pencil without small captures. The fixed-record weighted bound is `7.623559·C_1`; the varying-record bound is `12.258205·C_1`. The prize is not proved.
- **Reflection weights (round note §314, `o026zzzzzh`) `[P]`+`[T]`:** piercing at a common record can select only maximum-weight parts, so the population mean cannot bound the mean of all pierced families. Counting ordered empty reflection pairs before peeling gives a fixed-reflection bound of `11.748690·C_1` in the absence of small captures. The prize is not proved.
- **Fold charge (round note §313; `o026zzzzzg`) `[P]`+`[T]`:** a double base forces the pencil into the span of `m+1` evaluations, and Delsarte's bound on those sets gives at most `1.574` completions per base against `1.560`. The fold carries each challenge down unchanged, and on law lines every challenge is inherited while births equal the forced incidences. The prize is not proved.
- **Heard rows (round note §312; `o026zzzzzf`) `[P]`+`[T]`:** a structured family `Q(x) f(x^M)` hears only the window rows in the classes its filtered word reaches. One row makes every pattern bad, two make none unless the coarse word is matched again. At `a = M + 1` a line takes the one-hole layer from its own hole only. The prize is not proved.
- **Depth at most 2 (round note §311; `o026zzzzze`) `[P]`+`[T]`:** a tangent whose constant term has depth at most `2` misses every shell of depth `2` and deeper. Any root on the circle has depth `1`. The prize is not proved.
- **Odd shell (round note §310; `o026zzzzzd`) `[P]`+`[T]`:** on a smooth circle the depth of `ζ^a` is `2^{v_2(a)}`. A tangent whose next digit has depth `1` misses every point. The model tangent `x^2 + 1` meets the circle at the two primitive fourth roots. The prize is not proved.
- **One peel, one quadratic (round note §309; `o026zzzzzc`) `[P]`+`[T]`:** the two jets of a locked register give one quadratic in the peeled root. A nonzero quadratic has at most two roots. Proportional jets are the star: every peel shares one slope. The prize is not proved.
- **Sideband lock (round note §308; `o026zzzzzb`) `[P]`+`[T]`:** a slow envelope times one dipole radiates into two residue classes, and the hole copies one coarse transform onto both, with multiplier `−c`. For the hole at `1` the four-term kernel cancels every complete pair. On `μ_{64}` the window keeps two taps, and a pure coarse tone advances by its label. The prize is not proved.
- **Star of a grating (round note §307; `o026zzzzza`) `[P]`+`[T]`:** replacing the partner of a grating by one foreign label is a pencil through the grating and its even pullback, so the star inherits that slope whenever the pullback lies on it. On the eight carrier envelopes this happens once, ten masks at one old slope. Every envelope still has slopes the gratings do not use. The prize is not proved.
- **Octave of a break (round note §306; `o026zzzzz`) `[P]`+`[T]`:** a one-hole mask on `μ_{64}` has energies `E_0 = E_1 = 1`. The next octave prices each broken antipodal pair at `16`, and the partner bin at `1` or `9`. The energy equals `1` exactly on the `21` gratings. On the eight carrier envelopes the further certificates carry a positive quantum at that octave. The prize is not proved.
- **Two waves (round note §305; `o026zzzzy`) `[P]`+`[T]`:** the partner and two intact pairs give the Dirichlet kernel of length `8`, and that locator induces one wave on the quotient syndrome band. Every other one-hole `5`-subset on this carrier induces two waves, and the generic second wave omits the order-`2` character. The prize is not proved.
- **One-hole minor (round note §304; `o026zzzzx`) `[P]`+`[T]`+`[X]`:** the window conditions on locators of a coset union minus one point are a matrix pencil in the line parameter. A non-zero maximal minor has degree at most the dimension of that locator space, so a non-singular hole contributes at most that many parameters. From block size `64` upward at the prize, the union of these holes lies under the room above the clique binomial. A carrier is a singular pencil and has further supports past the coarse pairs. The prize is not proved.
- **Five witness orbits (round note §303; `o026zzzzw`) `[P]`+`[T]`:** three eighth roots sum into the group exactly as one element plus an antipodal pair, and the other thirty-two sums form four scaled copies of `μ_8`. The coordinate line meets those secants at the reciprocals, five orbits, each of trace zero. The prime `17` is the only split prime that collides them. The prize is not proved.
- **Logarithm of a shell (round note §302; `o026zzzzv`) `[P]`+`[T]`:** the elements of order exactly `2^m` multiply to `1 + X^{2^{m−1}}`, and the formal logarithm of that binomial is the octave comb with amplitudes `1/k` and no constant term. At the BLS12-381 scalar the allowance `log₂ r − 128` lies in `[126, 127)`, while the reciprocal of the rate-`1/2` deficit `8193/2^{20}` lies in `(127, 128)`. The prize is not proved.
- **Shells as gratings (round note §301; `o026zzzzu`) `[P]`+`[T]`:** the elements of order exactly `2^m` on a circle of order `2^v` form one coset. Waves off the octave comb cancel around it, and the teeth that fit carry signs `(−1)^t`. A Reed–Solomon word sums over the shell as the alternating sum of those octave coefficients. At rate `1/2` the generator count is the constant term times the size of the shell. The prize is not proved.
- **Hemisphere phase (round note §300; `o026zzzzt`) `[P]`+`[T]`:** a Reed–Solomon word of dimension `k` on the smooth domain is an arbitrary function on any coset of size `k`, reproduced by the Dirichlet kernel `(1/k) Σ_{s<k} (β/α)^s`. Passage to a second coset multiplies the monomial `X^r` by `(η/ζ)^r`, so the determinant is `(η/ζ)^{k(k−1)/2}`. At rate `1/2` and order at least `8` the phase is `−i`. The prize is not proved.
- **One window for the tower (round note §299; `o026zzzzs`) `[P]`+`[T]`:** the antipodal fold spends one copy of `ω(ρ)` on every scale. The agreement splits into broken layers `Σ 2^i s_i` and a final union of cosets of the subgroup of order `2^t`. If it starts at most at `√ρ` and the folded count stays at least at the rate, the broken mass is at most `ω(ρ) n`. An agreement farther than that window from every dyadic coset union is dismissed. The prize is not proved.
- **Odd-flag determinant (round note §298; `o026zzzzr`) `[P]`+`[T]`:** the half-turn cuts the partial flag of the odd frequencies. On that flag the half-arc is diagonal in the character frame, the product of the odd entries is `2^{N−2}`, and the product inside the rate-`1/2` window is `2^{N/2−1}`. The Gaussian integral of this precision is `(2π)^{N/4} · 2^{1−N/2}`. The algebraic cotangents of the complementary angles are reciprocals, and their product is `1`. The prize is not proved.
- **Gibbs defect (round note §297; `o026zzzzq`) `[P]`+`[T]`:** the tail energy of an arc of length `M` on a circle of even order `N` is `NM/2 − ⌊M²/2⌋`. Arc length is geodesic, so the Riemannian Hessian along the endpoint is the second difference: `0` at even length and `−2` at odd length, the Dirichlet kernel of the discarded band after the pair identity. The half-arc is a degenerate critical point and `N²/8` is constant on three consecutive lengths. For even length the Nyquist coefficient vanishes, and the rate-`1/2` projection has symmetric part `(word + mean)/2`. A half-arc has real part `3/4` on its support and `1/4` off it. The conjugate defect at an endpoint is at least `1/4` and unbounded, and the first symmetric harmonic exceeds `1`. The prize is not proved.
- **Folded sextics (round note §296; `o026zzzzp`) `[P]`+`[T]`:** rotation by `ζ` grades the ideal of the sixteen transversal spans, and the five sextics are one line in each of the weights `0, 1, 5, 6, 7`. Inversion `x ↦ x^{−1}` pairs those weights. The fold writes the weights `0` and `6` as the two Cramer relations of the sign condition `a_k^2 = b_k^2`. The weights `1, 5, 7` are three further lines. The prize is not proved.
- **Transversal sextics (round note §295; `o026zzzzo`) `[P]`+`[T]`:** on `μ_8` at codimension `6` and weight `4` the only spread supports are the sixteen full transversals. Their spans lie on five integer sextics and on no form of lower degree. A line on which a sextic does not vanish identically meets the union in at most six projective points. Two explicit lines meet it five times, four of those affine. A line inside a span is bad at every parameter. The prize is not proved.
- **Geodesic equation (round note §294; `o026zzzzn`) `[P]`+`[T]`:** on the circle in arc length the Christoffel symbol vanishes and the geodesic equation is a zero second difference, so the solutions are arcs, whose Hankel rank equals their length. On the Poincaré disk the radial Christoffel symbol is `2ρ/(1−ρ²)`, the unit-speed ray is `tanh(t/2)`, and the time-2 map of that ray is the fold `T(p) = p²/(p²−2p+2)`. The curvature is `−1`, and the Jacobi field `sinh` does not return to zero. The prize is not proved.
- **Fourier rules (round note §293; `o026zzzzm`) `[P]`+`[T]`:** the forward difference has Fourier transform `(1 − γ^m)` times the transform of the word. An arc of length `L` clears to two endpoints, and the syndrome itself keeps Hankel rank `L`. A half-arc is the discrete sinc, zero at even frequencies and largest at the lowest odd frequency. The quadratic Gauss sum on `μ_{2^n}` equals `(1 + i^a) 2^{n/2}` for even `n`: the curvature cannot divide by `2`, so the sum peels two layers at a time. The prize is not proved.
- **Line census on `μ_8` (round note §292; `o026zzzzl`) `[P]`+`[T]`:** the first Hankel minor of a syndrome line has degree at most `2`, and the sum of two distinct geometric sequences is not geometric, so a line has at most two weight-`1` bad parameters. At weight `2` the correlated lines are exactly the `28` pairs. Over `F_17` every line obeys the weight-`1` cap; off the pairs, weight `2` has at most `7` bad parameters; at weight `3`, the first spread weight, a non-correlated line is bad at every parameter. Over `F_41` one line is bad at all `42` parameters, `22` of them only by spread supports. The prize is not proved.
- **Fibonacci billiard (round note §291; `o026zzzzk`) `[P]`+`[T]`:** unfolding a square billiard makes the path a straight line. The line through `(F_{n+1}, F_n)` meets no earlier lattice point, and Cassini's minor is `(−1)^n` at every step. The series `z/(1 − z − z^2)` poles inside the unit disk, so it diverges on the circle. Doubling `π/5` cycles through four angles and never meets a pole of the tangent. `μ_{2^{20}}` has no element of order `5`. Modulo `2` the Fibonacci matrix has order `3`. The prize is not proved.
- **Rung jump (round note §290; `o026zzzzj`) `[P]`+`[T]`:** the hole in a clique is the terminated geometric series `(1 − z^M)/(1 − z)`. The remainder after `M` terms is a second copy of `1/(1 − z)` with the same pole, so the tail does not tend to zero. Off-multiple power sums jump from `0` to one root of unity, and the first Hankel minor that sees degree `M` is the unit `−α^{2M−2}`. Rung `8192` is `63` cliques of `μ_{8192}`; rung `8193` is the same cliques with one hole. The agreement binomial changes by `516096/532481`. The prize is not proved.
- **Pole continuation (round note §289; `o026zzzzi`) `[P]`+`[T]`:** the pole of the chord from `1` to `e^{iφ}` is `1 + i tan(φ/2)` on the tangent line, and the unfolded angle continues it as `1 + tanh(w/2)`, with simple poles of residue `2` at the antipodes. The fold acts by the rational map `T(p) = p²/(p² − 2p + 2)`, which on the tangent line is the double-angle formula. Three exponentials span a plane of transversals in every codimension, `(q − 1)²` lines off the vertices; three chords of one ratio arise only for order `3`. Those lines are syndromes of one 3-point support. The prize is not proved.
- **Pole tree (round note §288; `o026zzzzh`) `[P]`+`[T]`:** the poles of two adjacent equal chords have midpoint equal to the shared vertex, and the pole of the doubled chord lies on that ray, at infinity exactly when the doubled chord is a diameter. In the moment space the signed sums of the same path are collinear in every codimension: two chords of the parent ratio and one chord of the squared ratio. From codimension `6` the Vandermonde length forbids a third chord of one ratio, unless the ratio has order `3`. The equilateral line exists in every codimension and does not lie on `μ_{2^n}`. Over `F_{17}` the `μ_8` maxima are `4, 3, 2` at codimensions `4, 5, 6` off the antipode, and `4, 4, 2` on it. The prize codimension `2^{19}` therefore caps every ring at two chords. The prize is not proved.
- **Classical margin (round note §287; `o026zzzzg`) `[P]`+`[T]`:** the product of the chords `2|sin(π j/n)|` equals `n`, the Abel sum of `−Σ e^{2π i k x}/k`. Stirling's bounds `√(2π n)(n/e)^n` have the powers of `e` cancel in `C(128, 63)`, leaving one factor `√(2π)`. With `8/3 < π < 4` the BLS12-381 allowance lies strictly between `4` and `8` times that binomial, and `3^{82}·2^{128}` lies over the scalar. The open room above the clique layer is between `2` and `3` bits. The prize is not proved.
- **Half-factorial (round note §286; `o026zzzzf`) `[P]`+`[T]`:** `(-1/2)! = √π`. Wallis turns that constant into `4^n/√(π(n+1/2)) < C(2n, n) < 4^n/√(π n)`. The quarter disk gives `8/3 < π < 4`, already enough to place `C(130, 65)·2^{128}` under the BLS12-381 scalar and `C(131, 65)·2^{128}` over it. The pure power `2^{258}` lies over the scalar, so the half-factorial is the whole margin. The heavy bath and the bad-challenge maximum stay open. The prize is not proved.
- **Unfolded circle (round note §285; `o026zzzze`) `[P]`+`[T]`:** develop the circle to a segment and fold by the half-turn. The rate meets the diagonal at `ρ`, the independent parabola at `√ρ`, and the section line at `(1+ρ)/2`; the opening at the parabola is the window `ω(ρ)`. The antipodal chords sweep a scroll cut out by quadrics, so a line off the scroll meets at most two of them. That scroll contains a straight copy of the child circle only in codimensions `4` and `5`. From codimension `6` on, including the prize codimension `2^{19}`, the only lines on the scroll are the ruling chords. The other rings, and the branch `σ ≤ ω(ρ)`, stay open. The prize is not proved.
- **One window (round note §284; `o026zzzzd`) `[P]`+`[T]`:** the child agreement on a paired domain is `α − σ`, and the square `α²` is the independent mean. Section 283(a) is retracted on the pair-free endpoint, which is `max(2α − 1, 0)`. The quantity `ω(ρ) = √ρ − ρ` is the Johnson-to-capacity gap, the defect that drops a Johnson agreement to the rate, and the mean defect of an independent error set at that agreement. No nonnegative defect carries an agreement of at most `√ρ` into the Cauchy–Schwarz region. The shortened gap `tD − G` is positive from the dimension up to the Johnson threshold and nowhere smaller. A block fraction `θ` would move the distance along `δ(θ, ρ)` from `1 − √ρ` to `1 − ρ`; no such fraction is proved. The budgeted reach is a function of `(n, k, B)`: `13` at the prize parameters, `1` at `(40, 10, 2^{10})`, and the whole way to the dimension at `(32, 16, 2^{40})`. The prize is not proved.
- **Johnson square (round note §283; `o026zzzzc`) `[P]`+`[T]`:** a pair-free error set folds by squaring its agreement fraction. The Johnson agreement `√ρ` squares to the rate, so one generic fold of the Johnson radius is capacity, at every menu rate. At length `2^{20}` and dimension `2^{19}` the list is bounded through `307134` errors and this budget stops before `307135`. The open interval from Johnson to the prize radius has no generic-fold certificate. The prize is not proved.
- **Mirror fold (round note §282; `o026zzzzb`) `[P]`+`[T]`:** the antipode is the deck transformation of the fold. A step of `1` meets its mirror in at most `s − 1` points unless `Y` is symmetric, in which case the target is an antipodal set plus one point and the equation pulls back to half the conductor. In every case the even part is a graph `w^{M/2} − H(w)` of degree at most `⌊s/2⌋`. At smaller shift `127` that half-size budget is `8066` against `8064`. Over `F_{97}` every degree-`3` graph on `μ_{32}` has empty overlap, and the auxiliary factor has no root in the field. Step `1` at shifts `127` and `128`, every larger step at shifts `s' ≥ 65`, and the spread side stay open. The prize is not proved.
- **Euler tail (round note §281; `o026zzzz`) `[P]`+`[T]`:** `Y^q − 1` is the product of one local factor `Y − η` for each fibre value. A step of `1` divides the target out of that product and leaves a tail of degree `q s − M + 1`. The constant term of `Y` is the second beta, so the extra root is not `0`, and the two large terms of the abc sum share a factor of degree at most `1`. The radical budget is `U(s) = s(2q + 2) − 2M + 4`. At `q = 128` and `M = 8192` this budget loses for every smaller shift `s ≤ 126`, with equality `16128` at `s = 126`, and the BLS12-381 characteristic exceeds the degree `16129`. The new pairs are larger shifts `66` through `127`. Over `F_17`, outside the budget, sixteen sources on `μ_16` have no second beta. Over `F_257`, inside the budget, `(128, 32)` has no source at shifts `8`, `9`, `10`. Step `1` at shifts `127` and `128`, every larger step at shifts `s' ≥ 65`, and the spread side stay open. The prize is not proved.
- **Step-1 boundary (round note §280; `o026zzzy`) `[P]`+`[T]`:** a step of `1` ties every target root to one polynomial `Y` by `γ^M = Y(γ)`. At shifts `64` and `65`, `Y^{128}` has degree `8192`, so `Y^{128} − 1` and `x^M − Y` differ by a linear factor. Mason–Stothers applies at the BLS12-381 scalar because the characteristic exceeds the degree: the radical has degree at most `132` and the identity has degree `8193`. The Fresnel phase is a Gauss sum of size `√M`, and §219 already stops a square-root bound short of the spread side. Shifts `s' ≥ 66` for step `1`, and every larger step at shifts `s' ≥ 65`, stay open. The prize is not proved.
- **Angular torque (round note §279; `o026zzzx`) `[P]`+`[T]`:** the sectors of `x ↦ x^M` are the eigenspaces of rotation by `μ_M`. Two twisted shifts at different betas produce a torque polynomial, and each sector meets the target in at most `s' − 1` points. The count is a root count, so it holds at the BLS12-381 scalar. At `M = 8192` it forbids every larger shift `s' ≤ 64`: `128 · 63 = 8064 < 8191`, and `128 · 64 = 8192` is one point over the target. A hole has ratio `β/σ` at every shift, so it has one beta. Over `C` a step-`1` break has no equal-modulus roots when `M` is a power of `2`; equal modulus does not descend to the prime. Over `F_257` the censuses at `(16, 4)` and `(16, 8)` have no two-beta target. Shifts `s' ≥ 65`, and the spread side, stay open. The prize is not proved.
- **Squared residues (round note §278; `o026zzzw`) `[P]`+`[T]`:** the heavy values are atoms of the pushforward of counting measure under multiplication by the polynomial on `μ_N`. The sum of the squares of the residues of `1/h` at those atoms, `E = Σ 1/h'(t_l)^2`, is the leading coefficient of the Bézout cofactor. Above the half-coverage line a nonzero energy makes the cofactor degree equal to `2 n' s − d`, with leading coefficient `−N E`. Where `s(n' − 1) < b` the energy cannot vanish, so a polynomial at `(131, 4097, 16)` would have cofactor degree `79`. The moments of `P − P(0)` vanish through `⌊(N − 1)/d⌋`, and `(b − 1) n' ≤ N − m − 1`. Over `F_17` that degree and the exponent `b − 1` are attained; over `F_7` the energy of the nodes `0, 1, 5` is zero. On the band the moment inequality holds at every packing-feasible corner, with difference `1` at `(155, 6765)`, `(165, 6355)` and `(205, 5115)`. The heavy range and the maximum over lines stay open. The prize is not proved.
- **Heavy window (round note §277; `o026zzzv`) `[P]`+`[T]`:** the statement that decides the prize is the maximum, over lines, of the number of bad challenges. It is at most `2^A` at the answer rung and larger one rung earlier. The fold of `1 + γX + γX^2` is quadratic in `γ`, with coefficient `Y^2 − Y` on `γ^2`. On the smaller question of one polynomial, `C(130, 65) · 2^{128}` lies under the BLS12-381 scalar and `C(131, 65) · 2^{128}` lies over it. Every configuration with `n' ≥ 131` and block size in `4097..8193` lies above the half-coverage line by at least `16645`, for every slack. Above that line the cofactor has degree at most `2 n' s − d`, and two or more proper fibres force the cofactor to be nonzero, so the bath is heavy. A slack root `c ≠ 0` of multiplicity `m` occurs in the cofactor with multiplicity `m − 1`. Over `F_{17}`, `X^4 + X^3 + 9X` has six square-free fibres of size `2` and cofactor degree `20`; `X^5 + X^3 + 3X` has slack roots `7` and `10`, each double in the slack and simple in the cofactor. Packing allows at most `255` such blocks. The heavy range and the maximum over lines both stay open. The prize is not proved.
- **Logarithmic interval (round note §276; `o026zzzu`) `[P]`+`[T]`:** on `μ_N` a logarithmic interval is a geometric progression of exponents. For `b ≥ 3` the only monic polynomial of degree `b` with two such fibres is `X^b − c`, a full period. A proper progression, whose ratio does not close after `b` steps, does not repeat. On the band the only block size dividing `2^{20}` is `8192`, with `128` fibres; every other size admits at most one progression fibre of a degree-`b` polynomial. The Riemann–von Mangoldt gap at the height of the BLS12-381 scalar is shorter than one step of the exponent lattice. A fibre that is not a progression can still repeat: over `F_17`, `X^4 + 8 X^3 + 14 X^2 + 9 X + 2` has two fibres of size `4` in `μ_16`, and neither is a progression. A heavy bath and a rational map remain open. The prize is not proved.
- **Light bath (round note §275; `o026zzzt`) `[P]`+`[T]`:** the part of a polynomial fibre off `μ_N` is a bath. The invariant differential `dX/X` has one affine pole, at `0`. If the bath per fibre has multiplicity `s` with `2 n' s ≤ d − 1` and the fibre count clears `(N + d)/(2b)`, and the characteristic exceeds `d` and does not divide `N`, then the bath is empty: `d` divides `N` and `n' ≤ N/d`. On `4097 ≤ b ≤ 8193` that is `n' ≤ 128`, met by `X^{8192}`. A heavy bath need not vanish: three fibres of `X^6 − X^2` lie above the line and the cofactor has degree `6`. A rational fibre is not a root of one polynomial `P − t`. The prize is not proved.
- **Observable mass (round note §274; `o026zzzs`) `[P]`+`[T]`:** Bohr–Sommerfeld cuts a degree-`d` map on a circle of order `m` down to `gcd(d, m)` rational preimages. Aharonov–Bohm supplies the circumference: `β^{p − 1} = −1`, so the circle has order `p − 1` or `p + 1` according as the two critical points lie in the field. A block in `μ_N` is at most that gcd. At the BLS12-381 scalar a block of size at least `4097` forces the degree onto three nonsplit values, with observable mass `4874`, or onto nineteen split values up to `16384`. On the standard power only `8192` and `16384` meet `μ_{2^{20}}` in that many points of one fibre. Ten fibres of `R_3` lie in `μ_128` over `F_257` at index `2`, so the index is not a factor of the gcd. A map with three or more critical points is not on either circle. The prize is not proved.
- **Frequency equals mass (round note §273; `o026zzzr`) `[P]`+`[T]`:** with `ℏ = c = 1`, the Euler operator is the frequency operator. The equation `θ² φ = m² φ` has only the solutions `A X^m + B X^{−m}` when the characteristic exceeds the degree plus `|m|`; those are powers and reflections, and on `4097 ≤ d ≤ 8193` a full fibre has `n' ≤ 128`. The rapidity equation `dφ/Λ(φ) = d·dX/Γ` is exactly the separable maps with two critical points, including every Rédei map, and the multiplier is the degree. The five-fibre degree-`3` map on `μ_16` lies on the shell `X² + 3X + 9`. The ratio of two `6`-blocks on `μ_16` has ten distinct critical points and lies on neither shell. In characteristic `5`, `X + X^{−4}` is an eigenfunction of `θ²` and is neither a power nor a reflection. The index is not a term in either equation. The prize is not proved.
- **Circle binomial (round note §272; `o026zzzq`) `[P]`+`[T]`:** in odd characteristic `(Y + 1)^{p − 1} + (Y − 1)^{p − 1}` equals twice the polynomial of the circle minus `{1, −1}`. For even `N` dividing `p − 1`, the scalar `γ = α^{N/2}` satisfies `γ` to the index equals `−1`, and the binomial expansion in that index is an equality of degree `(p − 1) − deg T` with leading coefficient `2` for every divisor `T`. It does not cut the number of cosets. On the standard Rédei function an even degree puts `0` and infinity in one fibre, so the count on `μ_{p − 1}` is already the maximum `(p + 1)/d − 1`; an odd degree loses two fibres. The prize is not proved.
- **One locator matrix at two places (round note §271; `o026zzzp`) `[P]`+`[T]`:** the Wronskian of a Rédei numerator is `d(x^2 − α)^{d−1}`, so the map is conjugate to a power exactly over the field that contains the critical points. Cosets and reflection orbits have locator minors equal to `0` in `Z[ζ_N]`. A pencil that exists only after reduction has those minors of valuation `1` at one conjugate pair of prime ideals and does not lift to length `2`. The norms' gcd is `2^{10}·17^2` for four fibres of `R_3` in `μ_16`, `2^6·17^2` for the maximum five, `41^2` for three fibres in an image of `μ_20`, and `2^{14}·17^2` for a split conjugate of `X^4`. The five-fibre row lies above the uniqueness line. The prize is not proved.
- **Dihedral stabilizer (round note §270; `o026zzzo`) `[P]`+`[T]`:** for `N ≥ 3` and characteristic larger than `N`, the only elements of `PGL_2` preserving `μ_N` are `x ↦ ζx` and `x ↦ ζ/x`, and there are `2N` of them. A Möbius image of `μ_N` on the nonsplit circle is the zero set of a Hermitian binomial `P^N − Q^N` when `N` is even. Over `F_17` an image of `μ_4` contains one fibre of `R_3`, so `2 d n' ≤ N` fails at index `4`, while that row still lies on the uniqueness line. The prize is not proved.
- **Full fibres in characteristic 0 (round note §269; `o026zzzn`) `[P]`+`[T]`:** a rational function has at most 43 full fibres in `μ_N` unless its degree equals the order of its group of rotations and reflections, in which case the fibres are the orbits and there are at most `N/d` of them. The group order is a power of two, so on `4097 ≤ d ≤ 8193` the bound is `n' ≤ 128`. One such family lies under the BLS12-381 allowance; `131` fibres do not. The count is characteristic 0. The prize is not proved.
- **Reflection cofactor (round note §268; `o026zzzm`) `[P]`+`[T]`:** on `X^M + X^{−M}`, with `2M | N` and `N ≥ 6M`, the Bézout cofactor of the full fibres in `μ_N` is `M(X^{2M} − 3)`, the same polynomial at every such `N`. The `3` is the binomial coefficient in `(X^{2M} − 1)^3` left after cancellation. On a power map the cofactor is `0`. In the band the only reflection degree is `8192`, with `127` fibres. The prize is not proved.
- **Index-1 Rédei count (round note §267; `o026zzzl`) `[P]`+`[T]`:** a degree-`d` Rédei function has maximum `(p + 1)/d − 1` fibres in a Möbius image of `μ_{p − 1}`, above the uniqueness line exactly when `d < (p + 4)/4`. Exhaustive over `PGL_2` on `p = 17, 41, 97, 113`, every row of index greater than 1 stays on or below the line. The bound of one fibre in a proper 2-power subgroup is false: two fibres of `R_3` sit in one image of `μ_16` over `F_113`. The prize is not proved.
- **Rédei exceptions to the rational threshold (round note §266; `o026zzzk`) `[P]`+`[T]`+`[X]`+`[C]`:** the polynomial line `(N+d)/(2d)` is already crossed by two disjoint 6-blocks on `μ_16` (`n' = 2`, `6 ∤ 16`). Uniqueness of the Bézout coefficient starts at `(N+2d−1)/(2d)`, where the cofactor has degree `N−d−1`. Maps above that line with `d ∤ N` are Rédei functions of the torus of order `p+1` (5 fibres at `p = 17`, `d = 3`; 12 fibres of `R_7` on `μ_96`, none on `μ_16, μ_32, μ_48`). If index `> 1` restores `d | N`, the band `4097 ≤ d ≤ 8193` has `n' ≤ 128`. The prize is not proved.
- **The forcing adversary (round note §265; `o026zzzi`) `[T]`+`[X]`+`[C]`:** fixing challenges makes "the line meets these targets" linear, so an adversary gets `⌊(2D−1)/a⌋` targets for free. Spread targets are never amplified at `N = 16, 32`; orbits of the fold or a reflection with a common residual amplify by 16 and 100. Every amplified support is gauge-neutral for an involution of `D_N` (conjecture: charged supports never amplify). The Lee–Yang (Kurasov–Sarnak) route fails; amplification is containment of a torsion coset. The prize is not proved.
- **Fibre-size-3 bad primes predicted by minor norms (round note §264; `o026zzzh`) `[T]`+`[D]`:** the bad split primes from the norms of the `3 × 3` locator minors on `μ_16` are `{17, 97, 113, 193, 337, 353, 449}`, and the census confirms 113 and 337 (new) along with 97, 193, 353 and 449, and none at 9 other split primes. Accident integers live at the top of the cyclotomic tower in spread configurations. The prize is not proved.
- **Bad primes are norm divisors (round note §263; `o026zzzg`) `[T]`+`[D]`:** the accidental primes of the fibre-size-2 pencil stratum on `μ_16` are exactly the split prime divisors of the norms of the Frégier concurrency integers, `{17, 97, 113, 193}`. The census confirms 97, 113 and 193 (113 predicted before testing) and is clean at 12 other split primes up to 65537. The prime enters as good reduction of explicit cyclotomic integers. The prize is not proved.
- **Pencil rigidity on the smooth domain (round note §262; `o026zzzf`) `[P]`+`[T]`+`[D]`:** a pencil of split locators has at most `(N−t)/(e−t)` split members (any field); in characteristic 0 the extremal pencils are the dihedral involutions and Frégier-concurrent triples; at split primes 257–65537 there are no fibre-size-2 accidents although the glass model predicts about `10^4`, fibre-size-3 accidents are glass-consistent, and small-prime accidents stay below `N^{2/3}`. The fibre-incidence curve splits into torsion cosets (structure) and Stepanov/Corvaja–Zannier-bounded components (prime part); a degree-uniform version is the open step. The prize is not proved.
- **Symbolic powers drop below `d_0·m` on the smooth domain (round note §261; `o026zzzd`) `[T]`+`[X]`:** for the secant lines of `μ_8` (`D = 4`, `e = 2`) `α(I^(m)) = 7m` for `m ≤ 6` but `dim (I^(7))_48 = 2` at two primes, so `α̂ ∈ [6, 48/7]` — multiplicity buys strictly less than `d_0 = 7` on the smooth domain, while random domains are pinned at 7. §260's margins count only the clique layer; the rate-½ margin at 8193 is ≈ 1.74 bits. The prize is not proved.
- **Polyphase reduction at every scale, the defect filter, and hidden rank (round note §260; `o026zzze`) `[P]`+`[T]`+`[D]`:** for `E = π^{−1}(I) ∖ R` the locator factors as `Λ'_{I'}(x^M)·K_R(x)` (a Dirichlet-kernel filter before the fold); absorbed conditions are left-kernel recurrences, and a constant or (list regime) row-index-1 one forces CA or at most one bad challenge, so exponential families absorb only through zero polyphase blocks and coset-filling residual equations. The census law `a* = 1 + 2·max{M : log₂C(N/M, D/M − 2) > A}` reproduces 8192/8192/8192/4096 with margins 2.78/23.61/55.17/36.25 bits. The prize is not proved.
- **Locator syzygy tail (§259, `o026zzi`) `[P]`+`[T]`**. The RS witness rank deficiency is exactly `Σ(μ−c)_+` for the minimal degrees of the two-moment locator syzygy module. The two split primes give the same degree sum and different tails. The prize is not proved.

- **Totient packets and two-moment overlap flows (§258, `o026zzh`) `[P]`+`[T]`**. Each primitive Fourier packet has full rank at both tested primes, but the joint rank drops at 97. The two block moments turn the overlap graph into flows on its 3-core, with explicit cycle gains at trivalent vertices. The cross-packet rank estimate is open. The prize is not proved.

- **RS witness graph (round note §257, `o026zzg`) `[P]`+`[T]`**. Pair slopes differ by multiples of triple-intersection locators. Cycle injectivity can force coherence below the individual root threshold. On the seven-witness example, all 140 anchored triangles fail the test. Full ranks are 39 and 40 at two split primes while anchored rank is 34 at both. The prize is not proved.

- **Two eigenlines and graph alignment (round note §256; `o026zzf`) `[P]`+`[T]`:** compatible SL2 transports choose one of two split eigenlines; pair products detect opposite choices, giving `distance to a common eigenline ≤ failed edges / expansion`. Dyadic root gains alone cannot create odd-prime rank losses. Triangular products encode the FRI carry exactly, but RS witnesses have not been shown to supply the compatible transports or expanding graph. The prize is not proved.

- **Binary rank polarization and mixed correction (round note §255; `o026zze`) `[P]`+`[T]`:** `r_2d=r_d(sum)+r_d(intersection)+rank(delta)` over every odd field. For the seven-challenge beyond-Johnson witness, child ranks are 20 and 12 at four split primes; the 13×8 connecting map has rank 7 at 97 and 8 at 193, 257, 65537. It isolates the modular loss without splitting off a separate prime argument, but its rank-drop budget is still open. The prize is not proved.

- **Exterior locators and hidden-jet transfer (round note §254; `o026zzd`) `[P]`+`[T]`:** the whole support fibre is a commuting exterior-power operator; `P(X(1+T))` folds by `T→2T+T²`, with triangular determinant `2^(r(r+1)/2)`, so odd split primes preserve jet order. At `(N,p,D,t)=(16,97,8,5)`, residue powers do not descend through sparse-syndrome collisions, and determinant multiplicities can be mere padding. The proposed missing input is a quantitatively small hidden-jet cover, not another scalar norm. The prize is not proved.

- **Nonlinear kernels retain the whole scroll (round note §253; `o026zzc`) `[P]`+`[T]`:** two degree-`N−1` equations cut out the two-error domain chords plus the rational normal cubic, proving the dyadic `N−1` pencil bound with no exceptional split primes. For arbitrary radius, the coefficient gcd of a norm over all support idempotents is the exact bad-challenge polynomial with multiplicities; its degree compression remains open. Boolean AIR applies to support indicators, and its folded carry is retained. The prize is not proved.

- **`t+2` fails inside the unique radius (round note §252; `o026zf`) `[T]`:** on `μ_8 ⊂ F_17` with `(d,t)=(3,2)`, so `d+2t+1=N`, the only distance-`2` challenges are `{2,7,10,15}` and the codewords `1+x+2x^2`, `9+5x+x^2`, `9+12x+x^2`, `1+16x+2x^2` are not collinear. The locator is `X^2-βX+9` and the window has length `5=3t-1`. The third of the domain is sharp. The prize is not proved.

- **Second variation of a node (round note §251; `o026ze`) `[P]`:** the `β^2` term of `(α+βγ)(ρ+βμ)^k` has leading coefficient `(α μ/2) k^2`. The jets `ρ^k`, `k ρ^k`, `k^2 ρ^k` of two distinct nodes are independent, with determinant `-4 ρ^3 σ^3 (ρ-σ)^9`. So `3t` moments freeze every node. The prize is not proved.

- **Lines of pair-locators on `μ_7` (round note §250; `o026ze`) `[T]`:** in the plane of monic quadratics, a straight line meets four or more pair-points `(r+s, rs)` from `μ_7 ⊂ F_29` only by keeping one node fixed. Without a fixed node the maximum is three. The prize is not proved.

- **Projection-fiber clique packing (round note §249; `o026zzb`) `[P]`+`[T]`:** four-check/two-error pencils project the rational normal cubic to `P^1`; close supports form fiber cliques of size at most three, giving `N−1` hits on dyadic domains. Exact horizon maximum: seven at 17, six at every other split prime. An order-three Mobius map gives sharp full-domain examples through `p=65537`. Three-error incidences need not partition into blocks. The prize is not proved.

- **Moving locators and the length of the window (round note §247; `o026ze`) `[T]`+`[D]`:** a primitive locator of order `t` that is linear in the challenge kills every affine syndrome once the convolution runs for `2t` steps, and not before. That length is `t ≤ (N−d)/3`. In the open interval above it the solution space still has dimension `3t−(N−d)`. The prize is not proved.

- **One line past the divisibility threshold (round note §246; `o026zd`) `[P]`+`[T]`+`[X]`:** the weight sum forces disagreement at most `t` once `t+2` challenges lie on one line. Berlekamp–Welch over `F(β)` plus Polishchuk–Spielman produces that line once the number of close challenges exceeds `(t+1)N/(N−d−t+1)`. The sharp count `t+2` holds at `(7,2,2)` and is out of reach of the test at positive rate. `|S| = N` does not force a line once `d+2t+1 > N`. The prize is not proved.

- **Disagreement count for a fixed line (round note §245; `o026zc`) `[P]`+`[T]`:** `t+1` distinct ratios give exactly `t+1` close challenges, and a disagreement set of size at most `t` makes every challenge close. The claim that size at least `t+2` admits no close challenge is retracted in §246. The monic Berlekamp–Welch locator of a fixed support is a key equation for both words. The prize is not proved.

- **Berlekamp–Welch degree in the line parameter (round note §244; `o026zb`) `[P]`+`[T]`:** on a smooth split domain the BW matrix of `u_0+β u_1` depends on `β` only through `t+1` locator columns, so every minor has degree `≤ t+1`. At least `t+2` challenges inside the unique radius make the key equation identical in `β`. Fixed-support fibers share one monic locator; `t+1` distinct cancellation ratios are the sharp count. A `β`-free locator is the remaining step. The prize is not proved.

- **Half-domain lines (round note §243; `o026za`) `[P]`+`[T]`:** for even \(N\), agreement \(N/2+1\) on at least \(N/2+1\) challenges forces one affine symbol of full multiplicity, since a second line costs \(N+2\) positions. The same count fails for degree \(<2\): on \(\mu_8\subset\mathbb{F}_{17}\), five challenges have agreement \(5\) and every codeword line matches in at most \(4\) positions. General degree is proved only out to distance \(\lfloor(N-d)/3\rfloor\). The prize is not proved.

- **Dyadic tree versus split syndrome incidences (round note §242; `o026yz`) `[P]`+`[T]`:** roots cluster at the ramified place but have unit differences at an odd split prime. Support-space intersections need not follow the support tree. One actual `N=8` RS pencil has an integral degree-24 bad-challenge eliminant, while another has all 56 three-support hits distinct at `p=65537`; antichain labels alone do not force compression. The prize is not proved.

- **Full binary degree balance (round note §241; `o026yy`) `[P]`+`[T]`:** outside the forced half-degree character resonance, `2t+d+max(0,2d−N)≥N`. The zero certificate reduces to `XY′=NY`; small pole multiplicities force either the subgroup character or, only at `p=N+1`, a translated quadratic character. All 24,169,642 polynomials in the horizon degree boxes pass; the bounds are sharp at `N=8,p=17,d=3,4,5`. No O1–O6 status changes. The prize is not proved.

- **Joint FRI/AIR carry and error module (round note §240; `o026yx`) `[P]`+`[T]`:** folding multiplication has correction `(α^r−y)Carry`, with carry `V²` for a radix-two square. The error-locator multiplication matrix retains each fiber's error count by corank, and the Euler derivative carries its index weights. Exact checks cover 12,816 support/radix cases. These are simultaneous invariants, not yet a stronger proximity bound. The prize is not proved.

- **Binary AIR distance below half degree (round note §239; `o026yw`) `[P]`+`[T]`:** on `μ_N ⊂ F_p*`, every nonconstant degree-`d` polynomial with `d < N/2` has distance at least `max(N−2d, ceil((N−d)/2))` from every binary word. The shared-locator differential certificate has leading coefficient `−2d`, a unit; 7,736,091 polynomials checked. Smoothness is not needed; the half-degree translation obstruction is explicit. No O1–O6 status changes. The prize is not proved.

- **`N = 64`, two singles (round note §238; `o026yv`) `[P]`+`[T]`:** odd windows factor through §236's level-32 zeros, even windows have no zeros at all, so codimension-three rigidity holds outright for two singles. The prize is not proved.

- **`N = 64`, four singles (round note §237; `o026yu`) `[P]`+`[T]`:** odd codimension-three windows reduce to two-column minors of the pair set at level 32; no pair-free 13-subset of `μ₃₂` makes one vanish, so every zero at `N = 64` in this stratum goes through the next descent step. The prize is not proved.

- **Codimension three removes the sporadics (round note §236; `o026yt`) `[T]`+`[X]`:** at `N = 32` the `e_7` zero set has 6.95 % non-structured sets; adding a reciprocal pair `e_j = e_{14−j} = 0` leaves only antipodal and structured sets, and `j = 2, 4, 6` leave none. The energy statistic does not separate the classes, so codimension-three rigidity replaces the energy inverse theorem as the target. The prize is not proved.

- **Ruler law proved (round note §235; `o026ys`) `[P]`:** the flip matrix is a `q`-Vandermonde times a unitriangular matrix, so its elementary divisors are the `q`-factorials `∏(q^m − 1)`. Jointly with the dyadic note §31, the structural part reduces to an inverse theorem for the union-middle energy. The prize is not proved.

- **2-adic profile calculus (round note §234; `o026ys`) `[P]`+`[T]`+`[X]`:** the valuation of a polyphase sum is `2^k·(least block valuation) + L(tie set)`, so ties between residue classes never cancel; mod-4 nonvanishing of pair-free coefficients holds at `N ≤ 32` and fails from `N = 64`; below the hole threshold profiles depend only on the hole tree (two holes: `2^u(2^{v_2(j+1)} − 1)`); the flip module's invariant depths are the ruler partial sums. The prize is not proved.

- **Spin-1 character form of the field half (round note §233; `o026yr`) `[P]`+`[T]`+`[C]`:** at rung 8193 the coordinate line needs no nonzero odd `F` of degree `≤ n − a` with `F³ = F` on `μ_n`; the count is the mean of `∏(1 + 2cos θ)` over the dual code, the fold is a Clebsch–Gordan step, size-based certificates stop at ratio 1.284 against the answer's 1.256, and a proof needs 72 % of square-root cancellation (Conjecture P₇₂). The prize is not proved.

- **Dirichlet-kernel relations (round note §232; `o026yq`) `[P]`:** a ratio of class sines is a shifted Dirichlet kernel, so size-1 compatible relations are at most `h(h−1) = 2^{12}` per sum, under (D0)'s `2^{14.9}`. What remains of (D0) is relations of size `≥ 2`, which need an inverse theorem for long kernels on structured sums. The prize is not proved.

- **`[X]` of the §229 harness, and compatible-associate growth (round note §231) `[X]`+`[T]`:** two numerical bugs (a signed zero in a hash key; numpy's `pinv` cutoff) produced §229's small classes. Corrected, associate classes are large at every size. The quantity (D0) needs, compatible associates per sum, grows `1.68 → ~4.8` from `n = 32` to `64`, about 40 at 256 by extrapolation against `2^{14.9}`. The prize is not proved.

- **Full-support associate classes (round note §230; `o026yp`) `[T]`+`[X]`:** at `n = 64` associate classes of signed sine sums are large (up to 12 906; all 2-power-norm sums in one class), so §229's small windowed classes were artefacts. Collisions need *compatible* associates, about 6 per sum at `n = 64`. (D0) needs that count `≤ 2^{14.9}` at `n = 256`, open. The prize is not proved.

- **(D0) as bounded associate classes (round note §229; `o026yo`) `[P]`+`[T]`:** (D0) needs only that non-unit associate classes of signed sine sums (ratios in `⟨S_c, 2⟩`) stay below `2^{13}` at `n = 256`. Exhaustive counts give at most 2–3 at `n = 32` and `64` and singletons at `n = 128` (support windows). This is §184's Conjecture U in a weak, bounded-constant form. The prize is not proved.

- **Collisions on small-norm fibres (round note §228; `o026yn`) `[T]`+`[M]`:** the Klein stratum's cross-skeleton collisions share the odd ideal of the transversal sine sum. At `n = 32` every collision is unit type or of norm `31²`. Such small-norm denominators fall from 100 % of values (`n = 32`) to 27 % (64) to none in the samples at 128 and 256, where odd norms are `2^{222}`–`2^{276}`. So (D0)'s `σ(256) ≤ 2^{14.9}` is expected with room. The prize is not proved.

- **Crystal strata and the entropy frontier (round note §227; `o026ym`) `[P]`+`[T]`+`[D]`+`[C]`:** every known large bad family is a hyperplane arrangement of a folded code, pulled back along a degree-2 quotient: antipodal (clique), reflection (twist) or a sign class (two-term); its incidences cost nothing, so the frontier is the entropy balance `n′H_X(ρ) ≈ log₂q − λ` at the coset scale and not the random-plane balance `nH₂(ρ) ≈ a log₂q` (`a_REM = 4115`, the first two replica moments being MDS-universal). The rotation census gives the last attacked rung 8192, 8192, 8192, 4096 at `ρ = ½, ¼, ⅛, 1/16`; the clique gives `a* = 8193`. The cavity route of the RSB note is capped by the same crystals. At `ρ = ½`, (D0) is cross-skeleton sharing, `1.11` at `n = 32` and `64`. The prize is not proved.

- **Subset-sum sensitivity and Johnson packing (round note §226; `o026yl`) `[P]`+`[T]`+`[D]`:** every subset-sum fiber on a Boolean cube has sensitivity `s` at each member because a one-bit flip changes the sum; the stronger constant-weight formulation is a code in `J(s,r)`, and minimum within-fiber Johnson distance `D` forces at least `Σ_{i≤⌊(D−1)/2⌋} binom(r,i)binom(s−r,i)` distinct sums. For the KKH cyclotomic subgroup family, the norm cutoff `p > ℓ^{s/2}` at `s=Θ(log n), p=n^β` excludes only constant-length relations, so packing yields only `polylog(n)` sums. KKH's prime-averaged resultant deletion (Remark 3) and direct list-size construction (Remark 5) already beat this route; no stronger collision bound is claimed. The prize is not proved.

- **The spectrum `[M, exhaustive]`:** `h = 8`: `\{0:4\}` · `h = 16`: `\{0:32, 5:8\}` ·
  `h = 32`: `\{0:512, 1:64, 4:16, 5:48, 10:16\}`. `SAFETY.md` §5's pushdown spectrum
  `\{1:16, 2:64, 4:576\}` is this at octave resolution (deepest surviving fold), to the member.
- **Lift doubling `[P, one line]`:** `d*(2S) = d*(2S{+}1) = 2\,d*(S)`, word by word — the lift
  is the *same element* `e₃` read in the totally ramified quadratic extension
  `ℚ₂(ζ_{4h})/ℚ₂(ζ_{2h})`. *(80/80 at `16→32`, 1312/1312 at `32→64`.)*
- **The born bound `[M]`:** every **mixed-parity** (non-lift) member has **`d* ≤ 5`** —
  576/576 at `h = 32`; 2852/2852 mixed members of the `h = 64` families (class ⊔ pair, spine
  `B ∪ (B{+}32)`, padding). Hence on the measured habitat `d* = 2^j·d*(\text{core})`,
  `d*(\text{core}) ∈ \{0,1,3,4,5\}`, `d* ≤ 5h/16`, and
  > ### **safety(3) at every conductor ⟸ the born bound at every conductor: `t ∉ \mathrm{im}A + (z^6)` on mixed members.**
  Digits `< 8` are the `z`-digits of the block-fold to conductor 8 (§7's localization), so
  **the kill of a born member is decided by the fold to conductor 8, in digits 4 and 5 at
  the latest** — conductor 4 does not decide it (born `d* ∈ \{4,5\}` occur at every
  conductor tested). This is `SAFETY_2ADIC` L8–L9 (the free bit is born at conductor 8) with
  the two digits named.
- **Odd shallow gaps `[M, 4828/4828]`:** no image element has valuation `0, 1, 3, 5, 7`
  (S053/S079's odd-depth law read at conductor 8); below 6 the image's lead depths are
  `⊆ \{2,4\}`, so the born statement is a **rank-`≤ 2` system in six digits**. The born
  reduction table `(v(t), d*)`: `(0,0), (1,1), (2,3), (2,4), (2,5), (3,3), (4,4), (4,5), (5,5)`
  — the born target is itself shallow, `v(t) ≤ 5`.
- **The digits, elementary:** `\mathrm{digit}_j(t) = N_j/2 + W_j \pmod 2` for `j < 8`, with
  `N_j` the triples whose sum mod `h` contains `j` and `W_j` those among them that wrap past
  `h` — multiplicities mod 8 and the carry; the turn moves the wraps by image elements (S008).

- **Closed form (O026 §9) `[T]`:** the carry is the second `Z`-block, `ē₃^{(2h)}(T) = Z^h Q`, and the
  escape depth is the same with target `Q` (4828/4828), so the born bound is the mod-2 statement
  *no mixed pair-free `T ⊆ ℤ/2h` has `v(ē₃(T)) ≥ h+6`*. With halves `A, B ⊆ ℤ/h`, `a = e₁(A)`,
  `b = e₁(B)`, `E₂ = e₂(A) + y e₂(B)` and the **spine defect `γ(x) = x² + σ₃(x)/x`**:
  `𝓔 = a(γ(a) + E₂)`, `𝓞 = b(yγ(b) + E₂)`, `v(ē₃(T)) = \min(2v(𝓔+𝓞), 2v(𝓞)+1)`; darkness is `E₂`
  matching both spine defects, one twisted by `y`; `γ` is quantized at the bottom (`|A|` odd ⟹
  `γ ∈ (w⁴)`). Harness `experiments/o026b_spine_defect.py`.

- **The smallest born object, derived (O026 §10) `[P+T]`:** halves `A = [0,n)`, `B = \{q,q+g\}`:
  `v(𝓞) = n−2+g` (phase ⟺ `g ≥ 2`), `v(𝓔) = n−1+v(1+u y^c)`, `u = σ₃(w)/w`, `c = 2q+g+1`; the sign
  word gives `𝓔/W ≡ (0, ε+|P|, 1+ε(1+|P|))`, never `0 \bmod w³`; hence `d* = 0/5/4` for `g = 2/4/≥8`
  (196/196). Seed: `u` is not a rotation mod `w⁴`, and the sign word's action on digit 2 is slaved to
  digit 1. The rank/odd-gap laws are **not** conductor-4 universal (20848 and 14128 of 27440 patterns).

- **THE GENERIC BORN BOUND (O026 §11) `[P]`:** if the halves have even size and `v(e₁(A)), v(e₁(B)) ≥ 2`,
  then `v(ē₃(T)) ≤ h+5` — proof: darkness to `h/2+3` forces `γ(a) ≡ yγ(b) \bmod w^4`, and Lemma B
  (finite, from Lemma A) shows this needs `\min(α,β) = 1`. Covers every census member except the 256
  `(14, v(e₁)=2)` members at `h=32` (`d* = 0`). **Open:** `\min(α,β) = 1` and odd–odd halves — both
  reduce to an odd–odd pincer (case I: twisted, one octave down, `[T]` 600/600). Harness
  `experiments/o026e_generic_theorem.py`.

- **The odd–odd pincer (O026 §12):** `m ≥ k ⟺ γ(a) ≡ yγ(b)` and `e₂(B) ≡ y^{-1}e₃(A)/e₁(A)` (mutual
  reflection). First rung `[P, finite]`: `m ≥ 6 ⟹ e₂(A), e₂(B) ∈ (w⁴)`. Two laws `[M]`: **L1**
  `m ≤ \min(v(e₂A), v(e₂B)) + 2` (exhaustive `h=16`, 10.7M pairs; random to `h=128`); **L2**
  `v(e₂(A)) ≤ h/2−4` for odd pair-free `|A| ≥ 3` (extremal: point ⊔ full odd-class section, derived).
  ~~**L1 + L2 ⟹ §6's even-split law**~~ **L1 is refuted for `t ≥ 4` (O026 §18: excess up to 6 at conductor 32);**
  L2 and shallow L1 stand; the even-split law is `[M]` again (max matching depth 13 < 16 in the sample).
  The tower `R_h = R_{h/2}[w]/(w²−w')`, `v(f) = \min(2v'(f_e), 2v'(f_o)+1)`, splits every record
  (`e₂(A) = F(E₂'+a'a'') + wF(a'a'')`). Harness `experiments/o026f_odd_odd.py`.

- **L2 is a theorem (O026 §13) `[P]`:** `v(e₂(A)) ≤ H/2 − 4` for odd pair-free `|A| ≥ 3`, equality iff
  point ⊔ full section of the opposite class — induction through the tower, base `H = 16` exhaustive,
  candidate set at `H = 32` (1.9M sets) checked. **L1 is a theorem for `t ≤ 3`** (finite, conductor 8).
  Deep L1 was subsequently **refuted** (§18); the even-split law needs a replacement law for deep records.
  Harnesses `experiments/o026g_L2_theorem.py`, `o026h_L1_shallow.py`.

- **Harmonic form (O026 §14) `[T]`:** with `a = (P,Q)`, `P = a'+a''`, `𝔑 = P² + w'Q²`:
  `γ(a)_e = 𝔑 + [Pσ₃'P + w'σ₃'Q(P+y'Q)]/𝔑`, `γ(a)_o = [Qσ₃'P + Pσ₃'Q + w'(P+Q)σ₃'Q]/𝔑`, `e₂(A) = (E₂'+a'a'', a'a'')`;
  the odd–odd pincer is four equations one octave down and `γ_e ≈ γ'(P)` (self-similarity). Deep L1
  fails at the leading digit of the shallower sub-half mixed record `M = E₂' + a'a''` (42/43).
  Harness `experiments/o026i_harmonics.py`.

- **E-law / N-law (O026 §15) `[P+T]`:** `γ(a)_e𝔑 = P²γ'(P) + w'N_A + w'²Q²γ'(Q) + w'(P+Q)c'(Q)` and
  `γ(a)_o𝔑 = c'(N_A) + c'(Q)c'(a') + w'a'σ₃'(Q)`, so **`v'(γ(a)_o) ≥ v'(a'a'') + 1`** (proved): the defect
  of an odd set is, harmonic by harmonic, the defects of its sub-halves plus the product of their sums.
  Deep L1 = the four harmonic equations cannot hold jointly past two digits beyond the shallowest of
  `M_A, M_B, N_A+½, N_B+½`. Harness `experiments/o026j_E_and_N_laws.py`.

- **The L1 descent (O026 §16) `[T]`:** the reflection `e₃(B) ≡ y^{-1}b e₂(A)` splits through the tower into
  `y'(y'γ'(b'') + E₂'_B) ≡ (b'/b'')E₂'_A + y'a'a''` — a pincer between sub-pair records with a unit twist
  and a product term: **deep L1 and case (I) are one object**, the twisted pincer, whose base is exhaustive
  at conductor 16. Harness `experiments/o026k_L1_descent.py`.

- **Digit law (O026 §17) `[P]`:** `γ(a)_o ≡ [ν \text{ even}] w'^{ν+1} \bmod w'^{ν+2}`, `ν = v'(a'a'')`. In the deep
  N-case of L1 it forces equal sub-half product depths, `ν ≥ 3`, and `v'(γ'(x'+x'')) = ν+1`: the merged
  sub-halves must sit on the spine to `ν+1` digits — the recursion in its cleanest form.
  Harness `experiments/o026l_digit_law.py`.

- **Retraction (O026 §18) `[X]`:** L1 fails for deep pair records — `A=(2,7,9,13,15,17,24,28,30)`,
  `B=(2,3,4,7,8,9,14,15,17)` at conductor 32 has `t=7`, `m=10`; excess reaches 6. All such pairs satisfy
  §17's necessary conditions exactly (`ν=3`, defects at depth 4). Frontier: how far the spine defect of an
  odd `Z = X'ΔX''` can track `w'x'x''/(x'+x'')²`. Harness `experiments/o026m_L1_refuted.py`.

- **The odd–odd system, closed form (O026 §19) `[T]`:** (C) `γ(a) ≡ yγ(b)`, (Ro) `E₂'_B ≡ N_A + γ(a)_o`,
  (Re) `E₂'_A + E₂'_B ≡ γ(a)_e + N_A + y'N_B` — exactly the four harmonic equations (519/519); hence
  `E₂'_A ≡ y'(N_B + γ(b)_o)`: **records reflect products one octave down**, with a twist and a defect
  per octave, bottoming out at conductor 8. Harness `experiments/o026n_reflection_system.py`.

- **No single reflection is bounded alone (O026 §19) `[M]`:** on 90k deep pairs per conductor, (Ro) alone
  reaches 15/18, (Re) alone 16/24, (C) alone 25/27 at `H = 32/64` — each past its phase level — while the
  joint matching depth peaks at 13 (`< 16`) and 10 (`< 32`). The even-split law is a statement about the
  conjunction. Harness `experiments/o026o_reflection_depths.py`.

- **The antipodal law (O026 §20) `[M]`:** on the full census `h ≤ 32` and the families at 64, `v(e₁(S))` is a
  **power of two** and `e₁(S) ≡ y^r w^v \pmod{w^{2v}}` for `v < h/2`: one antipodal pair of odd classes at level
  `2v`, one `2 \bmod 4` class per level below. Descends `[P]`: the law for `S` ⟺ the law for the shallower half
  plus "the sibling is twice as deep". Not level-local. Harness `experiments/o026p_antipodal_law.py`.
- **The classification of the halves (O026 §20) `[P]`:** with even halves, either one half has an odd number of odd
  elements (`\min(α,β)=1`, `v(e₁)=2`), or one half is `∅`, a class mod 2 (forces `β=1`), a cross pair of classes mod 4
  (`B` then phase to `n−6+β` digits), or `ℤ/n` (padding). The `h=32` census is exactly lifts 80 + paddings 192 +
  cross-pair paddings 128 + pair-host ⊔ odd pair 256.
- **A fifth family at `h = 64` (O026 §20) `[M]`:** cross pair ⊔ near-phase `B` (`|B|=14`, `β=4`, `e₃(B) ≠ 0`): 1024
  members outside the four constructible families, `d^* ∈ \{0,1\}`. Harness `experiments/o026r_crosspair_family64.py`.
- **The odd-depth theorem (O026 §20) `[P]`:** `v(e₁(S)) = 2k+1`, `k ≥ 1` ⟹ `v(ē₃(S)) ≤ 2k+2`: `Γ(w^k u)` has depth
  exactly `k`, `Γ(\text{unit}) ∈ (w^4)`. A phase member has `v(e₁)` even or 1; the even-split law is the case `k=0`.
- **The quantitative even-split law (O026 §20) `[M, exhaustive h ≤ 32]`:** `v(e₁(S)) = 1` ⟹ `v(ē₃(S)) ≤ h−5`, i.e.
  odd–odd matching depth `m ≤ n−3` (max `1, 5, 13` at `n = 4, 8, 16`): the two reflection defects are never both
  2-periodic. Harness `experiments/o026q_odd_depth_law.py`.

- **Escape depth along the recursion (O026 §21) `[M]`:** lifts double `[P]`; class ⊔ pair `\{0,4,5\}`; cross-pair
  paddings and the fifth family `≤ 1`; case (i) `0`; mixed spine members `≤ 5`; paddings equal the half's `d^*` on the
  `h ≤ 32` census but **not at 64** (`(3,1)`, `(4,10)` occur) — the born bound is not inherited along the padding edge,
  only re-established there. Harness `experiments/o026s_transfer_laws.py`.

- **The odd–odd stratum by mass (O026 §22):** `m ≥ 2 ⟺ |A| ≡ |B| ≡ 1 \pmod 4` `[P]` (digit 1 of `E₂` is `C(|B|,2)`);
  `\max m = N−3` only at `|A| = |B| = N/2+1`, extremal sets = regular structure ⊔ one point `[M, exhaustive N ≤ 16]`.
  Harness `experiments/o026t_odd_odd_mass.py`.

- **The Witt dictionary (O026 §23) `[P + T]`:** with `𝔴(T) = Σ[ζ^t]`, the records are `e₁ = x₀`, `e₂ = −x₁`,
  `e₃ = x₃ − x₀x₁`, `e₄ = x₀x₃ − x₂` in Witt components; phase ⟺ `x₃ ≡ x₀x₁ (2)`, dark ⟺ `(4)`; the spine defect is
  `3x₃/x₀`; lift = Frobenius, spine `S ∪ (S+h)` = Verschiebung. Trig identities are Newton on `\{k,−k\}` (half-angle =
  the carry `e₂ = 1`); `√−2 ↦ y w²`, `√2 ↦ y w² F(u₃)`, `i ↦ 1 + w²` at conductor 8; `ln 2`'s 2-adic face is `\log 3`,
  the parameter of `σ₃`. Point ⊔ class is on the spine with `m = N−3` exactly: a `y`-twisted sum of equal-depth
  records loses exactly one top digit.

- **The sign-word operator (O026 §24) `[P + T]`:** over `ℤ[η]`, `e₃(T) = 𝓔 + ζ𝓞` with `𝓔 = x₃(a) + aE₂`,
  `𝓞 = ηx₃(b) + bE₂`; dark ⟺ both `≡ 0 (4)`. Signs enter as `2L` with `L_𝓔 = σ₃(ε̂) + E₂ε̂ + aF(ε̂) + ηaF(δ̂) + ηab\,δ̂`,
  `L_𝓞 = ησ₃(δ̂) + E₂δ̂ + bF(ε̂) + ηbF(δ̂) + ab\,ε̂`; the closed form reproduces `d^*` on the whole census (696/696).
  Mod `w'^3`: digit 0 never moves, digit 1 has rank one (parity of flips in the deep half), total rank 2–3 of 6;
  hence the spectrum `\{0,1,3,4,5\}` and **the born bound ⟺ the three carry digits avoid an explicit rank-≤3
  subspace**. Harness `experiments/o026u_sign_operator.py`.

- **The padding edge of the born bound is proved (O026 §25) `[P + T]`:** with `a^+ = 2/π`, `p₂ = 0`, the class's sign
  freedom collapses to one bit and `e ≡ E'_2w' + (1+E'_2+E'_3)w'^2`, `o_0 = τ_{B,0} + [β=2]`, `o_1 = τ_{B,0}+τ_{B,1}+b_3`;
  `d^* ≥ 6` would need `E'_3 = 1`, but `E'_3 = c_0c_3 + c_1c_2 ≡ 0` whenever `v'(b) ≥ 2`. So `d^* ≤ 5` on every padding,
  with the rule `d^* = 0/3/5` (4 for mono-parity `B̄`) from three bits of `B̄` — which is why §21's naive law broke.
  Harness `experiments/o026v_padding_born_bound.py`.

- **The cross-pair edge of the born bound is proved (O026 §26) `[P + T]`:** with `a^+ = 2η^r/(πq)`, `q = 1+η² = w'^2` over
  `F₂`, phase pins `e₂(B̄) ≡ η^{2r−1}/u₃^3 \pmod{w'^3}` whose four-digit target has digit 3 equal to 1, so `e_0 = 1 + E'_3 = 1`
  (`E'_3 = c_0c_3 + c_1c_2 = 0` by the depth of `b`). Hence `d^* = [e_0 = o_0] ≤ 1` on every cross-pair member (2176/2176 at
  `h = 32, 64`). Lifts, paddings and cross pairs are done; the born bound now rests on case (i) and the even-split law.
  Harness `experiments/o026w_crosspair_born_bound.py`.

- **Pair-hosts (O026 §27) `[M + P]`:** `ℤ/16` has 16 pair-hosts (class mod 2 ⊔ four points), `ℤ/32` has 32, all lifts of
  them; `F` preserves the digit-0 targets, so case (i) with a pair has `d^* = 0` at every conductor on lifted hosts. A host is
  an odd set `Z = X ⊔ \{m\}` with `γ(z) = η^m(z+η^m)²/z`, a shifted spine. Open: hosts born above 32; case (i) with `|Y| ≥ 6`.
  Harness `experiments/o026x_pair_hosts.py`.

- **The one law (O026 §28) `[D]`:** safety(3) ⟺ `x₃ ≢ x₀x₁ (mod 4)` for the Witt components of the Teichmüller sum;
  every proved kill is "a depth condition on the sum fixes a carry digit the sign operator cannot reach"; the antipodal law
  is its positive form (one antipodal pair plus Verschiebung material). On the spine the sharp even-split law is
  `N_A ≡ E₂'_B`, `E₂'_A ≡ η'N_B` modulo constants — records reflecting products to within the top digit. TIV is the same
  integer at an odd prime; the certificate is the per-shape, per-conductor check `p ∤ N(e₃(T)/2)`.

- **The point theorem (O026 §29) `[P]`:** an odd set with `e₂ ≡ 0` is a point — in the tower `e₂ = (E₂' + b'b'', b'b'')`
  and a product of opposite-parity sub-half sums vanishes only if a sub-half is empty. So one even point ⊔ an odd set is
  never phase (mass ≥ 6): the smallest odd–odd object is closed. Deep records: `v(e₂(B)) ≥ N−3` ⟺ the even sub-half is a
  class union mod 2 and `E₂'_B` is constant — the towers of class unions ⊔ point that are extremal for L2 and for the sharp
  even-split law. Harness `experiments/o026y_point_theorem.py`.

- **The lift sub-case (O026 §30):** if one odd–odd half is a lift, the other must have `y^{−1}e₂(B)` and `y^{−1}γ(b)` both
  squares; both halves lifts of the same parity give mass 2 `[P]`; (β) at digit `k+1` reads `[b'Γ'(b')]_{k+1} = 1`, so
  `v'(b'') ≤ 2` is impossible `[P]`; (α) alone admits Galois-dilated intervals (`σ₃(e₂[0,5)) = η e₂[0,4)`), so the kill needs
  the triple record one octave down. Harness `experiments/o026z_lift_subcase.py`.

- **Multiplicative coordinates (O026 §31):** `t = 2^ℓ ε 3^i` puts `ℤ/2^k` on levels of two circles; Frobenius = level shift,
  `σ₃` = unit rotation, the antipode = the half-turn `3^{2^{k−3}} = 1 + 2^{k−1}` `[P]`; additive classes mod `2^j` on the odd
  level are the circle positions mod `2^{j−2}` `[P]`. Removing full circles and antipodal pairs (across both sign circles) leaves a **core of ≤ 4 points**
  on every member at `h ≤ 64` `[M]`. Harness `experiments/o026aa_circle_coordinates.py`.

- **Two coordinates together (O026 §32) `[P]`:** a union of full circles `G` has `e₃(G) = e₁(G) = Σ x^{r}w^{h−6}`,
  `e₂(G) = Σ x^{2r}w^{h−12}`; `G ⊔ C` is phase ⟺ `e₃(C) + g(e₂(C)+1) + Ec₁ = 0`; since `(w^{h−16})` needs `≥ h/16` monomials,
  for `h > 16\binom{|C|}{3}` the core is a phase set of its own mass under one finite compatibility. The one remaining
  statement: the core is bounded uniformly in the conductor. Harness `experiments/o026ab_two_coordinates.py`.

- **The fold law (O026 §33) `[P + T]`:** fold-fibre backgrounds have `e₁ = w^{h/2}p̄`, `e₂ = (1+w^{h/2})F(p̄)`,
  `e₃ = w^{h/2}Γ(p̄)`; with deep circles, phase forces `ρ(core) ≡ e₁(2P̄) \pmod{w^{h/2}}` — the core's triple-over-sum is the
  doubled pair representatives (case (i)'s `e₃(X) = η^c x` is the one-pair instance). Harness `experiments/o026ac_fold_law.py`.

- **The dense end (O026 §35) `[P + T]`:** `e₃(ℤ/h ∖ M) = e₃(M) + m³ + m₀w^{h−2} + (1+m₀+m₁+\binom{|M|}{2})w^{h−1}`; for
  `\binom{|M|}{3} + |M|² < h/2` the complement is phase iff `e₃(M) = mF(m)`, `|M|` even, `|M_{odd}| + \binom{|M|}{2} ≡ 1`.
  Menu: antipodal pairs, and at 32 the 6-sets of fibres over fibres. Sparse end `e₃(C) = 0`, dense end `e₃(M) = mF(m)`:
  one identity, one injected monomial count each; the middle is THE_FOLD's telescope. Harness `experiments/o026ad_dense_end.py`.

- **The fold of a core (O026 §37) `[P + T]`:** with deep circles the core folds injectively and `e₃(C̄) = F(p̄)e₁(C̄)` at
  `h/2` — the core is a host for the twist `e₁(2P̄)`; holds on all 378 deep-circle members at 32 (cores `≤ 4` once antipodes
  are paired across both sign circles; the earlier "size-6 cores / collision alternative" was a pairing artefact, retracted).
  The member is a tower of fibre sets with two laws per level (fold law + carry law); square twists alone admit thousands of
  hosts at `n = 16`, so the carry law is load-bearing. Harness `experiments/o026ae_fold_of_core.py`.

- **The escape-digit law (O026 §38) `[P]`:** in `ℤ[x]/(x^h+1)` with `w = x−1`, `e₃(T) = Σ a_k w^k` (`a_k ∈ ℤ`) has
  `v_π = \min_k(k + h v₂(a_k))`; `w^h ≡ 2(1+w^{h/2}) \bmod 4`; with `m_k` the digits of `e₃(T)` in the group ring
  `(ℤ/4)[x]/(x^{2h}−1)` (where the fold *is* a ring hom), `a_k ≡ m_k + 2m_{k+h}`; `m_0..m_5` are lift-independent 4-fold
  data (multiplicities mod 8) — the angular carry; `R_{2h} = R_h[W]/(W²)`, `W = 1+x^h`, `e₃(T) = e₃(S) + W L(ε̂)` gives
  `m_{h+k} = \mathrm{wrap}_k + L(ε̂)_k`, the wrap being the top-bit carry of the triple sums; the Lucas telescope
  `e₃(A_j) = e₁(A_j)F(e₁(B_j))` at every rung; the digit split `f_e = P+Q`, `f_o = Q`. Three-term law
  `a_k/2 = m_k/2 + \mathrm{wrap}_k + L(ε̂)_k`. Measured: `\operatorname{rank} \operatorname{Im}L \bmod w^6 ≤ 2`, the
  angular carry is zero or inside `\operatorname{Im}L` on the whole census (the escape is the wrap), `d^*` is a function of the
  fold to `h/2`, `|S| ≡ 2 \bmod 4`. A finite reduction to conductor 16 was tried and retracted before commit (the wrap is
  not fold data). Closed forms: `e₂` is a unit, `(e₂)_3 = n₀n₃ + n₁n₂ = 0`, `L(x^t)` has digits 0, 1 zero and digit 2
  `= (e₂)_2 + t`, so `\operatorname{Im}L` leads at `\{2,4\}`; `d^* = 0 ⟺` an odd number of horizon-crossing triples.
  Wrap law: `P_T − N = ((1+w)^h − 1)Q` with `\mathrm{wrap}_k = Q_k \bmod 2` — the wrap is the carry quotient between the
  integer triple moments (Newton over `ℤ`) and the mod-`h` triple moments; no single functional certifies the deep
  members. Integer moment law: `\text{escape}_k = ⌊P_k/2⌋ + P_{h+k} + L_k` with `P_j = Σ_{\text{triples}}\binom{t₁+t₂+t₃}{j}` —
  the horizon enters only as the index shift. Triorthogonal dictionary (O026 §36 addendum 2): `v(e₁) ≥ 2^J` ⟺ the first `J`
  bit-columns of `S` are `J`-orthogonal, phase ⟺ the triple-sum bit-columns are totally orthogonal, Haah's towers = the lift
  tower, the born bound = a no-go for born towers. Harness `experiments/o026af_escape_digit_law.py`.

- **The cocycle ratio (O026 §39) `[P]`:** the digit split gives `c(a) = aE`, `y c(b) = bE`, `E = e₂(A) + y e₂(B)`, hence
  `b c(a) = y a c(b)` (`c(f) = f³ + σ₃(f)`). For a unit `f`, `r(f) = c(f)/f = F(f)(1 + f^{σ₃−3})`; `σ₃ − 3` kills `x` and sends
  `1 + w^k` to `1 + δ_k`, `δ_k ≡ x^{(k+1)/2}w^{k+1}`. Universality lemma: with a unique minimal term, `r(f) ≡ x^{v/2}w^v
  \pmod{w^{v+2}}`. Odd-halves theorem: both parity halves odd is impossible unless both cocycle depths sit at an exceptional
  depth `≥ 12` after a cancellation — so `|S_{odd}|` is even (the first two digits of the antipodal law) outside that case.
  Harness `experiments/o026ag_cocycle_ratio.py`.

- **The structural chain (O026 §40):** dichotomy `[P]`: `v(e₁(S)) = h/2` ⟺ `S` is a pure fibre set `P̄ ⊔ (P̄ + h/2)`, else
  `v(e₁) < h/2` (antipodal-law regime); every deep member measured is pure-fibre. Quarter-spine `[P]`: a lift is
  `T = T' ⊔ iT'` and `e₃(T) = (1−i)(σ₃(μ) − μ³)/3` with `μ = e₁(T')`, so phase ⟺ `p̄ ∈ K_n = \ker(σ₃ − 3)` on the units of
  `R_n` and `d^*(S) = \max_ε v'(γ(p̄) + F(p̄)ε̂ + σ₃(ε̂))`, `γ` the cocycle carry, a `σ₃`-twisted derivation on `K_n`.
  `K_n ⊇` rotations × subgroups-minus-a-point (the corpus's families); `|K_n| = n³/16` `[M]`, so the deep branch is
  polynomial and was enumerated completely at `h = 64` (2,016 members) and `h = 128` (16,320 members, 12,288 mixed, all
  `d^* ≤ 5`, spectrum `\{0,1,3,4,5\}`). Generator carries are universal in
  `n` `[M]`. Harnesses `experiments/o026ah_pure_fibre_kernel.py`, `experiments/o026ai_kernel_census.py`.

- **The kernel in closed form (O026 §41):** `K_n = ⟨x,\ 1 + e₁(2^iℤ/n)\ (i ≤ m−2),\ F^j(c_{n/2^j})\ (j ≤ m−4)⟩` with
  `c_n = x³ + w^{n−6} = \{3\} ⊔ 8ℤ/n ⊔ (8ℤ/n+2)` (membership `[P]`, generation `[M]` to `n = 128`); carries
  `γ(g_i) = F^i(x/(1+w+w²))`, `γ(c_n) = 1 + w² + w⁴ \pmod{w⁶}` `[P]`; Leibniz needs the product carry `δ` of the
  multiplication of base lifts `[P]`; the escape class of a pure-fibre member depends only on a finite type, so the born bound
  on the deep branch for all `h` reduces to generation, the `n`-independence identities, and a finite table `[M]`;
  max mixed `d^* = 5` on every generator pattern through `h = 512`. Mechanism: every generator carry is a unit, the
  survivor modulo the Jacobian is `w³ + w⁵` (the odd digits of the dense end's carry `x/(1+x+x²) = xw/σ₃(w)`), and the
  anomaly's depth for the degree-`k` cocycle is `2^{v₂(k−1)} − 2`, a unit exactly at `k ≡ 3 \pmod 4` `[M]` (`o026ak`).
  Harness `experiments/o026aj_kernel_generators.py`.

- **The antipodal branch (O026 §42):** `S = P ⊔ C`, fibres over `P̄` plus a core that is the law pair `\{r, r+d\}`
  (with `v(p̄) ≥ n − v`) or the law pair plus one quarter-turn pair `\{s, s + h/4\}` (with `p̄` a unit) `[M]`; phase ⟺
  (fold) `F(p̄)\bar c₁ = \bar c₃` and (carry) `c(p̄) + p̄\bar c₂ + \bar c₃ + \mathrm{wrap}(F(p̃)c₁) + \mathrm{wrap}(c₃) = 0` `[P]`,
  for a bare pair `c(p̄) = x^{2r+d}p̄ + x^rF(p̄)/w^{n−v}`. Enumerated by digit-lifting: 416/416 at 32; at 64 the branch has
  4,672 members, 2,560 new beyond every family, all `d^* ≤ 5`; with the deep branch a complete census at `h = 64` under the
  decomposition hypothesis, 6,688 members. Harness `experiments/o026al_antipodal_kernel.py`.

- **Triple angle and the two-rung law (O026 §43):** phase is the failure of Chebyshev's `T₃` for a sum mod 4, dark mod 8
  `[P]`; at the first odd rung the odd classes are fibres over a unit set `R`, the next rung sees a section of them as core,
  and its rung law is (fold) plus a carry equation *linear* in the new representatives `[P]`; at `v = 4` no configuration with
  `|R| = 3` is solvable (brute force over 33.5M patterns agrees), so the antipodal law there is a two-rung consequence `[M]`.
  Harness `experiments/o026am_two_rung_law.py`.

- **The third rung (O026 §44) `[M]`:** at `v = 8` two rungs leave 192 three-pair patterns alive; the third rung (§42's solver
  over 21 `R` × 4,096 section cores at `h = 64`) finds no member, so the antipodal law at `v = 8`, `h = 64` follows from three
  rungs of the fold-and-carry equations. Harness `experiments/o026an_third_rung.py`. Primitive/lifted dichotomy: the two-rung
  survivors are exactly the Frobenius-lifted `R`; primitive `R` die within six digits (harness `experiments/o026ao_primitive_kill.py`).

- **The structure theorem for the kernel (O026 §45):** `K_N = \{x^t(1 + Wδ) : δ ∈ R_n^{σ₃}\}`, `W = 1 + x^n` — every
  pure-fibre representative set is a rotation of one point plus full circles (`⊇` `[P]`, equality `[M]` to `N = 64`,
  `|K_N| = n·2^{2\log₂ n − 1}`); the deep branch has a one-point core, and the kernel is the approximate `χ`-eigenspace of the
  units whose tower has inverse limit `μ_{2^∞}`. Harness `experiments/o026ap_kernel_structure.py`.

- **The structure theorem proved, and the deep-branch born bound in closed form (O026 §46) `[P]`:** the circle carry is
  `γ(1 + W'δ) = β₁ + W'β₂ + δ² + σ₃δ + W'(δ³ + σ₃δ)` (`β_q` the carry sets of `×3` on the lifted circle), a lift is `c`-null iff
  the carry has even weight on every `⟨3⟩`-orbit, and each circle crosses the horizon an odd number of times
  (`2^{M−2}(2^{M−3} ∓ 1)`), so `K_N = \{x^t(1 + Wδ)\}` for **all** `N`. Modulo `w⁸` the carry is linear with
  `(γ₁, γ₅) = (a_+ + a_-, a_-)` and `\mathrm{Im}(1+σ₃) \bmod w⁶ = ⟨w²+w³, w⁴⟩`: every mixed pure-fibre member at every
  `h ≥ 64` has `d* ≤ 5` (`≤ 1` with one odd circle). The antipodal branch stays `[M]`. Harness `experiments/o026aq_structure_proof.py`.

- **The bare-pair antipodal branch in closed form (O026 §47) `[P` from §42's decomposition and depth law`]`:** with
  `p̄ = w^{n−v}q` the carry equation is `σ₃(q) = q + q²`, a linear kernel `Q_v = W_v·R_{v/2}^{σ₃}`, so a bare-pair member is
  `π^{−1}(U) ⊔ \{r, r+d\}`: full cosets over a union of circles of `ℤ/(v/2)` plus a law pair (160 at 32 = the census, 1,600 at
  64 = §42). The 16-fold term vanishes, the wrap term is `Γ(U)` — the deep-branch carry again — by the `q`-binomial valuations
  `E_k = w^{g(M − 2^{v₂ k})}·\text{unit}` and the wrap parity `λ(q^cE₃) = [c\ \text{even}]`, and `\mathrm{Im}L \bmod w⁶ ⊆ ⟨w²+w³, w⁴⟩`:
  every mixed bare-pair member at every `h ≥ 64` has `d^* ≤ 5`. Both branches are one family `π^{−1}(U) \triangle \{r, r+d\}`
  with one escape law. Open: the pair + quarter-turn family and core-boundedness. Harness `experiments/o026ar_bare_pair_branch.py`.

- **The pair + quarter family (O026 §48) `[P + M]`:** the fibre representative is a kernel element `x^t(1 + W'δ')` and the
  carry equation is affine-linear in `δ'`, so each admissible core gives an affine space of members: the top circle
  `\{n/8, 3n/8\}` always, then circles in level pairs up to level `J − 2` (measured to `h = 256`; 256 at 32 = the census);
  mixed members have `d^* ∈ \{0, 5\}` to 128. One exceptional shape at `v = n/4` (point and circles misaligned by `n/8`, `h = 64`).
  Every antipodal-branch shape under §42's decomposition is now a kernel, a linear kernel, or an affine space.
  Harness `experiments/o026as_pair_quarter_affine.py`.

- **The near-kernel and the fifth family (O026 §49) `[P + M]`:** letting the point and the circles rotate independently
  (`p̄ = x^t + W'x^uδ'`) exhausts the pair + quarter family to `h = 128`, and the misaligned members at 64 are exactly §20(d)'s
  fifth family. Sets phase to `n − c` digits have fibre representatives in the near-kernel `K_n(c)` = lifts of `K_{n/2}` with the
  affine condition `v(γ(g) + g²ε + σ₃ε) ≥ n/2 − c` `[P]`: a point plus near-circles (`D \triangle 3D` in the top `c` digits), or a
  non-rotation kernel element whose carry is cancelled to the top. The digits the lift freedom cannot reach are
  `0, 1, 3, 5, 7, 11, 15, 23, 31, …` (`2^k − 1`, `3·2^k − 1`): the odd shallow gaps and the exceptional depths. Core-boundedness
  is now a finite-depth induction (tolerance 6 → 3 → 1 → 0 down the octaves) over these linear objects.
  Harness `experiments/o026at_near_kernel.py`.

- **The pair + quarter family in closed form (O026 §50) `[P]`:** `e₃(S) = e₃(S₀) + W·z²\bar c₁F(δ)` exactly (`S₀` the six-point
  skeleton, `z = x^t`), the kernel of `δ ↦ z²\bar c₁F(δ)` on the invariants is the unions of residue classes mod `2^{J−1}` (single
  circles to level `J−4`, level pairs at `J−3, J−2`, the top class killed by disjointness), and the skeleton identity
  `e₃(S₀) = z²yV³(1+z²)` for `d = 2t+n`, `s = t+n/4` makes the base member with the fixed circle `\{n/8, 3n/8\}` phase at every
  conductor. §48's measured structure is a theorem; the family's escape and the exhaustiveness of the ansatz stay measured.
  Harness `experiments/o026au_pair_quarter_closed_form.py`.

- **Newton for the core, and safety in two statements (O026 §51) `[P]`:** the fold equation of an antipodal member is Newton's
  identity for its core, `σ₃(\bar c₁)/u = w^v(\bar c₁² + e₂(\bar C) + F(p̄))`; at `v = 2` it solves for the fibre representative from
  the core, and its odd part is §39's proportionality `c''c(c') = x\,c'c(c'')` for the core's halves. With §11's theorem (born bound
  for even halves of valuations `≥ 2`), case (I) is `v(e₁) = 2` and case (II) is `v(e₁) = 1`, so safety(3) rests on exactly two
  statements: (G1) every `v(e₁) = 2` member is a §50 pair + quarter member (no new pair-host, §27), and (G2) the even-split law at
  the exceptional depths. Harness `experiments/o026av_core_proportionality.py`.

- **The proof-chain audit (O026 §52):** with §2 (doubling), the mass theorem, §11 (both halves even with valuations `≥ 2`),
  §20(e)/§51 (case (I) is `v(e₁) = 2`), §27/§50 (`d^* = 0` on the pair + quarter family at every conductor) and §39/§49 (odd–odd
  members only at the exceptional depths), safety(3) is reduced to exactly two open statements: **G1**, every `v(e₁) = 2` member is a
  §50 member, and **G2**, no member has both halves odd. A counterexample to safety(3) must have `v(e₁(S)) ∈ \{1, 2\}`.
  Synthesis of the arc: `SYNTHESIS_SESSION_O026_46_53_20260904.md`.
- **G2 split (O026 §54):** an odd–odd member's halves are proportional units; if both are kernel elements the phase condition is
  `e₂(A) = x\,e₂(B)`, whose even/odd support split descends the tower and leaves only single points — **no odd–odd member with
  kernel halves** `[P + M, n ≤ 32]`. The remaining G2 stratum (a common exceptional depth) is unverified beyond `h = 32`. G1's
  core is not pinned by proportionality alone (2,048 pairs in `R_8`); the carry system decides. The chain does not close.

- **The odd/even split of the lift operator (O026 §57):** `L = (1+e₂)·(\ ) + (1+σ₃) + e₁F` with `σ₃(w) = w+w²+w³`; a
  nonempty phase member has mass `≡ 2 \pmod 4` (`E = 1+e₂` a unit forces `v(e₃) = v(e₁)`) `[P]`; the phase condition is
  exactly the pair of identities `c(a) = aẼ`, `y\,c(b) = bẼ` on the halves, `Ẽ = e₂(A) + y\,e₂(B)`, so one unit half is
  impossible and `α + β` is odd `[P]`; the proportionality identity constrains only the even digits and admits `(1, \mathrm{even})`,
  `(\mathrm{even}, 1)` only, with `(6,1)` dying at digit 7 `[finite]`; `\mathrm{Im}L \bmod w⁶` has the explicit rank-two basis
  `⟨w² + (E_4+1)w⁵, w⁴ + w⁵⟩` (resp. `⟨w² + w³ + (E_4+1)w⁵, w⁴⟩`) on the shallow stratum, so G1 is four carry functionals
  `[P]`; `\mathrm{Im}L \bmod w⁸` depends only on `S \bmod 8` with multiplicities mod 4, and the leads law `(2,4,6)` holds on the
  realised local vectors but on only half of all local vectors — a tower property, not level-local `[P + finite]`. The chain does not close.

- **The digit-0 kill as a carry (O026 §58):** `t_0 = [e₂ + e₂^*]_{h−v}` with `e₂^* = (1+w+w²)^v u^{σ₃−1} + w^{2v}u²` the
  `e₂` Newton predicts from `e₁ = w^v u`, and in pair coordinates `t_0 = κ_A + κ_B`, `t_1 = κ_B`, the carries of the two halves'
  identities `[P]`; on the shallow stratum the deep half carries `1` and the valuation-1 half `0`, so `d^* = 0` there — G1 is the
  one bit `κ_{deep} = 1` on every `(1, 2j)` member `[M, h = 32]`. The chain does not close.

- **The chain to the end (O026 §59):** links 0–5 audited; every shallow member seen (`h ≤ 128`) is a pair of odd difference plus
  `(n/16)·(ℤ/16 ∖ Z)`; G1 is that classification (equivalently the bit `κ_{deep} = 1`, equivalently the Hilbert-90 witness
  `H = e₂ + e₁²` failing to lift to `R_{2h}`), G2 is the Witt-digit equation `e₂(A) + y\,e₂(B) = a² + a^{σ₃−1}` for odd halves.
  Both live in the odd (label) digits that the proportionality identity does not constrain. The chain does not close.

- **The reverse direction and the conjecture (O026 §60):** an exact zero `e₃(T) = 0` over `ℤ[ζ_{2h}]` is a Newton eigenvector
  `σ₃(f) = f(f² − 3e₂)`, its `(f)` a `⟨3⟩`-stable ideal and `f² − 3e₂` a unit of relative norm 1 over `ℚ(√−2)`; it splits exactly
  into two signed pair-free halves with `σ₃(a) = a(a² − 3Ẽ)`, `σ₃(b) = b(b² − 3y^{−1}Ẽ)`. Reduced mod 2 and mod 4 this is §57–§58;
  the two directions meet at G1 and G2. **Conjecture (smooth domain):** for a cyclic `H` of 2-power order `≥ 8` and `T ⊆ H`,
  `T ∩ (−T) = ∅`, `|T| ≥ 3`: `e₃(T) ≠ 0` — no antipode-free subset of the smooth domain is a Newton eigenvector of `ζ ↦ ζ³`.

- **Both directions together (O026 §61):** an exact zero is a phase word lying in every prime ideal, so safety(3) follows from
  non-vanishing of `e₃` on phase words at any one prime ideal `[T]`. At the prime 3 — residue field `𝔽_{3^{h/2}}`, where
  `μ_{2h}` is the whole 2-Sylow subgroup and `ζ ↦ ζ³` is the Frobenius — no phase word at `h ≤ 16` has `e₁, e₂, e₃, e₄` or
  `e₅` in `𝔭_3` (0 of 156,160, 24 expected each; the residues cover every nonzero element), while at 7, 17, 31 and the split
  prime 97 phase words vanish at the random rate `[M]`. **Conjecture (3-adic unit law):** a phase word on the smooth domain of
  `𝔽_{3^{h/2}}` has `e₃ ≠ 0`; it implies safety(3) outright. Mechanism not derived; nothing beyond `h = 16`.

- **The verifier's direction (O026 §62):** the antipodal fold obeys the AIR `e_k(U²) = e_k² + 2(−1)^k Σ_{i<k}(−1)^i e_i e_{2k−i}`;
  the fold's kill target is the sextic `e₂e₄ + e₁e₅ + e₆` of the support, and one octave up the kill map itself is
  `F_ℤ(b) = y^{h/2}F₂(b) + (e₂e₄ + e₁e₅ + e₆)(T_b)` mod 2 in the carry-free ring `R_{2h}` `[P]` — the born bound is a mod-2
  statement on the elementary form. The plain fold of every phase word is an exact zero below the top rung except on the shallow
  (G1) stratum, where it keeps kill depth 2 `[M]`; the exact twist is the basis split, an AIR over the address tree.

- **The quarter-fold (O026 §65):** over `𝔽₃`, `x^h + 1 = (x^{h/2} + x^{h/4} − 1)(x^{h/2} − x^{h/4} − 1)`, so vanishing at the ideal
  above 3 is a quarter-fold of the coefficient vector with weights `(1,0,1,−1)`, `(0,1,−1,−1)` `[P]`; for `e₁` this says some sign
  word vanishes iff every quarter-orbit of the support has size 0 or 3, and **no phase shadow has a quarter-orbit of size 3**
  (censuses `h ≤ 32`, families 64) `[M]`; for `e₃` it is the `𝔽₉`-fold of the triple-sum distribution in each class mod `h/4`.

- **The 3-adic law on the mass-6 members (O026 §67) `[P]`:** they are `Q_j ⊔ {r, r+h/2}` with `r ≡ j + h/8 (mod h/4)`; the
  pair's leaf coordinate of `e₃` is `e₂(Λ_full)·e₁(Λ_pair)`, `e₁(pair) = ±ζ^r(1+i)` of norm 2 and `e₂(full leaf)` with `𝔽₉`-coordinate
  `±2`, so the kill target has a unit coordinate at 3 for every sign word. Mechanism: the factor 2 that phase demands comes from
  cyclotomic elements of norm 2, units at every odd prime.

- **The deep branch at 3 (O026 §§68–69):** full class configurations have trivial fold (`e₁² = 2e₂`, a Pell locator) and
  `e₃(F) = f³/2 − w(f)` with `w = (f³ − σ₃f)/3` the Frobenius carry at 3; a deep-branch member `F ⊔ P` has `p₂ = 0` and
  `e₃(S) = f³/2 − w(f) + (pf/2)(f+p)`, so its 3-adic unit law reads `w(f) ≢ f³/2 + (pf/2)(f+p)` mod the ideal above 3 `[P + M]`.
  The leaf lemma and corner theorem prove the law on every word of mass 6 and 10 `[P]`.

- **Teichmüller avoidance (O026 §70):** the deep branch is `π⁻¹(ker c)`; with signs `e₁(S) = (1+i)·G` for a quarter-lift `G`
  of `S̄`, `(1+i)^{q−1} ≡ −2 (mod 9)`, and `e₃(S)` lies in the ideal above 3 iff `G^q ≡ G (mod 𝔭₃²)`, i.e. iff `G` is Teichmüller,
  i.e. iff `e₃(G) ≡ e₁(G)e₂(G)` at 3 `[P]`. ~~**Conjecture:** a sum of `n ≥ 2` roots of unity of `μ_{2h}` with distinct residues
  mod `h/2` is never Teichmüller mod `𝔭₃²`~~ — **`[X]` REFUTED (O026 §71)**, see the next bullet; `n ≤ 3` stays proved
  (`w = (x₁+x₂)(x₁+x₃)(x₂+x₃)`), and the `h ≤ 16` exhaustion was blind (a quarter-lift there has `n ≤ 8`).

- **The refutation and the leaf collapse (O026 §71) `[X] + [P]`:** at `h = 32` exactly **2048** quarter-lifts are Teichmüller —
  two free orbits of `1024 = 64·16` under rotation × `⟨3⟩`, of sizes 13 and 16, each using `≥ 7` of the 8 leaves — and **none is
  phase**, so the deep-branch 3-adic law is now exhaustive at `h = 32`; more counterexamples at `h = 64` (`n ≥ 21`), none phase.
  The mechanism: `1 + ι^b ∈ μ₈` for odd `b` in `𝔽₉`, so mod 3 a two-point leaf **collapses to a root of unity** and
  `w(T) ≡ w(T*) + Σ ε_j ζ^{3τ_j}`, `ε_j ∈ {ι, ι³}` — whence a finite `𝔽₉` normal form, the halving criterion
  `w(T_e) = −y a_e a_o²`, `w(T_o) = −y⁻¹ a_e² a_o` (a meet-in-the-middle: level `2Q` from level `Q`), and two unconditional
  theorems: **a quarter-lift on at most three leaves is never Teichmüller** at any conductor. Harness
  `experiments/o026bi_teichmuller_refuted.py`. The corrected conjecture keeps the phase hypothesis, now known to be necessary.

- **The 3-adic unit law is false (O026 §72) `[X]`:** a 62-point pair-free **phase** word at `h = 64` — shadow `ℤ/64 ∖ {17,49}`,
  the full circle minus one antipodal pair — has `e₃ ∈ 𝔭₃` (and `e₃ ≠ 0`). So §61(c), §66(a)'s "the kill target has a unit leaf at
  3", target 5, and §71(c) all fall, and the **prime-choice route at the prime 3 is closed** (`\bar{𝔭}₃` too, by `σ₋₁`). The law is
  exhaustively TRUE at `h ≤ 32` — all 20,645,233,664 phase words — and at `h = 64` on all 16,777,216 sign words of the 1024
  mass-14 mixed members of the pair + quarter-turn family (the **shallow stratum**, none full-like), which are therefore all
  **safe** `[finite]`; decided by the mod-3 pair equations
  `e₃(T) = [e₃(A) + y a e₂(B)] + ζ[e₂(A) b + y e₃(B)]` as a meet-in-the-middle over the sign word `[finite]`. Twice now a census
  stopped one octave short of the first counterexample. Harness `experiments/o026bj_three_adic_refuted.py`.

- **Safety(3) on the full-like stratum, PROVED (O026 §73) `[P]`:** for `p₂(U) = 0`, `e₂ = e₁²/2` and Newton give
  `e₃(U) = 0 ⟺ σ₃(G) = G³ ⟺ w(G) = 0` **over ℤ**, `G` the quarter-lift. But `σ₃(G) = G³` forces `G^{3^{h/2}−1} = 1`, i.e. `G` a
  root of unity, while a quarter-lift of `n ≥ 2` points has exactly `n` non-zero coordinates in the basis `{ζ^u}_{u<h}`. So
  **`e₃ ≠ 0` on every full-like configuration, at every conductor** — three lines at the prime 3 for the stratum §§46–47 close at 2,
  and covering non-phase words too. Corollaries: the refuted law survives as a **sieve** (`w = 0 ⟹ w ∈ 𝔭₃`), and
  `e₃(T) = 0 ⟹ e₁(T) ∉ 𝔭₃` in one line. Harness `experiments/o026bk_fulllike_safety.py`.

- **The archimedean instrument (O026 §75) `[P]`:** over `ℂ`, for a pair-free `T` the `h` Galois embeddings satisfy
  `(1/h)Σ_τ|e₁|_τ² = |T|` exactly, and `e₃(T) = 0` is `2σ₃(e₁) = e₁(3p₂ − e₁²)`. Consequences, all in three lines each:
  **`e₂(T) ≠ 0` for `|T| ≥ 2`** (safety at rung 2); a second proof of §73 (`p₂ = 0` gives `2M ≥ M³`, so `M² ≤ 2 ≥ |T|`);
  the **flatness bound `‖e₁‖_∞² ≤ 3|T| + 2`** on any exact zero — which excludes 85% of configurations at `h = 64` and tightens
  with the conductor; and **both halves of an exact zero have size `≥ 3`**, whence the mass-6 floor. §60(c)'s "archimedean bounds
  are trivial on the `⟨3⟩`-orbit" is retired: the orbit closes, so `|e₁|` cannot grow around it.
  Harness `experiments/o026bl_archimedean.py`.

- **The Fourier density bound (O026 §76) `[P]`:** running §75's growth argument at both `⟨3⟩`-orbits of odd characters and reading
  Parseval twice gives, for every exact zero, `(|T| − 2)² ≤ (9h/4)·δ`, where `δ` counts the shadow points whose antipode is
  missing (`δ = 0` is the full-like stratum, where it returns §73). **Every pair-free `T` with `4(|T|−2)² > 9h δ` is safe.** It
  decides 56% of the `h = 32` phase shadows and **every mixed member of the constructible `h = 64` families** (3808 of 3808) —
  the born bound there was `[M]`. Vacuous on the shallow stratum (mass 14, `δ = 4` at `h = 32`), so G1 and G2 survive; the strong
  form needs a lower bound on `\min_τ |e₁|_τ`. Harness `experiments/o026bm_fourier_density.py`.

- **The mass bound (O026 §77) `[P]`:** multiplying §76's pointwise inequality `F(c)³ ≤ 3F(c)|P(c)| + 2F(3c)` by `F(c)` **before**
  summing removes the division that §76(e) said needed an unavailable lower bound on `\min_τ|e₁|_τ`; what is left is
  `Σ_cF(3c) = Σ_cF(c)`, bounded by Parseval. The result is `(|T| − 2)² ≤ 9δ` — a factor `h/4` sharper than §76 — hence
  **every exact zero has `|T| ≤ 12`**. With the mass law (`|T| ≡ 2 mod 4`) and §75(e) (`|A|,|B| ≥ 3`) the mass is **6 or 10**, and
  §22 (an odd–odd phase member needs both halves `≡ 1 mod 4`) kills mass 6 outright: **safety(3) is now a statement about mass 10
  with half-split `(4,6)`, `(5,5)` or `(6,4)`.** Harness `experiments/o026bn_mass_bound.py`.

- **The even half-split is impossible (O026 §78) `[P]`:** at `(4,6)` the duality `e_k(X) = y^{ΣX}e_{m−k}(X)^*` turns the pair
  equations into "`e₂(B)` is a root of unity" and "`B = m − B`"; but a symmetric pair-free `B` of size `2ρ` has
  `v_0(e₂(B)y^{−m}) = ρ` (no pair sum lands on `0` or `h/2`), and a real root of unity has constant coefficient `±1`. So `(4,6)`
  and its mirror `(6,4)` are out, and **safety(3) is the single statement: no pair-free 5-sets `A, B ⊆ ℤ/h` have `e₁(A)e₁(B)^*`
  a root of unity** — the `(5,5)` case, i.e. G2 at one mass. Exhaustively true at `h = 16, 32, 64` `[finite]`.
  Harness `experiments/o026bo_mass_ten.py`.

- **SAFETY(3) IS PROVED (O026 §79) `[P]`:** the last surviving case is mass 10 with `|A| = |B| = 5`, where §78(e) makes the two
  pair equations the single relation `a b^* = y^k`. Transporting it by `σ₃` — using Newton in each half, `σ₃(a) = a(a²−3Ẽ)` and
  `σ₃(b) = b(b²−3y^{−1}Ẽ)` — gives `u_A u_B^* = y^{2k}`, and substituting `b^* = y^k/a` collapses to
  `Ẽ^*·a·σ₃(a) = −Ẽ·y^{2k−1}`, hence **`|a_c|·|a_{3c}| = 1` at every embedding**. So `N = a a^*` satisfies `N σ₃(N) = 1`, is
  fixed by `⟨9,−1⟩` (index 2 in `(ℤ/h)^×`) and by `−1`, and therefore lies in **`ℤ[√2]`** — with trace `2|A| = 10` (the mean
  identity) and norm 1. That needs `v² = 12`. Contradiction. The argument is mass-specific: at `|A| = 3` it asks for
  `N = 3 + 2√2 = (1+√2)²`, which exists (and exactly six pair-free 3-sets realise `|a_c||a_{3c}| = 1` at every `h` tested), so
  `(3,3)` is killed at the prime 2 instead — by digit 1 of the even pair equation, which is identically `1` when both halves are
  `≡ 3 mod 4`. **Theorem: for every `h = 2^m ≥ 4`, no `T ⊆ ℤ/2h` with `T ∩ (T+h) = ∅` and `|T| ≥ 3` has `e₃(T) = 0`.** G1 and G2
  are not solved — they are bypassed, §77 having left them only finitely many masses to defend. Harness
  `experiments/o026bp_safety3.py`.

- **The general rung (O026 §80) `[P]`:** `e_j(T) = (E_j) + ζ(O_j)` with `(E_j) = Σ_{r≡j(2)}y^{(j−r)/2}e_r(A)e_{j−r}(B)` and
  `(O_j)` the complementary sum — and **rung 3 is the only rung at which both are binomials**, which is precisely why §§78–79's
  divide-by-the-conjugate move worked there. Two theorems survive to every rung: **both halves have size `≥ 3`** (Theorem A —
  `|A| ≤ 2` collapses the odd-`r` equation to `e₁(A)e_{j−1}(B) = 0`, against safety(`j−1`); this is §75(e) in one line), and
  **`|A| = 3` forbids `|B| ∈ {2j−2, 2j−4}`** (Theorem B — duality makes `|e₁(A)| ≡ 1`, so `e₁(A)` would be a root of unity, but a
  pair-free 3-set gives it exactly 3 coordinates). Also the **Parseval hierarchy** `Σ_c|p_{2^a}(c)|² = (h/2)D_a`, `D_a` the
  antipodal deficiency at level `a`: §75(a) and §76(b2) are its rungs 0 and 1. Harness `experiments/o026bq_general_rung.py`.

- **The two statements called safety(3), and Crystalline (O026 §81) `[audit + P]`:** §79 proved **ℤ-safety(3)** (`e₃(T) ≠ 0`
  over `ℤ`, `SAFETY.md` §0). The elementary form of `SAFETY_CHAIN` §0 — the triple-sum count never `h`-periodic **mod 4** —
  is strictly stronger and is what the two-digit Crystalline (`𝔽₂[w]/(w^n)` and `ℤ/4`) needs for binding at the ramified place;
  it is `[T-enum]` at `h ≤ 16` (all 156,160 sign words of the 40 phase supports killed at digit 1), `[M]` at 32, open above.
  **Depth-`k` corollary:** `|M_s − M_{s+h}| ≤ C(h,3)`, so with `2^k > C(h,3)` a mod-`2^k` zero is an exact zero: a record
  carried to `⌈\log₂(C(h,3)+1)⌉ ≤ 3\log₂ h` digits binds from §79 (one machine word per coefficient). At the deployed prime,
  binding = ℤ-safety(3) (proved) + the TIV certificate (per prime, not run). **Rung-`j` mass bound:** Hölder on Newton–Girard
  with `Σ_c|p_ℓ|² ≤ κ_ℓ h n` gives `|T| ≤ C(j)` independent of `h` (`12, 57, 483, 5581` at `j = 3…6`), §80(g) made rigorous.
  Harness `experiments/o026br_two_statements.py`.

- **The general chain, read three ways:** `THE_GENERAL_CHAIN.md` — four links on the smooth domain (flatness, the Galois
  eigen-law, the mass bound at every rung, the finite step), then the same chain as the prize's safety half, as Crystalline's
  binding at two / `3\log₂h` digits / the deployed prime, and as FRI soundness beyond Johnson; one ledger table.

- **The chain simplified and generalized (O026 §82) `[P + finite]`:** the mass bound is Newton–Girard + Parseval of the
  dilates + Hölder, with **no Galois action** (Galois enters only the endgame). Parseval is the Ramanujan identity
  `Σ_c|p_ℓ(ω^c)|² = nφ(N) + Σ_{s≠t}c_N(ℓ(s−t))`, valid at every conductor, so `e_j(T) = 0 ⟹ |T| ≤ C(j)` for every
  `j`-flat `T ⊆ ℤ/N`. At `N = p^a`, **fold-injective** sets (one point per coset of `(N/p)ℤ` — pair-free at `p = 2`) are flat
  with `κ_ℓ = p^{\max(v_p(ℓ)−1,0)}`, so `C_p(3) = 12` at every prime, and Lucas (`e_j = 0 ⟹ p | C(n,j)`) gives
  **safety(`j`) for fold-injective sets in `ℤ/p^a`, all `a`, for every prime `p > C(j)`** — rung 3 at every `p ≥ 13`.
  Exhaustive at `N = 9, 27, 25`, none found at `81, 125, 49`; open at `p = 3, 5, 7, 11` (masses listed). Negative result:
  the archimedean bound does not descend into the halves. Harness `experiments/o026bs_general_conductor.py`.

- **The theorem in the group ring (O026 §83) `[P + finite]`:** the general object is a finite abelian `p`-group `G`, a set `T`
  on which `x ↦ px` is injective, and the question whether the triple-sum count is periodic under a subgroup. **It fails
  outside `p`-groups**: `\{2,5,7,8,9,16\} ⊆ ℤ/20` is pair-free and gon-free with a 10-periodic count — the `(3,3)` split
  realising §79's Pell relation in `ℚ(\sqrt5)`; at 20 the gon-free zeros are exactly `(3,3)` and `(4,4)`, the cases the
  prime 2 kills on smooth domains. **Coefficient bound**: `M_u ≤ n(n−1)/6`, attained up to `4/3` by the interval
  (`C(n/2,2)`); the linear conjecture is false; `2\log_2 h − 2` digits bind. **Non-cyclic 2-groups**: mass `≤ 12` in every
  abelian 2-group (Theorem A), a resolving character reduces to §79 (Lemma B), `ℤ/2^k × (ℤ/2)^r` proved (Theorem C); open
  where two factors have order `≥ 4`. **Records are one transform**: `e₃ = (p₁∗p₁∗p₁ − 3p₁∗p₂ + 2p₃)/6` in `ℤ[G]`.
  Harness `experiments/o026bt_group_ring.py`.

- **The fold induction at an odd prime (O026 §84) `[P]`:** split `T` by residue mod `p` into `p` halves `T̃_r ⊆ ℤ/p^{a−1}`;
  `e₃(T) = Σ_ρ ζ^ρ E_ρ` with `E_ρ = Σ_R y^{c(R)} Π e_{m_R(r)}(T̃_r)` over residue multisets `R` with sum `ρ` (carry `c`).
  Shadow law (`y ↦ 1`), descent, and single-term kills (safety(1), (2), and induction on `a`) prove **safety(3) for
  fold-injective sets in `ℤ/p^a` for every `p ≥ 7`**; `p = 5` is left with four residue patterns and `p = 3` with fourteen,
  all binomial-to-quintic groups, `p = 5`'s containing a root-of-unity `e₂` of a 5-set (§78's entry point). Harness
  `experiments/o026bu_odd_prime_induction.py`.

- **The uniform endgame (O026 §85) `[P]`:** every endgame kill has one shape — a unit relation against a counting or energy
  identity. Lemma A: `e_k(X)` a root of unity ⟹ `C(|X|,k) ≡ 1 \pmod p`. Lemma B: `1 = |u₁ḡ + u₂|g|²|` ⟹ `|g| ≤ φ`, against
  `Σ_c|e₁(X)|² = |X|φ(M)`. Lemma C: `Σ_c|e₁(D)|^{-2} = (M/3g)φ(M)` for a 2-set at `p = 3`. They kill `(0,1,1,5,5)`,
  `(0,1,5,5,1)` at `p = 5` and `(1,2,8)` at `p = 3`; the singleton patterns at `p = 3` all reduce to `e₁(T₁)e₁(T₂) = y^{-1}`.
  Left: two patterns at `p = 5`, thirteen at `p = 3`. Harness `experiments/o026bv_endgame_lemmas.py`.

- **SAFETY(3) ON EVERY CYCLIC `p`-GROUP (O026 §86) `[P]`:** at the ramified prime `E_ρ \bmod π^p` is a function of the
  residues mod `p` of the halves alone (Lucas), so the remaining patterns are finite checks: twelve `p = 3` patterns die
  mod `π³`; `(3,3,4)` survives only with `T₀, T₁` in single classes and `T₂` two pairs, and dies at the mod-9 split (a
  single-term group with class sizes `≤ 3`); both `p = 5` patterns die mod `π⁵`. **Theorem: for every prime `p` and every
  `a`, no `T ⊆ ℤ/p^a` on which `x ↦ px` is injective, `|T| ≥ 3`, has `e₃(T) = 0`.** The 2-power case is §79; every other
  prime is Lucas at `p` plus the fold. Harness `experiments/o026bw_ramified_digits.py`.

- **The self-similarity lemma, true form (O026 §87) `[P + C]`:** the **jet principle** — `ζ ↦ x` is a ring map
  `ℤ[ζ_{p^a}] → F_p[ℤ/p^m]` for `m ≤ a−1`, so an exact zero makes every reduction `T \bmod p^m` silent, and at `m = a−1`
  the reduction of a fold-injective `T` is a **set**. Silence depends on `f = e₁` only (`6e₃ = f³ − 3fσ₂f + 2σ₃f`, `p ≥ 5`),
  propagates by Frobenius (`p_{pk} = p_k^p`), forces `p ∤ n`, and its first three digits are in closed form (mass `≡ 2`
  is the odd analogue of `n ≡ 2 \pmod 4`). **Odd-phase conjecture:** no set of size `≥ 3` is silent in `F_p[ℤ/p^m]`, `p`
  odd (millions of sets checked, none; at `p = 2` the phase members are the silent sets). With it, safety(3) on every
  cyclic `p`-group is four lines, and the same lines run at every rung and every abelian `p`-group. Harness
  `experiments/o026bx_jet_principle.py`.

- **Synthesis of §§81–87:** `SYNTHESIS_SESSION_O026_81_87_20260905.md` — the theorem with no roots of unity (a triple
  count is never `p^{a−1}`-periodic on a fold-injective set of a cyclic `p`-group; sharp at `ℤ/20`), the four primitives
  (translation, dilation/Frobenius, reduction/jet, Lucas), the chain by primitive, why 2 is the hard prime (termination is
  false there), where TIV appears (the three characteristic-zero inputs die mod `ℓ`), the band equation, and the four
  remaining statements in elementary words.

- **The arc lemma (O026 §88) `[P]`:** a set inside an arc of length `< N/(2j)` has `e_j ≠ 0` at every conductor and every
  rung, with no other hypothesis (the largest subset sum is unique and gons span `≥ N/2`). Silent sets are therefore
  incompressible under every unit dilation — flatness in elementary form. Pigeonhole compression needs `N ≳ (2jp)^n` and is
  not a proof route; termination at odd `p` is the mod-`p` shadow: *no set is flat mod an odd prime*. Harness
  `experiments/o026by_arc_lemma.py`.

- **The structure of silence at an odd prime (O026 §89) `[P + finite]`:** at `p = 3` multiplicity beyond mod 3 matters
  (`e₃ = e₃(a \bmod 3) + Σ⌊a/3⌋x^{3u}`), which is the whole `(3,3,4)` mechanism; the level-1 silent multiplicity functions
  are classified (`p = 3`: trivial only; `p = 5`: `1 + μ³ − μ⁴` and one more; `p = 7`: one); the leading-digit laws
  `L₁(w) = 2·3^w − 3·2^w`, `L₂(w) = 2(3^w − 3·2^w + 3)` constrain `v(f − n)`; at level 2 fibres of size `< p` have unit
  `e_k` and the full fibre contributes `(1, −½, ⅓)ν` in the socle. A proof of termination is a valuation-filtered induction
  whose exceptions are exactly the level-1 list. Not proved. Harness `experiments/o026bz_termination_structure.py`.

- **Silence is a digit system (O026 §90) `[P + finite]`:** digit `k` of `Φ(n+g)` equals `L_n(k)·g_k + R_k(\text{lower})`
  with `L_n(k) = 3n(n−1) − 3n·2^k + 2·3^k` mod `p` — the spectrum of the linearized Newton operator is a sum of geometric
  sequences, and silent records are Hensel-lifted from its kernel (at rung `j`: `Σ_ℓ c_ℓ ℓ^k`). Level 1 is unobstructed:
  `p^{|K₁|} + p^{|K₂|}` silent functions (50, 56, 1342, 2366 at `p = 5, 7, 11, 13`). Level 2 at `p = 5` is classified by a
  depth-first search over the free digits (3125 + 46875 functions); the only `0/1` ones are singletons and pairs, so
  **no set of any size ≥ 3 is silent in `F₅[ℤ/25]`**. Harness `experiments/o026ca_digit_system.py`.

- **The trigonometric picture (O026 §91) `[P]`:** flatness is the law of cosines averaged over dilations; the `(3,3)` split
  is two inscribed triangles whose resultants are inverse-conjugate up to a rotation, `a\bar b = −y^{ΣA−ΣB−1}`. The
  **silver triangles** `\{0,h/8,h/4\}`, `\{0,3h/8,6h/8\}` of the `2^m`-gon (resultants `1 ± \sqrt2`) satisfy the moduli and
  fail the phase by an odd power of `ζ_h`; the **golden triangles** `\{1,4,8\}`, `\{2,3,4\}` of the decagon satisfy both
  (the conductor-20 zero). **Parity proof** of the `(3,m)` kills, `m ≡ 3 \pmod 4`, at 2-power conductors: the pair equation is
  a vanishing sum with `+1` coefficients, so its exponents pair antipodally with even totals, but the total is odd. Harness
  `experiments/o026cb_trigonometry.py`.

- **The Pell step, uniform (O026 §92) `[P]`:** a fold-injective `k`-set with `|a_c||a_{3c}| = 1` at every embedding has
  `N = a\bar a` a unit of relative norm 1 in the fixed field of `⟨9,−1⟩` with trace `2k`. At `2^m` the field is `ℚ(\sqrt2)`
  and **`k` is a Pell number** (`1, 3, 17, 99, …`): `(5,5)` dies because 5 is not one, `(3,3)` survives only as the silver
  triangles. At `p ≡ 3 \pmod 4` (3 primitive) the field is `ℚ` and `k = 1`; at `p ≡ 1 \pmod 4` it is `ℚ(\sqrt p)` and
  `k² − pv² = 1`. Uniform in the mass and the prime power. Harness `experiments/o026cc_uniform_pell.py`.

- **The band theorem, stated once:** `THE_BAND_THEOREM.md` — tower, section, record; Theorems A (energy), B (counting),
  C (the fold at odd `p`), D (the 2-power endgame), E (sharpness at 20), F (the jet principle), and the Main Theorem:
  for every prime power, a section with `≥ 3` points has `e₃ ≠ 0`. §93 corrects the rung-2 remark: at `p = 2` silent sets
  exist at every rung (`h = 16`), so the field route is necessary there at every rung.

- **The parity sieve (O026 §94) `[P]`:** every pair equation at every rung is a vanishing sum with `+1` coefficients, so
  at 2-power conductors its term count and exponent total are even. At rung 3, on both equations, it kills every `(3,m)`
  split with no digits; at rung 4 it is the first uniform constraint (233 splits left below the crude bound 57). Harness
  `experiments/o026cd_parity_sieve.py`.

- **The geometric proof at 2-power conductors (O026 §95) `[P]`:** energy (`n ≤ 12`), Kummer, the parity sieve (every
  `(3,m)`), the unit-vector count after the `|A| = 4` collapse (`(4,4), (4,5), (4,8)`), the symmetric hexagon (`(4,6)`), and
  Pell (`(5,5)`) kill every rung-3 split but `(6,6)`, which still needs the 2-adic mass law. Harness
  `experiments/o026ce_geometric_proof.py`.

- **What would prove the prize; the joint rung; the core lemma for pencils (NS1001 §§1–20, `notes/PRIZE_PROOF_NS1001_20260906.md`) `[P]`+`[D]`+`[T]`:** the endgame chain E0–E4 (exact rung, attack mod a finite count, the ineffective transfer, the characteristic-0 statement (B), no effective route to a named prime); the fibre function transports by `Q_{U'} = (V_CQ_U) \operatorname{div} V_{C'}` and is constant on null supersets; a family with prescribed certificates is realizable iff its `Γ`-stable syzygies exceed `a|ℱ| − 2hi`, so every census-bearing family is an excess intersection and the only known excess is the fold; through any null `(k+1)`-set the cliques are the large fibres of one rational function `R_U = −(f_1 \operatorname{div} V_U)/(f_2 \operatorname{div} V_U)` on the polygon, at most `⌊(t+a−1)/(a−1)⌋ = 63` per null set, attained by the periodic family whose `R_U` is fold-invariant (fibres = cosets of `μ_M`), with the exact identity `\#P_a·C(k+a,k+1) = Σ_U Σ_γ C(|R_U^{-1}(γ)∪ν_U|, a−1)`; the smooth domain enters once, as the subgroup whose cosets are the fibres, and safety says fold-invariance is the only source of large fibres; in elementary form, a pencil colours each `(k+1)`-subset by `[f_1[U]:f_2[U]] ∈ ℙ^1` (divided differences) and `γ` is bad iff some `(k+a)`-set is monochromatic of colour `[−γ:1]`, the safety half being a Ramsey-type count for that structured colouring; the first all-pencil census (`n = 8`) shows small-field accidents above the periodic family and no extension-field excess; the number of pierced sets is upper semicontinuous and "every pencil has ≤ B pierced sets" is one first-order sentence, so a characteristic-0 proof gives the safety half over `𝔽_p` for all primes beyond an ineffective `P_0(n,k,a)` (the ideal-dependence of the answer point is a small-prime phenomenon; the residual is O2ℤ counted by sets plus its affine-space extension for interleaved codes); for quadratic pencils the certificate is a Möbius function of the cross-ratio product and the designed families' `𝔽_p`-fibres are a knapsack count `M_p` in the log-lattice, twin of `N_p`; the MCA bad set at rung `a` equals the exact-rung certificate set for every pencil over every field (agreement sets larger than `k+a` add nothing, by gluing joint codewords across `(k+a)`-subsets); the safety half quantifies over `𝔽_p`-words with no lift to `ℤ[ζ]`, so every Galois/vanishing-sum argument covers cyclotomic pencils only; distinct certificates of a pencil are `(a−a_0)`-separated with `a_0` the joint rung (O026 §126(c) needs `a − a_0`; hidden-codeword pencils are `a_0 = a−1`, free-row pencils attain `a_0 = 1`); same-certificate sets at distance `s ≤ a` share a core pierced at rung `a+s` and every `t`-set through it is in the fibre, over every field; the only field-free rung is unique decoding; the safety half is a property of the prime ideal with no feasible certificate (a generalized weight of a code of length `2^{251.5}p`) while the attack has a `2^{84}` one; the resolving statement is a subspace-design theorem over `𝔽_p` at exponential family size, not in the literature; designed twists above level one need rank-one polyphase residues mod the quadratic, which no 4-point level-2 twist has and an 8-point one has only under two ring identities, so the designed census at 8193 is pinned at `≈ 1.25·C(128,62)` and the attack side cannot move the answer point by design. **The prize is not proved.** **§20 (reciprocity):** in the affine branch (distinct block products) the pencil is `\{F̂ + (−1)^MωF̂^*\}` indexed by the block product and the fibre function `ρ = ±X^sG/G^*` preserves the unit circle; `E` constant forces cosets by the derivative; antipodally closed fibres force `ρ ∈ ℂ(X^2)` exactly, so the fold tower is exact and block rigidity in the affine branch under tiling reduces to `s ≠ 1` at each level; `M = 2` is Poonen–Rubinstein (at most 3 diagonals of a `2^m`-gon concur off-centre), i.e. the strong antichain; general `M` is a Poncelet-tiling statement, open. The prize is not proved.

- **The `mod 4` law (NS1003 §126) `[P]`+`[T]`+`[D]`:** for every `h = 2^k ≥ 4`, every wall `V_d = [0,h)∖\{0,d\}`, every
  section `T` and every layer `j`, with `a = v_2d`: `v(e_j(T)) = 0` for `j` even, `= 2^a` for `j ≡ 1 \bmod 4`, `> 2^a`
  for `j ≡ 3 \bmod 4`. Three quarters of every wall's layers are nonzero by one closed form — no corner, no `d`-cases,
  no census. The engine is ORCH's Theorem 41 (2026-08-30): odd power sums are one Galois orbit and sit at `v(e_1)`,
  even ones lie in the index-`2` subring and are deeper, so Newton's `(j+1)/2` surviving terms decide and `(j+1)/2` is
  odd exactly for `j ≡ 1 \bmod 4` — *the parity of a count of Galois conjugates*. Its hypotheses (`u/2−2 = h−2 = |T|`,
  `h−2` even, pair-free ⟹ non-lift) are the wall-pair shape verbatim. New here: `v(e_1) = 2^{v_2d}` in three lines
  **at the corner too** (`e_1 = 2/(1−ζ) − (1+ζ^d) − 2Σ_Fζ^c`, valuations `h−1`, `2^a`, `≥ h`, unique minimum), which
  closes the corner column `d = h/2`, `j ≡ 1 \bmod 4` — §120's domination excludes it by hypothesis and §125's
  isosceles law has an empty exterior there. §125's `2^a(2^b−1) = 2^a+⋯+2^{a+b−1}` is one term per level of descent,
  the corner being the tower running out of levels. Open set: corner triples with `j ≡ 3 \bmod 4` and `j ≥ 7`
  (`0.000834\%` of layers at `h = 2^{20}`, **empty at `h = 8`**); `safety(3)` is its first member and is closed by
  O026 §79(c) — not an instance of any row proved here.
- **The tower factorisation of a wall record (NS1003 §125) `[P]`+`[T]`+`[X]`+`[D]`:** sorting the circle by `v_2(c)` splits
  the record polynomial into one transversal per level, `P_T(X) = ∏_{i<k} G_i(ζ^{2^i}X)`, with **exactly one deficient
  level** (`i = v_2 d`) and the removed class `0` as the bottom of the tower — the reason the tower has `k` levels and not
  `k+1`. **Every** transversal is rigid, `v(e_r) = h − 2^{v_2 r}` for all `2^h` lift patterns (§115's half-circle law is the
  ground; a flip is a Blaschke factor costing an octave, so the ultrametric pins the profile), so each tower factor is a
  binomial to depth `h/2` and a one-deletion record polynomial is a **Thue–Morse polynomial** there, sharply. The corner
  `h | d(j+1)` is the intrinsic containment `{0,d} ⊆ Λ_{v_2(j+1)}`: the layer names a ball of the 2-adic tree and the corner
  is the wall lying inside it. Off it the ultrametric isosceles law (a point outside a ball is equidistant from all of it)
  makes §120(c)(ii)'s value one product, `#ball × distance = (2^b−1)·2^a`, for every section. Inside it the record factors
  self-similarly, `P_T = P_sub · ∏_{p≥b} H_p`, with `P_sub` the same wall problem on the subgroup — deepest case `b = k−1`,
  so **the self-dual middle layer is not a special case but the extreme of one mechanism**. Primitive form of `(K1)`: with
  `f_i` units summing to zero, *no proper prefix of a vanishing sum of `h` units vanishes*. Four corner models retracted
  with explicit witnesses (tree-distance sums; ball-lifts-only; ball lifts plus shell parities; the self-similar recursion
  `V = (a+b−k+2)2^{k−1} − 2^a`, refuted by a depth-49 section at `h = 32`, `d = 16`, `j = 7` where `V = 48`). Why the corner
  becomes a census: inside the ball the valuations tie, and over the residue field `𝔽_2` a tie can only be broken by a
  parity. The prize is not proved.

- **(K1) is a vanishing sum of roots of unity (NS1003 §124):** the Walsh coefficients of §123 are the roots themselves, so
  `e_j(T_x) = Σ_{|S|=j} ζ^{σ(S)} ∏_{s∈S} x_s` is a sum of `C(n,j)` roots of unity of 2-power order `2h`. By Lam–Leung a
  vanishing sum of `2`-power roots decomposes into `{w, −w}` pairs, giving a **complete criterion**:
  `e_j(T) = 0` iff `N_a = N_{a+h}` for the subset-sum counts `N_a = #{S : |S| = j, σ(S) ≡ a mod 2h}`, iff `(1+q^h)` divides
  `Σ_a N_a q^a`. Exhaustive at `h = 8` over all 2 240 triples, sampled at `h = 16`. The ring, the valuation and the rungs all
  drop out of the statement, and **§28's Lucas criterion becomes a corollary** because balance forces `C(n,j)` even.
  Sharp form of what is left: the full circle is balanced, so (K1) says deleting two points breaks the balance for every
  sign choice. `[P]`+`[T]`+`[D]`.
- **The flip cube (NS1003 §123):** a flip is a unimodular Blaschke factor, `E_{T'} = E_T·(1−ζ^sX)/(1+ζ^sX)`, so exactly
  `e_j(T') = e_j(T) − 2ζ^s e_{j−1}(T∖{s})` — one flip costs one factor of 2, i.e. one octave, which is where the rungs come from.
  Euler's identity closes the loop, `Σ_{|G|=t} ζ^{ΣG} e_{j−t}(T∖G) = C(j,t)·e_j(T)`, the same self-reference that closes §122,
  with **Lucas deciding which rungs are silent**. Hence `Σ_s e_j(T^{(s)}) = (n−2j)·e_j(T)` for every section: **the record is a
  Walsh eigenfunction of level exactly `j`** on the flip cube (full transform at `h = 8`; eigen-equation at `h = 16, 32`).
  So the `2^{h−2}` sections are one homogeneous function pinned by its `C(n,j)` coefficients, the ladder's `c_G`, and `(K1)`
  stops being a census. Level = rung = octave, and the archimedean profile is flip-invariant. A level-`j` function can still
  vanish, so this is not yet `(K1)`. `[P]`+`[T]`+`[D]`.
- **The profile, derived (NS1003 §122):** freeing the base point turns the whole thing into one theorem,
  `Ψ(a,B) = Σ_{s ⊆ M} 1/[a+s] = u^{M−2}·[M+2a]·(unit)` for odd `a`, with `M+2a` the mirror sum of a complementary pair.
  Bases `τ = 1, 2` are exact; the induction step is **self-referential** — shifting the base perturbs each quantum integer at one
  level, `[x+b] = [x](1+ε_x)` with `ε_x = u^b + u^{b−1}/[x]`, and the even number of submasks makes the total perturbation
  `u^{b−1}·Ψ(a,B)`, the object itself — which forces `ord(U(a,B)+U(a+b,B)) = b`; the carry case closes by Lucas.
  Hence **`f(m) = m + lowbit(m+1) − 5` for odd `m`, proved**, and with §121 every constant of §114's corner law.
  The even step is the same Frobenius identity in characteristic zero, `c_s² = c_{2s} − 2c_s`, the discarded term being the
  second branch of the min; its unperturbed part is the full circle, whose displaced records are binomial coefficients.
  One link is left underived: `v(D_i) = v(ẽ_{2i−1})`. `[P]`+`[T]`.
- **The constants broken down (NS1003 §121):** every corner valuation is `(2^{\min(k,a+b)} − 2^a) + 2^a + \min_n(n·2^a + f(2^b−1−n))`.
  The first bracket is the **comb part**, proved from §113's `D0` law read at every lower conductor (the record vanishes at conductor
  `2^e`, where the set is a coset union minus two points, exactly for `a < e ≤ \min(k,a+b)`), and it is sharp off the corner, where it
  equals §120(c)'s exact value. The wall enters only through its step `2^a`. The rest is one `h`-independent integer sequence
  `f(i) = v(ẽ_i([1,h))) − h`: `f(2^c) = −2^c` (proved from a submask count on the half-circle records), `f(3·2^c) = 0`,
  `f(2^c+2^e) = 2^c − 2^{e+1}`, `f(i) ≤ 2i − 4` with equality at `i = 2^b − 1`. **The `−6` of §114 is `f(2^b−1) − 2^{b+1}`, one
  constant of that sequence.** `[P]`+`[T]`+`[D]`.
- **Rungs, folds, and the Merkle tree (NS1003 §120):** rungs are levels of the value tree, folds levels of the position tree,
  dual under the Kummer pairing. The fold is the norm of `X ↦ −X` and forgets the section in one step:
  `E_T(X)E_T(−X) = (1−X^{2h})/((1−X²)(1−ζ^{2d}X²))` for every section of `V_d` (proved); coefficientwise
  `e_j(T)² = (−1)^j([j+1]_{ζ^{2d}} − 2Q_j(T))`, so `(K1)` holds by domination for every `(d, j)` with `h ∤ d(j+1)` (one line)
  and `v(e_j) = h/2 + v(Q_j)/2` for `h | d(j+1)` (rung `t` of the record = rung `2t` of the fold's form). The Galois tree is
  the Merkle tree: root `N_ℚ(e_j(T)) ∈ ℤ` with `2`-part `2^{v(e_j)}` (the ladder) and odd part `(E4)`; in `𝔽_257` the
  dilate `55·V` of the antipodal ground at conductor 128 has a vanishing middle record. `[P]`+`[T]`+`[D]`.
- **The disk (NS1003 §119):** the position tree (balls = cosets = the banked coset tilings; combs = boundary tilings;
  sections = transversals of the fibres) and the value tree (balls = residue classes), linked by the atom as horofunction;
  the horoball rule — a section is deeper than the ground iff its flip sum enters the ground's horoball (proved); the
  flip-sum floor `3h/2 − 2`. Transversality = a tiling of the cube with a dominating term or a certificate functional per
  tile. At conductor 256 the fourth digits of 3 500 depth-3 sections span 59 of 128 dimensions and one linear functional is
  1 on all of them (fitted on 2 500, holds on 1 000 fresh): the ball rung 3 avoids is a hyperplane, on the evidence. `[P]`+`[T]`+`[D]`.
- **The ultrametric reading of transversality (NS1003 §118):** the strong triangle inequality is the engine of every
  proved case (a unique minimum cannot cancel); in the antichain of residue classes, transversality says that at some rung
  the survivors' flip sums avoid the ground's ball — rung 0 by domination, rung 1 for `16 ∤ d` by `γ' ∉` span, rung 2 at
  `h = 32` by inconsistent affine coordinates (no section of the antipodal pair reaches three octaves at conductor 64).
  The rung-2 system has `r = 16, 29` independent conditions at `h = 32, 64`, so Chevalley–Warning and Ax–Katz give nothing. `[P]`+`[T]`+`[D]`.
- **What transversality is (NS1003 §117):** the emptiness of the common zero set of the rungs on the section cube — an
  absence, not a symmetry. Symmetry gives kernels, orbits and grading; its one forcing consequence here: the Galois-fixed
  sections of the antipodal wall all have the ground's valuation (measured to `h = 128`), so the number of sections
  surviving rung 2 or deeper is even (proved from that). Every proved case of `(K1)` is a domination by a nonzero constant
  term; a symmetry proof would have to produce such an invariant (the norm is the candidate). `[P]`+`[T]`+`[D]`.
- **The Hopf reading (NS1003 §116):** the antipode of `Λ` is the complement identity; the radical filtration of
  `𝔽_2[ℤ/h]` is the digit ladder; over the Galois group's algebra the first rung's image is a uniserial cyclic module of
  length `h/8+1` (one Jordan block of `5`, `−1` trivial), proved at `d = h/2`, measured over the stabiliser at `d = h/4`;
  equivariance reduces the Klein-quadruple law to one wall per depth (proved). Rung 2's radical is no clean module;
  the quantum group at even roots of unity is the one speculative lead for the `−6`. `[P]`+`[T]`+`[D]`.
- **The atom and the involution (NS1003 §115):** `𝔮_m = 2/(1−ζ^m) = ∏_a (1+ζ^{2^a m})`, the Cayley transform of the root,
  with reflection `𝔮_m + 𝔮_{−m} = 2`, fold `𝔮_m + 𝔮_{m+h} = 𝔮_m 𝔮_{m+h} = 2𝔮_{2m}`, and the ruler `v = h − 2^{v_2 m}` derived
  from the fold (proved). `p_r = 𝔮_r ∏_{m<r}(1+ζ^m 𝔮_m)`, `[n]_{ζ^d} = 𝔮_d/𝔮_{dn}`: every ground of every wall set is a
  Laurent polynomial in atoms. At the middle layer the involution `X ↦ V_{h−d} ∖ (h−X)` preserves the exponent sum, so
  **every k-flip record of a wall pair is the ground of a (k+2)-wall set of the mirror pair**, `c_G^{(d)} = iζ^{−d}
  e_j(V_{h−d} ∖ (h−G))` (proved); at `d = h/2`, `c_s + c_{h−s} = c_∅`. The whole ladder is inclusion–exclusion over
  multi-wall grounds; every subcase of §§110–114 is a reading of the atom convolution. `[P]`+`[T]`.
- **The ground in the corner, in characteristic zero (NS1003 §114):** the fold factorization
  `E_{V_d} = E^{(q)}_{V'_{d'}} · ∏_{c=1}^{2^a−1} P^{(q)}_{h/2^a}(ζ^c X)` (proved); where the depth-0 rung is silent the
  ground's valuation is **`h + 2^b + 2^{min(a,b)} − 6`** (`a = v_2 d`, `b = v_2(j+1)`; diagonal `+ 2^a − 2`; `a = 2`: `h + 2^b − 4`;
  antipodal middle `5h/2 − 6`) — guessed, tested on every class to conductor 512. Consequences: for `v_2 d = 2` every
  section has `v = 3h/2 − 4` exactly (proved from the law); D1 at the middle layer is solvable iff `16 | d`. `[P]`+`[T]`.
- **The depth theorem for wall pairs (NS1003 §113):** `e_j(V_d) ≡ Σ_r 1_{⟨r⟩}[j+1−r]_{ζ^d}` with every term's valuation
  explicit (proved); **every section of every wall pair has a nonvanishing record at every layer with
  `v_2(d) + v_2(j+1) < log2 h`** (proved, all `h`) — "two depths against one octave" is a theorem, and `(K1)` holds at
  all layers for `4 ∤ d`. Complete law: **the depth-0 rung of a wall pair is silent iff `ζ^{d(j+1)} = 1`, i.e.
  `v_2 d + v_2(j+1) ≥ log2 h + 1`** (proved, all `h`, `d`, `j`). Antipodal wall: `j ≡ 3 (mod 4)`. `[P]`.
- **The ground of every wall set mod 2 (NS1003 §112):** `e_j([0,h)∖W_0) ≡ Σ_r 1_{⟨r⟩} h_{j−r}(ζ^{W_0})` (proved); at the
  middle layer `e_j(V_d) ≡ [h/2]_{ζ^d} + [d odd]u^{h−1}`, so **every section of every wall pair with `4 ∤ d` has a
  nonvanishing middle-layer record, for all `h`** (proved, checked to `h = 512`). For every `4 | d` the first rung is
  blind to the Klein quadruples (tested). Rung 2 at the antipodal wall is full; the naive `K`-filtration conjecture is
  retracted. `[P]`+`[T]`+`[X]`+`[D]`.
- **The open mechanisms (NS1003 §111):** at the antipodal wall D1 is a theorem in closed form — a section has
  `e_j ≡ 0 (mod 4)` iff every Klein quadruple `{±s, ±s+h/2}` of odd positions carries an even number of flips and two
  global parities vanish (all `h`; checked to conductor 512); the ground is `≡ 0 (mod 4)`, so the survivors are exactly
  those patterns, `2^{7h/8−4}` of them. Pair records are Galois translates of lag records, so every rung is a
  correlation of the flip pattern on the Galois group against explicit constants: `(K1)` at the antipodal wall is a
  perfect-sequence statement. Odd walls: `(K1)` at the middle layer proved. `[P]`+`[T]`+`[D]`.
- **The displacement calculus (NS1003 §110):** `h_m(ζ^S) = Σ_l C(m+n−1,l+n−1) h_l(w_S)`, `w_s = ζ^s−1` (proved): the ladder is
  the `2`-adic Taylor expansion in the displacements and its `t`-th digit reads the layers at the `t`-th dyadic refinement of the
  half-octave (`v_2 C(3h/2,b) = log2(h/2) − v_2 b`, proved). Mod `2` the half-circle's records are subgroup indicators
  `e_r ≡ 1_{⟨r⟩}` (proved); every `k`-flip record is a crystal `h_{j−k}(w_d,w_G)` plus a nilpotent defect, and the rank law lives
  in the crystal. At the antipodal wall the singles are one Galois orbit, `1_{sH} + 1_{≡s(4)} + 1_{2(4)} + 1_{odd}` exactly, and
  (R) for `k=1` is a theorem for all `h`: span `h/8+2`, because `5^{h/8} ≡ 1+h/2` forces `v_b(ψ) = h/8−1`. Over other walls
  `h/8+2` (`4|d`) or `h/8+3` (tested). `[P]`+`[T]`+`[D]`.
- **The whole story in one identity (NS1003 §109):** `e_j(T) = (−1)^j h_j(ζ^{T^c})` — the record of any set is the complete
  homogeneous polynomial of its complement in `ℤ/2h` (proved, exact); its `2`-adic arithmetic is the calculus of the roots'
  weights `2^{v_2}` over the residue field `𝔽_2` (valuation = minimal weight unless the count is even), digit by digit with
  carries that are elementary symmetric functions of the flip bits; the parameters are the level, the binary expansions of the
  defect positions and of the layer, and the flip bits; `i`, `√2`, `ζ_8` name the weights `h/2`, half-octave, quarter-octave.
  Transversality remains the theorem. `[P]`+`[D]`.
- **The crystal and its defects (NS1003 §108):** `e_r([0,h)∖W_0) ≡ (−1)^r h_r(ζ^{W_0}) (mod 𝔭^{3h/4})`, proved with exact
  precision — the domain is invisible to three quarters of an octave and a wall set's record is the record of its negative; the
  depth-`0` rung of every census is the parity of that complete homogeneous polynomial (for a pair, `[j+1]_{ζ^d}` even iff
  `2^{v_2 d}(2^{v_2(j+1)} − 1) ≥ h`), reproducing all pair and three-wall censuses set for set; the singles are the same
  polynomial with one more root; the crystal's `q`-binomials enter only beyond, shell by shell. `[P]`+`[T]`.
- **The rank law of the digit ladder (NS1003 §107):** the `k`-flip records mod `2` span `h/8+2`, `3h/8+3`, then saturate near `2h/3`,
  independently of the wall pair; on the depth-`2` space the quadratic parts span exactly `h/4` and the carries add nothing. Each rung
  is crystalline shape plus affine content; the rungs exhaust the section bits in `O(1)` octaves. The general structural condition
  is (R) the rank law, provable mod `2`, plus (T) transversality at the exhausting rung, not yet structural. `[T]`+`[D]`.
- **`(K1)` by the full-vector ladder (NS1003 §106):** D0 parity, D1 an `𝔽_2`-membership test covering all `2^{h−2}` sections, D2 an
  explicit quadratic map on the affine space of sections `≡ 0 (mod 4)` (its quadratic parts span only `h/4` dimensions), decided by
  affine reduction and a SAT solver. Every wall pair and every three-wall set, every layer, every section, closes at conductors `64`
  and `128`; at `256` every wall pair closes except the antipodal one, which has `≥ 20\,000` depth-`3` sections (valuations
  `384…406`, none zero — the `(1+i)`-rung is next), and every three-wall set closes at depth `≤ 1`. `[P]`+`[T]`.
- **Uncertified is not a collision (NS1003 §105):** the fold of the tree is FRI's fold and the horizon is the bottom; at
  conductor `256` the depth-`5` and depth-`6` families lose the band test for half their sections while every record keeps the
  same finite valuation `≈ 3h/2` as the safe family — what stops past depth `4` is the three-digit test, not the keystone; a
  collision would need `≈ 3h/2` further digits to cancel, and none is known. `[T]`+`[D]`.
- **The depth of the tree (NS1003 §104):** the band of a wall pair is `1 + 2v_2(d)` for `v_2(d) ≤ 4` at every odd multiplier
  and level tested — the trunk, one half-octave per fold, exactly periodic; the residual rises one digit per fold from the
  different floor `6` (`9, 10, 11, 12` at depths `3…6`), so the two cross at depth `5` (the fifth fold) and from depth `6` the
  residual reaches `12`; the prize family `16·odd` is four folds above an odd horizon, the deepest safe tree; the recursive
  horizon is an exact Merkle sum, not a shortcut. `[T]`+`[D]`.
- **Where the residual lands, and the prime (NS1003 §103):** the branches leaving the trunk cancel collectively, not pairwise —
  the residual lands one to two digits above the different bound by a parity ladder over all branches, computable per level and
  not fixed by structure; the band certificate is prime-blind, a prime enters only through the odd part of the norm, and size
  exclusion `ℓ > \binom{h}{h/2}^h` (proved) removes the named prime exactly at conductors `≤ 32`. `[P]`+`[T]`+`[D]`.
- **The horizon and the centre of gravity, in the tower form (NS1003 §102):** `band_{2h}(x) = ½·band_h(x + σx)` — the
  level-`2h` band is half the level-`h` band of the Galois pair's sum (proved), and that sum is a convolution of the folded
  family's layers with the `q`-binomials of the dimension below (proved); the central `q`-binomial is `i√2` to three digits,
  so one fold is one half-octave; the horizon `d = 1` is a single `q`-binomial with band digit `1`, and the chain of bands is
  `1, 3, 5, 7, 9` up to the prize family (`9 = 1 + 2·4`); the residual (phases outside `ℚ(ζ_8)`) cancels about the centre of
  gravity to leading order for exactly four folds and reaches the leading digit at the fifth (`V_{32}` at `h = 512`: `14`).
  Divisibility is proved by the method, sharpness is not. `[P]`+`[T]`+`[D]`.
- **The tower form (NS1003 §101):** `h` eliminated — `Q_{2h}(x) = i·Q_h(x)·Q_h(x/ζ_{4h})` from `Q_1 = x−1`, `Λ` its upper
  half, the record the Newton series at the walls, the certificate the trace modulo `8 = (√2)^6` (proved); the tower lemma
  `[2h;2t]_q = [h;t]_{q²}·q^{−t²}∏_{m odd<2t}(1+q^m)/(1−q^m)`: a `q`-binomial is tower-invariant to within one octave
  (proved); the twist kills the shells `t ≡ 0 (h/8)` and puts `2`, `√2ζ_8^{∓1}`, one digit on the next three; for the prize
  family the valuation comes from the odd shell alone and the band digit from the eight-term `√2`-shell alone, but the singles
  are spread over shells — the residual is real. `[P]`+`[T]`+`[D]`.
- **The master equation (NS1003 §100):** with `Λ_j(x) = Σ_{t≤j}(−1)^tζ^{C(t,2)}[h;t]_ζ x^{j+1−t}` (the reversed truncated
  `q`-binomial theorem), every record of every section of every wall set at every layer is
  `e_j(T) = (−1)^j Σ_{F⊂F_0} 2^{|F|}ζ^{ΣF} Δ_{W_0∪F}[x^{|W_0|−2}Λ_j]` — Newton divided differences of one polynomial at the
  walls, the flips entering as further nodes at successive octaves (proved, exact). Mod `8` the series stops at third order;
  the certificate is its relative trace to `ℚ(ζ_8)` mod `8`; `(K1)` is "that trace is nonzero for every flip set". `[P]`+`[T]`.
- **`√2`, `±i` and `π` (NS1003 §99):** the three numbers are one, `ζ_8 = e^{iπ/4} = (1+i)/√2`, whose arithmetic is the band's
  (digit `π_8`, half-octave `√2 ∼ 1+i`, octave `2`); the half Gauss product `Π_h = ±ζ^c√2` (proved); the small-wall records
  in closed form, `e_j(V_2) = ±ζ^c√2/(1−iζ)·e_j(V_1)`, `e_j(V_3)` with `±i`, `e_j(V_4)` with `1−ζ_8ζ` and `Π_h^2 = ±2`
  (exact at `h = 16…256`), giving the laws `h−2`, `h/2−1`, `3h/2−4`; the product formula
  `Σ_a\log_2|σ_a(x)| = v(x) + \log_2 m` with `m = 1` exactly for `d ≤ 4` and `m > 1` (primes `≡ ±1 \pmod{2h}`) for the prize
  family and every section — the odd part is where `(E4)` lives; `|u_h| ∼ e^{2hG/π}/(2√h)`. `[P]`+`[T]`+`[D]`.
- **The incomplete `q`-binomial sum (NS1003 §98):** one equation for the two-wall record,
  `(1−ζ^d)e_j([0,h)∖{0,d}) = i^dL(−ζ^{−d}) − L(−1)` with `L` the lower half of the `q`-binomial theorem at `q = ζ_{2h}`
  (proved); its Newton polygon at the stationary point `y = −1` (`v(c_1) = 2h−6`, `v(c_n) = 3h/2−6−δ_n` with a universal
  binary closed form, vertex `v(c_{h/8}) = h`) reproduces every two-wall law of §96(b), the twist `i^d` proving `s = 1, 2`
  for all `h`; the full product is flat at `−1` (`v(F_{2^a}) = (k−a)h/2`); the band is the relative trace to `ℚ(ζ_8)`,
  three digits above the different bound. Framework: `q`-series at roots of unity for the valuations, the cyclotomic
  `ℤ_2`-tower for the digits. `[P]`+`[T]`+`[X]`+`[D]`.
- **The three regimes in the wave picture (NS1003 §97, a reading):** Johnson is the largest radius the section-blind energy
  (even harmonics, second moments, (CT)'s cosine) can certify, hence it cannot reach `(K1)`; Elias is the archimedean bulk of the
  subset-sum wave, where the prize's lower half is proved at the named prime; the open window is the `2`-adic fine structure of
  the antipodal imbalance — `(K1)` = Chebotarev/uncertainty at prime-power order, open for smooth domains because the residue
  field is `𝔽_2` — and the depth ladder replaces the missing digits: the section waves cancel by at most two octaves and one
  digit. `[D]`.
- **The wall function (NS1003 §96):** one polynomial in the wall position, `G_m(x) = [X^m]P_h(X)/(1+xX)` with Gaussian-binomial
  coefficients; every record of every fold, deletion and flip is its Newton divided difference at the wall positions
  (Lagrange, proved). `2`-adically the two-wall record has a simple zero along the coincidence diagonal,
  `v(Q(ζ^d)) = 3h/2−6+v(1−ζ^d)`, the coincident value sits at `2h−6`, the rigid fold at `5h/2−6` by a tie, and the singles are the
  two-wall law minus the distance; the band digit is carried by `(ζ^{16}−1)Q_1(ζ^{16})`, the coincident value being invisible.
  Archimedean: one cosine of amplitude `e^{2hG/π}`, no digits. `[P]`+`[T]`+`[D]`.
- **(T1) analysed, (T2) delimited (NS1003 §95):** the tower step in first-order form, `e_j(V) = i·\text{term}_0 − 2i\,e_{j'}(L)/(1−ζ)
  + (1−i)\mathrm{Var} + (1+i)^2B_2 + ⋯`, exact; parity selection and `k ≥ 5` invisibility proved. (T1) is exactly three bounds on
  lower-level objects, holding with margin one (`7, 9, ≥ 11` against `6, 8, 10`); it holds at rotation `0` at every level `128 → 2048`
  (the drop at `2048` is predicted by `\text{term}_0` alone) and at rotations `8ℤ`, and fails at rotations `4, 12` and odd. So (T2)'s
  linear chain is exactly two radix-`2` steps (§86's four slices) and the remainder enters through the rotation-`4` slice, which
  is the lower singles' rotated bands — the same object as (C1), `W(h)` and `(T1b)`. `[P]`+`[T]`+`[D]`.
- **The one equation (NS1003 §94):** `∏_s(A_s + cB_s) = Σ_Sc^{|S|}∏_SB∏_{∉S}A` with a cost `c` — `c = 2` on the signs (a
  section flip, one octave; §93 is its truncation), `c = 1+i` on the antipodal pairs (a radix-`2` tower step, half an octave;
  new, exact), division by the wall factors (the bounces). The tower reading's `k = 0` term is `(1+ζ^{16})` times the lower
  middle record, exactly, and carries the ground band digit `9` alone (remainder `v_8 ≥ 11`), so `γ(2h)` is the `(0,8)`-rotation
  pair of the lower ground record. The naive finite state on residues of the deleted point fails. Parametric problem = (T1) the
  tower remainder invisible in `(r_0,r_1)` mod `8` + (T2) the iterates of `1+ζ^{16}` on the `4ℤ`-coefficients mod `8`.
  `[P]`+`[T]`+`[D]`.
- **The depth ladder after crystalline (NS1003 §93):** modulo `8` the band record of a section is the quadratic Walsh
  polynomial `c_∅ − 2Σε_vc_v + 4Σε_vε_{v'}c_{vv'}` in the flips (exact; order-three flips carry `8`). In the coordinates
  `(r_0, r_1)` the pairs and triples are invisible and the singles enter only through half-bits `β_v ∈ 𝔽_2^2`, so **depth `≤ 2`
  for every section is one affine condition, `γ ∉ \mathrm{span}\{β_v\}`**; §85 is the case `W = 0`, §83 the case `γ ∈ W`. At
  conductor `1024`, where §85's gap fails, `γ = (0,1)` and `W = \{0,(1,1)\}`: depth `≤ 2` for all `2^{510}` sections (proved
  from finite inputs). The parametric problem is `γ(h) ∉ W(h)`; the tower, the domination and the pairs have dropped out.
  `[P]`+`[T]`+`[D]`.
- **The analytic reduction of (C0) (NS1003 §92):** the parametric certificate is one congruence — the four antipodal
  subset-sum differences `Δ_{qm}` of `[0,h)∖\{0,16\}` are not all `≡ 0 \bmod 8` (all are `≡ 0 \bmod 4`). Proved: the one-wall
  record is the explicit unit product `ζ^{j+\binom j2}∏_{i≤j}(1−ζ^{h/2+i})/(1−ζ^i)`; the smearing identity
  `(1−ζ^{16})^{−1} = ½Σ_{i<h/16}ζ^{16i}` makes the two-wall component half the alternating sum of one-wall components over the
  wall's orbit; the plain coset counts are explicit by `q`-Lucas. Residual unknown: `N_c \bmod 4`, the trace to `ℚ` of the
  unit product (a Gauss-sum object). `[P]`+`[T]`+`[D]`.
- **Waves in a box (NS1003 §91):** the ground record is a particle in `[0,h)` with walls at `0, d`. Proved: the free modes are
  Gaussian binomials with `q`-Legendre energies `S(h)−S(t)−S(h−t)`; the energy identity
  `E_T(X)E_T(−X) = (1−X^{2h})/((1−X^2)(1−ζ^{2d}X^2))` for every section (the signs drop out; `Σ_k(−1)^ke_ke_{h−2−k} = 0`);
  the bounce expansion is exact but totally overlapping in `ℤ[ζ_8]`; resummed, `(1−ζ^d)e_j(V) = e_j(V_0) − ζ^de_j(V_d)` with
  both one-wall records units. Global hyperbolicity holds in the section direction (a flip propagates two orders) and fails in
  the conductor direction. Also recorded: §85's certificate hypothesis (C1) fails at `h = 512` (`128` singles at `4`), so its
  all-section reach is conductors `64`–`512`. `[P]`+`[T]`+`[D]`.
- **The ground tower (NS1003 §90):** exact ground records to `h = 1024`: the ground component is `9` digits at conductors
  `128`–`1024` and **`8 = 2h` at conductor `2048`** — §85's law `G = 9h/4` is not an invariant and is retracted as an identity
  (`[X]`); the ground feeding slices drift (`(9, 9−k, 10, 9−k)`, odd slices descending a digit per level) and §89's rule on
  them predicts the break exactly and the recovery at `4096` (second-order cancellation). Depth `≤ 2` is unaffected (`G < 3h`,
  margin growing); (C0), (C1) restated as inequalities on the ground record and its deletions. `[T]`+`[P]`+`[X]`+`[D]`.
- **The cancellation rule and the domination (NS1003 §89):** the rule on the coarse states is the digit calculus of `ℤ[ζ_8]`
  (parity of the number of minimal terms, then of the second digits; carry-free to fourth order) — proved. At conductor `128`
  the four feeding terms pair, the unit sums have valuation exactly `1` (exhaustive), and the two conductor-`64` slice facts are
  finite perturbative theorems over all `2^{30}` sections: `v_8(L_0) = 9` for every section of every fold
  `ℤ/128∖\{0,16·\text{odd}\}` — the transition `64 → 128` of the coarse automaton is a theorem — and the domination at the
  prize conductor is a theorem too (the tail `π_qe_j − L_0` is multilinear in the signs; its perturbative certificate closes:
  `v_8 ≥ 10` for all `2^{126}` sections). Parametrically the domination is not termwise (weight-`2` configurations at
  valuation `8` cancel to `10`); it is a global cancellation over the even classes whose first digit is the collapse identity `Σ_ρ\mathrm{sl}_{2ρ+φ} = (1+ζ_8)(⌈·⌉_φ − \mathrm{sl}_φ)` (proved) and whose
  second digit is open. `[P]`+`[T]`+`[D]`.
- **The transducer on the tower (NS1003 §88):** state = the four feeding slices of the middle record mod `8`, output = the
  `ℤ[ζ_8]`-component mod `8`. The output alphabet is four phases, `4ζ_8^a(1+ζ_8)`: valuation exactly `9h/4` for every section.
  Fine states `16, 64, ≥ 172` at conductors `64, 128, 256` — finite per level, quadrupling, not bounded in `h`; coarse states
  (valuations and leading digits) `10`–`12`, stable. The fine part of a section moves the phase, never the valuation. A coarse
  finite automaton for the certificate is plausible; its cancellation rule and the layer domination are the two unproved
  inputs; the phase is not finite-state. `[T]`+`[D]`.
- **Depth tiles within depth (NS1003 §87):** valuation = depth (2-adic digit) + position (the `z`-adic filtration, tiled
  by the dyadic flag); §85's invariant `9h/4` is `(2;1)` in radix `4` — depth `2` plus one full layer of the sub-tile at
  conductor `h/2` — produced per section as `min(lower slice terms) + q·c`, `c ∈ \{0,1\}`, both varying, the sum constant
  (overlap regime). The section cube is tiled by the class-product fibres: the certifying component is a tile property,
  the record's own valuation is not, and the depth-`2` locus cuts every tile in half. The integer-tiling literature
  matches the mechanisms (coset tiling, signed Pell tile, Lucas) but treats exact divisibility only. `[P]`+`[T]`+`[D]`.
- **The radix-`h/4` decimation (NS1003 §86):** the `ℤ[ζ_8]`-component of the middle record is an exact composition sum
  over the `16` signed `4`-sets (and `32` `3`-sets) at conductor `8`, each with the section-independent valuation profile
  `(0,3,2,3,0)` (units for `3`-sets; Pell); the lowest-weight layer alone carries the invariant `9h/4` for every section
  tested (`h = 64, 128, 256`), and it is an exact unit-combination of four slices of the same two-point family's middle
  record one conductor-step down (fold `ℤ/(h/4)∖\{0,d\}`, section = class products). §85's (C0)/(C1) are self-similar.
  The component certificate also covers three-point and `μ_4`-coset folds, not the rigid or `c < h/4` four-point folds.
  `[P]`+`[T]`+`[D]`.
- **The drop-out in component form (NS1003 §85):** §84(b)'s trace form fails at `h = 128` (`[X]`); the invariant is
  the `ℤ[ζ_8]`-component (four coefficients `Δ(0), Δ(h/4), Δ(h/2), Δ(3h/4)`). Certificate theorem: if the ground state's
  component has valuation `G < 3h` and the one-/two-point deletion layers exceed `G−h` / `G−2h`, every section has
  `v(π e_j(T)) = G`, so `8 ∤ e_j(T)`. `[X]` *2026-09-17: the unconditional reading of `8 ∤ e_j(T)` is REFUTED — see `notes/DEPTH2_IS_FALSE_20260917.md`; a pair-free `T` at `h = 128` has `v = 3h`. The certificate theorem itself is conditional on its own hypotheses and is untouched; what is dead is the universal statement it was being used to support.* The mod-`2` half is proved at every conductor — the layers mod `(1−i)` are divided
  differences of `x^{h/2}` at the removed points, with closed forms `[v\ \rm odd]\,yz^{h'−2}` and
  `\{0, yz^{h'−2}, yz^{h'−3}, y^2z^{h'−3}\}`, never on `4ℤ` — so the pairs' hypothesis always holds. Measured `G = 9h/4`
  and singles `≥ 3h/2`: **depth `≤ 2` for all sections of `ℤ/h∖\{0,16·\rm odd\}` at conductors `64, 128, 256, 512`**,
  certificate `Δ(h/4)+2Δ(h/2)+3Δ(3h/4) ≡ 4 \bmod 8`; ground state `v(e_j) = 3h/2 + 2^{v_2 d} − 6`. `[P]`+`[T]`+`[M]`+`[X]`+`[D]`.
- **The section drops out of the `ℚ(i)`-trace (NS1003 §84):** the linear and quadratic layers of `Δ_j` in the section
  are the shifted group-ring records of the one- and two-point deletions of the fold (exact mod `2`). On the two-point
  folds at the middle layer, for `c ≡ 0 \bmod 8`, both section-dependent parts of `Δ(c)+Δ(c+h/2)` vanish (all singles
  and all pairs, complete at `h = 32, 64`), so that coordinate is a ground-state quantity modulo `8` for every section;
  `F_0(0) ≡ 4` then gives depth `≤ 2` for all `2^{30}` sections of the rigid fold at conductor `64` and all `2^{62}`
  sections of `ℤ/64∖\{0,16\}` at conductor `128`. The keystone on these families is two ground-state congruences with no
  section variable. `[P]`+`[T]`+`[D]`.
- **The third bit is quadratic, and certificates prove bounded depth on families (NS1003 §83):** on the depth-`2`
  locus (affine, codimension `h/8 + 2`) the third bit of `Δ_j` is an exact quadratic map over `𝔽_2`; depth `3` is a
  quadratic system and `(K1^{++})` on a family is its inconsistency. Degree-`0` certificates (`Δ_j(c) + Δ_j(c+h/2) ≡ 4
  \bmod 8`, the trace to `ℚ(i)`) prove no depth `3` for **every** section of the rigid fold at conductor `64` and of the
  two-point folds with `v_2(d) = 4` at conductor `128` (`2^{52}` sections); a degree-`1` certificate does it for the
  four-point folds at `64`. Sampled loci at conductor `256`: no depth `3`. `[P]`+`[T]`+`[M]`+`[D]`.
- **The tie-free coordinates (NS1003 §82):** `e_j(T) = Σ_{i<h} r_i(ζ−1)^i` with *integers* `r_i = Σ_c Δ_j(c)\binom{c}{i}`,
  `Δ_j(c) = N_j(c) − N_j(c+h)` the antipodal difference of the subset-sum counts. The valuations `i + h·v_2(r_i)` are
  pairwise distinct, so `v(e_j(T)) = \min_i(i + h v_2(r_i))` exactly — every earlier decomposition tied because it summed
  ring elements; these never do. Depth is the number of low-order bits on which the antipodal counts agree:
  `(K1) ⟺ Δ_j ≠ 0`, `(K1^{++}) ⟺ 8 ∤ Δ_j`. `[X]` *`(K1^{++})` is REFUTED (2026-09-17); the equivalence stands, the statement it names is false.* The keystone's elementary home is the finite ring `(ℤ/8)[x]/(x^h+1)`.
  `[P]`+`[T]`+`[D]`; nothing proved beyond the restatement.
- **The digits of every DFT minor (NS1003 §81):** on the row side, `s_{λ_S}(ζ^M) ≡ Σ_{\|μ\|<r} Z_μ(S)s_μ(c_M) \bmod 𝔭^r`
  for all `r ≤ h`, where `Z_μ(S)` are the `𝔽_2`-minors of the submask (zeta) matrix of `S` — the Plücker coordinates of
  the span of its down-set indicators — and `s_μ(c_M)` the Schur functions of the window's displacements. Depth `1` of
  every minor is `𝔽_2`-linear in `Z(S)`; balanced folds' unit digit strings are explicit; the arithmetic and binary
  faces coincide here. One-move ties resolve inside the strings (measured; no short law). `[P]`+`[T]`+`[M]`+`[D]`.
- **The decimation merge (NS1003 §80):** `E_S(X) = E_{S_0'}(X)E_{S_1'}(ζ_nX)` splits every record into an even and an
  odd convolution of the two sub-folds' records, both of which must vanish; with balanced sub-folds every term has a
  carry valuation and an odd number of minimal terms decides the valuation exactly (checked, no mismatch). But the
  criterion decides only `62.5 → 33.6\%` of the windows from `h = 8` to `128`, with structural ties — the third exact
  identity whose minimal terms cancel in pairs (after §74 and §77(g)). Next on the `2`-adic face: the second digit of
  balanced folds via Lascoux; Laurent's theorem houses the all-conductor statement but is silent at `256`. `[P]`+`[T]`+`[M]`+`[D]`.
- **The row rung in occupancy form (NS1003 §79):** `\mathrm{pr}(X) = Σ_tΣ_c\binom{n_c^{(t)}}{2}`, so the interval-profile
  condition of §78 is "the fold is `2`-adically balanced at every level", `v_2(\dim λ_S)` is the total imbalance, and
  a fold is balanced iff its complement is (`\|U\| ≥ h−1` always; `h−2` iff the missing pair has odd difference). Every
  record of a balanced fold has the carry valuation `Σ_{\text{carries of } t+(m−t)}2^{a−1} < h`: depth `0` throughout,
  so all depth-`≥1` phenomena live on unbalanced folds. The one-move recursion decides a second family exactly. The
  doubly-even excess is measured, no law. `[P]`+`[T]`+`[M]`+`[D]`.

- **§57 and §54 hold at EVERY prime; the `p = 2` accident named three times (NS1004 §§7–9):** `[P]` the ground-state law is `v(e_l([0,q))) = q − p^{v_p(l)}` with `q = p^{m−1}` and `v(p) = d = φ(p^m)` — the `q`-binomial theorem, `v(1−ζ^a) = p^{v_p(a)}`, and `v_p(q−j) = v_p(j)`, telescoping in two lines; at `p = 2` it **is** §57's `h − 2^{v₂l}`, exact at 11 conductors over `p = 2,3,5,7,11,13`, and `[M]` for every full section (strengthening §67's `v ≥ h/2` to an equality). `[P]` `∏_{i<p}E_S(ω^iX) = 1 − (−1)^{p^m}X^{p^m}` is §67's identity at every prime. `[P]` `e_k(T)^p ≡ (−1)^k h_k(W^p) \pmod p` — §54's Frobenius tower at every prime, by a shift-orbit argument (`ω^{pk} = 1` makes the summand invariant, so the constant tuples give `e_k^p` and every other orbit has size `p`) — and the same congruence for the `h`'s, so the descent **iterates** to conductor `p`; `v(e_k(T)) = v'(h_k(W^p))` exactly whenever the `h` stays shallow (1752 records). Depth `≥ 1` needs **`v(Z) ≥ (p−1)d`**: one layer at `p = 2`, a factor `p−1` at odd `p` — the same obstruction the ground-state law gives independently, since `φ(p^m) = p^{m−1}` **only at `p = 2`**. `[P]` And the rigid family is extremal **because `−1` has order `2`**: `W² = \{1,−1\}` makes `h_k(W²) = [k \text{ even}]`, zero at every odd `k`, and the middle layer `h/2−1` is always odd, so the `h`-term vanishes, `e_k² = −2Z` and `v(e_k) = (h+v(Z))/2` (`8, 24, 64, 154 = 5h/2−6`) — answering §§58/68's empirical "the antipodal coset is the unique worst pair". `[M]` But `v(Z) = 2M(h) − h`, so `v(Z)` is §58's growth law restated, not a new handle. `[T]` `ns1004e_odd_prime_face.py`, `ns1004f_frobenius_tower_all_primes.py`, `ns1004g_extremal_family.py`. **The prize is not proved.**
- **The row rung (NS1003 §78):** the DFT-minor form is row/column symmetric, and the row side is Chebotarev's own
  mechanism: `\det F_n[S,M] = a_δ(ζ^M)s_{λ_S}(ζ^M)` with `s_{λ_S}(ζ^M) ≡ ∏_{s<s'}(s'−s)/∏(k'−k) \bmod 𝔭`, so a set with
  the `2`-adic difference profile of an interval is **full-spark** in `F_{2^k}` with exact valuations
  `v(\det) = Σ_{μ<μ'}2^{v_2(μ'−μ)}`. Every full section and every odd-step-AP fold has the profile: `(K1)` and `(TOE)`
  close at `\|U\| = 128` (the rank where §77's column rung was empty) and on the AP-fold family, at every `2`-power
  conductor. TW470 (Delvaux–Van Barel) read: rung `0` on both sides and the rank-one decimation grid, nothing deeper.
  Remaining: the doubly-even pairs (`S` and `M` both with even Weyl dimension) — `22\%` of windows at `n = 16`. `[P]`+`[T]`+`[M]`+`[D]`.
- **The elegant object — `(TOE)` as rectangular Schur functions and DFT minors (NS1003 §77):** the Toeplitz minors of the
  records of a pair-free `S ⊂ ℤ/2^k` are `s_{((q+1)^j)}(ζ^S) = \det F_{2^k}[S, [0,m+q]∖[m−j,m−j+q]]/a_δ(ζ^S)`, so `(TOE)`
  at conductor `256` is: no singular `m×m` submatrix of the `256`-point DFT with pair-free rows and two-interval columns
  (`(K1)` = one removed column). Rung `0` of the `2`-adic ladder is the Weyl dimension mod `2` (`S`-free; empty at
  `m = 128`); Lascoux's binomial expansion is the whole ladder (`98.9\%` decided at `n = 16`, ties on the structured sets);
  the minor is multilinear in the top-bit signs and the depth program is its `2`-adic Taylor expansion (§69's linearity
  = the second layer). No zero minor among `113\,280` at `n = 16`, depth `≤ 2` — `(TOE^{++})`. `[P]`+`[T]`+`[M]`+`[D]`;
  nothing in the chain moves; Delvaux–Van Barel (rank-deficient submatrices of `F_{p^k}`) is the external check to read.
- **The two chains reconciled on the safety side (NS1003 §73):** THE_PROOF's descent has good reduction at every odd prime because its only determinant, `\mathrm{Res}(A_e,A_o) = ±∏(t_i+t_j)`, has `2`-power norm — only `2` ramifies in `ℚ(ζ_{2^m})` — so the tower is characteristic-free and the prime enters only at the base, where the free strata are the `e_1`-TIVs counted by B140's orthogonality formula and bounded by §72. NS1003's own chain lacked exactly this reduction (§65(c) read the accidental sets at the top level); with it, both chains share one base and one residue. The remaining characteristic-zero content is B151(iii)'s terminal: **`(K1)` at conductor `256` for pair-free sets of mass `≤ 128` — finite** — plus `s' ≠ 1`, propagation, and THE_PROOF's marked links. Residual bookkeeping: whether a free stratum can end in rung-`j ≥ 2` silence rather than `e_1 ≡ 0`. `[D]`. **The prize is not proved.**
- **The safety half's named-prime residue is bounded by the same certificate (NS1003 §72):** the residue at the base is the number of ternary vectors in `𝔭` at rank `128` (B140: `\frac1pΣ_λ∏(1+2\cos)`), and the sub-box clique bound — fix the coordinates outside a certified sub-box `I`, the completions inside are a Plotkin clique — gives `\#(𝔭 ∩ \{0,±1\}^{128}) ≤ 3^{128−\|I\|}·⌊(R^2+1)/(R^2+1−2\|I\|)⌋ = 5·3^{46} = 2^{75.2}` from the certified `λ_1(L_{[0,82)}) > 14`, against a budget of `2^{126.857} − 2^{101.4}`: **51 bits to spare, today**. Both halves are one certificate. The named prime drops out of the safety half; what remains is `(K1)`, `s' ≠ 1` and propagation over `ℚ̄` — the smooth domain's characteristic-zero structure theorem, no prime anywhere. Inherits B138/B140/B150's identification of the residue `[P as marked]`; the `\{−2..2\}` count `(K2)` is not bounded this way. `[P]`+`[T]` `ns1003ap_safety_residue.py`. **The prize is not proved.**
- **The attack half closes from a partial certificate (NS1003 §71):** injectivity of the certificate map (`λ_1(L_I) > 2\sqrt{\|I\|}`, months of enumeration) is more than the attack needs; Plotkin's clique bound gives `\#\{γ(v)\} ≥ \|F\|/⌊(R^2+1)/(R^2+1−2\|I\|)⌋` from any certified radius `R` with `R^2 + 1 > 2\|I\|`. With `\|I\| = 84` and `R = 13.5`: `≥ 2^{127.55} > 2^{126.857}` — hours of enumeration. So `ε_{\rm mca}(δ) > 2^{−128}` for every `δ > δ^*` at `r_{\rm BLS12-381}` is `(E0)` + the closed-form census + the sign condition + (PL) + one exact enumeration — **landed 2026-09-08 on `\|I\| = 83` at radius `14` (`18\,899` s): `N ≤ 6`, `≥ 2^{126.967} > 2^{126.857}`, the lower half of the prize proved at the named prime `[C]`**. Also `(K2)` certified outright at rank `64` (`λ_1 > 16`, `68` s): the modular keystone holds at the bracket `h = 64` by computation, not by Minkowski. **The prize is not proved** — its lower half is one running computation from proved.
- **Divided differences, the Taylor form, and a second correction (NS1003 §70):** every record with `w` removed points is a divided difference of one-point records, `e_j(T) = Σ_wc_we_j(S∖γ_w)`, `e_j(S∖γ) = p_j(γ) = Σ_{i≤j}e_i(S)(−γ)^{j−i}` a polynomial in the removed root; one-point records are units. For two points `e_j(T) = Σ_{k≥1}D^kq(α)(απ)^{k−1}` with `π = ζ^{−d} − 1`, the `k`-th term the record with `α` removed `k+1` times: the depth is cancellation between units at `2`-adically close roots, `v(e_j(T)) = v(q(α) − q(β)) − 2^{v_2d}`, and the larger `v_2(d)` the fewer terms interfere — the shape of `16 \mid d`. `[X]` §69's `(DR_2)` is false too: four-point folds `\{0, c, 2c, c+h/2\}` (`c = 2^k`) carry depth-`2` sections on the layer `h/2 − 2` (`v = 64 = 2h` at `h = 32`; `128, 144, 136, 128` at `h = 64`, the `μ_4`-coset unsectioned). Every depth-`2` value seen lies in `[2h, 5h/2 − 6]`; sectioned maxima at `h = 64`: `144, 150 < 154`. `(K1^{++})` — depth `≤ 2` — stands as the conjecture; the depth-`2` locus is an exact finite test per conductor. `[P]`+`[T]` `ns1003an_divided_difference.py`. **The prize is not proved.**

- **`THE_SYNTHESIS.md` — the campaign in one document, and the dictionary across three arcs (2026-09-08) `[D]`:** a synthesis pass, banking no new mathematics: every claim is transcribed from a banked section with its tag and citation. It exists because the campaign reset its framing three times in nine days — S-series (Crystalline/TIV, 08-30→09-01), O026 (twist/pencil/census, 09-01→09-06), NS1001–NS1003 (block rigidity/butterfly/spectral gap, 09-06→09-08) — and each reset left results **retired, not refuted**, in a vocabulary the next arc stopped citing. §1 is the reconciliation table: one row per fact, one column per arc's name for it (the keystone = "K1 Prouhet rigidity" = §99 non-lacunarity = `(K1)` = Chebotarev at prime-power order; the ramified/modular bridge = S028's TIV = O026's cleanness = `(C𝔭)`; the fold-tower step = the octave = `T ↦ 2T` = §37's butterfly split; the monovariant = S142's mass quantization = `(KS)`). The rest assembles the safety half top-down from §65's spectral-gap theorem as its spine, with §2 stating exactly what the spine does *not* carry — `(TOE)` for general lines, and no descent to the named prime at all, since shell closure is Galois and mod `𝔭` it moves the zero to a *different* prime above `p`. §8 is the residue as a short list of standalone propositions; §9 the do-not-repeat ledger; §10 the loose threads. `[X]` Corrected in place after §70 landed: the thread named here was "derive §69's threshold `16 \mid (a−b)`", but §70 refutes `(DR_2)` itself (four-point folds `\{0,c,2c,c+h/2\}` reach depth `2` on layer `h/2−2`), so the classification route is closed and the live target is the **inequality** `(K1^{++})` — depth `≤ 2`, every value in `[2h, 5h/2−6]` — which survived both refutations and with §58's `5h/2 − 6 < 3h` gives `(K1)` at every conductor at once. §9 records the lesson: the depth-`2` locus has now been mis-classified twice, each time by testing too narrow a family. `[T]` the seven cited harnesses re-run green (`ns1003ag`–`ns1003am`). **Recovery pass over the retired arcs (same day):** eight retired-but-not-refuted bricks audited; six independent, with the reasons banked as a standing objection — four of them live entirely in the ramified place with no archimedean ingredient, which §29(e)/§47(f) prove insufficient. Two hits and one correction: `[X]` the dictionary had conflated **TIV** (record-silence at rung 3) with `(C𝔭)` (certificate-collision census at rung 8193) — two different named-prime objects, now split; `[X]` **§59's energy floor is not "the first effective unconditional statement at the named prime"** — O026 §104 (`e8c16857`, three days earlier) already had the same ideal `𝔭 = (p, ζ−g)`, the same bound `λ_1^2 ≥ p^{2/L}` and the same value `16`, itself credited back to "R404's weight floor"; and **O026 §100's `5/64` bound on the `𝔭`-silent fraction is now unconditional** (its hypothesis, ℤ-safety(3), was made so by §39) and has never been restated in NS1003 vocabulary. **The prize is not proved.**
- **The depth-`2` locus for two and three removed points, exactly — `(DR′)` refuted (NS1003 §69):** "some section over the fold `V` has depth `2` on layer `j`" is exactly `τ_{V,j} = e_j(V)/2 \bmod 2 ∈ \mathrm{im}\,L_V`, one vector against one subspace of `𝔽_2^h`, decided by Gaussian elimination for every section at once. Two removed points, `h = 16..128`: depth `2` exactly at the middle layer over the folds with **`16 \mid (a−b)`** — the antipodal coset and, from `h = 64` on, `\{0,16\}`, `\{0,32\}`, … (sections with `v = 138` at `h = 64`, `266, 282` at `h = 128`, verified exactly; all below `5h/2 − 6` and `3h`). Three removed points, `h ≤ 64`: never. `[X]` §63's `(DR′)` (depth `2` only over antipodal-coset folds) is false from `h = 64` on — its test at `n = 64` sat one conductor too low; corrected `(DR_2)`: `4 \mid e_j(T)` ⟹ two removed points with `16 \mid (a−b)`, middle layer. Rank `L_V = h/8 + 2` at the middle layer for every `e`, `\min\mathrm{ord}\,\bar w_v = 2^{v_2(j+1)} − 2`, `\mathrm{ord}\,τ = h/2 + 2^e − 6`; `e = 2` excluded by order, `e = 3` by structure, `e ≥ 4` inside. `[T]` `ns1003am_two_point_rigidity.py`. **The prize is not proved.**
- **The two-point depth-`1` law (NS1003 §68):** depth `≥ 1` is a property of the fold (`\bar e_j(T) = \bar e_j(V)` modulo `2`), and for a fold missing two points `a, b` the complement expansion of §67 has every term of known order — `h − 2^{v_2 i}` from the ground state, `2^e(2^v − 1)` from the geometric sums — so a leading-term argument closes: `\bar e_j(V)` has exact order `2^e(2^b−1)` when `e + b < \log_2h`, `h − 2^e` when `e + b = \log_2h`, and vanishes iff **`v_2(j+1) + v_2(a−b) ≥ \log_2h + 1`** (`e = v_2(a−b)`, `b = v_2(j+1)`). The only ties, among the odd `i`, cancel by parity. The antipodal coset is the unique pair with threshold `v_2(j+1) ≥ 2`, which is why the rigid family is the worst; `d ≡ 0 \pmod 4`, `d ≠ h/2`, is divisible only on `v_2(j+1) ≥ \log_2h + 1 − v_2(d)`. `[P]` `h ≥ 8`, `[T]` `ns1003al_two_point_law.py` (exhaustive to `h = 64`). `(DR′)` is the second digit, open. **The prize is not proved.**
- **The two remaining kernel laws are theorems, and the full-section identity (NS1003 §67):** shift invariance `\bar E_H(uX) = \bar E_H(X)` gives `\bar e_l(H) ∈ z^{h−2^{v_2 l}}A` (exact order: `[h−1,l−1]_ζ` is a unit); the consecutive-layer identity `(1+u^vX)E_{V∖v} = E_V` gives `\bar e_j(V∖v) + u^v\bar e_{j−1}(V∖v) = R_H = Σ_{l\ \rm odd<h/2}\bar e_l(H) = (h/4)z^{h−1} = 0`, which with reciprocity is the reflection law; translation by `h/2` plus the low part `\bar w_a ≡ z^{h/2−2}(1+z) \bmod z^{h/2}` gives the pairing law with constant `z^{h−2}(1+z)`; hence rank `L_V ≤ h/8+2` (equality measured to `128`). For **every** fold-injective `T`: completing to a full section `S` (`E_SE_S(−X) = 1 − X^{2h}`) gives `\bar e_j(T) ≡ h_j(W) \bmod z^{h/2}` with `W` the complement of the fold — depth `≥ 1` requires the `j`-multiset-sum distribution of `W` to be antipodally symmetric mod `2`, a fold-only obstruction; for two removed points, `v_2(j+1) + v_2(a−b) ≥ \log_2h`. `[P]`, `[T]` `ns1003ak_kernel_laws.py`. `(DR′)` lives in the deep half. **The prize is not proved.**
- **Frobenius closure over `𝔽_{p^f}` — §65 in the finite field, the exact number of lost levels, and the three residue classes that lose them all (NS1003 §66):** for prime-field-valued `f_0` (every `0/1` function, every vector of the prize's code) with `μ_n ⊂ 𝔽_{p^f}`, `\hat f_0(i) = 0 ⟹ \hat f_0(pi) = 0`; with `e(p) = \min\{e : 1 + 2^eℤ/n ⊆ ⟨p⟩\}` (`v_2(p−1)` or `v_2(p+1)+1`, capped at `m`) a gap of `a` consecutive frequencies closes every shell with `2^{s+e(p)} ≤ a`, sharp — the field loses exactly `e(p) − 1` levels of the fold tower (`e = 1` is `ℚ̄`, §65). `e(p) = m ⟺ p ≡ 1, −1, n/2 − 1 \pmod n`: the NTT-friendly and circle-friendly primes lose every level, so at the prize's field the symmetry mechanism is identically trivial — the smooth domain in the prime field is the negation of the only finite-field symmetry — and a symmetry proof of any level at rung `2^{13}` would need `𝔽_{p^{128}}`. T3 of the flagship ledger, exact on the tower. `[P]` two lines each; `[T]` `ns1003aj_frobenius_shells.py`; `n = 64` scans final. Delineation only. **The prize is not proved.**
- **The spectral gap theorem on a cyclic `2`-group — shell closure, the generalized structural fact behind the characteristic-zero safety half, and exactly what fails at the named prime (NS1003 §65) `[P]`+`[T]`+`[D]`:** for `f : ℤ/2^m → ℚ` with `\hat f(i) = Σ_tf(t)ζ^{it}`: **(i)** `\hat f(i) = 0 ⟹ \hat f(bi) = 0` for every odd `b` — the zero set of `\hat f` is a union of `2`-adic shells `\{i : v_2(i) = s\}`; **(ii)** a gap of `a` consecutive nonzero frequencies *anywhere* forces `f` to be periodic with period `n/2^{⌊\log_2a⌋}`, and `n/2^{⌊\log_2a⌋+1}` when the window contains a multiple of `2^{⌊\log_2a⌋}` of exact valuation (the top window `[1,a]`). Proof in five lines: `σ_b(\hat f(i)) = \hat f(bi)` because `f` is rational; a window of length `a` contains two consecutive multiples of `2^s` whenever `2^{s+1} ≤ a`, one of exact valuation; support on multiples of `M'` is period `n/M'`. Equivalently Lam–Leung plus the fold. Theorem A is the case `f = 1_A` on the top window; the theorem holds for every rational function and every window, and it is the entire char-`0` structure theorem of the moment-map line at every rung: pierced at rung `a` ⟹ union of cosets of `μ_{2^{⌊\log_2a⌋+1}}`. Harness: all `65\,536` `0/1` functions at `n = 16`, every window; `20\,000` ternary at `16`, `5\,000` `0/1` at `32`. **General lines** need (TOE)/§99 (the error values are not Galois-invariant); the straightforward mechanism there is the leading term of the Toeplitz minors of records, which at `n = 16` decides all `62\,704` unique-minimum cases and none of the tie cases (`5, 33, 56\%` at sizes `2, 3, 4`), while **no minor vanishes** — (TOE) true where tested, its proof the keystone's difficulty in Toeplitz form. **At `p`:** shell closure is Galois; `\hat f(i) ≡ 0 \pmod 𝔭` propagates to `\hat f(bi) ≡ 0` modulo a *different* prime above `p`; same-prime propagation needs `p \mid N(\hat f(i))` — the resultant wall; the accidental solutions are the failures of shell closure modulo one prime, counted by the family `𝓛(n,a)` of §§59–62 with floor `16` at every level. Harness `ns1003ai_gap_theorem.py`. **The prize is not proved.**

- **The kernel laws are carried by the shallow term — Dirichlet sums in `𝔽_2[ℤ/h]`, two laws proved by parity of periods, the exact value `z^{h−4}(1+z^2)` (NS1003 §64) `[P]`+`[T]`:** in `A = 𝔽_2[u]/(u^h−1) = 𝔽_2[z]/(z^h)` the ground-state twist gives `\bar w_v = u^v[X^N]E_H/((1+X)(1+u^{h/2}X)(1+u^vX))`, `N = h/2−2`, and because every `\bar e_l(H)` (`0<l<h`) lies in `z^{h/2}A` while `u^{h/2} = 1+z^{h/2}`, the coefficient **splits exactly**: `e_{j−1}(V∖v) ≡ g_N(v) + D(v)` with `g_N(v) = Σ_{c≤N}(N−c+1)u^{vc} + z^{h/2}Σ_{c≤N}\binom{N−c+1}{2}u^{vc}` (no ground-state records at all) and `D(v) = Σ_{l≥1}\bar e_l(H)Σ_{c≤N−l}(N−l−c+1)u^{vc}`. **The shallow term `u^vg_N(v)` alone carries every law of §63(b)** — kernel exactly the multiples of `4`, reflection, one value on `2 \bmod 4`, the pairing law — at `h = 32, 64, 128, 256, 512`, with `z`-orders `h/2−2` (odd `v`), `h−4` (`v ≡ 2`), `∞` (`4 \mid v`); **the deep term vanishes on every even `v`** and has order `h−2` on odd `v`. Two laws are now theorems. `4 \mid v`: both sums of `g_N(v)` run over an even number of full periods of an element of order `≤ h/8`, so `g_N(v) = 0`. `v ≡ 2 \pmod 4`: the first sum is one full period of `u^{2v}` (order `h/4`) permuted by the unit `v/2`, so it equals `Σ_{i<h/4}u^{4i} = ∏_k(1+u^{4·2^k}) = z^{4+8+⋯+h/2} = z^{h−4}` — the observed order — while the second sum is `z^{h/2}·z^2·z^{h−8} = 0`; hence **`\bar w_v = (1+z)^vz^{h−4} = z^{h−4}(1+z^2)`** for the whole class (the binomials `\binom v1,\binom v2,\binom v3` are even, odd, even). Odd `v`: half-period sums of order `h/2−2`; reflection and the pairing law are half-period identities verified on the shallow term to `h = 512`, derivation pending — the remaining step to a complete derivation of the rank `h/8+2`. Harness `ns1003ah_shallow_term.py`. **The prize is not proved.**

- **The depth-`2` sections of the rigid family are a linear subspace of codimension `h/8 + 2`; depth `2` at conductor `64` occurs only over antipodal-coset folds; `(DR)` restated on the fold (NS1003 §63) `[P]`+`[T]`+`[X]`+`[D]`:** §53's ladder gives, modulo `4`, `e_j(T_s) = e_j(V) − 2Σ_{v∈s}ζ^ve_{j−1}(V∖v)`, so when `4 \mid e_j(V)`: **`4 \mid e_j(T_s) ⟺ Σ_{v∈s}\bar w_v = 0` in `𝔽_2[z]/(z^h)`**, `\bar w_v = ζ^ve_{j−1}(V∖v) \bmod 2` — an `𝔽_2`-linear condition, so the depth-`2` sections are the kernel of a linear map `L_V`. For the rigid fold `V = H∖\{0,h/2\}`, `j = h/2−1`, computed from the formula at `h = 32, 64, 128`: `\bar w_v = 0` **exactly for `4 \mid v`**; reflection `\bar w_v = \bar w_{−v}`; one class on `v ≡ 2 \pmod 4`; the **pairing law** `\bar w_a + \bar w_{h/2−a} = ` const over odd `a`; hence **`\mathrm{rank}\,L_V = h/8 + 2` (`6, 10, 18`)**, the pairing law accounting for every relation, and a `2^{−(h/8+2)}` fraction of sections keeps depth `2` — confirmed against direct exact valuations on all `466` sections `|s| ≤ 2` and `675/40\,000` random sections at `h = 32` (`1.69\%` vs `1.56\%`). Sections keep the depth but lower the record: at `n = 128` kernel sections have `v ∈ \{130, 132, 138\} < 154 = M(64)`, non-kernel `v ≤ 98`. **Depth `2` at `n = 64`, exhaustively over the `496` two-point folds with sections:** the folds carrying a depth-`2` record are exactly the `16` antipodal cosets `\{c, c+16\}` and no other; and `100\,000` random fold-injective sets give none. `[X]` §62's `(DR)` is false as stated (the rigid family has `2^{7h/8−4}` depth-`2` sections) and is restated on the fold: **`(DR′)` `4 \mid e_j(T)` for fold-injective `T` ⟹ the fold is `H∖\{c, c+h/2\}`, `j = h/2−1`, and `s ∈ \ker L_V`.** With §58's `M(h) = 5h/2 − 6` and the observed drop under sections, `(DR′)` still gives `(K1^{++})` and `(K1)`; the kernel's `2`-adic description (multiples of `4` free, reflection, pairing) is what an induction on the fold must reproduce, and `\bar w_v` is computable from the ground-state twist with Lucas on `\binom{vc}{m}` — the next symbolic step. Harness `ns1003ag_section_map.py`; scratch scans `samp64.py`, `samp64C.py`, `secmap.py`. **The prize is not proved.**

- **The first certified radii at the named prime, the three-point defects, and the depth-rigidity route (NS1003 §62) `[C]`+`[T]`+`[D]`:** exact unpruned enumeration on BKZ-`40` bases certifies **`λ_1(L_I) > 12`** at `p = r_{\rm BLS12-381}` for `I = [0,82)` (`114` s) and two random `82`-subsets (`335`, `322` s), reproducibly (`ns1003af_certificate_radius.py`, `141` s, long-double Gram–Schmidt): **no two admissible certificates on `I` that differ in at most `36` of the `82` coordinates collide mod `p`** — effective and unconditional, against §59's floor of `4` coordinates. Wall time grows as `R^{22}` on these bases (`10 → 12`: `57`–`80×`), so radius `14` is an hour, `16` a day, and the full `18.11` about two weeks of one core — a workstation-scale certificate, expected to hold with probability `≈ 1 − 2^{−9}`; a BKZ-`60`+ basis cuts it by orders of magnitude. The double-divisibility ideal `𝔭_1𝔭_3` (dimension `128`, determinant `p^2`): BKZ-`40` shortest `78.5` against Gaussian `43.3`, radius `8` certified in under a second, the box radius `22.63` running. **Three-point defects:** all `\binom{63}{2} = 1\,953` sets `[0,64)∖\{0,w_1,w_2\}` at `n = 128`, all layers, `117\,180` records — none zero, histogram `\{0: 116\,862, 1: 318\}`, maximum `v = 90 < 2h`: enlarging the defect beyond one antipodal coset *lowers* the maximal depth from `2` to `1`. Every depth-`2` record known (§53, §57(c), §61(d), here) is the ground state minus one antipodal coset of `ℤ/h` at the middle layer. **The route this points to:** `(K1)` at conductor `n` is `v(e_j(T)) < ∞`, and the data say the ceiling is `3h`: **`(K1^{++})`: `8 ∤ e_j(T)` for every fold-injective `T`** `[X]` *REFUTED 2026-09-17, `notes/DEPTH2_IS_FALSE_20260917.md`*, a three-layer statement whose layers §54's tower makes explicit. Proof architecture: **`(DR)`** — the fold-injective solutions of §55's mod-`4` half-arc identity in `𝔽_2[ℤ/h]` are exactly that rigid family — plus §58's exact `v = 5h/2 − 6 < 3h` on it. Counting-free, floor-free, archimedean-free, parametric in `m` if `(DR)` goes by induction on the fold; the same architecture as Theorem A. Next tests: an exhaustive mod-`4` scan at `n = 64` with sections, and the fold-heredity of the identity. Unproved. **The prize is not proved.**

- **The sign condition costs `2`, not `2^8`; the dimension-`82` certificate under reduction; no depth `3` at conductor `128` (NS1003 §61) `[P]`+`[T]`+`[X]`:** O026 §115's piercing condition `ζ^{ΣT} = −ε(−1)^t` is, on the coset set `Y`, `ΣY ≡ s_0 \pmod{256}`; a ternary signature `v` with `z` zeros is realised by `\binom{z}{(z−2)/2}` sets `Y` (`|Y| = 126` forces `b = (z−2)/2` "both" pairs), and a "both" pair adds the **even** `2a_i + 128`. So the condition is a parity of the support's label sum — **a factor `2`** — plus an even residue that the `b`-subset sums of the zero coordinates reach in full (all `128` even residues, `80` random `(I,z)` cases at `|I| = 82`). O026's "`≤ n/M`" is the worst case (signatures with `≤ 2` zeros); for the bulk the tax is `2`, which raises §46(c)'s census by `7` bits and leaves `a^*, δ^*` unchanged. `[X]` §60(b)'s "`|I| = 86`, expected to fail" is superseded: the admissible subfamily on `82` coordinates has `(3^{82}+1)/4 = 2^{127.97} ≥ 2^{126.857}` members (`81` fails by `0.5` bits), the collision lattice is unchanged, and **the certificate is `λ_1(L_I) > 2\sqrt{82} = 18.11` in dimension `82`**, Gaussian `18.89`, ratio `1.043`, `2^{−9}` expected bad points. **Reduced in-session** (`fpylll 0.6.4`, `I = [0,82)`, `p = r_{\rm BLS12-381}`): shortest basis vector `35.06` (LLL), `29.38, 24.66, 23.69, 22.14` (BKZ-`10..40`), no vector in `[−2,2]^{82}` — evidence for the certificate, not a certificate; certification is exact enumeration to `0.96 × \text{GH}` in dimension `82`. **Depth `3`:** every `T = [0,64)∖\{0,w\}` and every layer at `n = 128` — `3 843` records, none zero, histogram `\{0: 3794, 1: 48, 2: 1\}`, the unique depth-`2` record §58's family at `(w,j) = (32,31)`, `v = 154 = 5h/2 − 6`: **no two-point defect reaches `8 \mid e_j(T)` at conductor `128`.** Harnesses `ns1003ad_depth3_scan128.py`, `ns1003ae_sign_condition.py`. **The prize is not proved.**

- **The effective routes to the named prime, mapped (NS1003 §60) `[P]`+`[T]`+`[X]`+`[D]`:** the certificate coordinates are forced — §46(b)–(d)'s values are subset sums of the half-system of `μ_{256}` — so the only freedom is the *subfamily* on which injectivity is claimed. For all ternary vectors supported on an index set `I`, **injectivity mod `p` is exactly `L_I ∩ [−2,2]^I = \{0\}`** with `L_I = 𝔭 ∩ ℤ^I` (rank `|I|`, `\det = p`), certified by `λ_1(L_I) > 2\sqrt{|I|}` (verified on every `I` at six small parameters). At the prize the parity-restricted family needs `|I| = 81` (`2^{127.38} ≥ 2^{126.857}`), and the Gaussian heuristic puts `λ_1(L_I) = 19.28` against the box radius `18.00` — ratio `1.071`, `2^{−12}` expected points in the certifying ball: **a finite, SVP-type certificate in dimension `81`, marginal but expected to exist, not computed here.** If §46(c)'s sign tax `2n/a = 2^8` applies to a subfamily the threshold is `|I| = 86`, where `λ_1^{\rm GH} = 17.50 < 18.55` and the certificate is expected to fail. **The `\sqrt p` threshold:** the budget `2^{126.857} = p^{0.498}`, and any family of that size has difference radius equal to `λ_1^{\rm GH}(𝔭)` to three decimals (weight `≤ 30` on `128` coordinates: `10.95` vs `10.88`) — the prize's certificate count sits exactly where lattice emptiness and lattice counting cross over, which is why every emptiness certificate is marginal and the counting form `(C𝔭)` is the only one with slack. **The `B`-term** of §59(c) is the cheap certificate: `λ_1^{\rm GH}(𝔭_a𝔭_{a'}) = 43.3` vs `22.6`, expected box points `2^{−212.5}`; `B = 0` makes `A = T/128` exactly (`B = 0, 0, 0, 1360, 32, 48` at the six small parameters, exactly as the energy floor predicts). **`[X]` Correction to the 2026-09-08 review's Coleman reading:** the norm in §54's identity `E_T(−Y^2) = E_{T̃}(Y)E_{T̃}(−Y)` is taken in the *evaluation* variable `Y`, not the tower parameter; `E_{T̃}(−Y)` is the Galois conjugate of `E_{T̃}(Y)` only when every element of `T̃` is odd (`3` of `4` test sets differ). Coleman's operator matches in form; the setting of his theorem does not; the "norm-coherent family" lead is withdrawn as posed. Harness `ns1003ac_effective_routes.py`. **The prize is not proved.**

- **The named prime: `(C𝔭)` is an ideal-lattice count (NS1003 §59) `[P]`+`[T]`+`[D]`:** `(C𝔭)` — the one place the named prime enters (§46(d)) — asks `\#(L∩[−2,2]^{128}) ≤ 2^{67}` for `L = \{v : Σv_iy_i ≡ 0 \bmod p\}`, `\det L = p = r_{\rm BLS12-381}`. §49(f) read it as a covolume-`p` sublattice of `ℤ^{128}`; **it is an ideal lattice.** `\det L = p` forces the `y_i` to be a half-system of `μ_{2h}`, so `\{ζ^{a_i}\}` is the power basis up to signs and `v ↦ Σv_iζ^{a_i}` carries the box onto itself and `L` onto **`𝔭 = (p, ζ−g) ⊂ ℤ[ζ_{2h}]`**, `N(𝔭) = p`. Since `2h \mid p−1` (`r` has `2`-adicity `32`) `p` **splits completely**; `\mathrm{Gal}` permutes the `h` primes simply transitively and `σ_b` is a signed permutation of the power basis, so **the box is Galois-stable and all `h` box-counts are equal**. **The energy floor:** for `0 ≠ α ∈ 𝔭`, `p = N(𝔭) \mid N(α) ≠ 0` and `|N(α)| = |\mathrm{Res}(V,X^h+1)| ≤ M(V)^h ≤ ‖v‖_2^h`, so **every relation has `Σv_i^2 ≥ p^{2/h}`**, at the prize `≥ 16`, and the floor is *attained* at `(2,5), (4,41), (4,73), (8,17), (8,97)` — the first **effective, unconditional statement at the named prime**, certifying `2^{78.6}` box vectors as non-relations (itself above the `2^{67}` budget, so not vacuous). Lying in `k` primes needs `p^{2k/h}`, so at the prize `k = 3` is impossible (`3947 > 4h = 512`) and inclusion–exclusion truncates: `T = hA − B` with `B` on energies `≥ 250`. **Two mechanisms priced out with exact deficits:** packing needs `λ_1 ≥ 103.5` while Minkowski caps `λ_1 ≤ \sqrt h\,p^{1/h} = 44.98` (best possible `2^{128.6}`, fails by `2^{61.6}`, for every prime of this size); and with the exact identity `\#(L∩\text{box}) = p^{−1}Σ_k∏_iD(ky_i)` the triangle inequality gives `(\mathbb{E}|D|)^h = 1.6422^{128} = 2^{91.6}` against the budget `2^{67}` — an overshoot of `2^{24.6}`, while the main term `5^h/p = 2^{42.35}` sits `2^{24.65}` below it. **So `(C𝔭)` is a phase-cancellation statement, and §46(d)'s `25` bits of slack are exactly consumed by the `L^1` loss of the kernel.** What remains: a short-vector *count* in an ideal lattice of a `2`-power cyclotomic ring — the Ring-LWE object — where the named prime's arithmetic can finally enter. Harness `ns1003ab_ideal_lattice_descent.py`. **The prize is not proved.**

- **The exact growth law of the worst family (NS1003 §58) `[P]`+`[M]`+`[X]`:** split `e_j(T) = P + ζQ` along `ℤ[ζ] = ℤ[ξ] ⊕ ζℤ[ξ]` (even/odd coefficient indices; `v(e_j) = \min(vP, vζQ)` when they differ). The family is self-similar under the radix-`2` split — `T_h = 2T_{h/2} ⊔ (2[0,h/2)+1)` — so `e_j(T_h) = Σ_lζ^{l^2}[h/2,l]_ξ\,e_{j−l}(T_{h/2})` with `ζQ` the odd-`l` and `P` the even-`l` half, `v([h/2,l]_ξ) = h − 2^{v_2 l+1}`, the even records of `T_{h/2}` units. **Measured exactly:** `v(ζQ_j) = h + 2^{b+1} − 6 + (h/2)[j = h/2−1]`, `b = v_2(j+1)`, for every odd layer at `h = 8..64`, and at the middle `v(P) = h/2 + 2M(h/2)` (the `l = h/4` term carrying the middle record one level down). Hence **`M(h) := v(e_{h/2−1}(T_h)) = \min(h/2 + 2M(h/2), 5h/2 − 6)`, `M(4) = 2`: `M = 2, 8, 24, 64, 154, 314, 634, 1274` at `h = 4, …, 512`, and `M(h) = 5h/2 − 6` for all `h ≥ 64`** (the branch wins forever once it wins) — the depth **saturates at `2`**, `v/h → 5/2`, the record is `≡ 0 \bmod 4` and `≢ 0 \bmod 8`; `[X]` §57's "unbounded" was an extrapolation from five points. The full profile of §57 follows: `v(e_j(T_h)) = h/2, h, h + 2^{b+1} − 6` for `b = 1, 2, ≥ 3`. Exact `O(h^3)` evaluation via Gaussian-binomial units `[h−1,l]_ζ = ∏U_{h−m}U_m^{−1}`, `U_m = (1−ζ^m)/(1−ζ^{2^{v_2m}})`, `2/(1−ω) = ∏_{c\ \rm odd≠1}(1−ω^c)` — `M(512)` in `37` s. What remains symbolic: the `Q`-law's `2^{b+1} − 4` digits of cancellation among `(j+1)/2` equal-valuation terms, four per extra pair — a `2`-adic finite-difference (Mahler/Kummer) identity among Gaussian binomials; deriving it would make the law a theorem. Whether any fold-injective set reaches depth `3` is open. Harness `ns1003z_growth_law.py`. **The prize is not proved.**

- **The ground state, the twisted product, and the refutation of `(K1^+)` (NS1003 §57) `[P]`+`[T]`+`[X]`:** the full half-system `H = [0,h)` has `e_l(H) = ζ^{l(l−1)/2}\binom hl_ζ` and **`v(e_l(H)) = h − 2^{v_2 l}`** for `0 < l < h` (from `v(1−ζ^m) = 2^{v_2 m}` and the Kummer-type identity `g(l)+g(h−l) = g(h)−h+2^{v_2 l}`, `g(N) = Σ_{m≤N}2^{v_2 m}`): every record of the ground state sits just below the shadow at a depth given by the `2`-adic weight of its index; `E_H(X)E_H(−X) = 1 − X^n`; and every record of `H∖\{a\}` is a unit. **Every fold-injective `T = (V∖s)∪(s+h)`, `V = H∖W`, is the ground state twisted at its defect: `E_T = E_H·E_s(−X)/(E_WE_s)`**, so `e_j(T)` is a sum of explicitly-valued ground-state terms and the deep regime is a *tie* among them — the `n = 16` deep cases are `e_3(H) − ζ^c(1+i)e_2(H) + iζ^{2c}e_1(H)`, two valuation-`7` terms cancelling to exactly `8`. **Searching the defect family `|W| = 2` exhaustively at `n = 64` refutes `(K1^+)`: `T = [0,32)∖\{0,16\}`, `j = 15`, has `e_{15}(T) ≠ 0` with every coefficient `≡ 0 \bmod 4`** (`v = 2h`; the random samples of §53 had missed it). The family `T_h = [0,h)∖\{0,h/2\}`, `j = h/2−1` — the ground state minus one coset of the order-`2` subgroup, at the middle layer, §5's "equality case is the coset" made exact — has `v = 2, 8, 24, 64, 154` at `n = 8..128`, `v/h = 0.5, 1, 1.5, 2, 2.4`: **the depth of the section ladder grows with the conductor, so no fixed number of `2`-adic layers (§§53–56) can prove `(K1)` uniformly**; the missing input is the whole tower at once — `[X]` corrected in §58: `M(h) = 5h/2 − 6` for `h ≥ 64`, the depth saturates at `2`. `(K1)` itself holds on the family. `[X]` retractions of `(K1^+)` written in place in §§53–56 and the ledgers; the identities and the `n ≤ 32` theorems stand. Next symbolic target: the exact growth law of `v(e_{h/2−1}(T_h))`, an explicit alternating sum of Gaussian binomials at `ζ_n`. Harness `ns1003y_ground_state.py`. **The prize is not proved.**

- **The integer form of `(K1^+)` (NS1003 §56) `[P]`+`[T]`+`[D]`:** in `B = ℤ[ζ_n]/4`, `z = ζ_n − 1`, the Eisenstein relation is `z^h ≡ 2(1+z^{h/2}) \pmod 4` (`v_2\binom hi = 1` only at `i = h/2`), so with the **integer Hasse digits** `D_m = Σ_{|S|=j}\binom{ΣS}{m}` of the lift, `e_j(T) ≡ Σ_{m<h}C_mz^m \pmod 4` with `C_m = D_m + 2D_{h+m} + 2[m ≥ h/2]D_{m+h/2}`: **`2 \mid e_j(T)` iff the `D_m` are even below `h`, and `4 \mid e_j(T)` iff moreover `D_m/2 + D_{m+h} + [m ≥ h/2]D_{m+h/2}` is even below `h`** — `(K1^+)` as a statement about parities and second binary digits of Hasse-derivative counts of integer subset sums, the antipode entering only through the offsets `h` and `h/2`; `0` disagreements on `37 000` pairs, never satisfied. **Resolution:** the half-arc identity fails at the augmentation (one count parity) for all `256` deep pairs at `n = 16`, but at `n = 32` the first failing modulus spreads over `\{1, 4, 8, 16\}` with `≈ 6\%` needing full resolution — **no coarse-level (fold-level, counting) argument can prove `(K1^+)`**. **First record:** `v(e_1(T)) = \min\{m < h : \#\{t ∈ T̃ : m ⊆_{\rm bits} t\} \text{ odd}\}` always exists (distinct residues mod `h`), so every odd power sum is explicit; Newton's identities do not carry this to `e_j` mod `4` (division by `j!`). The session ends with `(K1)` reduced to this elementary integer statement, true on antipodally closed sets, false on every fold-injective set tested, **unproved**. Harness `ns1003x_hasse_form.py`. **The prize is not proved.**

- **The carry law, decomposed (NS1003 §55) `[P]`+`[T]`+`[D]`:** the right side `R = Σ_{i<j}ē_iē_{2j−i}` is a sum over split pairs `(S_1,S_2)`; writing them as `(I, D) = (S_1∩S_2, S_1ΔS_2)`, the number of splittings of `D` (`|D| = 2e`) is `Σ_{a<e}\binom{2e}{a} ≡ \binom{2e−1}{e−1}`, odd iff `e` is a power of `2` (Lucas), so **`R = Σ_{2^a ≤ j}Σ_{|I|=j−2^a}u^{2ΣI}ē_{2^{a+1}}(T̃∖I)`** — a doubled core and one block of `2^{a+1}` singles; the `2`-adic tree governs the block *sizes* as well as the sums. Dividing by `ν`, the law lives in `𝔽_2[ℤ/h]`: **`4 \mid e_j(T) ⟺` deep and `Σ_{ΣS \bmod n ∈ [0,h)}u^{ΣS} ≡ u^{h/2}Σ_{ΣS_1+ΣS_2\ \rm even}u^{(ΣS_1+ΣS_2)/2}`** — the lower half-arc shadow (§51(a)'s half-plane functional) against the halved split-pair shadow; `0` disagreements with exact valuations on `32 000` pairs. **Antipodally closed sets `P ∪ (P+h)` satisfy the identity for every odd `j`** (`512/512` at `n = 16`; their odd records vanish), **fold-injective sets never do** (`0` of `259` deep pairs): `(K1^+)` is precisely the statement that "no antipodal pair" breaks a parity identity the antipode would establish, and the `a = 0` block shows the mechanism — the matching `S ↦ (S∖\{d\}, \{d, d+h\})` needs the antipode. What remains is to show no other combination of power-of-two blocks restores the identity. Harness `ns1003w_carry_law.py`. **The prize is not proved.**

- **The Frobenius tower (NS1003 §54) `[P]`+`[T]`:** for the integer lift `T̃ ⊂ [0,n)` of a fold-injective `T`, **exactly** `e_j^{(n)}(T) = e_j^{(2n)}(T̃)^2 + 2(−1)^jΣ_{i<j}(−1)^ie_i^{(2n)}(T̃)e_{2j−i}^{(2n)}(T̃)` (from `E(X)E(−X) = E^{(n)}(−X^2)`), so **the second `2`-adic layer at conductor `n` is the first layer at conductor `2n` of the same integer set**, the `r`-th layer is the wrapping data at `2^{r−1}n`, and `ē_j^{(n)}(T) = ē_j(T̃)^2` (the conductor-`n` shadow is the Frobenius square of the lift's shadow; it fails iff `ē_j(T̃) ∈ νA'`, `ν = z^h`). **Digit formula:** `ē_j(T̃) = Σ_m d_mz^m` with `d_m = \#\{S ⊂ T̃ : |S| = j, m ⊆_{\rm bits} ΣS\} \bmod 2` (Lucas). **Shallow valuation law:** `v(e_j(T)) = \min\{m : d_m = 1\}` whenever that is `< h` — a closed-form certificate for `e_j(T) ≠ 0`, uniform in the conductor, subsuming §28(b) (`m = 0`) and §29's ladder with its ties resolved; `0` failures on `40 000` pairs. Deep regime (`m_0 ≥ h` = shadow failure): `v = \min(m_0, h + ½v_{2n}(y))` unless tie, `y = Σ_{i<j}±e_i(T̃)e_{2j−i}(T̃)`. With `ε = (1−ζ_{2n})^n/2 ≡ u^h = 1 + ν`: **`4 \mid e_j(T) ⟺ ē_j(T̃) = νw` and `(1+ν)w^2 = Σ_{i<j}ē_i(T̃)ē_{2j−i}(T̃)` in `𝔽_2[ℤ/n]`** — so `(K1^+)` is a finite combinatorial statement in the digits (the **carry law**: the deep digits of layer `j` are fixed by the shallow digits of the other layers), with no cyclotomic arithmetic; `0` disagreements with exact valuations. **`ν`-ladder and Newton form:** `u^h = 1 + ν`, `ν^2 = 0`, and `Ē_{T̃} = Ē_V + νĒ_{V∖s}Ē_s^{\rm odd}` is §53's ladder with `ν` for `2`; the rung-`1` coefficient is `G_i(s) = Σ_{l=1}^{i}ē_{i−l}(V)p_l(s)`, `p_l(s) = Σ_{v∈s}u^{lv}` — **the section enters only through its power sums**, hence through the single element `p_1(s) = ē_1(s)` under Frobenius (`p_{2l} = p_l^2`) and Galois (`p_l = σ_l(p_1)`). **Lemma (two lines):** with `D = u\,d/du`, `D(R) = G_j^2 + G_jF_j = F_j^{\rm os}F_j^{\rm es}`, and both parts of `ē_j(T̃)` are antipodally balanced when `ē_j(T̃)` is, so **`R` is a Frobenius image throughout the deep regime** (`0` exceptions in `580` shadow failures) and the carry law is one equation: `ē_j(T̃) = (z^h + z^{3h/2})\mathrm{Fr}^{-1}(R)`. **In counts of the integer lift: `4 \mid e_j(T) ⟺ N_j(m) ≡ N_j(m+h)` and `N_j(m) ≡ R_{2m−h} \pmod 2` for all `m`**, `N_j(m) = \#\{S : |S| = j, ΣS ≡ m\}`, `R_l = \#\{(S_1,S_2) : |S_1| < |S_2|, |S_1|+|S_2| = 2j, ΣS_1+ΣS_2 ≡ l\}` — nothing cyclotomic remains; the antipode `h` and the doubling `m ↦ 2m` are the only traces of the domain. `(R1)` is now: a fold-injective `T` never satisfies both. Harness `ns1003v_frobenius_tower.py`. **The prize is not proved.**

- **The section ladder (NS1003 §53) `[P]`+`[T]`+`[M]`:** §52's identity expands exactly in the section: **`e_j(T_s) = Σ_{R⊂s}(−2)^{|R|}ζ^{ΣR}e_{j−|R|}(V∖R)`**, so the `2`-adic blocks of `h` digits (THE_PROOF §3's digit line) are graded by the order in `s`, and rung `r` (`2^{r+1} \mid e_j(T_s)`) is a degree-`r` condition on the indicator of `s` over `𝔽_2`. **Rung `1` is linear**: given the shadow `e_j(V) = 2E'`, `4 \mid e_j(T_s)` iff `E' ≡ Σ_{v∈s}w_v` with `w_v = ζ^ve_{j−1}(V∖v) \bmod 2 ∈ 𝔽_2[ℤ/h]` — some section reaches it iff `E' ∈ W = \mathrm{span}\{w_v\}`, and `w_v = Ψ(u^v)` for the single polynomial `Ψ(Y) = Σ_{i<j}ē_i(V)Y^{j−i}` (a Vandermonde-type object built from the lower records mod `2`); the deepest section is found by echelon reduction in the `z`-basis, no enumeration. **Measured: no section ever reaches rung `1`** — `0` of the `4` shadow failures at `n = 16`, `0` of `564` at `n = 32` (exhaustive), `0` of `38` found at `n = 64` — so **`(K1)` at `n ≤ 32` is proved by two section-free statements about sets of integers `V ⊂ [0,h)`** (rung `0`: `ē_j(V) ≠ 0`; rung `1`: `E' ∉ W`), and the quantitative **`(K1^+)`: `4 ∤ e_j(T)` for every fold-injective `T`** holds everywhere tested, with extremal valuation `2h − 2` at the middle layer `(k,j) = (10,5)` at `n = 32` (`28` at `(8,4)`, `26` at `(12,6)` — §40's masses) and `2h − 4` at `n = 64`. The valuation sub-rung `v(e_j(V)) < h + \min_v v(e_{j−1}(V∖v))` alone certifies `156/564`; the rest need the linear algebra. Odd `p`: the ladder runs in powers of `ζ_p − 1` and the depth is `≤ 1` at `9, 25, 27, 49, 81`. **`(R1)`: `E' ∉ W` whenever `ē_j(V) = 0`** is exactly the "layer-`2` leading coefficient when the parity count is even" that THE_COMPLETE_CHAIN §5 named as the missing input — now identified, computable, section-free, and all that is missing at every tested conductor. It is not proved. Harness `ns1003u_section_ladder.py`. **The prize is not proved.**

- **The smooth-domain properties applied to the minimal core problem (NS1003 §52) `[P]`+`[T]`+`[D]`:** the core problem in its most minimal form is a **Walsh-spectrum statement on the Boolean cube**: for a fold `V ⊂ [0,h)` and a section `s ∈ \{0,1\}^V`, `e_j(T_s) = Σ_{|S|=j}(−1)^{⟨s,1_S⟩}ζ^{ΣS} = \widehat{W_j}(s)`, and `(K1)` says every layer wave `W_j(S) = ζ^{ΣS}` has full Walsh support; `V` is unconstrained and the section is the only parameter. Each founding property is one operation on this object: the **ultrametric** is Pascal's leading term and §29's ladder (rung `0` for every `s`, silent at ties); the **strong antichain** (`\{ζ^u\}` a basis) makes the problem a statement about *counts* and kills *runs* of holes (`\mathrm{Res}(E_T(X),E_T(−X)) ≠ 0`, an even polynomial has antipodal roots — THE_PROOF §6's carry dichotomy) but says nothing about a run of length `1`; the **fold** `T_s ↦ 2V` **forgets the section**, which is why the shadow is section-free and why the induction on `2T` never closed; the **split** is the cube's two-block recursion (§42); **"signs cost `h` digits"** is the exact identity **`e_j(T_s) = e_j(V) − 2\,e_j^{\mathrm{odd}}(V,s)`** (`e_j^{\mathrm{odd}} = Σ_{|S∩s|\text{ odd}}ζ^{ΣS}`), so the shadow `Σ(2,h)` is the sign-free part and the core problem is the **integral equation `e_j(V) ≠ 2e_j^{\mathrm{odd}}(V,s)`** between two unsigned subset-sum sums; **duality** is complementation on the cube; the **carry dichotomy** is the problem itself at run length `1` (§51(e)). **The filter:** by §51(d) the statement is a prime-power one, so a mechanism can be *essential* only if it has a `p`-analogue — the Galois factor `⟨−1⟩×⟨3⟩`, `ℚ(\sqrt2)`, **Pell**, the orthogonal power basis (cubic lattice, §49) and the parity-of-energy lemma (§47) have **none** (at odd `p` the group is cyclic and `\mathrm{Tr}(ζ^a) = 0` unless `n/p \mid a`), so O026 §79(c)'s proof of safety(`3`) and §45's `k = 9` kill are `2`-specific special cases; what survives is ultrametric, antichain, fold, split, digit cost, Lucas, duality, carry, periodicity, uncertainty — all section-free or first-order in the section. **Minimal open instance:** the three section-free rungs (rung `0`, the shadow, the lonely coset) certify *every* pair at `n = 16`; at `n = 27` and sampled `32, 64, 81` the survivors are dense folds at middle layers — the `p`-uniform form of §40's `j = 4` masses. Harness `ns1003t_minimal_core.py`. **The prize is not proved.**

- **The parametric generalisations of the core problem (NS1003 §51) `[P]`+`[M]`+`[S]`:** which extensions of `(K1)` are true decides what a structural proof may use. **Real weights: false** — `e_1(a_tζ^t) = 0` for positive `a` iff the rays positively span the plane (`\{0,2,5\} ⊂ ℤ/8`, `a = (1,1,\sqrt2)`, exact), and zeros exist at every `j ≥ 2` (`71/217` affine classes at `N = 16`); so `(K1)` is a statement about `ℤ`-coefficients in the basis `\{ζ^u\}`, and **no convexity, Jensen, interlacing or potential-theory argument can prove it** — §48–§49's dictionary cannot become a proof. **Integer weights and multiplicities: true** everywhere tested (`84 128` products at `n = 8`, `384 064` at `n = 16`); the uniform part is the lonely-fibre criterion (`263/285` classes at `n = 16`); the parametric object is the multiplicative monoid `⟨1 + aζ^tX : a ∈ ℤ_{>0}, t ∈ T⟩`. **Prime powers: true** — `T ⊂ ℤ/p^m` one-per-coset of the order-`p` subgroup `⟹ e_j(T) ≠ 0`, exhaustively at `n = 9, 27, 25, 49` (`12.3` million pairs; criterion `e_j = 0 ⟺ N_j` constant on `(n/p)`-cosets), so the essential structure is the chain of subgroups of a cyclic `p`-group and nothing special to `2` (antipode, `ℚ(\sqrt2)`, Pell) can be load-bearing. **The shadow is a group-algebra statement** `Σ(p,M)`: some `j`-subset-sum count of a set `V ⊂ ℤ/M` is `≢ 0 \pmod p`; `Σ(p,p)` is proved for every `p` (`p ∤ \binom kj` for `k < p`, `\binom pj/p ≢ 0` for `V = ℤ/p`), hence `(K1_p)` at `m = 2`; above it `Σ` **fails at every `p`**, seeded by the complement of a partial coset of the order-`p` subgroup (all `4` at `(2,8)`, all `90` at `(3,27)` over `|W| ≤ 3`) because the full group's record is the nilpotent norm element `e_j(ℤ/M) ≡ cN`, `N^2 = 0` — and at `p = 2` the failure set **proliferates** one level up (`564` at `(2,16)`, `|V| = 6..14`, only `24` of the seed shape), while `(K1_3)` stays nonzero over every `(3,27)` failure tested. **Carry formulation:** `T = \{t̄ + (n/p)s(t̄)\}`, and `e_j(T) = 0` iff carry `+ ⟨s,1_{S̄}⟩` is equidistributed mod `p` on every residue fibre — the core problem is a family of exponential sums on the Boolean cube with no common zero. `[S]` Delvaux–Van Barel (LAA 2008, maximal rank-deficient submatrices of `F_{p^m}`), Loukaki (2412.08600, principal minors at `pq`), Malavolta–Rosen (2606.08662, NTT hyperinvertibility at prime order over all but finitely many `𝔽_p` — the `(E2)` shape). Harness `ns1003s_parametric_generalisations.py`. **The prize is not proved.**

- **The comb, uncertainty, and interference reading of `(CT)` (NS1003 §50) `[P]`+`[S]`+`[M]`:** the comb picture and §32(a)'s odd-frequency power identity are exact, but they do not prove `(K1)`. `(K1)` is Chebotarev at prime-power order (THE_COMPLETE_CHAIN §2), equivalent at prime order to Tao's additive uncertainty principle `|\mathrm{supp}f| + |\mathrm{supp}\hat f| ≥ p+1` on `ℤ/p` [Tao, MRL 12 (2005), arXiv math/0308286, `[S]`]. This additive bound fails on dyadic fold-injective supports: `S={0,2}⊂ℤ/8` has `2+6=8<9`, and `S={0,2,4,6}⊂ℤ/16` has `4+10=14<17` (see correction below and `UP_LOCUS_REFUTED_20260915`). Donoho–Stark's multiplicative form survives with combs as equality cases. Frenkel's `p`-adic proof reads a leading coefficient in the residue field; at `2`-power order this reduces to parity in `𝔽_2`, which §29(e) proves too weak. The interference reading of §48's `(CT)` has near-perfect destructive interference for `r≥4` at `N=32` (`min cos_a` near `−1`); the constant-modulus obstruction is the finite relative-difference-set list of §46. These are structural diagnostics, not a proof route. Harness `ns1003r_uncertainty_and_interference.py`. **The prize is not proved.**
- **[X] Correction to the uncertainty-locus claim (§50; `UP_LOCUS_REFUTED_20260915`):** the additive bound is **not** restored on all fold-injective supports. Exact witnesses are `S={0,2}⊂ℤ/8`, with `2+6=8<9`, and `S={0,2,4,6}⊂ℤ/16`, with `4+10=14<17`; both are half-combs. It is saturated on half-systems in the checked conductors, but that does not prove K1. Chebotarev/additive-uncertainty identification and the `𝔽_2` leading-digit obstruction remain valid. The simple additive-uncertainty route to K1 is closed; see `notes/UP_LOCUS_REFUTED_20260915.md` and `experiments/ns1003ef_uplocus.py`.

- **The geometric dictionary — three centres of gravity, the landscape, moments, energies, the lattice, the ground state (NS1003 §49) `[P]`+`[T]`+`[M]`:** "is the centre of gravity balanced?" has three objects and three answers. The **log-landscape** `U = \log|P(e^{iφ})| = Σ_t\log|2\sin\frac{φ−θ_t}2|` (the electrostatic potential of `T`) is balanced *exactly, for every `T`* — `\frac1{2π}\int U = 0` is Jensen's formula / Mahler measure `1` — and is therefore the wrong quantity, since it cannot tell a coset from a half-system. The **point cloud** `\{ζ^t\}` has centre `e_1/k`, **never** zero for fold-injective `T` (Lam–Leung; `0` of `6 544` at `n = 16`), with Galois-mean squared distance from the origin exactly `1/k`. The **signed wave** `Φ = ∏\sin\frac{φ−θ_t}2` has centre `\int Φ ∝ e_{k/2}`, and **its balance is the core problem** (`0` of `3 280`). A ball on `U` rolls into one of the `k` wells; the `k` hills between are where the charges' pulls cancel; for the coset every hump is identical (`(\max−\min)/\mathrm{mean} = 0.000`), for half-systems the humps differ by a factor `≈ 4` — **hilly, not flat**. The spectrum is a **bell**, `\mathrm{mean}|e_j|^2 = R_j−R'_j ≈ \binom kj`, so a lacuna would be a hole in the *middle* of the bell where the energy is largest; the coset is the pure tone `\sin\frac{kφ}2`. **Moments:** `p_r = \widehat{μ_T}(r)`; odd `r` are Galois conjugates of `p_1`, even `r` are folds, `p_2 = e_1(2T) = e_1^2−2e_2` — *the fold is the second moment*; `‖p_r‖^2 = \tfrac12Σ_v(m_v−m_{v+h})^2` is the antipodal imbalance of `rT` (§34(f)); `Σ_r|p_r|^2 = nk`. **Energies:** `‖e_j‖^2` is the antipodal imbalance of the `j`-th mass distribution `N_j`; the **total wave energy** `W(T) = Σ_j‖e_j‖^2 = \tfrac1{2π}\int|P|^2 = 2^k + Σ_{l≥2}2^{k−2l}(D_l−D'_l)`, the `l = 1` term vanishing *exactly* by fold-injectivity; the coset has `W = 2` (**lacunary = minimal wave energy**), while over all half-systems `W_{\min}(k) = 4,8,14,20,32,64,128` for `k = 2..8`, identical at `n = 16` and `32`, minimisers near-APs with one element flipped: `[M]` **a half-system carries at least half the generic wave energy, `W ≥ 2^{k−1}`**, tight at `k = 6,7,8` — the aggregate form of non-lacunarity. **Norms:** Galois `L^2` = Euclidean on `ℤ^h`, `|N(x)| ≥ 1`, AM–GM `‖x‖^2 ≥ |N(x)|^{2/φ}`, `M(P) = 1`. **The lattice:** `Tr(ζ^iζ^{−j}) = h[i=j]` (verified `m = 3..7`), so the power basis is orthogonal and **`ℤ[ζ_{2^m}]` is `\sqrt h·ℤ^h`, cubic** — over `\barℚ` there is *no* culprit lattice, only a nonzero integer vector `D_j(T)` in the plainest lattice there is; over `𝔽_p` the culprit is `(C𝔭)`'s covolume-`p` relation lattice `L ⊂ ℤ^{128}`, whose geometry is the equidistribution of `μ_{256}` in `𝔽_p` — the one place the named prime enters. **The ground state:** every Fekete minimiser of `−Σ\log|ζ^s−ζ^t|` contains an antipodal pair (`n = 16`, `k = 2,4,6,8`), so **the electrostatic ground state is forbidden to every half-system** — lacunarity is a ground-state property; `[M]` but the excess energy does *not* correlate with the middle coefficient, so distance from the ground state is not the monovariant; `(CT)` (§48(g)) still is. Harness `ns1003q_geometry_dictionary.py`. **The prize is not proved.**

- **The core problem, geometrically: an extremal sine product with full Fourier support — and the third value identity (NS1003 §48) `[P]`+`[T]`+`[D]`:** a fold-injective `T` is a **half-system** of `μ_n` (the `n/2` antipodal pairs are diameters; `T` takes at most one endpoint of each). From `e^{iφ}−e^{iθ} = e^{i(φ+θ)/2}2i\sin\frac{φ−θ}2`, on `|z| = 1`
  > **`P(e^{iφ}) = c\,e^{ikφ/2}Φ(φ)`, `Φ(φ) = ∏_{t∈T}\sin\frac{φ−θ_t}2 ∈ ℝ`, `c = (2i)^ke^{i(Σθ_t)/2}`, and `e_{k−j}(T) = (−1)^{k−j}c\,\widehatΦ(j−\tfrac k2)`.**
  `Φ` is a real trigonometric polynomial of degree `k/2` with `k = 2\deg` simple real zeros — **extremal** for the zero count — so **the core problem is: an extremal sine product whose zeros are `2`-power roots of unity, no two antipodal, has FULL FOURIER SUPPORT** (240 coefficients checked, 0 mismatches). And fold-injectivity is *exactly* the hypothesis that excludes the sparse extremal `\sin(dφ)`, which is extremal with only two nonzero coefficients and whose zero set is a full coset — saturated with antipodal pairs. Geometrically the middle coefficient is an **alternating sum of hump areas**, `|e_{k/2}(T)| = 2^k|Σ_i(−1)^iA_i|` (verified to 4 digits), and for the coset `\{0,4,8,12\} ⊂ ℤ/16` every hump area is equal to within `10^{−17}`, the alternating sum is `0`, and `e_2 = 0`: **the enemy is equal humps, and the coset is the unique configuration that makes them equal.** Since by §47 the `L^2` norm `‖x‖^2 = \mathrm{mean}_c|σ_c(x)|^2 = Σ_ix_i^2` **is** the Euclidean norm of the coefficient vector, the archimedean face is literally Euclidean geometry on `ℤ^{n/2}`, and Newton's `2e_2 = e_1^2 − p_2` with `‖e_1(V)‖^2 = |V|` (§32(a)), `‖e_1^2‖ ≥ ‖e_1‖^2` (Cauchy–Schwarz, **equality iff the modulus profile is constant** — §46(b)'s `⟨3⟩`-invariance) and `‖p_2‖ = ‖e_1(2V)‖ ≤ \sqrt{|V|}` (fold-injectivity makes `|2V| = |V|`) gives
  > **`\mathrm{mean}_c|σ_c(e_2(V))|^2 ≥ \tfrac14(|V| − \sqrt{|V|})^2`** — O026 §75(b)/§32(c)'s safety(`2`) made QUANTITATIVE, and **the third *value* identity §47(f) asked for**: `\mathrm{mean}|e_1|^2` is linear in the mass, `\mathrm{mean}|e_2|^2` at least quadratic. `0` violations over `12 615` fold-injective sets, worst ratio actual/bound `1.93`, generic value `\binom{|V|}2` — within a factor `2` of the truth.
  Finally the `L^2` recursion is **Pascal on average**: `Σ_{a∈ℤ/N}ξ^a = 0` gives `\mathrm{mean}_a‖e_r(V∪\{a\})‖^2 = ‖e_r(V)‖^2 + ‖e_{r−1}(V)‖^2`, so the generic energy is `\binom{|V|}r` and **the entire difficulty is the cross term `⟨e_r(V),ξ^ae_{r−1}(V)⟩`**, stated as `(CT)`: a worst-case lower bound on it implies safety(`r`) by induction on `|V|`, and `r = 2` above is exactly the case where it succeeds because `e_1^2` and `p_2` sit on different scales. **Measured yield: adding the value tests to §47's engine changes nothing at `j = 4`, depths 1–2 — 25 of 26 masses either way.** Harness `ns1003p_geometric.py`. **The prize is not proved.**

- **The parity lemma in general form — Parseval *is* the ramified residue — and its yield, measured (NS1003 §47) `[P]`+`[T]`+`[D]`:** §45's lemma is not about records. For **every** `x = Σ_{i<h}x_iz^i ∈ ℤ[z]/(z^h+1) = ℤ[ζ_N]`, `x\bar x` reaches `z^0` only on the diagonal, so `\mathrm{mean}_{c}|σ_c(x)|^2 = Σ_ix_i^2`, and mod `2` that is `Σ_ix_i = x \bmod 𝔭` (`ζ ≡ 1`, residue field `𝔽_2`):
  > **`\mathrm{mean}_c|σ_c(x)|^2 ≡ x \bmod (1−ζ)` — the Galois energy is ODD exactly when `x` is a unit at the ramified prime.**
  §45(c) is the case `x = e_j(V)`, where the residue is `\binom{|V|}{j}`. Verified on `1 200` random elements at `N ≤ 64` and all `95 204` records at `N = 8,16`. **This is where §42(g)/§43(f)'s "the two faces must meet" actually happens** — §32's archimedean average and §29's ramified valuation are one object mod `2` — *and that is a warning, because §29(e) already proved the mod-`2` shadow strictly weaker than the truth.* Second, the energy **splits at every depth**: the relative trace `\mathrm{Tr}_{ℚ(ζ)/ℚ(ξ)}(ζ^a) = D[D\mid a]` kills all cross terms, so `R_j − R'_j = Σ_{i<D}\mathrm{mean}|C_i|^2` (§37 is `d = 1`) and the parities are §45(f) with `\binom kj` the Vandermonde sum. **Audit:** every energy the chain names — `\mathrm{mean}|e_1|^2 = |V|` (§32), `\mathrm{mean}|p_r|^2 = |T|` for odd `r` (§34), the butterfly splitting (§37/§42), §40's fourth moment `E−E' = \mathrm{mean}|p_1^2|^2 ≡ |T|`, §42(d)'s `D` symbols, and a gap's vanishing energies (which just recover §28(b)/§30) — is **automatically consistent**. The lemma bites in exactly one place: **where two DIFFERENT energies are pinned equal**. That is now an engine: variables `x_{c,r} = \log|σ_c(e_r(V_c))|`, relations `x_{c,0} = x_{c,n_c} = 0`, duality `x_{c,r} = x_{c,n_c−r}` and `Σ_cx_{c,r_c} = Σ_cx_{c,r'_c}` for each two-element fibre (§43), propagated by union-find with cancellation; a forced equality gives the **parity test** `\binom{n_a}{r_a} ≡ \binom{n_b}{r_b}`, a forced zero gives the **unit test** (`\binom{n_c}{r}` must be odd, and `r = 1` forces `n_c = 1`). Cross-checked against exact null-space linear algebra over `ℚ` on `1 206` profiles: **`0` disagreements**. Unaided it rediscovers `(3,6)`, `(6,3)`, `(3,4)` (mean test), `(4,5)`, `(5,4)` (`|e_1| = |e_2|`, `\binom51` odd vs `\binom52` even) and `(4,9)`, `(4,13)` (`|e_1| = |e_3|` — the `q ≡ 1 \bmod 4` rule, *found* rather than assumed), and leaves `(4,4)`, `(4,6)`, `(5,5)`, `(3,7)` alone. **Yield, measured: at `j = 4`, over all splits, all depth-`2` profiles and depth `3` for `k ≤ 19`, exactly one mass dies — `k = 9`, so 25 of 26 remain**; at depth `1`, `j = 3` kills `k = 8`, `j = 5` kills `k ∈ \{8,9\}`, `j = 6,7` kill nothing. **So the parity lever is fully exploited and exhausted**: any further interaction of the two faces must use the *value* of the energy, not its residue, and the chain has only two value identities (`\mathrm{mean}|e_1|^2 = |V|`, and §40's fourth moment) — a third, most naturally pinning `\mathrm{mean}|e_2(V)|^2`, is the next thing to look for, and §46(b) says it cannot come from a new Galois mechanism. Harness `ns1003o_parity_audit.py`. **The prize is not proved.**

- **The soundness currency, and the 2-power Galois group (NS1003 §46) `[P]`+`[T]`:** `(E0)` is an *equality*, `ε_{\mathrm{mca}}(𝒞,1−ρ−a/n) = \max_ℓ|\mathrm{Cert}_a(ℓ)|/|𝔽|` — a **count** with no adversary and no running time in it. So **SWIFFT-style safety cannot be substituted**, for three separate reasons: the quantity is information-theoretic and the IOP soundness it feeds is proved against an *unbounded* prover (computational assumptions enter only later, at Fiat–Shamir); the SIS regime is inverted (SIS *compresses*, so collisions must exist and security is their being hard to find); and **hardness of search never implies non-existence** — the temptation to say "short vectors in `L` are hard to find, so assume there are none" at `(C𝔭)` is a non-sequitur. **But the requirement is a threshold, not zero:** at the menu `ε^*|𝔽| = 2^{126.857}` certificates, and `δ^*` is where the count crosses it; safety(`j`)/§99 is an ingredient of `(S)` (only the classified configurations pierce, so the count *is* the census), never the bound. A conditional proof therefore does not win the prize, and "the hash has no collisions at all" is strictly more than is needed. On the algebra side one line from `(ℤ/2^m)^× = ⟨−1⟩ × ⟨3⟩` (`\mathrm{ord}(3) = 2^{m−2}`, `−1 ∉ ⟨3⟩`, verified to `m = 16`) makes §45's dichotomy **exhaustive**: those are exactly the campaign's two operations — `σ_{−1}` is self-inversive duality, `σ_3` is Newton's `p_3 = σ_3(p_1)` — and since `|σ_c(x)| = |σ_{−c}(x)|` the **modulus profile is a function on the cyclic `⟨3⟩ ≅ ℤ/2^{m−2}`**, on which duality moves nothing. So horizontal/vertical is a *decomposition of the group*, there is no third mechanism, field descent's hypothesis is exactly `⟨3⟩`-invariance of the profile, and **the missing datum at `j = 4` is `p_4`, which is not a `⟨3⟩`-translate of `p_1` because `4` is not a unit** — §41(d) named the right object. Corollary: the three quadratic subfields are `ℚ(i)`, `ℚ(\sqrt2)`, `ℚ(\sqrt{−2})` and **exactly one is real, `ℚ(\sqrt2)`** (`ζ_8+ζ_8^{−1} = \sqrt2`), so **O026 §79's Pell equation `m^2−2v^2 = 1` is forced by the field, uniformly in the conductor**. Fermat audit: the **little theorem** is load-bearing and already in (`μ_n ⊆ 𝔽_p^×` iff `n \mid p−1` — the smooth domain, and *the same condition SWIFFT needs*; `v_2(r−1) = 32` at the menu); the **two-square theorem** is the `m = 2` case of the field-descent norm condition and hence the *shape* of a descent endgame — a **second arithmetic test on the energy value** `R_j − R'_j`, of exactly the kind §45's parity lemma is; **Kummer's carry theorem / Lucas** are already load-bearing (§29's `μ_i`, §45's `\binom q3 \bmod 2`); **Fermat primes / Gauss–Wantzel** is framing (a purely `2`-power conductor is the all-quadratic tower, i.e. the butterfly); **FLT / regular primes** is out of scope at `p = 2` (Weber's class-number problem is the right `2`-power analogue and is already shelved). From the article, what is already ours: Ramanujan sums (§32), the unitary DFT and FFT (§37/§42), `1/z = \bar z` (duality), `Φ_{2^m} = z^{2^{m−1}}+1` (§38), and the **root-of-unity filter** — series multisection *is* the grouping that defines §42's `C_i`. Harness `ns1003n_currency_and_generators.py`. **The prize is not proved.**

- **The field descent applied, and the parity of the Galois energy (NS1003 §45) `[P]`+`[T]`+`[X]`:** Schmidt's theorem consumes `α\barα = n ∈ ℤ`, and that hypothesis is *intrinsically* `|σ_c(α)|` **constant** over the embeddings (`α\barα` is conjugation-fixed and `σ_c(α\barα) = |σ_c(α)|^2`; an algebraic integer with all conjugates equal is rational). Record the simplification it forces: `σ_{−c}` is the complex-conjugate embedding of `σ_c`, so **`|σ_c(\bar x)| = |σ_c(x)| = |σ_{−c}(x)|` always** — hence duality reads `f_V(r) = f_V(|V|−r)` and §43's two-term relation reads `f_S(3)f_U(1) = f_S(1)f_U(3)`, **both at a fixed embedding**. Every modulus relation the depth-`1` system yields is therefore **horizontal in `c`**, while field descent needs a **vertical** statement; the campaign's only vertical mechanism is Newton's `p_r = σ_r(p_1)`, which §41(d) showed is one equation short at `j = 4`. **So field descent does not apply at `\min(p,q) ≥ 4`, and §44(c)(ii) is retracted `[X]`** — the regime is right, the hypothesis absent. What *does* work is a new and very cheap lemma, **the parity of the Galois energy**: `\mathrm{mean}_c|σ_c(e_j(V))|^2 = R_j − R'_j ≡ \binom{|V|}{j} \pmod 2` (because `R_j−R'_j = Σ_{v∈\text{half}}D(v)^2` and `D(v)^2 ≡ N_j(v)+N_j(v+N/2)`), of which **NS1002 §28(b) is the `e_j = 0` case** — strictly stronger, since it constrains the energy's *value*. Verified on all `417 027` pairs `(V,j)` at `N = 8,16`. Three kills follow, all the same template (a duality coincidence collapses the two-term relation onto ONE part, the mean identity evaluates its energy, the parity lemma refuses the value): **`p = 4` forces `\mathrm{mean}|e_3(U)|^2 = q`, impossible for `q ≡ 1 \bmod 4`**; `(3,6)` is §41(c) in one line (`f_S(1) ≡ 1` against mean `3`); `(3,4)` makes `e_2(S)e_2(U)` a unit while `\binom42` even forces `v(e_2(U)) ≥ 1`. **Consequence: at `k = 9` the splits `(3,6),(4,5),(5,4),(6,3)` all die — the mass `k = 9` is dead and §40's 26 masses become 25.** By-product: reducing `C_i` at the ramified prime gives the **mod-`2` shadow per butterfly component**, `Σ_{r∈R_i}∏_c\binom{n_c}{r_c} ≡ 0 \pmod 2` at every depth — strictly stronger than §28(b) (Vandermonde makes `\binom kj` the *sum* of the components); at `k = 8` only the split `(4,4)` survives. Harness `ns1003m_field_descent.py`. **The prize is not proved.**

- **The sparsity criterion — and why sparsity cannot close the keystone (NS1003 §43) `[P]`+`[T]`+`[X]`:** given full safety at conductor `N = n/2^d`, every part `V_c` is fold-injective at `N`, so in §42(b)'s equation `C_i = Σ_{r∈R_i}ξ^{⌊⟨r⟩/D⌋}∏_ce_{r_c}(V_c)` **every product indexed by the fibre `R_i = \{r : Σr_c = j,\ r_c ≤ |V_c|,\ ⟨r⟩ ≡ i\}` is a nonzero element of the domain `ℤ[ξ]`**. Hence **(SP)**: `e_j(T) = 0 ⟹ |R_i| ≠ 1` at every depth — *a singleton fibre is an outright contradiction, and a two-element fibre is verbatim O026 §79's two-term relation* `∏_ce_{r_c}(V_c) = −ξ^δ∏_ce_{r'_c}(V_c)`, i.e. §42(g)'s modulus rigidity handed over. Depth `1` has the closed form `|R| = ν+1`, `ν := \min(j,|S|,|U|,|T|−j)`, so (SP) reads **`ν ≥ 3`**: this proves **safety(`1`), safety(`2`) and their duals with no analysis and no citation**, gives `\min(|S|,|U|) ≥ 3` for **every** `j` (§40(d) had it only at `j = 4`, through additive energy), and settles §41(a) as arithmetic on compositions — `ν = 3` splits `R` as `2+2` so **both** equations are two-term (O026 §60(b)'s pair equations), `ν = 4` splits `5 = 3+2` so **exactly one** is (`(Q_4)` yes, `(P_4)` no). At maximal depth `|R_i| = N_j(i)+N_j(i+n/2) = 2N_j(i)`, so **every fibre is even** — the mod-`2` shadow of §36, recovering NS1002 §28(b) by summation, and the ladder therefore inherits §29(e)'s ceiling. The fibre-size multiset is an **exact affine invariant** (`t ↦ ut+s` sends `⟨r⟩ ↦ u⟨r⟩+sj`), so *searching the dilation orbit for a sparser presentation is futile* — a closed direction. `[X]` **And sparsity does not close the keystone:** the witness `T = \{0,1,2,3,4,5\} ⊂ ℤ/16`, `j = 3` has fibre sizes `[2,2]`, `[2,2,3,3]`, `[2,2,2,2,3,3,3,3]` at depths `1,2,3` — no singleton anywhere, in any affine position — yet `e_3(T) ≠ 0`; and the reach of (SP)+the two-term lever decays `100% → 96.8% → 54.8%` at `n = 16, 32, 64`. §42(g)'s reading "(KS) is really a sparsity statement" is **retracted**. What is left is the fibre-`≥3` regime, where only cancellation arguments can work; §43(f) names the target — §42(e)'s inversion `x = −H^{−1}(R+Δe_0)` read as an **identity** in `e_1(T)` and its `D−1` character twists, which both the archimedean (§32(a)) and ramified (§29) faces control. Harness `ns1003l_sparsity.py`. **The prize is not proved.**

- **The double butterfly: a record is a twisted-Hankel system whose symbol is the record itself (NS1003 §42) `[P]`+`[T]`+`[D]`+`[X]`:** split `T` by its residue mod `D = 2^d` in one step — `V_c = \{(t−c)/D : t ∈ T,\ t ≡ c\ (D)\} ⊂ ℤ/(n/D)` — and
  **`E_T(X) = ∏_{c<D}E_{V_c}(ζ^cX)`** with `Σ_c|V_c| = |T|` *exactly* and every part fold-injective (§37(b) iterated; the squaring fold has neither property). Since `1,ζ,…,ζ^{D−1}` is a `ℚ(ξ)`-basis, `e_j(T) = Σ_{i<D}ζ^iC_i` and **`e_j(T) = 0 ⟺` all `C_i = 0`**. **Index lemma:** the pure term `e_j(V_c)` lands in `C_{jc\bmod D}`, so **`D \mid j ⟹` every index-`j` record sits in `C_0` alone** and `C_1,…,C_{D−1}` carry index `≤ j−1` only — *precisely the obstruction §41(d) named at depth 1, removed at depth `\log_2 j`.* At `j = D` those equations are a `ξ^{−1}`-twisted **Hankel** system `C = Hx + R + Δe_0` with `x_c = ξ^ce_{j−1}(V_c)`, `H = (A_{i+c})`, `A_m = ξ^{−⌊m/D⌋}e_1(V_{m\bmod D})` (`A_{m+D} = ξ^{−1}A_m`), `Δ = Σ_cξ^c[e_j(V_c)−e_1(V_c)e_{j−1}(V_c)]`; row `0` is the only row an index-`j` record occupies. Its **symbol is the record itself**: `Hv^{(η)} = S(η)u^{(η)}` for `η^D = ξ`, `S(ζθ) = Σ_{t∈T}θ^{t\bmod D}ζ^t`, **`S(ζ) = e_1(T)`**, and all `D` symbols are nonzero for fold-injective `T` at `n ≥ D^2` (the twist `t ↦ t + s(t\bmod D)(n/D)` preserves fold-injectivity; Lam–Leung). Hence `\det H = ±∏_ηS(η) ≠ 0` and **`x = −H^{−1}(R + Δe_0)`**: the vanishing is *transported, never destroyed* — the reduced `(D−1)×D` system pins `x` to the line spanned by `x^{\ker}_c = Σ_ηη^c∏_{η'≠η}S(η')` and `C_0 = 0` fixes the point. **So safety(`j`) can never be proved by inconsistency at one level; it needs a descent with a monovariant, and the mass is the only one the butterfly conserves.** New unconditional kill: a *primitive* fold-injective exact zero of `e_4` of mass `≥ 4` **meets at least three of the four classes mod `4`** — two adjacent classes give `C_1 = e_3(A)e_1(B)`, `C_2 = e_2(A)e_2(B)`, `C_3 = e_1(A)e_3(B)`, three single products in a domain, killed by safety(1),(2),(3); two opposite classes drop the conductor. The **keystone `(KS)`**: Newton (`e_3 = [σ_3α − α^3 + 3αβ]/3`) makes the system `σ_3`-semilinear with *coefficients that are conjugates of their own unknowns*, and both closed instances (§79's `j = 3`, §41(c)'s `(3,6)`) degenerate to a pinning of `N_V = e_1(V)\overline{e_1(V)}`, which `\mathrm{mean}_cσ_c(N_V) = |V|` then collapses; `(KS)` is that this always happens. `[X]` the constant-modulus form of that lever is **false** — `V = \{0,1\} ⊂ ℤ/4` has `|α| = |σ_3α| = \sqrt2`. Harness `ns1003k_double_butterfly.py` (which also finds **no** fold-injective zero of `e_4` at `n = 16` exhaustively or in `6·10^4` samples at `n = 32`). **The prize is not proved.**

- **The butterfly split — the recursion the smooth domain provides (NS1003 §37) `[P]`+`[T]`+`[C]`:** split `T` by **parity**, not by folding: `S := T_e/2`, `U := (T_o−1)/2 ⊂ ℤ/(n/2)`. Since `ζ^{2t} = ξ^t` and `ζ^{2t+1} = ζξ^t`, **`E_T(X) = E_S(X)E_U(ζX)`** — the Cooley–Tukey butterfly at the level of record polynomials. And, exactly, **`T` is fold-injective at conductor `n` iff `S` and `U` are fold-injective at conductor `n/2`** (two evens differ by `n/2` iff their halves differ by `n/4`; an even and an odd differ by an odd number). *The campaign's descent `T ↦ 2T` does not preserve fold-injectivity — which is exactly why O026 §99's induction never closed. The parity split does.* Two consequences one conductor down: `ℤ[ζ_n] = ℤ[ξ] ⊕ ζℤ[ξ]` gives `e_j(T) = P + ζQ` with `P,Q ∈ ℤ[ξ]` and **`e_j(T) = 0 ⟺ P = Q = 0`**, the relative norm being the *anisotropic* form `P^2 − ξQ^2` (`ξ` has no square root in `ℚ(ξ)`); and the **Galois energy splits additively**, `R_j − R'_j = M(P) + M(Q)`, because every cross term carries a Ramanujan sum `c_n(\text{odd}) = 0` at a `2`-power conductor. So §32(a)'s form of §99 says exactly that `P` and `Q` do not both vanish, and §99 is **one convolution lemma from an induction on the conductor** (`(K1′)`: fold-injective `S, U` with all records nonzero `⟹` `P`, `Q` not both zero; base cases `m ≤ 2` and `S` or `U` empty are immediate). Harness `ns1003i_butterfly.py`. **The prize is not proved.**

- **A gap, count-free; and the safety keystone *is* block rigidity (NS1003 §35) `[P]`+`[T]`:** with `A = E_T(−X)`, `B` its degree-`g` truncation, `A = B + X^{g+L+1}C`, the gap has four equivalent forms and none of them counts anything. **Wronskian:** `A'B − AB' = X^{g+L}[(g+L+1)CB + X(C'B−CB')]`, of degree exactly `k+g−1`, so `φ = B/A` has a critical point of multiplicity `g+L` at the centre of the polygon and Riemann–Hurwitz closes on the nose, `(g+L)+(k−L−1)+(k−g−1) = 2k−2`. **Prony:** `p_r(T) = Σ_{i≤g}α_i^r` for `r ≤ g+L` — the Fourier data of `T` is `g`-sparse on that window. **Hankel:** `rank(p_{a+b+1})_{0≤a,b<h} ≤ g` for `2h−1 ≤ g+L`. **Squeeze:** `E_T` is self-inversive, so the gap drags its mirror `[k−g−L,k−g−1]`; once the two meet (`2(g+L)+1 ≥ k`) the support is pinned to two end blocks, `E_T = G + ωX^{k−g}G^*`, and `E_T(x) = 0` reads `X^{k−g}G^*/G = −ω^{-1}` — **`T` is one full fibre of the degree-`k` unimodular map of NS1002 §21, so the safety keystone and block rigidity are the same equation**. In the extremal case `L = k−g−1` with `2g < k` the mirror gives `e_j = 0` for every `0 < j < k`, hence (Galois shells) `k` is a power of two and **`T` is a full `μ_k`-coset** — two lines, no enumeration. Finally the elementary Prony/Vandermonde rigidity would close everything once `L ≥ k−2g`, while the mirror forces `L ≤ k−2g−1`: **the subgroup families saturate the elementary bound by exactly one**, which is the structural reason the keystone is hard. Harness `ns1003g_gap_wronskian.py`. **The prize is not proved.**

- **A gap puts the power sums on a rank-`g` recurrence (NS1003 §34) `[P]`+`[T]`+`[P as cited]`:** if the record polynomial of `T` has a gap `e_{g+1} = ⋯ = e_{g+L} = 0`, then Newton's identities look back only `g` steps for the whole run, so **`p_j(T) = Σ_{i=1}^gα_i^j` for every `j ≤ L' := g+L`**, where `Σ_{j≤g}e_j(T)X^j = ∏_{i≤g}(1+α_iX)` is the truncation of `E_T` at the gap (exact, `16 602` checks at `n = 8, 16`). Two facts collide with that: `p_j(T) = e_1(jT)` is a sum of `k` roots of unity so `|σ_u(p_j)| ≤ k` at every place, while §32(a) pins the Galois mean of `|p_j|^2` at **exactly** `k` for odd `j` and pair-free `T`. Hence `g = 0` gives `e_1 = 0` against mean `k > 0`, and `g = 1` gives `|e_1|^{L'} ≤ k` hence `k ≤ k^{2/L'}` hence `k ≤ 1`: **a pair-free set with `|T| ≥ 2` has no gap of any length starting at index `1` or `2`** — unconditional, uniform in the conductor, containing NS1003 §32(c)'s `e_2 ≠ 0` and extending it from one silent record to a run. For general `g`, Turán's second main theorem bounds `ρ = \max|α_i|` by `ρ^{L'} ≤ k(2eL'/g)^g`, whence **`k^{1−2/L'} ≤ g^2(2eL'/g)^{2g/L'}`** and `k ≲ g^2`: a long gap can only sit at a position `g ≳ \sqrt{|T|}`. At the prize (`|T| = 516 095`, `L = 8192`) a silent run cannot begin before index `544` nor end after `515 551` — the gap is confined to the middle, exactly where the ramified ladder (§29) and the archimedean average (§32) both lose their grip. Harness `ns1003f_gap_recurrence.py`. **The prize is not proved.**

- **The 2-adic potential of a block family, and the first branch reduced to `s' = 1` (NS1003 §33) `[P]`+`[T]`:** three disjoint blocks with collinear locators satisfy `P_3 = (1−θ)P_1 + θP_2`, so `P_3(ζ^t) = θP_2(ζ^t)` for `t ∈ B_1`; with `v(ζ^s−ζ^t) = 2^{v_2(s−t)}` (§29(b)) this says the differences of the **ultrametric potential** `D(B,t) = Σ_{s∈B}2^{v_2(s−t)} = |B| + Σ_{a≥1}2^{a−1}N_a(B,t)` are constant on each block — *the blocks are equipotential sets*, the `𝔭`-adic shadow of "the blocks are the level sets of a rational map". It holds in both branches with no tiling hypothesis and is selective (`12 216` of `120 120` disjoint triples at `(16,2)`, `9 188` of `10 510 500` at `(16,4)`, keeping every collinear triple). Second, the **first branch folds**: if `s' ≥ 2` then `\deg E ≤ M−2`, so all blocks share `e_1`, and under `(TIL)` the block sums add to `e_1(μ_n) = 0`, so each is `0`; Lam–Leung then makes every block antipodally closed, `F` and `E` even, `s'` even, and squaring folds the family to a first-branch tiling at `(n/2, M/2)` with `s' ↦ s'/2` and `\deg Ẽ ↦ \deg Ẽ/2`. Hence **`s'` is a power of two**, **`\deg Ẽ = 2` forces `M = 4`** (matching `ns1002f`'s censuses), and **(FB3) under `(TIL)` is exactly the single statement `s' ≠ 1` for `M ≥ 4`** — the mirror image of NS1001 §20(d)'s reduction of the affine branch to `s ≠ 1`, so both branches are now the one statement `\mathrm{ord}_0ρ̃ ≠ 1`. Harness `ns1003e_block_potential.py`. **The prize is not proved.**

- **The archimedean face of a record (NS1003 §32, `notes/PRIZE_PROOF_NS1003_20260907.md`) `[P]`+`[T]`:** the Ramanujan sums of a `2`-power conductor give `Σ_{u∈(ℤ/n)^×}|σ_u(e_j(T))|^2 = \tfrac n4Σ_v(N_j(v)−N_j(v+n/2))^2 = \tfrac n2(R_j−R'_j)` with `R_j`, `R'_j` the numbers of ordered pairs of `j`-subsets with equal, resp. antipodal, sums; so the **Galois mean of `|e_j|^2` is the nonnegative integer `R_j − R'_j`** and **O026 §99 is exactly the inequality `R_j > R'_j`**. Vanishing is stable under every dilation (`e_j(T) = 0 ⟹ e_j(T^u) = 0`), so a counterexample would be a whole orbit and one good dilate refutes it. **safety(2) follows in five lines, uniformly in the conductor:** `e_2(T) = 0 ⟺ e_1(T)^2 = e_1(2T)`; for pair-free `T` the fold `2T` is a set of `k ≥ 2` distinct roots of unity so `|σ_u(e_1(2T))| < k` at *every* place, while the Galois mean of `|e_1(T)|^2` is *exactly* `k` — contradiction. This settles precisely the `256` coefficients §29's ramified ladder leaves undecided at `n = 16` (all of them `(k,j) = (4,2)`): **the ramified face fails at ties and the archimedean face has none**. Finally the quadratic fold identity `E_T(X)E_T(−X) = ∏(1−ζ^{2s}X^2)`, i.e. `Σ_i(−1)^ie_ie_{2j−i} = (−1)^je_j(2T)`, makes the fold's records the autocorrelation of `T`'s and descends a gap `e_{g+1}=⋯=e_{g+L}=0` to a gap of the fold of length `≈(L−g)/2` — halving the conductor at **constant** `|T|`, unlike NS1002 §27(b)'s splitting descent. Harness `ns1003d_galois_energy.py`. **The prize is not proved.**

- **Both halves of the prize are one count (NS1003 §31, `notes/PRIZE_PROOF_NS1003_20260907.md`) `[P]`+`[T]`+`[D]`:** for a union of `μ_M`-cosets `T = ⨆_{y∈Y}yμ_M` one has `E_T(X) = ∏_{y∈Y}(1−(−1)^My^MX^M)`, so `e_M(T) = ∓e_1(\widehat Y)` with `\widehat Y = Y^M ⊆ μ_{n/M}` — **O026 §115(b)'s certificate is a subset sum of roots of unity**, and every census in the campaign is a *distinct-subset-sums count*. Lam–Leung evaluates it exactly: the sum depends only on the ternary state of each antipodal pair, giving `3^{N/2}` distinct sums (`9, 81, 6561` at `N = 4,8,16`, verified) and, under the size constraint the rate imposes, `\mathrm{cen}(h,s) = Σ_{u≥d,u≡d(2)}\binom hu2^{h−u}`, `h = N/2`, `d = |h−s|`. **So the `3` in every census of the campaign is the ternary redundancy of subset sums on a `2`-power polygon**, the attack at rung `8192` is four lines of algebra rather than `(E1)`'s `2^{55}`-node enumeration, and the answer point has a closed form which yields, at `n = 2^{20}` and the BLS12-381 field, `δ^* = 0.4921865` (`ρ = 1/2`, reproducing the corpus), and **the three new rows `0.7421865` (`1/4`), `0.8671865` (`1/8`), `0.9335928` (`1/16`)** — all far above the Johnson radius and within `≈2^{−7}` of capacity, which answers [ABF26] §1.3's headline question on the attack side. Structurally the chain collapses to two ingredients, `(S)` *which sets pierce* and `(C)` *how many distinct certificates they give*, each over `ℚ̄` and over `𝔽_p`: the attack is `(S)+(C)` for one line, safety is `(S)+(C)` for all lines, `(E1)` and `(E3)` are the same theorem at different quantifiers, and **the named prime enters only through `(C𝔭)`** — `#(L ∩ [−2,2]^{128}) ≤ 2^{67}` for the relation lattice `L = {v : Σv_iy_i ≡ 0 mod p}`, `det L = p`, a `128`-dimensional lattice count in place of a `2^{55}`-node search. Harness `ns1003c_two_term_census.py`. **The prize is not proved.**

- **The record calculus at the ramified prime, and the defect count (NS1003 §§29–30, `notes/PRIZE_PROOF_NS1003_20260907.md`) `[P]`+`[T]`:** expanding `E_T(X) = ∏_{s∈T}(1+ζ^sX)` at any point `−ζ^{−t}` of the polygon gives the exact triangular identity **`e_j(T) = Σ_{i≤j}\binom{k−i}{j−i}ζ^{t(j−i)}\tilde e_i`** with `\tilde e_i = e_i(\{ζ^s−ζ^t\})`; since `v(ζ^s−ζ^t) = 2^{v_2(s−t)}` at the ramified prime `𝔭 = (1−ζ)`, **the Newton polygon of a record is the `2`-adic distance profile of `T` from `t`**, and because the residue field is `𝔽_2` every leading coefficient is a parity count: `v(\tilde e_i) ≥ W_i` (sum of the `i` smallest distances) with equality iff the number of minimal-weight `i`-subsets is odd, and `v(e_j) = \min_iμ_i`, `μ_i := \tfrac n2v_2\binom{k−i}{j−i} + v(\tilde e_i)`, whenever that minimum is attained an odd number of times — so a *unique* minimiser certifies `e_j ≠ 0`. NS1002 §28(b) is the `i = 0` rung; the ladder decides `296/296` pair-free records at `n = 8` and `41 296/41 552` at `n = 16`, but **not** all of them, and the mod-`2` shadow `ℤ[ζ_n]/(2) = 𝔽_2[ℤ/(n/2)]` is *strictly weaker* (4 fold-injective sets at `n = 16`, 564 at `n = 32` have a vanishing group-algebra record and a nonzero true one) — so **no argument factoring through reduction mod `2` can prove O026 §99**. The bottom rung alone settles the third piece of `(O2ℤ)`: a gap of length `L` is `L` consecutive non-submasks of `|T|`, so `L ≤ maxrun(|T|)`; the base-`M` recursion `maxrun(Mc+q) = \max(maxrun(q), M(maxrun(c)+1)−q−1)` plus `q + maxrun(q) ≤ M−1` gives **`q + L ≤ M − 1`, defect + gap ≤ period − 1**, for `c = 2^t−1`, sharp with exactly NS1002 §27(c)'s extremal families (multiplicities `140, 112, 56, 16` at `n = 16`); at the prize `a = 8193` forces the period up to `2^{14}` and the defect down to `≤ 8191`. This is the upper bound on the defect that O026 §126(d)'s `(S1-rec)` has been missing. Harnesses `ns1003a_record_valuation.py`, `ns1003b_gap_size_bound.py`. **The prize is not proved.**

- **The master congruence of a tiling pencil (NS1002 §21, `notes/PRIZE_PROOF_NS1002_20260906.md`) `[P]`+`[T]`:** reducing the tiling identity `X^n − 1 = ∏_j(F̂ + (−1)^Mω_jG^*)` modulo its own numerator gives **`X^n − 1 ≡ −(G^*)^N (mod X^sG)`** (using `∏_jω_j = −1`), one congruence of degree `M` carrying the arithmetic of `(TIL)`. Its `X`-adic part says `(G^*)^N ≡ 1 mod X^s`, i.e. **`p_k(G) = 0` for `k < s`** (equivalently `e_1(B_j),…,e_{s−1}(B_j)` are the same for every block), so by Newton **`s ≥ (M+1)/2` forces `G = X^d` hence `d = 0`: the blocks are the cosets** — the whole upper half of the `s`-range closed unconditionally, superseding NS1001 §20(b). Its `G`-adic part is the **star identity `r^n − 1 = −G^*(r)^N` at every root of `G`**, whence `∏_{x∈μ_n}G(x) = (−1)^d\mathrm{Res}(G,G^*)^N`; with the Szegő formula `\mathrm{Res}(G,G^*) = \exp(−Σ_k|p_k|^2/k) < 1` (roots inside the disc) this is the energy identity `NΣ_k|p_k|^2/k = \mathrm{Re}Σ_jp_{nj}/j`, and it kills `d = 1` in four lines — in particular **`M = 2`, `s = 1`, removing the Poonen–Rubinstein citation from the fold tower**. Analytically `ψ'(θ) = s + Σ_i P(x,r_i)` (Poisson kernels), a non-Blaschke place needs `2d ≥ M`, and in the Blaschke case `ρ` is inner with `ρ(0) = 0`, so it preserves Lebesgue measure and `Σ_{x∈B_j}1/ψ'(x) = 1` per block. Exhaustive search: at `(n,M) = (8,2),(16,2),(16,4)` the *only* tiling with collinear locators is the coset one. Open: `s = 1`, `d = M − 1 ≥ 3`, where `(TIL)` says the partition `\{A_η\}` of `μ_n` by `η = G/G^*` is orthogonal to the block partition. **The prize is not proved.**

- **The first branch is the self-inversive pencil (NS1002 §22) `[P]`+`[T]`:** when all block products are equal, `E(0) = 0`, the pencil parameters `λ_j` lie on one real line, and after the normalization `(F+λ_1E, τE, t_j ∈ ℝ)` **both `F` and `E` are `α`-self-inversive**, `α = (−1)^M\overlineω`; hence `σ := −F/E` maps the circle to `ℝ ∪ ∞` (the real form of the affine branch's `ρ : T → T`). Writing `E = X^{s'}Ẽ`: `\deg E = M − s'`, **`\deg Ẽ = M − 2s'` is even and `Ẽ` is self-inversive**; the branch's master congruence `X^n − 1 ≡ F^N (mod E)` gives, mod `X^{s'}`, **`p_k(F) = 0` for `k < s'`, so `F` is lacunary with support `\{0\} ∪ [s', M−s'] ∪ \{M\}`** and every block is an `M`-set with `e_1 = ⋯ = e_{s'−1} = 0`; mod `Ẽ` it is the star identity `e^n − 1 = F(e)^N`. **`\deg Ẽ = 0 ⟺ s' = M/2 ⟺` the blocks are unions of two `μ_{M/2}`-cosets swapped by a reflection — the dihedral tilings** (`M = 2`: the mirror pairs `\{x, ζ^a/x\}`, `a` odd), so first-branch rigidity is the single statement `\deg Ẽ = 0`, first open case `\deg Ẽ = 2`. The Cayley transform `ρ̃ = (σ−i)/(σ+i) = \barα W^*/W`, `W = F − iE`, `W(0) ≠ 0`, puts both branches into **one** shape: a degree-`M` map `ρ = c∏(z−a_i)/(1−\overline{a_i}z)` unimodular on `T` with `n/M` full fibres tiling `μ_n`; the affine branch is `\mathrm{ord}_0ρ = s ≥ 1`, the first branch `\mathrm{ord}_0ρ = 0`, and block rigidity is a Ritt-type "power or Chebyshev" theorem for the polygon. Exhaustive over **all** pencils at `(n,M) = (8,2),(16,2),(16,4),(32,2),(64,2)`: exactly the cosets in the affine branch and exactly the dihedral tilings in the first branch, with the predicted multiplicities. **The prize is not proved.**

- **BLOCK RIGIDITY IN THE AFFINE BRANCH, PROVED (NS1002 §§23–26, `THE_BLOCK_RIGIDITY_THEOREM.md`) `[P]`+`[T]`:** §23 pins the Blaschke radius from both sides (the energy identity `NΣ_k|p_k|^2/k = \mathrm{Re}Σ_jp_{nj}/j`, the harmonic identity from Löwner measure preservation and `Σ_{x∈B_j}1/ψ'(x) = 1`, the Newton bound `E ≥ m^{2d}/d^3`, and `S = Σ_i\log\frac1{1−|r_i|^2} ≤ \frac{N}{N−1}d(d−1)\log2`), closing `d = O(\sqrt{\log n})`. **§24 closes the branch outright**: the Galois dilation `σ_a` carries the block pencil to the pencil of the dilated blocks, and because the fibre values `ω_j = e_M(B_j)` are *roots of unity* it intertwines with the `a`-th power map, **`ρ_a(x^a) = ρ(x)^a`**; clearing denominators gives a polynomial of degree `≤ 2a\deg G` vanishing at `rM` points, so for every odd `a ≤ r/2` it vanishes identically and **`G(X)^a = σ_a(G)(X^a)`**, whence `a \mid \deg G` and `G ∈ ℂ[X^a]`. Sharp per-`d` form: `\deg G ≥ 1 ⟹ rM ≤ 2a_0(\deg G)\deg G` with `a_0(d)` the least odd `a ≥ 3` not dividing `d` — tight at `(M,d) = (2,1)` and `(4,2)` against the exhaustive census, and asymptotically `\deg G ≥ 1 ⟹ r = O(\log M/\log\log M)`. Hence `r ≥ 26` and `M ≤ 15015` force `\deg G = 0`: **every block is a coset of `μ_M`. At the prize (`n = 2^{20}`, `M = 2^{13}`, `r = 63` of `N = 128` fibres) block rigidity in the affine branch is proved** — no fold tower, no `2`-adic input, no Poonen–Rubinstein. §25 measures the **first branch** exhaustively (`\deg Ẽ ≥ 1 ⟹ r ≤ 2` at four conductors; conjecture (FB3): three equal-product blocks are dihedral orbits) and shows why §24 degenerates there (the fibre values are real parameters, not roots of unity; the replacement is the vanishing of every `3×3` minor of the `e_i` vectors over `ℚ(ζ_n)^+`). §26 restates everything in the prize's own idiom: **a block family is a set of pairwise-disjoint-support minimum-weight codewords of `RS[𝔽, μ_n, M+1]` on one line**, the branch dichotomy is whether the line's direction vanishes at the centre of the polygon, and after the unimodular normalization the object is a real trigonometric pencil of degree `M/2` whose members have the maximal number of real zeros at polygon phases. Remaining in block rigidity: (FB3); then **propagation** (NS1001 §14(e)), `(E2)` effectivity and `(E4)`. **The prize is not proved.**

- **The gap theorem and the Lucas criterion (NS1002 §§27–28) `[P]`+`[T]`:** by O026 §§116(e), 117(d) the safety half's central conjecture (O2ℤ) is a statement about **gaps** of `E_S(X) = ∏_{s∈S}(1+ζ^sX)`. **§27** proves the *fold lemma* — `[X^{2j}]F = [X^j](GH_e)` and `[X^{2j+1}]F = [X^j](GH_o)` for `F = G(X^2)H(X)` — so with `S = P ⊎ Q` (antipodal pairs, pair-free rest) one gap at conductor `n` becomes **two** at `n/2` with `L ↦ ⌊L/2⌋`, `q ↦ ⌊(q+|Q|)/2⌋`; telescoping gives `2^jq_j ≤ q + (|S| − 2^j|S_j|)` where the bracket is exactly the minimal defect for period `2^j`, so **the descent's bookkeeping *is* the periodic-plus-defect decomposition**, its depth is `⌈\log_2a⌉` (THE_PROOF's staircase as a corollary of the product structure, the archimedean twin of O026 §116(b)'s Galois shells), and `2^jL_j = L` is conserved — O026 §127's (S1-rec) in gap form. The conjecture's sharp shape `|D| + q = M − 1 − L` is verified exhaustively over **all** subsets at `n = 8, 16`, with the recursive escapes identified; the base is O026 §99 (pair-free ⟹ no vanishing record, re-verified) and the quantitative base is **(TOE)** (`E_S·H` with `\deg H = q < |S|` has a gap `≤ q`; zero vanishing Toeplitz minors among `138\,128` at `n = 16`, while the unrestricted form is refuted by `S = \{ζ,ζ^3\}` at `n = 8`). **§28 proves a piece of §99 outright:** `e_j(T) = 0 ⟺ N_j(v) = N_j(v+n/2)` for every `v`, so for **every** divisor `d` of `n/2` each residue class of `j`-subset sums mod `d` is hit an even number of times; `d = 1` gives **`\binom{|T|}{j}` even**, i.e. **`e_j(T) ≠ 0` whenever `\binom{k}{j}` is odd** — for every multiset on a `2`-power polygon, with no fold-injectivity hypothesis, uniform in the conductor, sharp at `T = μ_n`, and giving the first infinite family (`k = 2^a − 1`) for which O026 §99's conjecture is a theorem; `d = 2` sharpens it to a mod-`4` congruence. Checked on all `4741` vanishing records over `μ_{16}`. (An earlier draft's claim of `n/4` *independent* mod-`2` conditions one conductor down is `[X]` — those are implied by the balance.) **The prize is not proved.**

- **Signed relation counts at `n=128` (O026 §171) `[D]`:** random point exactly trivial; odd polygon point `1.5×/2.4×/4.2×` (moment inequality `ρ ≤ 2^{−22.8}`, coefficient-type closure holds); antipodal point `7.9×/30.5×/116×` (all unbalanced counts equal, harmless by pair-invisibility); a label point collapses. The prize is not proved.
- **Möbius rigidity and the constant-term characterization (O026 §170) `[P]`+`[D]`:** the record ratio of `S''∪{x}` is a Möbius function of `x`; polygon record ratios are polygon incidences of that map; the map is dihedral for a positive fraction of pair parts without collapse only when the functional's shift vanishes on `𝔽[Y]_{≤59}`, i.e. for the constant-term functionals — the `π`-mechanism is characterized; the residue is that the point `(φ(W̃),φ(YW̃),φ(Y²W̃))` of a 59-set never lies on a three-incidence Möbius locus, the accident in its final linear form. Handoff in `notes/HANDOFF_O026_20260906.md`. The prize is not proved.
- **The shift recursion (O026 §169) `[P]`+`[D]`:** removing one point turns a linear capture into a record ratio, giving the exact bound `P_n(φ) ≤ 1/(N+1−n) + (joint vanishing of the shift)`; two-point functionals at non-polygon points have zero-fibre at most `1/(N+1−n)` unconditionally (an anti-concentration theorem for the subset-product ratio), polygon points add exactly the collapse term; the layer-1 census is exactly `(1/60)Σ_{S''}` of the polygon roots of an explicit quadratic, whence `P(layer 1) ≤ 2/69 + …`, 0.6–2.5 bits short of (β″-poly); the missing piece is that these quadratics rarely have polygon roots beyond the constant-term mechanism; layer-3 hubs complete at conductor 32. The prize is not proved.
- **Antipodal positivity (O026 §172, note `ANTIPODAL_POSITIVITY_20261012`) `[P]`+`[T]`+`[D]`:** the remaining safety mathematics is one principle — cancellations of 2-power roots of unity are only inherited antipodal pairs, with valuation parity as the 2-adic sign; Stieltjes is the strict interlacing of σ- and τ-slopes, a birth costs at most one tick, the σ half follows by an inf-convolution induction modulo one lemma; (K1) is the exchange lemma (a pairing of subset sums must use a single swap); list decoding on the Poincaré disk is Blaschke rigidity. The prize is not proved.
- **Non-ideal pencils: the induced small pencil (O026 §168) `[P]`+`[D]`:** each pair part induces a pencil on the twist space, and the census is the sum over pair parts of the pair-free census of the induced pencil — the same problem at sizes `2j` without pair parts; ideal pencils have a constant induced pencil, the `π`-pencil a degenerate one at layer 2; degeneracy at layer `j` costs `j−1` conditions and no constant-term construction reaches `j ≥ 3`; the layer-3 reflection family is captured by `⟨(Y+κ)^2,Y⟩^⊥` but costs four conditions on the pair part; the final form of the safety half is stated. The prize is not proved.
- **Ideal pencils in closed form (O026 §167) `[P]`+`[D]`:** with `μ(x) = ((x+s)/(x−s), (x+s')/(x−s'))` a twist of any size is forced iff the product of the `μ`-images of its points returns to the curve `μ(ℙ^1)`; hubs (odd sets with `q | B_F`) have all one-point sub-twists and supersets forced; the five-set pencil's census is `5·C(124,60) + C(123,59) ≈ 1.35·C(128,62)`; the bad point of a pierced set is the class of its odd locator part modulo the kernel, so an ideal pencil's census is the size of a product set in `𝔽_r^×`; random-point relation counts are exactly trivial. The prize is not proved.
- **The geometric form (O026 §166) `[P]`+`[D]`:** a set is pierced iff the line through the even and odd parts of its locator meets the attacker's codimension-2 kernel; at layer 2 the twist is the line `δ = τβ − I` (slope = record ratio, intercept = `β=0` invariant), the pair part is a point, the line at infinity is layer-1 piercing and the reflection families are the parallel classes; Cauchy–Schwarz gives `census_2 ≤ C(128,60) + 2^{88} + Σ_q (F(q)−1)N(q)`, so all excess is collision of the annihilator map, and collisions are aligned captures of derived flats `K/q`; the constant-term capture is evaluation at the centre, a fixed point of the rotation group. The prize is not proved.
- **Twist invariants at conductor 256; (β″) as an aligned capture (O026 §165) `[P]`+`[D]`:** exact fibres over all pair-free 4-twists of `μ_{256}`: `e_3/e_1` has the 256 reflection fibres of 8064 and nothing above 40 elsewhere, the `β=0` invariant has all fibres 4; the polygon-ratio part of (β″) is the number of 61-subsets of `μ_{256}` with at most one odd point whose locator lies in the kernel (rank 2) — the aligned capture at size 61; the constant-term functional is the only non-collapsing linear capture with a polynomial fraction (`1/128`), so (β″) is conjectured sharp at the `π`-pencil. The prize is not proved.
- **The `π`-pencil, (β″), and an explicit moment inequality (O026 §164) `[P]`+`[D]`:** `[X]` §163(b)/(β′): the `π`-pencil (constant-plus-top-coefficient functional with an evaluation pair) pierces `2^{115.7}` pair parts at layer 1 with polygon record ratio and has layer-2 census `0.94·C(128,62)` (verified at conductor 32); the correct residue (β″) carries the label-compatibility multiplier `m_S(m_S−1) ≤ 1122`; an explicit Halász-type moment inequality (`ρ ≤ 2^{−24.85}·R_4^±/R_4^{triv}` at `n=128`) is proved and closes the coefficient-type pencils conditional on the relation count. The prize is not proved.
- **The layer-1 census is the crux; Littlewood–Offord (O026 §163) `[P]`+`[D]`:** `[X]` §146(a): a pair part pierced at `|c|=2` with rank-2 image carries ≈4032 twist classes at `|c|=4`, and one functional makes every record ratio a polygon point, so safety needs the rank-2 layer-1 census `≤ 2^{−10}·C(128,60)` (β′); for two-point pencils this is a subset-product pair on a Möbius curve, bounded via collision energies by a one-dimensional concentration at `2^{−20}` — Halász `k=4` in `𝔽_r^×`, relation counts at most 3× trivial. The prize is not proved.
- **The structural lines at layer 2 (O026 §162) `[P]`+`[D]`:** five-set identity `A_{F∖x} − xB_{F∖x} = B_F` — a quadratic pencil forces the five 4-sub-twists of any 5-set (extremal census `≥ 1.35·C(128,62)`, margin 2.35 bits; `[X]` §146(e)(i)); reflection identity `e_3 = κe_1` — 8064 twists on one line, reachable only through layer-1 piercing; `[X]` §161(c)'s crude maximum; the layer-2 residue splits into quadratic accidents and a linear-capture concentration needing only `2^{−12}` (Littlewood–Offord/Halász regime). The prize is not proved.
- **The layer theorem and the effectivity form (O026 §161) `[P]`+`[D]`:** for every pencil the census at 8193 is at most a sum over twist sizes `2j` of pair-part counts times a polygon-only incidence maximum (largest number of twist subspaces met by one line of `ℙ^j(𝔽_r)`); allowance equation `Σ_j w_j N^{(j)}_{max} ≤ 4.92`, design `0.35`; the smooth domain makes every incidence a polynomial condition on a finite prime-independent configuration space, so safety holds for all sufficiently large smooth primes and only the effective threshold is missing; `(★′)` certificate costs `2^{55}` nodes. The prize is not proved.
- **The transfers (O026 §160) `[P]`+`[D]`:** decoding, Fourier, random-walk, Laurent, digital, number-theoretic, Galois and binary-field
  transfers of the safety residue each either keep the prime and the accident or forget both; the attacker always lifts to a cyclotomic
  pencil of bounded height (about the covering radius of `𝔭`, `≈ 11`), which pairs with wedges of height `2^{124}` and buys nothing; and the
  smoothness hypothesis `n ∣ r − 1` is exactly the condition making Frobenius trivial on the polygon, so the prize's field is the one with
  no Galois action. What transfers: the attack (size against `r`), the structure half, the characteristic-0 count. The prize is not proved.
- **The problem from all its faces (O026 §159) `[P]`+`[D]`:** the safety residue is one coincidence, a polygon-derived vector lying in an
  attacker-chosen subspace; at the archimedean place it is rigid, at the prime over 2 it is the tree (field-independent, the structure half),
  under dilation it is equivariant (which dies at the finite place), and at `𝔭` the only tool is size against `r` — enough for the attack's
  small family, nothing for the safety's free subspace. The domain's coset offset is invisible (lemma); its group structure gives the block
  theorem over every field; its tower continues upward in `𝔽_r` to `μ_{2^{32}}`, so every attacker functional is a ternary vector of unbounded
  height and "cyclotomic versus field" is height (lemma). The prime-field absence of additive structure is why the heuristic is excellent
  and why nothing proves it. The prize is not proved.
- **The attack at 8192 on a generic-absence lattice statement (O026 §157) `[P]`+`[D]`:** restricting the two-term line's witnesses to base
  sets whose ternary vector lives on 82 chosen antipodal pairs (a parity gadget and a binary gadget realize the sign condition for every
  vector) gives census `≥ 3^{82} = 2^{129.96}` against the allowance `2^{126.86}`, and the only prime-dependent input is that an explicit
  84-dimensional lattice of determinant `r` has no nonzero vector in `\{−2..2\}^{82}×\{−1,0,1\}^2`: box `2^{193.6}` against `r = 2^{254.9}`, absence
  generic with 61 bits of margin, certified by one exact SVP in dimension 84. The `2^{84}` count with `2^{42}` short vectors is no longer
  needed. The prize is not proved.
- **The safety residue at `|c| = 4` as a point–line incidence (O026 §158) `[P]`+`[D]`:** the incidence form is `⟨β_S, I(c)⟩` with `I(c)` three
  invariants of the twist and `β_S` three quadratic forms of the pair locator; (IB′) at `|c| = 4` says no line `I(c)^⊥` in `ℙ^2(𝔽_r)` carries
  more than `2^{104.6}` of the `2^{124}` points `β_S`; designed pencils are the case where all `β_S` coincide. Locates, does not bound. The prize
  is not proved.
- **Which monomial pencils are census-bearing; the `|c| = 4` identity; the attack certificate's price (O026 §156) `[P]`+`[D]`:** the `(e_0,e_{j'})`
  certificate depends on one record, invariant under coset swaps for `M' > j'`, so small `j'` are far below budget and the dangerous monomial
  pencils are the middle ones, whose twisted incidences are weighted silent records of order `j'−1` (six tower levels, beyond §154's first-order
  bound). At `|c| = 4` the incidence says a ratio of consecutive records of the pair labels equals a twist invariant. The attack certificate:
  the `ℓ^1` Fourier bound on fibres is `2^{66.8}` under equidistribution of the `μ_{256}`-orbits (the corpus's `π^2/9` is the variance of
  `\log|1+2\cos 2πx|`), moment certificates die on the diagonal `19^{128}`, and enumeration remains the only certificate. The prize is not proved.
- **The chain in final form, budget corrected (O026 §155) `[P]`+`[D]`:** the prize's allowance is `ε*·|𝔽| = r/2^{128} = 2^{126.86}` at BLS12-381,
  not `2^{128}`; the known extremal census `2^{124.41}` has `2.45` bits of room. Ten steps: certificates, periodic classes, twists, descent,
  unaligned sets, forcing, local structure, the ring count (theorems), then (★_{8192}) `N_p < 2^{76.0}` (a short-vector count in `𝔭`) and (IB′)
  `d_2(C_𝒱) > |𝒱| − 2^{126.57}`. No field-free chain exists: the answer point is a property of `𝔭` (radix fields make the attack elementary and
  short-vector-rich ideals lower the point). (IB′) is a rank-drop, not a ternary witness, so the corpus's `N_0 ≤ 3` condition is superseded in
  form. The prize is not proved.
- **The energy bound closes (L2) for the second record (O026 §154) `[P]`+`[D]`:** the coefficient norm of the square of a cyclotomic integer is
  the fourth moment of its embeddings, so a ternary element of weight `ρ` whose square has coordinates bounded by `B` has `ρ ≤ 8B`; an
  `e_2`-silent subset of the 128-gon has a pair-free part of at most 18 points, the `e_2`-silent 61-sets number at most `2^{99.3}`, and the
  `(e_0,e_3)` pencil's twisted census over `ℤ[ζ]` is below `2^{100}` — the first unconditional count of a twisted family. The same bound
  controls the pair-free part at every tower level; it is archimedean and says nothing mod `p`. The prize is not proved.
- **(L2) for the second record is a quadratic Littlewood–Offord problem (O026 §153) `[P]`+`[D]`:** sets with a prescribed first record are
  counted exactly (forced ternary representative plus a balanced set); a prescribed second record splits into a pair-free part and a
  first-record condition on the pair labels, with the pair-free part entering through the sign form `Q_Λ(ε) = Σ_{λ<λ'}ε_λε_{λ'}s_λs_{λ'}`; the count is
  dominated by pair-free parts whose sign form has small ternary support, and bounding it needs exponential anticoncentration of a quadratic
  form in `±1` variables over `ℤ[ζ]`, open. The local extension bound saves only a factor `N'−m+1`. The characteristic-0 theorem is this
  statement. The prize is not proved.
- **The ring side is a count too (O026 §152) `[P]`+`[D]`:** monomial pencils do have twisted certificates over `ℤ[ζ]` — the `(e_0,e_3)` pencil has
  `≥ 2^{35}` of them from pair parts with a silent second record — so the characteristic-0 theorem bounds a count. A silent record splits along
  antipodal pairs into a weighted silent record of the labels one conductor down, which classifies the `e_2`-silent sets completely (forced
  ternary representative of `e_2` of the pair-free part plus any balanced set) and makes every monomial-pencil incidence a tower of weighted
  silent records. The characteristic-0 safety theorem is (L2) summed over twists for monomial pencils and the O2ℤ conjecture for general
  cyclotomic pencils. The prize is not proved.
- **The two counts as problems and as conditions on the prime (O026 §151) `[P]`+`[D]`:** the answer point needs only the weak star at 8192 —
  the prime ideal `𝔭 = (p, ζ_{256} − g)` (a density-½ knapsack/SIS lattice) has fewer than `2^{74.9}` vectors of `ℓ_∞`-norm `≤ 2`, expected `2^{42}`,
  certifiable by a `2^{84}` bounded enumeration and not by any bound — and (IB′) at 8193, which is the second generalized Hamming weight of
  the evaluation code of the accidental augmented locators exceeding `|𝒱| − 2^{127.88}` (Max-2-Lin, NP-hard family). The corpus's distinctness
  star is not needed. Both are properties of `𝔭`, so no `p`-independent proof exists. The prize is not proved.
- **The block theorem for every census-bearing word (O026 §150) `[P]`+`[D]`:** a rank-one pattern word with an arbitrary direction on the rows
  sees a twisted set through the polyphase blocks of the twist's locator convolved with the direction (`\mathrm{row}_i = Σ_λ g(λ)(V_UΔ)_{i+λM}`);
  twists with independent convolved blocks are invisible, the residue is the `Δ`-self-pierced twists (rank at most twice the plain one), and
  §§136–149 extend verbatim: every line pierced by a positive fraction of a periodic class at 8193 is covered. The prize is not proved.
- **The valuation method (O026 §149) `[P]`+`[D]`:** the `(0,2)` minor identity on the augmented twist reads `6p_5 = 5p_3(p_2 + 2P)`, whose sides
  have 2-adic valuations `128 + v(x)` and `≥ 129 + v(x)` in `ℤ[ζ_{256}]` (the factor `p_2 + 2P` is twice a sum of an even number of roots of unity), so
  the `(e_0,e_2)` pencil has no twisted certificates in characteristic 0 — the first two-generator identity closed, by 2-adic size rather than
  Galois-equivariance; general `(0,j')` is a finite digit-law comparison. The prize is not proved.
- **The link dichotomy (O026 §148) `[P]`+`[D]`:** for a fixed twist and a core of `m−1` pair labels, the incident one-label extensions are the
  polygon points of a projective line meeting the Segre quadric: at most two, or the whole star (a ruling — locally forced with one free point,
  or correlated on one set — or a plane section, three conditions on the pencil). Full stars over an `(m+2)`-label sub-polygon force the twist
  globally (§147). Undesigned pencils have link degree `≤ 2`, bounding each twist's incidence family by `2C(124,m−1)/m`, a constant-factor
  saving sharp for Steiner-like designs; the local method saturates at one label. (IB′) says the incidence hypergraphs are nowhere near
  designs. The prize is not proved.
- **The locator-spanning theorem (O026 §147) `[P]`:** the `D`-th symmetric powers of the `m`-subset locators of any `(m+D)`-point set form a
  basis of `\mathrm{Sym}^D` (characteristic `> D`), so no nonzero form of degree `D` vanishes on all `m`-subset locators of `≥ m+D` points. Hence a
  twist forced on the pair parts of any `(m+2)`-label sub-polygon is forced everywhere, by a quadratic pencil: §146's classification of
  designable families is unconditional. With `D = 1`: no certificate fibre contains a full 63-label sub-family. The prize is not proved.
- **The quadratic pencils force twists (O026 §146) `[P]`+`[D]`:** `[X]` on §142(d) — a pair-free twist can be forced for every pair part. For
  `|c| = 2` the even/odd plane depends only on the pair part (one certificate per pair part, `≤ C(128,61)` unconditionally). For the pencils
  with kernel `q·𝔽[Y]_{≤60}` (`q` quadratic) the incidence form is multiplicative in the pair part and a twist is forced iff `q` divides
  `A_c − yB_c` for some `y`: a line (`|c| = 4`) or a curve in the plane of quadratics; two twist-classes can be designed together, four at
  `β = 0`; every family forced for all pair parts arises this way. Extremal census at 8193 `≥ 1.25·C(128,62) ≈ 2^{124.4}` given distinctness,
  margin `≈ 3.6` bits; (IB) refined to (IB′). The prize is not proved.
- **The field statement, isolated (O026 §145) `[D]`:** (IB) — fewer than `2^{128} − C(128,62)` hyperplanes of the attacker's pencil through a
  codimension-2 subspace of `𝔽_p^{63}` contain the even/odd plane of a twisted 124-subset of the 256-gon; equivalently the decimated word is
  pierced at rung 2 at conductor 256 by a twisted set for fewer than that many `γ`. Sizes, heuristics (`2^{251.5}` twisted sets, `≈ 122`
  designable incidences, `2^{−3.5}` expected accidents), why no symbolic tool reaches it (no Galois over `𝔽_p`, non-additive, sparse, TIV-shaped),
  and the complete list of non-symbolic obligations: (IB) at every level, the §143 coincidence families, (A1′)'s accidents, ★. The prize is
  not proved.
- **The deeper levels and the polyphase form of self-piercing (O026 §144) `[P]`+`[D]`:** a level-`k` twist pierces a free-row pencil iff the
  `2^k`-plane of residue parts of its descended locator lies in one hyperplane of the attacker's pencil (codimension `2^k − 1`); the monomial
  `(0,1)` pencil at level `k` is a `(2^k−1)`-free-point statement with a `μ_{2^k}`-symmetric part (level 2 open). A twist is self-pierced iff
  its polyphase matrix has rank `≤ q`, iff its locator times a `μ_M`-periodic factor has a full-block record gap; a linear factor is impossible;
  unions of `2^kq` sub-cosets are self-pierced whenever `q ≥ 2^k`. (A1′) is the rank statement. The prize is not proved.
- **The unaligned sets (O026 §143) `[P]`+`[D]`:** a set missing `m` defect points is pierced iff its completion is pierced at rung `M+1−m`
  by the same certificate and the part of the completed locator times the word above the window vanishes at every missing point; small
  non-gapped twists and restricted-block-independent twists then carry the certificate of an aligned set (the twist is arbitrary: §132's
  core). The unaligned sets add no certificate except through gapped small twists (records silent on a middle window) and restricted
  self-pierced twists, both overdetermined coincidences; periodic-minus-point gapped twists need a silent record of the labels. The prize
  is not proved.
- **One free point, two silent records (O026 §142) `[P]`+`[D]`:** a Plücker minor of the descended set vanishes iff the set augmented by one
  point has two silent odd records (or the set itself two silent even ones); for every free-row pencil a half-coset twist pierces iff the
  odd part of the augmented locator `E − yO` lies in the attacker's codimension-2 kernel for some `y ∈ ℙ^1` — §133's free points with one point
  and a two-position window. The minor identities are relations among the tower generators `p_{2^a}(T'')` and their dilation conjugates;
  only `(0,1)` is single-generator. The structured attacker strategies are bigger defects and correlated lines; pair-free subconfigurations
  cannot be forced; the field-side bound (IB) sits at conductor 256 and no further descent shrinks it. The prize is not proved.
- **The Plücker coordinates of the descended set (O026 §141) `[P]`+`[D]`:** for a free-row pencil with monomial functionals, a half-coset
  twist pierces iff one `2×2` minor of the even/odd record matrix of the descended 256-gon set `T''` vanishes, with certificate the
  conjugate ratio of two even records; the `(0,j')` minors are odd records of `T''` augmented by minus its own sum; the `(0,1)` minor is
  `−(p_3 − p_1^3)/3`, whose vanishing makes `e_1(T'')` Galois-equivariant under cubing, hence a root of unity, which the even size of the
  pair-free part forbids: the `(e_0, e_1)` pencil has no twisted certificates over characteristic 0. Other minors remain. The prize is not
  proved.

- **The census-bearing pencil, reduced (O026 §140) `[P]`+`[D]`:** for §123's free-row pencils (sets containing the defect), small twists
  pierce only if the attacker's first top coefficients vanish and are then invisible; half-coset twists pierce iff the 2-plane spanned by the
  even and odd parts of the twisted base locator is Plücker-incident to the attacker's 2-plane, with certificate a ratio of two functionals
  of the even part. What remains of the safety half at 8193 is explicit and finite at conductor 256: an incidence bound for one family of
  2-planes (field-side, K3-type), the sets not containing the defect, the deeper levels, and (A1′); off the safety half, ★. The prize is
  not proved.

- **The finer layer closes over the ring (O026 §139) `[P]`+`[D]`:** for the class-`0` two-term line through `x^k` at rung `M+1`, every
  pierced set that is a `μ_{M/2}`-periodic set minus one point descends to a set `T''` of the 256-gon with two rung-3 conditions and
  certificate `e_2(T'') + επ_{T''}`; Lam–Leung forces the pair-free part of `T''` to be reflection-symmetric and then to have at most two
  points, so every certificate is a function of the pair part and the half-coset twists of §138 contribute nothing over the ring: census
  `≤ 2^{125}` at the prize for this line. §123's free-row pencils (two decimated words, sets containing the defect) reduce to a single
  quadratic identity `a_1b_2 = a_2b_1` in the twist's even/odd parts, the next Lam–Leung target; sets not containing the defect remain.
  The prize is not proved.

- **The self-pierced twists are the finer layer (O026 §138) `[P]`+`[D]`:** `[X]` on §137(c): unions of at least four half-cosets in
  distinct `μ_M`-cosets are coset-free and self-pierced. The block matrix factors as a Vandermonde times a label Reed–Solomon lift, so
  self-piercedness is the intersection of two MDS codes and forces more than `M` missing points; the self-pierced twists collapse the
  window to two conditions and move the certificate, and the residue of the block theorem at modulus `M` is the `μ_{M/2}`-layer under two
  conditions, recursively the finer layers under `2^r` conditions (the layer squares per level: closable only through the certificate
  map). The two conditions are §126's twisted base pencil with the half-coset labels as a pair-free twist: (S1-rec) at the base conductor,
  with explicit vanishing-sum identities at conductor 256 at the prize. The prize is not proved.

- **Self-pierced sets (O026 §137) `[P]`+`[D]`:** a coset-free set is self-pierced iff its coset interpolants span at most `q` dimensions,
  iff the complete-homogeneous blocks of the set `S` of points it lacks are dependent, iff some polynomial with a gap of length `M−1`
  followed by `q+1` monomials spaced by `M` vanishes on `S`. Cosets minus at most `M` points in total are never self-pierced, nor is any
  set with fewer than two full blocks, over every field; the general case (Claim A) has codimension `M−q−1` and is a gapped multiple of
  the locator of the small set `S`. Self-pierced twists at the prize need at least `2M` points and more than `M` missing points. The prize
  is not proved.

- **The block theorem (O026 §136) `[P]`+`[D]`:** for a word on one residue class mod `M` at rung `M+1`, split a set into its full
  cosets `P` and the rest `U`; pierced ⟺ the block matrix of `E_U` kills the vector `(g(1), …)` of correlations of the word with the
  base's block records, and the certificate is `g(0)` plus the shifted first row dotted with that vector. Twists smaller than `M` are free
  and invisible; twists with independent record blocks are invisible and cost the base one condition per block; only self-pierced twists
  (record blocks dependent, i.e. `U` itself pierced by a decimated word at the same rung) can change the certificate. So census
  `≤ 2^{n/M} + R_{sp}`, over every field, with the field entering only through `R_{sp}`; a self-pierced twist with a single dependent block
  pair contains a coset, so self-pierced twists have `≥ 2M` points. The prize is not proved.

- **Galois–norm compatibility (O026 §135) `[P]`+`[D]`:** the keystone for the star is the subgroup (GN) of truncated series with
  `σ_c(L)(Z^c) ≡ N_c(L)` mod `Z^{a+r}`, whose untruncated polynomial members are exactly polygon-type; the free points' power sums are
  Galois-generated by the 2-power ones; the pair-free part of the free points is the class multiset of `p_1(T⊎R̂)` when `d ≥ 2r+2w`,
  recursively down the tower, capped at `r ≤ a`; top-supported cyclotomic words are closed by reciprocity (census `≤ 3^{64}` at the
  prize). The dangerous words are long (`r ≈ t`), where the free points are truncation roots and the statement is the antipodal
  balancing of `a−1` consecutive middle subset-sum distributions, one convolution condition per residue class. The prize is not proved.

- **The free points are Galois-equivariant (O026 §134) `[P]`+`[D]`:** for a word with polygon fixed part and degree `a+r`, the free points
  satisfy `p_m(σ̃_cY) = p_m(Y^c)` as far as the window reaches; when `r(r+1) ≤ a+r−1` they are polygon points (Kronecker), every pierced set
  is periodic up to the fixed and free parts, and the census is at most the number of `≤ r`-subsets of the polygon — below `2^{128}` for
  `r ≤ 7` at the prize, structure to `r ≤ 90`: the first unconditional O2ℤ result off the coordinate strata. The general `r` is a
  Prouhet–Tarry–Escott rigidity for `σ̃_cY` against `Y^c`. At odd rungs the coordinate word's certificate is the twist's `a`-th record alone.
  The prize is not proved.

- **The free points (O026 §133) `[P]`+`[D]`:** on a line through `x^k` with word of degree `d = a + r`, a set is pierced iff its first
  `d−1` power sums are those of the word's fixed part plus an `r'`-point configuration `Y` (`r' ≤ r`), i.e. the middle gap of length `a−1`
  is a bottom gap of length `d−1` for the set augmented by the fixed part and diminished by the free points; the certificate is the first
  power-sum discrepancy `p_d(T) + p_d(R̂) − p_d(Y)`; free points on the polygon force periodicity up to the parts; the fold gives the
  hyperbola `2y_ey_o = −p_2(G)_o` in the halves of a single free point. The prize is not proved.

- **Alternatives to counting (O026 §132) `[P]`+`[D]`:** two sets pierced by one word of degree `d` are either `a`-separated or within
  `d−a`; close pairs share a core pierced at rung `a+s`, every `t`-set through the core is pierced at rung `a` with the same certificate,
  so the census is an `a`-separated system of cores. The pierced sets are the `n`-torsion points of the gap variety `X_{F,a} ⊂ 𝔾_m^t`;
  Laurent's theorem says they lie on finitely many torsion cosets of subtori, found by graded antipodal balancing, and the periodic
  classes are the top cosets — the keystone as a structure theorem rather than a count (the known quantitative constants are useless).
  Sperner returns the layer, the polynomial method stops at the Johnson radius, constant-weight code bounds are astronomically loose.
  The prize is not proved.

- **The fibre theorem (O026 §131) `[P]`+`[D]`:** on a line through `x^k` with word `F` of degree `d`, a set is pierced iff its record
  polynomial satisfies the Padé condition `Ẽ_T ≡ L/F^{rev} \pmod{Z^d}`, `\deg L ≤ d−a`; two pierced sets with the same low records
  `e_1..e_{d−a}` differ by whole cosets of the subgroup of order `M_d` (least power of two `≥ d`); the certificate is constant on such a
  class unless `d` is a power of two. So every word of degree `≤ a`, with any roots, has census `≤ 1` (or `≤ 2^{n/d}` at `d = 2^j`): single
  words carry no census at the rungs `2^j+1`, and the middle-gap content of O2 for the star is the number of classes whose truncated
  record polynomial lies in the word's Padé subspace. General pencils are not covered. The prize is not proved.

- **The twist condition, directly (O026 §130) `[P]`+`[D]`:** `[X]` §129(c): the norm transfer with all of a level's conjugate primes is
  the Minkowski floor `16` of §125(d), at every level. TIV at level `k` is the negacyclic Reed–Solomon code of length `N_k/2` over `𝔽_p`
  with `⌊h_k/2⌋` consecutive zeros having no ternary codeword; the BCH bound gives the floor `⌊h_k/2⌋+1` (`4097` at the top level, `2` at
  the base) and is the only uncertainty principle at the finite place. **Wronskian theorem:** the Wronskian of a set's locator with its
  mirror image equals `−2V_U(X)V_U(−X)Σ_{m\ \mathrm{odd}}p_m(U)X^{−m−1}`, so the odd shell to `2h−1` is exactly a degree drop of `2h` in
  that one polynomial; on the shadow, `D_S \mid F^2 − YD_S'^2` with `\deg F ≤ u−1−h`, the twists with a given shadow being the square roots of
  `Y` in `𝔽_p[Y]/(D_S)` with `h` vanishing traces. Light: the records are the far field, pairs are dipoles dark at odd orders, Heisenberg is
  the archimedean uncertainty that does not transfer; the spinor reading (sign bit = double cover, odd frequencies = antiperiodic modes)
  is exact. The prize is not proved.

- **The places of the descent (O026 §129) `[P]`+`[D]`:** the transfer determinant of the even/odd descent is
  `\mathrm{Res}_Y(A_U,B_U) = ε·Π_{i<j}(u_i+u_j)`, zero iff the twist has an antipodal pair and otherwise of 2-power norm, as is every
  Vandermonde on the polygon — the prime never enters the descent through a degeneracy, only through values. The odd frequencies of
  `T = P ⊔ U` are those of the twist alone and the even ones are the fold's; over `ℤ[ζ]` every odd frequency of a nonempty pair-free
  twist is nonzero (Lam–Leung), so the twist condition of (S1-rec) lives at the finite place with no archimedean shadow. The norm
  transfer (§100) cleans a level iff `|U_k|^{φ(n_k)} < p`; at the prize this holds for no level of the tower (last level conductor 256,
  `φ = 128`, `p ≈ 2^{128}`). The prize is not proved.

- **The overlap (O026 §128) `[P]`+`[D]`:** every word is a coordinate line on the multiset of the set together with the word's
  transformed roots, so the set and the line are one configuration in the multiplicative group, folding by squaring; antipodal
  pairs are symmetry, unpaired points are twist (a defect and an unpaired line root are the same object), and the origin, fixed by
  every rotation and by squaring, is the free row. Aligned defects complete the line's cyclotomic roots into orbits and number at most
  `2^{#partial orbits}`, so the aligned part of the keystone is closed; what remains is symmetry from lacunarity for one configuration
  with a fixed part, up to a bounded exception count. The incidence relation is symmetric with Parseval on its diagonal. No harness.

- **The four tools on what remains (O026 §127) `[P]`+`[D]`:** closed polygons give the Kummer law of a line — the alternating
  binomial sum of every row is even, the mass law on the shell window; the circle identifies the records of a set with the Fourier
  coefficients of its chord product `Π 2cos((φ+θ_u)/2)`, so non-lacunarity is "a pair-free chord product has no silent coefficient";
  the energy argument proves `u^{2−j/2} ≤ j·j!` for a silent record `e_j` of a pair-free set — three records from each end — and stops
  exactly at `j = 4`, where the additive energies of the set enter. In the pencil descent the twist is the pair-free part's chord
  product, and (S1-rec) is an inequality between the number of pair-free sets of an additive-energy profile and the number of base
  sets the profile admits. No harness, by instruction.

- **The pencil descent (O026 §126) `[P]`+`[D]`:** the window rows of a word on a set are the coefficients of `C(X)·Ẽ_T(1/X)`; splitting
  the set into pairs and a pair-free part and the word by parity, the even rows become the rows of `C_e·A_U(1/Y) − C_o·B_U(1/Y)` on the
  pair-base and the odd rows those of `C_o·A_U(1/Y) − Y^{−1}C_e·B_U(1/Y)`. So a rung-`a` pencil on a set is two twisted rung-`a/2`
  pencils on its pair-base sharing the certificate, and after `⌈log₂a⌉` levels, `2^s` twisted pencils at rung ≤ 2 with one certificate —
  the periodic family when every twist is empty. The distance bound descends with the rung. (S1) becomes one recursive statement:
  a nonempty pair-free twist costs more than it buys, at every level of the tree. No harness, by instruction.

- **TIV in hand (O026 §125) `[P]`+`[D]`:** splitting a set into antipodal pairs and a pair-free part makes the record polynomial
  `W(X²)(A + XB)` with `W(0) = A(0) = 1`, so a set pierces the coordinate line at rung `a` exactly when the pair-free part's odd power
  sums vanish up to `2⌊a/2⌋−1` and the pair-base's first `⌈a/2⌉` records are prescribed by `A^{−1}`. Iterated, the pierced sets are
  chains of pair-free defects with prescribed odd power sums and a free base. Over `ℂ` this re-proves the shell theorem without Galois.
  Mod `𝔭` the prime enters at one place per level: no ternary vector in the intersection of `⌊h_k/2⌋` conjugate primes at conductor
  `n/2^k` — every level of density `0.79` and weight floor `16`, with expected violations `2^{−52·2^{s−1−k}}`; the corpus's `K3` is the
  last level (conductor 256) and the least clean. With ★ at the base the attack at 8192 is closed; the safety half's field content is
  the conjunction over levels, unlisted above the base; (S1) is untouched. No harness, by instruction.

- **Pencils on a class, classified (O026 §124) `[P]`:** if two linear maps into `F^a` are dependent at every point of a linear
  family, one is a constant multiple of the other or both are scalar functionals times one fixed direction. On a periodic-plus-defect
  class the coefficient array `c̃_{t+i−Mj}` of a word must be an outer product with coincidences along `(i,j) ↦ (i+M, j+1)`: below the
  bracket edge the functional is arbitrary (census = class size `C(N,r)`), at the edge `a = 2M` it is affine in `e_1(Y)` or the base
  locator evaluated at a point with a direction that cannot pair (census ternary), beyond it constant. The step from "pierced by every
  set of the class" to "on the whole span" is a nondegeneracy of the record map, proved by pair variation for `r ≤ (N−3)/2` — the menu's
  `r = 62` at rung 8193 is inside by one. So the attack at 8192 is necessarily ternary (★ unavoidable), and the safety half at 8193 is
  one statement: every pencil's pierced family lies in at most 14 classes. No harness, by instruction.

- **The pencils (O026 §123) `[P]`+`[D]`:** the prize quantifies over pairs of words; a pencil is its Bezoutian and every line of
  §§109–122 was the Hankel case (second word `x^k`). Free-row pencils — both words supported on one residue class mod `M` after the
  defect factor, at rungs `a ≤ 2M−1` — are pierced by every periodic-plus-defect set of every sign class, with bad `γ` the ratio of two
  arbitrary linear forms in the base records: census = the family size `C(N, r)`, fibre one. At the menu, rungs `4097…8191` are attacked
  by about `2^254` bad values, rung 8192 by the ternary `2^195`, and rung 8193 has census `C(128,62) ≈ 2^124.2`: **the answer point stands
  with 3.8 bits of margin, not 33**, matching the corpus's own family count. The safety half is fibre-free: bound the pierced sets of a
  pencil by the largest periodic-plus-defect class, exactly. No harness, by instruction; the ground truths of §118 tested `x^k` lines only.

- **Targeting (SPLIT) (O026 §122) `[P]`+`[D]`:** the line's fundamental pair is the apolar ideal of its binary form of degree
  `t+a−2` (generators' degrees sum to `t+a`), so (SPLIT) asks which binary forms have more than `2^A` cyclotomic Waring
  decompositions of length `t`. Two pierced sets with distinct certificates satisfy `|T ∩ T'| ≤ t − a` by the minimum distance of
  `RS[≤k]`; on the periodic family that is exactly `a ≤ 2M`, the bracket. The energy-defect theorem: `e_2 = 0` forces at most `√(2t)`
  points outside antipodal pairs, `e_3 = 0` at most `3√(2t)+2` — Theorem A without the section hypothesis — and it fails for middle
  records. Every census-bearing mechanism is a unit relation between records, invisible to the archimedean place; (S1) becomes
  "abundance carries a unit relation", and the tool to build is a unit-relation calculus over `ℤ[ζ]`. No harness, by instruction.

- **The culprit and the annihilator module (O026 §121) `[P]`+`[D]`:** a set pierces a line iff the line's coefficient sequence
  satisfies the linear recurrence of the set's locator at `a−1` positions, the certificate being the recurrence's prediction for the
  `x^k` slot. Because the window `t+a−1` is shorter than `2t`, the annihilators form a two-generated module (a Hankel kernel), not an
  ideal; the two-term line's module is `{A(X^t − ε) + B X^{a−M}}`. The core problem, with nothing else in it: **count the completely
  split members of a two-generated module with trivial gcd.** Pierced sets are the agreement sets of `u_1/u_2` with the module's
  rational functions; decimating the recurrence is the descent on lines, an identity with no product-gap obstruction. No harness,
  by instruction.

- **Lattice cost reconciled, terminal family at `N = 64`, decimation (O026 §120) `[T]`+`[P]`+`[D]`:** at BLS12-381 `r` BKZ-40
  reaches norm² 341 against a Gaussian heuristic of 118 and a ternary target of 64; a planted witness would be found only from
  block size ≈ 100 (sieving), and certified absence costs `2^84` nodes after BKZ-40, `2^68` after BKZ-110 — the corpus's "one BKZ
  run decides" is the search, §108's figure is the certificate. The terminal family at `N = 64` has at least `2^27.6` members
  (top-record cancellation `177,561,912`; anti-palindromes `26,357,760` by the mirror theorem, proved) against `3^{N/4} = 2^25.4`:
  §119's (L2) is corrected to the binomial exponent `0.52N`, still below the two-term line's `0.79N`. Decimation: a gap of length
  `≥ M` on a set with periodic part `μ_M` and defect `D` is `M` single-coefficient conditions on the base locator with cofactors the
  `M`-decimations of `C·V_D`; a line's census is the product of their prices, and the two-term line's price is a sign.
  Harness `experiments/o026dd_terminal64.py`.

- **The descent for the coordinate lines (O026 §119) `[T]`:** two consecutive silent records force periodicity only without
  defects (`{0,1,4,8,12}` has `e_2 = e_3 = 0`); the certificate does not see the defect, so the gap theorem is about census.
  For periodic sets the window halves at the base, ending at one silent record: at `N = 16` the sets with `e_2 = 0` are exactly
  4 cosets of `μ_4` and 48 pair-and-mirror sets `{y, y+8, y±d}` (48 certificates: the census 49 of §115); at `N = 32` the sets with
  `e_4 = 0` number 11,188 = `1.7·3^{N/4}`, all with an antipodal pair. O2ℤ for coordinate lines = (L1) classify the sets with one
  silent record + (L2) count them by `N^{O(1)}3^{N/4}`. Harness `experiments/o026dc_descent.py`.

- **Ground truth in the sparse regime (O026 §118) `[T]`:** every line at conductor 16 over `𝔽_97` and `𝔽_113`: at rate ½ rung 4
  the maximum census is 4, attained only by §116's periodic family, with a residue of 3 on generic lines; rungs 5–6 and rate ¼
  rungs 8–9 have census 1 everywhere (only lines one point from the code are pierced by many sets, all with one certificate).
  Conductor 32 at rate ½: rung 8 max 3 at the `μ_4` two-term line, rung 7 (`t` odd) max 3, the same `X^4 ± X^{12}` — the rung-8 family carried down by monotonicity (a superset of a pierced set pierces at every lower rung with the same certificate); every other line 1. O2 verified exactly for every
  line at one conductor. Harness `experiments/o026db_ground_truth_pairs.py`.

- **The reciprocal lines and the vanishing-sum principle (O026 §117) `[P]`+`[T]`:** for `X^m + εX^{hi−m}` the rows `i` and `a−i`
  are conjugate, so the line imposes `⌈(a−1)/2⌉` conditions — the ternary runners-up at `n = 32` explained. `X^m(1+X)` is the
  coordinate line on `T ⊎ {n/2}` with the middle record silent; its family grows 13 → 2797 from `n = 32` to `64` against the
  two-term line's 113 → 277,537: one bracket below, and every solution contains an antipodal pair (Lam–Leung at a 2-power
  conductor, the ramified place). O2 over `ℤ[ζ]` for cyclotomic lines is one conjecture: **an `(a−1)`-gap in `E_T E_D` forces
  `T ⊎ D` periodic of order `≥ 2^{⌈log₂a⌉−1}` up to a census-free defect** `[C]`. Prize status table in §117(e).
  Harness `experiments/o026da_reciprocal.py`.

- **The periodic side of O2, closed (O026 §116) `[P]`+`[T]`:** the lines pierced by every `μ_M`-periodic set are exactly
  `span{X^{t+i} − (−1)^t ω X^i : a−M ≤ i ≤ M}` (dimension `2M+1−a`, empty beyond rung `2M`), and only the two-term direction carries
  a census — no line of any shape moves the bracket on periodic sets. Galois shells: `e_1 = ⋯ = e_{M−1} = 0 ⟺ μ_M`-periodic over
  `ℤ[ζ]`, so §115's censuses are exact and THE_PROOF §9's staircase is this theorem at the coordinate line. Ground truth at
  `n = 16, k = 8` over `𝔽_17`, every line: max census 1 at rungs 5, 6 and **4 at rung 4, attained only by the periodic family**.
  O2 = (O2ℤ) the gap principle over `ℂ` + (O2𝔭) the per-line residue. Harnesses `experiments/o026cz_periodic_lines.py`,
  `experiments/o026cz_ground_truth16.py`.

- **The two-term lines (O026 §115) `[P]`+`[T]`:** the line `x^{k+M} + εx^{n−j}`, `x^k` is pierced by every coset union of
  `μ_M` obeying one sign condition `ζ^{ΣT} = −ε(−1)^t` (the top record is a root of unity and cancels the constant the first
  monomial deposits), certificate `∓e_1(Y)`, at every rung `a ∈ [M+1, 2M]`: census `3^{n/2M}/(n/M)`, the coordinate staircase
  one bracket up. Exact at `n = 32` (113 vs 49) and `n = 64` (277,537 vs 6561). At the menu the line `x^{k+4096} − x^{n−4096}`
  attacks rung 8192 with census `2^{194.9}` against the budget `2^{128}`, hence every rung below it: **the answer point moves
  from `a^* = 2^{s^*−1}+1 = 4097` (THE_PROOF §9) to `a^* = 2^{s^*}+1 = 8193`, `δ^* = 0.49219`**, the rung §106 certifies by
  Minkowski for the 256-bit fields. O2 is open at the corrected rung. Harness `experiments/o026cy_two_term.py`.

- **The sporadics from the horizon (O026 §114) `[T]`:** the flat pair-free sets of §97 are Barker-2, Barker-3 (dilated) and
  Barker-7 written on the antipodal classes; one fold down each is a regular gon minus one vertex, centroid a root of unity;
  lifting the gon-minus-a-vertex with every sign word yields exactly the Barker-7 orbit at `h = 8` and nothing at `h = 16`.
  No lattice point of the arena lies on the Minkowski boundary; the inflated boundary is the Barker/merit-factor gap.
  Harness `experiments/o026cx_barker.py`.

- **The modular residue identified (O026 §113) `[P]`:** the class product at frequency `λ` is the Galois conjugate `σ_λ(u_0)`
  of one unit `u_0 = ζ^{−Σx}·σ_3(η)/η` of the Gauss-period field, the multiplicative 3-cocycle of the cyclotomic unit
  `η = Π(1 − ζ^{x_i})` (twin of §98's additive cocycle); `1 + \#\mathrm{TIV} = (3^L + 2L\,\mathrm{Tr}_{K/ℚ}(u_0))/p`, so TIV-freeness is
  one trace taking one integer value; explicit when `3 ∈ H`. Identified, not computed. Harness `experiments/o026cw_trace_unit.py`.

- **The integral/modular dichotomy of lines (O026 §112) `[T]`:** every line's census is an integral census (prime-free,
  structured `T`, computable over `ℂ`) plus a modular residue (`≈ C(n,t)/p^{a−1}`, `≈ 1` per line at the answer rung, which is
  B141's accounting). The census-5 lines of §110(b) were modular accidents of `p = 97`; the coordinate line's `4` is integral.
  O2 splits into the integral statement (extremality of the coordinate line among integral lines, reopened) and a per-line
  equidistribution of record windows mod `p`. Harness `experiments/o026cv_integral_lines.py`.

- **What must be proved on the conic (O026 §111) `[P]`:** the folded line is the Veronese point `(1, γ, γ²)` in three folded
  words; the coordinate line's conic is a double line, which is why its descent stays linear; the product gap does not
  descend. O2 is a kernel descent with halving windows followed by Bézout at the base: `|\mathrm{Bad}| ≤ 2^{s^*}·3^L`, inside
  the slack by 13 bits — an incidence count, not a boundary or a volume. Harness `experiments/o026cu_conic.py`.

- **Why the chain stops at coordinate lines (O026 §110) `[P]`+`[finite]`:** the fold sends a line to a conic,
  `N(V_T·G) = (−1)^t V_{T²}(Y)(G_e² − Y G_o²)`, so the descent of THE_PROOF §§5–7 applies exactly to monomial lines; and at
  `(16,8,3)`, `ρ = ½`, a three-term line had census `5 > 4` at `p = 97` — **retracted in §112: a modular accident of the small
  prime; over `ℂ` and at `p ≥ 1000` the coordinate line's integral `4` stands.** O2 needs a counting inequality over all lines. `PRIZE_GRAPH.md` §1½ now carries the safety
  proof in general form. Harness `experiments/o026ct_fold_obstruction.py`.

- **The chain in closed form, necessary and sufficient (O026 §109) `[P]`:** the syndromes are windows of the high
  coefficients against the records (`s_j = [X^{t+a−1−j}](V_T F_c)`), the close set is an arrangement of codimension-`a`
  record subspaces `W_T`, `|\mathrm{Bad}(ℓ)| = \#\text{pierced}/⟨\text{fibre}⟩`, and the coordinate line is the staircase.
  `δ^*` is the answer iff `\max_ℓ N_{a^*} ≤ 2^A` and `\max_ℓ N_{a^*−1} > 2^A`; all but O2 is in hand, and O2 is the
  gapped-multiple counting theorem (§99 with a multiplier). Two-term lines do not beat the monomial line at small parameters.
  Harness `experiments/o026cs_o2_closed_form.py`.

- **The prize modulo one hypothesis (O026 §108) `[P as marked]`:** `CHAIN_PAPER.md` Theorem B (`δ^* = 1 − ρ − a^*/n` at
  `(256, ½, ≈255, 128)`) needed the collision law and cleanness at the named prime; the former is superseded by the SAFETY
  statement, now ℤ-safety(3). Left: no ternary vector of weight `≤ 64` in `𝔭 = (p, ζ_{256} − g)` at an admissible prime
  (`p ∈ (2^{254}, 2^{256})`, `256 \mid p − 1`, e.g. BLS12-381 `r`). Weight `≤ 15` certified by the floor; the rest follows from
  `λ_1(𝔭)² > 64`, below the Gaussian `118`, decidable by exact enumeration — but the enumeration costs `≈ 2^{84}` nodes
  on a BKZ-40 basis and was stopped: weight `≤ 15` certified, `16`–`64` open, expected `2^{−66}`. Harness
  `experiments/o026cr_theorem_b.py`.

- **The residue per prime (O026 §107) `[T]`/`[C]`:** at the arena rank `\frac12\log_2 p` the residue is decided exactly
  where `3^{L/2}` is enumerable: BabyBear and KoalaBear (rank 16) and Goldilocks (rank 32; `μ_{64} = ⟨8⟩`, so TIVs are signed
  base-8 digit strings) are TIV-free by exhaustive and meet-in-the-middle search; the 256-bit prize fields (rank 128) stay
  open. Harness `experiments/o026cq_per_prime.py`.

- **Proving the prize — one bracket up (O026 §106) `[P as marked]`:** the residue is base injectivity on the `2^L` binary
  configurations at rank `L = n/(2(a−1))` (B150(iv)); Minkowski certifies it iff `p > L^{L/2}`, never at the answer rung but
  at rank 64 (256-bit fields), 16 (Goldilocks), 8 (BabyBear). Hence correlated agreement holds, as marked, up to
  `δ' = 1 − ρ − a'/n` with `a' = 8193 / 32769 / 65537`, beyond Johnson in every menu row; the band `(δ', δ^*)` of width
  `3.9·10^{−3}` stays conditional on per-prime dissociativity of `\{g^i\}`. Harness `experiments/o026cp_prize_bracket.py`.

- **TIV-freeness structurally (O026 §104) `[P]`:** the residue at the arena is a short-vector statement in the prime ideal
  lattice `𝔭 = (p, ζ − g)` of `ℤ[ζ_{2L}]`; Minkowski/AM–GM gives `λ_1² ≥ p^{2/L}`, the 448-bit certificate, and at the arena
  `p^{2/L} = 16 < L` with the Gaussian heuristic at `0.94L`: an ideal-SVP certification, not a geometry-of-numbers theorem.
  Three exits: merit-factor bounds (open), certifying one ideal (infeasible), or design (`L ≤ 64`, or the dense regime).
  Harness `experiments/o026cn_tiv_structural.py`.
- **Full spark at prime powers (O026 §105) `[P]`+`[finite]`:** `2×2` minors vanish iff `v_2(Δt) + v_2(Δc) ≥ m+1`; every
  vanishing `3×3`/`4×4` minor with fold-injective rows and columns has joint depth `≥ m+2`; none vanish at `N = 25, 27`.
  Conjecture: joint depth `≤ a−1` at `p^a` ⟹ nonzero. Harness `experiments/o026co_spark.py`.

- **The audit (O026 §103) `[P]`:** the prize's residue (R537) is the rung-1 class product; §§101–102 prove the count in the
  dense regime `L > 4\ln p`, but the prize's arena `3^L ≤ ε^*p` (`L = \frac12\log_2 p`) is sparse, where Parseval shows no
  sup-norm Fourier bound can certify TIV-freeness — the difficulty is integrality, not the subgroup. **The residue is not
  closed.** Reformulation: TIV-freeness at the arena is `Σ_{λ≠0}Ĝ(λ) = p − 3^L`, a cancellation statement.
  Harness `experiments/o026cm_residue_audit.py`.

- **Synthesis of §§88–102:** `SYNTHESIS_SESSION_O026_88_102_20260905.md` — one object (`F_T`), rung 3 as a cocycle, the
  five-step geometric proof, why 12 and why cases, the modular half as a theorem (transfer, TIV, explicit for `h > \sqrt p`),
  the three places each with one sentence, the ledger and what would close the rest.

- **TIV improved by the geometry (O026 §102) `[P]`:** the modular error has two sources, the shadow (fold, `β`) and the signs
  (`α, γ`); convexity in `\cos θ` bounds every frequency by the shadow frequency alone, and the extremal frequency is the
  subset-sum frequency of the fold subgroup `μ_h`. The class-product identity holds at every rung (rung `j` sees the folds
  `μ_{2h/2^i}`), so TIV holds at every rung `[P as marked]`. For `h > \sqrt p + 1` Gauss and Weil make the constants explicit:
  relative error `≤ p²e^{−(h−\sqrt p−1)/18}`; BabyBear is covered for `h ≥ 2^{16}`, Goldilocks (`h < \sqrt p`) is not.
  Harness `experiments/o026cl_tiv_effective.py`.

- **TIV at rung 3 is a theorem (O026 §101) `[P as marked]`:** over pair-free subsets of `μ_{2h} ⊆ 𝔽_p^×` the joint Fourier
  transform of the first three power sums is a product over the antipodal classes, the silent count is exactly `3^h/p + E`
  with `\|E\| ≤ p\max_{≠0}\|Ĝ\|`, and Bourgain–Glibichuk–Konyagin plus Bourgain's Mordell estimate bound every nonzero
  frequency by `3^h e^{−h/36}` when `h > p^ε`. So `\#\{e₃ = 0\} = (3^h/p)(1 + O(p²e^{−h/36}))`, and the same at fixed size.
  Exact at `p = 17`; relative error `10^{−17}` at `p = 257`, `h = 128`. Constants ineffective; the prize's accounting of the
  budget is not re-audited. Harness `experiments/o026ck_tiv.py`.

- **The transfer technique (O026 §100) `[P]`:** three places in one inequality. Dilations permute the primes above `p`, so
  the fraction of configurations silent at a fixed prime equals `(1/h)` times the average number of primes above `p` dividing
  the record (exact); ℤ-safety(3) makes the norm of the record a positive integer, and energy bounds it, so that fraction is
  `≤ \frac12\log_p(\mathrm{avg}\,\mathrm{mean}_c|e₃|²) ≤ \frac52\log_p n` — at most `5/64` in the prize regime, unconditionally.
  TIV is then `\mathrm{avg}_T v_p(N(e₃(T))) ≈ h/p` `[C]`. Harness `experiments/o026cj_transfer.py`.

- **The polynomial `F_T` and the non-lacunarity conjecture (O026 §99) `[P]` + `[T-enum]`:** the records are the coefficients
  of `F_T(X) = Π(X − ζ^t)`; Newton, duality, the fold, pair-freeness, energy, digits and the unit criterion are its
  log-derivative, reversal, `F(X)F(−X) = ±F_{2T}(X²)`, coprimality, Parseval, expansion at `X = 1`, and divisibility; rung `j`
  is a one-gap DFT minor. The whole ladder is one statement — *fold-injective at a prime power ⟹ non-lacunary* — a
  Chebotarev-type conjecture, exhaustive at `N = 16, 32, 25, 27, 49`, sampled at `64, 81`; composite conductors fail it.
  Harness `experiments/o026ci_polynomial.py`.

- **The unit criterion (O026 §98) `[P]`:** rung 3 is the cocycle `σ₃(e₁) = e₁(p₂ − e₂)` (Newton with `p₃ = σ₃(e₁)`), so
  `p₂ − e₂` is a unit; its odd augmentation `n(3−n)/2` is Kummer and the mass law in one parity (`n ≡ 1, 2 \pmod 4`),
  killing `(6,6)` before any split; second digit `(n−1)ΣT ≡ v(e₁) \pmod 2`; at `p ≥ 5` rung 3 is the functional equation
  `2σ₃f + f³ = 3fσ₂f` on the resultant alone. The 2-power proof is five steps with the tree used only to split.
  Harness `experiments/o026ch_unit_criterion.py`.

- **The constant 12 is rigid; the alignment conjecture (O026 §97) `[P]` + `[M]`:** the flat aligned profile satisfies the
  pointwise triangle inequality and the Parseval sums iff `n ≤ 12`, so no summed energy argument avoids the finite step;
  the one-dilation form (some `c` with `|f|³ > 3|f||f_{2c}| + 2|f_{3c}|`, every pair-free set with `n ≥ 6`) is measured,
  never violated (exhaustive `h ≤ 16` at `n = 6, 7`; sampled to `h = 64`), and would reduce the 2-power proof to energy plus
  duality; its extremal set sits on the 32-gon with margin `0.734`. Harness `experiments/o026cg_alignment.py`.

- **The fully geometric proof (O026 §96) `[P]`:** `THE_GEOMETRIC_PROOF.md` — safety(3) on the regular `2^m`-gon with four
  tools only: the circle (law of cosines, averaging over dilations), Euclidean triangles, closed polygons on the `2h`-gon
  (antipodal decomposition), and the binary tree (the isosceles rule, which is the 2-adic mass law; `\sqrt2` the only surd).
  Six steps; Newton–Girard, Lam–Leung, Kronecker, Galois, valuations and the real subfield each named by their geometric
  content. Harness `experiments/o026cf_isosceles.py`.

- **2-adic certificate lane, §§204–225 (framework note; harnesses `o026nr`–`o026ob`, `o026qt`–`o026rl`):** the certificate on the Chebyshev line is one integer polynomial in `c = t⁴ + t⁻⁴` and the depth is its Newton polygon off ties (§205); horizon zeros, Pascal congruences, parity halves, the Pascal lift law, the four-moment form, harmonic induction with birth jets, fold = min(square, defect) with the accident a tie, the octave induction from infinity (depth ≤ Lucas order + one turn given the tie lemma), the Witt vector of the certificate (ghosts = the chain, coordinates = arithmetic jets, `δΨ = −e₂` of the cloud), and the tie lemma as the sine-unit approximation `ρ(S) ≤ 3n/4` `[C]` (§§215–225); fold-calculus §§XVII–XXVI: Pascal splits, sign as sine, the octagon dictionary, the antipodal event proved, Möbius on the hypercube (first radius `= 4t* − 4`), the `t*` census (live seven-sets at 64 have `t* ≤ 16`).
- **§226 the radix law (`o026rm`):** in the octave-chord basis `β_w = Π φ^i(c)^{w_i}` the depth is the first nonzero digit, `12 + 8·min_w(w + 2^k v₂(a_w))`, with no ties; in the polygon a tie costs exactly one side (`[P]`); one-turn lemma `j₀ < n ⟹ depth = j₀` (`[P]`); turn conservation `⌊depth/n⌋ = ⌊j₀/n⌋` on 192/192 live readings (`[M]`).
- **§227 the octave ring (`o026rn`):** multiplication = binary adder with dropped carries (`[P]`, 256 pairs); odd steps `T̃_{2^i+r} = Z_iT̃_r − T̃_{2^i−r}`, coefficients `0, ±1`; universal fold through hole `0`, square `−2`, points `+2`; `Q = Ψ/y₂ ∈ Z[c]` with content = turn count.
- **§228 least action and Noether (`o026ro`):** action `e + 2^k v₂(Q_e)`; turn unit `u_n = c^{2^k}/2 ≡ −1` to exactly `3/2` turns (`[T]` `k = 2..6`); a two-coefficient tie cancels by exactly one turn or `3/2` (`[P]`).
- **§229 Euler characteristic at the square (`o026rp`):** `d_n(Q) = min_r(r + 2^k v₂(Q_r(−2)))` exact on all 121 finite readings; death = the anomaly cancelling it; phase transition at the Lucas order, critical parameter `j/2^k`.
- **§230 diagonal and descent (`o026rq`):** staircase (below the Lucas row divisible by `2^{turns}`) at every live level `[T]`; two bits per ray, depth = first disagreeing ray; descent `χ^{(k−1)}_{r'} = Q_{r'}(4) − 2Q_{r'+2^{k−1}}(4)` `[P]`.
- **§231 window law (`o026rr`):** depth = first action in the Lucas turn with odd multiplicity; the Lucas coefficient's only tie partner is `(j − 2^k, v₂ = 1)`; random census 570 sets: `d = j` always. `[X]` its two-sided half-turn claim (§235).
- **§232 harmonic forms (`o026rs`):** least action = Berkovich mean value, excess = residue-disk mass of zeros (`[P]`); accident lifts have exactly `2^k` zeros in the disk; one antipodal pair never kills, two always do (150 sets).
- **§233 regular orbit (`o026rt`):** the `2^k` zeros sit at one common distance `1 + a`, mass `2^k a`, `a = 1/4, 1/4, 3/8, 1/2`; per-zero conjecture `a ≤ 1/2` `[C]`.
- **§234 pole order (`o026ru`):** multiplicity of `c_n` = antipodal pairs − 1 on 36 constructed seven-point sets `[T]`; Landau pole glued with the hole by dividing out `φ^k(c)`; caveat in §238.
- **§235 structured accidents and the asymmetric law (`o026rv`):** accidents live on arcs of sub-polygons, all regular eight-zero orbits with `a ≤ 1/2`; loss of 7 inside a turn exists; `q₀2^k ≤ d ≤ j + 2^{k−1}` `[C]`.
- **§236 half-octagon chirality (`o026rw`):** accident parity = resultant angle `3π/8` vs `π/8` mod a quarter turn, by `cos(3π/8) = sin(π/8)` `[P]`; the Lucas order jumps by half a turn on the odd class.
- **§237 phase resonance (`o026rx`):** square + pair at `π/16` + point at `π/8`: 16/64; every other phase 0/416; half-16-gon with an extra: nothing `[T]`.
- **§238 universal product formula (`o026ry`):** `b + √(2s)a = Π(√(2s) − v_i)` (`[P]`, exact in `Z[ζ₁₂₈]`), chords to the octagon give `4N`; intervals have no overshoot; a 21-point interval with five pairs is alive (caveat to §234); the naive dyadic extension does not resonate at 128. **Universal formula** `depth = 4N + a + b + δ`, `δ` the conjecture.

- **§239 design identity and the second digit (`o026rz`):** `Π_{h∈H}(1 + zh) = 1 − z^{2n}` at `p`, moments of subset sums vanish off multiples of `2n`; the Teichmüller second digit separates structural from accidental silences. `[P]`/`[T]`.
- **§240 small generators (`o026sa`):** the 2-power subgroup of `F_p` is a numeral system only with a small generator; BLS `r` has none below 2000; the technique named "digit calculus across places". `[T]`/`[D]`.
- **§241 orbit formula (`o026sb`):** `d = v₂ Res(φ^k, Q) = Σ_ρ v₂(φ^k(ρ))`; the chain is the 2-adic dynamics of `c ↦ c² − 2` on the zero set; the ceiling is an exclusion radius `2^{−3/2}` at the critical point. `[P]`/`[C]`.
- **§242 general pencil (`o026sc`):** `det[V_k(S)|f] = V(S)Σ a_j h_{j−k}(S)`; piercing is fold-covariant on full pairs; the toy census over `F₉₇`. `[P]`/`[T]`.
- **§243 product formula at the torsion point (`o026sd`):** `Π_τ(c − τ) = φ^k(c)`; chord mass small and linear in the level; the odd primes of the norm are `±1 mod n/2` (163/164); the ceiling as an odd-divisibility floor. `[P]`/`[T]`.
- **§244 turn recursion (`o026sf`):** `8d + 4 = n·r + J_r`, no ties in the frequency basis; the second Witt digit of `t^n + 1` is `t^{n/2}`: the carry across a turn is the square; one and two turns exact, every third-turn reading deviates by the octagon's rotations. `[P]`/`[T]`/`[C]`.
- **§245 Euclidean budget (`o026sg`):** chord mass `= d + Σ_{pierced p} log₂ p`; the certificate `=` 2-power torsion of mass 15 `×` odd-torsion units `×` one core carrying the accident and the odd leak; vertex formula via distances to `x, y = ±√2`. `[P]`/`[T]`/`[X]` (clean-orbit conjecture).
- **§246 π-adic decoder and aliasing (`o026sh`):** fibre unions pierced exactly, random sets to one to four turns, the lane's accidents invisible to two-word pencils; alias weight `−2` = Pascal's central coefficient = Dwork's `π` at 2. `[T]`/`[D]`.
- **§247 sheet cube, collision budget, primes' angles (`o026si`):** `Ψ` even in the sheet signs; depths over the cube follow the valuation law of a random 2-adic element; 3-subset sums of `μ₁₆` collide at no prime above 241; FFT primes are `2^{v+a} − 2^v + 1`. `[T]`/`[X]`.
- **§248 odd resonance (`o026sj`):** every odd-torsion zero is a collision modulo `4m`, neutral; the second Witt coordinate's order does not decide the third turn. `[T]`/`[X]`.
- **§249 scope audit and (K1⁺⁺) (`o026sk`):** the named-prime certificate covers the attack half and the structured family's safety residue; `(K1⁺⁺) ⟺ r ≤ 2` in the turn recursion; NS1003 §61's census reproduced. `[P]`/`[T]`.
- **§250 sheet cube at 128/256 and lifts (`o026sl`):** content two only for periodic sections of the rigid fold at the middle layer; max `v = 5h/2` exactly; depth intrinsic to the base conductor; harmonics fold exactly. `[T]`/`[D]`.
- **Places note `notes/PLACES_AND_TRANSFORMS_20261014.md` §§0–19:** the continuation across places, the kernel `(1 + π)^s`, Coleman and Lubin–Tate, theta and λ, the moment map (image × fibre), integrals and derivatives, balance, exp/mod and the S-plane, Dwork's π, the solenoid and the adeles, the Heisenberg kernel for interference, the master law `v = h·r + J_r`. `[D]` with the `[P]`/`[T]` of the sections above.
- **Synthesis of §§54–70:** `SYNTHESIS_SESSION_O026_54_70_20260904.md` — the three residual sentences (G1, G2, the 3-adic law) and the five targets that would close the proof. **Read with the corrections in `SYNTHESIS_SESSION_O026_71_75_20260905.md`: targets 1 and 5 are refuted, and the 3-adic alternative is closed.**

**Fences.** `h = 64` is families (now five), not the census; "born = mixed" is the corpus's
mono-parity ⟺ lift; the born bound is proved on the deep branch (§46), on the bare-pair antipodal branch under §42's decomposition (§47), and by §11 on every member with even halves of valuations ≥ 2; open are exactly G1 and G2 of §51; nothing here exhibits or
excludes a dark member. *(`notes/PRIZE_PROOF_O026_20260902.md`.)*

**Safety(3) is proved (O026 §§77–79). The prize's other half is not addressed here.**

- **CHECKPOINT 8 (2026-10-15), framework §§254–261, places note §§24–32, harnesses o026sp–o026sw.** Signature move: square the roots, `E(X)E(−X) = E_{T²}(X²)` (Graeffe = FRI = the tower identity), and its Galois form `Σ_i(−1)^i e_i(T)e_i(T^{−1}) = ±ω̄ e_{n/2}(T²)`, read at 2 (a count plus Gibbs corrections), ∞ (`N(e_j) = 2^{h/2}N⁺(Σ)`) and `p` (orphan ⟺ corrections = −count). **[P]** one norm for every section of the rigid fold, half-turn lemma (sharp), energy identity, exact certificate at conductor 128 (content ≤ 2 at every layer), jet recursion (universal half-turn digit = parity of the pair count), forces = Dirichlet kernels `ζ^v(1−i^v)/(1−ζ^{2v})`, count law `v(e_j) = (h + v(K + C))/2` with `K` the alternating count of unit layers of the fold, fibre averages = fold invariants (`𝔼_s e_ae_b = [a=b]e_a(T²)`, `𝔼_s|e_j|² = C(|T|,j)`, orphan count mod `p` = Fermat moment), complement duality `e_j(T) = (−1)^j h_j(D∖T)`, residue balance at the middle layer, free layer = cyclotomic unit of the odd field with exact orphan count `(2^N + N·Tr u)/p`. **[T]** content THREE exists at conductor 256 (32 periodic sections, `v = 3h`); ceiling `(k−1)h/2` attained at every conductor; `(k−a)h/2` on the `2^a`-torsion family; deficit 12 = tie of the half window's harmonics `(1, h−3)`; layer 2 is a Gauss sum (`p^{−1/2}`); orphan counts random in the pair-free regime; toy radix lattice: short vectors = cyclotomic polynomials in the radix; resonance = the concentrated coset. **[X]** the ceiling conjecture / `(K1⁺⁺)` as `8 ∤ e_j` / "the third turn is bounded" (§256); "max `v = 5h/2` at every conductor"; degree-2 certificate at 256 (trivial solution); one-sheet = non-pair-free wording (§259); epitrochoid cusps create lists (§261). **Open:** the tie `v(C) = v(count)`; the pair-free regime `e ≥ h` at `p`; equidistribution of `⟨2⟩` mod `p` below `√p` (the general MCA at the Weil scale reduces to it); the `2^k`-order Gauss-sum phases = the fold tower read at `p`.
- **CHECKPOINT 9 (2026-10-15), framework §§262–281, places note §§33–81, harness o026sx (the rest symbolic, untested).** The prize in one chain in the key-equation basis: bad `γ` = parallel windows of `Λ_E^{rev}·ā`; exact `ℓ`-fold descent; the single-twist and general twist theorems (links = the odd window is the square root of the even window = the error vanishes on the mirror sheet); the dichotomy: every bad `γ` is an evaluator ratio on a jointly-good periodic set of the descended pencil at some level, or rides a pair-free witness (twist > rung); one-class pencils never twist; uniform Laurent census `≤ c(t,g)n^{D}`; coset criterion = linear defect of the record variety = Lam–Leung cancellations; Weil kernel × cyclotomic unit for every Boolean layer (low layers random given Bourgain); balance theorem of the prime-power polygon; layer-2 nonvanishing on pair-free sets at every conductor; octave equation and harmonicity = periodicity (Graeffe); Burnside for symmetric pencils; the one-rung telescope (`bad(g) = #{γ: max level set ≥ g}` of the residual-ratio map). **[T]** no pair-free set of size ≤ 8 has a vanishing record at conductor 32 (o026sx); full-base sheet cube random at 16 primes (scratch). **[X]** MCA = twice a list as a `γ` count; SDP/metric route; rung-complex UCT; Tor for single-prime orphans; Buium δ₂ on the ramified ring; Goldilocks alarm. **Final form (places §76):** (E) balanced imbalance ⟹ periodic (Freiman step), (F) unbalanced imbalances equidistribute at the base (new carries are long). The prize is not proved.
- **Strong linear theorem (2026-10-19), fold-clock note §48–§49, round note §173, harness o026uf.** Odd-moment accidents of every subset of `μ_N` are ternary vectors of `𝔭_p` on a half-system; counting candidates `(2c_0+1)^m` against the divisor bound `m\log_2(c_0 m)/\log_2 P_0`, the fraction of admissible primes with any such vector is `≤ (2c_0+1)^m m\log_2(c_0m)/(\log_2 P_0·Π)`, at the prize parameters `2^{−24.7}`: at every other prime every odd moment of every slice vanishes only at the antipodal unions. Critical conductor `N = 256`; does not reach the second moment or the quadric; at `r` itself a modular knapsack (BKZ-40 shortest norm 366, undecided). `[P]`/`[T]`. The prize is not proved.
- **The list challenge at 8193 (2026-10-20), round note §174, harness o026ui.** Projection `π_r(V) = Σr_jV_j` keeps `L_0` interleaved list members distinct with probability `≥ 1 − C(L_0,2)/|𝔽|`, so for `ε^{*2}|𝔽| < 1` — exactly `|𝔽| < 2^{256}` at `ε^* = 2^{−128}` — the list answer is the same for every `m` (O6 closed in the prize range). The monomial identity `|Λ(RS[k+1],u)| = Σ_γ|Λ(RS[k],u+γx^k)|` (every such `γ` MCA-bad) makes R536's "one condition longer" a theorem whose partner is `RS[n/2−1]`: list safety at rung `a` ⟸ CA safety of `RS[n/2−1]` at `a+1` ([CS25] Thm 2). Counting attacks the list at every rung `≤ 4113` (BLS12-381, rate ½; `3358/2260/1408` at ¼, ⅛, 1/16). The two-term bracket does not transfer: the list pays the free certificate (`e_M(T) = 0`, at most `C(128,63) = 2^{124.15}` at `8192`). `[X]` R536's "the list follows one rung later" at `8193`; `[C]` the list answer is the counting threshold `4114`. The prize is not proved. `[X]` (§175): the `[C]` and "one rung later fails" are withdrawn.
- **The structured count as one formula (2026-10-20), round note §189, harness o026ux.** The translation part of the structured count is an exact maximum over subgroup orders of a full-quotient binomial term and a binomial-line term, matching every small engine entry; the variational formula over the translation, reflection and Klein families reproduces the rate-½ exponent table and predicts the attack frontiers at the other prize rates: (512, 5) at rate ¼, (256, 2) at ⅛, (1024, 5) at 1/16. The prize is not proved.
- **The equivariant count for reflections (2026-10-20), round note §188, harness o026uw.** The effective agreement margin of a family is the dimension of the joint image of the two words' Hankel rows on the family's locator span, and the family is bad iff it is at most one; reflections pair the rows and halve the margin up to the central sign, the Klein family needs its congruence at margin 3 and the even family exactly one class at margin 5; error sets evenly spread over every 2-adic scale are never zeros of a margin-2 monomial line. The prize is not proved.
- **The polyphase reduction (2026-10-20), round note §187, harness o026uv.** A translation-invariant error set on a line in one polyphase class is bad exactly when its quotient set is bad for the quotient line, at an agreement margin equal to the number of Hankel rows in that class; quotient margin at most one gives the subgroup mechanism, margin two with a binomial quotient line gives the class-congruence family, and the attack exponent is invariant under pull-back, which explains the repeated 3.17 in the exponent table; by the Alexeev–Cahill–Mixon theorem a margin-2 monomial line has bad sets exactly when its two frequencies leave a polyphase class short. Conjecture A becomes the converse of the equivariant count. The prize is not proved.
- **Conjecture A as a free-fermion problem (2026-10-20), round note §186, harness o026uu.** A bad error set is Pauli blocking: the two syndrome fermions of the line cannot be added to the Slater determinant of the error positions; a core plus free points is bad iff the core is, so free coordinates are spectators; coset cores block by Bloch-sector counting, which is the universal mechanism; random-wave statistics overestimate the accidental `h₂` zeros at conductor 32 by a factor of at least seven because the descent targets are chiral-odd; Conjecture A becomes completeness of selection rules plus rarity of accidents. The prize is not proved.
- **The 2-adic descent for every line (2026-10-20), round note §185, harness o026ut.** A coordinate window vanishes exactly when a signed convolution of subset-sum counts of the exponent set is invariant under the half-shift, so Conjecture A for coordinate lines is an inverse theorem in additive combinatorics; in the parity descent a closed odd class kills the odd component for every line, which is why coset families are universal, while reflection graphs kill it only on lines with the matching reciprocity; the forced one-class-closed dichotomy holds only in degree 2; the descent acts on isolated points after the torus engine has removed the positive-dimensional cosets. The prize is not proved.
- **The Klein-four-group challenge factors (2026-10-20), round note §184, harness o026us.** On the level-2 line the margin-3 challenge is a root of unity times a product of cyclotomic numbers `(1 − ζ^{a_o})^{n_o}` over the orbits divided by a dipole sum; cyclotomic-unit independence makes the multiplicative part exact, and it caps any fixed-dipole subfamily at `2^{108.85}` challenges at `n = 256`, so the `(256, 3)` attack depends on dipole sums not being associate under the class units; such unit relations occur, and the same associate-class question is the open step of the parity descent. The prize is not proved.
- **The parity descent (2026-10-20), round note §182, harness o026uq.** On a 2-power domain a window equation splits over the parity of the exponents into two bilinear equations one level down; for the margin-2 coordinate window `h₂` every zero has an antipodally closed parity class and the other class solves the same equation with an inhomogeneous term one level down, so the exotic zeros at conductor 16 are structured after one step; the open step is a product of two subset sums equal to a given one, whose subexponential count would give the sporadic part of Conjecture A for this window (a polynomial count is refuted by the number of unit vectors, `24, 304, 13 920` at `M = 8, 16, 32`). The prize is not proved.
- **The exact distinct count at (64, 32, 3) (2026-10-20), round note §181, harness o026up.** The Klein-four-group family has `1 686 268 908 = 2^{30.65}` distinct bad challenges among its `3 865 732 032` members, every member a certificate, `2.29` members per challenge against `1.71` at `(32, 16, 3)`; the `(256, 3)` attack needs at most `2^{25.25}` per challenge at `n = 256`, so the count does not refute `a* = 8193`, and the two remaining doublings are extrapolation. The prize is not proved.
- **Lattice reduction for Conjecture B (2026-10-21), round note §208, harness o026vo.** The Fourier transform of the first elementary symmetric function on `t`-subsets is an explicit polynomial in the cosines of the phases, and it attains the binomial maximum only on the dual of the prime above `2`; a probe point never lands there, and its nearest approach is a geometric vector of the prime ideal, a thousand times farther than the Minkowski floor. Off-diagonal collisions of the margin-2 minor are the pair mass that clears the first minimum of the prime ideal inside the content lattice, and on twelve primes that mass, divided by `p`, reproduces the collision count to within a factor two. At conductor 32 every window minor is divisible by `(1−ζ)^3`, so the weight-2 shell of a digital prime is not a difference of minors; the content shell that remains is monochromatic of weight 4 or 5 at the two resonant primes and mixed of higher weight at their neighbours. The prize is not proved.
- **Conjecture B at the named prime (2026-10-21), round note §210, harness o026vs.** Every margin-2 window minor on 126-subsets of the 256th roots of unity is divisible by `(1−ζ)^3`, and the horizon minor meets valuation 3. The BLS12-381 scalar is not a digital prime up to height 10^4. Lattice reduction of its degree-one prime produces a vector of squared length 885, weight 86 and valuation 0, so that vector is not a difference of minors; the Gaussian heuristic of the prime, about 11, sits below coefficient norms of size 2^19. The short-vector shell is empty of the minor at the named prime, and Conjecture B there is the equidistribution of the long differences. The prize is not proved.
- **The square-root barrier (2026-10-21), round note §219, harness o026wc.** When the number of window conditions is large enough that the prime to that power exceeds the number of error sets, some exponential sum of the window is at least the square root of that number, so no bound on single sums can show that accidents are rarer than that. The threshold always lies in this regime, and there Conjecture B says that no accidents occur at all: a coprimality statement, to be proved by higher energies or by arithmetic, not by equidistribution. The prize is not proved.
- **End windows are equidistributed modulo p (2026-10-21), round note §218, harness o026wb.** The power sums of an error set are additive over its points, so their joint distribution over all sets of a given size is an elementary symmetric function of unimodular numbers, and any saving in the corresponding sums over the subgroup becomes an exponential saving for the sets. Pencils whose syndromes sit at the top or bottom positions therefore have exactly the random number of bad error sets modulo the prime. The method stops where the window degree grows with the length, the same place as in characteristic zero. The prize is not proved.
- **A defect is an erasure (2026-10-21), round note §216, harness o026wa.** Error positions that are known can be treated as erasures, as in classical errors-and-erasures decoding: multiplying the syndromes by their locator gives an ordinary pencil of a code with a slightly higher rate on which the rest of the set is bad with the same challenge. A set made of whole cosets plus extra points is therefore a coset family of a modified pencil, so the fifth source is bounded by the coset source at a nearby rate plus the entropy of the extra points. The prize is not proved.
- **Defects twist the pencil (2026-10-21), round note §215, harness o026vy.** A set made of whole cosets plus a few extra points is bad exactly when its cosets, read one level down, are bad with the same challenge for the pencil twisted by the extra points. So the fifth source of exponential families is a pull-back of bad sets one level down: it has at most half the exponent available there plus the entropy of the extra points, and it can never be the largest source. The prize is not proved.
- **The tie lemma for every pencil (2026-10-21), round note §213, harness o026vx.** Every row of a window is a linear combination of elementary symmetric functions, and such linear windows pass to the core under every tie. On families built from free points, cosets and mirror pairs, each tie either fixes the challenge or fixes the window direction, so the quadratic badness condition becomes linear conditions tie by tie and distinct challenges move only along the second kind. On every torsion coset the degrees of the window entries form a tropically rank-one matrix, and an entry loses its expected top degree only through a tie or a zero-sum block of characters (a charge). The prize is not proved.
- **The singles lemma for pull-back lines (2026-10-21), round note §221, harness o026we.** On a line built from two words that are pull-backs at level two, a set made of antipodal pairs plus a few extra points is bad exactly when its pairs, folded one level down, are bad with the same challenge at a smaller margin; the extra points drop out of the condition, and each two of them add back one condition. So sets with few extra points have fewer conditions than the margin suggests, which is the structured families' smaller saving made explicit. The prize is not proved.
- **Phase classes are signature classes (2026-10-21), round note §225, harness o026wi.** At every level, two sets of pairs and extra points have middle coefficients of the same phase exactly when the non-real parts of their prime factorisations agree. Going down one level adds the non-real part of one simple sum, so the phase performs a walk along the tower. The phase classes shrink as the primes involved grow. The sets whose coefficient is divisible by a prime are the exact zeros together with the classes through that prime, so Conjecture B for one coefficient would give the mode lemma at large primes, and at conductor 64 for every class. The prize is not proved.
- **Sporadic zeros are small-prime coincidences (2026-10-21), round note §224, harness o026wh.** The isolated zeros of the middle window that no symmetry explains are, for their commonest shape, exactly the sets where two coefficients built from the pairs and from the extra points have the same non-real part at one small prime, 17 or 7, together with a matching root of unity. Their number is the count of such small-prime coincidences divided by sixteen, to ten percent. The prize is not proved.
- **The lending theorem for every line (2026-10-21), round note §223, harness o026wg.** For any line, a set made of antipodal pairs plus a few extra points imposes fewer conditions than the margin exactly when the line's syndrome polynomial at that challenge, multiplied by the extra points' locator, has roots in antipodal pairs: each such pair removes one condition. Generic lines therefore lose nothing, lines built from pull-backs lose the most, and a root of the word opposite one of the extra points removes one more. The prize is not proved.
- **The joint induction for the middle window (2026-10-21), round note §222, harness o026wf.** With the peer session, the induction along the coset tower is assembled for the commonest sporadic shape. The bulks whose middle coefficient has real phase are exactly the zeros one level down with a point removed. If no other phase occurs more often than the real one, up to a polynomial (the mode lemma, supported at levels 16 and 32), then the sporadic layer is at most a polynomial times the zero set one level down, exponentially below the families. Modulo the named prime the same holds at the horizon by a norm bound, and above it rests on Conjecture B for single conditions. The natural inductive class is completions of a fixed set of non-torsion points. The prize is not proved.
- **The complete zero set of the middle window at conductor 32 (2026-10-21), round note §220, harness o026wd.** The middle elementary symmetric function `e₇` vanishes on exactly 723 280 of the subsets of size 14 of the 32nd roots of unity. Of these, 93 % are explained by symmetry: the set is antipodally closed or reflection-symmetric, or its singles sit freely or symmetrically over a structured configuration at conductor 16. The remaining 7 % contain the peer's sporadic sets, two smaller symmetric classes, and a residue expected on charge and tie families. The prize is not proved.
- **The lift theorem (2026-10-21), round note §217, harness o026vz.** The commonest non-coset zeros of the middle window are antipodal pairs plus four reflection-symmetric singles, and these are exactly lifts of the whole zero set of the same problem at half the conductor: the singles' centre picks one point, and the pairs' squares together with that point must form a zero one level down. At conductor 32 this rebuilds all 40 832 such zeros from the 392 zeros at 16, all of which are structured, so this class is explained by the horizon; the count grows by at most a factor of about `N³` per level. For other singles the same identity places the pairs' squares and the roots of the singles' odd part on the middle-window variety one level down. If every non-family zero lifts this way, the sporadic exponent is at most 1/4, below the family's 1/2. The prize is not proved.
- **Induction from the horizon for the dominant sporadic shape (2026-10-21), round note §214, harness o026vw.** For the commonest shape of non-coset zeros of the middle window at conductor 32 (antipodal pairs plus four singles), every zero has singles with a symmetry: a reflection, a reflection of their squares one level down, or a single parity class. The three quarters of singles without one host no zero at all. Each symmetry reduces the zero to a single condition on the pairs one level down; for reflection-symmetric singles that condition, at the horizon, is exactly that one middle coefficient has norm a power of 2. Symmetry is therefore necessary but not sufficient here, and the next test is whether the necessity persists at conductor 64. The prize is not proved.
- **The middle window (2026-10-21), round note §212, harness o026vv.** On the unit circle the middle elementary symmetric function of a set of roots of unity is, after a twist, the alternating sum of the masses of `|F_T|` over the arcs between its roots. Every known exponential family of zeros is a symmetry of the circle that flips this profile (antipodal sets, reflection sets, coset unions), and any Galois conjugate with one dominant arc certifies that the set is not a zero; at conductor 16 this certificate is exact. Algebraically, removing one point leaves a set whose completion is a zero exactly when a principal ideal is fixed by complex conjugation (Kronecker), so the sporadic zeros are divisor coincidences. What remains is to show such coincidences are rare. The prize is not proved.
- **Zeros of fixed-degree windows are nearly coset-closed (2026-10-21), round note §211, harness o026vt.** For any window of fixed degree `j` on subsets of `2^m`-th roots of unity, all but `O(N^{1−1/j})` points of a bad set come in antipodal pairs: the number of singles is the energy of the first power sum, and a Hölder comparison of the leading power against the rest bounds it. So for odd degree the bad sets at even sizes are the antipodally closed sets up to a subexponential factor, a weak form of Conjecture A sharp in the exponent. The same holds for every prime power with μ_p-cosets in place of pairs, and the Schur functions blind to such cosets are exactly the p-cores. The method stops once the degree grows faster than about `√(log N)`. The prize is not proved.
- **The odd power sums see only the singles (2026-10-21), round note §209, harness o026vr.** An antipodal pair cancels in every odd power sum, so a window built from odd power sums (a Schur Q-function) depends only on the singles of an error set, through one algebraic integer and its Galois twists; comparing moments over the embeddings then bounds the singles. For the hook window the bound is one point, so that line's bad sets are exactly the antipodally closed sets padded by at most one point, at every 2-power conductor. Degree three gets cores of size `O(N^{3/4})`, and an exact identity fixes the top level of the coset tower. What remains is the same kind of inequality for windows whose degree grows with `N`. The prize is not proved.
- **The Graeffe descent for every conductor (2026-10-21), round note §206, harness o026vp.** Folding a subset of `2^m`-th roots of unity by squaring separates its antipodal pairs from its singles. For the degree-two windows `e₂` and `h₂` the pairs enter only through their sum, which fixes them up to whole μ₄-cosets, so every zero is a free union of μ₄-cosets over a core of singles in one parity class; an energy inequality (the fourth moment of the singles' sum against its square) bounds the core by about `√N` points, leaving `2^{O(√N log N)}` cores. This proves a weak form of Conjecture A for these windows. In degree three the pairs are again fixed by the core, whose ideal is invariant under `ζ ↦ ζ³` away from 2; from degree four the condition recurs one level down as a hyperplane. The prize is not proved.
- **The structured families at the named prime (2026-10-21), round note §203, harness o026vj.** A family whose class condition is a unit times a power of the prime above 2 cannot gain zeros at an odd prime, so the two-term line and the margin-5 unit family have no excess zeros at `r`. At conductor 256 the multiplicative relations of the cyclotomic units modulo a prime above `r` form a lattice of index `2^{246.86}` with no nonzero vector of entries in `{−2..2}` (exact enumeration), and a Galois argument makes one lattice serve all 128 primes above `r`; so unit products with small exponents stay distinct at `r`, which certifies the margin-5 family's count and the Klein numerators within one dipole sum. The relations between dipole sums modulo `r` (Conjecture U at `r`) are the one uncertified piece. The prize is not proved.
- **Conjecture L for hyperplanes (2026-10-21), round note §202, harness o026vi.** A single linear relation among the elementary symmetric functions of a subset of 2-power roots of unity splits into two bilinear conditions one level down; an elementary symmetric function e_j vanishes on some t-subset exactly when C(t, j) is even; and the remaining hard direction is anti-concentration with exponential savings, because sporadic zeros grow like 2^{0.36N} and are counted only against the symmetric families. The prize is not proved.
- **The d-factor Flanders lemma (2026-10-21), round note §201, harness o026vh.** A multilinear map into rank-one matrices on a dense set splits into a part carrying the image and a part carrying the kernel, so the step from a torsion coset of bad sets to its linear span is proved whenever the coset's locator factors into affine pieces; what remains of Conjecture A is that every maximal coset does so, and the count of isolated zeros. The prize is not proved.
- **The small-class lemma (2026-10-21), round note §200, harness o026vg.** A zero with a parity class of at most two points is tied or symmetric, so isolated zeros have both classes of size at least three; the per-component two-term condition fails, and the five-term condition survives only as a total count. The prize is not proved.
- **Isolated zeros at conductor 64 (2026-10-21), round note §199, harness o026vf.** On the conductor-64 line e₁₅ = 0, exact enumeration of the parity slices where isolated zeros live gives the first like-for-like growth: 1 → 4 and 10 → 43 trivial-stabiliser isolated orbits from conductor 32 to 64, against structured and tied zeros about 10⁵ times more numerous, and every such isolated zero has at least five nonzero parity-descent terms. The prize is not proved.
- **The tie lemma (2026-10-20), round note §197, harness o026ve.** Points moving together on a torus orbit over a fixed core keep an elementary symmetric function at zero exactly when the core satisfies a linear system on its own elementary symmetric functions, and every such tie forces a lower one to vanish on the core; so positive-dimensional zeros are towers of ties over isolated cores, a second mirror centre costs one more condition, and the open count is that of isolated cores satisfying linear systems. The prize is not proved.
- **The e₇ zoo at conductor 32 (2026-10-20), round note §196, harness o026vd.** The unexplained minimal supports of the dominant line split into product-closure classes, a new recursive layer (an exotic core one degree lower plus a mirror pair whose product is fixed by the core) and 13 affine orbits of candidate isolated zeros, which are new at conductor 32 and not built from the 16-point zoo. The prize is not proved.
- **The 2-adic leading-term filter is a dead end (2026-10-20), round note §195, harness o026vc.** Reducing a DFT minor to its lowest 2-adic term certifies nonvanishing only on error sets balanced at every 2-adic scale, an exponentially small fraction, and running the descent through every level adds almost nothing because the minimal terms cancel in pairs; the route needs second-order unit residues. Two closed forms banked: the Weyl dimension of the two-hole windows and the number of balanced sets. The prize is not proved.
- **The equivariant count by Schur's lemma (2026-10-20), round note §194, harness o026uy.** For any subgroup of the dihedral group preserving the line, the effective agreement margin of an invariant family is a sum over irreducible representations bounded by the multiplicities in the Hankel rows and in the syndrome plane, attained for generic syndromes; reflections help only on self-paired polyphase classes, and the Klein and even families rely on a second, support-based reduction. The prize is not proved.
- **The van der Corput witness (2026-10-20), round note §193, harness o026vb.** On a 2-power domain the first n van der Corput points detect every rank drop of a DFT submatrix: the submatrix is singular on them exactly when the row set has no subset balanced at every 2-adic scale; so a monomial line has bad error sets at any agreement margin exactly when its frequencies leave no balanced subset of the band, and the van der Corput set is then one of them. The prize is not proved.
- **The censuses at conductor 32 (2026-10-20), round note §191, harness o026va (census32).** Exhaustive zero sets and minimal supports of monomial lines on the 32-point domain: the equivariant count explains 77 % of the minimal supports (all of them at 16 points), 10 % are symmetric with coincidences and 13 % have no symmetry; the unexplained supports concentrate on lines where the bad condition is the vanishing of one elementary symmetric function, e₇ of 14 roots of unity on the dominant line. The prize is not proved.
- **The elimination certificate (2026-10-21), round note §207, harness o026vq.** On a small torsion-coset family, once the margin exceeds the family's dimension by two, the window minors have no common zero and an integer identity shows that bad sets beyond characteristic zero can occur only at primes dividing an explicit resultant; on the three-dimensional counterexample coset this gives no accidents at any odd prime for degenerate-row lines and explicit exceptional primes for most other lines. The prize is not proved.
- **The charge bound (2026-10-21), round note §205, harness o026vn.** On error sets of a pulled-back line that are rich in half fibres, at most one of the window conditions can be a root-of-unity condition rather than a condition modulo the prime; it is the class congruence of the record-row lines, so every other condition is a genuine condition modulo the prime. The prize is not proved.
- **The polyphase–apolar lemma (2026-10-21), round note §204, harness o026vm.** For a line pulled back along the squaring map, an error set is bad exactly when both polyphase components of its locator lie in one ruling of the downstairs catalecticant locus; for error sets rich in half fibres this becomes a polynomial Pell equation inside a contracted apolar space one level down, and at conductors 16 to 32 the only bad sets are structural, random-rate, or random-rate with one charge. The prize is not proved.
- **Counterexamples in Conjecture A (2026-10-21), round note §198, harness o026vl.** An inseparable positive-dimensional torsion coset that is not a mirror configuration exists at conductor 32 (a barycentric charge of weight four, from a gap lemma), so the families must include charge type; sporadic zeros grow exponentially, like 2^0.36N, below the largest family, so the inequality form of Conjecture A survives but the strong-clause reduction through a subexponential sporadic count fails. The prize is not proved.
- **Line decodability and the list decomposition (2026-10-20), round note §192, harness o026vk.** For every MDS code over every field, two bad challenges whose error sets have a small union force correlated agreement, bad challenges with collinear decoded codewords form clusters of bounded size, and so the MCA count is at most a weighted sum of list counts at lower margins plus the separated challenges, whose decoded codewords are in general position; the pairing family is separated, the Klein family is collinear. The prize is not proved.
- **The gcd structure of the minor map (2026-10-20), round note §190, harness o026uz.** Rotations and Galois maps act on minors by roots of unity and conjugation, and a mirror law ties the minor of a set to the minor of the complementary shape, so reflections lock accidents exactly for self-complementary shapes; for an error set made of a periodic bulk and a small defect the minor factors as a defect Schur value times the quotient Schur values (Littlewood's skew theorem), with 2-power-norm defect factors for two defects; at conductor 16 unrelated pairs share primes only at the chance rate. The prize is not proved.
- **The second moment over primes (2026-10-20), round note §183, harness o026ur.** For every linear code with minimum distance at least the error-set size plus three and every line, over every field, bad pairs at Johnson distance d sharing a core are bounded by first moments times about (Nt)^d (the one-point lemma iterated along a chain of cores, the analogue of factoring a difference of squares); pairs inside one rotation orbit are bounded by the first moment; the phase-matching dichotomy (a family's value lattice lies in the prime ideal, making it all or none accidents, or no probe point lies on its ridge). Chebyshev then reduces Conjecture B at all but about 2^19 primes of the octave (against Markov's 2^131.7) to one averaged input: far pairs with non-associate minors share prime ideals at random rate. Per line, averaged over primes; nothing at the prize prime. The prize is not proved.
- **The Markov transfer lemma (2026-10-20), round note §180, harness o026uo.** A family of bad challenges whose values are ratios of algebraic integers of bounded house keeps almost all of its distinct values modulo the degree-one prime at all but an explicit fraction of the admissible primes, with no additive structure required; the level-2 line's challenge value is an algebraic integer at every margin at least four and a genuine ratio only in the pinned class at margin three; unit-type values are not distinct modulo the prime for free. Cell (256, 3) is attacked at all but a 2^-81 fraction of admissible primes given its characteristic-zero distinct count, and only derived at the prize prime. The prize is not proved.
- **The initial-form theorem on torsion cosets (2026-10-20), round note §179, harness o026un.** The top-degree part of a Schur polynomial on a torsion coset factors over the tied groups, so a positive-dimensional family of bad error sets must tie coordinates (isolated zeros are the only untied ones); closed criteria for the antipodal and coset-union cosets; mirror pairs have a centre; separable blocks split the window condition. Open: the inseparable-configuration lemma (M2) and the sporadic count. The prize is not proved.
- **The height lemma and the exceptional prime sets (2026-10-20), round note §178, harness o026um.** Trace orthogonality of the power basis gives `log₂|N(α)| ≤ (N/4)·log₂‖c‖²`, so an element of bounded height lies in few large degree-one primes; the antipodal-pair attack at (256, 2) holds for all admissible primes outside a set of density `≤ 2^{−35.9}` in `[2^{252}, 2^{256})` (exact per-octave form, nontrivial from octave 220); with proved house bounds for the Klein-four-group ratios, the (256, 3) attack holds at all but `2^{−91.5}` of admissible primes given the characteristic-zero distinct count (replacing `2^{−81.2}`); `E_lin` remains `[D]`. The prize is not proved.
- **The attack exponents (2026-10-20), round note §177, harness o026ul.** Every known structured attack on a subgroup domain comes from a row identity of the syndrome window (class condition; reflection, antipodal scalar, evenness), with rate-free pattern lists and an orbit generating function per margin; a new even family at margin 5 has cyclotomic-unit values; the exponents `c(a) = 2a·h(a)` stay in `[2.8, 4]` for `a ≤ 8`, so the frontier stays (256, 3) in characteristic zero; the window `[0.4842, 0.4883]` at BLS12-381 is conditional on Conjectures A and B, on the absence of a new mechanism, and on the `(256, 3)` count (attacked at all but `2^{−81}` of admissible primes given the count, `[D]` at `r`; §177 addendum 2). The prize is not proved.
- **Pull-back monotonicity in the conductor (2026-10-20), round note §176, harness o026uk.** Badness pulls back along `x ↦ x^P` at the same `δ` (any field, any `n' | n`; fibre confinement), so `ε_mca` is monotone in the conductor and every small-polygon attack is a deployed-size attack: agreement 131 on `μ_{256}` is rung 12288 on `μ_{2^{20}}`, above 8193. The mixed-stratum draft needs no level transfer; `8193` stands only until its 256-gon count (pin rule exact on 68 000 samples, zero collisions, `2^{143}/s` by the summed law) is settled. The prize is not proved.
- **The list follows MCA after all (2026-10-20), round note §175, harness o026uj.** Make the word live on one residue class mod `B` (`B ≤ a < 2B`) with defects fixing the size: the window collapses to one row at level `n/B`, made a product condition `ω^{ΣA} = c`, so the list is every `h`-subset of `μ_{n/B}`-cosets with a fixed sum, `≥ C(n/B − b, h)/(n/B)`, in every field. At `n = 2^{20}` this attacks the list through rung `8191` at rates ½, ¼, ⅛ and `4095` at 1/16 (`a^*_{MCA} − 2`), and stops at the next rung. Exhaustive at `n = 16, 32`: the list is exactly the family. R536 stands; the list answer is `a^*_{MCA} − 1` given CA safety of `RS[n/2−1]`. The prize is not proved.
- **CHECKPOINT 10 (2026-10-16), framework §§282–318, places §§82–118, symbolic only:** the carries of the integral DFT computed (`⊕_{d<n}Z[ζ_d]/(n/d)`, §290); the relation complex per configuration with the UCT at one place and the Ext-dual bad γ (§§282–285); arcs as Gaussian binomials, π-adic Kummer (§292); a turn is a degree: exact vanishing is a graded Boolean system on the sheet cube (§310); the rank theorem for pair-free configurations via dyadic blocks (§§312–316); the first turn as degenerate digits (§317); resonant primes as the 2-power torsion of ⟨2⟩ and the critical level 2log₂p (§§307–308); prime-averaged budget (§288). Open: degenerate-digit count, doubles, the field half per prime and for general pencils. The prize is not proved.
