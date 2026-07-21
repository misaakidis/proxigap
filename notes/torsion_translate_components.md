# Subtorus cosets in V_{m,w}: the counterexample mechanism, found and then closed

*2026-07-21. The corpus's first well-posed counterexample hunt, commissioned from
`semaev_index_calculus.md` §4.3. Script: `experiments/torsion_translate_search.py` (all four
parts run and pass). Adversarial standard, and this note **corrects two errors of my own** in
`sporadic_variety_m5_m6.md` §5 / `semaev_index_calculus.md` §4.3.*

---

## 0. Result

**I found the mechanism. It is real, it is bigger than I previously claimed, and then it
closes — by a theorem, not by a range check.**

> **[THM — the level-set criterion.]** Let `H ⊆ 𝔾_m^{m−1}` be a subtorus of dimension `k`,
> parametrised by `x_i = g_i t^{a_i}` (`a_i ∈ ℤ^k`, `a_1 = 0`, `g_1 = 1`), over a field of
> characteristic `0` or `p > w`. Then
> ```
>       g·H ⊆ V_{m,w}   ⟺   every LEVEL SET of a  (i.e. every fibre of i ↦ a_i),
>                            with its g-values, is ITSELF a solution of p_1=…=p_w=0.
> ```

> **[THM — the dimension bound.]** Consequently
> ```
>       dim H  ≤  ⌊ m/(w+1) ⌋ − 1 .
> ```

> **[THM — absolute irreducibility, `w ≥ 3`.]** `V_{m,w}` is absolutely irreducible for every
> tested `(m,w)` with `3 ≤ w ≤ 7` (14/14), by a monodromy argument — closing the gap that
> `sporadic_variety_m5_m6.md` §2.1 left open when Lang–Weil proved inconclusive.

