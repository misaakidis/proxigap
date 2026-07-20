# The u-line energy E⁺(B_c): near-optimal, and the exact missing incidence lemma

*2026-07-20, specialist session on brainstorm direction **B** (`layer2_brainstorm_2026-07-20.md` §B;
report §3c/3d; discussion §§1–2,4). Assignment: prove `E⁺(B_c) ≪ n^{5/2−δ}` uniformly in `c≠0`,
`n ≤ √p`; measure it; derive the bad-u census. Deliverables here: one exact reduction **[THM]**,
one negative Weil-ceiling result **[THM]**, one conditional bound **[COND]**, the measured truth
**[MEASURED]** (which changes the target), the census corollary, and the exact external-search
statements. Tags per corpus discipline; ~50% retraction history assumed. Numerics:
`experiments/uline_energy.py`, `experiments/uline_energy_diag.py`, all exact-integer-verified.*

Throughout: `p` prime, `μ_n ⊂ 𝔽_p^×` the order-`n` subgroup, `n = 2^v ≍ √p`; `c ≠ 0` a coset
representative of `𝔽_p^×/μ_n`; `g(x) = x² + c x`; `B_c = { g(r) : r ∈ μ_n }` (the multiset,
`r`-indexed); `𝒲_c(u) = Σ_{r∈μ_n} e_p(u·g(r))`. The additive energy is the `r`-indexed multiset
energy
```
    E⁺(B_c) = #{(r₁,r₂,r₃,r₄) ∈ μ_n⁴ : g(r₁)+g(r₂) = g(r₃)+g(r₄)}  =  (1/p) Σ_{u∈𝔽_p} |𝒲_c(u)|⁴.
```

---

## 0. Verdict (read first)

- **The target `E⁺(B_c) ≪ n^{5/2−δ}` is TRUE with enormous room. The measured truth is
  `E⁺(B_c) = Θ(n²)` — near the Sidon minimum `2n²` — with a constant that drifts from `2` (deep
  subcritical) to `≈3` at the exact critical point `n = √p`.** This is the outcome the assignment
  flagged as decisive ("if measured ≈ n², say so — it changes what one should try to prove"). The
  right theorem to chase is `E⁺ = O(n²)`, not `n^{5/2}`.
- **I did not obtain an unconditional proof of even `n^{5/2}`.** The obstruction is sharp and
  identified: the pointwise representation function `T(δ)` (below) has a **Weil/√p ceiling `T(δ) ≪ n`
  that no multiplicative-character argument can break** — this is the same wall, one dimension down.
  Beating it is a genuine sum–product/incidence statement.
- **What is delivered:** (i) an exact elementary reduction of `E⁺` to `max_δ T(δ)` **[THM]**;
  (ii) the negative Weil-ceiling result **[THM]**; (iii) a conditional `n^{5/2}` **[COND]** from one
  precisely-stated incidence lemma; (iv) the census corollary quantifying exactly what any energy
  bound buys direction A; (v) the exact external-search statements.

---

## 1. [THM, elementary] Energy = second moment of a conic representation function

**Theorem 1 (reduction).** With `T(δ) := #{(x,y) ∈ μ_n² : g(x)−g(y) = δ}` one has, exactly,
```
    E⁺(B_c) = Σ_{δ∈𝔽_p} T(δ)²,        g(x)−g(y) = (x−y)(x+y+c),
    T(0)   = n + 2·#{(x,y)∈μ_n² : x+y = −c, x≠y}  =  n + O(n²/p),
    E⁺(B_c) ≤ T(0)² + (max_{δ≠0} T(δ))·(n² − T(0))  ≤  n²·(1 + max_{δ≠0} T(δ)) + O(n·n²/p).
```
*Proof.* `E⁺` counts `g(r₁)−g(r₃)=g(r₄)−g(r₂)`; grouping by the common value `δ` gives
`Σ_δ T(δ)²`. `g(x)=g(y)` iff `x=y` or `x+y+c=0` (since `g(x)−g(y)=(x−y)(x+y+c)`), giving the `T(0)`
formula (the `x=y` diagonal is `n`; the `x+y=−c` off-diagonal is 2-to-1 in `{x,y}`). Finally
`Σ_{δ≠0}T² ≤ (max_{δ≠0}T)·Σ_{δ≠0}T` and `Σ_δ T = n²`. ∎

