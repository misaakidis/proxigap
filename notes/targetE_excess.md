# Target E: the excess — mean, distribution, and a problem for B2_assemble

> ## ⚠ §4's challenge to B2_assemble is WITHDRAWN for the prize regime
>
> `prize_quantifiers_over_p_s.md` reads the prize statement directly and finds:
> `s = |L|` is **universally quantified** (so the "choose a good `s`" escape in
> §4 is closed) **but is restricted to powers of two** (Def. 2.12). §4's
> non-decaying `max/s³` was driven by `s ∉ 2^ℕ`. Restricted to `s = 2^v`,
> `max_p excess ≍ 4.5 s² = Θ(s²) = o(s³)` across `s = 16…256` — **Target E
> holds and B2_assemble is fine in the prize's parameter set.**
>
> §4 stands **only** as a statement about general `s`, where the worst-case
> behaviour remains unexplained.

*2026-07-19. Attacks Target E from `route1a_char0_theorem.md`: for `p ≈ s²`,
`s | p−1`, is `excess(p,s) := R_3(𝔽_p) − R_3(ℂ)(s) = o(s³)`? With (a) closed in
closed form, `excess` is now directly computable from an `s³` collision count.*

**Outcome: Target E is true on average and appears false in the worst case. That
is a problem for B2_assemble as currently stated, not for Target E as a target.**

---

## 1. Why the excess exists at all

`route1a_char0_theorem.md` proves that over `ℂ` the only non-diagonal solutions
are cube-root triples, and the proof turns on

    conj(e_1) = e_2/e_3,   conj(e_2) = e_1/e_3        (because |aᵢ| = 1).

These identities are **algebraic and do hold mod `p`** in the form
`e_1(A*) = e_2(A)/e_3(A)` where `A* = {1/a : a ∈ A}`. What is lost mod `p` is only
that **inversion on `μ_s` is induced by a field automorphism** — over `ℂ` it is
complex conjugation, over `𝔽_p` it is not. So:

> **The excess is exactly the set of solutions exploiting the absence of a
> conjugation on `𝔽_p`.** That is a precise statement of what has to be counted.

## 2. Mean: the excess *is* the annealed term `N_3` [new identification]

The birthday count: `s^6` ordered pairs, two conditions mod `p`, gives
`≈ s^6/p²` — which is **exactly the corpus's annealed term `N_3 = s^6/p²`**.
Measured mean over primes in the prize window `p ∈ [0.5s², 2s²]`
(`experiments/targetE_growth.py`):

| `s` | 16 | 20 | 24 | 28 | 32 | 36 | 40 | 44 | 48 | 52 | 56 | 60 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mean `excess/N_3` | 0.46 | 0.69 | 0.47 | 1.22 | 0.97 | 1.33 | 1.23 | 2.67 | 0.55 | 1.71 | 1.03 | 1.17 |

> **`E_p[excess] ≍ N_3`.** This explains, rather than merely restates, why the
> corpus writes `R_3 ≈ D_3 + N_3`: the annealed term is precisely the expected
> number of accidental mod-`p` collisions. **I have not seen this identification
> stated in the corpus** — `N_3` appears in `target_B4_vinogradov_w2.md` as a
> definition, not as a derived quantity.

Since `N_3 ≈ s²` at the prize point, **on average `excess = Θ(s²) = o(s³)` and
Target E holds comfortably.**

## 3. Distribution: extremely skewed

| `s` | 24 | 32 | 36 | 44 | 52 | 64 |
|---|---|---|---|---|---|---|
| fraction of primes with `excess = 0` | 0.77 | 0.62 | 0.68 | 0.22 | 0.39 | 0.27 |
| `max(excess)/mean(excess)` | ~5 | ~4 | ~12 | ~6 | ~8 | ~17 |

Most primes in the window have **excess exactly zero**; a few carry all of it.

**Rotation structure.** The collision set is invariant under `(A,B) ↦ (λA, λB)`
for `λ ∈ μ_s`, so collisions come in orbits of size `s` and `excess` is (almost
always) a multiple of `≈ 72s` — e.g. `1728 = 72·24` at `s=24`,
`4608 = 72·64` at `s=32`, `73728 = 72·1024` at `s=64`. Hence
`excess = Θ(s³) ⟺ ≈ s²` collision orbits, and `Θ(s²) ⟺ ≈ s` orbits.

## 4. Worst case: `max_p excess = Θ(s³)` — no decay

`experiments/targetE_growth.py`, max over the prize window:

