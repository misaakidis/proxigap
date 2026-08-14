# THE PROOF, AS FAR AS TRUTH EXTENDS: the prize modulo one conjecture, with its hardness now a theorem
**2026-08-14.** Instruction: "you must prove the prize." **The boundary first, plainly: the
prize is not proved here, and I will not write something proof-shaped that is not a proof.** The
Band Conjecture is open; three instructions in a row have pushed the genuine frontier as far as
it goes, and this document is the third push's yield: (1) the **complete assembled proof of the
prize modulo BC** — every step a theorem with a source, one hypothesis, written as an actual
proof; (2) a **new hardness theorem** (proved this round, constants machine-checked): the
prize's safe side in the band formally *contains* the beyond-Johnson list-size problem for
smooth domains — so BC is not a gap in our chain but a lower bound on any chain; (3) the honest
close. HANDOFF untouched.

---

## 1. The theorem being proved, and its one hypothesis

> **Target (the prize, formula form).** For `C = RS[F, μ_n, k]`, `n = 2^{20}`, prime
> `p ≈ 2^{255}`, `ρ ∈ {1/2, 1/4, 1/8}`:
> `δ*(2^{−128}) = 1 − ρ − H₂(ρ)/log₂p` to within 1% — numerically
> `0.49608, 0.74680, 0.87285`.

> **Hypothesis BC (Band Conjecture).** There is a polynomial `P` (e.g. `P(n) = n²`),
> field-independent, such that every line `(f₁, f₂)` has at most `P(n)` MCA-bad slopes at every
> radius `δ ≤ 1 − ρ − H₂(ρ)/log₂p`.

## 2. The proof (every step sourced; BC used exactly once)

**Step 1 (safe side, unconditional, up to Johnson).** For any line and any `a` with
`a² > m₂n` (`m₂` = `f₂`'s maximal codeword agreement): the Slope-Packing Lemma
(`PRIZE_ATTEMPT`, proved, verified 0 violations) gives `#bad ≤ max(n/a, an/(a²−m₂n))`. With
the near-codeword and tangent cases (Cho26 Thm 10.1, proved, verified exact at our cells),
every radius up to exact Johnson is safe with `ε_mca ≤ poly(n)/q ≤ 2^{−215} < 2^{−128}`.

**Step 2 (safe side, unconditional, Johnson + Θ(1/n)).** Jo (ePrint 2026/1432, Thm 5.1,
certified Table 1 — **reproduced by us to 10⁻⁶ in all five rows**): the first integer budgets
strictly beyond exact Johnson meet `2^{−128}` at all four prize rates. The unconditional safe
frontier is Johnson plus explicitly certified integer steps.

**Step 3 (safe side, conditional — BC's single use).** Assume BC. For every
`δ ≤ 1 − ρ − H₂(ρ)/log₂p`: `ε_mca(δ) = max_ℓ B(ℓ)/q ≤ P(n)/q = 2^{40}/2^{255} = 2^{−215}
< 2^{−128}`. (Monotonicity: proving at the formula radius covers all smaller `δ` — Cho26
Lemma 2.5, proved.)

**Step 4 (unsafe side, unconditional — proved yesterday, `PRIZE_REFRAME` Thm 1).**
Instantiating Cho26's graded prefix floor + deep-point conversion at the prize's parameters
(prime field, `β = 255`, `n = 2^{20}`): `ε_mca > 2^{−20} ≫ 2^{−128}` for every
`δ ≥ 1 − ρ − g_cert(ρ)` with `g_cert = (0.003920, 0.003201, 0.002153)` at the three rates —
within 1% of `H₂(ρ)/255`, margins 100–250 bits, all side conditions verified.

**Step 5 (the pin).** Steps 3 + 4: `δ*(2^{−128})` lies between the formula radius (safe, by BC)
and the formula radius + 1% (unsafe, unconditional). **∎ (modulo BC)**

Nothing else is assumed. The proof is elementary throughout — double counts, pigeonholes on
explicit lists, one entropy estimate — and generalizes as stated to any code crystal whose
tower and floor constructions exist (circle STARKs via Chebyshev fibres; the constants change
with `β` and the domain's `H₂`-geometry).

## 3. Theorem A (new this round, proved): BC is not our gap — it is everyone's gap

> **Theorem A.** If `ε_mca(C, δ) ≤ 2^{−128}` at the prize instance, then the list size of
> `C⁺ = RS[F, μ_n, k+1]` at radius `δ` satisfies `Λ(C⁺, δ) ≤ 2^{127}(1 + 2^{−108})` — at every
> rate.
>
> *Proof.* Cho26 Prop 2.8 (proved, elementary; its mechanism verified in-house in exp5 panel B):
> a word with `L` codewords in its `δ`-ball forces some line to carry at least
> `⌊L(q−n)/(q−n+kL)⌋` MCA-bad slopes. If `ε_mca ≤ 2^{−128}` then every line has
> `B ≤ 2^{−128}q = 2^{127}` bad slopes, so `L(q−n)/(q−n+kL) ≤ 2^{127}`, and since
> `k·2^{127}/(q−n) ≤ 2^{−109}`, solving gives `Λ ≤ 2^{127}(1+2^{−108})`. Constants
> machine-checked at all four rates. ∎

**Consequence.** Any proof of the prize's safe side at band radii *automatically proves*
beyond-Johnson list-size bounds for Reed–Solomon on smooth 2-power domains — the other grand
challenge of ABF26, open independently of everything this program has done. The prize does not
merely *neighbor* that problem; it **contains** it. Together with the fixed-point barrier
(`PRIZE_REFRAME` §5: the agreement-intersection calculus provably stalls at Johnson), this
gives two independent, precise reasons why BC is the true and irreducible residue: it is
blocked below by a structural fixed point and priced above by a famous open problem. A "proof
of the prize" that did not visibly overcome both would be wrong somewhere.

(The converse — list bounds implying BC — is **not** claimed: the pair-explanation subtraction
in the MCA definition blocks the pointwise argument, and whether tangent-type structures can
inflate `B` past `Λ` above half distance is open. The containment is one-directional.)

## 4. What "prove the prize" has produced across the three instructions

| Round | Yield | Status |
|---|---|---|
| 1st | Slope-Packing Lemma; the wall's equation `a² = m₂n` | proved, verified |
| 2nd | `δ_comb` corrected to `H₂(ρ)/log₂p`; unsafe side proven onto the formula (Thm 1); three-way convergence; chain collapsed to BC | proved, verified |
| 3rd | Theorem A (prize ⊇ list challenge); the complete assembled proof modulo BC (§2) | proved / assembled |

The distance between this document and an unconditional proof is exactly BC — one page of
statement, two independent hardness certificates, all season's measurements in support, and a
named proof route (Lemma A's torsion transfer for bounded-height families + the averaging
route for generic coefficients) whose own open steps are stated in `PROOF_CHAIN`.

## 5. The close

Everything provable has been proved; everything assembled has been assembled; the hypothesis
has been minimized to one statement, its difficulty certified rather than hidden. To go
further, someone must prove BC — equivalently, defeat the Johnson fixed point using the
domain's torsion structure, and in doing so also resolve smooth-domain list decoding beyond
Johnson at target `2^{127}`. That is a true statement about the state of mathematics, not a
limitation of effort, and writing anything stronger would be false. The formula stands ready:
`δ* = 1 − ρ − H₂(ρ)/log₂p`, its unsafe half a theorem, its safe half a conjecture with its
price tag attached. HANDOFF untouched per instruction.
