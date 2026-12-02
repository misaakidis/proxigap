# Symmetry and the prime: the safety half in one principle (2026-12-02)

Handoff note. It is parametric throughout, and the prize values are given only as a check. It collects one session's work:
round note §§312–313, `notes/NYQUIST_LEMMA_20261202.md`, `notes/CONDITIONAL_SAFETY_20261202.md`, and the scratch runs in
`notes/o026_scripts/symmetry_prime_20261202/` (§8). Tags as in `AGENTS.md`. **The prize is not proved.**

## 0. Parameters

| symbol | meaning | prize value |
|---|---|---|
| `n = 2^ν` | evaluation domain `μ_n ⊂ F^×` | `2^{20}` |
| `ρ`, `k = ρn` | rate, dimension | `½`, `2^{19}` |
| `W = n − k` | syndrome window length | `2^{19}` |
| `q = |F|`, `b = log₂ q` | field size; requires `n | q − 1` | `r`, `254.86` |
| `λ`, `ε* = 2^{−λ}` | security target | `128` |
| `A = log₂(ε* q) = b − λ` | budget in bits; `B = 2^A` | `126.86` |
| `a` | rung (agreement minus `k`); `t = W − a` errors | `a* = 8193` |
| `M` | comb spacing (a power of two dividing `n`) | `8192` binding |
| `n' = n/M` | coarse points at the binding spacing | `128` |
| `f = ⌊2(W − 2)/(a − 1)⌋` | free count: incidences a line can be forced through | `≈ 128` |
| `c(ρ)` | entropy per coarse point of critical families | `c(½) = log₂3/2` |

## 1. The principle

> **Every coincidence is either forced by a symmetry or paid for by the prime.**

A bad challenge is an incidence: the pencil `s_u + γ s_v` meets a secant plane `Π_E` of the moment curve at the points of
`μ_n`. Generically an incidence costs `a − 1` independent conditions, each worth `b` bits. It is cheaper only if a
symmetry makes conditions repeat, or if the prime satisfies them by accident.

## 2. The symmetries and what each explains

**(S1) Subgroups `μ_M ⊂ μ_n`, analysed by Poisson summation.** A comb locator `R(X)·Q(X^M)` has coefficients only at
multiples of `M`, so the `a` window rows split into residue classes mod `M` (heard rows, round note §312).

*Nyquist lemma* `[P]` (NYQUIST_LEMMA note; FOLD_KERNEL_HORIZON §96(l), (o)):
- `a ≤ 2M − 1`: there is a full binomial family at spacing `M`;
- `a = 2M`: the spacing is critical, and only a one-parameter class survives (captures and a product coset);
- `a ≥ 2M + 1`: nothing survives at spacing `M`.

This explains the census and its staircase in `a`.

**(S2) The tower `x ↦ x²`, a quotient by `±1`.** A bad set descends with its challenge unchanged (§215(a)). So the
challenges of a line are a union over fold levels. They are inherited from comb structure, or born in the pair-free
layer, where `±1` acts freely (§313(d)).

**(S3) The symmetric group on supports: the Johnson scheme, Delsarte positivity.** Two completions of a base force a
near-CA set (§313(a)). Those sets form a code of distance `≥ 3` in `J(n', m + 1)`, and Delsarte's linear-programming
bound caps them (§313(b)).

**(S4) Galois `x ↦ x^u` together with rotations: the holomorph `ℤ/n ⋊ (ℤ/n)^×`.**
- At `m = 2` on `μ_16`, every characteristic-`0` coincidence is affine-symmetric `[T]`.
- At `m = 3` only 6 of 85 are symmetric. 23 more are cones over symmetric `m = 2` families, and 47 are genuine 4-term
  relations `[T]`.
- **All are 2-integral** `[T]`: their relations have coefficients in `ℤ[ζ][½]`, with denominators 1 or 2 in 78 of 78
  reconstructed. They are ramified only at 2.

## 3. The formula `[D]`, checked at rate ½

At critical spacing `M` each coarse antipodal pair has three states, so the family has about `2^{c·n/M}` members with
`c(½) = log₂3/2`. It exceeds the budget iff `M < c·n/A`. Hence

