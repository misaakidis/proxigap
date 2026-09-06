# SAFETY_CHAIN — the elementary chain

**2026-09-01, S lane (S142–S147). The successor chain to `SAFETY_2ADIC.md`.**
This document is the safety half rebuilt in the post-mass-theorem alphabet:
**elementary** (sets, counts, and one truncated polynomial ring — no Galois
theory in the chain itself), **generalized and parametric** (the record `j`
enters only through the subset size and the length of one ladder),
**fundamental** (three engines; every theorem in the corpus is a collision
of two of them), and **inductive** (one induction, on the conductor; one
descent move, the lift; one base, exhaustive and small). Statuses honest:
`[P]` proved symbolically (asserts queued where marked), `[T]`
machine-verified, `[C]` conjectured/open. Reading rule: a later statement
wins. **The footer rule stands.**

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
>
> **Precision (O026 §81, same day).** The theorem above is **ℤ-safety(3)**: `M` is never `h`-periodic over `ℤ`. The
> statement of §0 below is the **mod-4** form (never `h`-periodic mod 4), which is strictly stronger and is **not** what
> §79 proved: it is `[T-enum]` at `h ≤ 16` (`experiments/o026br_two_statements.py`), `[M]` at `h = 32`, open above. It is the
> binding statement of the two-digit Crystalline; the `3\log₂ h`-digit protocol binds from the ℤ-theorem (§81(c)).

---

## 0. THE STATEMENT

> **Safety(3).** For every *pair-free* set `T ⊆ ℤ/2h` (`h = 2^κ`; pair-free:
> no two elements differ by `h`) with `|T| ≥ 3`, the triple-sum counts
> `M_s = \#\{\{a,b,c\} ⊆ T : a{+}b{+}c ≡ s\}` are **never `h`-periodic
> mod 4**. (`h`-periodic mod 2 = *phase*; the mod-4 layer = *the kill*.)
> `[the elementary form; S085 → R663–R694 → S144]`

Count triples by their sum; the count cannot survive the half-turn to two
binary digits. That is the whole prize obligation on the safety side.

## 1. THE FRAME — one ring, one wave

**The ring.** `R = 𝔽₂[Y]/(Y^{2h}−1) = 𝔽₂[Z]/(Z^{2h})`, `Z = 1+Y` — local;
its unique filtration (*depth* `v`) is the only ruler; **no wrap or sign
conventions exist in this frame** (the ring carries them; hazard #1 of the
corpus is gone by construction). `[S111, S145]`

**The wave.** `Φ_T(t) = Π_{x∈T}(1 + tY^x)`; the records are its
coefficients: `[t^j]Φ_T = ē_j(T)` = the counts mod 2. The wave equation:
`t·Φ′ = Φ · Σ_{i\text{ odd}} ℘^{-1}(t^i σ_i(m_T))` — an Artin–Schreier
potential; **the odd records are the derivative of the wave**. `[S143]`

**The two digits.** The digit lemma: `M ≡ M' \bmod 4` ⟺ same parity **and**
same pair-parity (`\binom{M}{2}`). Hence, with `P = Σ_s \binom{M_s}{2}Y^s`
the *pair-of-triples record*:

> **THE KILL EQUATION: dark ⟺ `Z^h·ē₃(T) = 0` (phase) ∧ `Z^h·P(T) = 0`
> (kill)** — darkness is two ring equations in one ring. `[P, S145]`

**Pair-freeness, algebraically.** `T` is pair-free ⟺ `T` is a valid
*section representative*: its completion `T^* = T ⊕ \{0,h\}` is a packet
with block `T`, and `ē₃(T^*) = Z^h·c(m_T)` — the hypothesis of safety lives
inside the calculus (and never vanishes on members: completion brightness).
`[P, S144]`

## 2. THE THREE ENGINES

> **(E1) Momentum conservation.** Every odd dilation `σ_r` (the whole tame
> group — antipode and twisted dilations included) is a depth-preserving
> automorphism: `σ_r(Z) = Z·(\text{unit})`. Symmetries never move depth.
> `[P, S143]`
>
> **(E2) The isogeny.** Frobenius `f ↦ f²` **doubles** depth — and it is
> the only operation that moves depth at all. `[S111]`
>
> **(E3) The wall.** `Z^{2h} = 0`, and the half-wall `Z^h` has **capacity
> one** (`Z^h·Z^h = 0`): there are exactly two digits, and every equation
> splits into a fold level and one carry level. `[P, S143]`

**The one veto (S148):**

