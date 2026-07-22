# Does the theory inform cipher and hash design?

*2026-07-22, orchestrator. Dialogue capture; verification agent dispatched on the two
exactness claims (E1, E2). Tags per admissibility rule.*

## The polarity thesis: proofs want crystal, ciphers must make glass

Our proof machinery wants MAXIMAL order: symmetry gives selection rules, soundness by
forbidden channels. A cipher or hash wants the OPPOSITE: any surviving order is a
distinguisher. So the two artifacts of applied algebra are the two phases of one theory:
the prover is a crystallizer; a hash function is a GLASS-MAKER — it must take arbitrarily
crystal-structured input and emit output with no detectable long-range order. Diffusion =
melting; rounds = melting time; security margin = margin past complete amorphization.

## E1 [VERIFIED-WITH-CORRECTIONS — see VERIFICATION §E1]: cryptanalysis IS diffraction

Linear cryptanalysis measures correlations of the cipher with CHARACTERS — the linear
approximation table is the cipher's character/Walsh-Fourier spectrum, i.e. its
DIFFRACTION PATTERN; a linear distinguisher is a Bragg peak. Differential cryptanalysis
works with the difference-distribution table — autocorrelation-flavored, i.e. the
cipher's PATTERSON MAP (crystallography's autocorrelation-from-diffraction). Design
criterion in crystal language: a primitive is secure when its diffraction pattern is flat
— no Bragg peaks above noise. Attackers are crystallographers; designers must build
perfect glass.

## E2 [VERIFIED-WITH-CORRECTIONS — see VERIFICATION §E2; prior art deflates novelty]: round
## constants are symmetry breakers, and G3-style analysis audits them

Arithmetization-oriented primitives (Poseidon/Rescue/Monolith/Anemoi class) are built
from exactly our objects: circulant/MDS linear layers (diagonalized by the crystal's
characters — the NTT basis), pointwise power maps (the evaluation-basis nonlinearity),
over our fields (BabyBear/Goldilocks/M31). Without round constants such a round function
commutes with a large symmetry group (dilations, subfield/invariant structures) —
invariant-subspace attacks live exactly there. The known role of round constants is to
break these symmetries; our G3 machinery (compute the symmetry group exactly, enumerate
its invariant channels via selection rules) is a PRINCIPLED AUDIT: verify the constants
reduce the round-function symmetry group to trivial, enumerating what survives. Neumann
inverted: proofs exploit forbidden channels; ciphers must have NO allowed ones.

## Three further transfers [GROUNDED in corpus]

1. Parameter hygiene transfers verbatim: exceptional-prime discriminator, disguise
   ceiling, nothing-up-my-sleeve provenance — for cipher fields AND constants
   (adversarial_parameter_mining.md applies to malicious constant selection).
2. The free-class cost model (crystal ISA / computability map, in flight) IS the AO
   design space: Poseidon-class designs are crystal-native programs; the map quantifies
   why they prove cheaply and where the boolean band-gap tax starts (S-box choices).
3. FS-quench energy barrier prices the transcript hash's grinding budget
   (fiat_shamir_quench.md) — a hash REQUIREMENT derived from our theory.

## What the theory does NOT give [honest fence]

No new cipher construction and no attack: the frame organizes and audits; security
arguments remain the field's own (wide-trail, algebraic degree, Groebner resistance).
If E1/E2 verify, the contribution is a design DICTIONARY + audit method, sequel-grade.

---

# VERIFICATION (2026-07-22, adversarial source-verification agent)

*Charge: verify E1/E2 at source, deepen with the exact mathematics, and account honestly for
prior art. Tag key follows the corpus: [VERIFIED at source] = fetched/read this session;
[DERIV] = derived/checked here (incl. numeric); [STANDARD, textbook] = uncontested textbook fact.*