> `M_c = 2^{⌊log₂(c·n/A)⌋}`,  **`a* = 2·M_c + 1`**,  `δ* = 1 − ρ − a*/n`.

Prize check: `c·n/A = 0.7925·2^{20}/126.86 = 6551`, so `M_c = 4096` and `a* = 8193`. This is the repo's
`a* = 2^{s*} + 1` (PRIZE_GRAPH §1), with each part named:
- `3` from the antipodal symmetry;
- `2M` from Nyquist;
- `+1` from leaving critical sampling;
- `A` from the prime.

For other rates `c(ρ)` comes from the alphabet law (APOLAR_FORM §3¾, `c*(ρ)`). That has not been checked here.

## 4. The prime: its two roles

1. **It sets `A`**, and so which symmetric families are too many. This is explicit.
2. **It must not break the symmetry.** Reduction mod `𝔭` selects one prime from a Galois orbit. That is the only source
   of unexplained coincidences.
   - Safety side: no extra coincidences (births). This is (H1).
   - Attack side: no lost coincidences (distinctness). This is (★′), certified at BLS12-381.

Heuristic size of symmetry-breaking: `log₂ E[accidents per line] = log₂ C(n, t) − (a − 1)·b`.

| prize rung `a` | `log₂ E` | regime |
|---|---|---|
| `4097` | `+4625` | counting: the prime alone exceeds the budget, for `a ≲ log₂C(n,t)/b ≈ 4114` |
| `8192` | `−1 039 153` | structure: the critical comb family is the attack |
| `8193` | `−1 039 408` | safe if (H1)–(H3) hold |

The prime's special form (`r = Φ₁₂(x)`, `i ≡ x³`, `r = (x² − 1)² + x²`) lives in `ℚ(ζ₁₂)`. It meets the 2-power tower
only in `ℚ(i)`. The ideal lattices measured at conductors 128 and 256 follow the random model (SPECTRAL_TOWER §5.9999).

## 5. Proved lemmas

| lemma | statement | where |
|---|---|---|
| Poisson splitting | comb locators split the window by residue class | CONDITIONAL_SAFETY §3, L1 |
| Nyquist | full / critical / none at `a ≤ 2M − 1` / `= 2M` / `≥ 2M + 1` | L2; §96(l) |
| Conservation | a bad set descends with its challenge; challenges form a union over folds | L3; §215(a) |
| Doubles | two completions force `Π ⊂ span\{ev_U\}`, `|U| = m + 1` | L4; §313(a) |
| Positivity | near-CA sets form a `J(n', m+1)` code of distance `≥ 3`; exact Delsarte bound | L5; §313(b) |
| Heard rows | the normal rank of a comb family's pencil is the number of window rows its word reaches | §312 |

Exact Delsarte values, bound `= C(n', m − 1)/D` with `k = m + 1`:

| `J(n', k)` | `J(16,7)` | `J(32,15)` | `J(64,31)` | `J(128,61)` |
|---|---|---|---|---|
| `D` | 28.0 | 167.6 | 844.6 | 3188.8 |

## 6. The three hypotheses (parametric)

Let `C_1` be the census unit (`C(n' − 1, n'/2 − 2)`; `2^{123.126}` at the prize) and `B = 2^A`. Let `T_1` be the twisted
census at one completion per base, given by the dynamic program of framework §397 (`7.18·C_1` at the prize). The clique
layer is `C(n', n'/2 − 1)` (`2.032·C_1`). Safety holds if

> `clique + c̄·T_1 + births ≤ B`.

- **(H1) Births, arithmetic.** At most `β` challenges per line come only from spread supports, meaning supports with no
  full `μ_M`-coset at any level. At the prize `β = 2^{118}` is needed.
- **(H2) Chord closure, structural.** `c̄ ≤ (B − clique − β)/T_1`, which is `1.562` at the prize. Positivity gives
  `1.574`. (H2) must also cover the census layers above layer one.
