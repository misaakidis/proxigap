# Adversarial verification of the claimed k-uniform large-sieve proof of Missing Lemma X

*2026-07-23. Opus adversarial-verification agent. A claimed PROOF of the campaign's central
missing lemma — a `k`-uniform / `d`-uniform large-sieve inequality at critical density `d≈√p`
for the symplectic (USp(2N)/Class-C) `ℓ`-adic sheaf family (the sheaf-theoretic
Deshouillers–Iwaniec analog) — was presented. If valid it would resolve a large part of C1.
This note verifies it adversarially and at source. Every claim tagged per RESEARCH_METHODOLOGY.md
§3. Read-only wrt owned files; this is a NEW file (no collision). The coordinator's prima facie
refutation and an L²-spectral-large-sieve source input (Qi 2024) are adjudicated in §6–§7.*

---

## VERDICT (front-loaded)

**INVALID as a proof of Missing Lemma X — no new ingredient; it reproves the ANNEALED bulk and
equivocates its way to the open claim. [DERIV, triple-checked]**

The claimed proof is one object wearing two hats, and every step that is *true* is about the hat
that is *vacuous*, while every step that would be *non-trivial* is *unjustified*:

- **What it correctly proves (the true hat): the ANNEALED vertical-Sato–Tate moment for a
  FIXED-rank-2 family.** For a genuinely fixed rank-2 sheaf `𝓕`, the `2k`-th moment of the
  normalized complete sums is `Catalan(k) + O(4^k/√p)`, honest to `k = o(p^{1/3})`. **This is
  TRUE but VACUOUS**: a rank-2 complete sum is `2√p·cos θ`, so `|S|^{2k} ≤ 4^k p^k` *pointwise*
  by Weil, and the claimed inequality is *weaker than that pointwise bound* (it carries an extra
  `C^k` of slack). It reproduces `max ≤ 2√p` = the trivial rank-2 Weil ceiling = the ANNEALED /
  already-owned statement. **[THM (classical Katz vertical Sato–Tate) + DERIV]**

- **What it needs but does not have (the non-trivial hat): the same inequality for the
  GROWING-conductor object at critical density** — the sup-norm of a trace function whose
  effective rank / `H^1_c`-dimension grows with the family (`≈ p^w` eigenvalues, or the
  `2k`-fold tensor `𝓖^{⊗2k}` of the triple-Gauss sheaf). For THAT object the error is governed
  by `cond(𝓖^{⊗2k})`, exponential in `k` with base `> 4`, and the worst-case max needs
  `k ~ log N = w log p` moments, at which order the error `≫ 1`. This is the `√p` /
  `#sheaves ≈ conductor` wall of `monodromy_layer2_attack.md` §3, VERIFIED there and re-verified
  here at source. The claimed proof does not touch it. **[the wall; NOT crossed]**

