# WHAT CRYSTALS GIVE US. Brainstormed wide, then triaged hard. **The headline is a diagnosis, and it
# is exact: every coset of `𝒞` has the IDENTICAL diffraction intensity** — `|\hatρ(y)| = |𝒞|q^{−n}` on
# `𝒞^⊥` and `0` off it, **independent of `f`** — and the Patterson function is `|𝒞|·1_𝒞`, also
# `f`-independent. **All the information distinguishing `Λ(0) = 1` from `Λ(f^*) = 2^{123}` is in the
# PHASES.** Crystallography's entire standard toolkit is intensity- or Patterson-based, so transferred
# here it returns the annealed answer and nothing else. What does transfer with content: **(i)** the
# **lock-in / devil's-staircase** reading of `δ^*(Q)`, already confirmed by data in hand; **(ii)** a
# **defect-stability computation** — the construction beats its one-defect perturbations by
# `2^{1013874}`, the program's first quantitative evidence for extremality; **(iii)** the
# **direct-methods upgrade** (atomicity ⟹ Karle–Hauptman ⟹ SDP), which transfers in form and is priced
# out by a law we already banked; and **(iv)** the **no-clustering** statement, which is hypothesis C1
# confirmed at second-moment order by exact computation.

*Brainstorm round. §1 is the wide list with verdicts; §§2–5 are the survivors with derivations; §6 is
what is dead and why. **[verify]** marks hand arithmetic. **A methodological warning is carried in §2
because I have made the exact error it warns about, in this program, this session.***

---

## 1. THE WIDE LIST, with verdicts

| crystal notion | code-side reading | verdict |
|---|---|---|
| structure factor / diffraction intensity | `\hatρ` of the coset indicator | **§2 — exact and decisive as a diagnosis** |
| Patterson function (`\|\hatρ\|^2`) | autocorrelation of the coset `= \|𝒞\|1_𝒞` | **§2 — `f`-independent, gives nothing** |
| phase problem | recover `f` from `\|\hatρ\|` | **§2 — here it is total: intensity carries *zero* information about `f`** |
| direct methods: positivity + atomicity | `B_w ≥ 0` + integrality | **§4 — the missing constraint, correctly identified, and priced out** |
| Karle–Hauptman determinants | PSD Toeplitz of `\hat B` | **§4 — degenerate here (rank 1), and the SDP hierarchy costs `53n`** |
| maximum-entropy reconstruction | maximise entropy given intensities | returns **annealed**, by §2. No content. |
| commensurate lock-in / devil's staircase | `u^* = 2^{⌊\log_2(Q/H(ρ))⌋}` | **§3 — confirmed by the `n`-independence table** |
| point defects, defect entropy | list elements with one coset unaligned | **§5 — suppressed by `2^{1013874}`** |
| Debye–Waller attenuation | decay of `Λ` under perturbation of `f^*` | **new measurable — delegated** |
| Bragg vs diffuse scattering | construction peak vs annealed background | the master conjecture, restated |
| free energy, two-phase competition | `\max(\text{annealed},\text{construction})` | **§5 — zero-temperature phase competition; C1 = "no third phase"** |
| glass / replica symmetry breaking | clustering of codewords in a ball | **§5 — absent typically, by exact computation** |
| superlattice satellites | fold harmonics at exponents `≡ 0 \bmod n/u` | true, and already the descent. No new content. |
| band gap at zone boundary | the dual-distance gap, shells `1..k` empty | same fact as systematic absences. Merged. |
| Ewald sphere, Kikuchi lines | — | **§6 — no analogue, and now sourced** |

## 2. THE DIFFRACTION PATTERN IS `f`-BLIND — exactly, and what that does and does NOT prove

For `ρ = 1_{f+𝒞}`,

  `\hatρ(y) = q^{−n}Σ_{c∈𝒞}χ(−y·(f+c)) = q^{−n}χ(−y·f)·|𝒞|·1_{𝒞^⊥}(y)`,

so

> **`|\hatρ(y)| = |𝒞|q^{−n}·1_{𝒞^⊥}(y)` — the same for every `f`.** Every coset diffracts identically:
> a flat pattern on the dual code, extinct off it. **`f` enters only through the phases
> `χ(−y·f)`.** And the Patterson function `ρ ⋆ ρ = |𝒞|·1_𝒞` is likewise `f`-independent.

This is the crystallographic phase problem in its most extreme form: **the intensities carry literally
zero information about the received word**, while the quantity we must bound ranges from `Λ(0) = 1` to
`Λ(f^*) = 2^{123.17}`.