- **(H3) Average twisted weight, structural.** Pierced pair parts carry the product-coset average twisted weight
  (§397). Natural tool: Young's inequality on `ℤ/n'`, whose equality cases are cosets.

## 7. Evidence and falsified routes

**Supported `[T]`:**
- Non-degenerate pencils have at most `m + 2` near-CA sets (`n' = 16`, `m ≤ 8`, exhaustive and adversarial).
- On law lines every challenge is inherited, and births equal the forced incidences (`N ≤ 32`).
- Accidental births appear at `p = 97` and vanish by `p ≥ 193`.
- On random forced lines at `μ_16`, `a = 3`, far accidents per line follow `0.467·n_free/p² + 6.4·10^{−4}`. The constant
  is characteristic-`0` structure, not accidents. Prime scan: 35 primes `p ≤ 28 081`.

**Falsified or limited (do not repeat):**
- "Every characteristic-`0` coincidence is symmetric": false at `m = 3`.
- "Coincidences cancel shell by shell with matched 2-adic depth profiles": 0 of 78, at every centre.
- "Delsarte closes the chord lemma": it is 0.9 % short. A pair bound cannot see the triangle structure.
- "Prime averaging closes the field half": it gains only about `b/n'` bits, and only after descent.
- "Heights or the product formula certify the horizon": limited to `(d/4)·log₂(d/2) < b`, i.e. conductor `≤ 128` at
  `b = 255`.
- "Turán/Nazarov proves the characteristic-`0` statement": they control smallness, not exact zeros.
- "The prize prime's special form gives a shortcut": it lives in `ℚ(ζ₁₂)` and is orthogonal to the 2-power tower.
- The chord "`p^{−1}` accidents" of an early scan were an artefact: prescribed incidences that degenerated, same
  challenge, no new parameter.

**Pending:**
- Room test. Does room above the domain (`v₂(p − 1) − ν`) change accident rates? Prediction: no, because accidents are
  decided in `ℚ(ζ_n)`. Ratios at rooms 0–2 match the model (`1.03, 0.98, 1.11`). Rooms 3–4 read `1.7, 1.55` from three
  primes, not significant. A dedicated run at `p ∈ \{257, 641, 3329, 7681, 65521, 65537\}` (`65537` has room 12 above
  `μ_16`, as `μ_{2^{20}} ⊂ μ_{2^{32}}`) was started. Rerun with `scan/scan.py P 20000 0 0` and compare with the fit.
- The `a = 4` scan (`scan/queue2.sh`) was queued but not run. It separates chord cost `a − 2` from far cost `a − 1`.

## 8. Next actions, in order

1. **(H3)**: a Young/Hölder bound on the twisted weight, with coset equality. Structural and short.
2. **(H2)**: a three-point (Schrijver-type) positivity bound on `J(n', m + 1)`, or an algebraic proof that a non-degenerate
   pencil has `m + O(1)` near-CA sets (codimension-2 rigidity, 2-integrality).
3. **(H1)**: the only arithmetic. Reduce it to the smallest certifiable lattice instance; conductor 256 at the prize costs
   `2^{84}`–`2^{100}` nodes. Or state it as the hypothesis of a conditional theorem, as CONDITIONAL_SAFETY does.

Scripts and data, in `notes/o026_scripts/symmetry_prime_20261202/`:
- `scan/`: prime scan (`scan.py`, `results.jsonl`, `analyze.py`), the fold profile and conserved-charge runs
  (`fold_profile.py`, `charge.py`), and the chord-artefact check.
- `dc/`: near-CA tests (`dc2.py`, `dc3.py`), the `m = 2` census (`m2v.py`, `m2aff.py`), the `m = 3` relations
  (`m3dump.py`, `rel.py`, `relexact.py`, `classify.py`, `depth.py`), and exact Delsarte (`lpexact.py`).
- `birth/`: law lines and the birth attack.
- `core/`: heard rows, codimension-1 forcing, heights thresholds, the interval no-descent check.

Scripts execute siblings by relative name and import from `experiments/` or `notes/o026_scripts/foldkernel_20261123/adv/`
by absolute path; run them from their own directory.

The prize is not proved.

## 9. The transition is a change in what the syndrome can distinguish

