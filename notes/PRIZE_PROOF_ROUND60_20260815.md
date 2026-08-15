# THE PRIZE, RIGOROUSLY — ROUND 60: the universality class — the code crystal is a GREM on the fold tower
**2026-08-15.** Instruction: the pattern *determinate → band of uncertainty → explosion* recurs
across physics; name the fields, find the known solutions, transfer. Corpus searched by technique
family first; **four of the modern quenched/annealed technologies have zero corpus hits.**

> **THE DIAGNOSIS.** Four things this programme has already established fix the universality class:
> the transition is **first order** (phase coexistence, latent heat 4.829 bits, critical nucleus
> `d₀ = 8192`); the disorder sits in the **boundary condition**, not the couplings; the counting is
> **isostatic/Maxwell** (R59); and the failure is at the **prefactor**, not the exponent. That is not
> a spin glass. It is **Derrida's Generalized Random Energy Model**:
>
> > **REM** = independent energies, no hierarchy ⟷ **random evaluation domain** (reaches capacity —
> > [AGL24], [GG25] Thm 4.15).
> > **GREM** = energies on a tree, one level per scale ⟷ **smooth domain**, and the tree is the
> > **2-adic fold tower** `μ_2 ⊂ μ_4 ⊂ ⋯ ⊂ μ_n`, 21 levels.
>
> **Derrida–Gardner solved the GREM exactly (1986)**: the free energy is the concave envelope of the
> level (entropy, energy) pairs, and the system **freezes level by level**, at the level whose own
> entropy first fails to cover the demand. Transposed and computed here, the rule is
>
> > **binding level `s_min` = least power of two with `log₂C(s−1, ρs) ≥ 127`; `δ* ≤ 1 − ρ − 1/s_min`.**
>
> It **reproduces the banked `δ* = 0.49609375` at `ρ = 1/2` exactly**, explains why that rate is the
> "birthday" coincidence (Stirling costs exactly one doubling there, and only there), and predicts a
> strictly deeper attack than the counting bound at the other three rates.

---

## 1. The pattern, across the fields that have it

| field | determinate phase | band of uncertainty | explosion | **what solved it** | transfers? |
|---|---|---|---|---|---|
| **REM** (Derrida) | high `T`: quenched = annealed | freezing point | condensed; `O(1)` states carry everything | **exact second moment** (energies independent) | this is the *random-domain* case — already solved in our literature |
| **GREM** (Derrida–Gardner) | above every level's freezing | level-by-level freezing | condensed at the binding level | **exact: concave envelope of level entropies** | **THIS IS OUR CLASS** — §3 |
| **Branching random walk / log-correlated fields** (2D GFF, characteristic polynomials, `ζ` on the critical line) | mean behaviour | the freezing window | `max ≫ mean` | **barrier (truncated) first and second moments** — Bramson's `−(3/2)log n`; Kistler's multiscale refinement | **YES**, and **0 corpus hits**; it is a *prefactor* theory, which is exactly what `DEEP.BIRTHDAY.PREFACTOR` says is missing |
| **Random `k`-SAT / CSP** | unique cluster (RS) | clustering → condensation | UNSAT | **count clusters, not solutions** + small-graph conditioning (Ding–Sly–Sun); exact for XORSAT by linear algebra | partly — corpus R85 kills small-graph conditioning (the correction family is the bulk, not small) |
| **Directed polymer in random media** | weak disorder (quenched = annealed) | critical | strong disorder, localized | `L²` martingale above; **fractional moments + coarse-graining** below | 0 corpus hits; the `L²` half is the dead second moment, the fractional half is not |
| **Anderson localization** | extended | mobility edge | localized | **fractional moment method** `E[|G|^s]`, `s<1` (Aizenman–Molchanov) | 1 hit only — and it evades the second moment by construction, which is our exact failure |
| **Rigidity percolation / jamming** | floppy | isostatic point | rigid | **pebble game / matroid** (Laman, Jacobs–Thorpe) — exact combinatorics, no probability at all | our rigidity matroid is *uniform* (that **is** MDS); the deviation is higher-order MDS (`R2.MDS128.ONE.RUNG`) |
| **Random graph / percolation** | subcritical | **critical window** `n^{−1/3}` | giant component | **exact generating functions, local limit theorems** (Bollobás; Janson–Knuth–Łuczak–Pittel) | the prize *is* a critical-window problem — `DEEP.BIRTHDAY.PREFACTOR` says every exponent-level tool is blind there |
| **Shannon coding** | below capacity | the gap to capacity | above capacity | **finite-blocklength dispersion** (Polyanskiy–Poor–Verdú) | our `δ* − Elias = O(1/n)` is precisely a finite-blocklength correction (R59 §2) |
| **Random-field Ising** | ordered | rounding window | disordered | **Imry–Ma** (bulk gain vs surface cost) + **Aizenman–Wehr** | matches "disorder in the boundary" but needs a dimension and a continuous transition; ours is first-order and dimensionless |
| **Nucleation / spinodal** | binodal | metastable band | spinodal | classical nucleation theory: the **critical droplet** | already present: the corpus's critical nucleus is `d₀ = 2q` |
| **Euler buckling → Koiter** | stable | critical load | collapse | post-buckling / imperfection sensitivity | metaphor only; no stochastic content |

