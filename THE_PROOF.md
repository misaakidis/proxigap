# THE PROOF — unique decoding of smooth domains, and the prize point

**2026-08-26; assembled R517, principle R518, splices R521, bridge R525; base corrected R532,
fold identity R533, accidents R534, decomposition R535, list half R536, residue located R537–R538.**
The complete argument, in its most elegant form: six steps, one chart, one determinant, one
budget, one Pascal triangle — all under one cause (§2½), all constants pinned (§9). Every step
carries its status inline; §11 is the honest ledger. This document is the proof core of the paper;
`CHAIN.md` (B1–B141) remains the ledger of record.

---

## 1. The claim

Reed–Solomon codes of rate `ρ` on a smooth domain `D` (`|D| = n = 2^h`) with the FRI fold. Name
the two-sided proximity threshold `δ^*` for mutual correlated agreement at soundness
`ε^* = 2^{−λ}`: **below** `δ^*` correlated agreement holds with error `< ε^*`; **above** it there
is an attack. (ePrint 2026/680.)

**Scope.** `δ^*` sits **above the Johnson bound** in every menu row (`ρ = ½`: `0.4961` vs
`0.2929`; `¼`: `0.7461` vs `0.5`; `⅛`: `0.8711` vs `0.6464`), so the safety half *strengthens*
the classical guarantee, and the attack band `(δ^*, 1−ρ)` is a sliver of relative width
`a^*/n ≈ 3.9·10^{−3}` immediately below capacity. Deployed STARK/FRI parameters lie at or below
Johnson: **the construction is a tightness counterexample for capacity-seeking proposals, not an
exploit against systems in use** (`notes/PRIZE_SCOPE_ATTACK_APPLICABILITY_20260825.md`).

## 2. The proof in one breath

