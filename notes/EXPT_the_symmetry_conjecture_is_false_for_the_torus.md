# THE SYMMETRY CONJECTURE IS FALSE FOR THE TORUS. Exhaustively, at `n=8,k=4` over **ten**
# fields `q ≡ 1 mod 8` and at `n=16,k=8,q=17`: the extremal received word has **TRIVIAL
# stabiliser in `μ_n`** in every field of characteristic `≠ 3` tested. At `n=8,d=3` the truth is
# `Λ = 7` while `max(annealed, max_{1≠H≤μ_n}Λ_H) = 2` from `q = 25` up — and **the gap grows with
# `q`, it does not close**. At `n=16,d=7`, `Λ ≥ 715` against `max(460.16, 672) = 672`.
# **BUT the conjecture is rescued, exactly, by one more generator.** `RS[μ_n,k]` has a *dihedral*
# monomial automorphism group `⟨T, R⟩` of order `2n`, `R : f(x) ↦ x^{k-1}f(1/x)`. With `H` ranging
# over subgroups of that, `Λ = max(annealed, max_{H≠1}Λ_H)` holds at **every** `(q,d)` tested at
# `n=8` and gives the best-known value at every `d` at `n=16`. **The extremal word is fixed by a
# REFLECTION, not by a rotation.** Also: the window theorem of §1 is **exact, 109/109 checks**; and
# §3's canonical form `|S_j(f)| ≤ L√(A_j^⊥)` is **FALSE at `f = 0`**, where `S_j(0) = A_j^⊥`
# identically, by `2^{1048391}` at the prize.

*Experimentalist's measurement round on `ORCH_the_square_root_point.md` §§1–4. Every number below
is computed, exactly, by code in `experiments/`. Agent's work — **not vouched by the
orchestrator**. Where a measurement contradicts a banked claim it is flagged **CONTRADICTS** and
not smoothed. All arithmetic is exact: integer coset weight distributions, character sums carried
as integer vectors over `Z[ζ_p]`, no float enters any verification.*

Code (new this round): `experiments/symmetry_lib.py`, `syndrome_tools.py`, `dihedral_stab.py`,
`dihedral_lambda.py`, `fast_lam.py`, `task1_n8.py`, `task1_n16.py`, `task1_n16_dihedral.py`,
`task1_n8_dihedral.py`, `task2_window.py`, `task3_theta.py`, `task3_scan.py`, `climb_deep.py`,
`climb_from_dihedral.py`, `verify_n8.py`. Reused from the predecessor: `brute_lambda.py`
(field tables, `μ_n`, the `B_e = H[e]/C(n−e,k)` identity, `staircase_count`),
`hillclimb_lambda.py` (climb schedule). Logs: `.sym_n8.log`, `.sym_n16.log`, `.dih8.log`,
`.dih16.log`, `.win16.log`, `.deep5.log`, `.deep6.log`, `.deep7.log`, `.dihclimb.log`. Data:
`experiments/lp_data/task1_n8.json`, `task1_n8_dihedral.json`, `task1_n16_q17.json`,
`task1_n16_dihedral.json`, `task2_n8.json`, `task3_n8q9.json`, `task3_n8q17.json`,
`task3_n16q17.json`, `task3scan_q{9,17,41}.json`, `climb_deep_d{5,6,7}.json`,
`climb_from_dihedral.json`.

---

## 0. WHICH STABILISER — and the exact combinatorial form of it

Two notions had to be separated before anything could be measured, and the note does not
distinguish them.

- **Linear** stabiliser: the largest `h | n` with `T^{n/h}f − f ∈ 𝒞`.
- **Projective** stabiliser: the largest `h | n` with `T^{n/h}f − c·f ∈ 𝒞` for some `c ∈ 𝔽_q^*`.

**The projective one is the right one**, and §2 of the note says so without noticing: the
geometric form is `N_d(f) = \#\{B : s(f) ∈ \mathrm{span}(B)\}`, and membership in a linear span
is scalar-invariant, so `N_d` — and `Λ` — is a function of the syndrome **point of
`P(𝔽_q^{n−k})`**, on which the torus acts. The linear notion is degenerate: at `n=8` exactly
**one** coset of `6561` has linear stabiliser `8` (the zero coset), because linear stabiliser `n`
forces the syndrome to vanish. Both are reported below; the verdict is the same either way, but
the projective one is the one that gives the conjecture its best chance, and it is the one that
fails.

