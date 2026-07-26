# Keying the fold: measured, and it makes things **worse** — but it shows `{1,2}` is not optimal

*2026-07-26. Tests `GAP_LEDGER.md` G1′ (the worst-case-over-keys gap) directly. The cryptographic
move is "randomise the key, replace worst-case by average-case" — and we already know the average.
This measures whether a key exists that makes the average cheap. **It does not: keying costs a
factor 20–116.** But the same census shows the deployed window is *not* extremal, with a `16×`
improvement available and one window at exactly zero.
Script: `experiments/keyed_frequency_pairs.py`.*

---

## 1. What "keyed syndrome" means, exactly

Keying the exponent pair gives `Σ_{a,b}(A) = (Σx^a, Σx^b)`, and a collision is

```text
d̂(a) = d̂(b) = 0 ,        d = 1_A − 1_B ∈ {0,±1}^n ,  wt(d) ≤ 6 ,
```
i.e. **the DFT of the weight-6 difference vanishes at two prescribed frequencies.** The deployed
object is the pair `{1,2}`. So "is the window exceptional?" is directly measurable.

**Two keyings are measure-preserving and therefore useless as keys** `[THM]`:
- **coset shift** `μ_n → gμ_n`: scales out of both constraints;
- **Galois twist of *both* exponents** `(a,b) → (ka,kb)`, `k` a unit: `σ_k : x↦x^k` is a bijection of
  `μ_n³` carrying `Σ_{ka,kb}`-collisions to `Σ_{a,b}`-collisions, so **`Exc` is invariant**.
  `[VERIFIED]` the full Galois orbit of `(1,2)` is constant: all 8 members give `576` at `(16,337)`,
  all 16 give `4608` at `(32,1217)`. This *explains* the corpus's measured "trivial multiplier
  group".

So the genuine key family is one-dimensional: normalise `a = 1`, key on `b`.

---

## 2. Keying costs a factor 20–116 `[MEASURED]`

Full census over all `b`, split by whether `x ↦ x^b` is a bijection:

| `(n,p)` | `Exc(1,2)` | `b` a **unit** (min / med / max) | `b` **non-unit** (min / med / max) | mean(all)/`Exc(1,2)` |
|---|---|---|---|---|
| (16, 337) | 576 | 28 224 / 28 224 / 28 224 | 576 / 576 / 18 432 | **28.4** |
| (16, 257) | 144 | 28 224 / 28 224 / 28 224 | 144 / 144 / 21 456 | **116.5** |
| (32, 1217) | 4 608 | 259 200 / 259 200 / 264 960 | 2 304 / 4 608 / 696 960 | **37.2** |
| (32, 2113) | 2 304 | 259 200 / 259 200 / 263 040 | **0** / 2 304 / 511 872 | **73.5** |
| (64, 7937) | 73 728 | 2 214 144 / 2 214 144 / 3 842 304 | 4 608 / 140 544 / 9 785 472 | **20.0** |

> ### Verdict on the keying idea `[MEASURED — G1′ is not merely unproven, it is inverted]`
> **Averaging over keys is a *more expensive* target, not a cheaper one.** The mean over keys exceeds
> the deployed value by `20–116×`, and the worst key by `10³–10⁴×`. The standard cryptographic move
> — randomise the key so the average suffices — **is unavailable here, because the deployed key is
> already near the bottom of the distribution.**

---

## 3. Why: consecutiveness *is* Newton `[DERIV, and it explains the flatness]`

`(p₁,p₂)` determines `(e₁,e₂)` exactly — for a 3-multiset that is 2 of the 3 elementary symmetrics,
leaving only `e₃` free: **the tightest possible two-constraint window.**

Any **unit** `b ≠ 1` breaks that. E.g. `b = 3`: `p₁ = e₁` and `p₃ = e₁³ − 3e₁e₂ + 3e₃`, so the pair
fixes `e₁` and *one linear relation* between `e₂, e₃` — the fibre gains a dimension.

That predicts, and the census confirms, a **remarkable flatness across unit keys**: every unit `b`
gives essentially the *same* large value (`28 224` at `n=16`; `≈259 200` at `n=32`; `≈2 214 144` at
`n=64`), because they all have the same fibre dimension and differ only in arithmetic detail.

> **The deployed window is not an arbitrary convention. It is the unique Newton-consecutive pair,
> and consecutiveness is worth two to three orders of magnitude.** Worth stating in the paper: it
> answers "why `w = {1,…,w}` and not some other defining set" with a measurement rather than a
> convention.

---

## 4. But `{1,2}` is **not** the minimum — and that is actionable `[MEASURED, unexplained]`