**Verdict on the counterexample hunt: NEGATIVE, and the negative is a theorem.** At challenge
parameters `m = μn`, `w = γn`, the bound gives `dim H ≤ μ/γ − 1 = O(1)`, so **every subtorus
coset in `V_{m,w}` carries at most `n^{O(1)}` `μ_n`-points — poly(n), never more.** With
`μ ≤ 1/2` and `γ ≥ 1/8` (the open window's upper edge), `dim H ≤ 3`. The mechanism cannot
produce a super-polynomial `Λ_max`.

And the punchline: **the maximal cosets are exactly the condensate.** They are the unions of
`μ_{d_0}`-cosets, already classified, already Lean-verified, already known to be `O(1)` at
constant gap. The hunt found the mechanism and it turned out to be something we had named years
of notes ago, wearing a geometric costume.

---

## 1. ⚠ Two corrections I owe

### 1.1 "The mechanism is EXCLUDED at `w = 2`" — WRONG

`semaev_index_calculus.md` §4.3 tabulated `w = 2` as **EXCLUDED**, on the grounds that `Q_m` is
never binomial and is absolutely irreducible. **That was a category error.** Absolute
irreducibility rules out a torsion translate being a *component* of `V`; it says nothing about
`V` **containing** one as a proper subvariety — and for the counting question, containment is
what matters, since a `k`-dimensional coset inside `V` carries `≈ n^k` grid points whether or
not it is a component.

And `V_{m,2}` demonstrably does contain them. At `m = 8`, `w = 2`:
`M = a·μ_4 ⊔ b·μ_4` is a solution for every `a, b`, i.e. a 1-dimensional coset inside the
5-dimensional irreducible `V_{8,2}`. Directly enumerated in §4.

### 1.2 "Never binomial ⟹ only finitely many torsion points" — INVALID INFERENCE

`sporadic_variety_m5_m6.md` §2 and §5 asserted that because `Q_m` is not itself a torsion
translate of a subtorus, Lang/Laurent gives it finitely many torsion points. **This does not
follow.** Laurent's theorem says the torsion points of `V` are a finite union of torsion cosets
*contained in* `V`. If `V` contains a positive-dimensional torsion coset — which it does, for
`m ≥ 2d_0` — then `V` has **infinitely many** torsion points, regardless of `V` not being a
coset itself.

The measured data says so plainly, and I should have caught it: `Λ_0 = C(n/4, m/4)` **grows
with `n`** at `w = 2`, which is flatly incompatible with "finitely many torsion points."

**Second defect in the same passage:** Laurent/Manin–Mumford is a **characteristic-zero**
theorem. Over `𝔽̄_p` every point of `𝔾_m` is torsion, so the statement is vacuous there. The
corpus's use of "condensate = torsion locus" is only meaningful for the char-0 model, which is
indeed how `Λ_0` is defined — but the note did not say so, and as written it invited a false
char-`p` reading.

**What survives.** The identification *condensate = char-0 torsion locus of `V`* is correct and
is now sharpened: §2 below shows the torsion locus is a union of positive-dimensional cosets and
computes its dimension exactly. The corrected statement is stronger than the erroneous one.

---

## 2. The level-set criterion and the dimension bound

**Setup.** Every connected subgroup of `𝔾_m^{m−1}` is the image of a monomial map
`t ↦ (t^{a_2},…,t^{a_m})`, `a_i ∈ ℤ^k`. Adjoin the fixed coordinate `x_1 = 1` as `a_1 = 0`,
`g_1 = 1`.

**Proof of the criterion.** Write `∏_{i=1}^m (1 + g_i t^{a_i} u) = Σ_j E_j(t)\,u^j`, so
`g·H ⊆ V_{m,w}` iff `E_1 ≡ ⋯ ≡ E_w ≡ 0` in `𝔽[t^{±1}]`. By Newton's identities (valid since
`char = 0` or `> w`, so `1,…,w` are invertible) this is equivalent to the vanishing of the power
sums
```
      P_j(t) = Σ_{i=1}^m g_i^{\,j}\, t^{\,j a_i} ≡ 0 ,        j = 1,…,w .
```
For a fixed integer `j ≥ 1`, `j a_i = j a_{i'}` in `ℤ^k` iff `a_i = a_{i'}`. So the monomials
group exactly by level, and `P_j ≡ 0` iff `Σ_{i ∈ L_v} g_i^j = 0` for every level `v`, where
`L_v = {i : a_i = v}`. That is precisely "every level set has `p_1 = ⋯ = p_w = 0`". ∎

**Proof of the dimension bound.** If some level set had size `s ≤ w`, then `p_1 = ⋯ = p_s = 0`
on it, hence (Newton again) `e_1 = ⋯ = e_s = 0`, hence `∏_{i∈L_v}(X − g_i) = X^s`, forcing every
`g_i = 0` — impossible in `𝔾_m`. So **every level set has size `≥ w+1`**, and if there are `r`
distinct levels then `r(w+1) ≤ m`. Since `a_1 = 0`, the `r` distinct values of `a_i` include `0`,
so they span a lattice of rank `≤ r−1`, i.e. `dim H = k ≤ r − 1 ≤ ⌊m/(w+1)⌋ − 1`. ∎

**[VERIFIED symbolically, PART A, 7/7 cases]** For each `(m,w,a)` the Gröbner bases of the two
ideals — "coefficients of `E_j(t)` vanish" and "level sets have vanishing power sums" — are
**equal**, including the mixed-level case `a = (0,0,1,1,2,2)` where three levels occur.

### 2.1 What the cosets are, concretely

The criterion says a maximal coset is indexed by a **partition of `M` into `r` parts, each part
itself a solution**, and the family is
```
      M(t) = A_1 ⊔ t_1 A_2 ⊔ ⋯ ⊔ t_{r−1} A_r ,      t_i free in μ_n .
```
Taking `a_i = e_j` (standard basis) for `i` in part `j` gives the *maximal* torus for that
partition, with character lattice `ℤ^{r−1}`, so it carries **exactly `n^{r−1}`** `μ_n`-points
(up to the stabiliser of the parts). No unbounded lattice index can sneak in: for any `H`, the
level partition determines a larger standard coset containing it, so WLOG `L = ℤ^{r−1}`.

