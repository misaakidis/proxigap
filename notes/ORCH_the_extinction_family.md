# The extinction family: what "useful" means crystallographically — and the adjudication that
# says we already had it, machine-checked, two years of notes ago

*Re-reading the prize paper's Appendix C with the crystal in hand gives an exact reading of its
central object: a **`(G,r,q)`-useful family is a set of configurations with prescribed low-order
structure factors**, and the systematic way to build one is a **sublattice**, whose systematic
extinctions kill exactly the low rows. Corollary C.7 is the order-2 rung of a tower.*

***And the adjudication is negative for novelty and positive for hygiene.*** *The tower is already
in this repo, machine-checked and strictly more general:
`Proxigap/Domain/Tower.lean : isDeltaStarGrid_lt_coset`. My independent re-derivation reproduces its
numbers exactly. What comes out new is (i) the crystallographic reading of why it works, (ii) a
**no-go**: the coset family provably cannot reach the conjectured `δ*` at any of the four prize
rates, and the amount it falls short is exactly the coset staircase's shortfall column, and
(iii) one **stale bracket** in our own notes, weaker than the machine-checked bound by 2047 grid
points.*

Script `experiments/useful_family_extinction.py`. **No corpus claims this round** (instructed).

---

## 1. The reading: useful = prescribed low-order diffraction

Lemma C.5 runs on a **`(G,r,q)`-useful family** (Def C.3): sets `S ⊆ G = μ_s`, `|S| = r`, whose first
`q` elementary symmetric functions `λ_1,…,λ_q` are pinned to common values. By Newton's identities
that is equivalent to pinning the power sums `p_j(S) = Σ_{α∈S} α^j`, and

> `p_j(S) = Σ_{α ∈ μ_s} 1_S(α)·α^j` **is the structure factor of the configuration `1_S` at row `j`**.

So a useful family is a family of crystal configurations **sharing a diffraction pattern out to
resolution `q`** — the phase problem, with `q` as the resolution cutoff. Lemma C.5's degree window
`(r−q−1)m < k ≤ rm` is that cutoff read as a band of admissible rates: **more pinned rows ⟹ wider
window, fewer configurations.** That is the construction's whole trade, in one sentence.

## 2. The mechanism: systematic extinction from a sublattice

Crystallography's systematic way to prescribe low-order structure factors is to build the structure
from a **sublattice**, whose centering extinctions annihilate the low rows. Do it: let `T = μ_c ⊆ G`
and take

> `S = R ⊔ (t cosets of T)`, with `R` a **fixed** remainder set, `|R| = e < c`.

Since `Π_{α ∈ βT}(Y − α) = Y^c − β^c`,

`V̂_S(Y) = V̂_R(Y)·Π_i(Y^c − β_i^c) = V̂_R(Y)·Y^{r−e} + (terms of degree ≤ r − c)`,

so **the top `c` coefficients of `V̂_S` are those of `V̂_R` — pinned by the fixed remainder alone.**
One line, no characteristic hypothesis, no Newton. Hence:

> **The coset family is `(G, r, c−1)`-useful.** `c = 2` — the order-2 centering, i.e. antipodal
> pairs — is **exactly Corollary C.7**, whose odd-`r` count `C(s/2 − 1, (r−1)/2)` is the `c=2`
> specialisation verbatim, and is also the corpus's banked `Λ^rot_u = C(u/2 − 1, ρu/2)`.

Verified numerically two independent ways: the pinned run of `λ_i` is **exactly** `c − 1`, never
more, in 16/16 configurations at `s = 16, 32` and `c = 2,4,8`; and the factorization identity holds
in all 640 cases tested at `s = 16,32,64`. The fixed remainder `R` is what evades the divisibility
that killed Corollary C.6 (§10.1 of the digest) — the same device C.7 already uses for odd `r`.

## 3. The adjudication — we have this, and more generally

