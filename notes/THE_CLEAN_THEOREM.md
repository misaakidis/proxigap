# The cleanest theorem the paper can prove

*2026-07-26. A step-back judgement after the four-link chain audit, the interval/ladder runs, the
`N_8` rung and the `max_j T_j` run. No new mathematics here — this is a decision about what to
lead with, given what actually survives.*

---

## The decision, in one line

> **Do not lead with a proof of Conj:SA. Lead with the one place past Johnson where the list size
> is *computed exactly*, and flank it with the theorem that says why nothing cheaper reaches
> further.**

Everything else in the paper is scaffolding for that pairing.

---

> ## `[REVISED 2026-07-26 — I under-weighted the measurements. §H is the better conjecture-side story.]`
>
> The above stands for the **theorem** side: §A is still the strongest thing actually proved.
> But the original version of this note treated Conj:SA as something only to be *stated* honestly,
> and that was wrong. The tail-mass split (`626237b`, derivations lane) plus Theorem D turn
> Conj:SA into a **single tail statement** with most of its content free and unconditional, and
> they close the `3 ∣ n` case up to one measured input. That is a better §E than the one I wrote,
> and it is the part a referee will find interesting. See **§H**.

---

## §A The centrepiece — an *equality*, not a bound

Every other past-Johnson result in the literature and in this corpus is an inequality. This one is
an identity, and that is the whole reason to lead with it.

**Theorem (frozen strip).** Let `n = 2^v`, `n ∣ p−1`, `d₀` the least power of two exceeding `w`.
If `log₂ p > (1 + log₂ K)/(2γ)` then

```text
        Λ_max(m, w)  =  Λ₀  =  C(n/d₀, m/d₀)          when d₀ ∣ m,
        Λ_max(m, w)  ≤  Λ₀                            in general.
```

Two ingredients, and both are solid in a way little else here is:

1. **The char-0 classification is machine-checked and general.** `Proxigap/CharZeroGeneral.lean`,
   `theorem main`, standard axioms, **no `sorry`**, proved for arbitrary integer `d` (not only
   `{−1,0,1}`) and general `(m,w)`: in characteristic zero the collisions of `E_w` on `μ_n` are
   *exactly* the complete `μ_{d₀}`-coset exchanges. This is a **complete classification**, not a
   bound — that is what makes the equality possible.
2. **T1 norm rigidity lifts it mod `p`.** Each decimation contributes a full `log p` of rigidity,
   so above the threshold the mod-`p` collision set cannot exceed the char-0 one.

**Why this is the elegant statement.** The object `Λ₀ = C(n/d₀, m/d₀)` is a binomial coefficient
you evaluate. Past the Johnson radius, where the literature offers packing bounds, this says: here
is the list, and here is its exact size. A **third radius** between Johnson (proved) and capacity
(disproved at the boundary), with an explicit boundary.

**Honesty that must ship with it** (from the audit, all of it):

- The equality is literal only when `d₀ ∣ m`. At the deployed prize parameters
  (`d₀ = 2^42`, `m ≈ 2^41.67`) it is `≤ C(4,2) = 6`. Downstream only needs `≤`, so nothing breaks —
  but write `≤` there.
- `RigidityThreshold` is `∀ r`, i.e. **maxed, not summed** over rungs. In a paper whose open item
  is "one factor `log n`", write *"no rung takes a discount"*, never "each rung contributes".
- `Proxigap/NormPerRung.lean` has **eight** `proof_wanted`, not one — including
  `rigidity_listSize_le`, the statement this consumes. The `0 sorry` headline is true and is doing
  work it has not earned. Say "paper-rigorous, Lean statement pending".

---

## §B The flank — why nothing cheaper reaches further `[THM, two lines, unconditional]`

This is what turns §A from a lucky special case into a paper.

