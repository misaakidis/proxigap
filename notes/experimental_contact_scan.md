# Experimental contact: what has already been measured, and what has not

Scan of 2026-08-01, prompted by "have scientists experimented on this with a frequency
comb? can we devise an experiment?"  The answer is **closer to yes than expected on three
counts, empty on one, and the best available experiment is not the one I proposed.**

`[VOCAB]` **A citation is not an audit** (R108). Everything here is *located*; nothing is
verified by us except where marked. **BIT-GAIN ON `harith`: ZERO.**

---

## 1. THE GAUSS SUM HAS BEEN PHYSICALLY REALISED — INCLUDING ON A PULSE TRAIN

Four independent experimental realisations, ~2007–2008, all motivated by factoring:

| platform | reference | what was done |
|---|---|---|
| liquid-state NMR | Mehring, Müller, Averbukh, Merkel, Schleich, *PRL* **98**, 120502 (2007) | modified CPMG on 400 MHz protons; **N = 157573 = 13·17·23·31** factored physically |
| NMR, independent group | Mahesh, Rajendran, Peng, Suter, *PRA* **75**, 062303 (2007) | Schleich not a co-author; N = 16637, 52882363 |
| cold atoms | Gilowski et al., *PRL* **100**, 030201 (2008) | ⁸⁷Rb Ramsey interferometer, Raman pulses; **N = 263193** |
| **shaped femtosecond pulse train** | **Bigourd, Chatel, Schleich, Girard, *PRL* 100, 030202 (2008)** | **Ti:Sapphire pulse shaper; the DC Fourier component of the phase-shifted pulse train *is* the complex Gauss sum, by classical multipath interference.** N = 105, 15251, 19043 |

The last row is the direct answer to the question asked. **A shaped pulse train is a comb,
and its DC Fourier component reproducing the Gauss sum is exactly `p₀` of a
quadratically-phased configuration on `μ_n`.** The structure has been in a lab, in optics,
on a comb.

### The precise gap, and it is measurable

* **`√n` was never measured as an amplitude.** In all four experiments `√N` (and `N^{1/4}`
  for the laser scheme) appears only as a *resource-scaling* statement — how many trial
  factors or pulses are needed — never as an observed magnitude.
* **`ζ₈` does not appear under any name in any experimental paper.** The closed form
  (magnitude `√b`, a `(1+i)`-type phase depending on `b mod 4` — mathematically the `ζ₈`
  content) appears only in the theory companion, arXiv:1210.6474.
* **None of them measure the complete sum.** All four measure a *truncated, real-part*
  interference contrast.

So: the quadratic phase is realisable and realised; **the `√n · ζ₈` magnitude-and-phase
has never been measured.** Measuring it would be the first laboratory determination of a
Weil index, and Bigourd et al.'s apparatus is already the right apparatus — it needs the
untruncated sum and phase-sensitive detection, not new hardware.

*The factoring motivation was largely debunked* — J. A. Jones, arXiv:0704.2065 and
arXiv:0807.1608, argues the schemes are circular (computing the needed phase presupposes
knowing whether `ℓ ∣ N`), "rendering them pointless" as factoring; Jones declines to
extend the critique to the cold-atom and laser work. Also cited as critical: Mermin,
*Physics Today* Apr 2007 p.8; Zubairy, *Science* **316**, 554 (2007) — neither retrieved.
**This critique is about computational utility, not physical realisability, and does not
touch the use made of these experiments here.**

## 2. THE FRACTIONAL TALBOT EFFECT IS GAUSS SUMS, AND IT HAS BEEN MEASURED

* **Berry & Klein**, "Integer, fractional and fractal Talbot effects," *J. Mod. Opt.* **43**,
  2139 (1996): at the fractional Talbot plane `z = (p/q) z_T` the image is a superposition
  of `q` copies of **equal amplitude `1/√q`** with phases given by a **classical Gauss
  sum**. Precursor Hannay & Berry, *Physica D* **1**, 267 (1980); an error in Berry–Klein
  corrected by Matsutani & Ônishi, math-ph/0207011; generalised by Fernández-Pousa,
  *JOSA A* **34**, 732 (2017).