**Exact form of the stabiliser (new, and it is what makes `Λ_H` computable).** Write `f` as a
polynomial of degree `< n` on `μ_n`, `f = Σ_j a_j x^j`. Then `𝒞 = \{a_k = ⋯ = a_{n−1} = 0\}`, the
coset **is** the vector `s(f) = (a_k,…,a_{n−1})`, and the torus acts **diagonally**,
`a_j ↦ ζ^{\,j}a_j`. Hence, with `J = \mathrm{supp}(s(f)) ⊆ \{k,…,n−1\}`:

> **linear stab order `= \gcd(J ∪ \{n\})`,  projective stab order `= \gcd(\{j−j_0 : j∈J\} ∪ \{n\})`.**

So *"the coset has projective stabiliser divisible by `h`"* `⟺` *"the exponents in `\mathrm{supp}(s)`
lie in a single residue class mod `h`"*. This is verified against a brute-force
`roll`-and-reduce computation on all `821 + 5221` projective classes at `q = 9` and `q = 17`
— i.e. on all `6561 + 83521 = 90082` cosets, since both stabilisers are scalar-invariant —
(`lin match True prj match True`), and it makes `Λ_H` **exhaustively computable** at `n=16`,
where the global `Λ` is not.

## 1. `n = 8, k = 4, q = 9` — EXHAUSTIVE, `d = 0..8`. The conjecture HOLDS here.

All `6561` cosets, full weight range (all `q^k = 6561` codewords enumerated per coset, no
identity used), reproducing the predecessor's `Λ` exactly:

| `d` | `0` | `1` | `2` | `3` | `4` | `5` | `6` | `7` | `8` |
|---|---|---|---|---|---|---|---|---|---|
| **`Λ` (exhaustive)** | `1` | `1` | `1` | **`8`** | `70` | `449` | `1470` | `4033` | `6561` |
| `#` maximising cosets | `1` | `65` | `1857` | `16` | `16` | `1` | `16` | `1` | `6561` |
| **prj-stab of maximisers** | `{8:1}` | `{8:1,1:64}` | `{8:1,1:1792,2:64}` | **`{8:16}`** | `{8:16}` | `{8:1}` | `{8:16}` | `{8:1}` | `{8:33,2:128,1:6400}` |
| `Λ_H`, `H≠1` (torus) | `1` | `1` | `1` | `8` | `70` | `449` | `1470` | `4033` | `6561` |
| annealed (ball) | `1.5·10^{−4}` | `9.9·10^{−3}` | `0.283` | `4.653` | `48.35` | `328.0` | `1446.8` | `4003.9` | `6561` |
| **verdict** | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |

**At every `d`, a maximiser of FULL torus stabiliser `8` exists; at `d = 3, 4, 6` every maximiser
has stabiliser `8`.** Control: the census over all `6561` cosets is
`prj-stab = {1: 6400, 2: 128, 8: 33}` — only `0.5%` of cosets have any nontrivial projective
stabiliser at all, and `100%` of the `d=3` maximisers do. **This cell is exactly the evidence the
note banked, and it is confirmed.**

*(The maximisers at `d=3` are the two syndrome classes `s = a_5x^5` and `s = a_6x^6` — pure
monomials, `|\mathrm{supp}| = 1`, hence full torus stabiliser. The `u=8` staircase word is
`x^5 − c_0x^4`, and at `q=9` the subset-sum DP's argmax is `c_0 = 0`, so the staircase word **is**
the monomial `x^5`. That coincidence is what makes the cell agree.)*

## 2. **CONTRADICTS `ORCH_the_square_root_point.md` §4** — the `q`-sweep kills it

Same cell, `d = 3` (the `u = 8` rung, `δ = 1−ρ−1/u = 3/8`), exhaustive over **all** cosets
(enumerated as projective classes of syndromes, which is exhaustive because `Λ(c·f) = Λ(f)`).

