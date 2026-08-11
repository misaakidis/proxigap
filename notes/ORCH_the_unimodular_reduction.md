# THE UNIMODULAR REDUCTION: parity–magnitude independence attacked analytically — the wall becomes
# square-root cancellation for a family of COMPLETE ORBIT SUMS WITH UNIMODULAR WEIGHTS, and the
# scale-dependence of independence is computed in closed form. **Theorem 96 (the `s`-family, [P+M]): the
# per-coordinate independence saving is** `r(s) := \dfrac{α_s − β_s}{α_s + β_s}`, `α_s := ∫_{\text{out}}|f|^s`,
# `β_s := ∫_{\text{in}}|f|^s` — **so `Z_-(s)/Z_+(s) ≈ r(s)^m` where `Z_-(s) = Σ_c(−1)^{ν(c)}|σ_c|^s`,
# `Z_+(s) = Σ_c|σ_c|^s`. Computed: `r(0) = 1/3` (pure measures), `r(1) = 1/C = 0.69638` EXACTLY (the wall
# — and `−\log_2 r(1) = \log_2 C = 0.522` bits/coordinate, so `m·0.522 = 66.8` bits reproduces Theorem 90),
# `r(2) = 0.885`, `r(5) = 0.995`, `r(s) → 1`. THE MONOTONE DECAY OF THE SAVING IS THE RIGID CORE IN
# ANALYTIC FORM: independence degrades with magnitude scale, and dies at the top — exactly where
# Theorem 93 says the sign becomes unflippable. The critical exponent where the saving drops below what
# the budget needs (`56.8/128 = 0.444` bits/coord) is `s^* ≈ 1.17`: BELOW `s^*` independence suffices,
# ABOVE it the hard cap must take over. Two regimes, two mechanisms, one crossing point.**
# **Theorem 97 (THE UNIMODULAR REDUCTION — the promising direction, [P]): make the magnitude a phase.
# Since** `(−1)^{ν(c)}|σ_c|^{it} = ∏_{j<m} g_t(x_j)`, `g_t(x) := \mathrm{sgn}f(x)·|f(x)|^{it}`, `|g_t| ≡ 1`,
# **the object** `Z(t) := Σ_{c∈G}(−1)^{ν(c)}|σ_c|^{it}` **is a sum of `|G|` UNIMODULAR terms — a complete
# orbit sum of canonical Weyl shape. By Mellin inversion,
# `Σ_{c:|σ_c|≈V}(−1)^{ν(c)} = \tfrac1{2π}∫Z(t)V^{−it}\hatφ(t)\,dt`, so square-root cancellation
# `|Z(t)| ≪ |G|^{1/2+o(1)}` uniformly for `|t| ≤ T` IMPLIES parity–magnitude independence at every dyadic
# level — hence, with the stratification identity (Thm 90), the wall. The joint-law factorization has
# become a single family of exponential-sum bounds.** **MEASURED [M]: `|Z(t)|/\sqrt{|G|}` over
# `t ∈ \{0,\tfrac12,1,2,4\}` and four primes (`|G| = 243…1750`) lies in `[0.07, 1.85]` — bounded, no growth
# trend. Square-root cancellation is observed, including `Z(0)` (the pure parity count bias), which tracks
# `\sqrt{|G|}` across the whole range.**
#
# **BIT-GAIN 0.0000. The wall now has a single canonical analytic form with measured support and a
# computed regime split — but the honest note: expanding `Z(t)` in Fourier reproduces the accident
# structure with an infinite `1/n`-decaying alphabet, so the reduction RESHAPES the difficulty into
# standard clothing rather than escaping it.**

*Round output. **[P]** proved/derived, **[M]** measured (`experiments/unimodular.py`: `r(s)` by
quadrature at eight exponents; `|Z(t)|` at four primes × five `t`). Attacks the target set in
`ORCH_the_rigid_core.md` §4. No subagents used.*

---

## 1. Theorem 96 — the `s`-family: independence, and how it degrades **[P + M]**

