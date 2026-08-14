# CRYPTOANALYSIS AND QUANTUM ALGORITHMS — mixed cell, not a new break
**2026-08-13.** Follow-up to “does the analysis open new attacks?” plus quantum
algorithms aimed at the mixed / one-chord / Hankel-rank-2 cell. Adjudication, not
a playbook. IOP core vs shell is already `pq_security_lens.md`; Shor/HSP on `E_w`
is already `quantum_Ew_attack_probe.md`; DQI is already `dqi_Ew_residual_close.md`.
This note only asks whether **this week’s structure** (partial `μ_4`, Padé `Q_d+f`,
truncated Hankel rank `≤2`) changes those verdicts.

Verdict: **it does not.** No new STARK witness, no new SIS break, no quantum
algorithm that turns the mixed cell into a soundness failure at prize parameters.

---

## 0. Two games that must not be mixed

| game | adversary | what “win” means | quantum discount? |
|---|---|---|---|
| **IOP core** | unbounded prover | produce more MCA witnesses than `ε*` at `δ*` | **none by type** — already all-powerful; `ε_mca` is a count |
| **compilation shell** | computationally bounded, QROM | Merkle collisions, FS grinding, digest preimages | Grover / BHT / `q²` FS loss — already priced |

The mixed cell is a description of extra Boolean points of `ker Φ_h`. That is
core counting. A quantum algorithm that *finds* such a point, if one exists, is a
search for a combinatorial witness the IOP analysis already charges at full
price. Finding it faster does not change `Λ_max` or `ε_mca`. Forging a
non-interactive STARK is a shell game and is independent of Hankel rank.

---

## 1. Classical cryptanalysis of the new cell

**Structured SIS.** Residual `{0,1}`-vectors in a Vandermonde kernel, off the
crystal sublattice. This week: if a second family exists, it is mixed
(`A=B⊔C`, `B` an edge of a square). That is a *stratum*, not a reduction from
random SIS and not a lattice-reduction improvement. Cyclotomic extras
(Stickelberger, units, NTRU shape) remain identified with the crystal, not with
mixed. Coppersmith stays in the wrong valuation.

**Search, not a construction.** One-chord: for each `d∈μ_n`, form `Q_d` (order-2
recurrence) and ask whether some `f` of degree `e=|C|−h` makes `Q_d+f` divide
`x^n−1` with the unpaired constraints. Excess `O(1)` is D3, already `poly(n)`
and inside the budget. Strip excess is large; the search is exponential in `e`
(or in `|D|` for many-chord). This is Berlekamp–Massey with a 0-1 constraint, not
a new FRI folding trick. Census: the stratum empties as `p` grows. No family
better than `L(δ)` was produced.

**Wrong fibre.** Quantum or classical collision-finding for `Φ_h` (birthday,
BHT) yields some `v` with two preimages. Pigeonhole never forced `v=0`
(`IDENTITIES_not_pigeonhole`). The prize fibre is distinguished by `𝔾_m`-scaling.

---

## 2. Quantum algorithms, mapped onto the cell

### 2.1 Grover / amplitude amplification  **[no prize-scale bite]**

Search among `C(n,j)` subsets, or among chords `d` then among perturbations `f`.
Square-root of `2^{n H_2(δ)}` at `n=2^{20}`, `δ≈1/2` is still `2^{Θ(2^{19})}`.
Grover on `n` chords is `√n`, after which `f` is the bottleneck (`p^{e/2}` if
one Grover-searches coefficients in `𝔽_p`). Irrelevant at `|𝔽|<2^{256}` and
strip excess.

### 2.2 Shor / cyclic HSP  **[killed, same reason as `E_w`]**

`Φ_h` is a public linear map. Fourier sampling its kernel returns the known
Vandermonde row-space. Dilation is equivariance, not a hidden period:
`Φ_h(λA)=diag(λ,…,λ^h)Φ_h(A)`. Crystal periodicity (`μ_M`-cosets) is public —
that is Theorem A, not a secret. Shor needs a hidden period; the domain order
`n=2^b` is printed on the box (`can_we_do_shor.md`).

**Mixed is not an HSP instance.** Partial invariance under `α↦iα` means `1_A`
is periodic under `+n/4` on a *subset* of coordinates and not on the rest.
Standard period-finding assumes `f(x+s)=f(x)` everywhere. Noisy / almost-period
HSP exists in the literature and is not known to recover a large unpaired `C`
from a public Vandermonde kernel. Do not advertise mixed as “hidden `μ_4`.”

### 2.3 Dihedral HSP / Kuperberg  **[wrong object]**

