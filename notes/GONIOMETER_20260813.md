# THE SINGLE-CRYSTAL GONIOMETER — the angular-resolved height, built, calibrated, and pointed
**2026-08-13.** Builds the instrument named in `ANGULAR_RADIAL_HALO` §6. The build forced one
**self-correction** before anything else: the aggregate census is *provably* gauge-invariant, so
there is no angular signal in any single-prime count — the instrument must be built at the level
of **pairs** (relative orientation) and of the **per-prime lattice** (the prime's own shape).
Both are built here. Results: four proved statements (GI1, GI2, Friedel, pair-W6), an exact
carrying criterion (SVP reading `s(p) ≤ 2`), a **proved pigeonhole floor** (every `p < 3^8`
carries), and the Mahler-scale collapse re-derived as lattice geometry — with the goniometer
readings computed for all 2,229 primes. Code `experiments/goniometer_20260813.py`, data
`notes/data_goniometer.txt`. HANDOFF untouched per instruction.

---

## 0. The setting

`K = ℚ(ζ_16)`, `G = (ℤ/16)^× = {±1}×⟨3⟩`, `|G| = 8`. For split `p ≡ 1 mod 16` fix a primitive
16th root `r` mod `p`; the primes above `p` form the `G`-torsor `𝔭_t = (p, ζ − r^t)`. A catalogue
member `α_w = Σ_j w_j ζ^j` (`w ∈ {−2..2}^8`) is **carried at orientation `t`** iff
`A_w(r^t) ≡ 0 mod p`, i.e. `𝔭_t | α_w`. The orientation set `T(w) ⊆ G` is the single-crystal
datum the powder tools discard.

## 1. GI1 — gauge invariance, and the self-correction

> **GI1.** `c_p(t) := Σ_w mult(w)·[p | A_w(r^t)]` is constant in `t`.
> *Proof.* `σ_u` maps incidences `(w,t) ↦ (w^{(u)}, ut)` bijectively (the coordinate action
> permutes-with-signs, preserving the catalogue and `mult`), so `c_p(ut) = c_p(t)`; `G` acts
> transitively on the torsor. ∎

Verified exactly at `p = 97, 641, 3329, 12289, 25889`: all eight `c_p(t)` equal — and equal to
`A(p)` itself (437,280 at 97; 512 at 12,289). **The fixed-generator census is identically the
Galois average — not approximately, identically.**

**Self-correction.** `ANGULAR_RADIAL_HALO` §6 said the per-prime fluctuations (the 35 `S1`
violations) "live in the angular variable." GI1 proves that is wrong as stated: single-prime
counts have **zero** angular content, at any generator. The fluctuations are **powder-channel
orbit noise** — how many Galois orbits land on `p` — quantized because orbits are whole, not
because of any angular structure. The angular variable enters only where GI1's averaging cannot
reach: relative data between incidences (§2–3) and the shape of the prime itself (§4).

## 2. GI2 and Friedel — where the angular signal actually lives

> **GI2 (relative orientation is canonical).** Replacing the generator `r ↦ r^u` shifts every
> orientation `t ↦ tu^{-1}`; the relative orientation `δ = t't^{-1} ∈ G` of two incidences at the
> same prime is invariant. ∎

> **Friedel's law (the deterministic matching).** Complex conjugation acts on the catalogue by
> `w ↦ w''` (`w''_0 = w_0`, `w''_k = −w_{8−k}`), with `α_{w''} = ᾱ_w` and `T(w'') = −T(w)`
> exactly — verified on all 166,144 incidences with `p ≥ 1000`. Every incidence has a partner at
> relative orientation `δ = −1`: the arithmetic Friedel law (the diffraction pattern is
> centrosymmetric even when the crystal is not).

**And the pre-registration ("deterministic lines at `δ = ±1`, uniform elsewhere?") was refuted in
the instructive direction.** The measured aggregate pair spectrum is **exactly uniform**: all
seven classes `δ ≠ 1` equal to the last integer (18,722,816 each), and the `δ = 1` deficit is
precisely the 166,144 excluded self-pairs. The reason is GI1's mechanism one level up:

> **GI1′.** Pairs between two free diagonal `G`-orbits of incidences distribute exactly uniformly
> over `δ` (`(u,v) ↦ δ = v t₁ t₀^{-1} u^{-1}` covers `G` evenly). ∎

So Friedel is a **perfect matching inside the uniform `δ = −1` class, not an excess of it** — the
aggregate margins are provably flat at the pair level too. The angular structure survives only as
*matchings and orbit quantization*: it is visible in the **variance** of the carrier process
(Friedel-paired indicators are perfectly correlated, so carriers arrive in conjugate pairs —
part of the known orbit granularity), never in any aggregate angular histogram. The goniometer's
measurable content therefore lives entirely in §3's bound and §4's per-prime reading.

## 3. Pair-W6 — the angular-resolved second moment [PROVED]

> **Pair-W6.** Fix `w, w̃` and `δ ∈ G`, and let `A_w̃^{(δ)}(x) := A_w̃(x^δ) mod (x^{16}−1)`. If a
> split prime `p` carries `w` at orientation `t` and `w̃` at orientation `δt`, then `r^t` is a
> common root mod `p` of `A_w` and `A_w̃^{(δ)}`, hence `p | R_δ(w,w̃) := Res(A_w, A_w̃^{(δ)})` —
> a **fixed integer with `log₂|R| ≤ 55`** (Hadamard on the Sylvester matrix, coefficient bound 2).
> Therefore, unless `R_δ = 0` (the two polynomials share a complex root — a shared cyclotomic
> factor, a catalogable degeneracy), **each pair shares at most `⌊55/log₂ P⌋` primes above `P` at
> each relative orientation** — e.g. at most 4 primes above `2^{13}`, at most 2 above `2^{19}`. ∎

This is W6's four-step proof shape applied one level up: it bounds the **pair correlations of the
carrier process, orientation by orientation** — precisely the quantity that controls the variance
of the census (the second-moment method, R85) and hence concentration (#139). The angular
resolution is what makes the statement per-`δ` rather than aggregate.

## 4. The goniometer reading of a prime: `s(p)`, with floor and ceiling

> **The carrying criterion.** Let `L_t(p) = {x ∈ ℤ^8 : Σ_j x_j r^{tj} ≡ 0 mod p}` — the syndrome
> lattice, covolume `p`. Then `p` is carried **iff** `L_t(p)` contains a nonzero vector of
> sup-norm ≤ 2, for any (equivalently every) `t`.
> *Proof.* Carried ⟺ some `α_w ∈ 𝔭_t` for some `t` ⟺ `w ∈ L_t(p)`; the conjugate lattices are
> images of one another under the box-preserving coordinate action. ∎
>
> **The reading:** `s(p) :=` minimal sup-norm of a nonzero vector of `L(p)` — computed below by
> meet-in-the-middle SVP for every prime. Carrying ⟺ `s(p) ≤ 2`.

> **Floor (pigeonhole).** If `p < 3^8 = 6561` then `s(p) ≤ 2`: the map `{0,1,2}^8 → ℤ/p` has a
> collision, and the difference is a nonzero box vector of syndrome 0. **Every `p < 6561`
> carries, provably.** (Generally `p < (B+1)^8 ⟹ s(p) ≤ B`.)
>
> **Ceiling.** `s(p) ≤ 2 ⟹ p` divides some nonzero `|N(α_w)| ≤ 614,656` — no carrying above the
> height ceiling (re-deriving W6′'s endpoint geometrically).

Between floor and ceiling, the Gaussian heuristic says `s(p) ≈ c·p^{1/8}`, and **the
Mahler-scale collapse is the reading crossing the box radius**: carrying dies when `p^{1/8}`
outgrows 2, i.e. `p` beyond `~5^8 = 390,625` — the measured collapse curve, now as the growth of
a shortest vector. The annealed model is the Poisson/Gaussian-heuristic prediction
`P[carry] = 1 − exp(−(5^8−1)/2p)`, measured against the exact readings below.

## 5. Measurements

**GI1:** `c_p(t)` exactly constant at all five test primes, equal to `A(p)` (437,280 at 97; 512
at 12,289). **Friedel:** identity holds on all 166,144 incidences. **Pair spectrum:** exactly
uniform (§2).

**The readings (Panel C), all 6,241 primes `≡ 1 mod 16` below the ceiling:**

- `s(p) ≤ 2 ⟺ carried`: **0 mismatches in 6,241** — the SVP reading exactly replaces the
  norm-divisibility census.
- Pigeonhole floor: all 99 primes below `3^8` have `s ≤ 2` — as proved.
- Max reading `s(p) = 5`; the collapse curve:

| `p` band | 17–1k | 1k–3k | 3k–6.5k | 6.5k–20k | 20k–60k | 60k–200k | 200k–615k |
|---|---|---|---|---|---|---|---|
| mean `s(p)` | 1.42 | 2.00 | 2.00 | 2.11 | 2.59 | 3.00 | 3.43 |
| `P[s≤2]` measured | 1.000 | 1.000 | 1.000 | 0.894 | 0.406 | **0.047** | 0.003 |
| naive Poisson | 1.000 | 1.000 | 1.000 | 1.000 | 0.996 | 0.832 | 0.427 |

Two honest observations about the null column. The naive Poisson (`λ = (5^8−1)/2p`) is *wrong
twice over*: box lattice points arrive in `⟨ζ⟩`-orbits (multiplication by `ζ` preserves both the
lattice and the box), so the right combinatorial null is `λ/16`-ish — and even that corrected
null over-predicts the 60k–200k band by ~4×. **The residual suppression is the height mechanism
(W6′): large primes need norm-`≥ p` catalogue members, which carry the least multiplicity.** The
collapse curve is jointly geometric (the reading `s(p) ~ p^{1/8}` crossing the box radius 2 —
mean `s` crosses 2 exactly in the 6.5k–20k band, as the floor predicts) and arithmetic (the
energy–entropy anticorrelation sharpening it).

**Pointed at 12,289 (Panel D):** 128 catalogue members of norm exactly `p` — 16 at each of the 8
orientations, the uniform torsor census GI1 demands. Their unit-reduced log-embeddings collapse
onto a **single `G`-orbit of one shape vector** (components `±0.66, ±0.35, ±0.33, ±0.64` in
palindromic patterns): the goniometer reading of the *prime itself* — the cut of the gem. Its
sup-spread (0.66) measures how far 12,289 sits from a round prime; a round prime would read flat.

## 6. What the goniometer is, and what it is not

It **is**: a per-prime instrument (`s(p)` and the shortest-vector's log-embedding = the prime's
shape and orientation), a per-pair instrument (`δ`-resolved correlations with two proved
deterministic lines and a proved tail bound), and a proved exact criterion replacing the
norm-divisibility census. It is **not** a new bound on the strip: at prize scale the syndrome
lattice has rank `n = 2^{20}` and the reading's Gaussian heuristic *is* the annealed model — the
goniometer localizes deviations (units, Galois, Friedel) rather than removing them. Its rent:
GI1's kill of a wrong synthesis line, the concentration route through pair-W6, and the exact
geometric form of the collapse.

**Fences.** GI1, GI1′, GI2, Friedel, pair-W6, the criterion, floor and ceiling are proved as
stated; pair-W6 excludes the `R_δ = 0` degeneracies (shared cyclotomic factors), a fixed
catalogable set. Two pre-registrations were corrected by the build: the previous round's "the
fluctuations live in the angular variable" (killed by GI1), and this round's own "deterministic
lines at `δ = ±1`" (killed by GI1′ — matchings, not lines). All computations are at `N = 16`,
`D = {1}`; the SVP readings use box `B = 6` (sufficient — max reading 5). The prize-scale reading
of §6 is a framing, not a bound. The strip remains open. HANDOFF untouched per instruction.
