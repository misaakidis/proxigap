# THE ANGULAR AND THE RADIAL — corpus recall, 3 as the gauge generator, nature's defects mapped, and the halo identity
**2026-08-13.** The round asked: search the corpus for 3-fold rotation and the angular/radial
split, and ask what causes phase transitions and defects in nature — crystals, optics, power
electricity, diffraction, decoherence, halos, fata morgana, iridization/ionization. Outcome: the
corpus already holds most of the frame (§0, recalled with claim IDs); the angular/radial
factorization of the moment index is **exact** and unifies two independently-banked levers (§1);
the 3-fold question **dissolves correctly** — 3 is not a rotation here, it is the angular gauge
generator (§2); the power-electricity triplen mechanism is an **exact** dictionary entry for
Theorem H (§3); the natural defect mechanisms map with banked anchors, two of them newly named
(§4); and the halo question produced a **new proved theorem** — the halo identity — refining the
banked no-caustics row and pinning the full-domain flat-weight count exactly on registered
screens (§5). The synthesis lens (§6): the entire proved toolkit is angular-blind, and that is a
sharp new statement of the missing mechanism. Code `experiments/halo_rings_20260813.py`, data
`notes/data_halo_rings.txt`. HANDOFF untouched per instruction.

---

## 0. What the corpus already holds (the recall)

| corpus row | content used here |
|---|---|
| `THE.STATES.DO.NOT.ROTATE.AND.CAPACITY.IS.PROVABLY.ANGULAR.BLIND` | every real configuration has `E(r) = E(−r)`; no oriented state quantity exists; capacity is `S_B`-invariant — *proved* blind to which blocks, only how many; **no radius, no lever** |
| `FOLDNETWORK.FILTRATION.THM` | the radial filtration IS the 2-adic valuation: mode `χ_r` dies at height `v₂(r)`, machine-checked |
| `CRYSTAL.IS.A.FREQUENCY.COMB…` §5 | the trichotomy: additive = SPACE, 2-part of multiplication = TIME (fold), odd units = GAUGE (Galois); darkness = the diffraction limit, verbatim |
| `T3.DELINEATION` | the melting boundary scales as `1/(f·γ)`, `f = ord_n(p)` — the Frobenius orbit length as the phase-boundary lever |
| `PHASE.DIAGRAM.IS.ONE.BOUNDARY` | eight named transitions = one first-order boundary (Model B/Kawasaki, conserved order parameter, latent heat 4.83 bits, critical droplet `d₀ = 2q`, coexistence bimodality ⟹ no glass) |
| `V.PHYSICS.FRESNEL` | μ_n has no major arcs: **the only caustic is the trivial focus** — speckle otherwise (the sum-product principle stated optically) |
| `CONDENSED.MATTER.FACE.IS.THREE.ITEMS` | vortex lattices excluded (deepest Type I); expulsion exact with *no penetration depth* |
| `THE.ROUTING.LAW…PART.19.CORRECTED.FROM.DECOHERENCE.TO.GALOIS.AVERAGING` | powder averaging is **Galois averaging, not decoherence** — the banked correction |
| `INFLATIONS.THREE.MOTIVATIONS.DISSOLVE…` | the Kibble mechanism's own hypotheses each banked-absent: finite vacuum set, `π₁` trivial, no gauge sector, no causal patches, cycle rank 0 |
| `BOLTZMANN.TEMPERATURE.IS.LOG.P` | `T = 1/log p` — the field is the temperature dial |

## 1. The angular/radial factorization of the moment index [EXACT]

Every demand index factors uniquely: `k = 2^a · u`, `u` odd. On these coordinates:

- **The fold is purely radial:** squaring sends `k ↦ 2k`, i.e. `a ↦ a+1` with `u` fixed. Theorem T
  (the tower diagonalization) is the statement that the demand set resolves along `a`.
- **Frobenius is purely angular:** char-`q` Frobenius sends `k ↦ qk` with `q` odd, so `v₂(qk) = v₂(k)`
  — `a` fixed, `u ↦ qu`. Its orbits on the angular coordinate have length `f = ord(q)`.
- The two actions **commute exactly** (`2·q = q·2` on indices).

So the problem has two independent dials, and two banked results are the *same lever seen twice*:
the corpus's melting boundary `1/(f·γ)` (`T3.DELINEATION`, measured over 𝔽_81, 271,960
evaluations) and this window's phase-matching supply law `P[q | N(ε)] = 1−(1−q^{−f})^{L/f}`
(verified across `f = 1,2,4,8`) are both statements that **the angular orbit length `f` sets the
accidental supply**. Cross-link banked (§7).

**The prize is the doubly extremal corner:** it pins `f = 1` (the field condition `p ≡ 1 mod n`
= perfect phase matching = maximal angular degeneracy) *and* `n = 2^b` (maximal radial tower).
Both dials are turned to the hard end by the problem statement.

## 2. Three is not a rotation — it is the angular generator [EXACT]