The mirror `α↦α^{-1}` is the dihedral generator already analysed classically
(`ORCH_the_mirror_costs_an_octave`): one Chebyshev step, image not a group,
construction costs an octave and cannot beat the rotation family. Kuperberg’s
subexponential algorithm solves *hidden reflection* problems (and, via Regev,
feeds unique-SVP). There is no hidden reflection in `Φ_h`. Using Kuperberg
against the cyclotomic *lattice* of `ℤ[ζ_n]` is the standard PQ-lattice
question, not a Boolean-kernel search, and does not produce MCA witnesses.

### 2.4 DQI / reversible RS decoding  **[still no transfer; shape rhyme only]**

Decoded Quantum Interferometry uses a reversible BM/KV decoder inside an
interference experiment whose promise is a prepared inhomogeneous coset /
optimisation instance — not a fixed public fibre (`dqi_Ew_residual_close.md`).

One-chord *looks* inhomogeneous: `Φ_h(C)=v(d)` with `v` a 2-term exponential.
That is closer to DQI’s *input shape* than `Φ_h=0` is. It still does not
transfer: `|C|≥h+1` is past unique decoding (designed distance `h+1`), so
reversible BM does not recover `C`; DQI does not become a list decoder past
Johnson by changing the target from `0` to `v(d)`. The rank-2 Hankel promise
is Prony’s 2-atom story on a *truncated* window, which is the opposite of the
sparse unique-decoding promise DQI consumes.

### 2.5 Quantum Prony / sparse FFT  **[sample-starved]**

Prony recovers `s` atoms from `∼2s` consecutive moments. The strip has `h`
moments and `|C|≥h+1` atoms. Quantum does not supply the missing samples.
A truncated Hankel of rank `≤2` with more atoms than the window is exactly
the underdetermined case; superposition over columns does not unique-continue
it.

### 2.6 Exponential-sum estimation (Gauss sums in BQP)  **[bound side, not attack]**

`G(t)=∑_{α∈μ_n} e_p(t_1 α+⋯+t_h α^h)` is a Weyl sum over a subgroup. Gauss-sum
estimation is in BQP; large `|G(t)|` marks non-cancelling directions. Those
directions were measured classically to be the *crystal* modes (`BRAINSTORM` §6).
A quantum algorithm that finds large `|G|` rediscovers Theorem A’s Fourier
shadow. Equidistribution off those modes is BGK / the bound side, not a
witness factory.

### 2.7 Quantum `k`-sum / sieving  **[unstructured speedup, wrong structure]**

Wagner trees plus Grover improve unstructured `k`-list exponents. The moment
curve is maximally structured; the known shorts are cosets, found in linear
algebra, not by `k`-tree. A second family, if it exists, is mixed — still
algebraic, not a random `k`-sum instance. Polynomial sieving speedups for SVP
do not move `ε_mca`.

### 2.8 Element distinctness / collision  **[wrong fibre]**

Ambainis `n^{2/3}` (or BHT `n^{1/3}` with qRAM) finds collisions of `Φ_h`.
Again, some fibre, not the origin. The `𝔾_m`-action mixes nonzero fibres and
fixes `0`.

---

## 3. What would actually be a quantum *break*

A quantum algorithm would matter for the **prize** only if it produced, at
`n=2^{20}`, `p<2^{256}`, a family of residual locators whose count exceeds
`2^{b−128}` at some `δ` above the crystal staircase — i.e. a new construction,
or a proof that annealed `C(n,j)/p^h` is realised in the mixed stratum. None
of the algorithms above does that. Grover-searching a stratum whose existence
at those parameters is open is not a construction.

A quantum algorithm would matter for **deployed STARKs** only if it hit the
shell (hash, FS, grinding) harder than already priced, or collapsed a
collapsing commitment. Mixed locators do not hash. QROM quadratic loss is
independent of Hankel rank.

---

## 4. Honest residue

- No general theorem that *no* quantum algorithm can ever find a mixed locator
  faster than classical search in the small-`p` regime where they exist
  (`n=16`, `p=17`). That regime is not the prize, and finding them there does
  not change a counting bound.
- DQI-like interferometry on *other* RS-structured optimisation promises
  remains a live literature, already fenced as non-transfer to a fixed fibre.
- Quantum soundness of the *interactive* proximity test (query access, no FS)
  is still the IOP core: unbounded quantum prover = unbounded prover.

Do not cite this week’s chain as a cryptanalytic result. Cite it as a finer
description of the Boolean kernel, with the same two-sided prize and the same
PQ split: core immune by type, shell already discounted.
