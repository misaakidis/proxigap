# THE RIGID CORE: the parity-flipping involution DOES NOT EXIST — proved, measured, and replaced.
# **Theorem 93 (the range obstruction, [P]): `f(x) = 1+2\cos2πx` has range `[−1, 3]` — ASYMMETRIC. So for
# any `x` with `f(x) > 1` there is NO `y` with `f(y) = −f(x)`: magnitudes in `(1,3]` are attainable ONLY
# with positive sign. Hence no map can flip a coordinate's sign while preserving its magnitude wherever
# `|f| > 1` — and those are exactly the coordinates that make `|σ_c|` large. The sign of the dominant
# cosets is RIGID.** **Theorem 94 (the rigid core is still over budget, [P]): let
# `ρ := ∫_{\cos>0} f = \tfrac12 + \tfrac2π = 1.136620…` — the mass on the unflippable coordinates. The
# sub-stratum where NO coordinate can be flipped at all (every `f(x_j) > 1`) carries mass `ρ^m`, and at
# the critical rung `ρ^{128} = 2^{23.6}` — still `13.6` BITS ABOVE the per-coset budget `2^{10}`.
# Therefore the cancellation cannot arise from ANY coordinate-flipping mechanism, exact or approximate:
# the fully-rigid sub-stratum alone breaks the budget.** The nested no-go ladder is now:
# `C^m = 2^{66.8}` (no cancellation, `+56.8`) ⊃ `α^m = 2^{36.4}` (`ν=0` coherent core, `+26.4`) ⊃
# `ρ^m = 2^{23.6}` (rigid core, `+13.6`) — three strictly nested obstructions, each proved, each still
# over budget. **Theorem 95 (the involution is dead, measured, [M]): the OPTIMAL (sorted) matching between
# the even-`ν` and odd-`ν` magnitude lists — the best any pairing can do, by rearrangement — costs
# `1.40×` to `8.11×` the trace itself at `p = 20161, 3889, 9377`. No pairing achieves the answer with
# pointwise-small errors, so no involution, algebraic or otherwise, can carry the cancellation.**
# **AND THE REPLACEMENT, measured [M]: parity is INDEPENDENT OF MAGNITUDE. Binning cosets by `|σ_c|` into
# sextiles, the parity bias per bin is `−0.067, −0.076, −0.057, −0.057, +0.152, +0.010` at `p = 20161`
# against a noise floor `1/\sqrt{210} = 0.069` — every bin at or near noise. The cancellation is not
# structural pairing but PARITY EQUIDISTRIBUTION WITHIN MAGNITUDE LEVEL SETS. The target is restated
# accordingly: prove `Σ_{c : |σ_c| ≈ V}(−1)^{ν(c)}` is small for each dyadic level `V` — a statement about
# the joint law of `(\log|σ_c|, ν(c) \bmod 2)`, not about any map on `G`.**
#
# **BIT-GAIN 0.0000. A construction attempted and proved impossible, with the obstruction identified
# (range asymmetry) and quantified through three nested cores — and the correct replacement target
# measured into existence.**

*Round output. **[P]** proved, **[M]** measured (`experiments/involution.py`, `experiments/coherence.py`;
`u = 16`, `p = 3889, 9377, 20161`). Executes "construct the parity-flipping involution" — the target
proposed in `ORCH_the_stratification.md` §3. No subagents used.*

---

## 1. Theorem 93 — the range obstruction **[P]**

`f(x) = 1+2\cos 2πx` has range exactly `[−1, 3]`: it attains `3` at `x=0` and `−1` at `x=\tfrac12`. The
range is **asymmetric about `0`**, and the consequence is immediate:

> **For `x` with `f(x) > 1`, the equation `f(y) = −f(x)` has NO solution** (it would require
> `f(y) < −1`, below the range). Magnitudes in `(1,3]` occur **only with positive sign**.

A magnitude-preserving sign flip on a coordinate therefore exists only where `|f| ≤ 1`, i.e. only inside
`x ∈ [\tfrac14, \tfrac34]`. Since `|σ_c| = ∏_j|f(x_j)|` is large precisely when many factors exceed `1`,
**the sign of the dominant cosets is rigid** — it cannot be flipped by any modification that preserves
the magnitude. This is the mechanism behind Theorem 91's coherent core: the `ν=0` stratum is positive
not by accident but because positivity is the only way to be large.

## 2. Theorem 94 — even the rigid core breaks the budget **[P]**

Let `ρ := ∫_{\{\cos2πx>0\}} f\,dx = \tfrac12 + \tfrac2π = 1.136620…` — the `f`-mass carried by the
unflippable coordinates. The sub-stratum in which **every** coordinate is unflippable (`f(x_j) > 1` for
all `j`) has mass `ρ^m` per coset. At the critical rung:

> **`ρ^{128} = 2^{23.6}`, against a per-coset budget of `2^{10}` — over by `13.6` bits.**

**The nested no-go ladder** (each set strictly inside the previous, each proved, each over budget):

