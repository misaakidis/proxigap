# Why every face is blind: one involution, one decomposition group

*2026-09-17. Harness `experiments/ns1003es_cmblindness.py` (`PASS B1 … B6`). A structural
diagnosis, not a theorem: it does not prove `(K1)`, `(RSC)` or `(DEPTH2)`. What it does is replace
"here is a list of routes that failed" with one mechanism that predicts the list.*

---

## 1. The condition

Two involutions act on the object:

| | involution | fixed locus | status |
|---|---|---|---|
| **(A)** | `σ : ζ ↦ −ζ`, i.e. `c ↦ c+h` — the **antipodal** map | antipodally closed multisets = **exactly the zero set** (Lam–Leung) | **banned by hypothesis** (fold-injectivity) |
| **(B)** | `κ : ζ ↦ ζ^{−1}` — **complex conjugation** | self-conjugate / reflective configurations | **nothing in the hypothesis controls it** |

> ### The difficulty in one sentence. The hypothesis bans the fixed locus of one involution; every instrument dies on the fixed locus of the *other*.

This is also why the problem is lopsided in the way `THE_ONE_OPEN_PROBLEM` describes: Lam–Leung
hands you (A) completely and for free, so `v = ∞` is solved, while every finite threshold is
governed by (B) and none is solved.

## 2. The cause `[P]`

`K = ℚ(ζ_{2h})` is a **CM field**, and `κ` lies in the decomposition group of **every** place:

- at each archimedean place `κ` **is** the local complex conjugation, so `|τ(x)| = |τ(x̄)|`;
- at the ramified prime, `\overline{π} = −ζ^{−1}π` is an associate of `π`, so `v(x) = v(x̄)`.

> **Therefore every instrument that factors through the absolute values `|·|_w` is constant on
> conjugation-symmetric data.** Valuations, Newton polygons, energies, Mahler measure, house
> bounds, Lee–Yang — all blind, and blind *before* they are tried.

**This is one theorem applied face by face, not a sequence of independent failures**, and it
retro-predicts the graveyard: the Stickelberger family, Lee–Yang / stable and Lorentzian
polynomials, Mahler–Lehmer, Cassels and Calegari–Morrison–Snyder, the Galerkin energy gate, the
norm/Liouville argument, and Coleman–Iwasawa — which came back from `ROUTE_C` as *"the parity
dichotomy in Iwasawa coordinates"*, i.e. as the blind face it already was.

It also explains two of the campaign's own compass statements from the other side. PRIZE_GRAPH §5½:
*"identities pin but never refute … one inequality must be injected from outside the identity
calculus"* — place-based instruments are exactly the identity calculus. And R300's **selection
problem**: conservation laws are place-based averages, and no place-based instrument can
distinguish `x` from `ζ^a x̄`.

## 3. Where it appears

By (DUAL) `e_j` and `e_{t−j}` are conjugate up to a root of unity, so by (PAL) the valuation
profile is a **palindrome** — and the issues sit at its fixed point. Four descriptions, one locus:

- the layer `j = t/2` (`t` even), or the **central pair** `(J, J−1)`, `J = (t+1)/2` (`t` odd);
- exactly where `C(t,J) = C(t,J−1)` — which is exactly where the energy gate's coercive term
  vanishes (`GALERKIN_ENERGY_GATE` §5);
- exactly where complementation `S ↦ T∖S` has its unique fixed point, so the minimiser count is
  even and **(U1) cannot fire** — proved for *every* bipartition (`ROUTE_A_BIPARTITION`);
- in the mod-2 face: `C(t,j)` even (Kummer/popcount) and the corner `N_i` all even.

## 4. The faces, and the two that can see `[T]`

| face | instrument | sees it? | why |
|---|---|---|---|
| archimedean | `\|·\|_w`, energy, Galerkin, Mahler | **blind** | `κ` *is* the local conjugation |
| ramified `π` | `v`, Newton polygon, digit ladder | **blind** | `\overline{π} ~ π`, `κ` in the decomposition group |
| norm | `N(x)` | **blind** | `N(x̄) = N(x)` identically |
| power sums / Turán | rank-`g` recurrence | blind in effect | vacuous at `g ≈ √k` |
| **odd split primes** | `v_𝔮`, `𝔮 ≠ \overline{𝔮}` | **SIGHTED** | at `p ≡ 1 (2h)` the decomposition group is trivial, so `κ` **moves** `𝔮` |
| **combinatorial / ideal** | `N_0` vs `N_h`; `(x)` vs `(x̄)` | **SIGHTED** | not a function of any place |

Measured over the **full census** at `(h,t) = (8; 3,5,7)` and `(16; 3,5)` — 147 520 central pairs:

- **B1** `v(e_J) = v(e_{J−1})` in **147 520 / 147 520**. The ramified face is blind, always.
- **B2** `|N(e_J)| = |N(e_{J−1})|` in **147 520 / 147 520**. The norm face is blind, always.
- **B3** and yet at `h = 16, t = 5` the ideals **differ** in `137 088 / 139 776 = 98.08 %` of pairs.
  The odd split face genuinely separates. It is **field-dependent**, which is precisely why the
  campaign's field content concentrates in O3/TIV — "the arithmetic of the given instance" (267-A).

## 4½. `[X]` Scope correction, same day — what the blindness does NOT say

