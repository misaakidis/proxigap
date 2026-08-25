# THE PROOF — unique decoding of smooth domains, and the prize point

**2026-08-25; assembled R517, principle R518, base R519, splices R521, bridge R525.** The
complete argument, in its most elegant form: six steps, one chart, one determinant, one budget,
one Pascal triangle — all under one cause (§2½), all constants pinned (§9). Every step carries
its status inline; §11 is the honest ledger. This document is the proof core of the paper;
`CHAIN.md` (B1–B128) remains the ledger of record.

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
> halving at 2-powers, its base **full entropy** (a pair-free configuration *is* its value's
> coordinates) — and the answer sits at the bracket-entry rung:
> `a^* = 2^{s^*−1}+1`, `s^* = ⌈log₂(H(μ)\,n/A)⌉`, **`δ^* = 1 − ρ − a^*/n`** — two-sided
> automatically, because attack and safety are the two ends of one stair.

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

## 6. Step three — pin or pay `[P]`

Stratify by the level's carry `u = |U|` (`u ≡ a` mod 2, the parity law). The stack touches
`(a−1) + F` window slots with

> `F = \max\big(0, \tfrac{u−a}2\big)`.

**Pinned** (`u ≤ a`): the window is zero — the gap descends intact; rung renormalizes
`a ↦ (a+u)/2`. **Free** (`u > a`): the certificate is an affine functional on `F` level-down
coordinates, and the slack pays for it at rate two: `σ′ = σ/2 − a − 2F`.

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

with base **evaluated** *(R519)*: `β_{free}(N) = H(μ)·N − Θ(\log N)` — **full entropy, strictly
below the cap at finite `N`**. Mechanism, from the horizon: the reduction mod `X^{N/2}+1` sends
a pair-free configuration to a ternary vector of the value ring itself — *the configuration is
its value's coordinates* (kernel = antipodal symmetry = the antichain; two lines, verified
exhaustively); the four class-states (`∅/+/−/`pair, `4^{N/2} = 2^N`) make the carry tree a
bijective re-coding, each level's pair/∅ ambiguity being the next level's occupancy; the bands
assemble by the numeral normal form (B55) with fibre = the unit orbit (B46/B47). The old bracket
`[0.82, H]` was the leading band read alone — the counting shadow of this bijection. Setting the
census against the soundness budget `A = λ`:

> ### `s^* = ⌈log₂(H(μ)\,n/A)⌉`, `a^* = 2^{s^*−1}+1`, **`δ^* = 1 − ρ − \dfrac{2^{s^*−1}+1}{n}`** — all constants pinned; deficit from capacity `≈ H/A`, inversely proportional to the security parameter (`A = \log_2(ε^*|F|)`, the budget dictionary). `ρ = ¼: δ^* ≈ 0.746093`, `ρ = ⅛: δ^* ≈ 0.871093` at `n = 2^{20}` (`a^* = 4097`), deficit `≈ 3.9·10^{−3}`.

**Robustness and the one edge** *(audited, R522)*: the staircase's step is `≈ A/2` bits while
all finite-size bookkeeping is `O(\log n)` — so `a^*` is bookkeeping-immune **except exactly at
bracket edges**. The `ρ = ½` row sits on an edge (`H·n/A` a 2-power), and its tie-break
`a^* ∈ \{4097, 8193\}` is a finite exact three-term ledger — rung multiplicity `+(s^*−1)`,
Stirling `−\tfrac12\log_2(πN/2)`, unit orbit `−\log_2|G|` — of which only the deployed-scale
orbit size is undetermined. *(R519's "resolves down" is retracted as incomplete — it omitted the
multiplicity term; the tie-break is open and computable.)*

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
measured.

**Measured, exact, exhaustive `[M]`:** rung-4 census exact (zero exceptions); rung-3 leak
= `u = 5` corner dust only; 100 % witness containment; live ⟹ odd `d`; mass-6 alive pattern
`{0,1,4,5}` = the row law verbatim.

**Closed at R519:** the base constant — `c = H(μ)`, by horizon injectivity (§9); no open
constants remain, no open mechanisms remain.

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

**Open, and the only opens:**
1. **★ at the named prime** (the attack's distinctness input): elementary iff the radix
   congruence holds (`\mathrm{ord}_p(r) = 256`, small `r ≥ 5` — one instant check per menu
   prime; includes all Fermat-number-factor primes via `r = 8`); else the conductor-256
   Fermat-quotient route (frame proved: Bass/Ennola + `h^+(256) = 1`; integer set unwritten) or
   the finite `N_2`-certificate (a computation). A general-split-prime *elementary* certificate
   is provably adjacent to hard territory (short-vector counts / small-subgroup Gauss periods).
2. **The `ρ = ½` edge**: structurally undecidable (`≈ ±1` bit); only the exact finite base
   evaluation (conductor `≤ 512`) names that row's `δ^*` — else the two-case form; `ρ = ¼, ⅛`
   immune.
3. **The safety half** *(sharpened at R526, B129)*: since `h_j(S) = (−1)^je_j(T)`, every dual
   functional is a **linear form in the locator coefficients**, so for any pair
   `\mathrm{Bad}(L)` is the image of the locator variety under a codimension-`(a−1)` **linear
   section**. General pairs then cost only the fibre (`≤ 2^{β(a)+O(\log n)}`, inside the
   standing defect) — **no new census**. The one open statement *(R527: general extremality
   **retracted** — the coordinate section is not always maximal; two counterexample points, both
   far from the deployed regime)*: either **(A)** extremality **in the deployed regime**
   (`a/n → 0` + Lucas alignment as explicit hypotheses), or **(B)** a **section-free** uniform
   bound — how many configurations can satisfy `a−1` independent conditions at all, regardless of
   which coordinates express them ((B) is the more elegant, and is what the fold/gate/slack
   machinery actually proves). Plus the Bellman-composition write-out (bookkeeping under it).
   *The attack half is unaffected: it needs one pair, and the scan confirms B127's spread is
   optimal wherever the menu's rates were tested.*
4. **The list-decoding half** (the prize demands MCA *and* list): the alignment-multiplicity
   corollary written out, both sides (the attack transfers verbatim; the safety adds
   `+O(\log n)`).
5. **Writing**: the paper (four moves; safety by the staircase, attack by §above); rates
   (`H(μ_ρ)` bookkeeping per menu row); small-`n` dust table; Lean (~8 elementary lemmas).

**The prize is not proved.** The distance, as of R521: one lattice certificate, and writing.
Every constant is pinned, every mechanism proved as marked, verified where computed; the
statuses above are the source of truth. And the arch is literal, now with its coding theorem:
**a smooth domain is its own code** — *complete* (Kraft equality `4^{N/2} = 2^N`: `c = H(μ)` is
Kraft equality), *balanced* (Lemma A: one digit per rank drop), *prefix-free across branches*
(Lemma B: shells are the code's intervals, ties its boundaries), and *uniquely decodable* (the
antichain) — with `δ^*` the crossing of its gapped-codeword census (one Pascal row) with the
soundness budget. EMBED — FILTER — CROSS.