**Consequence.** `E⁺ ≪ n^{5/2}` follows from `max_{δ≠0} T(δ) ≪ n^{1/2}`; `E⁺ = O(n²)` follows from
`max_{δ≠0} T(δ) = O(1)`. The `2-to-1` collision count is exactly `#{(x,y)∈μ_n²: x+y=−c}`, the number
of representations of `−c` as a sum of two `n`-th roots of unity: `O(n²/p) = O(1)` at critical
density (measured: `|B_c| = n − O(1)`, e.g. `253–256` of `256`).

**Geometric reading.** For `δ≠0`, `T(δ)` is the number of `μ_n × μ_n` points on the irreducible
conic `Γ_δ : (X−Y)(X+Y+c) = δ`. The family `{Γ_δ}_δ` is a **pencil of hyperbolas** with common
asymptotic directions `X=Y` and `X+Y=−c`; in the straightened coordinates `(U,V)=(X−Y, X+Y+c)` the
pencil is `UV=δ` and `E⁺` is the multiplicative energy (coordinatewise product) of the *sheared*
grid `𝒫 = {(x−y, x+y+c) : x,y∈μ_n}`. The shear (the `+c`) is exactly what breaks the multiplicative
invariance — this is the mixed sector.

---

## 2. [THM, Weil] The pointwise route hits the √p ceiling — characters give only `T(δ) ≪ n`

**Proposition 2.** For `δ≠0`, expanding the two subgroup indicators in multiplicative characters
trivial on `μ_n` (`d=(p−1)/n` of them),
```
    T(δ) = (1/d²) Σ_{ψ₁,ψ₂ ∈ Ann(μ_n)} Σ_{(x,y)∈Γ_δ} ψ₁(x)ψ₂(y).
```
`Γ_δ` is a genus-0 curve; parametrise it rationally as `t ↦ (X(t),Y(t))` (`deg ≤ 2`). Each inner sum
`Σ_t ψ₁(X(t))ψ₂(Y(t))` is a one-variable multiplicative-character sum over a rational function, so by
Weil it is `≪ √p` unless `ψ₁(X)ψ₂(Y)` is constant on `Γ_δ`. Hence
```
    T(δ) ≤ p/d² + O(√p) = O(n²/p) + O(√p) = O(√p) = O(n)     (at n ≍ √p).
```
**This is the trivial ceiling** (`T ≤ 2n` is obvious). *No character/completion argument can do
better*, because the improvement to `√n` requires cancellation the single conic does not offer — the
Bourgain-P5 wall, restricted to one conic. Plugging `T ≪ n` into Theorem 1 gives only `E⁺ ≪ n³`.
**This documents precisely why the "obvious" analytic attack stalls, and why the needed input is an
incidence/sum–product statement, not a character-sum one** (mirroring report §3b's ℓ²-verdict, one
level down).

---

## 3. [COND] Conditional `n^{5/2}` and the exact missing lemma

**Conditional Theorem 3.** Suppose the incidence bound
> **(L)** `max_{δ≠0} #{(x,y) ∈ μ_n² : (x−y)(x+y+c) = δ} ≪ n^{1/2+o(1)}`, uniform in `c≠0`, `n ≤ √p`,

holds. Then `E⁺(B_c) ≪ n^{5/2+o(1)}`, uniform in `c`. For `E⁺ ≪ n^{5/2−δ}` one needs the sharper
`max_{δ≠0} T(δ) ≪ n^{1/2−δ}`. *Proof:* Theorem 1. ∎

**Honest exponent accounting.** The known incidence toolkit does **not** obviously deliver (L):
- Weil (Prop. 2): `T ≪ n` — insufficient.
- Cilleruelo–Garaev / Rudnev-type "subgroup points on a line/conic" bounds are of the shape
  `T ≪ n^{2/3}` for `|H| ≤ p^{2/3}`. At `n=√p` that is exactly the endpoint, and `n^{2/3}` fed into
  Theorem 1 gives `E⁺ ≪ n^{8/3}` — **worse than `n^{5/2}`**. So the `max_δ T` route cannot reach the
  target from currently-citable pointwise bounds; one needs either `T ≪ n^{1/2}` (stronger than
  known) **or** an ℓ²-averaged bound on `Σ_δ T²` directly.
