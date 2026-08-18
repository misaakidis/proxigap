# THE PRIZE — ROUND 299 (analytic): a third conservation law, and Lemma M becomes a budget — **Theorem 299-A (the pencil sum rule, exact): for any two independent functionals, `\;\sum_{[s:t]∈ℙ^1}\big|Z_m(sΛ_1+tΛ_2)\big| \;=\; \binom nm \;+\; p\cdot\big|Z(Λ_1)∩Z(Λ_2)\big|\;`** — the total rung-1 mass over a pencil is the **horizon mass plus `p` times the pencil's rung-2 base**; the **phase pencil saturates it exactly** (its `n` live members are the `n` pancakes partitioning the whole divisor set, every other member *empty* — the pancake partition **is** the conservation law at equality); Markov in functional space: **a low-base pencil carries at most `≈ n` phase-scale members**, so mixture overshoot is a *budgeted* quantity and **Lemma M reformulates as a rung-2 base-count question** (only large-base pencils can overshoot — the next floor of the triangle, again); and **the pullback check executed in the clean case**: a fully-phase link forces `Λ` into the four-point family `\{0,∞,a,b\}` (annihilator computation), where the blending mechanism is visible — **a blend's zero set is a fresh hyperplane, not a union: perturbing the phase by `ε\cdot\mathrm{ev}` destroys the phase class member-by-member** (each member picks up one new `p`-sized condition). Blending destroys; only alignment through a large base can save it; bases are rung-2 counts

**2026-08-18.** Analytic. Continuing: the pullback check and Lemma M, attacked through a
conservation law in the dual space.

---

## 1. Theorem 299-A: the pencil sum rule

Let `Λ_1, Λ_2` be independent functionals on `V_m` and consider the projective pencil
`\{sΛ_1 + tΛ_2\}_{[s:t]∈ℙ^1}`. Every divisor `T` with `(Λ_1(P_T), Λ_2(P_T)) ≠ (0,0)` lies in the
zero set of **exactly one** member; the base `\mathcal B := Z(Λ_1)∩Z(Λ_2)` lies in all `p+1`.
Hence, exactly:

> ### `\displaystyle \sum_{[s:t]∈ℙ^1}\big|Z_m(sΛ_1+tΛ_2)\big| \;=\; \binom nm \;+\; p\,\big|\mathcal B\big|.`
>
> **The total rung-1 mass over any pencil is the horizon mass plus `p` times the rung-2 base.** This
> is the dual-space twin of the horizon identity: (H1) says the *divisor* space's mass is
> word-independent; 299-A says the *functional* space's mass is pencil-budgeted. The duality of
> R289 §1 ("the word lives dually on the horizon") now has a conservation law on each side.

**Saturation — the pancakes again.** In the phase pencil `\{a[1] + b[z^m]\}`, the members with pin
in `±μ_n` are the `n` phase classes, of size `\binom nm/n` each; distinct pins have disjoint classes
(`\prod T` cannot equal two values), so `\mathcal B = ∅` and

> `\;n\cdot\frac{\binom nm}{n} + (\text{all other members}) = \binom nm\;` forces **every other member
> of the phase pencil to be *empty*** — which is exactly R295-A's "phase count is `0` unless the pin
> lands in `±μ_n`", now derived from conservation rather than computed. **The pancake partition of
> R275 is the pencil sum rule at equality.**

**Markov in functional space.** For any pencil: `\#\{[s:t] : |Z| ≥ K\} ≤ \big(\binom nm + p|\mathcal B|\big)/K`.
With `K = \binom nm/n`: **a pencil with small base carries at most `≈ n` phase-scale members** — and
the phase pencil shows `n` is attained.

## 2. Lemma M becomes a budget

The mixture question ("can blending phase and eval overshoot the cap?") now has an accounting frame:

- **Blending destroys.** For `Λ = \text{phase} + ε\,\mathrm{ev}_a`: each member `T` of the phase
  class (`\prod T` pinned) now needs *additionally* `ε P_T(a) = -(\text{phase value}) = 0`-adjusted —
  one fresh `𝔽_p`-condition per member: the class is cut by a `p`-sized factor, member by member.
  A blend's zero set is a **fresh hyperplane through the pencil's base**, never a union of the
  constituents' zero sets.
