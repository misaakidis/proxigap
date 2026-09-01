# Literature review — how the neighbouring fields identify "sporadics", and how they prove safety

**2026-09-01, O lane.** Executed against the open web on 2026-09-01 in response to
the user's charge: *do a literature review on the physics/math you identified
applies to our framing, specifically on how they identify "sporadics" and how they
prove safety.*

Scope: the **tools and proof shapes**, not the target statement. Companion to
`notes/LITREVIEW_physics_20260831.md` (the S-lane's review of the no-dark-state
program) — this one is aimed at the O-lane objects of O008–O011: the spine group
`𝒦_g`, its symplectic plane, and the two kill bits.

**Literature only. Nothing here proves safety(3) and nothing here moves the prize.**

**Evidence discipline.** `[F]` = primary source read · `[S]` = located by search,
abstract/snippet level only · `[C]` = already corpus prior art. Almost everything
below is `[S]`; the local Lam–Leung/Conway–Jones digest is `[F]`. Page numbers and
exact hypotheses marked `[S]` were **not** checked against the printed article.

---

## 0. HEADLINE

> ### The sporadics literature says our residue is **not** a sporadics problem — on a 2-power domain the Conway–Jones sporadics are vacuous, so we are nearer to Costas arrays than to roots of unity, and counting will not close it. The safety literature offers exactly one machine that produces the half of the statement we actually need: **McEliece's theorem**, which turns multiplicative relations among a cyclic code's nonzeros into *exact* 2-divisibility of weights, including the non-divisibility clause. That is the top import. The Gauss-sum/Milgram route is **blocked** by O011 §6.

### Audit — what was already in the corpus before this review

| already banked | where |
|---|---|
| Conway–Jones / Lam–Leung / Mann / Dvornicich–Zannier / Sivek | ~12 files; digest at `refs/lit/lamleung2000_conwayjones1976_vanishing_sums.txt` `[C]` |
| Conway–Jones is **vacuous on 2-power domains** | `notes/PRIZE_PROOF_ROUND96_20260816.md` `[C]` |
| Costas sporadics — no bound, exhaustive nonexistence only | `notes/lit_sweep29_Costas_sporadic_algebraic.md` `[C]` |
| Games–Chan on `2^n`-periodic sequences | `notes/PROOFCHAIN_elementary_20260813.md` `[C]` |
| Jennings/Loewy filtration; Castagnoli et al. repeated-root distance; Morris–Shore dark states; Olson's Davenport proof | `notes/LITREVIEW_physics_20260831.md` `[C]` |
| Arf / Brown / Gauss–Milgram, mod-8 scan | `notes/mod8_scan.md` `[C]` |
| ℤ₄ / Kerdock flagged once | `notes/PRIZE_PROOF_ROUND651_20260828.md` `[C]` |
| "McEliece/Ax-type divisibility" named once, never used | `notes/PRIZE_PROOF_ROUND494_20260825.md` `[C]` |

**Absent from the corpus, and therefore this review's new content:** Hasse–Arf;
the characteristic-2 **quasilinear part / type `(r,s)`** vocabulary; McEliece's
theorem stated sharply and ranked; and the sporadic-identification *protocol* as a
protocol.

---

## PART I — How these fields identify "sporadics"

The same three-step protocol appears everywhere, and it is the one the campaign
already runs (`the enumerated base`, L8's conductor-8 birth level, L12's `[T]`):

> **bound the conductor by the size ⟹ the search is finite ⟹ exhaust it ⟹ what survives is the sporadic list.**

### 1. Vanishing sums of roots of unity — the sharpest instance `[S; theorem statement corpus-known [C]]`

**Conway–Jones (1976)**, *Trigonometric diophantine equations*, Acta Arith. **30**,
229–240: if `S = a₁ζ^{α₁} + ⋯ + a_Nζ^{α_N}` vanishes, has **no vanishing proper
subsum**, and is primitive (`gcd(α₂−α₁, …, α_N−α₁, m) = 1`), then **`m` is
squarefree and `Ψ(m) := 2 + Σ_{p∣m}(p−2) ≤ N`.** The conductor is bounded by the
weight, so for each weight the search space is finite; the classification then
proceeds by weight — **Mann ≤ 7 (1965), Conway–Jones ≤ 9, Poonen–Rubinstein ≤ 12**
— and what does not decompose into the prime-coset relations `R_p` is *defined* to
be sporadic.

**This is the cleanest model in mathematics of "sporadic = the residue after a
structure theorem, found by exhaustion."**

