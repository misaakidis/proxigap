# spec(E) vs spec(H): the ticket closes negative, and Theorem 177 does not survive

*The energy and the Hamiltonian are two functionals of one substrate, and they are
provably different ones: `E` is Galois-invariant and `H` is not, so neither is a function
of the other. `E` is radial, `H` is angular — complementary factors of the split the
program already had. And the null model I owed from last round kills Theorem 177: the
`r`-statistic on `E` is reproduced to `0.001` by structureless iid draws from `E`'s own
marginal, so it never carried information about repulsion. The accident lives at `𝔽_p`,
exactly where the ℂ-valued Hamiltonian is defined not to reach.*

Script: `experiments/spec_E_vs_H.py`. Data: `notes/data_spec_E_vs_H.txt`.
Source read: `Proxigap/univ/Hamiltonian.lean`, `Proxigap/univ/Bulk.lean`.

---

## 1. Both are functionals of one substrate **[P + M]**

From the Lean source, not from memory:

> `Hamiltonian q M = Σ_{r ∈ Icc 1 q} ‖psum M r‖²` over **ℂ**, where
> `psum M r = Σ_{x ∈ M} x^r` is the `r`-th power sum. `hamiltonian_eq_zero_iff`:
> `H_q(M) = 0 ↔ VanishesUpTo q M`, i.e. all low power sums vanish.

For `M = {ζ^j : j ∈ S} ⊆ μ_u`, `psum M r = Σ_{j∈S} ζ^{jr} = V_{1_S}(ζ^r)`. **The power
sums *are* the Fourier coefficients.** So writing `I_r := |V(ζ^r)|²`, both functionals
live on the same intensity vector:

| | formula | linear? | band | symmetry |
|---|---|---|---|---|
| **`H_q(v)`** | `Σ_{r=1}^{q} I_r` | linear | **rows 1…q only** | order-dependent |
| **`E(v)`** | `log(mean_{a prim} I_a) − mean_{a prim} log I_a` | nonlinear (Schur-concave) | **all primitive rows** | permutation-symmetric |

**T1, validation.** Computing `E` from the FFT intensities reproduces the exact integer
form `(1/m)·log(w^m/𝒩²)` on every sampled vector, max deviation `2.2e−16`. The substrate
identification is right and `E` is being computed from it correctly.

## 2. Theorem 178 — Galois separates them **[P + M]**

`σ_b : ζ ↦ ζ^b` permutes rows `r ↦ br mod u`. It permutes the primitive rows among
themselves, so `E` — which depends only on the *multiset* of primitive intensities — is
invariant. It does **not** preserve the band `[1,q]`, so `H_q` is not.

Measured over 122027 canonical vectors at `u=32`, `m=16`, `w ≤ 6`:

| band | `b` | `max|ΔE|` | fraction of vectors whose `H` changed |
|---|---|---|---|
| `q=2` | 3 / 5 / 7 | `1.1e−15` | 0.9999 / 0.9999 / 0.9989 |
| `q=4` | 3 / 5 / 7 | `1.1e−15` | 0.9994 / 0.9994 / 0.9987 |
| `q=8` | 3 / 5 / 7 | `1.1e−15` | 0.9837 / 0.9837 / 0.9830 |

> **`E` is a class function on Galois orbits to machine precision; `H` is changed by the
> Galois action on 98.3–99.99% of vectors. Therefore neither is a function of the other.**

**T3 confirms it from both sides.** Adjacent-pair collisions in the census:

| band | same-`H`, different-`E` | same-`E`, different-`H` | `corr(H,E)` |
|---|---|---|---|
| `q=2` | 3 945 | 56 726 | `+0.0057` |
| `q=4` | 3 965 | 59 468 | `+0.0075` |
| `q=8` | 23 166 | 57 313 | `+0.0130` |

Both collision types occur in bulk and the linear correlation is essentially zero.

> **`spec(E) ≠ spec(H)`. The ticket closes NEGATIVE.**

## 3. Why: `E` is radial, `H` is angular

`E` factors through the quotient of the intensity vector by the Galois permutation action
— it sees only the unordered spectrum. `H` depends on *which* rows lie in `[1,q]` — it
sees only the labelling. **They are functionals on complementary factors of the radial ⊗
angular tensor split**, and that is the same blindness `ACC.WRONGSIGN` (Thm 159) already
identified: *the cap is on the signed trace; radial floors are blind to it.* The energy is
a radial floor. It was never going to see what `H` sees.

**And the Lean file says so in its own header.** `Hamiltonian.lean` fixes the field to `ℂ`
because *"the translation needs a genuine complex norm"*, and keeps the field-agnostic half
as `VanishesUpTo`, *"stated for an arbitrary field… including the prize's `𝔽_p`."* Now:

> **An accident is exactly `VanishesUpTo 1` over `𝔽_p`.** The condition
> `Σ_j v_j ω^j ≡ 0 (mod p)` is the vanishing of the first power sum of the signed
> multiset `v` — the `q=1` case of the crystal's own vacuum condition. The crystal's
> vacuum sector is the intersection over rows `1…q`; the accident set is the first row
> alone.

But over `𝔽_p` there is no norm, so `H` is not defined there — `hamiltonian_eq_zero_iff`
is a **ℂ-only** bridge. **The accident lives at the finite place, exactly where the
ℂ-valued Hamiltonian is defined not to reach.** That is the structural reason the two
never met, and it is the three-place ledger (`ACC.UNITWINDOW`, Thm 123) doing its job.

## 4. Theorem 177 is refuted by its own missing null model **[REFUTED]**

Last round I reported `⟨r⟩ = 0.3910` on `E` and read it as "the accident spectrum does not
repel". **I did not run a null model.** Doing so now:

| series | `⟨r⟩` |
|---|---|
| **`E` (observed)** | **0.3492** |
| **iid resampled from `E`'s own marginal** | **0.3481** |
| iid uniform | 0.3860 |
| iid Gaussian | 0.3864 |
| iid exponential | 0.3852 |

> **Observed `0.3492` vs matched null `0.3481` — a difference of `+0.0011`.** A
> structureless control reproduces the statistic. **The measurement carried no information
> about the crystal.**

The error is a category error, and it is worth naming precisely: **level repulsion is a
property of the *eigenvalues of an operator*. `E` and `H` are *values of a functional on
configurations*, not eigenvalues.** Any set of samples from a smooth density gives
Poisson-like spacings automatically. There was no mechanism that could have produced
repulsion, so measuring its absence was vacuous — and the deviation from the textbook
`0.386` is likewise a marginal artifact, reproduced by the matched null to three decimals.

**What this retracts.** `ACC.POISSON`'s inferential half — "*so no spectral-rigidity
argument can bound `N`*" — was never earned by the measurement. **The conclusion may still
be true**: it is supported independently, and on structural grounds, by
`DISORDER.IS.BOUNDARY.NOT.COUPLINGS` and
`FORCE.HIERARCHY.NOT.WELLPOSED.NO.FREE.COUPLINGS`. But those are the load-bearing
statements, and last round's measurement adds nothing to them. This also withdraws the
claim, made one round ago in the same note, that `⟨r⟩` was "the program's first
spectral-statistics confirmation" of that banked row. It confirmed nothing.

**`H`'s statistics are not resolved.** Observed `⟨r⟩` for `H_q` is `0.118 / 0.140 / 0.170`
at `q = 2/4/8` against matched nulls `0.216 / 0.243 / 0.222` — a real-looking deficit of
`−0.05` to `−0.10`. **I am not claiming it.** `H_q` takes heavily degenerate values, and
resampling with replacement manufactures ties that the de-duplication then collapses, so
the null has a different effective level count than the observed series. The comparison is
biased by an amount I have not quantified. Flagged as an open measurement, not a result.

## 5. Standing

**BIT-GAIN 0.0000** on the wall.

**Proved [P]:** the substrate identification `psum M r = V(ζ^r)`, so `E` and `H` are
functionals of one intensity vector; Thm 178 (`E` is Galois-invariant, `H` is not, hence
neither is a function of the other); the radial/angular placement; the identification of
the accident condition with `VanishesUpTo 1` over `𝔽_p`, and the observation — sourced to
`Hamiltonian.lean`'s own header — that `H` is ℂ-only and therefore not defined where the
accident lives.

**Measured [M]:** `max|ΔE| = 1.1e−15` under three Galois automorphisms vs `H` moved on
98.3–99.99% of vectors; collision counts and `corr(H,E) ≈ +0.01` at three band widths;
`E` FFT-vs-exact agreement to `2.2e−16` .

**Refuted — my own, one round old:** Theorem 177 / `ACC.POISSON`'s structural reading. The
matched null reproduces the statistic to `0.001`. **Banked lesson, and it is the sibling of
the (RIG) and `H₃₂` lessons: before reading a statistic as structure, run the null that
would produce it without structure.** Third self-refutation this session, and the first
where the flaw was in the *choice of diagnostic* rather than in the hypothesis or the code.

**Not claimed:** that `H`'s clustering deficit is real (the null is biased, unquantified);
that `spec(E) ≠ spec(H)` says anything about the wall — it does not, it closes a ticket and
removes a wrong inference; that the accident-as-`VanishesUpTo 1` reading buys a bound (it
is a placement, and the `q=1` case is the weakest of the family).

**Method note.** Reading `Hamiltonian.lean` instead of reasoning from the corpus summary
was what made the round decisive — it supplied both the exact functional form and, in its
own header, the ℂ-vs-arbitrary-field caveat that turned out to *be* the answer. The
expensive habit this round breaks is mine: I ran a standard diagnostic, got a textbook
number, and wrote a theorem around it without asking what the number would have been if
nothing were there.
