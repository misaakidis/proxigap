# Characteristic-zero classification at general (m,w), and the complement duality

*2026-07-21. Generalizes the `m=3, w=2` rigidity theorem (`CharZeroVacuity.lean`,
`thmL_N0_computation.md`) to all `(m,w)` on the prize domain `n=2^v`, and settles the programme's
key question: **is the char-0 list `O(1)` throughout the interior band?** Then verifies the
complement duality and works out its action on `(\rho,\delta)`. Scripts:
`experiments/char0_general_mw.py`, `experiments/complement_duality.py` (exact cyclotomic arithmetic,
brute force at `n=16`). Adversarial standard; every claim is either proved or measured.*

---

## 0. Verdict

- **Complete classification (Theorem 1).** For `n=2^v` and `d_0 :=` the least power of `2` exceeding
  `w`, two `m`-subsets `M\ne M'` of `\mu_n` share `e_1,\dots,e_w` **iff** `M'` is obtained from `M` by
  exchanging `r\ge1` full `\mu_{d_0}`-cosets of `M` for `r` full `\mu_{d_0}`-cosets of the complement.
  Verified exhaustively at `n=16` (20 parameter pairs, **all** collisions are coset exchanges).
- **`m=3,w=2` is the special case `m<d_0`**: `d_0=4>3`, so `M` cannot contain a coset — no collisions.
  The earlier theorem is now *explained*, not just proved.
- **List size (Corollary 3).** `\Lambda(M)=\binom{A+B}{A}` with `A,B` the numbers of full
  `\mu_{d_0}`-cosets inside `M` and inside `M^c`; `\Lambda_{\max}=\binom{n/d_0}{m/d_0}` when
  `d_0\mid m`. Verified exactly in every case.
- **ANSWER TO THE PROGRAMME QUESTION: YES.** With `\gamma:=1-\delta-\rho=w/n` the gap to capacity,
  `d_0\in(w,2w]` gives `n/d_0<1/\gamma`, so
  ```
      \Lambda^{\mathrm{char\text-}0}_{\max} \;\le\; 2^{1/\gamma},
  ```
  a **constant depending only on the gap, independent of `n`**. At constant rate and constant gap the
  char-0 list is `O(1)`; it is `\mathrm{poly}(n)` exactly when `\gamma\gtrsim1/\log n`. **So the
  interior-band statement is not false for a characteristic-zero reason anywhere at constant gap.**
- **The char-0 count reproduces the KKH boundary.** `2^{1/\gamma}` is superpolynomial precisely when
  `\gamma\lesssim1/\log n` — exactly where Krachun–Kazanin–Haböck show proximity gaps fail
  (`\delta=1-\rho-\Theta(1/\log n)`). **The known-bad strip is a characteristic-zero phenomenon**,
  fully accounted for by the coset count; no mod-`p` input is needed to explain it.
- **Duality (Theorem 4).** `\sigma_M\sigma_{M^c}=X^n-1` makes the fibre problems at `(m,w)` and
  `(n-m,w)` *equivalent*; verified exactly (fibre partitions correspond, counts equal). On parameters:
  `\delta'=1-\delta`, `\rho'=2\delta+\rho-1`, `w'=w`, hence **`\gamma'=\gamma`** — the gap is
  invariant, and Johnson and capacity are each preserved (verified). **Neither side is intrinsically
  easier** (the hard parameter `w` is fixed), but it lets one assume `m\le n/2` WLOG and it is a
  **symmetry filter**: any candidate bound must be duality-symmetric.

---

## 1. Reformulation

`M\subseteq\mu_n`, `|M|=m`. Put `d:=\mathbf 1_M-\mathbf 1_{M'}:\mathbb Z/n\to\{-1,0,1\}` (indexing
`\mu_n=\{\zeta^i\}`). Since Newton's identities are invertible in characteristic `0`,
```
    e_j(M)=e_j(M')\ (j\le w) \iff p_j(M)=p_j(M')\ (j\le w) \iff \widehat d(j)=0 \ \ (j=0,1,\dots,w),
```
where `\widehat d(j)=\sum_i d_i\zeta^{ij}` and `j=0` encodes `|M|=|M'|`. So the classification is:
**which `\{-1,0,1\}`-valued functions on `\mathbb Z/n` have Fourier transform vanishing on a window of
`w+1` consecutive frequencies?** (Equivalently, in the coordinator's encoding,
`\deg(\sigma_M-\sigma_{M'})<k=m-w`.)

*Aside (a free general bound).* The BCH bound applies verbatim: `w+1` consecutive vanishing
frequencies force `|\mathrm{supp}\,d|\ge w+2`, i.e. `|M\setminus M'|\ge\lceil(w+2)/2\rceil`. This holds
for every `n`; the sharper statement below uses `n=2^v`.