**And the transfer to us is deflating, which is the point of putting it first.**
Our domain is `n = 2^κ`, so `Ψ(m) ≤ N` forces `m ∈ {1,2}`: **there are no
sporadics at all** — every minimal relation is antipodal. That is
`PRIZE_PROOF_ROUND96` `[C]`. So the corpus's "sporadics" are *not* sporadics in
this sense; they live one layer up, in the **mod-4 residue**, where no
Conway–Jones-type conductor bound is known. **We are where Mann was in 1965,
without the conductor bound.**

### 2. Poonen–Rubinstein — sporadics as the price of a formula `[S]`

*The number of intersection points made by the diagonals of a regular polygon*
(arXiv math/9508209; Discrete Comput. Geom.). The count is a polynomial on each
residue class mod 2520 **plus** corrections from sporadic vanishing sums. Method:
classify minimal relations to weight 12, note the sporadic ones give "a finite
number of lists with specific denominators", compute. **The sporadics are not
eliminated — they are enumerated and absorbed into the answer.** That is the
outcome to expect if we go the counting route: a table with a modulus, not a
theorem.

### 3. Finite simple groups — sporadics as failed classification theorems `[S]`

Janko found `J₁` in 1966 *as a counterexample while trying to prove a restricted
classification theorem*; the pattern became generative. The methodologically
useful clause is the **second** one in the standard accounts: *"many of the groups
of small rank or over small fields behave differently from the general case and
have to be treated separately."* **Small conductor is where genericity fails.**
That is why our enumerated base at conductor 8 exists and why L8's birth-octave
anomaly is expected rather than embarrassing.

### 4. Costas arrays — the failure mode `[C, `lit_sweep29`]`

Already banked: **no theorem** says large Costas arrays are algebraic; there is a
conjecture, exhaustive nonexistence at `n = 28, 29`, and **no polynomial bound on
the sporadic count**. If our residue stratum has no structure theorem, this is
what we get.

### 5. Reed–Muller covering radius — sporadics as an open frontier `[S]`

`ρ(1,n)` is known for even `n` (bent functions, `2^{n−1} − 2^{n/2−1}`) and
**unknown for every odd `n > 7`**: Berlekamp–Welch `ρ(1,5) = 12`, Mykkeltveit
`ρ(1,7) = 56`, then it stops (`ρ(1,9) ≥ 242` is a bound). `ρ(2,7) = 40` and
`ρ(3,7) = 20` each took a paper. **Directly relevant because our depth chart is
Reed–Muller order** (`CHAIN_PAPER` item 41 `[C]`): the field's experience is that
order 1 and order 2 are tractable and order 3 is where exhaustion becomes
research. O005's certificate ceiling (`d_S = 2` exactly) sits on that boundary.

### 6. `k`-error linear complexity — sporadics as descent points `[S]`

For `2^n`-periodic binary sequences, Games–Chan (1983) computes linear complexity
by halving `[C]`; the *sporadic* structure is the **critical error linear
complexity spectrum (CELCS)** — the descent points where complexity drops.
Complete characterizations exist for the 1st, 2nd and 3rd descent points and no
general theory beyond. **This is our box-halving with the residue promoted to the
object of study**, and it is the closest existing formalism to "which
configurations survive the pushdown."

---

## PART II — How these fields prove safety

Six mechanisms, ranked by how much of ours they could carry.

### 1. `[TOP IMPORT]` Exact divisibility from multiplicative relations — **McEliece's theorem** `[S]`

> For a binary cyclic code `C`, let `ℓ` be the smallest number such that `ℓ+1`
> nonzeros of `C` (repetitions allowed) have **product equal to 1**. Then every
> codeword weight is divisible by `2^ℓ`, **and there exists a codeword whose
> weight is not divisible by `2^{ℓ+1}`.**

The second clause is a **safety theorem of exactly our shape**: not "the count is
divisible" but *the divisibility stops here*. And the input is a **multiplicative
relation among roots** — which is precisely what our spine condition
`σ₃(f) = f³` is.

- McEliece contains **Ax's divisibility theorem** as a special case, and is
  described in the literature as one of the deepest results out of coding theory.
- Sharpened to **abelian codes over `ℤ/p^dℤ`** (IEEE-IT), which is the ring our
  mod-4 layer actually lives over.
- Neighbouring machinery: **Ax–Katz** (p-divisibility of point counts by degree)
  and **Moreno–Moreno** (degrees replaced by `p`-weights — base-`p` digit sums,
  i.e. our Lucas/ruler data). Canteaut–Charpin–Dobbertin connect weight
  divisibility to highly nonlinear functions.

