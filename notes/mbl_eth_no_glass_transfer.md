# Does a rigorous ETH / no-MBL / no-glass theorem supply C1's TAIL-ETH from the structure our object has?

*2026-07-23, math-physics depth agent. Charge (one lever, sharply posed): reframe C1
(arithmetic self-averaging, the campaign's central open gate — `FLAGSHIP_PROOF_LEDGER.md` §6)
as ETH for the Frobenius Hamiltonian `H` on our monodromy sheaf, and determine whether any
RIGOROUS positive theorem from math-physics supplies the missing **tail-ETH / no-glass** from
STRUCTURE our object provably has (its KNOWN monodromy group / its symmetry class / its
frustration) that the generic AG large sieve does NOT already exploit. Three checks:
(1) symmetry-class angle, (2) frustration-free / no-glass angle, (3) the honest wall check
against `monodromy_layer2_attack.md` + the PUN-GUARD. Companions: `quantum_rmt_attack.md`
(RMT/QECC = OBSTRUCTION), `mipt_self_averaging_probe.md` (MIPT = ANALOGY-ONLY — the template
for this adjudication), `natural_crystal_self_averaging_conjecture.md` (screw no-glass
CONJECTURE), `self_averaging_gate_after_two_tracks.md` (spin-glass tools FORECLOSED). Physics
verified at source this session; every claim tagged per `RESEARCH_METHODOLOGY.md` §3; the
PUN-GUARD (§5) applied hard. Impossibility recorded as a neutral structural lemma (§7).*

**Tag legend.** `[THM]` proved · `[VERIFIED src]` confirmed against primary literature this
session · `[GROUNDED]` rests on a corpus theorem/measurement · `[DERIV]` exact reasoning ·
`[ANALOGY]` real structural parallel, no mechanism · `[PUN]` shared word not shared mechanism ·
`[CONTESTED]` maps onto a physics claim that is itself disputed in the literature ·
`[OBSTRUCTION]` neutral structural lemma (a fact about the object) · `[NOT FOUND]` · `[OPEN]`.

---

## 0. VERDICT — read first

> **OBSTRUCTION, with a named reason — and, on the ETH/MBL vocabulary specifically,
> ANALOGY-ONLY (like MIPT). No rigorous math-physics no-glass / ETH theorem crosses the tail
> gate. Every such theorem that EXISTS rigorously controls the TYPICAL / BULK / annealed object
> and requires an i.i.d. / independent-entry ensemble structure our single deterministic
> arithmetic object provably lacks; the tail / extreme / worst-case is left either uncontrolled
> or (Griffiths) provably anomalous. This is the SAME wall as `monodromy_layer2_attack.md`,
> re-expressed in condensed-matter language: bulk-ETH ↔ moment order `k = O(log p)` = annealed;
> tail-ETH ↔ `k ~ log N = w log p` = quenched — the identical `w`-fold shortfall.** [OBSTRUCTION]

Three findings, one per check:

1. **Symmetry class identified, and it is a BULK classifier that re-derives the annealed
   result.** Our monodromy Hamiltonian is **`G°_geom = SL₂`, `G_geom = {det^p=1}`** (rank-2,
   dihedral excluded; Katz–Tiep Thm 10.1.5, `A0_is_katz_tiep_family.md`) — self-dual, hence the
   **SYMPLECTIC symmetry type** (maximal compact `SU(2) = USp(2)`; Katz–Sarnak's symplectic
   class; Altland–Zirnbauer class C / Dyson `β=4`). [GROUNDED + VERIFIED src] But the AZ/Dyson
   class is a classifier of **bulk level-spacing statistics** (and topological phases), NOT of
   the extreme eigenvalue / sup-norm. **There is no theorem "symplectic class ⟹ ETH / no MBL /
   self-averages" that controls the tail.** "Big monodromy ⟹ symplectic bulk statistics" is
   *exactly* the corpus's already-banked annealed fact (`quantum_rmt_attack.md` §2.1: GUE
   fingerprint = the monodromy statement). Sub-route STOPPED with the reason: the symmetry class
   pins the bulk (owned) and is structurally blind to the tail (the gate).

