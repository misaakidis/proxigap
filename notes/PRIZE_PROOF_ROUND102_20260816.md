# THE PRIZE — ROUND 102: three techniques in the `u` variable, one of them a genuine improvement
**2026-08-16.** R101 forced the choice of variable: work in `u`, never in `γ`. Asked to invent
techniques there. Three, of which the first is proved, verified, and improves the programme's best
general bound for the first time since R88.

> **U1 — THE `μ_n`-INVARIANCE AND THE GAUSS-PERIOD COLLAPSE (proved, verified).**
> `z_j(u) = χ(uα^j)` for `j < n`, so **`u ↦ αu` cyclically shifts the index `j`** — and `e_s` is
> symmetric. Hence
>
> > **`e_s(z(u))` is exactly `μ_n`-invariant**, and the `u`-sum collapses:
> > **`p·N(λ) = C(n,s) + Σ_{w ∈ 𝔽_p^*/μ_n} e_s(z(w))·K(−wλ)`,  `K(x) := Σ_{v∈μ_n} χ(xv)`**
>
> — `p` terms become `(p−1)/n`, weighted by **Gauss periods**. Cauchy–Schwarz then gives
>
> > **`max_λ N ≤ C(n,s)/p + √(E/n)`** — a factor **`√n = 16`** better than R88's `√E`.
>
> **Verified**: invariance exact to `1.8×10^{−13}`; the gain measured at exactly `√n`
> (`2.8 = √8`, `4.0 = √16`); the bound holds at all four test cells, and at `(8,41,4)` it is tight
> to `6.01` against a truth of `6`.
>
> **U2 — THE MOMENTS OF `K` ARE THE ADDITIVE ENERGIES OF `μ_n`.**
> `Σ_x |K(x)|^{2k} = p·E_k^+(μ_n)`. So Hölder against `K` imports **exactly** the
> Heath-Brown–Konyagin / Shkredov bounds (`E⁺ ≪ |H|^{5/2}`) that R92 and the literature search
> identified — **the first concrete bridge from the `u`-technique to that literature.**
>
> **U3 — DROP THE CARDINALITY CONSTRAINT.** All `n+1` coefficients share the invariance, so replace
> "exactly `s`" by the generating function `∏_j(1+Tz_j(w)) = ∏_{i<h}(1 + c_i(w)T + T²)` — **a
> product of 128 real quadratics**, a form open to log-concavity, entropy and large-sieve methods
> that a single binomial coefficient is not.

---

## 1. U1, in full

For `j = 0,…,n−1`, `z_j(αu) = χ(αuα^j) = χ(uα^{j+1}) = z_{j+1}(u)` (indices mod `n`). Since `e_s`
is a symmetric function of `z_0,…,z_{n−1}`, `e_s(z(αu)) = e_s(z(u))`, hence `e_s(z(vu)) = e_s(z(u))`
for every `v ∈ μ_n`. ∎

Writing `u = wv`, `v ∈ μ_n`, `w` over coset representatives:

`Σ_{u≠0}χ(−uλ)e_s(z(u)) = Σ_w e_s(z(w))·Σ_{v∈μ_n}χ(−wvλ) = Σ_w e_s(z(w))·K(−wλ)`.

`K` is the Gauss period of the subgroup `μ_n`. Two exact moments:
`Σ_x K(x) = 0` and `Σ_x |K(x)|² = pn`, so over cosets `Σ_w |K(−wλ)|² = p − n`.

Cauchy–Schwarz, with `Σ_w |e_s(z(w))|² = (1/n)Σ_{u≠0}|e_s(z(u))|² = (pE − C(n,s)²)/n`:

> `|Σ_w e_s K| ≤ √((pE − C(n,s)²)/n)·√(p−n) ≤ p√(E/n)`, so
> **`max_λ N ≤ C(n,s)/p + √(E/n)`.**

**Measured** (invariance, and the bound against the truth):

