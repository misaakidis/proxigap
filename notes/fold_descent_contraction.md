# Does the fold descent contract? No — and the obstruction is exactly criticality

*2026-07-21. Link **L5** of `PROGRAM_sidon_primes.md`; answers the RG objection raised in
`PHYSICS_REALITIES.md` §2. Script: `experiments/fold_descent_contraction.py` (sections S1–S8,
all results below reproduced by it).*

**Headline. The fold descent is an EXACT bijective factorisation — nothing is lost, and in
characteristic zero it reproduces `Λ = Λ₀` on the nose. But the contraction constant `C` is
provably NOT bounded: it obeys `Σ_u log₂ C_u ≈ n / p^γ` [DERIV, MEASURED, pigeonhole-tight],
so the descent is vacuous unless `γ·log_n p ≥ 1`, i.e. `p ≥ n^{1/γ}`. The truth needs only
`γ·log₂ p ≳ 1`; the descent needs `γ·log₂ p ≳ log₂ n`. **The loss factor is exactly `log₂ n`,
the number of rungs** — each rung independently re-pays the multiplicity (diagonal) entropy.
Worse, the extremal configuration for `C_u` is exactly uniform multiplicity `2^{v-u}`, which is
the **fixed point of the complement duality** — verified here to be a genuine involution on
`Λ_max`. So the descent is weakest precisely at the self-dual critical point `m = n/2` where
the gas is measured to live. **L5 as posed is closed negatively.***

---

## 0. What was asked and what the answer is

| question | answer |
|---|---|
| Is there `Λ_v ≤ C·Λ_{v-1} + D_v` with `C` bounded? | **No.** `C` is unbounded; growth law in §5 |
| What is `C`? | the sign-/twist-lift multiplicity, §3; `log₂ C_u ≥ 2^{u-1}[log₂(m/2^{u-1}+1) − γ log₂ p]` |
| Is the naive `C = 2^m` the truth? | No — but the correct answer is not `O(1)` either |
| Is `D_v` controllable? | **No.** `D_v` *is* the dominant term, same failure as master-divisibility |
| Does `μ = m/n` double? | **Yes, exactly.** `m` is preserved identically |
| Does the support escape it? | **No.** Verified: conditions do not descend to the support (S8) |
| Is `m ↔ n−m` an involution on `Λ_max`? | **Yes** [THM, verified exhaustively] (S1) |
| Is any `m`-range closed? | Only `m ≲ p^γ`, and even there only **conditionally** (§6) |

---

## 1. The pushforward, exactly [THM]

`n = 2^v`, `μ_n = ⟨g⟩ ≤ 𝔽_p^×`, fold `a ↦ a²` onto `μ_{n/2}`, fibre `{±s}`. Fix reps
`s_y = g^{i_y}`, `i_y ∈ {0,…,n/2−1}` — a **half-window** of `ℤ/n`; note no two reps are
antipodal.

For a multiset `M` on `μ_n` write `c_y = mult(s_y) + mult(−s_y)` and
`d_y = mult(s_y) − mult(−s_y)`. Then, since `(±s)^{2j} = s^{2j}` and `(±s)^{2j−1} = ±s^{2j−1}`:

```
  EVEN:   p_{2j}(M)    = p_j(M²)                        j = 1..⌊w/2⌋      (survives verbatim)
  ODD:    p_{2j−1}(M)  = Σ_y d_y · g^{i_y(2j−1)}        j = 1..⌈w/2⌉      (twisted sector)
```

`(c, d)` determines `M` (same parity, `mult(±s) = (c ± d)/2`). So:

> **[THM] The fold is a bijection `M ↔ (M², d)`.** No constraint is lost. The odd power sums
> are *not* discarded — they become the moments of the signed fibre-difference vector `d`
> against the **odd frequencies** `1,3,…,2⌈w/2⌉−1`, supported on a half-window.

This is the set/ℓ^∞ analogue of the tuple-level split already banked in
`fold_moment_recursion.md` §1 (there for Vinogradov `R_κ`; here for `Λ_max`).

Consequently the descent inequality is *exactly*