> **THE MISMATCH LEMMA.** In a local char-2 ring, `σ(f) = f·g` with `σ`
> depth-preserving and `f ≠ 0` forces `g` to be a **unit**. *(One line:
> `v(σf) = v(f)`; a non-unit `g` makes the right side strictly deeper or
> zero, and zero forces `f = 0`.)* `[P, S148]`

Its instances are every veto the chain uses: **the step lemma**
(`g = \mathrm{Frob}(ω)` ⟹ `ε(ω) = 1` — phase matching; S135/S143); **the
cocycle laws** for `c_{2r+1}(f) = f²σ_{2r−1}(f) + σ_{2r+1}(f)`
(`c(f) = 0 ⟺ f = 0` or `f` a unit; `v(c(f)) = v(f)` for non-units; the
ladder leaves `⟨3⟩` at the born-twisted records; S142/S143); the
mono-parity and carry clashes (S142), the packet⊔point kill (S139), the
step symmetry (S135), completion brightness (S144).

## 3. THE SPLIT LAWS — density, current, parity

**The condensate formula.** For the half-turn split `S = P ⊔ W`
(`P = B ⊕ \{0,u\}`, `ψ = Φ_B`): **`Φ_P = ψ² + z^u·t·ψψ′`** — exactly. The
paired part is a *density* (`ψ²`, read by the fold) plus one wall quantum of
*current* (`ψψ′`, read by the carry). The two-digit system is (E3); the
carry channel is the current channel. `[P, S143; j = 3 instance = S142]`

**The parity split.** `R = 𝓔 ⊕ Y𝓔`; with the parity-part masses `a, b` of a
cluster and `D_l := a[ē_l]_{odd} + b[ē_l]_{even}`:

- `D₁ = 0`; `D₃ = a·c(b) + b·c(a)`;
  `D₅ = D₃·(ē₂T₀ + ē₂T₁) + ⟨c₅⟩`. `[P, S142/S143]`
- **The slope lemma (S148).** For *any* parity split of a cluster, the
  cluster condition holds ⟺ `∃ω ∈ 𝓔`: `c(a) = a·ω` **and** `c(b) = b·ω` —
  **one even-supported cocycle slope drives both parity blocks.** `[P]`
- **The mono-parity theorem** is its odd-cluster corollary in two lines:
  the unit side pins `ω = c(a)/a` with `ε(ω) = 0`, and the mismatch lemma
  on `c(b) = bω` kills `b ≠ 0`. Mono-parity passes (`c(b)/b` is
  automatically even-supported). `[P, S142/S148]`
- **Even clusters (the member branch)**: slope equality
  `c(a)a^{-1} = c(b)b^{-1}` — satisfiable at the fold (shifted clusters):
  the member branch's parity forcing lives at the **current level**, as the
  matching lemma requires. `[P, S148]`
- **The carry equation.** The opposite-parity component of the exact
  equation folds to `σ₃(ḡ_p) = ḡ_p·\mathrm{Frob}(ω)` with
  `ε(ω) = β + k` — the mismatch lemma fires exactly when the mass
  arithmetic makes the envelope even. `[P, S142]`

## 4. THE MASS THEOREM `[P]` — the first full induction

> **Every phase set has mass `≡ 2 \bmod 4`; the minimal mass is 6.**

Proof shape, per residue: `m ≡ 3` dies at rung 0 (counting); `m ≡ 0` dies of
the step symmetry (E1 vs E2 at the fold level); `m ≡ 1` dies of the cluster
descent — the mono-parity theorem forces the cluster, the carry equation
(`ε(ω) = β + k ≡ 0` — the `m ≡ 1` arithmetic itself) forces the block, the
whole member is a lift, the lift equivalence descends it, and the base
refuses `[T]`. Scope: sets exactly (`\{0^5\}` is an odd-mass phase
multiset — distinctness is load-bearing). `[S133, S135, S142; base S118]`

Two structural corollaries: **minimal-mass safety** (every mass-6 member at
every conductor is a lift-tower over the enumerated base — the first
completed infinite stratum of safety(3), S138/S126) and **the matching
lemma** (on the member branch `m ≡ 2 \bmod 4` the envelope `ε(ω) = β + k`
is a *unit*: the phase level is provably blind to parity there — members
live exactly in the phase-matched branch). `[P, S144]`

## 5. THE SAFETY CRITERION `[P]` — safety is one forcing