2. **The rigorous no-glass / ETH theorems that DO exist control the wrong object.** Two genuine
   near-hits, both defeated at source: **(a) ETH proven for Wigner-type matrices, even at the
   spectral edge** (Cipolloni–Erdős–Schröder) — but it is a *high-probability = typical/annealed*
   statement over a *genuine independent-entry* ensemble, and the "edge" it controls is the
   Tracy–Widom *typical* extreme, which `quantum_rmt_attack.md` §2.3 already adjudicated as
   annealed. **(b) Rigorous absence of RSB / self-averaging** (Talagrand, Guerra–Toninelli,
   Pastur–Shcherbina) — but proven ONLY in the *high-temperature / high-field replica-symmetric
   region* (above the AT line = the annealed/paramagnetic side); below it the glass and `P(q)`
   non-self-averaging are exactly the OPEN region. Both control the already-easy annealed side;
   neither reaches the tail. [VERIFIED src]

3. **The wall is the same, and the target physics claim is CONTESTED.** Applying the
   `monodromy_layer2_attack.md` test: every physics theorem here is BULK/typical (bounded-`k` /
   high-probability), never `k`-uniform (tail). Same wall re-expressed. And the specific claim
   the transfer would need — "our Hamiltonian is in a phase where MBL/glass is FORBIDDEN" — maps
   onto **MBL-as-a-true-phase, which is itself disputed** (Šuntajs–Bonča–Prosen–Vidmar: MBL may
   be a finite-size crossover, not a phase). Mapping an open arithmetic problem onto a contested
   physics claim is **not progress**. [CONTESTED + VERIFIED src]

**Bottom line for C1.** The physics dictionary (H = Frobenius, C1 = ETH, glass = MBL/Griffiths
rare state, GUE = thermal) is a **correct and vivid framing** — every arrow holds as an
analogy, and the near-hits are real. But on the make-or-break quantity it delivers what the
moment routes, the RMT route, and the monodromy Layer-2 route all deliver: **the annealed /
typical, not the quenched worst-case.** No new lever survives all three checks; nothing is
banked as proved; no counterexample is produced. The result is a neutral structural lemma
(§4.4) that names *why* the entire condensed-matter self-averaging apparatus lands on the
annealed side: its rigorous theorems are theorems about the bulk of an independent-entry
ensemble, and both hypotheses fail for a single deterministic arithmetic family whose worst
case lives in the tail.

---

## 1. The dictionary, verified to hold as an ANALOGY

The charge's dictionary, checked arrow by arrow against the corpus. Each holds *as a framing*;
none carries a transferable theorem past the bulk (that is the whole content of §§2–4).

| physics | our object | status of the arrow |
|---|---|---|
| Hamiltonian `H` = geometric Frobenius on the sheaf; spectrum = Frobenius eigenvalues `θ_ξ` | the monodromy Hamiltonian (`our_hamiltonian.md`; `θ_ξ` = trace-function values `P(ξ)`) | [GROUNDED] real geometrization; Layer 1 banked |
| ETH (typical = average) | C1 (quenched worst-case = annealed/typical) | [ANALOGY] same silhouette; §2 |
| MBL / localized rare state / Griffiths region | a single prime spiking `Λ_max` (the "glass") | [ANALOGY]; but the referent is CONTESTED, §3.2 |
| GUE bulk statistics (`P(ξ)/√s → Gaussian`, kurtosis 0) = thermal/ETH | the MEASURED bulk law | [GROUNDED — but it is the ANNEALED fact, `quantum_rmt_attack.md` §2.1] |
| big monodromy PROVEN ⟹ `H` quantum-chaotic in the BULK | Layer 1 banked (`G°_geom = SL₂`) | [THM] — bulk only; ≠ tail-ETH (the gate) |

The critical already-known fact the charge names is exactly right and is the hinge: **bulk-GUE
is proven, tail-ETH (the extreme eigenvalue / sup-norm) is the open gate.** The whole question is
whether *structure* (symmetry class / frustration) crosses from the first to the second. It does
not.

---

## 2. Check 1 — the SYMMETRY-CLASS angle

### 2.1 The class, identified [GROUNDED + VERIFIED src]

