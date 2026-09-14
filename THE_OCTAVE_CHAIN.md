# THE OCTAVE CHAIN

*An autonomous working session's own chain, log and findings. Started 2026-09-11 on branch
`claude/prize-autonomous-20260911`. Not merged to `main`.*

**Standing rules for this document.**
1. **Trust nothing in the repository without re-deriving or re-measuring it.** Much of the corpus is
   superseded, some is retracted in place, and at least three top-level documents are stale enough to
   have produced wrong answers in the session that started this file.
2. **Mechanisms, not censuses.** A count is admissible as confirmation of a closed form, never as a
   step. If a statement needs a case split, it is the wrong statement.
3. Every claim here carries `[P]` proved / `[T]` proved + machine-asserted / `[M]` measured /
   `[D]` derived reading / `[X]` retracted, and every section ends honestly.
4. **The prize is not proved.**

---

## 1. The chain as it now stands

Notation throughout: `h = 2^k ≥ 4`, conductor `2h`, `ζ = ζ_{2h}`, `𝔭 = (1−ζ)`, `v(2) = h`.
`V_d = [0,h) ∖ {0,d}` the wall pair; a **section** `T` chooses one lift `s_c ∈ {ζ^c, −ζ^c}` per class,
with **flip set** `F ⊆ V_d`; the **ground** is the section with `F = ∅`. `a = v₂d`, `b = v₂(j+1)`.

### L1 — the octave gap `[P]` (new, 2026-09-11)

> **Lemma.** For every `h`, every wall, every layer and every section,
> `v\big(e_j(T) − e_j(V_d)\big) ≥ h`.
> Hence **if `v(e_j(V_d)) < h` then `v(e_j(T)) = v(e_j(V_d))` for every section at once.**

*Proof.* Write `s_c = ε_cζ^c`, `ε_c = 1 − 2f_c` with `f_c ∈ {0,1}` the flip indicator. Then
`∏_{c∈S}(1−2f_c) = Σ_{G ⊆ S∩F}(−2)^{|G|}`, so
$$e_j(T) \;=\; \sum_{t≥0}(−2)^t\!\!\sum_{\substack{G⊆F\\|G|=t}}\!\!ζ^{σ(G)}\,e_{j−t}(V_d∖G).$$
The `t = 0` term is the ground. Every `t ≥ 1` term is `2^t` times an algebraic integer, so has
`v ≥ t·h ≥ h`. The ultrametric does the rest. ∎

*Reading.* **A flip costs exactly one octave.** The phases are invisible to any record that is
shallower than `v(2) = h`. This is the general form of the argument used ad hoc at §114(c), §125(b)
and §126(c); stated once, it needs no hypothesis on the flip records at all.

### L2 — the ground law `[P]` (§113(b),(c); re-verified here)

> `v(e_j(V_d)) = 2^a(2^b − 1)` whenever `a + b ≤ k`.

§113 decomposes the ground as `e_j(V_d) = Σ_{r≤j}\mathbf 1_{⟨r⟩}[j+1−r]_{ζ^d}` with every term's
valuation explicit, `\mathrm{val}(r) = [r>0](h − 2^{v₂r}) + 2^a(2^{v₂(j+1−r)} − 1)`. The `r = 0`
term — the **crystal** — has valuation `2^a(2^b−1) = 2^{a+b} − 2^a`, and:

- `a + b ≤ k−1`: crystal `< h/2 ≤ \mathrm{val}(r)` for all `r ≥ 1`. Unique minimum.
- `a + b = k`: crystal `= h − 2^a < h − 1`; every odd `r` gives `u^{h−1}`, every even `r` gives
  `≥ h`. **Still the unique minimum.**
- `a + b ≥ k+1`: `[j+1]_{ζ^d} = (1−ζ^{d(j+1)})/(1−ζ^d) = 0` exactly, because `2h \mid d(j+1)`. The
  crystal is *gone*.

### T1 — THE OCTAVE THEOREM `[P]`+`[T]` (new, 2026-09-11)

> **Theorem.** For every `h = 2^k ≥ 4`, every wall `V_d`, every section `T` and every layer `j`,
> $$\boxed{\;2h \nmid d(j+1)\quad\Longrightarrow\quad v(e_j(T)) \;=\; 2^{v₂d}\big(2^{v₂(j+1)}−1\big)\;}$$
> independent of the section. In particular `e_j(T) ≠ 0` there.

*Proof.* `2h ∤ d(j+1)` is `a + b ≤ k`. By L2 the ground has valuation `2^a(2^b−1) = 2^{a+b} − 2^a
≤ 2^k − 2^a = h − 2^a < h`. By L1 every section shares it. ∎

**One divisibility condition, one formula, no case split, no census, and the `2^{h−2}` sections never
appear in the argument.**

Verified: octave gap `0` bad in `3\,759\,728` checks, ground law `0` in `4\,900`, theorem `0` in
`3\,180\,768`, through `h = 64`, sections **exhaustive at `h = 8` and `h = 16`**
(`explore190.py`); harness `experiments/ns1003co_octave.py` is the under-a-minute witness.

### L1″ — the flip ladder's leading digits `[P]`+`[T]` (new, 2026-09-11)

L1 is crude: it only says `≥ h`. The expansion's leading digits are exactly computable, at every
order, and they do not see the flip positions at all.

> **Lemma.** For every `t ≥ 1`, the order-`t` term of the flip expansion satisfies
> $$v(\text{term}_t) = t\,h \iff \binom{|F|}{t}\binom{h−2−t}{j−t} \text{ is odd},\qquad > t\,h \text{ otherwise.}$$

*Proof.* `v((−2)^t) = th`. Modulo `𝔭` every `ζ^c ≡ 1` and `|V_d∖G| = h−2−t`, so
`e_{j−t}(V_d∖G) ≡ \binom{h−2−t}{j−t}`, and there are `\binom{|F|}{t}` sets `G ⊆ F` of size `t`.
The inner sum is therefore `≡ \binom{|F|}{t}\binom{h−2−t}{j−t} \pmod 𝔭`. ∎

> **The positions of the flips never appear.** At the leading digit of every order, only the
> *number* of flips matters. That is precisely why §110–§111's position-dependent structure (the
> singles' span, rank `h/8+2`) first shows up at the **second** digit — it is invisible to the first.

**L1′, the case `t = 1`.** `h − 3 = 2^k − 3 = 1^{k−2}01` in binary, so bit `1` is clear and Lucas
gives `\binom{h−3}{j−1}` odd `⟺ j ≡ 1, 2 \pmod 4`. Hence
$$j ≡ 0, 3 \!\!\pmod 4: \; v(e_j(T) − e_j(V_d)) > h \text{ for \emph{every} section};\qquad
j ≡ 1, 2: \; = h \iff |F| \text{ odd}.$$

### T1′ — the extension, aimed at the open row `[P]`

> If `v(e_j(V_d)) ≤ h` **and** `j ≡ 0, 3 \pmod 4`, then `v(e_j(T)) = v(e_j(V_d))` for every section.

*Proof.* By L1′ the `t = 1` term has `v ≥ h+1`; every `t ≥ 2` term has `v ≥ 2h`. So the whole
perturbation exceeds `h ≥ v(\text{ground})`. Ultrametric. ∎

The open row of the mod-`4` law is `j ≡ 3 \pmod 4`, so **T1′ is aimed exactly at what T1 leaves.**
Its first application is the stratum `d = h/2`, `j ≡ 3 \pmod 8` (that is `b = 2`, `a+b = k+1`),
where `v(e_j(V_d)) = h`: re-measured here, not relayed, exactly `h` at `h = 8,…,256` on every such
layer. With T1′ every section of that stratum sits at `h`, hence is nonzero — **conditional on that
ground value, which is `[M]` (§114) and not proved.** Its proof is the second digit of an even
cancellation of `(j+1)/2` terms at `u^{h−1}`, i.e. the campaign's standing wall.

**Where the mechanism stops, honestly.** At `a+b ≥ k+2` the ground exceeds one octave and T1′'s
hypothesis fails. Beyond that the flips genuinely compete with the ground — §111's kernel is where
the depth-`1` and depth-`2` sections live — and no refinement of "the ground dominates" can work.

### L2′ — the half-circle ruler, derived; and the `b = 2` ground reduced `[P]`+`[T]`

From §91(b)'s `q`-Legendre valuation `v(p_t) = S(h) − S(t) − S(h−t)`, `S(n) = Σ_{i≤n}2^{v₂i}`, the
identity `S(h−t) = S(h) − h − S(t−1)` (for `0 < t < h`, because `v₂(h−r) = v₂(r)` for `0 < r < h`)
collapses it to
$$v(p_t) \;=\; h + S(t−1) − S(t) \;=\; h − 2^{v₂ t},$$
which is §125(b)'s transversal rigidity re-derived from the `q`-binomial side — an independent
cross-check of both. Verified for every `t ∈ [1,h)` at `h = 8…64`.

Now take the antipodal wall. `E_{V_{h/2}} = P_h/((1+X)(1+iX))` with `i = ζ^{h/2}`, and
`1/((1+X)(1+iX)) = Σ_m(−1)^mh_m(1,i)X^m` with `h_m(1,i) = (1−i^{m+1})/(1−i)` cycling
`1,\,1+i,\,i,\,0`. So `e_j(V_{h/2}) = Σ_{m≤j}(−1)^mh_m(1,i)\,p_{j−m}`, and for `j ≡ 3 \pmod 4`:

| `m \bmod 4` | `h_m(1,i)` | `j−m` | valuation |
|---|---|---|---|
| `0` | `1` | odd | `h−1` |
| `2` | `i` | odd | `h−1` |
| `1` | `1+i` | `≡ 2 \bmod 4` | `3h/2 − 2` |
| `3` | `0` | — | — |

The even-`m` terms are `(j+1)/2` in number — **even**, so they cancel at `h−1` — and since
`v(i−1) = h/2 ≥ 2`, every `h_m ≡ 1 \pmod{𝔭^2}`. Hence

> **`v(e_j(V_{h/2})) = h−1 + v\big(Σ_{t \text{ odd},\, t ≤ j} p_t\big) − (h−1)`**, i.e. the `b = 2`
> ground law "`= h`" is exactly `v\big(Σ_{t \text{ odd} ≤ j} p_t\big) = h`.

Verified at `h = 8…64` on every layer `j ≡ 3 \pmod 8`. **This is progress on the `[M]`:** the open
statement no longer mentions the wall, the section, or the corner. It is one fact about the
half-circle alone — *the odd half-circle records, summed up to any cutoff, land exactly one digit
below each of them.* Each `p_t` (`t` odd) sits at `h−1`; an even number of them cancel the leading
digit; the claim is that they never cancel the next one.

### L3 — the partial-sum law of the half circle `[T]`, conductor-independent (new)

The reduction above asks for one number. Measuring it across *all* odd cutoffs, not just the ones
`T1′` needs, gives a complete and **`h`-free** law. With `p_t` the half-circle records,
`N = (j+1)/2`, `e = v₂(N)`, and `D(j) := v\big(Σ_{t\text{ odd}≤j}p_t\big) − (h−1)`:

$$D \;=\; \begin{cases} 0 & e = 0\\ \mathbf{1} & e = 1\\ 2^{\,e+2} − 5 & e ≥ 2\end{cases}
\qquad (j < h−1;\ j = h−1 \text{ is the full sum } P_h(1)/2 \text{ and is separate}).$$

Exact on **every** odd `j < h−1` at `h = 8, 16, 32, 64, 128` — and note what is *not* there:
**`D` does not depend on `h`.** The partial sums of the odd half-circle records have a universal
depth profile, indexed only by the `2`-adic valuation of how many of them you have added.

`e = 1` is `v₂((j+1)/2) = 1`, i.e. `j ≡ 3 \pmod 8`, i.e. `b = v₂(j+1) = 2`. So:

> **The `b = 2` ground law — the one `[M]` T1′ rests on — is exactly the `e = 1` line of L3.**

Each `p_t` (`t` odd) sits at `h−1` by L2′; an even number of them cancel the leading digit; L3 says
that at `e = 1` they cancel *exactly one* digit and no more. That is the whole of the remaining
obligation for the stratum, and it now mentions neither the wall, nor the section, nor the corner,
nor the conductor.

### L4 — the assignment lemma `[P]`+`[T]`, and the checkerboard no-go `[P]`

A gap is a short LFSR, so `(TOE)` — the quantitative base of the whole `(O2ℤ)` descent — says the
Berlekamp–Massey **discrepancy never vanishes**: every Toeplitz minor `\det(e_{i−l}(S))` is
nonzero. Put the valuations in a cost matrix and this becomes an assignment problem.

> **Lemma (assignment).** Let `M` be square over `ℤ[ζ]` with `v(M_{r\ell}) = C_{r\ell}`, let
> `m = \min_σ Σ_r C_{r,σ(r)}` and `μ = \#\{σ : \mathrm{cost}(σ) = m\}`. Then
> `v(\det M) = m` if `μ` is **odd**, and `> m` if `μ` is **even**.

*Proof.* `\det M = Σ_σ \mathrm{sgn}(σ)∏_rM_{r,σ(r)}`; each term has valuation `\mathrm{cost}(σ)`.
The terms at `m` are `π^m·(\text{unit})` with `\mathrm{sgn}(σ) ≡ 1` and units `≡ 1 \pmod 𝔭`, so they
sum to `π^m(μ + O(𝔭))`; everything else is deeper. ∎ Verified `1116/1116`.

This is the campaign's entire mechanism restated with no ring in it: **every case ever proved is
`μ = 1`; every open case is `μ` even.** Now compute `μ`.

For an **odd** wall (`a = 0`) T1 applies at every layer, so the cost matrix is exactly the
**ruler–Toeplitz** matrix `C_{r\ell} = 2^{v₂(w+r−\ell+1)} − 1`, `n = q+1`.

> **Theorem (checkerboard).** `C_{r\ell} = 0 ⟺ r−\ell ≡ w \pmod 2`: the zero entries are one
> diagonal parity class. A zero-cost `σ` needs `σ(r) ≡ r−w \pmod 2` for all `r`, so it exists iff
> `nw` is even, and the optimal assignments are then exactly the parity-respecting bijections:
> $$μ \;=\; \lceil n/2\rceil!\,\lfloor n/2\rfloor!\,,$$
> **which is odd iff `n ≤ 2`.** Hence the assignment bound is tight **iff `q ≤ 1`**.

Verified: `0` mismatches in `280` `(q,w)` pairs, `q ≤ 7`; and when no zero assignment exists
(`w` odd, `n` odd) the multiplicity is still even throughout.

**The wall does not appear.** For a general `a` the entries are `2^a` times the same ruler matrix,
and minimum-cost assignment is scale-invariant — identical zero set, identical optima, identical
`μ`. So the theorem holds for *every* wall pair whose window T1 covers, not just odd `d`.

> **The no-go.** `(TOE)` is *invisible to the first-order ultrametric method for every `q ≥ 2`*, and
> for a purely combinatorial reason: the ruler matrix's zero set is a checkerboard, and permutations
> inside a checkerboard come factorially many — even past size two.

This is why §27(d)'s `(TOE)` was verified exhaustively and never proved: not for want of trying, but
because the only tool the campaign has (§118(a): the ultrametric is the only thing that has ever
proved a record nonzero) **provably cannot see it** beyond `q = 1`. It also dates the wall exactly:
`q = 0` is `(K1)`, `q = 1` is reachable, `q ≥ 2` is not — by this route.

### L5 — the rank-`2` theorem: the mod-`𝔭` shadow carries two bits, always `[P]`+`[T]`

The Reeds–Sloane question — *what is the shortest LFSR over `ℤ/2^k`?* — has, over a DVR, a complete
answer in the **elementary divisors** of the Toeplitz matrix: the rank over `R/𝔭^m` is
`\#\{i : d_i < m\}`, so the divisor profile is the linear-complexity profile for every modulus at
once. Computing it turns out to settle the first level completely.

> **Theorem.** For every wall pair, every section, every conductor and every **interior** Toeplitz
> window of any size `n`, the matrix mod `𝔭` is the checkerboard `M_{r\ell} ≡ [\,w+r−\ell \text{ even}\,]`,
> and
> $$\mathrm{rank}_{𝔽_2}(M \bmod 𝔭) \;=\; \min(2,n)\qquad\textbf{exactly.}$$

*Proof.* `𝔭 \mid 2`, so every lift `s_c ≡ 1` and `e_j(T) ≡ \binom{h−2}{j} \pmod 𝔭`. Since
`h−2 = 1^{k−1}0`, Lucas makes that odd exactly for `j` even (§28). So `M_{r\ell} ≡ [w+r−\ell` even`]`,
and
`[r−\ell ≡ w] = [r \text{ even}][\ell+w \text{ even}] + [r \text{ odd}][\ell+w \text{ odd}]`
is a sum of two rank-one matrices, independent for `n ≥ 2`. ∎ Verified on `9\,900` interior windows
at `h = 8, 16, 32`, `q ≤ 6`, every wall, sampled sections.

**Consequences.**

1. **Exactly two elementary divisors vanish; `n−2` are positive.** All of `(TOE)`'s content lives
   *strictly above the residue field*, for every window size.
2. **The shortest LFSR over `𝔽₂` has length `2`. Always.** Independent of the window size, the wall,
   the section and the conductor. Reeds–Sloane's first level is not merely weak — it is **constant**.
   Feeding it more data buys nothing.
3. This is §29(e)'s "the mod-`2` shadow is strictly weaker than the truth" made exact and
   quantitative: **the shadow of a Toeplitz window carries two bits and no more.**
4. It explains L4b from the other side. The assignment optimum has multiplicity
   `\lceil n/2\rceil!\lfloor n/2\rfloor!` *because* the mod-`𝔭` matrix is the checkerboard — the two
   no-gos are one fact seen twice, from the permanent side and from the rank side.

**Verdict on the Reeds–Sloane lead.** It does not cross the wall, and it locates it exactly, which is
worth more than it sounds: the campaign's standing description is *"the second digit is hard"*;
the correct statement is **"the first digit is provably empty, uniformly"**. Everything is the lift.

### L6 — the first non-empty level is section-free at even windows `[T]`

L5 empties level `0`. The next level is the first jump of the complexity profile, `d_3` — and
since `D_2 = 0` by L5, that is simply
$$d_3 \;=\; \min_{3×3\ \text{minors}} v(\det).$$
Measured over every window, every wall, and (at `h = 8`) **every** section:

| window | section-free? | wall-free? |
|---|---|---|
| `w` even | **`14/14`, `90/90`** | **`2/2`, `6/6`** |
| `w` odd | `6/7`, `70/75` | — |

> **At even windows the first jump depends only on `w` and `h` — not on the section, not on the
> wall.** At odd windows the section can enter.

The even-window values at `h = 16` are `12, 12, 8, 8, 12, 12` for `w = 2,…,12`: `3h/4` near the
ends, `h/2` in the middle, symmetric about the centre. At odd windows the value depends on `a`
(`a = 0`: `13, 15, 9, 15, 13`; `a = 1`: `14, 17, 10, 17, 14`; `a = 2`: `18, 16, 12, 16, 18`).

**The ladder so far, and where the sections first bite.**

| level | content | who it depends on |
|---|---|---|
| `0` (residue field) | **empty** — rank `2`, always (L5) | nobody |
| leading digit of the flip expansion | `\binom{|F|}{t}\binom{h−2−t}{j−t}` (L1″) | the flip **count**, never the positions |
| `1` (first jump `d_3`), `w` even | section-free and wall-free | `w`, `h` |
| `1`, `w` odd | wall enters; section can enter | `a`, and sometimes the section |

The `2^{h−2}` sections — the whole supposed difficulty — are **invisible until the odd windows of
the first non-empty level**. That is a much narrower place for a proof to have to work than "the
section cube".

### L7 — the flag law: how the section enters, completely `[T]`

L6 localised the section's influence to odd windows. At the **antipodal wall** `d = h/2` and the
middle odd window, the dependence is now completely described — and for the first time in this run
the law *includes* the section rather than proving it absent.

> **The flag law.** `d_3 = h + 2 + 2t` for `t = 0, 1, …, 2^{k−2}−1`, i.e. `d_3` runs over the
> arithmetic progression
> $$h+2,\; h+4,\; …,\; \tfrac{3h}{2}\qquad\text{(step exactly }2\text{)},$$
> and the flip words with `d_3 = h+2+2t` form an **affine subspace of codimension `t`**, so
> `\Pr[t] = 2^{−(t+1)}` under the uniform measure on sections.

| `h` | values observed | steps | fractions |
|---|---|---|---|
| `8` (exhaustive, all `2^6`) | `10, 12` | all `2` | `2^{−1}, 2^{−1}` |
| `16` (`1\,500` sections) | `18, 20, 22, 24` | all `2` | `2^{−0.95}, 2^{−1.93}, 2^{−3.08}, 2^{−3.31}` |
| `32` (`700` sections) | `34, 36, …, 48` | all `2` | `2^{−0.97}, 2^{−2.18}, 2^{−2.85}, 2^{−3.84}, 2^{−4.99}, 2^{−6.13}, 2^{−6.87}, 2^{−7.87}` |

Endpoints and length all match the closed form: `d_{\min} = h+2`, `d_{\max} = 3h/2`,
`\#\text{levels} = 2^{k−2}`.

