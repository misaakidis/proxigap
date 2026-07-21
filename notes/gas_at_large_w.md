# The gas at large w: reductions, the BCH reformulation, and an honest per-p verdict

*2026-07-21. Attacks the one open piece after the char-0 classification (`char0_general_mw.md`,
commit 8dbc6c8): `Λ_max ~ max(Λ_0, gas)` with `Λ_0≤2^{1/γ}` proved and `O(1)` at constant gap; the
**gas** is the mod-`p` collisions that are NOT `μ_{d_0}`-coset exchanges. Target: gas `≤ poly(n)`.
Jobs (a)/(b)/(c) verified exactly; the gas measured directly at `w=Θ(n)`. Scripts:
`experiments/gas_at_large_w.py`, `gas_window_n32.py`. **Adversarial standard enforced: no average is
allowed to masquerade as a worst case; every count below is per-`p`.**

Notation. `M,M'\subseteq\mu_n`, `|M|=|M'|=m`, `\sigma_M=\prod_{a\in M}(X-a)\mid X^n-1`. They collide at
`p` iff `\deg(\sigma_M-\sigma_{M'})<k=m-w`, i.e. equal top `w` elementary symmetric functions mod `p`.
`d_0` = least power of `2` exceeding `w` (so `w<d_0\le2w`), `\gamma=1-\delta-\rho=w/n` the gap.

---

## 0. Verdict

- **(a),(b) hold exactly** (proofs below): every collision reduces to a pair of **disjoint**
  `s`-subsets agreeing in their top `w` symmetric functions, and **`s\ge w+1`** is forced.
- **(c) + a clean reformulation.** A collision is `\delta=\mathbf1_A-\mathbf1_B\in\{-1,0,1\}^{\mathbb
  Z/n}`, `|\mathrm{supp}\,\delta|=2s`, with the **mod-`p` DFT vanishing on the window**:
  `D(g^j)=0` for `j=0,\dots,w` where `D(X)=\sum_i\delta_iX^i` and `g` is a primitive `n`-th root mod
  `p`. So `D` is a multiple of `\prod_{j=0}^w(X-g^j)` — **the gas is exactly the set of low-weight
  codewords of the mod-`p` cyclic (BCH) code with `w+1` consecutive zeros, minus the
  `μ_{d_0}`-invariant ones** (which are the char-0 family `Λ_0`). This is a genuinely new, exact
  reformulation. Lit sweep on whether classical BCH weight theory bounds this ternary near-min
  count by `poly(n)`: [`lit_sweep28_BCH_ternary_near_min_weight.md`](lit_sweep28_BCH_ternary_near_min_weight.md)
  — **[NOT FOUND]** (wrong regime: extension-field / small-\(t\) / full alphabet).
- **Char-0 vacuity in the window is a theorem** (`char0_general_mw.md`): for `w<s<d_0` we have
  `d_0\nmid s`, so no `μ_{d_0}`-invariant `\delta` exists — **every window collision is a pure
  mod-`p` accident**.
- **Measured (per-`p`, `n=16`, all `w` up to `Θ(n)`): the gas is EMPTY at every prime `p\ge97`.** It is
  nonzero only at `p=17`, where the density parameter `A=\binom nm^2/p^w\gg1` (the degenerate, far-sub
  regime). This is a per-`p` observation — gas `=0` at each individual prime, not on average.
- **Honest per-`p` verdict on the proof.** The gas count is, per `p`,
  `\#\mathrm{gas}=\underbrace{\#\{\text{disjoint pairs}\}/p^w}_{\text{main, }\ll1\text{ at large }w}
  +\ \text{(character-sum error)}`. At `w=Θ(n)` the **main term is exponentially below `1`** — this is
  the qualitative gain the task anticipated (a factor `2^{\Theta(n\log n)}` of room, versus the single
  power of `n` fought over at `w=2`). **But the error term is the same character-sum/energy wall**, so
  a *proof* that the gas is small is **not** delivered by the reduction alone; it reduces to showing
  the error is `o(1+\text{main})`, which is a genuine analytic input. The gas is measured zero with
  exponential room, but that room is not yet a per-`p` theorem. I state exactly which range resists (§4).

