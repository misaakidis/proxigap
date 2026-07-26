# `Exc` is exactly a 6th moment of a subgroup Gauss sum

*2026-07-26. Continues the algebraic-group direction after Proposition D
(`torsion_coset_formulation.md` §3b) showed the char-0 condensate is empty, so `Exc` is purely
analytic. This gives an **exact identity**, machine-verified, and reduces Conj:SA to a recognisable
Gauss-sum statement. Tags: `[THM]` proved/identity · `[VERIFIED]` machine-checked here ·
`[DERIV]` · `[MEASURED]`.*

---

## 1. The identity

Let `n = 2^k`, `p ≡ 1 (mod n)`, `μ_n ⊂ F_p^×`, and define the **subgroup quadratic Gauss sum**

```text
S(u,v)  :=  Σ_{x ∈ μ_n}  e_p( u x + v x² ) ,        (u,v) ∈ F_p² ,     e_p(t) = e^{2πi t/p} .
```

> ### Theorem M `[THM, VERIFIED]`
> ```text
> R₃(n,p)  =  #{ (x,y) ∈ μ_n³ × μ_n³ : Σxᵢ = Σyⱼ , Σxᵢ² = Σyⱼ² }
>          =  (1/p²) · Σ_{u,v ∈ F_p} |S(u,v)|⁶ ,
>
> Exc(p)   =  R₃(n,p) − D₃ ,          D₃ = 6n³ − 9n² + 4n .
> ```

Immediate from orthogonality `(1/p)Σ_u e_p(ut) = 1[t=0]` applied to both constraints.

`[VERIFIED]` against the corpus's `R3_excess`, exactly:

| `n` | `p` | formula `R₃` | `Exc` from formula | `R3_excess()` | match |
|---|---|---|---|---|---|
| 8 | 73 | 2528 | 0 | 0 | ✓ |
| 16 | 337 | 22912 | **576** | **576** | ✓ |
| 16 | 257 | 22480 | **144** | **144** | ✓ |

---

## 2. Conj:SA is a 6th-moment square-root-cancellation statement

`D₃ = 6n³ − 9n² + 4n = Θ(n³)`, so `Exc ≤ C·n³` **iff** `R₃ = O(n³)`:

> ### Corollary M′ `[THM — an equivalence, not merely sufficiency]`
> ```text
> Conj:SA        ⟺        Σ_{u,v ∈ F_p} |S(u,v)|⁶  =  O( n³ p² )
>                ⟺        ‖S‖_{L⁶(F_p²)}⁶ = O(n³ p²)  ,
> ```
> i.e. **the subgroup quadratic Gauss sum exhibits square-root cancellation in its 6th moment,
> with a bounded constant.**

Why "square-root cancellation": `S` is a sum of `n` unit-modulus terms. Trivially `|S| ≤ n`, giving
`Σ|S|⁶ ≤ p²n⁶` — too large by `n³`. Random-phase heuristics give `|S| ≈ √n`, hence
`Σ|S|⁶ ≈ p²n³` — **exactly the target**. So Conj:SA asks for no more than the square-root-cancellation
value, up to a constant.

Sharper form: the `(u,v)=(0,0)` term contributes `n⁶/p² ≈ n²` (harmless), and the *diagonal*
contribution is `D₃ ≈ 6n³`. So

```text
Conj:SA   ⟺   (1/p²) Σ_{u,v} |S(u,v)|⁶  ≤  (6 + C)·n³ ,
```

**the 6th moment exceeds its forced diagonal value by at most a constant factor.**
`[MEASURED]` at `n=16, p=337`: `R₃/n³ = 5.59` against `D₃/n³ = 5.45` — the excess is the `0.14`.

### Relation to the corpus

`THE_FORMULA.md` and `review_referee.md` (M4) already connect `Exc` to "square-root cancellation",
with the referee noting the claim was **self-contradicted — only sufficiency shown, converse
failing**. Theorem M repairs that: because it is an **identity** and `D₃ = Θ(n³)` exactly, Corollary
M′ is a genuine **equivalence**. The earlier formulation should be replaced by this one.

---

## 3. What the pointwise route needs, and why it fails

A *pointwise* bound `|S(u,v)| ≤ n·p^{−η}` off the origin gives, with `p ≍ n²`,

```text
(1/p²) Σ_{(u,v)≠0} |S|⁶  ≤  n⁶ p^{−6η}  =  n^{6−12η}  ≤  n³   ⟺   η ≥ 1/4 .
```

