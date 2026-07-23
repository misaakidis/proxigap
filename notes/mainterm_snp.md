# The main term of S_NP: the exact "−s overcount analog", how much it captures, and what it does to k=3

*2026-07-23, Opus depth agent (MAIN-TERM leg). Charge (`kappa3_autocorr_numerics.md` F4 +
`kappa3_autocorrelation_sheaf.md` A.4(2)): the numerics say `S_NP` is BIAS-dominated with a
systematic negative main term `−c·d⁴p³` (per-τ mean `~d²p³`), candidate mechanism the "k=2
`−s`-overcount analog". Compute the bias EXACTLY, decide whether it is a computable arithmetic
quantity, adjudicate the k=3 joint half of Layer-2. Conventions = `experiments/kappa3_autocorr_measure.py`
(dense t-line, ordered `J∈(Z/d)³`). Artifact `experiments/mainterm_snp.py`. Tags per
`RESEARCH_METHODOLOGY.md §3`; PUN-GUARD applied; in-range only (`p≤937`); NO COMMIT.*

**Tags.** `[THM-elem]` (derived + machine-verified exact identity) · `[MEASURED]` (in-range numeric) ·
`[DERIV]` · `[VERDICT]`.

---

## 0. VERDICT — read first

> **(c) PARTIAL, with a (b) tail — a LARGE exact computable main-term component is peeled off, but
> the residual re-encodes Lemma X at the SAME order.** Precisely:
>
> 1. **The `−s`-overcount analog is REAL and EXACT.** In the clean (full-grid) convention the k=2
>    non-paired sum has NO cohomology and equals, exactly, `S_NP^{grid,k=2} = −(p−1)·d(d−1)²·p²`
>    (every non-paired sum-resonant `F₄ = −(p−1)`; verified rel ≤ 1e−14). This IS the `−s` overcount
>    (`R₂ = 2s²−s`), promoted to the full signed correlation. Its k=3 dense-line analog is the
>    permutation/square-multiset diagonal `M_str`, an EXACT computable Gauss-period combination.
>    `[THM-elem]`
> 2. **`M_str` captures the BULK but not all.** On 30 dense-line domains (`p≤937`), `M_str` reproduces
>    **44–100 %** of `S_NP` (mean ≈ 85 %), **arithmetically varying** — exactly 100 % on a positive-density
>    set of domains, ~50 % on another. So the d⁴p³ bias is *substantially but not purely* a computable
>    overcount. `[MEASURED]`
> 3. **The residual does NOT shrink below d⁴p³.** `S_NP − M_str = d⁵p·Σ_m(P_m − Struct_m)` EXACTLY
>    (the systematic bias of the GENERIC, non-square-matching, `μ_s`-coset Vinogradov sixth-moment
>    solutions; verified rel ≤ 1e−12). It has **no clean power law** (`R² = 0.21`), stays at
>    `~(0.1–0.5)·d⁴p³` for a third of the critical band, and **retains a negative bias**
>    (7/9 domains). So there is NO scale separation "main term + provably-smaller fluctuation".
>    `[MEASURED]`
> 4. **Net for the k=3 joint half of Layer-2:** identification of the main term **does not close it**
>    (option (a) fails: no provably-smaller fluctuation). It **refutes the strong F4 hope**
>    ("d⁴ is a computable overcount below the cohomology") and **confirms the weak one** (a large
>    computable overcount component exists). It **sharpens** the open problem: Layer-2 at `w=2` is now
>    equivalent to bounding the *residual* `d⁵p·Σ_m(P_m − Struct_m)` — the square-multiset diagonal is
>    peeled off exactly, and what remains is the genuinely-cohomological generic-coset-Vinogradov bias.
>    This **re-encodes Lemma X at the same order**, with the recursion now pinned to a strictly smaller
>    object. `[VERDICT]`
>
> **C1/Layer-2 `[OPEN]` unchanged.** Banked: three exact structural identities, the exact k=2 grid
> overcount, the derived k=3 main-term component, and the exact residual localization.