Rank of `Exc(1,2)` among all keys: `0/14, 0/14, 4/30, 4/30, 14/62`. Best decile, never the minimum
past `n = 16`. The keys that beat it are the **twisted folds** `b = 2u`, `u` a unit:

| `(n,p)` | `Exc(1,2)` | best `b = 2u` | gain |
|---|---|---|---|
| (32, 1217) | 4 608 | `b ∈ {6,10,22,26}` → 2 304 | `2×` |
| (32, 2113) | 2 304 | `b ∈ {6,10,22,26}` → **0** | **exact** |
| (64, 7937) | 73 728 | `b ∈ {6,14,22,42,46}` → 4 608 | **16×** |

These are **not** Galois-equivalent to `(1,2)`: `(1,2u) ∼ (u^{-1},2)`, i.e. the *linear* constraint is
twisted while the quadratic one is not. They have the same coarseness as `b=2` (`gcd(b,n)=2`, so
`x↦x^b` is 2-to-1 in both cases), so the comparison is fair.

> **Twisting only the linear constraint by a Galois automorphism strictly reduces collisions —
> `16×` at `n=64`, and to exactly zero at `p = 2113`.** This is measured, unexplained, and has a
> protocol consequence: `x ↦ x^{2u}` is the fold composed with an automorphism of `μ_n`, so the
> algebraic structure FRI needs survives.

`[PATTERN — fenced, small sample]` At `n = 32`, writing `b = 2u`: the good `u ∈ {3,5,11,13}` and the
bad `u ∈ {1,7,9,15}` split exactly as `u ≢ ±1` vs `u ≡ ±1 (mod 8)`. **Four values, one `n`, one
prime — this corpus has retracted four patterns of exactly this shape (`BRAINSTORM` §0.1). Not a
claim; a candidate to test at `n = 64, 128`.**

---

## 5. Status and what this changes

| item | tag |
|---|---|
| keyed syndrome `⟺` `d̂(a) = d̂(b) = 0` for the weight-6 difference | **[DERIV]** |
| coset shift and *simultaneous* Galois twist are **measure-preserving** | **[THM, VERIFIED]** — explains the "trivial multiplier group" |
| **averaging over keys costs `20–116×`; G1′ is inverted, not merely open** | **[MEASURED]** |
| all **unit** keys give essentially one large value — the Newton fibre-dimension jump | **[DERIV + MEASURED]** |
| `{1,2}` is the unique Newton-consecutive window, worth 2–3 orders of magnitude | **[DERIV + MEASURED]** |
| **`{1,2}` is not the minimum: twisted folds `b = 2u` beat it `16×`, and hit `0` at `p=2113`** | **[MEASURED, unexplained]** |
| `u ≡ ±1 (mod 8)` dichotomy | **[CANDIDATE — fenced, 4 points]** |

**What it changes.**
1. **`GAP_LEDGER.md` G1′ upgrades from "gap" to "measured obstruction".** Randomising the key is not
   merely unproven here — it is the wrong direction by two orders of magnitude. Remove
   "randomise the key" from the list of things to try.
2. **A new question, cheap and unexplained:** *why does twisting the linear constraint help?* If the
   `16×` persists at `n = 128, 256`, it is a free constant-factor improvement to the deployed
   syndrome, obtained by composing the fold with an automorphism — and the automorphism costs
   nothing (it is a relabelling of the evaluation domain).
3. **A paper-ready answer to "why this defining set?"** — the consecutive window is extremal for a
   stated reason (Newton), not a convention.

---

## 6. `[M8 RUN at n = 128]` The gain persists and strengthens — and I have to correct §4

`experiments/twisted_fold_scaling.py`, numpy over ordered triples, all 32 like-for-like keys
(`gcd(b,n) = 2`, exactly the same 2-to-1 coarseness as `b = 2`), first 8 hot primes:

| `p` | `Exc(1,2)` | `min_b Exc(1,b)` | gain |
|---|---|---|---|
| 17921 | 27 648 | 18 432 | 1.5 |
| **18433** | 18 432 | **0** | **∞** |
| **19073** | 18 432 | **0** | **∞** |
| 19457 | 18 432 | 9 216 | 2.0 |
| 19841 | 9 216 | 9 216 | 1.0 (`u=1` already optimal) |
| 20353 | 18 432 | 9 216 | 2.0 |
| **21377** | 9 216 | **0** | **∞** |
| **22273** | 9 216 | **0** | **∞** |

> **Half the hot primes admit a twist with `Exc` exactly zero** — a defining set with *no*
> collisions at all at `(w,m) = (2,3)`. The gain is real and strengthens with `n`.

### 6a. `[CORRECTION to §4 — my claim was wrong]`