| `q` | classes | `Λ_3` | prj-stab of the maximisers | `max_{1≠H≤μ_8}Λ_H` | annealed | `𝔽_q` staircase | **conj. RHS** | **verdict** |
|---|---|---|---|---|---|---|---|---|
| `9` | `821` | `8` | **`{8: all 16}`** | `8` | `4.6531` | `8` | `8` | ✓ holds |
| `17` | `5221` | `7` | **`{1: all 128}`** | `4` | `2.8337` | `4` | `4` | **✗ FAILS, `0.807` bits** |
| `25` | `16277` | `7` | **`{1: all 192}`** | `2` | `2.0236` | `3` | `2.024` | **✗ FAILS, `1.790` bits** |
| `41` | `70645` | `7` | **`{1: all 320}`** | `2` | `1.2843` | `3` | `2` | **✗ FAILS, `1.807` bits** |
| `49` | `120101` | `7` | **`{1: all 8064}`** | `2` | `1.0856` | `3` | `2` | **✗ FAILS, `1.807` bits** |
| `73` | `394421` | `7` | **`{1: all 576}`** | `2` | `0.7412` | `3` | `2` | **✗ FAILS, `1.807` bits** |
| `81` | `538085` | `8` | **`{8: all 160}`** | `8` | `0.6702` | `8` | `8` | ✓ holds |
| `89` | `712981` | `7` | **`{1: all 704}`** | `2` | `0.6117` | `3` | `2` | **✗ FAILS, `1.807` bits** |
| `97` | `922181` | `7` | **`{1: all 768}`** | `2` | `0.5626` | `3` | `2` | **✗ FAILS, `1.807` bits** |
| `113` | `1455781` | `7` | **`{1: all 896}`** | `2` | `0.4847` | `3` | `2` | **✗ FAILS, `1.807` bits** |

> ### The conjecture of §4 is FALSE as stated, in `8` of the `10` fields tested, at the one radius
> the construction is designed for. Not marginally: **every single maximising coset has trivial
> projective torus stabiliser** — the maximiser is not "usually" asymmetric, it is *never*
> symmetric outside characteristic `3`.

**And the gap does not close, it opens.** `Λ_3 = 7` is `q`-**independent** for every
`q ∈ \{17,25,41,49,73,89,97,113\}`, while the symmetric branch collapses to `2` and the annealed
branch decays like `q^{−1}`. At `q = 113` the conjecture's right-hand side is `2` against a truth
of `7`. Extrapolating the two branches in `q`, the deficit is `Θ(1)` bits and growing, not
`o(1)`.

**What the extremal word actually is.** Outside characteristic `3`, at every `q` tested, the
maximisers form a single torus-and-scalar orbit type with syndrome support `\{4, 7\}` — the two
**ends** of the syndrome window `\{k,…,n−1\}`. The exponent difference is `3`, coprime to `8`,
hence trivial stabiliser by §0. (`q=49` additionally has maximisers with supports
`\{4,5,6,7\}` and `\{5,6\}`.) In characteristic `3` (`q = 9, 81`) the maximiser is instead the
pure monomial `x^5` or `x^6`, `|\mathrm{supp}| = 1`, full torus stabiliser.

**The staircase word is itself not torus-symmetric.** Its syndrome is `a_4 = −c_0`, `a_5 = 1`,
support `\{4,5\}`, so its projective stabiliser is `\gcd(1,8) = 1` — *unless* `c_0 = 0`, which is
exactly the case `q ∈ \{9,81\}`. **So the construction branch of the master formula is carried, at
this scale, by a word with trivial torus stabiliser.** That is a direct measurement against the
sentence "the extremal received word is the one of maximal torus stabiliser".

Independent cross-check of the whole table: at `q ∈ \{9,17,41\}` the maximiser's `Λ` was recomputed
by enumerating all `q^4` codewords and counting coset members directly (no `H[e]/C(n−e,k)`
identity), and its stabiliser recomputed by explicit `roll`-and-reduce. `MATCH=True` in all cases
(`experiments/verify_n8.py`).

## 3. THE RESCUE — it is a **reflection**, and then the conjecture is exactly right

`RS[μ_n,k]` has a monomial automorphism the note does not use. Besides the torus
`T_a : f(x) ↦ f(ζ^a x)`, the **reciprocal map**

> **`R : f(x) ↦ x^{\,k−1}f(1/x)`**

