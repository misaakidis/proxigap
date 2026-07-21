# The physical realities of the residue

*2026-07-21. What the physics lenses actually assert about our object, separating exact
structural correspondences from analogies. The two items with consequences are §2 (the fold
is a renormalisation-group decimation, and the density is a relevant coupling — this may
damage the descent route) and §3 (a measured tension between Poisson statistics and a
growing gas). Companion to `THE_ROOT.md` §4.2 and `PROGRAM_sidon_primes.md`.*

---

## 1. What is exact, not analogy

Four correspondences are structural identities rather than resemblances, in the sense that
the two sides compute the same quantity or the map is a genuine morphism of the objects.

**Two fluids.** `Λ_max = Λ₀ + gas` is a *proved* decomposition, not a modelling choice. `Λ₀`
is the characteristic-zero content — the `μ_{d₀}`-coset exchanges, classified completely and
Lean-verified — and is `O(1)` at constant gap. The gas is the purely characteristic-`p`
remainder. Condensate plus thermal excitation is the correct picture because the condensate
is literally the part that survives specialisation from characteristic zero, and the gas is
literally the part with no characteristic-zero antecedent.

**Ground-state degeneracy.** In the coding formulation (R5), fibres are cosets of the split
`p`-ary BCH code and the syndrome `z` is an external field. `Λ_max` is then the maximum over
field values of the number of minimum-weight configurations: a **ground-state degeneracy at
worst-case field**. This is why the problem resists thermodynamic-average methods — a
degeneracy at the extreme value of a parameter is not a free-energy computation.

**Diagonal approximation.** The Wick/connected split is the diagonal approximation of the
spectral form factor and its corrections, as recorded in `THE_ROOT.md` §4.2. The map is
exact in structure: Wick terms ↔ self-paired orbits, connected cumulant `κ₆` ↔ off-diagonal.

**Quenched versus annealed.** The challenge asks for a bound holding for *every* `p ≡ 1
(mod n)`. Almost every tool we have computes an average over `p`. That is precisely the
quenched/annealed distinction, and the `avg_over_p_gcd` obstruction — norm relaxation losing
exactly `φ(n)` — is the standard failure of an annealed bound to control a quenched
quantity. The corpus's "self-averaging" investigations were, in these terms, asking whether
the disorder average is representative. The instruction to drop self-averaging is the
decision to attack the quenched problem directly, which is correct, and is also the hard
direction in the physics.

## 2. The fold is an RG decimation — and the density is a relevant coupling

The fold `a ↦ a²` halves the tower: `μ_{2^v} ↠ μ_{2^{v-1}}`. This is a **block-spin
decimation**, not merely like one — it is the standard two-to-one coarse-graining of a
`2`-power hierarchy. So the descent proposed as link L5 in `PROGRAM_sidon_primes.md` is an RG
flow, and the contraction constant `C` is an RG eigenvalue. That framing immediately tells
us to ask how each coupling transforms.

```
    gap      γ = w/n :   w → w/2 , n → n/2   ⟹   γ → γ        MARGINAL
    density  μ = m/n :   m → m   , n → n/2   ⟹   μ → 2μ       RELEVANT, eigenvalue 2
```

`m` is preserved because folding an `m`-set gives a *multiset* of size `m` (elements `a` and
`−a` merge with multiplicity two, but the multiset size is unchanged). **[DERIV]**

Two consequences, one encouraging and one not.

**Encouraging: `γ` is marginal, which explains the logarithms.** Marginal couplings are the
delicate case in RG and they generate logarithmic rather than power corrections. Our two
sharpest measured facts are both logarithmic where a power was expected: the KKH strip sits
at `γ = Θ(1/log n)`, and the pointwise maximum is `√(n log n)` — the "power deficit" that
turned out to be a logarithm in disguise, and cost us a retraction. Under this reading those
are not coincidences but the signature of a marginal coupling, and the window boundary at
`1/log n` is where the marginal flow accumulates over `log n` rungs. **[DERIV, explanatory]**

**Discouraging: the descent runs out of room exactly where the gas is largest.** Since `μ`
doubles each rung, the descent can be iterated only about `log₂(1/μ) = log₂(n/m)` times
before the density saturates. But `N_sp` is **[MEASURED]** to peak near `m ≈ n/2`, i.e.
`μ ≈ 1/2` — where the descent affords *at most one rung*. So the fold descent is weakest in
precisely the regime that dominates the residue. This is a serious structural objection to
L5 and it was not visible without the RG framing. It has been sent to the agent working that
route; if it stands, L5 closes off and the corpus's last untried mechanism is spent.

**A possible reason `m ≈ n/2` is the hard point.** The corpus records a complement duality
`m ↔ n − m` (Theorem 4, not yet Lean-formalised). If that duality is an involution on the
quantity being maximised, then `m = n/2` is its fixed point, and the maximum sitting at the
self-dual point is the familiar situation of a critical point pinned by Kramers–Wannier
duality. That would explain the measured peak structurally rather than numerically. **[DERIV,
contingent on the duality being verified as an involution — this has not been checked and
should be.]**

## 3. A tension worth resolving: Poisson statistics versus a growing gas

