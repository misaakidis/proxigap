# PRIZE ROUND 503 — an audit hole in R502 owned, and the mechanism that makes the chain unconditional: **conditions are flatness** — the capacity equation

**2026-08-25. Analytical only.** Pushing "the proof must be unconditional" against R502 exposed a
real hole in its safety half at deployed scale — owned in §1. Hunting the fundamental mechanism
that repairs it produced the cleanest equation the program has found: **each excess condition
kills one move-derivative of the certificate** — higher rungs make the certificate *flatter*, and
flatness is image rigidity. This upgrades the copy containments to a conjectured **equality** (the
capacity equation), with the mechanism proved and its quantization step the one remaining piece.

---

## 1. The audit: R502's safety half fails at deployed scale `[owned]`

R502 closed safety by `Bad ≤ ℱ` plus the family telescope. At the instance (`n = 256`) this is
fine (~50 bits of slack). At deployed `n = 2^{41}`: the family at the answer rung is
`≈ 2^{n(H−0.2)} ≈ 2^{0.8n}` — astronomically above `2^{127}`. `Bad ≤ ℱ` is vacuous there; the
required collapse (`2^{0.8n} → 2^{127}`) must come from **image stability across the ~34 levels**
of the telescope, which R502 did not prove. So R502's theorem stands only near the base (small
`n`, last brackets); at deployed scale its safety half was a gap, and (G) was not the only
condition. *The deployed-length table always believed image stability ("the radius is stable");
that belief is exactly the unproved capacity law.*

## 2. The mechanism: conditions are flatness `[P — one line, from the third-generator identity]`

The third-generator identity (B103): a move `V ↦ V∖\{x\}∪\{x′\}` changes the certificate by

> `Δ\,\text{cert} = (x′ − x)·e_{j+a−2}(V∖x)`.

But on the rung-`a` family, `e_{j+a−2}(V) = 0` **is one of the conditions** (for `a ≥ 3`), and
`e_{j+a−2}(V∖x) = e_{j+a−2}(V) − x·e_{j+a−3}(V∖x) = −x·e_{j+a−3}(V∖x)`, which recurses through
the remaining conditions:

> ### On the rung-`a` family, the certificate's move-derivative lies in the **ideal of the conditions**, iterated: every move-derivative of order `< a−1` vanishes on the family. **Each excess condition kills one derivative — the certificate at rung `a` is flat to order `a−1` along the move graph.**

This is elementary, exact, and parametric — and it is the mechanism the deployed table was
implicitly using: *why the census stops growing above the marginal rung*. A function that is
`(a−1)`-flat on a connected move graph varies only at `(a−1)`-fold depth: its per-move variation
carries valuation `≥` the sum of `a−1` proximity factors, so its image is **quantized** — new
values cannot accumulate shallowly, and shallow digits are where image growth lives.

## 3. The capacity equation `[⊇ proved; ⊆ the one open equality]`

Flatness upgrades the copy chain's containment to a target equality:

> ### **The capacity equation:** for every `a ≥ 3`: `\text{Bad}(n, a) = (\text{units})·\text{Bad}(n/2, ⌈a/2⌉)` — *above the marginal rung, the census is exactly its own fold.*

- `⊇` is proved (B85's exact copies).
- `⊆` is the flatness quantization: a stratum's certificate, flat to order `a−1`, cannot leave the
  copy's value lattice — every escape route is a move chain, and each move's contribution sits in
  the iterated condition ideal, whose depth the depth–weight law (B96) bounds into the copy
  lattice's own quantization. **The open step is exactly this quantization argument** — one
  statement, elementary in shape, with the mechanism (§2) proved.

With the equation, the chain is **unconditional and short**: census(a) = base census exactly for
all `a ≥ 3` (no per-level factors, no (G), no positioning); rung 2 is the only marginal case and
carries the bracket analysis; `δ^* = 1 − ρ − a^*/n` with `a^*` read off the exact ladder. Safety
and attack are the two sides of one equality — the final form of "two-sidedness is one statement".

## 4. The smallest test, named

`\text{Bad}(3, 32) \overset{?}{=} (\text{units})·\text{Bad}(2, 16)` — i.e. the rung-3 census at
`n = 32` should be exactly `36` up to the unit structure (the copy through the `u = 1` stratum,
R484), with the `u = 3` strata contributing **no new values**. One exhaustive run decides it; a
deviation would name the missing clause; agreement would make the capacity equation the program's
next proved-by-mechanism theorem. *(Not run — analytical round; queued.)*

## 5. The honest state after this round

| item | status |
|---|---|
| R502's induction | valid near the base; its deployed-scale safety half **retracted** (§1) |
| the flatness mechanism (conditions kill derivatives) | **proved** (§2, one line + recursion) |
| the capacity equation | `⊇` proved; `⊆` = the quantization step — **the** open item, now with its mechanism in hand |
| everything else | as in R501–R502: (R) mechanical; write-outs; rung-2 base bracket |

The unconditional chain the intuition demands exists **iff the capacity equation holds**, and the
equation now has a proved mechanism pushing it and a one-run test naming it. This is the sharpest
form the program has reached: one equality, one mechanism, one test.

## Fences

§1 is a retraction of scope, owed to this round's audit. §2 is proved (the identity plus the
condition recursion; "flat to order `a−1`" is exact). §3's `⊆` is **not** proved — the
quantization from flatness to lattice membership is the open step, stated with its intended tools.
§4 is a queued measurement. **The prize is not proved.**