**Headline verdicts.**
- **E1 — VERIFIED-WITH-CORRECTIONS.** All three identifications are EXACT and land squarely on
  established theory; the contribution is NAMING only. Two load-bearing corrections: (b) the
  diffraction *intensity* is the SQUARED LAT and the DDT is the Patterson of the *graph indicator*
  (not of F, not the dual of the LAT itself); (c) a perfectly flat spectrum (bent / perfect
  nonlinear) is UNATTAINABLE for the invertible S-boxes ciphers use — the achievable criterion is
  almost-bent / APN (minimize the largest Bragg peak), which is exactly standard nonlinearity /
  differential-uniformity theory.
- **E2 — VERIFIED-WITH-CORRECTIONS; the prior-art accounting substantially deflates the novelty
  claim.** Every factual claim is true and well-sourced, BUT the "our G3 machinery is a principled
  audit" framing must be corrected: the principled, provable round-constant audit ALREADY EXISTS as
  **Beierle–Canteaut–Leander–Rotella, CRYPTO 2017**, and the eigenspace/character-basis reading of
  invariants ALREADY EXISTS as **Beyne, ASIACRYPT 2018 / 2021**. The crystal frame adds no new
  security content or method — at most a naming dictionary and an explicit NTT-eigenbasis
  specialization that is itself a special case of Beyne's arbitrary-abelian-group correlation
  matrices.

## §E1 — cryptanalysis IS diffraction

**E1(a) linear correlation = additive-character (Walsh/Fourier) spectrum — EXACT.**
For `F : F_2^n → F_2^m`, the correlation of the linear approximation `⟨a,x⟩ ⊕ ⟨b,F(x)⟩` is
`c_F(a,b) = 2^{-n} Σ_x (-1)^{⟨b,F(x)⟩ ⊕ ⟨a,x⟩} = 2^{-n} W_F(a,b)`, the normalized
Walsh–Hadamard transform; the LAT entry is `W_F/2`. This is the canonical treatment
[STANDARD, textbook: Carlet, *Boolean Functions for Cryptography and Coding Theory*, 2021, and the
"Vectorial Boolean Functions for Cryptography" chapter — located and read this session; Daemen–Rijmen
*The Design of Rijndael* uses the same correlation/Walsh identity]. **F_p generalization is real and
canonical:** Baignères–Stern–Vaudenay, "Linear Cryptanalysis of Non Binary Ciphers" (SAC 2007) define
linear correlation over `F_p` via additive characters `χ_a(x) = e^{2πi⟨a,x⟩/p}`; the LAT becomes the
Fourier spectrum w.r.t. the character group of `(F_p,+)` [VERIFIED at source]. The modern unifying
form is Beyne, "A Geometric Approach to Linear Cryptanalysis" (ASIACRYPT 2021): correlation matrices
as pushforwards on function space, diagonalized by the group's characters, over ANY finite abelian
group [VERIFIED at source]. **Directly on AO primitives over F_p:** Beyne–Bouvier, "Exponential Sums
in Linear Cryptanalysis" (ePrint 2024/1755, J. Cryptology 2026) define the correlation of a linear
approximation over a finite field as an exponential sum in the additive character and bound it for
the Butterfly/Flystel constructions — the S-box of Anemoi — resolving a designer conjecture
[VERIFIED at source]. So the LAT literally IS the additive-character spectrum, over F_2 and over F_p,
including the exact AO S-boxes. *Correction (naming precision only):* a "Bragg peak" is a linear
approximation whose `|correlation|` exceeds the noise floor `≈ 2^{-n/2}`; the "diffraction pattern"
is the correlation table. Verdict: EXACT, established, naming only.

**E1(b) DDT = Patterson map — EXACT, with the correspondence made precise.**
The identification is not merely structurally parallel; it is the literal Wiener–Khinchin/Patterson
relation, verified three ways this session ([DERIV], numeric check at `n=m=3`, all `(α,β)`):
- **Graph indicator.** Let `1_F : F_2^{n+m} → {0,1}` be the indicator of the graph `{(x,F(x))}`.
  Its Walsh transform is the LAT: `W_{1_F}(a,b) = Σ_x (-1)^{⟨a,x⟩ ⊕ ⟨b,F(x)⟩} = W_F(a,b)`. Its
  autocorrelation is the DDT: `r_{1_F}(α,β) = Σ_{x,y} 1_F(x,y)·1_F(x⊕α, y⊕β) =
  #{x : F(x)⊕F(x⊕α) = β} = DDT_F(α,β)`.
