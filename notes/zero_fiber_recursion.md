# The z = 0 fiber is recursive: a stabiliser stratification of X(0)

*2026-07-20. The 𝔽_p fiber over `z = 0` decomposes exactly by μ_s-stabiliser, and
each stratum is the **same problem one fold down**. This proves the condensate
formula's lower-bound half structurally, explains precisely when `X(0)` equals the
condensate, and kills a plausible conjecture (`gas ≡ 0 mod s`) that survived every
small-parameter test.*

Follows `notes/converse_condensate_2power.md` (which settles the char-0 fiber) and
the correction in `condensate_measurement.md` §8 #8 (char-0 ≠ 𝔽_p).

---

## The theorem

Let `M ⊆ μ_s`, `|M| = j`, and let `stab(M) = {ζ ∈ μ_s : ζM = M} = μ_e`.

> **Fold identity.** Write `M = ⊔_l b_l μ_e` and `c_l = b_l^e ∈ μ_{s/e}` (distinct).
> Then `p_i(M) = 0` automatically whenever `e ∤ i`, and `p_{et}(M) = e·∑_l c_l^t`.

*Proof.* `p_i(M) = ∑_l b_l^i ∑_{u∈μ_e} u^i`, and `∑_{u∈μ_e} u^i` is `e` if `e | i`
and `0` otherwise. For `i = et`, `b_l^{et} = c_l^t`. ∎

Since `e | s | p−1`, `e ≢ 0 (mod p)`, so the conditions `p_1 = … = p_w = 0` are
equivalent to `∑_l c_l^t = 0` for `1 ≤ t ≤ ⌊w/e⌋`. And `M` is `μ_{e'}`-invariant
iff `{c_l}` is `μ_{e'/e}`-invariant. Hence:

> **Stratification.** With `T(σ,ι,ω) := #{trivial-stabiliser members of the fiber
> over 0 for `(σ,ι,ω)`}`,
>
>     #{M : |M| = j, E_w(M) = 0, stab(M) = μ_e}  =  T(s/e, j/e, ⌊w/e⌋)
>
> and therefore
>
>     **X(0; s,j,w)  =  ∑_{e | gcd(j,s)}  T(s/e, j/e, ⌊w/e⌋).**

The subsets-to-labels bijection is the one already formalized as
`CondCount.card_saturated`.

**Verified exactly**, 17/17 strata across `(s,j,w,p)` ∈ {(16,8,2,17), (16,8,1,97),
(16,6,1,97), (16,10,1,193), (16,4,2,17), (32,6,2,97), (16,12,2,97), (16,8,3,17),
(16,10,2,17)} — `experiments/zero_fiber_recursion.py`.

## What it explains

**1. The condensate is the `⌊w/e⌋ = 0` part.** For `e > w` the folded problem has
*no conditions*, so `T` counts all trivial-stabiliser `(j/e)`-subsets of `μ_{s/e}`.
Summing over `e ≥ d₀` telescopes to `C(s/d₀, j/d₀)`. This re-derives half (a)+(b)
structurally rather than as two separate arguments.

**2. The gas is the `e ≤ w` part, and it is *stratified*, not homogeneous.**
- `e = 1`: "pure" gas, orbit size `s`.
- `1 < e ≤ w`: **partially structured** gas — μ_e-invariant, so `p_i = 0` is free
  for `e ∤ i`, with only `⌊w/e⌋` genuine conditions left. Orbit size `s/e`.

The second class is the one nobody had named. It is neither condensate (not forced
by structure) nor pure gas (not generic).

**3. Each stratum is orbit-quantized at its own level:** `T(s/e, …)` is a multiple
of `s/e`, not of `s`.

## The conjecture this kills

I pre-registered:

> **P1.** `gas := X(0) − condensate ≡ 0 (mod s)`, because μ_s fixes `z = 0` and
> accidental subsets have trivial stabiliser, hence orbit size exactly `s`.

P1 passed **every** small-parameter test: 12 informative rows (`gas ≠ 0`, up to 8
orbits) across `w = 1,2,3` and `s = 16,32`, no violations; and a full stabiliser
census over the `z = 0` fiber found only `e = 1` and `e ≥ d₀`, never `1 < e ≤ w`.

**P1 is false.** Searching the dangerous stratum *directly* — it has only
`C(s/e, j/e)` members, so it is reachable where the full fiber is not — found
**80,736** counterexamples:

| s | j | w | p | e | stratum | predicted | found |
|---|---|---|---|---|---|---|---|
| 32 | 16 | 2 | 97 | 2 | 12870 | 132.7 | 128 |
| 32 | 12 | 2 | 97 | 2 | 8008 | 82.6 | 80 |
| 32 | 24 | 2 | 97 | 2 | 1820 | 18.8 | 16 |
| 64 | 12 | 2 | 193 | 2 | 906192 | 4695 | 4320 |
| 64 | 16 | 3 | 449 | 2 | 10518300 | 23426 | 22880 |
| 64 | 16 | 2 | 193 | 2 | 10518300 | 54499 | **53056** |

The counts match the folded-problem prediction, so this is not noise — the
partially-structured stratum is simply *populated* once `C(s/e,j/e)/p^{⌊w/e⌋} ≫ 1`.
At the small parameters it was empty, and P1 was an artifact of that emptiness.

**Why the small-parameter evidence was so convincing, and why it was worthless.**
At `(16,8,2,17)`, `e = 2`, my first heuristic said ~4 dangerous subsets expected vs
0 observed — a 2% event, mildly surprising but survivable. That heuristic was
wrong: the folded problem's solutions are themselves quantized in orbits of size
`s/e = 8`, so the expectation is **0.5 orbits**, and `P(0) ≈ 60%`. Nothing was
surprising; there was simply no signal. Twelve rows of "OK" carried almost no
information, and the stabiliser census — which felt like testing the *mechanism*
rather than the consequence — was equally empty for the same reason.

## The theorem that replaces P1

P1 asked for `s ∣ gas`. The orbit argument behind it was sound; only its *range*
was wrong. Each stratum's members carry a **free `μ_{s/e}`-action**, so:

> **`(s/e) ∣ T_e`** — free-orbit divisibility. **[LEAN]** `Proxigap/FreeOrbit.lean`,
> `card_dvd_of_free`: a finite group acting freely on a finite type has order
> dividing that type's cardinality. (Orbits are the fibres of the orbit map, so
> it follows from `CondCount.card_sat`. Standard 3 axioms, 0 `sorry`.)

Hence

    gas ≡ ∑_{1 < e ≤ w} T_e   (mod s),

so `gas ≡ 0 (mod s)` **iff** that sum vanishes mod `s` — in particular whenever
every stratum with `1 < e ≤ w` is empty, which is exactly what held at the small
parameters where P1 looked confirmed.

**Checked on the falsification data**: `(s/e) ∣ T_e` on **10/10** measured
strata; `s ∣ T_e` fails on **6** of them — those six are P1's counterexamples.
So the corrected statement is not a weakening chosen to fit; it is the divisor
the orbit argument actually gives, and it separates the confirming from the
refuting parameters exactly.

## Correct statement

    X(0) = C(s/d₀, j/d₀)  +  ∑_{e | gcd(j,s), e ≤ w}  T(s/e, j/e, ⌊w/e⌋)

`X(0) = C(s/d₀,j/d₀)` exactly iff every `e ≤ w` stratum is empty — a **small-λ**
condition, not a law. `condensate_measurement.md` §1's measured equality is the
regime where that holds; `(32,6,2)` is where it visibly stops.

## Bearing on (K)

Limited, and worth stating so it is not oversold. This is a decomposition of the
fiber over the **single point `z = 0`**, not of `Λ_max = max_z X_z`. It gives an
exact recursive handle on `X(0)` and names a stratum (partially-structured gas)
that the two-fluid picture had silently folded into "gas". It does **not** touch
the `w = Θ(s)` question, where `condensate_findings.md` §5's circularity fence
still applies.

What it does suggest: the two-fluid split is really a **multi-fluid** one, indexed
by fold depth `e`, with the condensate (`e > w`) and pure gas (`e = 1`) as its two
extremes. Whether the intermediate strata matter at `w = Θ(s)` is open — there
`⌊w/e⌋ = 0` already for `e > ηs`, so the strata are compressed into a short range.

---

*Reproduction:* `experiments/zero_fiber_recursion.py` (the identity),
`experiments/gas_at_zero_quantization.py` (P1 as pre-registered),
`experiments/converse_offprime_search.py` (the dangerous-stratum search harness).