> **THEOREM. Safety(3) at every conductor ⟺ (MK): *no mixed-parity member
> is ever dark* (at conductors `κ ≥ 4`).**
>
> Induction on the conductor: a dark member is, by (MK), mono-parity, hence
> a lift; the lift equivalence transports darkness both ways
> (`𝔖(S) ∈ Ψ̄(M_S) ⟺ 𝔖' ∈ Ψ̄'(M_{S'})`, S126); the base refuses darkness
> exhaustively `[T]`. *Mono-parity members descend for free; mixed members
> must die of the kill; the base refuses.* `[P, S144]`

The domain of (MK) is small and pinned: `m ≥ 10`, `m ≡ 2 \bmod 4`, mixed
parity (mass theorem + the closed mass-6 stratum); and by the matching
lemma, (MK) is **irreducibly a kill-digit statement** — it lives in the
second equation of the kill equation, nowhere else.

**The gate ladder (S148 → corrected S150).** ~~The half-turn law~~
**REFUTED (S150)**: `\{0,1,2,4,5,6,8,10,12,14\}` at `h = 16` is a phase
set with `m_S² ≠ 0` — found by *solving* the S149 eigen-equation; the
census "coset⊕pair" family was always the wider one (gaps `≡ 0 \bmod 4`;
the `h = 64` count `240 = 2\binom{16}{2}` matches the eigen-condition
`t ≥ 2` exactly). The packet-toll identity `D₃ = c(g)² + z^u(⋯)` remains
true *of packets*. The corrected ladder:

> **Rung 1 — CLASSIFICATION:** the member current equation (S149, `[P]`:
> exact lift-bit coordinates; wraps as binomial `z`-moments; the lift-bit
> freedom cancels identically on the member branch) *classifies* the mixed
> members per cluster size `k`. For `k = 1`: **the odd-gap kill** (`t = 0`
> dead at every conductor — the band forces the full-interval block and
> the ring has no room) and **the subcase kill** (below the band the carry
> is uniquely minimal) are theorems `[P, S149]`; regime B is solved — the
> deep twisted eigenvectors `Y^{s/2}·\mathrm{Inv}` give **THE
> COSET–CLUSTER FAMILIES** (`j = 1`: parity coset + 2-cluster at gap
> `≡ 0 \bmod 4` — the census family; `j = 2`: quarter-coset structure +
> cluster in class `2 \bmod 4` at gap `≡ 0 \bmod 8` — derived closed-form,
> S150); the band Diophantines remain. General `k` via the slope lemma.
>
**RECONCILIATION NOTE (S153):** `SAFETY.md` (normative) carries the
parallel chart — the parity pincer's *phase level* is §2's node system
(R638/R673, `[T]` all 656, canonical; this is its seventh derivation); the
condensate formula is §2's lift form (R675) in generating-function
coordinates; **branch A (= the `j = 1` family, `v₂(gap) ≥ 2`) was closed
at every conductor in §5½ before S151** (the S151 valuation kill stands as
an alternative three-line certificate); the mass theorem (S142) closes
`SAFETY.md` §7's cluster-descent item. New here: the mod-4 integral form,
the `n₁`-induction, the `n₁ = 1` kill, the section-word/`e₁`-law. Wired-in
leverage from `SAFETY.md`: the rank-one identity `e₁ ∣ e₃` (every phase
member), the engine lemma `Ψ̂(k̂) = ε·Rk`, the odd-kernel middle-band law,
the affine system `A·b = γ+Q`, the fiber/kernel-window bookkeeping.
**Standing fence: consult `SAFETY.md` §§2, 5½ before family work.**

**THE PARITY PINCER (S152) — the kill's master frame.** Darkness splits
integrally: `ℤ[ζ_{2h}] = ℤ[ζ_h] ⊕ ζ·ℤ[ζ_h]` gives **(D-even)
`e₃(U₀) + e₁(U₀)e₂(U₁) ≡ 0 mod 4`** and **(D-odd)
`e₂(U₀)e₁(U₁) + e₃(U₁) ≡ 0 mod 4`** — records of the two parity halves,
each itself pair-free one octave down. (MK) becomes an **induction on the
minority-parity count `n₁`**, run inside the conductor induction (the
criterion needs only (MK-rel): given `Safe(κ−1)`, no mixed member at `κ`
is dark): `n₁ = 0` descends (lift); **`n₁ = 1` is DEAD** (a lone odd
point makes (D-even) read "the even half is dark one octave down" —
contradicting `Safe(κ−1)` outright); `n₁ = 2` doubly cornered (the even
half's shadow must be pair-phase with second digit `h/2`-deep — the
Frobenius-exactness gate `m(y)² ≡ m(y²) mod 4` — AND twisted-dark
`e₃(U₀) ≡ unit·e₁(U₀) mod 4`); `n₁ ≥ 3` = the pincer (deep branch with
heavy record-depth demands, or exact mod-4 collisions — census-taker
strata). The `e₁`-law `[P]`: `v(e₁(V)) ≤ h−2` with equality exactly at
full shadow (the section-word lemma as the extremal case of a general
law). The half-turn kill machinery is absorbed; rung 1 (classification)
retains its role.