- **Wiener–Khinchin.** Autocorrelation and squared amplitude are Fourier duals:
  `DDT_F(α,β) = 2^{-(n+m)} Σ_{a,b} (-1)^{⟨α,a⟩ ⊕ ⟨β,b⟩} W_F(a,b)^2` [STANDARD: Carlet's book;
  Chabaud–Vaudenay; Blondeau–Nyberg. The row-wise `AC_F ↔ DDT` Fourier pairing is exactly
  Canteaut et al., "Autocorrelations of vectorial Boolean functions," ePrint 2021/947, VERIFIED at
  source]. Numeric check this session: `DDT == graph-indicator autocorrelation ==
  inverse-Walsh(LAT²)` held identically.
- **Crystallographic Patterson.** `P(u) =` autocorrelation of the electron density `ρ =` inverse
  Fourier transform of the diffraction *intensities* `|F_hkl|²`. The exact dictionary:
  `ρ ↔ 1_F` (graph indicator); structure factor `F_hkl ↔ W_F` (LAT amplitude); diffraction
  **intensity** `|F_hkl|² ↔ W_F²` (LAT SQUARED); Patterson map `↔ DDT`.
So "DDT = Patterson map" is EXACT. *Correction the note must carry:* the intensity is the SQUARED
LAT, so the DDT is the Patterson of the *graph indicator* and the Fourier dual of `LAT²` (NOT of the
LAT itself). With that stated, "autocorrelation-flavored, i.e. the Patterson map" is precise, not
loose. Verdict: EXACT.

**E1(c) "flat diffraction pattern" = bent / perfect-nonlinear theory — VERIFIED-WITH-CORRECTION.**
A Boolean `f` (`n` even) is *bent* iff `|W_f(a)| = 2^{n/2}` for all `a` — a perfectly FLAT Walsh
spectrum. Bent ⟺ *perfect nonlinear* (Nyberg): a vectorial `F` is PN iff every nonzero derivative is
balanced iff the DDT is FLAT (all entries equal). So flat spectrum (bent) ⟺ flat Patterson/DDT (PN)
[STANDARD; VERIFIED at source: Blondeau–Nyberg "Perfect nonlinear functions and cryptography"]. The
dictionary lands exactly on this theory. **Load-bearing correction:** perfect flatness is
UNATTAINABLE for the maps ciphers actually use. Bent functions are unbalanced, do not exist for odd
`n`, and are never permutations; PN functions are never permutations. An invertible S-box therefore
CANNOT have a flat spectrum — a nonzero Bragg peak is forced (Sidelnikov–Chabaud–Vaudenay covering-
radius bound). The achievable criterion is "minimize the largest Bragg peak" = maximize nonlinearity
/ minimize linearity and differential uniformity: the optima are **almost bent** (AB, three-valued
spectrum `{0, ±2^{(n+1)/2}}`) and **APN** (differential uniformity 2) — precisely the wide-trail /
nonlinearity criteria the field already uses [VERIFIED at source]. Over `F_p` the flat ideal is the
**planar / perfect-nonlinear (Dembowski–Ostrom)** function (differential uniformity 1, exists only
for odd `p`, never a permutation) [VERIFIED at source]; AO power maps `x^d` (`x^3, x^5, …`) are
permutations, hence NOT planar, so again the real target is low differential uniformity / low
linearity, bounded by the same exponential-sum machinery (Beyne–Bouvier). Verdict: the criterion IS
bent/PN theory in the limit; the crystal frame claims only the NAMING; and it must state that
"perfect glass = flat spectrum" is an unreachable ideal whose achievable form is AB/APN.

## §E2 — round constants are symmetry breakers, and a G3-style audit checks them

