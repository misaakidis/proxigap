# The two gases: ours is Wolf's, at reciprocal temperature — and that is why we
# have a crystal and he does not

*Adjudicating the Wolf link (`refs/DIGEST_wolf_1999_prime_gas.md`, paper now local).
**The word "gas" in `ACC.PHASE` turns out not to be a metaphor.** Reading the banked
break condition as a free energy is exact, it reproduces every banked number to three
decimals, it produces a partition function, it explains the two 233-bit statements of the
last two rounds as one excitation price, and it turns up a **typo in `ACC.PHASE`'s own
printed threshold**. It does not move the prize.*

Script `experiments/prime_gas_thermo.py`, data `notes/data_prime_gas_thermo.txt`.

---

## 1. Three gases, and which one is ours

| | **Julia primon gas** | **Wolf gap gas** | **`ACC.PHASE` gas (ours)** |
|---|---|---|---|
| atoms | primes | primes | error supports / cosets |
| energy | `E_n = ln p_n` | `E_n = p_{n+1}−p_n` (a **gap**) | `b = n(1−ρ−δ)` (a **gap**) |
| `Z` | `ζ(s)` | `1/(e^{2/ln N}−1)` = HO, `ℏω=4` | `Vol_q(r,n)/q^r` |
| `kT` | — | **`ln N`** (Wolf eq. after (10)) | **`1/ln q`** |
| phases | one | one | **two — gas and crystal** |

**Ours is a Wolf-type gap gas, not a primon gas.** The energy is a gap and the Boltzmann
weight is one factor of the alphabet per unit gap.

## 2. `ACC.PHASE`'s break condition *is* a free energy — exactly **[P]**

Banked, verbatim: break when `b·log₂|B| ≲ nH₂(δ) − 128`. Rearranged:

> `nH₂(δ) − b·log₂p ≳ 128`, i.e. **`S − βE ≳ 128`** with
> **`S = nH₂(δ)`** (positional entropy of the error support),
> **`E = b`** (one unit per forced agreement coordinate),
> **`β = 1/kT = log₂p`** (bits per unit energy).

Verified against every banked figure: solving `b = (nH₂(1−ρ−b/n) − 128)/log₂p` gives
**4157.8** at `log₂p = 252.15` (banked 4157); the crystal gap `n/u* = 4096` (banked
4096); and the phase boundary, solved independently, lands at **`log₂p* = 255.957`**
against the banked **255.955**.

## 3. Theorem 193 — the phase boundary is `log₂p = u*` **[P]**

Gas binds iff `b_gas > b_crystal`, i.e. `(nH₂(δ) − 128)/log₂p > n/u*`:

> **gas ⟺ `H₂(δ) > log₂(p)/u* + 128/n`.**

Since `H₂ → 1` at `ρ = 1/2` and `128/n = 2^{−13}`, this is `log₂ p < u*` to within a
part in `10^4`. **The field element must be exactly as wide as the comb's period for the
two mechanisms to tie**, and the flagship's `252.15 < 256` is the whole reason `ρ = 1/2`
is the gas rate.

> **CORRECTION [M].** `ACC.PHASE`'s note prints this threshold as
> *"the gas wins iff `H₂ > u* log₂(p)/n = 0.985`"*. The **number is right and the
> expression is not**: `u*·log₂p/n = 256·252.15/2^20 =` **0.0616**, whereas
> `log₂p/u* + 128/n =` **0.985083**. `u*` and `n` are transposed. Amended.

## 4. The partition function, and the two excitation prices **[P + M]**

The annealed coset count at radius `t = r − b` is `C(n,r−b)q^{−b}(1−1/q)^{r−b}`, so

> **`Z = Vol_q(r,n)/q^r = Σ_{b≥0} g(b)·q^{−b}(1−1/q)^{r−b}`,  `g(b) = C(n,r−b)`,**

with the **ground state `b = 0` sitting exactly at the capacity radius**. There are two
excitations and — this is where the script caught me conflating them — they cost
differently:

| excitation | energy | entropy | free energy | flagship |
|---|---|---|---|---|
| **zero-mode** — put a zero on one of the `r` support sites | `log₂q` | `log₂r` | `log₂q − log₂r` | **233** |
| **radial** — `b → b+1`, shrink the radius one grid point | `log₂q` | `log₂[C(n,r−b−1)/C(n,r−b)] ≈ 0` | `log₂q` | **252** |

Verified exactly: `−log₂(Z/g₀ − 1)` = 64.044 / 252.044 (n=64) and 64.003 / 252.003
(n=1024) — matching **`F_radial`**, not `F_zero`, to three decimals in 4/4 computable cells.

> **`F_zero = 233` is the one number behind all three of the last two rounds' results:**
> `ACC.COSETID`'s squeeze `2^{−233}` (`= r/q`), `ACC.SQUEEZEWIDTH`'s one-grid-point bound
> `2^{+233}`, and the "252:19 exchange rate". It is the cost of one zero mode.

**And `F_radial` is unsubsidised for a reason that is already banked.** `C(n,j)` is
*maximal, hence flat*, at `j = n/2`, so the radial move buys no positional entropy — the
same fact that makes `ρ = 1/2` the unique gas rate in `ACC.PHASE` (`H₂` maximal). **One
cause, two consequences.**

## 5. Why Wolf has one phase and we have two

Energy is an integer gap in both, so `kT` is dimensionless in both and they are directly
comparable — with no need to fix any correspondence between `N` and `q`:

> **Wolf: `kT = ln N > 1` for every `N > e`.  Ours: `kT = 1/ln q < 1` for every `q > e`.**
> **The two gases sit on opposite sides of unit temperature, always.**

At `N ∼ q` the numbers are `kT = 174.7` versus `kT = 0.0057`. A gas that hot cannot order:
Wolf's `Z` is a free oscillator, his cutoff `G(N) = ln²N` contributes a negligible `1/N`,
and there is no ordered competitor anywhere in his paper. **Ours is frozen**, its cutoff
(`b = 0`, capacity) is where *all* the exactness lives — Thm 191 is a statement about the
ground state and nothing else — and an ordered phase, the comb, competes to within
`4157` vs `4096`, i.e. **1.5%**. *The flagship sits 1.5% from a first-order phase
boundary*, which is a sharper way to say what `ACC.PHASE` says.

## 6. Standing

**Proved [P]:** the free-energy reading of the break condition; Thm 193 (`gas ⟺
H₂ > log₂p/u* + 128/n`, i.e. the boundary is `log₂p = u*`); the partition function
`Z = Vol_q(r,n)/q^r` with `g(b) = C(n,r−b)`; the two excitation prices and their identification
with the banked 233 and 252.

**Measured [M]:** `b_gas = 4157.8` vs banked 4157; `b_cry = 4096`; boundary `255.957` vs
banked `255.955`; `−log₂(Z/g₀−1)` matching `F_radial` to 3 dp in 4/4 cells.

**Corrected [C]:** `ACC.PHASE`'s printed threshold expression (`u*` and `n` transposed;
the value 0.985 was right).

**Not claimed.** That this moves the prize — **it does not; bit-gain zero.** That our gas
is Julia's primon gas (it is not — different energy). That Wolf's Lee–Yang material
applies here (it belongs to Knauf's `ζ(β−1)/ζ(β)`, a different partition function).
That "1.5% from a phase boundary" is a *stability* statement — it is a statement about
where two upper-bound mechanisms cross, not about the truth.

**Registered, not claimed — the one falsifiable thing this link suggests.**
`Z(x) = Σ_{b} C(n,r−b)x^b` is a polynomial of degree `r` in `x = 1/q`. **Lee–Yang asks
where its complex zeros go, and whether they pinch the positive real axis near
`x = 2^{−256}`** — i.e. whether `ACC.PHASE`'s `log₂p = u*` boundary is visible as a
zero of a single partition function rather than as a crossing of two mechanisms. It
almost certainly is not (a first-order crossing of two free energies needs the *combined*
`Z`, and `Z` above is positive for all real `x > 0`), but the question is cheap, precise,
and would either kill the thermodynamic reading's last unearned suggestion or produce
the first genuine analytic object on this side. Not run.
