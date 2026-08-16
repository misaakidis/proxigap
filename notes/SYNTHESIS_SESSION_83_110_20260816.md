# SESSION SYNTHESIS — rounds 83–110
**2026-08-16.** Twenty-eight rounds, six brainstorms, three checks, one literature search. This
supersedes nothing; it sits alongside `SYNTHESIS_SESSION_58_82_20260816.md` as the next chapter.

---

## 0. The honest headline, first

**The safety side did not move.** The open window `[0.2929, 0.4921875]` at `ρ = 1/2` is exactly
where it was when the session began. Every theorem below is attack-side or barrier-mapping.

What the session did produce: **the attack side is now nearly closed**, reduced to a single
arithmetic statement with an unconditional density theorem behind it; **seven proof routes are
closed with reasons**; and **the reason the safety side resists this method is now understood**
(R107 §3).

---

## 1. The attack side, as it now stands

> **`δ* ≤ 0.4921875 = 63/128`** at `ρ = 1/2`, `n = 2^{20}`, `|𝔽| ≈ 2^{255}` — and **no
> coset-structured attack beats it**, conditional on one statement.

Three structural results pin it:

- **R83.4 — the resolution ceiling.** A resolution-`s` attack has `≤ Σ_{i>ρs}C(s,i)` bad `γ`. At
  `ρ=1/2` that is `2^{126.89}` against a required `2^{127}` — **resolution 128 is blocked by
  0.11 bits.** KKH's "misses by 1.00 bit" was 0.11 bits under a hard ceiling.
- **R87.1 — the max-class law.** `M(n,s,q) = C(n/d₀, s/d₀)` with `d₀` the least power of two
  *exceeding* `q`. **31/31 exact**, and it derives all four rows of R83 §4 from one recursion,
  making the crystal ladder and the rounding gap two branches of a single law.
- **R94 — the staircase.** `δ*` steps with `|𝔽|` (transitions at `2^{252.15}, 2^{188.62},
  2^{157.08}`), and **the prize's own range straddles the first step**: `0.4921875` holds only in
  the top `3.85` of 256 bits. At the deployed KoalaBear⁶ field the bound is **`0.46875`**.

**And the whole remaining conditionality is one number**: `C(128,65) = 2^{124.15}` against
`2^{127}` — a **2.85-bit deficit**, recurring at six resolution-equivalent rungs, because
`C(128,65)` is resolution-invariant.

## 2. The single remaining statement, and what is known about it

> **The ternary criterion.** Does `L_p = {d ∈ ℤ^{128} : Σd_iα^i ≡ 0 \bmod p}` contain a nonzero
> vector in `{−1,0,1}^{128}` concentrating `2^{126.8}` of fibre weight?

**Four independent routes terminate here** — unweighted moments (P-M1), weighted moments (R88), the
transposition (R86), duality/characters (R89–R91) — and **R90 says why: they are all
`ζ^{n/2} = −1`.** The conjugate pairing supplies a *phase-free* term that cannot cancel, and that
term **is** the crystal.

**What is proved about it:**

| result | statement |
|---|---|
| **R98.1** | `\|N(β_d)\| ≤ b^{n/4}`, so `p > b^{n/4}` forbids weight `b` — **no ternary vector of weight ≤ 15**, with no computation |
| **R98.2** | `m ≤ 1`: every nonzero ternary vector lies in **at most one** of the 128 primes above `p` |
| **R98.3** | R87's law is **unconditional for `q ≥ 6`** |
| **R105** | **at most `2^{−36.7}` of admissible primes near `2^{255}` are exceptional** — unconditional, and exactly the KAM-shaped statement R91 asked for |
| **R96** | no nonzero ternary vector is Galois-stable (0/1,232 measured) |
| **R110** | `\|N\| = b^{φ(n)/2}` ⟺ all conjugate moduli equal ⟺ `β_d\overline{β_d} ∈ ℤ` — the extremals lie on **rational circles** |

**What is measured:** weight `≤ 6` empty at the prize's own `n` and `p` (R92); `max_λ T_2 = 1` at
five field sizes spanning `2^{223}`; the crystal is the max class in **136/136 + 55** cases with
zero counterexamples; and `Exc` is **closed at `n=16`** — exactly 11 exceptional primes, largest
881, matching R85's independent scan of 9,761 primes (R105).

**The heuristic frequency** is `2^{−45.1}`, only **8.4 bits** below R105's proved bound (R106).

## 3. Exact identities established