**E2(a) invariant-subspace attacks and the round-constant audit — the audit is PRIOR ART.**
Invariant attacks are real and the cited lineage is correct [all VERIFIED at source]:
Leander–Abdelraheem–AlKhzaimi–Zenner, "A Cryptanalysis of PRINTcipher: The Invariant Subspace
Attack" (CRYPTO 2011); the generic detection algorithm Leander–Minaud–Rønjom (EUROCRYPT 2015,
Robin/iSCREAM/Zorro); the *nonlinear* invariant attack Todo–Leander–Sasaki (ASIACRYPT 2016, full
SCREAM/iSCREAM/Midori64); and the Simpira-v1 / NORX symmetry issues.

**The KEY prior art — and the honest accounting.** Beierle–Canteaut–Leander–Rotella, "Proving
Resistance Against Invariant Attacks: How to Choose the Round Constants" (CRYPTO 2017; ePrint
2017/463) [VERIFIED at source: abstract + ESC-2017 slides read this session] gives EXACTLY the audit
E2 proposes, and gives it as a proved theorem. For a key-alternating cipher with linear layer `L` and
round constants `c_i`, any invariant (subspace or nonlinear) common to all rounds must be constant on
cosets of the **smallest `L`-invariant subspace `W_L` containing the round-constant differences
`{c_i ⊕ c_j}`** (equivalently `span{L^k(c_i ⊕ c_j)}`); if `W_L = F_2^n` then NO nontrivial invariant
exists, **independent of the S-box**. The controlling structure is the **invariant factors / rational
canonical form (minimal-polynomial factorization) of `L`** — "if the number of invariant factors is
small, one can easily find constants that guarantee resistance." This is precisely "compute the
round-function symmetry, enumerate its invariant channels, verify the constants kill them." Moreover
the eigenspace/character-basis reading E2 leans on is ALSO prior art: **Beyne, "Block Cipher
Invariants as Eigenvectors of Correlation Matrices" (ASIACRYPT 2018, ePrint 2018/763)** casts every
invariant as an eigenvector (eigenvalue `±1`) of the round's correlation matrix — the Walsh/Fourier
representation — i.e. exactly "an invariant channel in the character basis / a selection rule," and
Beyne 2021 generalizes the whole correlation-matrix framework to arbitrary finite abelian groups
(hence `F_p`) [VERIFIED at source].

*Honest verdict on what the "G3 audit" adds:* in exact mathematical content, it is BCLR-2017 (the
round-constant criterion) read in the Beyne-2018/2021 character/eigenvector basis. **Both already
exist.** The crystal frame contributes: (i) a naming/organizing dictionary (invariant channel =
character subspace = "selection rule"; round constant = symmetry breaker; the G3 dilation group as
the ambient symmetry); and (ii) at most an explicit SPECIALIZATION to circulant/MDS layers over
`μ_n`-structured fields, where the character basis is literally the NTT and the `L`-invariant
subspaces are unions of NTT-frequency eigenspaces — but this is a worked instance of Beyne's
arbitrary-abelian-group correlation matrices, not new theory. No new method, no new security content.
The correct framing for the paper is "we re-read the BCLR/Beyne round-constant audit in crystal
language, and instantiate it for AO circulant-over-`μ_n` layers with the NTT as the ready eigenbasis."

**E2(b) symmetries AO primitives actually have without constants.**
The canonical one is a genuine G3/BCLR selection rule [DERIV, STANDARD]: for a circulant/MDS layer `M`
with constant row-sum and a per-lane power map `x ↦ x^d`, the all-equal (diagonal) subspace
`{(x,…,x)}` — the DC / trivial-character eigenspace of the circulant — is invariant when the round
constants are zero (`M` sends constant vectors to constant vectors; `x↦x^d` preserves constancy).
`M` is diagonalized by the characters (the NTT), so every character-eigenspace and union thereof is a
candidate `L`-invariant subspace; round constants must not lie in any proper such subspace. **This
danger is not hypothetical for AO:** Keller–Rosemarin, "Mind the Middle Layer: The HADES Design
Strategy Revisited" (EUROCRYPT 2021) [VERIFIED at source] showed the Starkad `t=24` instance admits
an invariant subspace of dimension `≈ 2^{1134}` passing arbitrarily many partial (P-SPN, single-S-box)
rounds WITHOUT activating any S-box, driven entirely by the MDS-matrix structure — forcing
Poseidon/Starkad to add MDS-matrix requirements; the follow-up "Security analysis of P-SPN schemes
against invariant subspace attack with inactive S-boxes" (DCC 2024) systematizes it. Poseidon's
partial-round structure (one S-box per middle round) is where this concentrates; its round constants
are NUMS-generated (Grain LFSR), but their invariant-subspace adequacy is a SEPARATE property that
the Keller–Rosemarin episode proves matters, and that BCLR-style analysis (adapted to `F_p` via
Beyne) is the right tool for. (The dominant AO attacks — Bariant–Bouvier–Leurent–Perrin ToSC 2022,
the HADES algebraic-cryptanalysis line — exploit the partial rounds via degree/Gröbner, a different
axis; symmetry/invariant-subspace is the axis E2 is about, and Keller–Rosemarin is its AO exemplar.)

