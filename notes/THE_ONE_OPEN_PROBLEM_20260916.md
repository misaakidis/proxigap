# The one open problem underneath both halves, and the conjecture I would bet on

*2026-09-16. Harness `experiments/ns1003ei_depthladder.py` (2 s, `PASS L1 … L5`). Scratch runs
`climb.py → climb.log`, `law.py → law.log`.*

---

## 1. The problem, in the most elementary terms I can state it

Let `h = 2^k`, `ζ = ζ_{2h}`, `π = 1 − ζ`, `v(2) = h`. The object every section of this campaign is
really about is a **sum of `2h`-th roots of unity with multiplicities** — a vector
`N : ℤ/2h → ℤ_{≥0}` and the element `x = Σ_c N_c ζ^c ∈ ℤ[ζ_{2h}]`.

> **The problem: compute, or bound above, `v(x)`.**

The state of that problem is lopsided, and the lopsidedness is the whole difficulty:

- **`v(x) = ∞` is completely solved.** Lam–Leung at `p = 2`: `Σ_c N_c ζ^c = 0` **iff**
  `N_c = N_{c+h}` for every `c`. The relation module of the `2^{k+1}`-th roots of unity is spanned
  by `ζ^c + ζ^{c+h}`, so the only relations are the antipodal ones. Vanishing is a clean
  combinatorial condition on `N`.
- **Every finite threshold is open.** There is no known combinatorial criterion for
  `v(Σ_c N_c ζ^c) ≥ m`, for any `m`. Not for `m = h` (is `x` even?), not for `m = 3h` (is `x`
  divisible by 8?).

That missing statement — call it a **quantitative Lam–Leung** — is the one open problem, and it is
the same one on both sides of the campaign.

---

## 2. Why it is the same problem on both sides

Write `e_j(T) = Σ_{y<h} D_y ζ^y` in the ℤ-basis `1, ζ, …, ζ^{h−1}`. Since `(2) = π^h`:

> `v(e_j(T)) < r·h`  ⟺  `D ≢ 0 (mod 2^r)`.

So the two halves are two rungs of one ladder (harness L1):

| | what it needs | rung |
|---|---|---|
| **(K1) / the prize** | `e_j(T) ≠ 0` for fold-injective `T` | `D ≢ 0` — the `r = ∞` rung |
| **Crystalline** | `8 ∤ e_j(T)` for every section (§85(b), `:1988`) | `D ≢ 0 (mod 8)` — the `r = 3` rung |

Same object, same inequality, **same direction** — an *upper* bound on a 2-adic valuation. That
direction is exactly where the classical machinery does not go: Stickelberger, Ax–Katz, McEliece,
Adolphson–Sperber, Newton polygons, the Coleman/Iwasawa tower all bound valuations **from below**.
This is why route after route in this campaign has had the wrong shape, and it is the single
sentence I would give someone picking the problem up.

Two structural facts from this session say why no *place* of `K` can supply the bound either:

- at the hardest configuration — the central pair of an odd-size set — the two adjacent records are
  conjugate up to a unit, so they have **equal valuation at the ramified prime, equal absolute
  value at every archimedean place, and equal energy** (`INDUCTION_REFLECTION_20260915.md` §3,
  `GALERKIN_ENERGY_GATE_20260915.md` §5);
- the residue field is `𝔽_2`, so whenever two terms tie in valuation their leading digits *always*
  cancel. Depth is a **carry-propagation** problem, not a leading-term problem.

---

## 3. What the depth actually does — measured

The maximum of `v(e_j(T))` over fold-injective `T` and all layers (L3; exhaustive at `h = 4, 8`,
then greedy single-flip climb on `V = ℤ/h ∖ {0, h/2}`, `j = h/2 − 1`, the family where every
maximum found so far lives — at `h = 8` the exhaustive argmax **is** a wall set):

| `h` | 4 | 8 | 16 | 32 | 64 | 128 |
|---|---|---|---|---|---|---|
| `max v` | 3 | 8 | 24 | 64 | 160 | ≥ 324 |
| `max v / h` | 0.750 | 1.000 | 1.500 | 2.000 | 2.500 | ≥ 2.531 |
| depth `⌊v/h⌋` | 0 | 1 | 1 | 2 | 2 | 2 |
| **`3h − max v`** | **9** | **16** | **24** | **32** | **32** | **60** |

- the low rungs are genuinely **false**: `mod 2` fails at `h = 8`, `mod 4` fails at `h = 32`;
- depth **3 has never been seen**, at any conductor, on any family;
- the slack to `3h` **grows**.

> `[X]` The first four points fit `v_max = h(k−1)/2 = (h/2)(log₂h − 1)` **exactly** — 8, 24, 64,
> 160. That law predicts `384` at `h = 128`, i.e. depth 3, and would have made the depth grow like
> `log h`. The measured value is `324`. **Refuted**, and recorded rather than deleted. Four points
> and a perfect fit are not evidence.
>
> The same run also shows §84's `5h/2 − 6` is the **ground state** for `h ≥ 64` (154 at `h = 64`,
> 314 at `h = 128`, both exactly `5h/2 − 6`), while the maximum over sections reaches `5h/2` at
> `h = 64` and **exceeds** it at `h = 128` (`324 > 320`). So `(K1++)` is refuted a second time, at
> a second conductor.

