# Formula 12 — Gauss-sum expansion: the moment factorises into a non-negative Jacobi form

*2026-07-26. Continues the formula thread (`exc_is_a_sixth_moment.md` Formulas 1–9,
`exc_as_a_newton_fibre_count.md` 10–11). The standard expert move for a sum over a multiplicative
subgroup: expand the subgroup indicator in multiplicative characters, turning periods into Gauss
sums. Tags: `[THM]` proved · `[VERIFIED]` machine-checked · `[MEASURED]` empirical · `[OPEN]`.*

---

## 1. The expansion `[THM, VERIFIED to 1e-12]`

Let `N = (p−1)/n`, `γ` a primitive root, `χ_a(γ^k) = e((ak)/(p−1))`. The characters trivial on
`μ_n = ⟨γ^N⟩` are exactly `χ_a` with `n | a` — `N` of them. Duality gives the Gauss-period expansion

```text
G(s) = Σ_{x∈μ_n} e_p(sx)  =  (1/N) Σ_{χ|_{μ_n}=1} χ̄(s) τ(χ) ,     τ(χ) = Σ_{x≠0} χ(x) e_p(x) ,
```

with `|τ(χ)| = √p` for `χ ≠ χ₀` and `τ(χ₀) = −1`. Two classical identities, both verified:

```text
(b)  Hasse–Davenport:   τ(χ)τ(χ′) = J(χ,χ′) τ(χχ′)                       (χχ′ ≠ χ₀)
(c)  six-fold collapse: ∏τ(χ_i)·∏τ̄(χ_j) = p·J(χ₁,χ₂)J(χ₁χ₂,χ₃)J̄(χ₄,χ₅)J̄(χ₄χ₅,χ₆)
```

`(c)` holds whenever `χ₁χ₂χ₃ = χ₄χ₅χ₆ = ρ ≠ χ₀`; the six Gauss sums collapse onto `|τ(ρ)|² = p`.
`[VERIFIED]` `(a)` err `≤1.1e-12`, `(b)` err `≤9.3e-11`, `(c)` rel.err `≤1.5e-12` at
`(n,p) = (8,73), (16,337), (16,257)`, with `|τ|/√p = |J|/√p = 1.000000`.

## 2. The moment factorises, and the outer sum cannot cancel `[THM, VERIFIED 4/4]`

Orthogonality in `s` forces `c₁+c₂+c₃ ≡ c₄+c₅+c₆ =: ρ` in `ℤ/N`. **The constraint couples the two
triples only through `ρ`**, so the 6-fold sum factorises as a sum of squares:

```text
Σ_{s ∈ F_p^×} G(s)⁶  =  ((p−1)/N⁶) · Σ_{ρ ∈ ℤ/N} |U(ρ)|² ,
U(ρ) = Σ_{c₁+c₂+c₃ ≡ ρ} τ(χ^{c₁}) τ(χ^{c₂}) τ(χ^{c₃}) .
```

`[VERIFIED]` rel.err `≤ 1.1e-13` at `(8,73), (16,337), (16,257), (32,1217)`.

> **Manifestly non-negative.** There is no cancellation available in the outer sum — *all* of it must
> happen inside `U(ρ)`. That localises the analytic content in one object.

By Hasse–Davenport, `U(ρ) = τ(χ^ρ)·T(ρ)` with `T(ρ) = Σ_{c₁+c₂+c₃≡ρ} J(χ^{c₁},χ^{c₂})J(χ^{c₁+c₂},χ^{c₃})`,
so `|U(ρ)|² = p·|T(ρ)|²`: a **bilinear form in Jacobi sums** over a cyclic group of order `N`.

## 3. `U` sits at square-root cancellation `[MEASURED, 5 points]`

`U(ρ)` is a sum of `N²` terms (`c₁,c₂` free, `c₃` determined) each of modulus `p^{3/2}`, so the
triangle bound is `N²p^{3/2}` and square-root cancellation would be `N p^{3/2}`.

