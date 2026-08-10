# THE SQUARE-ROOT POINT. Three exact reductions, and they land on a canonical statement.
# **(1) The window theorem:** `Λ` depends on only **`nΔ` of the `n` dual shells** — the window
# `k < j ≤ n−δn` — via `q^{\,nΔ}N_δ(f) = C(n,δn) + Σ_{j\,\in\,\text{window}}C(n−j,δn)S_j(f)`, exact.
# **(2) The geometric form:** `Λ ≤ \#\{B ⊆ μ_n, |B| = δn : s(f) ∈ \mathrm{span}(B)\}` — **how many
# `δn`-subsets of `n` points on the rational normal curve in `𝔽_q^{n−k}` span a plane through a given
# point.** Torus-equivariant, so the extremal word should be the one of maximal stabiliser.
# **(3) The square-root theorem:** the master formula `Δ = H(ρ)/Q` is **equivalent** to the required
# power saving in that window being **exactly `1/2`** — for every rate. Square-root cancellation alone
# gives `Λ ≤ \sqrt{\text{annealed}} = \mathrm{std}(Λ)`, which is false by `2^{151.4}`; the prize permits
# `2^{156.25}`. **So the prize is `|S_j(f)| ≤ (A_j^⊥)^{1/2+ε}` with `ε = 7.5×10^{−5}` — Riemann-shaped,
# with a `4.82`-bit slack.**

> # ⚠ LARGELY RETRACTED — see `ORCH_the_reflection.md`.
> Exact measurement (`EXPT_the_symmetry_conjecture_is_false_for_the_torus.md`) settles four things.
> **§1's identity is EXACT — verified `109/109` in `ℤ[ζ_p]`** (one correction: `A_{n−d}^⊥ =
> C(n,d)(q^{g}−1)`, not `C(n,d)q^{g}`). **But §1's slogan "`Λ` sees only `nΔ` shells" is FALSE** — that
> is true of `N_δ`, not of `Λ`. **§2's reduction `Λ ≤ N_δ` is maximally lossy exactly where the prize
> lives** (`N_δ(0) = C(n,δn)` while `Λ(0) = 1`). **§3 is FALSE**: `χ(0) = 1` forces `S_j(0) = A_j^⊥`
> identically, so `θ_j(0) = 1` and no bound of the form `|S_j| ≤ L\sqrt{A_j^⊥}` can hold with any
> useful `L`. Redoing the accounting for `Λ` rather than `N_δ` gives required saving `θ = 0.99994`,
> **not `1/2`**. **§4's torus conjecture is FALSE** and is replaced by a **dihedral** one — the extremal
> word is fixed by a **reflection**, not a rotation. All three `[verify]` items check out to 4–6
> digits. Kept below as the record.

*The promising direction, developed. Everything in §1–§3 is an identity or an equivalence; §4 is a
conjecture stated so it can be falsified. **[verify]** marks hand arithmetic.*

---

## 1. THE WINDOW THEOREM — only `nΔ` shells matter

Apply the all-or-nothing theorem with `T = B` a `d`-subset, `d = δn`, `g := nΔ = n−k−d > 0`:
`Ŝ_f(B) = q^{\,g}·𝟙[∃e ∈ f+𝒞,\ supp(e) ⊆ B]`. Summing over all `B` and using
`Σ_{|B|=d}Ŝ_f(B) = Σ_j C(n−j,d)S_j(f)`:

> **`q^{\,g}·N_d(f) = C(n,d) + Σ_{j=k+1}^{\,n−d} C(n−j,\,d)·S_j(f)`,**
> `N_d(f) := \#\{B : |B|=d,\ ∃e ∈ f+𝒞\ \text{with}\ supp(e) ⊆ B\} = Σ_{e}C(n−wt(e),\,d−wt(e)) ≥ Λ(f)`.

Two facts drop out immediately.

- **`C(n−j,d) = 0` unless `j ≤ n−d`, and `𝒞^⊥` is empty below `k+1`. So the sum runs over exactly
  `n−d−k = nΔ` shells.** At the prize that is **`4096` of `1048576`** — `Λ` is blind to `99.6%` of the
  dual spectrum. Everything the program has ever computed about shells outside `(k,\,n−d]` is
  irrelevant to `Λ`.
- **`q^{−g}C(n,d) = 2^{\,n[H(δ)−ΔQ]} = ` the annealed count** (`2^{−56.49}` at the prize, matching the
  banked value). **The `j = 0` term IS annealed**, again, now in the counting basis.

And the window's **top shell dominates the trivial bound**: at `j = n−d`, `C(n−j,d) = 1` and
`A_{n−d}^⊥ = C(n,d)q^{\,g}`, giving `2^{2097095}` **[verify]**, against `2^{1083369}` at `j = k+1`.
**So the prize is essentially a statement about one shell, `j = n − δn`.**

## 2. THE GEOMETRIC FORM — points on the rational normal curve

