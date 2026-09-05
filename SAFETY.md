# SAFETY.md — the safety half, systematized

**2026-08-29.** The canonical statement of the safety side of the prize, indexed **by link, not by
round**. Systematizes R586–R676 (89 commits, 88 round notes, 51 scripts) — the arc that follows
`CHAIN.md`'s ledger (B1–B187, rounds ≤ R585). TIV / the per-prime question is **outside** this
document by construction: everything here proves `e₃(U) ≠ 0` **over ℤ**.

> **Status vocabulary** (sharper than the corpus's `[P]`, which conflated two things and let one
> hand-derivation be banked and then refuted — see §9):
> **[T]** theorem: proved symbolically **and** machine-asserted · **[D]** derived: symbolic only,
> not asserted — every `[D]` has a backlog entry in §8 · **[M]** measured: machine-verified at
> listed conductors, no proof · **[C]** open · **[X]** retracted, with its killing correction.

> ## **2026-09-05 — SAFETY(3) IS PROVED.**
> `notes/PRIZE_PROOF_O026_20260902.md` §§77–79, synthesis in
> `SYNTHESIS_SESSION_O026_77_79_20260905.md`, harnesses
> `experiments/o026bn_mass_bound.py`, `o026bo_mass_ten.py`, `o026bp_safety3.py`.
> **Theorem.** For every `h = 2^m ≥ 4` and every `T ⊆ ℤ/2h` with `T ∩ (T+h) = ∅` and `|T| ≥ 3`,
> `e₃(T) ≠ 0`. Three steps: the summed Newton inequality bounds the mass (`(|T|−2)² ≤ 9δ`, so
> `|T| ≤ 12`); the mod-2 mass law narrows it to `|T| ∈ {6, 10}` with `|A|, |B| ≥ 3`; and each of
> the six surviving half-splits dies — `(3,3), (3,7), (7,3)` at the prime 2, `(4,6), (6,4)`
> because a symmetric half would need a unit `e₂`, `(5,5)` because `e₁(A)e₁(A)^*` would be an
> element of `ℤ[√2]` of trace 10 and norm 1. **Everything below this banner predates the proof;
> read it as the record of how the ground was cleared, not as an open problem.**

> **On re-derivations.** The arc derived each core object 4–6 times in different vocabularies.
> Every link below names **one canonical form** and lists the independent derivations. These are
> not redundancy to be pruned: independent re-derivation is the corpus's main cross-validation
> mechanism, and where two derivations disagreed a bug was found. They are listed as evidence.

---

## 0. OBJECT AND CONVENTIONS (normative)

**The object.** Conductor `2h`, `h = 2^κ`. A pair-free ternary configuration `U ⊂ μ_{2h}` has an
**arbitrary** support `S ⊆ ℤ/h` (pair-freeness is spent identifying `U` with its support) plus a
sign word. Safety(j): `e_j(U) ≠ 0` for every such `U` with `|U| ≥ j`.

**Rings.** `R_h = 𝔽₂[x]/(x^h−1) = 𝔽₂[w]/(w^h)`, `w = 1+x` — a chain ring; ideals totally ordered,
`v` = the `w`-adic depth. Integrally, `ℤ[ζ_{2h}]` localised at `𝔮` is a DVR with `v(2) = h`.

**Three convention hazards** — each has produced a documented bug, the first one twice:

1. **The wrap sign.** Over ℤ the exponent arithmetic is `x^h = −1`; the wrap flips sign and is
   *invisible mod 2*. Every carry-valued object (`F`, `C`) must be computed with it. (Bugs: R638
   kill-test; re-caught in the R670 session.)
2. **Level orientation.** The corpus uses "horizon" in ≥ 4 incompatible senses; **the word is
   banned here**. Use: *level 0 = the full domain `μ_h`* (finest); each fold merges antipodal
   cells, one level **coarser**; the **root** is the coarsest. (R659 correction.)
3. **Transform direction.** The `w`-coordinates are the **upward zeta / co-ANF** transform of the
   indicator (`d_k = Σ_{s ⊇ k} f_s`), not the downward one. (R653 correction.)

**Dictionary.** depth in the ring = balance in the ball tree: `π^k(e₁) = 0` ⟺ every level-`k`
cell holds an even number of points. `σ_j`(position `s ↦ js`) is an **isometry of the ball tree**,
so it permutes cells at every level.

---

## 1. REDUCTION — two digits suffice `[T]`

`e₃(U) ≠ 0` follows from `e₃(U) ≢ 0 (mod 4)`, which splits into
**the phase** (digit 0: a condition on the support alone, signs invisible) and
**the kill** (digit 1: no sign word survives). No deeper layer is needed.

*Canonical:* R634 (`ℤ[ζ]_𝔮` is a DVR ⟹ digits and depths are one expansion) + R655.
*Re-derivations:* R588 (arithmetic decode digits 1–2), R592 (two-valuation frame), R612–R613
(ladder/mod-8 — showed deeper digits are **not** needed for j=3), the four-layer synthesis (R605–R625).

## 1½. THE ELEMENTARY FORM `[T — verified R694]`

Since `−1 = ζ^h`, a **signed** point `±ζ^s` is `ζ^s` or `ζ^{s+h}`: the sign word is the **top address
bit**, and a pair-free ternary configuration is exactly a set `T ⊆ ℤ/2h` with no two elements `h`
apart. With `M_u = #\{` triples of `T` summing to `u` mod `2h` `\}` and `\{ζ^s\}_{s<h}` a ℤ-basis:

> ### `e₃(U) = Σ_{s<h}(M_s − M_{s+h})·ζ^s`, so `e₃(U) ≡ 0 \pmod{2^k} ⟺ M_s ≡ M_{s+h} \pmod{2^k}`.

> ### **Safety(3) ⟺ for every pair-free `T`, the triple-sum count `M` is not `h`-periodic.** Phase = `h`-periodic mod 2; kill = its failure mod 4. Safety(`j`) is the same with `j`-subsets.

No ring, no valuation, no fold, no families — those are instruments for *proving* it, not part of it.
*Verified exhaustively over all `3^8` pair-free configurations at `h = 8` and 4000 random at `h = 16`
(identity and both `k`).* `experiments/r694_verify.py`.

**Also verified (R691, class level):** with classes `C` = fold-fibres at scale `g ≤ β` grouped by
⟨3⟩-orbits, `N_C ≡ 0 \pmod 4` and `λ_C(F) = W_C \bmod 2`, where `W_C` counts the triples whose binary
sum **carries out exactly once** — so the certificate reads a carry digit, not a cell count.

**Also verified (R697–R699, the norm form):** the phase is Hilbert 90 — `σ₃(f) = f·H` with `H = e₂+f²`
a unit forces `N(H) = ∏σ₃^i(H) ≡ 1`, whose first order is `Tr(G) ≡ 0` with `Tr = Σσ₃^i` the
orbit-sum operator. Since `(Tr g)_t = (N/|O|)λ_O(g)`, this constrains the **free** orbits (= shell 0,
κ ≥ 4) only, and `H¹(⟨3⟩,𝔽₂[ℤ/h]) = ⊕_{short}𝔽₂` by Shapiro. **Verified: the free-orbit sums of `G`
vanish on all 40 members at `h=16` and all 656 at `h=32`.**

**Refuted (R694, R699):** the class certificate is **incomplete** — no firing orbit on 6/40 at
`h = 16` and **62/656** at `h = 32`; and the conjectured phase/kill complementarity is false (firing
orbits are predominantly free, 480/304 at `h = 32`); and `F = Ẽ₃/w^h` is false (first- vs second-digit objects), so *"mod 4 at level κ = mod 2
at level κ+1"* is wrong and the wrap convention is **not** retired.

**The two-digit affine system** `[T — S002, derived + asserted zero-failure]`: with reps in `[0,h)`,
a triple lands at `c_T + h·(q_T ⊕ ℓ_T(b))` (`q_T` = the integer carry band, `b` = the sign word).
Per class: `A[s,u] = #\{T ∈ s : u ∈ T\}₂` (columns = the leave-one-out pair map, i.e. `Ψ`
elementarily), `Q_s` = carry parity, `γ_s = (c_s/2)₂`. Then **kill-failure ⟺ `A·b = γ+Q`** (affine
in the sign word) and **injective phase-descent ⟺ `A·d = Q`** — one matrix, two targets differing
by exactly `γ`, and `γ` is precisely the object whose nonvanishing refuted `F = Ẽ₃/w^h`. Unfolded,
`γ ∈ im(A)` holds for all 44 members at `h ≤ 16` but only 272/656 at `h = 32`; **after one fold γ
is gone**: `fold^j(γ) ∈ im(fold^j A)` for every member and every `j ≥ 1` `[M]`, the two targets'
fold-depths are equal member-by-member, and the kill's fold-depth spectrum `{1:16, 2:64, 4:576}`
**equals the pushdown depth spectrum verbatim** — the system is the pushdown in elementary
coordinates. Sharpened single target, measured ⟺ safety(3) on the whole known habitat:
> ### **the folded carry law**: for every phase member, `fold(Q) ∉ im(fold(A))`.
At the root (conductor 2) all depth-4 members have every column zero and a nonzero target — the
certificate degenerates to *"the wrap-count in one parity class is odd"*, a pure count `[M]`.

**The law's skeleton** `[T — S003, derived + asserted]`: (i) `A·b = Ψ(d)` — `im(A) = Ψ(V_S)`, the
identification is an identity; (ii) **the digit lemma**: on members `A·b^{(j)} = K^{(j)}` (the
carry-parity vector into digit `j`) for every `j < κ`, `K^{(0)} = 0`, and `K^{(κ)} = Q` — the
image contains the whole carry cascade except its final term, which has no digit vector because
positions have no bit `κ` (*the one-more-carry principle*); (iii) `Q = (σ₃(f̃)+f̃³+f̃Ẽ₂)/w̃^h` at
the doubled conductor; (iv) **the bottom collapse**: every conductor-2 column vanishes for every
support with `m ≡ 2 (mod 4)` (Lucas), so the root certificate is a pure count — it fires ⟺ a
**containment count** `#\{T: ΣT ⊇ h\}₂` or `#\{T: ΣT ⊇ h+1\}₂` is odd (ε is their sum, hence
weaker); (v) **the spine reduction**: on `S = D∪(D+H)`, `fold(col_u) = (σ₃+f²)(x^{πu})`,
`(σ₃+f²)(f) = 0`, distinct-cell triples vanish under folding, and `fold(Q) = R` = the middle-band
count of the base's own `2d+e` addition — the law on the spine ⟺ `R ∉ (σ₃+f²)(W)`, verified
264/264 through the reduction; (vi) `[M]` `fold(γ) ∈ span\{fold K^{(j)}\}` on all 696 members
(= `fold K^{(κ−1)}` exactly on spine and A-type) — with (ii) this implies the γ-fold lemma:
γ is itself a carry combination.

**The projection theorem** `[D — S004, symbolic; asserts in §8]`: the folded system is literally
the projected multiset's system — `fold(A) = A′`, `fold(K^{(j)}) = K′^{(j)}` (`j ≤ κ−1`, so
`fold(K^{(κ−1)}) = Q′`), `fold(γ) = γ′` — and **the h-phase ⟺ `C′` even ∧ `A′·b* = Q′`** with
`b*` the member's own top-bit word. Hence `Q′ ∈ im(A′)` on every member: **the first-order folded
carry is always absorbed, by the top bits**; the folded carry law is the *second digit layer* —
`fold(Q) = Q₂′ + Σe₂(b*|_T) + Σρ₀ℓ_T(b*)`, equivalently `fold(K^{(κ)}+K^{(κ−1)}) ∉ im(A′)`, *the
final carry increment escapes*. **Carry-absorption dichotomy**: projected (doubled-cell) states
absorb their carry `[D]`; injective states never do `[M]` — doubled cells are the only absorbers.
**The γ-fold lemma ⟺ mod-4 coherence up to signs** (`F′ ∈ im(A′)`: every member's shadow is
mod-4-flattenable); derived outright on spine shadows (`γ′ = Y = f³+σ₃f = 0`, `Q′ = 0` — the
shadow `2D` is mod-4 flat with the zero word). ~~**Dichotomy conjecture**: solvable ⟹ flattenable for multiset collision states~~ **`[X] —
refuted S006**: exhaustively true at `8→16` (331/331) but false at `16→32` (61 sampled
counterexamples, all solvable *only by multiset lifts*); with it the **multiset**-generality
γ-fold lemma falls — the γ-bridge is a **set-member** phenomenon, exactly the generality S002
measured. Correct form, `[M]` (0 violations): **the alternating lemma** — *set*-solvable ⟹
flattenable (twin-alternating lifts; = the set-member γ-fold lemma at the state). Mechanism split
`[T]` (**the twin-peel identity**, derived + verified on 1875 states):
`γ(Z) = col_i + x^{2p}·dbl(rest) + halffloor(c(rest))` — set members peel with **no dbl-debris**
(a set's twin-peel emits a column plus a halffloor only), multiset members leave debris at every
peel; the 61 violators are exactly debris-only states. The safety chain needs only set members
and is untouched.

**The two-face audit** `[D — S007, symbolic]`: every dual structure in the program is a face of
the half-turn `ι` — and `ε = 1+ι` with `ε² = 0`, exact by freeness of the action, identifies
**the pushdown as the Tate complex of the half-turn**. Exact reformulations: *the folded carry
law ⟺ `Q ∉ im(A) + im(1+ι)`*; the γ-side ⟺ `γ ∈ im(A) + im(1+ι)`. The carry parity is the
**monodromy of the double cover** (winding of the sum path); pair-freeness is a **section**;
twin-free sets are sections of pullbacks (`S ⊔ ιS = π^{-1}πS`); and **the twin law is a discrete
Borsuk–Ulam statement** — an all-even set must meet its own antipode. Three candidate genres for
the one inequality the ladder still owes (§2½.8): (a) mass-vs-conductor counting (the peel
route), (b) Tucker-type matching parity (all-evenness = a perfect matching of triples within
classes; the escape = no matching coexists with a section), (c) design-theoretic 2-rank bounds
(the measured `rank(A)` is small and structured; certificates = the cycle space of the sum
design's incidence graph).

**The turn is a gauge** `[D — S008, symbolic]`: freeing the one frozen choice (the cut of the
circle / reps `[0,n)`): on phase members `A` and `γ` turn covariantly but
**`Q(S+1) = ρ₃(Q + col_{n−1})`** — the carry's turn-anomaly is exactly one incidence column, so
**`im(A)` is precisely the span of the carry's own turn-variations** (`A` is the derivative of
the carry along the turn), the canonical object is the **carry class `[Q] ∈ coker(A)`**
(turn-invariant), and the law reads: *every variation of the carry is payable, the carry itself
is not* — `Q` is a nontrivial torsor section, safety(3) = nonvanishing of the carry class of a
pair-free word in the folded cokernel. Derives offset equivalence with its exact anomaly; the
full-turn telescope identifies the all-ones syzygy `1⃗ ∈ ker A` as **trivial holonomy**; the
additive turn lattice yields exactly the fold tower (no new certificates — the symmetry
inventory is closed); and hazard #1 (the wrap sign, three bugs) is explained as a gauge
artifact — *compare only cokernel classes*. Adds a fourth proof-space filter: candidate proofs
must be gauge-invariant under the exact anomaly.

**The founding properties, remapped** `[D — S009, symbolic]`: the ultrametric = the **periodicity
filtration of the dual** (deep functionals = folded certificates; a member's fold-depth = where
its carry class becomes visible; the root question = "when is the carry deep"); the strong
antichain = **protocol binding** (the determinant, unchanged) **plus Lucas rigidity** (mod 2,
`ζ^u ↦ (1+w)^u` and distinct Pascal rows are triangular-independent — an antipode-free set-sum is
never `≡ 0 mod 2`, = R695's pullback-depth criterion). Endgame sketch: **the generalized bottom
collapse** — derive `L_j = fold^j(im A)` in closed form at every level (S003's lemma is
`L_max = 0`; measured conductor-4: `dim ≤ 1`, 2-periodic generators); wherever `L_j` is small
the escape reduces to finitely many **Kummer parities** of the carry's folded digits; 576/656
members exit at the fully collapsed bottom, 80 need intermediate `L_j`. The injection candidates
unify: rank/dimension bounds = the antichain's quantitative face; depth–weight = the
ultrametric's inequality, so far never aimed at `Q`; Tucker/matching parity stays the one
external genre (for the 16 depth-1 members against a large image).

**The mechanism round** `[D — S011, symbolic]`: **signs are lifts** — the true gauge group is the
per-point integer lift choice, acting by `Q ↦ Q + A·b` *exactly* (no boundary term, no
relabeling, all configurations; S008's turn is its global slice) — a configuration *is* a gauge
representative of its support, every lift of a **set** support is automatically pair-free, and
safety = the defect class of a set support is never gauge-trivial; two digits suffice *because*
the gauge acts affinely through two digits. **Certificates are gauge-invariant
observables**: `L_j` is the anomaly span at level `j`, and the bottom collapse says the deepest
carry digits are exact invariants (zero gauge-derivative) — the collapse has a reason, not just
a Lucas computation. **Absorption is the transfer**: twin slots have equal columns, their
difference-bit spans a free antipode-orbit summand where Tate vanishes — the transfer kills the
class; a set support has no orbit and no transfer. **The germ is `i² = −1`**: the antipode lifts
only to quarter-turns — the extension is nonsplit already over the 2-torsion subgroup, and the
carry cocycle, `w₁`, one-more-carry, and the digit layers are this one fact propagated through
the tree. Exit theorem in mechanism form `[C]`: *on a transfer-free support satisfying the
phase, the classifying structure does not factor through a free antipode-module.*

**The three threes** `[D — S012, symbolic]`: the **ternary vector is the section side of the
deck character** (alphabet = basepoint ∪ deck-torsor ⊗ sign — the reason behind THE_PROOF's
"a configuration is its value's ternary coordinates"), **±i is the same character's nonsplit
extension** (the H² side), and the kill class is their pairing. The program's three "3"s are
separate mechanisms: alphabet `3 = 1 + |deck|`; tripling `3 = 1 + 2` = the generator of the
deck's complement (`(ℤ/2^κ)^× = ⟨−1⟩×⟨3⟩` — σ₃ *is* Galois-minus-the-sign, the reason the
sampler has no sign entropy); record `3` = the first **twisted nonlinear** record, since
`e_j(−U) = (−1)^j e_j(U)` splits the ladder — even records descend to the base, odd records are
sections of the deck's sign line bundle, `e₁` is the linear one, `e₃` the first with quadratic
gauge self-interaction. Forward lead `[D]`: **the kill class is the Bockstein of the phase
class** along `0 → ℤ/2 → ℤ/4 → ℤ/2 → 0` in the gauge complex — the exit = a nonvanishing
Bockstein; develop the `Sq¹`-calculus of the defect (derivation + Leibniz + `Sq¹∘Sq¹ = 0`)
as the replacement for digit-carry bookkeeping.

**The Sq¹ calculus** `[D — S013, symbolic]`: digit rules — `digit₁(x+y) = x₁+y₁+x₀y₀` (additivity
defect = cup), `digit₁(xy) = x₀y₁+x₁y₀+μ(x₀,y₀)` (`μ` = the multiplication cocycle, the algebra
avatar of `i²=−1`). Consequences: **two digits suffice = `Sq¹∘Sq¹ = 0`** (the banked reduction's
one-symbol reason); the kill class = `μ` **evaluated along the phase equation** (S011's
factorization chain, arrows named); **`β(εx) = ε(βx) + x·ιx`** — the fold and the digit-raise
commute exactly up to the **deck norm**, the structural content of R692's refutation, with the
lead *γ = the norm term of the phase data* (explains γ-folds-away and γ-on-sets in one formula).
**Verdict `[D]`: the exit invariant is quadratic (Arf-type)** — `γ, Q` are `e₂`-refinements, so
every linear certificate family (ε, orbit sums, classes, norms — the whole measured-partial arc)
was a linear probe of a quadratic invariant and is *structurally* condemned to partiality; the
rank test is complete because coset-membership is quadratic-complete; the Tucker genre is Arf's
combinatorial face. Open task, sharply posed: exhibit the symplectic space + quadratic
refinement whose **Arf invariant is the exit bit**, starting on the bottom front.

**The four instruments in the new frame** `[D — S014, symbolic]`: certificates are **up-set
evaluations** in the Boolean lattice (co-ANF); the defect's gauge-ANF degree ladder is
0/affine/stop (`Sq¹²=0`) while **the detector is quadratic — one degree above anything the
defect reaches**; ring depth = lattice rank (zeta duals). **The norm-of-a-section formula**: on
a member `Ẽ₃ = ε(Y)` for a half-cloud section `Y`, and by the commutator **the kill class
`= N(Y) = Y·ιY` modulo folded coboundaries** — γ's phenomenology derived (a norm dies under one
more fold; the transfer acts on `N`); gap: the exact quotient ideal to pin. **The Arf datum**:
`V` = phase configurations under `Δ` mod flats, `B` = the mixed-triple pairing (polar form of
the kill bit — bilinear on the phase stratum by the digit rules), *alternating by the twist,
nondegenerate by the strong antichain* — the one determinant positioned as `B`'s Gram — and
`q` = the kill bit as `B`'s quadratic refinement: **the exit theorem = `q ≡ 1` on the pair-free
classes**; the antichain is what makes the exit a well-posed invariant question.

**The final shape** `[D — S015, symbolic]`: **TIV's elementary avatar is `p ∣ N(Y)`** — THE_PROOF's
per-prime item ("does p divide the norm of a flat-ish ternary vector") and the S-lane's kill
class (`N(Y)`, the deck norm of a half-cloud section; section-in-sign-character = ternary vector)
are statements about the **same integer**, met from the two sides of the program. The freedom is
**transverse**: the extension never splits in any characteristic, the antichain's determinant is
nonzero mod every odd `p`, the transfer is `𝔽₂[ι]`-module theory — reduction mod `p` touches
only the value, so the 2-adic gauge and the p-collapse are independent, deriving the banked
"TIV is invisible to everything above". Final theorem shape: **Theorem A** (characteristic-free
mechanism: the invariant is nonzero with pinned 2-adic shape; inputs = nonsplitness,
transfer-freeness, nondegeneracy; counting/censuses/families forbidden as inputs) +
**Theorem B** (the freedom: over `𝔽_p`, safety ⟺ `p ∤` the invariant; the attack = engineering
divisibility; `δ*` = where it fits the budget). The protocol splits identically (binding = A per
node; the deployed certificate = B per node). All computation in S001–S014 is scaffolding to be
absent from the final text; the open core is the exit with an explicit inputs list and a freedom
list of size one.

**The Arf program's three lemmas** `[D — S016, symbolic]`: Arf-the-number cannot see a subset
(`q` takes both values on any positive-dimensional symplectic space), so the exit factors
through **structure**: (1) *radical lemma* (antichain): `rad(B) =` the flat classes — the datum
is well-posed, no characteristic defect; (2) *hyperbolic lemma* (transfer): twin-moves generate
a `q`-split summand (the alternating lemma and spine `F′ = 0` are its measured shadows) —
pair-free classes lie in a coset of the transfer-free core; (3) *isotropy lemma* (twist):
pair-free differences are mutually isotropic — the mixed cloud of two sections is `ι`-paired —
so `q` is **affine-linear on the pair-free coset**. Then **exit ⟺ one germ evaluation
(`q(x₀) = 1`, nonsplitness read once at the mass-6 basepoint) + one linear identity
(`ℓ ≡ 0` on pair-free differences)**. Formal repairs owned: alternation is formal (not "by the
twist"); the symplectic quotient is by radical flats only. Backlog §8.16: the five structure
tests (radical = flats; twin-splitness; isotropy; affine-linearity; the basepoint), each cheap
and each cleanly falsifying one lemma.

**The simple chain** `[D — S018, symbolic]`: twin-free ⟹ mass ≤ n/2, and the **maximal twin-free
sets are the horizon configurations — the twin law's extreme case is the banked horizon theorem
`[T]`**: the twin law *is* the horizon theorem below the horizon. The chain shortens to: frame
`[T]` → γ = the norm term, dying at one fold (`[D]`, the S014 quotient joint) → **one
combinatorial statement**: the twin law at every conductor = *generalize the horizon argument
(negation involution + Lucas) from the all-ones word to arbitrary support words* → Theorem B
(TIV). The three inputs sit exactly once each: nonsplitness = why the carry exists;
transfer-freeness = why a twin is the only absorber; nondegeneracy = the Lucas engine of the
horizon argument itself. **The Arf program (S016–S017) is demoted to fallback scaffolding.**
Spec for the generalization: one parity forced by one free involution on one triple cloud, with
the tower (self-similarity, transport, pigeonhole) as sub-tools — the Borsuk–Ulam face in final
position.

**The ring-internal induction** `[D — S019, symbolic]`: the BU/Tucker/matching language is
**demoted to dictionary** (drift — intuition, never method); legal moves are ring maps (`ι, σ₃`,
Frobenius), ring identities (digits, `ε_1`, co-ANF, the twin-peel `[T]`), and the fold — the
horizon proof is already ring-internal, so the generalization must only resemble its base case.
**The double induction** (conductor + mass): a minimal criminal's shadow is a set (twins =
shadow doubled-cells) and all-even; if the shadow is twin-free it is a smaller criminal —
**minimality removes the featureless self-similar branch for free**; else the shadow has a twin,
the criminal has a quarter-pair, the double shadow is a multiset, and the surviving branch lives
**where the absorbers exist** (peel + transfer + solved first order available). Base cases all
banked: the horizon `[T]` (the anchor and the template), masses ≤ 2, `ε_1`-killed masses, small
transients. Repositioned core `[C]`: shadow-twin + absorption identities ⟹ contradiction one
level up.

**The vocabulary purge and the three-condition core** `[D — S022, symbolic]`: Witt = the 2-adic
digit structure under its classical name (not combinatorics), but the decomposed forms were
count-contaminated at the presentation level — renamed in-frame (Witt layer → digit/band;
Sq¹ → the digit-raise `β`) and every statement-level object re-based to ring form
(`F = D/2`; `Q = Ẽ₃/w̃^n`; `im A = Ψ(V)`; twins/alternating = lattice meets/containments).
**The core, final ring+lattice form — one indicator `f` at conductor `2n`:**
`σ₃(f) + f³ + f·Ẽ₂(f) = 0` (the cube equation) ∧ `f ∧ shift_n(f) = 0` (twin-free) ∧
`f ∧ (shift_{n/2}(f) ∨ shift_{3n/2}(f)) ≠ 0` (a quarter-pair, free by minimality) — **no such
`f`**. The handle: the quarter-pair puts mass in the `(w^{n/2})`-band where the cube equation's
convolution couples shifts at ruler depth `n/2`, against the twin-free vanishing meet at depth
`n` — two adjacent bands, one equation, the ruler between them.

**The cryptographic mirror** `[D — S034, symbolic]`: the hash/signature schemes over smooth
domains (SWIFFT, Falcon, Dilithium, WOTS) live in exactly our rings, and the map is exact —
**encoding vs hash is the splitting of the prime**: at odd `p ≡ 1 (2n)` the ring splits
completely (NTT) and the invariant's question decomposes into per-slot collisions (compression
regime; the spread numerals are slot-collision engineering; only `δ*` arithmetic survives); at
`p = 2`, total ramification = one indivisible slot (injective regime; collisions must not
exist) — Theorem A/B = the two splitting regimes, and TIV is the **vanishing-slot problem** of
ideal-lattice hashes (importing the worst-case-vs-structured caveat already fenced in
THE_PROOF). **The sign word is a one-time key**: the phase spends it (the solved first order =
the revealed key material), the kill asks a spent key to sign again — one-time-ness =
the gauge budget = one-more-carry; twins are the key-reuse anomaly (a doubled cell is a second
key share). Degree separation (Poseidon-style) = the quadratic verdict, met as a theorem. The
exit in crypto terms: *the protocol never becomes a hash at the ramified place.*

**The mirror decomposition** `[D — S033, symbolic]`: for twin-free `S` the complement splits
canonically — **`R = ι′S ⊔ π^{-1}(E₀)`**, the mirror (half-shift) plus the empty pullback — and
the decomposition *exists exactly because* `S` is twin-free: **the first move that consumes (T)
instead of forgetting it** (the forgetting no-go circumvented, not violated). Substituting: the
mirror's triples die by the all-even hypothesis itself (`t(ι′S) = c(S)`-shifted `≡ 0`); the
mirror's adder is the cube defect (`D(ι′S) = (f³+σ₃f)`-shifted); the pullback terms have
spine-type avatars in `E₀` = the shadow's complement; cross terms structured. Combined with the
cube equation: **`f·∂f ≡ Φ(πS)`** — the criminal's pair-cloud convolution equals a closed-form
functional of its own shadow — the first genuinely (T)-aware system. Owed: exact coefficients +
asserts (the S024/S025 discipline). S034: does the shadow-forced pair-cloud rigidity, run
against the sieve and the strict shadow-mass gaps, leave any room?

**The descent, run honestly** `[D — S032, symbolic]`: the naive double complement is circular
(owned); the pair-sum of the complement equation reassembles to **coherence** — the equation
passes its structural audit, and fold-shaped moves extract nothing more (the forgetting no-go
confirmed); the top-mass kill (full-shadow ⟹ horizon contradiction, closing every
bijective-shadow mass) is **true but sieve-empty** — banked as a second independent proof of a
sieve consequence, caught before being claimed as coverage. Survives: **the section
choice-function lemma** — a section's `D`- and `t`-parity vectors have exactly one odd entry per
class-pair (the half-group totals are odd by the horizon engine; the sign word selects the
side), so in `R = T₀ ⊔ R₁` the transversal's contribution is maximally rigid and the equation
becomes *choice function + small-set perturbation*. Open masses: `m ≡ 2 (4)`,
`6 ≤ m ≤ n/2 − 2`, strict shadow-mass gaps at every level.

**The horizon re-derived and the complement equation** `[D — S031, symbolic]`: the horizon's
engine is **transitivity + all-ones Lucas** (all class counts of the full support equal
`C(n−1,j−1)/j`, odd for odd `j` since `n−1 = 11⋯1` — the "negation involution" was bookkeeping);
stabilizer ladder: full = horizon (closed), partial = spine (descends), trivial = the open
stratum. Anchoring at the horizon by inclusion–exclusion with full-group closed forms:
**`c_s(S) ≡ 1 + r + P_s + [3^{-1}s ∈ R] + C(r,2) + D_s(R) + t_s(R)`** (`R` = the complement,
`D` = its (2,1)-adder) — extends R677's chart to the full system, spot-verified on a census
member. **The twin law ⟺ this system has no transversal-containing solution `R`** (dense,
`r ≥ n/2`) — one explicit equation anchored at a proved extreme; next: the **double-complement
descent** (expand `D, t` of dense `R = ℤ/n∖R′` by the same closed forms — twin-freeness
re-enters self-similarly at the small end).

**The triage and the third involution** `[D — S030, symbolic]`: Route 4 → **the twin-halving
lemma** (a twin's swap translates solutions by the explicit deep `δ = (1+x^{n/2})(x^b∂g+x^{3b})`;
a certificate pairing oddly with `δ` halves the solution space) — demoted to lemma-supplier;
Route 2a → the exact layer reduces to *matching-forcing* (a shared-pair match forces a twin) —
folds into the main engine, not free; **Route 2b dead** (no absorbers ⟹ mod-4 flatness would be
unstable, not self-extending; the ruler quantizes operator gains only). Attempt 1 caught the
**third involution**: `σ_{n+1}` is *diagonal* (`ζ^s ↦ (−1)^sζ^s` — position-parity splitting, a
new instrument); the set-negation is the shift; the inventory is `{ι` (shift/gauge-flip),
`σ_{n+1}` (Galois diagonal), `κ` (quarter, `κ²=ι`)`}`. **Route 1's corrected first step:
re-derive the banked horizon theorem inside the S-frame** — identify which involution/composite
its pairing uses on the all-ones word — then generalize.

**Five routes for the exit** `[D — S029, symbolic]`, ordered: (1) **ν-equivariance at mod 4** —
generalize the horizon proof (the only all-conductor closure): the invariant is the ν-odd part;
fixed locus Lucas-rigid; twin-freeness controls the orbits; (2) **the exact-layer squeeze** —
(a) prove the *exact* twin law from the vanishing-sum theorem (likely quick, valuable alone),
(b) assess whether ruler-quantization forbids depth profiles between one digit and all digits
(risk: (b) may be false); (3) **the up-set/Kummer ladder** — derive the up-set product rule
(coalgebra up to carries), run `k = 3n/2`; (4) **the two-ruler squeeze** — the twin-column
identity between depths `n/2` and `n`; (5) **the transport closure** — the anchor-law template
(boundary-block extraction, a computed round). Recommendation: 2(a) immediately, then Route 1
as the main line, 3 as the mechanical fallback.

**Safety is TIV at the ramified prime** `[D — S028, symbolic; corrects S015 §1's object]`: the
invariant is **`e₃(U)` itself** (`A(𝔠)`, the anti-periodized count vector — no norm formula
needed): safety(3) = `4 ∤ A(𝔠)` given the phase; TIV = `p ∤` its values — **one divisibility
family, `q ∈ {4} ∪ {named primes}`**. The asymmetry is ramification: 2 is totally ramified in a
smooth domain (the defining property and the hard prime are the same fact), odd `p` is
transverse — so the `q = 4` member carries all structure and difficulty, the odd members are
finite checks. **No discharge**: by the forgetting no-go, the 2-adic core cannot be reduced to a
finite TIV-type check without the completeness-shaped boundary theorem — *the exit is the one
non-TIV content of the program*. The two faces are provably independent (A never touches `p`,
B never touches the mechanism); the paper structure is fixed.

**Attempt 1, by contradiction** `[D — S027, symbolic]`: does not close; banked: **the
twin-column identity** `col_b + col_{b+n/2} = (1+x^{n/2})(x^b∂g + x^{3b})` — twin columns
differ only at depth ≥ `n/2` (shallow functionals cannot separate them); **the forgetting
no-go** — every ring reduction loses twin-freeness, so *no composition of ring reductions can
prove the twin law* (the S023 null, the norm vacuity, and support-onliness unified as one
meta-theorem); **the frontier**: the only untried digit-0 instruments are the **multi-bit
up-set functionals** `d_k` (proper lattice certificates; `d_k` of a convolution is a Kummer
object, `d_k(σ₃f)` the ⟨3⟩-lattice action), first target `k = 3n/2` — the smallest `k` seeing
the twin and quarter scales together.

**Pascal is the tensor power of one merge** `[D — S026, symbolic]`: the digit transform =
`[[1,0],[1,1]]^{⊗κ}` (Lucas) — triangularity is per-level, the ultrametric is the induced
filtration, the antichain mod 2 = invertibility of a tensor product of invertibles. **Digits are
the Merkle transcript** (`d_k` = subtree aggregation along path `k`; the trace = the digits).
**Why the two digits differ**: digit 0 = the tree's *values* (the merge is linearly invertible —
the phase theory is complete), digit 1 = the tree's *meets* (`a ∧ b`, the carry of one merge —
the single nonlinearity; the root's meet has no absorber above: one-more-carry as tree
geometry). **The meet-sum formula**: `digit₁(Σ bits) = Σ_{nodes}(left₀ ∧ right₀)`,
tree-independent — **the kill class is a Merkle sum of meets, one per merge of the build**
(assert owed vs the R700 expansion). Open statement in meet language: *the per-node meets of a
pair-free cloud cannot be gauge-summed to zero at every class*, root meet as pivot.

