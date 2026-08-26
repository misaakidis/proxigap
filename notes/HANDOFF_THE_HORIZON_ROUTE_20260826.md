# HANDOFF — the horizon route: method, destination, what is proved, and what to do next

**2026-08-26. Written for an agent taking over the R483–R524 line.** It supersedes
`notes/HANDOFF_THE_RIGIDITY_ROUTE_20260826.md` §8 (its open list); that document's §§0–7 remain
valid and are worth reading first for the arc and the divergence diagnosis.

**Read before `THE_PROOF.md` and `CHAIN_PAPER.md`.** Both are current on constants but neither
carries R539–R543, and `THE_PROOF.md` §6/§7 still contains the slack-law error of §7 below.

---

## 0. The method — five rules, all load-bearing

1. **Never counting, never archimedean.** Not "avoid estimates" — *neither tool can say anything
   here*, and §2 gives the proofs.
2. **Every residual is looked at from the horizon, where it disappears.** A reciprocal, a
   conjugation, a reality condition — each is an *operator* at the root and a *re-indexing* at the
   leaves. Go to the leaves first. §3 is the dictionary.
3. **Rigidity at every rung, because building and verifying meet there.** The fold is the hash;
   build runs leaves→root, verify runs root→leaves; they meet at each rung and the meeting is one
   nonvanishing determinant. Never argue at one rung; argue at the step and telescope.
4. **Use the smooth domain's own structure and nothing else** — the `𝔮`-adic ultrametric and the
   strong antichain. §5.
5. **The algorithmic frame is arithmetic coding + Berlekamp–Massey**, not probability. §6.

---

## 1. The destination

Two statements, both from the era being resumed.

**R513 — the telescope.** *A witness is a locator with a gap. The fold preserves the gap and halves
the mass; iterating, every witness telescopes until its mass meets its gap — a **corner** — and
corners are rigid.* Two corners: root (`V = X^a + c`, a coset, value a torsor coordinate) and
horizon (pair-free with a gap, **empty**). One rigidity: `Res(A_U,B_U) = ±∏(u_i+u_j) ≠ 0`.

**R499 — the isometry, and why safety and attack are one theorem.**

> Modulo grain, the strata re-bookings, and the `h`-shifted attribution sheet, the certificate map
> is an **isometry**: `v_𝔮(F(T) − F(T′))` = the 2-adic transport cost of `(T,T′)`.
> Both metrics are ultrametric, **balls partition**, and an isometry carries partitions to
> partitions: `#{value balls} = #{transport balls}` — an **equality**. Safety ("at most `2^A`") and
> the attack ("at least `2^A`") are the same count. *"On a smooth domain, two-sidedness was never
> two theorems; it is one ball count, exact because nothing overlaps."*

R499's own owed item is **the seam**: that the two sheets (transport on the unions, `h`-shifted
transport on the attributions) and the strata re-bookings compose without loss, level by level.
R499 calls it *"the paper's remaining section, not its remaining conjecture."* **That is the target.**

---

## 2. Why counting and archimedean are both excluded — with proofs, not preference

**Counting.** CHAIN_PAPER item 15's four vacuity theorems: pigeonhole is vacuous; overlap counting
is vacuous *at every rate* (`s²/n > s−1` is false for constant `ρ`); the second moment is blind at
capacity (Johnson is a **crossing**, not a tool); and digital blindness (`𝔮` carries no `p`, so no
purely digital argument bounds `ε`). Item 15′ adds that the certificate is a `𝔮`-**unit** on alive
pencils, retiring depth/norm/volume/theta arguments in one line. Consequence, verbatim:

> *The census must be **exact**, **algebraic**, and **structural** … Below Johnson, distance beats
> counting; at capacity, only identities do.*

R499 explains *why*: **"in a partitioned world there is nothing for an inequality to say."**

