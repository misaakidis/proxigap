# The physics: Conj:SA is **paucity of 3→3 resonances for free particles with quadratic dispersion**, i.e. the `L⁶` Strichartz estimate on a ring with subgroup frequencies

*2026-07-27. Answering "what physics problem has the same formulas and 6 variables?". The match is
exact, not an analogy: our two defining equations are momentum and energy conservation. Every
structural result of the last two rounds has a physical name, and one of them (the parity
stratification) is physically obvious in hindsight. Includes one new measurement the identification
predicted.*

---

## 1. The identification

A collision is six elements `x₁,…,x₆ ∈ μ_n` with signs `ε` (three `+`, three `−`) such that

```text
      Σ ε_i x_i  =  0            and            Σ ε_i x_i²  =  0 .
```

Read `x` as a **momentum** and `x²` as the **energy** of a free non-relativistic particle,
`E = p²/2m`. Then those are, verbatim,

```text
      p₁ + p₂ + p₃  =  p₄ + p₅ + p₆            (momentum conservation)
      E₁ + E₂ + E₃  =  E₄ + E₅ + E₆            (energy conservation)
```

for a **3 → 3 scattering process**. The six variables are three incoming and three outgoing momenta.
`μ_n` is the set of allowed momenta — quantised, as on a ring.

> ### Conj:SA, in physics
> **For three free particles on a ring whose momenta are restricted to a multiplicative subgroup,
> the only 3→3 processes conserving both momentum and energy are, to within `O(n³)`, the trivial
> ones that merely permute the momenta.**
>
> That property has a name: **non-diffractive scattering**, the defining signature of an integrable
> system in one dimension.

---

## 2. The dictionary

| our object | physics |
|---|---|
| `x ∈ μ_n` | quantised momentum on a ring |
| `x²` | free-particle energy, `E = p²/2m` |
| `z = (e₁, e₂)` | the **conserved charges** `(P, E)` — total momentum and total energy |
| `h(z)` | **degeneracy of the `(P,E)` shell**: how many 3-particle states share those charges |
| `Σ_z C(h,2)` | number of genuine 3→3 **resonant channels** |
| `R₂ = 2n² − n` **exactly** | 2→2 in 1D can only *permute* momenta — non-diffraction |
| `R₃` — Conj:SA | the **six-wave resonance count** |
| `S(u,v) = Σ_{x∈μ_n} e_p(ux + vx²)` | the **free Schrödinger propagator**: `u` = position, `v` = time |
| `p⁻²Σ|S|²  = n` | conservation of `L²` mass |
| `p⁻²Σ|S|⁴ = 2n²−n` | **Zygmund's `L⁴` theorem** (1974) — exact, no loss |
| `p⁻²Σ|S|⁶ = R₃` | the **`L⁶` Strichartz norm** on the torus |
| `D₃ = 6n³` = Gaussian 6th moment | the **thermal / maximally random** value |
| `Exc = R₃ − D₃` | departure from thermal statistics |
| interval gives `N³ log N` | the **known logarithmic loss** in `L⁶` for the periodic Schrödinger equation |
| large values of `|S|` | **quantum revivals** — Talbot carpets |
| `h` Poisson-distributed | **Berry–Tabor**: Poisson level statistics for integrable systems |
| "hot primes" | **arithmetic degeneracies** — the classic Berry–Tabor exception |

**The `L⁴`/`L⁶` pair is the sharpest part.** Zygmund proved the `L⁴` estimate for
`Σ a_k e^{i(kx+k²t)}` on the 1D torus with no loss — that is *exactly* our exact fourth moment, and
exactly 2-universality. The `L⁶` analogue is **false for an interval**, by precisely one logarithm,
because `J_{3,2}(N) ≍ N³ log N`. **Conj:SA says the `L⁶` estimate becomes true, with no loss, once
the frequencies are a multiplicative subgroup instead of an interval.** Constraint C4 —
"a proof must distinguish `μ_n` from an interval" — is that sentence.

---

## 3. Every recent theorem has a physical name

| result | physics |
|---|---|
| **Theorem D**: the fibre `(0,0)` is `{t, tω₃, tω₃²}` | the **120° state** — three momenta at mutual `2π/3`, the unique 2-design on a circle, and the ground state of the frustrated triangular XY antiferromagnet. It is the `P = E = 0` shell. |
| **Theorem G/H, type I**: `B = −A`, only on `e₁ = 0` | **parity conjugation** `p → −p`. If the total momentum vanishes, the parity-reflected state has the same `P` (still 0) and the same `E` (energies are even). *Physically obvious* — and it is why type I lives only on the zero-momentum shell. |
| **Theorem L**: `k = #{a ∈ A : −a ∈ B} ∈ {0,1,3}`, never 2 | the number of particles that are **parity partners** between in- and out-states is never exactly two: if two are, conservation forces the third to be as well. |
| **Theorem K**: `T_I = O(n²)` by Weil | the parity-conjugate channels are **provably rare**. They are provable because they collapse to a two-variable equation. |
| **Theorem A**: the pairing of a 6-set is unique | **a resonant sextuple determines its own channel** — given the six momenta of a resonance, which three are incoming is not a free choice. |
| `h_max = 2` (now false at `n = 1024`) | maximal shell degeneracy — how many 3-particle states can share `(P,E)` |
| the `|S| ∈ [3,5]√n` shoulder | the **large-deviation tail of the wavefunction**, not its extreme peak |

