# THE PRIZE, RIGOROUSLY — ROUND 41: the attack half, closed at the prize's own parameters
**2026-08-15.** Asked to prove the prize. **I cannot.** What follows is the sharpest honest
statement: one of the two required halves is closed here with exact arithmetic at the deployed
parameters, and the other is gated on a published open problem that this programme has not solved.

> **The prize demands two things** ([ABF26] §1.1, via `LANDING.md`): specify `δ*_𝒞`, **and** prove
> that `ε_mca(𝒞,δ) > ε*` for every `δ > δ*_𝒞`. *"An upper bound alone, or an attack alone, does not
> resolve the challenge."*
>
> | half | statement | status |
> |---|---|---|
> | **attack** | `ε_mca(δ) > 2^{−128}` for every `δ > δ*` | **closed below, at all four rates** |
> | **safety** | `ε_mca(δ*) ≤ 2^{−128}` | **open**, and gated on smooth-domain list bounds |
>
> What the attack half establishes is that **`δ* = t*/n` is an upper bound on the true answer**:
> `δ*_true ≤ δ*`. Equality needs the safety half. **The prize is not proved.**

---

## 1. The attack half, evaluated exactly

`ε_mca = B/|𝔽|` with `B` the number of bad slopes, so with `log₂|𝔽| = 255` and `ε* = 2^{−128}` the
requirement is `log₂B > 127`. Two published lower bounds supply it, both quoted from `LANDING.md`:

1. **Lemma 4.20** (`[DG25]` Thm 2.5) with **Fact 4.5**: `ε_mca ≥ ε_ca ≥ (1−1/q)·Pr_{u←𝔽ⁿ}[Δ(u,𝒞) ≤ δ]`,
   and the first moment gives `Pr ≈ C(n,t)·q^{−σ}`, hence **`B ≥ C(n,t)·q^{1−σ}`** — the season's
   entropy floor, which is this lemma.
2. **Corollary C.7** (`[KKH26]`, via `[ABF26]` App. C): the quotient family, **`B ≥ C(n/m, k/m+1)`**
   at surplus exactly `m` — Round 16's construction, verified exactly at four small cells before
   being trusted at scale.

At `n = 2^20`, `t* ` the season's corrected thresholds:

| rate | `k` | `t*` | `σ*` | `log₂B(t*)` | `log₂B(t*+1)` | binding mechanism | `> 127`? |
|---|---|---|---|---|---|---|---|
| 1/2 | 524288 | 520175 | 4113 | −40.9 | **214.1** | entropy | **yes** |
| 1/4 | 262144 | 782335 | 4097 | −187371.1 | **205.1** | quotient `m = 4096` | **yes** |
| 1/8 | 131072 | 913407 | 4097 | −463124.0 | **138.2** | quotient `m = 4096` | **yes** |
| 1/16 | 65536 | 980991 | 2049 | −160618.6 | **172.8** | quotient `m = 2048` | **yes** |

**Monotonicity closes the "for every `δ > δ*`" quantifier.** For a fixed pair, a larger radius
weakens the requirement `|S| ≥ (1−δ)n`, so every `γ` bad at radius `t` is bad at every radius `≥ t`;
hence `B(t)` is nondecreasing and `B(t*+1) > 2^{127}` gives `ε_mca(δ) > ε*` for all `δ > δ*`.

> **Correction recorded.** The first evaluation of this checked monotonicity on the *model* and found
> it violated — `log₂B` at rate 1/16 read `173` at `t*+1` and `−158610` at `t*+8`. That is an artifact
> of how the model is written: each construction fires at one exact `t` (the quotient family needs
> `n − rm = t`), so the model is a family of point evaluations, not a function of `t`. The correct
> object is the **running maximum** `max_{t' ≤ t} B_model(t')`, which is monotone by construction and
> is what the argument above uses. The conclusion is unchanged; the check as first written was wrong.

Note also why the threshold is sharp to a single coordinate: one step in `t` changes `σ` by one and
multiplies the entropy term by `q = 2^{255}`, while `C(n,t)` moves by a factor `≈ 2`. The crossing is
therefore between consecutive integers, which is why `t*` is stated exactly rather than
approximately.

