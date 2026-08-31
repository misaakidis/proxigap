# SAFETY_2ADIC — the 2-adic safety chain, mechanisms only

> **SUCCESSOR (S147): the operative chain is now `SAFETY_CHAIN.md`** — the
> elementary form (three engines, two digits, one induction, one gate),
> assembled from S142–S146. This document remains the mechanism ledger and
> the chain's *why* (the Galois face: `χ_{−2}`, conductor 8, the twelve
> mechanisms); its dated blocks below are the round-by-round record.

**2026-08-31, S lane (S083–S107).** This document is the elegant form of the safety
half: no Newton, no sums, no residual estimates, no combinatorics, no computations —
only the underlying 2-adic mechanisms, each stated in a breath, link-indexed to its
derivation round. Statuses are honest: `[P]` derived symbolically (asserts queued),
`[T]` machine-verified, `[M]` measured exact, `[owed]` named bookkeeping. Reading rule:
a later statement wins. **The footer rule stands until the conditions at the end are
discharged.**

---

## 0. THE STATEMENT

> **Safety(3).** For every pair-free configuration `U ⊆ μ_{2h}` (member scope):
> `v(e₃(U)) < 2h` — the three-wave amplitude never vanishes to two digits.
> (`v(1−ζ) = 1`, so `v(2) = h`: "mod 4" *is* "depth `2h`".) `[S085]`

## 1. THE CAST

One local field `K = ℚ₂(ζ_{2h})`, totally ramified, **residue field `𝔽₂`**. One
filtration (the units' digit ladder, `𝔽₂` per window). Two involutions: the
**half-turn** `σ_{1+h}` and the **antipode** `σ_{−1}`. One index-2 subgroup: the
sampler `⟨3⟩`. One character: **`χ_{−2}`** — the quadratic character of `−2`,
conductor 8, norm form `x² + 2y²`. `[S102, S104]`

## 2. THE CHAIN — twelve mechanisms

**L1 — The sign is between the digits.** `−1 = 1` in `𝔽₂`, so the antipode acts
trivially on every graded piece: the sign exists in *no* digit, only in the extensions
between digit planes. Phase is spin-blind; the kill is the first quantum correction;
isotypic splitting fails integrally — the two-digit system is the management of this
one identity. `[P, S107]`

**L2 — Pair-freeness is the symmetry ban.** The totally dark configurations (`e₃ ≡ 0`
identically) are exactly the full cosets of 2-power subgroups — and every such coset is
antipode-closed. **The hypothesis of safety is precisely the ban on the symmetric dark
states**; the theorem says the ban propagates. `[P, S098–S099]`

**L3 — Phase rides free.** Squaring is the isogeny of the tower; below the last break
it doubles digits (Frobenius regime): phase descends every octave at no cost, for every
record. `[P, S090, S102]`

**L4 — The kill lives at the last break.** The ramification breaks of `Gal(K/ℚ₂)` are
the ruler; the deepest break, at depth `h`, is the half-turn — which is **`⟨3⟩`'s own
involution** (LTE), while the antipode stays outside. Everything called "the kill
layer" is the arithmetic of that break. `[P, S102]` **Local mirror (S111):** the
shadow ring is local — `𝔽₂[y]/(y^h−1) = 𝔽₂[z]/(z^h)`, `z = 1+y` — so the ruler is
its *unique* filtration; the sampler coboundary obeys the exact jump law
`\mathrm{depth}((σ₃−1)z^n) = n + 2^{v₂(n)}` (= the `[T]`-verified coboundary 2-power
law, S079); the moments are the `z`-coordinates of the mass polynomial; and **the
charge of shell `j` has the exact address `h − 2^{j+1}`** (closed form
`C_j = z^{h−2^{j+1}} + z^{h−2^j}`) — the TIV bits live at the co-ruler positions.
`[P, S111]`

**L5 — The sampler leaks shells, never the whole.** `σ₃` swaps exactly the
quarter-turns `±i`; deeper sampler elements antipode deeper shells (the leak ladder:
shells and sampler depths are dual). But the *global* antipode is the ladder's
never-attained limit: `−1 ∉ ⟨3⟩`. Graded leaks can never assemble the whole sign.
`[P, S105]`

**L6 — The certificates wear the flip.** The certificate operator's Jacobian twist is
`−2/3`, and `χ_{−2}(−2/3) = −1`: the detecting kernels are intrinsically
antipode-twisted — they carry the one datum the untwisted tower lacks. **Derived from
pure transposition (S110): the adjoint of the dark operator inserts antipode ×
Verschiebung × inverse-sampler — twist class `−1/6 ≡ −2/3 (mod squares)`,
`χ_{−2}(−6) = −1`. The flip is forced by duality: detection is contravariant.** `[P,
S110; independently S105/S071, measured S061–62]`

**L7 — TIV is `χ_{−2}`.** The sampler's fixed field is `ℚ₂(√−2)`; the comma
`−1 ∉ ⟨3⟩` **is** `χ_{−2}(−1) = −1`. The program's free bit — day one's "TIV as the
degree of freedom," the spin, the gauge of the kill layer — is the quadratic character
of `−2`. Its 2-adic non-norms are `\{5,7 \bmod 8\}`: the free datum is "not of the form
`x² + 2y²`." `[P, S104; gauge identification S089]`

**L8 — The free bit is born at conductor 8.** At conductor 4, `−1 ∈ ⟨3⟩`: no comma, no
freedom, no possible darkness. The comma opens at conductor 8. **The enumerated base is
the pre-comma world plus the birth level — that is why a base exists and why
enumeration suffices there.** `[P, S106]`

**L9 — Transparency above the conductor.** `χ_{−2}` reads only mod 8; the tower above
conductor 8 lies in its kernel: **the free bit is neither created nor destroyed between
`2h` and `8`.** (Every mod-8 law the campaign measured — octave-3 locality, selection
rules, mass conditions — is this conductor showing through.) `[P, S106]`

**L10 — The quarter-turn is tower-constant.** `i = ζ₄` is the same element at every
level; `σ₃(i) = −i` uniformly; the tower above 8 fixes it. The charge does not move.
`[P, S107]`

**L11 — Functoriality (inflation–restriction).** The subgroup above conductor 8 fixes
the charge and lies in `\ker χ_{−2}`, so the obstruction's χ-component restricts
trivially and is **inflated from `(ℤ/8)^×`: TIV-freeness is a conductor-8 statement.**
The Ext-bookkeeping is delivered (S109, the Ext ledger): above conductor 8 is exactly
the squares, so `Hom(G,𝔽₂) = \{1, χ_{−1}, χ_2, χ_{−2}\}` — the whole extension panel
is conductor-8, at every level (inflation is an identity, not an argument); `χ_{−2}`
is the antipode coordinate in the sampler splitting, with
`\ker(\mathrm{res}_{⟨3⟩}) = ⟨χ_{−2}⟩` (the sampler is structurally `t`-blind); the
ladder's local glue is `i·χ_{−1}` (S094's `\binom{c}{2} ≡ \mathrm{bit}_1(c)` is the
cocycle); and the Bockstein has `\ker β = ⟨χ_2⟩` (phase rides free),
`\mathrm{im}\,β = ⟨β(χ_{−2})⟩` (the kill charges only TIV²). The base boundary is
where the Bockstein table changes (birth-octave anomaly). `[P, S107 + S109]`

**L12 — The base.** The conductor-8 layer lies inside the enumerated base `[T]`: the
bit shines at its birth level, and transparency carries the shining up the tower.
`[T, S048; elementary form exhaustive at the birth octave]`

## 2½. THE LOCAL LAWS (S111–S112) — the chain's coordinates

The shadow ring is **local** (`𝔽₂[y]/(y^h−1) = 𝔽₂[z]/(z^h)`, `z = 1+y`): the ruler is
its unique filtration, the octave its Frobenius (`z ↦ z²`), the moments its
coordinates, and the `[T]`-verified coboundary 2-power law its jump law
(`\mathrm{depth}((σ₃−1)z^n) = n + 2^{v₂(n)}`). In this frame, all `[P, S111–S112]`:

- **The charge address theorem**: the TIV bit of shell `j` resides at depth
  `h − 2^{j+1}` (closed form `C_j = z^{h−2^{j+1}} + z^{h−2^j}`) — the co-ruler.
- **The dependency lemma**: `Σ_{x∈S} Ψ̄(y^x) = ē₃(S)` — **phase ⟺ the occupied
  images sum to zero**: phase is the gauge dependency, in one Newton line.
- **The address ultrametric**: `v(y^a + y^b) = 2^{v₂(a−b)}` — the local depth of a
  pair is the 2-adic proximity of its addresses (clustering, exact).
- **Transparency + unique-closest-pair**: on `\mathrm{bit}_1(|S|) = 0` strata the
  dark operator is depth-transparent on the occupied span; a subset's Mahler depth is
  a 2-power unless its minimal 2-adic distance collides.
