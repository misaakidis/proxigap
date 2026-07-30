# The discrete-time-crystal subharmonic experiment — design for prediction H1

*2026-07-29, physics-experiment designer. Charge: design the DTC subharmonic experiment that tests
PREDICTIONS.md **H1** ("in driven systems whose drive/symmetry group is cyclic of 2-power order,
the stabilizable subharmonic responses are exactly the divisor ladder: periods 2^l, and no others"),
FROM PUBLISHED DATA first, then as a new-experiment protocol. Method: sources fetched and read
before writing; every claim quantified; kill-on-contact honesty.*

**Tags:** `[VERIFIED]` read at primary source (arXiv PDF, pdftotext) · `[QUOTE]` verbatim ·
`[DERIV]` exact consequence of our objects · `[MEASURED]` numeric from the source ·
`[OPEN]` · `[FIRES]` refutes a corpus claim.

---

## 0. Headline verdict (read this first)

**H1 as written in PREDICTIONS.md is FALSIFIED by published, peer-reviewed work.** `[FIRES]`

The killer is **Pizzi, Knolle & Nunnenkamp, *Nature Communications* 12, 2341 (2021)** =
arXiv:1910.07539 `[VERIFIED]`. Their system is a **clean spin-1/2 chain** (local Hilbert dimension
2), **explicitly ℤ₂-symmetric** (their words: "the Z2 symmetry of the Hamiltonian in Eq. (1)"),
under a **period-T Floquet drive** — including, in Supplementary Note 4, a **binary (kicked)
two-step protocol** `[VERIFIED]` — and it hosts *robust, finite-width-plateau* subharmonic
responses at **n = 3, 4, 5, 6, 7, 8, 9, 10** and at **fractional n = 4/3, 7/3, 8/3, 10/4, 12/5,
16/7, 20/3, 22/3, 26/3** `[MEASURED, their Fig. 1b]`. A ℤ₂ platform — 2-power cyclic, k = 1 — is
therefore *inside* H1's stated class and delivers period-3. H1's "**and no others**" clause, and
its sentence "*odd-fraction subharmonics require leaving the chain class*", are both contradicted.

Their own sentence is the epitaph for H1's mechanism story `[QUOTE]`:

> "For higher-order and fractional n-DTCs, instead, no such an issue exist, because the Hamiltonian
> lacks any Zn symmetry (n > 2), and the DTCs must be a 'genuine' manifestation of time-symmetry
> breaking alone, **breaking an emergent Zn symmetry**."

An **emergent** ℤ_n is the loophole H1 did not close. A 2-power microscopic group does not bound
the emergent group.

**The repair (H1′) is stated in §4 and it is still falsifiable, still cheap, and has one confirmed
rung, one unobserved rung, and one designed killer.** The class boundary that survives is *not*
"2-power symmetry group" but "**2-power symmetry group AND the subharmonic is protected by
spontaneous breaking of that finite group (MBL or prethermal-SSB), NOT by nonlinear/collective mode
locking and NOT by dissipative limit-cycle locking**". Inside H1′ every published observation
conforms, the ladder's second rung (4T) is confirmed on qubits, and the third rung (8T) has never
been observed by anyone — which is where the new experiment goes.

---

## 1. Sources, fetched and read (with pointers)

All PDFs pulled from arXiv and converted with `pdftotext -layout` (WebFetch returns only abstracts
for arXiv `/abs/` pages — established workaround applied).

| # | Source | Platform / class | What it shows | Pointer |
|---|--------|------------------|---------------|---------|
| S1 | Zhang et al., *Nature* **543**, 217 (2017); arXiv:**1609.08684** | 10 × ¹⁷¹Yb⁺ trapped ions; ℤ₂ (global π-pulse about y) | 2T only. T = 74–75 µs, 100 Floquet periods, 150 repetitions/point, α = 1.51, J₀ ∈ 2π(0.04–0.25) kHz, W t₃ = π, ε < 0.15 | Fig. 1 (H₁H₂H₃ sequence), Fig. 2 (traces + FFT), Fig. 3 (variance transition) |
| S2 | Choi et al., *Nature* **543**, 221 (2017); arXiv:**1610.08057** | ~10⁶ NV centres, 45 ppm, room T | **Both** classes in one paper: 2T from a 2-level subspace (ℤ₂), **and 3T from the full S = 1 manifold via an explicit ℤ₃ 3-cycle** | Fig. 1 (2T, ν = 1/2), **Fig. 4 (ℤ₃, ν = ±1/3)** |
| S3 | Mi et al. (Google), *Nature* **601**, 531 (2022); arXiv:**2107.13571** | L = 20 transmon qubits; ℤ₂ (X rotation by πg, g → 1) | 2T only; eigenstate-order MBL-DTC; > 100 cycles; 24–36 disorder instances; g_c ≈ 0.84 | Eq. (1) for Û_F; Fig. 2c,d (autocorrelator A); Fig. 3a |
| S4 | Pizzi, Knolle & Nunnenkamp, *Nat. Commun.* **12**, 2341 (2021); arXiv:**1910.07539** | clean spin-1/2 chain, long-range (Kac-normalised, α), LMG limit α = λ = 0 | **THE FALSIFIER**: integer n = 2…10 and fractional n = p/q inside a ℤ₂ spin-1/2 system, continuous *and* binary drive | Eq. (1); Fig. 1b (ν–h plateau map, 500 / 2000 drive periods); Fig. 4 (α, λ stability); Supp. Notes 4 & 5 |
| S5 | Liu et al., *Nat. Commun.* (2024); arXiv:**2402.13657** | Cs Rydberg gas, driven-**dissipative**, square-wave RF detuning modulation Δ(t) | n = 2, 3, 4 … **up to 14**, plus **fractional** n; transitions between adjacent integer DTCs | Fig. 1c (subharmonics f₀/2, f₀/3) |
| S6 | Camacho, Edmunds, Meth, Ringbauer & Fauseweh; arXiv:**2412.13141** | trapped-ion **qutrit** processor (⁴⁰Ca⁺ Zeeman sublevels), disorder-free S = 1 chain | 3T, from an explicit ℤ₃ level cycle \|0⟩→\|+⟩→\|−⟩→\|0⟩ (Gell-Mann λ₁, λ₆ kicks) | Eq. (1) for U_F = P_ε^{ℤ₃} U_z U_x |
| S7 | Chen, Shen, Lee, Yang & Bomantara; arXiv:**2309.11560** (Quantum Sci. Technol. 2026) | **spin-1/2 ladder on IBM `ibmq_cairo`**, N = 8 qubits (tMPS to N = 32) | **THE CONFIRMED SECOND RUNG**: 4T-DTC on *qubits* via a deliberately engineered **emergent ℤ₄**; peaks at ν = 1/4 and 3/4 | Eq. (1)–(2); Fig. 2b, **Fig. 4b (full power spectrum, N = 4…12, t → 400T)**, Fig. 5a,b, Fig. 6 (IBM, 20 periods) |
| S8 | Zaletel, Lukin, Monroe, Nayak, Wilczek & Yao, *Rev. Mod. Phys.* **95**, 031001 (2023) | review | The canonical mechanism statement for n-tupling (quoted in §2) | §"Higher-M discrete time crystals" |
| S9 | Schumann, Lesanovsky & Solanki, arXiv:**2601.09779** ("Hierarchical time crystals") | coupled CTC + LMG-DTC, dissipative | **Nested** two-fold temporal SSB — but with a **devil's staircase** of integer *and fractional* locking ratios | Fig. 1b; Eq. (3) |
| S10 | He, Ye, Gong, Yao, Liu, Murch, Yao & Zu, *Phys. Rev. X* **15**, 011055 (2025) | NV centres, **quasiperiodic** two-tone drive | discrete time **quasi**crystal: robust subharmonics at *incommensurate* frequencies | (abstract-level read) |
| S11 | Frey & Rachel, *Sci. Adv.* **8**, eabm7652 (2022) | 57 IBM qubits, ℤ₂ | 2T only, largest ℤ₂ DTC; data availability not public (checked) | (cited via S7 ref. list) |

Corpus side, read first: `Proxigap/Domain/PREDICTIONS.md` (H1 and the registry discipline: "entries
are never silently edited — status changes append, with date and evidence"; §F FIRED exists
precisely for this) and `Proxigap/Domain/DEEP.md` §"Is time part of the crystal? Noether and time
crystals", item **4**, which is H1's origin `[QUOTE]`:

> "The model's entire radial structure is a period-doubling hierarchy: mode r survives exactly
> v₂(r) halvings — the v₂ filtration IS a subharmonic ladder, each shell responding at 2^l times
> the fundamental tick."

Note that DEEP tags this item **[CANDIDATE, tagged]** with a vocabulary-risk flag. The flag was
correct.

---

## 2. The class-boundary adjudication (the design's foundation)

H1 restricts to platforms whose drive/symmetry group is cyclic of 2-power order. For each published
period-n response with n not a power of 2, the question is: inside the class or outside?

### 2.1 The literature's own rule for n-tupling

RMP 95, 031001 §"Higher-M discrete time crystals" states the mechanism explicitly `[QUOTE]`:

> "the emergent symmetry in H_eff is not restricted to just a Z2 symmetry and different subharmonic
> PDTCs (i.e., beyond period doubling) can be realized … The simplest approach to doing this is to
> utilize a Floquet evolution where the 'π pulse' … is adjusted to be close to a π/M pulse. In
> certain scenarios, this choice naturally leads to an effective Hamiltonian H_eff that exhibits a
> Z_M symmetry … When this Z_M symmetry is spontaneously broken, the system will oscillate at a
> subharmonic frequency ∼ ω_D/M throughout the prethermal regime. … When one utilizes a fractional
> M in this strategy, the dynamics [gives time quasicrystals]."

Two things follow, and they cut in opposite directions for H1.

**Cuts FOR H1.** In the symmetry-protected setting the group *is* the ladder. A π/2^j kick generates
ℤ/2^{j+1}; its divisor lattice is {2^l : l ≤ j+1}; you get those periods and no odd ones. And the
literature independently confirms the *negative* half as folk engineering wisdom — S6 `[QUOTE]`:
"realizing DTCs beyond period-doubling on qubit-based architectures poses an obstacle given that
qubits natively encode doubling period oscillations", and S7 `[QUOTE]`: "Constructing and observing
DTCs beyond period-doubling in systems of two-level particles are generally still considered an open
challenge due to the latter's **Z2 symmetry that natively only leads to period-doubling**."

**Cuts AGAINST H1.** The symmetry that matters is *emergent*, not microscopic. Nothing forces the
emergent group to be a subgroup or quotient of the microscopic one, and S4 exhibits emergent ℤ₃ (and
emergent ℤ_{p/q}) inside a microscopically ℤ₂ spin-1/2 chain.

### 2.2 The table

| Observation | n | Drive / symmetry structure actually used | Verdict on H1 as written |
|---|---|---|---|
| S1 Zhang trapped ions | 2 | global near-π pulse about y = ℤ₂ kick; MBL | **inside class, conforms** |
| S2 Choi NV, Fig. 1 | 2 | ℤ₂ within a 2-level subspace of S = 1; θ ≈ π | **inside class, conforms** |
| S3 Google 20 qubits | 2 | Û_F = e^{−(i/2)Σh_iZ_i} e^{−(i/4)Σφ_iZ_iZ_{i+1}} e^{−(i/2)πgΣX_i}, g → 1 = ℤ₂ kick; MBL with Ising-**even** disorder in φ_i | **inside class, conforms** |
| S11 Frey–Rachel 57 qubits | 2 | ℤ₂ kick | **inside class, conforms** |
| **S2 Choi NV, Fig. 4** | **3** | **all three S = 1 states; two resonant microwave π-pulses on \|0⟩→\|−1⟩ then \|0⟩→\|+1⟩; "this sequence realizes a cyclic transition with ℤ₃ symmetry"; pinned at ν = 1/3 against perturbations up to 17%, τ₁ = 387 ns** | **OUTSIDE — exempt.** Exempting feature: the drive group is the 3-cycle of a qutrit level permutation. \|G\| = 3 is not 2-power. Sharpens the boundary: 3T *is* purchased by leaving the class, exactly as H1 said |
| **S6 qudit processor** | **3** | **P_ε^{ℤ₃} = Π_j e^{−i(π−ε)λ₆,j/2} e^{−i(π−ε)λ₁,j/2}, the cycle \|0⟩→\|+⟩→\|−⟩→\|0⟩; ℤ₃ is exact at ε = 0 and absent at ε = π** | **OUTSIDE — exempt.** Same exempting feature (ℤ₃ on a qutrit), now disorder-free and short-range, so the exemption is not about disorder |
| **S4 Pizzi et al.** | **3, 5, 6, 7, 9, 10 and 4/3, 7/3, 8/3, 10/4, 12/5, 16/7, 20/3, 22/3, 26/3** | **spin-1/2, local dim 2, H ℤ₂-symmetric (commutes with Π_j σ^x_j); drive −πh[1+sin 2πt]Σσ^x_j (and a binary two-step version, Supp. Note 4); long-range σ^zσ^z with Kac normalisation; LMG limit = one collective spin, semiclassical GPE** | **INSIDE CLASS BY H1's OWN CRITERION → H1 FALSIFIED.** The only candidate exemptions are *not* about the group: (i) the response-selecting parameter is the drive **amplitude** h, and n locks on **plateaus** (Arnold-tongue / devil's-staircase structure, "intriguingly reminiscent of the plateau structure of the Fractional Quantum Hall Effect"); (ii) in the LMG limit the N qubits collapse to a single collective spin of dimension N+1, so the *effective* single-particle Hilbert space is not 2; (iii) stability away from LMG is **prethermal** (their word: "arguably prethermal"), needing α ≲ 1 and shown via spin-wave density ε(t) at N = 1000 |
| **S5 Rydberg** | **2, 3, 4, …, 14 and fractional** | **driven-dissipative open system; square-wave modulation of a scalar detuning Δ(t) = Δ₀ + Δ; no ℤ_n in the generator; limit-cycle / higher-order synchronisation** | **OUTSIDE — exempt.** Exempting feature: **dissipative mode locking**. Once you allow an open nonlinear oscillator, *every* rational ratio is reachable (Arnold tongues); a divisor-lattice claim is not even type-correct |
| **S9 Hierarchical TC** | **integer and fractional multiples of the CTC period** | **nested CTC⊗DTC, time-*independent* dissipative generator; "staircase-like structure associated with higher-order synchronization"** | **OUTSIDE — exempt** (same as S5), *and* it pre-empts a naive "nested = ladder" reading: nesting per se yields a staircase, not a 2-power ladder |
| **S10 NV time quasicrystal** | **incommensurate** | **quasiperiodic two-tone drive; drive group ≅ ℤ² acting by an irrational rotation, not cyclic** | **OUTSIDE — exempt** (drive group not finite cyclic) |
| **S7 Bomantara 4T on qubits** | **4** | **spin-1/2 ladder, two legs; solvable limit hT = MT = π, JT = 0 gives the exact 4-cycle (↑↑)→(↓↑)→(↓↓)→(↑↓)→(↑↑) — a 2-bit Gray-code counter; "emergent Z4 symmetry"; σ^z_{i,a}σ^z_{i+1,a} acts as repetition-code stabilizers; quasienergy quadruplets at spacing π/2** | **INSIDE CLASS, CONFIRMS THE LADDER'S SECOND RUNG.** 4 = 2² is on the divisor ladder; the mechanism is exactly nested 2-power counting |

