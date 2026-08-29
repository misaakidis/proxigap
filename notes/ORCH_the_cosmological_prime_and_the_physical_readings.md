# The cosmological prime, and the ten physical readings — what the program explains, at what scale, and at what price

Orchestrator note (2026-08-29, R674, user: *"explore the unified theory of everything program …
identify [the cosmological prime] and confirm it in 10 ways"*, clarified to *"10 ways in which our
program explains physical observations, at different scales, physics fields,
cosmological/subatomic, cosmological constants"*). Two halves, deliberately separated because they
have different epistemic grades. **Half 1 is arithmetic and closed.** **Half 2 is a survey of the
physics layer with the corpus's own pricing rule applied to every row, and most rows are worth less
than they look.** Script: `experiments/r674_cosmological_prime_identification.py` (41/41 checks).
Not banked.

---

## HALF 1 — THE IDENTIFICATION (closed)

> ## `p* = F(408) = 3·2^408 + 1`
> 410 bits, 124 decimal digits, `19831679063707457968…73636075070074912769`,
> `sha256(decimal) = 0cf56ff7f3b32c999982b5565a76c75e6e1528eae94d0c9b41208ecb6173f292`

where `F(v)` = the least prime `p` with `v₂(p−1) = v` exactly (R131's selection function; R53's
certified instance). Verified ten ways, no two sharing a failure mode:

| # | route | result |
|---|---|---|
| 1 | Proth's theorem, `k=3` odd, `k < 2^408` | least witness `a = 11`; **prime, proved** (not a probable-prime test) |
| 2 | Pocklington–Lucas on the fully factored `N−1 = 2^408·3` | independent theorem; `a = 11` is a **primitive root** |
| 3 | BPSW: strong MR (20 prime + 20 random bases) + strong Lucas, independently coded; hand-rolled modexp | passes; rules out a `pow()`/bigint bug |
| 4 | minimality of the multiplier | `c=1` dies **algebraically**: `408 = 8·51`, `51` odd ⇒ `257 \| 2^408+1`. `c=2` dies by `3`. So `p*` is least under **both** the depth-exact and the cumulative convention — the multiplier `3` is derived, not chosen |
| 5 | depth-exactness | `v₂(p*−1) = 408` **exactly** (odd part 3); `p* ≢ 1 mod 2^409`; `ω = g³` has order exactly `2^408` — a level-408 stabilizer |
| 6 | selection-function consistency | `F(1..20)` reproduces `F(8)=257`, `F(16)=65537`, `F(20)=7340033` — the last quoted at R95 **before** `F` was named. `F` is a name for the selection already being made, not a retrofit. (`F` is non-monotone: `F(3)=41 > F(4)=17`.) |
| 7 | band stability (the canonical overshoot) | the least prime `≡ 1 mod 2^v` **is `p*`** for every `v ∈ [402, 408]` — a fixed point across a 7-wide band, not a knife-edge pick |
| 8 | field content | `i, √2, √5, φ` **constructed explicitly** in `𝔽_{p*}` (Tonelli–Shanks); `φ² − φ − 1 ≡ 0` verified ⇒ all five Platonic solids embed. `√5` is not in the 2-tower — it had to be bought, and `p* ≡ 4 mod 5` buys it |
| 9 | off-tuning discriminator | bit length `410 = 2·205`, `205` odd ⇒ `log₂p*` is not a 2-power ⇒ **no 2-power-`n` knife-edge exists over `p*`**. Contrast the prize instance, where `q·log₂p = 4096·256 = 2^20 = n` exactly. The prize is **tuned**; the universe is **minimal** |
| 10 | operational | least generator `g = 11` (coinciding with the Proth witness); forward+inverse NTT at `n = 2^16` over 410-bit ints **bit-exact**; the plain fold runs 17 frames to one cell, with headroom to depth 408 |

Support: `(1+√2)^8 = 577 + 408√2`, norm `577² − 2·408² = 1`, `gcd = 1`, `577` prime at level 6 —
the corpus's two primes are the two Galois components of **one** norm-1 unit of `ℚ(√2)`: `577`
shallow/even, `F(408)` deep/odd.

**What Half 1 does NOT establish, and the fence is R131's own:** sayable is *"`F` is well defined;
`F(408)` equals the certified prime exactly; the multiplier is derived; the instance's free data is
one parameter."* **Not sayable** is anything deriving `v = 408`, anything relating `F(v)` to an
observable, anything reviving the Λ-excess numerology (R53 killed it on instability — the excess is
`log₂3 + (408 − v)`, a linear function of a freely chosen input), and anything treating *"our
universe is the `F`-instance at some `v`"* as established. **That last is A0, and R66 found it has
zero elementary evidence.** `v = 408` is the one free input and nothing in the corpus derives it.

---

## HALF 2 — THE TEN PHYSICAL READINGS

**Read the price column first.** The corpus's pricing rule (R167d) is that a "fit" whose number was
inherited from the observation it claims to explain is worth **zero bits**, and the corpus applies
it to itself ruthlessly — R274 priced the three-way agreement on `d = 3` at zero for exactly this
reason, and R230's dark-sector triage concluded *"nothing is FIT in the numeric sense."* Every row
below is graded on that rule. The honest summary is at the bottom, and it is not the summary the
question invites.

Two grades run through the table:

* **TYPE / TOKEN.** Every mechanism is exact for *a* code crystal (the type). That our universe is
  one — and specifically the `p*` one — is the standing token bridge, open. **No row below is a
  measurement of `p*`.**
* **PRICE.** `MECHANISM` = a phenomenon gets a cause with no free parameter. `SHAPE` = the model
  predicts the functional form, not the number. `STRUCTURE` = the model reproduces the *shape of the
  paradox*, explicitly not its value. `ZERO` = consistent with data but earns nothing (R208: a
  negative prediction has no informative confirmation). `KINSHIP` = same mathematics, disjoint
  instance.

| # | scale / field | observation | mechanism | price |
|---|---|---|---|---|
| 1 | cosmology | **expansion accelerates** | unfold doubles the domain each step, `a(k) = 2^k`; exponential growth is de Sitter with `H = ln 2` per fold-time. Acceleration is forced by tower self-similarity — multiplicative growth is the only growth the tower has (R153, R142d) | **SHAPE** — form yes; `H₀` in km/s/Mpc is mapping-blocked (R205a), no number |
| 2 | cosmological constants | **vacuum energy ≈ 0 yet space carries an energy-like term** | zero-locus vacuum theorem (`E = 0` exactly, `F = E − TS = 0`) coexisting with a state-independent capacity term. There is nothing to fine-tune because there is no additive energy budget competing with the doubling (I9, R120) | **STRUCTURE** — the shape of the CC paradox, with the value **refused**. R53 priced the value claims at zero and the `10^120` problem is refused at the constants law |
| 3 | cosmology | **the horizon, flatness and monopole problems** — i.e. inflation's three motivations | each absent-with-reason: the layer is a **global now** (absolute simultaneity, R231) so uniformity needs no causal contact; the model has no nontrivial homotopy so no defect relics. The model does not refute inflation — it removes its motivation (R255) | **MECHANISM** on horizon and relics; **ZERO** on flatness — R162's verdict is verbatim *"the flatness reading is a fit or a tautology"*, and no entry may rest on it |
| 4 | thermodynamics / cosmology | **the arrow of time**, and Loschmidt's paradox | kinematics reversible (Weyl), dynamics irreversible by construction (half-dimensional kernel per fold step). There is no second, reversible dynamics to conflict with; the arrow **is** the tower direction (I2). The endpoint unifies two supposedly opposite fates: **the crunch and the heat death are the same state** — fully erased (R157) | **MECHANISM** — and it is theorem-backed in char 0 |
| 5 | cosmology | **the CMB, and what the "beginning" is** | the bang is at the *other end* of the tower: the fold points down (erasure, toward the singularity), so genesis is the first **unfold** — type ascent from a number to a configuration, adding `B` bits of free surface data per step (R152). The `p*` field's own diffraction/Haar films are measured in `notes/stark_cmb_pstar.md` | **SHAPE** — a residual-temperature *number* is not derivable; the films are instrumentation, descriptive only |
| 6 | statistical / condensed matter | **why renormalization works** | the fold is an **exact** block-spin RG step (Maschke ⇒ lossless); a boundary mode of label `r` dies at height exactly `v₂(r)`. UV divergences are the artifact of completing the tower, not a feature of it (I4, FoldNetwork.lean). Lab form: H3, exact **integer** death heights under engineered decimation | **MECHANISM** — exact, machine-checked, and it carries a falsifiable lab prediction |
| 7 | condensed matter / quantum simulation | **discrete time crystals: which subharmonics are stabilizable** | subharmonic order and invisibility-to-angular-probes are both `v₂` — the dyadic divisor ladder. **This is the program's one real contact with data, and it went through a refutation.** H1 as written was *falsified* by published data (Pizzi–Knolle–Nunnenkamp, Nat. Commun. 12, 2341 — robust period-3,5,7 and fractional subharmonics inside H1's own class via an emergent `ℤ_n`); repaired to H1′ (SSB of a finite cyclic 2-power group, MBL/prethermal, short-range only); **H1′ then CONFIRMED at `k = 2` by measurement** — re-analysis of arXiv:2309.11560, `N = 4…12`, strongest non-dyadic peak falling 100% → **0.56%** at `N = 12`, `ν = 1/4` at exactly 0.25000, and every one of 16 preregistered forbidden frequencies absent (max `z = 2.2 < 3σ`) | **MECHANISM**, and the only row with a fired-and-repaired-and-then-confirmed history. Exposure is entirely at `k = 3`: the 8T rung, unobserved on any platform, and the ratio `A(3/8)/A(1/8) = √2 − 1 = 0.414214` |
| 8 | crystallography / solid state | **why quasicrystals need the continuum**, and the forbidden 8-fold symmetry | over finite fields pure-point diffraction ⟺ periodicity — quasicrystals are **impossible** there (R33, theorem). 8-fold is crystallographically forbidden and is the signature of Ammann–Beenker, which is the archimedean shadow of `ℤ[ζ₈]`. So aperiodic order is exactly what lives *only* in the completion | **MECHANISM** on the absence; it is also a **live external falsifier** — any claimed finite-field aperiodic order refutes it |
| 9 | subatomic / QCD-adjacent | **confinement, exclusion, and the mass hierarchy** | a band condition produces gapped, **neutral-cluster-only** sectors with *no force carriers*: "no free quarks" is the statement that the crystal sector's move set contains no single-point moves — confinement as arithmetic of the allowed moves, not a force added on top (I5, R40). Pauli exclusion is not imposed: configurations *are* sets. The mass spectrum is the gcd spectrum, `m_r ∝ 2^{v₂(r)}` — the hierarchy is 2-adic **before any dynamics**. Higgs = the amplitude mode of the condensate order parameter; the vev is the crystal | **MECHANISM** on confinement and exclusion; **SHAPE** on the hierarchy — no coupling constant, no mass ratio, and R40's coupling-ratio numerology was pre-registered to die and died |
| 10 | high energy / string theory | **the mod-8 arithmetic that critical dimensions obey** (`D − 2 ∈ {8, 24}`) | `ζ₈` = signature mod 8 is Milgram's theorem, and the crystal owns it natively: `(ℤ/2^k)*` has torsion skeleton `ℤ/2 × ℤ/2` from modulus 8 up, and 2-adic square classes **are** `(ℤ/8)*`. Lab form: H4, the even/odd qudit anomaly split at `d = 2^k` vs odd `d` | **KINSHIP, NOT POSSESSION** — and this is R65's own verdict, stated against the program's interest: the crystal is **structurally excluded** from the anomaly-cancelling class, because `σ ≡ 0` needs rank `≡ 0 mod 8` and our domain has rank 1. Same theorem, disjoint residue |