* **MEASURED:** Pelka, Graf, Mehringer, von Zanthier, "Prime number decomposition using
  the Talbot effect," *Opt. Express* **26**, 15009 (2018), arXiv:1803.01559. Nd:YAG +
  Ronchi grating + CMOS camera; the measured longitudinal intensity trace is overlaid
  against the Gauss-sum-derived theoretical curve with reported "excellent agreement."
  **This is the one confirmed quantitative measurement of the Gauss-sum structure itself**,
  as opposed to routine Talbot revivals.

Note the `1/√q`: **that is our `√n` normalisation, measured.** And the Talbot carpet —
self-imaging of a periodic grating at discrete planes, with Gauss-sum coefficients — has
the shape of the fold tower. This is the closest existing physical system to the object.

*Not the same strand:* Talbot–Lau matter-wave interferometry with molecules (Brezger,
Hackermüller, Uttenthaler, Petschinka, Arndt, Zeilinger, *PRL* **88**, 100404 (2002);
Hornberger et al., *NJP* **11**, 043032 (2009)) uses Fresnel/moiré and Wigner-function
formalisms; full-text search confirms **zero** occurrences of "Gauss sum" or "quadratic
residue," and Berry–Klein absent from the references. Two non-cross-citing literatures.

## 3. COMB FOLDING: THE OPERATION EXISTS, BUT NOT THE ONE WE NEED

* Repetition-rate **multiplication** (more teeth, finer spacing) is well established
  (Fabry–Pérot filtering, harmonic mode-locking); power drops with the factor.
* **Vernier filtering** (*Opt. Lett.* **39**, 6664 (2014); arXiv:1603.03004) selects and
  groups lines — it does **not** merge symmetric pairs.
* **"Parametric comb folding" exists**: a transfer laser locked to one comb line pumps
  degenerate four-wave mixing, generating mirror partners of every line *about the transfer
  frequency*. Used as a **metrology diagnostic for comb equidistance**, not as a
  tooth-halving operation. Attribution (Foster, Levy, Kuzucu, Saha, Lipson, Gaeta,
  arXiv:1102.0326) unconfirmed; **no insertion-loss figure found.**
* **No paper describes folding or decimation as an isometry, co-isometry, or projector.**
  One 2026 preprint uses isometry language for an unrelated continuum→comb-mode basis
  change.

**Important distinction, ours to make.** Parametric comb folding reflects *about a point*
(`f(x) ↦ f(−x)` as conjugation). Our fold is **not** that: `(Tf)(y) = f(x) + f(−x)` with
`−x` the *antipode*, i.e. index `j + n/2`, so `T` is a **half-period delay-and-add followed
by decimation**. Spectrally it multiplies tooth `r` by `1 + (−1)^r`: **odd teeth
annihilated, even teeth doubled**, then relabelled on the half-size grid — which is exactly
the row doubling `s ← 2s`.

That device is a **DWDM optical interleaver**, off-the-shelf, sold to split odd from even
ITU channels. Which makes the operator story physical: **the interleaver as a 1→2 device is
lossless (unitary); our `T` is one output port; the information loss is exactly discarding
the odd port.** The two ports are the two Cuntz isometries, `V₁V₁* + V₂V₂* = 1`. Unitarity
is restored by keeping both ports, and the arrow of time is what you get by following one
branch. Not verified in the literature — nobody says it — but it is textbook hardware.

## 4. THE BEST AVAILABLE EXPERIMENT, AND IT IS NOT THE ONE I PROPOSED

* **Comb-of-combs hardware exists.** Mittal, Moille, Srinivasan, Chembo, Hafezi, *Nat.
  Phys.* **17**, 1169 (2021), arXiv:2101.02229; Flower, Jalali Mehrabad, Xu et al.,
  *Science* **384**, 1356 (2024), arXiv:2401.15547 — topological ring-resonator lattices
  where each tooth is further split into finer teeth, in >100-ring silicon-nitride
  lattices. Also nested-cavity patents (Arissian & Diels, US 9,653,877 / 9,859,677) at
  ratio ~68:1. **No dyadic 2:1 ratio reported anywhere** — so a `2`-adic nested comb is an
  unbuilt, concrete hardware ask on proven technology.