```
    Λ_v(m,w)  ≤  C_v · Λ'_{v-1}(m, ⌊w/2⌋),      C_v := max over folded M of #{lifts sharing an odd syndrome}
```

with `Λ'` the **multiset** fibre count, and iterating gives `Λ_max ≤ (Π_u C_u) · Λ_bottom`.
There is no additive `D_v`: the diagonal enters multiplicatively, inside `C_u`. That is
already the warning — the master-divisibility failure mode (`conditional_chain.md` §57,
`master_divisibility_conjecture.md` §2) was omitting `κ!·n^κ`; here the same term cannot be
omitted because it *is* the constant.

### 1.1 Characteristic zero: the lift is unique [THM]

`Φ_n(X) = X^{n/2} + 1`, degree `n/2`. A lift difference is `f = (d − d')/2`, an integer vector
on the half-window `{0,…,n/2−1}`, i.e. a polynomial of degree `< n/2`, and the `j = 1`
condition says `f(ζ) = 0`. Since `deg f < deg Φ_n`, `f ≡ 0`.

> **[THM] In characteristic zero `C_u = 1` at every rung, from the `j = 1` condition alone.**

Hence in char 0 the descent gives `Λ = Λ_bottom` exactly, and `Λ_bottom` is the multiset count
on `μ_{d₀}`, `d₀` = least 2-power exceeding `w` — which is `Λ₀ = C(n/d₀, m/d₀)`. **The
factorisation reproduces the Lean char-0 theorem (`CharZeroGeneral.lean`) exactly.** This is
the strongest available correctness check on the whole construction, and it localises the
entire residue in `Π_u C_u`: *every* mod-`p` sporadic is a failure of half-window lift
uniqueness. Structurally satisfying. Quantitatively fatal, as follows.

---

## 2. The RG couplings: `μ → 2μ` is correct, and the support does not escape

**[THM] `m` is exactly preserved.** Each `a ∈ A` contributes exactly one element to the
multiset `A²`; `Σ_y c_y = m` identically. Asserted on every one of 120 000 random trials (S2).
So `μ = m/n → 2μ`: **relevant, eigenvalue 2**, confirming `PHYSICS_REALITIES.md` §2.

**The support law.** A fibre leaves the support iff both its elements are absent, so with
`ν = 1 − μ` the support-complement density is exactly `ν² `:

| `m` (n=32) | `μ` | multiset size | mean support | `ν²` | measured `1 − supp/(n/2)` |
|---|---|---|---|---|---|
| 4 | 0.125 | 4 | 3.81 | 0.7656 | 0.7621 |
| 8 | 0.250 | 8 | 7.09 | 0.5625 | 0.5566 |
| 16 | 0.500 | 16 | 12.12 | 0.2500 | 0.2423 |
| 24 | 0.750 | 24 | 15.09 | 0.0625 | 0.0566 |

**[MEASURED] The support escape fails.** One might hope to descend on the support (a genuine
*set*, whose density obeys the benign `ν → ν²`) rather than the multiset. It does not work,
for a one-line reason: `p_j(M) = p_j(S) + 2p_j(D)` (`D` = doubled part, `S` = simple part),
whereas the support has `p_j(S) + p_j(D)`. Dropping multiplicities discards exactly the
doubled part's contribution, so the collision conditions **do not descend to the support**.
Verified directly (S8, `n=16`): the members of a maximal fibre fold to a *single* multiset
syndrome class in 12/12 configurations, but their **supports** fall into up to **9 distinct
classes**:

```
   p    m  w | multiset image collides | support image collides
   17   6  2 |  True  (1 class)        |  False (9 classes)
   17   6  3 |  True  (1 class)        |  False (2 classes)
   17   8  2 |  True  (1 class)        |  False (9 classes)
   17   8  3 |  True  (1 class)        |  False (3 classes)
```

(At larger `p` the maximal fibre happens to *be* the condensate, whose supports coincide by
accident of uniformity — that is not a law, as `p = 17` shows.) **The escape is closed.**

---

## 3. The constant `C`, exactly