We measured **Poisson** level statistics — short-range correlated, not GUE, not
log-correlated — which places the landscape on the integrable side of Berry–Tabor. But for
an integrable system the spectral form factor is `K(τ) ≡ 1`: the diagonal approximation is
*exact*, there are no off-diagonal corrections, and the Sieber–Richter machinery is empty.

Translated back: Poisson statistics predict **no gas**. We observe a gas, growing with `m`.

These cannot both be describing the same object. Either (a) the level-statistics measurement
and the gas measurement are of different sectors — which is exactly the error that produced
two retractions in this corpus already, the `max|W|` mixed-versus-pure confusion being the
worst — or (b) the statistics are Poisson only in the range measured and cross over, or (c)
the correspondence in `THE_ROOT.md` §4.2 is looser than claimed and the analogy should be
demoted. Resolving this is cheap and diagnostic: it tells us whether the quantum-chaos lens
has any predictive content here or is decoration. Until resolved, **the Sieber–Richter
suggestion in `THE_ROOT.md` §4.2 should not be treated as motivated**, since the same
measurement that motivates looking for correlated pairs also predicts there are none.

## 4. Coding theory, in these terms

The residue as a coset weight-distribution problem (`THE_ROOT.md` §4.1) is the statement that
we need the *degeneracy of a single sector at worst-case external field*, whereas the
classical enumerator technology (MacWilliams, Assmus–Mattson) computes the full partition
function of the code. A partition function cannot resolve a worst-case sector maximum. This
is the same complaint as §1's ground-state-degeneracy remark and the same as the
quenched/annealed remark in a different costume — all three say: **our methods average, the
question is extremal**. That recurrence across three independent framings is itself evidence
that it is the real obstruction and not a presentational accident.

The MacWilliams blindness result sharpens it: the MDS enumerator depends only on `(n,k,q)`
and therefore cannot see the evaluation set, yet the answer demonstrably depends on the
evaluation set. Any method whose output is a function of the partition function alone is
therefore *provably* insufficient — this is an impossibility, not a shortfall.

## 5. Number theory, in these terms

The quenched disorder is the prime. The residue (R6) — one fixed degree-one prime dividing
all `w` syndromes of a structured cyclotomic integer — is a statement about a single disorder
realisation. `THE_ROOT.md` §1 explains why we cannot average it away: `p` splits completely,
Frobenius is trivial, and the Galois symmetry that would let us symmetrise is exactly what
the smooth-domain hypothesis destroys. So the disorder is not merely quenched, it is
*unsymmetrisable*, which is stronger and worse.

This is the precise sense in which a prime-distribution input is needed: it would supply,
externally, the control over the disorder realisation that the arithmetic refuses to supply
internally.

## 6. Demoted to analogy

Recorded so they are not mistaken for results. **Anderson localisation** (delocalised maximum
as the extended phase, KKH strip as the transition): suggestive, no transport quantity is
defined, nothing follows. **Berry–Tabor / integrability**: see §3, currently in tension with
the gas measurement. **Fyodorov–Hiary–Keating extremes**: requires log-correlation, which we
measured absent, so the machinery does not transfer — this one is *refuted*, not merely
unproven. **Ergodic rigidity** (`×2×3`): the tower has a `×2` action but sporadics are the
non-invariant solutions, so rigidity has no purchase.

---

## 7. Maxwell-demon / information-engine framing (2026-07-21) — faithful but not additive

*Assessed from arXiv 2507.13412 (Xiao–Zeng–Wang, "Information-Assisted Carnot Engine Surpasses
Standard Thermodynamic Bounds"), a thermodynamics paper with no coding-theory content.*

**The structural analogy is real.** A Carnot engine cannot beat `η_C` *without measurement*; adding
measurement + feedback lets it operate where the standard cycle is prohibited, with the excess
accounted by mutual information (Landauer). Our situation has the same shape: **Johnson cannot be
beaten using only distance** (our proved GV = Johnson identity), and beating it requires an extra
resource — the arithmetic of the evaluation set.

**And our own determinism bound is literally a demon argument.** Measure blocks `0..B−2`, deduce
block `B−1` from the constraint. That is measurement-plus-feedback, and it buys exactly `d₀ = 2γn`
bits (`injectivity_inequality.md`). Its `1/γ` inefficiency — spending the whole `≈2n`-bit
constraint budget to deduce `2γn` bits — is the "Landauer cost" of a measurement that is expensive
relative to what it infers, and `nonlocalisation_theorem.md` proves that cost is **forced**.

**Why it adds nothing.** Pushed further, the accounting becomes self-referential: the mutual
information between the syndrome and `M` *is* the equivocation, which *is* `log Λ_max` — the
quantity being bounded. The demon framing therefore restates the problem rather than constraining
it.

**Verdict by our own rule** (`ENTROPY_ROUND2_CORRECTIONS.md` §5): this is **shared vocabulary**
("information beats a bound"), not an exact correspondence like Matsubara–Matsuda's
partition-function equality or `k` as inverse temperature. Treat as suggestive framing only; do
not build on it. Recorded so the analogy is not re-derived and mistaken for leverage.
