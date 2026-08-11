# THE DARK LEG, LIT: the third Galois descent run in full — a rigidity theorem, an exact asymmetry
# ledger, a parity lock, a measured quantization the theory did not predict, and the proof that the
# trident is invisible to the binary engine. **Theorem 66 (dark-leg rigidity, [P+M]): the twisted
# autocorrelations of an accident cannot all vanish — `E₋ := Σ_{k≠0}Ã_k² ≥ 1` — because `Ã_k ≡ 0 (k≠0)`
# forces `v·σ₃(v) = w₊−w₋ ∈ ℤ`, hence `Norm(v) = |w₊−w₋|^{m/2}` and `p ≤ m`. Twin of Thm 48, on the leg
# that had never been used. Measured: the floor holds with big slack (min `E₋ = 10` at `p=97`, `42` at
# `353`).** **Theorem 67 (the mirror-asymmetry ledger, [P+M], verified to machine precision on every
# accident):** `½·Σ_i (s_i − s_{ī})² = m·(4w₊w₋ + E₊ − E₋)` — the spectrum's mirror asymmetry is EXACTLY
# the even/odd weight product plus the difference of the two roughness energies. **Parity lock:
# `Ã_k ≡ A_k (mod 2)` coefficient-wise, so `E₊ ≡ E₋ (mod 2)` (verified on every accident) — hence the
# asymmetry is quantized in units of `2m`. MEASURED SURPRISE: the minimum asymmetry over all accidents is
# EXACTLY `32 = 4m` at both primes — a quantized floor two steps above zero that no current theorem
# predicts. Registered as this round's forward prediction: accidents satisfy `4w₊w₋ + E₊ − E₋ ≥ 4`.**
# **Theorem 68 (the chirality current, [P]): with `E_i = e(ψ_i²), O_i = o(ψ_i²)` the fold channels,**
# `s_i + s_{ī} = 2(|E_i|²+|O_i|²)`, `s_i − s_{ī} = 4\,\mathrm{Re}(ψ_iO_i\bar E_i)`,
# `\mathrm{Re}\,t_i = |E_i|² − |O_i|²`, `\mathrm{Im}\,t_i = 2\,\mathrm{Im}(ψ_iO_i\bar E_i)` — **the dark
# leg's spectrum is the chirality current between the even and odd fold channels; equivalently `s⁻` is
# the CROSS-CORRELATION of the accident with its mirror — the accident of the PAIRED prime `𝔭_{−ω}`.
# The unused leg measures inter-prime correlation. `Ã_0 = w₊ − w₋` [P+M].** **Theorem 69 (the 2-adic
# collapse, [P+M]): `σ₁ = \mathrm{id}` mod 2 exactly, and `σ₂, σ₃ ≡ \mathrm{id}` mod `(2, (x+1)²)` — the
# entire Klein four-group is infinitesimally trivial at the prime 2. The trident is INVISIBLE to the
# `𝔽₂`-fiber. Consequence: the binary engine (parity law, carries, submask machinery — P4) and the
# trident constrain COMPLEMENTARY sectors of the crystal — which is exactly why the binary toolkit closed
# maximality yet never touched the accident channel. The program's historical bifurcation is a theorem.**
#
# **BIT-GAIN 0.0000. Two rigidity axes now lit, one exact ledger connecting them, one measured quantum
# (`4m`) awaiting explanation, and the binary/trident complementarity proved.**

*Round output. **[P]** proved, **[M]** verified (`experiments/dark_leg.py`, `u = 16`, `p ∈ {97, 353}`,
every accident: `A_0 = w` and `Ã_0 = w₊−w₋` exact; `E₋ ≥ 1`; parity `E₊ ≡ E₋` mod 2; ledger identity to
`10^{−6}`; collapse checks). Free-exploration round following `ORCH_the_trident.md`'s staging: run the
Thm-48-style integrality argument down the dark leg and price the joint rigidity.*

---

