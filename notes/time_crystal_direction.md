# The TIME-CRYSTAL direction: is AIR a time crystal, or a temporal lattice?

*2026-07-22, research agent (branch `claude/autonomous-research-brainstorm-6uyjyw`). Charge: audit
the "AIR = 1D time crystal with register motif" identification of `air_spacetime_crystal.md` against
what a **discrete time crystal (DTC)** actually is, with the same skepticism that already retracted
supersolid, photorefractive, and the "crystallographic restriction ⟹ certification is informational"
pun (`CORRECTION_only_math_certifies.md`). Terminology follows `paper_terminology_policy.md` + all
amendments (never "rung"; decimation step / layer / round). Tags: **[VERIFIED source]** = confirmed
this session against the physics literature; **[EXACT]** = a rigorous, definitional identity;
**[ANALOGY]** = suggestive, not a theorem; **[MISNOMER]** = a term-of-art collision that inverts the
meaning; **[OPEN]** = not settled here.*

---

> **Companion (2026-07-22): the ACTIVE-ENGINE reading.** This note audits the *passive-record* framing
> ("is the AIR **trace** a time crystal?"). The distinct question "could a genuine DTC be the **clock /
> drive that RUNS the operations** — the active engine, not the record?" is audited in
> `time_crystal_engine_reading.md`. Its verdict: still a MISNOMER for "the engine" (the DTC is the driven
> *response*, not the drive; DTCs "do not perform gates or algorithms"), but it salvages two real,
> source-demonstrated auxiliary roles — a rigid **clock-divider** (not an absolute reference) and a
> **protected memory** (2 phases = 1 MBL-protected bit; 36→60-qubit GHZ "safe house"). A DTC is a
> STORE + clock-conditioning element, never compute/certify/engine.

## 0. VERDICT (front-loaded)

**"AIR = time crystal" is a MISNOMER, and it is the *worst kind* — the physics term names the exact
opposite property.** The salvageable math is real and already stated correctly in
`air_spacetime_crystal.md`; only the label "time crystal" must be killed. Point by point:

1. **Is the AIR trace a time crystal or a temporal lattice? → TEMPORAL LATTICE. [MISNOMER for "time
   crystal"]** A discrete time crystal is *defined* by the **spontaneous BREAKING** of
   (discrete) time-translation symmetry — a driven many-body state that responds at a **longer**
   period than the drive [VERIFIED source]. The AIR trace domain has the **opposite** property: the
   transition rule is **uniform** — the same transition polynomial at every clock cycle — which *is*
   discrete time-translation symmetry, **unbroken**. A structure that HAS a symmetry is not a crystal
   that BREAKS it. The AIR domain `⟨g⟩` is a **temporal lattice** (an arithmetic lattice whose
   coordinate is the clock) — equivalently, in the paper's own canon where "crystal" already means
   "imposed arithmetic lattice," it is **the trace crystal oriented along the time axis**. It is NOT
   a (discrete) time crystal. If anything the AIR is the analogue of the **Floquet drive** — the
   symmetric substrate on which a DTC *could* form — not of the symmetry-broken crystal itself.

2. **Is the FOLD (period-doubling `n → n/2`) the time-crystal-like object? → NO, a PUN. [MISNOMER]**
   Period-doubling is indeed the DTC's defining signature, but the two "doublings" are different
   objects that share only the word:
   - **DTC period-doubling:** the *temporal response period* of a *driven dynamical system* doubles
     (`T → 2T`, subharmonic `ω → ω/2`), by **spontaneous symmetry BREAKING** — a slower mode appears.
   - **Fold `x ↦ x²`:** the *lattice constant* of a *static domain* doubles under a **symmetry-
     PRESERVING coarse-graining** (RG decimation / decimation-in-time FFT / FRI fold), which **halves
     the number of sites** (`T → T/2`).
   Opposite symmetry status (breaking vs preserving), opposite direction (adds a slower mode vs
   removes sites), and two different technical senses of "period" (dynamical response period vs
   crystallographic lattice constant). The FRI decimation **tower** is a dyadic multi-resolution
   hierarchy (like a wavelet/FFT cascade), **not** a period-doubling *bifurcation* cascade
   (Feigenbaum) and **not** the single robust `T → 2T` of a DTC. **It is a word-coincidence. Say so.**

3. **What DTC physics transfers to the machine? → NOTHING mechanistic; it is a NAME, not a mechanism.
   [ANALOGY at best]** MBL and prethermalization are mechanisms that stop a *driven, interacting,
   heating* quantum system from thermalizing so that subharmonic order survives [VERIFIED source].
   The AIR/FRI setting has **no drive, no energy, no temperature, no Hamiltonian, no heating, no
   thermalization, and no spontaneous symmetry breaking** — there is nothing for MBL to stabilize and
   no subharmonic to be rigid. The paper's genuine robustness content (the melting curve / T1
   threshold; proximity-gap soundness) is a *different* robustness (distance-from-code / list
   decoding) that neither derives from nor resembles DTC rigidity.

