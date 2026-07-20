# Attempting the density-aware auxiliary polynomial: three routes, three dead ends

*2026-07-20. Attempting the one genuinely new input the `w=2` prize needs — a
density-aware bound giving `max N = O(1)` (hence `R_3 ≤ Cs^3`), beyond the
density-blind Stepanov ceiling `s^{2/3}`. **Outcome: three density-aware routes
tried, each fails for a precise reason. The density-aware `O(1)` is the finite-field
subspace-theorem regime — genuinely open — and I could not construct it. Recorded so
the dead ends aren't re-walked.** Scratch: `moments.py`.*

## Route 1 — `d`-th power substitution (make the subgroup implicit)

`μ_s = (𝔽_p^×)^d`, so `N(u,v) = \frac1{d^2}\#\{(X,Y)∈(𝔽_p^×)^2 : F(X^d,Y^d)=0\}` — the
curve `F(X^d,Y^d)=0` over the *full* group, no subgroup constraint. This is
"density-aware" in that the sparsity `s^2/p` becomes the `1/d^2` prefactor. **But** the
curve `F(X^d,Y^d)=0` has degree `2d` and genus `∼ d^2`, so Weil gives
`\# = p + O(d^2\sqrt p)`, hence `N = p/d^2 + O(\sqrt p) = s^2/p + O(\sqrt p)`. **Same
`\sqrt p` wall** — the genus `d^2` eats the `d^2` prefactor exactly. The substitution
relocates the density but not the error.

## Route 2 — moments / concentration of the fibre count

If `\sum_{u,v} N_{\rm trip}(u,v)^k ≤ C^k s^3` for a *uniform* base `C`, then
`\#\{N_{\rm trip}≥K\} ≤ C^k s^3/K^k → 0` for `K>eC`, giving `max N_{\rm trip}=O(C)=O(1)`,
i.e. Target E. Measured `M_k = \sum_{u,v}N_{\rm trip}^k` at prize `s=2^v`:

| `s` | `M_2/s^3` | `M_3/s^3` | `M_4/s^3` | `M_5/s^3` | `M_6/s^3` | `max N_{\rm trip}` |
|---|---|---|---|---|---|---|
| 16 | 5.49 | 31.4 | 184 | 1092 | 6510 | 6 |
| 128 | 5.94 | 35.6 | 215 | 1310 | 8130 | 12 |

The base `C_k=(M_k/s^3)^{1/k}` grows (`2.34→4.32`), and the **ratio
`M_{k+1}/M_k → 6 = max N_{\rm trip}`** — the high moments are dominated by the largest
fibre. **So `\sum N_{\rm trip}^k ∼ (\max N_{\rm trip})^k`: bounding the moments *is*
bounding the max.** Circular. Concentration adds nothing because `N_{\rm trip}` is not
Poisson (`M_k ∼ 6^k`, not `\mathrm{mean}^k k!`) — its high moments are carried by the
few large fibres, exactly the object we cannot bound.

*(Consistent side-observation: at `s=16,32,64` the measured `max N_{\rm trip}=6`, i.e.
`max M=1` — those prize primes have `R_3 = D_3` **exactly**, no excess; `s=128` has
`max M=2`, a single excess conic. The excess is genuinely tiny at prize, but the moment
method can't certify it.)*

## Route 3 — the disc-`(−3)` conic factoring (`p≡1 mod 3`)

`r^2+rr'+r'^2=(r−ωr')(r−ω^2r')` factors, so `C_{u,v}` becomes `ab=` linear in
coordinates `a=r−ωr', b=r−ω^2r'` — a hyperbola. **But** `r,r'∈μ_s` translates to
*linear combinations* of `a,b` being `d`-th powers, which is the same subgroup-on-curve
problem re-coordinatised, not simpler. (And for the prize `s=2^v`, `ω∉μ_s`, so no
adapted structure to exploit.)

## Why all three fail — the same barrier

Every route returns the `\sqrt p` Weil error (Routes 1, 3) or is circular (Route 2),
because the target `O(1) = s^2/p` at prize is *below* the `\sqrt p` resolution of every
finite-field method: Weil sees `\sqrt p`, Stepanov sees `s^{2/3}` (its proven ceiling),
and the moments see the max. The density `s^2/p` is an *archimedean-style* main term with
no error, which over number fields the **subspace theorem** delivers (Corvaja–Zannier's
`O(1)`) but which has **no finite-field analogue** — reaching it is a recognised open
problem, not a construction I can produce. Fabricating a "density-aware auxiliary
polynomial" that beats `s^{2/3}` would be claiming a solution to that open problem.

## Honest conclusion

- The density-aware `O(1)`/`R_3 ≤ Cs^3` is **not constructible with available ideas**;
  it is the finite-field subspace-theorem regime, open. The proven `s^{2/3}` Stepanov
  ceiling (`targetE_stepanov_ceiling.md`) stands; `R_3 ≤ s^{11/3}` remains the max
  reachable.
- What the attempt *did* establish: three specific density-aware routes are dead
  (`d`-power substitution → `\sqrt p`; moment concentration → circular; disc-`(−3)`
  factoring → re-coordinatisation), each for a clean reason — so effort should go to the
  subspace-theorem-analogue literature (the outreach endpoint), not to these.

## Status

| route | verdict |
|---|---|
| `d`-th power substitution | **dead** — genus `d^2` restores the `\sqrt p` wall |
| moments / concentration of `N_{\rm trip}` | **dead** — moments `∼(\max)^k`, circular |
| disc-`(−3)` conic factoring | **dead** — re-coordinatisation, not simpler; `ω∉μ_{2^v}` |
| density-aware `O(1)` in general | **[OPEN]** — finite-field subspace-theorem analogue |