`Proxigap/Domain/Tower.lean : isDeltaStarGrid_lt_coset` is this construction, machine-checked, for
**every** `c | n` (not merely 2-powers), with locator `locator(cosetTail c)·X^{tc}`, family size
`C(blockCount c − 1, t)`, and conclusion `j < n − t·c − (c−1)`. Its own docstring already says it:

> *"Compare §9's antipodal family, which is the `c = 2` case and moves it by `1`. Everything else is
> the same shape; the only change is that `σ_S` is now a polynomial in `X^c` rather than in `X²`."*

and derives `δ*_C < (1−ρ) − (c−1)/n ≤ (1−ρ) − 1/256 + 1/n`. My independent derivation lands on the
same point: at `ρ = 1/2`, `c = 4096`, `blockCount = 256`, `t = 128`, list `C(255,128) = 2^{250.67}`,
refuting at `j = 520193`. **Identical.**

*Recorded plainly: the reframing did not produce a new construction. It produced the reason the
construction works. That is worth having and is not worth inflating.*

## 4. What is new — the tower is exhausted one grid point above the conjecture

The conjectured `δ*(ρ) = 1 − ρ − 1/u*` sits at grid point `j* = n(1−ρ) − n/u*`. Reaching it needs
`c − 1 ≥ n − k − j*`, i.e. `c ≥ 4097` at `ρ = 1/2`; but `c | n = 2^{20}`, so the next admissible `c`
is `8192`, which **halves the block count** and collapses the list:

| `ρ` | conj. `j*` | `c` needed | `c` available | blocks | `t` | `log₂` list | **short by** |
|---|---|---|---|---|---|---|---|
| 1/2 | 520192 | 4097 | 8192 | 128 | 64 | 123.17 | **4.83** |
| 1/4 | 782336 | 4097 | 8192 | 128 | 32 | 99.81 | **28.19** |
| 1/8 | 913408 | 4097 | 8192 | 128 | 16 | 66.15 | **61.85** |
| 1/16 | 980992 | 2049 | 4096 | 256 | 16 | 82.97 | **45.03** |

> **THEOREM-SHAPE (no-go).** The coset family cannot refute at the conjectured `δ*` at any prize
> rate. It stops **exactly one grid point above**, and the obstruction is the 2-adic granularity of
> `c`: the smallest admissible `c` that reaches `j*` halves `n/c`, and `C(127, ρ·128) ≤ 2^{123.17}`
> at every rate.

**And the shortfall column is the coset staircase's shortfall column, digit for digit**
(`ORCH_the_coset_staircase.md` §4: 4.83 / 28.19 / 61.85 / 45.03). Two derivations that looked
unrelated — "the last rung under budget" and "the smallest `c` that reaches `δ*`" — are the same
computation, because the `c` that would reach `δ*` is exactly the one whose block count is `u*/2`.
**The staircase's rounding artifact and the tower's exhaustion are one fact.**

So the conjecture `δ* = 1 − ρ − 1/u*` **survives the entire tower**, at all four rates, and now with
a reason rather than an absence of attack: no member of this family can cross the last grid point.

## 5. A stale bracket in our own notes

`ORCH_the_coset_staircase.md` §0 states *"The real bracket is `δ* ∈ [0.29289…, 0.498046875)`… the
window between the conjecture and the proved ceiling is 2048 grid points wide."* The `0.498046875`
is the `c = 2` rung at `u = 512`. But `Tower.isDeltaStarGrid_lt_coset` — machine-checked, in this
repo, and cited as such at `ROUTES.md:1256` — already gives `j < 520193`, i.e.
**`δ* ≤ 0.49609375`**, and the window is **1 grid point, not 2048.**

> **The staircase note's headline bracket is weaker than our own Lean by 2047 grid points.** It
> should be corrected in place; I have not edited it this round (claims and edits are held).