| `n` | `p` | `N` | `rms\|U\|` | `/ triangle` | `/ √-cancellation` |
|---|---|---|---|---|---|
| 8 | 73 | 9 | 1.10e4 | 0.217 | **1.95** |
| 16 | 337 | 21 | 4.51e5 | 0.165 | **3.47** |
| 16 | 257 | 16 | 2.17e5 | 0.205 | **3.29** |
| 32 | 1217 | 38 | 6.58e6 | 0.107 | **4.08** |
| 32 | 2017 | 63 | 1.93e7 | 0.054 | **3.38** |

`U` is at square-root-cancellation size up to a factor `2–4`, with no growth trend across the five
points. Feeding `rms|U| ≍ N p^{3/2}` back through §2:

```text
E₃(μ_n)  =  n⁶/p  +  O(n³) ,
```

the **random-model value plus a correction of exactly the `O(n³)` budget order**. Arithmetic check at
`(16,337)`: `E₃ = 99 520`, of which the `s=0` term `n⁶/p = 49 784` and the `s≠0` part `49 736`
against `9n³ = 36 864`. `[DERIV + MEASURED]`

## 4. What this does and does not buy `[OPEN]`

**Buys.** A change of category. The moment is no longer a bare exponential sum over `F_p` but a
bilinear form in **Jacobi sums** over `ℤ/N` — algebraic integers in `ℤ[ζ_N]`, all of modulus exactly
`√p`, with Hasse–Davenport relations and known prime factorisation. And §2 shows the outer sum is a
sum of squares, so the entire question is one object's cancellation.

**Does not buy — and this is the honest limit.** §1–§3 concern `G(s)`, hence `E₃(μ_n)`, the
**vanishing-sum count**. `Exc` needs `S(s,t) = Σ_{x∈μ_n} e_p(sx+tx²)`, with the quadratic phase. The
same character expansion applies, but the inner sum

```text
Σ_{x≠0} χ(x) e_p(sx + tx²)
```

is a **twisted quadratic Gauss sum** (Salié / Kloosterman type), *not* a plain Gauss sum: completing
the square shifts `x`, which `χ(x)` does not respect. Hasse–Davenport therefore does not collapse it,
and Weil gives only `2√p` — trivial at `n ≈ √p`. **So Formula 12 is the technique demonstrated on the
simpler object; the extension to `Exc` is open.**

Also worth stating: `N = (p−1)/n ≈ n` throughout our window, so the character group is no larger than
`μ_n` itself. This route does not trade a size-`n` problem for a smaller one.

## 5. `[LEAD — flagged, not claimed]` Stickelberger

Jacobi and Gauss sums have their prime factorisation given by **Stickelberger's theorem**, which
expresses valuations through **base-`p` digit sums**. The corpus's Theorem N expresses `v₂` through
binary digit conditions (Lucas). `[CAUTION]` These are valuations at **different primes** —
Stickelberger at `p`, Theorem N at `2` — and the `RESEARCH_METHODOLOGY.md` pun guard covers exactly
the temptation to read "both are digit-sum theorems" as a bridge. **No bridge claimed.** The
legitimate content is narrower: if the Jacobi route in §4 is pursued, Stickelberger is the standard
tool for the resulting valuations, and it is the one classical theorem in the area whose output has
digit-sum shape.

## 6. Next

1. The blocking step is the twisted sum `Σ_x χ(x)e_p(sx+tx²)`. For `χ` **quadratic** this is a Salié
   sum with an exact elementary evaluation — worth computing that slice to see whether the `χ²=χ₀`
   characters alone already carry the `Exc` excess.
2. Measure `rms|U|/(N p^{3/2})` further out in `n` — the five points show no trend, but five is few,
   and a slow growth would cap the route.
3. If the Salié slice does carry it, the collapse in §1(c) may have an analogue via the
   Salié-sum product formula, which would extend Formula 12 to `S(s,t)`.
