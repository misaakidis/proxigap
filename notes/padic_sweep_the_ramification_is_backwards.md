# The `p`-adic Newton-polygon sweep: **structurally inapplicable**, because the ramification is backwards — plus a positive (`v₂` really does discriminate) whose mechanism turns out to be a stratum we already had

*2026-07-26. Sixth literature sweep, and the first to fail for a **structural** reason rather than an
empirical one. §1 gives that reason. §2 records the two literatures located. §3 is the positive:
`v₂(Res)` is a robust discriminator of collision polynomials where Mahler measure was not — and §4
identifies its mechanism exactly, at which point it stops being new.*

---

## 1. Why the `p`-adic Newton polygon cannot apply `[DERIV — structural]`

The decisive fact is a **ramification asymmetry** between the two primes in play.

| prime | behaviour in `ℤ[ζ_{2^v}]` | consequence |
|---|---|---|
| **2** | **totally ramified**, `(2) = (λ)^{φ(n)}`, `λ = 1−ζ`, `e = n/2` | `v_λ` is a *fine* invariant; the `λ`-expansion of `f(ζ)` gives an exact closed form `[we have it]` |
| **`p ≡ 1 (mod n)`** | **totally split**, `e = f = 1`, `g = φ(n)` | `v_𝔭` takes the coarsest possible values, and `v_𝔭(f(ζ)) > 0` **is** the collision event |

And the Newton polygon itself is empty of content at `p`:

> `f` has coefficients `±1`, all **units** at `p`. So the Newton polygon of `f` over `ℚ_p` is
> **completely flat** — every root has `p`-adic valuation `0`, and the polygon carries **zero
> information**. There is nothing for a Newton-polygon method to compute.

> ### `[DERIV — the verdict]`
> **The valuation structure exists exactly where we do not need it (at 2) and is absent exactly where
> we do (at `p`).** Newton-polygon methods compute valuations of roots; our roots are roots of unity,
> which are units, and the quantity we want — `v_𝔭(f(ζ))` — is not an input to such a method but the
> unknown itself. **This is not a weakness of the literature; the method has no purchase.**

Sixth sweep (crypto hashing, CZ gcd, vanishing sums, Littlewood–Offord, incidence geometry, `p`-adic
Newton polygons), and the first to close on a structural obstruction rather than an absence.

---

## 2. The two literatures, located `[VERIFIED src]`

| line | what it does | verdict |
|---|---|---|
| **Rojas, Phillipson–Rojas** — *Fewnomial systems with many roots, and an Adelic Tau Conjecture*; `p`-adic feasibility for sparse polynomials; "Counting tropically degenerate valuations and `p`-adic …" | decides/counts roots **in `ℚ_p`** for `t`-nomials; NP algorithms; tight fewnomial bounds over local fields; ties to Shub–Smale `τ` and P vs NP | **object mismatch** — roots in `ℚ_p` vs roots of unity in the residue field; and the results are complexity-theoretic, not counting-theoretic |
| **Zsigmondy / primitive prime divisors** — polynomial Zsigmondy theorems (arXiv:1002.4829); *Primitive prime divisors and the `n`th cyclotomic polynomial* (J. Aust. Math. Soc.); Lucas–Lehmer primitive divisors in polynomial rings | `Res(Φ_n, f)` **is** the primitive part of the divisibility sequence `a_n = ∏_{f(α)=0}(α^n − 1)`, and every prime dividing it is primitive (`≡ 1 mod n`) | **exactly our object, wrong direction** — the theory proves primitive divisors **exist** (lower bounds); we need an **upper bound on how many**. The only upper bound available is `ω(N) ≪ log N/log log N`, i.e. the size route, already excluded |

`[NOTE]` The Zsigmondy identification is worth keeping even though it does not help: it confirms that
`Res(Φ_n,f)` is a *standard* object (the primitive part of a linear divisibility sequence), so the
absence of upper bounds on its prime count is a real gap in that literature, not our misreading.

---

## 3. The positive: `v₂` discriminates where Mahler measure did not `[MEASURED — robust]`

Using the closed form `V(f) = v₂(Res(Φ_n,f)) = min_{k⩾1}(k + (n/2)v₂(c_k))`, comparing collision
polynomials against 4000 random 6-sparse `±1` polynomials with `f(1)=0`:

| `n` | collisions: mean `V` | random: mean `V` | sd | difference |
|---|---|---|---|---|
| 16 | **6.00** | 1.94 | 1.29 | **+3.14 sd** |
| 32 | **7.90** | 2.03 | 1.45 | **+4.05 sd** |
| 64 | **6.03** | 2.04 | 1.58 | **+2.52 sd** |

