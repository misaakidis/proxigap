# What it would take to crack Johnson unconditionally

*2026-07-26. Sources: `window_both_ends.md` §3, `milestone_calibrated.md` (Correction 19),
`degree_capacity_dichotomy.md`, `splitting_advice_circular.md`, `STATE.md`. Companion to
`WHERE_THE_GAPS_ARE.md`.*

---

## 1. The exact statement

> Prove `Λ_max(m, w) ≤ poly(n)` **unconditionally at a single `γ` below `√ρ − ρ`.**

At `ρ = 1/2`, `γ = 0.20` will do: `m = 0.7n`, `k = 0.5n`, `w = 0.2n`, `δ = 0.30` against Johnson's
`δ_J = 0.2929`. By monotonicity `Λ_max(m, w+1) ≤ Λ_max(m, w)`, **one point below Johnson gives
every point above it.** So the target is a single `γ`, not a range — and the *largest* `γ` in the
open window is the easiest one.

---

## 2. Calibration: this is not a small ask

`milestone_calibrated.md` (Correction 19) stress-tested exactly this and downgraded it from
"modest" to major:

| result | reaches | but |
|---|---|---|
| Folded RS / Parvaresh–Vardy | capacity | a **different code** — the PV relation `f_i = f^{h^i}` is adjoined structure RS lacks |
| Generic / random RS (BGM, Guo–Zhang, AGL) | capacity w.h.p. | **wrong quantifier** — not a specific evaluation set, and `μ_n` is provably in the excluded bad locus |
| **any specific RS evaluation set, unconditionally past Johnson** | — | **NOT KNOWN** |

> Beating Johnson for `μ_n` would be **the first unconditional improvement on Johnson for any
> specific Reed–Solomon evaluation set.**

And the reason is proved here: **GV = Johnson**, so distance-only arguments cap *exactly* at
`√ρ − ρ`. Beating it does not require a cleverer packing bound — packing is exhausted. It requires
**consuming the arithmetic of `μ_n`**. Same requirement as the residue, just less of it.

---

## 3. What the method must satisfy — three hard constraints

Any candidate has to clear all three, and they are unusually restrictive:

1. **Arithmetic, not metric.** `GV = Johnson` kills every distance-only argument, including any
   sharpening of Johnson itself. The evaluation set must enter.
2. **Not a bounded moment.** The moment-to-max barrier is elementary and unconditional: the loss
   `q^{(n−a+1)/r}` is exponential unless `r = Ω(n)`. This rules out second-moment,
   concentration, and energy arguments *in principle* — including the entire `Exc`/`R₃` line.
3. **Not the Delsarte LP as used.** That row is circular: `ε = poly(n)` was proved *equivalent to
   the residue* (`eps_polynomial_attack.md`), so the LP assumes the goal. And `R₃ = p^{-2}Σ|S|⁶`
   exactly makes the LP tight at the trivial majorant and lossy elsewhere.

Arithmetic, non-moment, non-circular. That is a narrow gate, and it is why the problem has stood.

---

## 4. The one structural gift: `B = 4`

`B = n/d₀` with `d₀` the least power of two exceeding `w = γn`, so `B` is a step function of `γ`:

| `γ` | `B` | status |
|---|---|---|
| `> 1/4` | **2** | **above Johnson — already proved** |
| `0.2071` (Johnson, `ρ=1/2`) | 4 | the frontier |
| **`(0.125, 0.207)`** | **4** | **the milestone strip — unconditionally open** |
| `0.0323` (the residue) | 16 | the hard end |

Three consequences, all sharp:

- **The whole milestone strip is `B = 4`.** It is a *four-fold* sumset representation question —
  the smallest non-trivial case anywhere in the open region.
- **`Λ₀ = C(B, m/d₀) = O(1)` there.** The condensate is trivial at the Johnson end, so the entire
  question is whether the **gas** is `poly(n)`. No competing term.
- **`B = 2` is not a stepping stone.** It sits entirely above Johnson, in proved territory, so the
  concrete two-set intersection `max_z |Y₀ ∩ (z − D_g Y₀)|` teaches nothing. (This kills the
  "start at `B=2`" idea for the second time, now for a different reason.)