At rung `u` (level `u → u−1`): `N = 2^{u−1}` fibres downstairs, level-`u` multiplicity cap
`c_max = 2^{v−u}`. For a downstairs multiplicity `c_y`, the number of splits is

```
    L(c) = #{(a,b) : a+b = c, 0 ≤ a,b ≤ 2^{v−u}} = min(c, 2^{v−u+1} − c) + 1 .
```

All `Π_y L(c_y)` lifts share the even syndrome and are distributed over at most `p^{t_u}` odd
syndromes, `t_u = ⌈γ·2^{u−1}⌉`. Hence, **rigorously**:

> **[THM, pigeonhole]  `C_u ≥ max_{Σc_y = m} Π_y L(c_y) / p^{t_u}`.**

`log L` is concave, so the max is at uniform `c_y = m/2^{u−1}`, giving
`C_u ≥ (m/2^{u−1} + 1)^{2^{u−1}} / p^{t_u}`, i.e.

```
    log₂ C_u  ≥  2^{u−1} · [ log₂(m/2^{u−1} + 1)  −  γ·log₂ p ] .          (★)
```

**The extremal profile is uniform `c_y = 2^{v−u}`, attained exactly at `m = n/2`.** At the top
rung this specialises to the set case: `c ∈ {0,1,2}`, `L = (1,2,1)`, so the lift count is `2^k`
with `k` = number of *singly*-occupied fibres, maximised at `2^{n/2}` when `m = n/2`. Doubled
fibres have `L(2) = 1` — their lift is forced — so the ambiguity is carried entirely by the
half-occupied fibres, and is maximal at half density.

### 3.1 The pigeonhole is tight — there is no hidden rigidity [MEASURED]

This is the decisive measurement. Exhaustive enumeration of the lift classes at `v = 6`
(`n = 64`, `m = 32`, `γ = 1/8`):

| `p` | rung `u` | `N` | `c` | `L(c)` | total lifts | `t_u` | pigeonhole `(★)` | **`C` measured** |
|---|---|---|---|---|---|---|---|---|
| 193 | 3 | 4 | 8 | 9 | 6 561 | 1 | 33.99 | **34** |
| 193 | 4 | 8 | 4 | 5 | 3.91e5 | 1 | 2 024 | **2 049** |
| 257 | 3 | 4 | 8 | 9 | 6 561 | 1 | 25.53 | **33** |
| 257 | 4 | 8 | 4 | 5 | 3.91e5 | 1 | 1 520 | **1 676** |
| 1153 | 3 | 4 | 8 | 9 | 6 561 | 1 | 5.69 | **9** |
| 1153 | 4 | 8 | 4 | 5 | 3.91e5 | 1 | 338.8 | **351** |

Measured `C` tracks the counting bound to within 1–30 %. **The odd-frequency half-window
conditions cut the lifts down by exactly the naive factor `p^{t_u}` and not one bit more.**
The same holds at the top rung, where `C` is exhaustively computable over all `2^{n/2}` sign
vectors (S4): e.g. `n = 32, p = 97, t = 1`: measured 676 vs pigeonhole 675.6; `p = 257, t = 1`:
256 vs 255. This kills the hoped-for mechanism — there is no arithmetic rigidity beyond
counting, so no argument of the "the surviving constraints cut the sign choices down
drastically" type can succeed.

---

## 4. `C` at the top rung alone looks fine — and that is the trap

Top-rung `C` (exhaustive, `m = n/2`, so this *is* the worst case for that rung):

| `n` | `p` | `γ` | `C` measured |
|---|---|---|---|
| 16 | 17 | 1/8 | 16 |
| 16 | 257 | 1/8 | 1 |
| 32 | 97 | 1/8 | 32 |
| 32 | 257 | 1/8 | 5 |
| 32 | 641 | 1/8 | 2 |
| 32 | 1153+ | ≥1/8 | 1–3 |

