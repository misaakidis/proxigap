# General `n`, the `n=20` anomaly, and a lower bound for `TARGET.N8`

*2026-07-27. Two directions taken together, because they turned out to share a mechanism.
Scripts:* `experiments/general_n_strata_and_typeI.py`, `experiments/target_n8_coset_lower_bound.py`.

---

# Part A — the threshold theorem off powers of two

## A1. `[THM]` It generalises verbatim

`THRESH.STRATIFIED.TIGHT` was stated for `n = 2^v`. The 2-adic level structure was a convenience,
not a hypothesis. For any `d | n`, the condition `Φ_d | F` frees exactly those `r` with
`n/gcd(r,n) = d`, i.e. `r = (n/d)·s` with `gcd(s,d) = 1`, so

```text
   c_d = #{r ≤ w : gcd(r,n) = n/d} ~ w·φ(d)/n ,        cost = deg Φ_d = φ(d) .
```

Hence `frac_S = Σ_{d∈S} c_d/w → Σ φ(d)/n` and `deg Φ_S = Σ φ(d) = n·frac_S` — **exactly, for every
`n`**. The long-division bound needs only `Φ_S | X^n − 1` and `Φ_S(0) = ±1` (true: `Φ_d(0) = 1` for
`d ≥ 2`, `Φ_1(0) = −1`), so `N_S ≤ 3^{n(1−frac_S)}` and `γ_S ≤ γ_gen` at every `n`. Equality iff
`Φ_S = (X^n−1)/(X^m−1)` for `m | n`, i.e. `S = {d | n : d ∤ m}` — the coset family, at every `n`.

**Verified**: `Σ_{d>1} φ(d) = n − 1` at `n = 12, 20, 24, 32, 36` (the strata exhaust all but the
`d=1` coordinate), and `c_d/w` matches `φ(d)/n` to the digit once `w = n`:

```text
   n=20 :  d= 2   φ=1  φ(d)/n=0.0500    c_d/w at w=n : 0.0500
           d= 4   φ=2  φ(d)/n=0.1000                   0.1000
           d= 5   φ=4  φ(d)/n=0.2000                   0.2000
           d=10   φ=4  φ(d)/n=0.2000                   0.2000
           d=20   φ=8  φ(d)/n=0.4000                   0.4000
```

## A2. `[RESOLVED]` So why is `n=20` `p`-dependent? Because `w=2` is not asymptotic

The same table at `w = n/4` shows the discrepancy: `d=4` gives `c_d/w = 0.2000` against
`φ(d)/n = 0.1000`. At the measured setting `n=20, w=2` it is starker — the stratum `Φ_10 | F` frees
`r = 2`, so `c_10 = 1` and `frac = 1/2`, while `φ(10)/n = 0.2`:

> the stratum buys **half** the conditions for a **fifth** of the entropy,
> ratio `(1 − 0.2)/(1 − 0.5) = 1.6 > 1`.

So at small `w` the strata genuinely beat generic — which is exactly the `p`-dependence measured
(`D(4) = 10, 50, 50` and `D(5) = 216, 146, 76` at `p = 401, 421, 461`) — and asymptotically they
cannot, because `c_d/w → φ(d)/n`. **One formula covers both facts.** There was never a special
property of `n = 20`; there was a small-`w` regime, and `n = 20` happened to be measured in it.

## A3. `[MEASURED]` Which strata the `n=20` solutions occupy — and a refuted handoff

Labelling each disjoint pair by `{d : Φ_d | F}`:

| `p` | `m` | pairs | strata |
|---|---|---|---|
| 401 | 4 | 10 | `{2,4,10,20}`: **10** |
| 421 | 4 | 50 | `{2,10}`: 40, `{2,4,10,20}`: **10** |
| 461 | 4 | 50 | `{2,10}`: 40, `{2,4,10,20}`: **10** |
| 401 | 5 | 216 | `{2,10}`: 160, none: 40, `{2,5,10}`: 10, `{5,10,20}`: 4 |
| 421 | 5 | 146 | `{2,10}`: 140, `{5,10,20}`: 4, `{2,5,10,20}`: 2 |
| 461 | 5 | 76 | `{2,10}`: 40, none: 20, `{2,5,10}`: 10, `{5,10,20}`: 4 |