| id | statement | round |
|---|---|---|
| **one γ per set** | `γ` bad via `S` ⟺ `σ₁(S) ∥ σ₂(S)`, and then `γ` is unique | 83.1 |
| **the fold filtration** | MCA on `μ_{2^j}`-closed sets = MCA of the `2^j`-shorter code, **zero radius loss** | 83.2 |
| **the transposition** | `\|Agree(f₁+γf₂,c)\| = #\{x∈Z: f₁=c\} + \|Φ_c^{-1}(γ)\|` — RS-vs-a-line becomes GRS-vs-**constants** | 86.1 |
| **the line duality** | `Σ_γ A_w = q^{1−(n−k)}Σ_{u∈D}K_w(wt\,u)χ(⟨u,f₁⟩)`, `u=0` giving exactly the GV term | 89.1 |
| **the character formula** | `N(λ) = q^{−q}Σ_u χ(−⟨u,λ⟩)e_s(z(u))` | 90.1 |
| **power sums = Gauss periods** | `log G_w(T) = Σ_m(−1)^{m+1}(T^m/m)K(mw)` | 103 |
| **`W_b = T_b`** | the character route **evaluates to** the ternary count | 91.1 |
| **the operator identity** | `[T^s]∏_v(I+TS_v) = Σ_λ N(λ)S_λ` — `N` is a connection function, `e_s(z(w))` its spectrum | 109 |
| **the exact split** | `N(0) = C(n,s)/p + ((p−1)/p)·mean_w e_s(z(w))` | 109 |
| **the Gaussian step** | `β·σ(β) = A(X)² − X·B(X)²`; at `n=4` this is `A²+B²` — **the fold's norm step is Fermat** | 110 |
| **Ramanujan sum** | `Σ_c\|σ_c(β_S)\|² = (n/2)(s−2A)` ⟹ **complex centre of mass at the origin ⟺ crystal** | check |
| **band = low-degree Boolean** | `S` band-vanishing of width `w` ⟺ `deg(1_S) < n−w` | 107 |

## 4. Seven closures, each with its reason

| route | why it dies |
|---|---|
| **list ⟹ MCA** | output radius `1−√(1−δ_L)` with `δ_L ≤ 1−ρ` gives **exactly `1−√ρ`** — Johnson, at every rate |
| **`K`-body intersections** | Jensen gives mean `K`-wise intersection `n(1−δ)^K`; radius `1−ρ^{1/K}` is **decreasing** in `K` |
| **moments** | unweighted closed by P-M1; **weighted collapses to R87's recursion** (R88) |
| **duality** | the character sum **evaluates to** the ternary count (R91) — not independent |
| **MMP / birational geometry** | six bridges checked; the geometry is **totally degenerate** (Frobenius trivial, cover split, deck group exhausted) |
| **tensor-power trick** | needs multiplicativity, but Thm 4.7 makes interleaving **exactly free** — losslessness *is* un-amplifiability |
| **Weil** | vacuous by **119.5 bits** (`√p = 2^{127.5}` against a sum bounded by `n = 2^8`) — Stepanov territory, not Weil |

Also checked and closed: Combinatorial Nullstellensatz (wrong direction, vacuous), single-swap
compression (impossible), the Dirichlet series (finite ⟹ entire ⟹ no `L`-function), Delsarte LP
(overshoots by `0.9669n`), and metric relaxations generally (R-T: they return Johnson).

## 5. The barriers, located precisely

- **The square-root barrier, in three variables** (R101, R108): the target `2^{127}` sits **0.50
  bits below** `√|𝔽|` in `γ` (unreachable), **1.19 bits above** the barrier in `u` (sufficient), and
  `2.4×` above `√|μ_n|`. **The choice of variable is forced: work in `u`, never in `γ`.**
- **The proof-complexity barrier** (R99): the entire attack ladder is *divisibility*
  (`d₀∣r`, `w∣k`), and `SoS_ℂ`/`PC_ℂ` provably cannot capture divisibility. Their bounds are vacuous
  at our parameters, but the diagnosis predicted the shape of R98's proof — **archimedean, and
  capped at weight 15 exactly where `b^{n/4} < p` fails.**
- **The derandomisation gap is the crystal** (R94): `−1 ∈ ℒ` costs **97.8 % of the security budget**
  at `ρ=1/2` (and only 54 % at `ρ=1/8`), and killing it needs **half the domain** de-symmetrised —
  not a perturbation.
- **The divisibility obstruction** (R87 §4): the 4,079 coordinates between the counting optimum
  (`t*=520175`) and the certified attack (`516096`) are **arithmetically unreachable**, because
  `w = 4113 = 3²·457` is odd.

## 6. Fifteen self-corrections