**The Hadamard correction** `[X/P — S025, symbolic; corrects S013 §3, S014 §2, S024 §§2–3]`:
`digit₁(x+y) = x₁+y₁+x₀ ∧ y₀` — the cross term is the **meet**; the commutator is the
**meet-norm** `g ∧ x^h g`, zero on sections; hence **`F = fold(D)`**, the fold of the
count-excess digit — no norm term, no single indicator. Standing closed form:
**`F = fold(digit₁(E₁E₂ + E₁³ + 3σ₃E₁))`** (the R700 identity's second digit, expanded into
μ-convolution-carries + Hadamard corrections — multi-term, every term a named ring object);
safety = this `F ∉` the gauge image, one membership. Section-independence survives
(`fold∘ε ≡ 0`); the next simplification must come from structure in the μ-terms, not a shortcut.

**The bottleneck dissolves** `[D — S024, symbolic; §§2–3 retracted S025, §1 stands]`: **two decks** — the shift `ι = x^n·` (a
module map; twins) vs the negation `ν = σ_{n+1}` (the ring involution; signs) — were conflated;
correcting this, `N(Y) = x^n·Y²` and a section change adds `x^n(εZ)² = 0`: **the norm is
absolutely section-independent (Frobenius + `ε² = 0`), the S014 quotient ideal is zero, the
promoted bottleneck closes.** `Y²` depends only on the cloud, so **the kill class has a closed
form: `F ≡ x^n·Y²` (mod the visibility quotient) — the shifted Frobenius half of the triple
cloud, a 0/1 indicator**; `[β,ε](g) = x^n g²` re-verified in the module reading. **The simpler
approach**: safety ⟺ *one indicator avoids one subspace* — triangularity territory, no Arf, no
induction, no fronts in the statement; TIV = `p` dividing the integral half-square's values.
Owed: the clean end-to-end re-derivation of `kill ≡ x^nY²` + machine assert; the exact
visibility quotient (the one remaining joint); then the triangularity attack.

**The ε-decomposition null** `[D — S023, symbolic; owned]`: the mod-2 analysis of the cube
equation across `ι` runs cleanly (`Ẽ₃(P) = ε(f·∂(ιf))`; avatar identities) and **collapses into
coherence, structurally**: elements of `im(ε)` are determined by their avatars and every avatar
computation factors through the fold ring map — *any* digit-0 analysis across `ι` can only
recover the shadow. Third independent confirmation of the two-digit architecture, and the
ring-internal reason the R-lane's mod-2 reformulations cost nothing. New small identity:
**`π(f·ιf) = f_Z²`** — the deck norm's mod-2 avatar is the shadow's Frobenius square; the
norm's *second digit* is the first non-tautological object. **Bottleneck promoted**: all live
threads (the ring-internal induction, the second-digit ε-decomposition, the Arf fallback) pass
through **pinning the quotient ideal of `kill = N(Y)`** (S014's flagged gap) — a finite piece
of chain-ring algebra, the lane's single next target.

**The cleaned merge** `[D — S021, symbolic; corrects S020 §3]`: the shadow tower is canonical —
no splice WLOG (§9 row). Tower-free final form of the core: **no twinned all-even set is
solvable**; folding the solved equation, ⟺ **the Witt escape**:
`\mathrm{Witt}(c^*) = Q₂′ + Σe₂(c^*|_T) + Σρ₀ℓ_T(c^*) ∉ im(A_W)` for a doubled-cell state `W`
with an **alternating** solver `c*` (the alternating lemma is its measured γ-companion; the
spine stratum is S003's `R ∉ (σ₃+f²)W`, a `[T]`-reduction). Ceiling noted: counts are bounded,
so absorbing every Witt layer = exact `h`-periodicity — the two-digit reduction is where the
finite information stops, no ladder shortcut in either direction.

**The chain characterization and the splice** `[D — S020, symbolic; §3's WLOG retracted S021]`: a criminal ⟺ a
**fully-solvable decode chain** (every state a collision, every lift word solving `A·b = Q`
levelwise — S004 assembled; the lift words are the trace, decode is unit division, unique) with
an **injective top letter**. With minimality, the twin law localizes to **one merge**: *the top
letter of a fully-solvable chain cannot be injective*. **The splice move** (Merkle binding as a
proof tool): chains agreeing below a level exchange tops — validity below untouched — so WLOG
the lower tower is a structured representative (anchor-law strata, spine, branch A) wherever
the splice class meets them: the impossibility may be proved over classified terrain and
transported back. Final core `[C]`: the lower tower pays first order everywhere; the injective
top brings no absorber; the last merge's second-layer bill has nothing to draw on —
one-more-carry, localized to a single merge with an explicit tool list (solved first order,
twin-peel at the state, transfer at its twin, gauge/anomaly).

**S017's execution** `[D — symbolic]`: the datum is a **relative** quadratic refinement (the
phase stratum is not Δ-closed; the polar identity carries explicit digit-0 cups that die on the
phase locus — construction finished); **the cross-pair case is closed** (a point of one member
antipodal to a point of the other is a twin of the union — free `ι`-orbit, absorbed by the
transfer into the hyperbolic summand: the isotropy lemma reduces to the cross-pair-free case);
**the mixed cloud expands** as `B(S,S′) = γ₂(S)·f′ + γ₂(S′)·f + μ`-shift-coincidences (all
column-shaped) — isotropy = *one gauge-membership of three named terms*; **the radical lemma's
route**: `B(x,\{c\})` is the pair-digit of `x` read at `c` — a column — so radical ⟹ pair-digit
⊥ every position ⟹ (triangularity) zero ⟹ `F` pure gauge ⟹ flat, with two flagged gaps
(off-phase cups; the Leibniz-completeness inference). Asserts appended to §8.16.

**The twin law** `[D — S005, symbolic]`: layer 0 in final form — no-injective-descent ⟺ **every
all-even set contains a top-bit twin pair `{a, a+n/2}`** ⟺ `σ₃(f) = f³ + f·∂(f)` (`∂` = the
convolution-square carry, full group ring) has no twin-free solutions; the spine equation is the
carry-free case. `γ(Z) = fold(γ̂)` and every solvable state is a shadow, so **(Dich)ₙ ⟺
(γ-lemma)₂ₙ for multiset members** — one levelwise statement, *second-layer coherence*.
(L1) is transport-coherent, holds on the whole classified menu (LTE: `3^{2^{ν−3}} ≡ 1+n/2`, so
every full odd ⟨3⟩-orbit is half-turn closed) hence follows from completeness and must be
attacked family-free; pigeonhole gives "a twin eventually", (L1) is "a twin immediately".
Mechanism complete as a picture: **the decode tree needs a twin at every node** (only twins
absorb carries); pair-freeness bans the twin at the root — layers 0 and 1 are "injectivity is
sterile" at consecutive digit layers of one equation.

**The school's vocabulary** `[T — S036, standard facts]`: in Turyn/Schmidt terms (litrev §8),
"safety is TIV at the ramified prime" (S028) = **`t = 2` is self-conjugate mod `2^{κ+1}`** —
automatic (`m_t = 1`; `2` totally ramified, `(2) = 𝔮^h`, `𝔮 = (1−ζ)` unique and Galois-fixed).
The two-digit reduction is the specialisation of **Turyn's corollary** (`AĀ ≡ 0 mod t^{2b}`,
`t` self-conjugate ⟹ `A ≡ 0 mod t^b`) — cite the template, claim the specialisation. **The
collision lattice is orthogonal**: in the coefficient embedding of `R = ℤ[x]/(x^{2^κ}+1)` (the
SWIFFT/NTRU ring), `𝔮^{2h} = (4) = 4ℤ^h`, so kill-failure ⟺ `(M_s − M_{s+h})_s ∈ 4ℤ^h` —
safety(3) is a **ternary-SIS instance at modulus 4 with an exactly-known lattice** (`λ₁ = 4`,
`[R:𝔮^j] = 2^j`, tower `𝔮^{a+h} = 2𝔮^a`). Degeneration fence: **at a totally ramified prime
Turyn's corollary is an identity** (`v(σA) = v(A)` for all `σ` ⟹ `v(AĀ) = 2v(A)` free) — the
school's leverage is the *known rational value* of `AĀ` from the difference-set equation, which
we lack; the missing "support-hypothesis field descent" (litrev) must therefore produce a
**rational-integer functional of the configuration whose 2-valuation pair-freeness controls**.
(`notes/PRIZE_PROOF_S036_20260830.md`; stubs: `refs/lit/turyn1965_schmidt1999_school_stubs.txt`.)

**The valuation ledger and the merge norm** `[P/M — S037, smoke-verified h=8,16]`: with
`g(z) = ∏(z − ζ^{t_i})` and the root-merge split `g(z) = A(z²) + zB(z²)`, the fold polynomial
is the **merge norm**: `g(z)g(−z) = ±(A² − wB²) = ±ḡ(w)`; **pair-free ⟺ `A² − wB²` squarefree
⟺ `Res(g(z), g(−z)) ≠ 0`** — the support hypothesis *is* a norm-form nonvanishing (the
AĀ-substitute the litrev asked for), and the mirror decomposition is its factorization
`z^N − 1 = ±g(z)g(−z)E(z²)`. Exact ledger (`E_i = Σ_{j≠i} 2^{v₂(d_{ij})}` the row ruler mass):
`v(g′(u_i)) = E_i`; `v(disc g) = E = ΣE_i`; `v(disc ḡ) = 2E` and `v(Res) = mh + E`, **finite
iff (T)** — pair-freeness pins them exactly (and caps every ruler term at `h/2`). **Ledger
inequality**: `min_j[h·v₂(m−j) + v(e_j)] ≤ E_i` for every point; on the mass sieve the cap
bites on the odd records. **Shallow-point theorem** `[P]`: a pair-free configuration with any
point of row mass `E_i < h` has `min_{j odd} v(e_j) ≤ E_i` — a whole-ladder criminal must be
**ruler-deep at every point**. Open residue, named: the **realization lemma** — which monomials
of `R(e₁,…,e_m) = Res(g, g(−z))` realize `mh + E`, and on which strata realization requires
`e₃` (kill-failure forces the min into the `e₃`-free truncation; a stratum where that
truncation is deeper than `mh + E` is an exit stratum).
(`notes/PRIZE_PROOF_S037_20260830.md`, `experiments/s037_ledger_smoke.py`.)
Standard-facts citations (litrev): Washington (ramification, cyclotomic fields), Holte (the
carry cocycle), Isaksen (2-adic digit calculus), Lam–Leung cite-not-derive.

**The ledger on the censuses** `[M — S038, zero failures]`: ledger inequality, shallow-point
cap, and `v(Res) = mh + E` verified on all 700 members. **Ruler-deep-everywhere counts the
growth law's base layer**: 4/4, **24**/40, **240**/656 — exactly the `2⁰`-stratum sizes of
`40 = 24·2⁰ + 4·2²`, `656 = 240·2⁰ + 104·2²` (membership-level check owed) — the first
candidate bridge between the difference side (ruler) and the sum side (census). **The global
realization route is null at mass 6**: in all 12 tested members the `e₃`-free truncation of
`R` carries the min (`v(R|_{e₃→0}) ≤ mh+E`) — exit strata, if any, are not at small mass;
the sharper instrument is the **row-realization profile** (per-point rows carry `e₃` with unit
coefficient; a point whose row min needs `j = 3` caps `v(e₃) = E_i` pointwise — owed).
**Clustering bound** `[P]`: every point of a whole-ladder criminal has a partner at
`v₂(d) ≥ κ − ⌊log₂(m−1)⌋`; at mass 6: ≤ 3 classes mod `h/4`, all of size ≥ 2, every
conductor. **`d((w^i)) = 2` for all `i ≤ 2^{κ−1}`** `[T — two lines]`: proper ideals contain
no monomials; `w^{2^a} = 1+x^{2^a}` has weight 2 — Hamming distance is blind to the lower
half of the depth filtration (the quadratic verdict's external face; doubling recursion
above `2^{κ−1}`). (`notes/PRIZE_PROOF_S038_20260830.md`, `experiments/s038_ledger_census.py`.)

---

## 2. THE NODE — one merge, one modulus `[T]`

**Statement.** `Rigidity(h) ⟺ MERGE(h/2)`: with `S = 2A ⊔ (2B+1)`, the phase at conductor `h` is
equivalent to the **node system** at `h/2`

> `(I) e₃(A) = x·e₁(A)e₂(B)`   `(II) x·e₃(B) = e₁(B)e₂(A)`

and the split is a bijection (node injectivity: `{1,x}` is a basis over the smaller ring), so the
merge creates nothing. One modulus at every level ⟹ level induction is free.

**The lift form** `[D]`: revealing one address bit per point, with `d` the new-bit vector,

> `e₃(S) = w^{g}·( C + Ψ(d) )`,  `C` = the middle-band wrap carry `= (e₃⁺ − e₃⁻)/2 mod 2`

— the fine phase **=** the coarse phase **+ exactly one equation** in the ideal `(w^g)`. This is
the AIR quotient trick; iterating it is the digit expansion of `e₃` along the tree.