Our family's geometric monodromy is **`G°_geom = SL₂`, `G_geom = {det^p = 1}`**: the rank-2
Kloosterman/twist sheaves `𝓕_j` are irreducible with `G_geom ⊇ SL₂`, the Larsen 4th-moment
alternative gives SL₂-type, and dihedral (`M₄ = 3`) is excluded — now CITED unconditionally
from Katz–Tiep Thm 10.1.5 / Rem 10.2.5 for `p > 5` (`A0_is_katz_tiep_family.md` §§5–6,
`a0_monodromy_family.md` §(3), `a0_closures.md` C2). [GROUNDED]

Translation to the physics classification:
- `SL₂` is **symplectically self-dual** (`Sp₂ = SL₂`); its maximal compact is
  `SU(2) = USp(2)`. In **Katz–Sarnak**'s trichotomy this is the **symplectic symmetry type**
  (the Frobenius conjugacy classes equidistribute for Haar on `USp(2)`; individual normalized
  traces follow the `SU(2)` Sato–Tate semicircle). [VERIFIED src: Katz–Sarnak, *Random Matrices,
  Frobenius Eigenvalues, and Monodromy*, AMS Colloq. 45 (1999)]
- In **Altland–Zirnbauer / Dyson** terms symplectic = **class C**, Dyson index **`β = 4`** (GSE-
  adjacent bulk level repulsion). [VERIFIED src: Altland–Zirnbauer, PRB 55, 1142 (1997)]

So the symmetry class is not ambiguous: **symplectic**.

### 2.2 Is there a rigorous "class X ⟹ ETH / no MBL / self-averages" theorem our H meets? — NO tail theorem [VERIFIED src]

What the AZ/Dyson class rigorously controls, and what it does not:

- **Controls (bulk):** the class fixes the *local spectral correlation* universality — level-
  spacing distribution, the sine/`β`-kernel in the bulk, the Sato–Tate measure of a single
  Frobenius. These are **bounded-order / bulk** statistics. Reading them off from big monodromy
  is exactly the corpus's owned annealed fact. [VERIFIED src: Katz–Sarnak; Altland–Zirnbauer]
- **Does NOT control (tail):** the symmetry class says **nothing** about the extreme eigenvalue,
  the sup-norm `max_ξ|P(ξ)|`, or the worst-case over the deterministic disorder. There is **no
  theorem of the form "symplectic (or any AZ) class ⟹ the largest eigenvalue self-averages over
  disorder" or "⟹ no localized/glassy rare state."** [NOT FOUND — this is the core absence]

The one genuinely class-*specific* rigorous phenomenon — and it is a **near-hit worth stating
fairly** — is that in **single-particle Anderson localization the symplectic class is the
special one**: strong spin–orbit coupling produces **weak antilocalization**, and 2D symplectic
systems have a genuine **delocalized (metallic) phase and a metal–insulator transition**, unlike
the orthogonal/unitary classes where all 2D states localize. [VERIFIED src: Anderson-transitions
review, Evers–Mirlin, RMP 80, 1355 (2008); Asada–Slevin–Ohtsuki and *Universality of the
Anderson transition in 2D symplectic class*, arXiv:0912.3084]

**Why the near-hit does not transfer** (three independent reasons):
1. It is **single-particle Anderson** on a random-hopping lattice — a genuine i.i.d.-disorder
   ensemble in a *spatial dimension*, delivering a *typical* delocalized phase. Our object is a
   single deterministic arithmetic family, no i.i.d. disorder, no spatial `d` (`μ_n` is a
   fixed cyclic evaluation domain). The hypothesis fails.
2. It gives a **transition (a mobility edge), not an absence** — the symplectic class still
   *localizes* below the transition. So even the analogy delivers "sometimes localized," the
   opposite of a no-glass guarantee.
3. It is a statement about the **typical** conductance/eigenvector of the random ensemble, i.e.
   annealed — not a worst-case-over-disorder tail bound.

So the symplectic class is a beautiful, *correct* identification whose only rigorous
tail-adjacent content (weak antilocalization) is for the wrong ensemble, gives a transition not
an absence, and is annealed. **Sub-route STOPPED: symmetry class re-derives the KNOWN bulk and
does not cross the gate.** [OBSTRUCTION]

