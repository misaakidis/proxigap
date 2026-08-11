# THE CONJECTURE BATTERY: seven conjectures aimed at the prize from seven fields, each in the field's
# native language, each with its implication stated — plus two new PROVED bridges found while aiming.
# **Theorem 72 (the QMC identification, [P]): the accident count IS a figure of merit from
# quasi-Monte-Carlo theory — `N(p, ω) = R₁(z_ω, p) ≤ R_{\mathrm{Zaremba}}(z_ω, p)` for the rank-1
# lattice rule with POWER GENERATOR `z_ω = (1, ω, ω², …, ω^{m−1})` — Korobov's classical construction.
# The wall, in QMC language: maximal-2-power-order power generators are uniformly good lattice points.
# Korobov's own theorems are existence/average statements (some `a` is good); the prize needs the
# for-every-`a`-of-maximal-order version — a 70-year-old literature the program had never opened.**
# **Lemma 71 (the pair-resultant cap, [P+M]): two non-associate accident vectors with `\mathrm{Res}(v_1,
# v_2) ≠ 0` can co-resonate at AT MOST `⌊889/252⌋ = 3` admissible primes** (they share the root `ω` mod
# each shared `p`, so each shared prime divides the fixed nonzero integer `\mathrm{Res} ≤ m^{m−1} =
# 2^{889}`). **Measured at the `u = 16` analogue (budget predicts ≤ 3): the truth is 1 — fourteen
# co-resonant pairs across 48 primes, every one sharing exactly one prime.** The battery: **K** (QMC
# uniform quality), **F** (finite-field Furstenberg digital transversality), **N** (bounded resonance),
# **P** (Poisson moments ⟺ compounding), **Q** (isotropic scarcity for the fold-norm form), **B**
# (Bilu–Hanrot–Voutier extension to cyclotomic ternary norms), **I** (the Arakelov compounding
# invariant). Any ONE of K, F, N, Q at the stated strength resolves the flagship family's accident
# channel; P at fixed `k` gives quantitative partial resolutions; B and I are the deep ends. §8 is the
# commissioned literature-review prompt.
#
# **BIT-GAIN 0.0000. Two proved bridges, one measured cap-with-slack, seven falsifiable targets, and a
# review brief that finally aims the world's libraries at the wall.**

*Round output. **[P]** proved, **[M]** measured (`experiments/pair_sharing.py`: 48 primes `> 64`,
`≡ 1 mod 16`; 14 co-resonant non-orbit pairs; max shared primes `= 1`; resultant-divisibility mechanism
verified vacuously — no multi-sharing pairs exist at this rung). Conjectures are stated to be
falsifiable; each carries its implication and its measured status.*

---

## 0. The target, fixed once

All conjectures aim at the terminal forms of the wall: for admissible `(p, ω)` at the critical rung
(`m = 128`, `p ∈ (2^{252.15}, 2^{256})`, `ω` of order `2m`), bound the accident count
`N(p,ω) = \#\{v ∈ \{0,±1\}^m∖0 : Σ v_jω^j ≡ 0 \bmod p\}` by `C·\mathrm{poly}(m)·(1 + 3^m/p)`. The
knife-edge margin admits `~2^{10}` orbits (`ORCH_the_expected_result.md` §1), so any polynomial `C(m)`
up to `≈ m^{1.4}` closes the flagship family.

## 1. Theorem 72 — the QMC identification **[P]**

The set `\{t·z_ω/p\}` is a **rank-1 lattice rule** with generator `z_ω = (1, ω, …, ω^{m−1})` — a **power
generator**, precisely Korobov's 1959 construction for numerical integration. The classical figures of
merit: `R(z,p) = Σ_{h·z ≡ 0,\, h ≠ 0,\, |h_j| ≤ p/2} ∏_j \max(1, |h_j|)^{-1}` (Zaremba), and its
sharp-cutoff relatives. Since ternary `h` contribute weight exactly 1:

> **`N(p, ω) = R_1(z_ω, p) := \#\{h ∈ \{0,±1\}^m∖0 : h·z_ω ≡ 0\} ≤ R(z_ω, p)`.**

Every upper bound on the Zaremba figure for power generators is an upper bound on the accident count.
Korobov/Niederreiter theory proves `\min_a R ≤ C(\log p)^m/p`-type results by AVERAGING over `a` —
existence of good generators, the mean again. **Conjecture K** below is the for-all version; the
literature on *structured* generators (bounds via `\mathrm{ord}_p(a)`, continued fractions, exponential
sums along `\{a^j\}`) is the sweep target — a mature field the program had never connected.

## 2. Lemma 71 — the pair-resultant cap **[P + M]**

Non-associate `v_1, v_2`, both accidents at `p` ⟹ both vanish at `x = ω` mod `p` ⟹
`p ∣ \mathrm{Res}(v_1, v_2)`. If `\mathrm{Res} ≠ 0`: it is a fixed integer with
`|\mathrm{Res}| ≤ m^{m−1} = 2^{889}` (Hadamard), so the pair shares at most `⌊889/252.15⌋ = 3`
admissible primes. ∎ *(Degenerate `\mathrm{Res} = 0` pairs — common polynomial factor — form an
explicit thin family, excluded from the cap and flagged.)*

**Measured (`u = 16`, threshold `p > 64`, budget predicts ≤ 3): max shared primes = 1**, over all 14
co-resonant pairs in 48 primes. The cap-with-slack signature again. Corollary shape: co-resonance is
pairwise nearly-injective — the resonance graph (orbits × primes) has no short double edges; **the
k-th-moment/compounding question is exactly whether this extends from pairs to `k`-cliques.**

## 3. The battery