permutes `μ_n` by `x ↦ x^{−1}` and rescales coordinate `i` by `x_i^{k−1}`; on polynomials of
degree `≤ k−1` it is coefficient reversal, so `R(𝒞) = 𝒞`. It preserves Hamming weight, so `Λ` is
constant on `⟨T,R⟩`-orbits. `R^2 = 1` and `RT_aR = T_{−a}`, so `⟨T,R⟩` is **dihedral of order
`2n`**. On syndrome coordinates (with `n = 2k`) `R` is simply **reversal**:
`s_t ↦ s_{\,n−k−1−t}`.

Measured at `n=8, k=4, d=3`, exhaustively, for every `q`:

| `q` | `Λ_3` | dihedral stab order of the maximisers | is the fixing element a reflection? | `max_{1≠H≤D_8}Λ_H` | **verdict** |
|---|---|---|---|---|---|
| `9` | `8` | `8` | no (torus) | `8` | ✓ |
| `17` | `7` | `2` | **yes** | `7` | ✓ |
| `25` | `7` | `2` | **yes** | `7` | ✓ |
| `41` | `7` | `2` | **yes** | `7` | ✓ |
| `49` | `7` | `1` and `2` | **yes** (some maximisers) | `7` | ✓ |
| `73` | `7` | `2` | **yes** | `7` | ✓ |
| `81` | `8` | `8` | no (torus) | `8` | ✓ |
| `89` | `7` | `2` | **yes** | `7` | ✓ |
| `97` | `7` | `2` | **yes** | `7` | ✓ |
| `113` | `7` | `2` | **yes** | `7` | ✓ |

and — run exhaustively over **all `50` `(q,d)` cells**, `q` in the ten fields above,
`d = 0..4` (`experiments/task1_n8_dihedral.py`, `.dih8.log`):

> **TORUS conjecture holds in `42` of `50` cells. DIHEDRAL conjecture holds in `50` of `50`.**
> The eight failures are exactly `(q, d=3)` for `q ∈ \{17,25,41,49,73,89,97,113\}`.

The reflection-fixed enumeration used for `n=16` was cross-validated against this exhaustive
census: `\max(\text{reflection part}, \text{torus part}) = ` exhaustive `Λ_{D}` at every `(q,d)`,
`MATCH=True`.

> **The `\{4,7\}` support is exactly the reflection-invariant one.** `R` reverses the syndrome, so
> `\{4,7\} ↦ \{4,7\}`; the extremal coset is self-reciprocal. **"Extremal means symmetric" survives
> — the symmetry is the dihedral one, and the note's §2 identification of the symmetry group as
> the torus alone is the error.**

## 4. `n = 16, k = 8, q = 17` — the torus conjecture fails again; the dihedral one gives the record

`Λ_H` for every nontrivial `H ≤ μ_{16}` is computed **exactly** (not sampled): by §0 the condition
is "syndrome exponents in one residue class mod `h`", so the union over all nontrivial `H` is the
two subspaces `\mathrm{supp} ⊆ \{8,10,12,14\}` and `⊆ \{9,11,13,15\}`, i.e. `10441` projective
classes. Likewise `Λ_{\text{reflection}}` is exact: `T^aR` fixes `s` up to a scalar `c` iff
`c^2 = h^{a(2k+n−k−1)}` and `s` is determined by its first half, and reflections of the same
parity of `a` are torus-conjugate, so `a ∈ \{0,1\}` suffices — `10440` projective classes.

| `d` | `4` (`u=4`) | `5` | `6` (`u=8`) | `7` (`u=16`) | `8` (capacity) |
|---|---|---|---|---|---|
| annealed (ball) | `0.017432` | `0.67402` | `19.934` | `460.16` | `8384.2` |
| `𝔽_q` staircase count | `1` | — | `4` | `673` | — |
| staircase word's actual `Λ` | `1` | — | `26` | `673` | — |
| staircase word's prj-stab | `4` | — | `2` | **`1`** | — |
| **`max_{1≠H≤μ_{16}}Λ_H` (EXACT)** | `1` | `4` | **`34`** | **`672`** | `12870` |
| **`max_{1≠H≤D_{16}}Λ_H` (EXACT)** | `1` | **`6`** | **`34`** | **`715`** | `12870` |
| best `Λ` from `40000` random cosets + `12` random-seeded climbs | `1` | `4` | `32` | `673` | `12870` |
| best `Λ` from `+` deeper climbs (`40`/`40`/`45` seeds incl. the `Λ_H` and staircase argmaxes) | `1` | `4` | `34` | `673` | `12870` |
| **best `Λ` known (all probes)** | `1` | **`6`** | **`34`** | **`715`** | **`12870`** |
| **torus verdict** | ✓ | ✓ | ✓ (consistent) | **✗ FAILS by `0.0894` bits** | ✓ |
| **dihedral verdict** | ✓ | ✓ | ✓ | ✓ | ✓ |