**Theorem (moment-to-max impossibility).** `max_{f₂ ∈ F} X ≤ (|F|·𝔼[X^r])^{1/r}`. With
`|F| = Θ(q^{n−k})` and `μ = A(a) = q^{−Θ(n)}`, the loss factor `q^{(n−a+1)/r}` is **exponential for
any bounded `r`**. Polynomial control requires `r = Ω(n)` moments — the full worst case.

*Elementary, unconditional* (`STATUS_high_degree_line_sector.md:39`). It rules out the entire
second-moment / concentration family **in principle**, even granting exact Poisson concentration.

**The consequence the paper should state plainly, because it is the most interesting thing here:**

> Conj:SA is a fixed (second) moment. **It sits inside the class this theorem excludes.** So
> proving Conj:SA would not deliver `Λ_max`, and the corpus banked exactly this at
> `GAP_LEDGER.md:79-84` — *"`Exc` is an `ℓ²` functional; `Λ_max` is `ℓ^∞` … proving Conj:SA does
> not deliver `Λ_max`. Separate them."*

So the architecture is not "we proved some things and conjectured the rest". It is:

**here is exactly where the problem is computable, and here is a theorem saying why the standard
toolkit stops precisely there.** That is a much stronger and much more honest paper, and it costs
nothing to state — both halves are already proved.

---

## §C The lever — one proved crossing, one deployed dividend

**T3.** The corpus's missing `log n` factor equals `f = ord_n(p)`, and the melting boundary scales
`∝ 1/(fγ)`. Verified exactly over `F_81` — **271,960 evaluations, 0 violations** — with
`v₃(R′) = |Ū|` exact on all 27,200 `f=4` pairs, slack 0.

This is the single place where congruence data provably crosses into soundness, and it pays once:
the M31-circle `f = 2` carve-out gives a 62-bit effective budget on a 31-bit base. Scope it as the
source does — a **list-size** budget, not a soundness radius; conversion gated, negative for the
FRI-native fold shortcut.

---

## §D The one new lemma from this session that belongs in the paper

Three lines, exact, and it repairs a framing error two sessions were built on.

**Theorem D.** For odd `p ≠ 3`, a 3-multiset of `μ_n` has `e₁ = p₂ = 0` ⟺ `e₁ = e₂ = 0` ⟺ it is
`{t, tω, tω²}` with `ω` of order 3. Hence `z = (0,0)` is attained **iff `3 ∣ n`**, its fibre is
exactly the `n/3` cube-root triples, and

```text
        Exc(0,0)  =  G² − Σo²  =  4n² − 12n        exactly.
```

*Proof.* `e₂ = (e₁²−p₂)/2`; then `a,b,c` are the roots of `x³ − e₃`, which lie in `μ_n` iff
`ω ∈ μ_n` iff `3 ∣ n`. The map `t ↦ {t,tω,tω²}` is 3-to-1. ∎

**Corollary (the `ℓ^∞`/`ℓ¹` separation, with a witness).** At `3 ∣ n`, `h_max = n/3` is
**unbounded** while `Exc` is unchanged up to `O(n²)`. Anyone tracking `h_max ≤ K` reads `n = 192,
h_max = 64` as Conj:SA failing; it does not fail — the window sum is `3.59`, of which `2.93` is
this one closed-form class.

That corollary is why the paper should state Conj:SA on `Exc° = Exc − Exc(0,0)`: the constant then
becomes uniform in the odd part of `n` (measured: one band `[0.18, 0.67]` across `q ∈ {1,3,5,7}`,
against two bands a factor 15 apart), and the `3 ∣ n` carve-out disappears from every downstream
statement, replaced by one explicit term.

---

## §E The conjecture, stated so a referee cannot object

**Conj:SA°.** There is an absolute `C`, independent of `n` and of its odd part, with
`Exc°(p) ≤ C·n³` for `p ≡ 1 (mod n)`, `n² < p < 4n²`.

Three things to say alongside it, all of which strengthen rather than weaken the paper:

1. **It is not claimed to imply C1** — §B forbids it. State the three residuals in order: the
   identification `|Γ| ≡ N_{4j}(z)` (asserted, not proved), `m`-uniformity (no transport theorem
   in `m` exists), and the `ℓ²→ℓ^∞` step (excluded for this method class by §B).
2. **The evidence is the interval contrast, and it is a mechanism rather than a heuristic.** `R₃` is
   the critical Vinogradov system `J_{3,2}`; over `[1,N]` it is `≍ N³ log N` with constant `18/π²`
   (classical — and now computed here to 2%, slope `1.794` against `1.8238`). The log is the second
   moment of a divisor sum via the Eisenstein form `x₁²+x₁x₂+x₂²`. **Conj:SA is the claim that
   `μ_{2^v}` has no divisor structure to produce it.** That is falsifiable and it is the one
   statement in the corpus that says *why* the conjecture should be true.
3. **Quote the window sum, not the max.** `0.176, 0.668, 0.659, 0.281, 0.220` — bounded,
   non-monotone, five octaves, and the only stable statistic. `GAP_LEDGER.md:262` shows the max
   cannot separate `n^{5/2}` from `n³`; the recommendation to switch is logged as *unactioned*.

---

## §F What to cut

| cut | why |
|---|---|
| the entropy fence as an **impossibility** | false as written under both readings of `H(Z)`; contradicted by the corpus's own `Λ_max ≤ 2^{n−d₀}`. Restate as a *precision* no-free-lunch `[DERIV]` |
| *"no field size can reach it"* | wrong as written — Jo quantifies over every affine line. Say "no increase in `p` makes T1's frozen-strip argument apply to it" |
| "host dependence **factors into** three strata" | it is a taxonomy of lenses; residue is defined as the complement. Keep the table, drop "factors" and "provably blind" |
| "eight exactly-equivalent forms" | at most five exact, collapsing to three; form 8 is disproved |
| "eight routes converge at `O(n⁴)`" | two go below (`n^{11/3}`, `n^{18/5}`); the gap is `n^{3/5}` |
| **T2** | traced downstream: it feeds nothing. Listing it as flagship inflates the apparent width |
| the tautological half of the deployment inversion | `γ*` *is* the T1 threshold solved for `γ`; the content is the second constraint and the fit under `2^256` |

Cutting these costs no theorem. Every one is prose.

---

## §G Why this is the *elegant* answer and not just the safe one

The temptation is to lead with the deployment inversion, because it has a number attached
(`104 → 74` queries). But half of it is a definition unfolded, "deployed" equivocates between a
constructed witness field and Goldilocks/BabyBear, and the real margin at `n = 2^24` is **0.6
bits**.

The pairing in §A–§B has none of those problems and a better shape:

- an **exact computation** where the literature has only bounds, resting on a **machine-checked
  complete classification**;
- a **two-line unconditional theorem** explaining why that is the last computable point;
- and the observation that the field's natural next move — bound the second moment — is *provably*
  not enough, which is why the conjecture is a conjecture.

A referee can check §A in Lean and §B on the back of an envelope. That is what elegance buys.

---

## §H The conjecture side, done properly — the tail split

*Added after checking `626237b` against the `n = 192` data. This supersedes §E's framing.*

### H.1 The reduction `[THM, three lines, elementary]`

For any `H ≥ 1`, splitting the fibre sum at `h = H`:

```text
    Σ_z C(h(z), 2)   ≤   ((H−1)/2)·M   +   ((h_max−1)/2)·T_H ,      T_H := Σ_{h(z) > H} h(z).
```

*Proof.* On `h ≤ H`, `C(h,2) = h(h−1)/2 ≤ h(H−1)/2` and `Σ_z h = M`. On `h > H`,
`C(h,2) ≤ h(h_max−1)/2`. ∎

At `H = 2`:

> **`Σ_z C(h,2) ≤ M/2 + (h_max−1)·T_2 / 2`, hence `Conj:SA ⟸ (h_max−1)·T_2 = O(n³)`.**