### 2.3 Verdict, stated without hedging

- **The exemptions are real and structural, not verbal**, for S2-Fig4, S5, S6, S9, S10. Each names a
  concrete feature outside "finite cyclic 2-power drive group acting on a closed, symmetry-protected
  order parameter": a ℤ₃ qutrit cycle (S2, S6), dissipative limit-cycle locking (S5, S9), a
  quasiperiodic drive (S10).
- **S4 is not exempt on the group criterion, and H1 as written dies on it.** `[FIRES]` The only
  available exemptions for S4 are *mechanism* exemptions (collective/mean-field nonlinear resonance;
  prethermal rather than eigenstate-ordered; n selected by drive amplitude on plateaus). Those
  exemptions are legitimate physics — the RMP taxonomy draws exactly that line — but they are **not
  in H1's text**, and adding them is a repair, not a reading.
- **Honesty about what remains after the repair.** Once H1 is restricted to symmetry-protected
  ℤ/2^k SSB, its *positive* half ("periods 2^l are stabilizable") is close to textbook: it is the
  ℤ_M-SSB rule of RMP §"Higher-M", specialised to M = 2^l. What is *not* textbook and *is* ours to
  bet on is (a) the **completeness and simultaneity of the ladder** — that one ℤ/2^k drive exhibits
  *all* rungs 2, 4, …, 2^k at once, in one run, with the v₂-graded amplitudes of §5 — and (b) the
  **negative half restricted to the class**: no symmetry-protected, eigenstate-ordered ℤ/2^k
  platform can be tuned to a robust period-3 or period-6. Both are testable; neither has been tested.