`s(f) ∈ V_B` where `V_B` is the span of the parity-check columns indexed by `B`. The check matrix of
`RS[μ_n,k]` is Vandermonde: its columns are `(1,x,x^2,…,x^{N−1})`, `N = n−k`, for `x ∈ μ_n` — **`n`
points on the moment curve (rational normal curve) in `𝔽_q^{N}`.** Hence

> **`Λ(𝒞,δ,f) ≤ N_d(f) = \#\{B ⊆ μ_n,\ |B| = δn\ :\ s(f) ∈ \mathrm{span}\{(1,x,…,x^{N−1}) : x ∈ B\}\}`.**
> Each span has dimension `d` and codimension `g = nΔ`; membership is `g` linear conditions; there are
> `C(n,d)` spans and the expected incidence is `C(n,d)q^{−g} = ` annealed.
>
> **THE PRIZE: no point of `𝔽_q^{N}` lies in more than `2^{β}` of the `C(n,δn)` `δn`-secant spans of
> the rational normal curve.**

No code, no polynomial, no character. MDS is now the statement that the curve's points are in general
position — the classical fact that any `N` points of a rational normal curve are independent.

**The symmetry.** `μ_n` acts on the curve by `x ↦ ζx`, which is the linear map
`\mathrm{diag}(1,ζ,ζ^2,…,ζ^{N−1})` — **a torus action** permuting the `n` points, hence permuting the
spans. So `N_d` is **torus-equivariant**: `N_d(Ts) = N_d(s)`. And the subgroup lattice of `μ_{2^{20}}`
is the dyadic tower.

> **This is where the quantisation of `δ*` comes from.** Only `2`-power subgroups exist, so only
> stabilisers of `2`-power order exist, so only radii `δ_u = 1−ρ−1/u` with `u` dyadic can be
> symmetric. **The octave structure of `δ*` is the subgroup lattice of the torus, not an artefact of
> the construction.**

## 3. THE SQUARE-ROOT THEOREM

Write the trivial bound on the window sum and the requirement side by side, using the dominant shell:

  trivial: `\log_2\big[C(n,d)q^{\,nΔ}\big] = n H(δ) + Q nΔ`;  required: `\log_2\big[q^{\,nΔ}2^{β}\big] = QnΔ + β`.

The saving demanded is `nH(δ)` bits out of `n H(δ) + QnΔ`, i.e. a power saving

> **`θ = \dfrac{H(δ)}{H(δ) + QΔ}`.**

Now impose the master formula `Δ = H(ρ)/Q`, i.e. **`QΔ = H(ρ)`**, and note `H(δ) → H(ρ)` as `δ → 1−ρ`:

> **`θ → \dfrac{H(ρ)}{H(ρ)+H(ρ)} = \dfrac{1}{2}`, for EVERY rate.**
>
> **The master formula is *equivalent* to the statement that the required cancellation in the dual
> window is exactly square-root.** `δ*` is not a number that happens to sit near the square-root point;
> `δ*` **is** the square-root point. At the prize `θ = 0.49993`. **[verify]**

This is the third independent appearance of `1/2` at this instance: the budget is the birthday bound
`ε^* = |𝔽|^{−1/2}` (the phase boundary), the rate is `1/2`, and now the required cancellation is
square-root. **They are not three coincidences — the phase boundary and the square-root point are the
same equation `QΔ = H(ρ)` read twice.**

### 3a. The exact loss, and why square-root alone is too strong

Suppose `|S_j(f)| ≤ \sqrt{A_j^⊥}` for every window shell. Then
`q^{g}N_d ≤ 2^{(nH(δ)+QnΔ)/2}`, so

> **`Λ ≤ 2^{\,n[H(δ)−ΔQ]/2} = \sqrt{\text{annealed}} = \mathrm{std}(Λ)`.**

At the prize that is `2^{−28.25}` — **false**, since `Λ ≥ 2^{123.17}`. So *literal* square-root
cancellation fails, and it fails by exactly `2^{123.17+28.25} = 2^{151.43}`.

> **That is the same `2^{151.43}` as the spike height in standard deviations
> (`ORCH_the_sign_changing_certificate.md` §3), derived there from the exact second moment and here
> from the window identity. Two independent routes, one number.** The `ℓ^2` floor and square-root
> cancellation are the same object.

And the budget permits `2^{β}/\sqrt{\text{annealed}} = 2^{128+28.25} = 2^{156.25}`. Hence:

> ### **THE PRIZE, in canonical form**
> **`|S_j(f)| ≤ L·\sqrt{A_j^{⊥}}` for every `f` and every window shell, with `L = 2^{β}/\sqrt{\text{annealed}} = 2^{156.25}`.**
> Since `A_{n−d}^⊥ = 2^{2097095}`, this is **`|S_j(f)| ≤ (A_j^⊥)^{1/2+ε}` with `ε = 7.5×10^{−5}`.**
> The truth needs `L ≥ 2^{151.43}`. **Slack: `4.82` bits — the same `4.82` bits, now in the one
> currency where it is a statement about an exponential sum with a subpolynomial loss.**