**The first condition of the flag is identified** (L6's functional): the **parity of the flip count
on the odd classes**. It decides `d_3` outright at every wall except the antipodal one; at the
antipodal wall it cuts the first step of the flag and the remaining steps stratify what is left.
That functional is not new to the campaign — §110–§111 reach it from the singles' span, "writing
the odd flips in Galois coordinates `s = ±5^t`" — but this is an **independent route to it**, from
LFSR complexity rather than from the rung ladder.

**Why this matters for safety.** `d_3 ≤ 3h/2` **uniformly**: the first jump of the complexity
profile is *bounded*, with an explicit bound, over the whole section cube. Every ceiling this
campaign has ever wanted has that shape. It is one level and one wall, not `(TOE)` — but it is the
first time the section's contribution has been pinned to a closed form instead of being shown
irrelevant.

### L8 — `(TOE⁺)`: a sharp ceiling that would give `(TOE)` `[M]` (conjecture)

The boundedness route, stated as one inequality. `(TOE)` is `v(\det) < ∞`; the route is to prove
instead a **ceiling**, which the ultrametric no-gos of L4b/L5 do not block.

> **`(TOE⁺)` (conjecture).** Every Toeplitz minor of a wall-pair section satisfies
> $$v(\det) \;≤\; \tfrac{3h}{2}.$$

| `h` | `q=1` | `q=2` | `q=3` | minors | vanishing |
|---|---|---|---|---|---|
| `8` (**exhaustive**: all sections, all walls, all windows) | `0` | `12 = 3h/2` | `8` | `5\,376` | **`0`** |
| `16` (25 sections/wall) | `0` | `24 = 3h/2` | `24 = 3h/2` | `13\,500` | **`0`** |

**The bound is attained** at both conductors and both `q ≥ 2` — so it is sharp, not a loose
over-estimate. And `v(\det) ≤ 3h/2 < ∞` is exactly `(TOE)`.

**Why `3h/2` is believable.** It is not a new constant. §91(e) already has it: *"the standing wave
between two walls is the interference of two unit one-wall waves that agree to `3h/2 + 26` digits"*,
with `v(e_j(V)) = 106, 202, 394 = 3h/2 + 10` at `h = 64, 128, 256`. L7's flag has `d_{\max} = 3h/2`.
The excess-`1` ground is `3h/2 − 2^a`. **Four independent appearances of one and a half octaves.**
That suggests the proof, if there is one, comes from §96's wall-function / divided-difference
machinery, where `3h/2` is already the natural scale — not from the ultrametric.

**Scope, honestly.** `(TOE⁺)` is `[M]`: exhaustive only at `h = 8` and only for `q ≤ 3`. If proved
it gives `(TOE)` — which is row **S1c** of §4's chain, one open input of six. It does not give
`(K1)` (S1b), `(O2𝔭)` (S1e), the pencil census (S2), the named prime (S3), or the bookkeeping (S4).
**It is not a proof of the prize and must not be reported as one.**

### L9 — the Vandermonde is section-free `[P]`+`[T]`, and the §77 bialternant route is **not viable** `[X]`

*Attempted at the user's request: prove `(TOE⁺)` with §96's wall-function machinery. **It did not
work.** What the attempt produced is one lemma and one quantitative reason the route fails.*

**The route.** §96(a) makes every record a Newton divided difference of one polynomial `G_m`;
§77 identifies the Toeplitz minor as a rectangular Schur function `s_λ(ζ^S)`. The bialternant
formula `s_λ = a_{λ+δ}/a_δ` then gives
$$v(\det) \;=\; v(a_{λ+δ}) \;−\; v(a_δ),\qquad a_δ = \prod_{i<j}(s_i−s_j).$$

**L9, the lemma `[P]`.** For any section `s_c = ε_cζ^c` of a wall pair,
$$v(s_i − s_j) \;=\; 2^{v_2(c_i−c_j)}\qquad\text{independently of the signs.}$$
*Proof.* Equal signs give `ε(ζ^{c_i}−ζ^{c_j})`. Opposite signs give `ε(ζ^{c_i}−ζ^{c_j+h})`, and
`v_2(c_i−c_j−h) = v_2(c_i−c_j)` because `0 < |c_i−c_j| < h` forces `v_2(c_i−c_j) < k = v_2(h)`.
Either way `v = 2^{v_2(c_i−c_j)}`. ∎ Exact on `44\,865` pairs at `h = 8, 16, 32`.

Summing, with `S(n) = Σ_{i≤n}2^{v_2i}` and `Σ_{m<h}(h−m)2^{v_2m} = kh^2/4`:
$$\boxed{\;v(a_δ) \;=\; \frac{k\,h\,(h−4)}{4} \;+\; 2^{v_2d}\;}$$
exact for **every** wall at `h = 8,…,512`. **The Vandermonde — the bulk of the valuation — is
section-free**, and all section dependence of the minor sits in `a_{λ+δ}` alone.

**Why the route then fails `[X]`.** `v(a_δ) ∼ kh^2/4`, while the target is `3h/2`. So proving
`(TOE⁺)` this way requires bounding `v(a_{λ+δ})` to **relative precision `6/(k(h−4))`**:

| `h` | `v(a_δ)` | target `3h/2` | relative precision needed |
|---|---|---|---|
| `32` | `1\,120` | `48` | `4.3\%` |
| `128` | `27\,776` | `192` | `0.69\%` |
| `512` | `585\,216` | `768` | `0.13\%` |
| `1024` | `2\,611\,200` | `1\,536` | `0.059\%` |

The bialternant is structurally correct and numerically hopeless: it asks for an `O(h)` residue of
an `O(kh^2)` quantity, with the precision demand *shrinking* as `h` grows. **This route is closed.**
Recorded so it is not retried.

### L10 — the Merkle step **is** the Hirota equation `[P]`+`[T]` (new, 2026-09-11)

*Following the user's reading of the problem as a Merkle/FRI tree: build and verify at every
depth, prove the commitments survive to the next depth, induct. That tree exists, it is exact, and
it has a name.*

Write `P(X) = ∏_{c∈V_d}(1+s_cX) = Σ_m p_mX^m`, so `p_m = e_m(T)` is the record. The **depth-`q`
commitment at window `w`** is the Toeplitz minor
$$τ(q,w)\;:=\;\det\big(p_{w+j-i}\big)_{1\le i,j\le q},\qquad τ(0,w)=1,\ \ τ(1,w)=p_w,$$
which by Jacobi–Trudi is the rectangular Schur function `s_{(q^w)}(T)` of §77. `(TOE)` is exactly
*no `τ(q,w)` vanishes*.

**L10 `[P]`.** Desnanot–Jacobi applied to that Toeplitz matrix is, identically in `ℤ[ζ]`,
$$\boxed{\;τ(q,w)\,τ(q-2,w)\;=\;τ(q-1,w)^2\;-\;τ(q-1,w+1)\,τ(q-1,w-1).\;}$$
*Proof.* Deleting the first row and column, or the last row and column, each leaves a Toeplitz
matrix with the same symbol and window: `τ(q-1,w)` twice. Deleting the first row and the last
column shifts the window down by one, `τ(q-1,w-1)`; the last row and the first column shift it up,
`τ(q-1,w+1)`. The doubly-deleted interior is `τ(q-2,w)`. ∎

This is the discrete Toda lattice in Hirota bilinear form, and it is the user's Merkle tree made
literal: **the commitment at a node is determined by its two children at depth `q-1` together with
the sibling check at depth `q-2`.** The Merkle path from a leaf `p_w` to the root is the chain of
these steps; `(TOE)` is an induction on depth, not a census over sections.

Verified cell-by-cell in `ℤ[ζ_{2h}]` at `h = 8, 16, 32`, every wall in `{h/2, 1, 3}`, ground and
flipped sections, `q ≤ 5`: **876/876 exact** (`experiments/ns1003cq_hirota.py`).

### L11 — the `𝔽₂` obstruction: the tropical step is **never** faithful at a tie `[P]`+`[T]`

Put `A = τ(q-1,w)`, `B = τ(q-1,w+1)`, `C = τ(q-1,w-1)`. Taking valuations in L10,
$$v\big(τ(q,w)\big)+v\big(τ(q-2,w)\big)\;\ge\;\min\big(2v(A),\,v(B)+v(C)\big),$$
with equality when the minimum is **unique** — the ultradiscrete (tropical) Toda recursion. The
interesting case is the **tie** `2v(A) = v(B)+v(C)`.

**L11 `[P]`.** At a tie the leading digits *always* cancel. *Proof.* The residue field of
`𝔭 = (1−ζ)` is `𝔽₂`, whose only unit is `1`. Writing `A = 𝔭^{v(A)}α` etc., the leading residues of
`α²` and of `βγ` are both `1`. ∎

So there is **no genericity to appeal to**: the naive tropicalisation of the Merkle recursion fails
at every tie, always. Measured: **300/300 ties cancel**, no exceptions, at `h = 8, 16, 32`. This is
the precise sense in which the problem has walls — the wall is the residue field.

### L12 — the unit-depth law: squaring **doubles**, multiplication takes the **min** `[P]`+`[T]`

For a unit `u ≡ 1 \pmod 𝔭` define the **unit depth** `t(u) = v(u−1) ∈ ℕ ∪ \{∞\}`.

**L12 `[P]`.** At a tie, with `α,β,γ` the unit parts of `A,B,C`,
$$\boxed{\;v(A^2-BC)-2v(A)\;=\;\min\big(2\,t(α),\;t(β),\;t(γ)\big)\;}$$
whenever that minimum is attained once. *Proof.* `α²−1 = (α−1)(α+1)` and `α+1 = (α−1)+2` with
`v(2) = h`, so `v(α²−1) = 2t(α)` for `t(α) < h`; and
`βγ−1 = (β−1)+(γ−1)+(β−1)(γ−1)`, so `v(βγ−1) = \min(t(β),t(γ))` when those differ. Subtract. ∎

**Squaring doubles the depth; multiplication takes the minimum.** That is the Frobenius — *the
octave* — reappearing at every node of the Merkle tree, and it is the same doubling that L1 and T1
found at the leaves. Verified **300/300**.

Two consequences worth stating:

- The node **survives** (`τ(q,w) ≠ 0`, with a computed valuation) whenever the minimum is unique.
  It can only die if `t(α)=t(β)=t(γ)=∞`, i.e. `A`, `B`, `C` are all exact powers of `𝔭` — or if the
  minimum ties and the cancellation continues deeper.
- `2t(α)` is **even**. So an *odd* `\min(t(β),t(γ))` with `t(β) ≠ t(γ)` breaks the tie for free: a
  one-bit **parity gate** certifying that the commitment survives to the next depth.

### L13 — the symmetric centre: **square versus norm**, and why the parity gate never fires `[P]`+`[T]`

**Palindromy `[P]`.** Reversing `P` replaces the alphabet `\{s_c\}` by `\{s_c^{-1}\}` up to the unit
`e_n`, i.e. conjugates it; and `𝔭` is the unique prime over `2`, hence Galois-stable. Therefore
$$v\big(τ(q,N-w)\big)=v\big(τ(q,w)\big),\qquad t\big(τ(q,N-w)\big)=t\big(τ(q,w)\big).$$
The commitment field is a **palindrome**, and so is the unit-depth field.

**L13 `[T]`→`[P]`.** Hence at the centre `w = N/2` the two Hirota siblings are conjugate,
`C = \mathrm{unit}·\overline{B}`; at the antipodal wall `d = h/2` they are *exactly* conjugate.
The Merkle step there degenerates to
$$\boxed{\;τ(q,w)\,τ(q-2,w)\;=\;α^2-β\overline{β}\;=\;\textbf{square}\;-\;\textbf{norm}.\;}$$
So **the commitment dies at the centre iff a norm is a square** — iff `β/α` lies in the norm-one
subgroup of `ℚ(ζ_{2h})/ℚ(ζ_{2h})^+`, i.e. (Hilbert 90) iff `β/α = δ/\overline{δ}` for some `δ`.
*That is the sibling collision*, and it is the only way the Merkle induction can fail at the centre.

This also explains the parity gate's silence: palindromy forces `t(β) = t(γ)` at every tie, so the
minimum in L12 is attained twice and the odd-parity escape is structurally unavailable. **Measured:
the gate fires `0` of `20` ties** — not rarely, *never*. Sibling conjugacy verified **72/72** across
walls and sections, exactly conjugate **24/24** at the antipodal wall.

### L14 — the corner is a **table**, and T1 is **exactly sharp** `[P]`+`[T]` (new, 2026-09-11)

**T1 re-verified, section-free, at the ground: `5016` cells (`h = 8,16,32,64`, every wall `d`, every
layer `j`), `0` violations.**

**L14(a) `[T]`.** Inside the corner (`2h \mid d(j+1)`, i.e. `e := a+b-k ≥ 1`) the ground valuation
still depends **only on `(k,a,b)`** — not on `d` or `j` separately. Single-valued on **every** cell
tested, `20` cells to `h = 64` in the harness and `35` cells to `h = 128` in scratch. So the corner
does not destroy the parametric form; it replaces one formula by one table.

| `e` | `(k,a,b)` → `v` |
|---|---|
| `1` | `(3,2,2)→8` · `(4,3,2)→16` · `(4,2,3)→20` · `(5,4,2)→32` · `(5,3,3)→40` · `(5,2,4)→44` · `(6,5,2)→64` · `(6,4,3)→74` · `(6,3,4)→82` · `(6,2,5)→92` · `(7,6,2)→128` · `(7,5,3)→138` · `(7,3,5)→162` · `(7,4,4)→168` · `(7,2,6)→188` |
| `2` | `(4,3,3)→24` · `(5,4,3)→42` · `(5,3,4)→50` · `(6,5,3)→74` · `(6,4,4)→104` · `(6,3,5)→98` · `(7,…)→138,154,170,194` |
| `≥3` | `(5,4,4)→64` · `(6,5,4)→90` · `(6,4,5)→106` · `(6,5,5)→154` · `(7,6,6)→314` |

`v = 3h/2 − 2^a` fits **every** `e=1` cell at `k ≤ 5` and every `e=1` cell with `\min(a,b) = 2` at
`k = 6,7`, but fails at `(6,3,4)`, `(6,4,3)`, `(7,3,5)`, `(7,4,4)`, `(7,5,3)`. The closed form is
**open**; the single-valuedness is not.

**L14(b) — sharpness `[P]`.** Off the corner `a+b ≤ k`, so
$$v(e_j(V_d))\;=\;2^a(2^b-1)\;=\;2^{a+b}-2^a\;<\;2^{a+b}\;\le\;2^k\;=\;h,$$
**strictly below one octave** — which is exactly the range in which L1's octave gap forces every
section to share the ground valuation. And the measured corner **minimum is `v = h` exactly**, at
every `k` tested (`b = 2`, `a = k−1`). Therefore

> **T1 protects the off-corner region and not one step more.** The residual open set of `(K1)` on
> the wall-pair family is precisely the corner, and the obstruction there is precisely that the
> ground and the first flip term collide at depth `h`.

That is the sharp statement of *where* safety can fail, and it agrees to the digit with L1: the
octave gap is not a convenience of the proof, it is the exact extent of the protected zone.

### L15 — `(TOE)` is **FALSE** `[X]`: the parity-imbalance rectangle `[P]`+`[T]` (new, 2026-09-11)

*Full write-up: `notes/TOE_REFUTED_20260911.md`. Harness `experiments/ns1003cr_toe_refuted.py`, 3 s,
PASS. This refutes a named campaign hypothesis. It does **not** touch `(K1)`.*

§77 states `(TOE)`: for pair-free `S` (`|S| = m ≤ h`) and every `H` with `\deg H = q < m`,
`H(0) ≠ 0`, the product `E_S·H` has no `q+1` consecutive vanishing coefficients — equivalently
every Toeplitz minor `τ(Q,w) = \det(e_{w+j-i}(S))_{Q×Q}` with `Q = q+1 ≤ m` is nonzero. §77 notes
that `Q ≤ m` is *necessary* and takes it to be *sufficient*.

**L15 `[P]`.** Let `V = \mathrm{fold}(S) ⊂ ℤ/h`, `|V| = m`, and
`μ = \min(\#\{\text{even } c ∈ V\}, \#\{\text{odd } c ∈ V\})`. Then for **every** pair-free lift —
every section, every choice of signs —
$$\boxed{\;τ(Q,w)=0\quad\text{whenever}\quad μ < w \le m/2\ \text{ and }\ h-m+w \le Q \le h-w.\;}$$

*Proof.* The bialternant exponent set of `τ(Q,w) = s_{(Q^w)}` is
`\mathrm{top} = \{Q+m-1,…,Q+m-w\}` together with `\mathrm{bottom} = \{m-w-1,…,0\}`, and the
two-sided constraint on `Q` says exactly `\mathrm{top} ⊆ \mathrm{bottom}+h`. For `s_c = ε_cζ^c` with
`ε_c = ±1` and `h` **even**,
$$s_c^{\,e+h} = ε_c^{\,e+h}ζ^{c(e+h)} = ε_c^{\,e}ζ^{ce}(ζ^h)^c = (-1)^c s_c^{\,e},$$
so every top column is `D` applied to a bottom column, `D = \mathrm{diag}((-1)^{c_i})`, `D^2 = I`.
Splitting into `D`-eigencomponents, the `m` columns span at most
`\min(w,\dim^+)+\min(w,\dim^-)+(m-2w) < m` dimensions exactly when `w > μ`. Dependent columns,
vanishing alternant, nonvanishing Vandermonde. ∎

**The phases never enter** — `ε_c^h = 1` because `h` is even. This is the one place in the campaign
where the `2^{m}` sections are provably irrelevant.

**It refutes the conclusion, not just the criterion `[T]`.** The kernel of the singular Toeplitz
system yields `H` with `h_0 ≠ 0` **and** `h_q ≠ 0`, and the `q+1` consecutive vanishing coefficients
of `E_S·H` are exhibited: `13/13` cells at `h = 16, 32, 64`. There really are pair-free `S` and
polynomials `H` of degree `q < |S|` with `H(0) ≠ 0` for which `E_S·H` is lacunary at the forbidden
width.

**What survives.**
- **`(K1)` is untouched `[P]`.** `Q = 1` in the rectangle needs `w ≤ m-h+1`, forcing `m = h`, `w = 1`,
  `μ = 0`; but `m = h` means `V = ℤ/h`, whose split is `h/2 : h/2`. Contradiction.
- **Parity-balanced folds are untouched**, and that is *why the conjecture looked true*: every family
  the campaign ever closed is parity-balanced — `|U| = 128` at conductor `256` is `V = ℤ/128`, split
  `64:64`; odd-step AP folds alternate parity so `|\#\text{even}-\#\text{odd}| ≤ 1`; and the `n = 16`
  scans (`62\,704` and `138\,128` minors) stop at sizes `Q ≤ 4` while `m = 6` in `ℤ/8` forces `μ ≥ 2`,
  so the rectangle there starts at `Q = 5`. **No banked closed case is contradicted.**
- **The repaired hypothesis is the aliasing threshold `[M]`.** The exponents lie in `[0,Q+m-1]`, and
  two of them differ by `h` — all the proof uses — only if `Q+m-1 ≥ h`. So:
  > **`(TOE≤)`** *if `Q + m ≤ h` then `τ(Q,w) ≠ 0`, every pair-free `S`, every window.*

  Measured `6620` cells below the threshold, **`0` vanishing**; above it `44/19\,360` vanish.

  **This closes the "walls" question.** `ζ^h = -1` *is* the wall of the box. An exponent window of
  width `h` is exactly where the frequency support reaches the wall and aliases onto itself,
  `s_c^{e+h} = (-1)^cs_c^e`; the two `D`-eigenspaces are the even and odd classes of the fold, i.e.
  the two parities of the standing wave, and parity imbalance says one family is over-determined.
  **Safety is the statement that the window never reaches the wall**, and the prize's own rung
  (`a^* = 8193` against `h = 2^{19}`) is six orders of magnitude below it — the exposure is in the
  *descent's* base, at conductor `256`, where `Q+m > 128` is reachable.
- **It kills the route, not the conclusion `[D]`.** A failing minor produces a pair `(S,H)` with a
  `q+1` gap; for an actual safety violation `H` would have to be a real line's polynomial, not an
  arbitrary kernel vector. Nothing here shows that. The descent's *quantitative base* is false as
  stated; whether a line can realise such an `H` is open and is the natural next audit.

**What it costs `[D]`.** `(TOE)` is the general-line coverage of the safety half (NS1002 §27's
"quantitative base"; NS1003 §76(b)'s "the keystone's difficulty in Toeplitz form"). At the prize's
own range — conductor `256`, `h = 128`, pair-free `U` with `|U| ≤ 128` — the rectangle is non-empty
for essentially every parity-unbalanced `U` of size `≥ 65`. So the `S2` row loses one of its two
candidate owners; the survivor is the O026 pencil line (§123 → `(IB′)`), which does not route
through `(TOE)`.

### T2 — THE CORNER STRATUM `b = 2` CLOSES `[P]`+`[T]` (new, 2026-09-11)

*`(K1)` proved outright on a whole corner stratum, every section, every conductor. This makes T1′,
which was conditional on exactly this ground law, **unconditional**. Harness
`experiments/ns1003cs_corner_b2.py`, 15 s, PASS.*

**The shape of the argument.** Where the ground sits at depth exactly `h`, `(K1)` closes for free.
Expanding `ε_c = 1-2f_c`,
$$e_j(T)\;=\;\sum_{G\subseteq F}(-2)^{|G|}\,ζ^{σ(G)}\,e_{j-|G|}(V_d\setminus G),$$
and at a corner point (`4 \mid j+1`, so `j ≡ 3 \bmod 4`):
- `t = 0` — the ground, `v = h` (proved below);
- `t = 1` — `v ≥ h+1`, because mod `𝔭` the inner sum is `|F|·\binom{h-3}{j-1}` and `h-3 = 1^{k-2}01`
  has bit `1` clear, so Lucas makes `\binom{h-3}{j-1}` **even** for `j ≡ 3 \bmod 4` (L1′);
- `t ≥ 2` — `v ≥ 2h`, since each term carries `(-2)^t` and `v(2) = h`.

So `v(e_j(T)) = h` for **every** section. What was missing was a proof that the ground sits at `h`.

**The half-circle functional equation `[P]`.** Let `Φ(X) = ∏_{c<h}(1+ζ^cX)`. Shifting `c` by one
permutes the half circle and trades the factor `(1+X)` at `c = 0` for `(1-X)` at `c = h`, because
`ζ^h = -1`:
$$\boxed{\;Φ(ζX)\,(1+X)\;=\;Φ(X)\,(1-X).\;}$$
Coefficientwise `φ_t(ζ^t-1) = -φ_{t-1}(ζ^{t-1}+1)`, hence
`φ_t = (-1)^t∏_{s≤t}(ζ^{s-1}+1)/(ζ^s-1)` and the two telescoping valuation sums differ only in the
`s = 1` term, which contributes `v(2) = h`:
$$v(φ_t)\;=\;h-2^{v_2(t)} .$$
**That is L2′, proved in three lines** — it had been a measured law.

**The second digit alternates `[P]`.** For odd `t`, `v(φ_t) = h-1`; let `d_t ∈ 𝔽_2` be the second
digit of the unit `u_t = φ_t/𝔭^{h-1}`. With `π = 1-ζ` and `ζ^m = 1-mπ+\binom{m}{2}π^2-\cdots`, and
using that every odd integer is `≡ 1 \pmod{𝔭^2}` (because `v(2) = h ≥ 2`),
$$\frac{ζ^t+1}{π}\equiv 1+\tbinom{t}{2}π,\qquad
  \frac{π}{ζ^{t+2}-1}\equiv 1+\tbinom{t+2}{2}π,\qquad
  \frac{ζ^{t+1}+1}{ζ^{t+1}-1}=1+\frac{2}{λ}\equiv 1 \pmod{𝔭^2},$$
the last because `v(2/λ) = h-2^{e} ≥ 2`. Multiplying, `r_t = φ_{t+2}/φ_t` has second digit
`\binom{t}{2}+\binom{t+2}{2}`, which for odd `t` is the sum of the parities of `(t-1)/2` and
`(t+1)/2` — **consecutive integers, so always `1`**. Hence `d_{t+2} = d_t+1`. And `d_1 = 0`, since
`φ_1 = 2/π` gives `u_1 = ∏_{j\text{ odd},\,3≤j≤2h-1}(1-\binom{j}{2}π)` whose second digit is
`\#\{\text{odd numbers in }[1,h-1]\} = h/2 ≡ 0`. Therefore
$$d_t = 1 \iff t ≡ 3 \pmod 4 .$$

**The partial-sum law `[P]`.** `T_j := Σ_{t \text{ odd} ≤ j}φ_t = 𝔭^{h-1}Σu_t` and
`Σu_t = N + πΣd_t + O(𝔭^2)` with `N = (j+1)/2` the term count, `v(N) ≥ h ≥ 2`. So `v(T_j) = h`
exactly when `Σ_{t\text{ odd}≤j}d_t` is odd, i.e. when `\#\{t ≡ 3 \bmod 4,\ t ≤ j\} = (j+1)/4` is
odd — **exactly `j ≡ 3 \pmod 8`.** This is the `[M]` Finding 7 left open, now proved.

**The ground at `b = 2` `[P]`.** `a = k-1` forces `d = h/2`, so `ζ^d = i` is a primitive fourth
root. Partial fractions on `E_{V_d}(X) = Φ(X)/((1+X)(1+ζ^dX))` give
$$e_j(V_{h/2})\;=\;i\,S_1+S_3-\frac{2S_2}{1-i},\qquad S_r=\sum_{t≡r\ (4),\ t≤j}φ_t .$$
For `j ≡ 3 \bmod 8` each of `S_1, S_3` has `(j+1)/4` terms — an **odd** number — of exact valuation
`h-1`, so `v(S_1) = v(S_3) = h-1`; and `iS_1+S_3 = T_j+(i-1)S_1` with
`v((i-1)S_1) = 3h/2-1`, while `v(2S_2/(1-i)) ≥ 3h/2-2`. Both corrections are deeper than `h` once
`h > 4`. Hence
$$v\big(e_j(V_{h/2})\big)\;=\;v(T_j)\;=\;h .$$

> **T2.** For every `h = 2^k ≥ 8`, every `j` with `j+1 ≡ 4 \pmod 8`, and **every** section `T` of
> the wall pair `V_{h/2}`: `v(e_j(T)) = h`, so `e_j(T) ≠ 0`.

Verified: C1–C5 at `h = 8,…,128`; C6 on `4424` (section, layer) pairs, sections exhaustive at
`h = 8` and sampled to `h = 64`.

**What is left of the corner, and it is small `[T]`+`[D]`.** T2 closes `b = 2`. §114 separately
closes `a = 2` outright — *"for `v_2(d) = 2` the ground dominates every flip and **every section has
`v(e_j(T)) = 3h/2 − 4` exactly**"* — and L14's table confirms that value on all five `a = 2` cells
to `h = 128`. So on the wall-pair family:

> **The residual open corner is exactly `a ≥ 3` **and** `b ≥ 3` (with `a+b > k`).**

At the prize's conductor `256` (`k = 7`) that is **13 cells**, a finite list.

**Cross-check against §114's guessed law `[T]`.** §114 conjectures
`v(e_j(V_d)) = h + 2^b + 2^{\min(a,b)} − 6` for `a ≠ b`, `\min ≥ 3`, *"with the diagonal `a = b` one
`2^a − 2` deeper"*. L14's table **agrees with the off-diagonal law on all `21` cells in its regime**
— an independent confirmation of a banked `[M]` — and **disagrees on `5` of the `8` diagonal cells**:

| `(k,a,b)` | measured | §114 diagonal clause |
|---|---|---|
| `(4,3,3)` | `24` | `32` |
| `(5,3,3)` | `40` | `48` |
| `(5,4,4)` | `64` | `72` |
| `(6,5,5)` | `154` | `152` |
| `(7,6,6)` | `314` | `312` |

Four of the five are `a = b = k−1`, the edge of the family. This is flagged for **reconciliation,
not retraction**: this scan reaches `h = 128` while §114 reports testing to conductor `512`, and
*"one `2^a − 2` deeper"* admits more than one reading (relative to the off-diagonal formula at
`(a,a)`, or to the neighbouring cell `(a+1,a)` — the two readings coincide on exactly the three
cells that agree). Whoever picks this up should settle it first; the diagonal is where the deepest
corner values live.

**The tool for the rest.** The functional equation gives every `φ_t` digit by digit, so the corner
table is now a finite computation in T2's style rather than a fitted guess — and the prize names one
conductor.

### L16 — the ball tree: persistence is the **ramification filtration**, and T1 is a **tree distance** `[P]`+`[T]` (new, 2026-09-11)

*Asked: does the digit machine give a tiling in which earlier commitments persist and later ones
cannot disturb them, with room growing toward the root, palindromy pushing depth to the centre, and
a hyperbolic/Poincaré reading over the `2`-adic ultrametric? Yes — and three of those are theorems,
not pictures. Harness `experiments/ns1003ct_balltree.py`, 10 s, PASS.*

**L16(a) — the tree is literally binary `[P]`.** The residue field of `𝔭 = (1-ζ)` is `𝔽_2`, so every
ball of radius `𝔭^n` splits into **exactly two** balls of radius `𝔭^{n+1}`. The tree of ultrametric
balls in `O_K` *is* the infinite binary tree; its boundary is the `2`-adic Cantor set on the circle
at infinity of the disk. A `𝔭`-adic digit string **is** a Merkle path — the digits are bits because
the residue field has two elements, not by analogy.

**L16(b) — persistence is the ramification filtration `[P]`.** `G = \mathrm{Gal}(K/ℚ_2) =
(ℤ/2h)^×` acts on the tree by **isometries** (`𝔭` is the unique prime over `2`, so `v` is
Galois-stable). `σ_a` fixes the depth-`i` ball pointwise iff `v(σ_a(π)-π) ≥ i+1`, and
$$σ_a(π)-π \;=\; ζ-ζ^a \;=\; ζ\,(1-ζ^{a-1}),\qquad v \;=\; 2^{v_2(a-1)} ,$$
so `G_i = \{σ_a : a ≡ 1 \bmod 2^{\lceil\log_2(i+1)\rceil}\}` and **the jumps are exactly at
`i = 2^j-1`** — `1, 3, 7, 15, 31, \dots`, the octaves. Verified on every automorphism at
`h = 8,…,128`.

> *"Previous commitments remain while new ones cannot change them"* **is** the statement that the
> `G_i` are a decreasing chain of normal subgroups: whatever fixes depth `i` fixes every shallower
> depth, and no later level can undo an earlier one. The chain drops only at the octaves.

Conjugation is `σ_{-1}`, of depth `v(σ_{-1}(π)-π) = 2^{v_2(-2)} = 2`: **it fixes digits `0` and `1`
and moves everything deeper.** That is exactly why the leading digit is conjugation-blind (L11's
`𝔽_2` obstruction) and why the information separating `β` from `\overline{β}` starts at digit `2` —
and it is why every measured Hirota excess was even and `≥ 4`.

**L16(c) — T1 is a tree distance `[P]`.** `v(1-ζ^m) = 2^{v_2(m)}` is the depth of the point `ζ^m`, so
$$\boxed{\;v(e_j(V_d))\;=\;2^{a+b}-2^a\;=\;v\big(1-ζ^{d(j+1)}\big)-v\big(1-ζ^{d}\big).\;}$$
The record's depth is the **distance in the ball tree** from the wall `ζ^d` to the point
`ζ^{d(j+1)}`. Verified on `5016` off-corner cells, `0` violations. And the corner acquires a
geometric meaning: it is exactly where `ζ^{d(j+1)} = 1` **falls onto the root** — the crystal loses
its second point, the distance saturates, and the formula stops. T1 and its residue are one picture.

**L16(d) — room grows toward the root `[T]`.** Over the local ring the Smith form of a Toeplitz
window has `d_1 \mid d_2 \mid \cdots`, i.e. `d_1 ≤ d_2 ≤ \cdots`: each level **refines** the
previous and never undoes it, and `D_q = Σ_{i≤q}d_i` is convex increasing. Measured
`D_q = (0,0,0,h/2,h)` on the `4×4` window, so **by depth four the commitment already carries `h`
bits against the `h-2` bits of a section — the balls fit.**

**L16(e) — but the room is in the wrong coordinate `[T]`.** The Smith profile is **section-free**
(`1` distinct profile over `12` sections at each wall here; `0` varying `4×4` profiles over every
wall and window at `h = 16`, Finding 15). The tiling has room for every section and the invariant
that tiles it cannot see them. What does see them is the **unit depth** `t(U) = v(U/𝔭^{v(U)}-1)` of
L12: at `h = 8`, `q = 1` the valuation takes **one** value over sections while `t` takes **four**.
The section lives *below* the valuation, in the digits the profile discards — so the induction must
be carried on the unit depth, not on the Smith profile. That is the sharp form of Finding 15's
negative, and it says which coordinate the tiling argument has to use.

**L16(f) — palindromy centres the deep commitments `[T]`.** Conjugation is an isometry, so the
valuation field is palindromic, `v(τ(q,N-w)) = v(τ(q,w))`, and the deepest value is attained on a
palindromic set — **at the centre itself for odd `q`** (verified `q = 1, 3` at `h = 8, 16`). The
reading the picture wants is exact, and it carries its own warning: at the `(TOE)`-failure row of
L15 the centre is the node of **infinite** depth. The deepest commitment the palindrome can place at
the centre is the zero, and that is precisely the collision L13 predicted.


**L16(g) — the two towers are different, and only one gains room `[D]`+`[T]`.** The picture must
not conflate them.

| tower | step | what happens to room |
|---|---|---|
| the **minor tree** (window size `q ↦ q+1`) | Hirota / Desnanot–Jacobi, L10 | `D_q` **convex increasing**; `D_4 = h` against `h−2` section bits — room grows toward the root |
| the **fold tower** (conductor `n ↦ n/2`) | NS1002 §27(b) | **conditions are conserved**: level `j` carries `2^j` gap problems of length `≈L/2^j`, total `2^jL_j ≈ L` invariant — §27(b)(ii) states it as *"no level can be cheap"* |

So "more room toward the root" is true of the commitment tree and **false** of the fold tower, where
the campaign proved the opposite. The room the earlier arc did prove is a *separation* statement:
session 393's `T3`-dust has pairwise distances `≥ 129 > 126`, so **each element sits alone in its own
unique-decoding ball**.

**L16(h) — the coupling is free, and the state width grows `[T]` (negative).** Session 394 formalised
this very induction — *"one tree level per fold, well-founded, finite base"* — as a double induction
and found the dichotomy: **linear coupling closes at `2^{124.15}`, free coupling leaks `8` bits per
level and fails.** The Hirota step is exact, `τ(q,w) = (A^2−BC)/τ(q−2,w)`, so the level-`q` digits are
a function of *enough* level-`(q−1),(q−2)` digits. Measured, feeding the automaton `(v, d_1,…,d_r)`
of each of `A,B,C,D`:

- `r = 1` and `r = 2` **clash** — the same state produces different level-`q` digits (`107` clashes at
  `h = 8`, `67` at `h = 16` for the `(v,t)` state);
- the smallest width that closes is `r = 3` at `h = 8` and `r = 12` at `h = 16`.

**The width grows with the conductor**, so the Merkle step is not a bounded-state automaton. That is
394's free branch, and §88's transducer (coarse state `10–12` stable, **fine state `4^{\text{level}}`
unbounded**) seen from a third direction — three vocabularies, one obstruction. What it leaves is
still usable: the width is finite and modest at any fixed conductor, and **the prize names one
conductor**. The induction has to be run as a finite computation at `256`, not as a parametric
automaton.

### L17 — what the Merkle proof looks like `[P]`+`[T]` (new, 2026-09-11)

*Asked: show the proof object. Harness `experiments/ns1003cu_merkle_proof.py`, 39 s, PASS — it
prints the transcript and checks every line.*

Since `O_K/𝔭 = 𝔽_2`, a record **is** a binary digit string and the ball tree **is** the binary tree
(L16(a)). So the proof object is forced:

> **A proof that `e_j(T) ≠ 0` is a digit index `D` together with an authentication path showing that
> digit `D` of `e_j(T)` is `1`.**

Every combine on the path is a parity — an XOR in `𝔽_2` — and every step is checked *locally*, a node
against its own inputs only, never against the whole object. For T2 the claim is `D = h` and the path
is **four levels**:

```
MERKLE PROOF that e_j(T) != 0      h = 32,  wall d = 16,  layer j = 11,  |flips| = 5
   CLAIM: digit 32 of e_j(T) is 1   (so v = h = 32 and the record is nonzero)

   level 0  LEAVES     phi_t(zeta^t - 1) = -phi_{t-1}(zeta^{t-1} + 1)
      t=1   v=31   unit digits 10   d_t=0   chain OK  law OK
      t=3   v=31   unit digits 11   d_t=1   chain OK  law OK
      t=5   v=31   unit digits 10   d_t=0   chain OK  law OK
      t=7   v=31   unit digits 11   d_t=1   chain OK  law OK
      ... 6 leaves in all
   level 1  AGGREGATE  T_j = sum_{t odd <= j} phi_t
      6 leaves at depth 31, leading digits all 1, count EVEN -> depth 31 cancels
      surviving digit at depth 32 = XOR of d_t = #{t=3 mod 4} = (j+1)/4 = 3 -> 1
      measured v(T_j) = 32   OK
   level 2  WALL PAIR  e_j(V_16) = i S_1 + S_3 - 2 S_2/(1-i)
      |S_1| = |S_3| = (j+1)/4 = 3 terms, ODD -> v(S_1) = v(S_3) = 31
      corrections at v = 47 and 46, both deeper than 32
      measured v(e_j(V_16)) = 32   OK
   level 3  SECTION    e_j(T) = sum_G (-2)^{|G|} zeta^{sigma G} e_{j-|G|}(V_d \ G)
      |G|=1 : C(h-3, j-1) even by Lucas (h-3 = 0b11101 has bit 1 clear) -> v >= 33, measured 34
      |G|>=2: each carries (-2)^t, v >= 2h = 64
   ROOT                v(e_j(T)) = 32, digit 1  ==>  e_j(T) != 0   VERIFIED
```

Read as a commitment scheme: the **leaves** are the half-circle records `φ_t`, chained by the
functional equation — each leaf authenticated from its predecessor, one hash step per `t`; the
**internal combines** are XOR of a single digit; the **opening** of a record is its digit at depth
`h`; and the **verifier** touches only a node and its own inputs. Verified on `54` (layer, section)
instances at `h = 8, 16, 32, 64`.

Three things about this object are worth stating plainly.

- **It does not enumerate sections.** The section enters exactly once, at level `3`, and only to be
  shown deeper than the claim. The `2^{h-2}` sections never appear.
- **It is four lines long.** The whole content is: an even count kills depth `h−1`, an odd count
  survives at depth `h`, and two corrections plus the flip terms are deeper. That is the entire
  proof of a corner stratum.
- **The missing paths are the residue.** This transcript is a proof only where the level-`2` line is
  pinned: `b = 2` (T2 here), `a = 2` (§114). On the residual corner `a ≥ 3` **and** `b ≥ 3` the
  level-`2` valuation is unknown, so there is no path — that is exactly what "open" means now. And
  by L16(h) the combine is **not** a bounded-state automaton, so the missing paths cannot be derived
  uniformly: they have to be built one stratum at a time, at the prize's single conductor.

### L18 — a crystalline tree, and a crystalline path that opens one leaf `[P]`+`[T]` (new, 2026-09-11)

*Asked: build it and open a leaf. Harness `experiments/ns1003cv_crystalline_path.py`, PASS.*

`CRYSTALLINE.md` §1 fixes the four operations: **commit** = the folded record of the word down the
tower; **open** = the trace = the digits = sibling data along a path, *one digit index = one path*;
**verify** = unit division per merge, deterministic, no sampling, build and verify being the two
evaluation orders of one recursion; **bind** = a fake opening forces a silent nontrivial branch.
So the tree *is* the fold and the hash *is* a unit division. Over `R = ℤ[ζ_{2h}]` with `ζ^h = -1`,
on the smooth domain `μ_{2h}`, the two siblings of a point are `x` and `-x = ζ^hx`, and
$$f'(x^2)=\frac{f(x)+f(-x)}{2}\quad(\textbf{the unit division}),\qquad
  g'(x^2)=\frac{f(x)-f(-x)}{2x}\quad(\text{the witness}),$$
so `f'` is the even part and `g'` the odd part — the merge is exact for a genuine word. On the
**coefficient** side this same fold is NS1002 §27's fold lemma `[X^{2j}]F = [X^j](GH_e)`: the
crystalline tree and the campaign's fold tower are one object seen from the two sides.

```
CRYSTALLINE TREE      R = Z[zeta_32],  domain mu_32,  word = P(x), deg P < 32
   level 0 :  32 nodes     <- leaves (the word on the domain)
   level 1 :  16 nodes     merge = (f(x) + f(-x))/2,  witness = (f(x) - f(-x))/(2x)
   ...
   level 5 :   1 node      <- ROOT  = 6 z^0

CRYSTALLINE PATH for the leaf x = zeta^5      (5 siblings, 5 unit divisions)
   leaf value f(zeta^5) = 13 z^0 + -1 z^1 + -3 z^3 + 2 z^4 + 8 ...
      level 0  sibling index 21   numerator 26 z^0 + 4 z^4 + 28 z^6 + -10 z...
               divide by 2 : OK   parent = 13 z^0 + 2 z^4 + 14 z^6 + -5 z^...
      level 1  sibling index 13   numerator 26 z^0 + 4 z^4 + -10 z^8 + 4 z^12
               divide by 2 : OK   parent = 13 z^0 + 2 z^4 + -5 z^8 + 2 z^12
      level 2  sibling index 1    numerator 26 z^0 + -10 z^8
               divide by 2 : OK   parent = 13 z^0 + -5 z^8
      level 3  sibling index 3    numerator 26 z^0
               divide by 2 : OK   parent = 13 z^0
      level 4  sibling index 0    numerator 12 z^0
               divide by 2 : OK   parent = 6 z^0
   ROOT  recomputed == committed : VERIFIED
```

**Binding is arithmetic `[P]`+`[T]`.** Dividing by `2` is legal only when every coefficient is even
(`R` is `ℤ`-free on the power basis), i.e. only when `v ≥ h`. Tamper the leaf by `δ`: the level-`1`
numerator moves by `δ`, the perturbation halves at each merge, and with
`\mathrm{ht}(δ) = \max\{t : 2^t \mid δ\}` **the division fails at level `\mathrm{ht}(δ)+1`** —
measured exactly, `0→1, 1→2, 2→3, 3→4, 4→5`. The divisions catch every `\mathrm{ht} ≤ k`, and the
root equality catches the rest because the fold is an injective `ℤ`-linear map. **Binding at this
layer is total and information-theoretic**, with no hash assumption — `CRYSTALLINE.md` §2(3) borne
out. `40/40` honest paths verify, `40/40` tampers rejected.

**Digit accounting.** `v(2) = h`, so each merge consumes exactly `h` digits of `𝔭`-adic precision and
a path of `k+1` merges consumes `(k+1)h` — `80` digits at `h = 16`. *One digit index = one path* is
literal: the path is the list of digits the divisions eat.

**Consistency is recomputed, not tested `[T]`.** The fold of a codeword is a codeword of half the
degree, so the level-`i` word is the evaluation of a polynomial of degree `< \deg P/2^i` — a
structural invariant the verifier recomputes rather than samples. Corrupting one leaf of a rate-`1/4`
codeword by `1` makes the level-`1` unit division **refuse**: no sampling, no challenge, no soundness
error, the merge is simply not legal.

**Where the safety theorem enters, and it is not proved here.** Everything above is the *verify*
direction, which is pure arithmetic. The *decode* direction on a **corrupted** word has a branch —
the verifier must decide which sibling is wrong — and a wrong branch is silent exactly when a record
vanishes. That is `CRYSTALLINE.md`'s "vs-zero branch", and it is what `(K1)` is for. This harness
demonstrates the branch-free half and nothing more.

### L19 — the vs-zero branch, built, and where `(K1)` enters `[P]`+`[T]` (new, 2026-09-11)

*Asked: do the vs-zero branch with `(K1)`. Harness `experiments/ns1003cw_vs_zero.py`, 5 s, PASS.*

L18 left exactly one thing untouched: the branch. `CRYSTALLINE.md` §1 — *"a fake opening forces a
silent nontrivial branch at some node and Witt digit; binding ⟺ the vs-zero branch is empty"* — and
`SAFETY.md` §2 gives that branch its equation, the **lift form**, revealing one address bit per point
with `d` the new-bit vector:
$$e_3(S)\;=\;w^{g}\big(\,C+Ψ(d)\,\big),\qquad C=\text{the middle-band wrap carry},$$
so the fine phase is the coarse phase **plus exactly one equation**, and iterating it is the digit
expansion of `e_3` along the tree. The **vs-zero branch at a node** is
$$Z \;=\; \{\,d \;:\; C+Ψ(d)=0\,\}\qquad\text{— the lifts whose record vanishes,}$$
and binding at that node is exactly `Z = ∅`.

**L19(a) — the operator, and the fiber law in one line `[P]`.** Flipping the address bits on a set
`d` sends every `3`-subset `A` with `|A∩d|` **odd** to minus itself, so exactly
$$e_3(T_d)\;=\;e_3(T_0)-2\,Φ(d),\qquad Φ(d)=\sum_{|A|=3,\ |A\cap d| \text{ odd}} ζ^{σ(A)} .$$
Verified exactly in `ℤ[ζ_{2h}]`, `160/160`. Put `Ψ = Φ \bmod 2` in `𝔽_2[y]/(y^h-1)` (mod `2` the
conductor folds, `ζ^h = -1 = 1`). Then **`Ψ` is `𝔽_2`-linear**, because
$$|A\cap(d_1\oplus d_2)| \;\equiv\; |A\cap d_1|+|A\cap d_2| \pmod 2 .$$
That is `SAFETY.md`'s fiber law: the lifts over a coarse state are **∅ or a coset of `\ker Ψ`** —
*one merge is unique-or-free*, and nothing else can happen at a node. Verified `336/336`.

**L19(b) — the canonical form, re-derived `[P]`+`[T]`.** On a single flip at `s`,
`Ψ(e_s) = y^s·e_2(V∖s)`: **`Ψ` is the leave-one-out pair map**. Summing gives
`Ψ(d) = σ_3(d) + e_1d^2 + e_2d` with `σ_l(d) = d(y^l)` — `SAFETY.md` §3's canonical form, checked
column by column, `336/336`.

**L19(c) — the branch resolves in two digits, and the second digit is the wall pair `[T]`.**

| digit | test | outcome |
|---|---|---|
| `0` | `F = e_3 \bmod 2` | `F ≠ 0` ⟹ `e_3(T_d) = e_3(T_0)-2Φ(d)` is `≡ 0 \bmod 2` for **no** `d`, so the branch is **empty with no linear algebra at all** |
| `1` | `C = (e_3(T_0)/2) \bmod 2`, branch `= \{d : Ψ(d)=C\}` | empty iff `C ∉ \operatorname{im}Ψ`, else a coset of `\ker Ψ` |

Exhaustively over all `2^8` folds at `h = 8`, **`F = 0` holds for exactly four** —
`[0,1,2,4,5,6]`, `[0,1,3,4,5,7]`, `[0,2,3,4,6,7]`, `[1,2,3,5,6,7]` — **precisely the antipodal wall
pairs `ℤ/h∖\{c,c+h/2\}`**, the family T1 and T2 are about. (At `h = 16` the smallest are
`[1,3,5,9,11,13]` and `[0,2,6,8,10,14]`: the same family decimated by `2`.) On those, `\operatorname{rank}Ψ = 3`
of `m = 6`, `\dim\ker Ψ = 3`, and `C ∉ \operatorname{im}Ψ` — **branch empty at digit 1**, with the
measured count `|\{T : e_3(T) ≡ 0 \bmod 4\}| = 0` agreeing.

> **So the digit-`0` certificate kills every node except the antipodal wall pairs, and digit `1`
> kills those.** That is `CRYSTALLINE.md`'s **two-digit protocol**, reproduced from scratch: mod `2`
> for the generic node, mod `4` for the wall pair.

**L19(d) — the augmentation certificate, all conductors `[P]`+`[T]`.** With `ε` the coefficient sum
mod `2`, `ε(σ_l(d)) = ε(d)` and `ε(d^2) = ε(d)`, so
$$ε\big(Ψ(d)\big)\;=\;ε(d)\,\big(1+ε(e_1)+ε(e_2)\big),$$
and when `ε(e_1)+ε(e_2) = 1` the augmentation **annihilates the whole image** — then `ε(F) = 1`
proves the branch empty in one line. `SAFETY.md` §5's first certificate, verified `320/320`.

**L19(e) — where `(K1)` enters `[P]`.** The exact branch `\{T : e_3(T) = 0\}` over `ℤ` is empty by
**ℤ-safety(3)** — O026 §79, *proved*: no pair-free `T ⊂ ℤ/2h` with `|T| ≥ 3` has `e_3(T) = 0`. That
is `(K1)` at rung `3`, and **it is the entire content of binding at this node**. Verified here on
every section of every fold in the table.

**L19(f) — the digit budget `[P]`+`[T]`.** A protocol carries finitely many digits, so what it needs
is the branch empty **mod `2^k`**. The coefficients of `e_3` are bounded by `\binom{m}{3}`, and the
only multiple of `2^k` in `[-B,B]` is `0` once `2^k > B`, so a mod-`2^k` zero **is** an exact zero for
$$k \;\ge\; \big\lceil \log_2(\tbinom{m}{3}+1)\big\rceil \;\;(\le 3\log_2 h),$$
which is O026 §81(c). Measured: `|Z_k|` collapses at `k = 1` on a generic fold and at `k = 2` on a
wall pair — both far inside the bound `k^* = 5`. **So the proved theorem binds the protocol
unconditionally once the record is carried that far**, and the mod-`4` statement `CRYSTALLINE.md`
flags as open above `h = 32` is an *optimisation*, not a dependency.

**What is still open.** All of the above is rung `3`. Binding for the full protocol needs the branch
empty at every rung the tower touches — `(K1)` at every interior `j`, proved for
`j ∈ \{1,2,3,m-2,m-1\}` and open in between. This closes rung `3` and nothing more.

### L20 — crystalline as a boolean circuit: XOR, AND and rotations, no multiplier `[P]`+`[T]` (new, 2026-09-11)

*Asked: implement it with boolean operations and bit shifts. Harness
`experiments/ns1003cx_bitcrystalline.py`, PASS.*

`CRYSTALLINE.md` utility 5 says the verifier is *"a fixed straight-line ring computation (fold
butterflies and unit divisions — NTT-shaped arithmetic), with no transcript-dependent branching"*.
Taken literally that says **boolean circuit**, and it is — a small one.

**The representation.** `R = ℤ[ζ_{2h}] = ℤ[y]/(y^h+1)`: `h` coefficients, two's complement,
**bit-sliced** — `plane[b]` is an `h`-bit word whose bit `c` is bit `b` of coefficient `c`. A ring
element is `K` words of `h` bits, and every ring operation acts on whole words, all `h` coefficients
in parallel.

| operation | circuit | cost |
|---|---|---|
| add | ripple carry **across planes**: `s = a^b^c`, `c' = (a&b)\|(c&(a^b))` | `5` word-ops per plane |
| negate | two's complement under a mask: `t = a^sel`, then add `sel` with carry | `3` word-ops per plane |
| `×ζ^e` | **negacyclic rotation**: rotate every plane by `e`, then negate the `e` wrapped coefficients, because `y^h = -1` | rotation is wiring; one masked negate |
| halve | **drop plane `0`** and sign-extend | **`0` gates — it is rewiring** |
| legality | `plane[0] == 0` | **one word test** |

So the crystalline merge `f'(x^2) = (f(x)+f(-x))/2` is *one ripple-carry add, one test that the
bottom plane is zero, and a rewire*. Measured at `h = K = 16`:

```
ONE MERGE    {xor 32, and 32, or 16, not 0, rot 0, test 1}  =  81 word-ops  ->  1296 gates
ONE WITNESS  {xor 128, and 80, or 16, not 0, rot 16, test 1} = 241 word-ops ->  3856 gates
```

**There is no multiplier and no divider anywhere.** Multiplication by `ζ^e` is a rotation; division
by `2` — the unit division the whole protocol is built on — is a *rewire*. That is the arithmetic
consequence of `v(2) = h`: the uniformizer's `h`-th power is `2`, and dividing by it is dropping a
bit-plane.

**The whole path.** Five levels at `h = 16`: `{xor 160, and 160, or 80, test 5}` — the complete
verifier for one opening, checked against the integer implementation of L18 bit for bit
(`1500` arithmetic cases, `0` failures).

**Straight-line, verified `[T]`.** Three different words — including one with coefficients an order
of magnitude larger — give **identical** op counts. There is no data-dependent branching, which is
exactly what makes the circuit recursion-friendly. Utility 5's claim, checked rather than asserted.

**The `𝔽_2` layer is one word.** L19's vs-zero certificates live in `𝔽_2[y]/(y^h-1)`, i.e. in a
**single `h`-bit word**: addition is XOR, multiplication is a convolution built from rotations, the
Frobenius `d ↦ d^2` is the bit permutation `c ↦ 2c`, and `σ_l` is `c ↦ lc`. So
$$Ψ(d)\;=\;σ_3(d)\;\oplus\;e_1{\cdot}d^2\;\oplus\;e_2{\cdot}d$$
is three rotate-and-XOR chains, matched against the reference on `60` cases. The **digit-`0`
certificate is one word test**: `F = e_3 \bmod 2 ≠ 0` and the vs-zero branch is empty — for
`V = [2,3,4,5,6]`, `F = \mathtt{0xc600}`, done in a single comparison. When `F = 0` (measured, on
`[1,5,7,9,13,15]` — the odd residues minus an antipodal pair, the decimated wall pair again) the
circuit computes `\operatorname{rank}Ψ = 3` of `m = 6` and the fiber is empty or a coset of
dimension `3`.

> **Binding at a node costs a handful of word operations.** The security of the structural layer is
> one `h`-bit test and, on the wall pairs, one rank computation over `𝔽_2` — no hash, no sampling,
> no challenge.

### THE SKELETON — safety from four one-line identities `[P]`+`[T]` (new, 2026-09-11)

*Asked: drop the baggage, go straight to the most elegant generalized parametric inductive proof.
Here it is. Harness `experiments/ns1003cz_skeleton.py`, 5 s, PASS. Everything else this run built —
Hirota, Smith profiles, ball trees, the assignment lemma — is commentary on this.*

**S1 — the lift form.** Flipping the address bits on `d` negates exactly the `j`-subsets with **odd**
overlap, so `e_j(T) = e_j(V) - 2Φ(d)`. Hence **every section agrees with the ground mod `2`**:
$$e_j(V)\not\equiv 0 \pmod 2 \;\Longrightarrow\; e_j(T)\ne 0 \ \text{ for every section.}$$

**S2 — the Frobenius tower, and it is the induction.** `(x+y)^2 = x^2+y^2+2xy`, so squaring is
additive mod `2`, and the signs square away:
$$e_j(T)^2 \equiv e_j(T^2) \pmod 2,\qquad T^2=\{s_c^2\}=\{ζ^{2c}\}\ \ \textbf{section-free}.$$
Iterating, `e_j(T)^{2^r} ≡ e_j(ζ^{2^rV}) \pmod 2` for every `r`, **each level one conductor lower**.
So *any* level being odd certifies safety for every section. At `r = k` the alphabet is `\{(-1)^c\}`
and the certificate is `\binom{m}{j}` odd — **NS1002 §28's theorem, recovered in one line.**

**S3 — duality.** `e_{m-j}(T) = e_m(T)e_j(T^{-1})` with `e_m(T)` a unit, so `j` and `m-j` are
equivalent.

**S4 — the proved layers.** ℤ-safety(`1`), (`2`), (`3`) — O026 §79 — and dually `m-1, m-2, m-3`.

> **Measured: at `h = 8` the residue after S1–S4 is EMPTY.** Safety at conductor `16` is proved
> outright by four one-line identities — no census, no enumeration of the `2^m` sections, no
> valuation bookkeeping, none of this run's machinery.

**And the residue is the corner `[T]`.** At `h = 16`, over `4000` folds and `36\,016` (fold, layer)
cells, S1+S2 leave `191`, duality `74`, the proved layers `59` — concentrated at
$$(m,j)\in\{(8,4),(10,5),(12,5),(12,6),(13,6),(14,7)\},$$
**every residual layer within `1` of `m/2`** — the self-dual middle, where S3 gives nothing. And the
`(14,7)` cells are exactly the wall pairs `ℤ/h∖\{c,c+h/4\}`, i.e. `a = k-2`, `b = 3`, `a+b = k+1`:
**the corner of T1 and L14.**

> **The skeleton and the octave chain leave the same residue by two independent routes: the corner
> at the middle layer.** That is the whole open problem, stated with none of the machinery.

**Why this is the right shape.** The induction is the only one available: each step **squares and
halves the conductor**, which is the Frobenius, which is the octave. T1's tree distance, L12's
"squaring doubles the depth", L16's ramification breaks at `2^j-1` and this tower are four faces of
one fact. What the skeleton adds is that the first three are *not needed* to state the problem —
two identities, a duality and a proved base get you to the corner, and the corner is where every
route stops.

### S1′ — the digit-1 certificate, at every layer, and the residue is ONE family `[P]`+`[T]`

L19 built the digit-`1` test only at `j = 3`. It generalises verbatim, and it is the step that
collapses the residue. S1 gives `e_j(T) = e_j(V) - 2Φ_j(d)` with
`Φ_j(d) = Σ_{|A|=j,\,|A∩d|\text{ odd}}ζ^{σ(A)}`, and `Ψ_j = Φ_j \bmod 2` is **`𝔽_2`-linear** by the
same one line. So a vanishing record needs **both** `e_j(V) ≡ 0 \pmod 2` *and* `Ψ_j(d) = C_j` with
`C_j = (e_j(V)/2)\bmod 2`:
$$\textbf{S1}'\qquad C_j ∉ \operatorname{im}Ψ_j \;\Longrightarrow\; e_j(T) ≠ 0 \ \text{ for every section.}$$
On a single flip the canonical form gives the column in `O(j)` word operations,
`Ψ_j(e_s) = Σ_{l=1}^{j}e_{j-l}(V)\,y^{ls}` — checked against the direct sum, `702/702`.

**What it leaves.** S1 + S2 + S1′ certify **every** (fold, layer) cell in every scan —
`h = 8` exhaustive, and samples at `16, 32, 64` — **except one family**:

| `h` | `d` | `j = m/2` | `a` | `b` | verdict |
|---|---|---|---|---|---|
| `8` | `4` | `3` | `2` | `2` | certified by S1′ |
| `16` | `8`, `4` | `7` | `3`, `2` | `3` | certified by S1′ |
| `32` | `16` | `15` | `4` | `4` | **UNCERTIFIED** |
| `32` | `8`, `4` | `15` | `3`, `2` | `4` | certified by S1′ |
| `64` | `32`, `16` | `31` | `5`, `4` | `5` | **UNCERTIFIED** |
| `64` | `8` | `31` | `3` | `5` | certified by S1′ |

> **Every uncertified cell has `16 \mid d`, and every certified one does not.** The residue of the
> whole elegant chain is *the middle layer of the wall pairs with `16 \mid d`* — **one family, one
> layer, per conductor.**

**And that locus is already named.** NS1003 §114, banked independently and by a completely different
route: *"at the middle layer the first rung is solvable if and only if `16 \mid d`"*. Two
derivations with nothing in common land on the same set. `16 = 2^4` is the wall's depth `a ≥ 4` —
**"four folds above an odd horizon"**, which is §99's reading of the prize family.

So the chain reduces safety to a single condition at a single layer of a single family, and the next
digit — depth `2`, §93's quadratic Walsh form mod `8` — is where it has to be settled.



### S2′ — the singles certificate, and the residue is **one valuation tie** `[P]`+`[T]` (new, 2026-09-11)

*Harness `experiments/ns1003da_singles.py`, 31 s, PASS. The residue family — the middle layer of the
wall pairs with `16 \mid d` — taken apart with nothing but the flip expansion and `𝔽_2`.*

Write the **singles** `λ_s = ζ^se_{j-1}(V∖s)`. The flip expansion
`e_j(T) = e_j(V) - 2L(F) + 4Q(F) - \cdots` with `L(F) = Σ_{s∈F}λ_s` puts the `t`-th block at
`t\,h + v(\text{inner sum})`, so the record is a **minimum of blocks**.

**The parity law `[P]`.** Let `w = \min_s v(λ_s)` and `V_w = \{s : v(λ_s) = w\}`. Every `λ_s` with
`s ∈ V_w` has leading digit `1` (one unit in `𝔽_2`), so
$$v(L(F)) = w \iff |F ∩ V_w| \ \text{is ODD}.$$
Verified `160/160`. Measured on every residue cell: `w = h/2 - 2` and `|V_w| = h/2` — exactly half
the fold.

> **S2′.** If `|F ∩ V_w|` is odd and `h + w < v(e_j(V))` then `v(e_j(T)) = h + w = 3h/2 - 2`, so
> `e_j(T) ≠ 0`. **Half the sections at the residue, certified by one parity, with no linear algebra.**

Verified `79/79` where it fires.

**And the minimum law pins the rest `[T]`.** Off the tie,
$$v(e_j(T)) \;=\; \min\big(v(e_j(V)),\ h + v(L(F))\big)\qquad\text{— verified }160/160,$$
so the record is nonzero whenever that minimum is attained once:

| case | outcome |
|---|---|
| `h + v(L) < v(\text{ground})` | `v(e_j(T)) = h + v(L)` — S2′ and its deeper digits |
| `h + v(L) > v(\text{ground})` | the ground wins, `v(e_j(T)) = v(e_j(V))` |
| `h + v(L) = v(\text{ground})` | **a tie** — and only here is another digit needed |

Since `v(L) ≥ w` and the chain stops once `h + v(L)` passes the ground, the number of digits that
can matter is at most `v(e_j(V)) - h - w` — finite and explicit (`18` at `h = 32`).

> **On the residue family, safety is ONE valuation coincidence: `h + v(L(F)) = v(e_j(V))`.**

| `h` | `d` | `j` | `w` | `\|V_w\|` | `h+w` | `v(\text{ground})` |
|---|---|---|---|---|---|---|
| `16` | `8` | `7` | `6` | `8` | `22` | `24` |
| `32` | `16` | `15` | `14` | `16` | `46` | `64` |
| `64` | `32` | `31` | `30` | `32` | `94` | `154` |
| `64` | `16` | `31` | `30` | `32` | `94` | `106` |

### The three regimes, and the ceiling that would close `(K1)` `[T]` (new, 2026-09-11)

*Harness `experiments/ns1003db_ceiling.py`, 54 s, PASS.*

S2′ reduced the residue family to one coincidence, `h + v(L(F)) = v(e_j(V))`. Mapping the three
regimes around it, at `h = 64`, `d = 16`, `j = 31` (ground `106`, target `v(L) = 42`):

| regime | measured |
|---|---|
| `h + v(L) < \text{ground}` | `v(e_j(T)) = h + v(L)` — `94→94`, `98→98`, `102→102` |
| `h + v(L) > \text{ground}` | the ground wins, `v(e_j(T)) = 106` |
| **at the tie** | the two leading digits cancel (`𝔽_2` again) and the record moves **deeper** — `110, 114, 118, 122, 126` — **and stays finite** |

So nothing vanishes at the tie either: the cancellation is *partial*, the next digit is again a
parity, and the descent is floored by the `t = 2` block at `≥ 2h`.

**Is the tie even attainable?** The achievable `v(L(F))` are **all even**, and the target
`v(\text{ground}) - h` is **missed entirely** on three of the four residue cells:

| `h` | `d` | ground | target | verdict |
|---|---|---|---|---|
| `16` | `8` | `24` | `8` | `v(L) ∈ \{6,10,12,14,16,18,20,24,40,56\}` — **tie never occurs** |
| `32` | `16` | `64` | `32` | `v(L) ∈ \{14,18,22,26,28,30,34,…\}` — **tie never occurs** |
| `64` | `32` | `154` | `90` | not attained in `4000` samples — **tie never occurs** |
| `64` | `16` | `106` | `42` | attained — tie occurs, and the record stays finite |

**The ceiling.** Everything measured sits well inside the campaign's own closing inequality
`(K1^{++})` — depth `≤ 2`, `v(e_j(T)) ∈ [2h,\ 5h/2-6]` — which with §58's `5h/2 - 6 < 3h` gives
**`(K1)` at every conductor at once**:

| `h` | `d` | `5h/2-6` | `3h` | max `v(e_j(T))` | vanishing |
|---|---|---|---|---|---|
| `8` | `4` | `14` | `24` | `8 = h` | `0` |
| `16` | `8`, `4` | `34` | `48` | `24 = 3h/2`, `20` | `0` |
| `32` | `16`, `8` | `74` | `96` | `64 = 2h`, `56` | `0` |
| `64` | `32`, `16` | `154` | `192` | `118`, `114` | `0` |

> **So the elementary route to `(K1)` is: prove the CEILING, and §58 does the rest.** The block
> decomposition `v(e_j(T)) = \min_t\big(th + v(\text{inner}_t)\big)` gives it its shape — the record
> is a minimum over `|F|+1` blocks spaced `h` apart, the ties are broken by parities, and the
> descent is floored at `2h`.

### THE DIGIT LADDER — `4, 8, 16` are not constants `[P]`+`[T]` (new, 2026-09-11)

*Raised by the user: those numbers should fall out of the induction, not be special. They do.
Harness `experiments/ns1003dc_digitladder.py`, 50 s, PASS.*

**The identity that removes them `[P]`.** The flip expansion is `e_j(T) = e_j(V) - 2Φ_j(F)` and
`v(2) = h`, so
$$e_j(T) \equiv 0 \ (\mathrm{mod}\ 2^{r+1}) \iff v(e_j(T)) \ge (r+1)h ,$$
verified cell by cell. Hence the digit-`r` certificate is, *exactly*,
$$\textbf{digit } r \textbf{ certifies} \iff \max_F v(e_j(T)) < (r+1)h .$$
The number of digits the argument needs is `\lceil \max_F v / h\rceil - 1`, and every threshold this
run produced is just where that maximum crosses a multiple of `h`:

| statement | what it really says |
|---|---|
| S1 (digit `0`) certifies | `\max_F v < h` |
| S1′ (digit `1`) certifies | `\max_F v < 2h` — **and `16 \mid d` is precisely where it fails** |
| digit `2` certifies | `\max_F v < 3h` |

**The max law `[T]`.** At the middle layer of a wall pair with `a = v_2(d)`:
$$\boxed{\ \max_F v(e_j(T)) \;=\; (a+1)\tfrac h2 \;-\; 2^{a}\ }$$

| `h` | `d` | `a` | ground | `\max_F v` | law |
|---|---|---|---|---|---|
| `8` | `2`,`4` | `1`,`2` | `6`,`8` | `6`, `8` (exhaustive) | `6`, `8` |
| `16` | `2`,`4`,`8` | `1`,`2`,`3` | `14`,`20`,`24` | `14`, `20`, `24` (exhaustive) | `14`, `20`, `24` |
| `32` | `4`,`8`,`16` | `2`,`3`,`4` | `44`,`50`,`64` | `44`, `56`, `64` | `44`, `56`, `64` |
| `64` | `16` | `4` | `106` | **`144`** (coset search) | `144` |

Eleven of eleven. Blind sampling and hill-climbing both *under*-report — the deep sections live in
the S1′ coset `Ψ_j(F) = C_j`, which is where they must be searched.

**So the constants dissolve.** `\max_F v < 2h` reads `(a+1)h/2 - 2^a < 2h`, i.e. `a \le 3`. One digit
suffices exactly when `a \le 3`; `16 \mid d` (`a \ge 4`) is simply the first place it does not.
**`a = v_2(d)` is the number of folds between the wall and its odd horizon, and the digit index is
that number minus two.** No `4`, `8` or `16` appears in the statement.

**And it predicts a problem `[M]`, flagged not resolved.** At `a = k-1` the law gives `(k-1)h/2`,
so the ladder needs `\sim k/2` digits — **logarithmic in the conductor**, matching CRYSTALLINE.md's
`3\log_2 h` budget and *not* a constant. That contradicts `(K1^{++})`'s window `[2h,\,5h/2-6]` once
`k \ge 7`: at the keystone's own conductor `256` the law gives `(7-1)\cdot 64 = 384 = 3h`, against a
ceiling of `314`. Either the law saturates above `a = 4` or `(K1^{++})` fails at large conductor.
The `a = 5` cell is under test — coset sampling reaches `148` against a law value of `160` and a
ceiling of `154`, so it is not yet settled either way. **Nothing here refutes `(K1^{++})`; it is a
flag on the closing inequality, and it is the next thing to settle.**

### The product invariant — one line, no cases, no constants `[P]`+`[T]` (new, 2026-09-11)

*Asked for a certificate in the simplest possible style. Harness `experiments/ns1003dd_product.py`,
PASS.*

By Lam–Leung a vanishing sum of `2`-power roots of unity is an `ℕ`-combination of antipodal
relations, so writing each term of `e_j(T)` as a single root of unity `ζ^{τ(A)}` (absorb the sign
into the exponent),
$$e_j(T)=0 \iff \{\,τ(A) : |A|=j\,\}\ \text{is a union of \textbf{antipodal pairs}}.$$
Take the **product** of that multiset. Each `c` lies in `\binom{m-1}{j-1}` of the `j`-subsets, so
$$\prod_{|A|=j}\ \prod_{c∈A}s_c \;=\;\Big(\prod_c s_c\Big)^{q}=ζ^{qu},\qquad
q=\tbinom{m-1}{j-1},\quad u=σ(V)+h|F| ,$$
verified exactly (`104/104`), while pairing antipodally gives `ζ^{2Σv + hN}`. **Comparing mod `2`
kills the unknown `Σv`, and `h` is even so the section's `|F|` dies too:**
$$e_j(T)=0 \ \Longrightarrow\ \tbinom{m-1}{j-1}\,σ(V)\equiv 0 \pmod 2 .$$

> **Certificate.** `\binom{m-1}{j-1}` odd **and** `σ(V)` odd `⟹ e_j(T) ≠ 0` for every section.

One product and one parity — no cases, no constants, no counting. And safety is translation
invariant (`e_j(T+t) = ζ^{jt}e_j(T)`) while `σ(V+t) = σ(V)+mt`, so for **odd `m`** the `σ` condition
can always be arranged by translating and `\binom{m-1}{j-1}` odd suffices alone. Coverage `38.5\%`
of cells at `h = 8` and `29\%` at `h = 16`, with **zero** vanishing records anywhere it fires
(`3168` exhaustive checks).

### Why the max law *is* the theorem `[D]`

The digit ladder made the certificates case-free; the remaining question is what single statement
closes it. It is this:
$$\max_F v\big(e_j(T)\big) < ∞ \quad\textbf{is}\quad \text{safety.}$$
A finite maximum says no section vanishes — there is nothing else to prove. So a **closed form for
the maximum**, with no cases, would be the theorem rather than a step toward it; and at the middle
layer we have one, `(a+1)h/2 - 2^a`, fitting eleven of eleven cells. Two things follow:

- the digit ladder needs `\lceil\max_F v/h\rceil - 1` levels, so a proved max law fixes the digit
  budget parametrically — `∼ k/2` levels, i.e. `O(\log h)`, matching CRYSTALLINE.md's `3\log_2 h`;
- the search has to be done inside the S1′ coset, since that is where the deep sections are — blind
  sampling and hill climbing both under-report, which is how the law was missed before.

### THE MAX TABLE — the problem has one subcase, and it is an inequality `[P]`+`[T]` (new, 2026-09-11)

*Harness `experiments/ns1003de_maxtable.py`, 62 s, PASS. Computed exhaustively over every wall,
every layer and **all `2^{h-2}` sections** at `h = 8` and `16`.*

```
  h=8                                   h=16
  d   a | j=1  2  3  4  5  6            d   a | j=1 2  3  4  5  6  7  8  9 10 11 12 13 14
  1   0 |  1   0  3  0  1  0            1   0 |  1  0  3  0  1  0  7  0  1  0  3  0  1  0
  2   1 |  2   0  6  0  2  0            2   1 |  2  0  6  0  2  0 14  0  2  0  6  0  2  0
  4   2 |  4   0  8  0  4  0            4   2 |  4  0 12  0  4  0 20  0  4  0 12  0  4  0
                                        8   3 |  8  0 16  0  8  0 24  0  8  0 16  0  8  0
```

**Three facts, and they remove every subcase but one.**

**(1) Even layers are free `[P]`.** For even `j` the column is identically `0` — *every* section has
`v(e_j(T)) = 0`, a unit. One line: `j` even makes `j+1` odd, so `b = v_2(j+1) = 0` and T1 gives
`v(e_j(V)) = 2^a(2^0-1) = 0`; being below the octave, L1 makes it section-free. **So the whole
problem lives on odd `j`.**

**(2) The maximum is a function of `(a,b)` alone `[T]`.** Walls with equal `a = v_2(d)` give
identical rows and layers with equal `b = v_2(j+1)` give identical columns — exhaustively, over
every wall, layer and section. So `\max_F v` is as section-free and position-free as the ground.

**(3) Off the corner the maximum *is* the ground `[P]`.** Where `a+b ≤ k` the table is exactly T1's
`2^a(2^b-1)` (`52/52` at `h = 16`, `17/17` at `h = 8`) — the maximum equals the ground because the
octave gap pins every section to it. In the corner the entries are L14's corner values, and there
the maximum can **exceed** the ground: at `h = 32`, `(a,b) = (3,4)`, the ground is `50` while
sections reach `56`.

> **So after T1 and L1 there is exactly one thing left, and it has no subcases:** a closed form for
> `\max_F v(e_j(T))` inside the corner `a+b > k`. That formula **is** safety — a finite value says no
> section vanishes — and at the middle layer it is `(a+1)h/2 - 2^a`, eleven of eleven.

### THE CORNER SCAN — the residue is the middle layer with `a ≥ 4`, and the law predicts it `[P]`+`[T]` (new, 2026-09-11)

*Harness `experiments/ns1003df_cornermax.py`, PASS. Step 1 of the corner-max plan.*

**The search has to happen in the S1′ coset.** The deep sections live in `Ψ_j(F) = C_j`; blind
sampling and hill-climbing both *under*-report, which is how the law was missed. Solve the coset,
then hill-climb along kernel directions inside it.

**The corner scan.** At `h = 32`, over every wall class and every corner layer, **S1′ certifies every
cell but one** — `(d,a,j,b) = (16,4,15,4)`. At `h = 64` the same: every `a = 5` cell with `b = 2,3,4`
is certified (`C ∉ \operatorname{im}Ψ_j`); only `b = 5` survives. So

> **the residue is the middle layer `b = k-1` with `a ≥ 4`** — one `(a,b)` class per value of `a`.

**And the middle-layer law predicts S1′'s own boundary, with no extra input.** On `b = k-1`,
$$\max_F v(e_j(T)) \;=\; (a+1)2^{k-1}-2^{a},$$
and S1′ certifies exactly when that is below `2h`:

| `h` | `a` | law | `2h` | predicted | observed |
|---|---|---|---|---|---|
| `32` | `2`,`3` | `44`, `56` | `64` | certifies | certifies |
| `32` | `4` | `64` | `64` | FAILS | FAILS |
| `64` | `2`,`3` | `92`, `120` | `128` | certifies | certifies |
| `64` | `4`,`5` | `144`, `160` | `128` | FAILS | FAILS |

**Seven of seven.** That is the final form of the user's point: `a ≤ 3` is not a case distinction, it
is *"the law is under two octaves"*. `(a+1)2^{k-1}-2^a < 2^{k+1} \iff a \le 3`.

**Status of the decisive cell `[X]` — SETTLED BELOW, and against `(K1^{++})`.** `h = 64`,
`a = b = 5`: ground `154`, law `160`, `(K1^{++})` ceiling `5h/2-6 = 154`. The coset-search figures
(`146`, `148`) quoted here are **withdrawn**: they are below the cell's own ground, so the hill climb
was trapped. The cell is decided by a *single flip* — `F = \{8\}` gives `v(e_{31}) = 160 > 154` —
see **`(K1^{++})` IS FALSE** below. §58's `5h/2-6 < 3h` route to `(K1)` falls with it, and the
`O(\log h)` digit budget is the correct shape.

### `(K1^{++})` IS FALSE — and the witness is a single flip `[X]`+`[T]` (new, 2026-09-11)

Harness `experiments/ns1003dh_moments.py` (23 s) and the direct check below. **This is a negative,
and it retires a route this campaign has been carrying since §58.**

#### The witness

At `h = 64`, wall `d = 32` (`a = 5`), layer `j = 31` (`b = 5`), take the section that flips the
**single** class `s = 8` and nothing else. Because the flip expansion truncates at one term when
`|F| = 1`,

$$e_j(T_{\{s\}}) \;=\; e_j(V)\;-\;2\,ζ^{s}\,e_{j-1}(V\setminus s)$$

**exactly** — two closed-form terms, no census, no search. Its valuation is

| | |
|---|---|
| ground `e_{31}(V)` | `154` |
| flip `\{8\}` (also `\{16\},\{24\},\{40\},\{56\}`) | **`160`** |
| flip `\{4\}` | `152` |
| flip `\{2\}` | `124` |
| flip `\{1\}` | `94` |

`(K1^{++})`'s window is `[2h,\;5h/2-6]`, i.e. `[128,\;154]` at `h = 64`. **`160 > 154`.**

$$\boxed{\;(K1^{++})\ \text{fails at } k = 6.\;}$$

`[X]` §58's `5h/2-6 < 3h` route to `(K1)` **falls with it** — it is withdrawn here, in text, not
deleted. `[X]` the "ceiling `\le 5h/2-6`" row of *The three regimes* above is refuted at `k = 6`.

#### What replaces it

The middle-layer law `(a+1)2^{k-1}-2^a` predicts exactly `160` here, and `160` is attained. So the
law's value is **reached**, and at `a = k-1` the law is `\sim k\,h/2`: the digit ladder needs
`\Theta(k) = \Theta(\log h)` levels, **not a bounded number**. That is CRYSTALLINE.md's `3\log_2 h`
budget, and it is the correct shape. A constant-depth certificate for this family does not exist.

#### How it was found, and the retraction of the search that missed it

Hill climbing over the `52`-dimensional `S1'` kernel returned `148` for this very cell — *below its
own ground* `154` — because a single-flip hill climb cannot reach an isolated deep point. The cell
was then decided exactly by the **level-2 solver**: with the product form (P) the level-1 map is
`\mathbb F_2`-affine and the level-2 map is a ring-valued quadratic form, whose zero locus is
computed digit by digit from a symplectic basis. Exact at `h = 32` (`d=16, j=15`: max `= 64`,
confirming the old coset value), and at `h = 64` it produced the branch that the direct check above
then verified independently. `[X]` the `146`/`148` samples are withdrawn (already noted above).

#### A negative worth recording: low weight does **not** suffice

Exhaustively, at `h = 8` and `h = 16`, over **every** wall and **every** layer, the maximum over all
`2^{h-2}` sections is attained by the ground or by a single flip. **This breaks at `h = 32`:**
at `d = 8`, `j = 15` the ground and every single flip give `50`, and the pair `\{1,3\}` gives `56`.
It breaks harder at `h = 64`: at `d = 16`, `j = 31` the ground, every single flip and **every pair**
give `106`, while deep sections reach `144`. So `[X]` **"bounded flip weight suffices" is false** —
the deep sections at large `h` are genuinely high weight, and this is why the census kept reappearing.

**Fence.** The refutation of `(K1^{++})` is a two-term hand check and is certain. The claim that
`160` is the *maximum* at that cell is **not** proved — the solver's branch list was capped, so
`\max_F v(e_{31}) \ge 160` is what is established. `(K1)` itself is untouched: this kills a proposed
route to it, not the statement.

**The prize is not proved.**

### THE PRODUCT FORM AND THE MOMENTS `[P]`+`[T]` (new, 2026-09-11)

Harness `experiments/ns1003dh_moments.py`, M1–M5 PASS.

**(P) The product form.** Flipping class `c` multiplies `P` by `(1-ζ^cX)/(1+ζ^cX) = 1 - 2w_c` with
`w_c = ζ^cX/(1+ζ^cX)`, so

$$P_T(X)\;=\;P_V(X)\prod_{c∈F}\bigl(1-2w_c\bigr).$$

Every factor is `1` mod `2` — **octave rigidity is now visible on the page** — and expanding the
product makes level `r` of the digit ladder the `r`-th elementary symmetric function
`e_r(\{w_c\}_{c∈F})`: the divided-power (Witt) grading. Level `1` is linear, which *is* `S1'`;
level `2` is `e_2`, whose `\mathbb F_2` form is the Witt carry `(e_1^2-p_2)/2` — a genuine quadratic
form, and that is the precise reason the census kept coming back.

**(M) The moments.** Summing over all `2^m` sections is free, because
`(1+ζ^cX)(1+ζ^cY)+(1-ζ^cX)(1-ζ^cY) = 2(1+ζ^{2c}XY)`:

$$\sum_T e_j(T)^2 \;=\; 2^m(-1)^j q_j,\qquad\qquad \sum_T e_j(T)\overline{e_j(T)} \;=\; 2^m\binom{m}{j}.$$

The first vanishes **exactly in the corner** — the same dividing line the fold gives, reached
independently. The second is a Parseval identity: positive, so *some* section is non-degenerate at
every layer. It says nothing about the minimum, which is the honest reason `(K1)` is not a soft
consequence of any averaging argument.

**(B) The full circle.** `\prod_{c<h}(1+ζ^cX) = \sum_j ζ^{j(j-1)/2}\binom{h}{j}_ζ X^j`, and

$$v\Bigl(\tbinom{h}{j}_ζ\Bigr) \;=\; h - 2^{v_2(j)}\qquad (1\le j\le h-1),$$

because in `\prod_{i=1}^{j}(1-q^{h-j+i})/(1-q^i)` the numerator valuations `2^{v_2(i-j)}` cancel the
denominator valuations `2^{v_2(i)}` termwise except at `i = j`, which contributes `v(2) = h`.
Dividing by the two wall factors writes the ground as an explicit convolution
`e_j(V) = \sum_{u+n=j} a_u c_n`, `v(a_u) = h-2^{v_2(u)}`, `v(c_n) = 2^{\min(a+β,k)}-2^a`; off the
corner the `u = 0` term strictly dominates (`2^a(2^b-1) < 2^{a+b} \le h/2 \le h - 2^{v_2(u)}`),
giving **T1 for the ground a third independent time**. M5: `1111` cells.

**Fence.** (P), (M), (B) are proved and verified. They do not close the corner.

**The prize is not proved.**

### THE FOLD — one identity, and the wall calculus is gone `[P]`+`[T]` (new, 2026-09-11)

Harness `experiments/ns1003dg_fold.py` (15 s, stdlib), F1–F7 all PASS.

Everything above this line was built by hand: divided differences, wall functions, displacement
calculus, census, coset search. All of it is a corollary of **one identity**, and the identity is
forced by the fact that the two lifts of a class are *negatives of each other*.

#### (F) The fold

For a section `T` with `s_c = ε_cζ^c`, put `P_T(X) = \prod_{c∈V}(1+ε_cζ^cX) = \sum_j e_j(T)X^j`.
Then `(1+ε_cζ^cX)(1-ε_cζ^cX) = 1-ζ^{2c}X^2`, with `ε_c^2 = 1` — **the sign cancels**. Hence

$$\boxed{\;P_T(X)\cdot P_T(-X) \;=\; \prod_{c∈V}\bigl(1-ζ^{2c}X^2\bigr) \;=\; Q(X^2)\;}$$

and the right-hand side **does not depend on the section**. Comparing coefficients of `X^{2n}`
(odd coefficients cancel identically):

$$\textbf{(F)}\qquad \sum_{u+w=2n}(-1)^u e_u(T)\,e_w(T) \;=\; q_n .$$

This is the crystalline fold made exact: `P_T \mapsto Q` is Frobenius, `P_T(X)P_T(-X)` is its norm,
and `Q` is the ground one octave down. `S2`'s Frobenius tower is exactly **(F) read mod 2**.

#### (G) The ground, in closed form, with no wall function

`Q(Y) = (1-Y^h)/\bigl((1-Y)(1-ηY)\bigr)` with `η = ζ^{2d}`, so for `n ≤ h-2`

$$\textbf{(G)}\qquad q_n \;=\; 1+η+\cdots+η^n \;=\; \frac{1-η^{\,n+1}}{1-η},\qquad
 v(q_n)=v(1-ζ^{2d(n+1)})-v(1-ζ^{2d}).$$

With `v(1-ζ^t) = 2^{\min(v_2(t),k)}` and `∞` iff `2h \mid t`, and `a = v_2(d)`, `b = v_2(n+1)`:

| | |
|---|---|
| `a+b < k` | `q_n ≠ 0` and `v(q_n) = 2^{a+1}(2^b-1)` |
| `a+b ≥ k` | `q_n = 0`, **exactly** |

No cap case ever occurs: the cap and the vanishing are the same condition. F2 checks all `1235`
cells at `h = 8,16,32`. **This is `§96`'s wall function, derived in two lines instead of measured.**

#### T1, with no case analysis, no phases, no census

Take `n = j` in (F) and split off the diagonal `u = w = j`:

$$\textbf{(\*)}\qquad (-1)^j e_j(T)^2 \;+\; 2\,Σ_j(T) \;=\; q_j,\qquad
  Σ_j(T)=\sum_{u<j}(-1)^u e_u(T)e_{2j-u}(T).$$

**Off the corner** (`a+b<k`): `v(q_j) = 2^{a+1}(2^b-1) < 2^{a+b+1} \le 2^k = h = v(2)`, so
`v(2Σ_j) \ge h > v(q_j)` and the two terms of `(\*)` **cannot cancel**. Therefore

$$2v(e_j(T)) = v(q_j),\qquad\text{i.e.}\qquad v(e_j(T)) = 2^a(2^b-1)\quad\text{for EVERY section.}$$

That is T1 — previously a `[P]` with a hand-built proof and an octave-gap lemma — in **three lines**,
and the hypothesis `2h \nmid d(j+1)` is revealed as nothing but `q_j ≠ 0`. F3: `6192` cells, PASS.

#### The corner is exactly `q_j = 0`, and there (\*) becomes a recursion

**In the corner** (`a+b ≥ k`) `q_j` vanishes identically and `(\*)` collapses to `e_j(T)^2 = \mp 2Σ_j(T)`:

$$\textbf{(C)}\qquad 2\,v(e_j(T)) \;=\; h \;+\; v\bigl(Σ_j(T)\bigr).$$

The octave `h` in (C) **is** `v(2)`. Every "`h`" that this campaign has been tracking — the octave
gap, the protected zone, the `2h` and `3h` thresholds of the digit ladder — is this one `v(2)`
appearing in this one identity. F4: `728` cells, PASS.

#### Octave rigidity — the only mechanism there ever was

`-1 ≡ 1 \pmod 2`, so flipping a lift changes `e_j` by a multiple of `2`:
`e_j(T) ≡ e_j(V) \pmod 2` (this is `S1`). Since `v(2) = h`:

$$\textbf{(R)}\qquad v(e_j(V)) < h \;\Longrightarrow\; v(e_j(T)) = v(e_j(V))\ \text{ for every section.}$$

**Below one octave the section is invisible.** F5: `8352` cells, PASS. Together with T1 (whose value
`2^a(2^b-1) < 2^{a+b} \le h` is *always* under the octave) this says: the max equals the ground
except in the corner *and* above the octave. `L1`, `§120`'s domination, and the "protected zone" of
`L14(b)` are all this one line.

#### Even layers are free, by Lucas, in one line

`m = h-2 = \underbrace{1\cdots1}_{k-1}0` in binary, so `\binom{m}{j}` is odd exactly when `j` is
even. With `e_j(T) ≡ \binom{m}{j} \pmod{\mathfrak p}`: **`v(e_j(T)) = 0` for every even `j` and every
section**, hence `e_j(T) ≠ 0` there with no argument at all. F7. Half of `(K1)` is free.

#### The ladder, and the honest frontier

By the flip expansion `e_j(T)=\sum_{G⊆F}(-2)^{|G|}ζ^{σ(G)}e_{j-|G|}(V\setminus G)`, the class of
`e_j(T)` mod `2^{r+1}` is a polynomial of **degree `\le r`** in the flip indicator `f∈\mathbb F_2^V`:

| level | the map `F \mapsto e_j(T)/2^r \bmod 2` | consequence |
|---|---|---|
| `0` | **constant** (`= e_j(V)`) | rigidity (R) |
| `1` | `\mathbb F_2`-**affine**: `e_j(V)/2 - \sum_{s∈F}ζ^se_{j-1}(V\setminus s)` | `\max_F v = h+i^*`, `i^*` a greedy `\mathbb F_2` distance — **`S1′` derived, not guessed** |
| `2` | **quadratic** — the carry of the level-1 form | open; *this is where the census came from* |

F6 verifies level-1 affinity directly and checks `h+i^*` against exhaustive maxima. At `h=16`, wall
`d=8`, layer `j=7` the exhaustive profile is `\{22:8192,\;24:8192\}` — a single `\mathbb F_2`
condition splitting the `2^{14}` sections exactly in half, which is precisely what an affine level-1
map predicts.

#### What this retires, and what it does not

Retired as *derived corollaries*, not deleted: `L1` (octave gap) `⊂` (R); `T1` `⊂` (\*) off the corner;
`§96`'s wall function `⊂` (G); `S2`'s Frobenius tower `=` (F) mod 2; `S1′` `=` level 1 of the ladder;
`L14(b)`'s protected zone `=` `v(q_j)<h`. The `4,8,16` of §§114/`S1′` are, finally, `v(2)=h`.

**Not retired.** The corner max above the octave — `(CM)` — is still open, and the fold says exactly
why: level `2` of the ladder is quadratic over `\mathbb F_2`, and a quadratic form is where a
"census" is unavoidable unless something else breaks it. The hill-climb reported in the decisive-cell
note above is now understood to be **unreliable**: at `h=64`, `d=32`, `j=31` it returned `148`, which
is *below the ground* `154`, because a `52`-dimensional single-flip hill climb cannot reach an
isolated deep point. `[X]` — **the `146`/`148` samples for that cell are withdrawn; they were local
optima, not evidence about the law.** The cell's true max is `\ge 154` (the ground attains it) and
`(K1^{++})`'s ceiling `5h/2-6 = 154` is therefore **met, not yet exceeded**; whether it is exceeded
is exactly whether the law's `160` is attained. **Still not settled.**

**Fence.** (F), (G), (\*), (C), (R) and level-1 affinity are proved and verified. `(CM)` is open. The
corner above the octave is one quadratic `\mathbb F_2` problem, named and localized, not a census
over `2^{h-2}` sections.

**The prize is not proved.**

### C1 — the residue needs `4 \mid d` **and** `4 \mid (j+1)` `[P]`

Since `a ≤ k−1` and `b ≤ k−1`, the surviving condition `a + b ≥ k+1` forces `a ≥ 2` **and** `b ≥ 2`.
So what is left of `(K1)` for the wall-pair family is exactly
$$4 \mid d \quad\text{and}\quad 4 \mid (j+1).$$
The old corner `a+b ≥ k` forced only `2 \mid d` and `2 \mid (j+1)`. Both the wall and the layer must
now be divisible by four — a parametric statement, not a count.

### What T1 corrects

The campaign has taken `h \mid d(j+1)` to be "the corner" — the locus where §120's domination fails,
because the *folded* quantum integer `[j+1]_{ω^d}` (`ω = ζ² = ζ_h`) vanishes there. **That is the
wrong dividing line.** The record's own crystal is `[j+1]_{ζ^d}` at the full conductor, and it
survives one step further. The true corner is
$$2h \mid d(j+1)\qquad\text{i.e.}\qquad v₂d + v₂(j+1) ≥ k+1 ,$$
and the entire stratum `a + b = k` — everything the campaign called "the corner boundary" — is
**closed for every section by one line**.

NS1003 §126's corner column (`d = h/2`, `j ≡ 1 \bmod 4`) is the case `b = 1` of T1: there
`a = k−1`, and `2^a(2^1−1) = 2^{k−1} = h − 2^{k−1}`. §126 reached it by Theorem 41 plus an explicit
evaluation of `e_1`; T1 subsumes that route and is shorter. §126's mod-`4` law (`j ≡ 3 \bmod 4` ⟹
`v > 2^a`) is independent content and stands.

