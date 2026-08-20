# PRIZE ROUND 433 — the kernel functional law (the kernel law is renormalization-closed), Block 3 = Arf, and the rates parametrized

**2026-08-20. Symbolic only.** Lenses this round: boolean algebra/lattice, computation, cellular
automata / linear recurrences, and the prize's rate menu `ρ = 2^{−τ}` parametrized. One central
new theorem (§1), which subsumes R432's pair law and closes `t = 2` in structure; one new digit
level pinned classically (§2, Arf); the rates put inside the machinery (§4–5). Statuses tagged.

---

## 1. The kernel functional law `[P]` — and the self-similarity of K1

For any `B ⊆ U` (a candidate kernel support of the Block-2 system), sum the move-form generators
and use the logarithmic derivative: `Σ_{c∈B} α_c/(1+α_cz) = D_B′(z)/D_B(z)` and
`E_{T̂}/D_B = E_{T̂∖B}`, so `Σ_{c∈B}Φ_C(α_c) = [z^{j−1}](E_{T̂∖B}·D_B′)`. In char 2 the formal
derivative keeps only odd elementary symmetric functions, `D_B′ = Σ_{i odd} e_i(B)z^{i−1}`. Hence:

> ### `Σ_{c∈B} Φ_C(α_c) ≡ Σ_{i odd} e_i(B)·e_{j−i}(T̂∖B) (mod 2)` — for every support `B`, every carry grade.

One line, mechanism = derivative (a move). Checks and corollaries:

- `|B| = 2`: `D_B′ = α₁+α₂` — **R432's pair law** verbatim.
- `B = U`: the right side is B14's selection rule `Σ e_i(U)·(paired window) = Ē_j` — the horizon —
  reproving **B35's universal kernel**.
- `|B| = 3` (at `t = 2`): `σ₁(B)e_{j−1}(T̂∖B) + σ₃(B)e_{j−3}(T̂∖B)`; every support size at `t = 2`
  is a closed form — see §3.

**The decisive structural fact:** the right side is *the family condition itself* with `(U, P)`
replaced by `(B, T̂∖B)` — compare B14: `e_j(T) = Σ_{i odd} e_i(U)·(window of the paired part)`.
So:

> ### **`B` is a kernel support ⟺ the configuration "with only `B` unpaired" is family-degenerate.** The kernel law at carry grade `t` reduces to family-type vanishing at carry grades `< t` (plus depth): **K1 is renormalization-closed.**

Proposed induction (lexicographic in `(n, t)`): a kernel support `B ⊊ U` is a smaller-grade
family degeneracy — by induction structured (deep pairing / fold symmetry); `B = U` is the
universal symmetry; the base `t = 1` is B34. What is *not* yet done: the quantitative depth
bookkeeping (the `ord` thresholds at each step must compose down the induction). Status:
**[P-route]** — the loop is closed in structure, open in bookkeeping. This supersedes the "peel
the deepest pair" route of R432 (which is now the inner step of this induction).

## 2. Block 3 is classical: alternating forms and Arf `[P for the form; classical input]`

From the move expansion B33, mod 8 (with `E_c = e_{j−1}(T̂∖c)`, `E_{cc′} = e_{j−2}(T̂∖{c,c′})`,
all `δ_c ∈ {0,1} ⊂ ℤ` so the linear part carries no boolean cross-terms):

> `e_j(T^δ) ≡ e_j(T̂) − 2Σ_c δ_c α_cE_c + 4Σ_{c<c′} δ_cδ_{c′}·α_cα_{c′}E_{cc′} (mod 8)`.

Given Blocks 1–2, the mod-8 refinement is an **affine-quadratic condition over `𝔽₂`** whose
quadratic part is *alternating* (no diagonal — `W` is a set) with Gram matrix
`G_{cc′} = α_cα_{c′}·e_{j−2}(T̂∖{c,c′})` — **the pair-law invariants are the Hessian**. Solution
counts of alternating-quadratic affine systems over `𝔽₂` are completely classical: symplectic
rank plus the **Arf invariant**. So:

> The census at digit depth 3 = (horizon count) × 2^{−rank(Block 2)} × (Arf-determined factor of
> `G` restricted to the Block-2 kernel).

Two consequences. (i) **The safety direction may truncate**: deeper blocks only cut, so an upper
bound needs only Blocks 1–3 = MacWilliams (horizon) + rank (kernel law) + Arf — a finite,
classical, identity-only program, passing every vacuity gate. (ii) The jet hierarchy has a name:
digit depth `r` conditions are degree-`(r−1)` boolean forms — **Reed–Muller order `r−1`**; RM(1)
= the kernel law, RM(2) = Arf/Witt — exactly the orders where `𝔽₂` weight theory is complete.

## 3. `t = 2` closed `[P; classification write-out owed]`

Via §1, every support size at `t = 2` has a closed kernel condition (all mod 2):