4. **FIX.** Correct `air_spacetime_crystal.md`: retire the label **"time crystal"** (and "spacetime
   crystal"), keep every EXACT statement verbatim, rename the object to **temporal lattice / trace
   crystal (time-axis)**, and record a one-line disambiguation for the paper. This is a *label*
   correction, not a content retraction — the nested-crystal identity `⟨g⟩ ⊂ μ_n` and "uniform
   transition = discrete time-translation symmetry" survive unchanged (indeed the latter is *exactly*
   the fact that makes it NOT a time crystal). Correction appended to `air_spacetime_crystal.md` §7.

**One line:** *The AIR trace HAS discrete time-translation symmetry (uniform rule every cycle); a time
crystal is precisely a system that spontaneously BREAKS it — so "AIR = time crystal" is not an
overstatement, it is an inversion. AIR is a temporal lattice.*

---

## 1. What a time crystal actually IS (verified at source)

The whole audit turns on one definitional fact, so it is pinned to primary sources.

**(a) Ordinary (space) crystal = spontaneous breaking of *continuous* space-translation symmetry.**
The laws of empty space are invariant under *all* translations (a continuous symmetry); a crystal's
ground state is invariant only under a *discrete* subgroup (the lattice). The order parameter is that
the state has **less** symmetry than the Hamiltonian. [VERIFIED source: standard SSB; restated as the
explicit analogy in Wilczek below.]

**(b) Wilczek's time crystal (2012) = the temporal analogue: a ground state that spontaneously breaks
*time*-translation symmetry.** Wilczek proposed, "using the analogy with regular or space crystals —
which break continuous space-translation symmetry to give rise to a space-periodic structure —
systems whose **ground state spontaneously breaks time-translation symmetry** and thus exhibit
enduring periodic (time-crystalline) motion." [VERIFIED source: Wilczek, *Quantum Time Crystals*,
arXiv:1202.2539, PRL 109, 160401 (2012); Shapere–Wilczek, PRL 109, 160402, the classical companion.]
The defining property is **spontaneous symmetry breaking of time**, not "periodic in time."