Relatedly, `ROUTES.md:3420` carries *"at `520193` this is a ceiling; `GDCeiling.lean`'s attaining
witness sits at `j = 522240`. Sharpness strictly between `520193` and `522240` is not established."*
That caveat is about the **syndrome-depth** mechanism's ceiling `C(255,127)`, a different object from
the coset family, so it is not wrong — but read next to `ROUTES.md:1256`, which uses the coset
theorem to refute *at* `520193`, it reads as if the coset family did not exist. **Worth a
cross-reference; not a contradiction.** I flag it rather than resolve it, because resolving it means
reading `GDCeiling.lean`, which I have not done.

## 6. Two further reframings, priced honestly

**(a) `𝒩` and `E` are Patterson invariants.** `I_r = |V(ζ^r)|²` is the diffraction intensity, so
`𝒩 = Π_r I_r` and `E = D_KL(U‖I)` are functionals of the **intensity vector** — of the
autocorrelation, not the configuration. Two homometric configurations are invisible to both. This is
a structural ceiling on the entire energy/ledger apparatus, stated in one line, and it predicts that
`𝒩`-degeneracy classes contain homometric families. **Cheap to test at `m = 8`; not tested.**

**(b) The wall is homometry at a single row.** `V_v(ω) ≡ 0 (mod p)` with `v = 1_A − 1_B` says two
configurations agree at **one** reciprocal-lattice point mod `p`. Classical homometry — equal *full*
difference multisets — has a structure theorem (Rosenblatt–Seymour: factor the Patterson polynomial,
reverse one factor), which is the *classification* the wall wants and counting cannot give. **The
transfer fails on the same asymmetry as everything else in this frame:** one row is far weaker than
all rows, systematic vs accidental again (`ACC.CRYST.NOGO`, `ACC.MODECENSUS`). Recorded as a
direction, explicitly not a route.

## 7. Standing

**BIT-GAIN 0.0000** on the wall, and **0 grid points** on `δ*` — the ceiling this round derives was
already machine-checked in the repo.

**Proved [P]:** the coset family is `(G, r, c−1)`-useful, by the factorization
`V̂_S = V̂_R·Y^{r−e} + (deg ≤ r−c)`; `c = 2` is Corollary C.7 verbatim; the no-go of §4 (the family
cannot reach the conjectured `δ*` at any prize rate, with the 2-adic granularity of `c` as the
reason).

**Measured [M]:** pinned run exactly `c−1` in 16/16 configurations (`s = 16,32`; `c = 2,4,8`);
factorization identity in 640/640 cases (`s = 16,32,64`); the shortfall column
`4.83 / 28.19 / 61.85 / 45.03` reproducing `ORCH_the_coset_staircase.md` §4 exactly; the
`ρ=1/2` refuting point `j = 520193` with list `C(255,128) = 2^{250.67}` reproducing
`Tower.isDeltaStarGrid_lt_coset` exactly.

**Adjudicated:** the dyadic tower is **not new** — it is `Tower.isDeltaStarGrid_lt_coset`, and the
Lean version is more general (`c | n`, not `c = 2^j`). The conjectured `δ*` is **not** threatened;
it is **protected**, by §4.

**Found:** `ORCH_the_coset_staircase.md` §0's bracket is stale by 2047 grid points against our own
machine-checked bound; `ROUTES.md:3420`'s caveat wants a cross-reference to `ROUTES.md:1256`.

**Not claimed:** that the crystallographic reading gains a bit (it does not); that §6(a)'s homometry
prediction has been tested (it has not); that the `GDCeiling`/coset relation is resolved (I did not
read `GDCeiling.lean`); that Rosenblatt–Seymour transfers (it does not, and §6(b) says why).

**Method note.** *Read the repo before believing you have found something.* The construction I
derived from crystallography took one round to build and one grep to find already proved. The
crystallographic reading is still the right frame — it explains `why` the machine-checked theorem is
true — but the arithmetic consequence was banked long ago. This is the eighth instance of the
program's standing rule that the corpus already contains the answer; the difference here is that the
frame supplied a *mechanism* for a theorem we had only as a computation.
