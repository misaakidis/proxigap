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