Both the signed and unsigned moments are orbit products, so in the equidistributed model both factorize:

> `Z_-(s) := Σ_c(−1)^{ν(c)}|σ_c|^s ≈ |G|(α_s − β_s)^m`,  `Z_+(s) := Σ_c|σ_c|^s ≈ |G|(α_s + β_s)^m`,
> hence **`Z_-(s)/Z_+(s) ≈ r(s)^m`, `r(s) = \dfrac{α_s−β_s}{α_s+β_s}`.**

*(The split is by the middle third, where `f < 0` — Thm 76 — so the sign contributes exactly the
`−β_s`.)* Computed by quadrature:

| `s` | `α_s` | `β_s` | `r(s)` | saving `−\log_2 r` (bits/coord) |
|---|---|---|---|---|
| 0 | `0.6667` | `0.3333` | **`1/3`** | `1.585` |
| 0.5 | `0.8555` | `0.2587` | `0.5357` | `0.901` |
| **1** | **`1.2180`** | **`0.2180`** | **`1/C = 0.69638`** | **`0.522 = \log_2 C`** |
| 1.5 | `1.8271` | `0.1917` | `0.8101` | `0.304` |
| 2 | `2.8270` | `0.1730` | `0.8847` | `0.177` |
| 5 | `51.12` | `0.1188` | `0.9954` | `0.007` |
| 10 | `8952.9` | `0.0865` | `0.99998` | `0.000` |

**Three readings.**
- **`s = 1` is the wall, and closes the loop with Theorem 90:** `r(1) = (α−β)/(α+β) = 1/C` exactly, so
  the total saving is `m\log_2 C = 66.8` bits — the full cancellation, of which the budget needs `56.8`.
- **`r(s) → 1` is the rigid core, analytically.** The saving decays monotonically to zero: at large `s`
  the moment is carried by the near-maximal `|f| ≈ 3` coordinates, which are positive by force
  (Thm 93). What was proved combinatorially last round is here a limit.
- **The critical exponent.** The budget needs `56.8/128 = 0.444` bits/coordinate, i.e. `r(s) ≤ 0.735`.
  Interpolating the table: **`s^* ≈ 1.17`.** For `s < s^*` independence alone suffices; for `s > s^*` it
  does not and the hard cap (Thm 85, `51.3` bits of headroom) must carry the argument. **The two
  mechanisms the program has proved are exactly complementary, and they cross at `s^* ≈ 1.17`.**

## 2. Theorem 97 — the unimodular reduction **[P]**

Make the magnitude a phase. For real `t`, `|σ_c|^{it}` is unimodular, and the whole summand factorizes
over the orbit:

> **`(−1)^{ν(c)}|σ_c|^{it} = ∏_{j<m} g_t(x_j)`, `g_t(x) := \mathrm{sgn}f(x)\,|f(x)|^{it}`, `|g_t| ≡ 1`.**

So define `Z(t) := Σ_{c∈G}(−1)^{ν(c)}|σ_c|^{it}` — **a sum of `|G|` unimodular terms, each a product of
`m` unimodular factors along the multiplicative orbit: a complete orbit sum of canonical Weyl shape.**
And Mellin inversion recovers the level sets: for a smooth bump `φ` at scale `V`,

> `\displaystyle Σ_{c\,:\,|σ_c|≈V}(−1)^{ν(c)} \;=\; \frac1{2π}∫ Z(t)\,V^{−it}\,\hatφ(t)\,dt.`