At `p ≳ n²` the top rung has `C ∈ {1,…,5}` — which, iterated over `v` rungs, would give
`5^v = n^{2.3}`, i.e. **poly**. This is exactly the encouraging-looking measurement that would
have been reported as progress had we stopped here. It is misleading: the top rung is the one
with the *smallest* multiplicities (`c ≤ 2`) and hence the smallest lift ambiguity. The damage
is at the deep rungs, where multiplicities have accumulated to `2^{v−u}` while the constraint
count has fallen to `γ2^{u−1}`.

---

## 5. The growth law, and the exact threshold [DERIV + MEASURED]

Summing `(★)` over rungs with `j = v − u`, `j₀ = γ log₂ p`:

```
   Σ_u log₂ C_u  ≳  Σ_{j > j₀} 2^{v−j−1}(j − j₀)  =  2^{v−1}·2^{1−j₀}  =  n / p^γ .
```

Verified against the exact rung-by-rung sum over `v = 6..14`, `γ ∈ {1/8, 1/4}`,
`p = n^c`, `c ∈ {1,2,4}` (S7): ratio to `n/p^γ` is **0.61–1.43**, and the sum is identically
**0** as soon as `γc ≥ 1`. Direct exhaustive corroboration at `p ≈ n²`, `γ = 1/8`, `m = n/2`:

| `v` | `n` | `Σ_u log₂ C_u` (rung-exact, `p ≈ n²`) | `log₂ C(n, n/2)` (trivial bound) |
|---|---|---|---|
| 6 | 64 | 15.9 | 60.7 |
| 7 | 128 | 32.5 | 124.2 |
| 8 | 256 | 64.9 | 251.7 |

`15.9 / 32.5 / 64.9` against `n = 64 / 128 / 256`: **linear in `n`**, slope `≈ 0.25 = 1/p^γ`.

> ### [THM/DERIV] The threshold
>
> ```
>     Π_u C_u  ≤  poly(n)      ⟺      n / p^γ = O(log n)      ⟺      γ · log_n p  ≥  1
>                                                             ⟺      p  ≳  n^{1/γ}.
> ```
>
> Compare the *truth's* requirement. Global pigeonhole gives
> `Λ_max ≥ C(n,m)/p^w = 2^{n(H(μ) − γ log₂ p)}`, so `(R)` can only hold when
> `γ·log₂ p ≥ H(μ)`, i.e. `γ·log₂ p ≳ 1`.
>
> **The descent needs `γ·log₂ p ≳ log₂ n`; the truth needs `γ·log₂ p ≳ 1`.
> The descent is off by a factor of `log₂ n` — precisely the number of rungs.**

That is the whole negative result in one line: *the descent re-pays the diagonal entropy once
per rung, and it cannot afford `log₂ n` of them.* At the challenge's own parameters
(`γ = 1/8`) the descent requires `p ≥ n⁸`.

---

## 6. What range, if any, the descent does close

Rung `u` is non-vacuous iff `m/2^{u−1} + 1 ≤ p^γ`, so the descent runs from `u = v` down to
`n_min ≈ 2m/(p^γ − 1)`, i.e. `r = log₂(n(p^γ−1)/2m)` usable rungs, and the residual object is a
multiset of weight `m` on `n_min` points, bounded crudely by `(m+1)^{n_min}`. Poly requires
`(2m/p^γ)·log₂ m = O(log n)`:

> **[DERIV, CONDITIONAL] The fold descent can give `Λ_max = poly(n)` only for
> `m = O(p^γ · log n / (γ log p))`, i.e. `m ≲ p^γ`; with `p = n^c` that is `m ≲ n^{cγ}`.
> Outside that range it is PROVABLY vacuous by §5.**

And "conditional" is load-bearing: even inside `m ≲ p^γ` the descent only *reduces* `(R)` to
"`C_u = O(1)` per rung", which by §1.1 is the statement that half-window odd-frequency ternary
vanishing sums are rare mod `p` — **a sibling of the residue, not a solution to it**. So the
descent closes no `m`-range unconditionally. Illustrative (`γ = 1/8`):