### 2.2 The bound is tight, and tightness identifies the condensate

Equality `r = m/(w+1)` needs solutions of minimal size `w+1`. A solution `A` of size `s` with
`e_1=⋯=e_w=0` has `σ_A(X) = X^s − c` when `s = w+1`, so `A` is the set of `(w+1)`-th roots of
`c`. For `A ⊆ μ_n` with `n = 2^v` this forces `(w+1) | n`, i.e. **`w+1` a power of two**, and
then `w+1 = d_0` exactly. So:

> **[THM]** For `μ_n`-relevant cosets with `n = 2^v`, the maximum dimension is `⌊m/d_0⌋ − 1`
> when `w+1` is a power of two, attained by `M = ` a union of `m/d_0` cosets of `μ_{d_0}` — **the
> condensate**. In general `⌊m/d_0⌋ − 1 ≤ dim H ≤ ⌊m/(w+1)⌋ − 1`, and since `d_0 < 2(w+1)` the
> two differ by less than a factor 2.

The gap between the two bounds is where a *characteristic-`p`-only* enlargement could live: a
sporadic solution of size `s` with `w < s < d_0` would allow `r > m/d_0`. That would be a
strictly larger structured locus than the condensate — **but still `O(1)`-dimensional at
challenge parameters**, so still poly(n). It would be interesting, not dangerous.

### 2.3 The counting verdict

```
   dim H ≤ m/(w+1) − 1  =  μn/(γn+1) − 1  →  μ/γ − 1 = O(1)     at challenge parameters,
```
and with `μ ≤ 1/2`, `γ ≥ 1/8`: `dim H ≤ 3`, so `≤ n³` points per family.

> **The proposed counterexample mechanism is CLOSED.** No subtorus coset in `V_{m,w}` can carry
> super-polynomially many `μ_n`-points at challenge parameters, in any characteristic, torsion
> or not, component or not.

**Honest limit on what this proves.** It bounds the contribution *per family*. The *number* of
families is the number of partitions of `M` into solution-parts, which is itself a
collision-counting problem — circular. **So this closes the mechanism; it does not bound
`Λ_max`.** I make no claim beyond the mechanism.

---

## 3. Absolute irreducibility for `w ≥ 3` — the gap closed

`sporadic_variety_m5_m6.md` §2.1 could not settle this: at `deg = w! ≥ 24` the Lang–Weil test is
swamped by the Weil error at reachable primes. Algebra settles it.

**The argument.** `V_{m,w} = π^{-1}(L)` with `π` the root map of degree `k! `, `k = m−1`.
Components of `V` correspond to orbits of the monodromy group `G ≤ S_k` on the `k!` orderings, so
**`V` is absolutely irreducible ⟺ `G = S_k`**. The relevant family is
```
      f(X) = X^k + X^{k−1} + ⋯ + X^{k−w}  +  (free part of degree ≤ k−w−1)
```
(the first `w+1` coefficients are all `1`, because `e_j = (−1)^j` and the sign cancels). Fix all
free coefficients but the constant term `c`; then `f = h(X) + c` is a pencil whose branch points
are the critical values of `h`. If `h` has `k−1` **distinct critical points with distinct
critical values**, each branch point contributes a simple transposition, the transpositions
connect all `k` sheets, and `G = S_k`. Monodromy of a subfamily is contained in that of the full
family, so full monodromy for the pencil gives it for `V`.

**[VERIFIED, PART C — 14/14]** `disc(h′) ≠ 0` (distinct critical points) and
`disc_Z Res_X(h′(X), h(X) − Z) ≠ 0` (distinct critical values) for:

| `(m,w)` | `(5,3) (6,3) (7,3) (8,3)` | `(6,4) (7,4) (8,4) (9,4)` | `(7,5) (8,5) (9,5)` | `(8,6) (9,6)` | `(10,7)` |
|---|---|---|---|---|---|
| verdict | ABS IRRED | ABS IRRED | ABS IRRED | ABS IRRED | ABS IRRED |

