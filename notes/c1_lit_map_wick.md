# Lit map — theorems for `W(m)=E₄(π₁^m)` (post Soft fingerprint)

*2026-07-24. After Soft = unique dens≥6 `W(m)>2.2` cell; object = pure Gauss
ladder on M. C1 [OPEN].*

**Yes, search now.** Soft microscopy is past diminishing returns; the load-bearing
object is

```text
π₁(ξ) = Σ_{a∈μ_n} ψ(ξ·(a,a²)),   ξ∈M ⊂ 𝔽_p²,
W(m)  = E₄( 1_M · π₁^m / m! ).
```

Target: `W(m)≤2.2` for dens≥6 off Soft (finite Soft check OK).

**Stratification (emp mid ops≤2e8):** index≥4 already `W≲1`; Soft danger
is index=3 only (`c1_index_W_stratify.md`). Lift is `Δ_amp=E₄¹−W`
(`c1_lift_margins.md`).

---

## 1. Search queries (priority order)

| # | query / topic | why it matches |
|---|---|---|
| **A** | fourth power mean of **two-term** exponential sums `Σ_a e((ma²+na)/p)` | our `π₁` is the **subgroup** restriction of that sum |
| **B** | moments of **subgroup** exponential sums / `Σ_{x∈μ_n}` | Soft danger class = small index `(p−1)/n` |
| **C** | Katz–Deligne / Artin–Schreier sheaves for `ψ(ux+vx²)` on subgroups | Weil input already in Newton maj notes; need **powers** `π₁^m` |
| **D** | additive energy / 4-linear forms of `|G|^m` or phase fields | `W` is normalized Wick of `π₁^m` |
| **E** | Stickelberger / Herbrand–Ribet / Bernoulli | cyclotomic analogy only; **73 regular** — Soft ≠ irregular |
| **F** | Boolean / cube hypercontractivity, Serfling U-stats | parallel primal attack on fibre `G` (not Gauss `W`) |

Skip for now: further Soft phase gadgets; HR as Soft mechanism.

---

## 2. Closest existing literature (from sweep)

**Near (A):** Zhang et al. on **fourth power means** of two-term / quadratic Gauss
sums — exact or asymptotic identities for
`Σ_m |Σ_a e((ma²+na)/p)|^4`. That is the **full** `𝔽_p^×` sum, not `μ_n`.
Our `π₁` is the same phase with `a` restricted to an index-`d` subgroup.
→ Look for **restricted / incomplete** variants, or complete and pull back via
characters trivial on `μ_n` (orthogonal projection onto `μ_n`-invariants).

**Near (B):** double character sums over subgroups (e.g. Shparlinski-type
`Σ_{λ∈G} χ(·)`). Useful for bounds when `|G|` is not tiny; Soft has
`|μ_n|=24`, `p=73` — tiny absolute, moderate relative.

**Near (C):** Katz GKM / Kloosterman sheaves / Deligne equidistribution —
right **language** for moments of exponential sums as sheaf Frobenius traces.
Our sum is Artin–Schreier–Witt / quadratic phase on a **torus subgroup**, not
standard Kloosterman. Need the sheaf for
`ξ ↦ π₁(ξ)` or `ξ ↦ π₁(ξ)^m` on `𝔾_m×𝔾_m` or on M.

**Near (D):** additive energy in `𝔽_q^d` via Fourier — formally identical to
`S₄`, but usually for indicators, not for Gauss-sum fields.

**Not Soft:** Herbrand–Ribet (73 regular). Irregular primes in-band (e.g. 353)
sit in FALSE chamber.

---

## 3. Conjecture shapes to hunt / mint

1. **(W-bound).** For `n|(p−1)`, `m ≤ n/2`, dens≥6,
   `W(m) ≤ 2 + o(1)` as `p→∞` with `n/p→0`, except a thin arithmetic
   family containing `(24,73)`.

2. **(Index).** If `(p−1)/n ≥ 4`, then `W(m)≤2.2` for all dens≥6 `m`
   (emp on scan; prove).

3. **(Completion).** Express `π₁` via full Gauss sums + characters of
   conductor dividing index; reduce `W` to known fourth-moment identities
   plus error from nontrivial characters on the quotient `𝔽_p^×/μ_n`.

---

## 4. Practical next reads

1. Zhang / Li–Xu papers on fourth power mean of two-term exponential sums
   (complete identities — steal method, add subgroup restriction).
2. Katz, *Gauss Sums, Kloosterman Sums, and Monodromy Groups* — sheaf for
   `ψ(ax+bx²)`.
3. Washington *Cyclotomic Fields* / Stickelberger — only if completion (3)
   needs Bernoulli–Gauss relations.
4. Keep U-stat/HC cube track as **backup** if Gauss `W` stalls.

---

## 5. Status

| item | status |
|---|---|
| Soft object identified as `W(m)` | **[EMP]** |
| lit search warranted | **yes, now** |
| HR explains Soft | **no** (73 regular) |
| closest classical tool | fourth-moment of two-term exp sums + subgroup restriction |

C1 [OPEN].
