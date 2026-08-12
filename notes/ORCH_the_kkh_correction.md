# KKH proper corrects me three times, supersedes the phase table — and where the
# random walks actually live

*The user supplied ePrint 2026/782. Reading it in full **overturns three things I said last
round from Kambiré alone**, and — instantiated at the flagship — supersedes `ACC.PHASE`'s
break gap at every rate. Then the brainstorm the user asked for: where a random walk,
Markov chain, or Monte Carlo genuinely bites on this object.*

Digest `refs/DIGEST_kkh_eprint_2026-782.md`; script
`experiments/kkh_proper_at_the_flagship.py`; data `notes/data_kkh_proper.txt`.

---

## 1. Three corrections to `ACC.KKHSIZE`

**C1 — the count.** Kambiré's §2 count is `C(s/2,r)`. **KKH Lemma 1 gives
`2^r · C(s/2, r)`** — sums come from `S` with `S ∩ (−S) = ∅` and each index carries an
independent sign. I dropped a factor `2^r`.

**C2 — `ρ = 1/2` is NOT exempt.** I banked (L1): `r ≤ s/2` forces `ρ ≤ 1/2 − 2/s`. **That is
Kambiré's restriction, from his `C(s/2,r)`.** KKH Prop 1 covers `δ ∈ [1/2,1)`, Remark 1
covers `(0,1/2)` by complements, and Prop 3/4 cover `δ ∈ (0,1)`. Appendix A's list is
`C(s, r−1)` with `r < s` — **no halving. (L1) is refuted.**

**C3 — the distinctness fence is route-specific, not fatal.** I fenced everything on
`p > s^{s/2}` failing, and called it "fatal-looking". **KKH Remark 5:** *"We do not need any
additive combinatorics … different subsets have different vanishing polynomials! … Since no
resultants are involved."* The **list-size route (§3 / Appendix A) is unconditional.** My
condensation objection applies only to §2's scalar route.

## 2. Instantiated at the flagship — and it lands *exactly*

Appendix A at `s = 256`, `ρ = 1/2`: `m = n/s = 4096`, `r = ρs+2 = 130`,
`k = (r−2)m = 128·4096 = 524288 = 2^19`, `δ* = 1 − (r−2)/s = 1/2`.

> **`n = 2^20`, `k = 2^19`, `ρ = 1/2` — the flagship parameters exactly, not an
> approximation.** And the Appendix A chain is *exact combinatorics* there: `|L| ≥ C(s,r−1)`
> (different subsets, different vanishing polynomials), Lemma 3 (`E_α|L(α)| ≥ ½min(|L|,|S|/A)`),
> and the quotient. No `o(1)` enters.

| `ρ` | `s` | gap `2n/s` | `log₂\|L\|` | `log₂\|L(z)\|` | `log₂ε_ca` | vs `ε*` |
|---|---|---|---|---|---|---|
| **1/2** | 128 | 16384 | 124.1 | 123.1 | **−129.00** | misses by **1.00 bit** |
| **1/2** | **256** | **8192** | 251.7 | 232.2 | **−20.00** | **BREAKS by 108 bits** |
| 1/4 | 256 | 8192 | 205.1 | 204.1 | −48.02 | BREAKS |
| 1/8 | 256 | 8192 | 138.2 | 137.2 | −114.97 | BREAKS |
| 1/16 | 512 | 4096 | 172.8 | 171.8 | −80.38 | BREAKS |

**A second correction to my own method:** last round I gated on `β > τ+1`. That is **not an
independent obstruction** — it is exactly the condition that Lemma 3's `min` returns `|L|`
rather than `p/A`, and the `p/A` branch is a perfectly good (and here enormous) bound. With
the spurious gate removed, `s = 256` at `ρ = 1/2` breaks.

> **Consequence for `ACC.PHASE`.** Its break gaps 4157 / 4096 / 4096 / 2048 are superseded by
> **8192 / 8192 / 8192 / 4096** — a uniform factor 2, at *every* rate including `ρ = 1/2`.
> `δ*(𝒞) ≤ 1/2 − 8192/n − 1/n = 0.4921875 − 1/n`, not `0.496035 − 1/n`. The binding mechanism
> is **neither gas nor crystal but KKH**, and the phase diagram's *two* branches are three.

