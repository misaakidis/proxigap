# How the ten-angle map inspires the math

*2026-07-24. Parent: ten angles on Conj:SA / C1 (chat); `c1_rethink_self_averaging.md`,
tex Part I §§10–13. C1 [OPEN].*

The ten angles are not ten problems — they are **ten licenses for what counts as a
proof**. Read that way, the map dictates the math.

---

## 1. Ten angles (recap)

1. Proximity / STARK soundness  
2. Arithmetic self-averaging (Conj:SA) — quenched `Exc ≤ C n³`  
3. Sixth-moment count `Rk3 = (1/p²)Σ|P|⁶`  
4. Char-0 / reduction — `Exc` only after mod `p`  
5. Pointwise exponential sums `max|P|`  
6. Spectral / twisted family near-diag  
7. Fibre / list — `Σ (#fibre₃)² ∼ Rk3/36`  
8. Hamiltonian — `Λ_max` = ground-state degeneracy of `H(δ)`  
9. Glass — no RSB; sparse defects  
10. Mean→max / annealed→quenched log residue  

Same object: quenched excess of the parabola count on `μ_n` stays diagonal-scale.

---

## 2. What each angle authorizes

| Angle | Math it wants | What it forbids / loses |
|---|---|---|
| 1 Proximity | Bound on list / MCA that plugs into FRI soundness | Soft gadgets that don’t return an `ε` |
| 2 Self-averaging | Quenched `Exc(p)` from annealed `Ē` (variance over primes) | Treating Soft dens≥6 as Conj:SA |
| 3 Sixth moment | Identities / asymptotics for `Σ\|P\|⁶` | Stopping at 2nd/4th moment (extremal barrier) |
| 4 Char-0 / reduction | Classify mod-`p` conspiracies; defect spectrum | Tools that ignore “only after reduction” |
| 5 Pointwise `P` | Weil / EV: `max\|P\| ≪ √(n log n)` | Claiming Conj from this alone (1-log loss) |
| 6 Spectral twists | Near-diag of `⟨C_J,C_{J'}⟩`; Deligne on growing families | Fixed-family large sieve as if `D` fixed |
| 7 Fibre / list | 2nd moment of fibres → recursion to list size | Equating `Rk3` with Soft `N̄` at general `m` |
| 8 Hamiltonian | Degeneracy of `H=0`; spectral gap / rigidity | Literal spin-glass transfer (no i.i.d. blocks) |
| 9 Glass | Exc = sparse defects, not RSB network | Soft microscopy as “mechanism of glass” |
| 10 Mean→max | EV / union with sharp constants; or bypass max | Naive union as the whole proof |

---

## 3. Synthesis — how the map inspires the math

**1. The object is sixth-order, not Soft Wick.**  
Angles 3+6+barrier: Conj lives in `|P|⁶` and twisted triple products. Soft’s
`W(P^m)` was a wrong functional of the right field. Return to `Rk3`, `Exc`, and
spectral near-diag — or prove something strictly stronger that implies them.

**2. Annealed is observation-shaped; quenched is the coinage.**  
Angles 2+Part I: invest in **ensemble math over primes** — `Var_p[Exc]`,
generating functions of `Ē_v`, hit-rate / orbit Poissonization (`Exc = n·K`) —
not anatomy of one Soft cell. Chebyshev almost-all is available **if** relative
variance decays; data still undecided (`variance_of_excess.md`) → prove decay
or abandon variance as the sole path.

**3. Pointwise is the cleanest conditional, with an honest tax.**  
Angle 5: prove `max_{off-axis}|P| ≤ C√(n log n)`. That yields Conj **up to one
log** via the interpolation `Rk3 ≤ (max|P|)² · Rk2`. Inspired math = EV for
orbit-constant sums on `μ_n`, not HC₂ of fibre histograms. The log may be
removed by a better interpolant, or accepted as the residue.

**4. Reduction geometry is a sieve, not folklore.**  
Angle 4: every excess solution is char-0-forbidden and appears only mod `p`.
Inspired math = **arithmetic geometry of the conspiracy locus** (resultants,
cyclotomic factors, Frobenius types) — which primes admit which orbits — then
bound orbit counts. Soft as “in-column defect” fits as defect census, not Wick.

**5. Hamiltonian says rigidity first, degeneracy second.**  
Angle 8: prove spectral gap / melting (when `H=0` forces structured collisions),
then show residual degeneracy is poly and self-averages. Matches the paper’s
split: crystallization in some regimes; C1 only past melting.

**6. Fibres are the coding interface, not the arithmetic core.**  
Angle 7: once `Rk3≪n³`, list bounds are bookkeeping. Do not reverse the
dependency by chasing dens≥6 Soft max as if it were Conj:SA.

**7. Glass vocabulary is a filter on methods.**  
Angle 9: discard tools that need extensive i.i.d. disorder (Guerra–Toninelli,
McDiarmid on `N̄`). Keep tools that handle **one arithmetic sample** + **sparse
defects**. Soft uniqueness mid-band is anti-glass evidence for a cousin
certificate; Conj needs the same shape for `Exc(p)`.

**8. Mean→max is why Soft dens≥6 felt related.**  
Angle 10: dens≥6 `N̄≤pois` is EV on fibres; Part I critical is EV/moments on
frequencies of `P`. Same pattern, different space (`z`-fibres vs `(t,u)`-plane).
Unification = one EV lemma template, two instances — without conflating
parameters.

---

## 4. Math agenda the map recommends (ordered)

1. **Prove or refute** sharp off-axis `max|P| / √(n log n) = O(1)` (angle 5) —
   closest to a theorem with known tax.
2. **Decide** `Var_p[Exc]` asymptotics with honest coverage (angle 2) —
   almost-all vs all-primes fork.
3. **Attack sixth moment directly** past the extremal barrier (angles 3–6): one
   more input beyond `{m₂, m₄, max}` — restricted spectral sums, orbit structure
   of accidents, or a non-lossy interpolant.
4. **Defect census** of `Exc>0` primes (angles 4+9) — classify exceptional
   Frobenius like Soft, for Conj’s sparse Exc family.
5. **Keep Soft dens≥6** as parallel emp only (angles 1+10 cousin) — do not spend
   P0 on `c111d` / `P²R`.

---

## 5. One-line inspiration

The map says the math must be **sixth-moment arithmetic over a prime ensemble**,
optionally **pointwise EV of `P` with a one-log tax**, with Soft dens≥6 only as a
**defect-shaped rehearsal** — not the theorem.

C1 / Conj:SA [OPEN].