But `[MEASURED]` `max_{(u,v)≠0} |S(u,v)| = 7.47, 13.14, 12.20` at `(n,p) = (8,73), (16,337),
(16,257)` — i.e. `≈ 0.8n`, a saving of ~20%, nowhere near `n·p^{−1/4}` (which would be `3.7` at
`n=16, p=337`).

> **The pointwise requirement `η ≥ 1/4` is false.** Conj:SA is *not* reducible to a pointwise Gauss-sum
> bound; it is genuinely a **moment** statement, where the large values of `|S|` must be rare rather
> than absent.

That is the right shape: moment bounds are the natural home of additive-combinatorial methods
(Bourgain–Glibichuk–Konyagin sum–product, Heath-Brown–Konyagin), whereas pointwise bounds at
`n ≍ √p` sit exactly at the Weil threshold where nothing is available.

---

## 3b. Reducing the moment: three exact formulas and the crux

### Formula 1 — the `μ_n` symmetry `[THM, VERIFIED 600/600]`

Substituting `x → λx` for `λ ∈ μ_n`:

```text
S(λu, λ²v) = S(u,v)          for all λ ∈ μ_n .
```

So `|S|` is a function of the coset `uμ_n` and the **invariant** `t = v/u²`, and the `p²`-term
moment collapses to `≈ p²/n` orbits (free for `u ≠ 0`, since `λu = u ⟹ λ = 1`).

### Formula 2 — the `u=0` slice is a classical Gauss period `[THM, VERIFIED exactly]`

`x ↦ x²` is 2-to-1 from `μ_n` onto `μ_{n/2}`, so

```text
S(0,v) = Σ_{x∈μ_n} e_p(vx²) = 2·T(v) ,      T(v) = Σ_{z∈μ_{n/2}} e_p(vz) .
```

Verified to machine zero (`≤ 7·10⁻¹⁵`) at `(n,p) = (8,73), (16,337), (32,1217)`. The slice
contributes `64·E₃(μ_{n/2})/p ≈ O(n²)` to `Exc` — **harmless**; all the content is at `u ≠ 0`.

### Formula 3 — dropping the quadratic constraint costs exactly the factor at issue

```text
R₃  ≤  E₃(μ_n) := #{y ∈ μ_n⁶ : y₁+y₂+y₃ = y₄+y₅+y₆} = (1/p) Σ_v |T_n(v)|⁶ .
```
`[MEASURED]` `E₃ = 1.52 n⁴` at `(16,337)` and `1.36 n⁴` at `(32,1217)`. Since the target is `O(n³)`,
**the second (quadratic) constraint must supply a factor `n`** — it cannot be dropped.

### Formula 4 — the coset reduction

For `u ≠ 0` put `y = ux`, `C = uμ_n`, `t = v/u²`; each `(C,t)` is hit by exactly `n` pairs `(u,v)`:

```text
S_C(t) := Σ_{y∈C} e_p( y + t y² ) ,        M₆ = n · Σ_{C,t} |S_C(t)|⁶  +  (u=0 slice) .
```

### Formula 5 — and here is the crux `[MEASURED]`

Summing over `t` kills the quadratic phase but **leaves the linear one**:

```text
Σ_{t∈F_p} |S_C(t)|⁶  =  p · Σ_{y ∈ Q_C}  e_p( y₁+y₂+y₃ − y₄−y₅−y₆ ) ,
     Q_C = { y ∈ C⁶ : y₁²+y₂²+y₃² = y₄²+y₅²+y₆² } ,     |Q_C| = 64·E₃(μ_{n/2}) .
```

Measured `|Q_C| = 5.00 n⁴` (both test primes). Taking absolute values inside:

| `(n,p)` | `Σ_t \|S_C(t)\|⁶` | triangle bound `p·\|Q_C\|` | **loss factor** |
|---|---|---|---|
| (16, 337) | `8.00×10⁶` | `1.10×10⁸` | **13.8** |
| (16, 257) | `1.48×10⁷` | `8.42×10⁷` | **5.7** |

> **The triangle inequality loses a factor of order `n`** (13.8 and 5.7 against `n = 16`) — precisely
> the factor Conj:SA needs. So:
>
> **Conj:SA ⟺ the linear phase `e_p(Σ_{123}y − Σ_{456}y)` exhibits `Θ(n)` cancellation when summed
> over the quadratic-constraint set `Q_C`.**

