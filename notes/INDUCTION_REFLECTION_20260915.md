# The induction on |T|, and (K1) at the central layer as a reflection question

*2026-09-15. Harness `experiments/ns1003eg_induction.py` (21 s, `PASS G1 … G8`). Status tags
`[P]` proved / `[T]` computed exactly / `[M]` measured / `[C]` conjecture / `[X]` retracted.*

---

## 0. What was asked and what came out

The ask was an induction proof of **(K1)**: for `T ⊂ ℤ/2h` fold‑injective (no antipodal pair
`{c, c+h}`), `e_j(T) ≠ 0` for every layer `j`, where `e_j(T)` is the `j`‑th elementary symmetric
function of `{ζ^c : c ∈ T}` in `ℤ[ζ_{2h}]`, `ζ = ζ_{2h}`, `h = 2^k`.

The induction exists and it is clean. It does **not** prove (K1). What it does is move the whole
question off the 2‑adic valuation — where every attack this week has died — and onto a statement
about **reflection symmetry of the set**, with no valuations in it at all.

**(K1) is not proved. The prize is not proved.**

---

## 1. The peel identity and the free case `[P]`

Write `T = T' ∪ {s}`, `t' = |T'|`. Directly from `∏_{c∈T}(1+ζ^c X) = (1+ζ^s X)∏_{c∈T'}(1+ζ^c X)`:

> **(PEEL)** `e_J(T) = e_J(T') + ζ^s · e_{J−1}(T')`.

So

> **(ASSOC)** `e_J(T) = 0` ⟺ `e_J(T') = −ζ^s · e_{J−1}(T')` — the two records of `T'` at adjacent
> layers are **associates** via `−ζ^s`.

The ultrametric then gives the induction step for free whenever the valuations differ:

> **(FREE)** `v(e_J(T')) ≠ v(e_{J−1}(T'))` ⟹ `e_J(T) ≠ 0`, with `v(e_J(T)) = min` of the two.

Both are verified exactly (G1) at `n = 8, 16` for every fold‑injective `T`, every `s`, every layer.

**Where (FREE) cannot fire.** The palindrome **(PAL)** `v(e_i(T')) = v(e_{t'−i}(T'))` forces
`v(e_{J−1}) = v(e_J)` exactly when `J−1 = t'−J`, i.e. `t' = 2J−1` **odd**. For even `t'` (PAL)
forces no adjacent tie at all. So the *structurally* forced hard case is:

> **`|T|` even, layer `J = |T|/2` — the central layer of an even‑size set.**

Note also the closed gate from `ns1003ea` E6: `C(t,J)` odd ⟹ `e_J(T) ≠ 0` outright, since then
`N_0 + N_h = C(t,J)` is odd so `N_0 ≠ N_h`.

---

## 2. How much the induction actually buys `[M]`

Allowing a **free choice of which `s` to peel** (layer `J` is *free* if some `s ∈ T` works) and
adding the `C(t,J)`‑odd gate, harness part G2 measures:

| `n` | `\|T\|` | layers | `C(t,J)` odd | free‑ANY | HARD | closed |
|---|---|---|---|---|---|---|
| 8 | 2 | 24 | 0 | 0 | 24 | 0.0% |
| 8 | 3 | 64 | 64 | 0 | 0 | 100.0% |
| 8 | 4 | 48 | 0 | 0 | 48 | 0.0% |
| 16 | 3 | 896 | 896 | 0 | 0 | 100.0% |
| 16 | 4 | 3360 | 0 | 0 | 3360 | 0.0% |
| 16 | 5 | 7168 | 3584 | 3584 | 0 | 100.0% |
| 16 | 6 | 8960 | 3584 | 0 | 5376 | 40.0% |
| 32 | 3 | 8960 | 8960 | 0 | 0 | 100.0% |
| 32 | 4 | 87360 | 0 | 0 | 87360 | 0.0% |
| 32 | 5 | 559104 | 279552 | 246784 | 32768 | 94.1% |

So: **odd `|T|` closes entirely at `n ≤ 16` and 94.1 % at `n = 32`; even `|T|` closes not at all at
`|T| = 2, 4` and 40 % at `|T| = 6`.** The residue is the central layer of an even set, exactly as
(PAL) predicts.

