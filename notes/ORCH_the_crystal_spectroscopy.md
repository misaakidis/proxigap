# THE CRYSTAL SPECTROSCOPY: the orbits–primes–units–tensors synthesis, made exact where it can be —
# the crystal has energy levels, primes occupy them THERMALLY as a theorem, its norms obey measured
# SELECTION RULES that explain the prime-roughness mystery, and the wall becomes an
# ANTI-CONDENSATION statement over a distributed carrier mass computed at `≈ 43\%` of the box.
# **Theorem 130 (thermal occupation of the levels, [P]): the crystal's rungs are energy levels
# `E_k = k\ln 2`, and by Dirichlet the primes occupy them with EXACT Boltzmann weights**
# > **`\Pr[v_2(p−1) = k] = 2^{-k} = e^{-E_k}`** — **temperature `1`, partition function `1`, no
# > engineering: the arithmetic itself is the atom. A prime's level is the tower depth it splits to;
# > prize primes (`v_2(p−1) ≥ 20+` for the FRI domain) are RYDBERG STATES of occupancy `≤ 2^{-20}`,
# > and the wall is a statement exclusively about the Rydberg spectrum.**
# **Theorem 131 (the selection rules, [P+M]): a prime `q` of level `l` enters any norm `\mathcal N(v)`
# only in quanta of its residue degree: `f_q := \mathrm{ord}_{2m}(q)` divides `v_q(\mathcal N)`
# ALWAYS, with occupancy `\Pr[q \mid \mathcal N] ≈ (m/f_q)\,q^{-f_q}`. MEASURED over `4·10^4` random
# ternary norms at `m=16`, seventeen primes across levels `1..8`: the divisibility rule holds
# `17/17` with zero exceptional exponents; occupancies match the formula to a few percent at every
# line (`q=3`: `3.5·10^{-4}` vs `3.0·10^{-4}`, only ever as `3^8`; `q=17`: `2.71\%` vs `2.77\%`, only
# `17^2, 17^4`; `q=97`: `15.3\%` vs `16.5\%`, exponents free). Against random integers the low levels
# are depleted by `q^{f-1}` — `1400×` at `q=3` — WHICH IS THE MECHANISM OF LAST ROUND'S
# PRIME-ROUGHNESS: the crystal's chemistry forbids cheap small factors, so norm mass is forced into
# high-level (split, `f=1`) primes. The `97.7\%$-roughness anomaly is now a two-line consequence of
# ramification theory.**
# **Theorem 132 (the carrier law and the anti-condensation form of the wall, [P+M-calibrated]): the
# expected number of supercooled-window primes dividing a random ternary norm is
# `m·2^{-(k_0-1)}·\ln(\log W_{\max}/\log W_{\min})·\mathrm{avail}` — VALIDATED against the waterline
# round's data (`m=16`: predicted `2.6\%`, measured `2.64\%`). At the prize
# (`m=128`, level `≥ 8`, window `[2^{203}, 2^{357}]`, avail `≈ 1`): `0.565` expected window primes
# per vector —**
# > **`≈ 43\%` of the entire ternary box carries a supercooled rung-8 prime. The wall does not claim
# > this mass is small — it is `2^{201}` vectors — it claims the mass NEVER CONDENSES: no single
# > prime-mode collects more than `1023` of it. The wall is the no-Bose-condensation principle of the
# > crystal's radiation field, stated over an exactly-computed carrier fraction.**
#
# **AND THE TENSOR SPLIT, which organizes every closure the program has proved: the archimedean data
# of `V` factors as RADIAL `×` ANGULAR — `(\log|V(ζ_b)|)_b ∈ ℝ^{64}` times `(\theta_b)_b ∈ T^{64}`.
# Every proved theorem is a statement about the radial factor (sparsity, polarized, flatness, unit
# window — all `\mathrm{Log}`-projections); every dead route died at the angular factor (signs,
# phases, `t=0`, cancellation); torsion units act purely angularly, free units act on both; and
# Thm 103's two phase sources ARE this split. The fold and lift are the LADDER OPERATORS of the
# tower — lift = creation (exactly `×2` on counts, Thm 127), fold = annihilation (alphabet-squaring,
# dissipative) — and `ζ_K = ∏_χ L(s,χ)` is the crystal's partition function, its Euler factors
# graded by level, while `F(z) = |G|(α+zβ)^m` is the coordinate-wise Euler product whose sole
# approximate point, `z = −1`, is the wall.**
#
# **BIT-GAIN 0.0000. Exact: the levels, the occupation law, the selection rules, the carrier
# fraction, the tensor split. Costume, and labelled: the Hamiltonian language. New target created:
# none — but two mysteries (roughness, deficit) now have two-line mechanisms, and the wall has its
# most physical exact form.**