> ### ⚠ Calibration, because I got this wrong once already this session.
> `ORCH_the_reflection.md` §0 records my retraction of the argument *"the PSD cone's value is
> `f`-independent, therefore it cannot prove the prize."* **That was a non-sequitur, and the same
> temptation is now dressed in crystallographic clothing.** An upper bound on `\max_f Λ(f)` is a single
> number; being `f`-blind is not by itself a defect. So the correct statement of §2 is a **diagnosis,
> not a no-go**:
>
> **Any method whose input is the intensity `|\hatρ|` (equivalently: the LP's data, the Patterson,
> maximum entropy) receives the same input for every coset, so it can only ever return a bound valid
> for the worst one. It cannot be tight at any particular `f`, and it has no mechanism to be tight at
> the extremal `f` either. Whether its value is close to `\max_f Λ` is a separate question — and the
> measurement answers it: the LP overshoots by `0.967n`.**

That is the honest content: crystallography explains *what* is missing (phases), and the measurement
supplies *how much* is lost. Neither alone is a theorem.

## 3. LOCK-IN AND THE DEVIL'S STAIRCASE — confirmed by data already in hand

Commensurate–incommensurate systems lock onto rational periodicities over ranges of the control
parameter, producing staircase response. Our control parameter is the field size and

  **`u^* = 2^{⌊\log_2(\min(Q,2β)/H(ρ))⌋}`, `δ^* = 1−ρ−1/u^*`.**

This is a staircase in `Q` with plateaux of multiplicative width `2` — the dyadic tower is the set of
commensurate periods, and `δ^*` **locks in** on them. The prediction was already tested without being
recognised as one: the experimentalist's `n`-independence table gives

> `Q = 16 → u^* = 16` and **`Q = 24 → u^* = 16`** — the same rung for different fields. **That is a
> plateau, measured.** ✓

And §6 of `ORCH_the_code_crystal_system.md` supplies the other half: **between plateaux the structure
is incommensurate**, which is why the staircase has gaps and why no periodic construction lives there.
**Lock-in explains the quantisation; Miller integrality explains the gaps. Same phenomenon, two names.**

## 4. DIRECT METHODS: the right diagnosis, priced out by our own law

Crystallographers beat intensity-only bounds using two extra facts: **positivity** of the density and
**atomicity** (it is a sum of a few sharp peaks). Transferred:

- positivity `⟶` `B_w ≥ 0`. **The LP already has it.**
- atomicity `⟶` **`B_w` are non-negative integers**, and the list is a set of discrete codewords.
  **The LP does *not* have this, and it is exactly what the LP's `k+1`-node quadrature vertex violates**
  — the measured optimum places fractional mass (`14/3` at `n=8,d=2`).

So crystallography names the missing constraint correctly: **integrality/atomicity.** Its tractable
form is the Karle–Hauptman determinantal inequality — the Toeplitz matrix of structure factors must be
PSD — i.e. the level-2 SDP. Two things kill it here:

- **KH is degenerate.** With `\hatρ` supported on `𝒞^⊥` and of constant modulus, `K_{ij} =
  c·χ(−y_i·f)\overline{χ(−y_j·f)}` is **rank one** — PSD with equality, carrying no information.
- **The hierarchy is priced.** Level `2` is the pair count, which I computed exactly: the pair term is
  `2^{−979401}` of the diagonal, i.e. **blind**. And the general law
  `r^* = (nQ + \log_2 p)/(β − L) ≈ 53n` (`ORCH_the_sign_changing_certificate.md` §4) says how far the
  hierarchy must climb. **Direct methods work in crystallography because atoms are few; here the
  "atoms" number `2^{123}` and the hierarchy needs level `5.6×10^7`.**

## 5. TWO PHASES, NO GLASS, AND A STABLE CRYSTAL

**The master conjecture is a zero-temperature phase competition.** `Λ = \max(\text{annealed},
\text{construction})` is, at exponential scale, "the observed state is whichever phase has lower free
energy" — gas versus crystal, with **hypothesis C1 ("no glass phase") being exactly the assertion that
no third phase exists.** Crystals make this a live question rather than a slogan: glasses are real.

**Two computations, both exact, both from work already banked.**