| `s` | 16 | 20 | 24 | 28 | 32 | 36 | 40 | 44 | 48 | 52 | 56 | 60 | 64 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `max(excess)/s³` | .141 | .180 | .125 | .138 | .141 | **.370** | .158 | **.358** | .063 | .283 | .069 | .133 | .281 |

> **No decay across `s = 16 … 64`.** `max(excess)/s³` fluctuates in
> `[0.06, 0.37]` with no downward trend, while `mean(excess)/s³ → 0`.

Since `D_3 = 6s³`, at the worst primes `excess/D_3 ∈ [0.01, 0.06]` — i.e. `η` of
1–6%, matching and explaining the non-decaying `η ∈ [0.002, 0.034]` measured on
the diagonal in `route1_character_attack.md` §4.

### What this means for B2_assemble

> **B2_assemble in the form "`R_3 = (1+o(1))(D_3+N_3)` uniformly for
> `d ≤ p^{1/2+ε}`" is not supported by these measurements.** There appear to be
> primes near `s²` where `R_3` exceeds `D_3+N_3` by a constant factor `1 + c`,
> `c ≈ 0.01–0.06`, with no sign of `c → 0`.

This does **not** refute the prize — it says the statement needs one of:

1. **an exceptional-set formulation** — "for all but a sparse set of `p`", which
   the data supports strongly (22–77% of primes have excess *exactly* 0);
2. **an `O(1)` constant** instead of `1+o(1)` — `R_3 ≍ D_3 + N_3`, which the data
   supports (`max(excess)/D_3 ≤ 0.06`); or
3. **a bad-prime characterisation** permitting the bad `p` to be excluded — see §5,
   where I looked and **did not find one**.

**Which of these is acceptable depends on the prize's quantifier structure over
`(p, s)` — specifically whether `s` may be chosen given `p`.** If `s` is choosable
among divisors of `p−1` near `√p`, the skew in §3 is good news and the bad pairs
are avoidable. I have not resolved this and it should be checked against the
prize statement before any of the three routes is adopted.

## 5. No arithmetic pattern in the bad primes [negative result]

Examined the top-4 excess primes for `s = 24, 32, 36, 44, 52, 64`
(`experiments/targetE_structure.py` lineage). Tested against `d = (p−1)/s` and
its factorisation, `p/s²`, and the factorisation of `s`:

- `d` at the worst prime is sometimes prime (`13, 19, 23, 31, 53`), sometimes
  highly composite (`2⁴·3`, `2·3²`, `2·3·7`) — **no pattern**;
- `p/s²` at the worst prime ranges `0.52 – 1.94` — **no pattern**;
- `s` a power of 2 (`32, 64`) behaves like `s` with odd factors — **no pattern**.

**The bad primes look scattered.** Finding a characterisation is the natural next
step if route 3 above is wanted, but nothing here suggests one exists.

## 6. Honest scope

- `s ≤ 64`, windows of 8–39 primes. **`max` over a small sample is a biased
  estimator of a distributional maximum**, so §4's non-decay is *suggestive, not
  conclusive*: a heavier-tailed but ultimately `o(s³)` law could look like this.
  I am claiming "not supported", **not** "refuted".
- The mean identification (§2) is on firmer ground — 12 values of `s`, ratio
  centred on 1 — but the ratios swing `0.46–2.67`, so `E[excess] ≍ N_3` is
  supported and `E[excess] ∼ N_3` is not.
- **Correction to an earlier reading.** `route1_character_attack.md` §4 reported
  "`excess = Θ(s³)`" from `max`-based band statistics without separating mean
  from max. That was **right about the max and wrong to leave the impression it
  described typical behaviour**: the mean is `Θ(s²)`. §2 and §4 here supersede it.
- §2's identification of `N_3` with the collision-birthday count is a *heuristic
  match*, not a derivation. Deriving it would be worthwhile and looks routine.

## 7. Status

| claim | status |
|---|---|
| excess = failure of conjugation on `𝔽_p` (§1) | **[THM]** — the identities are algebraic; only the automorphism is lost |
| `E_p[excess] ≍ N_3 = s^6/p²` (§2) | **[MEASURED]** 12 values; heuristic derivation given |
| excess `=` multiple of `≈72s` by rotation (§3) | **[THM]** — `μ_s` acts on the collision set |
| `mean(excess) = o(s³)`, so Target E holds on average | **[MEASURED]**, solid |
| `max_p excess = Θ(s³)`, Target E fails in worst case | **[MEASURED]**, 13 values, no decay; *not* a proof |
| bad primes have an arithmetic characterisation | **[NOT FOUND]** §5 |
| B2_assemble uniform `(1+o(1))` | **[QUESTIONED]** — needs reformulation per §4 |