- **The exact line where it breaks:** the moment-expansion error term written as
  `O(A^k · k^ω · cond(𝓕)/√p)` with the **FIXED base conductor `cond(𝓕)`**. The honest error is
  `Betti(𝓕^{⊗2k})/√p`, and `Betti(𝓕^{⊗2k})` GROWS (`~4^k` for rank 2; `~(r²)^k` for rank `r`;
  `> 4^k` base once the object's rank grows with the family). Substituting the fixed conductor is
  the illegitimate move; it is valid only for the fixed-rank/vacuous hat and false for the
  critical-density object the lemma is about. **[DERIV — the pinpoint]**

- **The C<4 salvage FAILS.** `C = rank² = 4` *exactly* for the rank-2 tensor (not `< 4`); the
  base equals the main-term base, which is precisely why the fixed-rank statement is TRUE — and
  precisely why it is VACUOUS (`error/main = k^{3/2}/√p`, so the "gain" is the pointwise-trivial
  bound). No restricted family gives `C < 4` with non-vacuous content: `C < 4` would require
  `rank < 2`, i.e. an abelian/rank-1 sheaf, which has no USp/Sato–Tate content at all. **[DERIV]**

**Classification: PARTIALLY-VALID in the degenerate sense** — it is a correct proof of the
annealed vertical-Sato–Tate moment (which the corpus already owns as Layer-1 / the typical `N̄`),
dressed up as the quenched `k`-uniform sieve by the fixed-conductor substitution. **It does NOT
overturn the corpus and contributes no advance on C1.** The one honestly novel-sounding phrase,
"uniform to `k < o(p^{1/4})`", is a **non-sequitur**: it matches neither honest threshold
(`p^{1/3}` for the vacuous object, `O(log p)` for the real one).

---

## 1. The object, disambiguated (PUN-GUARD: two different sheaves are called "F")

The whole adjudication turns on not conflating two objects, both of which the claimed proof writes
as "`𝓕`", "`F_X`", "`𝓕^{⊗2k}`":

| | **(FIX) the fixed-rank hat** | **(GROW) the critical-density hat** |
|---|---|---|
| base sheaf | a fixed rank-2 `𝓕_j` (the a0 family, `a0_monodromy_family.md`) | the trace function whose sup-norm is `Λ_max`/`N̄` — effective rank `≈ p^w`; equivalently the tensor family `𝓖_J = 𝓕_{j_1}⊗𝓕_{j_2}⊗𝓕_{j_3}` summed over the `d`-coset |
| `cond` of base | `O(1)`, `d`-independent (rank 2 + 1 wild pt, Swan∞=1) | GROWS with the family / with `k` (this is the QST point) |
| complete sum `S` | `2√p·cosθ`, `|S| ≤ 2√p` **trivially** (Weil, `H^1_c` dim 2) | the genuinely hard sup-norm; pointwise ceiling `w√p`, true max unknown |
| `2k`-th moment main term | `Catalan(k)` (USp(2)=SU(2)) | not `Catalan`; the RMT law of the large group (`k!`/`(2k−1)!!` regime) |
| status of the inequality | TRUE, but weaker than pointwise-trivial = **ANNEALED, owned** | **OPEN** = Missing Lemma X = C1's core |

The claimed proof states its main term is `Catalan(k)` and its conductor is fixed — i.e. it is
literally in column **(FIX)**. But it then asserts the conclusion for column **(GROW)** ("critical
density `d≈√p`", "family conductor", "`#sheaves`"). **That column-swap is the entire error.**

Note also an internal RMT inconsistency (independent of the above, but symptomatic): the proof
writes `ST(2k) = Catalan(k) = "USp(∞) Sato–Tate 2k-th moment"`. This is wrong as stated.
`Catalan(k)` is the `USp(2)=SU(2)`, `g=1` moment specifically; for `USp(2g)` the `2k`-th trace
moment counts returning walks on a `g`-dim lattice, and `USp(2N→∞)` gives the GAUSSIAN moment
`(2k−1)!!`, not `Catalan(k)`. [VERIFIED source: search corpus — "for g=1 the trace-moment sequence
of the generic Sato–Tate group SU(2) is the Catalan numbers … for general `g` it counts returning
walks on a `g`-dim lattice"; Katz, *A note on random matrix integrals, moment identities, and
Catalan numbers*, Princeton PDF.] The `Catalan` reading is the rank-2 one; I adjudicate that
(it matches the a0 family). The mislabeling `Catalan = USp(∞)` is the same rank-2-vs-large-rank
conflation showing up on the RMT side.

---

## 2. TASK 1 — QST tensor-power growth, verified AT SOURCE. Is `C < 4`, `= 4`, or `> 4`?

### 2.1 What QST actually gives (abstract-verified) and its constant

[VERIFIED-ABSTRACT: Sawin, *Quantitative sheaf theory*, with appendix by Forey–Fresán–Kowalski,
JAMS 36 (2023), arXiv:2101.00635 — abstract confirms: a "complexity" invariant "provides bounds
for the sum of Betti numbers" of a sheaf, **uniformly in the characteristic `p`**, and "the six
operations are continuous," i.e. the complexity of an output is bounded by the complexities of the
inputs.] For the tensor/product bifunctor this continuity is **submultiplicative**:
`c(𝓕 ⊗ 𝓖) ≤ B · c(𝓕) · c(𝓖)` for an absolute `B ≥ 1`. Iterating,
`c(𝓕^{⊗2k}) ≤ B^{2k−1} c(𝓕)^{2k}`. This is a **crude UPPER bound**: its base
`(B·c(𝓕))` can be `> 4` (indeed `c(𝓕)` counts `rank + #sing + Swan`, so `c(𝓕)²` alone can exceed
`(rank)²`), and it is this crude form the coordinator quotes as "`C ≳ (rank)² ≳ 4`". Correct as a
bound; but it does NOT pin the *true* growth base, which decides the salvage.

### 2.2 The SHARP base, computed independently by Grothendieck–Ogg–Shafarevich (the primary check)

QST's abstract does not give the sharp constant, so I compute the true Betti number of
`𝓕^{⊗2k}` directly — the load-bearing at-source check. For the a0 sheaf `𝓕 = 𝓕_j`: rank 2,
lisse on `𝔾_m`, tame at `0`, wild at `∞` with a single break `1/2` so `Swan_∞(𝓕) = 2·½ = 1`
(`a0_monodromy_family.md`, verified there). For `𝓗 = 𝓕^{⊗2k}` on `𝔾_m ⊂ ℙ¹`, with no trivial
sub/quotient (`H^0_c = H^2_c = 0`), Euler–Poincaré / GOS gives
```
  dim H^1_c(𝔾_m, 𝓗) = −χ_c = rank(𝓗)·(#Sing − 2) + Σ_s Swan_s(𝓗).
```
- `rank(𝓗) = 2^{2k} = 4^k`;  `#Sing = 2` ⟹ the `rank·(#Sing−2)` term is `4^k·0 = 0` (on `𝔾_m`);
- `Swan_0 = 0` (tame); all `∞`-breaks of `𝓗` are `≤ ½` (tensor of break-`½` reps), rank `4^k`, so
  `Swan_∞(𝓗) ≤ ½·4^k = 4^k/2`.
```
  ⟹  Σ Betti(𝓕^{⊗2k})  ≤  4^k/2 + O(4^k)  =  Θ(4^k).                    [THM — GOS, sharp base]
```
**The true exponential base is exactly `4 = rank²`.** Swan, singular points, the `[2]`-pushforward
structure — all affect the *constant* and *polynomial* factors, **not** the base. QST's crude
`(B·c(𝓕))^{2k}` overstates the base; the honest base is `rank²`.

### 2.3 Answer to Task 1

- **Does the Betti sum of `𝓕^{⊗2k}` grow exponentially in `k`?** YES, `Θ(4^k)` (rank 2),
  `Θ((r²)^k)` (rank `r`). **[THM]**
- **Is `C ≳ 4`?** The *sharp* base is `= 4` for rank 2 (not `> 4`; the coordinator's "`≳`" is a
  correct but loose upper reading). For any object whose rank grows with the family (the (GROW)
  hat), the base is `> 4`. **[DERIV]**
- **Could `C < 4` for our specific family (the salvage)?** NO. `C = r² ≥ 4`, with equality iff
  `r = 2`. `C < 4` ⟺ `r < 2` ⟺ rank-1/abelian ⟺ no USp/Sato–Tate content (`T_0` is exactly this
  degenerate rank-1 abelian case, a *known failure mode*, `lit_sweep16` Strand 2). **There is no
  restricted subfamily with `C < 4` and non-vacuous content.** **[DERIV — salvage refuted]**

---

## 3. TASK 2 — the `cond(𝓕)` vs `cond(𝓕^{⊗2k})` substitution

**The coordinator is right; here is the precise accounting.** The honest `2k`-th-moment error is
```
  D_{2k} = (1/N) Σ_X (S_X/√p)^{2k} − ST(2k)
         = Σ_{m≥1} a_m · [ (1/N) Σ_X χ_m(θ_X) ]           (expand |trace|^{2k} in USp irreps χ_m)
         = Σ_{m≥1} a_m · O( Betti(Sym^m 𝓕) / √p ),        (Deligne–Katz per-character discrepancy)
```
where `a_m ≥ 0` is the multiplicity of `Sym^m` in `std^{⊗2k}` and `Sym^m 𝓕` has rank `m+1`,
`Swan_∞ ≤ (m+1)/2`, hence `Betti(Sym^m 𝓕) = O(m)`. Then, using `Σ_m a_m(m+1) = dim std^{⊗2k}
= 4^k`,
```
  |D_{2k}|  ≤  (C/√p) · Σ_m a_m·(m+1)  =  O(4^k/√p).       [THM — the honest error, base 4]
```
So the **effective conductor is `Σ_m a_m·(m+1) = 4^k = cond(𝓕^{⊗2k})`-scale, NOT the fixed
`cond(𝓕) = O(1)`.** The claimed error `A^k k^ω cond(𝓕)/√p` with fixed `cond(𝓕)` **understates the
true error by the growing factor `4^k`** (rank 2). No cancellation rescues the fixed-conductor
form: the `4^k` is the total dimension of the tensor power and cannot be shed. The coordinator's
diagnosis — "true error governed by `cond(𝓕^{⊗2k})` / the Betti sum of the tensor sheaf, which
grows exponentially, and substituting fixed `cond(𝓕)` understates it" — is **CONFIRMED, verbatim
and at source.**

*(The subtle twist that makes the fixed-rank hat still come out TRUE: for rank 2 the understated
factor `4^k` is exactly the main-term base `Catalan(k) ~ 4^k/k^{3/2}`, so the RATIO `D_{2k}/ST(2k)
= O(k^{3/2}/√p)` is still `o(1)` to `k ~ p^{1/3}`. This is why the inequality is *true* for (FIX)
— and it is exactly this coincidence of bases that makes (FIX) *vacuous*: the "gain" over the
pointwise `4^k p^k` is only the `k^{3/2}` polynomial, i.e. nothing of worst-case value. For the
(GROW) hat the base of `D_{2k}` exceeds the main-term base and the ratio blows up — §4.)*

---

## 4. TASK 3 — the `k < o(p^{1/4})` threshold: a non-sequitur

The claimed `p^{1/4}` follows from **no** correct version of the error bound. The honest
thresholds are:

- **(FIX) fixed rank-2 moment.** `D_{2k}/ST(2k) = O(k^{3/2}/√p) = o(1)` ⟺ `k = o(p^{1/3})`.
  Threshold `p^{1/3}` — but the statement is VACUOUS (weaker than pointwise Weil). So `p^{1/4}` is
  not even the *right* threshold for the hat where the algebra is valid; the honest one is larger
  (`p^{1/3}`) and worthless.
- **(GROW) the critical-density / worst-case object.** Two honest sub-thresholds, both `≪ p^{1/4}`:
  - *Moment accuracy*, base `C > 4` vs main-term base: `C^k/√p ≪ main` ⟺ `k = O(log p)`.
  - *Worst-case max* (`ℓ^{2k}→ℓ^∞` / Markov over `N = p^w` values): needs
    `k ~ log N = w·log p` moments simultaneously controlled; at that order `C^k/√p ≫ 1`.
    So the max is uncertified past the bulk. This is `monodromy_layer2_attack.md` §3.3
    ("usable `k = O(log p)` vs needed `k ~ w log p`"), VERIFIED there.

`p^{1/4}` is between `log p` and `p^{1/3}` and equals neither; it is asserted as "the critical
density threshold", not derived. **It is a number chosen to look like the `d≈√p` transition, with
no error bound behind it.** [DERIV — non-sequitur confirmed]

---

## 5. TASK 4 — main-term vs error conflation (the Goursat/vanishing-cycles moves)

**CONFIRMED: both stated justifications control the MAIN term (the invariants = the owned
annealed moment), and say nothing about the error's `k`-growth (the higher cohomology of the
non-invariant part).**

- **(a) "Goursat's Lemma for Sheaves / USp-maximality."** This is *exactly* the corpus's own
  `M1_goursat_2kappa.md`: GKR + `∏SL₂`-maximality computes `dim(std^{⊗2k})^{monodromy}` = the
  invariants = `Catalan`-type count via `std⊗std ≅ 1 ⊕ Sym²`. That IS the main term `ST(2k)` — the
  ANNEALED Sato–Tate moment, already owned (Layer-1 / the "paired-vs-nonpaired" dichotomy, proved
  mod two classical closures). Goursat maximality controls **`H^0`/invariants only**. The error
  `D_{2k}` is the weight-drop contribution of the **`Sym^{m≥1}` (non-invariant) part** —
  `H^1_c` of the higher symmetric powers — whose Betti number is the `4^k`-growing quantity of §3.
  Goursat says nothing about it. Using (a) to license the error bound is the main-term→error
  conflation, verbatim. **[DERIV — confirmed; this is `M1_goursat` used out of scope]**
- **(b) "Perverse Sheaf Monodromy: vanishing cycles / constructible invariants bounded by the
  geometric conductor `d`."** For the FIXED base sheaf `𝓕_j` the conductor is `O(1)` in `d` — true
  (Layer-1, `a0_monodromy_family.md`). But the error at moment order `k` lives on `𝓕^{⊗2k}`
  (equivalently `𝓖_J^{⊗2k}`), whose conductor **grows with `k`** (§2–§3) — this is the QST point.
  So "vanishing cycles bounded by `d`" is **true for the base sheaf and FALSE for the tensor
  powers**, which are the objects the error is built from. **[DERIV — (b) is false for the
  relevant object]**

---

## 6. TASK 5 — the salvage check (being fair)

Is there ANY reading yielding a genuine partial result?

- **`C < 4` restricted family:** NO (§2.3). `C = r² ≥ 4`; `C = 4` only at rank 2 where the
  statement is vacuous; `C < 4` needs rank `< 2` = abelian = no monodromy content.
- **Uniform to `k = O(log p)`:** YES, but this is **already owned** — it is the annealed
  vertical-Sato–Tate bulk (Katz equidistribution / Keating–Rudnick moments, the `N̄`-typical),
  banked as the annealed half throughout the corpus (`self_averaging_synthesis` Route-A2/A `[THM,
  Lean B8]`; `monodromy_layer2_attack` "reaches the annealed, stalls at annealed→quenched"). The
  claimed proof reproves this with the standard argument; **no advance.**
- **A conditional statement:** the only true conditional it yields is "IF `cond(𝓕^{⊗2k})` did not
  grow (equivalently IF a `d`/`k`-uniform large sieve at `#sheaves ≈ conductor` held), THEN the
  `p^{1/4}` bound follows" — which is *assuming Missing Lemma X to prove Missing Lemma X.*
  Circular; not a conditional advance.
- **Fixed-rank moment to `p^{1/3}`:** true, but vacuous (max `≤ 2√p` trivially).

**Distinguishing the three offered outcomes:** the claim is not "entirely invalid" in the sense of
containing a false *inequality* (its inequality is true for (FIX)); it is **"valid but only
reproves the annealed bulk"**, relabeled as the quenched sieve by the (FIX)→(GROW) conductor swap.
The relabeling is the invalid step. Net: PARTIALLY-VALID = annealed only = **no advance**.

---

## 7. Corroboration: the L² spectral large sieve tops out at the second moment (Qi 2024)

The coordinator supplied arXiv:2404.09085 (Zhi Qi, *On the Spectral Large Sieve Inequality for
`PGL_2(ℤ[i])\PGL_2(ℂ)`*, improving Watt, extending Deshouillers–Iwaniec, via the Kuznetsov formula
and complex Bessel integrals). [VERIFIED-ABSTRACT: title/abstract confirm it "improves the spectral
large sieve inequality of Watt for `PGL_2(ℤ[i])\PGL_2(ℂ)`"; Kuznetsov + Bessel-integral method.]
This **sharpens the INVALID verdict**:

1. **A large sieve is inherently an `L²` (second-moment) almost-orthogonality inequality:**
   `Σ_{spectrum} |Σ_n a_n λ_f(n)|² ≤ (bound)·Σ_n|a_n|²`. The DI → Watt → Qi line is the genuine,
   state-of-the-art spectral large sieve, and it is **`L²`**. `L²` = the `k = 1` case = the
   ANNEALED / second-moment base — exactly the object the corpus already owns (the `R_2 = 2s²−s`
   Newton–Girard-exact second moment, `monodromy_layer2_attack` §2.1; Katz/Keating–Rudnick bulk).
2. **The claimed proof relabels `L²` structure as a `k`-uniform high-moment bound.** A `2k`-th
   moment uniform in `k` up to `k < o(p^{1/4})` is **not what any spectral large sieve provides**;
   it is the OPEN tensor-power extension (over all `𝓖^{⊗2k}`), obstructed exactly by QST's
   exponential-in-`k` conductor growth (§2–§4). Conflating (i) the `L²` sieve with (ii) the
   `k`-uniform extension is the same equivocation as (FIX)↔(GROW), now visible on the automorphic
   side.
3. **Even the best-developed instance is `L²` and wrong-category.** Qi 2024 is `PGL_2`
   (GL(2)-type) automorphic over `ℚ(i)` — *doubly* the wrong base object (not symplectic USp, not
   sheaf/`𝔽_p`). It is not even the right ambient, yet it establishes that the spectral-large-sieve
   LINE tops out at `L²`. Missing Lemma X (the `k`-uniform tensor-power version) is **[NOT FOUND]**
   in the best-developed setting, automorphic OR sheaf — reinforcing `lit_sweep16` Strands 1–5
   (all [NOT FOUND]) and `monodromy_layer2_attack` §5.

**Distinction to keep (the corroboration's core):**
> **(i) The `L²` spectral large sieve** — real (DI/Watt/Qi 2024), = the annealed second moment,
> the `k=1` base — is OWNED. **(ii) The `k`-uniform tensor-power extension** — Missing Lemma X —
> is [NOT FOUND], obstructed by QST's `cond(𝓖^{⊗2k}) ~ C^k` growth. **The claimed proof conflates
> (i) and (ii).** [DERIV + VERIFIED-ABSTRACT]

---

## 8. TASK 6 — VERDICT (precise, with the exact break point)

**INVALID as a proof of Missing Lemma X. Classification: PARTIALLY-VALID = reproves only the
`k = O(log p)` annealed bulk (already owned); no new ingredient; does not overturn the corpus.**
The `k`-uniformity to `k < o(p^{1/4})` is asserted, not proved.

**Exact break point (single line):** the moment-expansion error `O(A^k k^ω · cond(𝓕)/√p)` uses the
**FIXED base conductor `cond(𝓕)`** where the honest error is `Betti(𝓕^{⊗2k})/√p` with
`Betti(𝓕^{⊗2k}) = Θ((rank²)^k)` **growing** (GOS, §2.2; QST, §2.1). For a fixed rank-2 sheaf this
happens to be dominated by the `Catalan(k) ~ 4^k/k^{3/2}` main term to `k~p^{1/3}` — but that
regime is VACUOUS (reproduces `max ≤ 2√p`, the pointwise Weil ceiling). For the critical-density
object the lemma is actually about (rank/conductor growing with the family, the sup-norm `Λ_max`),
the base exceeds 4, the worst-case max needs `k ~ log N = w log p` moments, and the error `≫ 1`
there — the `#sheaves ≈ conductor` wall of `monodromy_layer2_attack.md` §3, untouched. The two
justifications — (a) Goursat/USp-maximality and (b) vanishing-cycles-bounded-by-`d` — bound the
MAIN term (invariants = the owned Sato–Tate moment) resp. the Layer-1 per-class conductor, NOT the
error's `k`-growth; (b) is explicitly false for tensor powers.

**Would-be-VALID gate (not met):** to be VALID the proof would need a *new* `k`-sub-exponential
bound on `Betti(𝓖^{⊗2k})` / a `d`-uniform Tannakian large sieve at `#sheaves ≈ conductor` — the
exact object flagged [NOT FOUND / OPEN] in `layer2_what_we_know.md` §3, `lit_sweep16` (all
strands), `monodromy_layer2_attack.md` §5, and now corroborated by Qi 2024 (`L²` only). No such
ingredient appears anywhere in the claimed proof; it uses only the big-monodromy/QST facts that
*establish* the wall. A VALID verdict here would be extraordinary and would require exhibiting that
new step; there is none.

---

## Status table

| item | status |
|---|---|
| Betti sum of `𝓕^{⊗2k}` grows exponentially in `k` | **[THM — GOS]**, `Θ(4^k)` rank 2, `Θ((r²)^k)` rank `r` |
| sharp base of the growth | **`= r²` exactly** (rank 2 ⟹ `4`); QST crude bound `(B·c(𝓕))^{2k}` overstates it | 
| `C < 4` salvage (would make the lemma TRUE) | **REFUTED** — `C = r² ≥ 4`, `= 4` only at rank 2 (vacuous); `C<4 ⟺` abelian ⟺ no ST content |
| fixed `cond(𝓕)` vs growing `cond(𝓕^{⊗2k})` substitution | **ILLEGITIMATE** — understates the error by `~4^k`; the pinpoint break |
| `k < o(p^{1/4})` threshold | **NON-SEQUITUR** — honest is `p^{1/3}` (vacuous) or `O(log p)` (real); `p^{1/4}` unbacked |
| Goursat/USp-maximality controls the error? | **NO** — controls invariants = main term (`M1_goursat`), owned annealed |
| vanishing-cycles bounded by `d` for tensor powers? | **FALSE** — `cond(𝓖^{⊗2k})` grows with `k` |
| fixed-rank-2 moment inequality itself | **TRUE but VACUOUS** (weaker than pointwise Weil `2√p`) to `k~p^{1/3}` |
| genuine partial result beyond the owned annealed bulk | **NONE** |
| spectral large sieve (DI/Watt/Qi 2024) is `L²`/second-moment | **[VERIFIED-ABSTRACT]** — = annealed `k=1` base; not `k`-uniform |
| the claimed proof conflates `L²` sieve with `k`-uniform extension | **CONFIRMED** |
| **overall: proof of Missing Lemma X** | **INVALID** (annealed relabeled as quenched; no new ingredient; contradicts QST for the growing object) |

---

## Sources (verified this session)

- Sawin, *Quantitative sheaf theory* (appendix Forey–Fresán–Kowalski), JAMS 36 (2023),
  arXiv:2101.00635 — complexity bounds sum of Betti numbers uniformly in `p`; six-operations
  continuity (submultiplicative under tensor). [VERIFIED-ABSTRACT]. Sharp tensor-power base
  computed independently here by Grothendieck–Ogg–Shafarevich = `rank²` [THM].
- Zhi Qi, *On the Spectral Large Sieve Inequality for `PGL_2(ℤ[i])\PGL_2(ℂ)`*, arXiv:2404.09085
  (2024) — improves Watt, extends Deshouillers–Iwaniec; Kuznetsov + complex Bessel integrals; an
  `L²` (second-moment) spectral large sieve; `PGL_2`/`ℚ(i)` automorphic. [VERIFIED-ABSTRACT]
- USp trace moments: `Catalan(k)` is the `USp(2)=SU(2)` (`g=1`) `2k`-th moment; `USp(2g)` counts
  `g`-dim lattice walks; `USp(∞) →` Gaussian `(2k−1)!!`. [VERIFIED source — Katz, *A note on random
  matrix integrals, moment identities, and Catalan numbers*; arXiv:2409.04844 and survey corpus.]
- Corpus, verified at source previously and re-read here: `monodromy_layer2_attack.md` §3–§5 (the
  `C^k/√p`, `k=O(log p)` vs `w log p`, `#sheaves ≈ conductor` wall), `M1_goursat_2kappa.md`
  (invariants = `Catalan`/main term via `std⊗std ≅ 1⊕Sym²`), `a0_monodromy_family.md` (rank 2,
  Swan∞=1, `cond = O(1)` in `d`), `layer2_what_we_know.md` §3 (Layer-2 = `d`-uniform large sieve,
  OPEN), `lit_sweep16_CE_FKM_largesieve.md` (all strands [NOT FOUND] for the coset/`k`-uniform
  object). [VERIFIED / GROUNDED]