`(ℤ/2^v)^× = {±1} × ⟨3⟩` (3 has order `2^{v−2}` mod `2^v`). So in a 2-power domain the number 3
has **no spatial role** — there is no `μ_3`, which is exactly why the triplen census came back
null (`HARMONICS_NONLINEAR` §4) — but it has a canonical **angular** role: 3 generates the cyclic
part of the gauge group, the very group whose orbits are the Galois blocks (the supply quantum)
and whose orbit length `f` is the melting lever. The SO(3) analogy lands as: `v₂` is the radial
quantum number (the shell), the odd part is the magnetic index within the shell — and the corpus
row says capacity is *proved* blind to the magnetic index. The user's instinct "3-fold ↔ the
coprime domain, SO(3), moments" is right in structure: 3 lives in the coprime (unit) sector, and
that sector is precisely what the moments toolkit cannot see (§6).

## 3. Power electricity: Theorem H is the two-phase zero-sequence law [EXACT]

In a balanced three-phase system the harmonics split mod 3: orders `≢ 0 mod 3` cancel across the
three conductors; **triplen** orders (`≡ 0 mod 3`) are zero-sequence — in phase on all three —
and instead of cancelling they **sum in the neutral wire**, which is why nonlinear loads overheat
neutrals. Our system is the **2-phase version**: the phases are the antipodal pairs `{x, −x}`,
and Theorem H is the sequence decomposition —

| three-phase power | this problem |
|---|---|
| phase symmetry `ℤ/3` | inversion `ℤ/2` (`x ↦ −x`) |
| non-triplen harmonics cancel across phases | **odd** demands vanish on symmetric configurations |
| triplens sum in the **neutral** | **even** demands descend to the **fold** at doubled frequency |
| nonlinear load injecting harmonics | the χ⁽²⁾ channel (`y = x²`) |
| neutral-current overload | the fold carrying `⌊h/2⌋` demands one level down |

The user's earlier "triplen" instinct was structurally correct — the modulus here is 2, not 3:
**even harmonics are our triplens and the fold is our neutral conductor.** This is a naming of
Theorem H, not new mathematics, but it is the exact mechanical analogue, not a metaphor.

## 4. What causes phase transitions and defects in nature — mapped

| natural mechanism | what causes it there | avatar here | status |
|---|---|---|---|
| nucleation (1st order) | droplet beats surface tension | critical droplet `d₀ = 2q`; coexistence bimodality; one boundary | banked (`PHASE.DIAGRAM`) |
| quench / Kibble–Zurek | cooling faster than correlation growth | **none** — no time axis; every Kibble hypothesis banked-absent. Defects here are *enumerated by arithmetic, not produced by history*: the census is a partition function with no kinetics | banked kill |
| impurities / doping | foreign atoms create gap states | the prime `p` is the dial (`T = 1/log p`); a defect exists iff a catalogue norm `≡ 0 mod p` — **impurity states in the gap**, at quantized levels (the `A(p)` multiples of 32) | exact (this window) |
| BKT / vortex unbinding | continuous `U(1)` phase, vortex pairs unbind | **none** — angular group is discrete; vortex lattice excluded (deepest Type I) | banked kill |
| diffraction | aperture below wavelength | darkness = the diffraction limit, verbatim | banked |
| decoherence | environment averages phases | **Galois averaging** (the banked correction: it is not decoherence — the "environment" is the Galois group, and it is exact, not dissipative) | banked |
| **iridization** | *monodisperse* droplets → coherent fringes; polydisperse → white | Galois blocks are monodisperse (norm constant on blocks, quantum `φ(2L)/2` orbits) → `A(p)` takes quantized values → **the per-prime violations of `A ≤ annealed` are interference fringes of a monodisperse population**. A polydisperse (smooth) population would give the annealed white — quantization, named with the right optics word | new naming of a proved mechanism |
| **ionization** | field exceeds binding energy — threshold | the mass-gap floor (Theorem S): below `p^{2h/n}` no defect can exist at all. Binding energy, with an exact threshold — a lamp field ionizes only past the floor | naming of a proved theorem |
| halo (22° ring) | randomly oriented identical crystals → fixed-angle ring (powder ring in the sky) | **§5 — new theorem** | proved this round |
| fata morgana | inversion layer ducts light → stacked images of one object | [VOCAB, fenced] the coset-ladder conflicts as stacked refracted images of *one* crystal through the freeze front; anchor: the `p = 12289` family is **one Galois orbit** — one object, 16 images. Naming only, zero bits | vocab |

## 5. The halo identity [NEW THEOREM — proved, verified, and it corrected me twice]

**Setup.** The flat-weight frequency landscape of the full domain,
`u(ξ) = Π_{x∈μ_N} 2cos(2πξx/p)`, `ξ ∈ 𝔽_p^×`.

**Rings always.** `u(cξ) = u(ξ)` for every `c ∈ μ_N`, so the landscape is constant on the
`(p−1)/N` multiplicative rings — the μ_N-screen *always* diffracts in rings, at most `(p−1)/N`
brightness classes. Measured: the bound is **saturated** on every generic screen (degeneracy
exactly 1.0 — every ring its own brightness: speckle *across* rings, `V.PHYSICS.FRESNEL`'s
picture refined to ring resolution).

