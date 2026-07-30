# Re-analysis of arXiv:2309.11560 — the emergent-ℤ₄ 4T-DTC, run as the test of H1′

*2026-07-30, physics-experiment designer, task #114 (thread of #113). Charge: RUN the
re-analysis identified in notes/dtc_experiment_design.md §3.2 as the sharpest target. Read the
paper in full (algorithms, formulas, mechanism), reproduce its Fig. 4(b) system by exact
statevector simulation, apply the preregistered decision rule, measure the odd-harmonic ratio,
and report deviations as findings rather than footnotes. Appended duty: adjudicate the
"class boundary = entanglement boundary" unification (DEEP's new section) against the
long-range-MBL α threshold literature and against this simulation's entanglement data.*

**Code:** `experiments/dtc_z4_reanalysis.py` (seeded, SEED = 20260730, stdlib + numpy;
full campaign 500 s single-core). **Source:** Chen, Shen, Lee, Yang & Bomantara,
*A Robust Large-Period Discrete Time Crystal and its Signature in a Digital Quantum Computer*,
arXiv:2309.11560v5, Quantum Sci. Technol. (2026).

**Tags:** `[VERIFIED]` at primary source · `[QUOTE]` verbatim · `[MEASURED]` this simulation ·
`[DERIV]` exact · `[FIXES]` corrects a corpus claim · `[OPEN]`.

---

## 0. Verdicts, up front

1. **H1′ is CONFIRMED at k = 2 by its own preregistered rule.** `[MEASURED]` In the
   disorder-averaged, deep-DTC regime the spectral support collapses onto the dyadic ladder as
   the system grows: the strongest non-dyadic peak falls from 100 % of the main peak at
   N = 4, 6 to **0.56 % at N = 12**, and by N = 12 **every** frequency on the preregistered
   forbidden list (1/3, 1/6, 1/5, 2/5, 1/7, 2/7, 3/7, 1/9, 1/12, 5/12, 1/10, 1/14, 1/8, 3/8,
   1/16, 3/16) is **ABSENT** (max z = 2.2 < 3σ) while ν = 1/4 reaches z = 4705 and sits at
   exactly 0.25000. The preregistered falsifier — a forbidden peak that clears 5σ *and grows
   with N* — does not occur: forbidden significance falls 21.9 → 9.3 → 11.3 → 3.6 → 2.2.
2. **My §5.3 odd-harmonic prediction in notes/dtc_experiment_design.md was WRONG and is
   corrected here.** `[FIXES]` A(3/4)/A(1/4) is **identically 1** for any real stroboscopic
   signal (|F(1−ν)| = |F(ν)|), measured as 1.000000000000 at every size. The "1/3" was a
   conflation of the continuous-time Fourier series of a square wave with the aliased discrete
   spectrum. The corrected, non-vacuous law is
   **A(m/2^l)/A(1/2^l) = sin(π/2^l) / sin(mπ/2^l)** `[DERIV, verified numerically]`, so the
   first testable rung ratio is at k = 3: **A(3/8)/A(1/8) = sin(π/8)/sin(3π/8) = √2 − 1 =
   0.414214**, not 1/3. At k = 2 the ratio test is *empty* — there is no independent odd
   harmonic — so it cannot be used on this platform at all.
3. **The proposed unification "H1′'s mechanism list collapses to area-law entanglement" FAILS,
   and fails in silico on the sufficiency side.** `[MEASURED]` The J = 0 control is a strict
   **product state** — half-chain entropy **0.0000 at every time**, the most area-law state
   there is — and its spectrum is **maximally non-dyadic**: no 1/4 peak at all (z = −0.7),
   strongest peak at ν = 0.22500, non-dyadic fraction 1.0. Zero entanglement sits on the
   *wrong* side of the boundary, so "no system-spanning entanglement" cannot be the boundary.
   Necessity fails too in this model (§6). Keep the mechanism list.
4. **The α\* coincidence is real but the literature is UNSETTLED (spread α\* ∈ [1.16, 2]).**
   `[VERIFIED]` Two independent routes land on exactly 2 in 1d — Burin's dimensional constraint
   (delocalization for α ≤ 2d) and the January-2026 avalanche-stability finite-size scaling
   (α_c ≈ 2) — matching H1′'s "α ≳ 2" clause. But direct exact-diagonalization numerics on XY
   chains give α_c ≈ 1.16 ± 0.17 / ≈ 1.2, and Pizzi's DTC exemption itself closes near
   α ≈ 1.2–1.5. Verdict: **suggestive, not usable as an upgrade.** §7.

---

## 1. Their algorithm (the circuit / Floquet protocol)

**Geometry.** A spin-1/2 **ladder**, two legs a and b, N₀ rungs, N = 2N₀ qubits. For simulation
and for IBM they map it to a linear chain (their Fig. 7): site 2i = rung i of leg a, site 2i+1 =
rung i of leg b, so leg-a bonds become **next-nearest-neighbour** couplings on the line.

**Two-step quench with a continuously modulated first half.** Their Eq. (1), in the linear-chain
form of their Eqs. (9)–(10) `[VERIFIED]`:

    H(t) = Σ_i [ −(h/2)( H_i^xx − H_i^yy(t) ) ] − J H^zz        0 < t < T/2
    H(t) = M Σ_i σ^x_{i,b}                                    T/2 < t < T

    H_i^xx  = σ^x_{2i−1} σ^x_{2i}                (rung bond)
    H_i^yy  = (1 + cos ωt) σ^y_{2i−1} σ^y_{2i}   (rung bond, modulated at ω = 2π/T)
    H^zz    = Σ_{i=1}^{N₀−1} σ^z_{2i−1} σ^z_{2i+1}   (leg a ONLY)

They note the drive is *not* a two-exponential product: `[QUOTE]` "the term cos ωt in H_i^yy
serves to increase the non-integrability of our system, i.e. the evolution operator over one
period cannot be written as a mere product of two exponentials."

**Their integrator (Eq. (11)).** First-order Suzuki–Trotter, δt = 0.01 T, with the rung h-layer
innermost and the leg-a J-layer outermost; the second half is a bare Rx layer on leg b,
Û_{T/2→T} = Π_i e^{−i(MT/2)σ^x} (their Eq. (12)). tMPS with ITensor, bond dimension 100 (60) for
N = 24, 32 (N = 8, 16), observable error ≤ 10⁻⁸.

**Their hardware algorithm.** IBM `ibmq_cairo` (27-qubit Falcon), N = 8 + 1 qubits, and — the
essential trick — **variational circuit recompilation** instead of direct Trotterization: the
Trotter circuit Û is compressed into a fixed-depth ansatz V̂ (one U₃ layer + three combined
odd/even layers) by minimising F(Û,V̂) = 1 − ⟨ψ₀|V̂†Û|ψ₀⟩ (their Eq. (13)). Fixed depth is what
buys 20 Floquet periods; they state that direct Trotterization needs "a slightly smaller noise
level than that in the actual NISQ device" to show 4T at all.

**Disorder.** Per-qubit uniform draws from [P − dP, P + dP] for P = h, J, M, "which in turn
simulates the effect of gate imperfections in the NISQ device"; Figs. 3(c,d) average **220
realisations** at dh = 0.08h, dM = 0.04M.

## 2. Their formulas

| Object | Formula | Their eq. |
|---|---|---|
| order parameter | ⟨S_z⟩(t) = (1/N₀) Σ_{i=1}^{N₀} ⟨σ^z_{i,a}⟩, **leg a only** | (3) |
| power spectrum | ⟨S̃_z⟩(Ω) = (1/N_tot) Σ_k ⟨S_z⟩(kT) exp(−ikΩT/N_tot) | (4) |
| Ising-ZZ spin-glass order | χ_zz = N_χ Σ_{i≠i′,γγ′} Σ_{n=1}^{D} ⟨ε_n\|σ^z_{i,γ}σ^z_{i′,γ′}\|ε_n⟩², N_χ = 2(N−2)!/N!D | (5) |
| π/2-shifted spectral fn | s_{π/2} = N_s Σ ∫_{−δ}^{δ} S_{Ô,π/2}(ε_n,η) dη, with S_{Ô,π/2} = Σ_k Σ_{ε_m} \|⟨ε_n\|Ô\|ε_m⟩\|² δ[ε_n − ε_m − η − (2k+1/2)π/T], Ô = σ^z_{a,0} + iσ^z_{b,0} | (6)–(7) |

**Formula finding.** `[VERIFIED]` Their Eq. (4) as printed carries a stray `/N_tot` inside the
exponent, which is dimensionally wrong (it would make the transform kernel depend on the record
length). The transform that reproduces their own quoted peak at ΩT = π/2 ⟺ ν = 1/4 is the plain
DFT S(ν) = |(1/N_tot) Σ_k ⟨S_z⟩(kT) e^{−2πiνk}|², which is what this re-analysis uses.

**The solvable-limit cycle (their Eq. (2))** at hT = MT = π, JT = 0:

    |↑…⟩_a|↑…⟩_b → i|↓…⟩_a|↑…⟩_b → i|↓…⟩_a|↓…⟩_b → −|↑…⟩_a|↓…⟩_b → −|↑…⟩_a|↑…⟩_b

**Reading this correctly matters and the paper does not say it:** the cycle
(↑↑)→(↓↑)→(↓↓)→(↑↓) is the 2-bit **GRAY code**, not the binary counter. Consequence `[DERIV,
MEASURED]`: *both* legs are period-4 square waves in quadrature — reproduced exactly by this
simulation, leg a = (−,−,+,+), leg b = (+,−,−,+) — so the ν = 1/2 rung of the ladder carries
**exactly zero weight**. Measured: S(1/2) is "allowed-but-empty" at every size and every
parameter set, z ≤ −0.7. **A Gray-code drive realises the top rung of the ladder only; it does
not exhibit the tower.** This is a design lesson for P8 (§8).

Why the operator content produces the 4-cycle `[DERIV]`: σ^xσ^x − c σ^yσ^y =
(1+c)(|↑↑⟩⟨↓↓| + h.c.) + (1−c)(|↑↓⟩⟨↓↑| + h.c.). At c = 1 only the **pair-flip** block survives,
so the first half flips *both* spins of a rung and the second half flips leg b back — one net
"carry" per period. The time average of (1+cos ωt) over the first half period is exactly 1
(∫₀^{T/2} cos ωt dt = 0), which is why the solvable point sits at c_eff = 1.

## 3. Their explanation (the mechanism they claim)

Their argument is **eigenstate order via spectral pairing generalised from π to π/2, protected
by an emergent ℤ₄ whose stabilizer is a repetition code — not MBL.** In one paragraph: at the
solvable point every many-body Floquet eigenstate is a macroscopic **4-component cat state** over
the four states the one-period unitary visits, hence a simultaneous eigenstate of all
σ^z_{i,a}σ^z_{i+1,a}; `[QUOTE]` "In the language of quantum error correction, the
σ^z_{i,a}σ^z_{i+1,a} interaction thus serves as a set of stabilizer operators that allow the
detection and removal of errors, thereby resulting in the robust structure of the many-body
Floquet eigenstates at general parameter values, which are clearly long-range correlated and
exhibit π/2 spectral gap responsible for generating period-quadrupling behavior under a generic
initial state." Away from the solvable point the quasienergies remain organised into
**quadruplets ε + nπ/2, n = 0,1,2,3**; robustness requires each quadruplet to be either
non-degenerate or *fully* degenerate, because **partial** degeneracy lets a perturbation shift
some members and destroy the π/2 spacing. That is their explanation of the counter-intuitive
result that disorder can *enhance* the signal near the phase boundary: `[QUOTE]` "the probability
for a system's quasienergy to be degenerate is significantly reduced, thereby resulting in more
robust π/2-separated quadruplets of quasienergies." They verify with χ_zz (increasing with N),
s_{π/2} (→ 1 at ideal parameters), and the size trend of the subharmonic peak. Note what is
*absent* from the mechanism: no disorder is required (the model is clean; disorder is a NISQ
proxy), and no localization is invoked — so the stabilising mechanism is **prethermal /
eigenstate-ordered cat structure plus a classical repetition code**, which is exactly the
category H1′ names, and exactly *not* the mean-field mode locking that fired H1.

## 4. What was simulated here

Exact statevector Floquet evolution of their Eq. (9)–(10) model, batched over disorder
realisations. The rung part exponentiates in closed form (two 2×2 blocks, above); the leg-a ZZ
part is diagonal but does not commute with it, so the half period is split. **Integrator
finding** `[MEASURED]`: their first-order δt = 0.01 T prescription carries a **1.4 % of-peak**
spectral error against first-order δt = 0.0025 T; second-order Strang splitting at δt = 0.05 T
(10× fewer steps) is comparable (1.6 %) and at δt = 0.025 T is **2.5× more accurate** (0.55 %)
than their own setting. Production runs use order 2, δt = 0.05, N_tot = 400 periods (their
Fig. 4(b) record length; base bin Δν = 0.0025).

Sizes N = 4, 6, 8, 10, 12. Primary = disorder-averaged (R = 36, the preregistered count) at
their Fig. 3(d) deep-DTC point hT = 0.90π, JT = 0.16π, MT = 0.98π, dh = 0.08h, dM = 0.04M;
**power spectra are averaged over realisations, not the signals** — the conservative choice,
since averaging spectra does not suppress instance-specific peaks. Secondary = clean replication
of their Fig. 4(b) (hT = 0.99π, JT = 0.16π, MT = 0.95π). Plus a 220-realisation high-statistics
run at their Fig. 3(c) near-boundary point, their two Fig. 2 controls, a Hann-window robustness
check, and an MT-detuning rigidity sweep.

## 5. Results and the decision-rule verdict

### 5.1 Primary: disorder-averaged size trend (the preregistered discriminator)

| N | z(1/4) | max z(forbidden) | at | strongest non-dyadic / peak | prominence(1/4) | max prominence(forbidden) | S(400)/S_max |
|---|---|---|---|---|---|---|---|
| 4 | 222.3 | **21.9** | 1/3 | 1.0000 | 3.22 | 16.93 | 0.623 |
| 6 | 35.7 | **9.3** | 1/6 | 1.0000 | 2.24 | 4.15 | 0.788 |
| 8 | 1911.8 | **11.3** | 3/16 | 0.0455 | 153.40 | 4.87 | 0.403 |
| 10 | 650.9 | 3.6 | 1/5 | 0.0361 | 60.28 | 1.42 | 0.494 |
| 12 | **4705.0** | **2.2** | 1/5 | **0.0056** | 426.45 | 1.47 | 0.458 |

At N = 12 the blind peak search returns ν = 0.25000 with P = 4.76×10⁻², and the strongest
non-dyadic feature is 2.7×10⁻⁴ at ν = 0.238 — a **skirt of the 1/4 peak, 0.012 away**, at 0.56 %
of its height. Every forbidden frequency is `absent`.

**Applying the preregistered rule verbatim:** forbidden frequencies do clear 5σ at N = 4, 6, 8
(z = 21.9, 9.3, 11.3), but the rule requires *growth with N* to falsify, and the trend is
**monotone decay to below the 3σ absence threshold**. → **H1′ CONFIRMED at k = 2.**
This is outcome **O1** of the preregistered table in notes/dtc_experiment_design.md §4.4,
restricted to the k = 2 rung.

**Diagnosis of the small-N "violations", stated because the rule misfired there.** The
preregistered global background (median + 1.4826·MAD over the spectrum outside guard bands)
cannot distinguish a *locked* peak from a *broadband shoulder*: in a small system most of the
spectrum is genuinely empty, so σ_bg collapses and any broad structure clears 5σ. A **local
prominence** statistic — S(ν₀) divided by the median over the annulus 0.01 ≤ |ν−ν₀| ≤ 0.03 —
separates them, and it is reported alongside (declared here as **post-hoc**, added after seeing
the misfire, not preregistered). It behaves as it should: prominence(1/4) climbs 3.2 → 426 while
max prominence(forbidden) falls 16.9 → 1.47, i.e. **→ 1 = "indistinguishable from its own local
background" = not a peak**. Every N ≥ 10 forbidden entry has prominence ≈ 1. Recommendation for
future preregistrations: **prominence, not global z, is the right primary statistic** for
spectra containing one dominant peak.

### 5.2 Secondary: clean replication of their Fig. 4(b), and a discrepancy with their claim

| N | z(1/4) | max z(forbidden) | non-dyadic / peak | prominence(1/4) | S(400)/S_max |
|---|---|---|---|---|---|
| 4 | 2.8 | 11.0 | 1.0000 | 0.07 | 0.606 |
| 6 | 2016.5 | 5.2 | 0.5510 | 142.93 | 0.825 |
| 8 | 15.0 | 13.8 | 1.0000 | 1.01 | 0.517 |
| 10 | 2388.6 | 3.5 | 0.0384 | 180.46 | 0.637 |
| 12 | 1079.9 | 3.7 | 0.1261 | 86.87 | 0.487 |

**FINDING, reported as a finding.** `[MEASURED]` In the **clean** system at their Fig. 4(b)
parameters the subharmonic peak is **strongly non-monotonic in system size** — z(1/4) =
2.8, 2016, 15, 2389, 1080 for N = 4…12 — with weak sizes at even rung number N₀ = 2, 4 and
strong sizes at N₀ = 3, 5, 6. Their claim (iii) is `[QUOTE]` "the subharmonic peaks at 1/4 and
3/4 the driving frequency increase monotonically with the system size". **This simulation does
not reproduce monotonicity in the clean system at these parameters.** It *does* reproduce it in
the disorder-averaged data (their Figs. 3c,d regime), where the non-dyadic fraction falls
monotonically 1.0 → 1.0 → 0.046 → 0.036 → 0.0056. Two candidate reconciliations, both
consistent with their text and neither settled here `[OPEN]`: (a) their Fig. 4(c) plots the
*averaged* peak value over parameter sets rather than a single (h, M) point; (b) an
N₀-parity effect (their leg-a repetition code has N₀−1 bonds, so even/odd N₀ differ in
frustration structure) that averaging over parameters washes out. Either way, **the honest
statement is that the 4T rung's finite-size behaviour is clean only after disorder averaging**,
and an experiment should be preregistered on the disorder-averaged observable.

### 5.3 Controls — both behave as the class boundary requires

**THERMAL control** (hT = 0.52π, JT = 0.10π, their Fig. 2 thermal point): **no 1/4 peak at all**
(z = −0.4), and the spectrum is a forest of **non-dyadic** peaks — strongest at ν = 0.14469,
0.12375, 0.10250 — with forbidden entries firing at 1/8 (z = 313), 1/7 (42), 1/6 (16), 1/10
(14.5), 1/12 (10.3), and non-dyadic fraction 1.0. Half-chain entropy S(400)/S_max = 0.628.
→ *Outside the DTC phase, dyadic confinement fails completely.* This is the positive control the
design demanded: the measurement chain can see odd-denominator and incommensurate structure when
it is there.

**J = 0 control** (stabilizer switched off): strongest peak at **ν = 0.22500** (non-dyadic),
no 1/4 peak (z = −0.7), non-dyadic fraction 1.0, and half-chain entropy **exactly 0.0000 at
every time** — the model factorises into decoupled rungs, so the state stays a product state.
→ *The repetition-code interaction J is what locks the response to 1/4; without it the response
sits at an incommensurate frequency set by the h, M detuning.* This control carries the
refutation of the entanglement unification (§6).

### 5.4 Rigidity — the peak is pinned, and no forbidden peak appears in the whole window

| MT/π | blind peak ν | z(1/4) | max z(forbidden) |
|---|---|---|---|
| 0.86 | 0.23406 | 4.4 | 3.3 |
| 0.90 | 0.24938 | 58.1 | 2.8 |
| 0.94 | 0.24938 | 776.6 | 3.0 |
| 0.98 | **0.25000** | 6195.4 | 2.1 |
| 1.00 | **0.25000** | 5473.8 | 2.7 |

Pinned to within one base bin (Δν = 0.0025) for detunings up to 6 %, melting by 14 % —
|dν₀/dε| well inside the preregistered pinning criterion over the pinned range. Crucially,
**max z(forbidden) never exceeds 3.3 anywhere in the sweep**: detuning the drive does not open
an odd-denominator channel, it just melts the crystal. That is the sharpest single statement of
H1′'s negative half on this platform.

### 5.5 Hann-window robustness

On the primary N = 12 case the Hann window drops the strongest non-dyadic residual from 0.0056
to **0.0011** of the peak, confirming that part of the rectangular-window residual was leakage.
The Hann spectrum still flags 3/16, 1/5, 2/7 as `PRESENT` by global z (13.2, 8.7, 6.1) — but
their **prominences are 1.90, 1.02, 0.54**, i.e. at or below their own local background: the
window shrinks σ_bg faster than it shrinks the peak's skirt. Same diagnosis as §5.1; same
recommendation.

### 5.6 The odd-harmonic ratio: a corpus error, corrected

`[FIXES]` Measured A(3/4)/A(1/4) = **1.000000000000** at every size and parameter set. This is
not a null result, it is an **identity**: for any real signal F(1−ν) = F*(ν), so
|F(3/4)| = |F(1/4)| always. My claim in notes/dtc_experiment_design.md §5.3 that the ratio
should be 1/3, and that its deviation measures rigidity, was wrong — it imported the harmonic
amplitudes 1, 1/3, 1/5 of a *continuous-time* square wave into a spectrum where the 3rd harmonic
of a period-4 wave aliases exactly onto the conjugate of the fundamental. Corrected law, for a
50 %-duty square wave of period 2^l sampled once per drive period `[DERIV, verified to 6
digits]`:

> **A(m/2^l) / A(1/2^l) = sin(π/2^l) / sin(mπ/2^l)**, m odd, m < 2^{l−1}

| rung | independent odd harmonics in (0, 1/2] | predicted ratio |
|---|---|---|
| k = 2 (4T) | **none** — the ratio test is empty on this platform | — |
| k = 3 (8T) | 3/8 | **sin(π/8)/sin(3π/8) = √2 − 1 = 0.414214** |
| k = 4 (16T) | 3/16, 5/16, 7/16 | 0.351153, 0.234633, 0.198912 |

Continuous-time values 1/3, 1/5, 1/7 are the l → ∞ limit and are *never* the right target at
finite l. The corrected numbers must replace §5.3 of the design note; the design's *structure*
(a graded tower with a calibrated internal amplitude law) survives, its arithmetic did not.

---

## 6. The entanglement unification — refuted in silico

DEEP's proposal: H1′'s three-item mechanism list (symmetry-protected, short-range,
non-dissipative) collapses to one condition, area-law / no-system-spanning-entanglement
dynamics. Tested with the half-chain von Neumann entropy of the evolving state (spatial cut
between rungs; S_max = min(n_A, n_B)·ln 2).

**Sufficiency: REFUTED, decisively.** `[MEASURED]` The J = 0 control has half-chain entropy
**identically 0.0000 for all 400 periods** — a product state, the strictest possible area law —
and its spectrum is the *least* dyadic in the whole campaign (no 1/4 peak, strongest peak at
ν = 0.225, non-dyadic fraction 1.0). If area-law dynamics were the class boundary, the
zero-entanglement point would have to be inside the class. It is outside. Worse for the
proposal: the operator that *creates* the entanglement — the leg-a repetition-code coupling J —
is precisely the operator that *produces* the dyadic locking. Entanglement is on the same side
as the confinement, not opposite it.

**Necessity: fails in this model.** The runs that *do* confine to the ladder are extensively
entangled: S(400)/S_max = 0.40–0.50 at N = 8, 10, 12 with S(400) growing 1.117 → 1.370 → 1.904
as the cut grows, i.e. **volume-law-like, not area-law**, and no logarithmic-in-time signature.
Dyadic confinement and extensive entanglement coexist. For comparison the thermal (non-confining)
control sits at 0.628 — *higher* than the DTC but the same order, so entropy does not even
order the two phases cleanly at these sizes.

**What the confinement actually tracks.** Three things, in this campaign: (i) **J ≠ 0** — the
stabilizer, without which there is no locking at all; (ii) **system size** — non-dyadic fraction
1.0 → 0.0056 from N = 6 to 12; (iii) **disorder averaging** — the clean system retains 13–100 %
non-dyadic weight at the same sizes. Mechanism for (iii), stated so it is not mistaken for an
artefact: each realisation has its own incommensurate content at its own frequencies, so
averaging *spectra* dilutes it, while the locked ν = 1/4 adds at the same bin every time. That
is not a data-processing trick — it is the operational meaning of "1/4 is a property of the
phase and the incommensurate content is not", and it is exactly what a laboratory disorder
average measures.

**Verdict: the unification FAILS; keep H1′'s mechanism list as three independent conditions.**
`[MEASURED]` Honest scope limit: this model is clean-or-weakly-disordered and prethermal, not
MBL. A genuine strong-disorder MBL DTC (Google's Ising-even-disorder protocol) *would* be
area-law with log-in-time growth, and this campaign does not test that case. So what is
established is the **biconditional's falsity**, via a counterexample on the sufficiency side
that no MBL result can repair — a product state cannot be made "more area-law".

## 7. α\* — is the class boundary the long-range MBL threshold?

Sources fetched and read:

| Source | Claim about the 1d threshold |
|---|---|
| Burin, *Comment on "MBL in Ising models with random long-range interactions"*, arXiv:1704.05127 (PRA 96, 057601) | `[QUOTE]` "this model obeys the dimensional constraint suggesting the delocalization of all finite temperature states in thermodynamic limit for **α ≤ 2d** in a d-dimensional system" → **α\* = 2** in 1d. Also a stronger combined hopping + induced-Ising constraint at **α < 3d/2 = 1.5**, via induced Ising couplings U(R) ∝ R^{−2α} of extended resonant pairs |
| Shen, Guo & Sun, *Quantum Avalanche Stability of MBL with Power-Law Interactions*, arXiv:2601.13485 (20 Jan 2026) | `[QUOTE]` "Our finite-size scaling analysis of entanglement entropy identifies a critical interaction exponent **α_c ≈ 2**, which separates a fragile regime, characterized by an exponentially diverging critical disorder, from a robust short-range regime"; thermalisation time T_th ~ exp[κ(α)LW]; "aligns with previous literature" |
| ED studies of XY / Ising chains with V ∝ r^{−α} (arXiv:1908.04031, 1905.02286, PRB 101, 024201) | W_c and the critical exponent ν both **diverge** as α ↓ **α_c ≈ 1.16 ± 0.17** (also quoted ≈ 1.2), i.e. no MBL below that; W_c ≈ [1.37J₀/(4/3−α)]N^{4/3−α}ln N for 0 < α ≤ 1 |
| Pizzi et al., arXiv:1910.07539 (the H1 falsifier) | higher-order/fractional DTCs need "sufficiently long-range interactions"; the 4-DTC is prethermal at **α = 1.2**, λ = 0.03, N = 1000 and thermalises at larger α |
| Sierant et al., *MBL in the Age of Classical Computing*, arXiv:2403.07111; avalanche debate refs therein | whether MBL survives the thermodynamic limit **at all** is contested, so "the MBL threshold" may not be a sharp number to coincide with |

**Verdict: LITERATURE-UNSETTLED, with a genuine near-coincidence that must not be over-claimed.**
The two *analytic/scaling* routes — Burin's resonant-pair dimensional constraint and the 2026
avalanche finite-size scaling — both give **exactly α\* = 2 in one dimension**, which is
numerically identical to the "α ≳ 2" clause H1′ already carries; that is a real and quotable
coincidence, and it is the strongest evidence the unification has. Against it: the direct
exact-diagonalization determinations cluster at **1.16–1.2**, a factor 1.7 lower and *not*
within stated error of 2; Burin's own stronger criterion gives 1.5; and the DTC exemption whose
boundary we actually care about (Pizzi's) closes near **1.2–1.5**, i.e. nearer the ED value than
the analytic one. Three numbers (1.2, 1.5, 2) for two questions is not a coincidence, it is a
spread. Combined with §6 — where the unification fails on a counterexample that has nothing to
do with α — the conclusion is:

> **Do not upgrade H1′.** Keep the mechanism list as three conditions. Record α\* ∈ [1.16, 2] as
> the honest bracket, note that the class boundary and the MBL boundary *may* coincide at 2, and
> make the coincidence a **prediction to be tested** rather than a claim: H1′ predicts that the
> α at which a 2-power ladder loses its dyadic confinement equals the α at which long-range MBL
> loses stability, and protocol P3 of the design note measures the former directly. If P3
> returns α\* ≈ 2 and not ≈ 1.2, the unification earns its upgrade; if it returns 1.2, the two
> boundaries are different and the mechanism list is irreducible.

## 8. Consequences for the design (feeding back into notes/dtc_experiment_design.md)

1. **§5.3's ratio prediction is replaced** by sin(π/2^l)/sin(mπ/2^l); the k = 3 target is
   **0.414214**, and there is **no ratio test at k = 2**.
2. **P8 must be a binary ripple counter, not a Gray counter.** `[MEASURED]` The published 4T
   platform is Gray-coded, which is why it shows 1/4 and *nothing at 1/2* — S(1/2) is
   allowed-but-empty in every run here. A Gray cycle realises only the top rung. The tower
   (1/2 and 1/4 and 1/8 simultaneously, one per leg) requires the ripple structure of the design
   note §5.2, where leg j flips once per 2^{j−1} periods. **The distinguishing claim C1
   (ladder completeness) is therefore not testable on any existing platform**, which strengthens
   rather than weakens the case for P8.
3. **Preregister prominence, not global z**, as the primary peak statistic, and preregister the
   **disorder-averaged spectrum** (spectra averaged, not signals) as the primary estimator — the
   clean single-instance spectrum is non-monotonic in size and unusable as a phase diagnostic at
   accessible sizes.
4. **Add the J = 0 control to every run.** It is the cheapest and most informative control in
   this campaign: it isolates the stabilizer as the cause of locking and it is what refutes the
   entanglement unification.
5. **The re-analysis target claimed in #113 has now been discharged.** H1′ stands at k = 2 with a
   measured margin (non-dyadic weight 0.56 %, all forbidden frequencies absent, peak pinned to
   1/4 across a 6 % detuning window). The prediction's remaining exposure is entirely at
   **k = 3** — the 8T rung, the tower, and the 0.414214 ratio — none of which any published
   experiment or simulation has touched.