**The classes differ in their solutions far more than in their phenomenology**, which is why naming
ours matters more than collecting analogies.

## 2. Which class we are in — the four diagnostics

| diagnostic | value | rules out | rules in |
|---|---|---|---|
| **order of the transition** | **first** — bimodal histogram, phase coexistence, latent heat `4.829` bits, critical nucleus `d₀ = 8192` (corpus `PHASE.DIAGRAM.IS.ONE.BOUNDARY`) | continuous-transition machinery; RSB cascades | nucleation, GREM freezing |
| **where the disorder lives** | the **boundary condition** (the received word); `𝒞`, `μ_n`, the band are identical in every instance (corpus `DISORDER.IS.BOUNDARY.NOT.COUPLINGS`, confirmed by R59 §1) | SK, Parisi, Guerra, Ghirlanda–Guerra — all interpolate in a coupling distribution we do not have | random-field and extreme-value pictures |
| **the counting structure** | **isostatic** — unique decoding, Elias and `δ*` are three pricings of one Maxwell count (R59) | — | GREM (each level has its own count) |
| **the failing scale** | **prefactor**, never exponent (corpus `DEEP.BIRTHDAY.PREFACTOR`: five zero-slack coincidences, all `√`-cancellation at the birthday scale) | every leading-order tool, *by construction* | local-CLT, barrier methods, exact envelopes |

## 3. The identification

**REM ⟷ random evaluation domain.** Independent energies, one level. Quenched = annealed above
freezing, and the freezing point is capacity. This is exactly the state of the literature for random
domains: [AGL24] for lists, [GG25] Thm 4.15 for MCA — **capacity, and the proof is a second moment,
which works because there is no hierarchy.**

**GREM ⟷ smooth domain.** A smooth `ℒ` is a chain of subgroups; the fold map `x ↦ x²` is the tree.
Energies acquire a hierarchical correlation: two codewords whose agreement sets share coset structure
at level `j` are correlated at that level and independent below it. **That is precisely the GREM's
covariance.** And it is precisely what [KKH26] exploits: its construction projects `π : H → G` onto a
subgroup of *logarithmic* size and reads off the level's own entropy.

**Derrida–Gardner's freezing rule**, transposed: the smooth-domain code freezes at the first tower
level whose own family entropy covers the demand. With the demand fixed at `ε*|𝔽| = 2^127` and level
`j` carrying `log₂C(s−1, ρs)` bits (`s = 2^j` — the [ABF26] Cor C.7[g] family at that level, R58 §5):

> **`s_min` = least power of two with `log₂C(s−1, ρs) ≥ 127`,  and  `δ* ≤ 1 − ρ − 1/s_min`.**

## 4. Computed