### Two rows that would have been on this list and are not

* **The fine-structure constant.** `α^{−1} = 137.035999206 = 147141283741/2^30` sits inside the
  error bars, and the corpus's own verdict is that **`α` is not fundamental** — it conforms to the
  form restriction (B1) by being a running, dressed Layer-1 quantity. The numeral is not evidence.
* **Dark matter / dark energy.** `w = −1` exactly with zero drift is registered as falsifiable
  (R164) and is consistent with data centred on `w ≈ −1` — priced **ZERO**, because "consistent with
  everyone's null" scores nothing. Dark matter is **half-seated**: the invisible half is banked
  (weight with zero band syndrome = mass without light) and *the gravitating half is precisely the
  absent one* — R147 withdrew the gravity noun.

### What the program explicitly does NOT explain

No coupling-constant values (R40/R54). No Born rule yet — counting measure at `T = 1/log p` is not a
derivation, and it is named as this program's own gap. No fermion content: the substrate has none
(R50); fermions are the dressing's problem. No flatness (R54: zero bits). No dark matter or dark
energy as substances (R51: artifacts). No complexity floor. And no gravity beyond the dictionary's
exact items.

---

## The one sentence this half has earned

The program's physics layer is a **constraint layer, not a theory of the contents** — it is to QFT
and GR what thermodynamics is to engines: Carnot did not design engines, he bounded them. It fixes
*structure* — kinematics, anomaly arithmetic, conservation and the exact Landauer cost, the arrow,
the vacuum sector, holographic bookkeeping — and it fixes **no values whatsoever**. Nine of the ten
rows above are type-level mechanisms; one (row 7) has touched real data, was refuted there first,
and survives in repaired form with its decisive rung still unmeasured; and the tenth is honestly
graded as kinship the program does not possess.

