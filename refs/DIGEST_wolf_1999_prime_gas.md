# DIGEST — M. Wolf, *Applications of statistical mechanics in number theory*,
# Physica A **274** (1999) 149–157 (Budapest lecture notes)

Local copy: `refs/wolf_1999_physica_a_274_149.pdf`. Reached via
`empslocal.ex.ac.uk/people/staff/mrwatkin/zeta/wolfgas.htm` (Watkins' zeta pages).
Equation numbers are the paper's.

---

## §2 — RH and statistical mechanics (review)

- `ζ(s) = Σ n^{−s} = Π_p (1−p^{−s})^{−1}` **(1)**; the integral continuation **(2)**.
- Functional equation `2Γ(s)cos(πs/2)ζ(s) = (2π)^sζ(1−s)` **(3)**, presented as
  *analogous to the Kramers–Wannier duality* of the 2-D Ising partition function
  `Z(J) = 2^N(cosh J)^{2N}(tanh J)^N Z(J̃)` **(4)**, `e^{−2J̃} = tanh J`.
- **Knauf** found a spin system with `Z(β) = ζ(β−1)/ζ(β)`; the hope is to apply
  **Lee–Yang** to localise the zeros of `Z(β)` and thereby force
  `Re s = 1/2`. Okubo's Hilbert–Pólya attempt (not shown self-adjoint), Connes.

## §3 — Random walks

Möbius `μ` **(5)**; `M(n) = Σ_{k≤n}μ(k)`; Mertens `|M(n)| < √n` (disproved by
Odlyzko–te Riele 1985); `M(n) = O(n^{1/2+ε}) ⟺ RH`. Wolf's twin-minus-cousin walk
`W(n) = π₂(n) − π₄(n)`, fluctuation `F(l) ∼ l^α` **(6)** with measured `α = 0.49`
against the random-walk value `1/2`; return set of fractal dimension 0.51.

## §4 — THE PRIME GAS (the part that matters here)

**Two different gases are named, and they are not the same object.**

**Julia's primon gas** *(ref [16])*: independent bosonic oscillators with
`E_n = ln(p_n)`; the canonical partition function **is** `ζ(s)`.

**Wolf's gap gas** (his own): atoms = primes; **the energy of excitation of the atom
`p_n` is the distance to the next prime**, `E_n = p_{n+1} − p_n`. No interaction.

- `h_N(d)` = number of pairs of consecutive primes `< N` with gap `d`. Conjectured **(7)**:
  `h_N(d) ∼ 2c₂ (π²(N)/N) Π_{p|d, p>2} ((p−1)/(p−2)) e^{−dπ(N)/N}`, twin constant
  `c₂ = Π_{p>2}(1 − 1/(p−1)²) = 0.66016…` **(8)**, arithmetic factor `J(d)` **(9)**.
- With `π(N) ∼ N/ln N` this becomes **(10)**:
  `h_N(d) ∼ 2c₂ (N/ln²N) Π_{p|d,p>2}((p−1)/(p−2)) e^{−d/ln N}`.
- **The identification, verbatim from the paper:**
  > `d ↔ E_n`,  `ln(N) ↔ kT`,  `e^{−d/ln N} ↔ e^{−E_n/kT}`.
- **Cutoff**: gaps are bounded for finite `N` by the Cramér maximal gap
  `G(N) ∼ ln²N` **(11)**.
- **Partition function** **(12)**:
  `Z(N) = Σ_{d=2}^{G(N)} e^{−d/ln N} = [1 − (1/N)e^{2/ln N}] / (e^{2/ln N} − 1)`,
  and for large `N`, dropping the `1/N` term, **(13)**: `Z(N) = 1/(e^{2/ln N} − 1)`,
  which is **exactly the harmonic oscillator** `Z(β) = 1/(e^{βℏω/2} − 1)` **(14)**
  with **`ℏω = 4`**.
- **State equation**: `N` is simultaneously the volume and (through `ln N`) the
  temperature, so *"`kT = ln(V)` and there is no pressure."*
- Corroboration: **Mussardo**'s WKB potential whose eigenvalues are the primes,
  `x(W) = (ℏ/√(2m)) Σ_m (μ(m)/m) ∫₂^W E^{(1−m)/m}/(ln E √(W−E)) dE` **(15)**, giving
  `W(x) ∼ x²` at large `x`.
- **Wolf's own caveat, verbatim:** *"the primes behave like a harmonic oscillator in
  the 0-th order approximation. In higher orders there are corrections which are
  responsible for all subtleties and mysteries in the distribution of prime numbers."*

## What is NOT in the paper

No phase transition, no critical temperature, no free-energy/entropy/specific-heat
computation, no ordered phase. The gas is a **free** (non-interacting) oscillator
system throughout. The Lee–Yang material in §2 belongs to Knauf's *different*
partition function `ζ(β−1)/ζ(β)`, not to the gap gas.

## Relevance to this program

See `notes/ORCH_the_two_gases.md`. In one line: **`ACC.PHASE`'s "gas" is a Wolf-type
gap gas — energy = a gap, Boltzmann weight per unit gap — but at reciprocal
temperature.** Wolf's `kT = ln N > 1` always; ours is `kT = 1/ln q < 1` always. His
gas cannot order and has one phase; ours is cold, has a competing ordered phase, and
that competition **is** the prize's phase diagram.
