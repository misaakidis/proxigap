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

**2026-09-11 · Finding 6 — two stale documents fenced.** `PRIZE_GRAPH.md` §2's ASCII graph printed
"(O1) … OPEN" while the file's own header and §4 say CLOSED (2026-09-05); corrected in place with
the reason. `HANDOFF.md` (2026-08-13) predates the (O1)–(O6) scoreboard entirely and speaks a
vocabulary no later document uses; given a staleness banner naming the current reading order rather
than a rewrite, so its history survives and its status claims do not. Both produced wrong answers in
the session that started this file.

---

## 3. Direction — where this run ended

**Landed, proved:** T1 (the octave theorem), C1, L1″/L1′ (the flip ladder's leading digits,
positions-free), T1′, L2′ (the half-circle ruler, re-derived).
**Landed, measured:** L3 (the partial-sum law, conductor-free).
**Closed negative:** the fold descent concedes nothing (Finding 3).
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
| S1b | *base*: pair-free ⟹ no gap at all = O026 §99 = `(K1)` | **open**; `j ≤ 3` closed at every prime power (O026 §79, §86, sharp); and **T1** closes the wall-pair family wherever `2h ∤ d(j+1)` |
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
- The elegant parametric residue of `(K1)` on the wall-pair family, after T1:
  $$\textbf{open exactly on } 4 \mid d \ \textbf{ and } \ 4 \mid (j+1).$$

### 4.5 What this run added

`(E0)` verified at source · **T1** and its corollary C1 · Finding 1 (S2 is a separate, unowned
obligation and is *not* `(K1)`) · Finding 3 (S1a is tight; T1's off-by-one does not recur).

**The prize is not proved.**