**And that is the connection back to Half 1, which is the only thing worth putting near a paper.**
The gap between "we can name the cosmological prime to 124 digits" and "we cannot say why `v = 408`"
is the same gap as between "almost every prime is clean" and "this one is": `143-A` proves the defect
density is `2^{-101.7}`-thin, so almost every parameter gives a clean crystal — and no averaging
argument speaks at a point. A landscape argument and this program's seam have **the same logical
form**, and the program can price exactly what that inference is worth: `2^{-101.7}` of confidence
and **zero bits of proof**. A theory of everything built on a code crystal would inherit that
structure exactly — one crystal, one prime, and no ensemble in the world that can tell you about the
one you are standing in.

---

## Fences

Half 1 is arithmetic: every claim is a finite computation, reproduced by the companion script, and
inherits R131's fence (the multiplier is derived; `v` is not). Half 2 is a **survey with pricing**,
not a result: every mechanism cites its round and inherits that round's fence; the type/token clause
applies to all ten rows; `THE_UNIFICATION.md` §6, from which the "code crystal / cosmological prime"
framing comes, is marked in its own text as **speculation, explicitly not a result of the campaign**,
and nothing here upgrades it. The one legitimate, well-established link between error-correcting
codes and fundamental physics — holographic quantum error correction in AdS/CFT
(Almheiri–Dong–Harlow) — is a different subject and is not evidence for any row above. No claim here
bears on the prize.

**BIT-GAIN 0.0000.** The prize is not proved.