*Round output. **[P]** proved, **[M]** measured (`experiments/spectral_lines.py`: `4·10^4` norms,
seventeen spectral lines). The synthesis round over orbits/primes/units/tensors/fold/zeta, as
directed; continues Thms 127–129 (the tower) and the roughness observation of
`ORCH_the_waterline.md`. No subagents used.*

---

## 1. Theorem 130 — the levels and their thermal occupation **[P]**

For odd `p`, the level `k = v_2(p−1)` is the exact depth to which `p` splits in the 2-power
cyclotomic tower (`p` totally split in `ℚ(ζ_{2^j}) ⟺ j ≤ k`). Dirichlet on the progressions
`p ≡ 1+2^k \bmod 2^{k+1}`:

> **`\Pr[\text{level} = k] = 2^{-k}`, exactly, `Σ_k 2^{-k} = 1`.** With `E_k = k\ln2` this is a
> Boltzmann distribution at temperature `1`. The recent engineered realizations of prime/zeta
> spectra in quantum systems (Hilbert–Pólya-inspired Hamiltonians, prime-spectrum potentials,
> cold-atom zeta measurements) BUILD systems whose spectra imitate the primes; the crystal is the
> converse and needs no engineering — the primes themselves occupy ITS spectrum, and the occupation
> law is a theorem.

The prize's primes are constrained to level `≥ 20`-ish (the FRI domain needs `2^{20+} \mid p−1`):
occupancy `2^{-20}` — **highly excited, rarely occupied: Rydberg states.** Everything the wall says,
it says about the thin hot tail of the crystal's thermal ensemble. (The waterline round's phase
column is the radial/size structure *within* one level; this round adds the occupancy *across*
levels — together: the spectrum.)

## 2. Theorem 131 — the selection rules **[P + M]**

For an odd prime `q` with residue degree `f_q = \mathrm{ord}_{2m}(q)` in `ℚ(ζ_{2m})`:
`v_q(\mathcal N(x)) = f_q·Σ_{\mathfrak q \mid q} v_{\mathfrak q}(x)` — so

> **`f_q \mid v_q(\mathcal N(v))` always (the selection rule), and
> `\Pr[q \mid \mathcal N] ≈ \dfrac{m/f_q}{q^{f_q}}` (the occupancy law: `m/f_q` primes above `q`,
> each hit with probability `q^{-f_q}`).**

**Measured** (`m=16`, conductor 32, `4·10^4` norms, all exponents recorded):

| `q` | level | `f_q` | observed `v_q` | rule | `\Pr[q\mid\mathcal N]` obs / pred | random-int `1/(q{-}1)` |
|---|---|---|---|---|---|---|
| 3 | 1 | 8 | `\{8\}` | ✔ | `0.00035` / `0.00030` | `0.500` |
| 7 | 1 | 4 | `\{4,8\}` | ✔ | `0.0016` / `0.0017` | `0.167` |
| 17 | 4 | 2 | `\{2,4\}` | ✔ | `0.0271` / `0.0277` | `0.0625` |
| 31 | 1 | 2 | `\{2,4\}` | ✔ | `0.0093` / `0.0083` | `0.0333` |
| 97 | 5 | 1 | `\{1,2,3,4\}` | ✔ | `0.153` / `0.165` | `0.0104` |
| 193 | 6 | 1 | `\{1,2,3\}` | ✔ | `0.082` / `0.083` | `0.0052` |
| 257 | 8 | 1 | `\{1,2,3\}` | ✔ | `0.059` / `0.062` | `0.0039` |

(Seventeen lines total, `17/17` rule-exact, occupancies within a few percent throughout; levels
2–3 primes like `5, 41` have `f = 8, 4` and were never observed at all — `q^{-f}` is below the
sample floor, as predicted.)

> **The roughness mechanism.** Random integers buy `q=3` at cost `\log_2 3` bits; the crystal only
> sells it in blocks `3^8` at `12.7` bits — a `1400×` occupancy depletion. Small primes priced out,
> the norm's mass flows to split (`f=1`, level `≥ 5`) primes: **the `97.7\%` prime-roughness of
> ternary norms, and hence the shape of the whole carrier phenomenon, is ramification theory and
> nothing else.** Also visible: the flat ground states' norms (`257^3·7681·…`) were built of the
> two most-occupied `f=1` lines — the "split-smoothness" of flat vectors is the selection rules
> seen from the other end.

## 3. Theorem 132 — the carrier law, and the wall as anti-condensation **[P + M-calibrated]**

First moment of the number of supercooled-window primes dividing `\mathcal N(v)`:
`m·(\text{level-}k_0\text{ density})·Σ_{p∈W}1/p·\mathrm{avail} =
m·2^{-(k_0-1)}·\ln\!\big(\tfrac{\log W_{\max}}{\log W_{\min}}\big)·\mathrm{avail}`.
**Calibration (the waterline data):** `m=16`, level `≥5`, window `[4.5·10^7, 6·10^8]`:
`16·2^{-4}·0.138·\mathrm{avail}(≈0.19) = 2.6\%` — measured `2.64\%`. **At the prize:** `m=128`,
level `≥8`, window `[2^{203}, 2^{357}]` (sub-phase B, avail `≈1`):
`128·2^{-7}·\ln(357/203) = 0.565` expected window primes per vector:

> **`≈ 43\%` of the ternary box — `2^{201}` vectors — carries a supercooled rung-8 prime.** The
> accident mass is not small; it is *distributed*: astronomically many prime-modes share it, at an
> average far below one orbit each. **The wall = no mode condenses: no single `p` collects `> 1023`
> vectors of a mass that half the box contributes to.** This is the program's old condensation
> language (R85/R86) returned as an exact statement with computed constants — and it makes precise
> why the wall is a statement about *fluctuations of an occupancy field*, not about scarcity.

## 4. The tensor split, the ladder, and zeta on the circle

- **Radial `⊗` angular.** `V(ζ_b) = e^{\ell_b}e^{iθ_b}`: the radial vector `\ell ∈ ℝ^{64}` and the
  angular vector `θ ∈ T^{64}`. Audit of the program: *every proved theorem is radial* — sparsity,
  polarized floor, flatness gates, annulus, unit window, selection rules are all functions of
  `|V(ζ)|`; *every dead route died angularly* — signs, carry parities, `t=0` resonance, cyclic
  sieving, sup-vs-RMS all needed the phases. Torsion units rotate only `θ`; free units translate
  `\ell` (the log-lattice) and scramble `θ`. Thm 103's two phase sources are this split seen from
  `W(t)`. **The wall lives in the angular factor, and the program owns the radial one** — which is
  the precise content of "ternary rigidity is the surviving question": re-entering the cube needs
  angular alignment that no radial theorem sees.
- **Ladder operators.** Lift `= a^†` (creation: exactly doubles counts, Thm 127), fold `= a`
  (annihilation: descends one rung, squares the alphabet — dissipative, which is why the tower has
  no bound states/solenoid accidents). The commutation ledger `N^{(k)} = 2N^{(k-1)} +
  N^{(k)}_{\text{prim}}` says each level's occupation = twice the level below plus freshly created
  quanta.
- **Zeta on the circle.** Two exact appearances, one per axis. *Across levels:*
  `ζ_K(s) = ∏_χ L(s,χ)` with Euler factors at `p` determined by `p`'s level — the crystal's
  partition function, organizing §1. *Within the critical rung:* `F(z) = Σ_c z^{ν(c)}|σ_c|` with
  model `|G|(α+zβ)^m` — a coordinate-wise Euler product over the orbit, exact to `1\%` on the whole
  circle except at the single point `z=−1` where its error is the wall (Thms 104–105). **The wall is
  the one non-Eulerian point of the crystal's circle zeta.** (Organizational, priced at zero bits,
  stated because the directive asked where the zeta lives: it lives twice, once per tensor factor.)

## 5. Standing

**BIT-GAIN 0.0000** on the wall.

**Proved [P]:** Thm 130 (exact Boltzmann occupation `2^{-k}` of the levels; the Rydberg reading of
prize primes); Thm 131's rule (`f_q \mid v_q(\mathcal N)`, ramification theory) and occupancy
formula; Thm 132's first-moment carrier formula.

**Measured [M]:** seventeen spectral lines, `17/17` rule-exact, occupancies to a few percent; the
carrier formula calibrated against last round's independent census (`2.6\%` vs `2.64\%`).

**Explained (two mysteries retired):** prime-roughness = selection-rule depletion of low levels;
the flat vectors' split-smooth norms = the same rules from the other end.

**Exact vs costume, labelled:** levels, occupation, selection rules, carrier fraction, tensor
split, ladder identities — exact. Hamiltonians, temperature, condensation — costume, but now
wrapped around exact constants (`43\%`, `1023`, `2^{-k}`).

**Not claimed:** any bound; that anti-condensation is provable by statistical-mechanics methods
(condensation questions are exactly as hard as their tails); that the atomic-physics literature's
engineered spectra bear technically on the wall (the resemblance is structural, and the arrow
points the other way: the crystal's spectroscopy consists of theorems).

**Method note.** The directive named a constellation — orbits, primes, units, tensors, fold, zeta,
energy levels — and the round's discipline was to solder each pair with an exact joint or label it
costume. The surprises were that the soldering produced working instruments: the selection rules
measured perfectly on the first attempt and retired the roughness mystery same-day, and the carrier
law turned out to be *calibrated by data the program had already collected* for another purpose.
The resulting picture is the program's most compact: a thermally occupied tower, radial theorems,
angular mystery, ladder-exact counts, one non-Eulerian point — and a wall that says a distributed
mass touching half the box never condenses onto a single Rydberg mode.