In block coordinates the `B = 4` object is small and explicit: `splitting_advice_circular.md`
§32–40 already carried out the pullback and got `P_i(X) = Σ_{j<B} u_i^{(j)} X^j` of degree `< B`,
with `P_i(g^i) = z_i` `[VERIFIED 3/3]` — i.e. **cubics**. It is logged there as "reformulation #10,
recorded and **not pursued**". Note the honest caveat from the audit: the block-product map is a
*bijection*, so this is an exact restatement, not a reduction. Its value is that at `B = 4` the
restatement is finally small enough to attack.

---

## 5. The connection the campaign lost

`γ` in the open window is `Θ(1)`, so `w = γn = Θ(n)`. **The entire open window is the growing-`w`
regime.**

That is precisely the target the campaign originally identified. `STATE.md`:

> *"Prize (`w = Θ(s)`) = one statement, reached from additive combinatorics and AG independently:
> **(V)** `R_k ≤ poly(D_k+N_k)` on the moment curve over `μ_s` ⟺ joint independence / large
> monodromy."* — with fixed `w` recorded separately as *already a theorem*.

And its next action was concrete:

> *"**Step 2 = pin the `k=3` twist-isotypic `H^•_c` weights to `p^{5/2}`.** … if a component sits
> at `p³`, (V) fails and there is an accidental family."*

That step was never run. The frontier moved to Target-E and then to `Conj:SA` — which the
degree–capacity dichotomy now places at `γ = 2/n`, i.e. **on the other side of the axis, in the
region where the list statement is false.**

> So the honest strategic reading: **the campaign migrated from the right end of the axis to the
> wrong one**, and the machinery built at the wrong end (`R₃`, `Exc`, `h_max`, fold-descent) is
> excluded from the window by the dichotomy *and* by the moment barrier. The near-Johnson end has
> had almost no work since the monodromy thread was set down.

---

## 6. What I would actually do

**First, and it costs nothing: use it as a filter.** Correction 19's real point. Any candidate
mechanism — subfield confinement, the free-torus quotient, a Stepanov variant — should be tested at
`γ` just below `√ρ − ρ`, where `B = 4`, `Λ₀ = O(1)` and monotonicity is maximally favourable. If it
cannot beat Johnson *there*, it cannot reach `γ ≈ 0.032` where `B = 16`. That converts open-ended
investigation into a bounded check at the most favourable parameters that exist.

**Then, the two candidates that clear all three constraints in §3:**

- **Resume (V) at `k = 3`** — pin the twist-isotypic `H^•_c` weights to `p^{5/2}`. It is
  arithmetic (monodromy of an explicit sheaf), not a moment, not an LP, and it is aimed at exactly
  `w = Θ(n)`. It is also *falsifiable*: a component at `p³` kills (V) and exhibits an accidental
  family. The corpus has the setup, the base script, and a stated next step.
- **The free-torus count at `B = 4`.** At `n = 2^v`, `gcd(3,n) = 1` makes `λ ↦ λ³` a bijection, so
  no `λ ≠ 1` stabilises a non-degenerate syndrome; with inversion (weight `(1,1)`, transverse) the
  two generate a torus acting **freely** on the non-degenerate locus. Counting a free quotient is a
  degree/order count — arithmetic, non-moment — and at `B = 4` the quotient is of a degree-`<4`
  family. Untested at the Johnson end.

**What I would not spend more on:** anything that improves the exponent on `Exc` or `R₃`. By the
dichotomy those live at `γ = O(1/n)` and are disjoint from the window; by the moment barrier they
could not cross it even if sharp.

---

## 7. Status

| claim | tag |
|---|---|
| one unconditional bound at any `γ < √ρ−ρ` gives everything above it | **[THM]** monotonicity |
| no unconditional past-Johnson result is known for **any** specific RS evaluation set | **[CITED/audited]** Correction 19 |
| `GV = Johnson` ⟹ distance-only arguments cap exactly at `√ρ−ρ` | **[THM]** |
| the milestone strip is entirely `B = 4`, with `Λ₀ = O(1)` | **[THM]** step function of `γ` |
| `B = 2` lies above Johnson, so it is not a stepping stone | **[THM]** |
| the whole open window is `w = Θ(n)`, i.e. (V)'s regime | **[DERIV]** `γ = Θ(1) ⟹ w = Θ(n)` |
| the fixed-`w` line is disjoint from the window | **[THM]** degree–capacity dichotomy, verified 5/5 |
| (V) step 2 (`k=3` weights at `p^{5/2}`) was never run | **[FACT]** `STATE.md` next action, abandoned |
