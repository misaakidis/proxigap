# The Fermi-gas audit: no Fermi sea (order kill), the prize sits at half filling + 1/log₂|F|,
# and an exact entropy ledger for C(127,64)

*My own adjudication of six topics, all downstream of last round's free-fermion identification.
Corpus coverage checked first. Script: `experiments/orch_fermi_ledger.py`.*

## 0. Coverage

`Fermi gas`, `Fermi surface`, `Fermi level`, `filling fraction`, `2DEG` — **zero files each**.
`annealed` 438, `quenched` 156, `free energy` 23, `Gibbs` 11, `von Neumann entropy` 7,
`subadditivity` 7, `density matrix` 6, `sign problem` 3.

So the thermodynamic half is heavily banked and the Fermi-gas half is genuinely absent. That
asymmetry is itself informative, and §1 explains it.

## 1. THE KILL: there is no Fermi sea, because `F_p` has no order

The whole working content of Fermi-gas theory is **fill the lowest energies first**. Fermi sea,
Fermi level, Fermi surface, Fermi momentum, everything downstream — each presupposes that
single-particle energies can be *ordered*.

Our single-particle energies are `ε_α = α ∈ μ_{n′} ⊂ F_p`, and **`F_p` has no order**.

> **There is no ground state, no Fermi sea, no Fermi surface, and no notion of "low-lying
> excitation" here.** Every configuration of the right particle number is on an equal footing;
> what distinguishes them is only which level set they land in.

That is why the corpus contains 438 files on annealed/quenched thermodynamics and zero on Fermi
gases: the **statistical** half of the analogy transfers and the **spectral** half does not. It is
the same root cause as the curvature kill — order and inner product are archimedean, and the field
is neither ordered nor normed.

## 2. THE EXACT FACT: the prize sits at half filling plus `1/log₂|F|`

From the comb reduction, the prize's extremal family uses `129` of the `256` coset labels. As a
filling fraction of the label gas:

> **`ν = 129/256 = 0.50390625 = 1/2 + 1/256` exactly**, and `ν = 1 − δ*` since
> `δ* = 520192/2^20 = 1/2 − 1/256`.

So the prize is **half filling, offset by exactly `1/log₂|F|`** — the same `1/256` the paper calls
the interesting phenomenon, now appearing as a filling fraction rather than a distance.

And half filling is where a free Fermi gas has **maximum entropy**:
`C(256,129)/C(256,128) = 0.9922`, so the label gas is within 0.8% of its combinatorial maximum.

> **That is why the margin is thin.** The extremal family is not a lucky construction sitting far
> below the ceiling; it is essentially as large as the label gas can be, and the prize's `2^128`
> allows only `4.83` bits more.

## 3. THE EXACT LEDGER: where `C(127,64)` comes from, thermodynamically

Take the uniform mixture over the extremal family and read off its one-particle occupancies. One
mode sits at 1, its partner at 0, and the 254 free modes at `64/127 ≈ 0.504`. Then:

| description | bits |
|---|---|
| mean-field over the 254 free modes, `254 × H(64/127)` | **253.99** |
| after **pairing** (both-or-neither halves the freedom) | **127** |
| after fixing the number of full pairs to 64 | **123.17** |

The last step costs `127 − 123.17 = 3.83` bits, against Stirling's `½log₂(π·127/2) = 3.82`.

> **`C(127,64)` is completely accounted for: mean-field, minus exactly one half for the pairing
> correlation, minus Stirling for fixing the particle number.** The pairing correlation is the
> entire content — nothing else in the structure contributes.

In the same currency, the pairing recovers `125.17` bits above the annealed count `2^{−2}`, and the
prize tolerates at most `130` — the `4.83`-bit margin again, now read as *how much structural
recovery the prize can absorb*.

## 4. Density matrix — and why entropy methods stop at the volume bound

The density-matrix picture is exact and gives §3. But as a **bound** it fails, for a reason now
familiar. Subadditivity of von Neumann entropy gives

  `log₂ Λ ≤ Σ_α H(n_α) ≤ n′`,

i.e. `Λ ≤ 2^{n′}` — the trivial volume count. Fixing the particle number improves it only to
`C(n′,m)`, still the volume count.

> **This is the same kill as Shearer's inequality two rounds ago, with the same cause:** entropy
> methods gain when a set factorises across coordinates, and the constraint here has full support
> at critical density, so nothing factorises. Two entropy tools, one obstruction.

## 5. Gaussian quantum Monte Carlo — unusable twice over

**First**, it is a numerical method, and the regime is unreachable by construction: the falsifier
search established that no exhaustively searchable cell separates the structured family from the
generic fluctuation, at any feasible size.

**Second**, and more interestingly, its characteristic failure is *ours*. The fermionic sign problem
is the failure of a representation to be positive, so that cancellation destroys the estimator's
variance. Our count has the character-sum form

  `Λ(σ) = (1/p) Σ_t e_p(−tσ) · [z^m] ∏_α (1 + z·e_p(tα))`,

whose terms carry phases, and whose cancellation is exactly what the circle-method row already
prices as the hard part. **The cancellation that defeats the estimate is the cancellation that
would defeat the sampler.** Same obstruction, different vocabulary.

## 6. Gibbs free energy, harmonics, 2DEG — all re-entries to banked rows

**Gibbs free energy** is the annealed count (438 files). At `ρ = 1` the free energy vanishes —
entropy exactly balances the constraint — which is the knife edge stated thermodynamically. And the
prize is precisely the **quenched-versus-annealed gap**, banked as the self-averaging split (R186).

**Harmonics and octaves** are the program's own language: the fold *is* the octave `μ_n → μ_{n/2}`,
and last round's parity split *is* a comb filter with half-period delay — odd harmonics cancelled,
even harmonics reinforced. Exact, and a restatement.

**2DEG**: its transferable content is Landau-level degeneracy, which comes from magnetic
translations, which is the finite Heisenberg group — banked as finite Stone–von Neumann (#53) and
`Uncertainty.lean`. What 2DEG genuinely adds is the *filling-fraction* language of §2, and that
turned out to be worth having.

## 7. Standing

**BIT-GAIN 0.0000.** No bound; `δ*` unmoved.

Owned: one **new kill with a reason** (no order on `F_p` ⟹ no Fermi sea, Fermi level or Fermi
surface — which explains the corpus's 438-to-0 asymmetry); two **exact facts** (the prize sits at
filling `1/2 + 1/log₂|F|`, essentially at maximum entropy, which is *why* the margin is thin; and a
complete entropy ledger for `C(127,64)` as mean-field − pairing − Stirling, matching to 0.01 bits);
and four re-entries to banked rows, each named rather than re-explored.

**Not claimed:** none of this bounds `Λ_max`. §3 explains the size of the known family; it does not
forbid a larger one, and the open question is unchanged — whether ≈5 independent non-antipodal
mod-`p` zero-sums exist among 256th roots of unity.