Two readings, one confirming and one refuting:

**`[CONFIRMS]` The coset family at a non-2-power `n`.** The stratum `{2,4,10,20}` is
`Φ_2Φ_4Φ_10Φ_20 = (X^{20}−1)/(X^5−1)` — a prefix/coset stratum, `δ` constant on residue classes mod
`5`, i.e. unions of `μ_4`-cosets. It carries **exactly 10 pairs at every prime**, and
`C(n/d₀, 2) = C(5,2) = 10`. `PTE.COSET.FAMILY` predicted that number before the measurement, at a
value of `n` that is not a power of two.

**`[REFUTES]` My handoff hypothesis.** I proposed that the `n=20` excess is the other lane's type-I
`B = −A` stratum. It is not. `B = −A` means `δ_{i+n/2} = −δ_i`, i.e. `(X^{10}+1) | F`, i.e.
`{4,20} ⊆ S`. The dominant family is `{2,10}`, which contains **neither**. So the excess is not
type-I and their `Theorem K` does not apply to it.

`{2,10}` is `Φ_2Φ_10 = X^5 + 1`, i.e. the **alternating profile mod 5 vanishes**:
`Σ_t (−1)^t δ_{j+5t} = 0` for `j = 0..4` — five linear conditions, matching `deg = 5`. It frees
`r = 2` (since `20/gcd(2,20) = 10`), leaving codimension `1`, so its rate decays like `p^{−1}` rather
than `p^{−2}`. **That is the mechanism for the `n=20` non-decay.**

> ### `[NEG]` `NEG.N20.TYPEI`
> "The `n=20` conditional family is the other lane's `B = −A` type-I stratum" — **false**. Tested by
> computing `{d : Φ_d | F}` for every solution; `B = −A` requires `{4,20} ⊆ S` and the dominant
> stratum is `{2,10}`. I also guessed it was `B = ζ_4·A` (`δ_{i+5} = −δ_i` pointwise); **also false**
> — `0` of the pairs satisfy it. `Φ_2Φ_10 | F` is the *alternating sum* over each class mod `5`
> vanishing, a strictly weaker condition than the pointwise one, and no structural reading of it
> (translation, negation, period-10) survives testing.
>
> The handoff to the other lane is therefore: **the dictionary**, not the family. `B = −A ⟺ e_1 = 0`
> is exactly `Φ_d | F for all d | n with d ∤ n/2`, i.e. "`f_1` vanishes identically in `Z[ζ_n]`".
> That dictionary is correct and useful; the claim that `n=20`'s excess instantiates it is not.

---

# Part B — `TARGET.N8`

## B1. `[THM]` An `Ω(n)` lower bound from the cosets

`TARGET.N8` asks for `max_z N_8(z) ≤ poly(n)` on **block-free** 8-subsets of `μ_{2^v}` with
prescribed `(e_1, p_2)` — `w = 2`, `m = 8`. By `PTE.COSET.FAMILY` with `d₀ = 4`, the cosets are the
residue classes mod `B = n/4` and each has `p_1 = p_2 = 0`. So for any seed `S`,

```text
   S ⊔ C_j   has the syndrome of S,  for every class C_j disjoint from S.
```

Take `|S| = 4`, `S` not a full class. Then `|S ⊔ C_j| = 8`, the union is **block-free**, and a
4-element seed meets at most 4 classes, so

> ### `max_z N_8(z) ≥ B − 4 = n/4 − 4 = Ω(n)` on block-free 8-subsets.

This is the condensate value `C(B−occ, t)` at `t = 1`. Superlinear would need `t ≥ 2` — two full
cosets, no seed — which is block-*generated* and excluded. So within the coset construction,
block-free `m=8` gives `Θ(n)` and no more.

**Consequence for the target.** `poly(n)` is not a formality: any proof must survive an `Ω(n)`
construction, so the exponent to be proved has `C ≥ 1`. And the `j=1` rung it sits above is
`N_4 ≤ (n−3)/12` — also linear. **The two rungs have the same lower-bound order**, which is a
reason to expect `N_8 = Θ(n)` rather than a jump, and a concrete target for the upper bound.