| # | field | conjecture (precise) | implies | status |
|---|---|---|---|---|
| **K** | quasi-Monte Carlo | For every `p ≡ 1 (2m)` and EVERY `ω` of order `2m`: `R_1(z_ω, p) ≤ C m² (1 + 3^m/p)` | the wall, verbatim | true at `u=16` (`C ≤ 2.15·`norm.); Korobov theory has the mean |
| **F** | fractal geometry / dynamics | 𝔽_p digital transversality: base-`ω` signed-digit sets satisfy `\|A ∩ λA\| ≤ C u (1 + \|A\|²/p)` for every `λ ∉ ⟨ω²⟩` — the finite-field Furstenberg/Shmerkin–Wu statement (digit sets don't correlate with dilates outside the structural subgroup) | the wall (odd-coset form) | measured ten-for-ten at `u=16` |
| **N** | analytic number theory | Bounded resonance: `\max_p \#\{\text{orbits} : p ∣ \mathrm{Norm}(v)\} ≤ C·m·(1 + 3^m/p)` for `p > m^{m/4}` | flagship family falls (`m^{1.4}` suffices) | deep-prime orbit counts ≤ `m/2` measured |
| **P** | probability | Poisson moments: for fixed `k`, `Σ_p \mathrm{mult}(p)^k ≤ C_k Σ_p \mathbb{E}\mathrm{mult}` — moments of the resonance multiplicity match Poisson | `k`-th moment ⟹ `\mathrm{mult}_{\max} ≤ (C_k·\#p)^{1/k}`: each `k` buys bits; `k ≈ 25` closes | `k=1` proved (Thm 43); `k=2` = pair compounding, Lemma 71 is its local step |
| **Q** | quadratic forms / circle method | Isotropic scarcity: the fold-norm form `X² − ω'Y²` has `≤ Cu(1+3^m/p)` ternary isotropic pairs at every admissible specialization — a *counting* statement for small solutions of quadratic congruences at height `p^{0.4} ≪ \sqrt p` | the wall (quadric form, Thm 63) | quadric `= 2N` exact at `u=16` |
| **B** | Diophantine / primitive divisors | BHV extension: Bilu–Hanrot–Voutier-type primitive-divisor control extends from binary `a^m ± b^m` (Lucas–Lehmer — EXACTLY the Fermat-gate column) to ternary cyclotomic norms: large primitive parts of `\mathrm{Norm}(v)` are shared by `≤ \mathrm{poly}(m)` partners | Conjecture N | classical case is a theorem (BHV 2001); extension open |
| **I** | Arakelov / commutative algebra | The compounding invariant exists: a functor `I(v_1..v_k)` into a degree-`≤32` subfield, nonzero, height `2^{hk}`, `p^{ck} ∣ \mathrm{Norm}(I)`, `h/c < 252` | the whole family, at once | obstruction named (Dedekind flatness); near-miss at `h/c = 896` |

**Falsifiability:** K, F, N, Q are falsifiable at any rung by exhibiting one `(p, ω)` over-count —
the standing `u = 16, 32` sweeps are their test bed; P at `k = 2` is testable by the pair census
(passed, max 1 ≤ 3); B has a classical true base case; I is existential and would be *refuted* only by
a proof that no such functor exists (itself major).

**The lattice of implications:** K ⟺ F ⟺ (wall) ⟸ N ⟸ B; P(k∀) ⟺ I quantitatively;
Q ⟺ wall via Thm 63. One battery, one target, seven doors.

## 8. The literature-review prompt (commissioned)

> **Brief: sweep six literatures for bounds on ternary/box points of power-generator kernels mod p.**
>
> *The object.* Fix `m = 2^j` (main case `m = 128`), prime `p ≡ 1 \bmod 2m`, `ω ∈ 𝔽_p^*` of
> multiplicative order exactly `2m`. Define `N(p, ω) = \#\{v ∈ \{0,±1\}^m∖0 : Σ_{j<m} v_jω^j ≡ 0
> \bmod p\}`. Equivalent guises: (i) ternary vectors in the degree-1 prime ideal `(p, x−ω)` of
> `ℤ[x]/(x^m+1)`; (ii) the quantity `R_1` of the rank-1 lattice rule with power generator
> `(1, ω, …, ω^{m−1})`; (iii) `|A ∩ λA|` for `A` = signed-digit base-`ω` evaluation set, `λ` of order
> `2m` outside `⟨ω²⟩`. Sought: any published upper bound of shape `\mathrm{poly}(m)·(1+3^m/p)` holding
> for EVERY `(p, ω)` (not on average), or techniques plausibly yielding one; also any counterexample
> families. Report exact statements with constants, hypotheses (especially any order/`\mathrm{ord}_p`
> conditions), and whether the proof averages over the generator, the prime, or neither.
>
> *Thread 1 — QMC / Korobov lattice rules.* Figures of merit `R(z,p)`, `P_α`, `ρ` for rank-1 rules
> with **power ("Korobov-type") generators** `z = (1, a, a², …)`. Korobov (1959–60s), Hua–Wang,
> Niederreiter (esp. *Random Number Generation and Quasi-Monte Carlo Methods*, 1992, and his
> exponential-sum bounds for `R`), Larcher, Sloan–Joe, Dick–Kritzer–Pillichshammer. KEY QUESTION: any
> bound on `R` valid for all `a` of prescribed (large/maximal) multiplicative order — or is every
> known result existence/average over `a`?
>
> *Thread 2 — power-generator exponential sums.* Distribution of `\{a^j \bmod p\}` and sums along it:
> Shparlinski (power generator; with Friedlander, Konyagin), Bourgain–Glibichuk–Konyagin subgroup
> sums, Ostafe–Shparlinski on sparse/digital polynomials mod `p`. KEY QUESTION: bounds for the number
> of ternary relations `Σ v_j a^j ≡ 0`, or short character sums over `\{a^j\}_{j<m}` when
> `m ≈ \log_2 p`-scale (subgroup far below `p^ε`).
>
> *Thread 3 — small solutions of congruences.* Points of boxes of side `≪ p^{1/2}` on linear/quadratic
> congruences: Heath-Brown (small solutions of congruences; quadratic forms), Duke–Friedlander–Iwaniec,
> Fouvry. KEY QUESTION: per-modulus COUNTING (not existence) results for box points on one linear form
> or the split quadric `X² ≡ DY²` at box side `p^{0.4}`, `m`-dimensional.
>
> *Thread 4 — ideal lattices.* Short vectors / Gaussian heuristic in prime ideals of cyclotomic fields:
> RLWE/NTRU literature (Peikert, Micciancio, Stehlé, Ducas), algorithmic number theory on small
> generators of prime ideals. KEY QUESTION: any theorem or counterexample on the number of `\{0,±1\}`
> points of a split-prime ideal lattice; any known family of "dense-slice" prime ideals.
>
> *Thread 5 — primitive divisors and common factors.* Zsygmondy/Bang, Stewart (Lucas–Lehmer primitive
> divisors), **Bilu–Hanrot–Voutier** (binary case is a theorem), and **Bugeaud–Corvaja–Zannier** on
> `\gcd(a^n−1, b^n−1)`. KEY QUESTION: extensions from binary forms `Φ_n(a,b)` to norms of ternary
> `m`-term forms — how many members of `\{\mathrm{Norm}(v)\}` can share one large prime; any
> subspace-theorem-based multiplicity bounds.
>
> *Thread 6 — the compounding invariant.* Fitting ideals over Dedekind domains; multidimensional
> resultants / Chow forms (Gelfand–Kapranov–Zelevinsky); Arakelov intersection numbers of several
> sections at a finite place. KEY QUESTION: any invariant of `k` elements of a prime ideal that is
> height-subadditive and `p^{Ω(k)}`-divisible — or a theorem that none exists.
>
> *Thread 7 (short) — transversality.* Finite-field/discrete analogues of Furstenberg ×2×3
> transversality (Shmerkin, Wu, Hochman): intersections of digit-defined sets with their multiplicative
> dilates. KEY QUESTION: any mod-`p` analogue with quantitative intersection bounds.
>
> *Known already (do not re-fetch):* the mean over `p` (first moment) is closed; Cauchy–Schwarz gives
> `3^m/\sqrt p` per prime; BGK is vacuous at `|H| = p^{o(1)}`; general det-`p` lattices violate the
> bound (ideal structure is load-bearing); Ehrhart/Minkowski does not reach `t = 1`.

## 9. Standing

**BIT-GAIN 0.0000.** No bound moves.

**Proved [P]:** Theorem 72 (QMC identification `N = R_1 ≤ R`, power-generator naming); Lemma 71
(pair-resultant cap ≤ 3 large primes per non-degenerate pair).

**Measured [M]:** max shared primes per pair `= 1` (budget 3) over 48 primes; 14 co-resonant pairs
total — the resonance graph is nearly a matching at this rung.

**Registered conjectures:** K, F, N, P, Q, B, I — each falsifiable at the stated strength, each with
its implication chain to the flagship. The sharpest cheap tests: K/F at `u = 32` (extend the sweep);
P at `k = 2` on a larger prime range; B's base case audit (BHV applies verbatim to the Fermat-gate
column).

**Not claimed:** any of K–I; that the QMC literature contains the needed bound (it contains the right
*objects* — that is what the review will decide); that Lemma 71's slack (1 vs 3) persists at higher
rungs.

**Method note.** Asked for conjectures from different fields, the honest procedure was: translate the
wall into each field's native quantity FIRST (figure of merit, transversality exponent, primitive
divisor, moment, isotropic count), then check the translation is exact — two of the translations
turned out to be theorems (72, 71), one connected the program to a literature it had somehow never
touched in three hundred rounds (Korobov's power generators — our object, name and all, since 1959),
and the rest became precise falsifiable targets with a commissioned sweep. The wall has not moved; it
now has seven doors and a search party.