**Fences.** This is *my* instantiation of an asymptotic theorem at concrete parameters; what
makes it strong is that `s = 256` hits the flagship exactly and the chain is exact
combinatorics. The `ε_ca ⟹ ε_mca` step is the same Fact 4.5 transfer `ACC.PHASE` already
fences. `A ≤ k⁺ = (r−1)m = 528384`, marginally above `2^19` — immaterial at this scale.
**Not claimed:** that the prize is resolved; `δ*` is an upper bound tightened, and the lower
side is untouched.

## 3. The brainstorm: where a random walk actually bites

**Not** the Mertens/Möbius walk — settled dead last round (`ACC.DIVLATTICE`: the divisor
lattice of `2^20` is a chain, `μ` supported on `{1,2}`, walk `1,0,0,…`).

**W1 — MCMC over cosets, the one that unblocks a measurement I declared out of reach.**
`ORCH_the_middle_strata.md` capped the `Λ_max/annealed` census at `n ≈ 8` because exhaustive
coset enumeration costs `q^{n−k}` — at rate 1/2 that is `q^{n/2}`. **A Metropolis chain on
cosets (propose: add/remove one coordinate of the syndrome; weight: the coset's weight-`≤t`
count) samples the same distribution without enumerating it**, and `ACC.COSETID`'s
conservation law `Σ_j A(j)C(n−j,r−j) = C(n,r)` is an *exact* per-coset invariant, so it
doubles as a **built-in correctness check on every sampled state** and as a control variate.
That is the rare case where we have an exact identity to validate a sampler against.
Deliverable: an estimate of `Λ_max/annealed` in the **`n`-direction at rate 1/2** — the axis
I said "cannot simply be re-run". **Highest-value, and the identity makes it self-validating.**

**W2 — "Brownian motion on the wall": `Θ*` IS a heat kernel.** The theta series of
`L_p* = ℤ^m + ℤ(ω/p)` is the heat kernel on the torus `ℝ^m/M`, and `Θ* < 1+ε` is a
**short-time heat-kernel statement**: the diffusion has not yet felt the lattice. The
flatness port died because Cartwright–Field (`AM−GM ≥ σ²/2b`) fell **504 bits** short — a
*technique* failure, not a constant. Heat-kernel technology (parabolic Harnack, log-Sobolev,
Li–Yau) bounds exactly this quantity and is insensitive to the `p`-vs-`‖x‖²` scale mismatch
that killed Cartwright–Field. **This is the most promising re-technique of a banked dead end
in the session**, and it is precisely the user's "Brownian motion on the wall".

**W3 — the fold tree as a Markov chain (the orbits/energy face).** The FRI fold `x ↦ x²` on
`μ_n` is deterministic and 2-to-1; its *inverse* is a branching process on the Bruhat–Tits
tree at `q = 2` (banked: R137; cycle rank 0, R223 — it is a tree). What is missing is a
**measure** on it. A random walk on the fold tree supplies exactly the quenched measure the
corpus has been unable to define (R186: "there is no coupling distribution"). **Registered:
this is where `DISORDER.IS.BOUNDARY.NOT.COUPLINGS` could be answered rather than
side-stepped** — the disorder would be the walk's starting leaf.

**W4 — Lemma 3 is already the second-moment method, and it is the only probabilistic step
in KKH.** `E_α[|L(α)|] ≥ ½min(|L|,|S|/A)` is proved from the second moments of `W_α(x)`.
**So the attack that supersedes our phase table is powered by a single averaging argument** —
which says the productive place to push back is the *same* argument: a matching upper bound
on `E_α[|L(α)|]` would cap KKH. Registered as the natural lower-side target.

**Priority: W1 (runnable now, self-validating), then W2 (re-techniques a 504-bit dead end),
then W4, then W3.**

## 4. Standing

**Corrected [C], mine, three times:** the count (`2^r` factor dropped); (L1) `ρ = 1/2` exempt
(**refuted**); the distinctness fence (route-specific, not fatal); and the spurious `β > τ+1`
gate.

**Settled [S]:** `kkh_functional_check.md`'s PROVISIONAL item — KKH Theorem 1 Item 1 **is** a
genuine codeword-count lower bound.

**Measured [M]:** the flagship table above; `s = 256` lands exactly on `(n,k,ρ)`; `s = 128`
misses `ε*` by 1.00 bit.

**Registered, not run:** W1–W4.

**Bit-gain on the prize: negative** — the upper side moved *against* the corpus's banked
`δ*`, which is the honest direction to report it.