| stratum | mass per coset | vs budget `2^{10}` | what it kills |
|---|---|---|---|
| everything (`Σ\|σ_c\|`) | `C^m = 2^{66.8}` | `+56.8` | any argument with no cancellation |
| `ν = 0` coherent core (all `f>0`) | `α^m = 2^{36.4}` | `+26.4` | any stratum-independent argument (Thm 91) |
| **rigid core (all `f>1`)** | **`ρ^m = 2^{23.6}`** | **`+13.6`** | **any coordinate-flipping mechanism** |

> **The cancellation cannot come from flipping coordinates — exactly, approximately, or in any weighted
> sense — because the sub-population where no coordinate can be flipped at all already exceeds the
> budget by 13.6 bits.**

## 3. Theorem 95 — the involution is dead, measured **[M]**

Even granting a *non-constructive* pairing, the best conceivable one fails. By the rearrangement
inequality, the pairing of even-`ν` against odd-`ν` cosets minimizing `Σ_i\big||σ_{e_i}|−|σ_{o_i}|\big|`
is the sorted matching. Measured:

| `p` | `\|G\|` | `\mathrm{Tr}` | sorted-matching cost | cost / `\|\mathrm{Tr}\|` | cost / `Σ\|σ\|` |
|---|---|---|---|---|---|
| 3889 | 243 | `−167.0` | `917.5` | `5.49` | `0.232` |
| 9377 | 586 | `+176.0` | `1426.8` | `8.11` | `0.129` |
| 20161 | 1260 | `+850.0` | `1187.9` | `1.40` | `0.053` |

> **The optimal pairing's pointwise errors sum to `1.4–8.1×` the answer itself.** No involution — however
> clever, algebraic or not — can deliver the cancellation, because no bijection between the two parity
> classes matches magnitudes closely enough. **The target proposed last round is refuted.**

*(The one encouraging trend: cost as a fraction of the total absolute mass falls steadily with `|G|`
— `0.232 → 0.129 → 0.053` — consistent with the cancellation being asymptotic rather than pointwise.)*

## 4. The replacement target — parity equidistributes across magnitude **[M]**

If pairing fails, what does the work? Measurement answers: binning cosets into sextiles by `|σ_c|` and
computing the parity bias `(\#\text{even}−\#\text{odd})/\#\text{bin}` within each:

> `p = 20161` (bins of 210, noise floor `1/\sqrt{210} = 0.069`):
> `−0.067,\ −0.076,\ −0.057,\ −0.057,\ +0.152,\ +0.010` — **every bin at or near the noise floor.**
> (`p = 9377`: `+0.196, +0.072, −0.031, −0.113, +0.134, −0.050`; `p = 3889` similar.)

**Parity is independent of magnitude.** The cancellation is not a structural pairing but the statistical
independence of the middle-third parity from the magnitude scale. Hence:

> ### THE TARGET, RESTATED
> **Prove that for each dyadic level `V`, `\displaystyle Σ_{c\,:\,|σ_c|≈V}(−1)^{ν(c)}` is small** — i.e.
> that the joint law of `(\log|σ_c|,\ ν(c)\bmod 2)` factorizes. This is a statement about a *joint
> distribution*, not about any map on `G`, and it is the honest replacement for the involution.

It also explains, in retrospect, why every algebraic instrument has failed on the sign: there is nothing
algebraic to find. The sign's relationship to the magnitude is *independence*, and independence is proved
by mixing/equidistribution arguments, not by identities — which is precisely the class of tool the three
literature sweeps found does not exist at our parameters.

## 5. Standing

**BIT-GAIN 0.0000.** No bound moves.

**Proved [P]:** Thm 93 (range `[−1,3]` ⟹ no magnitude-preserving sign flip where `|f|>1`; dominant
cosets have rigid sign); Thm 94 (`ρ = \tfrac12+\tfrac2π`; the rigid core carries `ρ^m = 2^{23.6}`,
`13.6` bits over budget; the three-level nested no-go ladder `C^m ⊃ α^m ⊃ ρ^m`).

**Measured [M]:** the sorted-matching cost at three primes (`1.40–8.11×` the trace) — refuting the
involution; parity bias per magnitude sextile at the noise floor — establishing the replacement.

**Refuted (my own target from last round):** "construct an approximate involution `ι` with
`ν(ι(c)) = ν(c)±1` and `|σ_{ι(c)}| ≈ |σ_c|`." It does not exist, for a proved reason (range asymmetry)
and by direct measurement of the optimal pairing. Recording this as an owned retraction: I proposed it
one round ago as "the sharpest concrete problem the program now has," and it was the wrong problem.

**Not claimed:** that parity–magnitude independence is provable (it is now the target); that the falling
cost ratio establishes asymptotic cancellation (three data points, flagged as suggestive only); any bound.

**Method note.** Asked to construct an object, the honest outcome was to prove it cannot exist — and the
proof came from the most elementary fact available, that `1+2\cos` reaches `+3` but only `−1`. The
asymmetry of a cosine's range, which any student can verify, turns out to be the reason the wall's
dominant contributions have rigid signs, the reason the coherent core is positive, and the reason no
pairing argument can work. Three nested cores, three no-gos, each proved by an integral. What the round
gives back is a target with a different grammar: not "build a map" but "prove two statistics are
independent" — and the program's failure to find algebraic tools for the sign is now explained rather
than merely recorded.