---

## 4. `[NEW MEASUREMENT]` The identification predicted where the large values sit — and it is right

If `S(u,v)` is a propagator, its large values should sit at **revivals**, where the phase degenerates.
Measured at `n = 64`, `p = 7937`, all `(u,v)` with `|S| ⩾ 4√n`:

```text
      1057 frequencies      against a Gaussian prediction of  p² e^{−16} = 7.1      — 149× above
      19 orbits under the symmetry (u,v) ↦ (uw, vw²), w ∈ μ_n
      the largest values, excluding the trivial (0,0), all sit on the line  u = 0
```

On `u = 0` the propagator degenerates: since `x²` runs twice over `μ_{n/2}`,

```text
      S(0,v)  =  Σ_{x∈μ_n} e_p(v x²)  =  2 Σ_{y ∈ μ_{n/2}} e_p(v y)   —   a GAUSS PERIOD.
```

**So the biggest non-trivial values of the propagator are Gauss periods over the half-subgroup**, at
`|S| = 4.88√n`, with the relevant `v` of order `(p−1)/4`. That is the revival line: `u = 0` is the
return amplitude, exactly where Talbot peaks live. `[ONE PRIME — the qualitative location is clear,
no exponent claimed.]`

This matters beyond the analogy: it says the large-values problem of
`THE_LARGE_VALUES_REFORMULATION.md` is, at least in part, a question about **Gauss periods over
subgroups** — for which bounds do exist.

---

## 5. What transfers, honestly

**Transfers as a statement, not as a technique.** The physics literature on 6-wave resonance counting
(wave turbulence for the 1D cubic NLS, where 4-wave resonances are trivial by Zygmund so
thermalisation is driven by 6-wave processes — Onorato et al. on the route to thermalisation in FPUT)
counts resonances on *lattice* momentum sets. Our momentum set is a multiplicative subgroup, and the
sweep already established that decoupling and efficient congruencing do not transfer to it, because
they charge for the **diameter** and `μ_n` has diameter `≈ p`.

**What it does buy, concretely:**
1. **A better name for the target.** "Paucity of 3→3 resonances / non-diffraction" is a sharper
   statement than "bound the sixth moment", and it says why `R₂` is free: 2→2 non-diffraction in 1D
   is elementary.
2. **Berry–Tabor framing for the `h` statistics.** Our measured Poisson behaviour of `h` to ±20 % is
   Berry–Tabor; our "hot primes" are the arithmetic degeneracies that are the standard exception to
   it (as `r₂(k)` spoils Poisson statistics for the square torus). That reframes the hot-prime
   question as: *which arithmetic degeneracies survive at `n ≍ √p`?*
3. **Gauss periods.** §4 is a genuinely actionable narrowing of the large-values question.

**What it does not buy.** No physics result bounds a sixth moment on a multiplicative subgroup at the
critical size. The `L⁶` question on the torus is settled *negatively* for intervals and open in our
setting; the physics tells us what the answer means, not how to get it.

---

## 6. Status

| item | tag |
|---|---|
| **our two equations are momentum + energy conservation for 3→3, `E = p²/2m`** | **[EXACT identification]** |
| **Conj:SA = paucity of 3→3 resonances = non-diffraction = integrability signature** | **[DERIV]** |
| `R₂ = 2n²−n` **is** Zygmund's `L⁴` theorem; `R₃` is the `L⁶` Strichartz norm | **[LIT]** |
| the interval's `N³log N` **is** the known logarithmic failure of `L⁶` on the torus; C4 is that log | **[LIT]** |
| `D₃ = 6n³` is the thermal value; `Exc` is departure from thermal | **[DERIV]** |
| Theorem D's fibre is the **120° state** / unique circle 2-design / frustrated AF ground state | **[DERIV]** |
| type-I collisions are **parity conjugation on the zero-momentum shell** — obvious in hindsight | **[DERIV]** |
| Theorem L: never exactly two parity partners | **[DERIV]** |
| `h` Poisson ↔ **Berry–Tabor**; hot primes ↔ arithmetic degeneracies | **[DERIV]** |
| **`[NEW]` large values sit on `u = 0`, where `S(0,v) = 2Σ_{μ_{n/2}}e_p(vy)` is a GAUSS PERIOD** | **[MEASURED — one prime]** |
| 1057 frequencies with `|S| ⩾ 4√n` against Gaussian `7.1` — `149×`; 19 symmetry orbits | **[MEASURED]** |
| no physics result bounds the sixth moment on a subgroup at `n ≍ √p` | **[HONEST]** |