A char-0 statement, valid mod `p` for every `p` not dividing the two discriminants — in
particular for all `p > k`, which covers the challenge regime. **No degenerate or
Galois-conjugate components exist at `w = 3..7`.**

---

## 4. PART D — the mandatory verification against real collisions

A component in a variety that does not correspond to actual collisions proves nothing. Direct
brute-force enumeration of all `m`-subsets of `μ_n` with `p_1 = p_2 = 0`:

| `n` | `p` | `m` | `#sets` (`p_1=p_2=0`) | # that are `μ_4`-coset unions | `C(n/4, m/4)` | sporadic | match |
|---|---|---|---|---|---|---|---|
| 16 | 97 | 4 | 4 | 4 | 4 | 0 | ✓ |
| 16 | 97 | 8 | 6 | 6 | 6 | 0 | ✓ |
| 16 | 193 | 8 | 6 | 6 | 6 | 0 | ✓ |
| 16 | 241 | 8 | 6 | 6 | 6 | 0 | ✓ |
| 32 | 193 | 4 | 8 | 8 | 8 | 0 | ✓ |
| 32 | 193 | 8 | 348 | 28 | 28 | 320 | ✓ |
| 32 | 257 | 8 | 252 | 28 | 28 | 224 | ✓ |

**Every predicted coset point is a genuine collision, and the count is exactly
`Λ_0 = C(n/4, m/4)`.** Cross-checks against `rem_extreme_value.md` §13.4(c) at `n = 32`:
`Λ_0 = 8, 28, 56, 70, 56` for `m = 4, 8, 12, 16, 20` = `C(8,1), C(8,2), C(8,3), C(8,4), C(8,5)`
— **all five reproduced exactly** by the coset formula. The identification of the maximal
subtorus cosets with the condensate is therefore verified, not merely asserted.

### 4.1 An unplanned finding: `N_sp = 10` at `(n,m,p) = (32,8,193)`

From the table, `G(0) = 348 = Λ_0 + n·N_sp = 28 + 32·10`, so **`N_sp = 10`**.
`rem_extreme_value.md` §13.4(b) records `max_p N_sp = 4` for `m = 8, n = 32` over a **10-prime
sample**. `p = 193` was evidently not in that sample.