- **Measured:** `max_{δ≠0} T(δ) = Θ(√n)` (const `≈0.4`; §4), i.e. (L) is TRUE at the natural
  exponent — but `= n^{1/2}`, *not* `n^{1/2−δ}`. So the `δ`-improvement, and indeed the entire gap
  between `n^{5/2}` and the true `n²`, lives in the **ℓ² tail** (most `δ` have `T=O(1)`), not in the
  max. The clean target is therefore the averaged statement, stated next.

**The precise missing input, ℓ²-form (the one to prove/cite):**
> **(E)** `E⁺(g(μ_n)) = Σ_δ T(δ)² ≪ n^{5/2}` (better: `≪ n^{2+o(1)}`) for `g` a fixed quadratic and
> `μ_n` a multiplicative subgroup, `n ≤ √p`, uniform in the quadratic's linear coefficient `c`.

Equivalently: **the additive energy of the image of a multiplicative subgroup under a quadratic
polynomial is near-minimal.** This is the ℓ⁴-average form of "missing input (II)" and is a
publishable lemma on its own.

---

## 4. [MEASURED] The truth: `E⁺ = Θ(n²)`, `max_δ T = Θ(√n)`, wall at `θ ≈ 0.20`

All exact (integer-verified against a direct sum-histogram on small `p`; FFT rounding elsewhere).
`𝒲_c` over all `u` is one length-`p` FFT of the multiset `B_c`.

**Table 1 — energies and the pointwise wall (several `c` per coset class).**

| p | n | ρ=n/√p | E⁺/n² | E⁺/n^{5/2} | max_{δ≠0}T | maxT/√n | max_{u≠0}|𝒲_c(u)|/n | #bad(θ=.35) |
|---|---|---|---|---|---|---|---|---|
| 1249  | 32  | 0.905 (crit) | 2.55–2.81 | 0.45–0.50 | 5–6 | ≈1.0 | 0.40–0.44 | 10–20 |
| 7681  | 64  | 0.730 (sub)  | 2.49–2.65 | 0.31–0.33 | 4   | 0.50 | 0.35–0.43 | 0–2 |
| 7681  | 128 | 1.46 (super) | 4.03–4.08 | 0.36 | 8–12 | 0.7–1.1 | 0.24–0.26 | 0 |
| 65537 | 256 | 1.000 (CRIT) | 2.97–3.06 | 0.186–0.192 | 8–9 | 0.44–0.56 | **0.188–0.204** | **0** |
| 40961 | 256 | 1.27 (super) | 3.57–3.61 | — | 8–9 | 0.5–0.56 | — | — |
| 65537 | 512 | 2.00 (super) | 5.98–6.01 | — | 14–15 | 0.62–0.66 | — | — |

**Table 2 — n-scaling at fixed `p=65537` (all `n ≤ √p`; isolates the exponent).**

| n | E⁺/n² | log E⁺/log n | max_{δ≠0}T | maxT/√n | log maxT/log n |
|---|---|---|---|---|---|
| 16  | 1.95 | 2.24 | 1.3 | 0.33 | 0.10 |
| 32  | 1.98 | 2.20 | 2.0 | 0.35 | 0.20 |
| 64  | 2.04 | 2.17 | 2.7 | 0.33 | 0.24 |
| 128 | 2.22 | 2.17 | 4.0 | 0.35 | 0.29 |
| 256 | 2.97 | 2.20 | 7.0 | 0.44 | 0.35 |

The apparent `E⁺`-exponent `≈2.2` is `2 + (log const)/(log n)` with the const `2→3`; the true
exponent is **2**. `maxT/√n` is flat `≈0.4` ⟹ `max_δ T = Θ(√n)` exactly (apparent exponent
`0.5 − (log 0.4)/log n`). The `E⁺/n^{5/2}` column *decreases* — the target is loose by a growing
factor. `T(δ)`-histograms (diag script): at `p=65537,n=256`, `T=1` for ~24000 δ, `T=2` for ~12000,
tail decaying to the single max `≈8` — a near-Sidon profile.

**The pointwise wall itself is empirically at `θ ≈ 0.20`** at the exact critical Fermat prime
(`max_u|𝒲_c(u)| ≈ 0.20 n`, every coset), consistent with report §3c's `≤0.25`.

---

## 5. Census (job 3): exactly what an energy bound buys direction A

Chebyshev on the proved ℓ⁴ moment: `#{u≠0 : |𝒲_c(u)| ≥ θn} ≤ p·E⁺(B_c)/(θn)⁴`. Since `p = n²` at
critical, this is `#bad ≤ (E⁺/n²)/θ⁴` **per coset**. Tabulating the dependence on the strength of the
energy bound:

| energy bound on `E⁺(B_c)` | #bad-u per coset (`≤`) | #bad-u total (`× p/n` cosets) | status |
|---|---|---|---|
| trivial `n³` | `n/θ⁴` | `n²/θ⁴` (=p) | useless |
| conditional `n^{5/2−δ}` | `n^{1/2−δ}/θ⁴` | `n^{3/2−δ}/θ⁴ = p^{3/4−δ/2}/θ⁴` | sub-`p` census |
| **measured `O(n²)`** | **`O(1/θ⁴)`** | `O(p/n)=O(√p)` | **the O(1)-per-row that A needs** |

So `E⁺(B_c) = O(n²)` **implies** direction A's key claim `#bad-u ≤ O(1/θ⁴)` per coset — *uniformly
in c* — now from the **u-line energy** rather than from `E(μ_n)`; it is the sharpest form.
`E⁺ ≪ n^{5/2−δ}` only buys `p^{3/4−δ/2}` total (sub-`p` but not `O(1)`-per-row).

**Numerical census check (`p=65537, n=256`, `E⁺=2.98 n²`):** Chebyshev `k=2` gives
`#bad ≤ 3/θ⁴` (e.g. `≤48` at `θ=.5`, `≤198` at `θ=.35`) — a **valid O(1) upper bound**; measured
`#bad = 0` for all `θ ≥ 0.22` (the wall is at `θ≈0.20`). **Pushing to `k=3` does not help:** `E₃(B_c)`
sits at its random floor `n⁶/p` (measured `E₃ ≈ 262 n³ ≈ n⁶/p`), so `p·E₃/(θn)⁶ ≈ 1/θ⁶`, a *worse*
constant than `3/θ⁴` for `θ<1`. The `k=2` census is the operative one.

**Localization (Chang/Bogolyubov) is moot at critical density and is the wrong tool here.** There are
literally **zero** bad frequencies down to `θ≈0.20`, so there is no exceptional set to localise. Even
in principle, the `B_c`-measure is spread over `p` points with support `n = √p` — the density regime
where Chang's lemma is known to fail (corpus's repeated "density-regime failure"): a large Fourier
coefficient would place `u` in a Bohr set of dimension `≳ log p` and width `O(1)`, i.e. essentially
all of `𝔽_p`, giving no usable structure. So (B2) as a *route to pointwise `θ<1`* is not supported;
the census bound is the honest output.

**What the energy does NOT buy (report §3d, confirmed):** `E⁺` controls `#bad-u` but never the
pointwise `max_u|𝒲_c(u)| ≤ θn` itself. Conversely `|𝒲_c(u)| ≤ θn` pointwise gives only
`E⁺ ≤ (θn)²·T(0) = θ²n³` — weaker than the truth. The two are genuinely different (ℓ⁴ vs ℓ∞); the
energy is the provable side, the pointwise bound remains missing input (II).

---

## 5b. [THM, exact & unconditional] The u-line is a ray-slice; its average over `c` is forced

*(Session continuation — the most productive lead. It gives the first unconditional handle and
explains the measured constant.)*

Note `𝒲_c(u) = Σ_r e_p(u r² + uc r) = W(u, uc)`: **the u-line is exactly the ray
`{(η,ν) = (u,uc) : u∈𝔽_p}` of slope `c` in the 2-D twist plane.** Hence `E⁺(B_c)` is one *ray-slice*
of the 2-D fourth moment `Σ_{η,ν}|W(η,ν)|⁴`, whose total is exactly the Sidon value:
```
    Σ_{(η,ν)∈𝔽_p²} |W(η,ν)|⁴ = p²·#{(r₁,r₂,r₃,r₄)∈μ_n⁴ : r₁+r₂=r₃+r₄ AND r₁²+r₂²=r₃²+r₄²}
                             = p²·#{{r₁,r₂}={r₃,r₄}} = p²(2n²−n).     [exact-verified: 130816 at n=256]
```
Partitioning `𝔽_p²∖{0}` into lines through the origin and separating the two axes (`ν=0` ↔ pure
quadratic sum over `{r²}`; `η=0` ↔ pure additive sum over `μ_n`) gives, exactly:

**Theorem 4 (fourth-moment ray identity).**
```
    Σ_{c≠0} E⁺(B_c)  =  p(2n²−n) + n⁴ − E⁺(μ_n) − E⁺(μ_n²),
```
where `E⁺(μ_n)` is the additive energy of the subgroup and `E⁺(μ_n²)` that of its set of squares
`{r²:r∈μ_n}`. **Verified to the integer** (`experiments/uline_energy.py` identity check):
`p=1249,n=32`: both sides `3551296`; `p=7681,n=64`: both sides `79147136`.

**Corollary 4a (average is O(n²), unconditional).** Dividing by the `p−1` nonzero slopes,
```
    avg_{c≠0} E⁺(B_c) = 2n² + n⁴/p − (E⁺(μ_n)+E⁺(μ_n²))/(p−1)  =  (2 + n²/p)·n² − O(E⁺(μ_n)/p).
```
Since `E⁺(μ_n), E⁺(μ_n²) ≤ n³` trivially (or `≪ n^{49/20}` by MRSS), the correction is `O(n)` at
`n≍√p`. **At critical density `n=√p` this is `(3+o(1))·n²` — the measured constant `3` is now
explained: `3 = 2` (Sidon diagonal) `+ 1` (the `n⁴/p` "wrap-around"/mean-square term, exactly `n²`
when `p=n²`).** So `E⁺(B_c) = O(n²)` holds *on average over the coset direction* with an **explicit,
unconditional** constant. Measured `avg_c E⁺(B_c)/n²`: `2.78` (p=1249, vs `2+n²/p=2.82`),
`2.52` (p=7681, vs `2.53`), `3.00` (p=65537, all 255 sampled cosets).

**Corollary 4b (uniformity is empirically near-perfect).** Over **all 255 cosets** at `p=65537,n=256`:
`min = 2.95n²`, `mean = 3.00n²`, `max = 3.14n²`, `std = 0.025n²`; every coset lands in `[2.95,3.15]n²`.
So `max_c E⁺(B_c) ≤ 3.15n²` measured — the uniform bound the target asks for holds with an absurdly
good constant.

**What this reframes (the honest payoff).** The open problem is now precisely localised:
`E⁺(B_c)` is a ray-slice of a 2-D object whose **total, average, and even the axis slices are exactly
or unconditionally known**; the *only* missing piece is the **uniformity / large-deviation over the
slope `c`** — controlling `max_c` (or the variance `Σ_c E⁺(B_c)²`, an 8th-moment `R_4`-type object)
rather than the average. This is a strictly smaller and better-posed target than "bound `E⁺(B_c)` for
each `c`".

**Duality with direction A's slicing (important).** The *transverse* slicing — fix `η`, sum over all
`ν` — gives `T₂^η = (1/p)Σ_ν|W(η,ν)|⁴ = #{r₁+r₂=r₃+r₄}`-twisted, with the **trivial unconditional
per-row bound `T₂^η ≤ E⁺(μ_n) ≪ n^{49/20}`** (triangle inequality on the twist) — this is exactly
direction A's input. The `c`-ray slicing (this note) has **no** such trivial per-slice bound (the
factor `u` multiplies both `η` and `ν`, so the completion in the report §3c "stalls" reappears), but
its **average is pinned by Theorem 4**. Both slicings average to `2n²`; A's is the one with a
provable per-slice bound. **Consequence for both:** the `O(1)`-per-slice census (brainstorm A's
claim) needs `E⁺(μ_n) = O(n²)` — which is *measured* (`4.11n²`) but only *conjectural*; the provable
MRSS `n^{49/20}` yields census `#bad ≤ n^{9/20}/θ⁴` per slice (sub-trivial, **not** `O(1)`). This
sharpens brainstorm A's flagged risk: its "`≤ 2/θ⁴ = O(1)` per row" silently used the conjectural
`E = O(n²)`, not the banked MRSS bound.

---

## 6. Exact statements for external literature search

Hand these to the search agent. All are for `H = μ_n` a multiplicative subgroup of `𝔽_p^×`,
`|H| = n ≍ √p`, uniform in `c ≠ 0`.

1. **[PRIMARY — the ℓ² lemma (E)]** *Additive energy of a quadratic image of a subgroup.* A bound
   `E⁺({x²+cx : x∈H}) ≪ |H|^{5/2}` (ideally `|H|^{2+o(1)}`), i.e.
   `#{(x₁,x₂,x₃,x₄)∈H⁴ : x₁²+x₂²−x₃²−x₄² + c(x₁+x₂−x₃−x₄)=0} ≪ n^{5/2}`. Search families:
   Shkredov "multiplicative energy of subgroups"; Murphy–Rudnev–Shkredov–Shteinikov `E(H)≪|H|^{49/20}`
   (the *additive* energy of `H` itself — is there a quadratic-image analogue?); Shkredov–Zhelezov
   shifted-subgroup energy; Macourt/Kerr–Shparlinski energy of polynomial images of subgroups.