---

## 3. Check 2 — the FRUSTRATION-FREE / NO-GLASS angle

### 3.1 The rigorous no-glass theorems exist — and control only the annealed side [VERIFIED src]

Two families of rigorous positive results were checked at source. Both are real theorems; both
control the typical/annealed object, and their proofs stop exactly at the annealed→quenched step.

**(a) Rigorous absence of RSB / free-energy self-averaging — high-temperature region only.**
For the SK spin glass: the free energy converges and self-averages *everywhere*
(Guerra–Toninelli 2002; `Var(f_N)→0`, Pastur–Shcherbina 1991), but the **order parameter**
`P(q)` — the object whose non-self-averaging IS the glass — is proven RS/self-averaging **only
in the high-temperature / high-field replica-symmetric region, above the AT line** (Talagrand's
characterization of the RS region; Guerra's quadratic replica coupling). [VERIFIED src:
Talagrand, *The Sherrington–Kirkpatrick model: the RS region / the AT line*, arXiv:cond-mat/
0604674; Guerra, arXiv:cond-mat/0201091; Comets–Neveu / Aizenman–Lebowitz–Ruelle high-`T` CLT.]
Below the AT line — the glass — self-averaging of `P(q)` is **open/false (RSB)**. Mapping across
the corpus dictionary (`natural_crystal_self_averaging_conjecture.md` §1.2, §2.1): the AT line
IS the Johnson/melting curve; the RS region above it IS the annealed regime C1 already owns; the
region *below* (past Johnson, where C1 lives) is exactly where the rigorous no-glass theorem
**does not reach.** The physics theorem foreclosure is the *same shape* as the corpus's own
two-track foreclosure. [VERIFIED src + GROUNDED: `self_averaging_gate_after_two_tracks.md`]

**(b) ETH proven for Wigner-type matrices, even at the edge — but typical + independent-entry.**
The strongest rigorous "eigenstate thermalization" results now include the spectral **edge**
(not just the bulk): a deterministic observable is `≈ ⟨A⟩·I` in the eigenbasis with error
`O(N^{-1/2})`, uniformly to the edge. [VERIFIED src: Cipolloni–Erdős–Schröder, *ETH for Wigner
Matrices*, arXiv:2012.13215 (CMP); *ETH for generalized Wigner matrices*, arXiv:2302.00157;
*Eigenstate Thermalisation at the edge for Wigner Matrices*, arXiv:2309.05488.] This is the
closest thing in the literature to a **rigorous tail-ETH**, so it must be defeated carefully:
- It is a **high-probability statement over the Wigner ensemble** — i.e. **typical/annealed over
  disorder**, precisely the object `quantum_rmt_attack.md` §2.3 identified (Tracy–Widom typical
  extreme, not worst-case extreme). Not a worst-case-over-a-deterministic-family bound.
- It **requires genuinely independent matrix entries** (Wigner/Wigner-type variance profile).
  The Frobenius "matrix" of a single arithmetic family has **no i.i.d. block** — the entries are
  Frobenius-correlated by the very monodromy that makes them geometric; the corpus already banked
  that no i.i.d.-structured self-averaging tool transfers (`self_averaging_gate_after_two_tracks
  .md`; `self_averaging_synthesis_2026-07-23.md` §2). Hypothesis fails.

So the single most advanced rigorous "tail ETH" is (i) annealed and (ii) for the wrong ensemble
class. It re-derives the annealed side once more. [VERIFIED src + OBSTRUCTION]

### 3.2 Frustration-free Hamiltonians and geometric frustration — wrong operator, and the target is CONTESTED