### Where the phases become relevant

By L1 the section can only matter when the ground is at least one octave deep, and by L2 that happens
exactly when the crystal dies, `a + b ≥ k+1`. So:

> **The phases enter exactly at `2h \mid d(j+1)`, and nowhere else.**

That is the whole open set for the wall-pair family, and it is one octave deeper than where the
campaign's domination argument stopped.

---

## 2. Findings log

**2026-09-11 · Finding 1 — `THE_COMPLETE_CHAIN.md` is scoped to cyclotomic lines `[D]`.**
Committed as `notes/AUDIT_COMPLETE_CHAIN_SCOPE_20260911.md`. Its necessary half is sound and is the
repository's best structural asset (`(E0)` is an *equality*, so `(S)`+`(C)` are the problem restated,
not a route). Its sufficient half is four or five hypotheses, not two: its own successor audit
(2026-09-08, one day later, banked as §75) says at `:63–66` that it "derives the gap form only for a
cyclotomic line", and that the general-line bridge is **not** `(K1)` but B129(b)'s extremality clause,
retracted on measurement at B130. Three internal open-lists disagree with each other and none
mentions the general line. `:495–497` repeats a sentence §76 retracted `[X]`.

**2026-09-11 · Finding 2 — the octave mechanism `[P]`+`[T]`.** §1 above. Measured first as a
section-independence phenomenon on the corner boundary, then found to be two banked facts plus a
three-line lemma nobody had stated in general. Route note: §126 reached the `b = 1` case the long
way round (Theorem 41 plus an explicit evaluation of `e_1`); T1 subsumes that and is shorter.
§126's mod-`4` law is independent content and stands.

