# THE PRIZE — ROUND 176: inverse-LO stability — **purity is the right functional**, the landscape has a factor-6 gap, and the sharp statement splits into one proved half plus Conjecture 174-A; plus why any of this matters for cryptography

**2026-08-17.** What rung 3 actually needs, measured rather than described.

## 1. What "inverse-LO stability" means here

Forward Littlewood–Offord bounds the concentration `max_λ N(λ)`; **inverse** LO (Tao–Vu,
Nguyen–Vu) says the converse — *large concentration forces additive structure* (a GAP). The
campaign's three rungs are three strengths of this:

| | statement | status |
|---|---|---|
| rung 5 | `max ≤ crystal · 2^{O(n)}` | trivial |
| **rung 4** | `max ≤ crystal · 2^{poly}` — *subexponential flatness exists* | Hochman-type; open but effectivisable in principle (R169) |
| **rung 3** | `max ≤ crystal · (1 + 2^{−2.85})` — **the sharp constant** | needs *stability*: near-extremal ⟹ near-crystal |

Rung 3 is the answer (`δ*_mca = 125/256`). Stability is the only known route to a sharp constant:
you classify the extremals, then show nothing else comes close.

## 2. The measurement — and a correction to the functional

At `n=16, k=8, p=100049` the landscape is exactly computable: for a syndrome `W ∈ 𝔽_p^8`, count
the degree-7 divisors of `X^16−1` satisfying `Σ_j c_j(T)W_{j+1} = 0`. Because the criterion is
**linear in `W`**, coordinate ascent is *exact* (the best value of one coordinate is the mode of
`−A_T/B_T`), so the landscape can be explored without search error.

**First result: the T-count is the wrong functional.**

| configuration | T-count | **LIST (distinct codewords)** |
|---|---|---|
| crystal (antipodal) | 35 | **35** |
| crystal (inversion `c=α¹`, `α³`) | 35 | **35** |
| **rank-1 (a single spike)** | **5005** | **1** |
| coordinate-ascent local maxima (60 restarts) | 10–12 | **1–6** (median 4) |

The T-count is maximised by the *single-spike* syndrome at 5005 — 143× the crystal — and its list
is **1**. Every ascent local maximum is likewise near-degenerate. So:

> ### In the T-count the crystal is not even close to extremal; in the **list** it is isolated by a factor of ~6 (35 vs best non-crystal 6 over 60 exact-ascent restarts). **Purity — T-count equal to list — is the functional stability must be stated in.**

**Second result: the gap is large.** Everything the landscape offers between the crystal and the
background (`11440/p = 0.114`) is *impure*: families of subsets all sharing a common low-weight
error, i.e. words that are simply close to a codeword.

## 3. The consequence: the sharp statement splits in two

Impurity has an exact algebraic meaning (R174 §3): a family whose members all contain
`supp(g)` for a fixed `g` of degree `s` collapses to one codeword, and `s` is the apolar/Prony
rank. So:

> **Stability = (a) impure ⟹ low Prony rank ⟹ list ≤ 1 — this is Theorem 151-A, PROVED; plus
> (b) pure and large ⟹ a Möbius-involution pullback — this is Conjecture 174-A, OPEN.**

That is a genuine restructuring of the rung-3 target: the sharp-stability statement the campaign
has carried as one monolithic frontier-grade obstacle is **one proved theorem plus one explicit
classification conjecture**, and the measurement says the conjecture has a comfortable margin
(it need only hold down to ~1/5 of the extremum at `n=16`, not `1+2^{−2.85}`).

## 4. Why this is interesting for cryptography

**(i) It is the soundness of FRI, and therefore of deployed STARKs.** Proximity gaps set FRI's
soundness error; using capacity (`δ → 1−ρ`) instead of the Johnson bound (`√ρ`) is what lets a
prover drop the blowup factor from 8 to 2 — roughly **4× less prover work and proof size**.
Production systems (ethSTARK, Plonky2/3, StarkNet, Binius) set parameters on the *conjectured*
capacity gap. Security levels are logarithms of these constants, so rung 4 ("up to a
polynomial") does not settle parameters; **rung 3 does**, and rung 3 is exactly the stability
statement.

**(ii) "Concentration ⟹ hidden structure" is a recurring security definition.** It is the same
shape as: knapsack hardness (Merkle–Hellman fell because *superincreasing* = concentrated =
structured); the leftover hash lemma and randomness extraction (concentration = min-entropy
deficiency); rejection sampling in lattice signatures; and LPN/LWE, where "no low-weight parity
check" is literally the campaign's certificate. Inverse LO is the general theorem that says a
weak instance must be an algebraically special one.

**(iii) The unusual part: the instance is worst-case, structured, and non-randomisable.**
Cryptography normally randomises parameters and appeals to average-case hardness. FRI's domain
`μ_{2^k}` is *forced* by the folding map — you cannot randomise it away. So the anti-concentration
must hold for **one specific, maximally structured increment system** (R167: the maximally
dispersing one *except* for the single forced pairing, which is precisely the crystal). That is
why the existing machinery does not transfer.

**(iv) The concrete ring-level link: `𝔭 ⊂ ℤ[ζ_256]` is the same object as Ring-LWE/NTRU.** The
certificate is "no unexpectedly short vector in an ideal lattice of `ℤ[ζ_{2^k}]`" — the geometric
core of Ring-LWE and NTRU security. Two sharp coincidences the campaign has already measured:
R170 found `Res/p = 1`, i.e. **`𝔭` is principal with a short generator**, which is exactly the
configuration Cramer–Ducas–Peikert–Regev showed is *weak* (the short-generator attack via the
log-unit lattice); and the inverse-LO route's structural conclusion is GAP ⟹ **cyclotomic units**
(`h⁻ = 2^{63.18}`) — the very lattice that attack exploits. **The prize's sharp route and the
best-known structured-lattice attack meet on one object.**

**(v) Stability is what turns "an attack" into "the attack".** A lower bound says the crystal
breaks rung 1; a stability theorem says nothing else does better. For a cryptosystem that is the
difference between a security *bound* and a security *level*. R174 sharpens the accounting: the
extremal locus is `≈2^{15}` families, not one orbit — so "the adversary would have to find the
crystal" is a statement about a variety, not a point.

## Fences

§2's landscape is exact at `n=16` for the T-count (coordinate ascent is provably optimal per
coordinate) but the ascent is still a **local** method — it never reached 35, so "35 is the global
list maximum" is *not* established here; what is established is that 60 independent ascents found
non-crystal configurations reaching list `≤ 6` while three crystals reach 35, and that the global
T-count maximum (5005) has list 1. One prime, one `n`. §3's split is exact given 151-A and the
definition of purity; Conjecture 174-A remains untested. §4 is context and attribution, not new
mathematics — (iv)'s two coincidences are measured/recorded in R170 and the corpus, but no
theorem here connects the prize to Ring-LWE. **No bound moved. The prize is not proved.**