## 2. The classification

> **Theorem 1.** Let `n=2^v` and let `d_0` be the least power of `2` exceeding `w` (so
> `d_0=2^{\lfloor\log_2 w\rfloor+1}`, `w<d_0\le 2w`). For `d:\mathbb Z/n\to\{-1,0,1\}`,
> ```
>     \widehat d(j)=0 \text{ for } j=0,\dots,w
>     \iff
>     \textstyle\sum_i d_i=0 \text{ and } d \text{ is } \mu_{d_0}\text{-invariant.}
> ```

*Proof.* (⟸) If `d` is invariant under `i\mapsto i+n/d_0` then `\widehat d(j)=\zeta^{nj/d_0}\widehat
d(j)`, so `\widehat d(j)=0` unless `d_0\mid j`. For `1\le j\le w<d_0` no such `j` occurs, and `j=0` is
the sum condition.

(⟹) By induction on `t`, using the 2-power vanishing lemma
(`ConverseBase.vanishing_iff`: for `\xi` a primitive `N`-th root of unity, `N=2^u`,
`\sum_{k<N}c_k\xi^k=0\iff c_k=c_{k+N/2}`).
*Base.* `j=1\le w`: `\zeta` is a primitive `n`-th root, so `\widehat d(1)=0` gives
`d_i=d_{i+n/2}` — period `n/2`.
*Step.* Suppose `d` has period `n/2^t` and `2^t\le w`. Take `j=2^t`. Folding `\widehat d(2^t)=0` over
residues mod `n/2^t` and using the period gives `2^t\sum_{r<n/2^t}d_r(\zeta^{2^t})^r=0`; since
`\zeta^{2^t}` is a primitive `(n/2^t)`-th root, the lemma yields `d_r=d_{r+n/2^{t+1}}` — period
`n/2^{t+1}`.
The largest admissible `t` is `\lfloor\log_2w\rfloor`, giving period `n/d_0`, i.e.
`\mu_{d_0}`-invariance. ∎

*(Only odd `j` and `j=2^t` are used; all other `j\le w` are redundant — which is why the answer depends
on `w` only through `\lfloor\log_2 w\rfloor`. Confirmed numerically: `w=2` and `w=3` give identical
fibres, as do `w=4,5`.)*

> **Corollary 2 (structure).** `M\ne M'` collide iff `M'=(M\setminus\bigcup\mathcal C_+)\cup
> \bigcup\mathcal C_-` where `\mathcal C_+` are `r\ge1` full `\mu_{d_0}`-cosets inside `M` and
> `\mathcal C_-` are `r` full `\mu_{d_0}`-cosets inside `M^c`.
>
> In particular **if `m<d_0` (or `n-m<d_0`) there are no collisions at all.** For `m=3,w=2`:
> `d_0=4>3`, recovering `CharZeroVacuity`.

> **Corollary 3 (list size).** `\Lambda(M)=\sum_{r\ge0}\binom Ar\binom Br=\binom{A+B}{A}`
> (Vandermonde), `A=\#` full `\mu_{d_0}`-cosets `\subseteq M`, `B=\#` full cosets `\subseteq M^c`.
> Maximised by `M` a union of cosets: `\Lambda_{\max}=\binom{n/d_0}{m/d_0}` when `d_0\mid m`.

**Verification (`n=16`, exhaustive over all `\binom{16}{m}` subsets, exact cyclotomic keys).**

| m | w | d₀ | #fibres | max fibre | `\binom{n/d_0}{m/d_0}` | all collisions = coset exchange? |
|---|---|---|---|---|---|---|
| 2 | 1 | 2 | 113 | 8 | 8 | **True** |
| 3 | 1 | 2 | 464 | 7 | — (A=1,B=6: `\binom71=7`) | **True** |
| **3** | **2** | **4** | 560 | **1** | — (`m<d_0`) | **True** |
| 4 | 1 | 2 | 1233 | 28 | 28 | **True** |
| 4 | 2 / 3 | 4 | 1817 | 4 | 4 | **True** |
| 5 | 2 / 3 | 4 | 4336 | 3 | — (A=1,B=2: `\binom31=3`) | **True** |
| 5 | 4 | 8 | 4368 | 1 | — (`m<d_0`) | **True** |
| 6 | 1 | 2 | 3025 | 56 | 56 | **True** |
| 8 | 1 | 2 | 3281 | 70 | 70 | **True** |
| 8 | 2 / 3 | 4 | 12457 | 6 | 6 | **True** |
| 8 | 4 / 5 | 8 | 12869 | 2 | 2 | **True** |