---

## 1. The exact reduction identities (task item 1, the scaffolding) `[THM-elem]`

`T_j(t)=Σ_{a∈F_p^×}ρ^j(a)ψ(a+ta²)`, `G_J=T_{j₁}T_{j₂}T_{j₃}`, `F_3(J;K)=Σ_{t≠0}G_J\bar G_K`,
`S_NP = AGG − PAIRED` (sum-resonant non-paired). Write `ind(a)=` dlog base a fixed primitive root,
`C_m={a: ind(a)≡m (d)}` (a coset of the order-`s` subgroup `μ_s=ker ρ`, `s=(p−1)/d`), and the
**coset-restricted Weil sum** `U_m(t)=Σ_{a∈C_m}ψ(a+ta²)`. Then `T_j=Σ_m e(jm/d)U_m` and:

```
  AGG    = d⁵ Σ_m Σ_{t≠0} |U_m(t)|⁶                              (the μ_s-coset Vinogradov 6th moment)
         = d⁵ [ p Σ_m P_m − Σ_m |η_m|⁶ ],   η_m=U_m(0)=Gauss period,
             P_m = Σ_{a,b∈C_m³ : Σa²=Σb²} ψ(Σa − Σb)             (1-constraint coset count).
  PAIRED = Σ_{t≠0} ( 6 P₁³ − 9 P₁P₂ + 4 P₃ ),  P_k(t)=Σ_j|T_j(t)|^{2k}.
```

All three verified to machine precision (`experiments/mainterm_snp.py` Part 1: AGG identity rel ≤ 2e−15
at three domains; PAIRED identity rel ≤ 1e−16). The coefficients `(6,−9,4)` in PAIRED are the
**ordered-permutation multiplicities** of `(Z/d)³` (`Σ_J n(J)Π y_{j_i} = 6p₁³−9p₁p₂+4p₃`, `p_k=Σy_j^k`);
they are the **same** `(6,−9,4)` that appears as the permutation-diagonal *count* of `P_m`:

> `perm₃(s) := #{a,b∈C_m³ : b a permutation of a} = 6s³ − 9s² + 4s`  — the **k=3 analog of the
> k=2 sum-resonance overcount `perm₂(s)=2s²−s`** (`verify_monodromy_w2_twist.py` Q3). `[THM-elem]`

`AGG` and `PAIRED` share the leading term `6d⁶ps³ ~ 6d³p⁴`; it cancels in `S_NP`, which therefore is
the difference of the **sub-leading** structures. That difference is the object of this note.

## 2. The "−s overcount analog", made exact (task item 1) `[THM-elem]`

### 2.1 The clean template: k=2 in the full-grid convention has ZERO cohomology

In the full-grid convention (`ξ∈F_p²`, both `Σa=Σb` and `Σa²=Σb²` forced), `verify_monodromy_w2_twist.py`
Q3 gives `F₄(J;K) = (p−1)²[δδ+δδ] − (p−1)·δ_{ΣJ,ΣK}`. For a **non-paired sum-resonant** pair the bracket
vanishes and `F₄ = −(p−1)` exactly — a pure overcount, no cancellation, because `k≤w=2` is 0-dimensional.
Summing over the `d(d−1)²` non-paired sum-resonant ordered pairs:

```
  S_NP^{grid, k=2}  =  −(p−1) · d(d−1)² · p²      EXACTLY.      (verified rel ≤ 1e−14, p=41,73,97)
```

This is the `−s` overcount `R₂=2s²−s` promoted to the signed correlation sum: **at `w=2` the entire
non-paired sum IS the overcount, with no fluctuation.** The k=3 question is precisely: *how much of
`S_NP` is still this kind of computable overcount, and how much is the new (k=3, dimension-4) cohomology?*

### 2.2 The k=3 main-term candidate `M(d,p)`