As first written, §5 said *"a domain-only proof of `(K1)` cannot be place-based"*. **That is an
overstatement and is corrected here in place.** What B1–B2 establish is that **`x` and `y` cannot be
separated by comparing their own valuations, absolute values, or norms.** Two sharpenings, one
strengthening the result and one weakening its consequence:

- **Stronger than stated.** The blindness is not confined to the leading order. The π-adic digits
  live in `ℤ[ζ]/π = 𝔽_2`, the *prime* field, on which Galois acts trivially — so the **entire digit
  expansion** of `x` and `x̄` agrees, not merely `v`. Measured: 0/6002 records differ in any digit
  in positions 1–4. Conjugation multiplies `π` by the unit `−ζ^{−1} ≡ 1 (mod π)`, and the residue
  field cannot see that at any order. **This also closes the obvious repair** — "go to the second
  digit" — since there is nothing there.
- **Weaker consequence than claimed.** The real question is not `v(x)` versus `v(y)`; it is whether
  `x − ζ^a y = 0` for one of the `2h` values of `a`. **Nothing forces `v(x − ζ^a y)` to be
  symmetric** — that difference is an ordinary ring element with no involution acting on it. So the
  blind faces are blind **to the naive comparison, not to the problem.**

§5 stands with "cannot be place-based" replaced by **"cannot be proved by comparing the two
records' own place data"**, which is what the measurements support.

## 5. Why this makes `(RSC)` the correct target, not a convenient one

A proof of `(K1)` cannot come from comparing the two central records' own place data: every such
comparison is blind, and the one sighted place is field-dependent. **So the only prime-free sighted
instrument is ideal-theoretic or combinatorial.** `(x) = (x̄)` is exactly an ideal condition —
invisible to every blind face, with the same norm on both sides — and it resolves into a finite
combinatorial classification. `(RSC)` is not a convenient choice of target; it is what is left
standing once you know which faces are blind.

**B4, measured.** The biconditional holds **exactly**, with zero in both off-diagonal cells:

| `h` | `t` | census | unit-ratio | all reflective? | reflective but not unit-ratio |
|---|---|---|---|---|---|
| 8 | 3 | 448 | 96 | yes | 0 |
| 8 | 5 | 1 792 | 192 | yes | 0 |
| 8 | 7 | 1 024 | 128 | yes | 0 |
| 16 | 3 | 4 480 | 448 | yes | 0 |
| 16 | 5 | 139 776 | 2 688 | yes | 0 |

plus 4 000-sample sweeps at `(16,7)` and `(32,5)`, no mismatch.

> ### Fence on B4, which matters more than the table. This is `h ≤ 16` for the census. This campaign's ledger holds **three** laws that were *exhaustively true* at `h ≤ 16` and false later — `M.bounded_flip_weight_suffices` (false from `h = 32`), `M.teichmuller_avoidance` (false at `h = 32`), `M.three_adic_unit_law` (false at `h = 64`). **B4 is a measurement, not evidence of a theorem**, and the right next move is to try to break it at `|T'| = 7, 9` at `n = 64`, not to try to prove it.

## 6. A lever for doing that `[P]` + `[T]`

**B5.** `v(e_j(mT)) = v(e_j(T))` for every odd `m`. *Proof:* `τ_m` is a field automorphism; 2 is
**totally** ramified so there is exactly one prime above it; an automorphism must fix it. And `mT`
is fold-injective iff `T` is, since `m(c+h) = mc+h` for odd `m`. ∎ Verified, 35 840 checks at
`h = 8`, 0 mismatches.

**B6.** So the depth landscape is a function on orbits of the **affine** group `c ↦ mc+s` (order
`2h·h`), not merely of translations. Measured at `h = 8`:

| `\|T\|` | sets | translation orbits | affine orbits | further |
|---|---|---|---|---|
| 3 | 448 | 28 | 6 | 4.7× |
| 4 | 1 120 | 70 | 12 | 5.8× |
| 5 | 1 792 | 112 | 17 | 6.6× |
| 6 | 1 792 | 112 | 17 | 6.6× |

Both sides of B4's biconditional are affine-invariant (translation scales `e_j` by `ζ^{js}`;
dilation applies `τ_m`; reflectivity is preserved), so the `(RSC)` census may be run one
representative per **affine** orbit. `THE_ONE_OPEN_PROBLEM` §3b's `h = 16` exhaustive scan used
*"all 14 348 906 fold-injective `T` containing 0 (translation is WLOG)"* — adding dilation is a
further factor of up to `h`. That is what makes the `|T'| = 7, 9` stress test of §5 cheap:
`n = 64, |T'| = 7` is `≈ 4.3×10^8` sets but `≈ 2×10^5` affine orbits, and `|T'| = 9` is
`≈ 1.4×10^10` but `≈ 7×10^6`. **Not checked whether the banked scans already quotient by dilation
— "dilation" appears 167 times in the corpus. Check before assuming it is free.**

## Fence

§2 is standard algebraic number theory (CM field, decomposition groups) and is the only thing here
claimed as a proof of the mechanism; §6's B5 is proved in three lines. §§4–5 are `[T]` at the
conductors stated and nowhere else, with §5's fence standing. The claim that the listed graveyard
entries are blind *for this reason* is a reading of them, not a re-derivation of each. A second
structural axis is **not** folded in and is not claimed to reduce to this one: the `(TOE)`
refutation turns on **parity imbalance** (`μ`, the smaller parity class), with the observation that
every family the campaign ever closed was parity-*balanced*.

**Nothing here proves `(K1)`, `(RSC)` or `(DEPTH2)`. The prize is not proved.**