---

**2026-09-11 · Finding 3 — the fold descent is tight; T1's off-by-one does not recur `[T]` (dead end).**
Probe (ii) below, executed. NS1002 §27(b) descends a gap of length `L` at conductor `n` to gaps of
`⌊L/2⌋` at `n/2` and certifies period `M = 2^{⌈\log_2(L+1)⌉}`; its consequence (ii) claims tightness.
Measured exhaustively over **all** `2^n` subsets at `n = 8` and `n = 16`: for every attained gap
length, the *minimum* actual period over all sets with that gap equals the certified period exactly
(`L = 1,…,7,15`; `0` sets below the certificate). The bound is attained, not conservative. So the
descent concedes nothing, and the suspicion T1 generated — that arguments phrased on the fold are
systematically one octave weak — is **specific to §120's energy identity, not a habit of the
campaign**. Probe closed negative (`explore192.py`).

**2026-09-11 · Finding 4 — S2 is owned, and the answer point itself is the live risk `[M]`+`[D]`.**
Correcting my own Finding 1's extrapolation: the 2026-09-08 audit was auditing `THE_PROOF` and
`THE_COMPLETE_CHAIN`, and was right that *those* are scoped to cyclotomic lines. But the O026 lane
had already moved to **general pencils** at §123 (2026-09-06), where it retracts the coordinate-line
margin `[X]` — "this is the `x^k` coordinate line; free-row pencils reach `C(128,62)`" — and carries
the census-bearing free-row pencils through §§124–125, 136–146 to one field statement at conductor
`256`, `(IB′)` (§145). So the general line is owned. **What is exposed instead is quantitative, and
it is worse.** At the answer point `a^* = 8193` the extremal census is a multiple of
`C(128,62) = 2^{124.082}` against the budget `ε^*|𝔽| = 2^{126.857}`, and every round of analysis has
found more families:

| round | extremal census | margin |
|---|---|---|
| §123 | `1.00·C(128,62) = 2^{124.08}` | `+2.78` bits |
| §146 (quadratic pencils) | `1.25·C = 2^{124.40}` | `+2.45` bits |
| §§162–164 (five-set identity) | `1.35·C = 2^{124.52}` | `+2.34` bits |
| *if the `π`-pencil's `0.94·C` is disjoint* | `2.29·C = 2^{125.28}` | `+1.58` bits |
| **safety at 8193 is FALSE at** | `6.84·C = 2^{126.857}` | `0` |

Reproduced independently; my arithmetic matches the scoreboard's to rounding. **The binding risk is
not that safety at `8193` is unprovable — it is that safety at `8193` may be false.** There is
precedent: §115 already moved the answer point once, from `a^* = 4097` to `8193`, when the two-term
lines were found to pierce. The trajectory `1.00 → 1.25 → 1.35`, with a second family at `0.94`
whose disjointness is exactly the open "distinctness" question, is the live front. A factor of `6.84`
kills it.

**2026-09-11 · Finding 5 — the flip perturbation's leading digits are positions-free `[P]`+`[T]`.**
§1's L1″/L1′/T1′. L1 only said `≥ h`; the leading digit of *every* order is exactly
`\binom{|F|}{t}\binom{h−2−t}{j−t} \bmod 2` — two Lucas parities, one in the flip count and one in
the layer, **and the flip positions never appear**. Verified on `3\,219\,365` (wall, section, layer)
triples at `h = 8, 16, 32` with sections exhaustive at `h = 8, 16` (`t = 1`), and for `t ≤ 4` at
`h = 8`; the positions-free property checked directly by varying patterns at fixed `|F|`. The
consequence T1′ is aimed exactly at the open row `j ≡ 3 \pmod 4`, and closes the stratum
`d = h/2`, `j ≡ 3 \pmod 8` **conditional on** `v(\text{ground}) = h` there, which I re-measured to
`h = 256` but which remains `[M]` (§114), its proof being the standing second-digit wall.

**2026-09-11 · Finding 7 — T1′ reaches exactly one stratum, and the `[M]` it rests on is now
wall-free `[T]`+`[P]`.** Scanned the whole deep region `a+b ≥ k+1` for `v(\text{ground})`
(grounds only, cheap): every deep stratum lies in `j ≡ 3 \pmod 4` (which is C1 restated), and
`v(\text{ground}) ≤ h` happens **only** at `b = 2`. So T1′'s reach is one stratum, measured rather
than hoped. Its conditional input then reduced, in §1's L2′, to a statement about the half-circle
alone. Two by-products: `v(p_t) = h − 2^{v₂t}` derived from the `q`-Legendre formula (independent
re-derivation of §125(b)), and the term table above.

