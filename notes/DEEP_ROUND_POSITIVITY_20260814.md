# THE POSITIVITY FLOOR: the accident spectrum splits into analysis and arithmetic — and both Fermat primes are flat
**2026-08-14.** Deep reasoning round. Working through Shape III's transfer operator analytically
before building anything, the Fourier identity yielded a theorem that reorganizes the entire
accident spectrum — one the program should have seen weeks ago, hiding in the `t = 0` term. It
is proved below, verified against all three closed spectra, and its predicted frequency profile
was measured this round (`experiments/spectral_profile_20260814.py`,
`notes/data_spectral_profile.txt`) with every prediction landing exactly, plus one unpredicted
discovery. HANDOFF untouched.

---

## 1. The theorem (proved; one line, once seen)

The exact identity at `D = 1` factors over antipodal pairs, and every factor is a square:

> `W(M,1,p) = (1/p) Σ_t S(t)`, where `S(t) := Π_{c<M/2} 4cos²(2πt x_c/p) ≥ 0` and `S(0) = 2^M`.

Since all terms are nonnegative:

> **Positivity floor.** `W(M,1,p) ≥ 2^M / p`. Hence **every split prime `p < 2^M/char0(M) =
> 2^{M/2}` is an accident by analysis alone** — no ideals, no norms, no arithmetic — with
> `A(p) ≥ ⌈2^M/p⌉ − 2^{M/2}`.

**The spectrum therefore splits into two sectors with different causes:**
- **FORCED sector** (`p < 2^{M/2}`): *every* split prime, unconditionally. At `M = 16` this is
  exactly `{17, 97, 113, 193, 241}` — five of the eleven, all below 256 — and the first
  possible clean prime is the first prime above the edge: **257, which is clean.** ✓
- **SPORADIC sector** (`p > 2^{M/2}`): the arithmetic accidents proper — at `M = 16` exactly
  `{337, 353, 401, 433, 577, 881}`, governed by the Liouville/flatness machinery.

