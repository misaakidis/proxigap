# PRIZE ROUND 558 — the Pell ladder is the unit tower's base camp: `η = 1+√2` is a ternary weight-3 unit at the `ζ₈`-floor with `σ₃(η) = −η⁻¹`, the half-companion primes (17, **577**, 665857) carry pure-2-order **Proth-shaped certificates**, and the per-prime certificate's natural basis is the unit ladder

**2026-08-27. On the user's conjecture that the prime certificate relates to Pell numbers and
Proth primes (the banked cosmological pair 577/408).** Grep first: the tower-as-continued-fraction
identity is banked (`PELL_CFRAC_HARMONIC_20260824`: det of the tower = ∏ carry locators; simple ⟺
carry-free ⟺ rigid), 577/408 are banked as *the Galois halves of `(1+√2)⁸`* (R217, the octagonal
quasicrystal round), and `ACCIDENT_PRIMES_20260813` **refuted Proth-cofactor as an accident
predictor — backwards: structured primes lean rigid.** This round shows the conjecture is right in
the *certificate* direction, with exact statements. Verified: scratchpad `r558_pell.py`.

---

## 1. The Pell unit is the program's own object at the floor `[P; verified]`

`η := 1 + \sqrt2 = 1 + ζ_8 + ζ_8^{−1} = e_1(\{0, 1, −1\})` — a **ternary weight-3 unit**, i.e.
exactly the small-unit ambiguous family of B159(iv), sitting at the conductor-8 floor. And:

- **`σ₃(η)·η = −1` exactly** (verified in `ℤ[ζ_8]`): the `⟨3⟩`-tower acts on the Pell line by the
  **Joukowski inversion `x ↦ −1/x`** — the banked item-34 map, now as the 3-dynamics of the
  fundamental unit.
- The **fold acts by squaring**: `η^{2^s} = H_{2^s} + P_{2^s}\sqrt2` — the octave ladder of
  convergents to `√2`; the banked cosmological pair is **octave 3**: `η^8 = 577 + 408\sqrt2`.
- **The unit group of `ℤ[ζ_8]` is `⟨±ζ_8⟩ × ⟨η⟩`** (rank `φ/2 − 1 = 1`): *at the floor, the
  entire unit world is the Pell ladder.* Cyclotomic units from higher conductors norm-telescope
  down the `(1−ζ)` family into the floor (e.g. `N_{16/8}(1−ζ_{16}) = 1−ζ_8`), so **the Pell
  ladder is the unit tower's base camp** — any certificate at the floor *is* a Pell condition.

## 2. The ladder-prime law `[P; verified 17, 577, 665857]`

From `H_m² − 2P_m² = 1` (even `m`): `2P_{2^s}² ≡ −1 \pmod{H_{2^s}}`, hence

> ### `η^{2^{s+1}} ≡ −1 \pmod{H_{2^s}}` — **the half-companion primes are exactly the primes where the Pell unit is a pure-2-power-order element**: a Proth-style one-exponentiation certificate with `η` as base. Verified: `ord_{577}(η) = 32`, `ord_{17}(η) = 8`, `ord_{665857}(η) = 64`. The ladder primes are generalized-Fermat-adjacent (`17 = 4²+1`, `577 = 24²+1`, `665857 = 816²+1`), and 577 is itself Proth-admissible for `n = 64` (`9·2^6+1`).

Across all conductor-64 split primes `< 3000` the classical relation held on the nose: **rank of
apparition `= \mathrm{ord}_p(η)/2`** in every row (`η^{2m} = (−1)^m` at the rank), and the pure-2-order
primes in range are `\{257, 577, 1409\}` — the Fermat prime, the ladder prime, and one generic.

## 3. The certificate dictionary `[synthesis + measured]`

Admissibility already forces the **Proth form** (`p = t·2^k + 1`). The per-prime certificates the
program has met are all the same genre — *full-2-order conditions checked by one exponentiation,
plus a non-degeneracy one digit deeper*:

| certificate | statement |
|---|---|
| **Proth's theorem** (primality) | `a^{(p−1)/2} ≡ −1` for a non-residue `a` |
| **★'s radix** (B126) | `\mathrm{ord}_p(r) = 2A/H`-conductor for a small `r` |
| **Pell rank** (this round) | the 2-part of `\mathrm{ord}_p(η)`, read off Pell divisibilities `p ∣ P_m` |
| **non-degeneracy** | the **mod-`p` Fermat quotient** of the ladder `≠ 0` (Wieferich / Wall–Sun–Sun-type) — the mod-`p` face of R557's `Ψ_3`-ladder |

> ### The user's conjecture, made exact: **the per-prime certificate's natural basis is the unit ladder — Pell at the `ζ_8`-floor, cyclotomic units above — with Proth-shaped order conditions and Fermat-quotient non-degeneracy.** The same object whose char-0 digit stream is the κ-ladder (B160) is, reduced mod `p`, the certificate's non-degeneracy clause.

**Respecting the banked refutation**: Proth-cofactor *size* does not predict accidents
(`ACCIDENT_PRIMES`: refuted, backwards — the small-cofactor bucket sits 8% *below* baseline,
structured ⟹ rigid); the discriminating invariant there was geometric (defect depth, arcs). The
claim here is about the certificate's **form and basis**, not accident statistics — and the
"backwards" sign is consistent with it: registered/structured primes are the ones whose unit
ladders are transparent.

## 4. The quasicrystal loop, closed

`η` is the **silver ratio** — the inflation factor of the Ammann–Beenker octagonal tiling — so
R555's crystal/glass dictionary is literal at the floor: the `ζ_8`-world's aperiodic order is the
octagonal quasicrystal's, its inflation tower is the Pell octave ladder, and R217's banked
"octagonal 408" is this round's `P_8`. Crystal = periodic (torsion) order; quasicrystal = the
circular/Prouhet aperiodic order; glass = the dirty prime's frozen disorder.

## 5. Fences

§1–§2 are proved and verified (the unit-group fact is classical; the norm-telescoping is checked
at one step and standard). §3's dictionary is exact for the four rows as stated; whether the
**named** deployed prime's cleanness reduces to a *specific* Pell divisibility is open — the next
concrete question is to express the ★/TIV objects at the floor in the `η`-basis (possible in
principle since the floor's units are exactly `±ζ_8^aη^m`). §4 is dictionary. **The prize is not
proved.**

## 6. Next

**(a)** Write the base-camp reduction: TIV/★ data pushed to conductor 8 by norm-telescoping,
expressed in `(±ζ_8^a, η^m)`-coordinates — the certificate as literal Pell arithmetic;
**(b)** the Fermat-quotient non-degeneracy at the menu primes (one exponentiation each);
**(c)** back to the residue's three instruments (B160): the depth-`h` sign rung, code
min-weights, flatness.