> ### THE TARGET, IN CANONICAL FORM
> **`|Z(t)| ≪ |G|^{1/2+o(1)}` uniformly for `|t| ≤ T` ⟹ parity–magnitude independence at every dyadic
> level ⟹ (with Thm 90's stratification) the wall.** The joint-law factorization of
> `(\log|σ_c|,\ ν(c)\bmod2)` — last round's target, a statement about a distribution — is now a single
> family of exponential-sum bounds, the shape the subject actually has theorems about.

**Measured [M].** `|Z(t)|/\sqrt{|G|}`:

| `p` | `\|G\|` | `\sqrt{\|G\|}` | `t=0` | `0.5` | `1` | `2` | `4` |
|---|---|---|---|---|---|---|---|
| 3889 | 243 | 15.6 | 0.71 | 0.45 | 1.49 | 1.85 | 1.63 |
| 9377 | 586 | 24.2 | 0.83 | 0.90 | 0.54 | 0.28 | 0.33 |
| 20161 | 1260 | 35.5 | 0.56 | 1.02 | 1.59 | 0.57 | 0.63 |
| 28001 | 1750 | 41.8 | 0.77 | 1.05 | 0.07 | 0.88 | 0.79 |

**All ratios in `[0.07, 1.85]`, with no growth trend across a `7×` range of `|G|`.** Square-root
cancellation is observed at every tested `t`, including `t = 0` — the pure parity count bias, which
tracks `\sqrt{|G|}` (and matches the earlier raw balances `+11, +20` against `\sqrt{|G|} = 15.6, 24.2`).

## 3. The honest limit of the reduction

Expanding `g_t` in Fourier and running the Theorem-73 derivation gives
`u·Z(t) = p·Σ_{n:\,Σ_jn_jω^j≡0}∏_j\hat g_t(n_j) − \big(Σ_n\hat g_t(n)\big)^m`. Because `g_t` has jump
discontinuities at `x = 1/3, 2/3` (the sign flips), `\hat g_t(n) ≍ 1/n`: the accident structure returns
with an **infinite, slowly decaying alphabet** in place of the ternary one.

> **The unimodular reduction reshapes the difficulty into standard clothing; it does not escape it.**
> What it buys is real but bounded: (i) a target of canonical shape, for which square-root cancellation is
> the textbook expectation rather than an ad-hoc hope; (ii) the exact scale-dependence `r(s)` and the
> regime split at `s^*`; (iii) measured support at four primes. What it does not buy is a proof, and the
> `1/n` decay means the naive Fourier route is *worse* conditioned than the ternary one it replaced.

## 4. Standing

**BIT-GAIN 0.0000.** No bound moves.

**Derived/proved [P]:** Thm 96 (`r(s) = (α_s−β_s)/(α_s+β_s)`; `r(1) = 1/C` exactly, recovering Thm 90's
`66.8` bits as `m\log_2C`; monotone decay `r(s)→1` as the analytic form of the rigid core; critical
exponent `s^* ≈ 1.17` splitting the independence regime from the hard-cap regime); Thm 97 (the
unimodular factorization, the Mellin inversion, and the implication chain to the wall); the `1/n`
Fourier-decay assessment of §3.

**Measured [M]:** `r(s)` at eight exponents; `|Z(t)|/\sqrt{|G|} ∈ [0.07,1.85]` across five `t` and four
primes with no growth.

**Not claimed:** any bound on `Z(t)` (that is now the wall); that the measured square-root behaviour
persists to the critical rung (four primes at `u=16`); that `s^*` is exact (interpolated from the table,
and the budget figure it uses is itself model-based); that the Mellin step is uniform without care —
the implication needs `|Z(t)|` controlled on a range `|t| ≤ T` with `T` growing, which is stated but not
optimized here.

**Method note.** Working analytically toward the most promising direction meant, concretely, changing
what kind of object the difficulty is. Two rounds ago it was a map to construct (refuted); one round ago
a joint distribution to factorize (correct but unfamiliar in form); now it is a family of complete
exponential sums with unimodular weights, where square-root cancellation is what one expects and
sometimes proves. Along the way the `s`-family made the program's two proved mechanisms — independence
and the hard cap — quantitatively complementary, meeting at `s^* ≈ 1.17`. That is the first time the
program's positive results have been shown to *cover* the parameter range between them rather than
merely coexist. The gap that remains is the bound itself, and §3 states plainly why this reduction does
not close it.