---

## 1. Job (a): reduction to disjoint sets — verified

`g:=\gcd(\sigma_M,\sigma_{M'})`. Since both are squarefree products of distinct `(X-a)`,
`g=\sigma_{M\cap M'}`; write `\sigma_M=g\,u`, `\sigma_{M'}=g\,v` with `u=\sigma_{M\setminus M'}`,
`v=\sigma_{M'\setminus M}`, both monic of degree `s:=|M\setminus M'|=|M'\setminus M|` (equal because
`|M|=|M'|`). Then
```
    \sigma_M-\sigma_{M'}=g\,(u-v),\qquad \deg g=m-s,
    \quad\Rightarrow\quad
    \deg(\sigma_M-\sigma_{M'})<k=m-w \iff \deg(u-v)<s-w.
```
So `M,M'` collide iff the **disjoint** `s`-sets `A:=M\setminus M'`, `B:=M'\setminus M` collide, i.e.
`u,v` (monic, degree `s`, coprime) agree in their top `w` coefficients. ∎ **Verified**: in every
`n=16` fibre the collision decomposition by `s=|A\setminus B|` matches this exactly.

## 2. Job (b): `s\ge w+1` forced — verified

If `s\le w`: `u,v` are monic of degree `s` and agree in the top `w\ge s` coefficients, hence in **all**
`s` coefficients, so `u=v`; but `A,B` are disjoint so `u,v` are coprime and can be equal only if both
are `1` (`s=0`). Contradiction. Hence `s\ge w+1`. ∎ This is exactly the corpus's
`|M\setminus M'|\ge w+1`. (In the DFT language of §3 it is the BCH bound `|\mathrm{supp}\,\delta|=2s\ge
w+2`, sharpened by the monic/coprime structure to `s\ge w+1`.) **Verified**: no collision at `n=16`
ever has `s\le w`.

## 3. Job (c): the window, and the BCH reformulation

By Newton's identities (char `>w`, and `p>w` throughout the prize regime), equal top-`w` symmetric
functions ⇔ equal top-`w` **power sums**, i.e. `\sum_{i\in A}g^{ij}=\sum_{i\in B}g^{ij}` for
`1\le j\le w`, and `|A|=|B|` for `j=0`. With `\delta=\mathbf1_A-\mathbf1_B` and
`D(X)=\sum_i\delta_iX^i`:
```
    \text{collision} \iff D(g^j)=0\ \ (j=0,\dots,w) \iff \Bigl(\prod_{j=0}^{w}(X-g^j)\Bigr)\ \Big|\ D(X),
    \qquad \delta\in\{-1,0,1\}^{n},\ |\mathrm{supp}\,\delta|=2s .
```
> **The gas is the set of weight-`2s`, `\{-1,0,1\}`-valued codewords of the mod-`p` cyclic code
> `\mathcal C=\{D:\deg<n,\ D(g^j)=0,\ j=0..w\}`, that are NOT `μ_{d_0}`-invariant.**

Over `\mathbb C` (replace `g` by `\zeta`), `char0_general_mw.md` Thm 1 says **all** such codewords are
`μ_{d_0}`-invariant, so `Λ_0` = the invariant codewords and the gas is exactly the *extra* codewords
that appear only mod `p`. In the **window `w<s<d_0`**, `d_0\nmid s`, so there are **no** invariant
codewords of weight `2s` — the char-0 count is `0`, and every window collision is a pure accident
(`Λ_0` contributes nothing there). This pins the pure-accident window to `w<s\le 2w-1`.