> `[X]` The first draft of this note and of the harness asserted *"odd sizes close everywhere,
> measured at n ≤ 32"*. The `n = 32, |T| = 5` row refutes it — 32 768 of 559 104 layers survive.
> The assert in G2 caught it. Retracted; the table above is the corrected statement.

> **Superseded (later and stronger).** `notes/GALERKIN_ENERGY_GATE_20260915.md` §4 adds a second,
> archimedean gate — `N_J(T∖s) ≠ N_{J−1}(T∖s)` where `N_i = ‖e_i‖²/h`, proved by Cauchy–Schwarz on
> the same peel identity — which closes **all** of those 32 768 layers and, together with the
> `C(t,J)`-odd gate, every layer at `n ≤ 32` except `|T|` even, `J = |T|/2`. The table above stands
> as the record of what the *valuation* gate alone does; the reduction to the central layer that §1
> predicts structurally is achieved there in full.

---

## 3. At the central pair the two records are conjugate up to a unit `[P]`

Let `|T'| = 2j+1` be odd, `σ' = σ(T') = Σ_{c∈T'} c`. **(DUAL)** (`ns1003ea` E1) at `i = j`, where
`t'−j = j+1`:

> `e_{j+1}(T') = ζ^{σ'} · conj(e_j(T'))`.

Consequences, all verified in G3 and all immediate:

- `v(e_j) = v(e_{j+1})` — the prime over 2 is fixed by conjugation (it is the unique prime above 2,
  totally ramified);
- `|N_{K/ℚ}(e_j)| = |N(e_{j+1})|` — conjugation permutes the embeddings;
- `|σ_a(e_j)| = |σ_a(e_{j+1})|` at **every** archimedean place, because `K` is CM and
  `σ_a(conj x) = \overline{σ_a(x)}`.

> **This is why a week of 2‑adic attacks stalled.** At the one place where all the machinery lives
> — the ramified prime over 2 — and at every archimedean place, **the two records are literally
> indistinguishable**. The ratio `u = e_{j+1}/e_j` is a unit at 2 and at ∞. No valuation argument,
> no Newton polygon, no Stickelberger congruence, no archimedean size estimate can ever separate
> them. Whatever distinguishes them lives at the **odd primes**.

---

## 4. The Kronecker dichotomy `[P]` + `[T]`

Put `u = e_{j+1}(T')/e_j(T') ∈ K^×`. By §3, `|σ_a(u)| = 1` at every embedding. Then:

1. If `u ∈ O_K` then `N(u) = N(e_{j+1})/N(e_j) = ±1`, so `u` is a **unit**.
2. A unit all of whose archimedean absolute values are 1 is a **root of unity** (Kronecker).
3. The roots of unity of `ℚ(ζ_{2h})`, `2h = 2^{k+1}`, are exactly `μ_{2h}`.

> **(KRON)** `u ∈ O_K` ⟺ `u ∈ μ_{2h}` ⟺ `(e_j(T')) = (e_{j+1}(T'))` as ideals ⟺ **the ideal
> `(e_j(T'))` is stable under complex conjugation.**

Verified in G4 by exact linear solve over `ℚ` (multiplication by `e_j` as a `h × h` integer matrix,
Gaussian elimination in `Fraction`), exhaustively at `n = 8` and `n = 16` for every odd `|T'|`:
the "u integral" and "u ∈ μ_{2h}" columns agree in every row, 8/32/16/448/1792/1024 sets.

Combining with (ASSOC): **`e_{j+1}(T'∪{s}) = 0` for some `s` ⟺ `(e_j(T'))` is conjugation‑stable**,
and then the vanishing partner `s_v` is determined: `u = −ζ^{s_v}`.

---

## 5. Root of unity = reflective `[T]`, and reflective sets cannot be extended `[P]`

Call `T' ⊂ ℤ/2h` **reflective** if `2μ − T' = T'` for some `μ ∈ ℤ/2h`.

### 5.1 Reflective ⟹ the extension is blocked `[P]` — this is a proof

Let `T'` be reflective about `μ`, `|T'| = 2j+1` odd.

*The record is self‑conjugate.* `S ↦ 2μ − S` is a bijection of the `j`‑subsets of `T'`, and
`σ(2μ−S) = 2μj − σ(S)`, so

`conj(e_i(T')) = Σ_S ζ^{−σ(S)} = ζ^{−2μi} Σ_{S'} ζ^{σ(S')} = ζ^{−2μi} e_i(T')` for every `i`.