---

## 4. The conjecture

> ### (DEPTH2)
> For every `k ≥ 3`, every fold-injective `T ⊂ ℤ/2^{k+1}` and every `0 < j < |T|`,
> ### `v(e_j(T)) < 3h`  —  equivalently  `8 ∤ e_j(T)`  —  equivalently the coefficient vector of `e_j(T)` is not `0 mod 8`.
> **The depth of a record is bounded by an absolute constant, independent of the conductor.**

**Why this one.**

1. **It is exactly crystalline's requirement, with no slack** — §85(b) needs precisely `8 ∤ e_j(T)`.
2. **It implies (K1) outright** — finite depth ⟹ nonzero — so one statement carries both halves.
3. **It is the weakest rung that survives the refutations.** `mod 2` and `mod 4` are false (§3);
   §84's `(K1++)` ceiling `5h/2 − 6` is refuted twice; my own `h(k−1)/2` is refuted. `mod 8` is the
   first rung nothing has knocked over.
4. **The evidence is monotone in the right direction** — the slack `3h − v_max` grows
   (9, 16, 24, 32, 32, ≥60) rather than closing.
5. **It is not idle: §93 already reduces it to one `𝔽_2` condition.** For a fold `V ⊆ ℤ/h` and a
   layer `j`, the band record obeys
   `b(ε) ≡ c_∅ − 2Σ_v ε_v c_v + 4Σ_{v<v'} ε_v ε_{v'} c_{vv'} (mod 8)` — **order-three flips carry
   8, so depth 3 is unreachable by flips** (§93(b), `[P]`) — and with
   `β_v = (r_0(c_v)/2, r_1(c_v)/2) mod 2`, `W = span\{β_v\}`, `γ = (r_0(c_∅)/4, r_1(c_∅)/4) mod 2`:
   **`γ ∉ W` ⟹ depth ≤ 2 for all `2^{|V|}` sections** (§93(c), `[P]`). §85 is the case `W = 0`; at
   conductor 1024, where §85's hypothesis fails, `W = \{0,(1,1)\} ∌ γ = (0,1)` and it still holds.
   So **(DEPTH2) is the conjecture that `γ ∉ W`** — or that the residual `γ ∈ W` fibre is still
   saved by `(r_2, r_3)` — **for every fold and every layer.** That is a statement in two-bit
   linear algebra over `𝔽_2`, per stratum, not an unreachable valuation estimate.

**What would falsify it.** One fold-injective `T` and one layer `j` with `8 | e_j(T)`. The place to
look is `V = ℤ/h ∖ {0, h/2}` at `k ≥ 8` — every maximum so far sits there, and `h = 128`'s 324 is a
greedy lower bound, not a global maximum. A `γ ∈ W` stratum with the quadratic part also vanishing
would do it.

**What a proof needs.** The quantitative Lam–Leung at threshold `3h`: a combinatorial criterion on
`N` for `8 | Σ_c N_c ζ^c`. §89's generalised cancellation rule
(`v(Σ a_t) = min_k (k + h·v₂(c_k))`, `c_k = #\{t : d_k(a_t) = 1\}`) is the closest thing in the
repo, and §93(b) is the closest thing to a proof — it already kills depth 3 *among the flips of a
fixed fold*. What is missing is the ground term `c_∅`.

---

## 5. Honest bounds on all of this

- (DEPTH2) is `[C]`. It is exhaustive only at `h = 4, 8`; `h = 16 … 128` are greedy climbs on one
  family, i.e. **lower bounds on the maximum**, not maxima.
- §3's table would be strengthened most cheaply by an exhaustive scan at `h = 16` over all sizes,
  and by climbs from several starts at `h = 256, 512`.
- **(DEPTH2) would not by itself prove prize safety.** `THE_OCTAVE_CHAIN.md` Finding 1 (`:1566`):
  the safety half also needs S1c, S1e, **S2 (general lines — unowned)**, S3, S4. It would prove
  (K1) and crystalline's depth statement, which is two of the inputs, not the theorem.
- The protocol claim still owes the assert that S074's compile goes through verbatim at depth `k`
  (`notes/PRIZE_PROOF_O026_20260902.md:3796-3799`).

## Fence

§2's equivalence `v(x) < r·h ⟺ D ≢ 0 (mod 2^r)` is proved and uses only `(2) = π^h`. Lam–Leung at
`p = 2` is proved. §3 is `[T]` at `h = 4, 8` and `[M]` above that. §4 is `[C]`; its §93 reduction is
`[P]` and is quoted from `notes/PRIZE_PROOF_NS1003_20260907.md` §93(b)(c).

**The prize is not proved.**