Let `H = μ_M`. On functions on the domain, write `T_h f(x) = f(hx)`. The projector
`P_j = (1/M) Σ_{h∈H} h^(−j) T_h` keeps the modes in residue `j mod M`. Orthogonality of characters proves
this in every split field of characteristic prime to `M`. Filtering through the residual locator and multiplying
by `Q(X^M)) leaves the sectors separate. The window tests each sector about `a/M` times. One test leaves one
equation for the challenge. With two tests, eliminating the challenge requires a determinant to vanish. That
determinant can vanish for reasons such as another symmetry or a conserved product. The next row can break the
alignment of a specific family. This is the same decomposition as a symmetry-sector measurement in quantum
mechanics. Over the complex numbers the projectors give orthogonal subspaces, and the finite-field proof uses
the corresponding algebraic identities. `[P]` projector and row identities, `[D]` physical interpretation.

At `8192`, a specific critical family at scale `4096` survives and the prime preserves `3^82` distinct
challenges, about `2^{129.967}`, above the budget `2^{126.86}`. At `8193`, exact periodic structure at that
scale loses its critical mechanism and the structured census shifts to scale `8192`. The full rank-one
cutoff concerns the shared-row family. A statement about every pencil must also account for residual defects,
other structured incidences and births. Read §3's entropy comparison as a prediction of where to look
for the transition. It ignores finite-size factors and distinctness, and its strict inequality
`M < c n/A` excludes the equality case. Use the exact budget comparison for each family if the heuristic
threshold lies on a dyadic scale. [Certified lower bound](CLOSING_PROOF_ASSEMBLY_20261018.md)
and [precise scope of the row cutoff](FOLD_KERNEL_HORIZON_20261123.md).

The prime plays two arithmetic roles after the sector decomposition. It can merge different challenge
values by making their cross-difference zero. It can let a prescribed collection of supports admit a
transversal by making its incidence minors zero. Clearing denominators gives cyclotomic integers in both
cases. The lower bound needs one family whose challenge differences survive. The upper bound needs a
uniform restriction on rich pencils, so the cost of independent conditions for a random pencil is only a
heuristic there. Characteristic-zero dependencies include the genuine relations of §2 and the geometry
of chosen support spans.

**Correction to §6 (H3) `[X]`.** Averaging over a product class controls an unselected population. A pencil
can select only maximum-weight parts even when the record is fixed and all its piercings have rank two.
At the prize the selected mean can be `1122` versus `307.799` for the population. The proof uses two disjoint
unions of reflection pairs. Any split locator in their linear span inherits the reflection, and the field
is large enough to avoid unintended incidences. This is a thin family and supplies no new attack at `8193`.
The weighted form of the safety question counts ordered pairs of empty reflection orbits along with the
selected supports. Counting the empty pairs first yields a rigorous `11.748690·C_1` bound for one fixed
reflection and pencils without small captures. The next structural question is how often the same pencil
can pierce a support *and* realize its record, with both conditions kept in the weighted count.
See §314 for the [proof and exact horizon check](PRIZE_PROOF_O026_20260902.md).

**The missing record gives a second root `[P]`.** After removing one label from a support, the pencil
leaves exactly one quadratic in its kernel if it has no small evaluation capture. If the support has
an odd record, its missing label and its record must be the roots of that quadratic. They lie in
disjoint cosets, which gives at most one completion even across all odd records. Counting compatible
reflection pairs gives `7.623559·C_1` for a fixed record. Allowing the record to vary gives
`12.258205·C_1` by a union bound on empty-pair counts. The latter still exceeds the allowance. See
§315 for the [proof and exact counts](PRIZE_PROOF_O026_20260902.md).

The holographic connection is reconstruction from restricted data. Holographic quantum codes let different
boundary regions reconstruct the same logical information. Here a support supplies a possible reconstruction
of a window of moments, and distinct supports can represent a single challenge. That analogy suggests
tracking what remains distinguishable under restriction and quotienting. The exact bridge in this
problem is the character projector and the finite-field test of rank and distinct challenge labels.
[Almheiri, Dong and Harlow](https://arxiv.org/abs/1411.7041).
[Pastawski, Yoshida, Harlow and Preskill](https://arxiv.org/abs/1503.06237).

The prize is not proved.