- **THE CONFINEMENT THEOREM**: generic occupied combinations live at 2-power depths
  `≤ h/2`; every charge address is a non-2-power `≥ 3h/4`. **Darkness has no generic
  route — only the collision cascade, which must sustain exact coincidences across
  `≥ κ−2` octaves** (unifying off-locus safety, the shell-mismatch lemma, and the
  counterfeit cascade as address arithmetic).
- **The lane convergence**: the orbit-certificate equations are the elementary form —
  `λ_B(Ψ̄ y^x) = T_B(x) + D_B(x) + 1_B(x)` (triple-sum-count congruences per
  `⟨3⟩`-class); the R lane's class laws (`N_C ≡ 0 \bmod 4`, `λ_C(F) = W_C`) are its
  verified instances at small conductors.

The gate's final local form: **the cascade problem** — no phase member's solution
subset can run the coincidence table from the 2-power reach to the co-ruler charge,
and the enumerated base refuses the start. And the cascade has a price list, all
`[P, S113]`:

- **The rung equations**: cascade rungs = up-set parities
  `\#\{x ∈ A : x ⊇ n\} ≡ 0` (Lucas); deep subsets = codewords of the chain-ideal
  code `(z^D)` inside the member.
- **The depth–weight bound**: `v(m_A) ≤ h − h/|A|` — reaching the shell-`j` charge
  costs `|A| ≥ 2^{κ−1−j}` (five-line parity-split induction).
- **The extremal classification**: equality holds **iff `A` is a coset of a 2-power
  subgroup** — only cosets are extremal (L2 re-derived as the equality case of an
  inequality); the charge addresses are exactly the equality depths, and `C_j` is
  itself a coset: **only cosets can counterfeit the charge, and the charge is a
  coset.**
- **The minimal cascade**: on a coset the Frobenius term dies (`m_A² = 0`) — the
  dark equation at minimal weight is a two-coset interference
  `Ē₂m_A + m_{3A}`.
- **THE COSET DEMAND + no-coset criterion** `[P modulo (D4)+shine]`: darkness
  through minimal cascades requires a full 2-power coset of size `2^{κ−1−j}` inside
  the member at the shining shell; absent it (and its near-extremal neighbors), the
  shell certificate survives. Named remainder: the near-extremal classification, the
  shell-selection (`v(𝔉)`) ledger, and coset-freeness of phase members (the
  q-binomial/packet/rigidity instruments aim exactly there).
- **THE PIVOT BICONDITIONAL** `[P, S114]` — near-extremal DISSOLVED: the chain
  ideals are subgroup-norm ideals (`z^{h−2^t} = N_{H_t}` exactly; depth `≥ h−2^t` ⟺
  union of full `H_t`-cosets), so on transparency strata the shell-`j` charge is
  reachable **iff the member contains a full `H_{j+1}`-coset**. Coset calculus:
  `ē₃(\text{coset}) = m_{3A}` in one line (S099 brightness re-derived; the full
  ring is bright).
- **THE SHELL-0 EXCLUSION THEOREM** `[P, S114]`: a phase member containing a
  parity-class coset forces `\binom{|B|}{2} ≡ 1`, hence `bit₁(|S|) = 1` —
  **on the transparency strata (`bit₁ = 0`) no phase member contains a parity
  coset: the top certificate block is never blocked.** Bonus: the excluded branch's
  remainder is nearly dark one shell down (`v(ē₃(B)) ≥ h−4`) — the descent seed for
  `bit₁ = 1`.
- ~~**THE ASSEMBLY (transparency strata)**: safety there reduces to the top-block
  shine~~ **RETRACTED (S117)**: leading-depth emptiness is not annihilation —
  image elements carry tails at pivot-free depths, so coefficient functionals are
  not certificates; the gauge slide is likewise vacuous (`W(S{+}r) = y^{3r}W(S)`:
  the dark condition is gauge-invariant, so certificates must be class-built).
  **The correct criterion `[P, S117]`: safety ⟺ some `λ` with `(Ψ̄^Tλ)|_S = 0`
  (the `[T]`-verified off-support relaxation, S076) has `λ(𝔉) = 1`, `𝔉 = E₃/2`.**
  The structure theorems above (bound, classification, exclusion, biconditional as
  a leading-depth statement) stand and now serve as unconditional constraints on
  any conspiracy; the open core is again the survival/conspiracy statement, better
  fenced than at S088.

## 2¾. THE OCTAVE INDUCTION (S115) — the chain as an induction on the conductor

**`Safe(κ)`**: every phase member at conductor `2^κ` has `𝔉(S) ∉ Ψ̄(M_S)`.
**Base**: `κ ≤ 3` `[T]`. **Step**, per phase member: **sort** by
`bit₁(|S|) = ε(Ē₂)` `[P]`. On `bit₁ = 0` (transparency): pivots = Mahler depths,
top block reachable only via a parity coset, and **the shell-0 exclusion forbids it**
`[P]` — safety ⟸ **the shine**, which is exactly the source's top-address
coefficients (`[z^{h−1}]𝔉 = 𝔉_{h−1}`, `[z^{h−2}]𝔉 = 𝔉_{h−2}+𝔉_{h−1}` — one Lucas
line, S115): the top-triple/bright-line extremal bookkeeping `[★ owed, over banked
S093/S096–97]`. On `bit₁ = 1` (interference — where all excluded cosets live): the
splitting equation **folds the member one octave** (coset part fold-invisible;
remainder folds to a phase multiset with `ē₃(B)` already deep — the descent seed
`[P]`) — apply `Safe(κ−1)` `[★ the descent reduction owed]`. The kill digit rides
the same descent (one digit per octave) `[★ frame]`. The fold chain terminates at
conductor 8 — the birth conductor — where the base refuses `[T]`. **Three arrows
proved, two owed (★), one ledger (★★ = the shine); every mechanism appears exactly
once; parametric in `j`; the two hard cases coincide on one stratum instead of
multiplying.**