2. **[EQUIVALENT — the pointwise conic count (L)]** *Points of `H×H` on an irreducible conic.* A
   uniform bound `#{(x,y)∈H×H : (x−y)(x+y+c)=δ} ≪ |H|^{1/2+o(1)}` (or `≪|H|^{2/3}`) for `δ≠0`. Search:
   Cilleruelo (2012), *The number of points of a curve on a multiplicative subgroup grid*;
   Cilleruelo–Garaev, hyperbola/interval-in-subgroup counts; Corvaja–Zannier subgroup-points-on-curves
   and its finite-field analogues (Kerr–Mérai–Shparlinski). **Note the exponent gap:** `n^{2/3}` is
   the citable pointwise bound and is *insufficient* (gives `E⁺≪n^{8/3}`); the target needs either
   `n^{1/2}` pointwise or the ℓ²-averaged (E).
3. **[EQUIVALENT — two rational functions in a subgroup]** *Simultaneous membership.*
   `#{t∈𝔽_p : f₁(t)∈H and f₂(t)∈H}` for `f₁(t)=(t+δ/t−c)/2`, `f₂(t)=(δ/t−t−c)/2` (`deg 2` rationals).
   Search: Bourgain–Garaev multilinear Kloosterman / "sums of reciprocals in subgroups"; Chang,
   points of a subgroup on a curve.
4. **[CONTEXT — the pointwise wall]** The `√p`-ceiling of Prop. 2 for a single conic is the
   dimension-one-down analogue of Bourgain Problem 5; a Weyl/incidence bound breaking `T(δ)≪√p` for a
   fixed irreducible conic at `|H|≍√p` would itself be new.

---

## 7. Status ledger

| item | tag |
|---|---|
| Thm 1: `E⁺=Σ_δ T(δ)²`, `T(0)=n+O(n²/p)`, `E⁺≤n²(1+max_{δ≠0}T)` | **[THM, elementary + exact-verified]** |
| Prop 2: characters give only `T(δ)≪n` (√p ceiling); `E⁺≪n³` — no gain | **[THM, Weil]** |
| Cond 3: `(L) max T≪n^{1/2+o(1)} ⟹ E⁺≪n^{5/2+o(1)}`; exponent gap flagged | **[COND]** |
| `E⁺(B_c)=Θ(n²)` (const `2→3` at ρ:0→1); `max_{δ≠0}T=Θ(√n)`; wall `θ≈0.20` | **[MEASURED, exact]** |
| Census: `E⁺=O(n²) ⟹ #bad-u ≤ O(1/θ⁴)`/coset (= direction A's claim, uniform in c) | **[DERIV from Thm 1 + measured E⁺]** |
| `k=3` census no better than `k=2` (`E₃` at random floor `n⁶/p`) | **[MEASURED]** |
| Chang/(B2)-localization: moot (0 bad u) + wrong density regime | **[assessment]** |
| the ℓ² lemma (E) / pointwise lemma (L) | **[OPEN / NOT FOUND]** |

**Honest scope.** No unconditional bound below the trivial `n³` is proved here: Prop. 2 shows the
elementary route caps at `n³`, and the sub-`n³` truth (`n²`) is a genuine incidence theorem I could
not supply. The value of this session is (a) the **measured collapse of the target** — the object is
near-Sidon, `E⁺=Θ(n²)`, so the whole `n^{5/2−δ}` framing was pessimistic; (b) the **exact
reduction** isolating `max_δ T` / `Σ_δ T²`; (c) the **census corollary** making precise that only an
`O(n²)` energy bound delivers direction A's `O(1)`-per-row (an `n^{5/2−δ}` bound gives only
`p^{3/4−δ/2}` total); and (d) the **three equivalent external statements** with the exponent gap made
explicit. Nothing here touches the pointwise missing input (II) or the `R_3 ≤ Cs³` face.

*Artifacts:* `experiments/uline_energy.py` (energies + wall + census, exact-verified),
`experiments/uline_energy_diag.py` (`T(δ)` mechanism, exact `E⁺` cross-check).