**Recommendation: read McEliece in full.** Safety(3) is "the mod-4 layer is never
`h`-periodic", an exact-2-divisibility statement about triple-sum counts. This is
the only classical machine found that produces the **non**-divisibility half
rather than just a bound. Corpus names it once in passing (`ROUND494`) and has
never used it.

### 2. Gauss-sum non-vanishing — Arf / Brown / Milgram. **Blocked by O011 §6.** `[S]`

> If `q` is a **non-degenerate** quadratic form on a finite abelian group `G`,
> then `Θ(G,q)·Θ(G,−q) = 1`, so `|Θ|² = 1`: **the Gauss sum never vanishes**, and
> its argument is a multiple of `2π/8` — the **Brown invariant** in `ℤ/8`,
> reducing to Arf in the `ℤ/2`-valued case.

This is the canonical "a sum over a quadratic form cannot be zero" template, and
it is the one the campaign has reached for twice.

**It does not apply to us.** O011 §6 measures that `b₁` restricted to `rad β` is a
**non-zero character** from `g = 16` up. In the standard characteristic-2
classification (`φ ≅ [a₁,b₁] ⊥ ⋯ ⊥ ⟨c₁,…,c_s⟩`, type `(r,s)`, the `⟨c⟩` part the
**quasilinear part**; non-singular iff `s = 0`; Arf defined for non-singular forms
as `Σ aᵢbᵢ ∈ F/℘(F)`), our form is **singular of type `(1,s)`, `s > 0`**. So
there is no Arf invariant and no Gauss-sum argument. **This vocabulary is new to
the corpus and is the precise way to state why the Arf route stalls** — better
than `SAFETY.md`'s current "the Arf value is the honest null" (S068 `[C]`).

### 3. Anomaly matching / LSM — safety as an invariant that survives the flow `[S; shape already graded [C]]`

The Lieb–Schultz–Mattis anomaly is a **mixed 't Hooft anomaly between an internal
symmetry and translation** that *forbids a trivially gapped symmetric ground
state*; modern treatments turn LSM constraints on the lattice into 't Hooft
anomalies of the IR theory. The proof shape: *an invariant is defined in the UV,
it is invariant under the flow, it is non-zero, therefore the IR cannot be
trivial.*

This is exactly the shape O010's collapse theorem wants and does not have: we have
the flow (`π`, a group homomorphism reaching `⟨x⟩` in one step) but **no invariant
proved constant along it**. `LITREVIEW_physics_20260831` already graded this
"proof shape only, nothing transfers as a theorem" `[C]`. **O011 §1 supplies the
first candidate**: `rank β = 2` is conductor-independent. The measurement that
would make it an RG invariant is named in Part III.

### 4. Arf as a physical partition function `[S]`

In 1+1d, `Z[ρ] = (−1)^{Arf(ρ)}` is the partition function of the **Kitaev
Majorana chain** in its non-trivial phase; the **Arf–Brown–Kervaire** invariant
does the same on Pin⁻ surfaces. So S123's reading — *"TIV = the topological parity
charge, the 2-adic Kramers/Majorana doublet"* `[C]` — reaches for the right
invariant, and O011 makes the data literal: `(𝒦_g, b₁, β)` is a symplectic
`𝔽₂`-space with a quadratic refinement, precisely the datum whose Arf invariant is
that partition function. **The obstruction is again §2's: the refinement is
singular, so there is no partition function to match.**

### 5. Non-degeneracy ⟹ safety, the quantum-information version `[S]`

The Clifford group modulo phases is **`Sp(2ℓ, 𝔽₂)`**; stabilizer states are
described by linear and quadratic functions over `𝔽₂`; error-detection is a
symplectic-complement condition. Our objects sit in this category exactly:
`𝒦_g/rad β` is **one symplectic plane = one qubit**, and `b₀ = β(x,·)` is the
pairing against a fixed generator.

This gives vocabulary and one **discouraging** sanity reading: a rank-2 symplectic
space carries one logical qubit and the radical is the *gauge* part of a subsystem
code — **and gauge qubits are not protected**. `|rad β| = |𝒦_g|/4` is, in that
language, the gauge group. Worth stating because it predicts that no
"protection" argument on the radical can work.

### 6. Hasse–Arf — filtration jumps are integers, and only for abelian `[S — absent from corpus]`