* **p-adic optics / ultrametric photonics: searched, genuinely empty.** No paper combines
  p-adic or ultrametric mathematics with any photonic implementation. Cayley-tree fractal
  antennas exist (arXiv:2109.06845) but purely as classical self-similar engineering, with
  no ultrametric framing. The Bruhat–Tits tree appears only in pure p-adic/AdS-CFT theory
  (arXiv:1605.07639, arXiv:2102.12024), never on hardware.

### And here is the finding

**Hyperbolic-lattice circuit QED is real, active, and is the archimedean twin of this
object.** Kollár, Fitzpatrick & Houck, *Nature* **571**, 45 (2019), arXiv:1802.09549 —
superconducting coplanar-waveguide resonators arranged in regular tilings of the hyperbolic
plane, with an active follow-up literature (arXiv:2310.07978, 2309.03857, 2408.01706,
2505.16885).

The p-adic literature describes the Bruhat–Tits tree as "a discrete, non-Archimedean
analog" of the continuous hyperbolic plane, with boundary `ℚ_p`. So:

> **Circuit QED has built the archimedean place. The non-archimedean place — a tree of
> coupled resonators — has never been built, and is arguably easier than a hyperbolic
> tiling.**

The scan confirms **no source connects the Kollár/Fitzpatrick/Houck hardware to the
Bruhat–Tits/p-adic literature**; they are separate bodies of work, and the tree-vs-tiling
distinction is drawn only in the theory literature, never with reference to the
experiments. That is a bridge sitting unbuilt between a funded experimental platform and
this object, and it is the same archimedean/non-archimedean split that the adelic
programme names. **This is the experiment to propose.**

## 5. TRANSPORT EXPONENTS: THE TECHNIQUE IS PRECISE, THE ANISOTROPY IS UNPRECEDENTED

Standard method across all platforms: time-resolved spread of a wavepacket, MSD or width
fit to `t^α`. Precision is high — Preiss, Klein et al., *Nat. Commun.* **8**, 15559 (2017)
resolve `γ = 2.05(2)` ballistic → `1.27(2)` sub-ballistic → `1.00(2)` diffusive →
`0.12(6)` arrested, **all in one platform**. Also cold atoms (Sagi et al., *PRL* **108**,
093002 (2012)), photonic lattices (Levi et al., *Nat. Phys.* **8**, 912 (2012); Schwartz et
al., *Nature* **446**, 52 (2007)), quantum walks (Schreiber et al., *PRL* **104**, 050502
(2010)), NMR spin chains (Álvarez, Suter, Kaiser, *Science* **349**, 846 (2015); Lüschen et
al., *PRL* **119**, 260401 (2017)).

* **No hierarchical/ultrametric system has ever had spatial MSD transport measured.** Only
  theory exists (Dyson hierarchical, REM/GREM).
* **No paper reports two simultaneously measured transport exponents — one ballistic, one
  subdiffusive — along two directions of one fixed system.** Closest analogues:
  directional ballistic transport in PdCoO₂ (*Nat. Phys.* **18**, 1006 (2022)), where the
  anisotropy is between regimes rather than two simultaneous exponents; and a
  transverse-Anderson-localisation photonic superlattice (arXiv:1412.4177) with the right
  structural shape but unconfirmed co-quantification.

### A correction to my own framing

I claimed the layer's radial transport law "conflicts with the subdiffusive transport of
the ultrametric-relaxation literature." **That was a category error.** The Avetisov/Bikulov
CO-myoglobin work measures *temporal relaxation kinetics* `N(t)`, not a spatial MSD, and
the scan flags explicitly that the two must not be conflated. Our radial statement is
geometric contraction of an ultrametric *distance*, which is a third kind of observable
again. There is no conflict — there is a difference of category, and any experimental
proposal has to say which of the three it measures.

---

## Summary of what is available

| status | item |
|---|---|
| **measured already** | the quadratic phase, on NMR, cold atoms, and a shaped pulse train; the Gauss-sum structure of fractional Talbot, with a grating and a camera; `1/√q` Talbot amplitudes |
| **never measured, and reachable on existing apparatus** | the complete Gauss sum's magnitude and phase, i.e. `√n · ζ₈` — the first lab determination of a Weil index |
| **unbuilt, on proven technology** | a dyadic (2:1) nested comb; **a Bruhat–Tits tree of superconducting resonators** |
| **genuinely empty** | p-adic or ultrametric photonics of any kind |
| **unprecedented as a measurement** | two transport exponents along two axes of one system |
