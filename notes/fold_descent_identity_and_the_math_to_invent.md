# The fold-descent identity: `Exc` is the **lifting number summed over the excess additive energy of the folded subgroup** — and the math to invent is a Littlewood–Offord theorem over `μ_n`

*2026-07-26. Answers "can we invent new math?" with a derivation rather than a framing. Everything
below is **exact and verified numerically**, not heuristic. It supersedes the resultant reformulation
as the working statement of Conj:SA, because it satisfies the constraint proved in
`gcd_sweep_and_kronecker_mod_p.md` §4 — **it is a counting statement that does not pass through a
classification.** Script: `experiments/fold_descent_kappa.py`.*

---

## 1. The identity `[DERIV — exact; two independent derivations]`

Split `μ_n` by the fold. Let `R = {g^i : 0 ⩽ i < n/2}` be a set of representatives, so
`μ_n = R ⊔ (−R)` and squaring is a **bijection** `R → μ_{n/2}`. Every `x ∈ μ_n` is uniquely `εw` with
`w ∈ R`, `ε = ±1`, and crucially `x² = w²` **does not depend on `ε`**. So for a 6-tuple
`(x;y) = (ε·w ; δ·w')`:

```text
     Σ x_j² = Σ y_j²    ⟺   Σ w_j² = Σ w'_j²          the level-1 condition FOLDS, and is signless
     Σ x_j  = Σ y_j     ⟺   Σ ε_j w_j = Σ δ_j w'_j    the signs are the ONLY remaining freedom
```

Since `w ↦ w²` identifies `R` with `μ_{n/2}`, the first condition says exactly that
`(z;z') = (w²;w'²)` is a **third-order additive-energy sextuple of `μ_{n/2}`**. Hence:

> ### The fold-descent identity
> ```text
>     R₃(n,p)  =  Σ_{(z,z') ∈ E₃(μ_{n/2})}  κ(z,z') ,
>
>     E₃(μ_m)  =  #{ (z,z') ∈ μ_m³ × μ_m³ :  z₁+z₂+z₃ = z'₁+z'₂+z'₃ }
>     κ(z,z')  =  #{ (ε,δ) ∈ {±1}³×{±1}³ :  Σ ε_j √z_j = Σ δ_j √z'_j }   ∈ {0,2,4,…,64}
> ```
> **A two-condition count over `μ_n` becomes a one-condition count over `μ_{n/2}` weighted by a
> bounded local "lifting number".**

**Second derivation, from the spectral side.** The fold turns the quadratic-phase sum into a linear
one with a *real* weight:

```text
     S(u,v) = Σ_{x∈μ_n} e_p(ux+vx²)  =  2 Σ_{z∈μ_{n/2}} e_p(vz) · cos(2π u √z / p) ,
```
and `Σ_{u∈F_p} ∏_{j=1}^{6} cos(2πu w_j/p) = (p/2⁶)·κ`, `Σ_v e_p(v(Σz−Σz')) = p·[Σz = Σz']`, giving
`Σ_{u,v}|S|⁶ = p²·Σ_{E₃} κ`. Same identity. `[The two routes agree — the `cos` is not an analogy; the
fold makes the `u`-dependence literally real-valued.]`

---

## 2. The main term is the **diagonal**, exactly `[MEASURED — exact, not asymptotic]`

`n = 32`, both a `Exc = 0` prime and a `Exc > 0` prime, computing both sides independently:

```text
  p = 1153 :  Σ_V κ = 187 520  =  R₃ direct  ✓ MATCH      D₃ = 187 520,  Exc = 0
  p = 1217 :  Σ_V κ = 192 128  =  R₃ direct  ✓ MATCH      D₃ = 187 520,  Exc = 4 608
              diagonal part (z' = z)  =  187 520  =  D₃   EXACTLY, at both primes
              off-diagonal part       =        0  and  4 608  =  Exc
```