| `γ` | `c` (`p = n^c`) | `n` | largest `m` the descent could reach | covers `m = n/2`? |
|---|---|---|---|---|
| 1/8 | 1 | 2²⁰ | ~45 | no |
| 1/8 | 2 | 2²⁰ | ~128 | no |
| 1/8 | 4 | 2²⁰ | ~2 048 | no |
| 1/8 | 8 | 2²⁰ | ~1.05e6 | **yes** |
| 1/16 | 4 | 2²⁰ | ~128 | no |

The pattern is exactly `γc ≥ 1`.

**One rung, quantified.** `PHYSICS_REALITIES.md` §2 estimated `log₂(n/m)` usable rungs from
the density flow. The sharper count is `log₂(n p^γ / 2m)` — the density argument is right in
spirit but `p^γ` rungs' worth of room is bought back by the constraints. At `m = n/2` and
`p ≈ n²`, `γ = 1/8`, that is `log₂(p^γ) ≈ 2.4` rungs, not one — but `2.4` rungs out of `20` is
not an induction, and the estimate's conclusion stands unchanged.

---

## 7. Why it fails at `m = n/2`: the duality fixed point [THM + MEASURED]

**The complement duality is a genuine involution.** `Theorem 4` of `char0_general_mw.md` is
verified here in the sharp form needed (S1, `n = 16`, exhaustive over `w ∈ {2,3,4}`,
`m ∈ {4..8}`, all 15 configurations):

> **[THM] `A ↦ A^c` maps the `(m,w)`-fibre over `z` bijectively onto the `(n−m,w)`-fibre over
> `−z`.** *(Proof: `p_j(μ_n) = 0` for `1 ≤ j ≤ w < n`, so `p_j(A^c) = −p_j(A)`.)*
> Hence `Λ_max(m,w) = Λ_max(n−m,w)` **exactly**, fibrewise.

Verified fibrewise (not merely as an equality of maxima) in every case:
`Λ(4)=Λ(12)=4`, `Λ(6)=Λ(10)=5`, `Λ(7)=Λ(9)=6`, `Λ(8)=8` at `w=2`; and the maximum over `m` sits
at `m = 8 = n/2` in every row. So `m = n/2` is the **self-dual fixed point**, and the measured
peak of `Λ_max` and of `N_sp` sits there. Kramers–Wannier reading confirmed.

**And the fold tower is duality-equivariant.** Complementation acts on the rung-`u` multiset by
`M ↦ 2^{v−u+1}·𝟙 − M`. Its fixed point is uniform multiplicity `c_y = 2^{v−u}` — which is
*precisely* the profile maximising `Π_y L(c_y)` in §3.

> **This is the structural statement of the failure.** The RG decimation's most divergent
> configuration is the fixed point of the duality that pins the critical point. The fold
> descent is not merely weak at `m = n/2` by accident of parameters; it is weakest exactly
> *because* `m = n/2` is self-dual. A descent that moves `m` relative to `n` cannot reach a
> self-dual critical point — the coordinator's conjecture in `PHYSICS_REALITIES.md` §2 is
> **correct**, and this is the proof of it.

Corroborating [MEASURED] (S2b): the maximal fibre at `n=16, m=8, w=3` consists entirely of sets
with `κ = 4` doubled fibres out of 8 — i.e. maximal fibres *are* the multiplicity-heavy
configurations, not a benign multiplicity-free subclass. The condensate `Λ₀` (the
`μ_{d₀}`-coset exchanges) folds after `log₂ d₀` rungs to uniform multiplicity `d₀`: the
condensate itself sits at the extremal profile.

---

## 8. End-to-end: one rung already makes the quantity worse [MEASURED]

Direct check of `Λ_v ≤ C·Λ'_{v−1}` at `n = 16` (S6). The inequality holds in 18/18 cases (it is
a theorem), but note the middle column:

| `p` | `m` | `w` | `Λ_v` | `Λ'_{v−1}` (multiset) | `C` realised |
|---|---|---|---|---|---|
| 17 | 6 | 2 | 32 | **48** | 5 |
| 17 | 6 | 3 | 5 | **48** | 2 |
| 17 | 8 | 2 | 54 | **67** | 16 |
| 17 | 8 | 3 | 7 | **67** | 2 |
| 97 | 6 | 3 | 3 | **16** | 1 |
| 97 | 8 | 3 | 6 | **19** | 1 |