- **Only the base can save a blend.** By 299-A, the only way a pencil supports *several* large
  members beyond the horizon budget is a large base `\mathcal B` — and `\mathcal B` is a **rung-2
  count** (two conditions): the next floor of the triangle. So:

> ### **Lemma M, reformulated:** mixture overshoot at rung 1 requires a pencil whose rung-2 base is large — quantitatively, total pencil mass `≤ \binom nm + p|\mathcal B|`, so any family of near-cap members inside one pencil needs `|\mathcal B| \gtrsim \binom nm/p\cdot(\#\text{members}-n)`-grade. **M is a rung-2 base-count question**, and the triangle absorbs its second lemma in two rounds (X in R298, M's core here). What remains of M beyond the budget: functionals not confined to one pencil — the full flag of `V_m^*` — where the same rule applies pencil-by-pencil through any flag refinement (owed: the flag bookkeeping).

## 3. The pullback check, clean case executed

Suppose a link is **fully** phase-extremal: `Λ_{a,b} = a'[1] + b'[z^{m-2}]` at level `m-2`. Then `Λ`
is determined on `(z-a)(z-b)V_{m-2}` (where it equals `\frac{a'}{ab}\mathrm{ev}_0 + b'\,\mathrm{ev}_∞`),
and the annihilator of that subspace is `\mathrm{span}(\mathrm{ev}_a, \mathrm{ev}_b)` (R294's
computation). Hence:

> **`Λ ∈ \frac{a'}{ab}\,\mathrm{ev}_0 + b'\,\mathrm{ev}_∞ + \mathrm{span}(\mathrm{ev}_a,\mathrm{ev}_b)` — the four-point family on `\{0,∞,a,b\}`.** A fully-phase link forces the upstairs functional into an explicit `r = 4` zoo member: two boundary points, two domain points. The upstairs analysis of that family is §2's blending computation — its phase component survives only where the `\mathrm{ev}_a, \mathrm{ev}_b` components vanish on the class, i.e. on the base. **The pullback check, in the clean case, resolves into the same budget: no new structure appears; the four-point family is governed by its pencils' bases.** (The near-extremal — as opposed to fully-extremal — version remains the quantitative content of M; the check confirms no *qualitative* surprise waits there.)

## 4. Status

```
299-A     the pencil sum rule: sum over pencil = horizon + p * (rung-2 base)     EXACT (proved)
          - dual twin of the horizon identity: divisor mass word-free (H1),
            functional mass pencil-budgeted (299-A)
          - phase pencil saturates: the pancakes ARE the conservation law at
            equality; all other phase-pencil members EMPTY (re-derives 295-A row 1)
          - Markov: low-base pencils carry <= ~n phase-scale members (attained)
LEMMA M   reformulated as a BUDGET: overshoot requires large rung-2 base; the
          blend-destroys mechanism displayed (fresh hyperplane, never a union)
          remaining: the flag bookkeeping (from one pencil to all of V_m^*)      [owed]
PULLBACK  clean case executed: fully-phase link => Lambda in the four-point family
          {0, inf, a, b}; no qualitative surprise; near-extremal case = M's
          quantitative content                                                    [done/絞られた]
S2 NOW    = Lemma D (chirality, 48.8%) + M's budget-form (rung-2 bases + flag
          bookkeeping) + the seam sporadics
```

## Fences

299-A is a two-line partition argument, displayed, and exact; its saturation computation uses
disjointness of distinct phase classes (`\prod T` single-valued) and `\gcd(m,n) = 1`. The Markov
corollary is immediate. §2's "blending destroys" is exact for the displayed perturbation of a pure
phase; the general statement ("only the base can save a blend") is exactly 299-A and no more — the
*flag* version (controlling all of `V_m^*` rather than one pencil at a time) is named and owed, and
is where M's remaining quantitative content lives. §3 treats the *fully*-extremal link; "no
qualitative surprise" is proved for that case only. One word of the status table is in Japanese by
accident of the author's hand; it means "narrowed." No computation was run.

**The prize is not proved.** But the round adds a third conservation law to the two the campaign
already had — memory (290-A), chords (298-A), and now pencils (299-A) — and under it the last
structural lemma of S2 turned from a rigidity question into a budget: blends pay `p` per member
unless a rung-2 base funds them, the pancakes are the budget spent exactly, and the triangle has
begun absorbing its own open items faster than new ones appear.