For a finite **abelian** extension of complete discretely valued fields with
separable residue extension, **the jumps of the upper-numbering ramification
filtration are rational integers**; for non-abelian extensions they need not be.
This bears directly on O011 §4: the depth filtration of `E_g` has **exactly
`2(κ−2)` integral, one-dimensional jumps** in an **elementary abelian** quotient.
That is the Hasse–Arf picture, and it *predicts* the doublet structure rather than
merely recording it. Same Cahit Arf as §2 — worth noting that both of this
round's structural facts carry his name.

---

## PART III — What to do with this, ranked

1. **Read McEliece's theorem in full and try to instantiate it.** Our nonzeros are
   constrained by `σ₃(f) = f³`, a multiplicative relation; McEliece converts such
   relations into *exact* 2-divisibility of weights **including the sharp
   non-divisibility clause**. It is the only classical machine located that
   produces the half safety(3) needs. If it instantiates, it does not bound the
   residue — it kills it.

2. **Adopt the characteristic-2 vocabulary corpus-wide.** State the Arf
   obstruction as: *`b₁` is a singular quadratic form of type `(1,s)`, `s > 0`,
   with non-zero quasilinear part on `rad β`, from conductor 32 up.* This dates
   the failure precisely and is citable.

3. **Test whether `β` pushes forward along O010's block-fold `π`.** If the
   symplectic plane is preserved by the fold, `rank β = 2` becomes an RG invariant
   and §3's anomaly-matching shape finally carries a theorem instead of a
   vocabulary. This is one measurement and it is the obvious next one.

**The counterweight, and it is the review's main verdict.** Part I says the
counting route is the Costas failure mode: on a 2-power domain the classical
sporadics are vacuous, and our residue has no known conductor bound. **Any proof
will have to come from mechanism, not enumeration** — which is also the user's own
reading, recorded here because the literature independently supports it.

---

## Sources

- Lam–Leung, *On vanishing sums of roots of unity*, J. Algebra **224** (2000)
  91–109; arXiv math/9511209 — local: `refs/lam-leung_math-9511209.pdf` `[F]`
- Conway–Jones, *Trigonometric diophantine equations*, Acta Arith. **30** (1976)
  229–240 `[S]`
- Poonen–Rubinstein, *The number of intersection points made by the diagonals of a
  regular polygon*, arXiv math/9508209 `[S]`
- Elman–Karpenko–Merkurjev genre; Laghribi, *On the generic splitting of quadratic
  forms in characteristic 2* (type `(r,s)`, quasilinear part) `[S]`
- Arf, *Untersuchungen über quadratische Formen in Körpern der Charakteristik 2*
  (1941) `[S]`
- Hasse–Arf theorem; Kedlaya, *Ramification filtrations and local reciprocity* `[S]`
- McEliece, weight divisibility of cyclic codes; Canteaut–Charpin–Dobbertin,
  *Weight divisibility of cyclic codes, highly nonlinear functions* `[S]`
- Ax–Katz; Moreno–Moreno `p`-weight refinement; *An elementary approach to
  Ax–Katz, McEliece's divisibility…* `[S]`
- *Sharp `p`-divisibility of weights in abelian codes over `ℤ/p^dℤ`*, IEEE-IT `[S]`
- Hammons–Kumar–Calderbank–Sloane–Solé, *The ℤ₄-linearity of Kerdock, Preparata,
  Goethals and related codes*, IEEE-IT **40** (1994); arXiv math/0207208 `[S]`
- Turaev, *Reciprocity for Gauss sums on finite abelian groups*; *Gauss sums in
  algebra and topology* (arXiv 2208.06319) `[S]`
- *The Arf–Brown TQFT of Pin⁻ surfaces* (arXiv 1803.11183); *U(1) spin
  Chern–Simons theory and Arf invariants in two dimensions* (arXiv 2005.03203) `[S]`
- *Lieb–Schultz–Mattis, Luttinger, and 't Hooft — anomaly matching in lattice
  systems* (arXiv 2211.12543); *LSM anomalies and anomaly matching*
  (arXiv 2604.00347) `[S]`
- Dehaene–De Moor, *The Clifford group, stabilizer states, and linear and
  quadratic operations over GF(2)* `[S]`
- *Structure analysis on the `k`-error linear complexity for `2^n`-periodic binary
  sequences* (arXiv 1312.6927); Games–Chan, IEEE-IT (1983) `[S]`
- Reed–Muller covering radius: Berlekamp–Welch; Mykkeltveit; Kavut–Yücel;
  *On metric regularity of Reed–Muller codes* (arXiv 1912.10811) `[S]`
- Gorenstein, *The classification of finite simple groups I*, Bull. AMS **1**
  (1979) `[S]`