The overcount at k=3 is the **structured (square-multiset) diagonal** of `P_m` — the exact analog of the
permutation diagonal, now including the sign-flips that `Σa²=Σb²` (one constraint) permits:

```
  Struct_m := Σ_{a,b∈C_m³ : multiset{a_i²}=multiset{b_j²}} ψ(Σa − Σb)      (a Gauss-period combination:
            leading form 6(s+η'_m)³, η'_m=Σ_{a∈C_m}ψ(−2a); = perm₃(s) when s is odd, since −1∉μ_s).

  M(d,p) := M_str = d⁵ [ p Σ_m Struct_m − Σ_m|η_m|⁶ ] − PAIRED.                  [EXACT, computable]
```

`M` is the k=3 "`−s`-overcount analog": it is `AGG` with its Vinogradov count `P_m` *replaced by its
square-multiset diagonal* `Struct_m`, minus the exact paired diagonal. It is a **computable arithmetic
quantity** (a Gauss/Jacobi-period combination), not a rational multiple of `d⁴p³` — its leading
coefficient is genuinely arithmetic (see §3.3). The task's "which of the 12 Gauss-sum types dominate"
resolves to: the square-multiset-matching contractions (permutation + sign-flip) — the terms whose
Gauss-sum products are `|·|_∞`-maximal AND survive the sum-resonance selection.

## 3. Measurement (task item 2) `[MEASURED, p≤937, in-range]`

`experiments/mainterm_snp.py` Part 3, 30 domains (critical band `ρ=s/√p∈[0.5,1.3]` + fixed `d=24` ladder).

### 3.1 `S_NP` reproduces the corpus law; `M` captures the bulk

- `S_NP`: global fit `d^{4.01} p^{3.02}`, **R² = 0.998** — reproduces `kappa3_autocorr_numerics.md`'s
  `d^{3.97}p^{3.00}`. Sign stably negative. `[MEASURED]`
- **Capture fraction `1−|S_NP−M|/|S_NP|`: 44 %–100 %, mean ≈ 85 %, arithmetically varying.** Exactly
  100 % (residual = 0 to machine precision) at e.g. `(151,15),(241,24),(281,20),(337,24),(881,40)`;
  ~50 % at e.g. `(41,5),(97,8),(433,24),(769,24)`. `M` is a genuine large main-term component, **not**
  a fit — it is an exact identity that happens to equal `S_NP` on a positive-density set. `[MEASURED]`

### 3.2 The residual is the generic-coset Vinogradov bias, and it does NOT shrink

By §1, exactly (verified rel ≤ 1e−12):

```
  S_NP − M  =  d⁵ p Σ_m ( P_m − Struct_m )
            =  d⁵ p Σ_m Σ_{a,b∈C_m³ : Σa²=Σb², multiset{a²}≠multiset{b²}} ψ(Σa−Σb).
```

i.e. the **systematic part of the GENERIC (non-square-matching) coset Vinogradov sixth-moment solutions**
— the genuinely k=3 cohomological piece (square-matching is the arithmetic diagonal; this is the rest).
Measured:

- **No clean power law: fit R² = 0.21** (arithmetic-fluctuation-dominated, not a smooth lower-order term).
- Stays at `(0.1–0.5)·d⁴p³` on ~⅓ of the critical band (capture 50–72 %); `|resid/S_NP|` declines only
  slowly and noisily (0.56 at `p=41` → typical 0.1–0.3 by `p~900`, with spikes back to 0.5).
- **Still negatively biased** (residual `<0` in 7/9 sampled domains): `M` slightly *under*-captures the bias.

So the residual **does not achieve `≪ d⁴p³`**; it is the *same order* `d⁴p³` with arithmetic scatter.
By the task's own decisive criterion this means the main term is **captured only partially**. `[MEASURED]`

### 3.3 The arithmetic coefficient `c(s)` (why no elementary closed form)

`c := S_NP/(d⁴p³)` depends **arithmetically** on `s`, with a clear mod-3 signature:

| `s` (3\|s?) | 8 (n) | 10 (n) | 12 (Y) | 14 (n) | 16 (n) | 18 (Y) | 20 (n) | 24 (Y) |
|---|---|---|---|---|---|---|---|---|
| `c` | −7.8 | −7.5 | **−6.6** | −7.9 | −8.9 | **−5.0** | −8.7 | **−7.2** |

`3\|s` sits systematically *less negative* — a cubic (Jacobi-sum / ternary `a²+a'²+a''²=0` coset-count)
effect, the fingerprint of a genuine Gauss-sum main term rather than a smooth `d⁴p³`. This is why `M`
is a Gauss-period combination and `c` has no elementary closed form. `[MEASURED]`

### 3.4 The grid k=3 cross-convention

`S_NP^{grid,k=3} = p²·(twisted Vinogradov count)`, measured negative with `|S|/(d⁴p^{4.5}) = 0.37–1.13`
(matches `kappa3_autocorr_numerics.md` F5). Same `d⁴` structure, same negative sign — the phenomenon is
convention-robust; the grid is where the overcount is cleanest (it is a signed point-count) and the k=3
Weil error (dimension-4 variety) is the residual, exactly as in the dense line. `[MEASURED]`

## 4. Adjudication — the payoff for the k=3 joint half of Layer-2 (task item 3)

**Against the three options:**

- **(a) MAIN-TERM CAPTURED — NO.** `M` is explicit and computable, but `S_NP − M` is *not* provably
  (nor measurably) smaller than `d⁴p³`; it stays the same order with a residual negative bias. There is
  no "main term + provably-smaller fluctuation" split, so this does **not** decide the k=3 case.
- **(b) RE-ENCODES — YES, this is the operative outcome.** Identifying `M` pushes the d⁴ content into the
  residual `d⁵pΣ_m(P_m−Struct_m)`, which re-encodes Lemma X — but at the **same order**, not a lower one.
  The residual IS now the object needing Lemma X, and it is *strictly smaller and sharper* than the raw
  `S_NP`: the entire square-multiset diagonal (permutation + sign-flip, the whole `w≤2`-type overcount)
  is peeled off **exactly and computably**, leaving only the generic non-square-matching coset-Vinogradov
  bias. That residual is the exact k=3 face of "the aggregate sheaf's Weil error does not close"
  (`monodromy_layer2_attack.md §8.3`): here it is written as an explicit incomplete character sum.
- **(c) PARTIAL — YES, quantitatively.** Fraction captured ≈ 85 % (mean), 44–100 % (arithmetic); residual
  law: none (R²=0.21), size `~(0.1–0.5)d⁴p³`, sign-biased negative.

**What this closes and does not close.** It **closes the F4 dichotomy**: the measured negative bias is
*part* computable overcount (the `−s`-analog `M`, large) and *part* genuine cohomology (the residual,
same order) — the strong reading "`d⁴` is a pure main-term phenomenon" is **refuted**, the weak reading
"there is a computable overcount component" is **confirmed and made exact**. It **does not close** the
k=3 joint half of Layer-2: the residual's `d⁴`-vs-`d⁵` content is undecided by this identification (the
residual is measured `≤ d⁴p³` in-range but with no proof and no margin-of-order below it). The residual
is small enough that a *direct* bound is not obviously available — it re-encodes the same
`#sheaves ≈ conductor` shift-completion obstruction (`kappa3_autocorrelation_sheaf.md §5.2`), now on the
peeled object.

**Status of the residual as the object needing Lemma X.** The sharpest decidable next target the frontier
now has: bound `Σ_m Σ_{a,b∈C_m³: Σa²=Σb², {a²}≠{b²}} ψ(Σa−Σb)` by `o(p²/d)` per coset (which would give
`S_NP − M = o(d⁴p³)` and hence `S_NP = M + o(d⁴p³)`, promoting the write-up's Layer-2 section from
"at threshold" to "main term identified `[THM-elem]`, residual open"). This is a single-variety incomplete
Vinogradov sum — a cleaner atom than the raw sixth moment, but still `[OPEN]`.