**How many pairs live in the window (per-`p`)?** By orthogonality,
```
    \#\{\text{disjoint }A,B\ (\text{size }s):\ e_j(A)=e_j(B),\ j\le w\}
    = \frac1{p^{w}}\sum_{t\in\mathbb F_p^{w}} \Bigl|\sum_{A}\ep\!\bigl(\textstyle\sum_j t_j e_j(A)\bigr)\Bigr|^2_{\text{disj}} .
```
The `t=0` term is `\#\{\text{disjoint pairs}\}/p^{w}\approx \binom ns^2/(2p^{w})`. At critical density
`p\asymp n^2` and `s=\Theta(w)=\Theta(n)`,
```
    \frac{\binom ns^2}{p^{w}} \approx \frac{2^{2nH(s/n)}}{2^{\,w\cdot 2\log_2 n}}
    = 2^{\,2nH(s/n)-2\gamma n\log_2 n}\ \longrightarrow\ 0 \quad\text{super-exponentially}
```
(since `H(s/n)=O(1)` while `\gamma\log_2 n\to\infty`). **So the main term is exponentially below the
target — the gas has exponential room, not the single power of `n` that made `w=2` borderline.**

## 4. Job (2): measurement, and the honest per-`p` status

**`n=16`, exhaustive over all `\binom{16}{m}` subsets, exact `\mathbb F_p` symmetric functions
(`gas_at_large_w.py`).** `\#gas` = collision pairs that are not `μ_{d_0}`-coset exchanges:

| (m,w) | d₀ | `\#gas`, `p=17` (A≫1) | `\#gas`, every `p\in\{97,\dots,1153\}` | char-0 `Λ_0` (all `p`) |
|---|---|---|---|---|
| (8,4) | 8 | 240 (at s=6, in window) | **0** | 1 |
| (8,5) | 8 | 0 | **0** | 1 |
| (8,6) | 8 | 0 | **0** | 1 |
| (6,3) | 4 | 4312 (s=4,5,6) | **0** | 168 |
| (6,4) | 8 | 40 (s=6, in window) | **0** | 0 |
| (10,5) | 8 | 0 | **0** | 0 |
| (10,6) | 8 | 0 | **0** | 0 |

Here `w` ranges up to `6=0.375\,n` (genuinely `Θ(n)`), `m` up to `10`. **The gas is identically zero
at every prime `p\ge97`** — including the window cases `(8,4)` and `(6,4)` where char-0 forbids any
structured collision. It is nonzero only at `p=17`, where `A=\binom nm^2/p^w` is `\ge10^{2}`
(degenerate: `p` far below `\binom nm`). This is **per-`p`** (gas`=0` at each prime separately), not an
averaged statement.

**`n=32` window confirmation (`gas_window_n32.py`), critical density:** every window case is empty.

| n | w | d₀ | s (window) | p | ρ | #s-subsets | GAS |
|---|---|---|---|---|---|---|---|
| 32 | 5 | 8 | 6 | 1153 | 0.942 | 906 192 | **0** |
| 32 | 5 | 8 | 7 | 1153 | 0.942 | 3 365 856 | **0** |
| 32 | 6 | 8 | 7 | 1153 | 0.942 | 3 365 856 | **0** |
| 32 | 5 | 8 | 6 | 2113 | 0.696 | 906 192 | **0** |
| 32 | 6 | 8 | 7 | 2113 | 0.696 | 3 365 856 | **0** |

So at both `n=16` (exhaustive, all `s`) and `n=32` (window `s`), the accident window carries **no gas
at critical density**, per-`p`.

**Why this is not yet a proof (adversarial).** The per-`p` count is `\text{main}+\text{error}`
(§3). The main term is `\ll1` with exponential room. The error `p^{-w}\sum_{t\ne0}|\dots|^2` is
governed by the second moment `\sum_z(\text{fibre})^2` of the top-`w` symmetric map — the **same
character-sum/energy object** that is the analytic wall everywhere in this programme. So:
```
    \#\mathrm{gas}=0 \iff \text{error} < 1-\text{main},
```
and while the RHS is `\approx1` (exponential room), bounding the error per-`p` needs the very
equidistribution input that is open. The reduction therefore **does not escape the wall** — but it
reframes the requirement favorably: at `w=2` one needed the error beaten to a single power; at
`w=Θ(n)` one needs only `\text{error}<1`, an exponentially weaker demand, and the truth (measured)
satisfies it with room.

