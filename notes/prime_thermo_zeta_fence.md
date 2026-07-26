# Prime-number thermodynamics / Riemann ζ vs Conj:SA

**Date:** 2026-07-26
**Status:** **[FENCE]** — considered against the live Formula 11 / W⁺ gate; no transfer licensed.
**Method:** `RESEARCH_METHODOLOGY.md` §3–4 (pun guard; analogy ≠ contribution).

---

## What those phrases usually mean

**Prime-number thermodynamics** (Julia, Spector, Knauf, …): treat `ζ(β) = Σ n^{−β}` (or an Euler
product over primes) as a partition function, read `β` as inverse temperature, and interpret the
pole at `β = 1` as a phase transition of a “prime gas.”  Free energy `∼ log ζ(β)`; zeros of `ζ`
enter via an explicit formula as a spectrum.

**Riemann ζ on the critical line:** value-distribution / moments-of-moments (Fyodorov–Keating),
pair correlation (Montgomery), and random-matrix models for `ζ(1/2+it)`.

### Specific source checked: Wolf / Watkins “wolfgas”

`https://empslocal.ex.ac.uk/people/staff/mrwatkin/zeta/wolfgas.htm` (Watkins summary of
M. Wolf, *Applications of statistical mechanics in prime number theory*, Physica A 1999 /
Budapest notes).  Contents: Julia’s free Riemann gas (`Z = ζ`), Knauf spin systems,
Lee–Yang ↔ RH, Hilbert–Pólya, Möbius as `(−1)^F`, Wolf’s variant gas with energy = prime gap
and `T ∼ log N` yielding a harmonic-oscillator partition function at leading order, Mussardo
semiclassical potential for primes.

**Verdict for Conj:SA / W⁺:** same fence.  These constructions are about the **global** set of
rational primes (gaps, `π(N)`, zeros of `ζ`).  Our count is `|W⁺(n,p)|` / `Exc(n,p)` at fixed
window primes `p ≡ 1 (mod n)` inside `𝔽_p`.  No identity in Wolf (or Julia/Knauf) expresses
that local fibre count.  The Ising/Kramers–Wannier analogy for the functional equation is
pedagogy for RH, not a tool for subgroup-sum collisions.

---

## Contact with this corpus

| claim | verdict | source |
|---|---|---|
| Exc / 6th moment of `S(u,v)` is a ζ-moment or Kloosterman MoM | **wrong object** | `lit_sweep22_joint_PQ.md` §2E |
| Window primes’ rarity is a ζ-thermodynamic phase transition | **overclaim** — crossover from height vs window, not non-analyticity | `PROOF_PATH_conj_SA.md` §4d (superseded framing) |
| Residual entropy / glass ↔ ζ | **no** — residual entropy is `log₂ n` from Aut-orbits (Theorem O), crystal not glass | `physics_transfers_with_the_hamiltonian.md` |
| Cross-prime repulsion via one explicit formula (Deuring–Heilbronn style) | **does not exist** for our exceptional primes | `deuring_heilbronn_repulsion.md` |
| Machine Hamiltonian `H(δ)` with `k = 1/T` | **exact**, but for list-decoding / `Λ_max`, coupling `γ = w/n` — **different problem** from Conj:SA’s Exc | `our_hamiltonian.md`, `physics_transfers_with_the_hamiltonian.md` |

The standing rule: shared vocabulary (“temperature,” “critical,” “gas,” “partition function”) does
not move a theorem.  The corpus already has an exact thermodynamic dictionary for the *spin-chain*
Hamiltonian; that dictionary does **not** extend to `Exc(p)` by renaming `ζ`.

---

## Against the live gate (W⁺ / Formula 11)

Conj:SA on the Formula 11 route is

```text
Exc = O(n²) + O(|W⁺|),     W⁺ = {sum-collisions in μ_{n/2} : Surv ≠ ∅}.
```

`W⁺` is a finite incidence count inside `𝔽_p` for each window prime `p ≡ 1 (mod n)`.  Riemann `ζ`
and prime-gas free energies are **global** objects over all primes (or all `t` on the critical
line).  There is no identity expressing `|W⁺(n,p)|` in terms of `ζ` or `ζ'/ζ`.

The only honest ζ-adjacent fact for the *window itself* is Dirichlet density:

```text
#{p ≤ X : p ≡ 1 (mod n)} ∼ li(X)/φ(n),
```

i.e. a zero-free / prime-number theorem for `L(s, χ)` with `χ` mod `n` (equivalently the Dedekind
zeta of `ℚ(ζ_n)`).  That controls **how many** window primes exist, not the size of `Exc(p)` at
each of them.  Conj:SA is a **uniform** bound over those `p`, so average statements from `ζ` do
not close it.

---

## What would count as a real bridge (none found)

A licensed transfer would need one of:

1. an identity `Exc(n,p) =` (or `≤`) an explicit expression in `ζ` / cyclotomic `L`-values; or
2. a theorem about zeros implying `|W⁺| = O(n³)`; or
3. a measurement that a ζ-statistic predicts `Exc` better than the fibre / Formula 11 decomposition.

None is available.  Fyodorov–Keating-style moments are for `ζ(1/2+it)`, not for incomplete sums
over `μ_n ⊂ 𝔽_p` (`lit_sweep22`).  Explicit-formula repulsion does not span distinct window primes
(`deuring_heilbronn_repulsion.md`).

---

## Bottom line

- **Do not reopen** thermodynamic criticality, prime-gas partition functions, or Riemann-ζ moments
  as a route to Conj:SA or W⁺.
- **Keep** the exact Hamiltonian thermodynamics for the list-decoding / `Λ_max` track (different
  theorem).
- **Live gate unchanged:** bound `|W⁺|` (translation orbits / resultant of L² quartics), per
  `formula11_W_bound.md`.