> **Same sign at all three scales, 2.5–4 sd.** Contrast `depletion_refuted_mahler_is_the_wrong_invariant.md`,
> where the Mahler-measure signal was `+1.07 sd` at `n=32` and `−0.26 sd` at `n=64` — **it flipped
> sign, which is noise.** `v₂` does not.
>
> **This is a positive instance of the session's thesis: valuations discriminate, sizes do not.**

---

## 4. …and the mechanism is a stratum we already had `[MEASURED 100 % + DERIV]`

The effect is driven by a tail, not a uniform shift. At `n = 64` the collision histogram is
`{1:960, 2:448, 3:384, 4:192, 17:128, 18:192, 24:64, 32:128}` — about 21 % sit at `V ⩾ 17`, where
random polynomials essentially never go. That 21 % is suspiciously close to the 20.5 % measured for
the "`p₂` integral" stratum in `resultant_reformulation_and_strata.md`. It is the same set:

```text
     V(f) ⩾ n/4   ⟺   Φ_{n/2} │ f      (the p₂ condition is a ℤ-identity)

     n = 32 :  (False,False) 64 ,  (True,True) 256  — agreement 320/320  = 100 %
     n = 64 :  (False,False) 1984 , (True,True) 512 — agreement 2496/2496 = 100 %
```

**And it is a theorem, not a correlation.** `Φ_{n/2} = T^{n/4}+1`, so `Φ_{n/2} │ f` gives
`f(ζ) = (ζ^{n/4}+1)·g(ζ)`; with `ζ^{n/4} = i` a primitive fourth root of unity,
`1 + i = 1 − ζ^{3n/4}` and

```text
     v_λ(1+i)  =  2^{v₂(3n/4)}  =  2^{v−2}  =  n/4 ,
```
exactly the observed threshold. `[The derivation and the measurement agree to the digit.]`

> ### `[HONEST]` **So `v₂` is a perfect *detector* of the `p₂`-integral stratum and nothing more.**
> It re-derives, 2-adically and in closed form, a stratification the corpus already had. That is a
> genuine consistency result and a clean piece of structure — `Φ_{n/2} │ f ⟺ v₂(Res) ⩾ n/4` — but it
> is **not a new handle on the odd part**, which is where Conj:SA lives.

---

## 5. Where Family B stands now

```text
     Res(Φ_n, f)  =  ± 2^{V(f)} · (odd part)
                        └─ CLOSED FORM (binary submasks); detects the p₂-integral stratum exactly
                                          └─ measured = p exactly (odd cofactor 1 in 90–100 %)
                                             NO TOOL: Newton polygons flat at p, Zsigmondy wrong way
```

**Family B's 2-adic half is solved; its odd half has no tool, and the sweep shows why.** The
remaining statement is unchanged and now has a structural reason for being hard:

> For a 6-sparse `±1` polynomial `f` with `f(1)=0`, bound the number of odd primes dividing both
> `Res(Φ_n, f)` and `Res(Φ_{n/2}, f)`. **Measured: exactly one (the collision prime).**

Since `p` splits completely, that count is not a valuation-theoretic quantity at all — it is a
statement about the *global* factorisation of an integer of size `≈ 6^{n/2}`, which is precisely the
kind of statement number theory has no general tools for.

---

## 6. Status

| item | tag |
|---|---|
| **at 2: totally ramified (`e = n/2`) ⟹ `v_λ` fine; at `p`: totally split ⟹ `v_𝔭` coarse** | **[DERIV — the asymmetry]** |
| `f` has unit coefficients at `p` ⟹ the Newton polygon over `ℚ_p` is **flat**, zero information | **[DERIV — structural, not a weakness of the literature]** |
| Rojas / Phillipson–Rojas fewnomial `p`-adic line — object mismatch, complexity-theoretic | **[VERIFIED src]** |
| **`Res(Φ_n,f)` IS the primitive part of the divisibility sequence `∏(α^n−1)`** | **[VERIFIED src]** — Zsigmondy applies, but proves existence, not scarcity |
| **`v₂` discriminates collisions at `+3.1 / +4.1 / +2.5 sd`, same sign at all scales** | **[MEASURED — robust; contrast Mahler, which flipped]** |
| **`V(f) ⩾ n/4 ⟺ Φ_{n/2} │ f`, agreement 2816/2816 = 100 %** | **[MEASURED + DERIV: `v_λ(1+i) = n/4`]** |
| ⟹ `v₂` perfectly detects the `p₂`-integral stratum, and adds nothing beyond it | **[HONEST — not a new handle]** |
| **the odd-part question is a global factorisation statement, not a valuation one** | **[DERIV — why no tool exists]** |
| sixth sweep; first to close on a structural obstruction rather than an absence | **[CLEAN — structural]** |