Recorded because the pattern in them is the most useful methodological output of the session.

1. **R83 §5** — the annealed count is *not* an upper bound on `ε_mca` (which maximises over `f₁,f₂`).
2. **R84** — the "Fermat prime at the floor" reading, killed by `n=16` being empty.
3. **R87 §2** — the band recursion halves `q` by **two**, not one: `d₀`, not `2^q`. Caught by its own measurement.
4. **R88 §3** — six "counterexamples" produced by running a criterion **outside its validity regime**.
5. **R88 §4** — the governing statistic is the *weighted background*, not the ternary count.
6. **R89 §1** — the dual of `RS[μ_n,k]` is degrees `1..n−k`, **and my sanity check passed vacuously** (`itertools.product` varies the last coordinate first).
7. **R91** — duality was hoped independent; it is not.
8. **R93** — my crystal-hole bridge is **false**: agreement sets are polynomial zero sets and do not respect fibres.
9. **R95 §3** — the pencil regime is `2t+1 ≤ m`, not `t ≤ m/2`.
10. **R99-check** — R90's "Weil territory" should read "**Stepanov territory**".
11. **R103 §1** — R102's `√n` gain is valid for `λ ≠ 0` **only**; `λ=0` is the crystal class, and its verification had passed by luck.
12. **R108** — R104's `max|K| ≤ 39` is **false** (`40.00` measured outright), and my hand computation of the average version was wrong by 48 bits (central- vs tail-regime binomial).
13. **R109** — the right norm is `L¹` on the spectrum, not `L^∞` composed with a tail model.
14. **R107 §2** — I computed `#close γ` instead of `#bad γ`; the MCA joint-exclusion is the whole difference.
15. **Litsearch** — R92's "short by a factor 1.4" is really **5.6** (I dropped Garcia–Voloch's constant 4).

> **The shape of nearly all of them: assuming a structure was *forced* when it was only *typical*.**
> That names where to be suspicious next — any claim of the form "structure X makes the
> configuration Y-closed".

## 7. Why the method reached one side and not the other

R107's verdict, which is the session's sharpest methodological finding:

> **The attack side asks about configurations that *exist* — crystals, ternary vectors, norms,
> Gauss periods — which are scale-free and enumerable in miniature. The safety side asks about
> configurations that *do not exist*, and non-existence has no small-`n` shadow when small `n`
> saturates.** At `n = 4, 6` the safety quantity sits *at* its trivial bound; at the prize it sits
> `10^6` bits *below* it. There is no enumerable window in between.

And a second pattern, from R-moves: **every result that survived scrutiny was proved in `ℂ` or
`ℤ[ζ_n]`; every one that failed was proved by counting in `𝔽_p`.** Keep leaving the finite field.

## 8. Ranked directions

1. **Open 109-A — `mean_w|e_s(z(w))| ≤ 2^{127}`**, i.e. within a factor `7.2` of the crystal. An
   `L¹` bound on the spectrum of an explicit operator. **Every measured ratio is `≤ 1.22`** — the
   first target in this programme whose measured values sit *comfortably* inside.
2. **Aim at purity, not size.** The crystal class is extremal by **structure** (`A = s/2` exactly,
   at every good prime) with a numerical gap of only `1.19`. Symmetrisation proves purity; counting
   does not.
3. **Multi-element compression** — single swaps are impossible (proved); the general local move is
   a finite, searchable question at small `n`, unexplored.
4. **Strengthen the induction hypothesis** in R87's recursion — carry the whole class-size
   distribution rather than the max.
5. **Interpolation smooth ↔ random domain** — still the only route with a **solved endpoint**
   ([GG25]), named three times and never attempted.
6. **A certificate for the specific `p`** — R97's BKZ on `L_p` (reaching the binding row `b ≈ 64`
   with uSVP gap `1.36`), paired with R105's density theorem for almost all `p`.

And for the **safety** side, which none of the above touches: [BCHKS25] Thm 1.9 makes it formal that
any safety proof past Johnson **contains a new list-decoding bound for smooth-domain RS**. That is
the prerequisite, and it is an open problem of independent standing.

## 9. Standing fences

Every theorem in §3 is proved and verified at the stated parameters; the verifications are
exhaustive but small (`n ≤ 64`, mostly `n ≤ 16`). §2's density theorem is unconditional but says
nothing about the prize's *fixed* prime. §1's `δ*` figures are **upper bounds**, never equalities —
the safety side is still Johnson. R105's `n=16` closure and R92's prize-parameter measurements are
the only results that are both exact *and* at deployed scale, and they cover the loosest rows.
**The prize is not proved.**