| `(n,p,s)` | invariance error | `max_λ N` | R88 `√E` | **U1 `√(E/n)`** | gain |
|---|---|---|---|---|---|
| (8,17,4) | `2.9×10^{−15}` | 6 | 17.5 | **6.2** | 2.8 `= √8` |
| (8,41,4) | `6.0×10^{−15}` | 6 | 12.2 | **4.3** (+1.7) | 2.8 |
| (16,97,6) | `1.2×10^{−13}` | 136 | 821.6 | **205.4** | 4.0 `= √16` |
| (16,97,8) | `1.8×10^{−13}` | 198 | 1315.7 | **328.9** | 4.0 |

**At prize scale** (`h=128, s=130`, `E = 2^{322.74}` exactly):

| bound | value | short of `2^{127}` by |
|---|---|---|
| R88 `√E` | `2^{161.37}` | 34.37 bits |
| **U1 `√(E/n)`** | **`2^{157.37}`** | **30.37 bits** |
| *(the truth — crystal)* | `2^{124.15}` | — |
| *(square-root heuristic in `u`)* | `2^{125.81}` | **1.19 bits of room** |

> **The first improvement to the programme's general bound since R88** — and it is 4 bits on a
> 34-bit deficit, so it is a *technique*, not a solution. What it changes is the shape: the sum is
> now over `(p−1)/n` cosets against a **Gauss-period kernel**, which is an object with a literature.

## 2. U2, and its honest limit

`Σ_x|K(x)|^{2k} = Σ_x Σ_{v's} χ(x(v_1+…+v_k−v_{k+1}−…−v_{2k})) = p·E_k^+(μ_n)` — the `k`-fold
additive energy of the subgroup. At `k=2`, Heath-Brown–Konyagin/Shkredov give
`E⁺(μ_n) ≪ n^{5/2}`, so `‖K‖_4^4 ≤ C·p·n^{3/2}`.

**But plain Hölder does not beat Cauchy–Schwarz here.** For `f = e_s(z(·))` spread across the
`N = (p−1)/n` cosets, `‖f‖_{4/3}/‖f‖_2 ≈ N^{1/4}`, and the `L^{4/3}/L^4` route wins only if
`N < p/(Cn^{3/2})`, i.e. `C√n < 1` — false. **Hölder helps only if `f` is concentrated**, which is
not known and would itself be a structural theorem.

Recorded as a bridge with a checked obstruction, not as a technique that works.

## 3. U3, proposed

`∏_{j<n}(1+Tz_j(w)) = ∏_{i<h}(1 + c_i(w)T + T²)`, `c_i = 2cos(2π wα^i/p)` — **128 real quadratic
factors**, all `μ_n`-invariant as a family. Working with the whole generating function instead of
one coefficient:

- replaces the exact constraint `|S| = s` by a smooth weight at polynomial cost (a standard
  Chernoff/contour trade);
- exposes a **product structure**, where `log|∏|= Σ_i log|1+c_iT+T²|` is a sum of 128 terms — the
  natural input for entropy, log-concavity, or large-sieve arguments;
- and the `c_i(w)` are the coordinates of a **line in the 128-torus** (`w ↦ (wα^i/p mod 1)_i`), so
  equidistribution/discrepancy technology (Erdős–Turán, Koksma) applies to the product directly,
  which it does not to a binomial coefficient.

Untested.

## 4. Fences

U1 is proved (two lines) and its verification is exact-to-floating-point at four cells, with the
`√n` gain matching to two digits; the prize-scale figure uses R88's exact same-`d` formula for `E`,
which is itself exact only under the no-short-vector condition R88 §1 fences. The Cauchy–Schwarz
step is lossy in the obvious way — it discards all correlation between `f` and `K`, which is where
the remaining 30 bits live. U2's obstruction computation assumes `f` spread; I did not test whether
`f` is in fact spread, and that is a cheap experiment worth running before U2 is dismissed. U3 is a
proposal with no computation behind it. **The bound is still 30 bits short, and the prize is not
proved.**