`Λ'_{v−1} > Λ_v` in **18/18** cases, often by an order of magnitude, *before* multiplying by
`C`. The folded object is harder to bound than the original one. `γ` being marginal is not
enough: `Λ` is not a function of `γ` alone, and the relevant coupling `μ` is relevant.

---

## 9. Status ledger

| claim | status |
|---|---|
| fold is a bijection `M ↔ (M², d)`; odd sums = twisted half-window moments | **[THM]** §1 |
| char-0 lift uniqueness `C_u = 1`, from `j=1` alone | **[THM]** §1.1 |
| factorisation reproduces `Λ = Λ₀` in char 0 (matches Lean) | **[THM]** §1.1 |
| `m` preserved, `μ → 2μ`, `ν → ν²` | **[THM + MEASURED]** §2 |
| support does not descend (escape closed) | **[MEASURED, 12/12]** §2 |
| `C_u ≥ Π L(c_y)/p^{t_u}`, extremal at uniform `c = 2^{v−u}` ⟺ `m = n/2` | **[THM]** §3 |
| pigeonhole is tight (no hidden rigidity) | **[MEASURED]**, within 1–30 %, §3.1 |
| `Σ_u log₂ C_u ≈ n/p^γ` | **[DERIV + MEASURED]**, ratio 0.61–1.43, §5 |
| descent needs `γ log₂ p ≳ log₂ n` vs truth's `≳ 1`; loss = #rungs | **[DERIV]** §5 |
| descent range `m ≲ p^γ`, and only conditionally | **[DERIV, CONDITIONAL]** §6 |
| `m ↔ n−m` is a fibrewise involution on `Λ_max`; `m=n/2` self-dual | **[THM + MEASURED 15/15]** §7 |
| fold tower duality-equivariant; extremal profile = duality fixed point | **[THM]** §7 |
| `Λ'_{v−1} > Λ_v` in practice | **[MEASURED, 18/18]** §8 |

## 10. What this closes, and what it leaves

**Closed.** L5 in the form posed ("does the fold descent contract?") is answered **no**, with
an explicit growth law and a matching measurement. The corpus's last untried mechanism is
spent *as a descent*. Add to `THE_RESIDUE.md` §5 (excluded tool classes):

> **fold / RG descent** — the density `μ = m/n` is a relevant coupling (eigenvalue 2) while the
> gap `γ` is only marginal, so the multiplicity (diagonal) entropy is re-paid at each of the
> `log₂ n` rungs. The per-rung pigeonhole loss is measured tight, giving
> `Σ log₂ C_u ≈ n/p^γ`; the method therefore requires `p ≥ n^{1/γ}` where the truth requires
> only `p ≥ 2^{1/γ}`. The extremal configuration is the fixed point of the complement duality
> `m ↔ n−m`, so the descent is weakest exactly at the self-dual critical point `m = n/2`
> where the gas lives.

**Not closed, and worth keeping.** The factorisation of §1 is correct and is a genuinely new
exact statement about `Λ_max`: *every mod-`p` sporadic is a failure of half-window,
odd-frequency lift uniqueness*, and in char 0 uniqueness holds from a single condition. That
reformulation of the residue —

> count ternary `f` supported on a half-window `{0,…,n/2−1}` of `ℤ/n` with
> `Σ_i f_i g^{i(2j−1)} ≡ 0 (mod p)` for `j = 1..t`

— is sharper than (R5): it is the *split* BCH low-weight problem with the **odd** defining set
and a **half-support** restriction, and the half-support restriction is what makes the char-0
case collapse to one condition instead of `w+1`. If any tool can exploit half-support
rigidity, this is the formulation to hand it. But §3.1 says the mod-`p` count is exactly the
counting heuristic, so that tool is not going to be counting.

**Negative results should not be softened, so plainly:** the descent does not contract, `C` is
not `O(1)` or `poly(v)`, the diagonal cannot be relegated to a controlled additive `D_v`
because it *is* the constant, and no induction over `v = log₂ n` rungs is available in the
regime that carries the residue.
