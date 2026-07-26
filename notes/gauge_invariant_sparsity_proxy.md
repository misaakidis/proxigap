# A gauge-invariant proxy for sparsity: the shortest-generator spread

*2026-07-26. Answers the constructive question left by `gauge_and_algebraic_group_framing.md` §2 —
find a function of the **ideal alone** that detects representability by a sparse vector. There is
one, it is measurable, and it is a studied computational problem in exactly our field.
Tags: `[DERIV]` this note · `[MEASURED]` this session · `[RECALLED]` from literature, **not
re-verified at source**.*

---

## 1. The proxy

For a principal ideal `𝔞 ⊂ 𝒪 = ℤ[ζ_n]` with `d = φ(n)` embeddings, define

```text
P(𝔞)  :=  min over generators g of 𝔞  of  ( max_σ log|σg| − min_σ log|σg| )
```

— the **minimal log-spread over the gauge orbit** `α·𝒪^×`.

- **Gauge-invariant by construction.** It depends only on `𝔞`, not on the chosen generator; unit
  multiplication and `π`-powers are quotiented out by the `min`.
- **Necessary for sparsity.** If `𝔞 = (α)` with `α ∈ S`, then every `|σα| ≤ Σ|f_e| = 6` while
  `∏|σα| = N(𝔞)`, so `α` is nearly *balanced* and `P(𝔞)` is small.

So `P(𝔞) ≤ c` is a **gauge-invariant necessary condition** for `𝔞` to admit a sparse generator,
and therefore

```text
T  ≤  #{ ideals 𝔭₂^a·𝔭 in the Galois orbit with P(𝔞) ≤ c } .
```

---

## 2. It discriminates — measured

Sparse generators are nearly balanced:

| `n` | `p` | `\|N\|` | balanced `N^{1/d}` | `max\|σα\|` | ratio | **log-spread** |
|---|---|---|---|---|---|---|
| 16 | 337 | 10 784 | 3.19 | 4.33 | 1.36 | **0.64** |
| 32 | 1217 | 4 868 | 1.70 | 3.13 | 1.84 | **1.13** |
| 64 | 7937 | 1.04×10⁹ | 1.91 | 4.49 | 2.35 | **2.17** |

And within **the same gauge orbit**, every non-torsion cyclotomic-unit multiple is markedly worse:

| `n` | sparse `α` | `u_c·α`, `c` odd: median | min | max |
|---|---|---|---|---|
| 32 | **1.13** | 3.76 | 1.13 | 4.11 |
| 64 | **2.17** | 4.57 | 2.17 | 5.66 |

(The `min` equals the sparse value because `u_{n−1} = −ζ^{−1}` is torsion and preserves all
`|σ|`.) So the sparse point is the minimally-spread generator, by a factor `e^{2.6} ≈ 13×` at
`n=32` and `e^{2.4} ≈ 11×` at `n=64`. `[MEASURED]`

> **The gauge orbit has a distinguished point, and sparsity sits on it.** That is what makes a
> gauge-invariant proxy possible at all.

---

## 3. Why this is the right object: it is the Shortest Generator Problem

`P(𝔞) = O(1)` says `𝔞` has an **unusually short generator** — a well-studied problem. `[RECALLED]`

- **Cramer–Ducas–Peikert–Regev** (Eurocrypt 2016), *Recovering short generators of principal ideals
  in cyclotomic rings*: in **prime-power cyclotomic fields**, an unusually short generator can be
  recovered by **rounding in the log-cyclotomic-unit lattice**. Our field is `ℚ(ζ_{2^v})` — exactly
  that setting.
- **Weber**: `h⁺(ℚ(ζ_{2^v})) = 1` is known across our whole computational range (`n ≤ 256`), so the
  cyclotomic units *are* the full unit group there and the rounding basis is explicit.
- **Cramer–Ducas–Wesolowski**: the log-unit lattice's covering radius grows with the field degree,
  so a *typical* principal ideal's best generator is far from balanced. Requiring `P = O(1)` is
  therefore restrictive at a rate growing with `n` — which is the quantitative source of the
  rarity we keep measuring.

**These three are recalled, not verified at source this session.** Anyone building on them should
fetch CDPR and CDW before relying on the exponents.

---

## 4. What this buys, and what it does not

**Buys** *(as claimed before the §4b measurement; the discrimination claim did not survive)*.
`P` is (i) gauge-invariant, (ii) necessary for sparsity, (iii) **decidable** in our field
by CDPR rounding — so `T` becomes computable *without enumerating `S`*. Every method that worked
this session was explicit gauge-fixing (canonical representatives, direct orbit counts); this is
the first handle that does not require it.

**Does not buy.** `P` is **necessary, not sufficient**: a balanced generator need not be a `±1`
difference of two 3-multisets. So it gives an **upper bound** on `T`, which is the direction
needed — but the bound's quality depends on how many balanced-generator ideals fail to be sparse,
and that is unmeasured.

**Also unmeasured:** `P` for ideals *without* a sparse generator, at the same norm. The contrast in
§2 is within one orbit; the count in §1 needs the contrast *across* orbits. That is the next
measurement, and it is the one that decides whether the bound is tight or vacuous.

---

## 4b. `[RESULT 2026-07-26 — the across-orbit contrast says VACUOUS at n=16]`

Ran exactly the measurement §4 said would decide it (`experiments/c1_sgp_contrast.py`): for every
window prime at `n=16`, build `𝔮 = ker(𝒪 → F_q, ζ ↦ ω)` as a lattice, LLL-reduce, take a generator
of norm `2^a·q`, and minimise the log-spread over cyclotomic-unit multiples (`h = 1` at `n=16`, so
these are all the units).

| | `P` values |
|---|---|
| **HOT** (`257`, `337`) | `0.949`, `0.637` |
| **NON-HOT** (13 primes) | min `0.318`, median `0.641`, max `1.008` |

> **`P` does not separate them.** The hot values sit in the middle of the non-hot distribution, and
> **6 of 13 non-hot ideals are *more* balanced than the best hot one.** At `n=16` the proxy is
> vacuous.

**Why, and what it does not rule out.** At `n=16` the degree is `φ(16)=8` and the unit lattice has
rank `3`; its covering radius is tiny, so *every* ideal of that norm has a well-balanced generator
(all `P < 1.01`) and "`P ≤ c`" selects nothing. CDW's covering radius grows with degree, so the
proxy could still discriminate at larger `n` — but **there is now no evidence that it does**, and
at larger `n` computing `P` needs genuine SGP solving rather than an 8-dimensional LLL.

`n=32` (degree 16, unit rank 7) is running. If it also fails to separate, the proxy should be
abandoned rather than scaled.

---

## 5. Next

1. Compute `P(𝔞)` by CDPR rounding for the hot ideals and for random principal ideals of the same
   norm `2^a·p`; the ratio of the two distributions is the discrimination.
2. If it discriminates, count `#{P ≤ c}` over the Galois orbit — that bounds `T` gauge-invariantly.
3. Verify CDPR/CDW at source before quoting exponents.