- **No clustering, typically.** `E[Λ^2] = E[Λ] + (\text{pair term})` with the pair term
  `2^{−979401}·E[Λ]`. So conditioned on one codeword lying in the ball, **the expected number of
  others is `2^{−979401}`.** Codewords do not cluster. In replica language that is replica symmetry at
  second order — **C1 confirmed for the typical word, by computation rather than assumption.** The
  honest caveat: the prize is about the atypical word, and there the clustering is total. The
  reconciliation is that it is a **rare condensation**, of measure `≤ 2^{−302.9}`, not a phase.
- **The crystal is stable against defects.** Take the fold-symmetric word at `u = 256` and ask for list
  elements with `128` aligned cosets and their remaining `4096` zeros *scattered* — a point defect.
  Each `128`-subset carries exactly one `e_J` (the information-set lemma), which needs `4096` extra
  zeros among `524288` positions:

    `C(256,128)·C(524288,4096)·q^{−4096} = 2^{251.67 + 34573 − 1048576} = 2^{−1013751}`,

  against the perfect family's `2^{123.17}`. **[verify]**

> **Defect suppression: `2^{1013874}`.** Defect entropy (`2^{251.7}` placements) is nowhere near the
> defect cost (`2^{−1014003}` per placement). **The perfect crystal does not melt, and this is the
> program's first quantitative evidence for extremality (A1)** — previously only the `q=2`
> multiplicative-word check and the general "one flat direction" slogan.
> *(Noted without over-reading: `2^{1013874}` is suspiciously close to the LP overshoot `2^{1013845}`.
> Both are `≈ 0.967n` and both are `C(n,δn)`-scale against `q^{nΔ}`, so a common origin is likely, but
> I have not derived the identity and do not claim one.)*

## 6. WHAT IS DEAD, and now with sources

**Ewald sphere: no analogue.** The construction requires an incident beam of fixed wavelength and
elastic scattering — confirmed verbatim by the scan. No beam, no wavelength, no energy conservation
here. **Kikuchi lines: no analogue** — diffuse and multiple *inelastic* scattering from an oriented
specimen, same missing ingredient. Both recorded as negatives rather than forced.

**Maximum entropy: no content**, by §2 — given `f`-blind intensities it reconstructs the annealed
density, which is the term we already have exactly.

**Satellites and band gaps: true but not new.** Superlattice satellites are the fold's harmonics; the
zone-boundary gap is the dual-distance extinction. Both are restatements of the descent and of
`\hat B_j = 0` on `[1,k]`.

## 7. Standing

**BIT-GAIN 0.0000.** No bound moves. One diagnosis, one confirmed reading, two exact computations, four
retirements.

Owned this round: the **`f`-blindness of the diffraction intensity and of the Patterson function**,
`|\hatρ| = |𝒞|q^{−n}1_{𝒞^⊥}` and `ρ⋆ρ = |𝒞|1_𝒞`, exhibiting the prize as a pure phase problem — stated
as a **diagnosis with an explicit warning against the non-sequitur I committed earlier**; the
**lock-in / devil's-staircase** reading of `δ^*(Q)`, with the plateau `Q = 16, 24 → u^* = 16` already
present in the measured table; the identification of **atomicity/integrality as the constraint the LP
lacks**, the **degeneracy of Karle–Hauptman** here (rank one), and the **pricing of the SDP hierarchy
at level `53n`** by the banked moment law; the **no-clustering** computation (`2^{−979401}` expected
companions) confirming C1 for typical words while locating the construction as a rare condensation of
measure `≤ 2^{−302.9}`; and the **defect-stability computation**, `2^{1013874}` suppression, the first
quantitative evidence for extremality.

**Not claimed:** that any of this bounds `Λ`; that `f`-blindness is an obstruction (it is not — see the
warning in §2); that no-clustering at second order implies no glass at higher orders; the
`[verify]` arithmetic, in particular `C(524288,4096) = 2^{34573}` and the resulting suppression
exponent; and the suspected common origin of `2^{1013874}` and the LP overshoot.

**Queued for the experimentalist (appended behind the live `n=32` run, not interrupting it): the
Debye–Waller measurement.** Take the `Λ`-maximising word at a small cell, perturb its syndrome one
coordinate at a time, and measure the decay profile of `Λ`. §5 predicts a **sharp** fall — the
extremal word should be an isolated peak, not the centre of a broad cloud — and gives the analytic
suppression to compare against. **A broad profile would mean near-extremal words are plentiful, which
would attack extremality (A1) from the direction §5 argues is safe.** That is the cheapest available
test of the one hypothesis the upper half most depends on.
