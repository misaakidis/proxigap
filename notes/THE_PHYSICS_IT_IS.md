# The physics: Conj:SA is **paucity of 3→3 resonances for free particles with quadratic dispersion**, i.e. the `L⁶` Strichartz estimate on a ring with subgroup frequencies

*2026-07-27. Answering "what physics problem has the same formulas and 6 variables?". The match is
exact, not an analogy: our two defining equations are momentum and energy conservation. Every
structural result of the last two rounds has a physical name, and one of them (the parity
stratification) is physically obvious in hindsight. The one prediction the identification made about
where the excess lives was tested and **failed** — §4 is a retraction, not a result.*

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

## 4. `[RETRACTED — the revival prediction does not survive its own test]`

The identification predicts that the large values of `S` sit at **revivals**, where the phase
degenerates. On the line `u = 0` the propagator does degenerate, and that part is a true identity:

```text
      S(0,v)  =  Σ_{x∈μ_n} e_p(v x²)  =  2 Σ_{y ∈ μ_{n/2}} e_p(v y)     —   a GAUSS PERIOD.   [TRUE]
```

I first measured the `(u,v)` with `|S| ⩾ 4√n` at `n = 64, p = 7937`, sorted by `|S|`, saw that the
**top twelve** all had `u = 0`, and published the claim that the large values sit on the revival line
— calling it an actionable narrowing of the large-values problem to Gauss periods. **That was wrong,
and looking past the top twelve refutes it:**

| `n = 64` | `Exc` | `max|S|` on `u=0, v≠0` | `max|S|` over `u≠0` | `#{|S| ⩾ 4√n}` on `u=0` | off `u=0` |
|---|---|---|---|---|---|
| `p = 4289` | **0** | 3.89`√n` | 3.42`√n` | **0** | **0** |
| `p = 7937` | **73 728** | 4.88`√n` | 4.74`√n` | 96 | **960** |

**90 % of the large values lie OFF the revival line.** The top twelve sit on it only because `u = 0`
is very slightly higher (`4.88` vs `4.74√n`) — a sampling artefact of sorting and truncating.

A second test confirms the retraction independently. If the Gauss-period line carried the excess, its
sixth-moment mass should track `Exc`. It does not — it **anti**-tracks it:

```text
      Σ_v |S(0,v)|⁶ / p²  =  9244 (Exc = 0) ,  7194 (Exc = 73728) ,  2127 (Exc = 16128) ,  7174 (Exc = 9216)
```

The **cold** prime has the *most* mass on the line. The line is structurally hot at every prime
(`Σ_v|S(0,v)|² = 2pn`, twice the global average) and that has nothing to do with `Exc`. My first pass
compared the line against a `6n³·p` baseline and read off "9.5 %, 12.6 %, 74.7 % of `Exc`"; the same
computation at the cold prime returns a large positive "excess" where `Exc = 0`, which is how I caught
it. **The baseline was wrong and the numbers were meaningless.**

`[WHAT SURVIVES, and it is worth having]` The cold prime has **zero** frequencies with `|S| ⩾ 4√n`
while the hot prime has 1056 — so the large-value *count* at `λ = 4` is a sharp hot/cold
discriminator, even though `max|S| = n` at both (the trivial `(0,0)`) and the two maxima over
non-trivial frequencies differ by only `3.89` vs `4.88`. **That re-confirms, by a third route, that
the shoulder and not the extreme is what separates hot from cold** — the finding of
`THE_LARGE_VALUES_REFORMULATION.md` §1. The counts `96 = 3(n/2)` and `960 = 30(n/2)` are multiples of
the orbit size, as the symmetry `(u,v) ↦ (uw, vw²)` requires.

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
3. ~~**Gauss periods.**~~ **Retracted** — see §4. The revival line is structurally hot at *every*
   prime and does not carry `Exc`. The physics correctly predicted *a* degeneracy at `u = 0`; it did
   not predict where the excess lives, and I over-read it.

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
| `S(0,v) = 2Σ_{μ_{n/2}}e_p(vy)` is a Gauss period | **[THM — identity, still true]** |
| **`[RETRACTED]` "large values sit on `u=0`" — 90 % lie OFF it (960 of 1056)** | **[REFUTED by my own test]** |
| the Gauss-period line **anti**-tracks `Exc`: cold prime has the *most* line mass | **[MEASURED]** |
| **surviving:** cold prime has **0** frequencies with `|S| ⩾ 4√n`, hot has 1056 — the count discriminates | **[MEASURED]** |
| ⟹ third independent confirmation that the **shoulder, not the extreme**, separates hot from cold | **[MEASURED]** |
| no physics result bounds the sixth moment on a subgroup at `n ≍ √p` | **[HONEST]** |