**Archimedean.** R542 (B145) found the sharper reason. The collision invariant
`ρ(X) = e_m(X)·σ_{−1}(e_1(X))/e_1(X)` has `|σ(ρ)| = 1` at **every** archimedean place — so
`N(ρ) = ±1` always and the norm test is *vacuous* (verified: norm divisibility holds in 124/124
reflection-closed **and** 44/44 non-closed cases). Hence:

> ### The archimedean half of the product formula is **free**. All content is at the finite places. Kronecker only bites once integrality is supplied, and integrality is a finite-place question.

*Do not spend rounds on norms, weights, or moduli. They are automatically satisfied.*

---

## 3. The horizon dictionary — where the residuals go to disappear

| at the root it looks like | at the horizon it is | source |
|---|---|---|
| `σ_{−1}` (complex conjugation) | **reversal** of the locator stream | item 47, R543 |
| reciprocity `e_{m−i} = e_mσ_{−1}(e_i)` | **the stream is a palindrome** | R543 (i) |
| "twisted-real" | **the palindrome's centre** | R543 (ii) |
| reflection `α ↦ ν/α` | the `ν`-twisted **self-reciprocal** locator | R542 |
| `e_1(T) = 0` | `T` is a union of antipodal pairs (`ker = (x^h+1)`) | item 25 |
| the **key equation** | **a collision** — no extra linear content | item 47 |
| a sign flip | a change of `𝔮`-depth `≥ h`, invisible in the top half of the Merkle path | B144(ii) |
| the Merkle path of a configuration | the `𝔮`-adic expansion of its certificate, root-first | item 20 |

**The rule in practice**: when a statement mentions an inverse, a conjugate, a norm or a reality
condition, rewrite it at the horizon *first*. Three rounds of this session were spent on
"twisted-real" before noticing it was the middle of a palindrome.

---

## 4. What is proved on this route (R539–R543) — with the verification counts

**The move law, integrally** (B144(i), `[P]`, 127232/127232):
`e_j(T^δ) − e_j(T) = −2·Σ_{i\ odd}(−1)^i e_i(B)·e_{j−i}(R)`, `R = T∖B` — item 39's kernel law with
the factor `2` and the signs restored (39 is its mod-2 shadow).

**The horizon is move-blind** (B144(ii), `[P]`): `v_𝔮(Δ_j) = h + v_𝔮(e_{j−1}(T∖α))`, and the
certificate is a `𝔮`-unit on alive pencils — **no move ever changes the leading digit.**

**Single-move forcing IS the horizon corner** (B144(iii)): `Δ_j = −2α·e_{j−1}(T∖α)`, invisible ⟺
`e_{j−1}(T∖α) = 0` — the same statement one size and one index down. Base cases proved (`j=1`:
`e_0 = 1`; `j=2`: the antichain). `[M]` 0 of 72576.

**The readout is a palindrome** (B146(i), 10224/10224): `σ_{−1}(S(j))·e_m(T) = S(m−j)` for `b` even.

**The centre is the defect, and it is half price** (B146(ii), 1584/1584): at `j = m/2`,
`S = e_m·σ_{−1}(S)` **automatically**, so `S = 0` costs codimension `φ(n)/2` instead of `φ(n)`.
The mirror condition is *implied* — off-centre you pay once, at double rate.

**That locates the kernel exactly** (B146(iii), exhaustive at `n=16, m=8`): `b` odd has **no
self-reciprocity** (the substitution flips parity) ⟹ empty; `b` even off-centre ⟹ empty; `b` even at
`j = m/2` ⟹ populated; `b = m` is the global involution (invisible iff `j` even).

**The palindrome is fold-stable** (B146(iv), 312+228+212 checks): both polyphase halves of the carry
are palindromes, products of palindromes are palindromes, and `m = 2t+2m′` is always even so the
bands never mix. *The symmetry descends intact; what fails to descend is the defect's **membership**
in the fixed locus.*

