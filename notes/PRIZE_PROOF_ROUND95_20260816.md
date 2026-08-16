# THE PRIZE — ROUND 95: the syndrome route is the rational normal curve, and it terminates at unique decoding
**2026-08-16.** Candidate (d) — R86 §5's syndrome/hole reformulation — pushed. It yields a clean
geometric identification, a three-line re-derivation of [BCIKS20]'s dichotomy, and an exact
diagnosis of where it stops. The last of the four candidates is now placed.

> **A. THE SHALLOW SYNDROMES ARE THE RATIONAL NORMAL CURVE'S SECANTS.** For `𝒞 = RS[𝔽,μ_n,k]` the
> dual is the degrees `1..n−k` (R89), so the parity-check column at `x` is the **moment curve**
> point `v(x) = (x, x², …, x^{n−k})`. A syndrome is shallow (`≤ t` errors) iff it lies in the span
> of `t` such points:
>
> > **`Syn_t = ⋃_{E ⊆ μ_n, |E|=t} span{v(x) : x ∈ E}`** — the `t`-th secant variety of the
> > rational normal curve, **restricted to nodes on `μ_n`.**
>
> **B. HENCE A MATRIX-PENCIL ARGUMENT, AND [BCIKS20]'S DICHOTOMY IN THREE LINES.** `σ_j =
> Σ_{x∈E} e_x x^j` satisfies a linear recurrence of order `t`, so its Hankel matrix has rank `≤ t`.
> `H(σ₁+γσ₂) = H(σ₁) + γH(σ₂)` is a **pencil**, each `(t+1)×(t+1)` minor is a polynomial in `γ` of
> degree `≤ t+1`, so:
>
> > **either some minor is not identically zero — and then at most `t+1` values of `γ` are close —
> > or the pencil is degenerate and the whole line is.**
>
> That is the proximity-gap dichotomy, and it explains two things the literature states as facts:
> **why the error is exactly linear in `n`** (it is a minor's degree) and **why Lemma 4.16's floor
> `⌊δn⌋/|𝔽|` is sharp** ([BCIKS20] Remark 1.1).
>
> **C. AND EXACTLY WHERE IT DIES.** A `(t+1)×(t+1)` Hankel submatrix needs `2t+1 ≤ n−k` terms, i.e.
>
> > **`δ ≤ (1−ρ)/2` — the unique-decoding radius, to the coordinate.**
>
> Beyond it the syndrome sequence **runs out of terms**, the rank condition becomes vacuous, and
> all that remains is the arithmetic constraint "nodes in `μ_n`". **Verified:** at `m = n−k = 4`,
> the bound holds at `t = 0, 1` and is exceeded immediately at `t = 2` (measured 6 against `t+1=3`).
>
> **D. SO CANDIDATE (d) IS DOMINATED.** It terminates at `0.25`, below Johnson's `0.2929`.

---

## 1. The identification

R89 fixed the dual: `𝒞^⊥ = {(x·g(x)) : deg g < n−k}`, so the syndrome of an error `e` is
`σ_j = Σ_x e_x x^j`, `j = 1..n−k`. An error of weight `t` supported on `E` gives
`σ = Σ_{x∈E} e_x v(x)` with `v(x) = (x,…,x^{n−k})` — **the moment curve**, i.e. the rational normal
curve. Therefore:

> `γ` is **good** ⟺ its syndrome coset is **deep** ⟺ `σ(γ) ∉ Syn_{δn}` ⟺ **`σ(γ)` is not in the
> span of any `δn` moment-curve points with nodes on `μ_n`.**

This is the cleanest statement of the hole condition the programme has, and it connects the prize
to a classical object: `Syn_t` is the `t`-th secant variety of the rational normal curve, cut down
to `μ_n`-nodes. Two consequences immediately:

- **the algebraic part is understood** — secants of the rational normal curve are the classical
  Hankel determinantal varieties (Prony, Berlekamp–Massey);
- **the hard part is arithmetic** — the nodes must lie on a multiplicative subgroup, which is the
  same constraint that R85/R91 reached from the other side.

## 2. The pencil argument

`H(σ)` Hankel from `(σ_1,…,σ_m)`, `m = n−k`. Shallow at weight `t` ⟹ the sequence obeys an
order-`t` recurrence ⟹ `rank H(σ) ≤ t`. Since `σ(γ) = σ₁ + γσ₂` and `H` is linear,

`H(σ(γ)) = H(σ₁) + γH(σ₂)` — a matrix pencil.

`rank ≤ t` ⟺ every `(t+1)×(t+1)` minor vanishes. Each is a determinant of a matrix affine in `γ`,
hence a polynomial of degree `≤ t+1`. So the bad set is contained in one polynomial's zero set
unless that polynomial is identically zero:

> **`#{γ : σ(γ) shallow} ≤ t+1`, or every `(t+1)`-minor vanishes identically.**