- **Frustration-free positive results** (unique symmetric ground state; spectral gap via
  Knabe / finite-size criteria; martingale method; the AKLT-gap proof) are genuine rigorous
  no-glass-style theorems. [VERIFIED src: Knabe, J. Stat. Phys. 52, 627 (1988); Gosset–Mozgunov;
  the AKLT gap.] **But** they control the **ground state and the gap**, not the extreme
  eigenvalue of a disordered ensemble, and "frustration-free" is a structural property (a
  commuting-projector-like parent-Hamiltonian form) that our geometric Frobenius operator **does
  not have**. The corpus's "unfrustrated `2^k` screw ring" (`natural_crystal_self_averaging_
  conjecture.md` §1.5) is the *physical companion* crystal, explicitly [ANALOGY], not the
  Frobenius `H`; its own note flags the frustration-free claim as [UNVERIFIED] away from the
  trivial 1-D regime. No frustration-free theorem attaches to `H`.
- **The no-MBL / no-glass target is itself CONTESTED.** For the transfer to be "C1 holds because
  `H` is in a phase where MBL/glass is forbidden," one would map C1 onto a *rigorous* no-MBL
  statement. There is none — and worse, **whether MBL is even a true phase (vs a finite-size
  crossover that thermalizes at asymptotically long times / large sizes) is an open dispute.**
  [VERIFIED src + CONTESTED: Šuntajs–Bonča–Prosen–Vidmar, *Quantum chaos challenges many-body
  localization*, PRE 102, 062144 (2020), arXiv:1905.06345; Sels–Polkovnikov; Morningstar–Huse
  et al.; vs the defense Abanin–Altman–Bloch–Serbyn, RMP 91, 021001 (2019).] PUN-GUARD ruling:
  mapping an open arithmetic conjecture onto a *disputed* physics claim imports the dispute, not
  a theorem. Even the sign is unclear — if MBL is a finite-size crossover, then "no true MBL
  phase" is *generic thermalization*, which would be evidence FOR C1's truth but supplies **no
  proof** (it is itself unproven and contested). This is the MIPT lesson exactly: a vocabulary
  match onto a contested mechanism is not a transferable theorem. [PUN / CONTESTED]
- **Griffiths regime — the direction is wrong.** Rigorous Griffiths-singularity control (rare
  large-deviation regions dominating the low-energy / long-time tail; disordered Ising chains,
  the McCoy–Wu model) is real, but it **confirms that rare regions produce anomalous tails** —
  i.e. it is a rigorous account of *why the tail is anomalous*, the opposite of a no-glass
  guarantee. This is the exact structural echo of `rem_extreme_value.md`: the worst case sits on
  a measure-zero deterministic stratum (`z=0` + a Chebotarev sporadic count) that an ensemble/
  bulk law is blind to. Griffiths says the rare region governs the tail; our corpus already
  measured that the tail is carried by a rare algebraic point. [VERIFIED src + GROUNDED]

**Sub-route STOPPED:** the frustration-free / no-glass theorems either (a) control the ground
state/gap of an operator ours is not, (b) prove absence-of-glass only in the annealed high-`T`/
RS region, or (c) point the wrong way (Griffiths). None controls the quenched tail. [OBSTRUCTION]

---

## 4. Check 3 — the HONEST WALL CHECK against `monodromy_layer2_attack.md`

### 4.1 The wall, restated

`monodromy_layer2_attack.md` proved the neutral structural lemma: Deligne's equidistribution
discrepancy at moment order `k` is `D_k ≈ C^k · p^{-1/2}` (exponential in `k`, Quantitative
Sheaf Theory Betti growth), so equidistribution is `k`-uniform only to **`k = O(log p)` = the
BULK/annealed**, while the worst-case max over `N = p^w` values needs **`k ~ log N = w log p` =
the TAIL/quenched** — a `w`-fold shortfall that is the wall itself, not a bookkeeping gap.

### 4.2 Every physics theorem in §§2–3, placed against the wall

| physics theorem | what it controls | `k`-uniform (tail) or bounded-`k` (bulk)? | verdict |
|---|---|---|---|
| AZ/Dyson symplectic class (bulk level statistics) | local spectral correlations, Sato–Tate | **bulk** (fixed-order correlations) | same wall — re-derives annealed §2 |
| symplectic Anderson delocalization (weak antilocalization) | typical conductance, 2D metallic phase | **bulk/typical**, wrong ensemble | not `k`-uniform; annealed §2.2 |
| ETH for Wigner, incl. edge | eigenstate expectation values, high-prob. | **bounded-`k`-equivalent / typical**; edge = TW typical extreme | same wall — annealed §3.1(b) |
| absence of RSB (Talagrand RS region) | `P(q)` self-averaging above AT line | the **annealed/RS side only** | same wall — annealed §3.1(a) |
| frustration-free gap theorems | ground state + gap of a different `H` | n/a — wrong operator | does not engage |
| Griffiths control | anomalous rare-region tail | tail, but proves it is **anomalous** | wrong direction §3.2 |

**Every row is bulk / typical / annealed, or wrong-operator, or wrong-direction. Not one is a
`k`-uniform (tail) statement.** The physics apparatus re-expresses the annealed→quenched gap in
condensed-matter vocabulary; it does not remove it. [DERIV]

### 4.3 PUN-GUARD audit (is "ETH/MBL/glass" a mechanism or a vocabulary match?)

- **"ETH" here = genuine mechanism, but only in the bulk.** Bulk-GUE/ETH is a real, proven fact
  about `H` (big monodromy). It is *not a pun* — but it is the annealed fact, and "ETH" does not
  come with a rigorous *tail* extension for any interacting/deterministic `H`. So the mechanism
  is real and already owned; the extension we need is [NOT FOUND].
- **"MBL/no-MBL" = CONTESTED vocabulary.** There is no rigorous no-MBL theorem, and MBL-as-a-
  phase is disputed (§3.2). Mapping onto it is a vocabulary match onto an unsettled claim — the
  MIPT failure mode. [PUN / CONTESTED]
- **"glass" = correct silhouette, foreclosed tools.** The glass ↔ `P(q)`-non-self-averaging ↔
  `Λ_max` extremal-functional map is a *real* structural parallel (`natural_crystal_...` §1.1,
  `quantum_rmt_attack.md`), but the rigorous glass-absence tools are annealed-only and were
  already foreclosed. [ANALOGY, foreclosed]

### 4.4 The neutral structural lemma (this note's one contribution)

> **Neutral structural lemma (condensed-matter face of the wall).** For this family the
> following are the SAME statement: (i) a rigorous ETH / no-glass theorem controls the worst-case
> extreme eigenvalue of `H` (the sup-norm `max_ξ|P(ξ)| = Λ_max`); (ii) Deligne's discrepancy is
> `k`-uniform to `k ~ log N` (`monodromy_layer2_attack.md` §3.4); (iii) the quenched worst-case
> `N̄` matches the annealed/typical. All three fail at the identical place, for the identical
> reason: **the rigorous condensed-matter self-averaging theorems are theorems about the BULK of
> an INDEPENDENT-ENTRY ensemble, and the extreme value of a SINGLE DETERMINISTIC arithmetic
> family lives in the TAIL, off the ensemble.** The two defeating hypotheses — "bulk" and
> "independent entries" — are exactly the two the object violates (worst case in the tail; no
> i.i.d. block). Physics re-expresses the annealed→quenched gap; it does not cross it.

This is the ETH/no-glass-language statement of the corpus's `self_averaging_gate_after_two_
tracks.md` (spin-glass tools foreclosed), `quantum_rmt_attack.md` (RMT annealed), and
`monodromy_layer2_attack.md` (Deligne discrepancy exponential in `k`). Three faces — spin-glass,
random-matrix, algebraic-geometric — of one wall, now with the physics face named at source.

---

## 5. If a genuine lever had survived (it did not) — the exact lemma it would have needed

For the record, the shape of the theorem that WOULD cross the gate, so its absence is precise:

> **Wanted (does not exist).** A rigorous theorem: *for a lisse sheaf on `μ_n` with
> `G_geom = SL₂` (symplectic), the sup-norm of the trace function satisfies
> `max_ξ |P(ξ)| ≤ √(s·polylog)` — i.e. tail-ETH / no localized eigenstate — using only the
> monodromy group and the symmetry class as hypotheses.*

Its hypothesis (`G_geom = SL₂`, symplectic) is **banked** (Layer 1, [THM]). Its conclusion is
**exactly the sup-norm problem** (`monodromy_layer2_attack.md` §3.5, Fouvry–Kowalski–Michel),
which is a genuine open problem, [NOT FOUND] in or out of the physics literature. The symmetry
class does not supply it because the class is a *bulk* invariant and the sup-norm is a *tail*
functional — the same reason every check above stops at the bulk. No physics theorem lowers this
bar; the "ETH at the edge" result, the nearest candidate, is annealed and needs independent
entries.

---

## 6. Status ledger

| # | claim | tag |
|---|---|---|
| 1 | monodromy `G°_geom = SL₂`, `G_geom = {det^p=1}`, rank-2, dihedral excluded | [GROUNDED: A0_is_katz_tiep_family; Katz–Tiep Thm 10.1.5] |
| 2 | symmetry type = SYMPLECTIC (`USp(2)=SU(2)`; Katz–Sarnak); AZ class C, Dyson `β=4` | [VERIFIED src: Katz–Sarnak AMS 45; Altland–Zirnbauer PRB 55, 1142] |
| 3 | AZ/Dyson class controls BULK level statistics, NOT the extreme eigenvalue/sup-norm | [VERIFIED src + DERIV] |
| 4 | no theorem "symplectic (any AZ) class ⟹ ETH / no-MBL / tail self-averages" | [NOT FOUND] |
| 5 | symplectic Anderson class = weak antilocalization / 2D delocalized phase (near-hit) | [VERIFIED src: Evers–Mirlin RMP 80; arXiv:0912.3084] |
| 6 | …but single-particle, i.i.d. ensemble, gives a TRANSITION not absence, typical/annealed | [DERIV — near-hit defeated] |
| 7 | ETH rigorously proven for Wigner-type matrices, incl. spectral EDGE | [VERIFIED src: Cipolloni–Erdős–Schröder 2012.13215, 2302.00157, 2309.05488] |
| 8 | …but high-probability (typical/annealed) + needs INDEPENDENT entries; our object has no i.i.d. block, worst case in the tail | [VERIFIED src + GROUNDED: self_averaging_gate; quantum_rmt_attack §2.3] |
| 9 | rigorous absence of RSB / `P(q)` self-averaging = high-`T` / RS region (above AT line) ONLY | [VERIFIED src: Talagrand cond-mat/0604674; Guerra cond-mat/0201091] |
| 10 | AT line ↔ Johnson/melting curve; RS region ↔ annealed; below = C1's open region | [GROUNDED: natural_crystal_self_averaging_conjecture §1.2, §2.1] |
| 11 | frustration-free gap theorems control GROUND STATE/gap of a different operator; not our `H` | [VERIFIED src: Knabe 1988; AKLT gap] |
| 12 | MBL-as-a-true-phase is CONTESTED (may be finite-size crossover) — mapping onto it ≠ progress | [VERIFIED src + CONTESTED: Šuntajs–Bonča–Prosen–Vidmar PRE 102, 062144 (2020); RMP 91, 021001] |
| 13 | Griffiths rare-region control points the WRONG way (proves the tail is anomalous) | [VERIFIED src + GROUNDED: rem_extreme_value] |
| 14 | wall check: every physics theorem is bulk/typical (bounded-`k`), none `k`-uniform (tail) | [DERIV — §4.2] |
| 15 | neutral structural lemma: rigorous no-glass = bulk-of-independent-ensemble; our worst case = tail-of-deterministic-object; same wall | [OBSTRUCTION — §4.4] |
| 16 | **overall: OBSTRUCTION (named reason) / ANALOGY-ONLY on ETH-MBL vocabulary; no lever crosses the gate; C1 unchanged [OPEN]** | VERDICT |

---

## 7. Honest outcome (methodology §7) and reconciliation

**Primary: OBSTRUCTION** — a neutral structural lemma (§4.4). The rigorous math-physics
self-averaging / ETH / no-glass theorems that exist control the BULK of an INDEPENDENT-ENTRY
ensemble (Wigner-ETH incl. edge; symplectic bulk statistics; high-`T` absence of RSB), while C1's
worst case is the TAIL of a SINGLE DETERMINISTIC arithmetic object with no i.i.d. block — the two
hypotheses the object violates. Same wall as `monodromy_layer2_attack.md` (`k = O(log p)` bulk
vs `k ~ log N` tail), re-expressed in condensed-matter language.

**Secondary: ANALOGY-ONLY on the ETH/MBL vocabulary** (the MIPT verdict, sharpened). "ETH" is a
real mechanism but only in the bulk (= the owned annealed fact); "no-MBL" maps onto a CONTESTED
physics claim and imports the dispute, not a theorem; "glass" is a correct silhouette whose
rigorous absence-tools are annealed-only and already foreclosed.

**No new claim banked as proved. No counterexample. C1 status: unchanged, [OPEN].** The symmetry
class is now positively identified (symplectic, SL₂) and confirmed to be a bulk classifier — a
small, honest addition to the corpus that makes the boundary sharper and prevents the pun (a
symmetry-class transfer) from recurring. The standing live routes (SDP-3; big-monodromy Layer-2
joint/`k`-uniform half) are untouched and remain the leads; this note bounds what the
condensed-matter ETH/no-glass *method class* can deliver and implies **no unprovability** of C1.

Consistent with and sharpening: `quantum_rmt_attack.md` (RMT annealed; TW = typical extreme),
`mipt_self_averaging_probe.md` (contested/vocabulary transfer = not progress),
`natural_crystal_self_averaging_conjecture.md` (glass fence; AT line ↔ Johnson),
`self_averaging_gate_after_two_tracks.md` (spin-glass tools foreclosed),
`monodromy_layer2_attack.md` (the `k`-uniformity wall). The physics face of the wall is now
named at source: the rigorous theorems are bulk-of-ensemble theorems, and the object is a
tail-of-a-single-arithmetic-family.

---

## Sources (verified at source this session)

- N. Katz, P. Sarnak, *Random Matrices, Frobenius Eigenvalues, and Monodromy*, AMS Colloq. 45
  (1999) — symplectic symmetry type, `USp(2)` Sato–Tate. [VERIFIED src]
- A. Altland, M. Zirnbauer, "Nonstandard symmetry classes in mesoscopic normal-superconducting
  hybrid structures," Phys. Rev. B 55, 1142 (1997) — the tenfold AZ classification. [VERIFIED src]
- F. Evers, A. Mirlin, "Anderson transitions," Rev. Mod. Phys. 80, 1355 (2008); *Universality of
  the Anderson transition in the two-dimensional symplectic symmetry class*, arXiv:0912.3084 —
  symplectic weak antilocalization / 2D metal–insulator transition. [VERIFIED src]
- G. Cipolloni, L. Erdős, D. Schröder, "Eigenstate Thermalization Hypothesis for Wigner
  Matrices," arXiv:2012.13215 (Comm. Math. Phys.); "…for generalized Wigner matrices,"
  arXiv:2302.00157; "Eigenstate Thermalisation at the edge for Wigner Matrices," arXiv:2309.05488
  — rigorous ETH (typical, independent-entry), incl. edge. [VERIFIED src]
- M. Talagrand, *The Sherrington–Kirkpatrick model: the replica-symmetric region / the
  Almeida–Thouless line*, arXiv:cond-mat/0604674; F. Guerra, *Quadratic replica coupling…*,
  arXiv:cond-mat/0201091 — absence of RSB / order-parameter self-averaging in the high-`T`/RS
  region only. [VERIFIED src]
- J. Šuntajs, J. Bonča, T. Prosen, L. Vidmar, "Quantum chaos challenges many-body localization,"
  Phys. Rev. E 102, 062144 (2020), arXiv:1905.06345; D. Abanin, E. Altman, I. Bloch, M. Serbyn,
  "Many-body localization, thermalization, and entanglement," Rev. Mod. Phys. 91, 021001 (2019)
  — the MBL-as-a-phase dispute. [VERIFIED src / CONTESTED]
- S. Knabe, "Energy gaps and elementary excitations for certain VBS-quantum antiferromagnets,"
  J. Stat. Phys. 52, 627 (1988) — frustration-free finite-size gap criterion. [VERIFIED src]
- Corpus: `monodromy_layer2_attack.md`, `quantum_rmt_attack.md`, `mipt_self_averaging_probe.md`,
  `natural_crystal_self_averaging_conjecture.md`, `self_averaging_gate_after_two_tracks.md`,
  `self_averaging_synthesis_2026-07-23.md`, `FLAGSHIP_PROOF_LEDGER.md` §6,
  `A0_is_katz_tiep_family.md`, `a0_monodromy_family.md`, `rem_extreme_value.md`.