**2026-09-11 · Finding 8 — the reduced statement is one line of a conductor-free law `[T]`.**
§1's L3. Probing the wall-free sum at *every* odd cutoff rather than only the needed ones turned
the residue into a complete law whose value depends on `v₂((j+1)/2)` alone and **not on `h`**,
exact at `h = 8…128`. The `b = 2` ground law is its `e = 1` line. This is the night's sharpest
reduction: an `[M]` that began as "the second digit of a corner ground" is now "an even number of
equal-depth half-circle records cancel exactly one digit".

**2026-09-11 · Finding 9 — the Berlekamp framing, and a no-go for the campaign's only tool
`[P]`+`[T]`.** §1's L4. Asked whether the problem is an algorithm over bits: it is — a gap is a
short LFSR, `(TOE)` is "the BM discrepancy never vanishes", and by the assignment lemma that is a
minimum-cost assignment whose tightness is decided by the **parity of the optimum's multiplicity**.
For an odd wall the cost matrix is the ruler–Toeplitz matrix, its zero set is a **checkerboard**,
and the optimal count is `\lceil n/2\rceil!\lfloor n/2\rfloor!` — factorial, hence even for
`n ≥ 3`. So the ultrametric method is tight exactly at `q ≤ 1` and blind for `q ≥ 2`. Two
by-products: the assignment lemma is the campaign's mechanism with the ring removed (`μ = 1`
everywhere it has succeeded, `μ` even everywhere it is stuck), and the naive refinement
"`v(\det) = ` the least cost level of odd multiplicity" is **false** (`480/1116`) — the levels
interfere, so parity alone does not decide. Also recorded: **Reeds–Sloane** (shift-register
synthesis mod `m`, the `ℤ/2^k` generalisation of Berlekamp–Massey) appears **nowhere** in this
repository, despite `M.descent_is_berlekamp_massey` being a live corpus node.

**2026-09-11 · Finding 10 — the Reeds–Sloane lead, chased and closed `[P]`+`[T]`.** §1's L5.
Over a DVR the Reeds–Sloane output is the elementary-divisor profile, so I computed it. The
profiles came out concentrated: exactly two divisors vanish, the rest are positive, and the
mod-`𝔭` matrix is always the checkerboard of rank exactly `2` — proved from `𝔭 \mid 2` plus §28's
Lucas, verified on `9\,900` windows. So the shortest LFSR over `𝔽₂` has length `2` regardless of
how much of the sequence you feed it. The lead does not break the problem; it **relocates the
wall precisely**, from "the second digit is hard" to "the first digit is empty, uniformly", and it
unifies L4b (permanent side) with L5 (rank side) as one fact. Reeds–Sloane itself: the 1985 SIAM
paper is paywalled and the Wikipedia entry is a stub; the directly relevant modern reference is
Springer's *iterative algorithm for parametrization of shortest length linear shift registers over
finite chain rings* (Des. Codes Cryptogr., 2016), also paywalled — worth obtaining, since
`ℤ[ζ]/𝔭^m` is exactly a finite chain ring.

**2026-09-11 · Finding 11 — where the sections first bite `[T]`.** §1's L6, following the
Kuijper–Pinto reference the user supplied (arXiv:1201.5921, *An iterative algorithm for
parametrization of shortest length shift registers over finite rings*, Kuijper & Pinto 2012 — the
open version of the paywalled Springer paper). Its content for us: over `ℤ/p^r` the right object
is a `p`-basis of `2r` vectors, one pair per level, with a Predictable Leading Monomial property,
and Lemma 4.9(iii) resets one discrepancy per level each step — the levels are independent
bookkeeping and complexity is built by **lifting**. Theorem 4.12 parametrizes the whole *set* of
shortest feedback polynomials. Notably the paper does **not** connect to Smith normal form or
Hankel ranks, so the elementary-divisor framing of L5 is complementary to it. Acting on that: I
measured the first jump `d_3` and found it **section-free and wall-free at even windows**
(exhaustive over all `64` sections at `h = 8`), with the section able to enter only at odd
windows. So the section cube is invisible until the odd windows of the first non-empty level.

**2026-09-11 · Finding 12 — the flag law `[T]`.** §1's L7, following L6. At the antipodal wall
and the middle odd window the section's influence on the first jump is completely described:
`d_3 = h+2+2t`, `t = 0…2^{k−2}−1`, the level sets affine of codimension `t`, so `\Pr[t] =
2^{−(t+1)}`. Endpoints `h+2` and `3h/2`, step exactly `2`, `2^{k−2}` levels — all three matching
the closed form at `h = 8` (exhaustive), `16`, `32`. The flag's first condition is the odd-class
flip parity, which the campaign reaches independently at §§110–111 from the singles' span; this is
a second, unrelated route to the same functional. **Consequence: `d_3 ≤ 3h/2` uniformly over the
section cube** — an explicit ceiling of exactly the shape every safety argument here has wanted,
though for one level and one wall rather than for `(TOE)`.

**2026-09-11 · Finding 13 — the route stated as one sharp inequality `[M]`.** §1's L8. Asked
whether the flag law iterates, I measured the elementary-divisor profile of `4×4` windows: at the
antipodal wall's middle window it is `(0,0,h/2,h/2)` — **completely section-free**, `v(\det) = h`.
Then the general bound: over all walls, windows, sections and `q ≤ 3`, `\max v(\det) = 3h/2`
exactly, at `h = 8` (exhaustive, `5\,376` minors) and `h = 16` (`13\,500` minors), with **zero
vanishing minors** — and the bound is attained, so it is sharp. Since `v(\det) ≤ 3h/2 < ∞` *is*
`(TOE)`, the whole route reduces to one inequality. The constant is the campaign's own: §91(e)'s
two one-wall waves agree to `3h/2 + 26` digits, L7's flag tops out at `3h/2`, the excess-`1` ground
is `3h/2 − 2^a`. Four appearances of one and a half octaves.

**Correction to Finding 4's emphasis.** I called the margin at `8193` "the live risk". Recomputing:
falsifying safety there needs `6.84·C(128,62)`; the known families give `1.35`, and π-pencil
disjointness would give `2.29`. That is a factor of three of headroom — a trend worth watching, not
an imminent falsification. The earlier phrasing overstated it.

**2026-09-11 · Finding 14 — `(TOE⁺)` attempted via §96, NOT proved; the bialternant route closed
`[P]`+`[X]`.** §1's L9. Asked to prove `(TOE⁺)` with the wall-function machinery, I took §96(a)'s
divided-difference identity together with §77's Schur identification and the bialternant
`s_λ = a_{λ+δ}/a_δ`. The attempt produced a genuine lemma — `v(s_i−s_j) = 2^{v_2(c_i−c_j)}`
regardless of the signs, hence `v(a_δ) = kh(h−4)/4 + 2^{v_2d}`, **section-free**, exact for every
wall to `h = 512` — which isolates all section dependence of a Toeplitz minor into `a_{λ+δ}`. But
it also kills the route: `v(a_δ) ∼ kh^2/4` against a target of `3h/2`, so the bialternant needs
relative precision `6/(k(h−4))`, which *shrinks* with `h` (`0.059\%` at `h = 1024`). Structurally
correct, numerically hopeless. `(TOE⁺)` remains `[M]`.

**2026-09-11 · Finding 15 — the Merkle/tiling framing is exact, and it names the wall `[P]`+`[T]`.**
§1's L10–L14, following the user's reading: *build and verify at every depth, prove the commitments
survive to the next depth, induct.* That tree is real and it is the **discrete Toda lattice**:
Desnanot–Jacobi on the Toeplitz minor `τ(q,w) = \det(p_{w+j-i})` is the Hirota bilinear identity
`τ(q,w)τ(q-2,w) = τ(q-1,w)^2 - τ(q-1,w+1)τ(q-1,w-1)` — a node's commitment from its two children
plus the sibling check one level down. `(TOE)` is then literally an induction on depth, and the
whole census over `2^{h-2}` sections is off the table.

What the induction runs into is not a hard case but **a structural wall, and the wall is `𝔽₂`**
(L11): the residue field has one unit, so at every valuation tie the leading digits of `τ(q-1,w)^2`
and `τ(q-1,w+1)τ(q-1,w-1)` cancel *identically*. `300/300` ties, no exceptions. The tropicalisation
of the Merkle recursion is never faithful — there is no genericity anywhere in this problem.

One digit deeper the law is exact and it is the octave again (L12): `v(A^2-BC)-2v(A) =
\min(2t_α, t_β, t_γ)` on unit depths — **squaring doubles, multiplication takes the min**. That
gives a free one-bit certificate (an odd `\min(t_β,t_γ)` breaks the tie), and then L13 explains why
the certificate is useless: the commitment field is a **palindrome**, so at the centre the two
siblings are *conjugate*, `t_β = t_γ` always, and the gate fires `0` of `20` ties. At the centre the
Merkle step is `α^2 - β\overline{β}` — **square versus norm** — so the commitment dies exactly when
a norm is a square, i.e. (Hilbert 90) when `β/α = δ/\overline{δ}`. That is the sibling collision, in
closed form, and it is the honest statement of what "the commitments survive to the next depth"
requires.

And L14 closes the loop with the leaves: T1 is **exactly sharp**. Off the corner the ground sits at
`2^{a+b}-2^a < h`, strictly inside the octave gap, so every section shares it; the corner minimum is
`v = h` exactly. The protected zone and the octave are the same set, to the digit. Inside the
corner the ground is still parametric — it depends only on `(k,a,b)`, single-valued on all `35`
cells to `h = 128` — but its closed form is open: `3h/2-2^a` fits `e = 1` at `k ≤ 5` and dies at
`(6,3,4)`.

*Negative banked honestly:* the refinement test that motivated this (does a level-1 tile refine with
bounded certificates at level 2?) returned **`0` varying `4×4` elementary-divisor profiles over
sections at `h = 16`, at every wall and window**. The Smith profile of a window is section-free; the
section moves individual minors, not the commitment. So the induction must run on the *minor
recursion*, not on the tiles — which is what L10 does.

**2026-09-11 · Finding 16 — `(TOE)` is false `[X]`+`[P]`+`[T]`.** §1's L15, and
`notes/TOE_REFUTED_20260911.md`. Chasing the Merkle induction of Finding 15 to the point where the
commitment tree actually has a dead node turned up a proved, parametric, section-free family of
**vanishing** Toeplitz minors inside `(TOE)`'s own claimed range `Q ≤ m`. The criterion is a parity
count on the fold: `μ = \min(\#\text{even}, \#\text{odd})`, and the whole rectangle
`μ < w ≤ m/2`, `h-m+w ≤ Q ≤ h-w` vanishes for every section. The mechanism is one line —
`s_c^{e+h} = (-1)^c s_c^e` because `h` is even — so the exponent window, once it spans `h`, folds the
alternant's columns onto an involution with unequal eigenspaces.

This was **not** a hunt for a counterexample; it fell out of L13. L13 said the Merkle induction can
only fail at the palindromic centre, where the step is *square versus norm*; the zero-set scan then
found the failures at exactly `w = m/2` — the centre — and nowhere else that is forced. **The
prediction and the failure coincide**, which is the best evidence so far that L10–L13 identify the
real mechanism rather than a re-description.

Three independent verifications: exact arithmetic in `ℤ[ζ_{2h}]`, reduction mod primes
`p ≡ 1 \pmod{2h}`, and the eigenspace proof. And the refutation is *sharp*: `(K1)` (`Q = 1`) is
provably outside the rectangle, and every family the campaign actually closed is parity-balanced,
hence outside it too — which explains why the conjecture survived `200\,000`-odd tested minors.

**2026-09-11 · Finding 17 — the corner stratum `b = 2` is closed, and L2′ is now proved `[P]`+`[T]`.**
§1's T2. The half-circle functional equation `Φ(ζX)(1+X) = Φ(X)(1-X)` — one line, from
`ζ^h = -1` — turns out to be the missing tool. It proves L2′ (`v(φ_t) = h-2^{v_2 t}`) in three
lines where that had been measured; it gives the second digit of every odd-index half-circle record
(`d_t = 1` iff `t ≡ 3 \bmod 4`, by a `\binom{t}{2}+\binom{t+2}{2}` consecutive-parity argument); and
that in turn proves the partial-sum law `v(T_j) = h` for `j ≡ 3 \bmod 8` — **exactly the `[M]` that
Finding 7 left as the one live obligation of this run.**

With the ground pinned at depth `h`, L1′ pushes the first-order flip term to `h+1` and the factor
`(-2)^t` pushes the rest to `2h`, so `v(e_j(T)) = h` for *every* section. That is `(K1)` on the whole
corner stratum `b = 2`, unconditional, at every conductor — and T1′ becomes unconditional with it.

The residual corner is `a ≥ 3` **and** `b ≥ 3` — §114 closes `a = 2` (every section at
`3h/2 − 4`), T2 closes `b = 2`, and at the prize conductor that leaves **13 cells**. Measured there
(`b = 3`, walls `h/2` and `h/4`, `h = 16…64`): `v(e_j(T))` sits in a narrow band around the ground
(`[\text{ground}−4, \text{ground}+7]`) and **nothing vanishes** in `32\,988` section-layer samples,
sections exhaustive at `h = 16`. The ground is deeper than `h+1` there, so T2's argument does not
run — the flip term and the ground compete — but the functional equation computes `φ_t` digit by
digit, so the corner table is a finite computation rather than a mystery. That is the next target.

L14's table also **confirms §114's off-diagonal corner law on all `21` cells in its regime** and
**contradicts its diagonal clause on `5` of `8`** — flagged for reconciliation in §1's T2, not
retracted, since §114 reports testing one conductor further than this scan reaches.

**2026-09-11 · Finding 18 — the tiling picture is literal, and it names the coordinate `[P]`+`[T]`.**
§1's L16, answering the ball-tiling / Poincaré-disk reading. Three of its parts are theorems. The
ball tree of `O_K` **is** the infinite binary tree, because the residue field is `𝔽_2` — digits are
Merkle bits with no analogy in between. "Earlier commitments persist, later ones cannot disturb
them" **is** the ramification filtration: `G_i = \{σ_a : a ≡ 1 \bmod 2^{\lceil\log_2(i+1)\rceil}\}`
from the one-line computation `σ_a(π)-π = ζ(1-ζ^{a-1})`, a decreasing chain of normal subgroups
whose jumps sit exactly at the octaves `1,3,7,15,\dots`. And T1 becomes geometry:
`v(e_j(V_d)) = v(1-ζ^{d(j+1)}) - v(1-ζ^d)` is a **tree distance**, with the corner exactly the
locus where the far point falls onto the root.

The stabilizer reading also explains the run's earlier measurements. Conjugation `σ_{-1}` has depth
`2`: it fixes digits `0` and `1` and moves everything below. So the leading digit is
conjugation-blind — that *is* L11's `𝔽_2` obstruction — the valuation field is palindromic (L13),
and every Hirota excess is even and `≥ 4`, as measured.

**Two towers, not one `[D]`.** Room grows toward the root in the *minor* tree (`D_q` convex
increasing) and **not** in the *fold* tower, where §27(b)(ii) proves the opposite — *"conditions are
conserved … no level can be cheap"*. The room the earlier arc did prove is session 393's separation:
pairwise distances `≥ 129 > 126`, each element alone in its own unique-decoding ball.

**The decisive negative, and it is the same one session 394 found `[T]`.** 394 formalised this
induction and split it: *linear coupling closes at `2^{124.15}`, free coupling leaks `8` bits per
level and fails.* Measured here: the Hirota step is **not** determined by `(v, t)` of the previous two
levels (`107` clashes at `h = 8`, `67` at `h = 16`), and the smallest digit width that does determine
it is `3` at `h = 8`, `12` at `h = 16` — **growing with the conductor**. So the Merkle step is not a
bounded-state automaton: 394's free branch, and §88's unbounded fine state, from a third direction.
The width is finite and modest at any fixed conductor, and the prize names one — so the induction is
a finite computation at `256`, not a parametric automaton.

**And the picture's own answer to "can the root fit all the balls".** Yes: `D_4 = h` against the
`h-2` bits of a section, and `D_q` is convex increasing, so room grows toward the root. But the
Smith profile that measures that room is **section-free** — the balls fit and the tiling invariant
cannot tell them apart. The coordinate that can is the **unit depth** of L12, which at `h = 8`,
`q = 1` takes four values where the valuation takes one. So the tiling induction is real, and it has
to be run below the valuation. That is the most useful thing this reading produced.

**2026-09-11 · Finding 19 — the proof object, printed `[P]`+`[T]`.** §1's L17. Because the residue
field is `𝔽_2`, a proof of `e_j(T) ≠ 0` can only be *a digit index plus an authentication path to
that digit*, with every combine an XOR and every check local. For T2 the path is four levels — half-
circle leaves chained by the functional equation, an XOR aggregation that kills depth `h−1` and
survives at depth `h`, two divided differences for the wall pair, and one line putting every flip
term deeper. It verifies on `54` (layer, section) instances to `h = 64`, and it never enumerates a
section: the section appears once, only to be shown deeper.

This makes "open" concrete. A stratum is closed exactly when its level-`2` line — the ground
valuation — is pinned; `b = 2` by T2 and `a = 2` by §114. On `a ≥ 3` and `b ≥ 3` there is no path,
and by L16(h) there is no uniform way to manufacture one, so the remaining `13` cells at conductor
`256` have to be done one at a time.

**2026-09-11 · Finding 20 — the crystalline tree, built, with one leaf opened `[P]`+`[T]`.** §1's
L18. The tree is the fold and the hash is a unit division: siblings are `x` and `-x = ζ^hx`, the
merge is `(f(x)+f(-x))/2`, the witness is the odd part, and on the coefficient side this is exactly
NS1002 §27's fold lemma — the crystalline tree and the campaign's fold tower are one object from two
sides. A path for one leaf is five siblings and five unit divisions, and it verifies against the
root.

Two things it settles concretely. **Binding is arithmetic**, not a hash assumption: a tamper of
`2`-height `\mathrm{ht}(δ)` makes the division fail at level `\mathrm{ht}(δ)+1` — measured on the
nose — and the root equality catches whatever the divisions do not, because the fold is injective and
`ℤ`-linear. **Consistency is recomputed, not tested**: corrupting one leaf of a rate-`1/4` codeword
by `1` makes the level-`1` division refuse outright, with no sampling and no soundness error.

And it isolates what is *not* proved. All of that is the verify direction, which is arithmetic. The
decode direction on a corrupted word has a branch, and a wrong branch is silent exactly when a record
vanishes — `CRYSTALLINE.md`'s "vs-zero branch". That is the only place `(K1)` is needed, and this
harness does not touch it.

**2026-09-11 · Finding 21 — the vs-zero branch, built, and it is empty at rung 3 `[P]`+`[T]`.**
§1's L19. The branch has an equation — `SAFETY.md` §2's lift form `e_3(S) = w^g(C+Ψ(d))` — and the
whole of it is reconstructible from one observation: flipping the address bits on `d` negates exactly
the `3`-subsets with odd overlap, so `e_3(T_d) = e_3(T_0) - 2Φ(d)`. Mod `2` that makes `Ψ` `𝔽_2`-linear
in one line (`|A∩(d_1⊕d_2)| ≡ |A∩d_1|+|A∩d_2|`), which is the fiber law — *one merge is
unique-or-free* — and on a single flip `Ψ(e_s) = y^se_2(V∖s)`, the leave-one-out pair map, whose sum
is `SAFETY.md` §3's `σ_3(d)+e_1d^2+e_2d`.

The best part is measured, not designed: exhaustively over all `2^8` folds at `h = 8`, the digit-`0`
certificate `F ≠ 0` kills the branch at **every** node except **exactly four** — the antipodal wall
pairs `ℤ/h∖\{c,c+h/2\}`, which is *precisely the family T1 and T2 are about*. On those,
`C ∉ \operatorname{im}Ψ` and digit `1` finishes it. That is `CRYSTALLINE.md`'s two-digit protocol
falling out of the arithmetic: mod `2` for the generic node, mod `4` for the wall pair.

`(K1)` enters at exactly one place — the exact branch `\{T : e_3(T) = 0\}` is empty by ℤ-safety(3)
(O026 §79, proved) — and that is the entire content of binding at a node. And the digit budget makes
it unconditional for a finite protocol: coefficients bounded by `\binom{m}{3}` mean a mod-`2^k` zero
is an exact zero for `k ≥ \lceil\log_2(\binom{m}{3}+1)\rceil ≤ 3\log_2h`, so the mod-`4` statement
`CRYSTALLINE.md` flags as open above `h = 32` is an optimisation, not a dependency. Rung `3` only;
the other interior rungs are still open.

**2026-09-11 · Finding 22 — crystalline is a boolean circuit, and a small one `[P]`+`[T]`.** §1's
L20. Bit-slicing `ℤ[y]/(y^h+1)` — `plane[b]` an `h`-bit word holding bit `b` of every coefficient —
turns every ring operation into whole-word booleans: add is a ripple carry across planes, `×ζ^e` is a
**negacyclic rotation** (rotate, then negate the wrapped coefficients, because `y^h = -1`), and
**halving is dropping plane `0` — zero gates, pure rewiring.** That last one is `v(2) = h` cashed out
in hardware: the unit division the whole protocol rests on is a rewire, and its legality test is one
word comparison.

Measured at `h = K = 16`: one merge is `81` word-ops (`1296` gates), one witness `241` (`3856`), a
full five-level path `405` word-ops. Checked against L18's integer implementation bit for bit,
`1500` cases, `0` failures. **No multiplier and no divider appear anywhere.**

Two things worth keeping. The verifier is **straight-line**: three different words, including one
with much larger coefficients, give identical op counts — utility 5's "no transcript-dependent
branching" checked rather than asserted. And the `𝔽_2` layer of L19 collapses to **one `h`-bit
word**: `Ψ(d) = σ_3(d) ⊕ e_1d^2 ⊕ e_2d` is three rotate-and-XOR chains, and the digit-`0` certificate
is a single comparison `F ≠ 0`. Binding at a node costs a handful of word operations — no hash, no
sampling, no challenge.

**2026-09-11 · Finding 23 — the skeleton, with the baggage dropped `[P]`+`[T]`.** §1's SKELETON.
Asked for the most elegant parametric inductive proof; it is four one-line identities. **S1** the
lift form (`e_j(T) = e_j(V) - 2Φ(d)`, so every section agrees with the ground mod `2`); **S2** the
Frobenius tower (`e_j(T)^{2^r} ≡ e_j(ζ^{2^rV}) \bmod 2`, section-free, one conductor lower per
level, bottoming out at `\binom{m}{j}` — §28 in one line); **S3** duality `j ↔ m-j`; **S4**
ℤ-safety(1,2,3). The induction is the only one the problem admits: each step **squares and halves
the conductor**.

**At `h = 8` that is a complete proof** — the residue is empty, with no census, no section
enumeration and none of this run's machinery. At `h = 16` the residue is `0.1\%` of cells, every one
within `1` of the middle layer `m/2` (where duality gives nothing), and the largest family is
exactly the wall pairs `ℤ/h∖\{c,c+h/4\}` at `a+b = k+1` — **the corner**.

So two independent routes — the octave chain (T1, T2, L14) and the skeleton — stop at the same
place. That is the strongest evidence this run produced that the corner at the middle layer *is* the
problem, not an artefact of one method. Everything else banked today is commentary on these four
lines.

**2026-09-11 · Finding 24 — the residue is one family: the middle layer with `16 \mid d` `[P]`+`[T]`.**
Generalising L19's digit-`1` test from `j = 3` to every layer (it is the same one-line
`𝔽_2`-linearity) collapses the skeleton's residue almost completely. S1 + S2 + S1′ certify every
(fold, layer) cell in every scan — `h = 8` exhaustive, samples at `16, 32, 64` — **except the middle
layer of the wall pairs with `16 \mid d`**. Every uncertified cell has `a = v_2(d) ≥ 4`; every
certified one has `a ≤ 3`.

That is exactly NS1003 §114's locus — *"at the middle layer the first rung is solvable if and only
if `16 \mid d`"* — reached from a completely different direction, which confirms both. And `16 = 2^4`
is the wall's depth, §99's *"four folds above an odd horizon"*.

So the elegant chain now reads: two identities (S1, S1′), one tower (S2), a duality (S3) and a proved
base (S4) reduce safety on the whole family to **one condition at one layer of one family per
conductor**. The next digit — depth `2`, §93's quadratic Walsh form mod `8` — is where it is settled.

**2026-09-11 · Finding 25 — the residue mapped to the digit, and the ceiling is the closing
inequality `[P]`+`[T]`.** §1's S2′ and the three regimes. Taking the residue family apart with
nothing but the flip expansion and `𝔽_2`: the singles `λ_s = ζ^se_{j-1}(V∖s)` sit at depths whose
minimum `w = h/2-2` is attained on exactly half the fold, and `v(L(F)) = w` iff `|F ∩ V_w|` is odd —
so **one parity certifies half the sections** at `v(e_j(T)) = 3h/2-2` (S2′, `79/79`). Off the tie the
minimum law `v(e_j(T)) = \min(v(\text{ground}), h+v(L))` is exact (`160/160`), and **at** the tie the
leading digits cancel and the record goes deeper but **stays finite** — measured `110,114,118,122,126`
against a ground of `106`, never `∞`.

Two things make this the endgame. First, the tie is often **unattainable**: `v(L(F))` is always even
and misses `v(\text{ground}) - h` entirely on three of four residue cells. Second, every measurement
sits inside `(K1^{++})`'s window `[2h, 5h/2-6]`, and §58's `5h/2-6 < 3h` turns that single inequality
into `(K1)` at every conductor at once. So the elementary route is now completely explicit: the
record is a minimum over `|F|+1` blocks spaced `h` apart, ties are broken by parities, the descent is
floored at `2h` — **prove the ceiling and §58 closes it.**

**2026-09-11 · Finding 26 — the induction is on the digit; `4, 8, 16` dissolve `[P]`+`[T]`+`[M]`.**
Raised by the user, and right. `e_j(T) = e_j(V) - 2Φ_j(F)` with `v(2) = h` gives
`e_j(T) ≡ 0 \bmod 2^{r+1} ⟺ v(e_j(T)) ≥ (r+1)h`, so **the digit-`r` certificate is exactly
"`\max_F v < (r+1)h`"** and every threshold banked today is just where that maximum crosses a
multiple of `h`. At the middle layer the maximum has a closed form,
`\max_F v(e_j(T)) = (a+1)h/2 - 2^a`, fitting **eleven of eleven** cells once the search is done in
the right place (the deep sections live in the S1′ coset; blind sampling and hill-climbing both
under-report). Then `\max_F v < 2h ⟺ a ≤ 3`, so `16 \mid d` is simply the first cell where one digit
is not enough — `a = v_2(d)` is the number of folds to the odd horizon, and the digit index is that
number minus two.

**And the law carries a warning.** At `a = k-1` it gives `(k-1)h/2`, so the ladder needs `∼ k/2`
digits — *logarithmic in the conductor*, which matches CRYSTALLINE.md's `3\log_2 h` budget and not a
constant. That is in tension with `(K1^{++})`'s window `[2h, 5h/2-6]` from `k ≥ 7` — at the
keystone's own conductor `256` the law would give `384 = 3h` against a ceiling of `314`. The `a = 5`
cell is under test (coset sampling reaches `148`, law `160`, ceiling `154`) and settles nothing yet.
**This is a flag on the closing inequality, not a refutation**, and it is the next thing to settle.

**2026-09-11 · Finding 27 — the max table: one subcase left, and it is an inequality `[P]`+`[T]`.**
§1's MAX TABLE, computed exhaustively over every wall, every layer and **all `2^{h-2}` sections** at
`h = 8, 16`. Three facts collapse the problem. **Even layers are free**: for even `j`, `b = 0`, T1
gives `v = 0`, and being under the octave L1 makes it section-free — every section is a unit, so the
whole problem is odd `j`. **The maximum over sections depends only on `(a,b)`** — walls with equal
`v_2(d)` give identical rows, layers with equal `v_2(j+1)` identical columns, exhaustively. **And off
the corner the maximum is the ground**, exactly T1's `2^a(2^b-1)`, `52/52` and `17/17`, because the
octave gap pins every section to it.

That leaves one statement with no subcases: a closed form for `\max_F v` inside `a+b > k`. And
because `\max_F v < ∞` *is* safety, such a formula would be the theorem rather than a step toward it.
Also banked: the **product invariant**, a one-line case-free certificate — `\binom{m-1}{j-1}σ(V)`
odd `⟹` safety, from taking the product of the antipodal pairing and reducing mod `2` — covering
`38.5\%` of cells at `h=8` with zero vanishing where it fires.

**2026-09-11 · Finding 6 — two stale documents fenced.** `PRIZE_GRAPH.md` §2's ASCII graph printed
"(O1) … OPEN" while the file's own header and §4 say CLOSED (2026-09-05); corrected in place with
the reason. `HANDOFF.md` (2026-08-13) predates the (O1)–(O6) scoreboard entirely and speaks a
vocabulary no later document uses; given a staleness banner naming the current reading order rather
than a rewrite, so its history survives and its status claims do not. Both produced wrong answers in
the session that started this file.