## 2. The safety half, and why it is not reachable from here

The remaining statement is `ε_mca(𝒞, δ*) ≤ 2^{−128}`: an **upper** bound on `B` at the threshold.
Three facts, all from `LANDING.md`, fix its status.

- **No safety theorem exists beyond Johnson.** §11: below Johnson, `ε_mca ≤ O_ρ(n/(η⁵|𝔽|))`
  (`[Hab25]`, `[BCHKS25]` Thm 4.6); beyond it, nothing. The prize's `δ*` is far beyond — Johnson sits
  at `1−√ρ = 0.2929` at rate 1/2 against `δ* = 0.4961`.
- **It is gated on a list bound.** §9 Theorem 5.2 (`[BCHKS25]` Thm 1.9), with that paper's own gloss:
  *"improved bounds on the list-decoding radius of Reed–Solomon codes is a prerequisite for any new
  proximity gaps results beyond the Johnson radius."* No such bound is known for smooth domains.
- **The conjectured answer is the Elias radius.** `[CS25]`'s Conjecture 3 — *"the conjecture the prize
  lives under"* — puts MCA up to `H_q(δ) < 1−1/n−ρ−η`. R36 §3 checked the season's `t*/n = 0.49608`
  against `LANDING` §4's Elias radius `0.4961` at rate 1/2: **equal to four decimals**, and below it
  at the other three rates by the quotient family. So the candidate `δ*` is exactly where the
  literature expects the answer to be. That is agreement, not proof.

**Why this programme cannot supply the missing bound.** Rounds 31–40 built the machinery for
*useful families* — which R36 §2 identified with `[KKH26]`'s Def C.3, so it is exactly list-decoding
lower-bound machinery. An upper bound on `|Λ|` would need the converse: that every large list arises
from such a family. It does not. The general combinatorial core is a packing statement — the
agreement sets `A_i` are `(n−t)`-subsets pairwise meeting in `≤ k−1` points, since a nonzero
difference of codewords has at most `k−1` zeros — and that packing bound is exactly the Johnson bound
and is vacuous beyond it. Nothing measured in Rounds 15–40 tightens it.

## 3. What the season did establish about the safety half

Not a proof, but the obstruction is now quantified rather than described:

| statement | round | number |
|---|---|---|
| first-moment deficit at the best rate | R31 §8b | **1.08×** (rate 1/8), `88012` bits |
| the first moment is exact to `O(χ²)` | R37 §4 | correction `87–2400×` too small to close it |
| archimedean route, shortfall | R31 §7c, R33 §1.2 | `7.03×`, and **irreducible** — AM–GM saturated at `S = 1.028` |
| symmetry / packing gains | R32 §3, R33 §1.1 | `40` and `8` bits against a `Θ(n)` deficit |
| line decoding, the community's named route | R36 §4 | witnesses maximally non-affine, `d_min = B−1`, 6/6 |
| the sporadic sector | R40 §2 | exhausted — three strata, two explained by theorems, one white noise |

The consistent reading across all six: **the deficit is real, the count that measures it is accurate,
and no structure hides in the configurations.** A safety proof must therefore come from the code's
algebra — a list bound — and not from the combinatorics of the witnesses.

## 4. Fences

§1 is an evaluation, not a new theorem: it instantiates two published lower bounds at
`n = 2^20, log₂|𝔽| = 255` with exact integer arithmetic (log-gamma for the binomials). Its rigour is
inherited — `[DG25]` Lemma 4.20 is cited, and the step from it to `C(n,t)q^{1−σ}` uses a
**first-moment estimate of `Pr[Δ(u,𝒞) ≤ δ]`**; a fully rigorous lower bound needs the Bonferroni
second term, which is standard at these parameters but is **not carried out here**. `[KKH26]`
Cor C.7 is quoted, and Round 16's verification of it was at `n ≤ 24`, not at scale. The `t*` values
are Round 16's and are re-used, not re-derived. The monotonicity argument in §1 is proved in the
text. §2 quotes `LANDING.md`; the claim that this programme's machinery cannot supply the missing
bound is an argument, not a theorem — it says the packing core is Johnson and that nothing measured
tightens it, which is a statement about what was tried, not about what is possible.
**The prize is not proved.**