I wrote that `b = 2u` is "the fold composed with an automorphism of `μ_n`, so the algebraic
structure FRI needs survives — the automorphism is a relabelling of the evaluation domain and costs
nothing." **That is false.** A Galois relabelling of the domain moves **both** indices,
`(1,2) → (u,2u)`, and §1 measured those to be *equivalent* (`Exc` is constant on Galois orbits).
The key `(1,2u)` twists **only the second index**, so it is a genuinely different, **non-consecutive
defining set** `{1, 2u}` — not a relabelling, and **not a Reed–Solomon code.**

### 6b. What survives: the twisted code is still MDS `[THM, VERIFIED]`

```text
det [ x  x^{2u} ; y  y^{2u} ]  =  xy( y^{2u−1} − x^{2u−1} ) ,
```
and `2u−1` is **odd**, so `gcd(2u−1, 2^k) = 1`, `z ↦ z^{2u−1}` is injective on `μ_n`, and the
determinant is nonzero for `x ≠ y`. **The twisted code is `[n, n−2, 3]` MDS for every `u`.**
`[VERIFIED]` `0` singular column pairs over **all** twists at `(16,337), (32,1217), (64,7937)`.

### 6c. The gate, sharpened `[OPEN — this now blocks any deployment claim]`

1. **The good twist is prime-dependent.** Different `u` minimises at different `p`
   (`u ∈ {11,17,21,37,41,49}` at `p=17921`; `{11,13,45,55}` at `p=18433`; …). So it is a
   **design-time choice per field**, not a universal constant-factor win. Usable — the field is
   fixed at design time — but it must not be stated as a free improvement.
2. **Non-consecutive defining sets are not RS.** The FRI fold identity needs `f'(x²)` to stay
   low-degree, which uses the *interval* structure of the defining set. MDS survives (§6b);
   **FFT-friendliness and the fold identity almost certainly do not.** Until that is checked
   end-to-end this is an observation about the **arithmetic object**, not about FRI.

**Queued.** (K2) the `u ≡ ±1 (mod 8)` dichotomy at two more `n`. **(K3, now the gate)** does any
form of the fold identity survive a non-consecutive MDS cyclic defining set? (K4) is the
prime-dependence of the optimal `u` predictable, or another counting-generic null?

---

## 7. `[RUN]` Half the "hot primes" are artifacts of the `{1,2}` window — and this is **not** a new FRI

### 7a. The monotonicity that makes the twist legitimate — *at deployed `w`, not at `w=2`*

A **coarser** syndrome upper-bounds a finer one: `T ⊆ T' ⟹ Exc_{T'} ≤ Exc_T`. The deployed RS code
has `w = (1−ρ)n` parity checks, and the reduction **truncates to two**. So *any* 2-subset
`{a,b} ⊆ {1,…,w}` gives a valid bound, and one may take

```text
Exc_full  ≤  min over 2-subsets T of  Exc_T .
```
At `ρ = 1/4`, `w = 0.75n`, so `{1,2u}` qualifies for every `u ≤ 0.375n`.

> `[FENCE — this does not apply at `w = 2` in isolation]` The `w=2` code has *only* the two checks
> `{1,2}`; using `{1,6}` there is a **different code**, not a sub-syndrome. The reading above is
> valid only because `w=2` is a **truncation of the deployed syndrome**, and the claim is
> "truncate to a better pair". **Whether the reduction is free to choose the pair is exactly the
> untraced gate (K3′).**

### 7b. Measured: `min over twists`, all hot primes `[MEASURED]`

| `n` | hot through `{1,2}` | **certify `Exc = 0`** via some twist | worst `Exc(1,2)/n³` | worst `min_T/n³` | gain |
|---|---|---|---|---|---|
| 32 | 9 | 1 (11 %) | 0.1406 | 0.0703 | `2.0×` |
| 64 | 17 | **9 (53 %)** | 0.2812 | **0.0264** | **`10.7×`** |

At `n = 64`, nine of seventeen "hot" primes — `4481, 4673, 4801, 6337, 6977, 7873, 8641, 12289,
14401` — have a 2-subset certifying **zero** excess. **They were never hot; the `{1,2}` window was.**

### 7c. `p = 7937` survives, and that is the useful part