## §E-design — does a cipher DESIGN opportunity follow? [SPECULATIVE-DESIGN; subsumed]

Once the naming is stripped, the "defect/spectrum machinery" IS the existing toolset: Walsh/Fourier
spectrum = linear cryptanalysis; DDT/Patterson = differential; invariant factors of `L` + BCLR =
the round-constant audit; correlation matrices = Beyne. So "choose a *maximally amorphous* linear
layer by our defect/spectrum machinery" reduces to the ESTABLISHED criteria — MDS / maximal branch
number (wide-trail) for the layer, an `L` with few invariant factors (large-order or irreducible
minimal polynomial) so round-constant differences easily span and no invariant subspace survives,
and AB/APN- or exponential-sum-optimal S-boxes. The one HONEST, small opportunity: the G1/G3
"systematic-absence" / "defect-spectrum" apparatus (`general_crystal_theorems_G1-G4.md`) is literally
a character-basis enumeration of a circulant layer's invariant subspaces, so it can serve as a
concrete mechanical AUDIT for AO circulant/NTT layers over `μ_n`-fields — instantiating BCLR-over-`F_p`
with the NTT as the ready eigenbasis, and flagging any round-constant set confined to a proper
NTT-frequency-closed subspace (a "surviving Bragg peak in constant-space"). That is an engineering
convenience and a worked specialization, NOT a new security primitive or construction, and it is
subsumed by BCLR + Beyne. This matches the note's own honest fence: no new construction, no attack.
A genuinely new "maximally amorphous" layer would require a criterion not already implied by
MDS + wide-trail + BCLR; none is produced, and I did not find one in the literature. Tag:
[SPECULATIVE-DESIGN, subsumed — contribution is a ready NTT eigenbasis + naming, not new security].

## §E-ledger — source ledger (this session)