**(c) The no-go theorem (2015): equilibrium time crystals do NOT exist.** Watanabe and Oshikawa gave
a definition via the *long-time behaviour of the order-parameter two-point correlation function* and
**proved a no-go theorem** ruling out time crystals in the **ground state or the canonical (thermal)
ensemble** of a general Hamiltonian with not-too-long-range interactions. [VERIFIED source: Watanabe–
Oshikawa, *Absence of Quantum Time Crystals*, arXiv:1410.2143, PRL 114, 251603 (2015); Bruno 2013
gave the first counterexamples to Wilczek's specific model.] So a genuine time crystal cannot be an
equilibrium/ground-state object — it must be driven.

**(d) The realized object — the *discrete* (Floquet) time crystal (DTC).** The escape from the no-go
is a **periodically driven (Floquet) system**, `H(t) = H(t+T)`, which has only **discrete** time-
translation symmetry (period `T`). A DTC is a nonequilibrium phase that **spontaneously breaks that
discrete symmetry**: an observable responds at a period that is an **integer multiple** of the drive
period (the standard case `2T` — **period-doubling / subharmonic** `ω/2`). Its three defining
signatures [VERIFIED source: Else–Bauer–Nayak; Khemani–Lazarides–Moessner–Sondhi; Yao et al.; the
Duke/`annurev-conmatphys-031119-050658` review; Randall et al. *Science* 2021]:
   - a **robust subharmonic response** (period-multiplied), reflected in **π-paired Floquet
     eigenstates** with quasi-energy split locked to a rational fraction;
   - **rigidity**: the subharmonic survives an **O(1) range of drive perturbations** (e.g. pulse
     angle away from perfect π), *without fine-tuning* — this is the SSB "rigidity," and it is the
     signature, not the period-multiplication alone;
   - stabilization against heating to infinite temperature by **many-body localization (MBL)**
     (disorder halts energy absorption from the drive — infinite-lived order) or **prethermalization**
     (a large frequency gap suppresses heating for exponentially long times).

**(e) Realizations (2021).** Google's Sycamore processor, 20 qubits — Mi et al.,
*Time-Crystalline Eigenstate Order on a Quantum Processor*, Nature (30 Nov 2021), the first with MBL
stabilization on a processor; and a programmable spin/NV simulator, Randall et al., *Science* 2021
(*Many-body–localized discrete time crystal…*); earlier subharmonic observations Zhang et al. (ions)
and Choi et al. (NV) 2017. [VERIFIED source.]

**The single load-bearing fact:** a crystal — space **or** time — is a **spontaneous-symmetry-breaking**
object: *the state carries LESS symmetry than the law.* This is the yardstick the AIR must be held to.

---

## 2. What the AIR trace actually IS (the symmetry audit)

From `air_spacetime_crystal.md` §1 (source-verified there): the trace lives on the multiplicative
subgroup `⟨g⟩ = {1, g, …, g^{T−1}}`; the clock index `t` is the exponent of `g`; "next row" is
`x ↦ g·x`; and a **fixed** transition polynomial is applied **uniformly to every consecutive row
pair**. Now run the symmetry yardstick of §1 against it.

**(a) The "law" HAS discrete time-translation symmetry.** The AIR constraint system is invariant
under the unit clock shift `t ↦ t+1` (i.e. `x ↦ g·x`): the same transition polynomial holds at every
site (`air_spacetime_crystal.md` fact (d)). This is precisely a **discrete time-translation
symmetry** — the AIR is the analogue of a **Floquet drive of period 1**. [EXACT.]

**(b) Nothing spontaneously breaks it.** A DTC needs a *state* that responds at a *longer* period than
the law's. The AIR has no such object:
   - The "crystal" the identification points at is the **domain lattice `⟨g⟩` itself**, which is
     **imposed by construction** (the clock is discretized by fiat), not a spontaneously emergent
     broken-symmetry state. A space crystal *spontaneously* discretizes *continuous* space; the AIR's
     time is discrete *a priori*. There is no continuous time-translation symmetry present to break,
     and no spontaneity. [EXACT.]
   - The **trace** (the actual computation values) is a deterministic trajectory. That a generic
     trajectory of a time-translation-invariant law is not itself invariant under `t ↦ t+1` is true
     of *every* dynamical system and is **not** what "time crystal" means (it is not a
     period-multiplied *subharmonic*; it is not robust; it is not an order parameter). [EXACT.]

**(c) Verdict on the object.** The AIR domain is a **one-dimensional temporal lattice** — a periodic
structure along the time axis, carrying (unbroken) discrete time-translation symmetry. Within the
paper's canon, where "crystal" is *defined* as "an arithmetic lattice on the circle" (an imposed
periodic structure, not an SSB claim — `general_crystal_theorems_G1-G4.md` §0), calling `⟨g⟩` **"the
trace crystal"** is fine. Attaching the two-word physics term **"time crystal"** is not: that term is
reserved for the SSB-of-time object, whose defining property the AIR lacks — in fact whose *opposite*
the AIR exhibits. [MISNOMER.]