*The ratio.* By (DUAL), `u = ζ^{σ'} conj(e_j)/e_j = ζ^{σ' − 2μj}`.

*The exponent.* Reflectivity gives `σ' = σ(2μ−T') = 2μ(2j+1) − σ'`, so `2σ' ≡ 2μ(2j+1) (mod 2h)`,
hence `σ' ≡ μ(2j+1) (mod h)` and `σ' − 2μj ≡ μ (mod h)`. So `u = ±ζ^{μ}` and the vanishing partner
satisfies `s_v ≡ μ (mod h)`.

*The collision.* The reflection `x ↦ 2μ − x` is an involution of `ℤ/2h` whose fixed points are
exactly `{μ, μ+h}`. It maps the **odd‑size** set `T'` to itself, so it has a fixed point **in `T'`**:
there is `c ∈ T'` with `c ≡ μ (mod h)`. Hence `s_v ≡ c (mod h)`, so `T' ∪ {s_v}` either equals `T'`
or contains the antipodal pair `{c, c+h}`.

> **(REFL)** `[P]` If `T'` is reflective of odd size, the set `T' ∪ {s_v}` on which the central
> record vanishes is **never fold‑injective**. (K1) holds at the central layer for every reflective
> `T'`, at every conductor, with no valuations and no computation.

### 5.2 And reflective is *exactly* the root‑of‑unity locus `[T]`

Harness G5, exhaustively at `n = 8, 16` (all odd `|T'|`) and `n = 32` (`|T'| ≤ 3`): the set of `T'`
whose central ratio is a root of unity is **set‑wise identical** to the set of reflective `T'`, and
the common count matches the closed form

> `#{fold-injective reflective T' of size 2j+1} = 2h · C((h−2)/2, j) · 2^j`

in every row — `8, 16` at `n=8`; `16, 96, 192, 128` at `n=16`; `32, 448` at `n=32`. (Derivation of
the closed form: `h` distinct reflections — `μ` and `μ+h` give the same one; `2` choices of which
fixed point lies in `T'`; the remaining `2h−2` elements form `h−1` reflection pairs, of which the
self‑antipodal one `{μ+h/2, μ−h/2}` is excluded, leaving `h−2` in `(h−2)/2` antipodal couples, from
which `j` couples are chosen and one pair taken from each.) The formula and the exhaustion agree in
all nine rows tested.

---

## 6. The residue, stated with no valuations in it

Putting §1, §4, §5 together, **(K1) at the central layer of an even‑size fold‑injective `T` follows
from the single implication**

> **(RSC)** `conj(e_j(T')) = ζ^{−m} e_j(T')` for some `m` ⟹ `T'` is reflective.

Equivalently: *self‑conjugacy of the single central record propagates to every layer* — because
reflectivity is exactly `conj(e_i) = ζ^{−2μi}e_i` for **all** `i` (§5.1), while the hypothesis gives
it for `i = j` only.

A strictly weaker statement already suffices, and it is what the induction actually needs:

> **(SCC)** `conj(e_j(T')) = ζ^{−m} e_j(T')` ⟹ `σ(T') − m ≡ c (mod h)` for some `c ∈ T'`.

`(SCC)` holds in all 328 self‑conjugate instances at `n = 8, 16` (G7). Neither is proved. `[C]`

**(CP)** ties the exponent to the depth: `conj(x) = ζ^{−m}x`, `x ≠ 0` ⟹ `v(x) ≡ m (mod 2)`,
verified alongside. So `m` in (SCC) is the parity of the very valuation the 2‑adic attacks compute —
the one quantity the 2‑adic side *does* deliver.

---

## 7. The parity obstruction, and a symbolic sieve `[P]`

From (DUAL) + (ASSOC) + (CP), with no measurement:

> **(POBS)** `[P]` `e_{j+1}(T' ∪ {s}) = 0` ⟹ `v(e_j(T')) ≡ σ(T' ∪ {s}) (mod 2)`.

*Proof.* Vanishing gives `e_{j+1}(T') = −ζ^s e_j(T')`; substituting (DUAL) gives
`conj(e_j) = −ζ^{s−σ'}e_j = ζ^{h+s−σ'}e_j`, so `m ≡ σ' − s − h`; (CP) gives
`v(e_j) ≡ m`, and `h` is even. ∎

Checked against **all 88 genuine vanishing instances at `n = 8`** (over all subsets, fold‑injective
or not) — no violation (G8).