*Canonical:* R638 (cross-carry, proved + verified on all 656) and R675 (lift form).
*Re-derivations (six):* R586 (merge frame), R593 (one-fold induction), R607/R608 (addresses = merge
history; carry form of the transfer lemma), R637 (layer-3 parity split), R639 (**"third derivation
of B170/B172's terminal system"** — the commit says so), R654 (`e_j = P² + xQ²`), R673 ((EX), the
carry-free elimination). *Verification:* R673 — (I), (II) and (EX) exact on all 656 census children.

**The fiber law and the merge census** (S001 — the S lane, `notes/PRIZE_PROOF_S001_20260829.md`):
`Ψ` is 𝔽₂-linear in `d` (char 2), so the member lifts over a coarse multiset state form **∅ or a
coset** `[T at the 8→16 merge, exhaustive; P general]`. Measured there: only **28 of 627** coarse
multiset collisions are solvable, every solvable fiber is the **full cube** (unique-or-free), and
`|census(16)| = 40 = 24·2⁰ + 4·2²` with the 24 = the Gaussian/pullback stratum and the 4 = branch A
— the taxonomy re-derived from the merge alone. **No-injective-descent** `[M]`: every member's
coarser shadow has a doubled cell — injective states are sterile, 4/4 at `8→16` and 40/40 at
`16→32` (R675's prediction made universal; strictly ahead of the partial `ε` certificate).
**S002 completed the `16→32` merge**: all `3^{16}` coarse states → 133,639 collisions → **344
solvable** → `Σ 2^{dim} = 656`, the census reconstructed through the tree. Alphabet: the spine
(240 unique lifts), the A-letter (40 states, full cubes), the **C-letter** (64 states, 5 doubled +
4 free cells, fiber dim 2 — the first **proper cosets**; kernels = two joint flip-pairs, one
antipodal; `64·4 = 256` = branch C). Injective sterility exhaustive over all states at both
merges, and 0/656 at `32→64` over the member targets.

## 2½. STRUCTURAL FACTS — what constrains any proof

These are not steps of the argument; they are properties of the problem that decide what *kind* of
argument can work. Several were paid for with failed rounds.

1. **Coherence — "failure never descends"** `[T]`. A collision projects to a collision (as a
   multiset) at every coarser conductor. So solutions are **paths** down the tower, the coarse gate
   is a *complete* filter, and proving at the smallest object is licensed rather than approximate.
2. **Binding** `[T]`. The merge determines its children (preimage rigidity: full targets are
   unique-or-empty); addresses **are** the merge history — nothing assigns them independently.
3. **Products are transparent** `[T]`. Only sums can die (Eisenstein): the first mortal sum is the
   rung-3 seam, which closes rungs `1, 2, m` in-frame.
4. **A shared prefix is free** `[T]`. Single-ball configurations reduce to a smaller conductor;
   there are no deep siblings.
5. **Zero entropy ⟹ classification** `[T]`. The ⟨3⟩ sampler has no entropy and batching is
   provably unavailable, so soundness cannot be amplified. **The proof must be an enumeration** —
   that is a theorem about the setting, not an apology for the method.
6. **Three proof-space filters.** Any candidate proof must pass: **Galois equivariance** (offset
   equivalence); **the consistency theorem** — *identities pin but never refute*, so a derivation
   that only re-expresses the equation can never close it; **matchability parity**.
7. **TieMin depth** `[T]`. `v = 2·min + [tie]` — ties cost exactly one step; all opacity is the
   2-divisibility of integer coordinates.
8. **The digit ladder is a decision procedure, not a proof** `[T]`. It is exact but circular: its
   termination is equivalent to the theorem, so **one inequality must be injected from outside**.
   Both executioners do exactly that — exact LTE at 2, and the ε / orbit-sum obstruction.


---

## 3. THE OPERATOR `Ψ` — one object, four names

**Canonical form** `[T — S039, j = 3,5,7,9, zero failures]`: `Ψ_j = Σ_{l=1}^{j} e_{j−l}·σ_l`, `σ_l(d) = d(y^l)`, equal to the leave-one-out form **on words supported on `S`** (the operator's domain — off-support inputs break the alias, by design).
At `j = 3`: `Ψ(d) = σ₃(d) + e₁d² + e₂d`.

**Aliases — all one object:** the **mod-4 kill operator** (R655) · the **leave-one-out pair map**
`d ↦ Σ_p d_p y^p e₂(S∖p)` (R660) · the **lifting operator** for the support tower (R674) · the
**census row generator** used by the `j = 3,5,7,9` harnesses since R638. The general formula
reproduces the banked `j=5` row verbatim — a free cross-check across the whole arc.

**Splitting form** `[T — S039]`: `Ψ(e₁(T)) = e₃(T) + e₁(T)e₂(S∖T)` for **every** split; the second
expression `e₃(S∖T) + e₂(T)e₁(S∖T)` differs from it by exactly `Ẽ₃(S)` (verified: their sum is
`e₃(S)` always), so the chained equality holds **on phase members** — the same bracket as the
cross-carry system, since both come from splitting a set and counting triples.

**Contraction** `[T — S039; formula corrected]`: the extreme terms `σ_j(d)` and `e_{j−1}d` tie and
cancel iff `ε(e_{j−1}) = 1` iff `C(m,j−1)` odd; at `j=3` the phase law plus the banked mass sieve
give `m ≡ 2 (mod 4)` — the mass of **every** census member ever found — so `e₂` is a unit and

> `v(Ψ(d)) ≥ v(d) + 1` — **Ψ strictly deepens**, with gain
> `≥ min{ v(c(u)), 2^{v₂(v(d))}, v(e₂+1), v(e₁)+v(d) }`, **equality whenever the min is
> uniquely attained** (ties may cascade deeper — the ultrametric law; ~71% equality measured).
> *Corrected (S039): the fourth term is `v(e₁)+v(d)` — the `e₁d²` term gains `v(e₁)+v(d)`
> over `v(d)`; the old transcription `v(e₁)` was the `v(d)=0` normalization.*

*This is R664's precision-window ledger, derived from the operator instead of assembled per family.*

**The unit equation and the ruler law** `[T]`. `σ₃(w) = w·τ` with `τ = 1+x+x²`, so
`Λ(f) := σ₃(f)/f = τ^{v(f)}·σ₃(u)/u` is **always a unit** (σ₃ preserves depth), and
> `v(τ^d − 1) = 2^{v₂(d)}` — **the coboundary digit law**, the ruler.

This is the depth stamp in the gain formula above, and the reason every reachable depth is a
2-power: the operator can only step by ruler amounts.

**Flow** `[M]`: under folding `e₁ → 0`, `e₂ → 1`, so `Ψ ⟶ σ₃ + 1 = c`, the ⟨3⟩-coboundary — one
fixed point for every family.

*Provenance:* R633 (collapse to rank two), R655, R657 (digit ladder), R660 (Artin–Schreier kernel,
valuation dichotomy, codim ≥ 2), R674, R676.

---

## 4. DIGIT 0 — THE PHASE, AND ITS SOLUTION SET

**The equation.** One `j`-parametric law `[T]`:
`e_j = Σ_{i=1}^{j} e_{j−i}·f^{2^{v₂(i)}}` (**the ruler identity**, R667). At `j = 3`:
**`c(f) = f·(1+f²+e₂)`** with `c(f) = σ₃(f)+f` the coboundary = the indicator of `S Δ 3S`.
Equivalently `Θ(e₁) = e₂` with `Θ(f) = σ₃(f)/f + f²`.
*Re-derivations (five):* R591 (seam equation), R616 (**"= R591's seam equation mod 2"**), R619
(flatness substitution), R656, R663, R676.

**Consequences** `[T]`: `e₂+e₁²` is a unit ⟹ `|S| ≡ 1,2 (mod 4)`; with the banked mass sieve,
every real collision has `|S| ≡ 2 (mod 4)`.

**The invariant stratum — the anchor law** `[T, exhaustive κ = 5,6,7,8]`. On ⟨3⟩-orbit unions,
collisions are exactly: fixed points paired (`z = g`); **exactly one anchor** — the core orbit, both
fixed points, or one deepest half-shell; the **two levels below it unanimous**; every shallower
level **free**. Count `10·4^{κ−4} − 4` = 36/156/636/2556. *Anchors are exactly the orbits whose
Frobenius carry is a unit* (R664).
*Re-derivations/precursors:* R615/R617 (co-ball law with a half-ball defect pair), R626 (per-node
trichotomy), R642/R643 (eigenset tower — subsumed), R663 (the law), R664 (derivation).

**The cherries** `[T at h=32,64]`. One master split equation
`u(1+u²+e₂U+e₂C) + γ·e₂U + e₃(C) = 0`; `|C| ≤ 2` are the free cherries (`e₃(C) = 0`). Branches:
**A** — parity class ⊔ pair, collision ⟺ `v₂(gap) ≥ 2` (unifies four previously separate classes);
**C** — the twin: a double-anchor base is carry-neutral and the pair must complete the anchor's
square, `p+q ≡ h/2` (predicted and confirmed at `h = 64, 128`);
**padding** — an even-supported collision ⊔ a full parity class is again a collision;
**one-orbit-base** — branch A and the boundary family as one `a`-parametric theorem.
*Accounting:* invariant(336) ∪ branchA(112) ∪ branchC(256) = the h=32 census, **656 = 656 as sets**.

**Generation** `[M, 32→64]`: `taxonomy(2g)` = closure of `taxonomy(g)` under {doubling, padding,
base-halving} plus one boundary family per level.

**Completeness** `[C]` — **the one open link**; see §7.

**Higher rungs** `[T/M]`: `⟨3,5⟩` = all units mod `2^κ`, so every record `j ≥ 5` has its invariant
stratum on the **shell lattice** (κ+1 objects) — higher records are *more* rigid, and a shell
selection is the binary numeral of its mass. Shell laws measured exact at h = 32/64/128.

**The Gaussian spine is one equation** `[T]` (S001): `B ∪ (B+h)` is a phase member at conductor
`2h` ⟺ `σ₃(f) = f³` in `𝔽₂[x]/(x^h−1)`, `f = e₁(B)` — distinct-cell triples cancel `4/4`, only
doubled-cell-plus-third triples survive, landing `h`-periodically at `2b+c`. It is the phase
equation with `e₂` deleted; solutions have odd `|B|` automatically; verified exhaustively at
`h = 4, 8, 16` (**4 / 24 / 240** solutions, zero mismatches) — the pullback stratum of the census
(`4/4`, `24/40`, `240/656`) is the tower of this one equation.

---

## 5. DIGIT 1 — THE KILL

**Statement** `[T]`: safety(3) ⟺ `F ∉ Ψ(V_S)` for every phase member, `F = (e₃)_ℤ/2 mod 2`.

**Certificates, in order of reach:**
- **ε (the augmentation)** `[T, all conductors]`: the phase forces `ε(e₁)+ε(e₂) = 1`, so `ε` kills
  the whole image; `ε(F) = 1` ⟹ dead. *And its blindness is now derived*: on negation-closed data
  `ε(C) = C(m,3) mod 2`, which the mass law forbids from being odd — **ε is identically inactive on
  the symmetric stratum**, active exactly on asymmetric data (R675).
- **Depth** `[T]`: `im Ψ ⊆ (w^ν)`, `ν = min_p v(e₂(S∖p))`; `v(F) < ν` ⟹ dead.
- **Support** `[T, all conductors]`: R661's fold-and-confine — the Gaussian-pair family closed by a
  support argument one fold coarser.
- **The pushdown** `[T at h=32, brute-force validated]`: `ε = w^{h/2}` makes the Boolean ring an
  **exact complex** (`ε² = 0`, `ker = im`); the kill is a cokernel class and pushing it down the
  fold is sound in one line. **One half-size test kills all 656**; iterating, 576/656 persist four
  folds to `R₂` — depth spectrum `{1:16, 2:64, 4:576}`. *Elementary form (S002, §1½): the spectrum
  is reproduced verbatim by folding the two-digit affine system, where γ disappears after one fold
  and the surviving statement is the **folded carry law** `fold(Q) ∉ im(fold(A))`.*
- **The root certificate** `[M, 14/14 families; D for the general law]`: at the bottom `e₁ → 0`,
  `e₂ → 1`, `Ψ → σ₃+1`, and the kill is **one odd ⟨3⟩-orbit-sum** of the folded carry.
  *S003 derived the elementary root case outright:* the conductor-2 system is **empty** for every
  `m ≡ 2 (mod 4)` support (bottom collapse `[T]`), so the root test is the parity of two
  containment counts — pure counting, ε strictly weaker (§1½ item (iv)).

**Cohomological form** `[D]`: `R_g` is a **permutation module** for `Γ = ⟨3⟩`, so
`R_g/im(σ₃+1) ≅ 𝔽₂^{#orbits}` with an element's class = its **vector of orbit-sums**, and
`#orbits = 2log₂g − 1`. Safety at the root = **that class is nonzero** — a `(2κ−1)`-bit obstruction
(39 bits at the prize conductor; a few bits at the rings where the test runs). Orbit-sums give a
*constraint* at a general level and an *obstruction* only at the bottom, which is why the pushdown
is mandatory rather than convenient.

**Counting lemmas behind the flow** `[T/D]`: L1 crowd-vanishing (even blocks ⟹ `π^k e₁ = 0`);
L2 folded `e₂` = one odd half-block monomial — *the anchor*, and this **is** the mass law at the
bottom; L3 the folded carry is eventually constant in `h` (stable value + finitely many transients).

*Provenance:* R655–R661, R670, R671, R672, R676.

## 5½. CLOSED FAMILIES — the coverage table

What is already proved safe, and by which certificate. This is the useful complement to §7: what
completeness still has to reach.

| family | certificate | scope |
|---|---|---|
| **horizon** (max mass, one point per antipodal pair) | negation involution + Lucas on the all-ones word | **every index, every conductor** `[T]` |
| arcs / intervals shorter than `h/j` | wrap lemma; Kummer carry | every conductor `[T]` |
| single-ball (shared prefix) | conductor reduction | every conductor `[T]` |
| products; rungs `1, 2, m` | Eisenstein transparency | every conductor `[T]` |
| coset ⊔ Gaussian pair | support argument one fold coarser (R661) | every conductor `[T]` |
| parity class ⊔ pair (**branch A**) | mod 2: pushdown · mod 3: étale + wrap (four lines) | every conductor `[T]` |
| δ-odd sporadic family | `W₂` tower certificate `(εV, εW) ≠ (0,0)` | every conductor `[T]` |
| invariant stratum (all orbit unions) | anchor law + root certificate | κ ≤ 8 exhaustive `[T]`; all κ by transport `[T]` |
| **the entire `h = 32` census — all 656** | one half-size pushdown test | `h = 32` `[T]`, brute-force validated |
| **complement an antipodal pair** (`|M| = 2`, mass `h−2`) | complement dual: `v(m³) ≥ h−1` ⟹ gap `= h/2` (R677) | **every conductor** `[D]`, two cross-checks |
| records `j = 5, 7, 9` | exhaustive census + digit-block kill (1/2/3 blocks) | `h = 32` `[T]` |

**Not covered:** dense configurations at large conductor outside the classified menu — i.e.
exactly completeness (§7).


---

## 6. INDUCTION — one node, then transport `[T]`

**Transport = Frobenius.** Doubling the conductor is `φ: g(x) ↦ g(x²)`: `e_k(2S) = φ(e_k(S))` over
ℤ for all `k`; digits double; the orbit lattice gains one shallowest level.
**Tower recursion** `[T]`: `system(2h)` restricted to selections without the new level **=**
`φ(system(h))`, term for term (asserted 32→64, 64→128).
**Boundary block** `[T]`: the new equations sit at fixed socle offsets `{1,2,4,5,6,10,12}` with
κ-independent forms (identical at κ = 6,7,8). **κ = 5 is degenerate** — the smallest object is a
transient and is checked separately.
⟹ **the anchor law holds at every conductor by induction from κ = 6.**
*Re-derivation:* R584 proved the same transport as "Frobenius descent bottoms at Lucas"; R666
rediscovered it as `φ` — **owned duplicate**, canonical form R666.

---

## 7. THE OPEN LINK — completeness

> ### **CLOSED (O026 §79, 2026-09-05).** **Safety(3) is proved.** The open link below is
> superseded, not resolved on its own terms: it is *bypassed*. O026 §77 bounds the mass of an
> exact zero (`|T| ≤ 12`, from the summed Newton inequality `(|T|−2)² ≤ 9δ`), the mod-2 mass law
> narrows it to `|T| ∈ {6, 10}`, and the surviving half-splits `(3,3), (3,7), (7,3)` (digit 1),
> `(4,6), (6,4)` (O026 §78: a symmetric half cannot have a unit `e₂`) and `(5,5)` (O026 §79:
> `a a^*` would be an element of `ℤ[√2]` of trace 10 and norm 1) are each impossible. So
> completeness is no longer needed for safety(3); it remains an interesting statement about the
> menu in its own right. Harnesses `o026bn_mass_bound.py`, `o026bo_mass_ten.py`,
> `o026bp_safety3.py`.


> **Statement.** Every phase member is a menu member: invariant base ⊔ bounded cherry.
> Equivalently, at one node the exchange (`(I)` reads A's defect into B's carry, `(II)` reads back)
> admits no fixed point beyond one borrow. Equivalently, the carry lies in `im Ψ` only in the
> classified cases.

**Standing partial results** `[D unless noted]`: the carry-free exchange identity
`b·c(a) + x·a·c(b) = ab(w + a² + xb²)` `[T — verified on all 656]`; break depths are 2-powers
(LTE); cascades sit on one level, form twist-matched arithmetic progressions, and **collapse
multiplicatively** into one pair × transparent factors (`v(G_k) = 2^{v₂(Δ)}(2^{v₂(k)}−1)` `[T]`);
socle trichotomy (deep children = the three generators).
**Refuted en route** `[X]`: the "regime emptiness / Mersenne pinning" theorem (§9).
**The template to use**: round-by-round soundness — restate the borrow bound as a **defect-growth
law**. Half is free: the coboundary commutes with the fold, so the defect is **zero at the root**
and grows only downward; each increment must be paid at its level.

**The rebuilt chain** `[D — S010]`: three atoms (Frobenius; the carry cocycle; Lucas/Kummer), one
statement (`D(f) = σ₃(f) − f(e₂+f²) ≢ 0 mod 4` for pair-free `f` — R700's form with
pair-freeness), five links (the system + gauge; the tower; the collapse `L_j`; the Kummer
digits; **the exit**), and one open link:
> **the exit theorem**: every phase member has a fold level `j ≥ 1` with `fold^j(F) ∉ L_j` —
> the kill class's first odd digit lands outside the collapsed image (Tate form:
> `F ∉ im(A)+im(1+ι)`); measured exits 576 (bottom, `L = 0` — two Kummer counts not both even) /
> 64 / 16 at `h = 32`; the twin law is its mod-2 shadow.
> **Sharpened (S041) `[M — all 700, three conductors]`: every member exits at the FIRST fold** —
> `fold¹(F) ∉ L₁` always, `L₁ = im A_{h/2}(πS)` in closed form (S040); the 16/64/576 spectrum is
> the *persistence depth* (exits form intervals from the first fold: persistence 1 = the 16
> mass-10 spine members, 2 = 64 = 48 mass-18 + 16 mass-26, 4 = 576 incl. all 16 mass-6). The
> one-level form **"`fold(F) ∉ im A_{h/2}(πS)` on every phase member" is the campaign's central
> target** — one fold, closed-form image. **Extended (S042): 2016/2016 out-of-census spine
> members at h = 64 satisfy it** (constructed from the σ₃(f)=f³ solutions at 32; all phase).
> **Row parity law (S042) `[M]`**: ledger-row minima are always realized by records `j ≡ 1
> (mod 4)`, in ruler progressions `1 + 2^aℤ` — the ledger is structurally blind to the `j ≡ 3`
> class; the row-realization repair (S038) has empty scope on the censuses and is retired as a
> kill(3) instrument (the ledger stays live on the (T)-side).
> **Provenance (S044 cross-check): the one-fold reading is R670's own** ("every member ≥ 1
> fold"; the spectrum was always *persistence* — S010/§7's "exit at" phrasing was downstream
> drift, corrected). **The γ-discharge (S044) `[T]`: `fold(γ) = γ'(πS)`** (three lines + zero
> failures, 700 members + 2462 random all-even multisets), so **`E(h)` ⟺ the folded carry law
> `fold(Q) ∉ im A'(πS)`, given the γ-lemma `γ'(πS) ∈ im A'(πS)`** (decomposition verified,
> zero violations). γ-lemma structure: `γ' = 0` for 444/700 shadows (counts ≡ 0 mod 4);
> the 256 nontrivial absorptions use general columns — doubled-cell-only and single-column
> absorption both fail 0/256 (the naive twin mechanism refuted, S044). **Open = two named
> statements, one level apart: the γ-lemma `[C; M 700/700]` and the folded carry law `[C]`.**
> **The carry law opened up (S045)**: `fold(Q) = Q₂′ + T₂(β) + Rβ` — second band + pair layer
> + middle band — `[T]` explicit and asserted; conjugation invariance `Δ(1⃗) ∈ im A′` `[P,
> three lines]`; fiber structure `[M]`: ≤ 2 classes per fiber, split exactly by top-bit
> parity (44/44), 0 never attained, **split ⟺ γ′ = 0** (the exchange law, 108/108), the
> growth law's `2⁰/2²` strata = `dim(ker A′/swaps) ∈ {0,2}`; the pair layer absorbs on every
> measured move (176/176) and the variation is entirely middle-band (`Δ = [Rk]`, parity ×
> `w_Z`; the slotwise congruence guess is false — owned S045). **Reduced form: the absorption
> step = (L1) γ-lemma + (L2) pair-absorption + (L3) parity law + (L4) the two-point avoidance
> `[Q₂′ + T₂(β₀)] ∉ {0, w_Z}` — all one state wide, no lift quantification.**
> (`notes/PRIZE_PROOF_S045_20260830.md`, `experiments/s045_absorption.py`.)
> **The mechanism breakdown (S046)**: the incidence operator in ring form is the additive
> polynomial **`Ψ = e₂·id + e₁·Frob + σ₃`** `[T]`; **the spine = Fix(conjugation) = the
> growth law's `2⁰` stratum** `[T + exact]` (singleton set-fibers = doubled members 264/264);
> **the set-land wall**: spine shadows have odd kernel vectors but their moves create repeats
> — pair-freeness enters as the legality wall for kernel moves (the S045 parity law is
> set-land-only; kernel-wide even vectors can have `[Rk] ≠ 0`). **Generalized exchange law
> `[M, 376/376]`**: `γ′ ≠ 0 ⟺ ker Ψ even-only ⟺ 1⃗ ∈ rowspace(Ψ)`. **The odd-kernel
> middle-band law `[M, 130160/130160 kernel-wide]`**: `[Rk] ≠ 0` in `coker Ψ` for EVERY
> odd-weight kernel vector — the engine behind `w_Z ≠ 0`; mechanism = the pairing
> `B(μ,k) = ⟨μ, Rk⟩` on `ker Ψ^T × ker Ψ` detecting parity (the CHAIN-B40 symplectic/Arf
> shape, located). `1_H ∈ ker Ψ^T` always on the sieve `[T — Lucas]`. Killed and owned
> (S046): the snake identification, the δ-avoidance (basis-sampling artifact — method rule:
> enumerate kernels, never sample bases for universal claims), the kernel-wide parity law,
> the uniform certificate and trace lemma.
> (`notes/PRIZE_PROOF_S046_20260830.md`, `experiments/s046_mechanisms.py`.)
> **The engine lemma (S047)**: in the doubled-conductor chart (`ε = w^H`), for `k ∈ ker Ψ`
> the identity **`Ψ̂(k̂) = ε·Rk`** holds exactly `[T]` (the middle-band map is the deep
> quotient of the lifted operator) and absorption collapses to **`Rk ∈ im Ψ ⟺ Ψ̂k̂ ∈
> ε·im Ψ̂`** `[T]` — one-more-carry as operator divisibility. **Hypotheses isolated exactly
> `[M — exhaustive off-census]`**: the odd-kernel law holds iff **mult ≤ 2 ∧ `Q′ ∈ im Ψ`**
> (3104 odd vectors, zero violations; all three other hypothesis classes violate: 608/1536/
> 2576) — the law consumes precisely (T) (set-shadow) and the phase, with no slack. Induction
> frame named (flow to the `⟨3⟩`-coboundary at the bottom; tower recursion + contraction +
> ruler as step instruments; fence: the mult ≤ 2 hypothesis must be tracked through the
> set-land wall levelwise). (`notes/PRIZE_PROOF_S047_20260830.md`,
> `experiments/s047_operator_form.py`.)
> **Trigonometry on the ultrametric (S048)**: the polar dictionary `[P]` — shadow = cosine
> data (the real-subfield fold is the Chebyshev square `c ↦ c²−2`), sign word = sine sign,
> and the `±`-split lives only mod 4: **digit 0 has no trigonometry, digit 1 does**; the
> ruler is the 2-adic sine table. **The dihedral band laws `[T — 166/166 exact]`**: under
> reflection, bands swap `0 ↔ 2` off the DC class and twist `1 ↔ 2` ON it (first derivation
> missed the DC — owned); columns `ρ`-equivariant; reflection + translations = a dihedral
> action on the engine. The middle band = the mod-2 **winding cocycle** (Dedekind/sawtooth
> adjacency, Holte). **THE ENGINE BASE PROVED `[T — complete enumeration]`**: H = 4 (6
> states, 96 odd vectors) and H = 8 (172 states, 15,296 odd vectors), every sieve mass,
> **zero violations** — the induction base stands at two full conductors.
> (`notes/PRIZE_PROOF_S048_20260830.md`, `experiments/s048_trig_ultrametric.py`.)
> **The step in dual form (S049)**: the `ε`-sequence intertwines `Θ = e₂+σ₃` (sub — Frobenius
> dies on `ε`), `Ψ̂`, and `Ψ` (quotient); **the middle-band map is the snake's connecting
> homomorphism** `δ(k) = [Rk] ∈ coker Θ` `[T]`; `Θ` has twisted Kummer structure
> (`ker Θ ⊆ ann(N₃(E₂)+1)` by `⟨3⟩`-telescoping `[P]`) and `Ψ = Θ +` deep perturbation.
> **The parity-representer equivalence `[T]`**: the engine at `Z` ⟺ ∃`μ* ∈ ker Ψ^T` with
> `R^Tμ* ≡ 1⃗ mod rowspace(Ψ)` — the proof target is a construction. Census `[M]`: `μ = 0`
> on even-only-kernel states (exchange-law dual ✓); uniform detector ~50%; `⟨3⟩`-orbit-
> constant 65/82; ruler-shell-constant 60/82; hard states exist (all-unit-shell supports) —
> **no coarse symmetry class suffices; the step = representer transport down the tower**
> (dual variables; `ker Θ^T` = the Kummer-explicit staging space).
> (`notes/PRIZE_PROOF_S049_20260830.md`.)
> **The isosceles descent (S050)**: the ultrametric identification of the open problem —
> every ultrametric triangle is isosceles, so the engine says **the towers of `Ψ̂k̂` and
> `ε·im Ψ̂` never fully align: one break level per odd move**. Measured `[M]`: the break is
> at leading order for 100% (H=4) / 87% (H=8) of odd kernel vectors; the obstruction's class
> depth `d* = max_x v(Rk+Ψx)` satisfies **`d* ≤ H−3` at both conductors** (the quantitative
> engine conjecture — the obstruction never sinks into the last two ruler levels), agrees
> with `v(Rk)` at depths 0–1, near-empty at depth 2. Trigonometric readings banked: `e₃` =
> three-wave mixing (norm form = self-interference = the sums↔differences bridge); fold on
> tan = Möbius doubling; `ρ(u)` = Dedekind cotangent-sum arithmetic. Proof program: base
> `[T-enum]` + graded descent with a preserved parity invariant `[C]`, the representer as
> break-reader. (`notes/PRIZE_PROOF_S050_20260830.md`.)
> **The music dictionary (S051)**: the trig Klein group = the involution inventory —
> antipode `ι` = same **tangent**, antiphase (NOT same sine); conjugate `ρ` = same cosine;
> **supplement `ι∘ρ` = same sine, fixed points = the quarter-turns `±i`** (the (Q) core's
> home; invisible to digit 0). Octave = the fold; persistence = octaves of audibility; the
> sampler's harmonic lattice `⟨3⟩` misses exactly the antiphase (`−1 ∉ ⟨3⟩`, LTE) — a dyadic
> Pythagorean comma = the safety degree of freedom. Safety(3), sung: **no antiphase-free
> chord is ever silent an octave down at second order**; the engine: an odd antiphase
> reassignment always audibly shifts the winding. The descent's sought invariant = the
> antiphase datum the harmonics cannot reach. **The comb (S051 §3½)**: the domain is a
> self-dual Dirac comb (sums↔differences bridge); fold = comb decimation; `ε = 1+y^H` = a
> feedforward comb filter (the engine: the odd-move signal never sits in the deep stopband);
> the `w`-filtration = a CIC cascade (Pascal/Lucas weights) — the two-digit system is a CIC
> decimation chain and the break level = the first stage whose stopband the signal escapes;
> the `⟨3⟩`-vs-octave vernier never resolves the antiphase.
> (`notes/PRIZE_PROOF_S051_20260830.md`.)
> **Gap coordinates (S052)**: the class space has 1-dim graded pieces, so `coker Ψ` = the
> **gap sequence** `G(Z)`; **`0 ∈ G` always** (the contraction) and `digit₀(Rk) = ⟨ρ,k⟩`,
> so **level 0 of the descent is CLOSED `[T]`: the engine holds for every `k` with
> `⟨ρ,k⟩ = 1`** (46% of odd cases at H=8; the open set is exactly odd `k ⊥ ρ`). Gap
> sequences are ruler-structured `[M]` (2 almost never a gap — the `d*`-quantization's
> complement; per-level gap-or-not is a gain-law formula). **Formula-guessing closed** `[M]`:
> minimal representers are usually ONE gap coordinate but its location is state-determined
> (ten structured families all ≤ 80/390; with S049's nulls: no fixed functional shape
> carries the engine — the proof must be transport or pairing-nondegeneracy).
> (`notes/PRIZE_PROOF_S052_20260830.md`, `experiments/s052_gap_coordinates.py`.)
> **The gap-level theorem (S053) `[T]`**: `v(Rk) ∈ G(Z)` ⟹ `[Rk] ≠ 0` — **76% of all odd
> kernel vectors closed by theorem** (210,336/276,384 at full scope). Level-1 package `[T,
> 390/390]`: `v(c(x)) ≥ 2` always and the coboundary always supplies depth 2 (why 2 is never
> a gap — derived); `1 ∈ D ⟺ v(e₂+1) = 1 XOR v(e₁) = 1`; the level functionals are the
> up-set winding parities `digit_d(Rk) = ⟨ρ_d, k⟩` (Merkle-path functionals; verified
> 276,384/276,384 at d = 1). **The refined open set `[M]`: leading depths ≡ {2,4} mod 8
> only** (two active depths per octave; the odd-depth law: odd `v(Rk)` always lands on a
> gap) — the cascade's entry is always through the coboundary's depth-2 supply: the open
> core = the depth-2 cascade = `⟨3⟩`-orbit arithmetic after a `c(x)`-absorption.
> (`notes/PRIZE_PROOF_S053_20260830.md`.)
> **Standing waves (S054)**: `[T]` **`Ψ = c + (e₂+1)·id + e₁·Frob`** — the coboundary plus
> two deep multipliers (both augmentation-zero on the sieve): the flow `Ψ → c` is exact at
> every level; the non-absorbable **standing sector = coker c = the `⟨3⟩`-orbit coinvariants**
> (explicit, one dim per orbit); the cascade = a per-state ledger on it, driven only at the
> multiplier rungs. Active-depth formula candidate: `{j + 2^{v₂(j)} : j ≡ 1,2,3 mod 8}`
> (fits H = 8, 16; predicts `{2,4,10,12,18,20,26,28}` at H = 32 — next computed pass).
> `[X owned]`: the naive per-orbit winding invariant dies (zero on 21,888/66,048 open
> vectors; absorption shifts the orbit pairing through the deep terms — only pure-`c` moves
> preserve it). Open core: the ledger's dynamics — it cannot be driven to zero on odd
> `ρ`-orthogonal moves before the socle. (`notes/PRIZE_PROOF_S054_20260830.md`.)
> **The quadrature tower (S055)**: `[P]` the antipode = the octave's fiber ambiguity
> (squaring kills the sign; the antiphase is generated by ±i above — "the antipode is the
> shadow of the quarter-turn"); the third point = the combination tone (the meet is the
> quadratic mixer; a triple = a closed resonance, `j = 3` the first record where the mixer's
> output meets its inputs). `[M]` the mod-4 orbit ledger is nonzero on 99.3% of the open set
> (the imaginary part on 64%); the 452 survivors (doubled shadows) fall to mod-8 ∨ band-2 —
> but each finer ledger's invariance analysis is the same two-digit problem one layer up:
> **the quadrature ledgers are self-similar; the invariant is the tower's limit** — the
> transport/induction route, with the sector map (S053–S055) as instruments. Owned: the
> vacuous per-class-mod-4 catch. (`notes/PRIZE_PROOF_S055_20260830.md`.)
> **The octave recursion (S056)**: `[T]` absorbability at octave ≥ 2 forces kernel descent
> (`π(Rk) = 0` ⟹ `x ∈ ker Ψ(πZ)`), and the absorber space is exactly the **descended image
> `q(ker Ψ(πZ))`**, `q(x) = Ψ(Z)x/ε` — the relative band map of (Z over πZ). `[M]` the
> second-octave obstruction quotient `r = Rk/ε` descends **nonzero** to the half cokernel
> (28,672/28,672; while `[R′k] = 0` there always — the transported object is new); but
> `q(ker) ⊄ im` (24/344 states only) — the second octave is the first-octave problem of the
> RELATIVE operator, not of the half system itself. **The engine = a tower of relative band
> operators, one per octave, same shape, twisted data; the open core = the relative engine
> `r ∉ im(q)`, uniform in the tower** — the transport route's precise target.
> (`notes/PRIZE_PROOF_S056_20260830.md`.)
> **Phase/entanglement/linear combination (S057)**: `[P]` phase = the translation gauge
> (relative-phase physicality = gauge invariance, banked); **entanglement = the carry** —
> the exact Pauli-group extension `0 → ℤ/4 → P → 𝔽₂^{2n} → 0` (phases = the quadrature
> tower, commutator = symplectic form) is the frame where B40's Arf flag was always right;
> **linear combination = the fermionic reading** — words are Slater states, `e_j` =
> `j`-particle amplitudes, **set-land = Pauli exclusion**. `[T]` the canonical quadratic
> refinement: `W̃(k⊕k′) = W̃(k)+W̃(k′)−2W̃(k∧k′)` — the meet is the polarization (Pauli
> phase function; 302/302). `[M-null, owned]` `W̃ mod 4` splits ~53/47 on the open set —
> not an invariant; each digit layer is the phase function of the layer below (why
> refinements recur), the detection lives in the tower.
> (`notes/PRIZE_PROOF_S057_20260830.md`.)
> **Consolidation (S058)**: the adjoint `Ψ^T = Ē₂* + V∘Ḡ* + σ₃^{-1}` has certificate depth
> profiles on **even depths** — the near-complement of the odd-heavy gaps (duality exact in
> spirit, not freely top-generated). **Ten probes, one stable core**: the engine's residual
> = parity-faithfulness of `k ↦ [Rk]` on the twisted octave tower — every single-level
> functional fails, every structural probe re-localizes without closing (the consistency
> theorem operating as stated). Strategic fork recorded: (A) the transport campaign on the
> relative engine; (B) open the untouched (O2) lossy budget front; (O3–O6) available as
> bounded work. (`notes/PRIZE_PROOF_S058_20260830.md`; PRIZE_GRAPH O1 row updated.)
> **Circular polarization (S059)**: `[P]` circular basis = the characters (helicity doublet
> = the conjugate pair; linear basis = cos/sin, mod-4-only; quarter-wave plate = the
> quadrature; Stokes parameters = the digit-1 data, `S₃` = the imaginary mod-4 winding).
> `[T, 2498/2498]` the tripling flow is **achiral** and its orbits are chiral-paired except
> in the deepest two shells (real orbits = the quarter-turn region — the poles at ±i);
> `[T]` conjugation acts trivially on every gap coordinate (filtered automorphism, 1-dim
> graded pieces) — **chirality is invisible mod 2**, the wall rediscovered from polarization.
> `[M, owned]` "chiral except polar" fails (achiral: 23,228, polar-supported only 2,364).
> The wave-optics dictionary is closed; the S058 fork stands.
> (`notes/PRIZE_PROOF_S059_20260830.md`.)
> **Impedance/waveguides/QM (S060)**: `[P]` obstruction = total reflection at an impedance
> mismatch (tower = cascaded line; octave recursion = the Smith-chart recursion; the
> quarter-wave transformer = the ±i shell — (Q) as impedance matching); gaps = evanescent
> below-cutoff depths (`v(c) ≥ 2` = the fundamental cutoff; persistence = tunneling depth);
> the kill's mod-4 = a Maslov index; the representer = the Wu element (`b(k,k) = ⟨ρ,k⟩`).
> **The reciprocity crack `[M 86/86]`**: under the socle (Frobenius) pairing the adjoint of
> Frobenius is the top-anchored Verschiebung, landing deep — so **`Ψ° = Θ° + unit-twist +
> deep`: the certificate space is inverse-Kummer-explicit at shallow depths, exactly where
> the active depths live**; the Nakayama twist derivation owed (first cut caught by the
> harness, 0/86 — owned). Next: derive the twist, compute the pairing at the active depths.
> (`notes/PRIZE_PROOF_S060_20260830.md`.)
> **The Jacobian twist (S061) `[T]`**: `λ∘σ₃ = λ∘(y^{−2/3}·)` — the Nakayama twist of the
> sampler is rotation by `−2·3^{−1}` (the Jacobian of `y ↦ y³`; twist support = the 2-adic
> digits of `−2/3`; verified 5 conductors; the earlier `y²` guess was its mod-8 truncation —
> owned). **The exact certificate operator**: `Ψ° = e₂ + F°(e₁·) + y^{−2/3}σ₃^{−1}` —
> adjointness and duality exact on 126/126 states; `Ψ° = Θ°_{tw} + filtration-raising`, so
> the certificate space is a **convergent triangular recursion over the twisted
> inverse-Kummer kernel** (`Θ°_{tw} = e₂ + y^{−2/3}σ₃^{−1}`, norm-telescoping-explicit),
> with the leading operator carrying the full dimension on 120/126. Next: the parity pairing
> through the recursion at the active depths. (`notes/PRIZE_PROOF_S061_20260830.md`.)
> **The pairing through the recursion (S062) `[M]`**: the socle-adjoint certificates are the
> RING-level sector (`ker Ψ° ⊆ ker A′^T` — the engine's image uses occupied columns only);
> ring-level detection covers **57%** of the open set (37,376/66,048; 182/302 states with
> full ring parity representers) — and **`ker Θ°_{tw}` detects IDENTICALLY: the twisted-
> Kummer leading part carries everything at the ring level** (the triangular corrections add
> no detection power). **The remaining 43% belongs to the off-support sector — the
> complement's certificates**: the mirror-decomposition machinery re-enters as the second
> half of the certificate theory. Next: test whether the mirror state's `Θ°` carries the
> rest. (`notes/PRIZE_PROOF_S062_20260830.md`.)
> **The certificate dichotomy (S063)**: `[T]` the full certificate space =
> `(Ψ^T)^{-1}(complement-supported sources)`; **the even-boundary law**: `Σ_v col_v = 0` on
> the sieve ⟹ sources have even weight ⟹ single phantoms impossible. `[M — COMPLETE]`
> **ring 37,376 + phantom-pair 28,672 = all 66,048 open vectors; zero beyond pairs**; pair
> separations quantized and always even, antipodal (virtual-twin) pairs prominent. **The
> "invariant base ⊔ bounded cherry" completeness shape re-derived from inside the
> certificate theory — the cherry is a virtual pair.** The engine = two explicit families:
> (A) the twisted-Kummer pairing; (B) phantom-pair certificates — both finite recipes per
> state. (`notes/PRIZE_PROOF_S063_20260830.md`.)
> **The source lattice theorem (S064) `[T — Fredholm + 550/550]`**: relations among ring
> columns = `Ψ_{ring}(â)` by additivity, so **realizable phantom sources =
> `((ker Ψ_{ring})|_{unocc})^⊥`** — the even-boundary law is the `J`-case
> (`J ∈ ker Ψ_{ring}`, derived). The `Θ` gain ladder verified (S039's law minus the `e₁`
> term). **The certificate theory is complete in structure — one Kummer object
> (`ker Ψ_{ring}`) and the support split generate everything. The engine's final costume:
> for every odd `ρ`-orthogonal move, either `[Rk] ≠ 0` in `coker Ψ_{ring}`, or the absorber
> coset misses the occupied subspace** — one alternative, all terms Kummer-computable.
> (`notes/PRIZE_PROOF_S064_20260830.md`.)
> **The spin (S065)**: `[P]` the degree of freedom IS the spin — the word is a spinor on the
> fold double cover (full base turn = −1); pair-freeness = no filled orbitals (maximally
> spin-polarized fermionic states); the sign word = the spin word = TIV's seat; kernel
> moves = spin-flip strings; **the open core = a spin-parity superselection theorem** (the
> even and odd total-spin sectors cannot be connected by absorption; mod-8 quantization
> meets Fidkowski–Kitaev's ℤ/8). `[M — new invariant]` the Brown/ABK invariant of the spin
> form `W̃` (Gauss sum over `ker Ψ`): **always even** (never lands at 45°; derivation owed);
> `G = 0` on a large stratum; not reducible to the known dichotomies — a genuinely new
> state invariant. (`notes/PRIZE_PROOF_S065_20260830.md`.)
> **The particle in a box (S066) `[P]`**: the box = the circle mod `ρ` (walls = the poles);
> **stationary states = the Kummer kernels** (`σ₃v = E₂v` — the eigenvalue equation, `E₂`
> the Bloch phase; T-invariant ones only at the quarter-turn shells); **real parts =
> digit 0, imaginary = digit 1** (the wall's deepest form); the chain ring = a truncated
> Fock space with **one-more-carry = the zero-point energy**; **superposition exact at
> digit 0, broken at digit 1 by exactly the meet** (the interference cross-term = the
> polarization law, literally). The engine's QM sentence: the odd-spin fringe never
> cancels. (`notes/PRIZE_PROOF_S066_20260830.md`.)
> **The ABK evenness theorem (S067) `[T — derived + 430/430 + 180/180]`**: the conjugation
> move `J = 1⃗ ∈ ker A′` (with `⟨ρ,J⟩ = 0` — derived: `#mid` is even because `Q′` is a cut
> and cuts have even weight) shifts `q` by `q(J) + 2⟨ρ,k⟩`, killing exactly one `ρ`-parity
> half of the Brown–Gauss sum: **ABK(Z) is always even, and the axis is decided by
> `#mid mod 4`** (`q(J) ≡ 0`: real, ABK ∈ {0,4}; `≡ 2`: imaginary, ABK ∈ {2,6}) — the
> conjugation symmetry halves the Brown group to the Maslov ℤ/4. Next: the degenerate
> stratum (`q` odd on the meet-radical, 250/430) and the parity constraint on the surviving
> half. (`notes/PRIZE_PROOF_S067_20260830.md`.)
> **The degenerate stratum (S068) `[T — 430/430 ×2]`**: the meet-form is **diagonal in the
> winding weights** (`b(k,k′) = ⟨ρ∧k, k′⟩`, by Wu) with explicit radical; **the degeneracy
> criterion**: `G = 0 ⟺ W̃/2 ≢ 0` on the radical. `[M — the honest null]`: the Arf value is
> engine-independent (absorbed/obstructed populations balanced across both `Q₀` classes) —
> the spin form is completely understood (evenness, polarization, radical, degeneracy) and
> **orthogonal to the detection question**: the theorem lives in the `R`-vs-image
> alternative, not in kernel-only invariants (twelfth confirmation of the stable core).
> (`notes/PRIZE_PROOF_S068_20260830.md`.)
> **The transport opens (S069)**: `[T]` **certificates lift by periodization** (the
> certificate tower is nested, 544/544; lifted certificates test the folded winding) and
> **detection descends** (`[fold R_Zk] ≠ 0` at the shadow ⟹ `[R_Zk] ≠ 0` at `Z` — the
> projection identity). `[M]` scale-locality FAILS (88/544) — folded windings are usually
> visible below: the downward channel fires. **The three-layer filtration** (zero-exception
> law: `phantom ∩ lift-detected = ∅`): lift-fed (12,032, recursive) ⊂ ring; ring-new
> (8,960, this scale's Kummer certificates); phantom (12,288, this scale's virtual pairs).
> The induction per octave: (i) recursive layer by hypothesis; (ii) ring-new by the
> twisted-norm pairing; (iii) phantom by the source lattice — base enumerated `[T]`.
> (`notes/PRIZE_PROOF_S069_20260830.md`.)
> **The visibility filtration (S070)**: `[T]` lift-detection ⟺ `fold(Rk) ∉ im A′(Y)` — the
> three layers are **intrinsic** (how far the obstruction is visible: shadow / this scale's
> ring / this scale's support). ~~`[M — 12,288/12,288]` **the containment law**~~
> **[X-as-universal — S075 correction]**: ring-absorbable ⟹ fold absorbed FAILS on the
> doubled stratum (`e₁ = 0`; 1,024 counterexamples, 64 on basis vectors) and holds
> zero-exception on the `e₁ ≠ 0` stratum (160 states); the absorber-shadow lemma is
> re-scoped to the interacting stratum. Derivation frame (verified `[T]` at S075): the
> k-weighted band cascade `fold(R_Zk) = R₂^Y(k) + P^Y(k,β′) + M^Y(k,β′)`. The induction's
> layers overlap favorably (exceptions are shadow-detected); the engine's obligation is
> the union, not the partition. (`notes/PRIZE_PROOF_S070_20260830.md`, corrected.)
> **The wave equation (S071) `[P — symbolic round; asserts queued, not run]`**: fold is a
> ring homomorphism, so **`fold∘Ψ_Z = Ψ_Y∘fold`** (projection identity in ring form);
> `Ψ(ε_Yx) = ε_Y·Θ(x)` (the comb kills the Frobenius term); the absorption splits exactly
> into **digit 0 `Ψ_Y(p) = F` / digit 1 `Θ_Y(ξ) = G + 𝒞(p)`** with the six-term carry
> form `𝒞` — the top digit of any absorption obeys **Kummer** (Frobenius is nilpotent
> upward), deriving why the twisted-Kummer certificates rule the ring sector. Corollaries:
> **`R_Zk = 𝒞^{2H→H}(k)`** (the winding in closed ring form — five terms, no triple
> loops; `G` = the exactly-three-carries band); **the certificate recursion**
> `ker(Ψ_Z^{ring})^T = {(μ,ν): ν ∈ ker Θ_Y^T, Ψ_Y^Tμ = 𝒞^Tν}` — the new layer per octave
> is the stationary spectrum (S069's lifted certificates = the `ν = 0` sector; the
> visibility filtration and S062's leading-completeness shape, derived); the S061 twist
> `y^{−2/3}` = Nakayama conjugation of `σ₃` past the Jacobian `J = y`. **The
> absorber-shadow lemma re-based**: implied by **completeness** (`Ψ_Y^Tμ₀ = 𝒞^Tν` for
> stationary `ν` — the walls visible in the spectrum) + **orthogonality**
> (`⟨ν, G_k⟩ = 0` — stationary states blind to the carry radiation). Proof chain: base
> `[T]` + block theorem + two spectral statements per octave. Assert queue:
> `experiments/s071_absorber_shadow.py` (deferred per user directive).
> (`notes/PRIZE_PROOF_S071_20260830.md`.)
> **The PQ safety theorem (S072) `[P — protocol round]`**: single-prover Crystalline's
> structural layer takes **zero quantum discount** (soundness is a transcript-emptiness
> statement; a single quantum prover's value = the classical unbounded value), so the exit
> theorem, once proved, transfers to quantum adversaries verbatim — and the theorem's two
> hypotheses (no computational assumption; single prover) are exactly the PQ ledger's two
> open exposure rows, deriving the ledger's shape. The spin chapter's `|ψ_Z⟩` is a
> stabilizer state **by explicit tableau**: generators `i^{−q(a)−2⟨ρ,a⟩}X(a)Z(ρ∧a)`
> (`a ∈ ker A′`) + `Z(K^⊥)` — the Wu meet-form diagonal is the X→Z coupling; ABK evenness
> = no magic phase. PQ safety remains **conditional on the exit theorem** — the one gap.
> Fences added to `CRYSTALLINE.md` §4 (publicness; single-prover). Assert owed: the
> tableau check. (`notes/PRIZE_PROOF_S072_20260830.md`, `notes/pq_safety_of_crystalline.md`.)
> **The PQ surface theorems (S073) `[P — protocol round]`**: **the Bell surface is the
> sampling surface** — a multi-prover game with point-mass questions has entangled value =
> classical value (shared randomness realizes every one-question correlation), so the
> deterministic structural rounds are split-prover-safe and the entangled-prover exposure
> is confined to the sampled modes (DA sampling, hybrid FS rounds; NV-style repair or
> single-proverness there). **No covert grinding channels**: canonical transcripts
> gauge-fix the FS input — every grinding bit is declared or absent (`ζ → ζ/2` accounting
> unchanged). **The composed budget**: hybrid PQ soundness ≤ `ε_shell^{PQ} + 0` (modulo
> the exit theorem) with no cross-term — the structural bound is transcript-pointwise, so
> **no extractor and no quantum-rewinding loss**; the QROM measure-and-reprogram
> polynomial scales only with the surviving FS rounds. **The hedge**: carry a digest over
> the canonical transcript until `[C]` lands — Crystalline never sits below FRI.
> `CRYSTALLINE.md` §3 hedge + §4 fence refinement added.
> (`notes/PRIZE_PROOF_S073_20260830.md`.)
> **The unconditional core (S074) `[P — protocol round]`**: S072's PQ-1 never used the exit
> theorem — **the quantum delta is identically zero in every world** (the game-value
> equality mentions nothing about what the value is): what is conditional is *classical*
> soundness = safety(3), mathematics with no adversary in it; the layer has **no
> find-hardness anywhere** (soundness is emptiness; quantum accelerates finding, not
> existence). **The forgery compiler**: any equivocation compiles deterministically
> (unit divisions, no extractor, no rewinding) into a pair-free configuration violating
> safety(3) — breaking Crystalline is disproving the conjecture. **The islands**: binding
> is a finished theorem at the enumerated conductors (base `H = 4, 8` `[T-enum]`;
> elementary form exhaustive `h = 8`) and per-prime after the finite TIV certificate;
> promoting the exhaustive `h ≤ 32` census rows `[M]` to per-conductor theorems needs only
> the census-exhaustiveness audit (S002 provenance) — **owed to the audit queue**, the
> cheapest unconditionality upgrade available. **The `[C]`-free sub-protocols**: erasure-DA
> (MDS), classical-radius decode, canonical/audit utilities — the exit theorem touches
> exactly one thing, fold-as-commitment. `CRYSTALLINE.md` gains §4½.
> (`notes/PRIZE_PROOF_S074_20260830.md`.)
> **The queue runs (S075) `[T ×2, X ×2, M]`**: the S071 chain is **verified in full** —
> column identity, state split, tower equivariance, comb intertwine, block equations with
> the six-term `𝒞`, certificate recursion **with the dimension formula exact**, and the
> k-weighted cascade: zero failures on all 544 tower states (`[P] → [T]`). The S072
> stabilizer tableau is **verified** (550 states, 5,118 generators, 11.4M phase checks,
> zero failures: `[P] → [T]`). **Refuted as universal (owned)**: S070's containment law
> and S069's `phantom ∩ lift-detected = ∅` — 1,024 counterexamples, **all on the doubled
> stratum** (`e₁(Z) = 0`, `Ψ = Θ`, the interaction absent), zero on the `e₁ ≠ 0` stratum:
> **the interaction term is load-bearing for the absorber-shadow law**; exceptions are
> shadow-detected (favorable). Exact completeness fails on 248/544 states (both strata) —
> the S071 sufficient condition is strictly not necessary; the glue's true mechanism on
> the interacting stratum is finer and open. Correction banners on S069/S070; harnesses
> `s071_absorber_shadow.py`, `s072_tableau_check.py`, `s071b_forensics.py`.
> (`notes/PRIZE_PROOF_S075_20260830.md`.)
> **The occupied-shadow absorber (S076) `[T-chain + M]`**: containment on the `e₁ ≠ 0`
> stratum **derived modulo one k-free law**. Chain (all `[T]` one-liners over the S075
> block): `fold(im Ψ_Z^{ring}) = im Ψ_Y^{ring}` (only escape room = the shadow's phantom
> quotient; `Q_Y = 0` on 60/160 stratum states — trivial there); the absorber-class map
> `π̄: Q_Z → Q_Y` descends; antipodal twin sources collapse under the fold. **The
> joint-certificate theorem `[T]`**: augmenting the absorption with occupied-shadow, the
> transpose kernel = `{(μ,ν): ν ∈ ker Θ_Y^T, (Ψ_Y^Tμ + 𝒞^Tν)|_{occ(Y)} = 0}` — the
> pair-certificate equation relaxed off-support; the fiber symmetry forces `ν` stationary;
> the `e₁/b₁`-terms of `𝒞^T|_{occ}` are the interaction's seat. **The law `[M — 2,073/2,073]`**:
> every absorbable winding on the stratum has an absorber with **occupied-supported
> shadow** (doubled contrast: 7,378 failures, 6,354 kernel-rescued, 1,024 = the S075
> violations — census triangulated). **(L-row) `[M — 160/160]`**: every joint
> certificate's `R`-row lies in `rowspace(A′) + ring-cert rows` (fails on exactly the
> 112 strict-failure doubled states). **Theorem modulo (L-row)**: joint solvability ⟹
> occupied shadow ⟹ containment. One derivation owed: (L-row), through the double-tower
> carry calculus. (`notes/PRIZE_PROOF_S076_20260831.md`.)
> **The bound-state law (S077) `[T ×4 + M]`**: the box frame unifies the glue. **The
> boundary identity `[T]`**: `⟨λ_H, R_Zk⟩ = ⟨δ, p|_{unocc}⟩` — a joint certificate reads
> exactly the absorber's interior (`ξ` dies by stationarity, walls by Dirichlet);
> absorber-independence via **kernel silence** `𝒞(π ker Ψ_Z) ⊆ im Θ_Y` `[T]`. **The
> defect theorem `[T]`**: defects of joint certificates = `((π ker Ψ_Z)|_{unocc})^⊥`
> exactly; hence `joint = pair + wall-certs ⟺ K-surj` — the measured 544/544 correlation
> derived. **The unification**: (L-row) ⟺ **the bound-state law** (`p_k|_{unocc} ∈
> (π ker Ψ_Z)|_{unocc}`) ⟺ occupied-shadow absorber; implies containment; equals it on
> K-surj states. K-surj does NOT stratify by `e₁` (96/64 on the stratum) — on 64 stratum
> states the law is strictly stronger than the absorber-shadow lemma and still holds;
> doubled failures sit exactly where the law degenerates to plain containment. **Gap
> coordinates `[T]`**: `digit_d(F) = ⟨ρ_d(Z),k⟩` (`d < H2`; fold = w-truncation), so the
> open law = `span{Y-gap rows} ⊆ span{Z-gap rows} + rowspace(A′)` — Lucas/Merkle-path
> objects, the engine's own frame. Open core, in box words: **interior completeness** —
> wall-sourced radiation excites only bound modes, when the interaction is on.
> (`notes/PRIZE_PROOF_S077_20260831.md`.)
> **The one ruler (S078) `[T ×5 — 544 states, 32,021 moves, zero failures]`**: in
> `w`-coordinates fold = truncation, and **truncation truncates depth profiles**
> (`D(V mod w^{H2}) = D(V) ∩ [0,H2)`, two lines from the 1-dim grading), so with occupied
> equivariance (`fold(im A′(Z)) = im A′(Y)`, same for ring images): **`G(Y) = G(Z) ∩
> [0,H2)` — THE GAP SEQUENCE IS HEREDITARY: the whole tower carries one ruler, read by
> octaves.** **The truncation criterion**: reduction commutes with truncation, so
> `fold(R_Zk) ∈ im A′(Y) ⟺` the low gap coordinates of `R_Zk` vanish — shadow absorption
> IS low-gap vanishing. **The collapse**: downward detection = low-gap detection; the
> visibility filtration = the depth filtration of the gap vector; persistence (16/64/576)
> = the leading gap-octave; the bound-state law = "ring-absorbable ⟹ low-gap-clean"
> (scaffolding, off the critical path). **THE REMAINING OPEN PROBLEM, stated exactly —
> the survival law `[C]`**: for every phase member and every odd kernel move, the
> winding's gap vector over the one ruler is nonzero. Proved boundary: `g₀ = ⟨ρ,k⟩` `[T]`;
> leading-depth-in-gap 76% `[T]`; base two conductors `[T-enum]`; open set quantized
> `≡ {2,4} mod 8` `[M]`. (`notes/PRIZE_PROOF_S078_20260831.md`.)
> **The dispersion (S079) `[T + M + X]`**: the band dictionary (D = allowed bands, G =
> band gaps; survival = forbidden-band radiation). **The interference form `[T]`**: odd
> moves are units (`v(k̂) = 0 ⟺ |k|` odd); `e₂` is a unit, so the leading cancellation
> is the sampler beam against the pair beam with the interaction beam `ê₁k̂²` the only
> corrector (absent on doubled — the stratification's interference reading); the kernel
> = forced destructive interference through `H` digits, `v(Rk)` = the overshoot. **The
> coboundary 2-power law `[T — 6,016 asserts]`**: `v(c(y^j)) = 2^{v₂(j)+1}` — the
> c-channel supplies only 2-power depths, shell-thinned; its leading digit reads the
> move's minimal-shell parity `[P]`. **THE SPECTRAL EXCLUSION `[M — new, ~230k, both
> strata, zero hits]`**: `v(Rk) mod 8 ∉ {6,7}` for odd kernel moves — conditional Lucas
> dependency of `ρ₆, ρ₇` on lower levels. **Correction (owned)**: S053 §3's `{2,4} mod 8`
> is scope-limited — absorbed depths at `≡ 0 mod 8` exist on both strata; corrected:
> absorbed ⟹ even and `∈ {0,2,4} mod 8` = spectral exclusion ∩ evenness (odd-depth law
> re-verified: 176 odd image depths, never hit); banner on S053. Refuted candidates:
> `v(e₂+1)/v(e₁)` always-2-power (32/16 exceptions). Next: derive the spectral
> exclusion. (`notes/PRIZE_PROOF_S079_20260831.md`.)
> **The exclusion decomposed (S080) `[T-chain + M ×2]`**: the functional frame `[T]` —
> `[q=1] = bit_κ(σ)` (the mid-band is one binary digit of the sum), the rowspace supplies
> every class functional, so leading-depth exclusions are span statements and parity makes
> the dual two-horned. **The triple-run reduction `[M — universal, 544/544 + 344/344]`**:
> `ρ₇, ρ₁₄, ρ₁₅ ∈ span{lower} + rowspace` — digit indices containing three consecutive
> bits reduce; **no winding of any parity ever leads at 7, 14, 15** (zero in full scan;
> 10 and 12 genuinely led). **The depth-6 dichotomy `[M — 486+58 = 544/544]`**: either
> `ρ₆` reduces (horn A) or **the parity is captured below** (`1⃗ ∈ span{ρ₀..ρ₅} +
> rowspace`, horn B — no odd move survives to depth 6; depth 6 is then an EVEN-SECTOR
> spectral line: 10,788 even windings, zero odd — superselection). **⟹ the S079
> spectral exclusion is a theorem modulo the two span laws** `[T-chain]`. Killed
> in-round: the naive universal dual; ladder parity-quantization; the v ≠ 3,5 prediction
> (odd windings at 3, 5 exist: 540/977). Derivation targets named: (D1) the triple-run
> carry identity (three-addend addition pins the carry through a run; R691's cell
> arithmetic is the d = 0 precedent); (D2) the dichotomy's state branch.
> (`notes/PRIZE_PROOF_S080_20260831.md`.)
> **The three-level emitter (S081) `[M + frame]`**: the generalized pattern behind
> S079–S080 — **the winding's digit ladder is the correlation ladder of a bounded-memory
> process** (three-addend addition = a Markov chain with carry state `γ ∈ {0,1,2}`, a
> dimension-3 transfer channel): new information only at single-bit digits (the 2-power
> depths — the coboundary's 2-power supply is the operator-side face); ≤ 1 extra bit per
> window (the bond bit); nothing at length-3 runs (the triple-run law = a selection
> rule — a three-level emitter has no independent third-order line). **THE ONE-BIT LAW
> `[M — 544/544]`**: within the first octave, all eight `ρ_d` add AT MOST ONE dimension
> beyond `{ρ₀,ρ₁,ρ₂,ρ₄}` + rowspace (excess 0 on 448, exactly 1 on 96, never more); the
> bond bit = the parity on 468/544, per-octave/local at `H = 16` (244/344). **The
> survival law reprogrammed**: the per-octave ladder collapses to ~5 lines (four
> fundamentals + one bond bit); the engine = **a conserved parity charge walking down a
> tower of 3-state channels must be emitted at some gap line** — zero-point radiation of
> a pumped three-level tower; level 0 = the DC line, gap-level theorem = gap
> fundamentals, S080 = the selection rules; open = the charge cannot circulate in
> allowed lines forever. Derivation program: (D1) rank-3 factorization of the length-3
> window; (D2) the channel-capacity count; (D3) the parity tie; then the finite-state
> survival argument. (`notes/PRIZE_PROOF_S081_20260831.md`.)
> **The generalized chain (S082 + SYNTHESIS_THE_EMITTER) `[M ×3 + the re-layering]`**:
> the arc S071–S081 synthesized (`notes/SYNTHESIS_THE_EMITTER_20260831.md`, seventh in
> the chain). Exploration: **the selection rules are SIEVE-FREE** — the triple-run
> reduction holds on 140/140 arbitrary random multisets (no sieve, no phase, no
> membership): pure theorems about three-addend addition, so (D1)/(D2) decouple from the
> member structure and are provable once by transfer-matrix rank. **Parametric in `j`**:
> for 5-subsets (5-state carry channel) 4-runs reduce 70/70 while 3-runs are
> non-universal (1 witness) — the saturation window tracks the carry-state count:
> safety(`j`)'s selection rules = the channel capacity of its own addition. **Emission
> quantization partial**: parity ∈ gap rows 384/384 (the engine, dually re-confirmed);
> naive skeleton 268/384, pure 2-powers 180/384 — the per-octave-bond skeleton is the
> refinement. **THE RE-LAYERED CHAIN**: Layer A arithmetic (universal, sieve-free carry
> theorems — owed) / Layer B geometry (the one ruler `[T]`) / Layer C member structure
> (gain formulas pin the gaps) / Layer D the charge (parity must be emitted — the one
> clause) / Base `[T-enum]`. (`notes/PRIZE_PROOF_S082_20260831.md`.)
> **The Lucas basis, the master equation, and the cubic (S083) `[P — symbolic round,
> asserts queued]`**: **the Lucas-basis theorem** — writing the integer triple polynomial
> `P_i = Σ_{τ∋i}x^{σ_τ}` in the basis `(1+x)^D`, Lucas inversion gives
> `c_m = Σ_{σ⊇m}coeff_σ`, so **the three bands are the three coordinate blocks**
> (`N_d = c_d`, `ρ_d = c_{H+d}`, q=2-band = `c_{2H+d}`) — rowspace = the low block,
> heredity = block truncation: one coordinate system. **The window equations**:
> `P_i = x^{a_i}E₂^{(i)}`, support in `[a_i, a_i+2H−2]`. **THE MASTER EQUATION**:
> `c_m(E₂) ≡ Σ_{D<D', D+D'=m} c_Dc_{D'} + C(c_{m/2},2) (mod 2)` with `c_D(E₁) =
> #{a ⊇ D}` the up-set counts — **the winding is a quadratic form in the support's
> up-set counts**; fundamentals = diagonal/Frobenius terms; one bond bit = pairwise-only
> off-diagonal; triple-run saturation = no third-order source (`E₂` has degree two);
> parametric: `E_j` degree `j` ⟹ bond dimension = degree (the measured `j=5` boundary =
> the degree-5 instance). **The cubic**: `Σ_i x^{a_i}E₂^{(i)} = 3E₃` (Euler);
> `Σk_iP_i = ∂_kE₃` — the winding of a move is the polarization of the cubic; S045's
> conjugation invariance = Euler's identity; Newton `6E₃ = E₁³−3E₁E₁(x²)+2E₁(x³)` (one
> division by 2 = the kill layer). **Safety(3), final analytic form: the cubic `E₃` of a
> pair-free configuration is non-singular over the two-digit ring in the Lucas basis —
> the gradient never vanishes mod the image.** (`notes/PRIZE_PROOF_S083_20260831.md`.)
> **The Vandermonde (S084) `[P — symbolic round, asserts queued]`**: the determinant
> behind safety. **The interpolation identity**: `g_k(T) = Σ_i k_iu_iΠ_{j≠i}(T−u_j)` has
> `g_k(u_i) = k_iu_if′(u_i)` and coefficient ladder `[T^{n−1−j}]g_k = ±Σ_i k_iu_ie_j(u∖i)`
> — **one interpolator carries the windings of every order `j`** (safety(j) unified from
> one formula; `j = 2` = the engine's polarization). **The determinant theorem**:
> `det(k ↦ coefficients) = unit·Δ`, `Δ` = the character Vandermonde, and by the ruler
> **`v(Δ) = Σ_{i<j}2^{v₂(a_i−a_j)}` = the total ruler mass** (`v(f′(u_i)) = E_i` — the
> S037 ledger IS this theory; `ΣE_i = 2v(Δ)`); corollary: **the invisibility budget** —
> a nonzero move hides only up to `v(Δ)` (the injected inequality the compass demanded).
> **Pair-freeness = the budget cap**: the ruler's max `h` occurs only at antipodal
> separation, so pair-free ⟺ every factor `≤ h/2`; the doubled stratum = the `Δ = 0`
> limit (the S075 stratification's determinant reading). **Cramer's bridge**: the
> survival law ⟺ `v(det V_{n−3}(k)) − v(Δ)` below the gap threshold at the middle block
> — the S037–S038 estimates are its two sides, the S083 blocks say which digit. **The
> Hankel reading**: the odd move's atomic measure (odd = unit) on 2-adically separated
> atoms cannot kill its low moments at the kill digit — the campaign as the two-digit
> refinement of one classical fact. Owed: the block-level Cramer inequality; the mod-4
> sign bookkeeping. (`notes/PRIZE_PROOF_S084_20260831.md`.)
> **The descent lemma (S085) `[P — derived, hand-verified ×2; assert queued]`**: safety
> in valuation form — `{ζ^s}` integral basis + `v(2) = h` give **safety(3) ⟺
> `v(e₃(U)) < 2h` for every pair-free `U`**; phase is free (Frobenius `p₁² ≡ p₂` makes
> `6e₃ = p₁³−3p₁p₂+2p₃` automatically even); the three beams = Newton's identity;
> pair-free ⟺ squaring injective ⟺ `gcd(f(T),f(−T)) = 1` ⟺ the S037 norm form
> squarefree. **THE DESCENT LEMMA**: for ANY multiset of `2h`-th roots (no sieve, no
> pair-freeness, no mass): **`e₃(U) ≡ 0 (mod 4)` ⟹ `e₃(U²) ≡ 0 (mod 2)`** —
> kill-failure at `2h` forces PHASE at the shadow. Proof: Newton k=3 + `2e₂ = p₁²−p₂`
> give `(★) 2p₃+p₁³ ≡ 3p₁p₂ (mod 8)`; square to mod 16, reduce mod 8 via `p₃² ≡ p₆`,
> `p₂² = p₄+2E₂′`, `p₁² = p₂+2e₂`; exact cancellation leaves `p₆+p₂³+p₂E₂′ ≡ 0 (mod 2)`;
> the shadow's Newton converts this to `Ē₃ ≡ 0 (mod 2)`. ∎ Consequences: **safety holds
> outright when the shadow breaks phase** (a stratum falls analytically; the hard core =
> the phase towers, as measured); the lemma is Layer-A material (universal carry
> theorem = the analytic face of the recursion layer); the per-octave residual = exactly
> the information dropped in the squaring (the mod-16 layer + the `2X` sampler-pair
> terms). **Program**: the mod-16 refinement — descend phase for free, pay for the kill
> per octave with one explicit congruence, let the enumerated base refuse the last
> payment. (`notes/PRIZE_PROOF_S085_20260831.md`.)
> **The spin cube (S086) `[P — boolean re-foundation; method note banked]`**: user
> directive — Newton/sums/Gaussian/residuals are for theorems and validation only; the
> crack goes through the 2-adic ultrametric + strong anti-chain + boolean ring. **The
> boolean antipode**: `+h` on `ℤ/2h` = XOR with the top bit — the UNIQUE carry-free
> translation; hence pair-free ⟺ `T₀ ∩ T₁ = ∅` ⟺ the configuration is a spin
> assignment on a shadow SET (the S065 spinor + S085 injective squaring in one line;
> pair-freeness is boolean — why the elementary form has no ring). **THE ANF LADDER
> (finiteness theorem)**: `e₃(U) = C₀ − 2L(t) + 4Q(t) − 8Λ(t)` EXACTLY (`C₀` = all-plus
> triple sum; `L` = columns; `Q` = pair-columns/Hessian; `Λ` cubic) — **degree three, so
> mod 16 sees everything**: the two-digit system is the `(−2)`-adic ANF filtration
> (mod 2 spin-blind = phase; mod 4 = affine/columns; mod 8 = quadratic/bond bits;
> mod 16 = cubic, then nothing); `j`-subsets give degree `j` — "all records identical"
> at the statement level. **The exit theorem re-derived in three lines**: mod 4 only two
> layers survive, so safety(3) ⟺ for every shadow set with `C₀ ≡ 0 (mod 2)`:
> `[C₀/2]` avoids the mod-2 column span — the protocol's `F ∉ im A` from scratch, spin
> quantified away. **Mechanism program**: leading digits sit on the odd-up-set
> anti-chain (isosceles pins non-collisions); **sporadics = the carry-collision locus of
> the join lattice** (disjoint joins low/pinned, overlaps carry deeper) — classify the
> finite carry patterns per octave, meet on-locus strata with the descent (S085) and the
> base. (`notes/PRIZE_PROOF_S086_20260831.md`.)
> **The collision locus, classified (S087) `[P — symbolic]`**: the three-addend **carry
> automaton** (states `{0,1,2}`; rise `0→1` needs `t ≥ 2`, plateau at 1 needs
> `t ∈ {1,2}`, excursion `1→2` needs `t = 3`, `2` unreachable from `0`; mid band =
> `γ_κ = 1`). **The classification**: every mid-band triple's carry word = (rise,
> plateau, excursions) — the rise is a PAIR-collision event (two points share bit `r`),
> a 2-excursion is a TRIPLE-collision event (all three share the bit) — finitely many
> labels per octave. **THE STATE–DEGREE CORRESPONDENCE**: carry state `g` ↔ interference
> degree `g+1` ↔ ANF layer `(−2)^{g+1}` — the carry bound `γ ≤ 2` and the ANF degree
> bound `≤ 3` are THE SAME FACT (bounded memory = bounded degree; `j`-subsets:
> `γ ≤ j−1` ↔ degree `≤ j` — the S082 saturation law's two faces unified). **The
> locus**: `L(S) = {m with an overlapping representation from the zeta support}`; OFF
> the locus every coordinate is a pure subset-convolution (boolean, isosceles-pinned);
> ON it, finitely many labeled carry strata — the campaign's sporadics are on-locus
> labels. **Alive lines**: off-locus coordinates with odd subset-convolution are
> guaranteed nonzero — the certificate sits at a disjoint join of the odd-up-set
> anti-chain (S052's closed mystery, mechanized: the join geometry varies with `S`,
> lawfully). **Survival on the locus**: survival holds wherever some disjoint join lands
> on a middle-block gap; the residual = all alive lines in allowed bands — the exact
> home of layers 2/3, each residual state carrying a finite carry label, to be met by
> the S085 descent + the base. Next: the join-geometry lemma.
> (`notes/PRIZE_PROOF_S087_20260831.md`.)
> **The conspiracy problem (S088) `[P — the reframed chain]`**: the five-layer chain —
> **Statement** (safety ⟺ per phase SET `S`: `[C₀/2]` avoids the mod-2 column span;
> spin quantified away, pair-freeness consumed at the top) · **Grading** (the question
> is AFFINE — degree ≤ 1; higher ANF layers only at mod 8/16; uniform in `j`) ·
> **Decomposition** (off-locus = boolean partition parities of `Ŝ`; on-locus = finite
> carry labels) · **Closure** (alive lines at gaps; the descent `[P]`; the base
> `[T-enum]`) · **Dissolved**: the doubled-stratum scoping (the descent is
> multiset-general — pair-freeness used exactly once). **THE OPEN PROBLEM REFRAMED —
> the conspiracy problem**: no phase set has its 3-partition parity function spanned by
> its 2-partition point families; a counterexample needs (a) **join confinement** (every
> disjoint join of the odd-up-set anti-chain in the allowed bands — extremal set
> theory: Sperner/Kruskal–Katona territory, a new toolbox) and (b) **on-locus
> alignment** (finite carry-label case list), then must survive the descent to the base.
> Old items mapped: survival cascade → (a)+(b); glue laws → scaffolding; S052's
> which-gap mystery → the first disjoint join at a gap; phase towers → `[M]` with one
> octave derived (S085 precision note added — "all the way down" was over-broad, owned).
> (`notes/PRIZE_PROOF_S088_20260831.md`.)
> **TIV, the Kneser graph, and the matching parity (S089) `[P + P-frame]`**: **THE TIV
> ANSWER `[P]`** — TIV is the gauge group of the kill layer: the spin word acts on `e₃`
> mod 4 only through the affine term `2L(t)`, so the complete TIV-invariant is the exit
> class `[C₀/2] mod span{N_x}`; the sampler's zero entropy = the columns' gauge
> invariance; O3's per-prime TIV = the same free datum read mod `p` (ramified gauge /
> split certificate — one degree of freedom). **The Kneser tightening `[P-frame]`**: the
> alive lines live on the disjointness graph of `Ŝ` (an induced Kneser subgraph);
> join confinement's extreme case = `Ŝ` an INTERSECTING FAMILY — EKR territory, maximal
> families classified, canonical = STARS — **the star's center is the corpus's anchor**:
> the anchor law is the EKR-extremal face of join confinement. **The determinant in
> boolean form `[P]`**: mod 2 determinant = matching parity; the ultrametric echelon =
> the greedy leading matching (isosceles = its uniqueness); unique matching ⟹ odd
> permanent ⟹ the certificate exists (LGV mod 2, anti-chain as the uniqueness source);
> exit theorem, graph form: safety ⟺ some gap minor has odd matching parity — the
> sporadics = the DOUBLE-MATCHING locus (= the collision locus). **The conspiracy
> tightened**: (a′) `Ŝ` intersecting-like (EKR-squeezed) + (b′) every gap minor's parity
> evened by a collision + (c′) phase — then descent + base. Next theorems: the EKR step
> (star/anchor normal form), the matching step (the anchor's down-set supplies the
> unique matching), the mod-16 iteration. FIR+AIR parked for assembly.
> (`notes/PRIZE_PROOF_S089_20260831.md`.)
> **The exchange rule (S090) `[P + X-owned]`**: **CORRECTION — S085's descent lemma is
> TRIVIAL as stated**: `e_j(U²) ≡ e_j(U)² (mod 2)` for every `j` (Frobenius on index
> subsets, one line), so top phase alone forces shadow phase and the S085 conclusion
> never used the kill digit — four Newton lines for a one-line fact; banner on S085;
> the phase tower (all levels, all `j`) is trivial; the S086 method warning vindicated
> on our own lemma. **THE LAYER RULE**: ANF degree `d` lives at 2-adic depth `d`;
> mod 4 sees `d ≤ 1` (affine, ∀j); the ladder resolves at `2^{deg+1}` — "mod 16 sees
> everything" is the `j = 3` instance. **THE EXCHANGE RULE**: `(y+2^mt)² = y² +
> 2^{m+1}yt + …` — squaring gains EXACTLY one digit, and everything below it is the
> Frobenius image of phase; a two-digit (mod-4) hypothesis, Newton-shifted once, squares
> to mod 16 of which mod 8 is trivial: **the first genuine descent content lives at 4×
> the hypothesis modulus — nothing about 16 is special**. The two sixteens (`2^{j+1}`
> degree-driven vs `4×4` hypothesis-driven) coincide only at `j = 3` — disentangled.
> **THE PRICE LIST (the architecture, derived)**: phase descends free forever; each
> further digit costs one squaring's new layer; kill-failure has no spare digits ⟹
> iterated kill-descent is never free ⟹ the mod-16 layer yields at best the PER-OCTAVE
> ALTERNATIVE (shadow kill-failure OR an explicit collision relation) — the engine's
> layers 2/3 exist because squaring cannot mint two digits. Program: extract the
> alternative at mod 16 in closed form; refute the collision branch stratum-wise via
> the EKR/matching analysis (S088–89); iterate to the base.
> (`notes/PRIZE_PROOF_S090_20260831.md`.)
> **The descent equations (S091) `[P — exact, hand-verified ×2]`**: from
> `Π(1−su_i²) = E(√s)E(−√s)`: **`Ē_j = e_j² − 2D_j`, `D_j = Σ_{i≥1}(−1)^{i+1}
> e_{j−i}e_{j+i}`** — one equation per record per octave, exact over `ℤ[ζ]`
> (`Ē₁ = e₁²−2e₂ = p₂` ✓; `Ē₃ = e₃² − 2(e₂e₄ − e₁e₅ + e₆)`; checks on `{1,i}` and
> `{1,i,−1}` ✓). **The slogan, verbatim**: phase rides free (`Ē_j ≡ e_j²` mod 2 — the
> diagonal/Frobenius term); the tower sells one digit — **given top phase, the shadow's
> kill digit = `D_j mod 2 = Σ e_{j−i}e_{j+i}`; for the triple record: `e₂e₄ + e₁e₅ +
> e₆ (mod 2)`; kill-failure descends one octave ⟺ `D₃ ≡ 0 (mod 2)`** — the per-octave
> toll booth in closed form. **The S037 norm equation IS this system** (coefficients of
> `f(T)f(−T) = A² − wB²`; diagonal = `A²/B²`, `D_j` = the `A·B` interference).
> **Placement (honest)**: the equations characterize kill-towers exactly (a
> counterexample's tower = all-phase + kill ladder `2D₃^{(ℓ)}`; it reaches the refusing
> base iff `D`-vanishing) and hand the conspiracy machinery per-level data (`D₃ mod 2`
> = 2-partition parities, anti-chain-analyzable; `D₃ ↔ w_Z` identification flagged);
> they do NOT refute a top counterexample by descent alone — the refutation stays
> upward (the conspiracy problem). Combined system: `Ē_j = e_j² − 2D_j` down,
> `e₃ = C₀ − 2L(t) + 4Q − 8Λ` up, safety ⟺ `[C₀/2] ∉ span{N_x}`.
> (`notes/PRIZE_PROOF_S091_20260831.md`.)
> **The dark state problem (S092) `[translation round]`**: the remaining open problem in
> the wave/box framing — **THE NO-DARK-STATE THEOREM (open)**: every phase member is
> dark at leading order (classical interference vanishes — free, Frobenius); open: **no
> pair-free (maximally polarized) chord can stay dark at the first quantum correction
> (mod 4)** — it must radiate into a band gap at some octave. A dark chord would need,
> at every octave simultaneously: spectral confinement (all alive lines in allowed
> bands — the EKR/anchor squeeze), evened matchings (every gap dimmed by an
> exactly-tuned carry collision — the double-matching locus), and vanishing sideband
> tolls (`D₃ = e₂e₄+e₁e₅+e₆ ≡ 0 mod 2` down the square-tower) — then still meet the
> bright enumerated base. Physics reading: dark states need fine-tuned matching;
> maximal polarization deletes the tuning freedom; **the anchor = the unpaired spin =
> the zero-point radiator whose line cannot be dimmed** — "one-more-carry = zero-point
> energy" as the campaign's oldest form of the claim. Full translation ledger in the
> note. (`notes/PRIZE_PROOF_S092_20260831.md`.)
> **The dark-state synthesis + the bright line (S093 + SYNTHESIS_THE_DARK_STATE)**: the
> S082–S092 arc banked (eighth synthesis: two closed-form equation families — `Ē_j =
> e_j² − 2D_j` down, `e₃ = C₀ − 2L + 4Q − 8Λ` up — around one statement; two owned
> corrections; the open core named in three vocabularies). **THE BRIGHT-LINE THEOREM
> `[P — proved]`**: for the top pair-coordinate `m* = D₁+D₂` of the zeta support:
> `coord_{m*}(E₂) ≡ 1 + [2|m*]·C(c_{m*/2},2) (mod 2)` — the extremal pair is unique
> (total order), the midpoint is strictly between the top two hence outside `Ŝ`;
> corollaries: `m*` odd ⟹ **alive unconditionally**; `m*` even ⟹ dimmed **iff
> `c_{m*/2} ≡ 2 (mod 4)`** — the dark-state tuning is explicit, localized, and
> mass-condition-shaped (a dark chord needs a mass-clone at the exact midpoint of its
> two leading harmonics, one coincidence per line per level). **THE TOGGLE LEMMA
> `[P — proved]`**: `Ŝ(S∖x) = Ŝ Δ ↓x` — column supports in closed form; the span
> problem is a set-system problem (down-sets vs the support), feeding EKR. **The anchor
> lemma exactly posed `[P-frame]`**: the bright line's certificate question = a
> hit-parity count over `{x ⊇ D₁}, {x ⊇ D₂}` (both counts ODD — the zero-point
> parities) + gain events; one finite computation shape, next target.
> (`notes/PRIZE_PROOF_S093_20260831.md`, `notes/SYNTHESIS_THE_DARK_STATE_20260831.md`.)
> **The moment planes (S094) `[P — generalized formulas; S083 precision owned]`**: over
> ℤ the Lucas coordinates of `E₁` are **the binomial/Mahler moments `b_j = Σ_x C(x,j)`**
> (up-set counts = their mod-2 shadow — S083's phrasing was the mod-2 statement); the
> state is ONE integer sequence, records are polynomials in it, digits by Kummer — the
> p-adic Fourier/Mahler frame. **Generalized master equations**: Frobenius-with-carries
> `coord_m(E₁(X²)) = Σ_{i+2j=m}2^i b^{(i,j)}` (digit 0 doubles indices; each deeper
> digit brings one mixed moment family); exact `coord_m(E₂)` formula, all digits, no
> sets. **THE DIGIT IDENTITY**: `C(c,2) ≡ bit₁(c) (mod 2)` — the diagonal is a digit;
> hence **the two-plane principle**: `coord_m(E₂) ≡ Q_m(bit₀ b) + bit₁(b_{m/2})` —
> quadratic in the moments' first digit plane, one linear read of the second; `E_j`:
> degree-j in plane 0, descending in higher planes, terminating — one graded system for
> all records; phase constrains plane 0, the kill is decided by plane 1 (the S093
> dimming condition = `bit₁(b_{m*/2}) = 1`). **The open problem, moment-plane form:
> no admissible sequence can tune plane 1 against plane 0** — an affine plane-1
> subspace determined by plane 0 must avoid a target class and cannot; the anchor =
> the odd plane-0 read whose plane-1 partner is unconstrained (the zero-point freedom).
> Named next: **the plane-1 rank lemma** (the dark chord's affine plane-1 conditions
> outnumber the available plane-1 freedoms — a rank comparison of two explicit linear
> systems). (`notes/PRIZE_PROOF_S094_20260831.md`.)
> **The dark equation (S095) `[P — the collapse; three mod-4 hand checks]`**: with
> `Ψ(f) = E₂f − E₁f^{(2)} + f^{(3)}` over ℤ (columns `N_x = Ψ(X^x)`; Euler `ΣN_x =
> Ψ(E₁) = 3E₃`): **the kill class is the carry of the column sum** (`F ≡ ½ΣN_x^ℤ mod 2`
> — "one-more-carry" as a global identity); a dark chord's entire condition collapses to
> **ONE OPERATOR CONGRUENCE: `Ψ(E₁) ≡ 2Ψ(G) (mod 4)`** for a sub-word `G` (= the spin
> word; `K` vs `K^c` = the TIV gauge), hence **SAFETY(3) ⟺ THE NO-SELF-HALVING LAW:
> `Ψ(E₁^S) ≢ 2Ψ(G) (mod 4)` for every set `S` and sub-word `G`** (mod-2 part = phase;
> expected `j`-uniform). Supporting identities: **`E₃ ≡ E₁E₂ + E₁³ + 3P₃ (mod 4)`**
> (checked on 1/2/3-point configurations); the digit equation **`Ψ̄(G) = 𝔉(S)`,
> `𝔉 = D₁[P₃ − E₁E₂ − E₁³]`** — safety ⟺ the source `𝔉(S) ∉ im Ψ̄|_words` per phase
> set; `𝔉` in beam form = second digits of the three beams ⊕ pairwise meets (the meet
> interference; `D₁(E₁³)` = the R691 cell digits; plane-1 read driven by plane-0). The
> generalized mechanism: **the carry of the sum escapes the span of the summands** —
> an operator built from a set cannot have its Euler-carry inside its sub-word image.
> Next: `𝔉`'s alive line vs the image (bright-line/toggle/moment instruments now aim
> at one vector). (`notes/PRIZE_PROOF_S095_20260831.md`.)
> **The wrap window (S096) `[P — long push]`**: **the sub-word split** — trading
> `G⁽³⁾` for K's Newton cube and splitting `E₁ = G+H`: `3E₃^S ≡ 2[(E₂^K + E₂^{K^c})G +
> GG⁽²⁾ + G⁽³⁾] (mod 4)` — cross-sector pairs `GH` cancel; the dark payment is
> within-sector pair data (the elementary form's within/across split from the operator
> side; closure check exact). **THE WRAP-WEIGHT THEOREM**: over ℤ the reduction ideal is
> NOT `(w̃^{2h})`: `w̃^{2h} = −Σ C(2h,j)w̃^j` with `v₂C(2h,j) = (κ+1) − v₂(j)` — **the
> wrap weights are the CO-RULER; the unique weight-1 coordinate is `j = h`: the mid
> band is the only window where the wrap is barely even — the kill layer's location
> derived in one line from `C(2h,h) ≡ 2 (mod 4)`**; every overflow `2h+r` deposits
> `2·odd` at `h+r` plus weight-≥2 debris (a shift-invariant 2-multiplier into the mid
> window). **THE TOP-TRIPLE DEPOSIT**: the cubic's top coordinate is a UNIT at
> `σ_max = x₁+x₂+x₃` (three largest points, unique by total order); reduced, it
> deposits `2·odd` at `h + (σ_max − 2h)` — **an odd seed in the kill window determined
> by the three largest points alone**; the dark equation demands the sub-word's pair
> data counterfeit it. **Localized program**: (1) the deposit parity lemma (the extremal
> triple ladder's parity at the window; ties = the S087 collision residual); (2) the
> reach lemma (the RHS bracket's extremal reach via bright-line/toggle on `K, K^c`);
> pair-freeness = distinctness + budget, injected at one window.
> (`notes/PRIZE_PROOF_S096_20260831.md`.)
> **The rotation rigidity and the pincer (S097) `[P — long push]`**: **the split dark
> equation** `E₃^K − E₃^{K^c} ≡ E₂^K·H − E₂^{K^c}·G (mod 4)` — antisymmetric under the
> TIV gauge, and IT IS THE ELEMENTARY FORM (expanding `e₃` of the signed configuration
> by spin-down count): **the operator collapse, the exit statement, and the elementary
> form are one equation** — the chain verified as a single object from three sides.
> **THE ROTATION RIGIDITY THEOREM `[P — new]`**: the unique-maximum principle — the top
> triple's class has coefficient ±1, so `σ* = x₁+x₂+x₃ < 2h` breaks PHASE outright
> (mod 2); with rotation invariance: **phase forces `x₁+x₂+x₃ ≥ 2h` for every rotation
> ⟺ the consecutive-gap inequality `3g₀ + 2g₁ + g₂ ≤ h` at every point** (integer
> boundary slack queued) — phase members are GAP-EQUALIZED: archimedean rigidity
> extracted from the 2-adic sieve by pure rotation. **THE COUNTERFEIT CONDITION**: at
> the class `s* = σ* − 2h` the wrap seed forces **direct mass `≡ 2 (mod 4)`** — a
> cascade of forced class-multiplicities down the extremal ladder. **THE PINCER
> (endgame)**: darkness owes archimedean SPREAD (§2) + 2-adic CLUSTERING (S037–38
> ledger) + exact counterfeits at every extremal rung (§3) — two metrics, jointly
> infeasible above the base = the closing mechanism ("FIR + AIR meet at every rung"
> as the proof's shape). (`notes/PRIZE_PROOF_S097_20260831.md`.)
> **The symmetry ban (S098) `[P — long push; the raison d'être derived]`**: **the rung
> equations** — dark ⟺ signed class counts `≡ 0 (mod 4)`; unique extremal triples pair
> with companions at 2-adic distance `v₂ = κ+1` (**the sieve forces MAXIMAL-depth
> collisions exactly at the extremes**, where isosceles forbids accidental ones); the
> kill adds the per-rung sign conspiracy. **The sparse-halving law `[P, one line]`**:
> phase ⟹ every represented class has ≥ 2 triples ⟹ `#classes ≤ C(n,3)/2` — the
> triple sumset halved; in the sparse regime, Freiman–Ruzsa-type structure ⟹
> dyadic-coset clustering re-derived from the sieve side (quantitative step
> `[P-frame]`); with S097's spread the pincer pushes toward near-unions of dyadic
> cosets. **THE COSET COMPUTATION `[P, closed form]`**: a full coset's polynomial is
> `T^m − g^m` ⟹ `e₁ = ⋯ = e_{m−1} = 0`; unions of full `m`-cosets have `e₃ = 0` for
> every 2-power `m ≥ 2`: **full cosets are TOTALLY DARK — and every nontrivial 2-power
> subgroup contains −1, so they are exactly PAIR-FORBIDDEN: pair-freeness is precisely
> the ban on the symmetric dark states** — the hypothesis's raison d'être, derived;
> safety(3) = the ban propagates (brightness returns as symmetry breaks). **THE DEFECT
> ENDGAME**: dark ⟹ near-coset (pincer) ⟹ `e₃` = closed-form defect expansion (coset
> part contributes 0); proof = (1) the structure theorem (Freiman-with-ruler, open,
> named) + (2) the defect non-vanishing lemma (bright-line on the few defects, open,
> named) + (3) the base `[T]`. Scope flag owed: the elementary statement's
> mass/nontriviality quantifier (pin to THE_PROTOCOL's member scope at assembly).
> (`notes/PRIZE_PROOF_S098_20260831.md`.)
> **The spin cosets and the q-binomial calculus (S099) `[P — long push, closed forms]`**:
> **spin-coset structure** — every coset of a 2-power subgroup splits into antipodal
> fibers, so pair-free ∩ coset = a spin selection: the maximal pair-free sub-cosets are
> spin words on half-cosets (the spin cube self-similar inside every coset). **The
> q-binomial closed forms** (`q = ζ_m`, `e = 2h/m`, `q^{m/2} = −1`): the all-plus
> half-coset is a GP, `e_j = q^{C(j,2)}·[m/2 choose j]_q`, with exact valuations
> **`v(e₁) = h−e, v(e₂) = h−2e, v(e₃) = h−e`** (m = 8 cross-check ✓; ANF: mod 2
> spin-blind). **THE SINGLE-COSET BRIGHTNESS THEOREM**: `v(e₃) = h − 2h/m < h = v(2)` —
> no spin selection of a single coset is ever phase: bright by one valuation.
> **ULTRAMETRIC DOMINANCE**: in unions, within-terms lead at `h − 2h/m`, cross terms sit
> `≥ 2h − O(e)`; distinct coset sizes ⟹ unique leading valuation ⟹ never phase; **the
> only phase-capable symmetric structures = equal-size coset packets with aligned
> leading cyclotomic units** (an explicit finite condition per (m,k)). **The habitat
> cornered**: conspiracy ⟹ equal-size packets + bounded defects; and **a phase packet
> of equal m-cosets is itself a configuration one octave-block down — the analysis
> RECURSES and the base refuses**: the intended engine of the endgame. Remaining
> calculus: (1) unit-alignment condition, (2) the kill digit one deeper, (3) defect
> perturbation (bright-line on defects), (4) base.
> (`notes/PRIZE_PROOF_S099_20260831.md`.)
> **The packet law and the twisted family (S100) `[P ×3 + verdict]`**: **THE PACKET
> PHASE LAW `[P exact]`** — the ultrametric collapses the packet's phase to one line:
> phase ⟺ `v(p₃(P)) ≥ e = 2h/m` (P = the coset representatives; within-terms at `h−e`
> with common unit `E = q³[m/2 choose 3]_q`; cross terms proven deeper) — the recursion's
> gate is a POWER SUM. **The isometry and the isogeny `[P]`**: cubing (the sampler) is a
> ruler-ISOMETRY (`v(g³−g'³) = v(g−g')`); squaring (the fold) is the 2:1 ISOGENY halving
> the ruler; the packet's cube set is PAIR-FREE (distinct cosets exclude antipodal cubes
> since `−1 ∈ μ_m`). **SAFETY(1) IN ONE LINE `[P]`**: a pair-free set's sum has ±1
> coefficients at distinct power-basis positions ⟹ `v(p₁) < h` — safety(1) IS
> pair-freeness (classical anchor: Lam–Leung — vanishing sums in 2-power conductors are
> antipodal-pair combinations); bounds the gate (`v(p₃) < h`) but phase packets exist —
> the proof must go to the kill digit. **THE VERDICT `[P]`**: the packet's kill layer is
> the ANF ladder AT PACKET SCALE with a weight (`E`, the `p₃`-twist) — **the recursion
> preserves a FAMILY, not the statement: safety must be proved for the twisted family
> `{W·p_j-forms + pair terms}`, closed under the coset recursion** (the syzygy fact; the
> `±i` shell lives in the weights' `1+q²` factors; finitely many twist shapes expected
> by the isometry/isogeny classification). Endgame architecture: formulate the family,
> prove closure, verify at the base. (`notes/PRIZE_PROOF_S100_20260831.md`.)
> **The weight flow and the degree collapse (S101) `[P — long push]`**: **the family
> formalized** — `e₃(packet) ≡ A·p₃(P) + B·p₂p₁(P) + C·p₁³(P) + spin` with `A = E −
> W₂W₁ + W₁³/3`, `B = W₂W₁ − W₁³/2`, `C = W₁³/6` — cubic power-sum forms with ℤ[ζ]
> weights; the original statement = the Newton point `(2,−3,1)/6`; the recursion = an
> explicit **weight flow**. **The cone**: `v(A) = h−e`, `v(B),v(C) ≥ 2h−3e` — the
> `p₃`-dominant cone with margin `h−2e ≥ h/2`, preserved by the flow (induction
> well-founded and uniform). **THE DEGREE COLLAPSE `[P]`**: `p₃(P) = p₁(P³)`, cube
> image pair-free ⟹ `v(p₃) < h` (safety(1)) ⟹ the leading term never reaches the dark
> threshold alone; generic case (`v(p₃) < h−2e`): **darkness collapses to a twisted
> FIRST-DEGREE statement** — the spin winding must reproduce `A·p₁(P³)`'s class at
> exact depth (`j = 3` pushed to twisted `j = 1`); deep-gate case: finitely structured.
> **The shell-mismatch lemma (named, final)**: the target's leading unit carries the
> `(1+q²)` factor — the ±i shell (`v₂ = 1`) — while the spin columns' leading units
> live on the ±1 shell (`1+q^{odd}`): shells mismatch ⟹ ultrametric non-cancellation
> ⟹ no dark packet; the last derivation = a finite explicit cyclotomic-unit
> computation (the quarter-turn obstruction). **Architecture complete**: family → flow
> → cone → collapse → shell lemma → base `[T]`.
> (`notes/PRIZE_PROOF_S101_20260831.md`.)
> **The ramification ladder and the norm gate (S102) `[P + P-frame — pure 2-adic]`**:
> **the unit-digit ladder** — `U_i/U_{i+1} ≅ 𝔽₂` (residue field 𝔽₂ ⟹ equal-valuation
> elements ALWAYS cancel one step; S099–S101's "leading units" = unit-digit agreement
> lengths, precision owned); the units' own exchange rule (squaring doubles digits
> below the break `h`, shifts by `h` above). **THE RAMIFICATION LADDER IS THE RULER**:
> the breaks of `Gal(K/ℚ₂)` sit at the ruler values; the DEEPEST break (depth `h`) is
> the HALF-TURN `σ_{1+h}` — and by the banked LTE, **`⟨3⟩`'s unique involution IS the
> half-turn, while the antipode stays outside: TIV = the antipode's class in
> `(ℤ/2h)^×/⟨3⟩ ≅ {±1}` — the comma as ramification theory**. **The two-digit system
> derived**: phase = the sub-break Frobenius regime (free); the kill = the last break's
> arithmetic (the wrap window's weight-1 at `h`, the co-ruler, the mid band — one
> fact). **THE NORM GATE `[P-frame]`**: the shell-mismatch lemma's true form — the
> quarter-turn unit (`1+q²`, the ±i shell) is NOT a `⟨3⟩`-tower norm where the spin
> span's units are: an `H¹`-obstruction (ker N₃ / im(σ₃−1)) nontrivial BECAUSE
> `−1 ∉ ⟨3⟩`; expected concrete form: **one local Hilbert-symbol evaluation** (owed —
> finite, no sums). Safety = the one-bit cokernel left by the comma is actually hit —
> the norm gate stays shut. (`notes/PRIZE_PROOF_S102_20260831.md`.)
> **THE ASSEMBLY (S103) `[the conditional theorem]`**: the banked 2-adic inventory
> composes into ONE conditional statement — **Safety(3) holds modulo (G) THE
> TIV-FREENESS GATE** (the antipode-class target is never absorbed by the `⟨3⟩`-tower
> span — the norm gate; the comma's one-bit `H¹`-cokernel is hit; **deferred to the
> next arc**) **and (V) the verification pass** (assert queue S083–S102 + boundary/tie
> bookkeeping), with the marked equivalence links. The chain: statement layer (one
> equation, three faces: valuation/exit/no-self-halving/elementary, S085–S097) → the
> free layer (Frobenius descent, exchange rule, descent equations, the ramification
> derivation of the two digits) → the structure force (rotation rigidity, sparse
> halving + S037–38 clustering, the symmetry ban, spin-coset closed forms) → the
> recursion (packet law, twisted family, cone, degree collapse) → the generic route
> (one ruler, selection rules, 76%, one-bit law, alive lines — its firing statement IS
> the gate, identification `[P-frame]`) → the base `[T-enum]`. **Why one gate**: the
> comma is the only source of freedom — the sampler's tower holds the half-turn but
> not the antipode; the target carries exactly the antipode-class datum; every route
> reduces darkness to the span absorbing the one datum it structurally lacks.
> Residuals (honest table in the note): (G), (V), the firing⟺gate link, route-B
> quantitative steps (not needed by route A), precision bookkeeping, the member-scope
> quantifier. (`notes/PRIZE_PROOF_S103_20260831.md`.)
> **The forge, first heat (S104) `[P — TIV named]`**: **the sampler's fixed field is
> `ℚ₂(√−2)`** (computed via `ζ₈`: `σ₃` fixes `√−2 = ζ₈−ζ₈^{−1}`, negates `i` and `√2`);
> **the comma IS `χ_{−2}(−1) = −1`** (`χ_{−2}(3) = +1` — the sampler split, the
> antipode inert): **TIV = the quadratic character of −2** — conductor 8, kernel
> `{1,3 mod 8}`, norm form `x² + 2y²`, 2-adic non-norms `{5,7 mod 8}` (symbols
> checked). **Where the obstruction lives**: Hilbert 90 kills unfiltered `H¹` — the
> gate is invisible to crude cohomology; but every filtration window has
> `H¹(⟨3⟩,𝔽₂) = ℤ/2` — **the one-bit law's bond bit IS the filtered cohomology bit**
> (why all certificates are digit functionals — S052's hunt explained). **The gate,
> final form**: the span is `⟨3⟩`-symmetrized ⟹ descends to norms; the target carries
> exactly ONE quarter-turn factor (`1+q²`, `σ₃`-odd) ⟹ **TIV-freeness ⟺ the target's
> descended invariant ∈ {5,7 mod 8} — NOT of the form `x²+2y²`**; mechanism: one
> quarter-turn = one `χ_{−2}`-flip, and the span can flip nothing. Owed: the
> quarter-turn descent chain (finite explicit norms — the last computation of the last
> lemma). **Resonance [frame]**: the ANF ladder's base `−2` = the comma's field `−2` —
> the ladder measures exactly what the sampler cannot see.
> (`notes/PRIZE_PROOF_S104_20260831.md`.)
> **The leak ladder and the bridge (S105) `[P + P-chain]`**: **THE LEAK LADDER** (S104
> precision owned): `σ_{3^k}(ζ^s) = −ζ^s ⟺ s(3^k−1) ≡ h (mod 2h)`; by LTE, `σ₃` itself
> swaps exactly the quarter-turns, and **shell-`j` fibers are antipoded exactly at
> sampler depth `v₂(k) = κ−2−j`** — the ruler shells and the sampler's 2-adic depths
> are DUAL through the leak; the sign data is visible per shell, deepest first — but
> the GLOBAL antipode is the ladder's never-attained limit (`−1 ∉ ⟨3⟩`): **TIV-freeness
> = the span assembles only graded leaks, the target needs the global bit**. **THE
> TWIST IS A NON-RESIDUE `[P, one line]`**: `χ_{−2}(−2/3) = −1` — the certificate
> operator `Θ°_tw` is intrinsically flip-twisted: the mechanism of S062's
> leading-completeness (the mystery `−2/3` = the antipode's class in operator clothes).
> **THE BRIDGE `[P-chain]`**: certificates = twisted Kummer kernels + the twist carries
> the flip + the ladder never assembles the global bit ⟹ **firing of layers 2/3 on an
> odd move ⟺ the charge–quarter-turn pairing ≠ 0 ⟺ the norm gate: route A's residual
> and the gate are ONE owed computation** (the quarter-turn descent chain) — the funnel
> is airtight: safety = base `[T]` + the S103 chain + one descent computation
> (TIV-freeness, next). S081's emission slogan = this cohomological pairing, exact.
> O3 flagged as the split-prime face of the same `χ_{−2}`.
> (`notes/PRIZE_PROOF_S105_20260831.md`.)
> **The conductor of the free bit (S106) `[P — pure mechanisms]`**: **THE COMMA'S
> BIRTH**: at conductor 4, `−1 ∈ ⟨3⟩` (the antipode IS the sampler — no free bit); at
> conductor 8 the comma opens (`−1 = 7 ∉ {1,3}`): **the free bit is born at conductor
> 8 — the enumerated base is the pre-comma world**, which is why a base exists and
> enumeration suffices there. **TRANSPARENCY**: `χ_{−2}` has conductor 8, and the tower
> above it (`a ≡ 1 mod 8`) lies in `ker χ_{−2}` — **the free bit can be neither created
> nor destroyed between `2h` and `8`: the quarter-turn descent chain is one sentence,
> not a computation**; the only level where the bit is won or lost is the conductor-8
> layer. **THE CONVERGENCE**: the campaign's universal mod-8 phenomena (spectral
> exclusion local at octave 3, selection rules, mass conditions) = the conductor of
> `χ_{−2}` showing through. **THE LAST LEMMA (named): isotypic functoriality
> `[P-mechanism]`** — the `χ_{−2}`-component of the exit apparatus (target, span,
> pairing) is pulled back from the conductor-8 layer (all constituents
> Galois-equivariant except the single charged quarter-turn factor); granted it:
> **TIV-freeness is a conductor-8 statement inside the enumerated base — the gate
> closes into the base.** Remaining for O1: the functoriality lemma + (V) the
> verification pass + the member-scope quantifier.
> (`notes/PRIZE_PROOF_S106_20260831.md`.)
> **The functoriality push (S107) `[P ×2 + mechanism-complete]`**: **THEOREM A — the
> sign lives in the Ext**: `σ_{−1}(x)/x ≡ 1 (mod π)` on every graded piece because
> **`−1 = 1` in `𝔽₂`** — the sign exists in no digit, only in the extensions between
> digit planes; phase spin-blindness, the kill as first quantum correction, AND the
> integral non-splitting of isotypic components (2-group, no χ-projector) all derive
> from this one identity — the program's difficulty IS `−1 ≡ 1 (mod 2)`. **THEOREM B —
> the quarter-turn is tower-constant and tower-fixed**: `i = ζ₄` is the same element at
> every level, `σ₃(i) = −i` uniformly, and `a ≡ 1 mod 8 ⟹ i^a = i`. **THE
> FUNCTORIALITY LEMMA (proof shape, inflation–restriction)**: `H = Gal(K/K₃)` fixes the
> charge and lies in `ker χ`, so the obstruction's χ-component restricts trivially to
> `H` ⟹ inflated from `Q = (ℤ/8)^×`: **TIV-freeness is a conductor-8 statement — the
> gate closes into the enumerated base** (the base certifies the bit shines at birth;
> transparency propagates it up). Precision owed (named): the filtered/Ext sense of
> "χ-component" per window. **THE CHAIN AS IT STANDS**: safety(3) = S103 chain + S105
> bridge + S106 conductor mechanics + S107 functoriality, modulo (i) the
> Ext-bookkeeping, (ii) the verification pass (V), (iii) the member-scope quantifier —
> **no unnamed mathematical mechanism remains**; the next arc is assembly-grade
> (bookkeeping write-up, verification, scope, then corpus-wide status flips if all
> hold). (`notes/PRIZE_PROOF_S107_20260831.md`.)
> **SAFETY_2ADIC.md written (S108)**: the capstone mechanism document — the safety
> chain as **twelve mechanisms and one gate**, no sums/Newton/residuals/combinatorics:
> L1 the sign is between the digits (`−1 = 1` in `𝔽₂`) · L2 pair-freeness = the
> symmetry ban · L3 phase rides free · L4 the kill = the last ramification break · L5
> the leak ladder (shells, never the whole) · L6 the certificates wear the flip
> (`χ_{−2}(−2/3) = −1`) · L7 **TIV = `χ_{−2}`** · L8 the free bit born at conductor 8
> (the base = the pre-comma world) · L9 transparency above 8 · L10 the quarter-turn
> tower-constant · L11 functoriality (inflation–restriction: a conductor-8 statement) ·
> L12 the base `[T]`. **The last mechanism: TIV-freeness**, with the honest conditions
> (Ext-bookkeeping, verification pass, member scope). **§4: the TIV-certificate for the
> prime** — at the split prime (Goldilocks `≡ 1 mod 8`) the per-prime certificate =
> the split-place reading of the same character (one character, two faces: ramified
> gauge = safety, split certificate = O3). Generalization uniform in `j`.
> (`SAFETY_2ADIC.md`, repo root.)
> **The Ext ledger (S109) `[P ×4]` — honest condition (i) discharged**: the filtered
> category pinned (filtered `𝔽₂[G]`-modules, trivial graded action — L1 categorical);
> **THE PANEL THEOREM**: `G² = {a ≡ 1 mod 8}` (above conductor 8 = exactly the
> squares) ⟹ `Hom(G,𝔽₂) = {1, χ_{−1}, χ₂, χ_{−2}}` — **every 𝔽₂-extension datum in
> the tower, at every level, is one of the three conductor-8 characters; inflation is
> an identity, not an argument** (L8 + L9 = the two halves of `G² = 1+8ℤ₂`; the panel
> is κ-independent; the half-turn `3^{2^{κ−2}}` is a square ⟹ panel-invisible — the
> kill's break glues with no twist). **THE COORDINATE THEOREM**: in `G = ⟨−1⟩×⟨3⟩`,
> **`χ_{−2} = t`, the antipode coordinate** — the unique character killing the whole
> sampler; `ker(res to ⟨3⟩) = ⟨χ_{−2}⟩`, and the sampler conflates `χ_{−1} ≡ χ₂`:
> **the sampler sees a rank-1 quotient of the panel and is structurally blind to
> exactly the TIV line** (corestriction ×2 = 0 — no ⟨3⟩-equivariant construction can
> produce or cancel a `t`-component). **THE GLUING COCYCLE**: adjacent digit planes
> glue by `class(F^i/F^{i+2}) = i·χ_{−1}` — derived from `u_a ≡ 1 − C(a,2)π` and
> S094's `C(a,2) ≡ bit₁(a)`, **the moment identity IS the ladder's cocycle**; `χ₂` and
> `χ_{−2}` never appear in local glue (they live at half-octave/octave scale — `√±2`
> at depth `h/2`): TIV is not a local ladder datum. **THE BOCKSTEIN**: `β(χ₂) = 0`
> (κ ≥ 3), `β(χ_{−1}) = β(χ_{−2}) = χ_{−2}∪χ_{−2}` ⟹ `ker β = ⟨χ₂⟩` (**phase rides
> free = the β-free direction is the character of √2**), `im β = ⟨β(χ_{−2})⟩`
> one-dimensional (**the kill charges only TIV²**); birth-octave anomaly: at κ = 2
> even `χ₂` pays (`β(u) = u²`), at κ = 1 no TIV line — **the enumerated base's
> boundary is where the Bockstein table changes, derived**. Two-Bocksteins frame
> (coefficient β vs ×2 = shift-by-h; "one digit per octave" as their commutation)
> `[P-frame, queued]`. **Remaining, narrower than before: (i′) THE DICTIONARY
> (pairing lemma)** — configuration ↦ class, certificate = cocycle, evaluation = cup
> against `β(χ_{−2})`, the `−2/3` twist = the `χ_{−2}`-twist — the last unwritten
> arrow; + (ii) verification pass (now S083–S109), (iii) member scope.
> `SAFETY_2ADIC.md` L11/§3 updated. (`notes/PRIZE_PROOF_S109_20260831.md`.)
> **THE DICTIONARY (S110) `[P ×4 + P-frame]` — condition (i′) written**: **(D1) THE
> OPERATOR IDENTITY `[P]`**: S095's dark operator mod 2 is
> `Ψ̄ = σ₃ + Ē₁·Frob + Ē₂ = (σ₃ − 1) + [(Ē₂+1) + Ē₁·Frob]` — `f(y³)` IS the sampler
> acting on the shadow ring, `f(y²)` the Frobenius/isogeny: **the dark operator is
> the sampler coboundary perturbed by mass data** (why ⟨3⟩ is the group of the j = 3
> record; j ≥ 5 operators contain dilation-5 = antipode∘sampler since `χ₋₂(5) = −1`
> — born twisted; j = 3 is the first purely sampler-sided record; j = 1 has no
> dilation: safety(1) = pair-freeness in one glance). **(D2) THE COINVARIANT THEOREM
> `[P]`**: orbits of ⟨3⟩ on ℤ/2^κ by shell: deep shells (reduced conductor ≥ 8) = 2
> orbits, a ± pair swapped by the antipode; shallow (≤ 4) = 1 orbit (the comma
> closed) ⟹ **coker(σ₃−1) ≅ 𝔽₂[C₂]^{⊕(κ−2)} ⊕ 𝔽₂^{⊕3}** as antipode-modules — one
> nonsplit regular block per deep shell with extension class exactly `χ₋₂`, three
> trivial blocks = the pre-comma base region; **the leak ladder (L5) as an orbit
> count**; dim = 2κ−1 — **cross-lane match with the R lane's independently derived
> (2κ−1)-bit coinvariant space** (R663–R694; conventions to reconcile at paper
> phase); no `χ₋₂`-eigenspace exists (L1) — TIV per shell is an extension coordinate.
> **(D3) CERTIFICATES = REGULAR-BLOCK COORDINATES `[P]`**: dual of coinvariants =
> orbit indicators (**the visibility lemma derived** — single coefficients); the
> detecting read = the non-invariant coordinate of a regular block (class `χ₋₂`);
> ⟨3⟩-equivariant objects factor through augmentations — **read mass, never charge**
> (blindness, block by block). **(D5) THE FLIP IS A TRANSPOSITION `[P]` — L6
> derived**: the adjoint under `⟨y^a,y^b⟩ = δ` sends σ₃ ↦ σ_{1/3}, Frob ↦
> Verschiebung, mult g ↦ mult g(y^{−1}) — **duality inserts the antipode**; twist
> content `(−1)·2^{−1}·3^{−1} = −1/6 ≡ −6 ≡ −2/3 (mod squares)`, `χ₋₂(−6) = −1`:
> the certificate twist and its non-residue property fall out of pure transposition
> (detection is contravariant; the missing symmetry is what dualization inserts).
> **(D4) THE BOCKSTEIN SQUARE `[P-frame]`**: `[𝔉(S)]` = a module-Bockstein class;
> the square (orbit-collapse ∘ module-β = panel-β ∘ class-extraction; evaluation =
> cup against `β(χ₋₂)`) is finite-rank, **assert-ready per conductor** — folded into
> the verification queue (subsumes S109 §5). **(D6) THE GATE LOCATED**: the
> coker-comparison IS S071's certificate recursion (the homotopy, `[T]` 544 states);
> residual = the charge–quarter-turn pairing; bridge (S105) unchanged — **no new gap
> opened, none closed; both bridge ends now in ONE finite 𝔽₂-complex**, shell-graded,
> base = the trivial blocks `[T-enum]`. **Corpus-wide remainder: (ii) verification
> pass S083–S110 + (iii) member scope.** `SAFETY_2ADIC.md` §3/footer/L6 updated.
> (`notes/PRIZE_PROOF_S110_20260831.md`.)
> **THE SURGERY ARC (S111–S127) — consolidated block; per-round detail in the
> notes and `SAFETY_2ADIC.md` §§2½–2¾; synthesis = `SYNTHESIS_THE_SURGERY`.**
> **The local frame** (S111): the shadow ring is `𝔽₂[z]/(z^h)` — the ruler =
> its unique filtration; jump law = the `[T]` coboundary 2-power law; charge
> addresses `h−2^{j+1}`, `C_j = z^{h−2^{j+1}}+z^{h−2^j}` exact. Structure
> theorems, all `[T]` after S118/S127: the dependency lemma (phase ⟺ occupied
> images sum to zero), the address ultrametric, confinement, **the depth–weight
> bound `v(m_A) ≤ h − h/|A|`, equality iff coset** (S113), the pivot
> biconditional + **shell-0 exclusion** (S114), the line laws (S119: phase ⟺
> `(1+q)^h | Ẽ₃`; spread ≥ h; diameter ≥ h/3; the solo window; the companion
> law), the massless source `𝔖 = E₃/2 + W` (the W-term measured load-bearing,
> 32/297). **Corrections owned ×4**: S117 (the S114§4–S116 window criterion
> RETRACTED — image tails; the gauge slide vacuous; criterion re-anchored to
> the `[T]` off-support relaxation); S120 (the mirror law REFUTED at h=32 —
> replaced by the block decomposition); S127 (the inflow bit inverted →
> `|B| ≡ 3,6 mod 8`; the lift carry transport gauge-scoped to `t ∈ {0,1}`).
> **Measured landscape**: mass quantization `|S| ≡ 2 mod 4` robust h ≤ 64
> (the transparency stratum is empty of phase set-members); the complete h=16
> census (40 members, 4 families); the lift law (minimal members = Frobenius
> lifts, h=32 m=6 exhaustive); the lifts/packets/coset-blocks taxonomy holds
> at h=64. **The physics** (S121–S123): dispersion `E(n) = 1/|n|₂`, the drain
> theorem, bound states = the TIV ladder, uncertainty `|A|(h−v) ≥ h` with
> coherent states = the cosets; **TIV = the topological parity charge**
> (superselected, non-radiating, conductor-8-born; "the bit must shine" =
> topological protection). **THE BLOCK-SURGERY PROGRAM** (S123): index ι =
> the charge residue; moves = the three block types; one anomaly-matching
> lemma per move; base `[T-enum]`. Status: **lift move CLOSED `[T]`**
> (S126–S127: a lifted phase member is dark iff its base is — zero ledgers,
> gauge-invariant, verified all `t`); **packet move VERIFIED end-to-end
> `[T]`** (S125, S127: one degree per octave — the cubic layer invisible mod
> 4, the carries carry the one-octave descent; the d-spectroscopy derived);
> **parity-coset move: counts exact `[T]`** (S124, S127: the uniformity
> theorem — the block loads only the coherent charge line `z^{h−2}`; the
> mod-8 anomaly inflow; the index-flow law `T_a(S) ≡ T_a(BBB) − n_{a mod 4}`
> mod 4). **Open, in order**: connectivity (first case = the mass-6 lift law
> — with the lift equivalence it closes the minimal-mass stratum), the sum
> rule, the quotient bookkeeping, the tower collision (the mass law's
> derivation), multiset scope; literature-review flags in
> `notes/PROMPT_LITREVIEW_physics_20260831.md` (the depth–weight bound and
> coset classification may be known repeated-root cyclic-code theorems; the
> dispersion may be Vladimirov's spectrum). (Notes `PRIZE_PROOF_S111…S127`;
> harnesses `experiments/s118*, s120*, s127*` — ~175k asserts across the
> arc.)
> **THE MASS ARC (S128–S140) — consolidated block; synthesis =
> `SYNTHESIS_THE_MASS_LAW`; per-round detail in the notes and
> `SAFETY_2ADIC.md`.** **TWO HEADLINE THEOREMS: (1) THE MINIMAL-MASS SAFETY
> THEOREM `[P]` (S138)** — at every conductor, every mass-6 phase member is a
> lift-tower over the enumerated h=8 base, hence safe: **the first completed
> infinite stratum of safety(3)**, via the mass-6 lift law ∀h (parity
> decoupling S129; small-mass pair-rigidity S131 — no set of mass 3/4/5 is
> pair-phase, matching-observation proofs; the (3,3) trinomial reduced by
> ι-equivalence/wrap/parity-descent S136 and killed by the σ-filter theorem
> S137–S138, `t ≡ Σexp mod 4` always; the (4,2) five-branch case tree S138 —
> every branch a parity clash, the h=8 base family DERIVED as the unique κ=3
> survivor) + the lift equivalence (S126). **(2) THE EVEN-BRANCH MASS THEOREM
> `[P]` (S135)** — no phase set has mass ≡ 0 mod 4; a phase multiset of such
> mass is exactly a doubled multiset. With rung 0 (m ≡ 3 dead) and the scope
> pin (m ≤ 2 vacuous): **phase masses ≡ 1, 2 mod 4, minimal mass 6 `[P]`
> (S133, complementation duality)**. Machinery: the Olson ladder (S133 rungs
> 0–3; S132 import), mechanized (S134: rungs = fold-multiset phase, affine in
> second digits; verified 15/255/65,535 at three octaves), closed by **the
> step symmetry (S135, six lines)**: one ring equation (`R_a(r) = ε_{a−2r}`),
> the packet descent `m₀·ω(y²) = σ₃(m₀)` with ω even-mass, and the
> depth/mass clash — the gate in miniature. **The odd branch (m ≡ 1)**: the
> per-level no-go (S136 — the kill lives only in the cross-level carries =
> the entanglement between octaves, dictionary via Villas-Boas et al.
> arXiv:2112.05512 cited S137); both maximizer families dead (coset⊔point
> S137: depth `h − 2^{t+1}`; packet⊔point S139: four lines, `v(m_B) = h/2`
> impossible); unified at S140: **every odd member folds to `ē₃(W̄) =
> Frob(ḡ)·m_{W̄}`; the packet block eliminates; the residue = the cluster
> condition (normalized triple class even-supported), passed exactly by
> lift-shaped clusters ⟹ THE CLUSTER DESCENT** is the endgame. **The import
> (S132)**: CMSvS sharp depth–weight law + THE HALF-DEPTH COROLLARY (every
> phase member has `v(m_S) ≤ h/2`; packets extremal); five tools cited not
> claimed; novelty of the surgery calculus confirmed. **Open, in order**:
> the cluster descent (closes mass quantization); higher-mass connectivity;
> the S138 case-tree asserts; the sum rule; P5; verification/scope. (Notes
> `PRIZE_PROOF_S128…S140`; harnesses `experiments/s130*, s134*, s137*,
> lit_checks*`.)
> **THE KILL ARC (S142–S153) — consolidated block; per-round detail in the
> notes and `SAFETY_2ADIC.md`; operative chain = `SAFETY_CHAIN.md`.**
> **HEADLINE: THE MASS THEOREM `[P]` (S142)** — the cluster descent listed
> open above is EXECUTED: the mono-parity theorem (cluster condition ⟺
> mono-parity, via the cocycle proportionality `a·c(b) = b·c(a)`,
> `c(f) = f³+σ₃f`, one depth clash), the carry equation (`σ₃(ḡ_p) =
> ḡ_p·Frob(ω)`, `ε(ω) = β+k ≡ 0` = the `m ≡ 1 mod 4` arithmetic), the lift
> equivalence, and the `[T]` base give: **no phase set has mass ≡ 1 mod 4 ⟹
> every phase set has mass ≡ 2 mod 4, minimal 6 — MASS QUANTIZATION IS A
> THEOREM** (sets exactly; `{0⁵}` is the multiset fence). Corollaries: the
> transparency stratum is empty `[M→P]`; the ε-blindness derivation (R675,
> §5) is now unconditional. **THE SAFETY CRITERION `[P]` (S144)**: safety(3)
> ⟺ (MK): no mixed-parity member is dark (`κ ≥ 4`) — induction on the
> conductor through the lift equivalence; (MK-rel) suffices (`Safe(κ−1)`
> available); mass-6 stratum closed by the lift law. **THE KILL EQUATION
> `[P]` (S145)**: dark ⟺ `Z^h ē₃(T) = 0 ∧ Z^h P(T) = 0` at the doubled
> conductor, `P = ΣC(M_s,2)Y^s` (digit lemma: the second digit of a count =
> the parity of its pairs); `P = P₁ + P₀` (shared-vertex/disjoint;
> `|A∩B| = 2` impossible); `P₁ = m·P₂₂ + c(m) + N^{odd}` closed. **THE
> GENERALIZED FRAME (S143)**: the wave equation
> `tΦ′ = Φ·Σ℘^{-1}(t^iσ_i(m))`; the condensate formula
> `Φ_P = ψ² + z^u·tψψ′` — **= §2's lift form `e₃ = w^g(C + Ψ(d))` in
> generating-function coordinates (owned duplicate, R675 canonical)**; the
> D-ladder (record-j cluster condition = module membership, empty at j=3).
> **THE PARITY PINCER (S152) = §2's NODE SYSTEM READ AT THE KILL DIGIT**:
> `ℤ[ζ_{2h}] = ℤ[ζ_h] ⊕ ζℤ[ζ_h]` splits darkness into (D-even)
> `e₃(U₀)+e₁(U₀)e₂(U₁) ≡ 0 mod 4` ∧ (D-odd) `e₂(U₀)e₁(U₁)+e₃(U₁) ≡ 0
> mod 4` — the phase level is the node system (I)/(II) (seventh derivation,
> owned; R638/R673 canonical); the mod-4 integral form and the
> **`n₁`-induction** are new. **NEW KILLS**: `n₁ = 1` dead `[P]` (a lone
> minority point makes (D-even) read "the even half is dark one octave
> down" — contradicts `Safe(κ−1)`); **THE SECTION-WORD LEMMA `[P]`**
> (`d = −2[1+(ζ−1)g]/(ζ−1)`: every full-section ±1 word has `v(d) = n−1`
> EXACT — the depth–weight instrument finally aimed at the sign-word side)
> with the `e₁`-law (`v(e₁(V)) ≤ h−2`, equality iff full shadow); the S151
> valuation kill of branch A (`(1±ζ^e)d² ≡ 0 mod 8` unsatisfiable — **an
> alternative three-line certificate for the family §5½ already closes**;
> coverage unchanged). **CORRECTIONS OWNED ×3**: S148's half-turn law
> promoted-without-probe and REFUTED at S150 (the falsifier was in §5½ /
> §4's branch-A definition `v₂(gap) ≥ 2` all along — **standing fence: the
> coverage table is normative, consult before family work**); S146's
> `ē₂(E)` intermediate; the S149 eigen-equation vindicated as the
> classifier that found branch A from first principles. **RE-AIMED NEXT**:
> `n₁ = 2` via the rank-one identity `e₁ ∣ e₃` (§10½ — now wired in) +
> level-2 completeness; the reconciliation theorem ((MK) ⟺ the first-fold
> exit — one statement, two charts); the engine lemma + odd-kernel law
> (S046–S047) into the `n₁ ≥ 3` collision strata; the bottom-576 Kummer
> front with the mass theorem's pruning. (Notes `PRIZE_PROOF_S142…S153`;
> `SAFETY_CHAIN.md` = the elementary chain capstone, S147.)
> Row-parity mechanism fence (S044): NOT a `σ_{n+1}` eigenvalue split (S030 retraction);
> live candidates: ORCH Theorem 41 `[P]` (Newton parity, scope-match to the sieve owed) and
> CHAIN_PAPER 68b's gate parity via Lucas on the sieve.
> *Disambiguation (S041, audit defect 1): "kernel window" names two objects — R625's window
> theorem (`ρ ≡ 3β mod 2^a`, address classes; proved on the classified menu ONLY, hence circular
> for completeness) and S035's `dim ker A ∈ [2,7]` (sign-word dimensions). §10½ item 2's
> "free leverage" conflated them and is retired (audit findings A–C; `Ψ(V_S) = im(A)` verified
> identically on all 700 — S010's "no Ψ in the load path" is a renaming, owned).*
The rethink **removes from the load path**: the γ-side (the ladder runs on `F` directly —
S004–S006's γ-arc is explanation, not dependency), the classification (binding needs only the
vs-zero branch empty; the census *count* stays load-bearing only on the mod-p/δ\* budget side),
multisets, and every ring beyond `ℤ/4[x]/(x^h−1)`. The protocol is one theorem factoring through
the exit alone (completeness = unit-division decode; rigidity = the fiber law; binding ⟸ exit).
Three fronts, ordered: the bottom 576 (pure Kummer), the middle (derive `L_j`), the shallow 16
(Tucker/gauge and depth–weight in reserve).

> **CROSS-LANE AUDIT (O026 §§46–52, 2026-09-04) — the open link, sharpened.** The O lane's
> chain (`notes/PRIZE_PROOF_O026_20260902.md`) reaches (MK) without completeness: O026 §11
> proves `d^* ≤ 5` for every mixed member whose parity halves are both of even size with
> sum-valuations `α, β ≥ 2` (Newton identities + Lemma B on the first four digits of the spine
> defects), and with the mass theorem and the odd-depth theorem (O026 §20(e)) that leaves
> exactly two (MK)-strata: **`v(e₁(S)) = 2`** (one half with an odd number of odd points;
> `n₁` even) and **`v(e₁(S)) = 1`** (both halves of odd size; `n₁` odd — S152's `n₁ = 1` kill
> closes its smallest sub-stratum). So the completeness statement above is stronger than what
> safety(3) needs: **safety(3) ⟸ G1 + G2** (O026 §52), where G1 = every `v(e₁) = 2` member is
> a pair + quarter member of O026 §50's closed form (no new pair-host, O026 §27), and G2 = no
> member with both halves odd at the exceptional depths (O026 §39, §49). Both are single-set
> pincers in which the fibre representative is determined by a core whose halves are
> proportional (O026 §51). Closed families to add to §5½: the deep branch `v(e₁) = h/2`
> (O026 §46, all `h`, spectrum `{0,1,3,4,5}` derived); every bare-pair family (O026 §47, all
> `h ≥ 64` under §42's decomposition — branch A is its `J = 2` case); the pair + quarter family
> (O026 §27 + §50, `d^* = 0`, every `h`). A counterexample to safety(3) must have
> `v(e₁(S)) ∈ {1, 2}`. **Safety(3) is not proved.**

---

## 8. VERIFICATION BACKLOG (every `[D]` above)

> **S035 sweep (2026-08-30):** every owed assert of S023/S025/S026/S027/S031/S032/S033 ran at
> zero failures (`experiments/s035_asserts.py`, all censuses + ~3000 random states) — the
> meet-norm commutator, digit rules, R700 expansion (universal, mod 4), `F = fold(D)`
> section-independent, the meet-sum formula, the complement equation (**universal** — holds for
> every subset, not just members), the mirror decomposition **with `Φ` now explicit** (pullback
> `t` defect ≡ 0 **mod 4**; the pullback→mirror `D`-cross ≡ 0; `t`-cross(2,1) exact as
> integers), the twin-column identity, the section choice-function (projections exact as
> integers), the S023 chain (`P³ = 0` identically, so `ε(f³) = P·(f·ιf)`). Sharper statements
> banked in `notes/PRIZE_PROOF_S035_20260830.md` §2.

1. ~~**R675's `g = 8` prediction**~~ **DISCHARGED (S001)**: `S'` is a coarse collision, wrap bands
   `1/17/2` (middle band 17 as predicted), `ε(C) = 1`, and **0** injective lifts — confirmed in
   every particular; and the sterility of injective states is *universal* at both measured merges
   (§2's no-injective-descent).
2. ~~`Ψ_j = Σ e_{j−l}σ_l` against the banked census rows~~ **DISCHARGED (S039)**: canonical =
   leave-one-out for `j = 3,5,7,9` on words supported on `S`, zero failures.
3. ~~The contraction and the four-term gain formula~~ **DISCHARGED (S039), formula corrected**:
   strict deepening zero failures; gain `≥` the four-term min with the fourth term `v(e₁)+v(d)`,
   equality iff the min is unique (see §3).
4. ~~`Ψ(e₁(T))` splitting form; `Ψ(e₁) = e₃`~~ **DISCHARGED (S039)**: first form universal; the
   two forms differ by `Ẽ₃(S)` exactly (chained equality = member scope); `Ψ(e₁) = e₃` clean.
5. The middle-band carry convention (hazard 1).
6. `λ_O(C) = λ_O(d)+λ_O(e₁d²)+λ_O(e₂d)`; `#orbits = 2log₂g − 1` restated.
7. ~~The census growth factorization~~ **DISCHARGED (S001 `8→16`, S002 `16→32`)**:
   `40 = 24·2⁰ + 4·2²` and `656 = 240·2⁰ + 104·2²`, both exhaustive over the full coarse layers
   (`3^8`, `3^{16}` states), coherence and fiber-affineness with zero exceptions.
8. Multiset bookkeeping when a coarse cell has multiplicity 2 (the carry tree).
9. L3's stable folded values in closed form; small-conductor transients.
10. ~~**S004's projection package**~~ **DISCHARGED (S006)**: all identities zero-failure on
    40+656 members; C-shadows flattenable 256/256; the dichotomy conjecture **refuted** (61
    counterexamples at `16→32`) and replaced by the alternating lemma — see §2's `[X]` entry.
11. ~~**S005's twin-law package**~~ **DISCHARGED (S006)**: γ-fold identity, orbit closure at
    `ν = 5..8`, twins in all 700 members, `(p,r)` sieve clean, `Ẽ₂` projection identity —
    zero failures; the multiset γ-lemma scope is **false** (item 10), set scope stands.
12. ~~**S007's two-face package**~~ **DISCHARGED (S035)**: Tate-form equivalence
    `v ∈ im(A)+im(1+ι) ⟺ fold(v) ∈ im(fold A)` verified for `Q, γ, F` on all 700 members;
    `rank(A)` table reproduces S002's h=32 set exactly; kernel window `dim ker A ∈ [2,7]` with
    `{1⃗, b^{(0)}}` always inside (`b^{(0)} ∈ ker A` now *proved* — the `d = 0` digit lemma);
    the excess kernel dimensions (up to 5) remain the open syzygy census.
13. ~~**S008's gauge package**~~ **DISCHARGED (S035)**: covariance and the turn anomaly
    verified, **with the non-member boundary term found and closed**:
    `Q(S+1) = ρ₃(Q + col_{n−1} + β)`, `β = c|_{\{n−3,n−2,n−1\}}`, unconditional (β = 0 on
    members); `A·1⃗ = c` exactly (so `1⃗ ∈ ker A` ⟺ member); lift gauge `Q ↦ Q + A·b` exact on
    all configurations.
14. **S009's collapse ladder — measurement half DISCHARGED (S035); `L_j`-derivation half
    DISCHARGED (S040)**: `fold^j` is the ring surjection `π_j`, so `π_j(col_u) = c_{ū}` and
    **`L_j = im A_H(π_j S)`** — the ladder is the image of the folded system (asserted, every
    level, all 700). Closed forms: `H = 2` vanishes on the sieve (six lines, re-proving S003);
    `H = 4` is a 156-row Lucas profile table over `(m_t \bmod 4, occupancy)` — dims
    `{0:16, 1:80, 2:60}`, **all generators 2-periodic across all profiles**,
    representative-independent, member predictions exact (`(32,4) {0:80, 1:576}`; the 80
    fully-collapsed = the 16+64 **shallow-exiting** members — exit at conductors 16/8, the
    576 exit at the deep bottom; label corrected S041-audit); `H = 8` predicted exactly on
    demand from the same identity. (`experiments/s040_lj_lucas.py`,
    `notes/PRIZE_PROOF_S040_20260830.md`.) **Still open: Kummer closed forms for
    `fold^j(F)`/`fold^j(Q)`** (value sets recorded by the S035 harness).
15. ~~**S011's mechanism package**~~ **DISCHARGED (S035)**: the lift-gauge formula exact on all
    configurations; **the digit lemma unconditional**: `A·b^{(d)} = K^{(d)} + s_d·c` for
    `d < κ` (boundary = class digit × count parity), degenerating at `d = κ` to `K^{(κ)} = Q`
    — the one-more-carry is the digit lemma running out of input bits.

---

## 9. CORRECTIONS LEDGER (forward-linked)

| correction | invalidates |
|---|---|
| R606 | R605 §4's word-parity pin — **identically vacuous** |
| R615 | the conjectured habitat — the census is **larger** than conjectured |
| R642 | "two translation classes" — it is **one** orbit |
| R643 | "invariance ⟹ eigen" — the law is invariance **+ even support** |
| R646 | `ord(7 mod 2^k)` misstated; corrected before the j=7 run |
| R650 | the phase-boundary sweep's models are **split-τ**, not prize rings (aliased configurations; caught by keeping proved B166 as a tripwire) |
| R655 | **R654's ring is wrong** — sections retracted in place |
| R659 | "horizon = Merkle root" is **not** safely banked — hazard 2 |
| R673 | **the Mersenne-pinning theorem is false as stated** — 128/384 interior nodes at `(α,β) = (8,13)/(13,8)`. *Open sub-correction:* the diagnosis in that commit (tails + internal pairs) is itself suspect — those nodes have `α+β ≥ m−1`, where (EX) is **vacuous**, so the verification script's filter (which tested the depths separately, not jointly) may have misfiled them. **Neither the theorem nor its refutation should be built on until this is re-run.** |
| S006 | S004's dichotomy conjecture (solvable ⟹ flattenable, multiset scope) — 61 counterexamples at `16→32` despite holding exhaustively at `8→16`; with it the **multiset**-scope γ-fold lemma. Set scope (the alternating lemma) stands, 0 violations. |
| S021 | S020 §3's splice WLOG — **the shadow tower is canonical**, there is no splice freedom on a single criminal; survives only as cross-criminal transport. The localization stands, cleaner and tower-free: *no twinned all-even set is solvable* ⟺ the Witt escape `\mathrm{Witt}(c^*) ∉ im(A_W)` at one doubled-cell state with an alternating solver. |
| S024 | The **two decks** conflation (shift `ι = x^n·`, a module map, vs negation `ν = σ_{n+1}`, the ring involution) running through S007–S017's homological language — repaired; Tate/transfer blocks (permutation action) sound; S013/S023 re-verify; S014's "gap" was an artifact and its quotient ideal is **zero**. |
| S025 | **The Hadamard cascade**: the digit-sum cross term is the coefficientwise meet, not a ring product. Retracted: S013 §3's commutator-as-convolution-norm (correct: `[β,ε](g) = g ∧ x^h g`, **zero on sections**) and its γ-lead; S014 §2's `N(Y)` formula; S024 §2's `kill = x^nY²` and §3's single-indicator approach. Standing: `F = fold(D)` (the count-excess digit), the R700 μ-expansion as the closed form, S023 in full, the two-decks audit, S019–S022's architecture. |
| S028 | S015 §1's TIV identification through `N(Y)` (retracted with the norm formula) — repaired with the right object: the invariant is **`e₃(U)`/`A(𝔠)` itself**; the unification stands, cleaner (safety = the ramified member of one divisibility family). S015 §§2–3 stand. |
| S044 | S042 §2's "quarter-turn grading (±i)" gloss of the row parity law — flirts with the S030-retracted `σ_{n+1}`-eigenvalue framing; corrected to the live mechanisms (Newton parity / Lucas-on-sieve). Also owned: S044's own doubled-cell absorption guess (0/256). |
| S039 | §3's gain formula fourth term — `v(e₁)` is the `v(d)=0` normalization; correct term `v(e₁)+v(d)`; and "= min" holds only at a uniquely-attained min (7 counterexamples at unique-min under the old term; 0 under the corrected law). |
| O026 §71 | **§70(d) "Teichmüller avoidance" is false** — a sum of `n ≥ 2` roots of unity of `μ_{2h}` with distinct residues mod `h/2` *can* be a Teichmüller representative mod `𝔭₃²`. First at `h = 32` (`n = 13` and `16`; exactly 2048 of them, two free orbits under rotation × `⟨3⟩`), so the `h ≤ 16` exhaustion (`0` of 390,592) was blind: a quarter-lift at `h = 16` has `n ≤ 8`. Surviving: §70(a)–(c), and two new unconditional theorems (a quarter-lift on `≤ 3` residue classes mod `h/4` is never Teichmüller). |
| O026 §72 | **§61(c)'s 3-adic unit law is false** in its `e₃` clause, and with it §66(a)'s unit-leaf law, target 5 of the §54–70 synthesis, and §71(c)'s phase-restricted repair. Witness: a 62-point pair-free **phase** word at `h = 64` (shadow `ℤ/64 ∖ \{17,49\}`) with `e₃ ∈ 𝔭₃` and `e₃ ≠ 0`. The law is exhaustively true at `h ≤ 32` (all 20,645,233,664 phase words) — again one octave short. Safety(3) is untouched; the **prime-choice route at 3 is closed** and the chain reverts to G1 + G2 at the prime 2. |
| S030 | S024 §1's "ν = σ_{n+1} realizes ζ ↦ −ζ" — true only on the generator: **`σ_{n+1}` is diagonal, `ζ^s ↦ (−1)^s ζ^s`** (a new instrument: the position-parity splitting); the set-negation is the shift, and `e₃(T+n) = −e₃(T)` is a gauge-orbit identity, not a Galois eigenvalue. Also owned: S029's 2a "days away" (2a folds into the main engine); Route 2b declared dead (no absorbers ⟹ no forced climb). |

---

## 10. DRIFT — explicitly not links

Useful, cited at most as intuition, **not** part of the chain: the (G,τ) rigidity archipelago
(R650/R651); the bottom cubic and the Gaussian finite check (R652); the ANF/CA operator dictionary
(R653); the `j = 7` record (not a bracket-entry rung — a mechanism test); the eigenset/sporadic
taxonomy (R642/R643, subsumed by the anchor law); the ternary cheat calculus (R609); the mod-3
executioner (R668/R669 — a **cross-check**, deliberately demoted after R670 closed the h=32 kill
inside the single-place frame); the physics/brainstorm rounds.

**Retired routes (do not redo):** the valuation descent invariant `v(e₃) ≤ v(e₁)+v(e₂)` (false);
`ε(c·g)` certificates (vacuous — `ε` is a ring hom); any single functional (codim ≥ 2); any
certificate at a non-unit node (`L` injective there); `digit_j` alone; `digit_{h/2}` alone;
batching (provably unavailable — the ⟨3⟩ sampler has zero entropy, which is *why* the kill must be
a classification and not a probabilistic argument); **the prime-choice route at the prime 3**
(O026 §61(a) is a valid implication but `𝔭₃` is not an instance — O026 §72 exhibits a phase word at
`h = 64` with `e₃ ∈ 𝔭₃`, and `p = 7, 17, 31, 97` vanish at the random rate), and with it
**"Teichmüller avoidance"** and **"every phase word has a unit leaf at 3"** (O026 §§71–72, both false).

## 10½. SECOND-TIER FINDINGS — filed by link, load-bearing vs superseded

The arc produced a further ~18 results that are real but not top-line. Filed by the link they
serve, with a verdict. **Superseded ≠ wrong**: these were proved, and their *coverage* stands; what
changed is that a later, shorter instrument reaches the same ground.

| finding | link | status | verdict |
|---|---|---|---|
| **Transfer determinant** `det M_U = V_{Ū}` (the folded carry locator) | §2 | `[T]` | **load-bearing** — this *is* node injectivity's determinant |
| Forced-address equations; polygon criterion (death ⟺ the modulus's diagonal enters the jet polygon) | §2 | `[D]` | superseded by (EX) |
| **Kernel window theorem**: kernel classes = exactly `ρ ≡ 3β (mod 2^a)` — the ternary shadow of the ball at its own scale | §3 | `[T]` | **load-bearing, newly so** — it computes `dim ker Ψ`, i.e. the induction's **branching factor** |
| **The certifier law**: the kill class is the ternary shadow of the half-ball the defect *avoids*; `W = [t = a+1]` | §3/§5 | `[T]` | **load-bearing** — the only closed-form account of *which* certificate fires |
| **Rank-one master identity**; forced `e₁ ∣ e₃` | §4 | `[T]` | **load-bearing** — a standing constraint on every phase member |
| **Window theorem**: the Boolean phase is the pair mod 2, one object | §4 | `[T]` | **load-bearing** — the phase/kill separation itself |
| **The flatness condition**: `S` collides ⟺ its **missing set** has parity-flat triple sums | §4 | `[D]` | **load-bearing as the dual view** — the complement formulation, still unexploited |
| **Directional debt system**: shallow directions constrain supports, deep directions constrain words | §4/§5 | `[D]` | **load-bearing as framing** — the origin of the two-phase split |
| **One-bit ascension law** `e_k(2X+δ) = z^{kδ}·ι(e_k(X))`, exact over ℤ | §6 | `[T]` | **load-bearing** — transport at the level of **sign words** (the support transport is §6's `φ`) |
| **Condition family closed**: `C → V → Z` stabilizes in two steps | §7 | `[T]` | **load-bearing** — the finite-state fact behind any assembly |
| Boolean family in closed form at every conductor (two flat layers) | §4 | `[T]` | superseded by the anchor law |
| Co-ball law: branching solutions = co-balls with a half-ball defect pair | §4 | `[M]` | superseded by anchor law + cherry branches |
| Complement class `ℤ/h ∖ …` as a census family | §4 | `[M]` | folded into the menu |
| Accounting ladder; mod-8 theorem; `[LIN]`-insolubility with `CERT = {r ≡ u+2ε (mod g)}`, `g = 2^{v₂(v−u)}` | §5 | `[T]` | superseded by the closed-form kill — **coverage stands** (the `u ≢ v (mod 8)` family dies) |
| Second-digit formula; folding homomorphism `π_g`; matched-depth web; complement-class value theorem (`3c mod h/2`) | §5 | `[T]` | superseded by the pushdown — these are the per-regime value laws it replaced |
| Kill polytope `K_j`, measured vertices, integral lift-invariance | §5 | `[M]` | superseded in the single-place frame; retained as the **multi-prime cross-check** |
| Death = common Walsh zero of the carry functions; the tree is an adder | §5 | `[D]` | dictionary entry, unexploited |
| Layer-3 assembly / per-node trichotomy | §7 | `[D]` | superseded by R663–R665 |

### Proved but unexploited — free leverage for the open link

Three results are proved and have never been used against completeness. If §7 stalls, start here.

1. ~~**The flatness / complement dual.**~~ **Taken up, R677**: the phase restated on the missing set
   is `e₃(M) = e₁(M)³ + π·Z` (mass-legal range), whose right side sits at the **socle** — a rigid
   target. It classifies `|M| = 2` in one ultrametric line (`3·2^{v₂(gap)} ≥ h−1` ⟹ gap `= h/2`), and its
   `|M| = 0` case **is** the horizon theorem. Not a second program: a **coordinate chart** for the
   single node case, used where the depth demand is more legible from the dense end.
2. **The kernel window theorem.** Now that `dim ker Ψ` *is* the builder's branching factor, an
   exact description of the kernel classes is directly a bound on how many children a node can
   have — the quantitative half of round-by-round soundness.
3. **The adder / Walsh dictionary.** "Death = a common Walsh zero of the carry functions" is a
   Fourier-side statement about the same obstruction that §5 handles cohomologically; the two have
   never been compared, and a mismatch would be informative either way.


---

**Safety(3) is not proved. The prize is not proved.** The safety half besides TIV is one open link
(§7) plus the verification backlog (§8) and the write-outs named in §§4–6.