## 5. Honest scope (task item 4)

- **Derived-and-verified identities (`[THM-elem]`, exact, machine-checked):** the AGG coset-sixth-moment
  reduction; the PAIRED Newton-Girard form; `perm₃=6s³−9s²+4s`; the k=2 grid overcount
  `−(p−1)d(d−1)²p²`; and the residual identity `S_NP−M = d⁵pΣ_m(P_m−Struct_m)`. These are genuine
  arithmetic statements, not fits, and hold for all `p≡1 (d)`.
- **Measured (`[MEASURED]`, in-range `p≤937` only, licenses nothing asymptotic):** the capture fraction
  (44–100 %), the residual having no power law and staying at `d⁴p³` order, the sign bias, `c(s)`'s mod-3
  arithmetic. A derivation of `M`'s leading coefficient `c(s,d,p)` as an explicit Jacobi-sum sum, and a
  proof that the residual is `o(d⁴p³)`, are what a full main-term *theorem* would need; neither is in hand.
- `M` is a **derived exact identity** whose *value* equals `S_NP` up to the residual; it is not a fitted
  constant × `d⁴p³`. The claim "the `−s`-overcount analog exists and is exact" is `[THM-elem]`; the claim
  "it is the whole main term" is `[MEASURED — false]` (it is 44–100 %, arithmetic).

## 6. Ledger

| # | claim | tag |
|---|---|---|
| 1 | `AGG = d⁵ Σ_m Σ_{t≠0}|U_m|⁶` (μ_s-coset Vinogradov 6th moment); `= d⁵[pΣP_m − Σ|η_m|⁶]` | `[THM-elem]` verified ≤2e−15 |
| 2 | `PAIRED = Σ_t(6P₁³−9P₁P₂+4P₃)`; coeffs `(6,−9,4)` = ordered-perm multiplicities = perm₃(s) count | `[THM-elem]` verified ≤1e−16 |
| 3 | k=2 grid template EXACT, NO cohomology: `S_NP^{grid,k=2} = −(p−1)d(d−1)²p²` (every NP `F₄=−(p−1)`) | `[THM-elem]` verified ≤1e−14 |
| 4 | k=3 main-term candidate `M = M_str = d⁵[pΣStruct_m − Σ|η_m|⁶] − PAIRED`, `Struct_m` the square-multiset diagonal (Gauss-period combo) | `[THM-elem]` (exact object) |
| 5 | `M` captures `S_NP` at 44–100 % (mean 85 %), arithmetically varying; =100 % on a positive-density set | `[MEASURED]` |
| 6 | residual `= S_NP−M = d⁵pΣ_m(P_m−Struct_m)` = generic non-square-matching coset-Vinogradov bias | `[THM-elem]` verified ≤1e−12 |
| 7 | residual has NO power law (R²=0.21), stays `~(0.1–0.5)d⁴p³`, negatively biased (7/9) → NOT ≪ d⁴p³ | `[MEASURED]` |
| 8 | `S_NP` global fit `d^{4.01}p^{3.02}` R²=0.998 (reproduces corpus `d⁴p³`); grid k=3 `~d⁴p^{4.5}` neg | `[MEASURED]` |
| 9 | `c=S_NP/d⁴p³` arithmetic, mod-3 (3\|s less negative): Jacobi/cubic fingerprint, no elementary closed form | `[MEASURED]` |
| 10 | net: (c) PARTIAL / (b) RE-ENCODES; strong F4 hope REFUTED, weak CONFIRMED+made exact; k=3 joint half `[OPEN]` unchanged; residual = sharper Lemma-X atom; no commit | `[VERDICT]` |

**No owned file modified. New files only (`mainterm_*`). C1 `[OPEN]`. No commit.**