That is a standard-shaped exponential-sum cancellation problem over an explicit set of size `≈5n⁴`,
and it is the entire content of the conjecture — no arithmetic geometry, no unit lattices, no
gauge-fixing.

### Formula 6 — the phase factorises into a product of cosines `[THM, VERIFIED 3/3]`

In `Q_C` write `y_i = u x_i` with `x_i ∈ μ_n`. Since `x ↦ x²` is 2-to-1 onto `μ_{n/2}`, parametrise
`x_i = ε_i √w_i` with `w_i ∈ μ_{n/2}`, `ε_i = ±1`. The quadratic constraint becomes
`Σ_{123} w = Σ_{456} w`, and the **linear phase factorises over `ε`**:

```text
Σ_{ε ∈ {±1}⁶} e_p( u Σ_i σ_i ε_i x_i )  =  ∏_{i=1}^{6} 2cos(2π u x_i / p) ,      σ = (+,+,+,−,−,−) ,
```
the signs `σ_i` dropping out because cosine is even (which also makes the choice of square root
immaterial). Hence

```text
Σ_{t∈F_p} |S_C(t)|⁶  =  64 p · Σ_{w ∈ W} ∏_{i=1}^{6} cos(2π u x_i / p) ,
        W = { w ∈ μ_{n/2}⁶ : w₁+w₂+w₃ = w₄+w₅+w₆ } ,      x_i² = w_i .
```

`[VERIFIED]` exact agreement at `(n,p,u) = (8,73,1), (16,337,1), (16,257,1)`.

> **The conjecture is now elementary to state.** With `|W| = E₃(μ_{n/2})` (measured
> `≈ 1.25·(n/2)⁴`), and the target `Σ_t|S_C|⁶ = O(n³p)`:
>
> **Conj:SA ⟺ `Σ_{w ∈ W} ∏_{i=1}^{6} cos(2π u x_i / p) = O(n³)`** — a sum of **products of six
> cosines over the additive-energy set of `μ_{n/2}`**.

**There is slack.** Square-root cancellation over `|W| ≈ 0.09 n⁴` points would give `O(n²)` — a
factor `n` *better* than required. So the conjecture does not need full square-root cancellation;
it needs only that the structured (non-cancelling) part of `W` contribute `O(n³)`.

`[NOT ESTABLISHED]` I tried to identify the `w`-diagonal (`{w₁,w₂,w₃} = {w₄,w₅,w₆}`) with the `D₃`
term. It agrees to 0.5% at `(16,337)` (`8.32×10⁶` vs `6pn³ = 8.28×10⁶`) but is off by `1.8×` at
`(8,73)` and `3×` at `(16,257)`. The `w`-diagonal is **not** the `y`-diagonal — the `ε`-multiplicities
and multiset collapses differ — so that decomposition is not clean and is not claimed.

### Formula 7 — the diagonal, exactly `[THM, VERIFIED 4/4]`

Split `W` by the permutation-diagonal `W_perm = { w ∈ W : (w₄,w₅,w₆) is a permutation of (w₁,w₂,w₃) }`.
There the product **collapses to a square**, `∏_i c(w_i) = (c(w₁)c(w₂)c(w₃))² ≥ 0` — no cancellation
is available. Summing over multisets `M` with `o(M)` orderings and weight `o(M)²`, and writing
`a_w = c(w)²`, `P_j = Σ_{w∈μ_{n/2}} c(w)^{2j}`:

```text
Σ_{w ∈ W_perm} ∏_i c(w_i)  =  36 e₃(a) + 9 Σ_{w≠w'} a_w² a_{w'} + Σ_w a_w³
                           =  6 P₁³ − 9 P₁P₂ + 4 P₃ .
```

**That is the `D₃` polynomial** `6X³ − 9X² + 4X`. So the shape of `D₃ = 6n³ − 9n² + 4n` is not a
coincidence of the diagonal count — it is the `o(M)²` multiset weighting, with `P_j ↦ n`.

### Formula 8 — the diagonal in closed form, via Gauss periods `[THM, VERIFIED 4/4]`

Each `P_j` is an explicit polynomial in **Gauss periods** `G(v) = Σ_{x∈μ_n} e_p(vx)`:

```text
P₁ = n/4  + (1/4)·Re G(2u)
P₂ = 3n/16 + (1/4)·Re G(2u) + (1/16)·Re G(4u)
P₃ = 5n/32 + (15/64)·Re G(2u) + (3/32)·Re G(4u) + (1/64)·Re G(6u)
```