**The centre map derives 67a's trichotomy** (B146(v)): on-centre ⟺ `t ≤ 1` (**the floor absorbs
`t = 1`**); `t ≥ 2` drifts by `t/2` per level. So `t=0` crystal / `t=1` band-is-a-unit / `t≥2`
band-couples have **one cause**. Same boundary B142(iii) found at `t = 3`.

**The drift identity** (B146(vi), 1200 towers): `D_0 − D_b = Σ_{c<b} 2^c t_c` — the centre's
displacement **is** the accumulated carry. Pinned tower ⟹ drift 0, dead-centre horizon to root.
Carries displace at `2^b t_b`, **doubling per level**: depth is cheap, the horizon expensive.

**Seam consequence**: composition is loss-free while `t ≤ 1`; the first `t ≥ 2` carry forfeits the
half-price discount **permanently**. That is B138's *"pinned at every level ⟺ coset union"*,
re-derived from reciprocity — and those are exactly the configurations B135 counts as `3^{N/2}`.

---

## 5. The domain's own structure — the only inputs allowed

**The `𝔮`-ultrametric.** `𝔮 | 2` is the unique prime of `ℤ[ζ_n]` above 2 (`n = 2^k`), totally
ramified, `v_𝔮(2) = h = n/2`, residue field `𝔽₂`. The **lowbit law** (item 18):
`v_𝔮(x^c − 1) = 2^{v₂(c)}` — *the address is the valuation*; antipodes are the closest pairs.
Item 42's toolkit: in `A = 𝔽₂[u]/(u^h)`, `ord_u p₁(B) = min\{i : \#\{a∈B : bits(i) ⊆ bits(a)\}` odd`\}`
— **valuations are tree distances**.

**The strong antichain** (item 43). The graded pieces of `A` are one bit each, so vanishing is
parity-per-order and **distinct leading orders forbid kernels**. A kernel forces leading-order
collisions, and leading orders are tree data — *each digit of vanishing costs one more 2-adic
coincidence of addresses.* Concretely: `ker(ℤ[x]/(x^n−1) ↠ ℤ[ζ_n]) = (x^h+1)`, so **a vanishing sum
of distinct domain points is exactly a union of antipodal pairs** (item 25), and for pair-free `U`,
`Res(A_U,B_U) = ±∏_{i<j}(u_i+u_j) ≠ 0` — a pairwise sum vanishes iff two points are antipodal.

**R494's depth–weight law**, the safety keystone of the era: *for two commitments to collide, their
difference must be deep.* The `+1` lemma — **cancellation buys exactly one digit, never more** —
gives `d(S) ≤ h − h/2^{v₂(|S|)}`, depending on `|S|` only through its 2-adic valuation, **with
equality exactly at cosets, the fold's own fibres**. Its stated purpose: *converts the last
statistical residue into a **classification**.* "A smooth domain can only collide with itself."

**Scope fence, non-negotiable.** A `[P₀]` item is not automatically true mod `p`: `e_j(T)` may be a
`𝔮`-unit and still lie in `𝔭`. Rigidity owns characteristic zero; `ℤ[ζ] → 𝔽_p` is one-way, so ★ and
the dirty side are **not this route's problem**. Also: smoothness forces `p ≡ 1 (mod n)` (total
splitting), so `σ_{−1}` does **not** fix `𝔭` — conjugation is available at `𝔮` and unavailable at
`𝔭`. Every reality/CM argument is char-0 only, by construction.

---

## 6. The algorithmic frame

**Arithmetic coding** (R490, CHAIN ⟨R490⟩). Reveal positions binary digit by digit, coarse to fine;
stage `s` perturbs at `𝔮`-depth `2^s`, finer stages at `≥ 2^{s+1}`. So the readout is affine-linear
in the stage-`s` bits inside the band `[2^s, 2^{s+1})`, and the stages telescope:

> ### The certificate map is an **arithmetic coding of the tree** — coarse position digits occupy shallow value digits, fine occupy deep. A **prefix code**. **Binding is decodability of that code.**

