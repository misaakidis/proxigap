# The physical crystal of our domain

*2026-07-23, machine-algebra thread, answering the user: "what is the physical crystal of
our domain?" Citation pass: all six load-bearing claims CONFIRMED by a verification
agent (one definitional footnote). Numerical anchor: experiments/cyclotomic_two_shadows.py
(all assertions pass). The user independently supplied the Shechtman/quasicrystal context
mid-round; it is consistent with the verified picture and folded in below.*

## 0. One-paragraph answer

**The physical crystal of our domain is a quasicrystal — and not by analogy: by shared
parentage.** Our domain μ_n ⊂ F_p^× and the 2^k-fold quasicrystal are the two standard
shadows of the SAME parent object, the cyclotomic lattice ℤ[ζ_n] (rank φ(n) = 2^{k−1}):
project it to the plane (cut-and-project through the Galois-conjugate "internal" space)
and you get the octagonal Ammann–Beenker tiling and its relatives — matter with the
"forbidden" 2^k-fold symmetry, real since 1987 in V–Ni–Si and Cr–Ni–Si alloys; reduce it
mod a prime above p and you get μ_n — our information crystal, complete exactly when
f = ord_n(p) = 1. The same C_n action is a rotation in the geometric shadow and a
dilation (our G3 group) in the arithmetic shadow [MEASURED]. In ordinary periodic 3D
matter our point symmetry is impossible for n ≥ 8 (crystallographic restriction,
ψ(2^k) = 2^{k−1} > 3), so the material that carries our symmetry in space is necessarily
APERIODIC — Shechtman matter, not Bravais matter — and at deployed sizes (n = 2^{20+})
the only physical carriers are the ring reading, the on-chip butterfly network, and the
cyclotomic lattice itself in its Kyber costume.

## 1. One parent, two shadows [EXACT + MEASURED]

The parent: ℤ[ζ_n], the cyclotomic integers — a Euclidean lattice of rank φ(n). (Canon
already knows this object from the other side: "CRYSTALS-Kyber/Dilithium rings ARE our
cyclotomic lattices" [VERIFIED, pq_crystals_connections]. This note gives that bridge
its geometric face.)

- **Geometric shadow (cut-and-project)** [VERIFIED lit]: physical space = one complex
  embedding, internal space = the Galois conjugates (the star map); points whose
  internal image falls in a window project to a quasicrystal. For n = 8: ℤ[ζ_8] ≅ ℤ⁴,
  the 8-fold rotation acts crystallographically upstairs, and the projection is the
  Ammann–Beenker square-rhombus tiling (Beenker, TH-Report 82-WSK-04, Eindhoven 1982;
  Baake & Grimm, *Aperiodic Order* Vol. 1, CUP 2013, cyclotomic model sets). General n:
  rank φ(n), internal dimension φ(n) − 2.