---

## 3. Re-analysis protocol on published data

### 3.1 The discriminating observable

Let O(t) be the stroboscopically sampled order parameter (per-site magnetisation ⟨Ẑ_i(t)⟩,
polarisation P(nT), or the autocorrelator A_i(t) = ⟨Ẑ_i(0)Ẑ_i(t)⟩), sampled once per drive period
t = 0, 1, …, N_p − 1. Discriminator: the **discrete power spectrum**
S(ν) = |Σ_t O(t) e^{2πiνt}|², ν ∈ [0, 1/2] (units of 1/T), resolution Δν = 1/N_p.

For a ℤ/2^k drive, H1′ predicts the support of S to be, **exactly** `[DERIV]`:

> **Predicted-present:** ν ∈ D_k := { m / 2^{l} : 1 ≤ l ≤ k, m odd, 0 < m/2^l ≤ 1/2 }.
> **Predicted-absent:** every ν with an odd denominator > 1 — in particular ν = 1/3, 1/6, 1/5,
> 2/5, 1/7, 1/9, 1/12 — and every ν = m/2^l with l > k.

The set D_k is the dyadic ladder: D₁ = {1/2}; D₂ = {1/4, 1/2}; D₃ = {1/8, 3/8, 1/4, 1/2}; and in
general D_k is exactly the set of dyadic rationals in (0, 1/2] whose denominator divides 2^k. The
odd numerators are not decoration: a bit that flips every 2^{l−1} periods is a square wave of
period 2^l, whose harmonics are all odd multiples of 1/2^l with amplitude ∝ 1/m. This gives a
*quantitative* second discriminator (§5.3).