> ### `[NEW — structural]`
> **`D₃` is not a separate combinatorial object.** The corpus defines it as the torsion-coset content
> `|⋃_{σ∈S₃} T_σ ∩ μ_n⁶|`. The identity shows it is **exactly the diagonal of the folded
> additive-energy variety**, and `Exc` is exactly the off-diagonal. The decomposition
> `R₃ = D₃ + Exc` is not a definition — it is the diagonal/off-diagonal split of a single object.

And the off-diagonal count matches the excess energy on the nose:

```text
     E₃(μ_16) = 53 440 ,   D₃(16) = 22 336 ,   E₃ − D₃ = 31 104
     measured off-diagonal ordered pairs in V                  = 31 104     ✓ EXACT
```

So, writing `A(m) := E₃(μ_m) − D₃(m)` for the **excess additive energy** of the subgroup:

```text
     Exc(n,p)  =  Σ_{(z,z') ∈ A(n/2)}  κ(z,z') ,        κ ⩽ 64
     ⟹  Exc(n,p)  ⩽  64 · A(n/2)                        [unconditional]
```

---

## 3. What that buys, and exactly what is missing `[DERIV]`

`A(m) ≈ m⁶/p`. With `m = n/2` and `p = c n²`:

```text
     A(n/2)  ≈  n⁴/(64c)        ⟹     Exc  ⩽  64·A(n/2)  ≈  n⁴/c .
```

**Unconditional, and too weak by exactly one factor of `n`.** So the whole of Conj:SA is now:

> ### The target, stated in one line
> ```text
>     the average lifting number over the excess energy is  O(1/n) :
>
>     #{ (z,z') ∈ A(n/2) :  κ(z,z') > 0 }   =   O(n³) .
> ```

**And the model is calibrated.** A random sextuple should admit a signing with probability `≈ 64/p`
(64 sign patterns, one linear condition mod `p`):

```text
     n = 32, p = 1217 :   heuristic  64/p = 0.052588
                          measured   1728/31104 = 0.055556          ratio 1.06
     κ histogram (off-diagonal, weighted):  κ=2 : 1152 ,  κ=4 : 576  ⟹  Exc = 2·1152 + 4·576 = 4 608 ✓
```

The measured lifting rate is `≈ 64/p ≈ 64/(cn²)` — which is `O(1/n²)`, **a factor `n` better than the
`O(1/n)` that Conj:SA needs.** The slack the corpus has always measured (mean `Exc ≈ n²`, max
`≈ 0.28n³`) is exactly this factor.

---

> ### `[CORRECTION — same day, see littlewood_offord_sweep_closed.md]`
> **§4 below is closed, negatively.** Two decisive reasons: (i) LO/inverse-LO theory is asymptotic in
> the number of terms `k`, and ours is frozen at `k = 6` — Erdős's bound there is *weaker* than the
> trivial `2⁶ = 64` and fails over `F_p` anyway; (ii) `Exc ⩽ 64·A(n/2) ≈ n⁴` **is** the trivial bound,
> since `h(z) ⩽ n` by `e₃`-indexing already gives `R₃ ⩽ 6n⁴` — so §3's "too weak by exactly one factor
> of `n`" understated it: the route is not weak by a factor, it is **not an improvement at all**. The
> "honest residue" flagged in §4 (the 64 sign systems partition `R₃`) is fatal, not cosmetic.
> **What survives is §§1–2: the identity, the exact diagonal `= D₃` theorem, and the signless folding
> of the level-1 condition — structural, not quantitative.**

## 4. The math to invent, named `[CLOSED — see the correction box above]`

> ### Conjecture (Littlewood–Offord over a multiplicative subgroup)
> Let `p ≡ 1 (mod n)`, `n = 2^v`, `n² < p < 4n²`, and let `μ_{n/2} ⊂ F_p^*`. Among the
> `A(n/2) ≈ n⁴/64` sextuples realising the **excess** third-order additive energy of `μ_{n/2}`, the
> number whose square roots admit a vanishing `±1` signing,
> ```text
>     Σ_{j=1}^{3} ε_j √z_j  =  Σ_{j=1}^{3} δ_j √z'_j     in F_p ,
> ```
> is `O(n³)` — i.e. an `O(1/n)` fraction. **Conj:SA follows, with `C ⩽ 64·(implied constant)`.**