| `ρ` | level entropies `log₂C(s−1,ρs)` at `s = 128 / 256 / 512` | `s_min` | **GREM `1−ρ−1/s_min`** | REM/Elias | which binds |
|---|---|---|---|---|---|
| 1/2 | 123.17 / **250.67** / 501.16 | **256** | **0.496093750** | 0.496078605 | **Elias**, by `1.5×10⁻⁵` |
| 1/4 | 99.81 / **203.15** / 410.34 | **256** | **0.746093750** | 0.746798774 | **GREM**, by `7.1×10⁻⁴` |
| 1/8 | 66.15 / **135.23** / 273.88 | **256** | **0.871093750** | 0.872844767 | **GREM**, by `1.8×10⁻³` |
| 1/16 | 40.29 / 82.97 / **168.82** | **512** | **0.935546875** | 0.936156801 | **GREM**, by `6.1×10⁻⁴` |

Three readings.

1. **The banked number is explained.** `1 − 1/2 − 1/256 = 0.49609375` is exactly the corpus's banked
   `δ*` at `ρ = 1/2`. It was never a coincidence of the construction; it is **the tower level at
   which the level entropy first covers the budget.**
2. **`ρ = 1/2` is the birthday point, and now we can say why.** `127/H₂(1/2) = 127.0`, which would put
   the binding level at `s = 128` — and the Stirling defect (`log₂C(127,64) = 123.17`, short by
   `4.83` bits, the corpus's sliver) **costs exactly one doubling, at this rate and no other**
   (`127/H₂` is `156.5`, `233.6`, `376.5` at the other three, all already inside their level).
   That single doubling is what makes the GREM and Elias values agree to `1.5×10⁻⁵` at `ρ = 1/2` and
   diverge elsewhere. **The "five zero-slack coincidences" are one Stirling defect at one rate.**
3. **At the other three rates the construction is strictly deeper than the counting bound.** Since
   `δ*` is below *every* attack radius, the binding upper bound there is the GREM value, not Elias.
   **This partially walks back R59 §8's blanket "no `δ*` moves"** — no move at `ρ = 1/2`, but a
   strictly deeper attack at `1/4, 1/8, 1/16`. Whether the corpus already banks these is **not
   adjudicated**: `UMIN.NOGO.COSET.CLASS` and `DIGEST §10.1` use `u` with different conventions
   (`u = s/g` in one, `u = 2s/g` in the other) and I could not reconcile them from the ledger.

## 5. Two quenched/annealed pairs, which must not be conflated

R59 §3 said "no glass ⟺ quenched = annealed". That is right for one of the two pairs and wrong for
the other, and the corpus's `SECOND.MOMENT.ROUTE.IS.CIRCULAR` is about the other one.

| | disorder | annealed | quenched | what safety needs |
|---|---|---|---|---|
| **(Q1)** | the **received word** `f` | `E_f\|Λ(δ,f)\| = q^{n(ρ−1+H_q(δ))}` | `max_f \|Λ(δ,f)\|` | **max ≈ mean** — no hot spot. This is the prize's safety half, and it is an **extreme-value** question over `q^n` correlated sites. |
| **(Q2)** | the **arithmetic instance** `(n,p,k)` | `E[#sporadics]` | the actual count at a fixed instance | corpus R85: the ensemble is in **condensation** here (annealed overcounts), and a second moment proving concentration would *disprove* `harith`. **Fixed instance, no randomness — hence the circularity.** |

**(Q1) is the prize; (Q2) is the crystal question.** They point in opposite directions, which is why
"prove no glass" reads as contradictory across rounds. R59 §3's sentence should be scoped to (Q1).

## 6. What actually transfers: the barrier first moment

Of everything in §1, one technique both (a) upper-bounds a **maximum** and (b) survives the two
standing no-gos. It is the **barrier (truncated) first moment** — Bramson's device for the maximum of
a branching random walk, in Kistler's multiscale form.

**Why the first moment.** Only Markov bounds a maximum. Second-moment methods prove *existence*
(Paley–Zygmund) — the wrong direction, as corpus R85 §2 says.

**Why a barrier makes it non-trivial.** The plain first moment is loose exactly because a few
atypical configurations dominate. BRW's fix: count only configurations whose partial sums stay below
a line **at every scale**. That subtracts a prefactor — it is how `max = a·n − (3/2)log n` is proved
rather than `a·n`. **A prefactor is precisely what `DEEP.BIRTHDAY.PREFACTOR` says every tried tool
cannot see.**

**Why it survives corpus R85.** R85's five objections are all against *second-moment* routes: needing
concentration as input, ensemble-to-instance transfer, and Robinson–Wormald's requirement of a
*small* correction family with a known law. A barrier first moment is a deterministic union bound
over a restricted set — it needs no ensemble, no concentration, and **no small correction family.
Kistler's multiscale second moment was invented for exactly the case where the corrections ARE the
bulk**, which is R85 §3's stated reason the classical version fails here.

**Why it survives `MILE.NO.COUNTING`.** That theorem says the *plain* first moment cannot decide the
window, because it is blind to the structured family (`E[non-block PTE] = 2^{−74n}` while the crystal
exists). A barrier first moment **removes the structured family by construction and counts the
residue** — the exact complement of what the theorem forbids.

**And the barrier is already built.** `MILE.SEED.SANDWICH` (machine-checked): every agreement set
factors *uniquely* as `(union of t full blocks) ‖ S` with `S` block-free, and `syn(M) = syn(S)`. That
is the level-0 barrier. The multiscale version is the same factorisation run at every tower level —
which is the GREM hierarchy of §3, and the object R-S/R-E already built as the level-energy ledger.

## 7. Ranked

1. **The multiscale barrier first moment on the fold tower.** §6. The scale decomposition exists
   (`MILE.SEED.SANDWICH` × the tower), the target is a prefactor, and the two standing no-gos do not
   reach it. This is the one direction that is both untried and structurally matched.
2. **Adjudicate §4's three rates.** The GREM value is a strictly deeper attack than Elias at
   `ρ = 1/4, 1/8, 1/16`. Reconcile the `u`-conventions and settle whether `δ*`'s upper bound moves.
3. **Fractional moments.** `E[X^s]`, `s < 1` (Aizenman–Molchanov; directed polymers). 1 corpus hit,
   and it is the standard escape when the second moment diverges — which is exactly our diagnosis.
   Unlike the second moment it gives *upper* tail control.
4. **Do not enter**: the spin-glass toolkit (§2, no coupling disorder); second-moment routes (R85);
   the metric/SDP/tensegrity world (R59 §4); Chain D (R59 §6); small-subgraph conditioning (R85 §3).

## 8. Fences

§1's table is a classification of *known solutions*, compiled from general knowledge of these
literatures; **no source was fetched this round**, and the attributions (Derrida–Gardner 1986,
Bramson, Kistler, Ding–Sly–Sun, Aizenman–Molchanov, Janson–Knuth–Łuczak–Pittel, Polyanskiy–Poor–Verdú,
Aizenman–Wehr) are from memory and should be checked before citation. §2's four diagnostics are quoted
from corpus claims carried at `[THM]`; the corpus is not authoritative and the first-order/latent-heat
row in particular rests on a measured histogram. **§3 is an ANALOGY, not a theorem**: the GREM has
independent Gaussian energies on a tree, and ours are algebraic — the missing step is exactly the
pseudorandomness input that R74/R85 flag as unproved. What §3 earns is the *form* of the answer and a
computable rule, not a proof. §4's arithmetic is exact and reproduces the banked `ρ = 1/2` value; the
`ρ ≠ 1/2` rows are a **claim about the upper bound on `δ*` that is not adjudicated against the corpus**
(the `u`-convention clash is stated, not resolved) — treat them as a prediction to check, not a
result. §5 corrects the scope of R59 §3. §6 argues that two named no-gos do not apply; it does not
carry out the construction, and the barrier itself is unspecified beyond naming the decomposition it
would use. **The prize is not proved.**