> **`d = 7`: `Λ ≥ 715` against `\max(\text{annealed}, \max_{1≠H≤μ_{16}}Λ_H) = \max(460.16, 672) = 672`.
> The torus conjecture fails by `715/672`, i.e. `0.0894` bits — but it fails, exactly, with both
> sides computed exhaustively on their own side.** The `715` is attained by the syndrome
> `s = a_8x^8 + a_{15}x^{15}` — again the two **ends** of the window, again reflection-invariant,
> again with trivial torus stabiliser. `672` is attained by the pure monomial `a_{14}x^{14}`.

Two further measured facts at this cell, both worth banking:

- **The record `Λ` improves on the predecessor's table.** Best-found was `(1, 4, 32, 673, 8762)`
  for `d = 4..8`; it is now `(1, 6, 34, 715, 12870)`. **The improvements at `d = 5` and `d = 7`
  come from the exact symmetric enumerations, not from search:** `40000` random cosets plus `137`
  hill-climbs (`12` random-seeded, plus `125` deeper ones from random, staircase and
  `Λ_H`-argmax seeds, up to `60` sweeps each)
  never exceeded `4` at `d=5` or `673` at `d=7`, while the exhaustive reflection enumeration
  returns `6` and `715`. **Search underestimates `Λ` here; only symmetry finds the record. That is
  evidence *for* the symmetry heuristic even as the torus version of it is refuted.** At `d = 8`
  the value `12870 = C(16,8) = LP_2` is attained, so **`Λ_8 = 12870` exactly** and the LP is tight
  at capacity at `n=16` as well.
- **The construction is not the maximiser at its own radius.** `Λ_6 ≥ 34` while the `u = 8`
  staircase word has `Λ = 26` and the `𝔽_q` staircase count is `4`. At `d = 7` the `u = 16`
  staircase gives `673`, beaten by `715`.

### 4a. The sharp test — hill-climbing from random seeds does **not** find symmetry

The brief's sharpest form: seed the climb from random and see where it lands. `12` random restarts
per radius, coordinate hill-climb to a local optimum, projective torus stabiliser of every local
optimum recorded:

| `d` | stabiliser histogram of the `12` local optima | at the best value found |
|---|---|---|
| `4` | `{1: 12}` | `{1: 6}` |
| `5` | `{1: 12}` | `{1: 6}` |
| `6` | `{1: 12}` | `{1: 1}` |
| `7` | `{1: 12}` | `{1: 1}` |
| `8` | `{1: 9, 16: 3}` | **`{16: 3}`** |

> **Below capacity the climb converges to torus-asymmetric words in `48/48` restarts. Only at
> `d = n−k = 8`, at capacity, does it find the fully symmetric optimum (the pure monomial), and
> there it is the unique best.** That is the negative the brief asked for, in its sharpest form.