with capacity identity `Σ_s min(m,2^s) ≈ log₂C(n,m) + O(m)`. And **abundance is band arithmetic**:
deep stages (`2^s ≥` freedom) are binding; coarse stages (`2^s <` freedom) have `rank_s ≤ 2^s`, so
**collisions are forced, by arithmetic, not by accident** — this retrodicts R470's measured profile
as `min(l_s, 2^s)`. *Caveat: that is the rung-1 (unconditioned) statement, where the total is the
full entropy; it shapes the fibre profile without bounding the census.*
R519 §2's bijection (four states per class, `4^{N/2} = 2^N`, the pair state descending as the next
level's occupancy) survives **as a statement about the family**; §§3–4 were retracted by B135.

**Berlekamp–Massey** (INSIGHTS §IV.15). *The degeneracy of each rung is the next rung.* The memory
recursion is exact, the amnesia locus of the rung-`a` descent **is** the rung-`(a+1)` list, and

> ### the recursion is **Berlekamp–Massey's counting shadow — memory = nonzero discrepancy, amnesia = zero.** The rung is BM's linear complexity.

And item 47 closes it: the horizon reversal gives `g^* ≡ (1 + γx^{j+1})·Ẽ_T (mod x^{j+2})`, whose two
overflow coefficients **are** the witness theory (`[x^j]` the family condition, `[x^{j+1}]` the
certificate) — *the key equation is equivalent to a collision.*

---

## 7. Corrections — do not redo these

- **`THE_PROOF.md` §6/§7's slack law double-charges the carry.** `σ′ = σ/2 − u` with `u = |U|`
  predicts `max t = 3` at `n=32`; B69 measures **6**. Correct: `σ′ = σ/2 − t`, `t = |U|/2`. **§9's
  "O(1) dust per bracket" was derived at the wrong decay rate — re-derive the staircase exponent
  before quoting any census constant.** *(Highest-priority mechanical item.)*
- **`drift ≤ σ_0/2` is false** (off by exactly 1 — a terminal corner counted as drift). The drift
  *identity* of §4 is the correct relation.
- **Reflection-closure is sufficient, not necessary** for a collision (B145(iv)). The exact
  condition is a ratio identity; B144(v) was exact only because `|R| = 2` forced torsion.
- **`e_1 ∣ e_3` was the wrong general object** (B145(vi), retracted within R542). The right one is
  `e_1 ∣ e_{m−1}` ⟺ `(e_1)` a **self-conjugate ideal** ⟺ `X` reflection-closed (measured every
  `m = 3…8`, 0 disagreements). It is *not* the same object as B142(iii)'s `t = 3` `ε_1 ∣ ε_3`.
- **Thinness of that divisibility points the wrong way** (B145(vii)): by item 67, binding is the
  *attack* direction. Do not try to prove it thin.
- **`c = log₂3/2` exactly** (B135) — `c = H(μ)` is retracted; the answer `a^* = 4097` is unmoved for
  any `c ∈ (0.5, 1.0]`.
- **Two harness bugs worth knowing**: the fold `μ_n → μ_h` is `c ↦ c mod h`, **not** `2c mod n`; and
  `σ′ = σ/2 − t` must not be run past the level where `a` turns odd (compute `σ_b = m_b − a_b` with
  `a_{b+1} = ⌈a_b/2⌉`).
- **Two of the program's kills are classical** (B143): item 23's emptiness kill is a corollary of
  Lam–Leung, and [DZ02]'s `p=2` trace decomposition **is** our parity split. Cite them.
- **The polynomial-Pell literature is a false friend** (B143(v)) — genus ≥ 1 there, genus 0 here.
  Item 49c cannot be discharged by citing it.
- **Grep the ~200 notes before claiming novelty.** This session re-derived banked results twice and
  claimed two things were missing that were already banked.

---

## 8. Open items, in this route's own terms

1. **The seam** (R499 §4/§5) — the two sheets and the re-bookings composing without loss, level by
   level. §4 supplies the attribution sheet's exact law and its defect locus; what is owed is the
   composition. *This is the route's target.*