**Why this is the promising direction.** "Square-root cancellation up to `(\#\text{terms})^{o(1)}`" is
the canonical shape of every theorem in the subject — Weil, Deligne, Burgess, and the Riemann
Hypothesis itself are all of exactly this form. The program has spent its effort on statements of the
form "bound `X_p` for every prime", which have no canonical shape and no toolkit. **This one has
both.** It is also the *first* form in which the obligation is a bound on a single, explicitly given
character sum with an explicitly given loss, rather than a max over an unquantified family.

*(Consistency check against `ORCH_the_all_or_nothing.md` §4a: that note showed `Ŝ_f(T)` does not
oscillate, so no Weil bound applies **to `Ŝ_f(T)`**. It does not follow that `S_j(f)` is
non-oscillatory — `S_j` is the Möbius transform of the `Ŝ_f(T)` over the subset lattice, and the
cancellation to be found is in that transform. The window theorem is what makes this tractable: the
Möbius sum runs over `nΔ` shells, not `n`.)*

## 4. THE SYMMETRY CONJECTURE — stated to be falsified

> **Conjecture.** `Λ(𝒞,δ) = \max\big(\text{annealed},\ \max_{H ≤ μ_n} Λ_H(δ)\big)`, where `Λ_H` is the
> count over syndromes stabilised by the subgroup `H`. **The extremal received word is the one of
> maximal torus stabiliser.**

If true, the prize reduces from a maximum over `q^{\,n−k} = 2^{1.34×10^{8}}` syndromes to a maximum
over the **21 subgroups** of `μ_{2^{20}}` — a finite, computable object, and the master formula's
`\max(\text{annealed}, \text{construction})` becomes a theorem rather than a hypothesis.

**Evidence already in hand, both directions, from the experimentalist's exact runs.**
- **For:** at `n=8, k=4, q=9, u=8` the `𝔽_q` staircase count is `8` and the *exhaustive* maximum over
  all `6561` cosets is `8`. **Exact agreement — the symmetric word is optimal.**
- **Caveat:** at `n=16, q=17, u=8, d=6` the symmetric count is `4` while best-found `Λ ≥ 32`; but
  annealed there is `19.9`, so the `\max(\cdot,\cdot)` is carried by the annealed branch, exactly as
  the conjecture's first argument allows. **No contradiction, and the cell is a test of the `\max`
  form rather than the symmetry form.**

**The decisive test is cheap and has not been run:** exhaustive `Λ` at `n = 8, k = 4` over *all* `q`
in a range, and at `n = 16, k = 8` over a large random-plus-hill-climbed sample, recording for each
maximising `f` **the order of its stabiliser in `μ_n`**. The conjecture predicts the maximiser's
stabiliser is nontrivial and equals `μ_{n/u^*}` whenever the construction branch dominates.

## 5. Standing

**BIT-GAIN 0.0000.** No bound moves. The obligation acquires a canonical form and a finite symmetry
reduction.

Owned this round: the **window theorem** — `q^{nΔ}N_δ(f) = C(n,δn) + Σ_{k<j≤n−δn}C(n−j,δn)S_j(f)`,
exact, with the consequence that `Λ` sees only `nΔ` of the `n` dual shells (`4096` of `2^{20}`) and is
dominated by the single top shell `j = n−δn`; the **geometric form** of the prize as an incidence
count for `δn`-secant spans of the rational normal curve in `𝔽_q^{n−k}`, with the **torus action**
identified and the dyadic quantisation of `δ*` explained as the subgroup lattice of `μ_n`; the
**square-root theorem** — `Δ = H(ρ)/Q ⟺ θ = 1/2`, so `δ*` **is** the square-root point, for every
rate, and the phase boundary `ε^* = |𝔽|^{−1/2}` is the same equation read twice; the computation that
**square-root cancellation alone gives `Λ ≤ \sqrt{\text{annealed}} = \mathrm{std}(Λ)`**, hence fails by
`2^{151.43}` — **the same constant the exact second moment produced independently**; and the
**canonical form** `|S_j(f)| ≤ (A_j^⊥)^{1/2+ε}`, `ε = 7.5×10^{−5}`, with `4.82` bits of slack.

**Not claimed:** the symmetry conjecture; any bound on `S_j(f)`; that the Möbius cancellation in the
window is accessible; the `[verify]` arithmetic — the trivial-bound exponents `2097095` and
`1083369`, and `θ = 0.49993`.

**To delegate (opus, fresh — the LP agent's brief is complete):** the symmetry test of §4. It is
exhaustive at `n = 8` and samplable at `n = 16`, the code already exists (`brute_lambda.py`,
`hillclimb_lambda.py`), and it decides whether the program's central heuristic — *extremal means
symmetric* — is true at the only scales where it can be checked. **A negative there would retire the
master conjecture's construction branch, which no amount of further analysis would do.**