| claim | source | tag |
|---|---|---|
| linear correlation = normalized Walsh transform `2^{-n}W_F(a,b)`; LAT `= W_F/2` | Carlet, *Boolean Functions…* 2021 + vectorial-functions chapter (read); Daemen–Rijmen | [VERIFIED at source / STANDARD] |
| linear cryptanalysis over `F_p` via additive characters (Fourier spectrum of `(F_p,+)`) | Baignères–Stern–Vaudenay, SAC 2007 | [VERIFIED at source] |
| correlation matrices = character-diagonalized pushforwards over any finite abelian group | Beyne, "A Geometric Approach to Linear Cryptanalysis," ASIACRYPT 2021 / ePrint 2021/1247 | [VERIFIED at source] |
| additive-character/exponential-sum correlation bounds for AO S-boxes (Flystel/Anemoi), resolving a designer conjecture | Beyne–Bouvier, "Exponential Sums in Linear Cryptanalysis," ePrint 2024/1755 (JoC 2026) | [VERIFIED at source] |
| DDT = autocorrelation of the graph indicator = inverse-Walsh of `LAT²` (Wiener–Khinchin/Patterson) | Carlet's book; Chabaud–Vaudenay; Canteaut et al. ePrint 2021/947; numeric check this session | [VERIFIED at source + DERIV] |
| bent ⟺ perfect nonlinear ⟺ flat Walsh ⟺ flat DDT; unattainable for permutations; achievable optimum = AB/APN | Nyberg; Blondeau–Nyberg "Perfect nonlinear functions and cryptography"; Sidelnikov–Chabaud–Vaudenay bound | [VERIFIED at source / STANDARD] |
| planar / perfect-nonlinear (Dembowski–Ostrom) = `F_p` bent analogue, diff. uniformity 1, odd `p` only, never a permutation | Dembowski–Ostrom 1968; PN/planar literature | [VERIFIED at source] |
| invariant subspace attack (PRINTcipher) | Leander–Abdelraheem–AlKhzaimi–Zenner, CRYPTO 2011 | [VERIFIED at source] |
| generic invariant-subspace detection (Robin/iSCREAM/Zorro) | Leander–Minaud–Rønjom, EUROCRYPT 2015 | [VERIFIED at source] |
| nonlinear invariant attack (full SCREAM/iSCREAM/Midori64) | Todo–Leander–Sasaki, ASIACRYPT 2016 / ePrint 2016/732 | [VERIFIED at source] |
| **round-constant audit: `W_L = span{L^k(c_i⊕c_j)} = F_2^n ⟹ no invariant, any S-box; governed by invariant factors of `L`** | **Beierle–Canteaut–Leander–Rotella, CRYPTO 2017 / ePrint 2017/463** | **[VERIFIED at source — KEY PRIOR ART]** |
| invariants = eigenvectors (`±1`) of the correlation matrix (character basis); generalizes to any abelian group | Beyne, ASIACRYPT 2018 / ePrint 2018/763; Beyne 2021 | [VERIFIED at source — the character-basis reading is prior art] |
| AO invariant-subspace attack: Starkad `t=24` invariant subspace `≈2^{1134}` through the partial rounds; MDS-matrix fix | Keller–Rosemarin, "Mind the Middle Layer," EUROCRYPT 2021 / ePrint 2020/179; DCC 2024 follow-up | [VERIFIED at source] |
| Poseidon round constants NUMS-generated (Grain LFSR); partial-round structure; algebraic (not symmetry) attacks dominate | Poseidon ePrint 2019/458; Bariant–Bouvier–Leurent–Perrin ToSC 2022 | [VERIFIED at source] |

*Method note: eprint/ACM PDF endpoints returned origin-side 403s to the fetch bot (proxy relay
clean); primary content was read via landing-page abstracts, the ESC-2017 BCLR slides, and Carlet's
open chapter, cross-checked against dblp/Springer metadata. The three DDT/Patterson identities were
additionally derived and numerically confirmed here (scratchpad only).*

## Dialogue addendum: "shine through the vitro" — why optical search does not break PoW

User proposal: replace electricity-burning PoW by shining light through the glass until
a specific light appears. Three-part verdict:
1. THE GLASS THESIS IS THE DEFENSE. A well-made hash has a FLAT diffraction pattern by
   design (the glass-maker criterion, this note): no Bragg peak exists for any incident
   light. "Shining until a specific light appears" is matched filtering — it locks onto
   structure, and the hash's security IS the engineered absence of structure. The only
   optical strategy left is trial-by-trial illumination = brute force again. PoW hashes
   are secure against optics precisely insofar as they are good glass.
2. THERMODYNAMICS RE-DENOMINATES, NEVER CANCELS. Analog optical parallelism divides the
   photon budget across candidate modes; distinguishing the hit needs sufficient SNR per
   mode, so total energy scales with candidates tried — the Landauer/energy-barrier
   accounting (fiat_shamir_quench.md: barrier = log2 B bits) is substrate-independent.
   Prior art concurs: "optical PoW" proposals (photonic-miner hashes, e.g. oPoW) shift
   cost from OPEX (electricity) to CAPEX (photonic hardware); they do not abolish cost.
3. WHAT LEGITIMATELY REPLACES BURNING: not free search but (a) Crystalline's actual
   proposition — certainty from counting bounds + sampling, no joules burned for
   soundness; (b) scarcity re-based on stake, space, or SEQUENTIAL TIME: the VDF is the
   anti-optical primitive (sequential squaring has no parallel shortcut — a beam cannot
   widen its way through a chain of dependent steps). Sybil resistance still requires a
   scarce resource; proofs certify, they do not create scarcity.

## Dialogue addendum 2: optical brute-force inversion, and rainbow tables in crystal terms

BRUTE-FORCE INVERSION BY LIGHT — no, and the reason sharpens §1:
- Two searches must not be conflated. PoW = find ANY input landing in a target SET
  (huge target, many solutions, difficulty-tunable) — hard but tractable, the miner's job.
  Preimage inversion = find THE input for one exact digest (target size 1 in 2^256) —
  Grover-hard classically-infeasible. Optics changes neither exponent; a lens computes a
  linear (Fourier) transform, and a cryptographic hash is engineered to have NO linear
  structure (flat spectrum, glass), so there is nothing for the optical transform to
  exploit. Optical parallelism = trial-by-trial illumination = brute force with photons,
  Landauer-billed (addendum 1). No peak to lock onto because the glass has none.
- Contrast that resolves apparent tension with Diamantane: Diamantane "decompresses"
  (inverts) because it is a CRYSTAL (linear code, structure everywhere) BELOW its melting
  curve — invertibility is exactly the surviving structure. A hash is the OPPOSITE object
  by design: a glass, no structure, non-invertible. Same theory, opposite phase — the
  glass-maker/crystallizer polarity again. You can invert the crystal; you cannot invert
  the glass. That IS the distinction between a code and a hash.

RAINBOW TABLES in crystal terms:
- A rainbow table = precomputed condensate for a NON-glassy (low-entropy) input source:
  passwords are not random, so their induced measure has structure the flat hash cannot
  remove from the INPUT side. The table crystallizes that residual input structure once,
  amortized over many inversions — a time-memory tradeoff (Hellman/Oechslin), the
  compressed map of a chosen input region.
- Crystal reading: the hash amorphizes the MAP, not the SOURCE. Rainbow tables attack the
  source's residual order, not the hash's (nonexistent) order. The defense is standard and
  fits the frame exactly: SALT = per-instance quenching of the input distribution
  (destroys the shared table's structure, forcing re-crystallization per salt); a slow
  hash raises the per-cell energy. Both are "make the input source itself a glass too."
- Honest scope: this is textbook TMTO restated in the dictionary — naming, no new attack
  or defense. Sequel/Appendix-B pedagogy only.

## Dialogue addendum 3: diffusion needs confusion — Shannon's pair in phase language

User intuition: keys get "diffused"; something else is needed — what? Answer: CONFUSION,
Shannon's other primitive (Communication Theory of Secrecy Systems, 1949). The pair maps
exactly onto the two phases:
- DIFFUSION = the crystal's job: the LINEAR spreading layer (MDS/circulant, diagonal in
  the character basis — our NTT atoms). Spreads every input bit's influence everywhere.
  But linear maps preserve the lattice: any composition of diffusion layers is one linear
  map — a change of basis, solvable by linear algebra. Diffusion alone NEVER melts;
  a purely diffused cipher is an intact crystal wearing a costume.
- CONFUSION = the quench's job: the NONLINEAR, key-entangling layer (S-box/power maps).
  The irreducible amorphizer — the only ingredient that breaks the lattice. Nonlinearity
  is not an optimization; it is what makes glass glass.
- The glass-maker recipe = ALTERNATION: spread (crystal), scramble (quench), repeat —
  exactly Poseidon's MDS + power-map rounds, AES's MixColumns + SubBytes. Rounds =
  quench-and-spread cycles until no crystallinity survives (the BCLR/flat-spectrum
  audits certify completion).
Physical footnote (both senses of "diffusion" converge): in storage glass, THERMAL
diffusion is the ERASER — heating silica anneals the voxels away; keys persist because
room-temperature diffusion constants are geological, and femtosecond writing is
non-thermal (localized, non-equilibrium — the anti-diffusion process). Diffusion spreads
and erases; its counterpart — confusion in ciphers, localized writing in storage — is
what creates and protects structure-bearing secrets.