`[VERIFIED]` Formulas 7 and 8 both exact at `(n,p,u) = (8,73,1), (16,337,1), (16,257,1), (16,193,3)`.

> **Corollary `[THM]` — the diagonal is unconditionally within budget.** Since `|c| ≤ 1` and
> `|μ_{n/2}| = n/2`, we have `0 ≤ P_j ≤ n/2`, hence
> `|6P₁³ − 9P₁P₂ + 4P₃| ≤ 6(n/2)³ + 9(n/2)² + 4(n/2) = O(n³)`, with constant at most **48**.
> **No cancellation is needed on the diagonal, and none is available there.**

Hence the conjecture is now entirely the complement:

> **Conj:SA ⟺ `Σ_{w ∈ W_off} ∏_{i=1}^{6} cos(2π u x_i / p) = O(n³)`**, where
> `W_off = W \ W_perm`, `|W_off| ≈ 5n⁴`.

This is progress of a definite kind: the *forced* part is closed in exact form and bounded with no
hypothesis, and the remaining set is one on which the summand genuinely oscillates rather than being
a square.

**And the off-diagonal is measured well inside budget** `[MEASURED]`:

| `(n,p,u)` | `Σ_{W_off} ∏cos` | `√\|W_off\|` | budget `n³` |
|---|---|---|---|
| (8,73,1) | `+10.1` | ≈143 | 512 |
| (16,337,1) | `−14.9` | ≈572 | 4096 |
| (16,193,3) | `+31.1` | ≈572 | 4096 |
| (16,257,1) | `−296.3` | ≈572 | 4096 |

Square-root-size or better, and a factor `≥14` below the `n³` needed. `[CAUTION]` `p=257` is `20×`
the other three and is also where `Re G(2u)` is near-maximal (`P₁ = 6.31` against `n/4 = 4`) — but
`337` is equally hot with a small off-diagonal, so this is **not** a hot-prime signature, and
`257 = 2⁸+1` invites exactly the Fermat-maximiser reading that was already retracted once as a
`1/p²` artifact. Four points is not a distribution.

### Formula 9 — the exponential sums can be dropped entirely

Formulas 1–8 stay inside harmonic analysis. Applying **Newton's identities** to the collision
condition instead leaves it: `p₁=p₁', p₂=p₂'` ⟺ `e₁=e₁', e₂=e₂'`, and a `k`-multiset is determined
by `(e₁,…,e_k)`. This gives `Exc₂ = 0` unconditionally and reduces `Exc` to a fibre count for
`Sym³(μ_n) → 𝔸²`, `A ↦ (e₁,e₂)`. Written up separately in
**`exc_as_a_newton_fibre_count.md`** — same factor-`n` slack, no exponential sums.

---

## 4. Status and the next question

| item | status |
|---|---|
| Theorem M (the identity) | **`[THM, VERIFIED]`** exact, 3/3 |
| Corollary M′ (equivalence with the 6th moment) | **`[THM]`** — repairs the corpus's sufficiency-only version |
| pointwise `η ≥ 1/4` route | **`[MEASURED false]`** — `\|S\| ≈ 0.8n` |
| the 6th-moment bound itself | **`[OPEN]` — this is now all of Conj:SA** |

**The open question, stated cleanly:**

> For `n = 2^k`, `p ≡ 1 (mod n)` with `n² ≤ p ≤ 4n²`, and `S(u,v) = Σ_{x∈μ_n} e_p(ux+vx²)`, prove
> ```text
> Σ_{u,v ∈ F_p} |S(u,v)|⁶  =  O( n³ p² ) .
> ```

This is `Exc = O(n³)` verbatim, in the language of a subgroup Gauss-sum moment — and it is the
formulation in which the existing analytic literature (OSV Weil sums over small subgroups,
`n ≍ √p ≥ p^{3/7}`; Bourgain–Konyagin; Heath-Brown–Konyagin) is at least *addressed to the same
object*, unlike everything tried earlier in this thread.

`[DERIV]` Two structural remarks. (i) The exponent 6 is `2 × 3` — three-element multisets; the
general `w`-power-sum, `m`-element configuration gives `Σ|S_w(u₁..u_w)|^{2m}`, so the family is a
`2m`-th moment in `w` variables. (ii) Proposition D says the `w=2, m=3` case has no char-0
solutions, which in this language is the statement that the moment's *diagonal* term `D₃` accounts
for **all** of the characteristic-0 content — the excess is purely mod-`p`.