> **Symmetry-status table (the crux in one view).**
>
> | object | governing symmetry | what the "crystal" does to it | SSB? |
> |---|---|---|---|
> | space crystal | continuous space-translation | breaks it → discrete lattice | **yes** |
> | Wilczek time crystal | continuous time-translation (static `H`) | breaks it (ground state moves) — **no-go, WO 2015** | (would-be) |
> | discrete time crystal (DTC) | discrete time-translation (Floquet drive period `T`) | breaks it → period `nT`, subharmonic | **yes** |
> | **AIR trace / `⟨g⟩`** | discrete time-translation (uniform rule) | **preserves it** (same rule every cycle) | **NO** |
>
> The AIR sits on the "preserves it / no SSB" row. That is the definition of *not* a time crystal.

---

## 3. Q2 in full: the fold-as-period-doubling is a PUN

The most tempting rescue (and the one the charge flags to check ruthlessly): the DTC's signature is
**period-doubling**, and the FOLD is literally a halving `n → n/2` (decimation step, canon per
Amendment 6). Is the fold — not the trace — the DTC-like object? **No.** Being ruthless, three
independent ways the analogy fails, any one fatal:

**(i) Different sense of "period."** In a DTC, "period" is the **temporal response period of a driven
dynamical system** (a property of a *trajectory in time*). In the fold, "period" is the
**crystallographic lattice constant of a static domain** (a property of *geometry*). Decimation
`x ↦ x²` keeps sites `g^0, g^2, g^4, …`, doubling the *spacing* of the retained lattice — the RG /
decimation-in-time sense of "period doubling," which `air_spacetime_crystal.md` §4 and G4 correctly
call *decimation-in-time* (DIT-FFT) and the *decimation RG step*. That is a coarse-graining of a
lattice, not a subharmonic response of a drive. [EXACT distinction; the two "periods" are different
objects.]

**(ii) Opposite symmetry status.** DTC period-doubling is **symmetry-BREAKING**: the state loses the
drive-period symmetry. The fold is **symmetry-PRESERVING**: it maps a `ℤ/T`-symmetric crystal to a
`ℤ/(T/2)`-symmetric crystal — RG decimation of a periodic lattice *commutes* with the coarser
translations; both before and after are perfectly symmetric crystals. A symmetry-preserving coarse-
graining is the categorical opposite of a symmetry-breaking response. [EXACT.]

**(iii) Opposite direction, and "cascade" doesn't rescue it.** DTC period-doubling *adds a slower
mode* (`T → 2T`, more states per cycle, finer temporal resolution). The fold *removes sites*
(`T → T/2`, coarser). And the FRI decimation **tower** `μ_n → μ_{n/2} → ⋯ → μ_{d₀}` is a **dyadic
multi-resolution hierarchy** — a fixed algebraic wavelet/FFT-style cascade of scales — **not** a
*period-doubling bifurcation* cascade (the Feigenbaum route to chaos is a sequence of *dynamical*
bifurcations as a control parameter varies), and **not** the single robust `T → 2T` of a DTC (which
is *one* doubling, not a cascade at all). Conflating the FRI tower with a bifurcation cascade is a
*second* layer of the same pun. [EXACT.]

**Conclusion.** The fold and DTC period-doubling coincide only in the numeral 2 and the word
"doubling." One is a symmetry-preserving geometric coarse-graining of a static lattice; the other is a
symmetry-breaking dynamical subharmonic. **Word-coincidence. [MISNOMER if asserted as a bridge.]**
(Note: `air_spacetime_crystal.md` never actually made this leap — its §4 stamps the fold as
decimation-in-time and stamps "RG as process" EXPOSITORY. This section is a *pre-emptive* guard-rail
confirming the leap must not be made, not a correction of an existing claim.)

---

## 4. Q3 in full: what (if anything) DTC physics transfers

Take each pillar of real DTC physics and ask what it does in the AIR/FRI machine.