- **Arithmetic shadow (reduction mod p)** [EXACT, textbook]: p ∤ n splits in Q(ζ_n) with
  residue degree f = ord_n(p); complete splitting ⟺ p ≡ 1 mod n (Washington GTM 83,
  Thm 2.13; Neukirch I §10). Reducing ζ_n at a prime above p maps the C_n orbit onto
  μ_n ⊂ F_{p^f} — ONTO OUR DOMAIN, fully visible in F_p exactly at f = 1 (the deployed,
  FFT-friendly regime; the delineation THM's f, again).
- **[MEASURED]** experiments/cyclotomic_two_shadows.py: Φ_8(2) = 2⁴+1 = 17, so ζ ↦ 2 is
  a ring homomorphism ℤ[ζ_8] → F_17 (verified on sums and products) carrying ⟨ζ⟩ onto
  μ_8 = ⟨2⟩ = {1,2,4,8,9,13,15,16}; a 185-point cut-and-project model set is exactly
  ζ-invariant upstairs (hence 8-fold symmetric in projection); ONE C_8 orbit upstairs
  becomes the regular octagon geometrically AND μ_8 arithmetically; and at p = 7, Φ_8 is
  rootless in F_7 with f = 2 — the octagon visible only in F_49, conjugate vertices
  identified (the D_n twist).

## 2. Why no ordinary crystal can host it [VERIFIED lit]

Crystallographic restriction in general dimension (Hiller, Acta Cryst. A 41 (1985)
541–544): an order-m rotation occurs in a d-dimensional lattice iff ψ(m) ≤ d, ψ the
additive totient (ψ(p^k) = φ(p^k) summed over distinct prime powers; convention
ψ(1) = ψ(2) = 0). For 2-powers: ψ(8) = 4, ψ(16) = 8, ψ(2^k) = 2^{k−1}. So in 2D/3D
periodic matter the only 2-power orders are n ≤ 4: **the square lattice (n = 4) is the
last ordinary crystal our family fits.** From n = 8 on, the point symmetry of our
domain is spatially forbidden for periodic matter — this is the honest geometric kernel
that survives the retracted 2^k pun (what was retracted is the CERTIFICATION overclaim
built on it; the retraction stands, CORRECTION_only_math_certifies.md).

## 3. The hosts, by n [VERIFIED lit]

- **n = 4**: ordinary tetragonal/square crystals. The one periodic case.
- **n = 8**: the octagonal member of an exclusive trio — n = 5, 8, 12 are the ONLY
  planar cyclotomic orders with 2-dimensional internal space (φ(n) = 4): Penrose,
  Ammann–Beenker, dodecagonal (Baake–Grimm). Real hosts: octagonal quasicrystal alloys
  V–Ni–Si and Cr–Ni–Si (Wang–Chen–Kuo, PRL 59, 1010 (1987)); an eightfold
  quasicrystalline optical lattice for cold atoms (Viebahn–Sbroscia–Carter–Yu–Schneider,
  PRL 122, 110404 (2019)). Context (user-supplied this round, standard): quasicrystals
  discovered 1984 by Shechtman (icosahedral Al–Mn; Shechtman–Blech–Gratias–Cahn, PRL 53,
  1951 (1984) [standard, not re-verified this session]; Nobel Prize in Chemistry 2011);
  they exist in nature (meteoritic icosahedrite).
- **n = 16, 32**: NO material quasicrystal — atomic/alloy quasicrystals stop at 12-fold
  [VERIFIED]. Engineered photonic quasicrystals go further: 8- and 12-fold by five-beam
  holography (Mao et al., JOSA B 23, 2046 (2006)); 18- and 36-fold by multi-exposure
  holography (Varadarajan et al., IET Optoelectronics 2016). A 16- or 32-fold photonic
  quasicrystal is plausible by the same method but not a made object we could cite —
  honest gap.
- **Deployed n = 2^{20+}** (BabyBear 2-adicity 27, Goldilocks 32): no spatial host at
  all. Three honest physical readings, all canon-consistent:
  1. **The ring**: a closed 1D lattice of n sites — 1D periodicity evades the
     restriction; its translation group IS our dilation group ℤ_n (G3), the NTT is its
     Bloch/Fourier decomposition, and the trace subring ⟨g⟩ is the temporal lattice
     (the clock). "A one-dimensional arithmetic lattice on the circle" — canon phrase,
     now with its physics reading.
  2. **The butterfly**: NTT = Kronecker factorization of the cyclic group algebra
     (canon) — the domain's high-dimensional periodic parent flattened into the k-stage
     butterfly dataflow. Physically realized on silicon: **the NTT engine on the
     FPGA/ASIC is today's literal physical crystal of the domain — crystalware in the
     ladder's exact sense.**
  3. **The lattice itself**: rank-2^{k−1} cyclotomic Euclidean lattice — the
     lattice-cryptography material (Kyber's ring), where its "physicality" is metric
     geometry, not matter.

## 4. What this settles, and fences

- point_group_placement.md §3 demoted "information crystals are forbidden objects" to a
  quasicrystal ANALOGY. This note upgrades the geometric half to EXACT PARENTAGE: not
  "like a quasicrystal" — the same parent lattice, two standard constructions
  (cut-and-project vs mod-p reduction), same C_n action (rotation vs dilation),
  [MEASURED] on n = 8. The certification half of the old claim remains retracted.
- f gets a third face: residue degree (delineation THM), point-group selector
  (C_n vs D_n), and now VISIBILITY of the parent's n-gon in the arithmetic shadow
  (f = 1 full, f = 2 conjugate-folded — the script's p = 7 case).
- LiNbO₃ stays what it was: the acentric photorefractive STORAGE crystal of the optics
  thread — not the domain's crystal (fence maintained, c1f15d9).
- One sentence for the sequel: *the machine's workpiece is the arithmetic shadow of the
  same lattice whose geometric shadow is a quasicrystal — the matter that carries our
  symmetry in space is aperiodic, and the matter that runs it today is the butterfly on
  silicon.*

## References introduced by this note (agent-verified unless marked)

Beenker, TH-Report 82-WSK-04, TU Eindhoven (1982) · Baake & Grimm, *Aperiodic Order*
Vol. 1, CUP (2013) [cyclotomic model sets; n = 5, 8, 12 trio] · Wang–Chen–Kuo, PRL 59,
1010 (1987) [octagonal alloys] · Viebahn–Sbroscia–Carter–Yu–Schneider, PRL 122, 110404
(2019) [8-fold optical lattice] · Mao–Liang–Zou–Zhang–Wang–Zeng, JOSA B 23, 2046 (2006)
[8/12-fold holographic photonic QC] · Varadarajan et al., IET Optoelectronics (2016)
[18/36-fold] · Hiller, Acta Cryst. A 41, 541 (1985) [ψ(m) ≤ d; ψ(1)=ψ(2)=0 footnote] ·
Washington, GTM 83, Thm 2.13; Neukirch, ANT I §10 [splitting] · Shechtman–Blech–Gratias–
Cahn, PRL 53, 1951 (1984) [standard; user-shared context, not re-verified this session]
· experiments/cyclotomic_two_shadows.py [MEASURED].

## Addendum (same day): the programmable shadow, and the localization rhyme

*User-supplied context on quasicrystalline optical lattices (tunability, quantum
simulation, localization physics), verified by a citation agent — with one correction to
the shared summary, encoded below.*

**The geometric shadow is programmable [VERIFIED lit].** The eightfold optical lattice
is built from four 1D lattices at 45° with mutual detuning making the time-averaged 2D
potential a genuine static quasicrystal (Viebahn et al., PRL 122, 110404 (2019)), and it
is CLEAN — no solid-state impurities. Raising the lattice DEPTH (laser intensity) drives
a ground-state localization transition at V₀ ≈ 1.78 E_rec (Sbroscia–Viebahn–Carter–Yu–
Gaunt–Schneider, "Observing Localization in a 2D Quasicrystalline Optical Lattice," PRL
125, 200604 (2020)). CORRECTION to the shared summary: depth drives the extended →
critical → localized transitions; beam angles and detuning are geometry/averaging
CONTROLS (they set the eightfold symmetry and staticity), not demonstrated transition
drivers. No peer-reviewed "quasicrystalline optical lattices" review exists to cite —
cite the two PRLs.

**The shadow-crossing fence [load-bearing].** The optical lattice realizes and programs
the GEOMETRIC shadow of ℤ[ζ_8]. Shadow-specific physics does not cross shadows: spectra,
transport, and localization of the optical shadow say NOTHING about the arithmetic
shadow mod p — no cold-atom experiment probes, evidences, or certifies a proximity gap,
a list bound, or C1. What the shadows share is the parent lattice and the C_8 action;
what each does with it is its own. (Same discipline as erasure-vs-error: shared object,
disjoint properties.)

**The one honest ledger rhyme [ANALOGY].** The physics specialty of these platforms is
localization from DETERMINISTIC aperiodicity: the Aubry–André model (Ann. Israel Phys.
Soc. 3, 133 (1980); Harper, Proc. Phys. Soc. A 68, 874 (1955)) shows a deterministic
quasiperiodic potential mimicking disorder well enough to localize, with a SHARP,
spectrum-wide transition exactly at the Fourier-SELF-DUAL point λ = 2J (no mobility edge
in the pure model; generalized models and experiments have mobility edges — an
energy-dependent localized/extended boundary: Lüschen et al., PRL 120, 160404 (2018);
cold-atom realization of AA localization: Roati et al., Nature 453, 895 (2008); random
original: Anderson, PR 109, 1492 (1958)). This paradigm — deterministic aperiodic
structure standing in for randomness, with sharp transitions — is the closest physics
HOME for C1's "arithmetic disorder": the prime ensemble is deterministic arithmetic
conjectured to behave as clean, self-averaging disorder (no glass phase) with a sharp
boundary (the melting curve). Tag: [ANALOGY], ledger-grade. Do NOT promote further: no
claim that the melting curve sits at a self-dual point, and no third name for the curve
(same rule that blocked "horizon"). The rhyme's value is orientation — C1's intuition
has a studied physics genus — not evidence.

**Sequel line.** If crystalware ever wants a laboratory, the tunable eightfold optical
lattice is the programmable edition of the domain's geometric shadow — a simulator of
the shadow, never a certifier of the arithmetic.