**Verified at S118** (`experiments/s118_local_frame_verification.py`, ~128k checks,
zero failures): the S111–S117 identity/structure queue is `[T]` — the reduction
chain exact (`c = T − 2O`, `O = W + Ψ̄(G)` mod 2, 18,432 configurations), the
depth–weight bound exhaustive at h=16, the shell-0 exclusion **exhaustive at h=16
and h=32**, transparency, the ultrametric, the ideal structure, the ℤ-identity;
base safety re-verified (no dark pair-free at h=8 exhaustive/h=16). **Measured
correction: the dark equation's source is `𝔖 = 𝔉 + W`** (`W` = wrap/carry
parity; the `W`-less form fails on 32/297 phase configs) — *half-count plus
carry*, exactly the R lane's certificate content. **Two measured laws `[M, S118]`, one rescoped at S120:** ~~the mirror law~~ —
**holds `h ≤ 16` only; REFUTED at h=32** (centerless members exist: unions of
mirror blocks with distinct centers — affine cubes ∪ half-turn pairs; S120) —
and **MASS QUANTIZATION** — every phase shadow set has `|S| ≡ 2 \bmod 4`,
**robust at h=32 across all probes**: the transparency stratum is empty of phase
set-members; the induction's sort branch collapses onto the interference
stratum. **The corrected structure (S120, `[M-frame]`): THE BLOCK DECOMPOSITION**
— every observed member is a union of centrally-symmetric blocks of three
corpus-known types: **lifts** (h=32 `m=6` exhaustive: exactly the affine
Frobenius lifts of the h=8 members — the lift law), **packets**
(`B + \{0,h/2\}`, S099–100's antipodal-pair packets, measured in the wild), and
**parity-coset blocks** (S114) — the octave induction's branch structure, now
three-branched, as measured taxonomy. Complete h=16 census: **40 members, four
families** (exhaustive). Certificates are composite (single class functionals
cover ~25%). Targets: the tower collision (mass derivation); the block
classification (h=64 probe first — probe-before-prove, twice vindicated).

**The line laws (S119) `[P]`:** phase, read on the integer line, is one
divisibility — `(1+q)^h \mid Ẽ₃` over `𝔽₂` — giving in a few lines each: **the
spread bound** (`σ^* − σ_{\min} ≥ h`), **the diameter bound** (`x_m − x_1 ≥ h/3`
— the pincer's archimedean jaw, elementary), **the solo-window vanishing** (in
the `[h,2h)` regime the middle window `(σ^*−h, σ_{\min}+h)` has all counts even —
no unique representations in the middle; unique reps confined to the edges), and
**the companion law** (`N(σ^*−h)` odd — the top deposit's companion exists
exactly one conductor below, S096 made a theorem). The S118 discoveries are
pinned to two named arguments: **THE PALINDROME LEMMA** (mirror = the odd-parity
profile `O_0` is a palindrome; forcing = unique-representation rigidity of the
edges vs the silent middle) and **THE TOWER COLLISION** (mass: at `m ≢ 2 \bmod 4`
the multiplier dichotomy — `\binom{m−1}{2}` and `m−2` both even iff
`m ≡ 2 \bmod 4` — drags the member through an `h`-deep moment tower vs the
depth–weight bound; `m ≡ 3` killed outright at rung 0).

**The box (S121) `[P]`:** the local ring is a lossy cavity — **the drain theorem**:
the kinetic flow `n ↦ n + \mathrm{lowbit}(n)` funnels every monomial into the
2-power staircase and off the wall in `≤ 2κ` steps (confinement from the flow
side: only the member's own potential can pump off-staircase depth, rung by
rung); **the box's true bound states are exactly S110's cokernel** — the TIV
ladder (`κ−2` charge doublets at the co-ruler addresses) plus three mass modes:
the charge bits are the only states that do not radiate, and the sampler-side
matter cannot see them. Phase on the line = a standing wave of wavelength `h`
(node plateau = the solo window; antinodes = the extremal deposits). Mass
quantization reformulated as **the charge rule** (net molecular charge
`≡ 2 \bmod 4`; anomaly-cancellation form, probe queued). One lens prediction
(resonance quantization of the potential depths) refuted in-round by hand — the
exceptional member's `d_2` lands exactly on the shell-0 charge address `h−2`
(flagged).

**The wave equations (S122)**: the box's equation set, exact — **dispersion**
`E(n) = |n|_2^{−1}` (= the jump law); **mode-fitting** `L ≥ λ` (= the spread
bound; harmonics = wrap regimes); **the Fredholm alternative** `[P]` (`Kg = f`
solvable ⟺ all `⟨3⟩`-orbit sums of `f` even; obstructions = the mass+charge
spectrum; pseudo-inverse = the staircase solve); **the Born series** `[P-frame]`
(`g = Σ(K^-V)^j K^-𝔖` with per-rung price list — `V` pays ≥ 1 per insertion,
`K^-` withdraws `2^k` at staircase rung `2^k`; darkness = convergence with every
resonance condition met — the cascade as an iterative Green's-function scheme,
finite per member, probe queued); **superselection/Wigner–Eckart** (charge
sectors closed to `⟨3⟩`-covariant operators; only the `χ_{−2}`-twisted
certificate operators change charge); **the uncertainty relation** `[P]`
(`|A|·(h − v(m_A)) ≥ h` — depth–weight as `Δx·Δp ≥ ℏ` with `h = ℏ`; **coherent
states = the 2-power cosets**; the symmetry ban = the ban on coherent dark
states; the coset demand = only coherent states counterfeit a coherent charge).

**The physics of safety (S123)**: the chain as a no-dark-state theorem — **TIV =
the topological parity charge of the cavity** (superselected, non-radiating, one
qubit per deep shell, protected by the antipode symmetry the tower lacks; the
2-adic Kramers/Majorana doublet; "the bit must shine" = topological protection:
a symmetric perturbation cannot gap a protected zero mode; the certificates =
the symmetry-breaking probes, twist forced by duality). **The ported method —
BLOCK SURGERY (the endgame program)**: index `ι(S)` = the charge residue of the
drive (well-defined by Fredholm + superselection); moves = add/remove one
symmetric block (lifts / packets / parity-coset blocks — S120's taxonomy);
prove one **anomaly-matching lemma per move** (parity-coset surgery = S114's
splitting calculus in embryo; packet surgery = S100's recursion; lift surgery =
Frobenius transport `[T]`); connectivity via the block decomposition (h=64
probe first); evaluate the index at the enumerated base. Plus **the sum rule**
target (drive-side global identity: total pairing weight across channels fixed,
matter channels zero by superselection ⟹ the charge line carries the
remainder). This is the octave induction sharpened: branches → moves, descent →
index flow, shine → anomaly matching.

**The parity-coset surgery (S124) `[P mod two ledgers]`** — the block-surgery
program's first anomaly-matching lemma, at count level: exact splitting counts
(`T_{\text{even}}(S) = (w−1)(w−2)/6 + \binom{|B|}{2}` — **uniform-exact**;
`T_{\text{odd}} = |B|w/2 − n_{a\bmod4} + T(BBB)`); **the uniformity theorem**
(the coset block loads exactly the coherent charge vector `N_{H_1} = z^{h−2}` on
its parity side — the block is charge-coherent); **the anomaly-inflow law**
(the loading bit `= [\binom{|B|}{2} ≡ 1 \bmod 4] ⟺ |B| ≡ 2,7 \bmod 8` — a
mod-8 law, the conductor showing through as ’t Hooft inflow); **the index-flow
law** (`T_a(S) ≡ T_a(BBB) − n_{a\bmod4} \bmod 4` at odd addresses, `κ ≥ 4` —
the drive's charge data transports to the remainder with explicit
class-count torsion). Remaining bookkeeping, finite and assert-ready: the wrap
ledger (universal triangle-wave counts + cross-comparison bits) and the
image-side quotient (columns deform by coherent-line torsion only —
half-computed). Next moves: packet surgery (S100 recursion), lift surgery
(Frobenius transport).

**The packet surgery (S125) `[P mod two ledgers]`** — move 2, exact: for
`S = B ⊕ \{0, h/2\}` (`β = |B|` odd), the type split gives
`T_a(S) = 4(T^B_a + T^B_{a−u}) + Q_a + Q_{a−u}` — **the cubic layer is
invisible mod 4 and the packet's whole two-digit content is the pair-collision
function `Q(b,b') = 2b+b'`** (the degree collapse as an equation; phase ⟺ `Q̄`
`u`-periodic); **the carry descent**: every `B`-triple deposits odd wrap parity
at both landing addresses ⟹ the carry channel carries `B`'s folded triple
parity at conductor `h/2` — **one degree per octave** (count channel drops a
degree, carry channel drops an octave); **the mass side derived**:
`Ē₁ = z^{h/2}m_B`, `Ē₂ = y^{h/2}m_B²` exact ⟹ `d_1 = h/2` and
`d_2 = v(1 + y^{h/2}m_B²)` — **S121's spectroscopy reproduced exactly**
(including `d_2 = h−2` = the Sidon block); **the vertical gauge**: occupied
columns pair with differences `z^{h/2}·(⋯)` — the packet halves the effective
shallow rank. Index flow: `ι(S) →` (`Q`-data of `B`, `B`'s fold-phase at
`h/2`), floors separated at depth `h/2`. Two moves of three now cut; lift
surgery next.

**THE PARITY PINCER (S152) `[P]` — the kill's master frame; the n₁ = 1
stratum dead.** The integer parity split
`ℤ[ζ_{2h}] = ℤ[ζ_h] ⊕ ζ·ℤ[ζ_h]` makes darkness TWO conditions: (D-even)
`e₃(U₀) + e₁(U₀)e₂(U₁) ≡ 0 mod 4`, (D-odd)
`e₂(U₀)e₁(U₁) + e₃(U₁) ≡ 0 mod 4` — records of the parity halves, each
itself a pair-free configuration ONE OCTAVE DOWN (pair-freeness at 2h
excludes the conductor-h antipodes in each half). Mono-parity ⟹ (D-odd)
vacuous (lift-route consistency); the S151 kill = the full-shadow n₁=2
instance; the half-turn kill machinery ABSORBED. **(MK) = induction on
the minority count n₁, inside the conductor induction** ((MK-rel): given
Safe(κ−1) suffices — the S144 schema accommodates). **n₁ = 1 KILLED
[P]:** e₂(U₁) = e₃(U₁) = 0 ⟹ (D-even) says e₃(U₀) ≡ 0 mod 4 — the even
half (mass m−1 ≥ 9, pair-free) is DARK one octave down ⟹ contradicts
Safe(κ−1): a dark member can never have a lone minority-parity point.
**THE e₁-LAW [P]:** v(e₁(V)) ≤ h−2 (2h-units) for every pair-free V,
equality exactly at full shadow (S113 bound + the section-word lemma as
extremal case). **n₁ = 2 doubly cornered [P]:** (D-odd) ⟹ v(e₂(U₀)) ≥
3h/2 ⟹ the even half's shadow is PAIR-PHASE with second digit h/2-deep —
equivalently the FROBENIUS-EXACTNESS GATE `m(y)² ≡ m(y²) mod 4` (new
one-line reformulation of pair-phase; forbidden through mass 5 by S131,
at full shadow by S151); (D-even) ⟹ TWISTED DARKNESS e₃(U₀) ≡
∓ζ^{w₁+w₂}e₁(U₀) mod 4 (the S100–S101 twisted-first-degree shape as a
refutation target). n₁ ≥ 3: the pincer — both-deep branch (odd half
twisted-dark + heavy record-depth demands) or exact mod-4 collisions
(census strata). Every stratum = records of STRICTLY SMALLER pair-free
configs: size descent inside the conductor induction. Asserts queued:
component split vs brute force 2h ≤ 32; e₁-law scan; n₁=1 vacuity;
**pair-phase existence search n ≤ 64 (the cheap falsifier — to be RUN)**.
Named next: kill n₁ = 2 (level-2 completeness + twisted darkness), the
n₁ ≥ 3 table, the synthesis.

**THE FIRST FAMILY KILL (S151) `[P]` — (MK) proved on the entire j=1
coset–cluster family.** Rung 2's first theorem. The family system (S146,
re-scoped to the S150 widened family) reduces to TWO congruences in
`Ω = ℤ[X]/(X^n+1) ≅ ℤ[ζ_h]` (n = h/2; the unsigned diagonal
`n₂ = (1+X^n)Σ X^{2a} ≡ 0` identically, so `E₂(ζ) = d²/2`,
`E₃(ζ) = [d³+2d(ζ³)]/6`): (K1) even side `E₃ ≡ ε₀ζ^{x'}d mod 4` (banked,
depth-consistent at n−1 as it must be); **(K2) odd side
`(1±ζ^e)d² ≡ 0 mod 8`** (e = half the cluster gap). **THE SECTION-WORD
LEMMA `[P — one line]`: for EVERY ±1 word on a full section,
`d = −2[1+(ζ−1)g]/(ζ−1)` with unit bracket ⟹ `v(d) = n−1` EXACTLY,
unconditionally** (the sharp form of the section identities). Then
`v((1±ζ^e)d²) ≤ (n/2) + 2n − 2 < 3n = v(8)` (no nonzero gap gives the
window more than n/2): **(K2) UNSATISFIABLE — no member of the j=1 family
(all gaps, half-turn slice included) is ever dark, at any conductor.**
Cross-validated twice: the mod-4 level of the same condition ⟺ gap ≡ 0
mod 4 = EXACTLY the S150 phase classification (one object gives the
family's existence and its death); instance at h=16 (S = E ∪ {1,5}):
predicted obstruction level v = n−2+2 = 8 ⟹ a ±2 in odd classes mod 4 —
direct count: ΔM₇ = −2, ΔM₁ = −6 ≡ 2 mod 4 ✓ phase holds, kill fails ✓
(one spot-check index slip caught against antiperiodicity, corrected in
place). Mechanism: the section word is half-deep EXACTLY; the family is
one half-octave short of darkness, always — the mismatch principle at
family scale. (MK) LEDGER: mass 6 (S138) + the j=1 family (S151) CLOSED;
j ≥ 2 families next (same two-step one level down the ladder — expected
uniform); band Diophantines + general k on the classification side.
S146's ζ₈-window program superseded by this kill. Asserts queued:
(K2)-failure scan h=16/32; section-word lemma exhaustive; j=2 instance;
(K1) ledger.

**THE REFUTATION AND THE CLASSIFICATION (S150) `[T + P + X]`.** Pushing
the S149 eigen-equation to completion REFUTED S148's half-turn law: its
deep twisted eigenvectors `Y^{s/2}·Inv` are real phase members —
**`S = {0,1,2,4,5,6,8,10,12,14}` at h=16 is phase with `m_S² ≠ 0`**
(verified exhaustively by hand, all 16 classes even; symbolically
`ē₃ = m_{4ℤ}·y(1+y⁴)·… = 0`). The census "coset⊕pair" family was always
the WIDER family — 2-clusters with gap `≡ 0 mod 4`, not just half-turn
pairs: **the h=64 count 240 = 2·C(16,2) matches the eigen-condition
`t ≥ 2` exactly.** Corrections owned: S148 §3 banner (the
promote-without-probe pattern's third instance — the named falsifier was
queued, not run); S146 §0 banner (`ē₂(E) = m_{4ℤ}`, not `m_E`; the family
system untouched); SAFETY_CHAIN §5/§9 rewritten. UNAFFECTED: the safety
criterion (S144 — (MK) was always on mixed members), the mass theorem,
mismatch/slope lemmas, packet-toll (true of packets), all S149 kills.
**THE CLASSIFICATION `[P started]`:** the current equation is a
CENSUS-TAKER — **THE COSET–CLUSTER FAMILIES**: block one level up the
subgroup ladder ⟹ cluster class at the half-period, gap one level deeper
(`j = 1`: parity coset + gap ≡ 0 mod 4 ✓ refutation family; `j = 2`:
`4ℤ`-structure + class-2 cluster + gap ≡ 0 mod 8 — derived closed-form:
`m_{4ℤ} + m_{8ℤ}(y^{w₁}+y^{w₂}) + m_{4ℤ}y^{w₁+w₂} = 0` ⟺ both
conditions). k=1 landscape: odd gap dead [P] + below-band dead [P] +
regime B classified + band Diophantines open. **The corrected gate: rung
1 = classify mixed members per k (current equation); rung 2 = kill each
family at the second digit (the S146 system re-scoped = the j=1
instance).** Asserts queued: widened family h=32/64; j=2 family h=64;
band sweep; re-scoped family system.

**THE MEMBER CURRENT EQUATION + THE ODD-GAP KILL (S149) `[P]` — first
blood on rung 1.** The half-turn law's proof surface derived exactly:
lift-bit coordinates (`w = w̄ + uμ`; `m_W = m̃ + z^u d_W` with `d_W` = the
lift-bit polynomial; `ē₃(W) = ē₃˜ + z^u T_μ`) give **(★★)
`g²m̃ + ē₃˜ + z^u[c(g) + gē₂˜ + g²(m̃+d_W) + T_μ] = 0`** — two exact
levels; the carry `R = (g²m̃+ē₃˜)/z^u` has `[Z^n]R̄ = [z^{u+n}](·)`: **the
wrap objects are z-moments** (Lucas: `C(σ,u) ≡ bit_{κ−1}(σ)` — S118's W
derived, not conventional); the ε-law: `|μ|(β+k−1)` with `β+k` odd ⟹ **the
total-lift-bit freedom cancels identically on the member branch**. `k = 1`
(`W = 2` points, gap `δ`, `t = v₂δ`, `ρ = v(ḡ)`): fold ⟺
`ḡ²(1+Y^δ) = 0` ⟺ `2ρ ≥ u − 2^t` ⟹ (depth–weight S113)
**`β ≥ 2^{κ−1−t}`** — a 2-cluster forces a near-full block. (CUR₁) has
every depth EXACT (jump law: `v((σ₃−1)ḡ) = ρ + 2^{v₂ρ}`;
`v(R̄) = 2ρ+2^t−u`): **the subcase kill** — `ρ < u−2^t` makes the carry
uniquely minimal, uncancellable ⟹ the band `ρ ∈ [u−2^t, u−2^{t−1})`; and
**THE ODD-GAP KILL: `t = 0` DEAD at every conductor** (band ⟹ `ρ = u−1` ⟹
`ḡ = Z^{u−1}` = the all-ones ⟹ `B = [0,u)` full ⟹ `m = h+2 > h` — no room;
self-contained, the `(Z^{u−1})`-ideal is one-dimensional). Even-gap
remainder: in-band = the three-term exact-depth cascade (`R̄ + (σ₃−1)ḡ +
ḡ(1+Y^s)`, minimum attained twice ⟹ rigid Diophantines
`ρ = u−2^t+2^{v₂(·)}`); above-band = **the eigen-equation
`σ₃(ḡ) ≡ ḡY^s mod Z^u`** (sampler acts as a translation; `s ≡ 0` ⟹
σ₃-invariant = orbit sums, classified). Asserts queued: (★★)/(CUR) vs
brute force `h ≤ 32`; the vacuity check; the band Diophantine sweep
`κ ≤ 6`; the eigen-equation scan. Named next: close the even-gap band ⟹
`k = 1` done; then general `k` (slope lemma feeds the fold); then (MK) on
mixed packets.

**THE CHAIN IMPROVED (S148) `[P + T/M]` — one veto, one closed form, one
law promoted.** **THE MISMATCH LEMMA `[P]`** (the chain's single veto):
`σ(f) = f·g`, σ depth-preserving, `f ≠ 0` ⟹ `g` a unit — one line; the
step lemma, the cocycle laws, and all five clashes (S135/S139/S142/S144)
are its instances. **THE SLOPE LEMMA `[P]`**: for ANY parity split of a
cluster, the cluster condition ⟺ `∃ω ∈ 𝓔: c(a) = aω ∧ c(b) = bω` — one
even-supported cocycle slope drives both blocks; odd-cluster corollary =
S142's mono-parity theorem in two lines; even clusters (member branch) ⟺
slope equality `c(a)/a = c(b)/b`, satisfiable at the fold (shifted
clusters) ⟹ the member branch's parity forcing lives at the CURRENT
level. **THE HALF-TURN LAW `[T ≤ 16, M ≤ 64]`** (promoted from the data):
every phase set is half-turn closed (`S = S + h/2` ⟺ `m_S² = 0`) — every
member is a packet with `β` odd (S125's stratum); all census families and
the S120 mirror counterexamples verified `+h/2`-closed (S120 §3 had
already written them as `B + \{0,h/2\}`); cheap falsifier: any phase set
with `m_S² ≠ 0`. Consequence `[P]`: the packet's odd records lie in
`(z^u)` ⟹ `ē₁ē₅ = 0` (wall capacity) ⟹ **`D₃(member) = c(g)² + z^u·(one
ledger)`** — the descent toll = the cocycle squared + one wall quantum
(base members: even toll, hand ×2 — feeding the descent dichotomy: even
toll + Safe(κ−1) ⟹ dark members carry a quarter-relation). **THE GATE
LADDER: half-turn law (k = 0; proof surface = the even-cluster current
equation) → (MK) on mixed packets (equations = S145/S146) → safety(3).**
`SAFETY_CHAIN.md` updated in place (§2 one veto, §3 slope lemma, §5 gate
ladder, §9 status). Asserts queued: slope lemma `c ≤ 16`; half-turn law
wider probe at h = 32; packet-toll ledger; even-toll census.

**THE FAMILY EQUATIONS (S146) `[P]` — the coset⊕pair kill as a rigid
two-system on the sign word.** The canonical mixed stratum of (MK) driven
into the doubled frame. **THE SECTION IDENTITIES:** the signed parity coset
is a full section `V` of `μ_h` (one point per antipodal pair);
`Φ_V·Φ_{−V} = 1 − t^h` collapses the self-convolutions:
**`e_r(V)² = 2·D_r(V)` EXACTLY** (`e₁² = 2e₂`, `e₂² = 2(e₁e₃−e₄)`,
`e₃² = 2(e₆−e₁e₅+e₂e₄)`) — S091's toll is an identity on sections, and
**full sections are half-deep at every record** (`v(e_r) ≥ h/2`); with the
pair's quarter-turn units (`v(1±i) = h/2`) this is WHY the family can be
phase. **THE FAMILY SYSTEM (instance-corrected + verified at h=16):**
landing classes conflate the lift bit with the quarter-shift
(`(σ,Λ) ∼ (σ+h/2, Λ+1)`), so with `Δ̃_k(c)` = signed k-subset counts of the
label word `δ`: darkness ⟺ **(EVEN)
`Δ̃₃(c) − Δ̃₃(c+h/2) ≡ ∓δ_{c−x′} mod 4` ∀c** (the quarter-difference of the
signed TRIPLE counts pinned pointwise to the word itself, read through the
pair's window) **∧ (ODD)
`[Δ̃₂(c)−Δ̃₂(c+h/2)] ± [Δ̃₂(c−h/4)−Δ̃₂(c+h/4)] ≡ 0 mod 4`** (the signed
PAIR counts locked at the eighth-turn shifts — the conductor-8 layer
entering from raw arithmetic, where L8 put the free bit). Pair-generator
square-structured: `Δ̃₂-gen = [d(X)² − ΣX^{2a}]/2`, `d` = the ±1 label
polynomial ⟹ (ODD) = ±1-polynomial square rigidity mod 8 (S119 line-law
territory); (EVEN) = self-referential rigidity (cubic of the word = the
word), aggregates provably vanish ⟹ pointwise kill needed; named
instrument: the conductor-8 (`ζ₈`) evaluation against the section
identities' forced depths. By-product: family phase ⟺ the fixed interval
law `N₃(c) + N₃(c+h/2)` odd. Correction owned in-round: the landing-class
conflation, caught by the phase cross-check at h=16 — the quarter-turn
structure it exposed IS the system's content. **THE DESCENT DICHOTOMY
`[P]`:** given Safe(κ−1), every dark member has a quarter-relation or an
odd toll `D₃(U)` (exchange rule) — free structural constraint inside the
induction. Asserts queued: the family system vs brute force (h=16
exhaustible), section identities, interval law. Named next: (EVEN) at the
`ζ₈`-window — a depth clash there kills the family at every conductor and
closes the first mixed stratum of (MK).

**THE KILL EQUATION (S145) `[P]` — (𝔖-split) delivered, wrap-free.** The
kill-digit source derived in the doubled frame, where the ring carries every
sign (hazard #1 eliminated by construction). **The digit lemma:**
`M ≡ M′ mod 4 ⟺ M ≡ M′ mod 2 ∧ C(M,2) ≡ C(M′,2) mod 2` — the second digit
of a count is the parity of its PAIRS. **THE KILL EQUATION: dark ⟺
`Z^h·ē₃(T) = 0` (phase) ∧ `Z^h·P(T) = 0` (kill)** in `𝔽₂[Y]/(Y^{2h}−1)`,
with `P = Σ_s C(M_s,2)Y^s` the pair-of-triples record — two ring equations,
zero wrap conventions. **The intersection trichotomy:** equal-sum triples
never share exactly two vertices ⟹ `P = P₁ + P₀` (shared-vertex + disjoint
pairs); one moment down the split is total (equal-sum pairs are
automatically disjoint — the matching observation) so the level-2 kill
record `P₂₂ = Σ C(r_w,2)Y^w` is complete: **the only unstructured object in
the kill digit of `j = 3` is `P₀`.** **The `P₁` closed form
(instance-verified, three-way cross-check at `2h = 8`):
`P₁ = m_T·P₂₂ + c(m_T) + N^{odd}`** — mass × level-2 kill + THE S142
COCYCLE + the odd-class-conditioned cocycle: the kill's structured half is
written in the mass theorem's own alphabet. **The moment ladder
`[P-frame]`:** the kill digit of record `j` = the pair record of equal-sum
`j`-subsets (the sum-rule/Pless direction made concrete; the R-lane's
M-census = its measurement arm); and `P₀` = exactly the `(3,3)`-structures
of the S136–S138 trinomial machinery — the mass-6 case tree was `P₀` on
minimal support. (MK) skeleton: both dark equations split by the parity of
`s`; the plan — measure `Z^hP₀` on the census (predictions recorded:
per-family decomposition; test `Z^hP₀ = 0` on phase members,
probe-before-prove), then the D-bracket extraction on the kill equation
(envelope `ε` predicted keyed by the mass arithmetic one digit up), with
the S124 coset⊕pair in-place kill as fallback. Asserts queued: kill
equation vs brute force `2h ≤ 32`; `P₁` closed form `2h ≤ 64`; the census
measurement; split independence.

**THE SAFETY CRITERION (S144) `[P]` — safety(3) ⟺ THE MIXED KILL.** The
full-proof skeleton assembled: define **(MK): no mixed-parity member is ever
dark** (at conductors `κ ≥ 4`). **THEOREM: safety(3) at every conductor ⟺
(MK) at every conductor** — induction on the conductor: a dark member is, by
(MK), mono-parity `S = t + 2S′`; the lift equivalence (S126, both directions)
makes `S′` dark one octave down; the base refuses darkness exhaustively `[T]`
(S118, h = 8 and 16). Domain of (MK), all banked: dark ⟹ phase ⟹
`m ≡ 2 mod 4` (the mass theorem, S142); on mass 6 (MK) is **already proved**
(every mass-6 member at `h ≥ 16` is a lift — S138 — hence mono-parity):
**open only for `m ≥ 10`, `m ≡ 2 mod 4`, mixed parity.** Architecture in one
line: mono-parity members descend for free; mixed members must die of the
kill; the base refuses — the octave induction with both owed arrows
discharged into one named forcing. **THE MATCHING LEMMA `[P]`**: running
S142 §2 on the member branch, the phase-level current envelope has
`ε(ω) = β + k ≡ 1` — a UNIT: phase-matched, nothing to veto (and mixed-parity
PHASE members exist — coset⊕pair `[M/T]`): **(MK) is irreducibly a
kill-digit statement** — the mass arithmetic flips the envelope exactly
between the branch that dies at phase (`m ≡ 1`) and the branch that carries
members (`m ≡ 2`). **THE COMPLETION IDENTITY `[P]`**: at conductor `2h` a
member is a pure cluster and its completion `T^* = T ⊕ \{0,h\}` is a PACKET
with block `T` (pair-freeness ⟺ `T` is a valid packet representative set);
the condensate formula gives **`ē₃(T^*) = Z^h·c(m_T)`** — the completed
member's record is the wall quantum times the S142 cocycle of its own mass
polynomial (count identity `M^*_s = 4(M_s + M_{s+h}) + V_s`, verticals =
the cocycle; `ē₂(T^*) = Y^h m²` checked); **completion brightness**: for
members (`m` even) it never vanishes (step lemma) — the first exact bridge
from the pair-free hypothesis into the cocycle calculus. Named next, in
order: **(𝔖-split)** — the half-turn + parity closed form of the source
`𝔖 = 𝔉 + W` (the four-term form's kill-digit analogue; machine-assist
candidate; S124/S125 hold its coset/packet shadows) — then the kill-digit
current equation (the S142 pattern one digit up, envelope keyed by
`β + k` predicted), with the surgery lemmas as the in-place fallback on the
structured mixed strata. Asserts queued: completion identity/brightness
`h ≤ 32`; matching-lemma envelope; (𝔖-split) measurement harness; (MK)
consistency probes.

**THE GENERALIZED FRAME (S143) `[P]` — the wave equation, the condensate
formula, the D-ladder.** The record ladder re-founded on the member's wave
function `Φ_S(t) = Π_{x∈S}(1 + ty^x)` (`[t^j]Φ = ē_j`): **the wave equation**
`t·Φ′ = Φ·Σ_{i odd} ℘^{-1}(t^i σ_i(m))` — the potential is the odd power
spectrum resummed through Artin–Schreier (the same `℘` as S112's operator
splitting); the odd records ARE the derivative, and every nonempty set has an
explicit bright odd record at `j = m` or `m−1` (complementation — the
j-uniform Lam–Leung). **THE CONDENSATE FORMULA (exact, all conductors,
verified against S139's four-term form): `Φ_P = ψ² + z^u·t·ψψ′`** — each
half-turn pair's linear term carries one wall quantum `z^u`, and `z^{2u} = 0`
truncates the expansion after ONE: **the two-digit system is the wall's Pauli
capacity; the fold reads the density `ρ = ψ²`, the carry reads the current
`J = ψψ′`** (S136's "the kill lives in the carries" = no dark state drives a
mismatched current through the wall; S142's carry equation = the `j = 3`
current equation). **Engines made j-uniform:** every odd dilation (antipode
and `σ₅` included) is a filtration-preserving automorphism — the tame group
conserves momentum, only the isogeny doubles it — so the step lemma
(phase-matching veto) holds for all `σ_r`; **the cocycle ladder**
`c_{2r+1}(f) = f²σ_{2r−1}(f) + σ_{2r+1}(f)` with uniform laws `ε(c) = 0`,
`v(c(f)) = v(f)` exactly, leaving `⟨3⟩` at rung 2 — the antipode twist enters
exactly at the born-twisted records. **THE D-LADDER THEOREM: with
`D_l := a[ē_l]_odd + b[ē_l]_even` (parity-part masses `a, b`), the relaxed
cluster condition at odd record `j` ⟺ `D_j ∈ 𝓔D₃ + 𝓔D₅ + ⋯ + 𝓔D_{j−2}`** —
one module membership per record; `D₁ = 0`, `D₃ = ⟨c₃⟩` (S142),
`D₅ = D₃(ē₂T₀+ē₂T₁) + ⟨c₅⟩` (derived, two hand instances ✓); mono-parity
kills every rung at once ⟹ **the mono-parity pass holds at every odd
record** — the lift route is the j-uniform escape. For `j = 3` the module is
EMPTY (`D₃ = 0` forced ⟹ S142's rigidity and the single-coefficient
certificate); at `j = 5` the veto survives but moves **one digit deeper**
(`v(D₃) = v(⟨c₅⟩)` exactly — the condition is a unit-quotient's odd part), at
`(j−3)/2` digits for record `j` — matching `γ ≤ j−1` and the born-twisted
price. Small-mass strip uniform (`m ≤ j+1` never phase; `m = j+2` = the
pair-phase dual). **THE GENERALIZED MASS CONJECTURE `[C]`: phase(j) sets have
`m ≡ 2 mod 4` for every odd `j`** — rung-0-consistent exactly (`m` even ⟺
all odd records pass rung 0 at once; BCS reading: full pairing + odd
Cooper-pair parity, a property of the cavity, not the record); `j = 3` proved
(S142). Asserts queued: condensate formula, D-identities, ladder⟺solvability,
the `j = 5` quotient-veto probe (probe-before-prove), the `j = 5` current
equation. Named next: the `j = 5` odd branch; the triangular D-recursion
(suspect `D_{2r+1} = Σ ē_{2s}(W̄)·D_{2r+1−2s} + ⟨c_{2r+1}⟩`).

**THE CLUSTER DESCENT, EXECUTED (S142) `[P]` — MASS QUANTIZATION IS A
THEOREM.** The S140 program closes in one round, with no per-level walls.
With the 3-cocycle `c(f) := f³ + σ₃(f)`, the four-term equation reads
**(★) `z^u[c(g) + g·ē₂(W)] + y^u g² m_W + ē₃(W) = 0`** (the packet bracket IS
the cocycle; sort identity `ē₃(U) = m·ē₂(U) + c(m)` for sets). Three steps:
**(1) THE MONO-PARITY THEOREM** — the cluster condition reduces, via the
parity split and two applications of the sort identity (every `ē₂`-term
cancels), to **the cocycle proportionality `a·c(b) = b·c(a)`** on the two
parity-part mass polynomials; for the even-mass part `b ≠ 0`,
`v(c(b)) = v(b)` exactly (cube triples depth, sampler preserves it) while
`b·c(a)` is zero or strictly deeper (`ε(c(a)) = 0`) — **a cluster passes iff
it is mono-parity** (converse of S140's lemma; pass direction holds for all
odd sizes). **(2) THE CARRY EQUATION** — the parity-`p` component of (★)
(`p` = opposite the cluster) is pure `z^u`-bracket, invisible to the fold
(carry data, where S136's no-go said the kill lives); dividing by `z^u`:
`σ₃(ḡ_p) = ḡ_p·\mathrm{Frob}(ḡ + Y^t ē₂(V))` at conductor `u` — the S135
step-lemma shape with `ε(ω) = β + k ≡ 0` (**the `m ≡ 1 \bmod 4` arithmetic
itself**; at `m ≡ 3`, `ω` is a unit — branch-selective) ⟹ `ḡ_p = 0`: **the
paired block is mono-parity with the cluster's parity.** **(3) THE DESCENT**
— the whole member is `S = t + 2S′`, a lift; the lift equivalence (S126)
descends it with mass intact; base `h = 8` exhaustive `[T]` (S118). S139's
`k = 0` kill and case ledger subsumed. **⟹ THE ODD-BRANCH THEOREM: no phase
set has mass `≡ 1 \bmod 4` ⟹ THE MASS THEOREM: every phase set has mass
`≡ 2 \bmod 4`, minimal mass 6, at every conductor** (with rung 0, the
even-branch theorem, and the scope pin). Scope: SETS exactly (`\{0^5\}` is an
odd-mass phase multiset — distinctness is load-bearing); `m ≡ 0` multisets =
doubled (S135) stands. Corollaries now unconditional: the transparency
stratum is EMPTY of phase sets (`[M]` → `[P]`); the half-depth corollary
`v(m_S) ≤ h/2` outright; the odd-branch instruments (S136–S137, S139) retire
to consistency checks. Asserts queued: mono-parity exhaustive `c ≤ 16`; the
carry-equation kill on random `m ≡ 1` configs; end-to-end emptiness
`h = 16, 32`; the (★)/(I) identities — bundled with S138's tree. The
remaining mass-side frontier: **higher-mass connectivity on the one live
branch `m ≡ 2 \bmod 4`.**

**The cluster equation (S140) `[P + program]`** — the odd branch unifies:
folding the four-term equation to conductor `u` kills both `z^u`-terms
(`(1+Y)^u = 0`), so **every `m ≡ 1` member satisfies
`ē₃(W̄) = Frob(ḡ)·m_{W̄}` at conductor `u`** — one equation for all `k`;
eliminating the packet block (Frob surjects onto the even span): **THE
CLUSTER CONDITION — `m_{W̄}^{-1}·ē₃(W̄)` is even-supported** (equivalently:
odd-part of `σ₃(w̄)/w̄` = odd-part of `ē₂(W̄)` — a third gate-in-miniature);
`β ≡ k` automatic. The inverse-parity lemma (`w̄^{-1} = Πw̄(Y^{2^j})`) shows
**mono-parity clusters pass automatically — the passing clusters are
lift-shaped**, so the odd endgame is **THE CLUSTER DESCENT**: the cluster
must be a lift at every level (the lift machinery takes over) while the
unfolded depth clashes (the `k=0` template, S139) wall each level; terminal
at the base. The S139 case ledger is subsumed.

**The packet⊔point kill (S139) `[P — four lines]`** — the odd branch's
principal stratum: for `S = (B ⊕ \{0,u\}) ⊔ \{x^*\}` (`β` even ≥ 2), the
functional equation reads `z^u[g₂g + g₃] = y^{x^*+u}g₂`, whose depths force
`w₀ = v(m_B) = u` — impossible for a nonzero polynomial of degree `< u`:
**no packet ⊔ point is ever phase.** General odd members decompose as
`P ⊔ W` (paired part + odd cluster, `|W| = 2k+1`, `β + k` even) with the
four-term closed form `ē₃(S) = A₁ + A₂ + A₃ + A₄` and a two-parameter case
ledger: `k = 0` DEAD; `k` even = a bounded depth-cascade; `k` odd forces `β`
odd (**the paired part is a member-like packet**) with `[z⁰]` passing —
one digit deeper owed. Both observed maximizer families (coset⊔point S137,
packet⊔point S139) now proved non-phase. Scope pinned: `m ≤ 2` vacuous.

**THE MINIMAL-MASS SAFETY THEOREM (S138) `[P]`** — connectivity case 1 CLOSED:
**the filter theorem** (two lines: parity descent + the first-moment relation
give `t ≡ Σ\text{exp} \bmod 4` for every all-even trinomial solution — the
σ-filter never passes: the `(3,3)` split is empty at every conductor); **the
`(4,2)` case tree** (five branches, five parity clashes: case B dies because
`c/2` must be both even (∈ S₀) and odd (= o₁); `|P₀| = 0` dies by mass-4
pair-rigidity; both `|P₀| = 4` matchings and the `d = ±h/4` branch die by
`2x ≡ 2 \bmod 4` with `x` even; the `|P₀| = 2` degenerates die for `κ ≥ 4`
and at `κ = 3` their solutions are **exactly the h=8 base family — the base
exception derived**). **⟹ THE MASS-6 LIFT LAW holds at every conductor
`h ≥ 16`, and with the lift equivalence (S126): every mass-6 phase member at
every conductor is a lift-tower over the enumerated base — THE MINIMAL-MASS
STRATUM OF SAFETY(3) IS PROVED, UNCONDITIONALLY, AT ALL CONDUCTORS** — the
campaign's first completed infinite stratum, by law and equivalence rather
than census. (Case-tree asserts queued for the next machine pass.)

**The machine pass and the bright/dark dictionary (S137)** — the `(3,3)`
finisher: trinomial solutions exist (27/63/135/249 at h = 8..64) but **the
σ-consistency filter (`t ≡ a+b+c+d+2 mod 4`, from membership's determined
target) empties them all: 0 realizable at four conductors** — the mechanism
identified, uniform closure = one parity computation. The carry towers: the
deep `m ≡ 1` states are **coset ⊔ point**, with the proved closed form
`ē₃(A ⊔ {x}) = m_{3A} + y^x m_{2c+2H}` and depth `v = h − 2^{t+1} < h`
(verified 42/42; predicts the measured maxima 16, 24 exactly) — **pure coset ⊔
point is never phase `[P]`**; the point-defect collision = the bounded
accounting of its decorations. **The entanglement dictionary** (user +
arXiv:2112.05512, Villas-Boas et al., cite with Morris–Shore): antipodes =
the two modes/spin; the fold's symmetric/antisymmetric combinations = the
bright/dark collective operators (their `E^{(+)}|Ψ⟩ = 0` dark states = our
superselected charge qubits); **the carries = the correlations between
octaves — the tower's entanglement**: per-scale analysis is provably blind
(S136), and the collision is entanglement accounting.

**The carry ledger and the trinomial (S136)** — the odd branch (`m ≡ 1`): the
per-level relaxation is **SAT at every conductor** (weight-1 chains) — a
proved no-go for the naive route: **the point-defect collision lives exactly
in the cross-level carries** (`ν̄_r = ν_r + ν_{r+d} + ε_rε_{r+d}` — second
digits of the fold carry at the paired positions), with the slaved-decoration
law (`c=8`: pairs slaved to the chain point, `r ≡ x+2 \bmod 4`) as the seed;
closure = the linked carry towers (bounded, machine pass queued). The `(3,3)`
finisher cut down by three lemmas `[P]`: **ι-equivalence** (one trinomial
equation suffices), **the wrap lemma** (every solution has a cross term
exactly `h`; the rest is a ≤105-system matching enumeration, branches dying
by odd-coefficient invertibility in 2-power rings), and **parity descent**
(parity-constrained solutions at `h` descend to general ones at `h/2` — the
finisher reduces to a bounded small-conductor census). Both fronts now end in
finite mechanical closures.

**The step symmetry, PROVED (S135) `[P — six lines, all octaves]`** — the rung
system collapses to one ring equation (`R_a(r) = ε_{a−2r}` ⟹
`ε(y)ν(y²) = ē₃(E)`); the packet descent divides by `(1+y^d)` and substitutes
`ω = ν̃ + m₀`, giving **`m₀·ω(y²) = σ₃(m₀)` with `ω` of even mass** — and the
clash (the sampler preserves depth, Frobenius doubles it ⟹ `ω̃` must be a
unit ⟹ odd mass) kills every `ε ≠ 0`, uniformly in the conductor
(machine-matched 15/255/65,535). **⟹ THE EVEN-BRANCH MASS THEOREM `[P]`: no
nonempty phase SET has mass `≡ 0 mod 4`; a phase MULTISET of such mass is
exactly a doubled multiset** (induction: base 4 `[P]` + the lemma; multiset
scoping clean). Mass quantization = `m ≡ 3` dead (rung 0) + `m ≡ 0` dead
(this round) + the **point-defect collision** (`m ≡ 1`, last piece) + the
member branch `m ≡ 2`. The lemma's engine is the gate in miniature: a sampler
coboundary that no even-mass Frobenius image can match.

**The octave step (S134) `[T ×3 octaves + P]`** — the ladder mechanized: rungs
`0..2^j−1` ⟺ fold-multiset phase at conductor `2^j`, affine in the second
digits `ν` given the parities `ε` (each rung block = one finite linear-algebra
question with certificates). **The `m ≡ 0 mod 4` octave step verified at three
octaves: periodic `ε ≠ 0` is UNSAT 15/15 (c=8), 255/255 (c=16),
65,535/65,535 (c=32) — rungs 4–31 wholesale**; set-level h=16 exhaustive
confirms rungs ≤ 7 (2175 + 127 sets, zero violations). Base analyses are
proofs: `M≡1` at c=4 gives **exactly one odd mod-4 class `[P]`**; the parity
trap: pairing is parity-incompatible with odd mass. The odd branch's structure
forced: one persistent odd chain + half-turn-paired decorations — a
**packet ⊔ point**, with the endgame the **POINT-DEFECT COLLISION**
(`Q_a + Q_{a−u} ≡ [a − x^* ∈ 2B+u]`). Mass quantization now: `m ≡ 3` dead;
`m ≡ 0` closed modulo **THE STEP SYMMETRY** (uniform octave step — the
`c/2`-shift self-similar reduction, named next) + the packet collision via
S125; `m ≡ 1` = the point-defect collision; `m ≡ 2` = the member branch, open
by design. The multiset formulation is itself progress on multiset scope.

**The Olson ladder (S133) `[P rungs 0–3 + program]`** — mass quantization
attacked by the imported method: the phase identity `ē₁ē₂ + ē₁³ + σ₃ē₁ = 0`
extracted digit-by-digit. **The minimal phase mass is 6 `[P]`** (`m = 4`: four
distinct triple sums `σ − x_i`, one line; `m = 5`: complementation duality
`N₃(a) = r₂(σ−a)` reduces to S131's pair-rigidity; `m ≡ 3 mod 4`: rung 0).
Rungs derived: `[z⁰]` kills `m ≡ 3`; `[z¹]`: `m ≡ 0 mod 4 ⟹ Σx` even; `[z²]`:
`n₁+n₂` even (`m ≡ 0`) / `bit₁(\#odds) = 0` (`m ≡ 1`); **`[z³]`-theorem:
`m ≡ 0 mod 4` phase members have all four mod-4 class counts even.** The even
branch has *no principal term at any rung* (every multiplier carries `m`) —
its ladder is pure carry-channel: why folds were blind. **THE PACKET COLLISION
[named]**: the ladder pattern (mod-`2^j` counts even ∀j) forces `S = S + h/2`
— a packet with even block — and S125's `[T]` packet law re-runs the ladder
one conductor down: descent, distinctness collision. Owed: rungs ≥ 4 (the
pattern; assert-ready) + the `m ≡ 1` branch's collision.

**The import (S132, from `notes/LITREVIEW_physics_20260831.md`)** — five tools
now cited, not claimed (jump law = Lucas/Nottingham; chain ideals & depth =
Jennings–Loewy filtration + norm elements; Fredholm = permutation-module
coinvariants / Morris–Shore; the line condition = mod-2 Prouhet–Tarry–Escott
with Massey–Costello–Justesen weight-retention; `χ_{−2}`-quotient = **genus
theory at 2**, Washington). **THE SHARP DEPTH–WEIGHT LAW adopted (CMSvS 1991 /
van Lint 1991): `v_z(m_A) ≤ h − h/2^{v₂(|A|)}`, equality iff a union of cosets
of the order-`2^{v₂(|A|)}` subgroup** (divisibility step `[D] ≤ 32` —
cite-or-prove before using the equality case). **THE HALF-DEPTH COROLLARY
(new): with mass quantization, every phase member has `v_z(m_S) ≤ h/2`** —
packets attain it: the S125 mass law is the equality case. Dispersion demoted
to analogy; TIV-as-topological-charge labeled a dictionary (load-bearing shape
= the mod-2 index). **Method promotions: Olson 1969 = the named route for mass
quantization** (rung 0 re-derived: `m(bit_1 + bit_0 + 1) ≡ 0` kills
`|S| ≡ 3 mod 4`); **P5 = the surgery restructuring directive** (one global
index `ι(S) ∈ ℤ/4`, one locality proof, one base evaluation); P2 (commutant)
queued with stated risk. **Confirmed novel, no prior art: the block
decomposition, the lift equivalence, the packet transport, the index-flow
law — the program's core is the surgery calculus.**

**Small-mass pair-rigidity (S131) `[P — proofs complete]`** — the one-page
proof arrived in five lines: equal-label pairs are vertex-disjoint ⟹ label
classes are matchings ⟹ **no set of mass 3, 4, or 5 is pair-phase at any
conductor** (mass 4: three distinct labels forced into the two solutions of
`2s = σ`; mass 5: the class↔point bijection gives `2s_i ≡ σ − x_i` ⟹
mono-parity ⟹ infinite descent). Consequences: **the (5,1)/(1,5) splits of
the mass-6 lift law are CLOSED for every conductor** (branch tree deleted, not
audited); the (4,2) split reduces to a mirror family with `d ∈ {h/2, ±h/4}` —
whose sole realization is the h=8 base (the base exception *explained*); the
(3,3) split reduces to the trinomial equation `T₁·T₂ = y^s` in the local ring
(bounded case analysis). No unbounded mathematics remains in connectivity
case 1: two bounded finishers, both machine-empty ≤ 64.

**The leaf audit (S130) `[T ≤ 64]`** — connectivity case 1, audited: the
decoupled criteria validated against brute force (3136/3136); **no pair-phase
5-set exists** (gauge-exhaustive h ≤ 64 — the (5,1) case collapses to a cleaner
standalone law, *odd-mass pair-rigidity*, before double rigidity is consulted);
the 15 generic-branch matchings are **empty at five conductors** (h ≤ 256,
parametric); the (4,2)/(3,3) audits are empty at h = 32, 64. **⟹ the mass-6
lift law is exhaustive through h = 64, and with the lift equivalence:
minimal-mass safety(3) holds through h = 64 by lift-towers over the enumerated
base — by law + equivalence, not census.** Uniform-in-h remainder: the fifteen
leaf systems (2-variable, pattern already empty ×5) + odd-mass pair-rigidity's
one-page proof + the (4,2)/(3,3) uniform arguments.

**The four-address lemma (S129) `[P]`** — connectivity case 1 opened: parity
classes decouple under the phase pairing (addresses `a, a+h` share parity), so
mixed mass-6 splits force **double rigidity** (`(5,1)`: one 5-set must be pair-
*and* triple-phase simultaneously); the four uniquely-represented extreme sums
must partner at exact distance `h`, and **Case A dies uniformly in one line**
(the seconds' difference is the class diameter `x_r − x_1 < h`) while Case B
forces a two-parameter rigid family whose cascade adds one linear relation or
one declared degeneracy per step: **the mass-6 lift law = a finite,
`h`-uniform branch tree of linear systems** (leaf audit = the last step;
exhaustive truth at h = 16/32 says all leaves die). With the lift equivalence,
leaves-dead ⟹ **minimal-mass safety at every conductor**. The base anomaly
explained: at h=8 the diameter bound has no room — why the base is enumerated.

**The ledgers discharged (S127, ~45k asserts)**: the packet surgery `[T]` (type
split + carry descent, 13,680 checks each, zero failures); the parity-coset
counts/flows/channels `[T]` with **one correction owned** — the anomaly-inflow
bit was inverted: **loading ⟺ `|B| ≡ 3 or 6 (mod 8)`**; the lift transport
`[T]` with one gauge scope (exact carry transport at the representatives
`t ∈ \{0,1\}`; the equivalence gauge-invariant, verified at all `t`). **The h=64
probe: the three-family taxonomy, the lift law, and mass quantization all hold
at the third conductor** (240 coset+pair, 32+96 packet members via the verified
`Q`-criterion; local search finds nothing outside the families). Remaining:
connectivity (first case = the mass-6 lift law), the sum rule, the quotient
bookkeeping, the tower collision, multiset scope.

**The lift surgery, CLOSED (S126) `[P — zero ledgers]`** — move 3, the first
surgery proven end-to-end: for `S = t + 2S'` the counts transport verbatim
(`T_{3t+2s}(S) = T'_s(S')`), the carries transport exactly on the phase stratum
(the odd-`t` boundary bit is a triple count phase forces even), and the image
factors on the nose (`Ψ̄_S(M_S) = y^{3t}·\mathrm{Frob}(Ψ̄'(M_{S'}))`) —
**THE LIFT EQUIVALENCE: a lifted phase member is dark iff its base member is
dark.** The sublattice branch of the block taxonomy reduces entirely to
`\mathrm{Safe}(κ−1)`; the measured self-similarity of the member landscape
(S120's lift law) is this equivalence read backwards; and **deriving the lift
law ("every mass-6 member is a lift") is now a complete safety proof for the
minimal-mass stratum** — the connectivity program's named first case. Program
state: lift CLOSED; parity-coset and packet closed modulo four finite
assert-ready ledgers; remaining = ledgers, sum rule, connectivity (h=64 probe
first), multiset scope.

**Simplified at S116 — the massless form; corrected at S117 and S118.** Newton is purged
(the one identity used is coincidence-sorting + Frobenius, pure boolean), and the
source is not a separate object: **`𝔉 = E₃/2` — the half of the phase class
itself** (`P₃ − E₁E₂ − E₁³ = −9E₃ − 4Q`; wrap-sign audit queued). The dark
equation reads *"the spin must halve the phase class"*. ~~The window law as a
safety criterion; owed = two~~ **RETRACTED (S117)** — the window law survives only
as a pivot statement. **The honest owed list: (α) the certificate-existence core
(the conspiracy problem, with the S111–S114 structure theorems as new
unconditional constraints on conspirators); (β) the descent reduction on
`bit₁ = 1`; plus the standing (ii) verification (queue S083–S117, with the S117
retraction flags and the wrap-sign audit) and (iii) member scope.** Method notes
banked (S117): criteria must be gauge-invariant (class objects, never raw
coordinates); "leading" never implies "membership" — crossing that line requires
the full certificate. `[P/owned/X, S116–S117]`

## 3. THE LAST MECHANISM — TIV

> ### Every route of the corpus — the exit statement, the operator collapse, the dark equation, the packet recursion, the generic gap-vector route — funnels to **one gate**: a dark configuration must obtain from the `⟨3⟩`-tower the one datum the tower structurally lacks — the global antipode bit, `χ_{−2}`. By L5 it cannot assemble it; by L6 the detectors carry it; by L8–L12 the question is decided at conductor 8, where the base has already refused. **TIV-freeness — the free bit is genuinely free, and therefore must shine — is the last mechanism, and it is pinned to a finite, born-at-8, tower-transparent character.**

**Honest conditions (all named, none mathematical-mechanism):** (i) ~~the
Ext-bookkeeping of L11's χ-component~~ **discharged S109**; (i′) ~~the dictionary
(pairing lemma)~~ **written S110** — the dark operator is the perturbed sampler
coboundary `Ψ̄ = (σ₃−1) + [(Ē₂+1) + Ē₁·\mathrm{Frob}]`; its unperturbed cokernel is
the TIV ladder `𝔽₂[C₂]^{⊕(κ−2)} ⊕ 𝔽₂^{⊕3}` (one `χ_{−2}`-class per deep shell, the
base = the trivial blocks, dim `2κ−1` — cross-lane match); certificates =
regular-block coordinates (visibility + blindness derived); the flip = a transposition
(L6 derived); the one residue — the Bockstein square (certificate evaluation = cup
against `β(χ_{−2})`) — is finite-rank, assert-ready, folded into (ii); (ii) the
verification pass of the queued S083–S117 symbolic identities (S111–S117 add the local
frame: kernel-monomial exactness, the charge closed form `C_j`, the unit table, the
dual-address ledger, the pair-depth/transparency/confinement laws, the depth–weight
bound + extremal classification + two-coset interference, the near-extremal scan, the
`bit₁ = 1` second-order law, the `v(𝔉)`/shell ledger — one claim, the jump law, is
*already* `[T]` via S079's 6,016 asserts); (iii) the member-scope quantifier pinned to
`THE_PROTOCOL`'s
statement. Until these: **safety(3) is not proved.**

## 4. THE TIV-CERTIFICATE FOR THE PRIME (O3)

At the deployed split prime (`p ≡ 1 \bmod 2h`; Goldilocks `p = 2^{64}−2^{32}+1 ≡ 1
\bmod 8`), the ramified drama becomes split arithmetic: `χ_{−2}(p) = +1`, the field of
the free bit splits at `p`, and **the per-prime certificate (Theorem B / TIV at the
named prime) is the split-place reading of the same character** — the finite per-slot
divisibility computation of `THE_PROTOCOL §9.4`, unchanged as a computation, now
understood as: *checking that the free bit's arithmetic at the split place matches its
ramified obligation.* One character, two faces: ramified gauge (safety), split
certificate (O3). `[P-frame identification; the certificate remains the finite
computation]`

## 5. THE GENERALIZATION

The same chain, verbatim, for every record `j`: degree-`j` ANF ladders, `γ ≤ j−1`
carry states, the same character, the same conductor, the same base — one parameter,
one proof shape (`[S082, S086, S100–S101]`: the twisted family and its cone make the
induction uniform).

---

**Provenance**: the round notes `PRIZE_PROOF_S083…S107` and `SAFETY.md §7`; the
assembly `S103`; synthesis chain through `SYNTHESIS_THE_DARK_STATE`. **Safety(3) is
not proved; the prize is not proved. The chain is twelve mechanisms and one gate; the
gate is one character; the character was born small enough to be counted — and the
counting is already done. What remains is verification and scope (the bookkeeping was
paid at S109; the dictionary was written at S110, and its last square rides the
verification queue).**