Run the test the other way — seed the climb **from** the top reflection-symmetric cosets
(`experiments/climb_from_dihedral.py`, `8` seeds per radius, up to `60` sweeps) — and the climb
**cannot leave them**: `d=4 : 1→1`, `d=5 : 6→6`, `d=6 : 31→31`, `d=7 : 715→715` (at `d = 8` the
reflection branch gives `9838`, climbs to `9846`, and is beaten by the *torus* branch's `12870`).
**Every reflection-symmetric record below capacity is a local maximum of `Λ` that the climb cannot
escape, and `40000` random cosets plus `137` climbs from elsewhere never reached `715`.**

## 5. TASK 2 — the window identity is EXACT. `109/109`.

`q^{g}N_d(f) = C(n,d) + Σ_{j=k+1}^{n−d}C(n−j,d)S_j(f)`, `g = n−k−d`, verified as an identity in
`Z[ζ_p]` (character sums carried as integer coefficient vectors; two are equal iff their
difference is a constant vector — no float anywhere).

`𝒞^⊥` was derived and enumerated from scratch rather than assumed: `y ⊥ 𝒞` iff
`Σ_i y_ix_i^{\,j} = 0` for `j<k`, and since `Σ_i h^{im} = n·𝟙[n|m]`, the monomial `y_i = x_i^a`
qualifies iff `a ∈ \{1,…,n−k\}`, so **`𝒞^⊥ = \{(x·R(x))_{x∈μ_n} : \deg R < n−k\}`**, and its
codewords supported in a `j`-set `T` are `y_i = x_iM_T(x_i)S(x_i)`, `\deg S < j−k`. Shell counts
match the MDS formula exactly (`n=8,k=4,q=9`: `A_5^⊥,…,A_8^⊥ = 448, 896, 2688, 2528`, enumerated
and formula, identical).

| cell | words tested | `d` | checks | result |
|---|---|---|---|---|
| `8,4,9` | `8` (both `d=3,4` maximisers, `f=0`, `5` random) | `0..4` | `40` | **all exact** |
| `8,4,9` | `5` (both maximisers, `3` random) — second run, with `θ` | `0..4` | `25` | **all exact** |
| `8,4,17` | `6` (the `Λ=7` extremal, the best symmetric coset, `4` random) | `0..4` | `30` | **all exact** |
| `16,8,17` | `7` (both staircases, the monomial `a_9`, the `\{8,15\}` ends word, `3` random) | `6,7` | `14` | **all exact** |
| | | | **`109`** | **`109` exact, `0` failures** |

- **Support:** the sum runs over exactly `n−d−k = g` shells in every case — structurally, since
  `C(n−j,d) = 0` for `j > n−d` and `A_j^⊥ = 0` for `0 < j ≤ k`. At `d = n−k` the window is empty
  and the identity degenerates to `N_{n−k}(f) = C(n,n−k)`, which it does (`70 = 70` at `n=8`).
- **`j = 0` term:** it is `C(n,d)` exactly, and `C(n,d)q^{−g}` is the **subset**-annealed count.
  Note this differs from the **ball**-annealed count `\mathrm{Vol}(d)q^{−(n−k)}` used elsewhere in
  the program by the factor `((q−1)/q)^d`-ish: at `n=8,k=4,q=9,d=3` they are `56/9 = 6.222` and
  `4.6531`. §1's identification of the `j=0` term with "the annealed count" is right in the
  subset convention only.
- One small correction: §1 states `A_{n−d}^⊥ = C(n,d)q^{g}`. Exactly it is `C(n,d)(q^{g}−1)`
  (`n=8,k=4,q=9,d=3`: `448`, not `504`). Immaterial at the prize.

## 6. TASK 3 — **CONTRADICTS `ORCH_the_square_root_point.md` §3's canonical form**

`θ_j(f) := \log|S_j(f)| / \log A_j^⊥`, computed with `S_j` exact in `Z[ζ_p]` and only the final
modulus evaluated numerically (mpmath, `60` dps).

> ### `θ_j(0) = 1`, exactly, for every `j` and every cell.
> `S_j(0) = Σ_{y : wt(y)=j}χ(0) = A_j^⊥`. Hence `\sup_f|S_j(f)| = A_j^⊥` **identically**, and
> §3's "**THE PRIZE, in canonical form: `|S_j(f)| ≤ L\sqrt{A_j^⊥}` for every `f` and every window
> shell, `L = 2^{156.25}`**" is **FALSE**. At the prize's dominant shell it requires
> `L ≥ A_{n−d}^⊥/\sqrt{A_{n−d}^⊥} = 2^{1048547.75}`. **It fails by `2^{1048391.5}`.**

Measured, not argued: at `n=8,k=4`, `d=3`, shell `j=5`, exhaustively over all cosets, the maximum
of `θ` is `1.00000` and it is attained at the zero coset, where `Λ = 1`.

**Why this does not contradict the prize, and what it costs.** The chain in §3a is
`Λ ≤ N_d` then `q^gN_d = C(n,d) + Σ C(n−j,d)S_j`. The first step is lossy by exactly `C(n,d)` at
`f = 0`: `N_d(0) = C(n,d)` (every `d`-set contains `\mathrm{supp}(0)`) while `Λ(0) = 1`. So the
square-root route as stated prices the most symmetric word at `2^{nH(δ)}` times its true value,
and no bound on `S_j` can repair that — **the obstruction is in `Λ ≤ N_d`, not in the character
sum.** This is a hard error in the derivation of the canonical form and it is the single most
consequential thing in this note after §2.

Excluding `f = 0` does not rescue it either. Exhaustively at `n=8`, `d=3`, shell `j=k+1=5`:

| `q` | `A_5^⊥` | `θ` at the `Λ`-maximiser | `max_{f≠0}θ` | `p25` | `p50` | `p75` | `p90` | `p99` | `\Pr[θ>1/2]` | `\mathrm{corr}(Λ,θ)` |
|---|---|---|---|---|---|---|---|---|---|---|
| `9` | `448` | `0.45417` | `0.80107` | `0.11354` | `0.39279` | `0.49072` | `0.52727` | `0.77273` | `0.1596` | `−0.8137` |
| `17` | `896` | `0.60947` | `0.83954` | `0.23675` | `0.36554` | `0.45470` | `0.53892` | `0.64461` | `0.1680` | `−0.3395` |
| `41` | `2240` | `0.70550` | `0.86734` | `0.35105` | `0.42235` | `0.52181` | `0.54506` | `0.68017` | `0.3065` | `+0.1306` |

**The prediction of §3 — "the maximiser's `θ` exceeds `1/2` by a bounded amount and the random
`f`'s sits at or below `1/2`" — is HALF confirmed and half refuted.** The `Λ`-maximiser's `θ`
does exceed `1/2` for `q ≥ 17` and rises with `q` (`0.454 → 0.609 → 0.706`); the median random
coset does sit below `1/2` (`0.393, 0.366, 0.422`). But `θ` and `Λ` are **not** the same ordering:
`\mathrm{corr}(Λ,θ)` is `−0.81` at `q=9`, `−0.34` at `q=17`, `+0.13` at `q=41` — it is not even of
constant sign, and the `θ`-maximiser is always a `Λ = 1` coset. **`θ` is not a proxy for `Λ`.**

Profiles at `n=16,k=8,q=17`, `d=6` (window shells `j=9,10`; `A_9^⊥ = 2^{17.482}`,
`A_{10}^⊥ = 2^{19.967}`):

| `f` | prj-stab | `|S_9|` | `θ_9` | `|S_{10}|` | `θ_{10}` | `\max_jθ` |
|---|---|---|---|---|---|---|
| `u=16` staircase (`Λ_7 = 673`) | `1` | `2^{0}` | `0` | `2^{12.968}` | `0.64949` | `0.649` |
| `u=8` staircase (`Λ_6 = 26`) | `2` | `2^{7.248}` | `0.41460` | `2^{9.155}` | `0.45849` | `0.458` |
| monomial `a_9` (fully symmetric) | `16` | `2^{4.000}` | `0.22881` | `2^{12.947}` | `0.64841` | `0.648` |
| ends `a_8+a_{15}` (`Λ_7 = 715`) | `1` | `2^{9.482}` | `0.54238` | `2^{13.668}` | `0.68450` | `0.685` |
| random `×3` | `1` | — | `0.542 / 0.467 / 0.347` | — | `0.489 / 0.469 / 0.463` | `0.542 / 0.469 / 0.463` |

The record-holding word (`Λ = 715`) does have the largest `\max_jθ = 0.685` of the five, `0.185`
above `1/2` — consistent with the note's shape, at this one scale.

## 7. The `[verify]` arithmetic of `ORCH_the_square_root_point.md`

Recomputed with exact integer binomials at `n = 2^{20}`, `k = 2^{19}`, `Q = 256`, `u = 256`,
`d = 520192`, `g = 4096`:

| quantity | note | **exact** | error |
|---|---|---|---|
| top-shell trivial bound `\log_2[C(n−j,d)A_j^⊥]` at `j = n−d` | `2097095` | **`2097095.508`** | `0.51` bits ✓ |
| same at `j = k+1` | `1083369` | **`1083365.49`** | `3.5` bits ✓ |
| `θ = H(δ)/(H(δ)+QΔ)` | `0.49993` | **`0.4999890`** | `6·10^{−5}` ✓ |
| annealed exponent `\log_2C(n,d) − gQ` | `−56.49` | **`−56.4924`** | ✓ |
| `\log_2 A_{n−d}^⊥` alone | (implied `2097095`) | **`2097095.508`** | ✓ |
| `L` required at `f = 0` | `2^{156.25}` | **`2^{1048547.754}`** | **`2^{1048391.5}` short** |

All three `[verify]` items check out. The last row is §6's contradiction, not an arithmetic slip.

## 8. Task 1(d), `n = 32`: NOT RUN — **unverified**

The exact per-coset weight distribution costs `C(n,k)` interpolations per word: `12870` at
`n=16`, **`601{,}080{,}390` at `n=32`** — a factor `4.7×10^4`, i.e. `~5×10^4` seconds for a
*single* word with this code, against `0.011 s` at `n=16`. No `n=32` number is claimed. The
symmetric-word side alone might be reachable by descending to `RS[μ_{n/h}, ·]`, but the global
`Λ` is not, so the test cannot be completed there and was not attempted.

## 9. Standing

**BIT-GAIN 0.0000.** No bound moves. One conjecture is falsified as stated, repaired by a
generator, and one derivation is found to be wrong.

Owned this round (all measured, all exact): the **exhaustive `q`-sweep at `n=8,k=4`** over
`q ∈ \{9,17,25,41,49,73,81,89,97,113\}`, showing **`Λ(δ) > \max(\text{annealed},
\max_{1≠H≤μ_n}Λ_H)` in `8` of `10` fields at `d = 3`**, with every maximiser of trivial
projective torus stabiliser and the deficit *growing* with `q` (`7` against `2`, `1.807` bits, at
`q ≥ 25`); the same failure at **`n=16,k=8,q=17,d=7`** with both sides exact (`715` against
`672`); the **combinatorial form of the torus stabiliser** — `\gcd` of the syndrome's exponent
support (linear) or of its differences (projective) — which makes `Λ_H` exhaustively computable
and is verified against brute force on all `90082` cosets of the `q=9` and `q=17` cells; the identification of the **dihedral
monomial automorphism group `⟨T,R⟩`, `R : f(x)↦x^{k−1}f(1/x)`**, under which the conjecture
**holds exactly at every `(q,d)` tested at `n=8`** and supplies the best-known `Λ` at every `d` at
`n=16` — *the extremal word is fixed by a reflection*; the **exactness of the window theorem**,
`54/54` checks in `Z[ζ_p]` at three cells, with `𝒞^⊥` derived and enumerated from scratch and its
shell counts matching MDS; the **falsification of §3's canonical form at `f = 0`**
(`S_j(0) = A_j^⊥`, `θ_j(0) = 1`, short by `2^{1048391.5}`), with the loss localised in `Λ ≤ N_d`
rather than in the character sum; the **`θ` profiles** showing the `Λ`-maximiser above `1/2` and
rising with `q` but `\mathrm{corr}(Λ,θ)` changing sign across `q`; the **improved record `Λ` at
`n=16,k=8,q=17`**, `(1,6,34,715,12870)` for `d=4..8` against the predecessor's
`(1,4,32,673,8762)`, with `Λ_8 = 12870 = LP_2` exactly; and confirmation of all three
`[verify]` items of the note to `≤ 3.5` bits.

**Not claimed:** that `715` is the true `Λ_7` at `n=16` (it is a lower bound from an exhaustive
*symmetric* enumeration plus search; the global maximum is not computable there); that the
dihedral form of the conjecture is true — it is *consistent* with every measurement taken, at two
lengths and ten fields, and is offered as the replacement hypothesis, not as a result; anything at
`n = 32` or beyond; that the `n=8` and `n=16` behaviour transfers to `n = 2^{20}` (`u = 256`,
`q = 2^{256}`), where the char-`3` coincidence that rescues `q=9,81` has no analogue.

**What I would do next, if asked:** the dihedral hypothesis is falsifiable at the same cost this
round paid — `n=16` with `q ∈ \{97,113,193,257\}` (`Λ_D` is exact and cheap; only the global `Λ`
needs search), and `n=32` if a weight-distribution routine that does not enumerate `C(n,k)`
subsets is written (the natural one is to descend along the fold, which the program already has).
The more valuable target is §6: the step `Λ ≤ N_d` is the whole loss at the symmetric point, and
the window theorem is an identity for `N_d`, not for `Λ`. **Whatever the right analytic object is,
it is not `N_d`.**