| `p` | `Exc(1,2)` | `min_T` |
|---|---|---|
| **7937** (the corpus's exceptional prime) | 73 728 | **4 608** — `16×` down, **not zero** |
| 15809 | 16 128 | 6 912 |
| 14657 | 11 520 | 2 304 |

> **The twist is a *discriminator*.** It separates window artifacts from genuine exceptionality, and
> `p = 7937` is the one that survives it — corroborating the clustering-ratio verdict by an
> independent route. **Recommend: re-run the exceptional-prime census under `min_T`, not `Exc(1,2)`.**
> Half the corpus's hot-prime list is probably window artifact.

### 7d. So: is this a new FRI? **No.**

| could we change… | verdict |
|---|---|
| the **fold map** `x ↦ x²` | **No** — it is the unique 2-to-1 homomorphism `μ_n → μ_{n/2}`; every higher radix overshoots *more* (`GAP_LEDGER` G10, `t ↦ dt`) |
| the **code's exponent set** | **No** — doubly constrained: Newton-consecutive for syndrome tightness, dyadic-block-aligned for fold rate (`fold_stability_exponent_sets.md`). RS's interval is the canonical set meeting both |
| the **syndrome pair the analysis truncates to** | **Possibly — and this is not a protocol change at all.** Same FRI, same bytes on the wire, better accounting. |

> **The honest claim is: a free strengthening of the *bound*, not a new protocol** — worth `10.7×`
> in the constant at `n = 64` and certifying zero at 53 % of nominally hot primes, **conditional on
> the untraced gate K3′.** No FRI change is being proposed, and none is available.

---

## 8. `[K3′ TRACED — RESOLVED]` The pair is free for the *number* and forbidden for the *structure*

Traced where the window `{1,…,w}` enters. Two answers, and they point opposite ways.

### 8a. Free, for the numerical bound `[CONFIRMED]`

For RS`_{<k}` on `μ_n`, `c ∈ C ⟺ Σ_a c_a x_a^j = 0` for `j = 1,…,n−k` — the parity checks **are** a
consecutive run, and `w = n−k`. So `{1,2u} ⊆ {1,…,w}` whenever `2u ≤ n−k`, and the monotonicity of
§7a applies verbatim: **any 2-subset gives a valid upper bound, and `min_T Exc_T` is legitimate.**
The `10.7×` gain and the 53 % zero-certification stand as *numbers*.

### 8b. Forbidden, for the structure — **two named mechanisms break** `[TRACED]`

> **(i) THE_MECHANISM's Newton step.** `THE_MECHANISM.md:9–17`: *"Fixing the syndrome fixes the
> first `w` power sums, hence (Newton, `p > w`) the top `w` elementary symmetric functions — the top
> `w` coefficients of the locator `σ_M`. So: **a fibre is the set of monic degree-`m` polynomials
> with prescribed top `w` coefficients that split completely over `μ_n`** … an affine subspace of
> dimension `m − w` meeting the totally-split locus."*
>
> **Newton needs the power sums consecutive.** From `p₁` and `p_{2u}` you do *not* get `e₁, e₂`. So
> with a twisted window the fibre is **not** an affine subspace in locator-coefficient space, and
> the entire **forced/accident (condensate/gas) decomposition built on that picture evaporates.**

> **(ii) The fold descent.** `heights_and_the_window.md:382–388` `[VERIFIED, 19 200 checks, 0
> failures]`: the rung-`r` collision `{S_j(f) ≡ 0, j = 1..w_r}` is equivalent to
> `{S_{j'}(f̄) ≡ 0, j' = 1..⌊w_r/2⌋}` — **a consecutive window descends to a consecutive window.**
>
> A twisted window does not. Odd `j` vanish by symmetry, so `{1, 2u}` descends to `{u}` — a single
> non-consecutive index, not a window. **The descent, and with it Formula 11 and the whole tower,
> breaks at the first rung.** This is the same phenomenon as the fold-stability theorem
> (`fold_stability_exponent_sets.md`), now on the syndrome side rather than the code side.

### 8c. Verdict `[K3′ CLOSED]`

> **The twist buys a better number and loses the theory.** The corpus's route to Conj:SA is
> *structural* — the split-locus picture and the fold descent — and both require consecutiveness.
> So the twist **cannot feed the proof**; it can only feed the empirics.

**What survives, and it is worth having:**

1. **Measurement hygiene.** Re-run the exceptional-prime census under `min_T`, not `Exc(1,2)`.
   ~Half the corpus's hot-prime list is window artifact (53 % at `n = 64`), and that list has been
   feeding pattern-hunting that has been retracted four times.
2. **A discriminator.** `p = 7937` survives the twist (`16×` down, not zero) while nine others go to
   zero — an independent corroboration of the clustering-ratio verdict.
3. **RS is now *triply* forced**, each leg measured or traced:

| requirement | needs | source |
|---|---|---|
| syndrome tightness | Newton-**consecutive** | §3, worth 2–3 orders of magnitude |
| fold rate preserved | dyadic **block-aligned** | `fold_stability_exponent_sets.md` |
| descent to the next rung | **consecutive** window ↦ consecutive window | `heights_and_the_window.md` (3) |

**No protocol change is proposed, and the analysis change is confined to empirics.** K3′ is closed.
