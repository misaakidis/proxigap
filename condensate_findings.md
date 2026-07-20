# Condensate, (K), and Λ_gas: consolidated findings

*2026-07-20. The ledger for the condensate line: what is machine-checked, what is
proved on paper, what is only measured, and what is open — plus the structural
reason this line stops where it does, and what it transfers to FRI.*

Sources: `condensate_measurement.md` (the measurement run and its error record) ·
`condensate_rigidity.md` (the rigidity reduction) · `kernel_synthesis.md` (the map
of (K)'s faces) · `open_problem.md` (self-contained statement) ·
`notes/converse_condensate_2power.md` (the converse) ·
`notes/direction_condensate_certified_fri.md` (the FRI program).

---

## 0. Ledger

| # | Statement | Status |
|---|---|---|
| 1 | μ_d-invariant `M` with `d > w` has `E_w(M) = 0` | **[Lean]** `Condensate.lean` |
| 2 | There are exactly `C(s/d, j/d)` such `j`-subsets | **[Lean]** `CondensateCount.lean` |
| 3 | Converse: on `s = 2^v`, `E_w = 0` ⟹ μ_d-invariant, `d` = least 2-power `> w` | **[Lean]** `ConverseBase.lean` + `Converse.lean` |
| 3b | Converse holds iff `s` is a prime power or squarefree-2-prime; **false** otherwise | **[proved + verified]** counterexample at `s=30` |
| 4 | Char-0 fiber over `0` is exactly `C(s/d₀, j/d₀)` | **[Lean]** (1+2+3) |
| 4b | 𝔽_p fiber `X(0) ≥ C(s/d₀, j/d₀)` | **[Lean]** (1+2) |
| 4c | 𝔽_p fiber `X(0) = C(s/d₀, j/d₀)` (`p`-independent) | **[measured]** at small λ; *false* in general — see `(32,6,2)` |
| 4d | `X(0) = ∑_{e\|gcd(j,s)} T(s/e, j/e, ⌊w/e⌋)` — stabiliser recursion | **[proved + verified]** `notes/zero_fiber_recursion.md`; 4c is its "all `e ≤ w` strata empty" case |
| 5 | Condensate = locators `f(X) = h(X^d)` = pullbacks along the FRI fold | **[proved]** trivial restatement |
| 6 | At fixed `w`, gas tracks the annealed prediction (0.96–1.07) | **[measured]** |
| 7 | At fixed `j`, gas max stays below the condensate, gap widens | **[measured]**, pre-registered |
| 8 | `Λ_max` = condensate, `A ≪ 1` | **[measured]** at small λ |
| 8b | `Λ_max` = condensate at `A ≳ 1` | **FALSE as measured** — `(40,6)`, `A=1.497`: `argmax ≠ 0`, `X00 = 0`, `Λ_max` gas-driven (`notes/audit_three_items.md`) |
| 9 | **(K)**: `Λ_max ≤ poly(s)·max(1,A)` at `w = Θ(s)` | **OPEN** |
| 10 | Equivalently at `w = Θ(s)`: `Λ_gas ≤ poly(s)` | **OPEN** — same statement |
| 11 | Measurement cannot settle 9/10 | **[argued]** §5, two independent fences |
| 12 | FRI needs strictly less than (K) | **[corpus]** `direction_condensate_certified_fri.md` |

Rows 1–5 are the additions from this line. Rows 9–11 are why it stops.

---

## 1. The condensate, exactly

**Formula.** On μ_s, the fiber of `E_w` over `z = 0` is the set of μ_{d₀}-invariant
subsets, `d₀` = least divisor of `gcd(j,s)` exceeding `w`, and

    X(0) = C(s/d₀, j/d₀),   independent of p.

Measured `= 16` for `(s,j,w) = (64,4,2)` at `p = 193, 449, 1153` (a 35× range in
λ); `= 8` for `(32,4,2)` and `(32,4,3)`; `= 0` for `(32,5,2)`; `= s/4` at
`s = 16,32,64,128`. Exact `p`-independence is itself the check that the
condensate/gas split is real and not a mod-`p` artefact.

**Three views of half (a)**, in increasing order of transparency:

1. *Power sums.* Rescaling by `g` permutes `M`, so `S = ∑_{a∈M} aⁱ = gⁱ·S`, hence
   `(1−gⁱ)S = 0` and `S = 0` whenever `gⁱ ≠ 1`. One `g` of order `> w` kills
   `i = 1..w` at once. **This is what is in Lean** — it needs no roots-of-unity
   machinery at all.
2. *Locators.* `f_M(X) = ∏_{a∈M}(X−a)` divides `X^s−1`; by Newton (char 0),
   `p_1=…=p_w=0 ⟺ f_M` has no `X^{j−1},…,X^{j−w}` term. μ_d-invariance says
   `f_M(X) = h(X^d)`, supported on exponents divisible by `d` — and since `d | j`,
   none of `j−1,…,j−w` is. **One line.**
3. *FRI.* See §2.

**Half (b)**, the count, is a bijection: for any `π` with all fibers of size `d`,
the saturated `j`-subsets correspond to the `(j/d)`-subsets of the base via
`S ↦ π⁻¹(S)`. Instantiated at `π : G → G ⧸ ⟨g⟩`, Lagrange gives base size `#G/d`.

**The converse** (`notes/converse_condensate_2power.md`), for `s = 2^v`: induction
on fold depth. Base lemma is Lam–Leung at the single prime 2 —
`Φ_{2^v} = X^{s/2}+1` irreducible, so `∑c_kζ^k = 0 ⟺ c_k = c_{k+s/2}`. Step: if
`M = ⊔_l b_lμ_e` then `p_e(M) = e·∑_l b_l^e`, so `p_e = 0` makes `{b_l^e}` a set of
**distinct** elements of `μ_{s/e}` stable under negation; negation is
fixed-point-free, hence a perfect matching, and each matched pair unions to a
`μ_{2e}`-coset.

> **Correction on record.** Two Lean docstrings and `condensate_measurement.md`
> §7.2 claimed this needs the *full* Lam–Leung/Sivek classification. It does not —
> only the single-prime case, which is elementary. Being on a 2-power domain is
> what makes it cheap. Fixed in all three places.

**The converse is false in general, and the boundary is sharp**: it holds iff `s`
is a prime power or squarefree with two primes, and fails otherwise
(`12, 18, 20, 24, 30` all break; predicted then verified on 15 values, **all
`n ≤ 30`** — the three-prime half rests on `n = 30` alone, and `n = 105` is
inconclusive (search truncated by cost); no
mispredictions). At `s = 30`, `M = {ζ⁰,ζ¹,ζ¹⁰,ζ¹⁶,ζ²⁰}` is a μ₃-coset union a
**disjoint** μ₂-coset: `p₁ = 0` but invariant under no subgroup. The mechanism is
elementary — μ_p- and μ_q-cosets can be disjoint exactly when `μ_p·μ_q ≠ μ_s`,
i.e. `pq ≠ s`; for `s = pq` squarefree they always meet by CRT, which is why
`s = 15` survives.

This sharpens row 3 considerably. `s = 2^v` is a prime power, so the prize
setting is strictly inside the region where the converse holds — and the 2-power
domain is not merely what makes the proof *cheap*, it is what makes the statement
**true**. The condensate exhausts the `z = 0` fiber only because `s` has one
prime.

---

## 2. The condensate *is* the FRI fold structure

Not an analogy:

- FRI folds `μ_s → μ_{s/2}` by `x ↦ x²`. After `t` folds, `x ↦ x^d`, `d = 2^t`, and
  the fibers are exactly the **μ_d-cosets**.
- A μ_d-invariant `M` is `π⁻¹(S)` — a **pullback along the t-fold fold**. In
  locator form, `f_M(X) = h(X^d)`.
- So the condensate is precisely the family of cheating configurations that are
  **constant on fold fibers** — the ones folding cannot resolve. And
  `C(s/d, j/d)` is just "choose `j/d` points on the folded domain."

This also reads `d₀ > w` protocol-side: at `w = ηs` you need fold depth
`t > log₂(ηs)` — folding *almost all the way down*, leaving `s/d < 1/η` points.
Structural cheaters are those surviving the fold to a constant-size domain.

---

## 3. What the measurements established

With the **correct** char-0 condensate removal (structural = the match already
holds in `ℤ[ζ_s]`; for `s = 2^v`, `∑_k c[k]ζ^k = 0 ⟺ c[k] = c[k+s/2]`):

| | p range | gas / annealed |
|---|---|---|
| s=32, w=2, j=3,4,5 | 97 → 1153 | 0.975 – 1.07 |
| s=64, w=2, j=4 | 449 → 3329 | 0.959 – 1.020 |

And, holding `λ = A ≈ 0.2` on the open side with `j = 4`:

| s | p | condensate | X(0) | gas max | Poisson pred | gas/cond |
|---|---|---|---|---|---|---|
| 16 | 97 | 4 | 4 | 3 | 2 | 0.750 |
| 32 | 449 | 8 | 8 | 4 | 3 | 0.500 |
| 64 | 1601 | 16 | 16 | 4 | 4 | 0.250 |
| 128 | 7297 | 32 | 32 | 5 | 4 | 0.156 |

Ratios against a **pre-registered** 0.75/0.5/0.25/0.16. The condensate is
algebraic (linear in `s` at fixed `j`); the gas max is an extreme value over
`p^w/s` cells (logarithmic).

**Error record**: seven corrections, in `condensate_measurement.md` §8. Every one
of #4–#7 originated in an analytically-derived error bar. The two results that
never broke — the condensate formula and the scaling test — are the two with no
null model in them.

---

## 4. (K), and why it reduces to Λ_gas

**(K)** asks `Λ_max ≤ poly(s)·max(1,A)`. On the open side `A < 1`, so the budget
is `poly(s)`. Write `Λ_max ≈ max(Λ_cond, Λ_gas)`.

**Fixed `w`, `j` fixed** — the measured regime:

| term | size | within budget? |
|---|---|---|
| `Λ_cond` | `s/d₀`, linear in `s` | ✓ but **non-trivially** — it is the dominant term |
| `Λ_gas` | measured below `Λ_cond` | ✓ **for free**, by comparison |

A lucky configuration: the dominant contribution to `Λ_max` is the one computable
in closed form. The gas never needs an absolute bound, only `Λ_gas ≲ Λ_cond` — a
*relative* statement against a certified yardstick, which is exactly what
measurement is good at.

**`w = ηs`** — the prize regime. `d₀ > w = ηs` forces `s/d₀ < 1/η`, so

    Λ_cond = C(s/d₀, j/d₀) ≤ 2^{1/η} = O(1) in s.

| term | size | within budget? |
|---|---|---|
| `Λ_cond` | `O(1)` | ✓ **trivially**; contributes nothing |
| `Λ_gas` | unknown | ← the entire question |

**The structural solutions run out.** There are only so many subgroups of index
below `1/η`. Meanwhile `C(s,m)` and `p^w` are both exponential, so essentially
every solution is accidental. The two-fluid picture **degenerates to one fluid**:
the split now decomposes the problem into *a constant plus the whole problem*.

Hence the gas must be bounded **on its own** — absolutely, not relative to a
certified reference. At fixed `w` there was slack (a linearly-growing known
quantity to hide under); at `w = Θ(s)` there is none.

> The observed inequality `Λ_gas < Λ_cond` was never a theorem about the gas. It
> was a consequence of *the condensate growing*. Switch off the growth and the
> observation has no content left — it constrained the gas only by accident.

---

## 5. Why measurement cannot settle it

**The circle.** Our only estimate of the gas max at `w = Θ(s)` treats the `p^w/s`
fiber occupancies as independent Poisson draws with mean `A`. That model is what
makes the gas `O(1)`. But "the fiber occupancies are annealed" — no fiber
anomalously heavy relative to `A` — is not a lemma feeding into (K). Once the
condensate is negligible, it **is** (K). The argument reduces to

> gas is annealed ⟹ `Λ_max ≤ poly·max(1,A)` ⟹ (K),  and "gas is annealed" ≡ (K).

The premise does all the work and is the conclusion.

**Two independent fences**, either of which alone suffices:

1. *Reach.* Exhaustive `X_z` is feasible only at `s ≤ 128`, `w ≤ 3` — that is
   `η ≈ 0.03`, squarely inside the condensate-dominates regime. Nothing feasible
   probes `w = Θ(s)`.
2. *Power.* The statistic `R = Λ_gas/max(1,A)` is informative only when `A ≥ 1`
   (below that the denominator pins to 1 and one collision saturates it). `A ≥ 1`
   is the near-capacity side — exactly where fixed-`w` tilted Halász already
   closes the problem. The statistic has power only where the question is
   answered, and is blind where it is open. (`reserve_line_scope.py`.)

**And the boundary is real.** The same formula gives `Λ_cond ≥ n^c` at
`η ~ 1/log n` — the **KKH threshold**. There is a genuine phase boundary between
the measured regime and the prize regime, at a known location, and extrapolating
across it demonstrably gives the wrong answer on one side. Any claimed proof of
(K) must degrade at `η ~ 1/log n`; one that does not is wrong.

---

## 6. Is `Λ_gas ≤ poly(s)` the right target?

Three levels:

1. **Literally yes** — at `w = Θ(s)`, (K) *is* `Λ_gas ≤ poly(s)`.
2. **But `Λ_gas` is not fundamental.** It is defined by a char-0 lifting criterion
   (a coincidence is structural if it already holds in `ℤ[ζ_s]`). That is a
   convenience, not a canonical decomposition. The fundamental object is `Λ_max`;
   the fundamental question is whether `E_w` has any exceptional fiber
   concentration — the **monodromy / (V)** question (`plan_V.md`,
   `properties_of_V.md`, `notes/lit_sweep13_growing_w_monodromy_V.md`).
   `Λ_gas ≤ poly` is a *consequence* of large monodromy, not a primitive. This is
   why evidence must come from structure: monodromy gives point counts with
   **derived** error terms rather than posited equidistribution.
3. **For FRI you may not need it at all** — §7.

---

## 7. FRI needs strictly less than (K)

From `direction_condensate_certified_fri.md`, now with both halves of the
condensate count as theorems rather than conjectures:

- FRI's verifier **already opens `f(x)` and `f(−x)`** at every fold query. The
  condensate's signature — fold-invariant structure — is therefore in the
  transcript at **zero extra queries**. The structured part need not be bounded
  blindly; it can be **detected**.
- **The quantifier differs, and this is the crux.** In a protocol the word is
  committed *before* the challenge. FRI needs a per-round statement over random
  challenges — not the worst-case ℓ^∞ bound (K) asserts. That is why the gas half
  is provable in the protocol setting while (K) stays open.
- Soundness then splits: structured cheaters caught by a fold-persistence side
  condition (their count is now a **theorem**, both halves); everything else
  annealed by the fresh per-round challenge.

The load-bearing open piece there is **M3 "visibility"** — not "lists are small"
but "large lists are antipodally *visible*" — with a stated kill criterion. That
is a weaker, cheaper, falsifiable conjecture than (K).

**Map:** (K) is the blind worst-case version — clean, and fenced. FRI's actual
requirement is weaker and sits behind a different conjecture.

---

## 8. Open, sharply

1. For `w = Θ(s)` on the open side, does `max_z X_z` over generic `z` stay
   `≤ poly(s)`? Equivalently: are the accidental (char-p) power-sum vanishing sums
   annealed at `w = Θ(s)`?
2. ~~Is `Λ_max` = the condensate in general?~~ **Answered, negatively, for
   `A ≳ 1`**: `condensate_rigidity.md`'s "exact to `s = 42`" is **withdrawn**
   (`notes/audit_three_items.md`). `argmax = 0` fails in 7 of 15 rows, and
   `Λ_max > X00` at `(24,4)` and `(36,4)` where the condensate is nonzero. What
   remains open is the *refined* form already in
   `direction_condensate_certified_fri.md`: argmax = the largest **structured
   sector**, which at `v₂`-rich primes sits at quarter/mixed `z ≠ 0`.
3. Does the converse of half (a) hold for `s` not a prime power? Open here.
4. **M3 (visibility)** — the FRI-side statement, weaker than 1.

## 9. Method

- **Do not re-run gas statistics for (K).** §5 is structural, not a compute
  problem.
- Both direct counts survived; every null-model-derived claim broke. Build nulls
  by simulation, or measure something that needs none.
- Verify what the *test* covers, not just that it passes: the first converse
  script silently exercised only the base case (`j ≤ 6` makes both sides empty
  for `w ≥ 4`), and printed nothing rather than failing.