**2026-09-12 · Finding 28 — `L_{32}` counted: sixteen orbits, eleven new, and the generation
conjecture is refuted `[X]`+`[T]`.** `notes/CRYSTALLINE_SAFETY_PLAN_20260911.md` §2(a) names one
number as *"the single most informative number in this whole plan"* — the affine orbit count of
`L_h = \{V ⊆ ℤ/h : e_3(V) = 0 \text{ in } 𝔽_2[y]/(y^h-1)\}` — and states its own criterion: *"If it
stays small and every orbit is a wall pair or a decimation, the induction is in reach; if it grows
with `h`, (2D) likely has no parametric proof and stays conductor-by-conductor."* The number is now
measured. An exhaustive Gray-code walk over all `2^{32}` subsets with an `O(1)` update of
`(e_1,e_2,e_3)` gives `|L_{32}| = 656` (density `1.53×10^{-5}\%`), in **16 affine orbits**, of which
**eleven are neither an antipodal wall pair nor a decimation of `L_{16}`**. `[X]` The conjecture
*"`L_h` is generated by the antipodal wall pairs under the affine group and decimation"* is therefore
**false**, by the plan's own criterion, and the decimation induction of §2(c) does not reach `(2D)`
parametrically. Two independent readings say the same thing: the orbit count **grows** —
`1, 4, 16` at `h = 8, 16, 32`, i.e. `4^{k-3}` over these three conductors, against `|L_h| = 4, 40,
656` — and the *new* orbits are the majority, not the exception. Member counts by `|V|`:
`\{6{:}16,\,10{:}80,\,14{:}304,\,18{:}144,\,22{:}48,\,26{:}48,\,30{:}16\}`.

**What survives, and it is not small.** `(2D)` itself is untouched by the refutation: the sixteen
orbit checks all **pass** — `C ∉ \operatorname{im}Ψ` on every representative, `\operatorname{rank}Ψ`
running `3` to `23` — so `(2D)` holds at `h = 32` by **sixteen** checks instead of `2^{32}` folds,
as it holds at `h = 8` by one and `h = 16` by four. `[T-enum]` It is a **census, conductor by
conductor, not a theorem**, and the honest status line is now `[T-enum]` `h ≤ 32`, open above.
Nothing about binding moves: the `3\log_2 h`-digit form is proved (O026 §81(c)) and `ℤ`-safety(3) is
proved (O026 §79). `(2D)` only ever bought **efficiency**, and the refutation costs efficiency, not
safety. Harness `experiments/ns1003ds_locus32.py` (1.3 s) re-derives everything the conclusion rests
on in stdlib Python — `e_3 = 0` recomputed for all sixteen representatives and for all `656` members,
the sixteen orbits pairwise disjoint and summing to exactly `656`, affine stability of the locus,
rank constancy along each orbit (sampled), the `(2D)` verdicts, and the classification. Only
**completeness** of the census — that no `657`th subset was missed — rests on the external walk.

**2026-09-12 · Finding 29 — the fold is one polynomial identity, and `efg = φ(n)` is why crystalline
cannot sample itself `[P]`+`[T]`.** Asked whether a unique commitment can be proved more cleverly
than by shipping a path, two things came back, and the second is the more important.

*(a) The merge is not a pointwise rule — it is a polynomial identity.* Writing
`f(X) = f_e(X^2) + X f_o(X^2)` makes `ns1003cv_crystalline_path.py` lines 15–22 read
$$2\,f'(X^2) = f(X) + f(-X),\qquad 2X\,g'(X^2) = f(X) - f(-X)$$
as identities of polynomials of degree `< n` — so one whole **level** of the tree (`n/2` nodes) is
**one** identity, not `n/2` node checks. `[P]`, verified `[T]` at `n = 8,\dots,1024`. Schwartz–Zippel
then certifies a level at one random `z ∈ 𝔽`, and the points chain `z, z^2, z^4, \dots` up the tower:
`2` field elements per level, `≈1.3` KB for all `21` levels at the prize instance, error `2^{-235}`
per level and `2^{-230.6}` overall; at `2^{64}` it is `2^{-39.6}` and at `2^{31}` only `2^{-6.6}`,
which is why small-field deployments repeat. `[FENCE]` **This compresses the fold, not the binding.**
The verifier must still *obtain* `f(z)` and `f(-z)` at a point it chose, and the identity says
nothing about where those values come from — that needs a Merkle tree (a hash assumption), a
polynomial commitment (another assumption), or the counting bound. And the route is not new: it **is
FRI**, as `CRYSTALLINE.md` already says in its own words — *"the FRI commit phase is a randomized
shadow of Crystalline's canonical fold (the same butterflies, with challenges where Crystalline has
digits)"*.

*(b) The ceiling, and it is a conservation law.* The natural hope is to harvest the challenge from
the 2-adic side and keep the protocol coin-free. That is impossible, and not by accident. For
`n = 2^a m` with `m` odd, in `ℚ(ζ_n)`:
$$e = φ(2^a) = v(2) = \textbf{the register (the octave)},\qquad f = \operatorname{ord}_m(2),\qquad
g = φ(m)/\operatorname{ord}_m(2) = \textbf{the number of places above }2,$$
$$\boxed{e\,f\,g = φ(n) = [ℚ(ζ_n):ℚ].}$$
The degree is a **fixed budget**. Spending all of it on ramification — which is exactly what creates
the octave `v(2) = h` — leaves `g = 1`: **one** place above `2`, and Schwartz–Zippel has nothing to
sample. The trade-off is measured across twelve conductors (`efg = φ(n)` on all of them): totally
ramified `⟹` maximum register, no sampling; unramified `⟹` sampling, no register. **The structure
that gives crystalline unconditional binding is the structure that denies it randomness; they are
the same index.** And the prize instance has no say in it — the smooth domain is `μ_{2^{20}} ⊂ 𝔽_r`,
so `n = 2^{20}`, `m = 1`, `e = 524288`, `f = g = 1`. `g = 1` is **forced by the problem statement**.

*(c) The trilemma, with a mechanism instead of an observation.* Short + sound `⟹` randomness from
`𝔽_r`, which is FRI and assumption-based. Information-theoretic + short `⟹` external coins into the
ℤ-linear projection (`6.7`–`10.8` KB paths, since add-and-halve are ℤ-linear so a random projection
commutes with the whole tree and node size becomes constant in `h`). Information-theoretic + no
coins `⟹` the counting bound, `33.4` MB at the prize instance. Pick two; `g = 1` is why there is no
three. Harness `experiments/ns1003dt_polyfold.py` (0.3 s). `[FENCE]` (b) is arithmetic and holds at
every `n`; (a) is proved; (c)'s `6.7`–`10.8` KB and `33.4` MB are **estimates** from the size
analysis, not measured protocol transcripts, and none of this touches `(K1)` or the prize.

**2026-09-12 · Finding 30 — the digit path is Merkle-shaped and not Merkle-strong `[T]`+`[X]`.**
The crystalline opening already *is* a Merkle path in shape: `ns1003cv_crystalline_path.py`'s
`crystalline_path` walks the **antipodal** index `c + m/2` at every level, one sibling per depth,
fold up, compare at the root. What it costs, and what it buys, are now measured.

*(a) The staircase, and it is tight.* A sibling at level `ℓ` is only ever used to `D − ℓ` digits:
every unit division consumes exactly **one binary digit** — `h` digits of `𝔭`-adic precision, which
is `v(2) = h` in the other unit — so `D = k+1` is exactly enough to reach the root, and `D = k`
fails. Measured at `h = 8, 16`. The cost is therefore **triangular**:
`h·[D + (D−1) + … + (D−k+1)] = h·k(2D−k+1)/2`, against Merkle's **linear** `256k`. At the prize
instance, `14.4` MB against `640` B — a factor `2.4×10^4`. The staircase saves about `2×` over
handing every sibling at full precision and does not touch the shape. This is the counting bound
wearing the octave as its constant.

*(b) Truncation is a tunable, unconditional soundness.* With `D` digits the path catches a tamper
`δ` **iff** `ht(δ) < D` — exhaustive over heights, with an honest-path control fixing `D ≥ k+1` as
the only regime that is a protocol at all (below it the verifier rejects everything, openings
included; that is a broken parameter, not soundness). Two regimes, one rule: `ht ≤ k` fails a unit
division at level `ht`; `ht > k` is caught by the truncated root until `ht` reaches `D`. This is a
**different shape** of guarantee from a hash — Merkle is *all tampers, except with probability
`2^{-128}`, under an assumption*; the digit path is *every tamper below height `D`, with probability
`1`, under none*.

*(c) `[X]` And the analogy breaks, exactly where it matters.* A Merkle path **authenticates** its
sibling; a digit path authenticates only the **arithmetic**, and the arithmetic cannot see a
**compensating** tamper. Perturb the leaf by `δ` and the level-`0` sibling by `−δ`: every numerator
is unchanged, every unit division succeeds, the root matches. Measured `0/20` caught at every height,
`δ` odd included — while the same `δ` on the leaf **alone** is caught `20/20` at level `ht(δ)`
exactly. So `ns1003cv`'s binding statement is right exactly as written — *one leaf against a fixed
tree* — and does **not** bind against an adversary who also supplies the path. Fenced in place in
both `CRYSTALLINE.md` §2(3) and `ns1003cv_crystalline_path.py`; neither claim is deleted and neither
is overstated any more.

*(d) The mechanism, and it is the one from Finding 29.* `[X]` **2026-09-12, corrected in place:**
the sentence below reads "a linear map cannot authenticate its own inputs" and that is **too
strong**. It is true of a *fixed, unbounded* linear map, which is what the fold is. It is false in
general: Ajtai's hash `x ↦ Ax \bmod q` is linear and collision-resistant on *short* `x` with
*random* `A`, and measured here — the bare fold's kernel is a line (`14\,966/20\,000` constructible
collisions) while adding carries and a rotation destroys it (`0/20\,000`). The two missing
ingredients are randomness and a norm bound, not non-linearity. The claim as it applies to **this**
fold stands unchanged; the general clause does not. The original text:

*(d, original)* The fold is **`ℤ`-linear**, and a linear map
cannot authenticate its own inputs: linearity is exactly what makes `(a+δ) + (b−δ) = a+b` invisible,
and it is exactly what makes the fold exact and section-free. The sibling must be pinned from
outside the arithmetic — a hash (Merkle), the codeword structure of the whole level (the counting
bound), or a random projection (coins). That is the trilemma a **third** time, now at the path:
`g = 1` says there is no randomness inside the 2-adic structure; the counting bound says there is no
short information-theoretic coin-free commitment; the compensating pair says the digit path cannot
authenticate its own sibling. Three sightings, one fact.

*(e) Two numbers worth keeping.* The **lift**-antipodal pair `(x, −x)`, which is what the tree
merges, costs the full octave `v_𝔭 = h`; the **class**-antipodal pair `(c, c+h/2)` — the spin
`ζ^{h/2}`, whose square is the sibling sign `−1` — costs `h/2`. Exact at `h = 8, 16, 32`. A tower on
the cheaper pair halves the staircase **constant** and leaves its quadratic **shape**: worth having,
not a way out. And the node's dimension is `\dim R = φ(2h) = h = v_𝔭(2)` — measured equal at
`h = 8, 16, 32, 64` — so `φ(n) = efg` is the path's cost constant, the register size, **and** the
reason `g = 1`. One index, three appearances. Harness `experiments/ns1003du_digitpath.py` (0.05 s).


**2026-09-12 · Finding 31 — the object exists, and it is one line; the short proof does not, and it
is a pigeonhole `[P]`+`[T]`.** Asked for *"a vector, a polynomial that accounts for all antipodes
till the root, a Pedersen commitment"*. The first of those exists; the third exists and is standard;
the thing they were hoped to combine into does not, by a counting argument.

*(a) All antipodes to the root, in one formula.* Iterating the merge `k` times collapses the whole
tower into a single **orbit sum** over the `2^k`-th roots of unity:
$$f_k\big(X^{2^k}\big) \;=\; 2^{-k}\sum_{j=0}^{2^k-1} f_0\big(\omega^j X\big),\qquad \omega = \zeta_{2^k}.$$
Every antipodal pair at every depth is in there at once — level `1` is `\{\pm1\}`, level `2` adds
`\{\pm i\}`, level `\ell` adds the `2^\ell`-th roots. On coefficients it is the **`2^k`-decimation**
(keep every `2^k`-th coefficient); in Galois terms the **trace** to the fixed field of `μ_{2^k}`,
over the degree. Verified exactly in `ℤ[ζ_{2^k}]` at `k = 2,3,4,5` — the orbit sum is computed with
honest root-of-unity arithmetic, not asserted, and agrees with `\mathrm{fold}^k` and with the
decimation. **The tree is not a different object from this sum; it is this sum computed in `k`
rounds instead of one.**

*(b) And that is precisely why it is not a short proof.* Evaluating the identity at **one** point
needs all `2^k` values `f_0(ω^j z)` — the entire orbit. The tree trades those `2^k` evaluations for
`k` siblings, which are `2^\ell`-fold **aggregates** of the leaf level. The work is conserved: *one
identity and `2^k` queries*, or *a tree and `k` siblings but `k` levels of aggregates*. Only the
question changes, and it changes into the one the identity cannot answer — **did the prover compute
the aggregates honestly?**

*(c) What the fold actually pins, counted.* The level-`0`-to-root fold is `ℤ`-linear of **rank 1**,
so its kernel has dimension `n−1`: *every* word with the right root passes. Measured at
`n = 8, 16, 32`, with the per-level ranks `n/2^\ell` as a control. And a path check is **one
equation** in the `k+1` node slots it touches, so it pins a hyperplane and leaves `k` slots free —
Finding 30's compensating tamper, now counted:
`fold check pins 1 of k+1` against `Merkle pins k+1 of k+1`. **The hash is not decoration: it buys
exactly the `k` dimensions the linear map cannot see, and it must be non-linear, because what has to
be pinned IS the kernel of a linear map.**

*(d) `[P]` The pigeonhole, and there is no fourth door.* A commitment of `c` bits binding a message
space of `m > c` bits has two messages sharing a commitment, so **succinct + statistically binding
is impossible** — for every scheme, forever. It is the `33.4` MB counting bound again, stated in one
line. Every short scheme is therefore computationally binding and they differ only in the
assumption: KZG `48` B (pairing + trusted setup), IPA/Bulletproofs and Pedersen+IPA `≈1.9` KB
(discrete log, no setup), lattice/SIS tens of KB, Merkle+FRI `40`–`200` KB (hash). The first three
are **not post-quantum**, and the prize setting is a STARK setting. The crystalline digit path is
the one row that assumes **nothing** — and it is `14.4` MB *and* it does not pin its own sibling.
Pedersen and KZG are the right engineering answers if discrete log is acceptable; they are not a way
around the counting bound, they are a way of paying it in assumption instead of bytes. And `g = 1`
(Finding 29) is why crystalline cannot even manufacture the randomness to look for a fourth door
inside the 2-adic structure. Harness `experiments/ns1003dv_orbit.py` (0.04 s); (d) is an argument,
labelled as such, not a measurement.


**2026-09-12 · Finding 32 — the tower's subrings, the leaf as a quotient, and the lift that is
forced `[P]`+`[T]`.** Six facts about the crystalline tower, all measured in
`experiments/ns1003dw_subring.py` (0.8 s, PASS). The hypotheses that died on the way are not
reproduced; only what survived.

**(a) Subring confinement, and the opening is one node.** `f_ℓ` is evaluated at `x ∈ μ_{2h/2^ℓ}`, so
`f_ℓ(x) ∈ ℤ[ζ_{2h/2^ℓ}]` — dimension `h/2^ℓ`, spanned by every `2^ℓ`-th power-basis vector. Values
and witnesses alike, every node, at `h = 8, 16, 32`. Packing to those coordinates is **lossless** and
every leaf still reconstructs, so a path's witnesses have dimensions `h/2, h/4, …, 1, 1` — a
**geometric** sum equal to `h`. The whole opening is **one node's worth of integers, independent of
depth**, a factor `k` below the naive `k·h` (measured `4×, 5×, 6×` at `k = 4, 5, 6`).

**(b) The leaf is a quotient, not a sample.** The leaf at `v₂(c) = a` reveals exactly
`P \bmod Φ_{2h/2^a}(X)` — `h/2^a` integers. At `a = 0` that is `P` itself: for odd `c` the map
`i ↦ ci \bmod 2h` is a **signed permutation** of `[0,h)`, since a collision would need `i−j ≡ h`,
impossible in range. So **one odd leaf is the whole message**, and from it the *entire tree* —
every node and every witness — is recomputed exactly, verified at `h = 8, 16, 32`. There is no path
to send and therefore none to tamper with.

**(c) Valuation quantization.** `v_𝔭` of a level-`ℓ` node is a multiple of `\min(2^ℓ, h)`: the
subring's ramification index is `2^ℓ`, capped at `h` because a rational integer `m` has
`v_𝔭(m) = h\,v_2(m)`. **Zero violations in `5\,525` nodes.** (The uncapped form `2^ℓ` is false at the
root and was corrected before banking.)

**(d) The lift is forced.** The only subring of `ℤ[ζ_{2h}]` containing `ζ_{2h}` is the whole ring, so
`ℤ_2[μ_{2h}]` has degree `φ(2h) = h` over `ℤ_2` — totally ramified. **The factor `h` is `e`**: not an
encoding choice, and not reducible while keeping both the smooth domain and the non-invertibility of
`2`. This is `φ(n)`'s fourth appearance, after the register, the sampling space and the node
dimension.

**(e) The two primes are opposite, on one budget.** `efg = φ(n)` at every prime. At `2`:
`(e,f,g) = (h,1,1)` — all register, no sampling. At `r`, the BLS12-381 scalar prime,
`2^{32} ∥ r−1` so `2^{20} \mid r−1` and **`r` splits completely**: `(1,1,h)` — no register, all
sampling. The same index is spent entirely on `e` at `2` and entirely on `g` at `r`, which is why
every random-point argument (FRI, Poseidon, Schwartz–Zippel) lives at `r` and none can live at `2`.
And `f = 1` at `2` means `ℤ[ζ]/𝔭 = 𝔽_2`, so **every leaf is one bit** — a bit which at digit `0` is
*global*, equal to `Σp_i \bmod 2` for every leaf at once; the leaves separate from digit `1`.

**(f) Cancellation is generic, with a rate.** `v(a+b) = \min(v(a),v(b))` in only **`3.7\%`** of
merges (`32/872` at `h = 8,16,32`); the ultrametric minimum **cancels in `96.3\%`**. This is the
measured rate behind the chain's already-`[X]` domination reading of the descent inequality, and it
is a standing warning: a min-plus predictor is the *wrong default* for this tower, and any argument
that assumes the minimum is attained is assuming the `3.7\%` case.


**2026-09-12 · Finding 33 — digital decoding on the smooth domain: the fold is its own
syndrome `[P]`+`[T]`.** `ns1003cv_crystalline_path.py` proves the **verify** direction is pure
arithmetic and says the **decode** direction has a branch — recovering the two children from a
parent and its witness needs a choice between `x` and `−x`, silent exactly when a record vanishes.
Four laws make that quantitative; all measured in `experiments/ns1003dx_syndrome.py` (1.2 s, PASS).

**(a) The ambiguity floor is the rate.** `f(x) = f'(x^2) + xg'(x^2)` and `f(−x) = f'(x^2) −
xg'(x^2)`, so the children are distinguishable **iff the witness is nonzero**. `f_ℓ` is `P`'s
`2^ℓ`-decimation, so once `2^ℓ ≥ \deg P` the level is *constant* and every witness on it vanishes
identically. Measured: the first all-zero witness level is `\lceil\log_2 \deg P\rceil` **exactly**,
at every degree tested at `h = 16, 32`, and the ambiguous merges number `2^{k-ℓ^*}-1` — every merge
at or above the floor. Since `\deg P = ρn`, the unambiguous decode depth is `\log_2(ρn)`: **the rate
costs `\log_2(1/ρ)` levels at the top.** At `ρ = 1/2` that is one level — one ambiguous merge out of
`2^{20}-1` at the prize instance.

**(b) The fold is its own syndrome.** An honest codeword folds with every unit division legal.
Corrupt a leaf by `δ` and a division **fails**, at a level and index that name the error:
**level `= \mathrm{ht}(δ)` exactly, index `= c \bmod n/2^{\mathrm{ht}+1}` exactly** —
`50/50` at heights `0`–`4` and `1`–`3` simultaneous errors, every cell. A merge at level `ℓ` pools
`2^{ℓ+1}` leaves, so **precision trades against depth**: an error of height `t` is located to a
coset of `2^{t+1}` positions. No Berlekamp, no syndrome polynomial, no key equation — parity tests
on the numerators. *(My first pass compared the index against `c \bmod n/2` for every height, which
is right only at `t = 0`; the corrected predicate is above and it is exact.)*

**(c) The pair resolves by witness sign.** At level `0` the failing index leaves the error at `c` or
`c + n/2`. The odd part `f(x) − f(−x)` moves by `+δ` or `−δ` according to which side carries it, so
the **sign** of the witness deviation resolves the pair: `300/300`.

**(d) `[X]`-shaped: the blind spot is the same kernel, a third time.** A merge fails iff the *sum*
of its children is odd, so any error pattern with **even sum on every coset** is invisible at every
level. Cancelling errors `(δ, −δ)` in one pair: **`0/300` detected**. Equal errors `(δ, δ)`:
`300/300`. Independent: `300/300`. Random patterns at `t = 2,3,4,6`: `300/300` each. So the syndrome
handles the generic case completely and is blind **exactly on the fold's kernel** — the same object
as the compensating tamper (Finding 30) and the rank-1 Hadamard butterfly of
`M.anf_is_the_transform`. **That is why digital decoding needs `(K1)` and not the syndrome: the
syndrome is the generic case, and `(K1)` is the statement about the kernel.**

**Fence.** This is error *localisation under sparsity*, in the lift, at `h = 16, 32` — not decoding
to a radius. `δ^*` is untouched, and nothing here bears on `(D)`.

---

## 3. Direction — where this run ended

**Landed, proved:** T1 (the octave theorem), C1, L1″/L1′ (the flip ladder's leading digits,
positions-free), T1′, L2′ (the half-circle ruler, re-derived), **L10** (the Merkle step is Hirota),
**L11** (the `𝔽₂` obstruction), **L12** (the unit-depth law), **L13** (square versus norm at the
centre), **L14(b)** (T1 is exactly sharp).
**Landed, measured:** L3 (the partial-sum law, conductor-free), **L14(a)** (the corner value
depends only on `(k,a,b)`).
**Landed, proved, and it closes this run's one live obligation:** **T2** — the half-circle
functional equation proves L2′, the second-digit law and the partial-sum law, and with them `(K1)`
on the whole corner stratum `b = 2`, every section, every conductor. T1′ is now unconditional.
**Closed negative:** the fold descent concedes nothing (Finding 3); the `4×4` Smith profile is
section-free, so the tiling does not refine into a usable induction (Finding 15).
**Refuted `[X]`:** `(TOE)` (Finding 16, L15) — a proved section-free family of vanishing Toeplitz
minors inside its own claimed range. `(K1)` survives; parity-balanced folds survive.
**Corrected:** `THE_COMPLETE_CHAIN`'s scope (Finding 1); my own extrapolation from it (Finding 4).

**The one live obligation this run created, and it is small.** T1′ closes the stratum `d = h/2`,
`j ≡ 3 \pmod 8` conditional on a single `[M]`, and that `[M]` is now the `e = 1` line of L3:

> *An even number of half-circle records of equal depth `h−1` cancel exactly one digit, not two.*

No wall, no section, no corner, no conductor. Whoever picks this up should prove that line; it makes
T1′ unconditional and is the only thing between the current state and a clean two-theorem account of
`a + b ≤ k+1`.

**And where the mechanism genuinely stops.** Measured, not guessed (Finding 7): `v(\text{ground}) ≤ h`
happens *only* at `b = 2`. At `a+b ≥ k+2` the ground is deep, the flips compete with it, and §111's
kernel is exactly where the depth-`1` and depth-`2` sections live. The ultrametric route — which
§118(a) calls the only tool that has ever proved a record nonzero in this campaign — has no more
room here. The next real target is not another stratum; it is the margin at the answer point
(Finding 4), which is the only thing on the board that can make the answer *wrong* rather than
merely unproved.

---

## 4. The chain, sufficient and necessary

*Every link below was read at source during this run, not relayed from a summary. Marks are mine.*

### 4.1 The necessary-and-sufficient statement — proved

**`(E0)` the exact-rung lemma `[P]`** (NS1001 §6; verified at source — a two-inclusion proof, the
`⊆` direction by a connectivity/gluing argument on `(k+a)`-subsets, consequence (c)(i)):
$$\varepsilon_{\mathrm{mca}}\big(𝒞,\ 1−ρ−a/n\big)\;=\;\max_ℓ\frac{|\mathrm{Cert}_a(ℓ)|}{|𝔽|}\qquad\text{exactly, every pencil, every field.}$$

> **The prize is: determine `\max_ℓ|\mathrm{Cert}_a(ℓ)|` two-sidedly.** There is no lossy step
> between the two — no `\sqrt{}` loss, no union bound. This is not a route to the problem; it *is*
> the problem, and `δ^* = 1−ρ−a^*/n` with `a^*` the rung where the max crosses `ε^*|𝔽|`.

Everything else in this section is the evaluation of that one quantity.

### 4.2 The attack half — done `[P]`

`\max_ℓ|\mathrm{Cert}_a(ℓ)| > ε^*|𝔽|` for `a < a^*`: THE_PROOF §11 = CHAIN_PAPER item 66 Theorem A,
unconditional, **every rate, every field containing `μ_n`**, modulo `(O4)` (★ numeral distinctness
mod `p`; instant at Goldilocks, `N_2`-certificate at BLS12-381 `r`). At `n = 2^{20}`, `ρ = 1/2`:
`a^* = 8193`, `δ^* = 1/2 − 8193/2^{20} = 0.4921865`.

### 4.3 The safety half — the honest decomposition

`\max_ℓ|\mathrm{Cert}_a(ℓ)| ≤ ε^*|𝔽|` for `a ≥ a^*`. **The max is over *all* lines**, and the
repository's chains evaluate it only on one class. Splitting by line type:

| | statement | status |
|---|---|---|
| **S1** | **cyclotomic lines `X^mE_D`.** Piercing `⟺ E_{T⊎D}` has a gap of length `a−1` (O026 §§116(e), 117(d)) | the only class any chain evaluates |
| S1a | *structure*: a gap forces periodicity — the fold descent, `L ↦ ⌊L/2⌋`, `n ↦ n/2` | `[P]` NS1002 §27(b), **and tight** (Finding 3) |
| S1b | *base*: pair-free ⟹ no gap at all = O026 §99 = `(K1)` | **open in general**; `j ≤ 3` closed at every prime power (O026 §79, §86, sharp). **GENERAL T1** now covers *any* removal set wherever the ground `h_j(\text{removed roots})` sits under one octave — `100\%` of layers at `|R|=1` (the one-point family is *entirely* free), `87–93\%` at `|R|=2,3,4`. On the **wall-pair family** the fold now closes everything except one stratum: proved at conductors `16, 32, 64`, and at every conductor except `b = k−1` with `a ≥ 4` (`117` of `120` corner cells at conductor `256`) — see **THE WALL-PAIR THEOREM**. That stratum reduces to the single inequality **(D)** of **THE CRYSTALLINE DESCENT**, measured on `33 668` sections, unproved |
| S1c | *quantitative base*: `(TOE)`, Toeplitz-minor non-vanishing for `q < |S|` (unrestricted form refuted) | **open** |
| S1d | *defect count*: `defect + gap ≤ period − 1`, sharp | `[P]` NS1003 §30 |
| S1e | *modular residue* `(O2𝔭)`: per-line record-window equidistribution mod `p` | **open** |
| **S2** | **general lines.** Piercing is a codim-`(a−1)` **linear section** of the locator variety (B129(iii)), *not* a coordinate window. `THE_PROOF`/`THE_COMPLETE_CHAIN` do not cover this (Finding 1); their bridge, B129(b)'s extremality clause, is **retracted on measurement** (B130, verified at source: `(16,4,4)` count `9 >` the spread-`4` count; `(32,25,3)` count `65`). **But it is owned — by the O026 pencil line** (Finding 4): §123 treats the prize's pairs as *pencils*, retracts the coordinate-line margin `[X]`, and §§124–125, 136–146, 162–164 carry the census-bearing **free-row pencils** to one field statement at conductor 256, **(IB′)** (§145) | **open, owned, and quantitative** — see Finding 4 |
| **S3** | the named prime: `(K2)`/`(O3)` cleanness. Closed form `1 + \#\mathrm{TIV} = (3^L + 2L\,\mathrm{Tr}(u_0))/p` (O026 §113); weight `≤ 15` certified by Minkowski; the rest is exact enumeration at `≈ 2^{84}` nodes | finite and decided, out of reach |
| **S4** | bookkeeping: propagation (NS1001 §14(b),(e)) **untouched**; `s' ≠ 1` (FB3, first branch); `(O5)` the menu; `(O6)` interleaving — the List Challenge otherwise follows MCA (`[P]`, R536) | open |

### 4.4 Verdict

- **Necessary and sufficient**, with no slack: determine `\max_ℓ|\mathrm{Cert}_a(ℓ)|` two-sidedly.
  `(E0)` makes this an identity, not a reduction.
- **Sufficient** for the safety half: S1b + S1c + S1e + **S2** + S3 + S4.
- **Not sufficient**: S1 alone — which is exactly what `THE_COMPLETE_CHAIN.md` claims, and why its
  "two hypotheses" headline is wrong (Finding 1).
- The elegant parametric residue of `(K1)` on the wall-pair family: after T1 it was the *quadrant*
  `4 \mid d` and `4 \mid (j+1)`; after the fold it is a **stratum of codimension one inside it**,
  $$\textbf{open exactly on } \; b = k-1 \ \textbf{ and } \ (a+1)2^{k-1}-2^a \ge 2h,$$
  i.e. the middle layer with `a ≥ 4` — three `(a,b)` classes out of `120` corner cells at conductor
  `256` — and that stratum in turn reduces to the one inequality **(D)**.

### 4.5 What this run added