2. **Does the `t ≥ 2` carry tax bound the free strata?** Each such carry costs `φ(n_b)/2` extra
   dimensions at every level below its first appearance (§4). **This is a dimension count, not a
   census** — the first form of the safety question item 15 permits. *Start here.*
3. **The horizon corner** (item 49b's middle) — `T` pair-free ⟹ `e_j(T) ≠ 0` for odd `j`. Ends
   proved (`e_1` by the antichain, `e_{m−1}` by reciprocity); the middle is open, and it is where
   the telescope deposits everything it does not kill. Smallest instance: `e_3(U) ≠ 0` at `|U| = 6`.
   **No literature exists on it** (B143) — nothing external is coming.
4. **Re-derive the staircase** under the corrected slack law (§7). Mechanical, load-bearing.

Not this route's problem: ★, the dirty side, the menu bookkeeping, the `ρ=½` field-size condition.

**Addendum (R544, same day — read `notes/PRIZE_PROOF_ROUND544_20260826.md` next).** Item 4 is
**reframed**: at offset 1 there is no slack law and no dust — the antichain forces pinning outright
(pay branch empty; witnesses only at rungs `2^s`; census = the pure staircase, proved) — so the
slack law must be derived once, correctly, on its true domain: the **interior-window fold** (M0),
which also carries the whole answer point (`a^*` is odd — unrealizable at offset 1). Item 3 now has
its mechanism named: `e_j(U) = 0 ⟺` the `j`-subset-sum distribution is antipode-invariant, so the
corner's rigidity = **antipodal matchings + linear systems mod `2^k`**; `(4,2)` proved for all `n`,
open cells `(5,2), (6,3), (8,2..4)`; measured totally rigid (all `j`, not just odd) for
`n ≤ 32, m ≤ 8`. Item 2 unchanged, with sharpened context: the tax's entire domain is
interior-offset **mixtures** — a carry can never vanish alone, only hide behind pairs.

**Addendum 2 (R545 — `notes/PRIZE_PROOF_ROUND545_20260827.md`).** Item 3's smallest instance is
**CLOSED**: `e_3(U) ≠ 0` for every pair-free 6-set in every `μ_{2^k}` (the syzygy calculus — three
one-line kill lemmas + a 1,411,136-matching finite certificate, uniform in `n`), and with it
**total rigidity through mass 7** (all `e_j ≠ 0`, all `j`). First open cell now `(8,2)`, whose
exact form is the fold-collision equation `e_1(U)² = e_1(πU)` (Newton telescope, B148(v)).

---

## 9. Artifacts

| what | where |
|---|---|
| the arc R483–R524, and how the program diverged | `notes/HANDOFF_THE_RIGIDITY_ROUTE_20260826.md` §§0–7 |
| the telescope and the two corners | `notes/PRIZE_PROOF_ROUND513_20260825.md` |
| the depth–weight law | `notes/PRIZE_PROOF_ROUND494_20260825.md` |
| **the isometry — the destination** | `notes/PRIZE_PROOF_ROUND499_20260825.md` |
| arithmetic coding / band abundance | `notes/PRIZE_PROOF_ROUND490_20260825.md`, CHAIN ⟨R490⟩ |
| Berlekamp–Massey as the rung ladder | `INSIGHTS.md` §IV.15 |
| this route's results | CHAIN B142, B144, B145, B146; rounds R539, R541–R543 |
| runnable verifications | `experiments/r541_horizon_move_kernel.py`, `r542_pinning_the_axis.py`, `r543_palindrome_and_drift.py` |
| the ledger of record | `CHAIN.md` (B1–B146) |

**The prize is not proved.** This route's honest claim is narrower than R513 hoped and sharper than
it was: *rigidity owns the envelope and both corners; the cascade owns the interior; the readout is
a palindrome whose centre is the only place the isometry can fail; and that centre is fold-stable
exactly while the carry is at most one.*