Re-checked at all three closed cells: `M = 8` — the floor edge is `2⁴ = 16` and the least
admissible prime is 17, so the forced sector is *empty*, and the sporadic sector is empty by the
norm bound: the double-barreled reason for the empty spectrum. `M = 32` — every split prime
below `2^{16} = 65536` is forced (thousands of them; the closed spectrum's small half), and the
sporadic sector is the part the audit genuinely had to work for.

## 2. p = 17 resolved to the last digit — and the Fermat pair

The floor predicts `W(17) ≥ ⌈65536/17⌉ = 3856`; measured `W(17) = 3856` — **exact equality**.
The mechanism: `F_17^×` is a *single* `μ16`-orbit of frequencies, `S` is constant on orbits
(multiplying `t` by a domain element permutes the factors), so the sum rule forces `S(t) = 1`
for every `t ≠ 0` — verified: `min S = max S = 1.000000`. The season-long `A(17) = 3600` anomaly
is finished: p = 17 is **the perfectly flat case**, sitting exactly on the analytic floor, its
excess entirely Perron leakage, no arithmetic content at all.

**The unpredicted discovery: 257 is also exactly flat** — `S(t) = 1.000000` at *all* 256
nontrivial frequencies, making `W(257) = (2^16 + 256)/257 = 256` exactly. So **both Fermat
primes in range are flat** (`17 = 2⁴+1` forced-and-flat below the edge; `257 = 2⁸+1`
clean-and-flat just above it), which is the Gauss-sum shape: for these primes `F_p^×` is a
2-group and the orbit products telescope. Conjectured identity (measured to machine precision,
not yet proved): for Fermat `p`, `Π_{x∈μ_M}(1 + ζ_p^{2tx}) = 1` for all `t ≠ 0` — likely
provable from the coset factorization of `Π_{u∈F_p^×}(1 + ζ_p^u) = 1`; a short-proof target.

## 3. The diffraction frame, and where the sporadic excess lives

`S(t)` is the Fourier transform of the signed-sum value distribution — **the diffraction pattern
of the value cloud** — and it is more than a real number: the full-orbit product identity
`S(t) = Π_{x∈μ_M} 2cos(2πtx/p) = Π_{x∈μ_M}(1 + ζ_p^{2tx})` exhibits each `S(t)` as an
**algebraic integer** in a subfield of `ℚ(ζ_p)`, Galois-equivariantly (`σ_a S(t) = S(at)`), with
`Σ_t S(t) = pW − 2^M` the rational trace. The resonances are themselves arithmetic objects, so
the bimetric/height machinery applies *to the frequency side too* — the spectral picture and the
Liouville picture are the same picture in dual coordinates.

**Measured localization (the round's fork):** the sum rule fixes the exact sporadic excess
`Σ_{t≠0}S − (p·2^{M/2} − 2^M) = p·A(p)`. Covering that excess by the largest `S`-values needs:

| sector | prime | #top-t needed | reading |
|---|---|---|---|
| forced | 97, 241 | 97, 241 (≈ all of them) | **bulk** — the floor is a diffuse analytic effect |
| sporadic | 337, 433, 577, 881 | **13, 13, 18, 6** | **≈ one `μ16`-orbit pack** — localized resonances |

The qualitative split is clean: forced accidents are bulk, sporadic accidents are carried by
about one resonant orbit. **Honest caveat:** clean primes also carry large top orbits (max `S`
2000–3200 at 449/641/929) *inside* their baseline — a big peak alone is not an accident
signature; the accident is the integer excess of the *full sum*, to which the top orbit
contributes. The right refined statement is distributional (the sporadic `S`-profile is the
clean profile plus one displaced orbit), and testing it needs matched-pair profile comparisons —
registered below, not claimed.

## 4. What this does to the architecture

- **Shape III is real and now quantitative.** The transfer operator exists concretely (the
  antipodal convolution walk; `S(t)` are its character eigenvalue-products), the Perron mass is
  the floor, "clean" is the exact statement that the bulk cancels the Perron excess to the
  integer (`W = char0` ⟺ the sum rule closes with zero surplus), and the two accident causes
  are now *different spectral phenomena*: Perron leakage (small `p`, analytic, dense) versus
  orbit resonances (large `p`, arithmetic, finite). The prize-relevant sector is only the
  second: **the arithmetic content of the whole D=1 problem is six primes at `M=16`.**
- **The audits get cheaper conceptually.** Forced-sector primes need no norm catalogue — one
  inequality certifies them all; the catalogue's real work was always the sporadic tail.
- **The impurity-band picture sharpens into a theorem.** Density 1 below the edge, Lifshitz
  tail above — the measured per-octave density table was this theorem's shadow (density 0.667
  in the first octave above the edge, decaying to zero).
- **Fermat-prime flatness** is a new exact structure worth its own short proof: the two flat
  primes bracket the floor edge, and flatness = the extremal case of the gap statement.

## 5. Registered next experiments (not run)

1. **Matched-pair profile comparison** (sporadic 433 vs clean 449; 881 vs 929): full
   `S`-distribution overlay; prediction — identical bulk, one displaced orbit at the sporadic
   prime whose displacement equals `pA/16` per frequency.
2. **Coefficient-compression test** (Shape IV, sharpened by this round): fold-compression must
   act on *coefficients*, not witness positions — compress a line toward fibre-constancy
   (copy lower-fibre values to partners) and compare exact bad-slope counts before/after on
   exp6's engine. Prediction from the rigidity dichotomy: monotone for near-extremal lines,
   destructive for sporadic badness of generic lines.
3. **Fermat flatness proof** — the coset factorization argument; likely an afternoon.

## 6. Fences

The positivity floor and its sector split are proved (one line from the pair factorization) and
verified against every closed spectrum; the `p = 17` and `p = 257` flatness are measured to
machine precision with the general Fermat identity conjectured, not proved. The localization
reading in §3 is qualitative (index ≈ one orbit vs ≈ all frequencies) with the distributional
refinement open. Nothing here changes the prize's status; it changes the *shape of what remains*:
after this round, the D=1 problem's non-analytic content at `M = 16` is exactly six primes and
one conjectured Gauss-sum identity. HANDOFF untouched per instruction.