`(E0)` verified at source · **T1** and its corollary C1 · Finding 1 (S2 is a separate, unowned
obligation and is *not* `(K1)`) · Finding 3 (S1a is tight; T1's off-by-one does not recur) ·
**Finding 28**: the fold `P_T(X)P_T(-X)=Q(X^2)` derives T1, the ground law, octave rigidity and
the digit ladder from one identity · **Finding 29**: `(K1^{++})` is **false** at `k=6`, witnessed by a
single flip, so the digit budget is `\Theta(\log h)` and not constant · **Finding 30**: bounded flip
weight does **not** suffice for the corner maximum (`h=32` needs a pair, `h=64` needs more) ·
**Finding 15**: the Merkle/FRI framing is exact — `(TOE)` is an induction on depth through the
discrete Toda lattice (L10) — the wall is the residue field `𝔽₂` (L11), the step one digit deeper is
the octave again (L12), the centre is *square versus norm* (L13), and T1's octave gap is the exact
extent of the protected zone (L14(b)).

**The next target, stated precisely.** At the antipodal wall and the centre window, prove
$$α^2 \;
e\; β\overline{β}\qquad	ext{i.e.}\qquad β/α \;
otin\; \ker N_{ℚ(ζ_{2h})/ℚ(ζ_{2h})^+},$$
for the Hirota unit parts at every depth `q`. By Hilbert 90 that is `β/α ≠ δ/\overline{δ}`; by L12 it
is implied by `\min(2t_α,t_β,t_γ)` being attained once, which palindromy blocks at the centre and
**only** at the centre. So the whole of `(TOE)` on this family reduces to a norm-form condition at
one window per depth.

**The prize is not proved.**

### THE NEWTON POLYGON — and `[X]` the refutation of the obvious bound `[P]`+`[T]`+`[X]` (new, 2026-09-11)

Harness `experiments/ns1003dr_newton.py` (54 s), NP1–NP6 PASS.

Write `\Phi_j(x) = \sum_{|S|=j}\varepsilon_S(1-x)^{\sigma(S)} = \sum_i(-1)^iN_ix^i`, so
`e_j(T) = \Phi_j(\mathfrak p)`. Read the binomial form geometrically:

> `v(e_j(T))` is the **support value of the 2-adic Newton polygon of `\Phi_j`** in direction `(1,h)`,
> and a **tie** — the one thing that can push `v` above it — is exactly an **edge of slope `-1/h`**.

`1/h` is the ramification slope, so `(U)` reads: *the Newton polygon of `\Phi_j` has no edge of slope
`-1/h`*. NP4: `0` such edges in `460` polygons **at `h=8,16`** — but see the retraction below, which
finds one at `h=32`. The observed slopes at `h=8,16` are
`-3, -2, -1, -\tfrac12, -\tfrac13, -\tfrac14, -\tfrac16, -\tfrac18, -\tfrac1{10}, -\tfrac1{12},
-\tfrac1{14}, 0` — the ramification slope never appears.

#### Two things this proves

- **The leading coefficient of `\Phi_j` is `\pm1`.** The maximum of `\sigma(S)` over `j`-subsets is
  attained by the **unique** subset of the `j` largest classes. So the polygon ends at height `0`, and
  $$i_0 := \min\{\,i : N_i \text{ odd}\,\}\quad\text{is FINITE},\qquad i_0 \le \deg\Phi_j.$$
- **`i_0` is section-free**, because the signs vanish mod `2`, and it is computable by a **superset
  zeta transform mod 2** of the slice-parity vector — no enumeration, no big integers (NP2).

#### `[X]` And it refutes the obvious bound

`v(e_j(T)) \le i_0` would have **closed `(K1)` outright**: `i_0` is finite by the above, and a finite
upper bound on `v` means `e_j(T)\ne0`. **It is false.** NP5 exhibits `17` counterexamples at `h=32`
and `h=64` — e.g. `h=64`, `d=16`, `j=7` has `i_0 = 74` and a section with `v = 81`. The minimum in
`(V)` can sit at an `i<i_0` with `N_i` **even**, and a tie there pushes `v` past `i_0`. Recorded here
so the guess is not made again.

#### What `i_0` actually is

On the `11` cells whose exact maximum is known (`ns1003dj_cornerlaw.py`): `i_0` equals the **ground**
in `10`, equals the **maximum** in `4`, and satisfies `i_0\le\max` in **all `11`** (NP6). The one cell
where it beats the ground is the decisive one — `h=64`, `d=32`, `j=31`: `i_0 = 160 = \max`, ground
`154`. So `i_0` is a computable, section-free **lower bound on the corner maximum**, and usually the
ground — but it is not a closed form and not an upper bound.

#### `[X]` And `(U)` itself is false

I proposed `(U)` — "the minimum is attained once" — as *the single open statement of `(K1)`*, on the
strength of zero ties in a sample. **The sample was too narrow and `(U)` is false.** NP7 exhibits a
tie at `h=32`, `d=16`, `j=7`: a section with `|F|=13` has `v = 49`, while the minimum is `42`,
attained at

$$(i,v_2(N_i)) = (10,1)\ \text{ and }\ (42,0),\qquad 32\cdot1+10 \;=\; 32\cdot0+42 \;=\; 42,$$

a horizontal span of exactly `h` with a drop of exactly `1` — **an edge of slope `-1/h`**. The `17`
counterexamples of NP5 were the same phenomenon: `v>i_0` forces `v>\min`, and `v>\min` forces a tie.

#### What replaces it: a **proved dichotomy**

Ties are not an obstruction to be measured around — they are settled outright. Let `M` be the minimum.
Every minimising term has `h\,v_2(N_i)+i = M`, so writing `N_i = 2^{a_i}u_i` with `u_i` odd and
`\mathfrak p^h = 2\pi` with `\pi` a unit, `i = M - h\,a_i` and

$$(-1)^iN_i\mathfrak p^{\,i} \;=\; (-1)^i2^{a_i}u_i\mathfrak p^{\,M-h a_i}
 \;=\; (-1)^iu_i\pi^{-a_i}\,\mathfrak p^{\,M}:$$

**every minimising term is `\mathfrak p^M` times a unit.** The residue field is `\mathbb F_2`, so each
such unit is `1` mod `\mathfrak p` and they sum to `c` mod `\mathfrak p`, where `c` is the number of
minimisers. Therefore

$$\boxed{\;v(e_j(T)) = \min_i\bigl(h\,v_2(N_i)+i\bigr)\ \iff\ \text{the number of minimisers is ODD},\;}$$

and is **strictly greater** when that number is even. **Proved, not measured** — B8 confirms it
(`1069` odd cells all equal, `9` even cells all strictly greater, none the other way). It is the same
parity rule as the merge tree, in binomial coordinates, and it subsumes both the unique-minimum case
(`c=1`) and the sub-octave case (`c=1` at the first odd `N_i`).

**Fence.** NP1, NP2 and the parity dichotomy are **proved**; NP3, NP6 are `[T]`; NP4's absence of
`-1/h` edges is a fact about `h=8,16` only. `[X]` both `v\le i_0` and `(U)` are refuted with explicit
witnesses. The dichotomy computes `v` outright whenever the minimiser count is odd; the corner is open
exactly as before, and is now precisely *"can the minimiser count stay even all the way down"*.

**The prize is not proved.**

### THE KRAWTCHOUK IDENTITY — and `[X]` the retraction of what I deduced from it `[P]`+`[T]`+`[X]` (new, 2026-09-11)

Harness `experiments/ns1003dq_krawtchouk.py` (3 s), KR1–KR7 PASS. **This section contains a
retraction of a claim made one commit earlier in this same run.**

#### The identity, which is correct

The binomial form's first coefficient does not see the exponents at all:

$$N_0 \;=\; \sum_{|S|=j}\varepsilon_S \;=\; [z^j]\,(1-z)^{f}(1+z)^{m-f} \;=\; K_j(f;m),\qquad f=|F|,$$

the **Krawtchouk polynomial** (KR1, exhaustive to `m=12`). Two families of its integer roots are
provable by palindromy of `P(z)=(1-z)^f(1+z)^{m-f}`, whose reciprocal is `z^mP(1/z) = (-1)^fP(z)`:

| | | proof |
|---|---|---|
| `j` **odd** | `f = m/2` is a root | `K_j(m-x;m) = (-1)^jK_j(x;m)`, so `K_j(m/2) = -K_j(m/2)` |
| `f` **odd** | `j = m/2` is a root | `P` is **anti**-palindromic, `P_j = -P_{m-j}`, so `P_{m/2}=0` |

`[T]` For `m = 2^k-2`, `k\le8`, there are no other integer roots (KR3, every root enumerated).

#### `[X]` The deduction was false, and is withdrawn

I concluded from this that `K_j(|F|;m)\ne0 \Rightarrow e_j(T)\ne0`, a Lloyd-style constraint forcing
any gap to sit at `|F| = m/2`. **That is wrong.** The representation `\sum_i N_i\mathfrak p^i` is
**not unique** — `\mathfrak p^h` is an associate of `2` — so `e_j = 0` does *not* force `N_0 = 0`. It
forces only `N_0 \equiv 0 \pmod 2`, and since the signs vanish mod `2`,
`K_j(f;m)\equiv\binom mj\pmod 2` **independently of `f`** — which is Lucas, and nothing more.

KR6 shows the failure directly at `h=16`: **`41` of `78` cells have `K_j\ne0` together with
`v(e_j)>0`**, and the minimum in `(V)` sits away from `i=0` in `42` of them. So the premise never
controlled the conclusion.

#### What survives is the better statement

The step would have needed the minimum in `(V)` to be attained **uniquely** — and a unique minimum
already gives `v<\infty` on its own, so the Krawtchouk refinement is subsumed. Therefore `(K1)` on
**any** family is exactly:

$$\textbf{(U)}\qquad \text{the minimum in } v(e_j(T)) = \min_i\bigl(h\,v_2(N_i)+i\bigr)
 \text{ is attained ONCE.}$$

KR7: `548` cells, `0` ties; `ns1003dp_binomial.py` B2: `598` cells, `0` ties.

`[X]` **On that evidence I called `(U)` the whole of `(K1)`. It is false** — the samples were too
narrow. `ns1003dr_newton.py` NP7 exhibits a tie at `h=32`, `d=16`, `j=7` (minimisers `(10,1)` and
`(42,0)`, an edge of slope `-1/h`). What survives is the inequality
`v(e_j(T)) \ge \min_i(h\,v_2(N_i)+i)`, with equality exactly when the minimum is attained once —
*proved* below the octave, false in general.

And what *is* provable from `N_0` is exactly the Lucas row: at an even layer `N_0` is **odd**, every
other term of `(V)` has `v\ge1`, so the minimum is uniquely at `i=0` and `v(e_j(T))=0` (KR5). That
argument is valid; the one I withdrew was not.

**Fence.** KR1, KR2, KR4, KR5, KR6, KR7 verified; KR3 is `[T]`. `[X]` the Lloyd-style deduction is
retracted in full, and `[X]` so is `(U)`, refuted in the Newton-polygon section. Zero ties in `1146`
cells was a fact about those cells, not a theorem.

**The prize is not proved.**

### THE BINOMIAL FORM — one formula, every depth, corner included `[P]`+`[T]` (new, 2026-09-11)

Harness `experiments/ns1003dp_binomial.py` (5 s), B1–B6 PASS. The digit section above works inside
one octave. Expanding `ζ^e` directly removes the restriction altogether.

Since `ζ = 1-\mathfrak p`, for every integer `e\ge0`
`ζ^e = \sum_i\binom ei(-\mathfrak p)^i` — exact, finite. And `e_j(T)` is a sum of `\binom mj` such
terms, so

$$\textbf{(B)}\qquad e_j(T) \;=\; \sum_i (-1)^i N_i\,\mathfrak p^{\,i},
\qquad N_i \;=\; \sum_{|S|=j}\varepsilon_S\binom{\sigma(S)}{i}\ \in\ \mathbb Z,$$

$$\textbf{(V)}\qquad v\bigl(e_j(T)\bigr) \;=\; \min_i\Bigl(h\,v_2(N_i)\;+\;i\Bigr).$$

**A complete, explicit, elementary formula at every depth — no octave restriction and no corner
case.** B1 checks the identity as ring elements; B2 checks (V) on `598` cells at `h = 8,16,32`
(corner layers included) with the minimum attained uniquely every time — `0` ties.

#### What it makes obvious

- **Rigidity is "the signs vanish mod 2".** `\varepsilon_S = \pm1`, so `N_i \bmod 2` is section-free
  (B3). A section moves `N_i` only by an even amount, hence moves `v_2(N_i)` only where `N_i` is
  already even. That *is* octave invisibility, now visible in the integers.
- **The corner, in one line.** It is exactly **`N_i` even for every `i<h`** (B6): the `i<h` terms then
  contribute at least `h`, the minimum in (V) moves past the octave, and the section starts to matter.
- **The object is a Walsh coefficient.** `\varepsilon_S = (-1)^{|S\cap F|}`, so
  $$N_i(F) \;=\; \sum_{|S|=j}(-1)^{|S\cap F|}\binom{\sigma(S)}{i}$$
  is the Walsh–Fourier coefficient at `F` of `S\mapsto\binom{\sigma(S)}{i}` on the `j`-th slice of the
  cube (B4). `\max_F v(e_j(T))` is a statement about **2-adic valuations of Walsh coefficients**.
- **No enumeration.** `\sum_S\varepsilon_S x^{|S|}y^{\sigma(S)} = \prod_c(1+\varepsilon_c x y^c)`, so a
  single bivariate product yields every `N_i` at every layer (B5) — the census is gone as a
  *computation*, not just as a framing.

#### Where this leaves the open stratum

`(K1)` on this family is now: **for the wall pair, is `\min_i(h\,v_2(N_i)+i)` finite — i.e. are the
`N_i` not all zero?** And `N_0 = \sum_{|S|=j}\varepsilon_S`, which for a flip set of size `f` is
`[x^j](1+x)^{m-f}(1-x)^f` — a single binomial, computable by inspection. The corner is where that and
its higher-`i` companions all become even.

**Fence.** B1–B6 proved and verified; (V)'s minimum was attained uniquely in every tested cell but
uniqueness is **measured, not proved** — a tie needs `i' = i+hs` with `v_2(N_i) = v_2(N_{i'})+s`, which
is possible in principle. The formula does not by itself evaluate the corner; it replaces the census
with an explicit Walsh/binomial question.

**The prize is not proved.**

### THE DIGITS — below the octave the whole theory is ONE LUCAS SUBSET COUNT `[P]`+`[T]` (new, 2026-09-11)

Harness `experiments/ns1003do_digits.py` (0.8 s), D1–D6 PASS. This is the simplest form the
sub-octave theory has taken: no fold, no wall function, no sections — one binomial parity.

#### Carries jump a full octave, so the digits of `ζ^e` are Lucas

Every element has a `\mathfrak p`-adic expansion `x = \sum_i d_i\mathfrak p^i` with `d_i\in\{0,1\}`
(the residue field is `\mathbb F_2`). And `1+1 = 2 = \text{unit}\cdot\mathfrak p^h`, so **a carry out of
digit `i` lands at digit `i+h`, not `i+1`** — within one octave the digit arithmetic is carry-free.
Since `ζ = 1-\mathfrak p`, `ζ^e = \sum_i\binom{e}{i}(-\mathfrak p)^i`, and with no carries below the
octave:

$$\boxed{\;\operatorname{digit}_i(ζ^e) \;=\; \binom{e}{i}\bmod 2 \;=\; [\,i\subseteq e\,]\qquad (i<h)\;}$$

D2 verifies this at `h = 8,16,32` and exhibits the first divergence, which never occurs below `i=h`.

#### Hence the valuation is a subset count

`e_j(T) = \sum_{|S|=j}ε_Sζ^{σ(S)}` is a sum of `\binom mj` **units**, so with `n_i` the number of them
whose digit `i` is `1`:

$$e_j(T) = \sum_i n_i\,\mathfrak p^{\,i},\qquad v(e_j(T)) = \min_i\bigl(h\,v_2(n_i)+i\bigr),$$

the minimum attained once (D3, `90` trials, `0` ties). Below the octave `n_i \bmod 2` is a plain
subset count and Lucas evaluates it:

$$v(e_j(T)) \;=\; \min\{\,i : n_i \text{ odd}\,\},\qquad
 n_i = \#\{\,S,\ |S|=j \ :\ i\subseteq σ(S)\bmod h\,\},$$

whenever that minimum is `<h`. D4: `268` layers, exact.

#### Two corollaries, immediately

- **Rigidity, re-proved from Lucas.** `i<h` uses only bits below `k`, so the `+h` that a flip adds to
  an exponent is **invisible**: `n_i` does not depend on the section at all.
- **T1, re-proved as a binomial parity.** On *every* off-corner layer the count evaluates to
  `2^a(2^b-1)` (D5: `252` layers). The wall calculus, the fold, the merge tree and this count are four
  readings of one binomial.

#### And the count stops exactly at the octave

When no `n_i` (`i<h`) is odd, the element is divisible by `2`, the carry from the first paragraph
arrives, and the explicit Lucas digits run out (D6). **That boundary is the corner** — the same
boundary as "the `h`-bit node state is exhausted" and as "an even tie past the octave". Every road in
this run arrives at the same wall, which is now described four independent ways.

**Fence.** D1–D6 proved and verified. Below the octave everything is a binomial parity; at the
octave the Lucas digits stop and the open stratum begins.

**The prize is not proved.**

### ONE NODE, THEN INDUCT — the merge rule is **minimum plus parity** `[P]`+`[T]` (new, 2026-09-11)

Harness `experiments/ns1003dn_node.py` (1.5 s), N1–N6 PASS. This is the simplification the campaign
was missing: the whole tower is one recursion, each node carries one number, and the induction step
is two lines.

#### A node carries one number

Merge two leaves `c_1 \ne c_2`. Then `s_1+s_2 = s_1(1+s_2/s_1)` with `s_2/s_1 = \pm ζ^{c_2-c_1}`, and
`v(1\pm ζ^t) = 2^{v_2(t)}` for `0<|t|<h` (both signs, since `v_2(t) = v_2(t+h)` when `v_2(t)<k`). So
the node's coefficient valuation profile is

$$\bigl(0,\;2^{\,v_2(c_1-c_2)},\;0\bigr)\qquad\text{for \emph{all four} sign choices.}$$

**One node = one ultrametric distance.** N1: `2576` cells. Nothing else is stored, and the lifts are
already invisible.

#### The induction step: ultrametric minimum, then a parity count

For a node `u\cup w`, `e_j(u\cup w) = \sum_i e_i(u)e_{j-i}(w)`, so the parent profile is the
convolution minimum `\min_i\bigl(v_u(i)+v_w(j-i)\bigr)`. N4 on a balanced binary tree: when the
minimum is attained **once** it is exact — `174` of `174` cells. When it is **tied**, the residue
field settles it:

> **The parity rule.** Every unit of `R` is `\equiv 1 \pmod{\mathfrak p}` (the residue field is
> `\mathbb F_2`), so `c` terms of equal valuation `v` sum to `c \bmod 2` in the residue field:
> $$\textbf{a tied minimum of multiplicity } c \textbf{ survives at } v \iff c \textbf{ is ODD},$$
> and when `c` is even the node goes strictly deeper.

N4 verifies this on all `90` tied cells (`3` odd, `87` even). So the merge rule in full is

$$\textbf{parent} \;=\; \textbf{ultrametric minimum} \;+\; \textbf{parity count of the minimisers.}$$

`[X]` Note what this is *not*: it is **not** a domination argument. The analogous reading of the
descent inequality was refuted earlier in this chain, and the tie set here is measured — ties are
**common, not rare** (`90` of `264` cells), and `87` of `90` go deeper.

#### It subsumes what was found piecemeal

N6 checks two instances:

- **Lucas is the parity rule at the bottom.** `e_j`'s `\binom{m}{j}` monomials are all units, so they
  all sit at valuation `0` and the minimum survives iff `\binom{m}{j}` is odd. That is exactly
  "even layers are free".
- **The antipodal `b=1` row is the parity rule with count `h/2-1`.** All `h/2-1` terms sit at `h/2`,
  an **odd** count, so `v(e_j) = h/2` exactly; at `b\ge2` the minimal group has `h/4` terms, an
  **even** count, so it cancels. The dichotomy is a parity count of terms, nothing more.

T1's level payments are the same rule applied once per level of the tower.

#### Where the section is, and where it is not

`e_j(S;T) \equiv e_j(S;V) \pmod 2` holds at **every node**, and `v(2)=h`, so **a node whose depths
all stay under one octave is section-blind**: every section gives the identical profile (N2). Build =
verify is deterministic there, with nothing to choose. And the threshold sits at the very top:

| | |
|---|---|
| `h=16` | every *proper* subset of the `14` leaves is section-free; only the **complete** set splits |
| `h=32` | sign-free through `29` of `30` leaves |

(N3, and measured again during planning.) So **the entire section-dependence of the problem is
concentrated in the last merge.** A corollary worth stating on its own (N5): **for every odd wall `d`
no layer ever reaches the octave, so the whole tree — root included — is section-free and all
`2^{h-2}` sections have identical valuations.**

#### The node state, exactly: `h` bits, and they buy exactly one octave

`R/2 = \mathbb F_2[t]/(t^h)` **as a ring**, so modulo `2` the entire tower is polynomial arithmetic on
`h`-bit words:

> a node is `h` bits per layer, the merge is a **carry-free convolution** in `\mathbb F_2[t]/(t^h)`,
> and the valuation is the **lowest set bit**.

N7 verifies all three on the balanced tree (`264` cells). That is a genuine **bounded-state Merkle
step** — `h` bits in, `h` bits out, no hash, no carry — and the parity rule is just its lowest bit.

And it is exact for **exactly one octave**. When a layer's `h` bits all cancel, the state is
exhausted, the integer carry takes over, and the step stops being `h` bits. That is precisely where
`§88` measured the fine state growing like `4^{\text{level}}`. **So the Merkle intuition is right,
with a sharp boundary: `h` bits per node buys one octave, and the open problem lives at the boundary.**

#### What this settles, and what it does not

It settles the shape the user asked for: the tower is one recursion, a node is `h` bits, build and
verify are the two evaluation orders, and the induction step is a carry-free convolution whose lowest
bit is the parity rule. It also localises the difficulty precisely — everything below the last merge
is deterministic, and everything within one octave is a bounded-state automaton.

It does **not** close the corner, and the reason is now sharp: when a tie has **even** multiplicity
the profile alone does not determine the parent — you need the next digit of the minimising units,
which is exactly `§88`'s **fine state**, and `§88` measured that state to be *unbounded* in the
conductor (`16, 64, \ge172 \approx 4^{\text{level}}`). The parity rule is the complete first-order
answer; the even-tie case is the open stratum, and it is not a bounded-state automaton.

**Fence.** N1–N7 proved and verified. The merge rule is exact at unique minima and at odd ties, and
the `h`-bit carry-free step is exact for one octave; even ties past the octave are open and are the
same object as the corner.

**The prize is not proved.**

### THE ONE-POINT OBJECT — and the law it is the degenerate case of `[P]`+`[T]` (new, 2026-09-11)

Harness `experiments/ns1003dm_onepoint.py` (1.1 s), P1–P6 PASS.

Recursing on the one-point object turns out to answer a bigger question than it asks: it gives the
ground for **every** family at once, and with it a version of T1 that never mentions wall pairs.

#### The general ground law: `q_n` is `h_n` of the **removed** roots

For any removal set `R`, `V = [0,h)\setminus R`, the fold gives
`Q_R(Y) = (1-Y^h)/\prod_{w\in R}(1-ζ_h^wY)`, and since
`1/\prod(1-x_iY) = \sum_n h_n(x)Y^n`, for every `n \le h-|R|`

$$\boxed{\;q_n \;=\; h_n\bigl(ζ_h^{\,w} : w\in R\bigr)\;}$$

the **complete homogeneous symmetric function of the removed roots**. That is the entire ground, for
every family at once, and it grades the whole problem by `|R|` alone:

| `\|R\|` | `q_n` | corner |
|---|---|---|
| `0` | `[n=0]` | full circle, trivial |
| `1` | `x^n` — **a unit, never zero** | **none at all** |
| `2` | `(x^{n+1}-y^{n+1})/(x-y)` | zero iff `(x/y)^{n+1}=1` — the wall pair's full rotation |
| `\ge 3` | `s_{(n)}(x,\dots)` | a Schur vanishing condition |

P1 checks it at `|R| = 1,2,3`; P4 recovers the wall pair's rotation condition as the `|R|=2` row.

#### The one-point theorem, in three lines

With `|R| = 1` the ground `q_j = ζ_h^{wj}` is a **unit** at every layer, so `v(q_j) = 0 < h = v(2)`
and the fold's no-cancellation argument applies at *every* layer:

$$v\bigl(e_j(T)\bigr) \;=\; 0 \qquad\text{for every section and every layer.}$$

**The one-point family is completely free** — every coefficient is a unit, so it can never vanish,
and there is no corner, no ladder, and nothing to certify. P3: `11\,776` cells, exhaustive at `h=8`.

#### What that does to the open stratum

The antipodal wall `d = h/2` has no orphans, and its merged even part `E = \prod_c(1+u_cY)` is
**exactly a one-point object** (class set `[0,h/2)\setminus\{h/4\}`). So **all of `E`'s coefficients
are units and carry no depth at all** (P6). The depth sits entirely in the leave-one-out factors
`E_c = E/(1+u_cY)` — and removing one more class from a one-point object gives a **wall pair** again,
with separation exactly `c` (P5). So the tower alternates

$$\text{wall pair} \xrightarrow{\ \text{antipodal merge}\ } \text{one-point}
 \xrightarrow{\ \text{leave one out}\ } \text{wall pair},$$

and the one-merge expansion of the antipodal wall acquires a **fully explicit valuation multiset**:

$$v\bigl(\delta_c\,E_{c,(j-1)/2}\bigr) \;=\; \frac h2 \;+\; 2^{\,v_2(c)+1}\bigl(2^{\,b-1}-1\bigr),
\qquad b = v_2(j+1),$$

whenever `v_2(c)+b<k` (off the corner one conductor down), with `h/2^{r+2}` terms at each
`r = v_2(c)`. The `h/2` is the merge; everything else is the wall-pair law one level down. P6:
`552` cells.

**Why `b=1` terminates, in one line.** At `b=1` the exponent `2^{b-1}-1 = 0`, so *every* term sits at
exactly `h/2` — and there are `h/2-1` of them, an **odd** number, so the sum is a unit times
`\mathfrak p^{h/2}` and `v(e_j) = h/2` exactly. For `b\ge2` the minimal group has `h/4` terms, an
**even** number, so it cancels and the ladder continues. The whole dichotomy at the antipodal wall is
a parity count of terms.

#### GENERAL T1 — T1 was never about wall pairs

Nothing in the fold's no-cancellation argument used `|R| = 2`. For **any** removal set `R` and any
layer `j \le h-|R|`:

> $$v\bigl(h_j(ζ_h^{\,w}:w\in R)\bigr) < h = v(2) \;\Longrightarrow\; v(e_j(T)) = \tfrac12 v(h_j)
> \quad\text{for \emph{every} section, hence } e_j(T)\ne0 .$$

P7 measures the coverage: **`100\%` of layers at `|R|=1`** (the whole family, by the one-point
theorem) and `87$-$93\%` at `|R| = 2,3,4`, with zero violations. T1 is not a statement about wall
pairs — it is the statement that **the ground sits under one octave**, and the ground is `h_j` of the
removed roots whatever `R` is. This extends the only unconditional row of `S1b` off the wall-pair
family for the first time.

#### The antipodal ground, in closed form `[M]`

For the antipodal wall `d = h/2`, the ground valuation is exactly

| layer | `v(e_j(V))` |
|---|---|
| `b = 1` | `h/2` |
| `b = 2` | `h` |
| `3 \le b \le k-2` | `h + 2^{\,b+1} - 6` |
| `b = k-1` (middle) | separate: `24, 64, 154, 314, 634` at `h = 16,\dots,256` |

verified at `h = 32, 64` in the harness (P8) and at `h = 128, 256` in a background run — every
interior row, four conductors. `[M]` measured, not derived.

**Fence.** P1–P8 proved and verified except P8, which is `[M]`. This explains the antipodal wall's
structure completely and reduces its ladder to an explicit multiset with explicit multiplicities; it
does **not** evaluate the cancellation among the `h/4` equal-valuation terms when `b\ge2`, which is
the open stratum.

**The prize is not proved.**

### THE MERGE TREE — the wall is a full rotation, and every constant is a leaf count `[P]`+`[T]` (new, 2026-09-11)

Harness `experiments/ns1003dl_merge.py` (1.4 s), W1–W2 and L1–L8 PASS. Two questions, both yes.

#### (W) The wall **is** a full rotation on the cycle

With `η = ζ_h^d`, the ground coefficient `q_j = 1+η+\cdots+η^j` is the **partial sum along the walk**
`0, d, 2d, \dots, jd` in `ℤ/h`. One complete rotation visits every element of `\langle d\rangle =
\langle 2^a\rangle` exactly once, so it contributes a full set of `s`-th roots of unity
(`s = h/2^a = \mathrm{ord}(η)`) and **sums to zero**. Therefore

$$q_j = 0 \iff h \mid d(j+1) \iff \text{the walk closes into whole rotations} \iff a+b\ge k,$$

and `q_n` depends only on `n \bmod s`: the fold sees **only the incomplete last arc**. W1: `1235`
cells. "The corner", "`q_j=0`" and "the walk closes" are three names for one thing.

#### (M) Building from a merge of two leaves explains every constant

**The fold is born at a leaf.** For one leaf, `(1+sX)(1-sX) = 1-ζ^{2c}X^2` because `ε^2=1` — the
sign dies at a single merge with its own reflection (L1). The fold is a **norm**, hence
multiplicative, hence it holds at **every node of every merge tree** (L2, checked on random trees).
There is no induction hypothesis beyond "leaves merge". That is the entire content of
`P_T(X)P_T(-X)=Q(X^2)`.

**`v(2) = h` is a leaf count.** `2 = \prod_{c\ \mathrm{odd}}(1-ζ^c)` over the `h` primitive `2h`-th
roots, each factor of valuation `1` (L8). So the octave is the **degree of the field = the number of
leaves in the full tree**. It was never a parameter.

**`h/2` is one antipodal merge.** Merging leaves `c` and `c+h/2` gives `1+\delta X+uX^2` with
`\delta = ε_cζ^c(1\pm ζ^{h/2})`, and `v(1-ζ^{h/2}) = v(1+ζ^{h/2}) = 2^{k-1}`, so `v(\delta) = h/2`
for **all four sign choices** (L3). Section-independent, by the merge alone.

**`2^a` is the two orphan leaves.** `V = [0,h)\setminus\{0,d\}` loses one leaf from the pair
`\{0,h/2\}` and one from the pair containing `d`, leaving the orphans `ζ^{h/2}` and `ζ^{d+h/2}`,
whose sum has `v = 2^a` for all signs (L4). When `d = h/2` both removals fall in the **same** pair
and there are **no orphans at all** — which is exactly why the antipodal wall is the clean case.

**The tower.** After merging, the quadratic factors are `u_p = \pm ζ_h^{\,c+h/4}`: the **same wall
pair one conductor down**, with `d' = d \bmod h/2` and `v_2(d') = a`. So `a` is *preserved*, `k`
drops by one, and the tower has height `k-1-a`, ending at the orphan-free antipodal wall (L5).

**T1's constant is a sum of level payments.** Each level pays its orphan sum, and valuations double
going up one conductor, so

$$2^a(2^b-1) \;=\; 2^a + 2^{a+1} + \cdots + 2^{a+b-1},$$

one term per level (L7, and the `b=1` and `b=2` rows checked against every sampled section). And

$$a+b<k \iff b \le k-1-a:\qquad \textbf{the corner is exactly running out of levels.}$$

#### The two pictures are one

> **The walk closes into full rotations** `\iff` **`b` exceeds the tower height.**

That is the whole dichotomy, with no constants left unexplained: `h` counts leaves, `h/2` is one
merge, `2^a` is the orphan pair, and `b` counts how many levels the layer can pay for.

#### Into the corner: the antipodal ladder is graded by the number of merges

At the antipodal wall `d = h/2` **both removals fall in the same pair**, so there are no orphans and

$$P_T(X) \;=\; \prod_{c=1}^{h/2-1}\bigl(1+\delta_cX+u_cX^2\bigr),\qquad v(\delta_c) = h/2 \text{ exactly}.$$

An odd coefficient `e_j` must use an **odd number `r` of the `\delta`'s**, so its `r`-merge term sits
at valuation `\ge r\,h/2`: the ladder is graded, in units of a half-octave, by *how many merges the
layer spends* (M3). The `r=1` term already determines everything below `3h/2`:

$$e_j(T) \;=\; \sum_c \delta_c\,[Y^{(j-1)/2}]E_c \pmod{\mathfrak p^{3h/2}},\qquad
 E=\prod_c(1+u_cY),$$

and its valuation *is* `v(e_j)` whenever it is under `3h/2` (M1, M2). **This separates the section
variables**: rewriting each pair as (leaf sign `ε_c`, alignment bit `σ_c`), `\delta_c = ε_cζ^c w_0
i^{σ_c}` is **linear in `ε`** for fixed alignment, while `E` depends **only on `σ`** — and `E` is
itself a section one conductor down. So the first level is linear algebra in `ε`, and the recursion
is carried entirely by `σ`.

`[T]` One structural surprise: the class set of `E` is `[0,h/2)\setminus\{h/4\}` — **a single point
removed, not a pair** (M4). The antipodal wall descends to the *one-point* family, so the induction
leaves the wall-pair family at its last step. That is a concrete reason the antipodal cells are the
ones that escape every certificate.

**What it does not do.** It does not close the corner. Once `b` exceeds the height there are no more
level payments, the section stops being invisible, and the open stratum begins; the `r=1` expansion
reaches only `3h/2`, while the antipodal maxima sit at `(k-1)h/2`. The merge tree explains *why* the
corner is where it is and *how* its ladder is graded; it does not evaluate it.

**Fence.** W1, W2, L1–L8 and M1–M4 proved and verified. The corner remains open exactly as before.

**The prize is not proved.**

### THE CRYSTALLINE DESCENT — one conductor per step, half an octave per step `[P]`+`[M]`+`[T]` (new, 2026-09-11)

Harness `experiments/ns1003dk_descent.py` (49 s), D1–D5 PASS. **This is the inductive mechanism the
run was looking for**, and it reduces the last open stratum to a single non-degeneracy.

#### The split — the wall pair contains itself, one conductor down

`V = [0,h)\setminus\{0,d\}` splits by **parity**. The even classes are `c = 2c'` with
`c'∈[0,h/2)\setminus\{0,d/2\}`, and `ζ^{2c'} = ζ_h^{c'}`: that is **exactly the same wall pair one
conductor down**, with `a \mapsto a-1`. The odd classes are all `h/2` of them, with no wall. So

$$P_T(X) \;=\; A(X)\cdot B(X),\qquad A = \text{a section at conductor } h,\quad B = \text{an odd section},$$

`\deg A = h/2-2`, `\deg B = h/2`, and the **middle layer `j = h/2-1` of `T` sits directly above the
middle layer `j' = h/4-1` of `A`**, since `j = j' + h/4`. (D1.)

#### The odd part is completely rigid, and contributes exactly one half-octave

Apply the fold to `B` alone: the odd classes give `\prod_{c\ \mathrm{odd}}(1-ζ_h^cY) = 1+Y^{h/2}`, so

$$B(X)B(-X) \;=\; 1+X^h \qquad\text{for \emph{every} odd section} \tag{D2}$$

hence `q^B_w = 0` for all `0<w<h/2` — the odd part is *entirely* corner. Its ground valuations are

$$v(b_w) \;=\; h - 2^{\,v_2(w)+1}\qquad (0<w<h/2),$$

all `< h`, so by **octave rigidity they are the same for every odd section**. The minimum over
interior `w` is `h/2`, attained **uniquely at `w = h/4`** — and `h/4` is exactly the index that pairs
with `j'`. (D3.) *That single index is the entire source of the `+h/2`.*

#### The descent

Writing `e_j(T) = \sum_u a_u b_{j-u}`: the `u = j'` term has valuation exactly `2v_h(a_{j'}) + h/2`
(valuations double going up one conductor), and **every other term has `v(b_{j-u}) \ge 3h/4`**. And
measurement gives

$$\textbf{(D)}\qquad v\bigl(e_j(T)\bigr) \;\le\; 2\,v_h\bigl(e_{j'}(A)\bigr) \;+\; h/2 .$$

D4 verifies (D) on **`33\,668` sections** — *every* section at `h=16`, heavy structured samples at
`h=32` and `h=64` — with no violation, and a background run adds `200` sections at **`h = 128`, the
keystone conductor `256`**, across `a = 2,\dots,6`, again with no violation and with equality
attained at `a=2` and `a=6`.

`[X]` **The obvious derivation of (D) is false, and is retracted here.** It is tempting to read (D)
off the ultrametric minimum rule, the `u=j'` term being the only one whose `b`-factor sits at `h/2`.
**The minimum is not at `u=j'`.** `A`'s *even* layers are units (`v_h(a_u)=0`, Lucas) and they pair
with odd `w`, where `v(b_w) = h-2`, so those terms sit far *below* the `j'` term. At `h=64`, `a=3`,
ground section: the minimum is `62`, attained at all **sixteen** even `u`; the `j'` term is at `120`;
the true value is `98`. **The depth comes from cancellation among the shallow even-`u` terms**, not
from domination by the `j'` term. D6 records this at every cell tested (`0` of `7` have the `j'`
term minimal). So (D) has `33\,668` confirming sections and **no mechanism**.

#### The descent is a composition — the crystalline group law

Split both factors into even and odd parts, `A = A_e(Y)+XA_o(Y)`, `B = B_e(Y)+XB_o(Y)`, `Y = X^2`.
Then `P_T = A\cdot B` becomes the **Brahmagupta composition** (D7):

$$P_e = A_eB_e + Y\,A_oB_o,\qquad P_o = A_eB_o + A_oB_e,$$

i.e. `(A_e+\sqrt Y A_o)(B_e+\sqrt Y B_o)`, and the fold norms multiply:
`Q_A\cdot(1+Y^{h/2}) = Q`. So the section at conductor `2h` is the **product of a section one
conductor down with a fixed rigid element**, in the quadratic ring `R[X]/(X^2-Y)` — the descent is a
group law, not a bookkeeping split. `e_j(T)` for the middle (odd) layer `j` is exactly
`[Y^{j'}]P_o = [Y^{j'}](A_eB_o+A_oB_e)`.

#### What (D) gives

`(D)` plus attainment is the recursion, and D5 checks the arithmetic to `k = 11`:

$$\max(k,a) \;=\; 2\max(k-1,a-1) + h/2,\qquad \max(k,1) = h-2,$$

and the base is a **proved** cell: at `a = 1` the middle layer has `a+b = k`, ground `h-2^a = h-2 < h`,
so it is rigid. The induction then yields the middle-layer law `(a+1)2^{k-1}-2^a` — **finite**. Being
finite, it closes the escaping stratum of the wall-pair theorem, and with it

$$\textbf{(K1) on the whole wall-pair family, at every conductor.}$$

#### What is still missing, exactly

`[M]` **(D) is not proved, and no mechanism for it is claimed.** The domination reading is refuted
above. What (D) *is*, concretely: the shallow even-`u` terms cancel down through `h/2 - 2` digits
of room, and (D) asserts that after that cancellation the result never beats the `j'` term. Finding
the reason is the open problem; the honest status is `33\,668` sections with no counterexample, and
every conductor from `16` to `128` consistent.

`[P]` **AMENDMENT (2026-09-12): "no mechanism" is no longer accurate, and one of the two failure
modes is closed.** At the middle layer `|V| = h-2 = 2j`, so complementation `S \mapsto V\setminus S`
permutes the `j`-subsets and gives the exact identity `\overline{e_j(T)} = E\,\zeta^{-\Sigma}e_j(T)`,
`\Sigma = \sum V`. With the conjugation-parity rule — if `\bar x = \zeta^{-m}x` then
`v(x) \equiv m \pmod 2`, because `K/K^+` is ramified of degree `2` at the prime over `2` — this
forces `v(e_j(T))` to be **even** for every section, and, split as `e_j = \beta + \zeta\alpha` over
`\mathbb Z[\zeta_h]`, forces `v_h(\alpha)` and `v_h(\beta)` to have **opposite parities**. So the tie
in the ramification split `v = 2\min + [\text{equal}]` can never fire, and the ties among the terms
`\tau_u = a_ub_{j-u}` are exactly the orbits of the involution `u \mapsto h/2-2-u`, whose **unique
fixed point is `u = j'`** — which is why D6's minimum is never unique, a theorem now rather than an
observation. When `\tau_{j'}` attains the minimum, (D) follows with equality; `[M]` it never does in
`676` cells tested, so the open branch still carries all of (D), which is now exactly the two-sided
alternative `v_h(\alpha) < v_h(T')` **or** `v_h(\beta) \le v_h(T')` — and each branch fails on its
own. See `notes/DESCENT_INEQUALITY_CONJUGATION_20260912.md` and
`experiments/ns1003dz_conjugation.py` (`PASS Z1–Z8`, `59` s). **(D) is still not proved.**

**Fence.** D1, D2, D3, D5, D6 are proved and verified; the split, the rigidity of the odd part, the
`b`-valuation law and the uniqueness of the index `w = h/4` are theorems. **(D) is measured, not
proved**, and `[X]` its domination derivation is withdrawn. The chain from (D) to `(K1)` on this
family is complete and written above; without (D) the stratum `b=k-1`, `a\ge4` stays open.

**The prize is not proved.**

### THE WALL-PAIR THEOREM — `(K1)` on this family, all but one stratum `[P]`+`[T]` (new, 2026-09-11)

Harness `experiments/ns1003dj_cornerlaw.py` (24 s), L1–L5 PASS.

Put together, the four mechanisms of the fold cover **everything except one stratum**, and each gives
the valuation *exactly*, for **every** section — no census, no search, no sampling.

> **Theorem.** For every `h = 2^k`, every wall pair `\{0,d\}`, every layer `j` and every section `T`,
> `e_j(T)\ne 0`, with `v(e_j(T))` given exactly, in each of the following cases:
>
> | | hypothesis | value | mechanism |
> |---|---|---|---|
> | (i) | `j` even | `0` | Lucas: `\binom{h-2}{j}` is odd |
> | (ii) | `a+b<k` | `2^a(2^b-1)` | the fold: `v(q_j)<h=v(2)`, no cancellation |
> | (iii) | `v(e_j(V))<h` | `v(e_j(V))` | octave rigidity: `-1\equiv1 \bmod 2` |
> | (iv) | the level-1 residue survives | `h+i^*<2h` | level 1 is `\mathbb F_2`-affine |
>
> and the cells escaping all four are **exactly**
> $$b = k-1 \quad\text{and}\quad (a+1)2^{k-1}-2^a \;\ge\; 2h,$$
> i.e. the **middle layer** with `a \ge 4` — one `(a,b)` class per value of `a`.

L5 verifies the escape characterisation at `k = 5,6,7`; the escaping classes are

| conductor `2h` | `k` | escaping `(a,b)` | corner cells covered |
|---|---|---|---|
| `64` | `5` | `(4,4)` | `25` of `26` |
| `128` | `6` | `(4,5)`, `(5,5)` | `55` of `57` |
| `256` | `7` | `(4,6)`, `(5,6)`, `(6,6)` | `117` of `120` |

**So `(K1)` is proved on the wall-pair family at conductors `16`, `32` and `64`** — the first two
by exhaustion (`3\,689\,536` pairs, `0` vanishings), and **`64` by the theorem plus one exact
level-2 solve** (`h=32`, `(a,b)=(4,4)`: maximum exactly `64`, no cap), not by enumerating `2^{30}`
sections. At conductor `128` two classes remain, at `256` three, each with a verified finite lower
bound (`144`, `160` at `k=6`) but no finiteness proof.

**What this replaces.** The old residue was "`4\mid d` and `4\mid(j+1)`" — a *quadrant*. The residue
is now a **stratum of codimension one in it**: only `b = k-1` survives, and only for `a\ge4`. The
count at conductor `256` is `3` classes out of `120` corner cells.

**Fence.** (i)–(iv) are proved; the escape characterisation is `[T]` at `k=5,6,7` and follows the
middle-layer law, which is itself `[T]`. Finiteness on the escaping stratum is **open** — that is now
the entire content of `(K1)` for this family.

**The prize is not proved.**

### THE CORNER MAXIMUM, EXACTLY — and `(CM)` is **not** a closed form `[P]`+`[T]`+`[X]` (new, 2026-09-11)

Harness `experiments/ns1003dj_cornerlaw.py` (2 s), L1–L4 PASS.

Because level 1 of the ladder is `\mathbb F_2`-**affine** (a theorem, ns1003dg F6), whenever its
residue survives the greedy elimination the maximum is **exact, with no search**:

$$\max_F v(e_j(T)) \;=\; h + i^*,\qquad i^* = \text{the filtration distance from } e_j(V)/2
 \text{ to the span of the single-flip columns.}$$

With rigidity (`ground < h \Rightarrow \max = \text{ground}`) this **determines every corner cell**
except the few whose level-1 residue is killed. L1 checks it against the exhaustive maximum at
`h = 8`; L2 checks at `h = 16, 32, 64` that the predicted value is *attained* by the reconstructed
witness section — `120` cells, every one confirmed by direct evaluation.

**(1) The maximum depends only on `(a,b)`** — not on which wall or which layer realises them. `28`
classes, L3.

**(2) The middle layer `b = k-1` obeys the law, exactly, at every `a` and every `k` tested:**

$$\max_F v(e_j(T)) \;=\; (a+1)2^{k-1}-2^a \qquad (k = 4,5,6;\ \ a = 1,\dots,k-1).$$

At `k=6` that is `62, 92, 120, 144, 160` for `a = 1,\dots,5`.

**(3) `[X]` There is no simple two-parameter closed form off the middle layer.** The natural
extension of (2), `(a+b-k+2)\,h/2 - 2^a` (which is (2) rewritten with `e = a+b-k`), agrees at `23` of
`28` classes and **fails** at

| `k` | `(a,b)` | law | true |
|---|---|---|---|
| `5` | `(4,3)` | `48` | **`49`** |
| `6` | `(4,3)` | `80` | **`81`** |
| `6` | `(4,4)` | `112` | **`104`** |
| `6` | `(5,3)` | `96` | **`80`** |
| `6` | `(5,4)` | `128` | **`104`** |

every one verified by direct evaluation of a witness section. The true values are **not monotone in
`a`**: at `k = 6`, `b = 3` gives `56, 81, 80` for `a = 3,4,5`, and two of them are odd.

`[X]` **The campaign's habit of fitting a polynomial in `(k,a,b)` to the corner maximum is retired.**
The middle layer has a law; the corner as a whole does not. What the corner *does* have is an exact
`O(m^2)` algorithm — the level-1 filtration distance — and that is the right object.

**Fence.** The table is exact and independently attained. `(CM)` as a *formula* is refuted; `(CM)` as
the *finiteness* statement (`\max_F v < ∞`, i.e. `e_j(T)\ne0`) is untouched and still open.

**The prize is not proved.**

### THE REAL FORM — the corner middle layer has no 2-adics in it at all `[P]`+`[T]` (new, 2026-09-11)

Harness `experiments/ns1003di_realform.py` (0.3 s), R1–R7 PASS.

`P_T(X) = \prod_c(1+s_cX) = e_m\prod_c(X+\bar s_c)`, so `P_T` is **self-reciprocal up to the unit
`e_m`** and `e_{m-u}(T) = e_m\overline{e_u(T)}`. Hence `ν_u := |e_u(T)|^2` is a **palindrome of
totally non-negative reals**.

Now correlate `P_T` against its own reflection. On `|z| = 1`,
`(1+s_cz)(1-\bar s_c/z) = z^{-1}s_c(z^2-\bar s_c^{\,2})`, and **the signs square away**:

$$P_T(z)\,\overline{P_T(-z)} \;=\; z^{-m}\,e_m\prod_{c∈V}\bigl(z^2-ζ_h^{-c}\bigr).$$

So the whole alternating correlation sequence `\sum_w(-1)^we_{w-t}\overline{e_w}` is `e_m` times a
**section-free** constant, and vanishes for every odd shift `t`. *This is the commitment that
survives to the next depth* — the section may move freely, but its correlation with its reflection
is pinned down up to one global unit. The circle average at `t = 0` is

$$\sum_{u=0}^{m}(-1)^u ν_u \;=\; e_m\,\overline{q_{m/2}} .$$

**The corner middle layer.** There `q_{m/2}=0`, so that alternating sum vanishes; with the palindrome
`ν_u = ν_{m-u}` and `j = m/2` odd it collapses to

$$\boxed{\;ν_j \;=\; 2\bigl(ν_0-ν_1+ν_2-\cdots+ν_{j-1}\bigr)\;}$$

so the partial alternating sum `A_{j-1}` is **automatically `\ge 0`** at every archimedean place
(R7), and

$$e_j(T) = 0 \iff A_{j-1} = 0 .$$

The corner middle layer is therefore a cancellation among **squared absolute values** — no `2`-adics,
no digits, no census. Every even-index term is strictly positive (Lucas, R5), so the even and odd
halves balance and at least one odd layer is non-zero. **That is all averaging gives**, and it is the
honest reason `(K1)` is not a soft consequence: `\sum_u(-1)^uν_u = 0` does not forbid one individual
`ν_j` from vanishing.

**Fence.** R1–R7 proved and verified. The reduction `e_j(T)=0 \iff A_{j-1}=0` is exact; a lower bound
on `A_{j-1}` is **not** proved and is now the cleanest form of the open statement at the middle layer.

**The prize is not proved.**

## 5. THE ONE PAGE

*Everything this run proved about the wall-pair family, with no census, no phases, no wall calculus,
no unexplained constants. Read top to bottom; each line is one or two lines of proof.*

**Objects.** `h = 2^k`, `ζ = ζ_{2h}`, `\mathfrak p = (1-ζ)`, `v(2) = h`, residue field `\mathbb F_2`.
`V = [0,h)\setminus\{0,d\}`, `m = h-2`. A **section** `T` picks one lift `ε_cζ^c` (`ε_c = ±1`) of each
class `c∈V`; `F = \{c : ε_c = -1\}`. Put `a = v_2(d)`, `b = v_2(j+1)`, `η = ζ^{2d}`.

| | statement | proof |
|---|---|---|
| **1** | `P_T(X)P_T(-X) = Q(X^2)`, **section-free** | `(1+ε ζ^cX)(1-εζ^cX) = 1-ζ^{2c}X^2`; `ε^2=1` |
| **2** | `\sum_{u+w=2n}(-1)^ue_ue_w = q_n`, `q_n = 1+η+\cdots+η^n` | coefficients of 1 |
| **3** | `q_j = 0 \iff a+b \ge k`; else `v(q_j)=2^{a+1}(2^b-1) < h` | `v(1-ζ^t)=2^{\min(v_2 t,k)}`, `∞` iff `2h\mid t` |
| **4** | `(-1)^je_j(T)^2 + 2Σ_j(T) = q_j` | 2 at `n=j`, diagonal split |
| **5** | **T1.** `a+b<k \Rightarrow v(e_j(T)) = 2^a(2^b-1)` for **every** section | `v(2Σ_j)\ge h > v(q_j)`: no cancellation |
| **6** | **corner.** `a+b\ge k \Rightarrow 2v(e_j(T)) = h + v(Σ_j(T))` | `q_j=0` in 4; the `h` **is** `v(2)` |
| **7** | **rigidity.** `v(e_j(V))<h \Rightarrow v(e_j(T))=v(e_j(V))` | `-1\equiv 1 \bmod 2`, so `e_j(T)\equiv e_j(V)` |
| **8** | **even layers are free.** `v(e_j(T))=0` for every even `j` | `m = 1\cdots10_2`, Lucas: `\binom mj` odd iff `j` even |
| **9** | so `(K1)` on this family survives only on `4\mid d` **and** `4\mid(j+1)` | 5, 8 and `a,b\le k-1` |
| **10** | `P_T = P_V\prod_{c∈F}(1-2w_c)`, `w_c = ζ^cX/(1+ζ^cX)` | `(1-z)/(1+z) = 1-2z/(1+z)` |
| **11** | level `r` of the ladder is `e_r(\{w_c\}_{c∈F})`: level 1 `\mathbb F_2`-affine (`=S1'`), level 2 the Witt carry `(e_1^2-p_2)/2` | expand 10 |
| **12** | `\sum_T e_j(T)^2 = 2^m(-1)^jq_j` (zero **exactly** in the corner); `\sum_T e_j\overline{e_j} = 2^m\binom mj` | `(1+ζ^cX)(1+ζ^cY)+(1-\cdot)(1-\cdot) = 2(1+ζ^{2c}XY)` |
| **13** | `v(\binom hj_ζ) = h-2^{v_2(j)}`, so the ground is an explicit convolution | termwise cancellation except `i=j`, which gives `v(2)` |
| **14** | `q_n = h_n(ζ_h^{\,w}:w\in R)` for **any** removal set `R`; `|R|=1` makes it a unit | `Q_R=(1-Y^h)/\prod_{w\in R}(1-ζ_h^wY)` |
| **15** | one node = one distance: merging leaves `c_1,c_2` gives `(0,2^{v_2(c_1-c_2)},0)`, sign-free | `v(1\pm ζ^t)=2^{v_2(t)}`, `0<\|t\|<h` |
| **16** | merge rule = **ultrametric minimum + parity count**: a tied minimum of multiplicity `c` survives iff `c` is odd | every unit is `1` mod `\mathfrak p` |
| **17** | a node is exactly `h` **bits**; the merge is carry-free convolution in `\mathbb F_2[t]/(t^h)`; valuation = lowest set bit | `R/2 = \mathbb F_2[t]/(t^h)` as a ring |
| **18** | `e_j(T) = \sum_i(-1)^iN_i\mathfrak p^i` with `N_i = \sum_{|S|=j}\varepsilon_S\binom{\sigma(S)}{i}\in\mathbb Z`, and `v = \min_i(h\,v_2(N_i)+i)` | `ζ = 1-\mathfrak p`, so `ζ^e = \sum_i\binom ei(-\mathfrak p)^i` |
| **19** | if some `N_i` with `i<h` is **odd** then `v(e_j(T)) = \min\{i:N_i\text{ odd}\}`, **proved** | terms `i<i_0` have `v\ge h+i>i_0`; terms `i>i_0` have `v\ge i>i_0` |
| **20** | `N_0 = K_j(|F|;m)`, a Krawtchouk polynomial | `\sum_{|S|=j}\varepsilon_S = [z^j](1-z)^f(1+z)^{m-f}` |

**`(K1)`, and two things it is *not*.** Line 18 makes the valuation an explicit integer question and
line 19 settles it below the octave *with a proof*: the first odd `N_i` wins outright, because
everything before it carries a factor `2` and everything after it sits deeper. Above the octave line
18 gives only `v \ge \min_i(h\,v_2(N_i)+i)`, with equality exactly when the minimum is attained once.

`[X]` I proposed that uniqueness — "`(U)`" — as the single open statement of `(K1)`. **It is false**:
at `h=32`, `d=16`, `j=7` the minimisers `(10,1)` and `(42,0)` both give `42`, an edge of slope
`-1/h`. What replaces it is **proved**: every minimising term is `\mathfrak p^{\min}` times a unit, so
they sum to `c` mod `\mathfrak p`, and `v = \min` **iff the minimiser count `c` is odd** — the merge
tree's parity rule again. `[X]` I also proposed the finite bound `v \le i_0`, which would have closed `(K1)` outright
since `i_0` is provably finite; **that is false too**, with `17` explicit counterexamples. `[X]` And a
Lloyd-style deduction from line 20 was claimed and retracted. All three are recorded in the
Krawtchouk and Newton-polygon sections. The corner stands open exactly where it did.

**The tower, in one sentence.** Lines 15–17 make the whole thing one recursion: a node is `h` bits,
the merge is a carry-free convolution, the valuation is the lowest set bit, and build = verify are the
two evaluation orders — a genuine bounded-state Merkle step that is exact for **exactly one octave**.
Line 16's parity count subsumes Lucas (line 8), T1's level payments (line 5) and the antipodal `b=1`
row. Every node whose depths stay under `h` is **section-blind**, and measurement puts that threshold
at the very top: at `h=16` only the complete `14`-leaf set splits, at `h=32` only the complete `30`.
**So the entire section-dependence sits in the last merge**, and for every **odd** wall `d` it never
arrives at all — the whole tree is section-free.

**What is therefore proved — the wall-pair theorem.** `e_j(T)\ne 0` with `v(e_j(T))` known exactly,
for **every** section, in four cases: `j` even (Lucas, line 8); `a+b<k` (line 5); ground under one
octave (line 7); and the level-1 residue surviving, where level 1's `\mathbb F_2`-affineness gives
`\max_F v = h+i^*` exactly (line 11). Between them these cover **every** corner cell except

$$b = k-1\quad\text{and}\quad (a+1)2^{k-1}-2^a \ge 2h \qquad(\text{i.e. } a\ge4),$$

one `(a,b)` class per `a`: `25` of `26` cells at conductor `64`, `55` of `57` at `128`, `117` of
`120` at `256`. `(K1)` on this family is therefore **proved at conductors `16`, `32` and `64`** —
the last by the theorem plus one exact level-2 solve, not by enumerating `2^{30}` sections.

**The descent — and what is not proved.** The last stratum descends into itself: `V` splits by parity
into the *same wall pair one conductor down* (`a\mapsto a-1`) and a rigid odd part whose interior
valuations `h-2^{v_2(w)+1}` are section-free and minimal, uniquely, at `w = h/4`. That gives the
arithmetic recursion `\max(k,a) = 2\max(k-1,a-1)+h/2` with base `\max(k,1)=h-2` (a *rigid* cell),
which reproduces the middle-layer law and is **finite** — so the inequality

$$\textbf{(D)}\qquad v(e_j(T)) \;\le\; 2\,v_h(e_{j'}(A)) + h/2$$

would close the stratum and, with it, `(K1)` on the whole wall-pair family at every conductor.
**(D) is measured, not proved**: `33\,668` sections, exhaustive at `h=16`, no counterexample, and
`[X]` its domination derivation is refuted (the ultrametric minimum sits at the *even* layers and
cancels). In the tree language of lines 15–17 the open stratum is exactly an **even tie past the
octave**: the `h`-bit state is exhausted, the integer carry takes over, and `§88` measured that state
to be unbounded in the conductor. `[T]` Exhaustively, at conductors `16` and `32`, no layer of any section vanishes —
`494\,656` pairs in the harness, `3\,689\,536` in the full background scan, zero vanishings.

**Three negatives this run settled, all against previously carried routes.**
`[X]` `(CM)` is **not a closed form**: the exact corner maxima are not a polynomial in `(k,a,b)` —
five verified exceptions, and the values are not monotone in `a`.
`[X]` `(K1^{++})` is **false** at `k=6`: a single flip gives `160 > 5h/2-6 = 154`. The digit budget
is `\Theta(\log h)`, not constant — CRYSTALLINE.md's `3\log_2h` is the right shape.
`[X]` Bounded flip weight does **not** suffice: exhaustive at `h=8,16`, but at `h=32` a pair is
needed and at `h=64` more than a pair.

**Does this prove Crystalline safety?** **No.** It proves `S1b` on the wall-pair family at
conductors `16, 32, 64`, proves four of the five mechanisms parametrically at every conductor,
reduces the residue to **one stratum and one inequality (D)**, and fixes the budget at `O(\log h)`.
Crystalline's rung 3 needs (D) — or `(K1)` directly — on that stratum.

**What the prize needs beyond `(K1)`.** Unchanged and honest, from §4.3: `S1c` (the repaired
`(TOE\le)`), `S1e` (`(O2\mathfrak p)`), **`S2` — general lines, a separate and unowned obligation**,
`S3` (`(K2)`/`(O3)`, finite and out of reach), and `S4` (propagation, `s'\ne1`, `(O5)`, `(O6)`).
`(K1)` is one row of one column of the safety half.

**The prize is not proved.**