**Why this is worth having.** [BCIKS20] Thm 1.4 gives `ε_mca ≤ n/|𝔽|` below unique decoding and
Remark 1.1 shows `q·ε` cannot be sublinear in `n`. The pencil argument gives `(t+1)/|𝔽| ≈ δn/|𝔽|`
— **the same linear-in-`n` shape, with the linearity explained as the degree of a minor**, and
matching Lemma 4.16's floor `⌊δn⌋/|𝔽|` to within 1. The sharpness is not a coincidence; it is a
degree count.

## 3. Where it dies, and a correction

I first wrote the validity condition as `t ≤ m/2` and the measurement refuted it. The correct
condition is that a `(t+1)×(t+1)` Hankel submatrix must **exist**, which needs `2(t+1)−1 = 2t+1`
terms:

> **`2t+1 ≤ n−k`, i.e. `δ ≤ (1−ρ−1/n)/2` — unique decoding.**

Measured at `p=17, n=8, k=4` (`m=4`, so the bound is valid only for `t ≤ 1`), maximum over 400
random pairs:

| `t` | regime | max #close `γ` | bound `t+1` | |
|---|---|---|---|---|
| 0 | valid | 0 | 1 | OK |
| 1 | valid | 1 | 2 | OK |
| **2** | **`2t+1 = 5 > 4`** | **6** | 3 | **exceeded immediately** |
| 3–5 | invalid | 17 (all) | — | vacuous |

**The failure is not gradual.** One step past `2t+1 ≤ m` the bound is already violated, and two
steps past it every `γ` is close. The syndrome sequence simply runs out of terms.

## 4. The landscape's lower rungs, all three explained

The programme now has a structural cause for each radius below Johnson, and they are **three
different mechanisms**:

| radius | `ρ=1/2` | mechanism | round |
|---|---|---|---|
| `(1−ρ)/2` unique decoding | 0.2500 | **Hankel pencil runs out of terms** | this round |
| `1−ρ^{1/3}` "1.5 Johnson" | 0.2063 | triple-intersection rigidity, zero loss | R86 §2 |
| `1−√ρ` **Johnson** | **0.2929** | pairwise-intersection convexity | R86 §2 |

**Candidate (d) terminates at 0.25, below Johnson.** It is therefore dominated, and its value is
explanatory rather than quantitative: it says the unique-decoding barrier is a *degree* barrier,
distinct from Johnson's *convexity* barrier — which is why no amount of sharpening one reaches the
other.

## 5. Fences

§1's identification is exact given R89's dual. §2's pencil bound is elementary and its degenerate
branch is exactly the dichotomy's second alternative — I have **not** analysed that branch, which
is where MCA (as opposed to plain proximity gaps) does its work, so §2 is not a new proof of Thm
1.4, only a re-derivation of its shape. §3's measurement is at one parameter set (`p=17,n=8,k=4`)
with `m = 4`, so the valid range is `t ≤ 1` — two data points inside the regime. The correction to
my own regime condition (`t ≤ m/2` → `2t+1 ≤ m`) was forced by that measurement, not by
re-reading. §4's table lists mechanisms, not a theorem that no fourth mechanism exists.
**All four candidates from `WHAT_WILL_PROVE_THE_PRIZE` §5 are now placed: (a)=(b) merged and
two-body-blocked, (c) quantified as the crystal, (d) dominated by Johnson. The prize is not
proved.**