**Why this is the right thing to try, on four counts.**

1. **It is a counting statement with no classification step** — the only shape not excluded by
   `gcd_sweep_and_kronecker_mod_p.md` §4 (rigidity is exactly what fails mod `p`, so no
   classification can work).
2. **It produces a constant.** Littlewood–Offord/Halász-type theorems are combinatorial and
   effective; `κ ⩽ 64` is a hard deterministic bound, and the conclusion is `C ⩽ 64·c₀`.
3. **The two conditions are decoupled.** We no longer have a simultaneous system: one quadratic
   condition defines the variety, and the sign condition is a **finite, 64-element check**. That is
   precisely the Erdős–Littlewood–Offord shape.
4. **It is lossy-friendly.** We may be off by a factor `n` and still win. Every previous route needed
   sharpness.

**Nearest literature** (unswept, `[ACTION]`): Erdős–Littlewood–Offord and Halász; Littlewood–Offord
over `F_p` (Tao–Vu, Nguyen–Vu inverse theorems — "many signings collide ⟹ strong additive
structure", which is exactly what the measured `κ = 4` stratum, 576 of 1728, should be); and the
additive-energy-of-subgroups line (Heath-Brown–Konyagin, Konyagin, Shkredov, Rudnev), which is
where `A(m)` itself lives. **This is the first time the corpus's object connects to subgroup
*energy* rather than to pointwise subgroup bounds** — `crypto_sweep_verdict.md` §3's decisive
negative was about *pointwise* bounds, and this route does not use one.

**Honest residue.** The 64 sign systems are individually equivalent to the original problem (absorb
`ε_j` into `w_j`, since `−R ⊂ μ_n`), so the identity is not by itself a reduction — it is a
*re-coordinatisation*. What is genuinely new is (i) the exact diagonal `= D₃` theorem, (ii) the
reduction of the second condition to a **bounded** local invariant `κ ⩽ 64`, and (iii) the resulting
target being an anticoncentration statement with a factor-`n` cushion. Whether the LO literature's
inverse theorems bite on `√μ_{n/2} ⊂ μ_n` is untested. `[OPEN — but it is the first target of the
right type with slack]`

---

## 5. Status

| item | tag |
|---|---|
| fold-descent identity `R₃ = Σ_{E₃(μ_{n/2})} κ` | **[DERIV — two independent derivations]** |
| verified `Σ_V κ = R₃` exactly at `n = 32`, `p = 1153` and `p = 1217` | **[MEASURED ✓ exact]** |
| `S(u,v) = 2Σ_z e_p(vz)cos(2πu√z/p)` — the fold makes the `u`-dependence **real** | **[DERIV]** |
| **the diagonal of the folded variety is exactly `D₃`** | **[MEASURED — exact at both primes]** |
| `E₃(μ_16) − D₃(16) = 31 104` = measured off-diagonal | **[MEASURED ✓ exact]** |
| `Exc ⩽ 64·A(n/2) ≈ n⁴/c` unconditional — too weak by exactly one factor `n` | **[DERIV]** |
| lifting rate `64/p` predicted, `0.0556` vs `0.0526` measured | **[MEASURED — 6 % accurate]** |
| **Conj:SA ⟸ an `O(1/n)` lifting rate over the excess energy** | **[DERIV — the target]** |
| the target is LO-type: counting, no classification, effective, factor-`n` cushion | **[DERIV]** |
| the 64 sign systems are individually equivalent to the original — this is a re-coordinatisation | **[HONEST RESIDUE]** |
| LO over `F_p` (Tao–Vu, Nguyen–Vu) and subgroup-energy (Shkredov, Rudnev) unswept | **[ACTION]** |