It yields a sieve that is fully symbolic:

> **(SIEVE)** `[P]` Let `T` be fold‑injective, `|T| = 2j+2`. If there are `s, s' ∈ T` of **opposite
> parity** with `v(e_j(T∖{s,s'})) < v(e_{j−1}(T∖{s,s'}))`, then `e_{j+1}(T) ≠ 0`.

*Proof.* The strict inequality forces `v(e_j(T∖{s})) = v(e_j(T∖{s,s'}))` by the ultrametric on
(PEEL). **(CPG)** applied to the even‑size set `T∖{s,s'}` gives `v(e_j(T∖{s,s'})) ≡ σ(T∖{s,s'})
(mod 2)`. If `e_{j+1}(T) = 0`, (POBS) forces `v(e_j(T∖{s})) ≡ σ(T) (mod 2)`. The two parities differ
by `s + s'`, which is odd. ∎

Measured firing rate: **57.1 %** of fold‑injective 6‑sets at `n = 16`; **0 %** at `|T| = 4` (there
`T∖{s,s'}` has size 2 and its middle valuation is never the strict minimum).

---

## 7a. The equivalence at `h = 32`, and why fold-injectivity is the whole content `[T]`

The §5.2 equivalence could easily have been a small-conductor artifact. It is not.

**(a) `n = 64`, exhaustive.** Scratch run `stress64.py` → `s64.log`. Both sides are
translation-equivariant, so `0 ∈ T'` is WLOG.

| `|T'|` | fold-injective sets with `0` | root-of-unity | reflective | (RSC) | (SCC) |
|---|---|---|---|---|---|
| 3 | 1 860 (exhaustive) | 90 | 90 | holds | holds |
| 5 | 503 440 (exhaustive) | 2 100 | 2 100 | holds | holds |
| 7 | 400 000 (random) | 225 | 225 | holds | holds |

The reflective counts also match the §5.2 closed form again: `2h·C((h−2)/2,j)·2^j` times the
fraction `|T'|/2h` of translates containing 0 gives `1920·3/64 = 90` and `26880·5/64 = 2100`.

> `[X]` The first run of this test reported "reflective but NOT self-conjugate" for `(0,1,2)` —
> which §5.1 *proves* impossible. The cause was a sign error in a bitmask rotation prefilter
> (`supp(x)+e` tested against `supp(conj x)` where `supp(x)−e` was meant). The proof caught the
> bug, not the other way round. Fixed; the table above is the corrected run.

**(b) Fold-injectivity is exactly what makes the equivalence true.** Harness G9(b) scans **all**
odd-size subsets of `ℤ/n`, fold-injective or not:

| `n` | `|T'|` | subsets | self-conjugate | reflective | self-conj. not reflective |
|---|---|---|---|---|---|
| 8 | 3 | 56 | 40 | 24 | 16, **all non-fold-injective** |
| 8 | 5 | 56 | 48 | 16 | 32, all non-fold-injective |
| 16 | 3 | 560 | 208 | 112 | 96, all non-fold-injective |
| 16 | 5 | 4 368 | 1 824 | 320 | 1 504, all non-fold-injective |
| 16 | 7 | 11 440 | 2 448 | 560 | 1 888, all non-fold-injective |

Without fold-injectivity the implication fails massively — 1 824 self-conjugate against 320
reflective at `n = 16, |T'| = 5`. The converse never fails, as §5.1 (which uses no
fold-injectivity) requires. **So (RSC) is a statement in which fold-injectivity does all the
work** — which is exactly the shape (K1) has to have.

---

## 7b. A failed reduction, recorded `[X]`

I attempted to reduce (SCC) to a valuation-free counting statement on `ℤ/h` by applying Lam–Leung
to `conj(e_j) − ζ^{−m}e_j = 0`. **The derivation was wrong and is retracted.**

The relation module of the `2h`-th roots of unity over `ℤ` is spanned by `ζ^c + ζ^{c+h}`, so a
vanishing integer combination `Σ a_c ζ^c = 0` obeys **`a_c = a_{c+h}`**, not `a_c + a_{c+h} = 0`.
With the correct form, the "shadow" is the **signed** difference `D_y = N_y − N_{y+h}` — which is
just the coefficient vector of `e_j` in the ℤ-basis `1, ζ, …, ζ^{h−1}`. That is the hypothesis
restated, not a weakening; there is no free descent here.