| DTC ingredient | what it does in physics | analogue in AIR/FRI | transfer |
|---|---|---|---|
| spontaneous breaking of discrete time-translation symmetry | the *definition* | AIR *preserves* the symmetry (uniform rule) | **none — inverted** |
| subharmonic / period-doubling response | the signature | no drive, no response; fold is a coarse-graining | **none — pun (§3)** |
| MBL stabilization | disorder halts drive-absorption ⇒ no heating ⇒ infinite-lived order | no drive, no energy, no temperature, nothing to thermalize | **none** |
| prethermalization | large frequency gap suppresses heating exponentially long | same — no Floquet heating exists here | **none** |
| rigidity of the subharmonic | order survives an O(1) range of *drive* perturbations without fine-tuning | no drive to perturb; norm map is exact algebra | **none** |
| spatiotemporal long-range order | order parameter correlations in space and time | there is a static list-geometry order parameter, but it is not a *temporal* order parameter and not of a broken-symmetry state | **none (see below)** |

The machine's genuine robustness lives elsewhere and is a *different* animal: the **melting curve /
T1 threshold** and **proximity-gap soundness** are robustness of *proximity to a code* (list decoding
on `μ_n`), with the disorder ensemble being the **prime `𝔭`** (arithmetic self-averaging), not a
drive. There is no order parameter oscillating in time, no subharmonic, no SSB — so DTC rigidity has
nothing to attach to. [ANALOGY at most, and a misleading one; better dropped.]

**Verdict (Q3):** the time-crystal connection is a **NAME, not a mechanism**. Every ingredient that
makes a DTC a DTC is absent, and the one word they share ("crystal"/"period-doubling") is attached to
the *opposite* symmetry status. The single honest cross-reference already exists and is correctly
scoped: `physical_machine_engineering.md` uses a DTC only as an **illustration of the clock
constraint's rigidity** for a museum demonstrator, with a JUDGE note recording that a DTC is phase-
locked to an external drive and "provides no independent or absolute reference" — i.e. it is a picture
of rigidity, not the machine's mechanism. Keep exactly that scoping; claim no more.

---

## 5. Q4: the fix, and what is admissible

**The math is fine; only the label is wrong.** Everything EXACT in `air_spacetime_crystal.md` stands
verbatim — the nested-crystal identity `⟨g⟩ ⊂ μ_n` at index `1/rate`; "time = multiplication by `g`";
"uniform transition constraint = discrete translation invariance"; boundary constraints = surface
termination; fold = decimation-in-time = G4. The **only** defect is the physics term-of-art **"time
crystal"** (and "spacetime crystal"), which names the opposite property.

**Accurate replacement term:** **temporal lattice** — a one-dimensional arithmetic lattice whose
coordinate is the clock/time index — or, staying inside the paper's canon (where "crystal" = "arithmetic
lattice"), **the trace crystal on the time axis** / **the time-axis (sub)crystal**. Both carry the
correct content ("periodic structure along time, with discrete time-translation symmetry") without
importing the SSB term. Prefer "temporal lattice" or "trace crystal (time-axis)"; **never** "time
crystal" or "spacetime crystal."

**Admissibility ledger:**

| statement | disposition |
|---|---|
| `⟨g⟩` is a 1D lattice on the time axis; clock `t` = exponent of `g`; next row = `x↦g·x` | **[EXACT]** — body-admissible (as "temporal lattice / trace crystal") |
| uniform transition = (unbroken) discrete time-translation symmetry | **[EXACT]** — body-admissible; and it is *why* AIR is not a time crystal |
| nested crystal `⟨g⟩ ⊂ μ_n`, index `= 1/rate` | **[EXACT]** — body-admissible (the paper-worthy remark of `air_spacetime_crystal.md` §5) |
| fold `x↦x²` = decimation-in-time = G4 norm step | **[EXACT]** — body-admissible; a symmetry-*preserving* coarse-graining |
| "AIR = time crystal" / "spacetime crystal" | **[MISNOMER]** — retire the label everywhere |
| "the fold is the machine's period-doubling / subharmonic" | **[MISNOMER/pun]** — do not assert |
| DTC as an *illustration of clock rigidity* (museum demonstrator only) | **[ANALOGY]** — keep only as `physical_machine_engineering.md` already scopes it (picture, not mechanism), explicitly tagged |
| MBL / prethermal / DTC-rigidity as machine mechanisms | **[drop]** — no transfer |