> **The halo identity.** If `2 ∈ μ_N` (strict registration, `ord_p(2) | N`), then
> `u(ξ) = 1` **exactly, for every `ξ ≠ 0`** — the screen is optically flat at unit brightness —
> and consequently `W(μ_N, {1}) = (2^N + p − 1)/p` **exactly**.
>
> *Proof.* `Σ_{x∈μ_N} x ≡ 0 (mod p)`, so
> `u(ξ) = Π_x ζ^{−ξx}(1 + ζ^{2ξx}) = Π_{c∈C}(1 + ζ^c)` with `C = 2ξ·μ_N`. Since `2 ∈ μ_N`,
> `c ↦ 2c` permutes `C`, so the doubling telescope closes:
> `Π_C (1+ζ^c) = Π_C (1−ζ^{2c})/(1−ζ^c) = 1`. Fourier inversion gives the count. ∎

**Verified** at `(N,p) = (32,257), (32,65537), (16,17), (16,257)`: `u(ξ) = +1` for *every*
nonzero frequency (max deviation `2.3·10^{−11}` over 65,536 frequencies), counts exact — at
`(32, 65537)`: `W = (2^{32}+2^{16})/(2^{16}+1) = 65,536 = 2^{N/2}` on the nose. Generic screens:
6–1,920 distinct magnitude classes, top-ring mass 0.30–0.99.

**Two of my pre-registrations died, and their correction is the content.**
1. I flagged 641 (registered in the `ord | 2N` sense — the ℤ-lift rigidity sense) as a predicted
   halo-former. **No halo**: 20 rings, 20 classes. The halo needs `2 ∈ μ_N` itself, which 641
   fails (`ord = 64`). So the halo identity and dyadic-registration rigidity are **two distinct
   registered-screen phenomena** — I had conflated them.
2. My second guess — "the halo-formers are the Fermat primes" — turned out *equivalent* to the
   proved condition rather than competing: at 2-power `N`, `ord_p(2) | N ⟺ p | 2^N − 1`, and
   `2^{2^k}−1 = Π_j F_j`, so **the strictly registered primes of a 2-power domain are exactly the
   Fermat primes dividing `2^N − 1`.** Both descriptions are the same theorem.

**In the round's optics:** the halo around the moon is a powder ring — randomly oriented but
*identical* crystals put all deviated light at one fixed angle. The registered screen is the
arithmetic version: its domain `{±2^k}` is "identical crystals at all orientations" (one ⟨2⟩-orbit),
and the identity says all off-axis intensity collapses to a single exact brightness — the
diffraction-limit row's "a grating finer than the wavelength looks like a mirror," now with the
mirror *proved perfectly flat*. It refines `V.PHYSICS.FRESNEL`: the only caustic is the trivial
focus on *every* screen; on strictly registered screens even the speckle vanishes.

**Fence:** the identity is one support (`S = μ_N`, the flat-weight cell's top) — an exact pin, not
a bound over supports. Bit-gain on the strip: 0. Its value is mechanism-separation (§5.1) and one
more exact anchor for the `W` primitive.

## 6. The synthesis lens: the toolkit is angular-blind

Line up the round's finding against the proved arsenal:

- capacity: **proved** `S_B`-invariant — blind to which blocks (banked, R78);
- W6/W6′ (this window): the proof's first step **is a Galois average** — `φ(N)·A(p) = Σ_u ω_p(α_u)`
  averages over the angular group;
- the powder sum: **Galois-substitution-invariant** (banked, Diffraction.lean);
- moments and heights: Frobenius- and Galois-invariant by construction.

**Every proved bound is a powder statement — an average over the angular variable.** And every
failure of a sharp statement this window (`S1`'s 35 per-prime violations; the quantized `A(p)`
values; the Galois-block fringes) lives **purely in the angular variable** that those tools
integrate out. In crystallography words: the program owns the **powder diffractogram** and lacks
**single-crystal goniometry**. The missing mechanism, stated in this round's coordinates: an
**angular-resolved height** — a height or norm functional resolved by Galois eigenspace rather
than averaged over the orbit. (This is what pending task #278's "conjugation eigenspaces tracked"
item gestures at; the two levers of §1 say the resolution should be organized by the angular
orbit structure `f`, since that is the lever nature already uses for the phase boundary.)

## 7. Banked

One corpus claim added: `HALO.IDENTITY.REGISTERED.SCREENS.ARE.OPTICALLY.FLAT` (the theorem, its
proof route, the 641 separation, the Fermat equivalence, and the T3 ↔ phase-matching cross-link).

**Fences.** §§1–2 are exact statements about index actions and unit groups, with no new bound.
§3 is an exact structural analogy (naming Theorem H). §4's table pairs each physical mechanism
with a banked or proved in-model anchor; "iridization" and "ionization" are namings of proved
mechanisms, "fata morgana" is vocabulary and fenced as such. §5 is a new proved theorem, verified
numerically, scope: full-domain support, `D = {1}`; it moves no strip bound. §6 is a synthesis
lens, not a theorem — its checkable content is the invariance facts cited. The strip remains
open. HANDOFF untouched per instruction.