> Seen 2-adically, every point of a smooth domain is `1 + (small)`, so the leading arithmetic of
> all its symmetric functions is **Pascal's triangle mod 2**. A proximity lie is a locator with a
> **gap** — a window of consecutive alive readouts one longer than its rung. Alive readouts come
> in runs of length exactly `2^{v₂(mass)}`, so a rung-`a` lie must fold cleanly `⌈log₂a⌉` times.
> The **fold preserves the gap** — the transfer has full rank by one determinant,
> `Res = ±∏(u_i+u_j) ≠ 0`, the strong antichain — while **halving the mass**; carries break the
> run and are taxed by slack, `σ′ = σ/2 − u`, into corner-sized dust; so every lie telescopes, in
> `log₂` many folds, to a **coset** (rigid: a torsor of values) or to **nothing**. The census at
> rung `a` is therefore the free census of the `⌈log₂a⌉`-times-folded domain — a **staircase**,
> halving at 2-powers, its base an **exact integer** `3^{N/2}` (a pair-free configuration *is* its
> value's ternary coordinates) — and the answer sits at the bracket-entry rung:
> `a^* = 2^{s^*−1}+1`, `s^* = ⌈log₂(c\,n/A)⌉` with `c = \log_23/2`, **`δ^* = 1 − ρ − a^*/n`** —
> two-sided automatically, because attack and safety are the two ends of one stair.

Everything below is this paragraph, one clause at a time.

## 2½. The principle *(R518)*

> **Smoothness means the fold exists — and the whole proof is that everything distributes over
> it.** Counts distribute by **Lucas** (`\binom mj ≡ ∏_b\binom{m_b}{j_b}` — the leading census
> is the product of the tree levels' censuses); values distribute by the **distribution
> relation** (`(1−ζ_{2N})(1+ζ_{2N}) = 1−ζ_N` — value = root-unit × ∏ emitted twists, the
> receipt calculus, complete by Bass/Ennola); **one determinant** makes each step of both laws
> exact. The shared error of both is **carries** (Kummer's theorem is the counting shadow of the
> slack tax — the same carries, counted on the census instead of the budget), and **every
> failure of distribution is corner-local** (the residue principle: the budget that creates a
> deviation also terminates it early — torsor-sized or empty). Merkle, literally: the hash is
> the fold, binding is the determinant, the leaf census is Lucas, the openings are receipts,
> and building/verifying are the two evaluation orders of one Bellman recursion — whose
> leading-digit evaluation **is** Lucas's product formula.

The six steps below are this principle unfolded: §§3–7 are the count half and its error
calculus; the value half rides along as the torsor/receipt bookkeeping at every corner.

## 2¾. The bridge: the census **is** the error `[P — R525, B128]`

Before any smoothness: for a code `RS_k(D)`, a radius `δ = 1−ρ−a/n`, and any line
`L = \{f_0+γf_1\}`, let `W_S = \{g : g|_S ∈ C|_S\}` (codimension `a`) and take the classical GRS
dual `λ_i(f) = Σ_{x∈S}x^if(x)/V_S'(x)`, `i < a`. The **2×`a` incidence matrix**
`M(S) = [λ(f_0); λ(f_1)]` decides everything:

> `\mathrm{rank}\,M(S) = 0` ⟺ `L ⊆ W_S` — **correlated agreement on `S`** (the good event);
> `\mathrm{rank}\,M(S) = 1` (with `λ(f_1) ≠ 0`) ⟺ **exactly one** bad challenge,
> `γ_S = −λ_i(f_0)/λ_i(f_1)`; otherwise none. In syndrome polynomials: **the gap is
> proportionality `Λ_{f_0} = −γΛ_{f_1}`, the certificate is the constant.**

> ### Hence `\mathrm{Bad}(L) = \mathrm{image}(S ↦ γ_S)` — an equality: **the MCA error is exactly the census of certificate values divided by `|F|`.**

Two lines of rank algebra, no smoothness, no counting, every pair. This is why the rest of the
document computes a census: *it is the error.* (Verified exhaustively against brute force;
specializing to the monomial pair it re-derives the gap `e_1=⋯=e_{a−1}=0` with certificate
`±e_a(T)`, and at the corner the admissible `T` are exactly the `μ_a`-cosets — §7's corner
theorem, live.)

## 3. The chart: everything is `1 + small` `[P]`

Fix the prime `𝔮` above 2 in `ℤ[ζ_n]`. Every domain point is `x = 1 + u_x` with `v(u_x) > 0`
(`v(u_x) = 2^{v₂(\mathrm{pos})}` — the shells); `v(2) = h`. Three immediate consequences:

- **Pascal is the leading theory.** For any `m` points, `e_j(T) ≡ \binom mj` mod `𝔮`, and every
  readout is the unitriangular binomial transform (`X = 1+u`) of the digit line: the alive bits
  of the whole program — `\binom{m−1}d` (cells), `\binom{m−2}{d−1}` (signs), the Pascal column
  `\binom{m−1−t}{d−1}` — are rows of this one matrix.
- **The ultrametric is a strong antichain.** Minimal vanishing sums of domain points are
  antipodal pairs `x + (−x)`; a pair-free set has **no** vanishing sub-sums. Concretely: for a
  pair-free `U`, `\ \mathrm{Res}(A_U, B_U) = ±∏_{i<j}(u_i+u_j) ≠ 0` — **the one determinant of
  the proof** (a factor vanishes iff `u_j = −u_i`, an antipodal pair).
- **Signs cost `h` digits.** `−1 ≡ 1` mod `𝔮^h` and not deeper: the residue field forgets signs;
  remembering one costs exactly `h` — the source of every two-scale phenomenon (the sign stage,
  the `2Δ`-invisibility, the count-digit ladder).

## 4. Step one — a lie is a gapped locator `[P]`

The domain is a binary tree of involutions `x ↦ −x`; folding is squaring, `μ_n → μ_{n/2}`. Any
disagreement set `T` factors canonically along the tree,

> `V_T(X) = ∏_b D_{U_b}(X^{2^b})`, `U_b` pair-free — **the carry tree**; mass numeral
> `m = Σ_b 2^b|U_b|`.

A rung-`a` failure of correlated agreement is exactly a locator whose window — the top `a`
coefficients of `V_T` (A9: the locator dictionary) — has its first `a−1` entries vanishing
(`e_1 = ⋯ = e_{a−1} = 0`, **the gap**) and the next one as certificate (`γ = ±e_a`). Rung
`= gap + 1`; `a = 1` is always available (`e_1` alive at every mass — hyperplanes are always
met: the attack line below the threshold).

## 5. Step two — the fold preserves the gap `[P]`

Split the level-0 factor by parity, `D_U(X) = A_U(X²) + X·B_U(X²)`; the paired part descends as
the **shared locator**: `(A_T, B_T) = V_{π𝒫}·(A_U, B_U)`, with the Pell coupling
`A_U² − yB_U² = ±V_{Ū}` on the domain. The gap's `a−1` conditions become the **truncated band
stack** of the coprime pair `(A_U, B_U)` acting on the shared locator. A row dependency is a pair
`(p, q)` of bounded degrees with `pB_U + qA_U = 0`; coprimality (`Res ≠ 0`, §3) forces
`A_U ∣ p` with `\deg p < \deg A_U`, so `p = q = 0`:

> **full row rank at every truncation — two lines.** The entire gap transfers onto the
> half-length shared locator, and the certificate rides along as its next coefficient: *the same
> problem, one level down, half the mass.* (At `u = 0` the stack is the `A`-rows alone: the
> cell-closed halving `a ↦ a/2`.)

All rungs are rigid because the same resultant is nonzero at every rung. No counting: the descent
is linear algebra whose determinant is a theorem.

## 6. Step three — pin or pay `[P — derived at R533, B136]`

The whole step is one identity. An antipodal pair gives `(1−ω^iz)(1+ω^iz) = 1−ω^{2i}z²`, so

> `∏_{t∈T}(1−tz) = A(z)·B(z²)` — `A` the **pair-free carry**, `B` the **descendant**.

`A(0) = 1` makes `A` invertible, so the rung-`a` condition reads `A ≡ B(z²)^{−1} \bmod z^a`, and
that inverse is a series in `z²` — **even**. Hence, exactly:

> ### (i) `A`'s **odd** coefficients vanish up to order `a`; (ii) `Ā(y)B(y) ≡ 1 \bmod y^{⌈a/2⌉}` — *the odd half is consumed here, the even half descends as the same problem at rung `⌈a/2⌉`, half the length.* **The fold is derived, not posited.**

Two corollaries. **The carry dichotomy**: if `u ≤ a−1` then every odd coefficient of `A` is killed,
so `A` is even, so its roots are closed under negation — contradicting pair-freeness. Hence

> `u = 0` **or** `u ≥ a` (`a` odd) / `u ≥ a+2` (`a` even) — *the carry spectrum has a void*,

by the strong antichain and nothing else (this supersedes the weaker BCH-style `u ≥ a/2`).
**And `F`**: for `u ≥ a`, `A` has `⌈u/2⌉` odd-indexed coefficients, the conditions kill
`⌈(a−1)/2⌉`, and for odd `a` one further survivor is the certificate, so

> `F = ⌈u/2⌉ − ⌈(a−1)/2⌉ − [a\text{ odd}] = \tfrac{u−a}2` (using `u ≡ a` mod 2).

*This closes the one formula an audit found was **fitted** rather than derived (B117(ii)); three
band-counting attempts had failed because they counted the descendant's unknowns, when the freedom
is in **this level's carry**.* So: **pinned** (`u = 0`) — `A ≡ 1`, the locator *is* the
descendant's, the gap and the certificate descend untouched; **free** (`u ≥ a`) — the certificate
is an affine functional on `F` level-down coordinates and the slack pays at rate two,
`σ′ = σ/2 − a − 2F`. *The pinned/free boundary — where the residue sits — now rests on a
derivation.*

## 7. Step four — the slack law: corners or emptiness `[P]`

Let `σ = m − a` (mass minus rung). The renormalization reads

> ### `σ′ = σ/2 − u` — every fold at least halves the slack, and carry eats it further.

So within `⌈log₂σ_0⌉` folds every telescope terminates: at `σ = 0` — the **corner**, `V = X^a+c`,
a coset `t·μ_a`, its value a **torsor coordinate** `±t^a` (maximal gap ⟹ coset: the corner
theorem) — or at `σ < 0` — **overshoot**, `V = X^{m'}`, roots off the domain: **empty** (the
horizon corner; the vanishing-sum theorem in the slack coordinate). Witnesses are exactly the
carry numerals that land the slack on the diagonal; heaviness buys earliness buys tininess — the
dust digests itself.

## 8. Step five — the gate: the staircase is Lucas `[P as marked]` *(R517)*

Which strata are alive is not case analysis; it is one Pascal row.

- **Row law.** Alive readouts at mass `m` are the odd entries of row `m−1`; trailing-ones
  `(m−1) = v₂(m)`, so they form runs of length **exactly** `2^{v₂(m)}`.
- **Window law.** The rung-`a` window (gap + certificate = `a` consecutive readouts, bits
  `\binom{m−1}{j−1}`) is fully alive **iff `2^{⌈log₂a⌉} ∣ m`** — iff the mass folds cleanly
  `⌈log₂a⌉` times. Lucas runs and carry-free renormalization are the same condition in two
  charts; Kummer is the dictionary (delays = carries).
- **Sign law.** Live masses are even, and the sign bit `\binom{m−2}{d−1}` then forces `d` odd:
  the live eliminations are exactly the odd-`d` ones (the gap propagates; appending degenerates);
  the even-`d` obstruction (R508) lies off the live set.
- **Corners and forced carries.** A corner `m = a` is carry-free iff `a = 2^k` (rung 4: census
  exact, measured). Odd rungs pay forced carries (`u ≡ a`): the bracket-entry rung `2^{s−1}+1`
  pays `s−1` of them — it is its bracket's thinnest, dustiest rung (rung 3: dust ×≈3, measured).
- **Union-domination.** Off-lattice masses break the run, fall to the Pascal column (never
  silent, `t^* ≤ m−d`), land deeper, and by the slack law land corner-early: corner-sized dust,
  at bracket-entry rungs only. The census is carried by the `v₂`-lattice.

## 9. Step six — the staircase and the answer `[P given §8's marked residues]`

The gap pins `⌈log₂a⌉` mass digits; each pinned digit halves the census; so

> ### `β(a, n) = β_{free}\big(n/2^{⌈log₂a⌉}\big) + O(1)` — constant on dyadic brackets `(2^{s−1}, 2^s]`, halving at each edge, dust only at entries.

with base **evaluated exactly** *(R532, B135 — this retracts R519's `H(μ)`)*. Mechanism, from the
horizon: reduction mod `X^{N/2}+1` sends `B ⊆ μ_N` to its **ternary difference vector**, and
`\{1, ζ, …, ζ^{N/2−1}\}` is a `ℤ`-basis, so distinct vectors give distinct values — and all are
realized:

> ### `β_{free}(N) = \log_2\big|\{e_1(B)\}\big| = \log_2 3^{N/2} = c·N`, `c = \log_23/2 = 0.792481` — an **exact integer count**, with **no `Θ(\log N)` defect**.

*A pair-free configuration is its value's ternary coordinates* (kernel = antipodal symmetry = the
antichain; verified exhaustively — **81** at `N = 8`, **6561** at `N = 16`, zero collisions).
R519's `H(μ)` conflated the **family** — the four class-states `∅/+/−/`pair, `4^{N/2} = 2^N` — with
the **image** `3^{N/2}`; the fibre is `2^{\#zeros}`, exponential (average `2^{0.2075N}`), not the
unit orbit. When the agreement set's size is fixed the count is **mass-constrained** (B138),

> `\big|\{e_1(B) : |B| = M\}\big| = \sum_{w ≡ M (2),\ w ≤ \min(M, N/2)} \binom{N/2}{w}2^w`,

verified exactly (**3281 / 3025 / 2256**). *Fence*: this is the **integral** count, valid mod `p`
only when `p ≫ (\text{count})^2` — at `p = 7681` the same counts fall by exactly birthday size; at
deployed parameters the margin is `2^{−54}`. Setting the census against the soundness budget
`A = λ`:

> ### `s^* = ⌈\log_2(c\,n/A)⌉`, `a^* = 2^{s^*−1}+1`, **`δ^* = 1 − ρ − \dfrac{2^{s^*−1}+1}{n}`** — all constants pinned; deficit from capacity `≈ c/A`, inversely proportional to the security parameter (`A = \log_2(ε^*|𝔽|)`, the budget dictionary). At `n = 2^{20}`, `A = 128`: `s^* = ⌈12.6644⌉ = 13`, `a^* = 4097`, deficit `≈ 3.9·10^{−3}` — `ρ = ½: 0.496093`, `¼: 0.746093`, `⅛: 0.871093`.

Since `n/A = 2^{13}` exactly, the fractional part is `−\log_2 c`, so the census sits
**`A(1−c) = 26.56` bits** inside the allowance (`14.6` after the rung union, `14.6 − \log_2ℓ`
after batching — B134). **Two further derivations land on the same rung and need no census at
all**: the builder's freedom is *horizon-only* (`n` bits, chosen before `γ` is drawn) while the
bill is one field element per gap condition, giving `a^*−1 = n/\log_2|𝔽| = 4096` (B141); and the
list threshold `a_{\mathrm{list}} = H_2(1−ρ)\,n/\log_2|𝔽|` lands one rung below (B139).
*Three independent routes, one rung.*

**Robustness, and where the rate and the field enter** *(R522 audit; B135; corpus `TABLE_1`)*: the
staircase's step is `≈ A/2` bits while all finite-size bookkeeping is `O(\log n)`, so `a^*` is
bookkeeping-immune **except at bracket edges**. With the corrected `c = \log_23/2` the `ρ = ½` row
**loses its resonance** — `c·n/A` is no longer a 2-power — so that row is exactly as conditional as
`¼` and `⅛`, no more and no less (B135; this does *not* close it, and R519's "resolves down" stays
retracted). Two scope facts belong beside the answer, and neither is bookkeeping:

- **The answer point is field-size sensitive at `ρ = ½`, and only there.** The classical
  first-moment ceiling — `\log_2\binom{n}{κ+a} − a\log_2|𝔽| ≤ A`, two-sided by [GHSZ02] Lemma 19 —
  admits `a^* = 4097` at `ρ = ½` **iff `\log_2|𝔽| ≥ 255.893`**, i.e. only in the top ~7 % of the
  prize's range, because the cliff is `\log_2|𝔽|` bits per position (16 positions per bit of field
  shortfall; at `\log_2|𝔽| = 255` the ceiling moves to 4112 and `a^* = 4097` sits 3785 bits inside
  it). At `¼, ⅛, 1/16` the requirement is `209 / 142 / 90` bits — immune. **State `δ^*` with
  `\log_2|𝔽|` explicit, never as a bare 4097.** *(That B141's `a^*−1 = n/\log_2|𝔽|` and this
  classical ceiling are the same accounting is a confirmation; that they coincide with no slack is
  why `ρ = ½` has no margin.)*
- **`a^*` is not rate-independent below `⅛`.** The degree count that makes the attack work also
  forces `|B| = |S|/M = κ/M + 1`, so the base support is capped and the operative census is the
  mass-constrained one above, not `3^{N/2}`: `|B| = 129 / 65 / 33 / 17` at `ρ = ½ / ¼ / ⅛ / 1/16`
  gives `a^* = 4097` at the first three and **`a^* = 2049` at `1/16`** (`δ^* = 0.935546`).
  Separately the explicit spread numeral of §11 needs `≈81` digit slots and therefore **fails at
  `⅛` and below** (`|B| = 33 ⟹ 3^{33} = 2^{52.3}`), where the *family* is large enough
  (`2^{134.8}`) but the *certificate* is not: at `⅛` the construction needs `M = 2048`.
  **Each menu row must carry its own `a^*`.**

**Two-sidedness is automatic.** At `a^*−1 = 2^{s^*−1}` — the previous bracket's last rung — the
census is the previous stair, exponent twice the fitting one: the attack has margin `2β − A > 0`
(generic `A`; at degenerate positions the entry dust breaks the tie). The answer rung is where
the staircase's edge and the forced-carry cliff coincide — both are the same `v₂` arithmetic.
*The two sides are the two ends of one stair*: the builder lifts a coset up the tree through
units; the verifier strips every lie down the tree to a coset or to nothing; they meet at every
rung by uniqueness of the descent.

## 10. The toolbox (nothing floats)

- **Pell** — `A² − yB² = ±V_{Ū}`: the channel coupling whose coprimality is the one determinant.
- **Pascal** — the binomial transform: alive bits, delays, the gate, the staircase.
- **Ideal lattice / primes** — the chain `(u^K)`: depth is one number; cancellation costs
  parity; coset extremals; "a smooth domain can only collide with itself."
- **Symmetries / isometries** — values transport by units (grain); corner values are torsors.
- **Merkle** — build and verify are the two evaluation orders of one telescope (Bellman); rigid
  at every rung because the same resultant is nonzero at every rung.
- **The eigenvalue** — the telescope's counting operator has one relevant eigenvalue, the fold's
  ratio ½; the staircase is its geometric decay.

## 11. Statuses — the honest ledger

**Proved outright `[P]`:** the chart and the antichain (§3); gapped-locator normal form (§4); the
fold's full-rank transfer (§5, two lines); the step theorem's rank/dimension clauses (§6); the
slack law, termination, corner theorem, overshoot-emptiness (§7); the gate's row/window/sign/
corner laws (§8 — three-line arithmetic, verified exhaustively; R517).

**Proved as marked:** §8's "delayed ⟹ corner-sized" rides the slack law plus the measured entry
factors (rung 3 ×≈3; rung 4 ≡ 0); §9's staircase inherits it. The free-step value bookkeeping
(affine images composed along numerals) is structural (B117–B118), its boundary constants
measured. *§6's `F` was in this class until R533 and is now **derived** (below).*

**Measured, exact, exhaustive `[M]`:** rung-4 census exact (zero exceptions); rung-3 leak
= `u = 5` corner dust only; 100 % witness containment; live ⟹ odd `d`; mass-6 alive pattern
`{0,1,4,5}` = the row law verbatim.

**Corrected at R532 (B135) — the base constant, and a retraction:** `c = \log_23/2 = 0.792481`
**exactly**, not `H(μ)`. R519 conflated the family (`4^{N/2} = 2^N`) with the image (`3^{N/2}`);
the fibre is `2^{\#zeros}` — exponential — and there is no `Θ(\log N)` defect, the count being an
exact integer. `a^*` is unmoved (`s^* = 13` for every `c ∈ [0.75, 0.85]`), but §9's *explanation*
changes and **R519's "no open constants remain, no open mechanisms remain" was premature.**
*Scope*: `3^{N/2}` needs `2(1−ρ) − 4a/n ≥ 1` — free at `¼, ⅛`, binding trivially at `½`, and
**not computed at `ρ = ¾`**. New support: the structured count is exactly `p`-independent (255 / 8
/ 25 at every prime tested) — *a clean build never wraps, so its arithmetic never touches `p`.*

**Derived at R533 (B136) — the fold in one identity, and the last fitted formula closed:** §6
above. The carry dichotomy (`u = 0` or `u ≥ a`) now comes from the strong antichain — *an even
polynomial has antipodal roots* — and `F = (u−a)/2` is derived rather than fitted to eight points.

**Unified at R534 (B137) — prime accidents are norm divisibility:** an accident is `p ∣ N(v)` for
a short `v`, and the norms are a fixed `p`-independent set, so accidents are pure divisibility of a
precomputed list, not a stochastic process. Parseval (`Σ_σ|σ(v)|² = L·w`) plus AM-GM gives
`|N(v)| ≤ w^{L/2}`, **attained** — whence R404's weight floor `w ≥ p^{2/L}` in two lines, and, as
the equality case, **spectral flatness**, explaining R405. *R404 + R405 + R413 are one mechanism
seen from three sides.* **Calibration fence** `[important]`: with `3^L` vectors and norms in
`[1, L^{L/2}]`, the Poisson heuristic is **asymptotically right and locally meaningless** — every
toy-scale measurement of the dirty side in this program sits in the regime where it fails, and
must be fenced. (It also corrects a discussion claim: the converse "admissible ⟹ coset union" is
**prime-dependent**, tracking divisibility exactly.)

**Decomposed at R535 (B138):** rung = number of parity checks. Rung 0 is the vacuum (`2×0`, rank 0
always — correlated agreement trivially, nothing claimed); rung 1 is the first rung with content
and a fixed point of `a ↦ (a+u)/2`. By §6 each fold consumes the odd half of the window and passes
the even half down, so after `⌈\log_2a⌉` folds the block is exhausted and what remains is **rung 1
with no conditions at all** — no admissibility question, no residue. Hence *pinned at every level
⟺ coset union ⟺ the certificate is a base rung-1 value*, and

> `\mathrm{Bad} = \underbrace{\{±e_1(B)\}}_{\text{exact (§9)}} ∪ \underbrace{\{\text{free-strata values}\}}_{\text{the residue}}`

— "pinned" read at **every** level (witness: `T'' = \{0,1,3,7\} ⊂ μ_{16}` lifted to `μ_{32}` is
pinned at level 0 and free at level 1).

**The list half settled at R536 (B139) — the old item 4 closes:** MCA sweeps a **line** and counts
**values** (`a−1` conditions, `γ` free as the rank-1 ratio of §2¾); the list fixes **one word** and
counts **configurations** (all `a` functionals vanish, no free parameter). **MCA pays `a−1`, the
list pays `a`** — same bill, one line longer — so `a_{\mathrm{list}} = H_2(1−ρ)n/\log_2|𝔽|` gives
`4096 / 3323 / 2226` against `a^*_{\mathrm{MCA}} = 4097`: **MCA binds at every rate**, `δ^*` is set
by MCA and the list follows, and **DEEP comes free** (its error `\mathrm{list}/|𝔽|` lands at the
same rung). Both bounds verified in both directions — the attack word's list **is** the `e_1`
fibre. *The list is not a second open problem: closing the safety residue closes both.*
`[X]` *2026-10-20 (round note §174):* at the corrected answer point `8193` the attack direction fails — the two-term bracket is bought by the free
certificate, which a list pays (`e_M(T) = 0`); the list is attacked by counting only at rungs `≤ 4113` (BLS12-381, rate ½; R536's `4096/3323/2226` become
`4114/3359/2261`), and the list challenge is a second open problem between `4114` and `8191`. The safety direction stands as list safety at rung `a` ⟸ CA
safety of `RS[n/2−1]` at `a+1`; interleaving is free in the prize range.
`[X]` *of the note above (round note §175, same day):* the list **does** follow one rung later — product words attack it through rung `8191` (rates ½, ¼, ⅛;
`4095` at 1/16), so R536 stands at `8193`, with its safety partner the code of dimension `n/2 − 1`.

**The residue located at R537–R538 (B140, B141):** by orthogonality the free-strata count is
`\frac1p\sum_λ\prod_{i<L}\big(1+2\cos(2πλω^i/p)\big)`, whose main term is `3^L/p` and whose error
is governed **entirely by exponential sums over the multiplicative subgroup `μ_N`**. Two
**principled** obstructions block a general theorem: the subgroup is `N = p^{1/32}`, two orders of
exponent below the `p^{1/4}` where subgroup Gauss-sum bounds begin; and the ternary cube sits
**below the lattice smoothing scale** (`η ≳ 1.3 > 1`), so the volume/Gaussian heuristic is not
justified — which is precisely *why* B137's toy counts are erratic. The effective weight floor is
`w ≈ 29`, not 16. Read through the arch: **a clean build's meetings are integral** — the verifier's
descent reproduces the builder's numeral digit by digit as an identity in `ℤ[ζ]`, with no reduction
anywhere — **a dirty build's are modular-only**, and *the residue is exactly the modular-only
meetings*. That is why the clean census is exactly `p`-independent, and why every integral
instrument (determinant, Bellman, fold, slack law) is structurally blind to it.

**Closed at R521 — the two splices written (B124):** *Lemma A (pole–emission balance)* `[P]`:
`A² − yB² = (−1)^u∏(y−u_i²)` — the poles are the folded carry addresses, simple by
pair-freeness; the deferred sign is read as the channel ratio `A/B = −u_i`; emission ⟺ rank
drop, one for one; fibre = the unit orbit (B55's normalization). B61's poles are the code's
emission alphabet, not a defect. *Lemma B (moment-difference law, general `k`)*
`[P as assembled]`: B33's grading gives the `h`-ladder; weights are cell-constant (the third
generator); B97's recursion computes the grade cell-wise with B96's coset extremals as the
ties; `v(Δe_j) = h + v(\text{weighted moment})` off ties (verified exact). Hence **delayed ⟹
corner-sized** — the gate's last joint discharged.

**Audited at R522 (B125):** one caveat closed for free — Lemma A **is** B55/B21's Hensel
nondegeneracy (simple poles = unit diagonals, by pair-freeness); one claim retracted — the
`ρ = ½` edge (above); the chain compresses to four moves — **CODE · FOLD · BUDGET · CROSSING**.

**★ collapsed at R523 (B126):** the tower above the base is mod-`p` faithful **for free**
(twists `= u_i(1+ω^e)`, `e ≠ n/2` by pair-freeness — one line, unconditional), so ★ lives at
the **base ring, conductor `2A/H = 256`, rank `A = 128`** — the budget sets the dimension, not
the domain; the old ledger's 128-dim certificate and the deployed menu's are the same object.
The attack is **constructive and elementary**: the spread numeral — `T_ε` = the preimage of
`B_ε = \{ε_j r^j\}_{j<84}` under `x ↦ x^{2^{s^*−1}}` has `V_{T_ε}(X) = V_{B_ε}(X^{2^{s^*−1}})`
(gap `= a^*−2` exactly, certificate `= ±e_1(B_ε) = ±Σε_jr^j` verbatim) — for any small integer
`r ≥ 5` with `\mathrm{ord}_p(r) = 256`, the `3^{84} ≥ 2^A` challenges are distinct *integers*
`< p`: **positional arithmetic, no computation** (needs `\log_2|F| ≥ 1.55A` — true at the
menu). The number-theoretic input drops from Weber's conjecture to **`h^+(256) = 1`, a theorem
(Miller)**; safety needs nothing (char-free).

**The attack, explicit (R524, B127)** `[P — degree counts; verified end-to-end]`: pair =
**two monomials** `(x^{k+m}, x^k)`, `m = a^*−1` (the classical deep holes); `g_γ = x^k(x^m+γ)`;
witness for the numeral `γ`: `u = g_γ − V_S` with `S` the spread agreement set — `\deg u < k`
iff `γ` = the numeral, agreement `k+m = κ+(a^*−1)`, radius just above `δ^*`; **CA fails by one
degree count** (`x^k` agrees with no codeword on `> k = ρn` points). The attack half is three
paragraphs; its only prime input is numeral distinctness mod `p`.

**Open, and the only opens:** *(Supersession note, S041 2026-08-30: the closing "distance"
sentence below understates item 3 — a retracted extremality claim with unwritten replacements
is mathematics, not writing — and the operative statement of the safety gap is SAFETY.md §7 /
THE_PROTOCOL.md §9 / PRIZE_GRAPH.md, per the reading rule "a later statement always wins.")*
1. **The safety residue** — *does `p` divide the norm of a flat-ish ternary vector of weight
   `≥ 16` (effectively `≈ 29`) at rank 128?* A finite, low-density lattice question about **one
   named prime**. The general theorem is blocked for the two principled reasons above, so the
   honest final form is the **dichotomy**: *MCA holds at `δ^*` unless the named prime admits such
   a vector.* **Caveat, from the literature** `[open]`: "decidable by one BKZ run at density
   `0.79`" rests on [LO85]/[CJLOSS92], which are **average-case over random instances**, while our
   `a_i = ω^i` are maximally structured — *whether the lattice argument applies to that instance
   is a question, not a corollary.* If it fails, the dichotomy's decidability half needs a
   different argument. (It cuts both ways: it also weakens "lattice reduction beats Grover".)
2. **★ at the named prime** (the attack's distinctness input): elementary iff the radix
   congruence holds (`\mathrm{ord}_p(r) = 256`, small `r ≥ 5` — one instant check per menu
   prime; includes all Fermat-number-factor primes via `r = 8`), but **prime-special** — among
   production primes only Goldilocks carries the needed small integer (B131). Else the
   conductor-256 Fermat-quotient route (frame proved: Bass/Ennola + `h^+(256) = 1`; integer set
   unwritten) or the finite `N_2`-certificate (a computation). A general-split-prime *elementary*
   certificate is provably adjacent to hard territory (short-vector counts / small-subgroup Gauss
   periods). *The favourable half*: [KKH26] Lemma 1 must **bound** its cyclotomic resultant
   (`|Res| ≤ s^{s/2}`, hence `q > s^{s/2}`); §3 **factors** ours and shows it is a unit — a
   factored resultant needs no size bound, which is why our certificate survives at `s = 256`
   where theirs cannot exist under the prize's own `|𝔽| < 2^{256}` cap.
3. **The safety half's uniform bound** *(sharpened at R526, B129)*: since `h_j(S) = (−1)^je_j(T)`,
   every dual functional is a **linear form in the locator coefficients**, so for any pair
   `\mathrm{Bad}(L)` is the image of the locator variety under a codimension-`(a−1)` **linear
   section**, and general pairs cost only the fibre — **no new census**. General extremality is
   **retracted** (R527 — the coordinate section is not always maximal; two counterexample points,
   both far from the deployed regime), leaving either **(A)** extremality **in the deployed
   regime** (`a/n → 0` + Lucas alignment as explicit hypotheses), or **(B)** a **section-free**
   uniform bound: how many configurations can satisfy `a−1` independent conditions at all,
   regardless of which coordinates express them. **(B) is the right target** — it is what the
   fold/gate/slack machinery actually proves, and it is the route that must show *where the large
   alphabet enters*, since [GHSZ02] Conj. 9 makes Johnson the general-code ceiling (a theorem for
   binary linear codes since [GS03]) and the escape clause there is exactly alphabet size. Plus
   the Bellman-composition write-out. *The attack half is unaffected.*
4. **The menu**: `a^*(ρ)` per row (§9's second bullet), the `⅛` instantiation at `M = 2048`, and
   the intermediate-rung attack at rates below `½` so the answer sits at the bracket's top.
5. **Writing**: the paper (four moves; safety by the staircase, attack by §above); the `ρ = ½`
   field-size condition stated in the theorem, not reconstructed; **interleaving** — the Grand
   List-Decoding Challenge is stated for `C^{=m}`, so the list half must either prove the base
   bound and pay [GGR11] Thm 2.5's `\binom{b+r}{r}|Λ|^r` (independent of `m`, but only strictly
   inside the distance, since `ℓ(C^{⊙m},δ) ≥ 2^m` at the boundary — where our attack band sits) or
   prove the interleaved bound directly; small-`n` dust table; Lean (~8 elementary lemmas).

**The prize is not proved.** The distance, as of R538: **one arithmetic question about one prime**,
and writing. Every constant is pinned, every mechanism now **derived** rather than marked, verified
where computed; the statuses above are the source of truth. And the arch is literal, with its
coding theorem: **a smooth domain is its own code** — the *family* is the four class-states
(`4^{N/2} = 2^N`), the *code* is its ternary image (`3^{N/2} = 2^{cN}`), and the gap between them
is exactly the fibre (`2^{(1−c)N}`); *balanced* (Lemma A: one digit per rank drop), *prefix-free
across branches* (Lemma B: shells are the code's intervals, ties its boundaries), and *uniquely
decodable* (the antichain) — with `δ^*` the crossing of its gapped-codeword census (one Pascal row)
with the soundness budget. EMBED — FILTER — CROSS.