This is a **2.5× exceedance of a banked measured maximum**, found immediately and by accident. It
is exactly the failure mode `semaev_index_calculus.md` §4.3 warned about and
`rem_extreme_value.md` §16 already disclaimed (*"a max over a finite prime sample, never over all
`p`"*). **It should be treated as a live warning that the `N_sp` maxima throughout the corpus are
sample minima, not maxima**, and any statement resting on them re-read accordingly. It does not
threaten any theorem here — but it does show the sampling caveat has teeth.

---

## 5. Deliverable (5): the Fröberg parallel — I retract it as numerology

`semaev_index_calculus.md` §4.1 called the match between "Fröberg proved for `n ≤ 3`, open
beyond" and our "dim 1 works, dim ≥ 2 vacuous" *"exact"* and *"worth recording"*. The
coordinator leans toward it being real. **Applying the requested scepticism, I now think it is
numerology and I retract my own endorsement.** Four reasons:

1. **The invariants are not the same object.** Fröberg's `n` is the number of *variables of the
   polynomial ring*. Ours is the *dimension of a variety*, `d = m−1−w`. A curve (`d = 1`) can sit
   in an ambient space of any dimension; the two indices are not comparable, and calling both
   "dimension" is what created the illusion.
2. **The thresholds are not even the same number** — 3 there, 2 here.
3. **The mechanisms are unrelated.** Fröberg is about Hilbert functions of generic forms, pure
   commutative algebra with no arithmetic input. Our threshold comes from the inequality
   `d² < (m−1)/2`, which arises from comparing a Weil error `p^{d−1/2}` against a trivial bound
   `n^d` **at the crossover prime `p* ≈ n^{(m−1)/2}`** — an arithmetic comparison with no
   analogue whatsoever in Fröberg's setting. Delete the arithmetic and our threshold vanishes.
4. **The base rate is enormous.** "Provable in low dimension, open beyond" describes a large
   fraction of open problems in mathematics. Two unrelated fields exhibiting it is not evidence
   of a shared cause; it is what one should expect by default. A coincidence needs to beat the
   base rate to be worth reporting, and this one does not.

**Recommendation: do not put it in a paper.** The genuine, defensible version of the
`semaev_index_calculus.md` §5 meta-observation is the one already stated there — that several
cryptographic assumptions are counting-generic statements of our shape, and that we are on the
harder side of that gap because we need genericity for a *named* object rather than a random one.
That claim stands on its own and does not need the Fröberg decoration, which if challenged would
weaken the surrounding argument by association.

---

## 6. Ledger

| item | tag |
|---|---|
| level-set criterion: `gH ⊆ V_{m,w}` ⟺ every level set is itself a solution | **[THM, proved; symbolically verified 7/7]** |
| `dim H ≤ ⌊m/(w+1)⌋ − 1` | **[THM, proved]** |
| maximal cosets = partitions into solution-parts; carry exactly `n^{r−1}` `μ_n`-points | **[THM]** |
| bound tight iff `w+1` is a power of two, then `= ⌊m/d_0⌋ − 1`, attained by the condensate | **[THM]** |
| at challenge parameters `dim H ≤ μ/γ − 1 ≤ 3` ⟹ **mechanism carries only poly(n)** | **[THM]** |
| **counterexample hunt: NEGATIVE, by theorem, all `(m,w)`, all characteristics** | **[THM — the headline]** |
| `V_{m,w}` absolutely irreducible, `w = 3..7`, 14/14, via monodromy `G = S_k` | **[THM, verified]** |
| coset points are real collisions; count `= Λ_0 = C(n/4,m/4)`; 5/5 corpus cross-checks | **[VERIFIED, direct enumeration]** |
| ⚠ "mechanism excluded at `w=2`" (`semaev_index_calculus.md` §4.3) | **[RETRACTED — component ≠ containment]** |
| ⚠ "not binomial ⟹ finitely many torsion points" (`sporadic_variety_m5_m6.md` §2, §5) | **[RETRACTED — invalid inference; and Laurent is vacuous in char `p`]** |
| ⚠ `N_sp = 10` at `(32,8,193)` vs banked sample max `4` | **[MEASURED — banked maxima are sample minima]** |
| ⚠ Fröberg/dimension-threshold parallel | **[RETRACTED as numerology — my own earlier claim]** |
| number of coset *families* (hence `Λ_max` itself) | **[NOT BOUNDED — circular; explicitly not claimed]** |

## 7. Honest scope

The two theorems in §2 are proved in place and I stand behind them; the symbolic verification is
corroboration, not the evidence. §3's irreducibility is proved by a standard monodromy argument
with the two non-degeneracy conditions checked exactly by resultant/discriminant computation —
but it is verified for the 14 listed `(m,w)`, **not** proved for all `(m,w)`; the pattern is
uniform and I expect it to hold generally, but I have not proved the discriminants are nonzero
for all `m`. §4 is exhaustive enumeration at small `n` only.

What this note does **not** do: bound `Λ_max`, bound `N_sp`, or say anything about
non-torus-coset sporadics — which remain the entire residue. The value here is that the only
concrete counterexample mechanism the corpus had identified is now closed by a theorem, which per
the commission's framing strengthens the case that the challenge is **true**, and that two of my
own prior claims were wrong and are now corrected.

*Companions:* `sporadic_variety_m5_m6.md` (the variety; §§2, 5 corrected here),
`semaev_index_calculus.md` (§4.3 the hunt commissioned; §4.1 retracted here),
`rem_extreme_value.md` §§13–16 (`Λ_0`, `N_sp` data, the sampling caveat now shown to have teeth),
`THE_RESIDUE.md` §3 (the char-0 classification these cosets reproduce).