The version I derived from the wrong form — that the *sum* `M_y = N_y + N_{y+h}` is symmetric about
`m/2`, hence `σ(B) − m ∈ B` for `B = T' mod h` — is **false as a combinatorial statement**:
`B = {0,1,2,4,6} ⊂ ℤ/8` has pair-sum multiset symmetric under `y ↦ −y` yet `σ(B) − 0 = 13 ≡ 5 ∉ B`
(scratch run `shadow2.py`; the same counterexample dilates to `{0,2,4,8,12}` at `h=16`,
`{0,4,8,16,24}` at `h=32`, `{0,8,16,32,48}` at `h=64`).

What Lam–Leung **does** give, correctly and usefully:

> **(EQD)** `[P]` `e_J(T) = 0` ⟺ the `J`-subset sums of `T` are **equidistributed between every
> antipodal pair** of residues mod `2h`: `#{S : σ(S) ≡ y} = #{S : σ(S) ≡ y+h}` for all `y`.

(In particular `C(t,J)` must be even — that is the free gate of §1, recovered.)

---

## 8. What this changes about where to look

1. **The 2‑adic dead end is now explained, not just observed.** §3 proves the two central records
   agree at the ramified prime and at every archimedean place. Every tool that has been tried —
   Newton polygons, Stickelberger, Ax–Katz/McEliece, Adolphson–Sperber, the Coleman/Iwasawa tower,
   the §89 digit law — measures exactly those invariants. They *cannot* separate `e_j` from
   `e_{j+1}`. This retro‑explains route C, the Euler decomposition, and the bipartition route at
   once, and it says the separating information is at the **odd primes** or in the **ideal class**.

2. **(K1)-central is now a symmetry statement.** (RSC)/(SCC) contain no valuation. They ask whether
   an arithmetic symmetry of one record forces a combinatorial symmetry of the set. That is a
   different kind of question from anything tried so far, and it is the kind that rigidity arguments
   answer.

3. **The odd sizes are nearly free.** 100 % at `n ≤ 16`, 94.1 % at `n = 32`. If the residual 5.9 %
   at `n = 32, |T| = 5` has a pattern, the odd half may close outright.

5. **(RSC) is a rigidity statement, and it is the right kind.** Reflectivity of `T'` is equivalent
   to `conj(e_i(T')) = ζ^{−2μi}e_i(T')` for **every** `i` (§5.1); the hypothesis gives it for the
   single central `i = j`. So (RSC) says a one-layer arithmetic symmetry propagates to all layers —
   **and §7a(b) shows it is fold-injectivity that makes it propagate.** Any proof must therefore
   use fold-injectivity somewhere other than through a valuation, since §3 has shown valuations
   cannot see the difference at all.

4. **The Tao route stays closed.** `notes/UP_LOCUS_REFUTED_20260915.md` — the additive uncertainty
   principle is *not* restored on the fold‑injective locus; the half‑combs violate it. Nothing here
   reopens it.

### What is owed and is not claimed

- (RSC) and (SCC) are `[C]`, verified exhaustively at `n ≤ 64` for `|T'| ≤ 5` and sampled at `|T'| = 7`.
- §2's census is `[M]` and has already been wrong once (see the `[X]` in §2).
- **(K1) alone does not prove prize safety.** `THE_OCTAVE_CHAIN.md` Finding 1 (`:1566`) records that
  the safety half additionally needs S1c, S1e, **S2 (general lines — unowned)**, S3, S4. The
  "exactly two open inputs" framing in `notes/HOW_TO_PROVE_SAFETY_20260914.md:47-58` is my own and
  is an overstatement; it stands corrected here.

---

## Fence

Everything in §1, §3, §4, §5.1, §7 is proved and uses only: (PEEL) (a polynomial identity), (DUAL)
and (CP) (both `[P]`, `ns1003dz`/`ns1003ea`), the fact that 2 is the unique prime of `ℚ(ζ_{2^{k+1}})`
above 2 and is totally ramified and conjugation‑fixed, Kronecker's theorem, and
`μ(ℚ(ζ_{2^{k+1}})) = μ_{2^{k+1}}`. §2, §5.2, §6 are computations at `n ≤ 32` and are labelled
`[M]`/`[T]`/`[C]` accordingly. No claim here rests on a measurement presented as a theorem.

**The prize is not proved.**