| `B` | condition |
|---|---|
| `{c}` | `α_c(q_J + q_{J−1}e₂(U∖c)) = 0` |
| `{c,c′}` | `(α_c+α_{c′})·(q_J + α_{c″}α_{c‴}q_{J−1}) = 0` (the *other* pair's product) |
| `|B|=3` | `σ₁(B)(q_J + q_{J−1}e₂(U∖B∪…)) + σ₃(B)·q_{J−1}·(…) = 0` — from §1 directly |
| `B = U` | the horizon (universal element) |

The pair case was verified against R431 §7's direct `p₁/p₃` computation — all `(α+α′)`-terms
cancel, leaving `q_J + α₃α₄q_{J−1}`: **the `q_{J−1} ≠ 0` subcase that R431 left open is no longer
blocked**; each condition is an `ord`-reading in `𝔽₂[u]/(u^h)` (B36), and each vanishing names a
structure (deep pair, or the doubly-deleted configuration itself nearly degenerate = deeper
stratum). The full classification is mechanical; write-out owed, no new mechanism needed. B37 is
superseded in method (its leading case is the row `{c,c′}` with `q_{J−1} = 0`).

## 4. The rates, parametrized: the anatomy of `m` `[P]`

At rate `ρ = 2^{−τ}` and rung `a = 2^b` (with `a < 2^{k−τ}`):

> `m = 2^k − 2^{k−τ} − 2^b` has binary `(1^{τ−1})\,0\,(1^{k−τ−b−1})\,(0^b)` — two runs of ones
> separated by a single zero (the **wall**, at bit `k−τ` = the rate's own position), with `b`
> trailing zeros (the rung's own position).

The digital theorem parametrized (B10 + Lucas): `ℱ_j` survives only if `bits(j) ⊄ bits(m)`, i.e.

> **survivor law:** `j ≢ 0 (mod 2^b)`, **or** `bit_{k−τ}(j) = 1` (the wall), at every menu rate.

At `(τ,b) = (1,1)` this is "`j` odd" — the rate-`1/2` kill. The kill fraction is
`≈ 1/(4(1−ρ))·(…)` — weaker at lower rates, and the clean odd/even dichotomy is special to
`ρ = 1/2`: at rung `2^b` the parity roles are played by residues mod `2^b` (the grading is by the
level-`b` carry, consistent with B24/B31 — the level shift, not a new mechanism).

**The index is a program `[P-observation]`.** At rate 1/2 the descent `j ↦ (j−1)/2` reads `j`'s
binary LSB-first: a trailing `1` = descend, a `0` = halt. The number of trailing ones of `j` is
the pencil's descent depth — reproducing the trichotomy (`j ≡ 1 mod 4` halts after one step =
pinned/torsion; `j ≡ 3 mod 4` continues = free; the crystal `j* = 1⋯1` runs the longest program).
The pencil taxonomy is the halting profile of one machine.

## 5. The menu inside the machinery `[P/O]`

- **C12 rescope `[P]`.** The collapse (`ε_pg = ε_ca`, pigeonhole `C(n,s) < |𝔽|`) fails below rate
  `1/2` — but **neither grand challenge needs it**: `Bad = im(cert)` (A7) and the census budget
  (C7) are rate-free. What lower rates actually need is the *intermediate-rung* machinery below.
  Rate `1/2` remains the unique rate where pg = ca collapses and where the Lucas kill is the
  clean odd/even split; it is not the unique rate the census machinery addresses.
- **Non-dyadic rungs = the banded category `[P-form]`.** At rung `a` the witness system is a
  width-`(a−1)` window `e_j = ⋯ = e_{j+a−2} = 0` (B6): consecutive indices alternate parity, so
  on the height-1 antipodal stratum the odd-index conditions are free and the even-index ones
  descend (B17/B31) — the intermediate rungs telescope into level-down banded systems. The menu's
  lower rates are inside the same machinery; nothing new is needed *in kind*.
- **The dyadic-top conjecture `[O, named]`.** C8's bracket resolves at its dyadic top:
  `a* = ` least `2^b` with `C(n/2^b, m/2^b) ≤ 2^A`. Hand arithmetic at the menu (`κ = 128`,
  `A = 127`): rungs `{2, 4, 8, 8}` at rates `{1/2, 1/4, 1/8, 1/16}` — all bracket tops. Missing
  input, now named: **the intermediate-rung attack** — every non-dyadic `a` in the bracket must
  be attacked (descended ladders / banded images); open, and the natural first target of the
  multi-rate half.

## 6. Computation lens: linear complexity `[I]`

Over `𝔽₂`, a width-`ω` banded vanishing `[z^j](qE_T) = 0` says the coefficient stream of `E_T`
satisfies a linear recurrence with characteristic `q` locally at `j`: **the banded category is
the theory of local linear complexity of locator streams.** Antipodal ⟺ `Ē` is a perfect square
(char 2) ⟺ the carry grade is the distance-to-square. Berlekamp–Massey = extended Euclid in
`𝔽₂[z]` is the mechanism-grade tool (a Euclidean step is a move), and Niederreiter's exact
enumeration of linear-complexity profiles is a candidate exact census instrument: the kernel law
predicts *locator streams have generic complexity profiles except on fold strata*. Unexplored;
banked as a route, not a claim.

## 7. Owed

(i) Write out §3's classification (ord-readings per row, at general `t` via §1's induction);
(ii) the depth bookkeeping of §1's renormalization induction — this is now **the** open item of
K1's linear part; (iii) Arf data of `G` on the Block-2 kernel for the strata (does the Arf factor
ever *increase* a stratum count? if never, the truncation at Block 2 is already safe);
(iv) machine checks when experiments resume: the functional law at random `(C, B)`, the `t = 2`
table at `n = 16, 32`, the dyadic-top conjecture's intermediate-rung attacks at `n = 512, ρ = 1/4`.

## Fences

§1 is proved (one line, mechanism named); its induction is a route with the depth bookkeeping
open — do not quote "K1 closed". §2's form is derived; the Arf classification is classical input.
§3's table rows are derived; the classification write-out is owed. §4–5 are elementary and
checked by hand arithmetic; the dyadic-top conjecture is `[O]`. §6 is a framing. **The prize is
not proved.**
