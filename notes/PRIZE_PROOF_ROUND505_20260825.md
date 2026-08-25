# PRIZE ROUND 505 — brainstorm: the quantization-free chain — gaps, alignment, flows, and an honest alternative reading of the rung-4 data

**2026-08-25. Analytical brainstorm.** Target: a chain that is elegant, parametric, and relies on
neither the quantization theorem nor the (R) residue list. Three candidate mechanisms, one exact
threshold explanation, and — the sharpest deliverable — an **alternative reading of R504's data**
that the elegant chain must survive, with the discriminating computations named.

---

## 0. What the data demands of the mechanism

R504 measured *set equality*, not smallness: `Bad(4, 32) = ±\text{embed}\,Bad(2,16)` value for
value. Equalities are not what estimates produce — **an exact equality wants a factorization or a
flow, not a bound**. So the quantization framing (bound the escape) was the wrong *shape* even if
its mechanism (flatness) is right. The elegant chain should exhibit the map.

## 1. Candidate A — the gap-alignment principle (the lead)

The rung-`a` conditions say the locator has a **coefficient gap** of length `a−1`:
`V_T = X^g·Q(X) + R(X)` with `a−1` vanishing coefficients between the parts, and the certificate
is `R`'s top coefficient. The whole problem is about **lacunary divisors of `X^n − 1`**. Proposed
principle:

> ### **Gap alignment.** If a `μ_n`-locator carries a long enough coefficient gap, its polyphase parts align with the half-domain: `A_T` is (unit ×) a `μ_h`-locator carrying the folded gap, and `\text{cert}(T) = ±\text{cert}(A_T\text{'s roots})`. *The fold of a gappy locator is a gappy locator* — the census equality by **factorization**, no quantization.

Checks: at `u = 0` it is trivially true (`A_T = V_{πT}`). At `u = 2`: `A = W·(y + ε_2)` — a
locator iff `−ε_2 = −u_1u_2 ∈ μ_h`, i.e. iff the lone exponents' sum is even: **a parity
obstruction**, which the conditions must kill for the principle to hold on the family (the
B68-parity kills are exactly this shape). The threshold has the right arithmetic: the renormalized
rung is `a′ = (a+u)/2 ≥ a/2`, so **`a ≥ 4` is precisely where every stratum stays overdetermined
(`a′ ≥ 2`) after one fold — the gap survives folding**; at `a = 3` the folded gap degenerates and
the leak is *structurally expected* — matching the measured `a = 3` leak and `a = 4` exactness.

## 2. Candidate B — certificate-preserving flows

From the third-generator identity: moving `x ↦ x′` preserves **all** conditions *and* the
certificate iff the deletion satisfies the shifted window
`e_{j−1}(V∖x) = ⋯ = e_{j+a−3}(V∖x) = 0` — the **adjacent (list-side) family**. If every family
member has enough movable points, a flow carries it to the minimal stratum without changing the
certificate: equality by **transport**. Elegant, and it explains the fibres (`×109` at rung 4)
as the flow's orbits. Needs: richness of movable points on the family — a structural statement
about shifted windows, not a count (the flow needs *one* movable point at a time).

## 3. The honest alternative reading — and the test that decides

There is a third explanation of R504's exactness that the elegant chain must survive:

> **The kills-accident hypothesis.** At `n = 32`, the rung-4 leak candidates (`u = 2` strata
> descending to banded rung-3 systems at `n = 16`) may be empty or copy-collapsing *because the
> relevant `n = 16` pencils are Lucas-dead at that size* — the exactness would then be a
> small-size accident, not a threshold law. (At rung 3 the leak strata `u ∈ \{3,5\}` descend to
> *genuinely banded* systems that are alive — hence the leak.)

Discriminators, in order of cost: **rung 5 and rung 6 at `n = 32`** (`C(32,11) = 129`M,
`C(32,10) = 64`M — cheap): rung 6's `u = 0` stratum descends to the *binomial* rung-3 at `n = 16`
(alive at `j = 2`), so if the threshold law is real, `Bad(6, 32)` should equal
`±\text{embed}\,Bad(3, 16)` — which itself contains the rung-3 structure. Divergent predictions
between "threshold" and "kills-accident" at these runs; `n = 64` exhaustive is out of reach
(`C(64,28) ≈ 6·10^{17}`), so these are the affordable judges. *(Queued; this round is
analytical.)*

## 4. The rethought chain (quantization-free, (R)-free in the critical path)

> **(1)** Rung 1 is free — the attack. `[P]`
> **(2)** **Gap alignment** (or the flow): for `a ≥ 4` the census factors through the fold
> exactly — the telescope, with nothing accumulating. `[the one target]`
> **(3)** The **boundary layer** (`a = 2, 3`) evaluated at the base length: rung 2 by the bracket
> analysis, rung 3's deep-pencil boundary term finite there. `[finite; the engine lives only
> here, so (R) exits the critical path]`
> **(4)** `δ^* = 1 − ρ − a^*/n` off the exact ladder with the boundary-layer base. `[P given 2–3]`

Four steps; step (2) is one factorization/flow statement about lacunary divisors of `X^n − 1` —
elementary in shape, parametric by construction, and the kind of statement (an identity) this
domain rewards. Steps (1), (4) are proved; step (3) is finite.

## 5. Equations to push next (the brainstorm's shortlist)

1. **The gap-fold identity**: compute the polyphase parts of a gappy `V_T` in general — the gap
   of length `a−1` forces `B_T` to inherit a gap of length `⌊(a−1)/2⌋`-ish and `A_T` of
   `⌈(a−1)/2⌉`; write the exact statement and the parity/alignment condition it forces on the
   family. *(The `+1` lemma's sibling on the coefficient side.)*
2. **The flow's lubricant**: the shifted-window richness — relate movable points to the
   list-side family via item 26; a single movable point per configuration suffices for
   connectivity of the flow.
3. **The kills bookkeeping** for §3's discriminators: which descended systems are alive at
   `n = 16` — pure Lucas, computable by hand.

## Fences

§1's principle is checked at `u = 0` (trivial) and `u = 2` (with the parity obstruction
identified, not resolved); it is a **candidate**, not a theorem. §2's flow exists where movable
points do; richness is open. §3's alternative reading is a genuine possibility and the reason the
rung-5/6 runs are queued before the threshold law is trusted. §4 is the target architecture.
**The prize is not proved.**