## 5. Which range resists, and precisely why

- **Window `w<s<d_0` (`s\le 2w-1`):** char-0 vacuity is a theorem, main term is `\ll1`; a per-`p`
  proof of `\#gas=0` (or `\le`poly) reduces to `\text{error}<1`, i.e. to a per-`p` bound on the
  weight-`2s` codeword count of the mod-`p` BCH code `\mathcal C`. **Not proved**; this is the sharpest
  open sub-problem, and it is a low-weight-codeword count for a concrete cyclic code — a coding-theory
  question (Wilson / Krasikov–Litsyn / MacWilliams-transform bounds on low-weight BCH codewords) that
  the corpus has **not** swept. **Recommended next step:** check whether known bounds on the number of
  minimum-and-near-minimum weight codewords of narrow-sense BCH codes give the per-`p` window bound.
- **Large-`s` gas (`s\ge d_0`):** here `μ_{d_0}`-invariant codewords exist (they are `Λ_0`), and the
  gas is the *non-invariant* weight-`2s` codewords. This is the bulk of the list and is per-`p`
  equivalent to `Λ_{\max}-Λ_0` — i.e. it **is** the interior-band list-size problem with the char-0
  part peeled off, and it inherits the full analytic wall. The reduction does not simplify this range;
  it only cleanly separates it from the window.

## 6. Ledger

| item | tag |
|---|---|
| (a) reduction to disjoint `s`-sets, `\deg(u-v)<s-w` | **[THM, verified]** |
| (b) `s\ge w+1` forced | **[THM, verified]** — `=|M\setminus M'|\ge w+1` |
| (c) window `w<s<d_0` is pure-accident (char-0 vacuous) | **[THM]** — from `char0_general_mw.md` |
| **gas = non-`μ_{d_0}`-invariant low-weight codewords of the mod-`p` BCH code `\mathcal C`** | **[THM, reformulation]** — new |
| main term `\binom ns^2/p^w\ll1` at `w=Θ(n)` (exponential room) | **[THM, computation]** |
| gas `=0` per-`p` for all `p\ge97` at `n=16` (all `s`) and `n=32` (window `s`), `w` up to `Θ(n)` | **[MEASURED, per-`p`]** |
| a per-`p` bound on the gas | **[OPEN]** — reduces to `\text{error}<1`, the same character-sum wall (but exponentially weaker demand than at `w=2`) |
| low-weight-codeword bounds for narrow-sense BCH → the window | **[NOT SWEPT]** — recommended |

**Honest scope.** (a),(b),(c) and the BCH reformulation are proved; the main-term smallness is an exact
computation. The emptiness of the gas is **measured** (exhaustive `n=16`, `+` an `n=32` window scan),
per-`p`, and it is genuinely `w=Θ(n)` at these sizes — but `n=16,32` cannot be a theorem, and the
adversarial point stands: the per-`p` bound is not proved, it reduces to a character-sum error being
`<1`. What is new and worth banking: the gas is *exactly* a low-weight BCH-codeword count (a clean,
literature-adjacent object), the required error bound is exponentially weaker than at `w=2`, and the
measured truth meets it with exponential room — so the large-`w` end is the **most promising** place to
finally beat the wall, via coding-theory codeword counts rather than exponential-sum cancellation.

*Artifacts:* `experiments/gas_at_large_w.py` (exhaustive `n=16`), `experiments/gas_window_n32.py`
(window scan). Companions: `char0_general_mw.md` (the char-0 classification and `Λ_0\le2^{1/\gamma}`),
`CharZeroVacuity.lean`, `ConverseBase.lean`.