Every predicted value matches, including the non-divisible cases via `\binom{A+B}{A}`.

## 3. The interior band: is the char-0 list `O(1)`?

Write `m=(1-\delta)n`, `k=\rho n`, `w=m-k=(1-\delta-\rho)n=\gamma n` with `\gamma` the **gap to
capacity**. Since `w<d_0\le2w`,
```
    \tfrac1{2\gamma}\le \frac n{d_0} < \frac1\gamma,
    \qquad
    \Lambda^{\mathrm{char\text-}0}_{\max}=\binom{n/d_0}{m/d_0}\le 2^{n/d_0}\le 2^{1/\gamma}.
```

| `\gamma` | `1/\gamma` | bound `2^{1/\gamma}` | poly at `n=2^{21}`? |
|---|---|---|---|
| 0.50 | 2 | 4 | yes |
| 0.25 | 4 | 16 | yes |
| 0.10 | 10 | `1.0\cdot10^3` | yes |
| 0.05 | 20 | `1.0\cdot10^6` | yes |
| `1/\log_2 n=0.048` | 21 | `2.1\cdot10^6` | yes (borderline) |
| 0.001 | 1000 | `10^{301}` | **no** |

> **Constant rate, constant gap ⟹ `\Lambda^{\mathrm{char\text-}0}=O(1)`**, with the constant
> `2^{1/\gamma}` depending only on the gap. **The interior-band statement is therefore not violated for
> a characteristic-zero reason anywhere at constant gap** — the potential counterexamples the programme
> feared do not exist in char 0.
>
> **Polynomial threshold:** `2^{1/\gamma}\le n^{C}\iff\gamma\ge1/(C\log_2n)`. So the char-0 list is
> `\mathrm{poly}(n)` **iff the gap is `\gtrsim1/\log n`**, and superpolynomial below it. At gap `1/n`
> (`w=O(1)`, `d_0=O(1)`) it is `\binom{n/d_0}{m/d_0}` — exponential, matching the corpus's
> `\binom{n/2}{n/4}` record.

**This is exactly the KKH boundary.** Krachun–Kazanin–Haböck show worst-case proximity gaps fail at
`\delta=1-\rho-\Theta(1/\log n)`; Theorem 1 says the char-0 list turns superpolynomial at precisely
`\gamma\asymp1/\log n`. **The known-bad strip is a characteristic-zero phenomenon**, entirely explained
by full-coset exchange — no arithmetic (mod-`p`) input is involved. Conversely, above that strip char 0
contributes `O(1)`, so **everything hard in the interior band is mod-`p` accident**, exactly as at
`m=3`.

## 4. The complement duality

> **Theorem 4.** `\sigma_M\sigma_{M^c}=X^n-1`. Writing `\sigma_M=X^m+a_1X^{m-1}+\cdots`,
> `\sigma_{M^c}=X^{n-m}+b_1X^{n-m-1}+\cdots`, all middle coefficients of the product vanish, giving the
> triangular recursion `b_j=-a_j-\sum_{i=1}^{j-1}a_ib_{j-i}` (`b_1=-a_1`, `b_2=a_1^2-a_2`, …). It is
> invertible, so `(a_1,\dots,a_w)\leftrightarrow(b_1,\dots,b_w)` is a bijection and
> ```
>     M,M' \text{ share their top } w \iff M^c,M'^c \text{ share their top } w .
> ```
> Hence the fibre problem at `(m,w)` is **equivalent** to the one at `(n-m,w)`.

**Verified exactly** at `n=16`: for every `(m,w)` tested the complement maps each `(m,w)`-fibre onto a
full `(n-m,w)`-fibre, and the fibre counts agree (`113\!\leftrightarrow\!113`,
`464\!\leftrightarrow\!464`, `1817\!\leftrightarrow\!1817`, `7864\!\leftrightarrow\!7864`, …).
Consistency with Theorem 1: `d_0` depends only on `w`, and
`\binom{n/d_0}{m/d_0}=\binom{n/d_0}{(n-m)/d_0}` — the char-0 answer is duality-symmetric, as it must be.

**Parameters.** `m'=n-m\Rightarrow\delta'=1-\delta`; `w'=w\Rightarrow\rho'=m'/n-w/n=2\delta+\rho-1`.
Immediately **`\gamma'=1-\delta'-\rho'=1-\delta-\rho=\gamma`: the gap is invariant** (of course — the
duality fixes `w`). Verified:

| `\rho` | `\delta` | `\rho'` | `\delta'` | `\gamma` | `\gamma'` | locus | preserved? |
|---|---|---|---|---|---|---|---|
| 0.250 | 0.5000 | 0.2500 | 0.5000 | 0.2500 | 0.2500 | Johnson | **True** (fixed point) |
| 0.500 | 0.2929 | 0.0858 | 0.7071 | 0.2071 | 0.2071 | Johnson | **True** |
| 0.810 | 0.1000 | 0.0100 | 0.9000 | 0.0900 | 0.0900 | Johnson | **True** |
| 0.250 | 0.7500 | 0.7500 | 0.2500 | 0 | 0 | capacity | **True** |
| 0.500 | 0.5000 | 0.5000 | 0.5000 | 0 | 0 | capacity | **True** (fixed point) |
| 0.360 | 0.5200 | 0.4000 | 0.4800 | 0.1200 | 0.1200 | interior | **True** |

Johnson: `\delta=1-\sqrt\rho\Rightarrow\rho'=(1-\sqrt\rho)^2`, `\delta'=\sqrt\rho=1-\sqrt{\rho'}` ✓.
Capacity: `\delta=1-\rho\Rightarrow\rho'=1-\rho`, `\delta'=\rho=1-\rho'` ✓. So the involution
**preserves both boundaries and maps the interior band to itself**, with `(\rho,\delta)=(1/4,1/2)`
fixed on Johnson and `(1/2,1/2)` fixed at capacity.

**Is one side easier?**
- *Char 0:* perfectly symmetric — no gain (Corollary 3 is binomial-symmetric).
- *WLOG reduction:* one may always assume `m\le n/2`. This is a real if modest win at **high rate**
  (`\rho\to1`, `\delta\to0`, `m\approx n`), where the complement has `m'=\delta n\ll n`: a
  nearly-full-support problem becomes a sparse one, and the associated Vinogradov system drops from
  `m` to `n-m` variables.
- *But the hard parameter is untouched.* `w`, hence `d_0`, hence the number of constraints and the
  whole char-0 structure, is **invariant**. So neither side is intrinsically easier for the open
  (mod-`p`) part; the duality trades variables, not constraints.
- *Its real use is as a filter:* **any candidate bound on the fibre problem must be symmetric under
  `(\rho,\delta)\mapsto(2\delta+\rho-1,\,1-\delta)`.** An argument whose strength varies across this
  involution is either wrong or is not using the full structure — the same discipline as the `s\leftrightarrow d`
  self-duality already recorded in the corpus.

## 5. Ledger and scope

| item | tag |
|---|---|
| Theorem 1 (classification, `n=2^v`, all `(m,w)`) | **[THM]** — proof via `ConverseBase.vanishing_iff`; verified exhaustively at `n=16` |
| Cor. 2 (coset-exchange structure; `m<d_0\Rightarrow` no collisions) | **[THM, verified 20/20]** |
| Cor. 3 (`\Lambda=\binom{A+B}A`, `\Lambda_{\max}=\binom{n/d_0}{m/d_0}`) | **[THM, verified]** |
| dependence on `w` only through `\lfloor\log_2w\rfloor` | **[THM, verified]** (`w=2,3` and `w=4,5` coincide) |
| `\Lambda^{\mathrm{char\text-}0}\le2^{1/\gamma}`; `O(1)` at constant gap | **[THM]** |
| poly iff `\gamma\gtrsim1/\log n`; reproduces the KKH boundary | **[THM + cited]** |
| Theorem 4 (complement duality) and the parameter map | **[THM, verified exactly]** |
| Johnson & capacity preserved; `\gamma` invariant | **[THM, verified]** |
| one side of the duality is easier for the mod-`p` problem | **[NO]** — `w` invariant; only `m\le n/2` WLOG |

**Scope.** Theorem 1 is proved for `n=2^v` (the prize domain) and **all** `(m,w)`; the 2-power
hypothesis is essential — it is what makes the vanishing-sum lemma a single antipodal condition rather
than the full Conway–Jones classification. Numerical verification is exhaustive but only at `n=16`
(`m\le8`, `w\le5`); the proof is general, and the `n=16` check tests every structural prediction
including the non-divisible `\binom{A+B}A` cases. Everything here is **characteristic zero**: over
`\mathbb F_p` there are additional accidents (the entire open part of the programme), and the char-0
result says only that the *structured* part of the list is `O(1)` at constant gap.

*Artifacts:* `experiments/char0_general_mw.py`, `experiments/complement_duality.py`. Companions:
`CharZeroVacuity.lean` (`m=3,w=2`, now the case `m<d_0`), `thmL_N0_computation.md`,
`ConverseBase.lean` / `Converse.lean` (the 2-power vanishing lemma and the condensate converse).
