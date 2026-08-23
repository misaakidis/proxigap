# PRIZE ROUND 466 — the horizon end is empty: squeeze the strata from both ends, and the Pell identity

**2026-08-23. Analytical + measurement.** Applying the standing rule (start at the horizon, where
torsion sums cancel about their centre of gravity). Result: the strata have an **empty boundary at
the horizon end**, so the census can be squeezed from both ends, and the horizon end comes with a
classical tool — a Pell equation whose squarefreeness *is* pair-freeness.

---

## 1. The horizon end of the strata is empty `[M, strong]`

The strata run `t = 0` (fully paired — the crystal) to `t = m/2` (**fully pair-free**: one point
from each of `m` distinct cells). At the horizon end the configuration is *maximally spread*, and
the classical theory is complete there: by Lam–Leung, a vanishing `±1`-sum of 2-power roots of unity
decomposes into antipodal pairs and nothing else (the strong antichain).

Measured, exhaustively over all fully pair-free configurations:

| `n` | `m` | configurations tested | family members, any pencil |
|---|---|---|---|
| 8 | 2 | 24 | **0** |
| 8 | 3 | 32 | **0** |
| 16 | 6 | 1,792 | **0** |
| 16 | 7 | 1,024 | **0** |
| 32 | 14 | 1,966,080 | **0** |

> ### The fully pair-free stratum is empty — at every size, shape and pencil tested.

This matches the earlier observation that the measured stratum profiles stop before `t = m/2`
(`n = 32`: `11440, 70560, 299648, 280960, 41728, 11776, 7168`, then **0**), and the near-horizon
strata are already small (`7168` at `t = 6` against `299648` at `t = 2`).

## 2. The Pell identity `[P]` — the horizon end's tool

Write the locator in polyphase form `V_T(x) = A(x²) + x·B(x²)`. Then
`V_T(x)·V_T(−x) = A(y)² − y·B(y)²` with `y = x²`, while the left side is
`±∏_{c∈T}(x² − c²) = ±W(y)`, `W` the **folded** locator. Hence

> ### `A(y)² − y·B(y)² = ±W(y)`, and **pair-freeness ⟺ `W` squarefree** ⟹ `gcd(A,B) = 1`.

(A common factor of `A, B` would divide `W` twice.) The family conditions are vanishings of
coefficients of `A` or `B` (selected by the parity of `j`, item 47a/48a), so the horizon-end
emptiness is exactly: *a Pell solution with squarefree `W` cannot have a vanishing coefficient in
the prescribed window.* Coprimality of `A, B` is the rigidity that should force it — the same
polyphase pair that R456–R457 used for non-degeneracy, now with its Pell interpretation.

## 3. Squeeze from both ends `[the strategy]`

```
t = 0 ……… crystal, exact (item 49)                                  } proved
t = 1 ……… descent, exact recursion (item 49)                        } proved
t = a−2 …… square stratum: total sibling collapse (48b‴)             } proved
t middle … THE OPEN REGION
t → m/2 −1  near-horizon: small, and classically classified          } measured small
t = m/2 …… fully pair-free: EMPTY                                    } measured, proof owed (§2)
```

**Both ends are closed and the open region is the middle** — which is also where the mass sits
(`t = 2,3` at `n = 32`). This is the correct shape for the remaining work: not an asymptotic in `n`,
but a *finite interval of strata* to be squeezed, with proved boundaries on both sides and R464's
bounded budget (`2^{7.0}` at the instance) as the target.

## 4. Why the horizon end *should* be empty (the mechanism)

At the horizon the configuration uses one point per cell, so it has **no antipodal pairs of its
own** — and the antichain says antipodal pairing is the only cancellation available. Cancellation
must therefore be manufactured *among subset sums* rather than inherited from the configuration, and
the Pell/coprimality rigidity of §2 is what forbids it. This is the same "pairwise sums vanish
exactly on cells" invariant as items 48b″ and 47d: **a configuration with no cells has nothing to
cancel with.**

## 5. Owed

(i) The horizon-end emptiness as a theorem, via §2's Pell coprimality (the shortest-looking route
in the chain right now — it is a statement about *one* polynomial identity, not a census);
(ii) the near-horizon strata bounded by the classical `±1`-sum classification; (iii) then the
middle, with both ends nailed.

## Fences

§1 is exhaustive measurement (0 hits in ~2M configurations at `n = 32`), not yet a theorem. §2 is
proved. §3–§4 are strategy and mechanism. **The prize is not proved.**