> **Rung 2 — THE KILL:** each classified family dies at the second digit.
> **First theorem (S151): (MK) is PROVED on the entire `j = 1`
> coset–cluster family** — all gaps, half-turn slice included, every
> conductor. The family system reduces to two congruences in `ℤ[ζ_h]`
> (the unsigned diagonal dies identically in the minus ring), and the
> (ODD) one is unsatisfiable outright: **THE SECTION-WORD LEMMA** —
> `d = Σδ_aζ^a = −2[1+(ζ−1)g]/(ζ−1)`, a unit bracket, so
> `v(d) = n−1` *exactly for every sign word* — makes the pair record ride
> at depth `n−2`, the cluster window `(1±ζ^e)` refunds at most `n/2`, and
> the kill demands `2n`: **the family is one half-octave short of
> darkness, always.** (The mod-4 level of the same condition reproduces
> the S150 gap-classification exactly — one object derives both the
> family's existence and its death.) The (MK) ledger: mass 6 closed
> (S138); the `j = 1` family closed (S151); the `j ≥ 2` families next
> (same two-step, one level down the subgroup ladder — expected uniform).
> (MK) quantifies over exactly what rung 1 enumerates; killed families
> are (MK)-strata closed forever.

## 6. THE KILL DIGIT — the one open gate, with its equations written

**The structure of `P`.** Equal-sum triples never share two vertices, so
`P = P₁ + P₀`; equal-sum *pairs* are automatically disjoint (the matching
observation), so level 2 is complete (`P₂₂`), and:

> **`P₁ = m_T·P₂₂ + c(m_T) + N^{odd}`** — the kill's structured half is
> written in the mass theorem's alphabet (mass, pair record, cocycle);
> **`P₀`** (disjoint equal-sum triple pairs — the `(3,3)`-structures of the
> S136–S138 machinery) **is the last unstructured object of safety(3).**
> `[P, S145]`

**The first mixed family, in equations.** For the coset⊕pair family the two
kill conditions become a rigid system on the section's sign word `δ`:
**(EVEN)** the quarter-difference of the signed triple counts is pinned
*pointwise* to the word itself mod 4; **(ODD)** the signed pair counts —
a `±1`-polynomial square — are locked at the *eighth-turn* shifts mod 8.
The conductor-8 layer enters from raw arithmetic; the section identities
(`e_r(V)² = 2D_r(V)` exactly; full sections half-deep at every record)
supply the forced depths. `[P system; kill open — S146]`

**Attack surfaces, in order:** (1) (EVEN) at the `ζ₈`-window (a depth clash
kills the family at every conductor); (2) the D-bracket extraction on
`Z^hP = 0` for general mixed members (the S142 pattern one digit up;
envelope predicted keyed by `β + k`); (3) the `Z^hP₀` measurement on the
census (predictions recorded; probe-before-prove). Auxiliary constraint
inside the induction: **the descent dichotomy** (dark ⟹ quarter-relation
or odd toll `D₃`). `[S145–S146]`

## 7. THE GENERALIZATION — parametric in the record

For every odd `j`: the records are the derivative of the wave (every
nonempty set shines at `j = m` or `m−1` — the `j`-uniform Lam–Leung); the
fold of the split equation is `Σ_i \mathrm{Frob}(ē_i(B̄))·ē_{j−2i}(W̄) = 0`;
**the D-ladder theorem**: the cluster condition at record `j` is the module
membership `D_j ∈ 𝓔D₃ + ⋯ + 𝓔D_{j−2}` — *empty at `j = 3`* (whence its
rigidity and single-coefficient certificates), with the veto moving one
digit deeper per rung (`(j−3)/2` digits at record `j` — the born-twisted
price, `σ₅ ∉ ⟨3⟩`). The mono-parity pass — the lift escape — holds at every
odd record: **the descent's shape is `j`-uniform.** The kill digit of
record `j` is the pair record of equal-sum `j`-subsets (the moment ladder;
level 2 complete). Conjecture `[C]`: phase(`j`) sets have `m ≡ 2 \bmod 4`
for every odd `j` (rung-0-consistent exactly: `m` even ⟺ all odd records
pass rung 0 at once). `[P/C, S143/S145]`

## 8. THE DICTIONARY (why each engine is physical)

| chain object | box / wave reading |
|---|---|
| depth | momentum; dispersion `E(n) = |n|_2^{-1}` |
| (E1) tame dilations | symmetry group: momentum conservation |
| (E2) Frobenius | second-harmonic generation (the only mover) |
| (E3) `Z^h·Z^h = 0` | the wall's Pauli capacity: two digits, no more |
| step lemma | the phase-matching veto |
| `ψ²` / `ψψ′` | condensate density / current (continuity mod 2) |
| mono-parity | parity superselection of the quasiparticle cloud |
| the lift descent | RG box-halving: dark ⟹ self-similar ⟹ pinned at the smallest box |
| mass `≡ 2 \bmod 4` | full pairing + odd Cooper-pair parity |
| the base `[T]` | the smallest box, enumerated, refusing |

(The old Galois chain — `χ_{−2}`, conductor 8, the twelve mechanisms of
`SAFETY_2ADIC.md` — is this chain's *why*: the eighth-turn shifts in the
family system are its elementary shadow. The two documents are one story in
two languages.)

## 9. STATUS — what stands, what is owed

> ### **CLOSED (O026 §79, 2026-09-05).** **(MK) on mixed members is no longer open: safety(3) is
> proved.** Not by settling (MK) as stated, but by bounding the mass an exact zero could have.
> O026 §77: multiplying the pointwise Newton inequality by `|e₁|` before summing over the `h` odd
> characters gives `(|T|−2)² ≤ 9δ`, so `|T| ≤ 12`; with the mass law `|T| ≡ 2 (mod 4)` and
> `|A|,|B| ≥ 3` the mass is 6 or 10, and each of the six surviving half-splits dies — three at the
> prime 2 (digit 1 of the even pair equation), `(4,6)`/`(6,4)` because a symmetric half would need a
> unit `e₂` (O026 §78), and `(5,5)` because `e₁(A)e₁(A)^*` would be an element of `ℤ[√2]` with
> trace 10 and norm 1 (O026 §79). The three attacks of §6 are therefore no longer needed.


**Proved `[P]`** (asserts queued for the standing machine pass): the kill
equation; the condensate formula; the engines and **the mismatch lemma**
(the one veto); **the slope lemma**; the mono-parity theorem and carry
equation; **the mass theorem**; **minimal-mass safety**; **the safety
criterion (safety ⟺ (MK))**; the matching lemma; the completion identity;
the `P₁` closed form; the section identities; the family system; the
packet-toll identity; the D-ladder theorem; the member current equation
and the `k = 1` kills (odd-gap, subcase); the coset–cluster families.
**Refuted `[X]`:** the half-turn law (S148 → S150 — the promote-without-
probe pattern's third instance; the counterexample is the eigen-equation's
own solution). **Verified `[T]`:** the base (h = 8
exhaustive, h = 16); the lift equivalence transport; the S109–S118
identity queue; the census taxonomies. **Open:** **(MK) on mixed members,
`m ≥ 10`** — equivalently, by §5, safety(3) itself; its live surfaces are
§6's three attacks. **Owed bookkeeping:** the machine pass (S138 +
S142–S146 queues); the member-scope quantifier pinned to `THE_PROTOCOL`;
the multiset scoping of §4 as stated.