Three things make this the right reduction, and I think it is the single best structural result in
the corpus:

1. **Most of the target is free.** `M/2 = C(n+2,3)/2 ≈ n³/12` is unconditional. Measured at
   `n = 192` it is `0.0846·n³` — i.e. the bulk of Conj:SA costs nothing, and only the tail is at
   issue.
2. **`h_max` enters *only* multiplied by `T_2`.** A large fibre is harmless if it is rare. This is
   the structural explanation of why `h_max` was the wrong target — better than the empirical
   demonstration, because it says *why*.
3. **It is lossless.** Putting `T_2 ≤ M` back recovers `n^{11/3}` exactly, so nothing was given
   away; and any `T_2 = O(n^{3−ε})` improves the record exponent to `n^{11/3−ε}`.

### H.2 Theorem D is exactly the witness this needs

At `3 ∣ n`, `h_max = n/3` — unbounded — yet Theorem D identifies that fibre completely, and it *is*
the tail: `T_2 = n/3` too, so the product is `n²/9 = O(n²) ≪ n³`. The `ℓ^∞` blow-up and the tail
mass are the same object, and cancel against the target.

So the two results compose into a closure of the `3 ∣ n` case up to one measured input.

### H.3 What I checked, and the one correction

`626237b` states *"`T_2 = n/3` **EXACTLY** at every `3 ∣ n`"*. Verified at `n = 12, 24, 48, 96`
over full windows: **exact, tail entirely at `(0,0)`**. At `n = 192` it **fails**:

| `n` | primes | `sup_p T_2` | `n/3` | tail off `(0,0)` | primes with off-`(0,0)` tail |
|---|---|---|---|---|---|
| 12, 24, 48, 96 | full | `n/3` | `n/3` | **0** | 0 |
| **192** | 143 | **2752** | 64 | **2688** | **2 / 143** |

The scan stopped at `n = 96`. (Same shape as the earlier `n = 112, h_max = 3` miss — a claim true
at every scale tested, breaking at the next.)

**But the conclusion survives, and is stronger than claimed.** At the worst prime (`p = 37633`,
which sits at `p/n² = 1.02`, i.e. right at the window floor where collisions are densest):

```text
      (h_max − 1)·T_2 / 2  =  0.0122 n³        the tail term
                  M / 2    =  0.0846 n³        the free term
                    total  ≤  0.0969 n³
```

**The free term dominates by 7×.** So the bound never needed `T_2 = n/3` exactly — it needs only
`T_2 = O(n²)`, and measured `sup_p T_2 = 2752 = 0.075 n²`. State it that way and the result is
both true and more robust:

> **At `3 ∣ n`, `Σ_z C(h,2) ≤ 0.10 n³` across the full window at `n ≤ 192`**, with `h_max = n/3`
> classified exactly by Theorem D and the tail term seven times below the free term even at the
> densest prime.

### H.4 What this makes the paper's conjecture section

Replace §E's "state it honestly and give the interval as evidence" with:

1. **The tail split** `[THM]` — `Conj:SA ⟸ (h_max−1)T_2 = O(n³)`, with `M/2 ≈ n³/12` free.
2. **Theorem D** `[THM]` — the only structurally forced large fibre, classified, with
   `Exc(0,0) = 4n²−12n`.
3. **Composed**: at `3 ∣ n` the large `h_max` is provably harmless because it *is* the tail.
4. **What remains**: bound `T_2` at `n = 2^v`, where it is measured `0` (equivalently
   `h_max ≤ 2`, unproven and unrefuted across 494 primes / five octaves).
5. **Why to believe it**: the interval contrast — `J_{3,2}(N) ≍ N³ log N` via the Eisenstein form,
   and Conj:SA is the claim that `μ_{2^v}` has no divisor structure to produce that log.

That is a conjecture section with two theorems in it, an exactly-classified special case, and a
mechanism. It is considerably better than what I proposed in §E, and the improvement is entirely
from measurement I had already run and failed to connect.
