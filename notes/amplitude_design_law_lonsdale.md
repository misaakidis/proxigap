# What determines the amplitudes? — the open design law + the Lonsdale lens

Orchestrator note (2026-08-03, user: "what determines the amplitudes?
explore the open design law. then think like Kathleen Lonsdale").
R142 left the amplitude law OPEN and flagged; this note explores it
against the three in-model principles, finds a candidate law and a
theorem candidate, then runs the Lonsdale lens with the pantheon
discipline (cite banked or produce a registered item; no pastiche).
Feeds R143. Not banked.

## Part I — the amplitude design law

### The constraint R142 already proved

Statically the amplitudes are GAUGE (nothing banked sees them), so a
design law can only come from requirements BEYOND the static base.
There are exactly three in-model sources of such requirements:
symmetry, dynamics, thermality. Run each:

### 1. Thermality: no phases from a diagonal Hamiltonian

The only banked energy is Q, diagonal in the configuration basis;
Gibbs states of a diagonal Hamiltonian are diagonal — MIXTURES, no
phase content. Jaynes/MaxEnt (earned import) agrees from the other
side: MaxEnt with diagonal constraints gives the uniform mixture, and
MaxEnt over PURE states given diagonal marginals leaves the phases
exactly free — R142's gauge theorem in MaxEnt clothing. Thermality
determines magnitudes (uniform on the fibre) and is silent on phases.

### 2. Dynamics: amplitudes are not determined — they are DESTROYED
### (except on the vacuum sector — the theorem candidate)

R124's design-law template asks the canonical state to be stationary
under the added dynamics. The Glauber layer's stationary state is the
uniform mixture (detailed balance is classical). The fold channel is
sharper: R142 proved it is the model's own decoherence channel
(Stinespring dilation erasing B bits). Fixed points of a decoherence
channel are diagonal — so under the model's own arrows, ANY amplitude
choice is transient. The design law's dynamical answer: **amplitudes
are not chosen; they are erased at B bits per fold step.**

EXCEPT: a decoherence channel has a decoherence-free subspace where
the environment register never entangles — the fold classes of SIZE
ONE, i.e. B = 0, i.e. **the Q-vacuum sector.** And the corpus already
banked the key fact in classical clothing: **the fold restricted to
the Q-vacuum is a BIJECTION (R135/R132)** — and a bijection lifts to
a unitary. Composition, the round's theorem candidate:

**DFS = Q-VACUUM: the decoherence-free subspace of the fold channel
is exactly span(Q-vacuum); superpositions of vacuum configurations
fold with coherence intact (unitarily, via the banked bijection),
while every B ≥ 1 configuration decoheres at the banked Landauer
rate. The one place amplitudes CAN persist is the vacuum sector.**

Composes R135's bijection + R142's dilation + R140's class-size = 2^B
with zero new assumptions. Precondition test expected to PASS.

### 3. Symmetry: the only source of NONTRIVIAL phases — characters

The banked quantization mechanism (R106, Kirillov/Clifford–Mackey:
orbits ↔ irreducibles) is the model's own answer to "which pure
states are canonical": orbit states with CHARACTERS as phases —
equal magnitudes on the orbit, root-of-unity phases χ(g). Symmetry
cannot produce arbitrary complex amplitudes, only characters of the
(abelian) stabilizers.

### The candidate law (to adjudicate as one statement)

**THE CHARACTER DESIGN LAW: amplitudes are (i) gauge statically
(R142); (ii) transient dynamically — erased at B bits per fold — off
the vacuum sector, persistent exactly on it (DFS = Q-vacuum); (iii)
where nontrivial, forced by the banked quantization mechanism to be
CHARACTERS: uniform magnitudes, root-of-unity phases.** Corollary
worth stating: the model supports no continuous amplitude freedom —
the phases it can canonically carry are quantized — INTEGRALITY
reaching into the quantum layer. And the phase-problem echo is now
exact rather than a rhyme: the amplitudes the layer cannot pin
(relative phases on a degenerate fibre) are the same data the probe
cannot measure (R98/R99) — the design-law gap IS the phase problem,
stated in the extension.

## Part II — the Lonsdale lens

Kathleen Lonsdale's signature moves, each cited or itemized:

**1. Benzene via hexamethylbenzene: solve the DERIVATIVE the symmetry
makes solvable, transfer to the parent.** She settled benzene's
planarity by choosing the crystal (hexamethylbenzene, one molecule
per cell) where the Fourier analysis closed with no orientational
ambiguity. Our analogue is not just "census small cells" (banked
method) — her twist is the SYMMETRY-COMPLETE cell. ITEM L1: identify
the LONSDALE CELLS — cells where the AGL-orbit structure ALONE
determines the census (one configuration per orbit / orbit-complete
fibres) — and map where they stop. This measures the reach of
symmetry DIRECTLY, complementing R111's 39-bit ceiling from below,
and says exactly where "solve by symmetry, transfer inward" dies.

**2. Lonsdaleite: same atoms, same bonds, different STACKING.** Her
namesake mineral is diamond's polytype — the perfect probe of the
just-banked layer reading (R142d). Sporadic pairs are trivially
"lonsdaleite pairs" (homometric = same full |ĉ| = same everything
per layer). The question with content is the INVARIANT HIERARCHY:
full |ĉ|² (homometry) → per-layer sums (layer tomography, R142's
registered measurable) → total weight. ITEM L2 (builder, extends
layer tomography): where in this hierarchy do fibres separate — are
there same-layer-profile, different-|ĉ| pairs (genuine polytype
pairs, a NEW intermediate equivalence), or does the layer profile
already separate everything the full spectrum does?

**3. Thermal diffuse scattering: the background is data, not noise.**
Her diffuse-scattering work read structure from BETWEEN the Bragg
peaks. In-model: the Bragg/comb part is banked (Diffraction.lean);
the DIFFUSE part = the off-peak |ĉ|² of the near-crystal ensemble —
the near-flip family (R75/R84) and the ε-drive/melting band ALREADY
measured, unnamed. ITEM L3 (naming + builder measurable): define the
model's diffuse-scattering observable — powder-averaged |ĉ|² of the
ε/thermal ensemble minus the crystal comb — and read the melting
band's bimodality as its temperature dependence. Gives the banked
near-flip material its crystallographic name and one new curve.

**4. Divergent-beam photography** (simultaneous multi-angle probes) =
the q simultaneous syndrome rows — cite-only. **5. International
Tables** (the standardizer): the ledger/views discipline — lineage
row, cite-only.

## For R143

(a) Adjudicate the CHARACTER DESIGN LAW as one composite claim; its
three legs cite R142 / (R135+R142+R140) / R106 respectively. The
DFS = Q-VACUUM leg is the theorem candidate — verify the bijection
lifts unitarily and the B ≥ 1 sectors decohere at exactly the
Landauer rate (small-n computation). (b) The integrality corollary
(no continuous canonical phases) and the phase-problem identity
(design-law gap = phase problem) — adjudicate as corollary + naming.
(c) ITEM L1 (Lonsdale cells): one consult + small computation —
define orbit-completeness, find which banked cells qualify, state
where it stops. (d) Register L2/L3 for the builder after its batch;
L2 extends the already-registered layer tomography; L3 is one new
observable + one curve. (e) Fences: the character law governs
CANONICAL states only (arbitrary states remain definable — the law
is about what the model itself selects); no claim that QM's
continuous amplitudes are refuted, only that the model's own
principles never produce them; Lonsdale items obey the null-model
discipline (L1's cell list gets a "how rare is orbit-completeness"
check); nothing feeds BIT-GAIN.
