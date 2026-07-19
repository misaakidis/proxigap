# Why powers of two: the FRI requirement *is* the arithmetic hypothesis

*2026-07-19. Answers "why is `s = 2^v` better behaved?", left `[OPEN]` in
`prize_quantifiers_over_p_s.md` §5. The answer is not a coincidence of the data:
**the property FRI needs from `L` is exactly the property that makes the
characteristic-zero count clean.***

---

## 1. What FRI needs

FRI folds by `x ↦ x²`. For the fold to be `2`-to-`1` at *every* level of the
tower

    μ_{2^v} ⊃ μ_{2^{v−1}} ⊃ ⋯ ⊃ μ_2 ⊃ μ_1,

each successive index must be 2, with kernel `{±1}` throughout. That is precisely
the demand that `|L|` be a power of two (prize paper Def. 2.12: *"a multiplicative
coset of a subgroup `H ⊆ F*` whose order is a power of two"*).

**The structural content, stated arithmetically:**

> `μ_{2^v}` has **no subgroup of odd prime order**. Its only subgroups are the
> `μ_{2^j}`, and the only nontrivial "internal symmetry" it carries is the
> involution `x ↦ −x` — which *is* the FRI fold kernel.

## 2. Lam–Leung: that hypothesis kills all exotic vanishing sums

> **Theorem (Lam–Leung).** Let `N = p_1^{a_1}⋯p_k^{a_k}` and let
> `ζ_1 + ⋯ + ζ_n = 0` with each `ζ_i` an `N`-th root of unity. Then
> `n ∈ ℕp_1 + ⋯ + ℕp_k`.
>
> (`refs/lam-leung_math-9511209.pdf`, already in the repo.)

For `N = 2^v` the only prime is 2, so **every vanishing sum of `2`-power roots of
unity has even length, and decomposes into minimal sums of length 2** — i.e. into
`{ζ, −ζ}` pairs. There are no exotic minimal relations at all.

Contrast `3 | s`: `μ_3 ⊂ μ_s` supplies the minimal relation `1 + ω + ω² = 0` of
length 3 — which is exactly the cube-root triple that produces the
`[3|s]·(4s² − 12s)` term in `route1a_char0_theorem.md`. **The correction term in
that theorem is the `μ_3` vanishing sum, and FRI's hypothesis excludes it.**

## 3. Second proof of `R_3(ℂ) = D_3` for `s = 2^v`, via FRI structure

`route1a_char0_theorem.md` proves this by the self-inversive relations. Here is
an independent proof that runs *entirely* through the property of §1 — so the
prize-relevant case has two proofs from different directions.

Write the first equation as a vanishing sum of six roots of unity in `μ_{2^v}`
(note `−1 ∈ μ_{2^v}` for `v ≥ 1`):

    a_1 + a_2 + a_3 + (−b_1) + (−b_2) + (−b_3) = 0.

By §2 it decomposes into **three `±` pairs**. A pair is one of:

| type | pair | consequence |
|---|---|---|
| (i) | `{a_i, −b_j}` | `a_i = b_j` |
| (ii) | `{a_i, a_j}`, `i≠j` | `a_i = −a_j` |
| (iii) | `{−b_i, −b_j}` | `b_i = −b_j` |

Let `k` = number of type-(ii) pairs. Those consume `2k` of the three `a`'s, and
`3 − 2k ≥ 0` forces `k ∈ {0, 1}`.

- **`k = 0`**: all three pairs are type (i), so `B` is a permutation of `A`.
  **Diagonal.**
- **`k = 1`**: one pair `{c, −c} ⊆ A`; the remaining `a` pairs with some `b`
  (type (i)), and the last two `b`'s must pair with each other (type (iii)). So
  `A = {c, −c, x}` and `B = {e, −e, x}`.

  Now impose the **second** equation:

      Σaᵢ² = 2c² + x²,   Σbᵢ² = 2e² + x²   ⟹   c² = e²   ⟹   e = ±c   ⟹   B = A.

  **Diagonal.**

Hence there are no non-diagonal solutions and `R_3(ℂ) = D_3(s)` for `s = 2^v`. ∎

> **The `±1` involution is doing all the work** — and it is the FRI fold kernel.
> This is the **thirteenth** recurrence of the `±1` identification in this
> program (cf. `layer2_strategy.md` §5, `M1_gap62_fkm_source_read.md` §9, FKM
> Example 2.3(3)'s `a_i = ±a_j`), and the first where it is visibly the *same*
> object as the protocol's folding map.

## 4. The prediction this makes for the mod-`p` excess

§§2–3 are characteristic zero. The measured phenomenon —
`prize_quantifiers_over_p_s.md` §3, that `max_p excess ≍ 4.5s²` at `s = 2^v` but
is larger and growing for `s ∉ 2^ℕ` — is a mod-`p` statement. The mechanism
predicts:

> **The excess should be governed by `odd(s) := s / 2^{v_2(s)}`, not by `s` or by
> `v_2(s)`** — because `odd(s)` is exactly what supplies extra minimal vanishing
> sums, hence extra structured collision families that can degenerate mod `p`.

Two controlled sweeps test this (`experiments/targetE_odd_part.py`):

- **A**: comparable `s ∈ [56, 76]`, varying odd part → should vary strongly;
- **B**: fixed odd part, varying `2`-adic part → should be roughly flat.

If instead `v_2(s)` were the operative variable, A would be flat and B would vary.

*(Results in §5; this section written before running them.)*

## 5. Results — **the prediction in §4 is REFUTED**

`experiments/targetE_odd_part.py`, 16 primes per `s` in the prize window.

**Sweep A** (comparable `s`, varying odd part) — predicted: `odd(s)=1` minimal,
values rising with `odd(s)`:

| `s` | 64 | 56 | 60 | 68 | 72 | 76 | 66 | 70 |
|---|---|---|---|---|---|---|---|---|
| `odd(s)` | **1** | 7 | 15 | 17 | 9 | 19 | 33 | 35 |
| `max/s²` | 4.50 | **3.86** | 6.00 | 19.06 | 10.00 | 5.68 | 20.73 | 7.71 |

**`odd(s) = 1` is not the minimum** — `s = 56` (`odd = 7`) is lower. And the
values are not monotone in `odd(s)`: `odd = 17 → 19.06` but `odd = 19 → 5.68`.

**Sweep B** (fixed odd part, varying 2-adic part) — predicted: flat.

| `odd(s)` | values of `max/s²` as `v₂` increases | flat? |
|---|---|---|
| 1 | 2.25, 4.50, 4.50, 4.22 | **yes** |
| 3 | 0.00, 3.00, 3.00, **41.62**, 16.31 | **no** |
| 5 | 3.60, 6.30, 14.40, 6.30 | **no** |
| 7 | 3.86, 3.86, 4.50, 5.79 | **yes** |

**Neither sweep behaves as predicted.** `odd(s)` is *not* the governing variable.

### What the data actually says

Not *minimality* but **stability**:

> Powers of two give a **moderate and stable** `max/s²` — `2.25, 4.50, 4.50,
> 4.22, 5.20` across `s = 16…256`. General `s` is **erratic** — `0.00` at
> `s=12`, `41.62` at `s=96`, `20.73` at `s=66`, but also `3.86` at `s=56`,
> which is *below* every power of two.

So the honest statement is: `s = 2^v` is well-behaved and *predictable*; other `s`
are sometimes better and sometimes far worse. The `odd = 7` family is as stable as
the powers of two; the `odd = 3` and `odd = 5` families are not.

### Correction owed to `prize_quantifiers_over_p_s.md` §3

That note wrote: *"Contrast the non-power-of-two `s`, where `max/s²` is both
larger and growing: `s=36`: 13.3, `s=44`: 15.8, `s=52`: 14.7, `s=60`: 8.0."*
**That was cherry-picked** — I listed only the bad cases. The `odd = 7` family
(`3.86, 3.86, 4.50, 5.79`) is comparable to the powers of two, and `s = 56` beats
them. The contrast is real for *some* `s` and false for others. Corrected there.

**What is unaffected:** the prize-regime claim itself. `max_p excess ≍ 4.5 s²` at
`s = 2^v` over `s = 16…256` stands — that measurement did not depend on the
comparison, and Target E in the prize regime is unchanged.

### Status of §§1–3 vs §4

**§§1–3 are a theorem and stand.** FRI's power-of-two requirement ⟺ no odd-order
subgroups ⟺ (Lam–Leung) only `{ζ,−ζ}` vanishing sums ⟹ `R_3(ℂ) = D_3` with no
correction term. That genuinely *is* the explanation for the characteristic-zero
side, and it is proved twice.

**§4 was my extrapolation from it to the mod-`p` side, and it is wrong.** The
char-0 mechanism does not govern the excess. This is the recurring pattern in this
program — correct structural observation, incorrect inference drawn from it — and
it is the reason §4 was written down before the sweep ran.

> **Why `s = 2^v` gives a stable mod-`p` excess is `[OPEN]`, and the obvious
> mechanism has been eliminated.**

## 6. Where this leaves things

**Half the question is answered, and it is the half the user's framing predicted.**
FRI's power-of-two requirement is not incidental to the arithmetic: it *is* the
hypothesis "`μ_s` has no odd-order subgroup", which via Lam–Leung removes every
exotic vanishing sum and makes the characteristic-zero count exactly the diagonal.
The `[3|s]` correction term in `route1a_char0_theorem.md` is literally the `μ_3`
relation that FRI's smoothness excludes. That is a genuine structural explanation
and it is proved.

**The other half is not answered.** The mod-`p` excess — the thing Target E is
actually about — is not governed by this mechanism, and `odd(s)` is not the
operative variable. What distinguishes powers of two empirically is the *stability*
of `max/s²`, not its size.

**Consequences for how results should be stated.** The `[QUESTIONED]` tag on
B2_assemble for general `s` should stay, but it should no longer be framed as
"non-powers-of-two are worse" — the `odd(s)=7` family disproves that. The right
framing is that the excess is erratic in `s` for reasons not yet identified, and
that the prize's `s = 2^v` happens to sit in a stable family.

**Next probe — DONE, see `targetE_orbit_count.md`.** The orbit count was
computed. Outcome: the `3 | s` mechanism of §§1–3 **does** appear at the orbit
level and is now a theorem there (the stabiliser of a 3-element multiset is
trivial or of order 3, so `μ_3` is the *only* possible structured orbit — which
is why `odd(s) = 7, 17, 19` showed nothing in §5's sweep). But those orbits are
characteristic-zero cube-root triples, already subtracted, so **they are not the
excess**. The excess lives in the *free* orbits, which track the birthday
baseline on average (ratio 1.06) yet spike to 17× at `s=96, p=5857` — real
structure, unexplained. So §4's refutation stands and the open question is
narrowed to: **why are the free-orbit spikes milder for `s = 2^v`?**