**Disambiguation sentence for the paper (if the temporal-lattice reading is mentioned at all):**
> *We call `⟨g⟩` the trace crystal in the sense fixed in this paper — an arithmetic lattice whose
> periodic axis here is the clock. It is not a "time crystal" in the physics sense (Wilczek 2012; the
> Floquet discrete time crystal, Google/Sycamore 2021), which is a driven system that spontaneously
> **breaks** time-translation symmetry; the trace crystal **has** that symmetry, realized as the
> uniform transition rule.*

**Propagation note (for the paper writer / a future sweep).** The misnomer has propagated as a label
in `computing_over_the_field.md` (line 31, "the time-crystal"), `crystal_categories_to_components.md`
(line 46), `crystalic_alu_and_first_machine.md` (line 47, "spacetime-crystal"),
`paper2_crystallic_machine_scoping.md` (lines 42/92/114), `recrystallization_pilot.md` (line 141,
"spacetime crystal"), and originates in `physical_zkvm_crystals.md` §1. None of these carry any
*mechanism* from DTC physics — they use "time-crystal"/"spacetime-crystal" purely as a label for the
trace lattice — so each is a pure find-and-replace to "trace crystal / temporal lattice," not a
content retraction. `physical_machine_engineering.md`'s DTC usage is already correctly scoped
(illustration of rigidity, with the JUDGE guard-rail) and needs no change.

---

## 6. Source ledger (this session)

| claim | tag |
|---|---|
| space crystal = SSB of continuous space-translation → discrete lattice | [VERIFIED source: standard; stated as the analogy in Wilczek] |
| Wilczek time crystal (2012) = ground state spontaneously breaks time-translation symmetry | [VERIFIED source: arXiv:1202.2539, PRL 109 160401; Shapere–Wilczek 160402] |
| equilibrium/ground-state time crystals ruled out (no-go via order-parameter correlators) | [VERIFIED source: Watanabe–Oshikawa, arXiv:1410.2143, PRL 114 251603 (2015); Bruno 2013] |
| DTC = Floquet system spontaneously breaking *discrete* time-translation symmetry; subharmonic/period-multiplied response | [VERIFIED source: Else/Khemani/Yao reviews; Duke annurev review] |
| DTC signatures: robust subharmonic (π-paired Floquet eigenstates), rigidity to O(1) drive perturbations, MBL/prethermal stabilization | [VERIFIED source: same reviews] |
| 2021 realizations: Google Sycamore (Mi et al., Nature, 30 Nov 2021); programmable spin simulator (Randall et al., Science 2021); 2017 ion/NV subharmonic (Zhang; Choi) | [VERIFIED source] |
| AIR transition rule is uniform ⇒ the constraint system HAS discrete time-translation symmetry (unbroken) | [EXACT; source for AIR facts: `air_spacetime_crystal.md` §1] |
| AIR trace domain `⟨g⟩` = imposed temporal lattice, no spontaneity, no SSB | [EXACT] |
| "AIR = time crystal / spacetime crystal" names the opposite (SSB) property | [MISNOMER] |
| fold `x↦x²` period-doubling ≠ DTC period-doubling (lattice-constant vs response-period; symmetry-preserving vs breaking; coarsen vs add mode; dyadic hierarchy vs bifurcation cascade) | [MISNOMER/pun] |
| MBL/prethermal/subharmonic-rigidity: zero mechanistic transfer (no drive, no heating, no SSB, no order-parameter oscillation) | [ANALOGY at most; drop] |
| DTC as *illustration of clock rigidity* only (museum demonstrator) | [ANALOGY; already correctly scoped in `physical_machine_engineering.md`] |

*No files outside `notes/` touched. No experiments run (pure definitional/physics audit). Correction
appended to `air_spacetime_crystal.md` §7.*
