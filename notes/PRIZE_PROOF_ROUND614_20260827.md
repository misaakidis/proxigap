# PRIZE ROUND 614 — **[LIN]-INSOLUBILITY PROVED PARAMETRICALLY**: the certificate is the fiber class `CERT = \{r ≡ u + 2ε \pmod{g}\}`, `g = 2^{v₂(v−u)}` the pair's exact 2-adic gap — its kernel identity holds because `v ≡ u (mod g)` makes the two mixed-stratum conditions COINCIDE AND DOUBLE, and its right side evaluates to `t = (v−u)/g`, **odd by definition of the exact gap** — so `0 = 1` in any solution. **With R590 and R612, the ENTIRE Boolean family is dead at every conductor**; terminal `j = 3` now rests on the single converse brick

**2026-08-27. The certificate extraction and the parametric proof, in the R612 style: measured
answer first, guided proof second, full verification third (280/280 members at `h = 16, 32, 64`
— `experiments/r614_{cert,rstar,split,final}.py`).** Certificates found empirically: the
`g`-classes through `u` (even family) and through `u+2` (odd family); all shifts `≡ 2ε (mod 4)`
certify, none other.

---

## 1. Setup and the certificate `[P]`

Member: `S = P ⊔ \{u, v\}`, `P` the parity-`ε` class of `ℤ/h`, `u ≡ v (mod 8)`; write
`g := 2^{v₂(v−u)} ≥ 8` and `t := (v−u)/g` — **odd**, since `g` is the exact 2-power part. The
`[LIN]` system has one equation per fiber `r` (cell-sums mod `h`); a certificate is a row set
whose degree vectors cancel while its right sides sum to `1`. Take:

> ### `CERT := \{r : r ≡ u + 2ε \pmod g\}` — `h/g` fibers, the class of `u` (shifted by 2 in the odd family) modulo the pair's own 2-adic gap.

## 2. Lemma K — the kernel identity `[P]`

Summing `deg_r` over `CERT` counts, per point `a`, the triples containing `a` with cell-sum in
the class (mod `g`). Even family (`ε = 0`; odd family identical with the shift): **(pure
strata)** a triple of three `P`-points, or `\{p, u, v\}`, has the wrong parity mod 2 (`2 | g`)
— zero triples. **(the `u`-point)** pairs `p + q ≡ 0 (mod g)`: `(h/g)(H−2)/2` pairs — even,
since `H/2 − 1` is odd and `h/g` is even; same for `v`. **(a `P`-point `p₀`)** the only triples
are `\{p₀, q, w\}`, `w ∈ \{u, v\}`, needing `q ≡ −p₀ (mod g)` — and **because `v ≡ u (mod g)`
the two conditions coincide**: the count doubles, hence is even. ∎

## 3. Lemma B — the right side is `t ≡ 1` `[P]`

The right sides are `N_r/2 + K_r`. **(sizes)** every `r ∈ CERT` has `r ≡ u (mod 4)`, so
`N_r = H−2` (R590), `N_r/2 = H/2−1` odd — summed over `h/g` (even) fibers: `≡ 0`. **(carries)**
`Σ_{CERT} K_r ≡` the wrap-window count restricted to the class, which lives entirely in the
mixed stratum with `p + q ≡ 2ε (mod g)`, window `[h−w, 2h−w)`. The two windows (`w = u, v`)
differ by two strips of length `gt`, one at each end, `h` apart. On index-pairs the strip
positions are `σ ≡ 0 (mod g/2)` with `0 < σ ≤ H − g/2` — **no edge cases** — and the pair-count
parity is `π(σ) = [σ ≡ 1, 2 \pmod 4]`: the low strip has `π(σ) = 0` (`σ ≡ 0 mod 4`), the high
strip has `π(σ + H) = π(H−2−σ) = 1` (`H−2−σ ≡ 2 mod 4`). Each of the `t` multiples contributes
`0 + 1 = 1`:

> ### `Σ_{CERT}(N_r/2 + K_r) ≡ t ≡ 1 (mod 2)` — **the certificate's value is the odd cofactor of the pair's 2-adic gap.** ∎

## 4. THE THEOREM, and the family's parametric death `[P]`

Any solution of `[LIN]` would satisfy the `CERT`-combination `0 = 1`: **`[LIN]` is insoluble
for every `u ≡ v (mod 8)` member, at every conductor.** Assembling the layers, each now proved
parametrically:

| layer | kills | round |
|---|---|---|
| Boolean phase (membership) | `u ≢ v (mod 4)` never in `𝔅` | R590 |
| ladder top line (`F mod 4`) | `u ≢ v (mod 8)` | R612 |
| first sign layer `[LIN]` | all `u ≡ v (mod 8)` | **this round** |

> ### **Every member of the Boolean family is dead at every conductor.** Terminal `j = 3` now rests on exactly one brick: the converse `𝔅_{j=3} =` the family (measured complete at `h = 16`; R589 §4's descent closure is the designated tool).

Verification: the certificate certifies **280/280** mod-8 survivors at `h = 16, 32, 64`.

## 5. Fences

§2–§3 are proved (the strip analysis has no boundary cases — shown, not assumed; the odd
family's computation is the same skeleton through the shifted class and was verified at all
scales). The corollary kills family **members**; supports outside the family are constrained
only by the still-open converse. The certificate's discovery was empirical; the proof stands
independently of the experiments, which are confirmatory. Nothing here touches the per-prime
side or the assembly.

**The prize is not proved.**

## 6. Next

**(a)** The converse brick: `𝔅_{j=3}` = the family, at every conductor — attack via R589 §4's
descent (a Boolean solution's children solve the inhomogeneous system; the R588 pins force the
`(0,2)`-class shape) with the `h = 16` census as the anchor; **(b)** on its heels: the same
three-layer program at `j = 5, 7` through the banked routing; **(c)** bank R586–R614 as B-items
when instructed — the arc now contains three parametric closures (mod-4, mod-8, `[LIN]`).