**Cross-lane audit (O026 §§46–52, 2026-09-04).** The O lane reaches (MK) by a
different split: O026 §11 proves (MK) for every mixed member whose parity halves
both have sum-valuation `≥ 2`, so (MK) is open only on `v(e₁(S)) = 2` (G1: no
pair-host beyond the §50 closed form) and `v(e₁(S)) = 1` (G2: odd–odd at the
exceptional depths; S152's `n₁ = 1` kill is its smallest sub-stratum). Also
banked there: (MK) on the deep branch (§46, all `h`), on every bare-pair family
(§47; the `j = 1` coset–cluster family is its `J = 2` case), and on the pair +
quarter family (§27 + §50); the born spectrum `{0,1,3,4,5}` derived; the digits
the lift freedom cannot reach are `0, 2^k − 1, 3·2^k − 1` (§49). Reading rule: a
later statement wins — the open gate is now G1 + G2, not (MK) at large.

---

**Provenance:** `SAFETY_2ADIC.md` (the mechanism chain, S083–S146) and the
round notes `PRIZE_PROOF_S142…S147`. **ℤ-safety(3) is proved (banner at the top); the mod-4 form of §0 is not; the prize
is not proved. The chain is now three engines, two digits, one induction,
and one gate — and the gate is written as two equations whose every symbol
is elementary.**