## 1. Theorem 66 — dark-leg rigidity **[P + M]**

Let `v` be an accident, `s⁻ = v·σ₃(v)` with integer coefficients `Ã_k` (twisted autocorrelations),
`Ã_0 = w₊ − w₋` (proved below). Suppose `Ã_k = 0` for all `k ≠ 0`. Then `v·σ₃(v) = Ã_0 ∈ ℤ`, so taking
norms, `\mathrm{Norm}(v)² = Ã_0^m`, i.e. `\mathrm{Norm}(v) = |w₊−w₋|^{m/2}` (and `Ã_0 ≠ 0` since
`\mathrm{Norm}(v) ≠ 0`). Then `p ∣ \mathrm{Norm}(v) ⟹ p ∣ |w₊−w₋| ≤ m` — impossible for `p > m`. ∎

> **`E₋ ≥ 1`: no accident has flat twisted spectrum.** The dark leg carries the same integrality
> rigidity as the spectral leg (Thm 48), by the same one-line mechanism. Measured minima `10` and `42` —
> the truth sits well above the proved floor, consistent with the pattern that every rigidity floor this
> program proves is respected with slack.

## 2. Theorem 67 — the mirror-asymmetry ledger, the parity lock, and the measured quantum **[P + M]**

Parseval on the two shadow vectors (`ī` = the mirror pairing `ψ_{ī} = −ψ_i` on spectrum indices):

- `Σ_i s_i² = m(w² + E₊)` and `Σ_i s_i s_{ī} = m((w₊−w₋)² + E₋)`, whence, since
  `w² − (w₊−w₋)² = 4w₊w₋`:

> **`\tfrac12 Σ_i (s_i − s_{ī})² = m\,(4w₊w₋ + E₊ − E₋)`.** *(Verified to machine precision on all 96
> accidents across both primes.)*

- **Parity lock:** `Ã_k = Σ_j (−1)^j v_j v_{j+k}(±) ≡ Σ_j v_j v_{j+k}(±) = A_k \pmod 2`, and `n² ≡ n`
  mod 2, so **`E₊ ≡ E₋ \pmod 2`** (verified on every accident). Since `4w₊w₋` is even, the asymmetry is
  **quantized in units of `2m`**.
- **The measured quantum:** the minimum asymmetry over all accidents is **exactly `32 = 4m`, at both
  primes** — two quanta above zero. No current theorem forces this; mirror-symmetric accidents
  (`asym = 0`) are not yet excluded by proof (the algebra reduces the symmetric case to the anti-fixed
  condition `σ₂(g) = −g` for `g = x\,o(x²)σ₂(e(x²))`, which is consistent as algebra). **Registered
  forward prediction: every accident satisfies `4w₊w₋ + E₊ − E₋ ≥ 4`** — testable at other primes and
  at `u = 32`. What IS proved at the edges: no purely-even accident (Thm 63) and — new, by the mirror —
  **no purely-odd accident** (`e = 0` forces a half-rung accident, dead by the tower cut).

## 3. Theorem 68 — the chirality current **[P]**

Write `v(ψ) = E + ψO`, `v(−ψ) = E − ψO` with `E_i = e(ψ_i²)`, `O_i = o(ψ_i²)` the fold channels. Then
`t_i := σ_i(s⁻) = v(ψ_i)\overline{v(−ψ_i)}` and, in four exact lines:

> `s_i + s_{ī} = 2(|E_i|² + |O_i|²)`  (total channel energy)
> `s_i − s_{ī} = 4\,\mathrm{Re}(ψ_i O_i \bar E_i)`  (interference)
> `\mathrm{Re}\,t_i = |E_i|² − |O_i|²`  (**chirality current**)
> `\mathrm{Im}\,t_i = 2\,\mathrm{Im}(ψ_i O_i \bar E_i)`

The four spectral observables of the trident are the components of the single pair
`(|E|², |O|², ψO\bar E)`. Two readings:

- **The dark leg is the chirality current:** its real part measures, root by root, the imbalance
  between the even and odd fold channels; its zeroth coefficient is the global imbalance `w₊ − w₋`.
- **The dark leg is inter-prime correlation:** `s⁻ = v ⋆ v̌` is the cross-correlation of `v` with its
  mirror — and by Thm 63 the mirror IS the accident of the paired prime `𝔭_{−ω}`. The unused descent
  measures how the two paired primes' accidents see each other. The spectral leg (`s⁺`) is
  self-correlation; the dark leg is the correlation *across the odd-coset pair*.

## 4. Theorem 69 — the 2-adic collapse: the trident and the binary engine are complementary **[P + M]**

Mod 2, `−1 = 1`, so `σ_1 = \mathrm{id}` exactly on the `𝔽₂`-fiber `𝔽₂[x]/(x+1)^m`. For `σ_2`
(`x ↦ x^{−1}`): on monomials, `σ_2(x^j) − x^j ≡ x^j(x^{m−2j}+1) \pmod 2`, and `(x+1)² ∣ x^k+1` in
`𝔽₂[x]` iff `k` is even — always true here (`m` even). Hence (verified for every `j`):

> **`σ_1 = \mathrm{id} \pmod 2` and `σ_2, σ_3 ≡ \mathrm{id} \pmod{(2, (x+1)²)}` — the Klein four-group
> acts infinitesimally trivially at the prime 2. The trident does not exist on the binary fiber.**

Consequence, stated as the program's own history: the binary engine (residue field `𝔽₂`, parity law,
carry principle, submask inversion — principle P4) closed the maximality half; the trident structures
the accident half; and this theorem shows the two toolkits act on **complementary sectors** — the
`𝔽₂`-fiber cannot see the three-fold Galois structure, and the trident's shadows only separate away
from 2. The bifurcation of the program into a binary/algebraic half (closed) and an odd/archimedean
half (open) was not a choice of emphasis; it is forced by the arithmetic of the crystal at the prime 2.

## 5. Standing

**BIT-GAIN 0.0000.** No bound moves.

**Proved [P]:** Thm 66 (`E₋ ≥ 1`); Thm 67's ledger identity and parity lock (`E₊ ≡ E₋` mod 2, asymmetry
quantized in `2m`); no purely-odd accidents; Thm 68 (the four-line chirality decomposition; `Ã_0 =
w₊−w₋`; dark leg = cross-correlation across the odd-coset pair); Thm 69 (2-adic collapse and the
complementarity of the binary engine and the trident).

**Measured [M]:** all identities exact on 96 accidents at two primes; `E₋` floor respected with slack
(min 10, 42); **min asymmetry exactly `4m = 32` at both primes** — the quantum.

**Registered prediction:** `4w₊w₋ + E₊ − E₋ ≥ 4` for every accident (equivalently asymmetry `≥ 4m`) —
to be tested at more primes and at `u = 32`; a proof would be the first statement forcing accidents
*away* from mirror symmetry, i.e. forcing genuine interference between the fold channels.

**Not claimed:** that either rigidity floor (or both jointly) moves the weight window or the count (the
joint tightening of the AM–GM floor remains quantitatively negligible — priced honestly in the
valuation-ladder tradition); that mirror-symmetric accidents are impossible (only unobserved); any
consequence yet of the chirality-current reading beyond its exactness.

**Method note.** The free round chose the door the last round built: the dark leg lit up under the same
integrality lamp that lit the spectral leg (one line, same mechanism — a good sign the trident is the
right organization), the ledger connecting the legs came out exact rather than approximate, and the
measurement — as has become the program's habit — returned one thing no theorem asked for: a quantized
asymmetry floor at `4m`, sitting two quanta above the provable. The pattern of this program is now
itself data: every floor it proves, the crystal respects with room to spare. The gap between proved
floors and measured floors is where the remaining mathematics lives.