Resolution requirement: to separate 1/8 = 0.1250 from 1/7 = 0.1429 needs Δν < 0.0179/2, i.e.
**N_p ≳ 112**; to separate 1/8 from 1/6 = 0.1667 needs N_p ≳ 48; to separate 1/4 from 1/3 needs
N_p ≳ 24. **N_p = 128 is the design target** (2-power, Δν = 0.0078: 1/8↔1/7 is 2.3 bins,
1/8↔1/6 is 5.3 bins, 1/4↔1/3 is 10.7 bins).

### 3.2 Ranked re-analysis targets

**R1 — sharpest, and it is already published in full-range form: S7 (arXiv:2309.11560) Fig. 4b,
plus Fig. 2b and Fig. 5a,b.** `[OPEN]`
Why sharpest: it is the only *inside-class* platform with k = 2 (emergent ℤ₄ on qubits), it prints
the **full** power spectrum (not a window), it does so at **four system sizes N = 4, 6, 8, 12** from
exact diagonalisation to **t = 400T** (Δν = 0.0025 — 7× better than needed to separate every
competing rational below 1/6), it repeats the spectrum for several initial-state perturbation angles
θ_y, and it has matching hardware data (IBM `ibmq_cairo`, N = 8 + 1 qubits, 20 periods, variationally
recompiled fixed-depth circuits).
Test: read off whether the significant peaks are exactly {1/4, 3/4} ∪ possibly {1/2}, and whether
S(1/3), S(1/6), S(2/3), S(1/8) sit at background. Their text already asserts the positive half
("a sharp peak at the subharmonic frequency components Ω = π/2, 3π/2", i.e. ν = 1/4, 3/4); **the
negative half has never been stated and is what the re-analysis extracts.**
Decision rule: H1′ **confirmed at k = 2** if peak-to-background ratio at 1/4 and 3/4 exceeds 5σ_bg
while every odd-denominator ν is below 3σ_bg, at all four sizes, with the 1/4 peak height
non-decreasing in N (their own criterion (iii): "the subharmonic peaks at 1/4 and 3/4 the driving
frequency increase monotonically with the system size"). H1′ **falsified at k = 2** if any
odd-denominator peak clears 5σ_bg *and* grows with N.
Cost: zero new experiment. Digitise three published figures, or request the ED spectra (numerics,
so trivially reproducible from Eq. (1) of S7 — a 12-qubit exact diagonalisation, minutes on a laptop).
**This is the recommended first action.**

**R2 — the falsification target: S4 (arXiv:1910.07539) Fig. 1b and Fig. 4c,d.** `[FIRES]`
The ν-vs-h map *is* the refutation figure: plateaus of constant ν = 1/n over finite windows of h
(width ≈ 1/n per their caption; visible windows of order Δh ≈ 0.01 in the zoomed lower panels),
computed over 500 and 2000 drive periods, in a ℤ₂ spin-1/2 chain. Re-analysis to perform: extract
the plateau width Δh(n) for n = 2, 3, 4, 8/3 and compare against the H1-permitted subset
{2, 4, 8}. Decision rule: if Δh(3) > 0 with a subharmonic peak |m̃(1/3)| comparable in magnitude
to |m̃(1/4)| on its own plateau, H1-as-written is refuted; this is what the figure shows.
Secondary: their Fig. 4c,d gives |m̃(1/4)| and ⟨ε⟩ over the (α, λ) plane — the honest quantitative
statement of *how much* long-range-ness the loophole needs. Read: the odd-n phases survive for
"sufficiently long-range interactions", with the 4-DTC prethermal at α = 1.2, λ = 0.03, N = 1000,
and thermalising at larger α. **So the loophole has a price, and the price is measurable: α.**
This is the number the repaired H1′ must quote.

**R3 — the positive out-of-class control: S2 (arXiv:1610.08057) Fig. 4c.** `[VERIFIED]`
Full-range spectra (axis 0.1 → 0.9 in units of 1/T) for the ℤ₃ NV protocol at τ₁ = 35 ns (weak
interaction: peaks sensitive to θ) and τ₁ = 387 ns (peaks **pinned to ν = 1/3** despite
perturbations "as large as 17%"), for θ = 1.00π, 1.086π, 1.17π. Function in the design: this is the
**positive control** proving the measurement chain can see a 1/3 peak when one exists. Any
"absence of 1/3" claim without such a control is unpublishable.

**R4 — the two flagship 2017 experiments cannot decide H1, and this is a finding.** `[VERIFIED]`
S1 Fig. 2 FFT panels are plotted over **ν ∈ [0.4, 0.6]** only; S2 Fig. 1b–d likewise **[0.4, 0.6]**.
A period-3 (ν = 1/3 = 0.333) or period-4 (0.25) or period-6 (0.167) peak lies *outside the plotted
window in every published spectrum of both papers*. The raw material to fix this exists — S1 has
site-resolved ⟨σ^x_i(t)⟩ for 10 ions × 100 Floquet periods × 150 repetitions × 10 disorder
instances; S2 has P(nT) for 100 Floquet cycles — but both are "available from the authors on
reasonable request". **Action:** request the time-domain arrays from S1/S2/S3 corresponding authors,
recompute S(ν) over the full Nyquist range. Until then, the widely repeated statement "existing DTC
experiments show only period doubling" is, in the published record, an artefact of the plotting
window as much as a measurement.

**R5 — S3 (Google) Fig. 2c,d and Fig. 3a.** The best-statistics ℤ₂ dataset in existence:
A(t) = ⟨Ẑ(0)Ẑ(t)⟩ per qubit, 20 qubits, > 100 cycles, 36 circuit instances (Fig. 2c), plus [A]
averaged over 24 instances × 500 bitstring initial states (Fig. 3a), plus the echo normaliser
A₀ = (⟨Ẑ Û_ECHO Ẑ Û_ECHO⟩)^{1/2} which lets the decoherence envelope be divided out *before*
Fourier transforming — exactly what a clean null at ν = 1/3 requires. Data not public (checked:
"available from the corresponding authors upon reasonable request"; no Zenodo/Dryad/GitHub).
The normalised quantity to transform is A/A₀, not A.

**R6 — free, fully public substitute for R5:** re-run S3's Û_F and S11's 57-qubit circuit on public
IBM hardware and Fourier-transform to full Nyquist. This is a re-analysis in spirit and a
new-experiment in fact; it is subsumed by protocol P2 in §4.

---

## 4. New-experiment protocol: the clean test

### 4.0 The repaired prediction being tested

> **H1′.** Let a Floquet system satisfy: (a) the Floquet unitary's stabilising symmetry is a
> **finite cyclic group G with |G| = 2^k**, realised as a stroboscopic kick generating G;
> (b) the order parameter is charged under G; (c) stabilisation is by **many-body localisation or
> ℤ-SSB prethermalisation with short-range or weakly-long-range (α ≳ 2) interactions** — not by
> collective/mean-field nonlinear resonance in a Kac-normalised all-to-all limit, and not by
> dissipative limit-cycle locking. Then the stabilisable subharmonic periods are exactly
> {2^l : 0 ≤ l ≤ k}, the full spectrum support is D_k of §3.1, and no robust response at any period
> with an odd factor > 1 exists anywhere in the phase diagram.

Named exemptions (which are therefore *predictions of where H1′ fails*, and must not be reported as
surprises): collective/LMG drives (S4), dissipation (S5, S9), quasiperiodic drives (S10), qudit
platforms with ℤ_m, m odd (S2-Fig4, S6).

### 4.1 Platform

**Superconducting qubits, cloud-accessible (IBM Heron/Eagle class, ≥ 127 qubits), 1D/ladder
topology.** Chosen over NV ensembles because: the drive is a *gate sequence*, so the symmetry group
is engineered exactly rather than inherited from a level structure (S7's decisive advantage); ℤ/2^k
kicks are Clifford-cheap; single-site readout of every qubit every period; disorder is programmed
per instance, not sampled from strain; and the whole comparison runs on one device on one day, so
the three protocols below share a calibration and a noise model. NV ensembles remain the right
platform for the *out-of-class positive control* (S2 already did it).

### 4.2 Four protocols on the same device, same session, same qubits

Common ingredients: a ladder of k legs × N₀ rungs, N = k·N₀ qubits. Along each leg, MBL-style
disorder and Ising-**even** interactions, following S3's key lesson `[QUOTE]`: "Achieving MBL in
this model for g ∼ 1 requires disorder in the two-qubit interaction, φ_i, which is even under Ising
symmetry, … a condition that was not met by some past DTC experiments." Interactions:
nearest-neighbour only (α = ∞), which *closes the S4 loophole by construction* — this is the single
most important design decision in this document.

**P2 — the k = 1 baseline (ℤ₂).** One leg, N₀ = 20.
Û_F^{(1)} = [Π_i e^{−iφ_i Ẑ_iẐ_{i+1}/4}][Π_i e^{−ih_iẐ_i/2}][Π_i e^{−iπg X̂_i/2}], φ_i ~ U[−1.5π, −0.5π],
h_i ~ U[−π, π], g ∈ {0.60, 0.84, 0.94, 0.97, 1.00}. This is S3's Û_F verbatim, and reproducing its
2T result is the calibration. Predicted spectrum: **{1/2} only**.

**P4 — the k = 2 rung (ℤ₄), replication + extension of S7.** Two legs, N₀ = 6 → N = 12.
Implement S7's Eq. (1) at JT = 0.16π, hT ∈ {0.90π, 0.99π}, MT ∈ {0.95π, 0.98π, 1.00π} with
variationally recompiled fixed-depth circuits (S7's method; direct Trotterization is documented
there to fail at NISQ noise levels). Predicted spectrum: **{1/4, 3/4} strong, 1/2 present or
absent depending on initialisation, nothing at 1/3, 1/6, 1/8**.

**P8 — the k = 3 rung (ℤ₈), THE NEW MEASUREMENT. Nobody has done this.** See §5.

**P3 — the deliberate self-falsifier: the S4 protocol ported to hardware.** One leg, N₀ = 12–20,
but with **long-range** ZZ couplings synthesised by gate layers to approximate α ≈ 0.5 and α ≈ 1.2
(all-to-all-ish and marginal), and the binary two-step drive of S4 Supp. Note 4, with h swept in
0.002 steps across the predicted n = 3 plateau (S4 Fig. 1b puts it near h ≈ 0.17–0.19 for J = 0.5
in the LMG limit; the exact location must be re-solved for finite N and finite α by GPE + spin-wave
before the run, and *preregistered*).
This is the protocol that can kill H1′. If a robust ν = 1/3 plateau appears **at α ≳ 2** — i.e. in
the short-range, MBL-stabilisable regime that H1′ claims — H1′ is dead too, not just H1. If the
1/3 plateau appears only at small α and dies as α → 2 while the 2-power ladder survives at all α,
H1′ is confirmed *and* the exemption clause is quantified by the crossover α*.

### 4.3 Measurement, statistics, sizes

| Knob | Value | Reason |
|---|---|---|
| N_p (Floquet periods) | **128**, measured at every t = 0…127 | §3.1 resolution requirement; 2-power |
| Shots per (t, instance) | **4000** | projection noise on ⟨Ẑ⟩ = 1/√4000 = 0.016, i.e. 1.6% of full scale — matches S3's regime |
| Disorder instances | **36** (P2, P3), **24** (P4, P8) | S3 used 24–36; 36 instances × 20 qubits = 720 traces gives a spectral background estimate with ~2% accuracy |
| Initial states | 1 polarised + **8 random bitstrings** + 4 single-site-perturbed (S3's Fig. 3c protocol) | eigenstate order vs. initial-state fine-tuning |
| Finite-size ladder | N₀ ∈ {2, 4, 6, 8} at each k | peak amplitude must be **non-decreasing in N₀** (S7 criterion (iii)) |
| Perturbation sweep | ε (kick-angle error) in 12 steps over [0, 0.15] | rigidity/pinning: S1's ε < 0.15 window; S2's 17% |
| Decoherence normaliser | Û_ECHO = (Û_F^†)^t Û_F^t measured for every (t, instance) | transform A/A₀, not A (S3's method) |
| Circuit budget | 128 × 36 × 4000 ≈ 1.8×10⁷ shots per protocol per size | ≈ 1–2 device-days per protocol at 10⁴ shots/s; total campaign ≈ 2 weeks |

Peak statistics. Estimate the background σ_bg as the median absolute deviation of S(ν) over
ν ∈ [0, 1/2] excluding ±3 bins around every ν ∈ D_k ∪ {1/3, 1/6, 1/5, 2/5, 1/7}. Declare a peak at
ν₀ present iff S(ν₀) > μ_bg + 5σ_bg (Bonferroni-corrected over the ~10 tested rationals: 5σ ⇒
per-test p < 3×10⁻⁷, family-wise p < 3×10⁻⁶). Declare it absent iff S(ν₀) < μ_bg + 3σ_bg.
Between 3σ and 5σ: **inconclusive, report as such**, no post-hoc reclassification.

### 4.4 Preregistered outcomes table

Registered before any data are taken. `[OPEN]`

| Outcome | Observation | Verdict on H1′ | Verdict on H1-as-written |
|---|---|---|---|
| **O1** | P2 gives 1/2 only; P4 gives {1/4, 3/4}; P8 gives {1/8, 3/8, 1/4, 1/2} with the odd-harmonic amplitude ratios of §5.3 within 20%; P3 gives NO 5σ peak at 1/3 for α ≳ 2 | **CONFIRMED**, and the ladder's completeness (the ours-only half) is established | stays FIRED (S4 already fired it); H1′ replaces it |
| **O2** | O1 except P3 *does* give a 5σ, size-growing, ε-rigid 1/3 peak at α ≳ 2 | **FALSIFIED.** The 2-power restriction has no content even in the short-range MBL class | FIRED twice; retire the divisor-ladder claim from physics entirely, keep it as arithmetic |
| **O3** | P8 gives 1/8 and 3/8 but *also* a 5σ, size-growing peak at 1/6 or 1/3 with no long-range coupling present | **FALSIFIED** in the most damaging way: the ladder is not closed under its own drive group | FIRED |
| **O4** | P8 gives 1/4 and 1/2 but the 1/8 peak fails to appear or decays with N₀ | **INCOMPLETE-LADDER**: the divisor lattice is not fully realisable; the theory's distinctive claim (§5) fails while its negative half survives | FIRED; H1′ downgraded to "rungs up to some k_max ≤ 2" |
| **O5** | 1/3 appears in P3 only at α ≲ 1 and dies by α* ∈ (1, 2), while D_k survives at all α | **CONFIRMED WITH A MEASURED BOUNDARY.** Report α* as the quantitative class boundary — the most informative possible outcome | FIRED; H1′ carries the α* clause |
| **O6** | Everything decoheres: no 5σ peak anywhere at N_p = 128 even in P2 | **NO INFORMATION.** Reduce to N_p = 64 (loses 1/8↔1/7 separation, keeps 1/8↔1/6), report as an instrument failure, not a physics result | unchanged |

Pre-committed analysis choices (to block p-hacking): the frequency list tested is fixed to
D₃ ∪ {1/3, 2/3, 1/6, 1/5, 2/5, 1/7, 1/9, 1/12}; the estimator is S(ν) of A/A₀ averaged over sites
2…N₀−1 (edge rungs excluded, as in S3) then over instances; the size trend is a single Spearman
correlation between peak height and N₀ over four sizes; ε-rigidity is the slope of the fitted peak
*position* vs ε, required |dν₀/dε| < Δν/0.15 to count as pinned.

---

## 5. The v₂-ladder signature beyond period 2 — what only this theory predicts

### 5.1 Why 2T alone is worthless as evidence

Every ℤ₂ experiment shows 2T. That is the ℤ₂-SSB rule and the theory earns nothing by it. The
theory's content lives in DEEP's actual statement — "mode r survives exactly v₂(r) halvings … each
shell responding at 2^l times the fundamental tick" — which is not "some subharmonic exists" but
"**there is a graded tower, one rung per v₂-level, all present at once, in one system, in one
run**". No published experiment exhibits a *tower*. S7 exhibits a single rung at l = 2. That is the
gap the new measurement fills.

### 5.2 The nested-drive protocol P8 (the ℤ/2^k ripple counter)

Take k legs of N₀ rungs. The drive is the **+1 shift on ℤ/2^k written in binary** — i.e. a k-bit
ripple counter — with each leg's uniform magnetisation serving as one bit, and intra-leg ZZ
couplings acting as repetition-code stabilizers (S7's mechanism, generalised):

    Û_F^{(k)} = 𝒮_k · 𝒮_{k−1} · … · 𝒮_1 · Û_MBL ,

    𝒮_1  = Π_i X̂_{i,1}                                       (leg 1 flips every period)
    𝒮_j  = Π_i  C^{(j−1)}X̂_{i,j}   for j ≥ 2                 (leg j flips iff legs 1…j−1 are all down)
    Û_MBL = Π_{j,i} e^{−iφ_{j,i} Ẑ_{i,j}Ẑ_{i+1,j}/4} · Π_{j,i} e^{−ih_{j,i} Ẑ_{i,j}/2}

Here C^{(j−1)}X̂ is a multi-controlled flip whose controls are the (j−1) partner qubits at the same
rung on the lower legs; concretely for k = 3, 𝒮₂ is a CNOT layer and 𝒮₃ a Toffoli layer, so P8 costs
one CNOT layer + one Toffoli layer per period on top of the MBL layers — the reason k = 3 is the
right ambition and k = 4 is not, at 2026 hardware fidelity.

Two facts make this the right protocol and not just *a* protocol:

1. **The drive group is exactly ℤ/2^k, by construction, verifiable at the gate level.** Û_F^{(k)}
   raised to the 2^k-th power is the identity on the counter register at the solvable point
   (φ = h = 0), and to no smaller power. There is no emergent-group ambiguity to argue about — the
   S4 loophole is closed *because the interactions are strictly nearest-neighbour within legs and
   the only inter-leg coupling is the control structure of the shift*.
2. **The v₂ grading is literally the leg index.** Bit j flips once per 2^{j−1} periods, i.e. leg j
   is the shell of valuation v₂ = j−1, and its stroboscopic magnetisation is a square wave of period
   2^j. Reading leg j reads shell j. This is the exact-height/filtration structure of
   `FoldNetwork.lean` realised as a laboratory observable, and it is the one place where the corpus's
   v₂ language and a lab signal coincide non-vacuously.

For k = 3 the counter cycle is the 3-bit Gray/binary cycle of length 8; the order parameter
O_j(t) = (1/N₀)Σ_i ⟨Ẑ_{i,j}(t)⟩ has period 2^j for j = 1, 2, 3, giving periods 2, 4, 8 **in the same
run**.

### 5.3 The quantitative signature (this is the preregistered prediction)

> **CORRECTION APPENDED 2026-07-30 (task #114) — the amplitude ratios in this subsection are
> WRONG and are superseded by notes/reanalysis_2309_11560.md §5.6.** The continuous-time
> square-wave harmonics 1, 1/3, 1/5 do not survive stroboscopic sampling: the 3rd harmonic of a
> period-2^l wave aliases onto the conjugate of the fundamental, so A(3/4)/A(1/4) is
> **identically 1** for any real signal (measured 1.000000000000). The correct law is
> **A(m/2^l)/A(1/2^l) = sin(π/2^l)/sin(mπ/2^l)** — giving **√2 − 1 = 0.414214** for the k = 3
> rung, and **no ratio test at all at k = 2**. The table below is retained unedited as the record
> of the error; read the corrected numbers in the re-analysis note. Also corrected there: this
> subsection's protocol must be a binary RIPPLE counter, not a Gray counter — a Gray cycle
> carries zero weight at ν = 1/2 and realises only the top rung.

Leg j's ideal stroboscopic signal is a ±1 square wave of period P_j = 2^j. Its spectrum is supported
on the **odd** multiples of 1/2^j with amplitudes 4/(π m) `[DERIV]`:

| leg j | v₂ shell | period | predicted peaks ν | predicted amplitude ratios |
|---|---|---|---|---|
| 1 | 0 | 2T | 1/2 | — (single peak) |
| 2 | 1 | 4T | 1/4, 3/4 | A(3/4)/A(1/4) = 1/3 |
| 3 | 2 | 8T | 1/8, 3/8, 5/8, 7/8 | A(3/8)/A(1/8) = 1/3, A(5/8)/A(1/8) = 1/5, A(7/8)/A(1/8) = 1/7 |

Union over legs = D₃ = {1/8, 1/4, 3/8, 1/2} within the Nyquist window [0, 1/2] (5/8, 3/4, 7/8 alias
to 3/8, 1/4, 1/8 under real-signal folding; state the convention and test the unfolded spectrum of
the complex-valued S(ν) if the readout phase is tracked).

Three independent, preregisterable claims come out of this table, and no published experiment tests
any of them:

- **C1 (ladder completeness).** All of {1/2, 1/4, 1/8} appear at 5σ in a single P8 run, on legs
  1, 2, 3 respectively, with cross-leg leakage below 3σ (leg 3 must **not** carry a strong 1/2).
- **C2 (odd-harmonic amplitudes).** [CORRECTED 2026-07-30: A(3/8)/A(1/8) = 0.414214 ± 0.07;
  A(3/4)/A(1/4) is identically 1 and is not a test. See notes/reanalysis_2309_11560.md §5.6.]
  The measured ratio A(3/8)/A(1/8) = 1/3 ± 0.07 and
  A(3/4)/A(1/4) = 1/3 ± 0.07. Deviation from 1/3 is a *calibrated* rigidity measure: it grows as
  the counter's cycle becomes imperfect, and it is a far more sensitive probe of ladder integrity
  than peak height (which decoherence also suppresses).
- **C3 (no odd rungs).** No 5σ peak at 1/3, 1/6, 1/5, 1/7 on any leg, at any ε ≤ 0.15, at any
  N₀ ≤ 8. This is the negative half of H1′ measured inside its own class.

**What no published experiment has cleanly shown, stated precisely:** a second rung has been shown
once (S7: 4T on qubits via emergent ℤ₄, IBM `ibmq_cairo`, N = 8, 20 periods, plus ED/tMPS to N = 32),
so 4T is *not* virgin territory — but (i) it was shown **alone**, never simultaneously with the 2T
rung as a graded tower, (ii) its odd-harmonic amplitude ratio was never extracted, and (iii) the
**third rung 8T has never been observed on any platform** (searched; S7's own discussion names it as
open: "a realistic generalization of our spin-1/2 system construction that supports DTCs beyond
period-quadrupling makes for a good avenue for future theoretical and experimental studies").
S9 ("Hierarchical time crystals", Jan 2026) is the only *nested* temporal-SSB proposal and it
produces a **devil's staircase with fractional locking ratios**, i.e. the opposite of a 2-power
ladder — which is exactly why P8's strictly-cyclic, dissipation-free, short-range construction is
the discriminating design rather than a variation on it.

---

## 6. What this note commits the program to

1. **PREDICTIONS.md H1 must carry a FIRED status line** (appended, not edited — registry discipline),
   naming arXiv:1910.07539 as the falsifier and H1′ as the repair. Done in this round.
2. **First action is free:** re-analyse S7's Fig. 4b full-range spectra (or re-run its 12-qubit ED)
   for the absence of odd-denominator peaks. That is a laptop afternoon and it decides H1′ at k = 2.
   **DONE 2026-07-30 (task #114): H1′ CONFIRMED at k = 2. See notes/reanalysis_2309_11560.md
   and experiments/dtc_z4_reanalysis.py.**
3. **The distinctive measurement is P8** (§5.2), and its distinctive number is the odd-harmonic ratio
   1/3 (§5.3, C2), not the existence of a subharmonic.
4. **The self-falsifier P3 must be run in the same campaign**, or the campaign is confirmation-seeking.
   H1′ is only worth having because P3 can kill it.
5. **D2 in PREDICTIONS.md ("subharmonic = darkness", both = v₂) inherits this note's class clause.**
   In P8, "darkness" would have to mean: leg j is invisible to any probe that averages over 2^{j}
   periods. That is a *testable* restatement (a stroboscopic probe at period 2^{j−1} sees leg j as
   static), and it is the only non-vocabulary reading of D2 this design supports. D2's
   vocabulary-risk flag stands.

---

## Appendix: the corpus-side arithmetic, stated so the physics claim cannot hide behind it

The divisor lattice of ℤ/2^k is the chain 1 | 2 | 4 | … | 2^k — a **total order**, which is why
"ladder" and not "lattice" is the right word, and why the predicted spectrum support D_k is a
*nested* family D₁ ⊂ D₂ ⊂ … rather than an unstructured set. The corpus facts this leans on are
exactly two: (i) the v₂ filtration is a filtration (`FoldNetwork.lean`'s exact-height theorem: mode
r survives exactly v₂(r) steps), and (ii) `crystal_eq_stationary` (the crystal is time's fixed-point
set, so the *oscillating* sector is the complement — the dyadic/high-v₂ modes). Neither fact says
anything about a Floquet Hamiltonian. The bridge from (i)+(ii) to a laboratory ℤ/2^k drive is the
*design of P8*, not a theorem: P8 builds a physical system whose drive group is ℤ/2^k and whose
shells are legs, so that (i) becomes an observable. That is the honest status — the theory supplies
the target structure and the graded-amplitude prediction; it does not derive that any natural system
is of this form. The token bridge (PREDICTIONS.md §H scope note) is untouched by anything here.

---

# Macroscopic companions (2026-07-30, orchestrator concept note; user links: Floquet theory, Mathieu functions; hardening banked for the designer)

The user asks for a macroscopic realization, e.g. with light. The
Mathieu connection makes three available, ordered by cost.

## The Mathieu frame (why /2 is classically privileged)

Parametric resonance IS the Mathieu equation; its instability tongues
sit at ω₀ ≈ n·(f/2), and the FIRST tongue — response at f/2, the
subharmonic — is the widest, with tongue widths shrinking like ε^n in
the drive strength. Division by 2 is the classically robust parametric
process; genuine /3 frequency division is not a Mathieu tongue at all
(it needs cubic/dissipative locking — a different process class).
Classical driven systems also select the dyadic cascade dynamically:
the universal Feigenbaum route to chaos is 2 → 4 → 8 → …, with odd
periods appearing only as narrow windows inside chaos. The classical
world already prefers the dyadic ladder; the proposals below make the
preference a measured, graded object.

## M1 — LIGHT: the cascaded degenerate-OPO tower (the flagship)

A chain of degenerate optical parametric oscillators (χ⁽²⁾ cavities),
each dividing frequency by exactly 2: pump ω → ω/2 → ω/4 → ω/8. Each
stage is one v₂ shell IN LIGHT; the output comb {ω/2^l} is the dyadic
tower as an optical spectrum, on a table.
Measurables: (i) the tower itself (three rungs beats every DTC
platform — 8T has never been seen in matter; ω/8 is routine-adjacent
in optics); (ii) tongue width vs rung (predicted geometric narrowing —
the optical analogue of the rigidity grading); (iii) phase-coherence
across rungs (each divide-by-2 has a ℤ₂ phase choice — the cascade's
phase lattice is the divisor lattice, and phase-slip statistics probe
it); (iv) THE CLASS-BOUNDARY PROBE: attempt /3 division in the same
hardware — predicted to require leaving the quadratic-parametric class
(cubic nonlinearity or injection locking), never to arise
spontaneously. Existing art: optical frequency division and cascaded
downconversion exist separately; the graded-tower measurement (widths
+ phase lattice + the /3 exclusion, in one device) does not.

## M2 — WATER: nested Faraday waves (the demonstrator)

Faraday's 1831 experiment is the original macroscopic period-doubler:
a vertically shaken tank shows surface waves at f/2 (a Mathieu tongue,
visibly). The nested protocol (P8's fluid form): modulate the drive
AMPLITUDE at f/2 to open a second parametric process at f/4 — two
rungs of the tower in a water tank, visible by eye with strobing.
Cheap enough for a classroom; the point is not precision but that the
dyadic tower is substrate-independent, as a constraint layer should
be.

## M3 — ELECTRONICS: the parametric divider chain (the engineering echo)

Microwave engineering has known for decades that regenerative/varactor
parametric dividers do /2 natively and odd division needs added mixer
topology. A chain of off-the-shelf /2 dividers is the tower in RF;
the measured robustness asymmetry (/2 spontaneous, /3 engineered) is
the class boundary as an engineering fact. Zero new physics — its
value is as the cheapest quantitative dataset for the tongue-width
grading.

## Honesty notes

These test the TYPE's classical shadow (Mathieu/parametric structure),
not quantum eigenstate order: no MBL, no entanglement class boundary —
the α*/wormhole question does not arise here, which is exactly why the
classical version is clean. The Feigenbaum framing is kept structural
(the cascade is dyadic) with no claim on δ = 4.669. Registry entry H7
records the prediction: in quadratic-parametric platforms the
spontaneous subharmonic lattice is exactly the dyadic tower; odd
division demands a nameable class exit.