## B2. `[MEASURED]` The condensate is exactly tight for *all* 8-subsets — at both `n`

`max_z N_8(z)` over all 8-subsets, as `p` grows at fixed `n`:

```text
   n = 16   (B = 4, condensate C(B,2) = 6, block-free coset bound B-2 = 2)
        p       257  337  353  401  433  449  577  593
        max N (all)     6    6    6    6    6    6    6    6      <- EXACTLY C(4,2), every prime
        max N (free)    5    2    4    4    3    3    4    3      <- above 2, erratic

   n = 32   (B = 8, condensate C(B,2) = 28, block-free coset bound B-2 = 6)
        p          1153 1217 1249 1409 | 1601 1697 1889 2017
        p^w/C(n,m) 0.13 0.14 0.15 0.19 | 0.24 0.27 0.34 0.39
        max N (all)  60   60   60   60 |   28   28   28   28      <- drops to EXACTLY C(8,2)
        max N (free) 33   36   32   32 |   20   25   20   17      <- declining, still 3x above 6
```

> ### `[FINDING]` `N8.CONDENSATE.TIGHT`
> For **all** 8-subsets the condensate `C(B,2) = C(n/4, 2) = Θ(n²)` is attained **exactly** and never
> exceeded, once `p` passes a transition near `p^w ≈ C(n,m)/4` — verified at `n=16` (all eight
> primes) and `n=32` (`p ≥ 1601`, where `60 → 28` and stays). Below the transition the setting is the
> gas regime `MILE.GAS.INDEX` already labels (`γ = 2/32 = 0.0625` against a counting threshold of
> `0.159`), so the `60` is not evidence against the condensate — it is accidents, and they vanish on
> schedule.
>
> **This is why `TARGET.N8` restricts to block-free.** Without that restriction the answer is exactly
> `Θ(n²)` and the target is true with `C = 2` for a reason that carries no information.

And with the restriction, the target is genuinely open in the measured window: the coset construction
gives `Ω(n)` (§B1), while the measured block-free maximum at `n=32` is still `17` at `p = 2017`
against a coset bound of `6`, and still declining. So:

> ### `[OPEN]` The block-free maximum is **not** settled by the structural family.
> `Ω(n)` from cosets, `Θ(n²)` if the blocks are let back in, and the measured block-free values sit
> between and have not converged at the largest `p` reachable by exhaustive census
> (`C(32,8) = 1.05×10⁷` per prime; `n = 64` needs `C(64,8) = 4.4×10⁹` and is out of reach this way).
> **Removing the blocks removes the extremal family, and what remains has no construction behind
> it.** That is precisely the content of the target, and it is now quantified rather than asserted.

| claim | tag |
|---|---|
| the stratified threshold theorem holds for every `n`, not just `2^v` | **[THM]** |
| `Σ_{d>1} φ(d) = n−1` and `c_d/w → φ(d)/n` | **[MEASURED]** `n = 12,20,24,32,36` |
| the `n=20` `p`-dependence is the small-`w` regime, ratio `1.6` | **[DERIV]** + **[MEASURED]** |
| the coset family gives exactly `C(5,2)=10` pairs at `n=20, m=4`, every prime | **[MEASURED]** |
| the `n=20` excess is the other lane's `B=−A` type-I stratum | **[FALSE]** — `NEG.N20.TYPEI` |
| the `B=−A` ⟺ `Φ_d\|F for d ∤ n/2` dictionary | **[THM]** — correct and handed over |
| `max_z N_8(z) ≥ n/4 − 4` on block-free 8-subsets | **[THM]** |
| the condensate `C(B,2)` is exactly tight for all 8-subsets | **[MEASURED]** `n=16` all 8 primes; `n=32` once `p ≥ 1601`, `60 → 28` |
| the coset bound is tight for **block-free** 8-subsets | **[FALSE]** — `17` at `n=32, p=2017` against `6`, still declining |
| `max_z N_8(z)` over ALL 8-subsets is `Θ(n²)`, so block-freeness is essential to the target | **[MEASURED]** |
