# Session findings, 2026-07-20 (condensate → Layer 1 → Target E thread)

*What this thread proved, what it falsified, what it corrected in the corpus, and
what it got wrong. Written to be read by whoever picks this up, including the
error record, which is the part with the most reuse value.*

Parallel-track work (Target E, Layer 2, monodromy A0/A2) is referenced where the
two threads met but is not summarised here.

---

## 1. Proved in Lean

All standard 3 axioms, 0 `sorry`, non-root-wired (targeted imports, this repo
OOMs on `import Mathlib`).

| module | content |
|---|---|
| `Condensate.lean` | **half (a)**: `M` stable under `g` with `ord(g) > w` ⟹ `E_w(M) = 0`. No roots-of-unity machinery — rescaling permutes `M`, so `S = gⁱS` |
| `CondensateCount.lean` | **half (b)**: exactly `C(#G/d, j/d)` invariant `j`-subsets; content isolated as `card_saturated` (fibres of size `d` ⟹ saturated `j`-sets ↔ `(j/d)`-sets of the base) |
| `ConverseBase.lean` | **Lam–Leung at the prime 2**: `∑c_kζ^k = 0 ⟺ c_k = c_{k+s/2}`. **Mathlib has no Lam–Leung and no vanishing-sums theory** — built from `cyclotomic_eq_minpoly_rat`, `degree_cyclotomic`, `minpoly.dvd` |
| `Converse.lean` | **the converse**: `p_1..p_w = 0` ⟹ `μ_{2^T}`-invariant. `fiber_card` → `step` → `tower` → `converse` |
| `FreeOrbit.lean` | `card_dvd_of_free`: a finite group acting freely on a finite type has order dividing its cardinality (orbits are the fibres of the orbit map, so it reduces to `card_saturated`) |

## 2. Proved on paper

- **The converse on 2-power domains** — induction on fold depth; base case is
  `Φ_{2^v} = X^{s/2}+1`, step uses `p_e(M) = e·∑_l b_l^e` and a fixed-point-free
  involution.
- **Sharp classification**: the converse holds **iff `s` is a prime power or
  squarefree with two primes**. Counterexample at `s = 30`
  (`{ζ⁰,ζ¹,ζ¹⁰,ζ¹⁶,ζ²⁰}` = μ₃-coset ⊔ *disjoint* μ₂-coset). Mechanism: μ_p- and
  μ_q-cosets can be disjoint exactly when `μ_p·μ_q ≠ μ_s`. **`s = 2^v` is a prime
  power, so the 2-power domain is what makes the statement true, not merely
  cheap.**
- **The `z = 0` fiber is recursive**: `X(0) = ∑_{e∣gcd(j,s)} T(s/e, j/e, ⌊w/e⌋)`;
  the `stab = μ_e` stratum *is* the same problem one fold down. Verified 17/17.
- **Axis terms in closed form at every `w` and every `κ`**, reducing to `w = 1`
  moments at `μ_{n/g_j}`; origin stratum `= N_κ` exactly.
- **The `w > 2` obstruction is mis-attributed**: the collapse is governed by
  sparsity `r = |supp ξ|`, not `w`. `r ≤ 2` is a curve problem at every `w`.
- **`C(κ) ≤ 4^κ`, so `C₀ = 4`** — Euler–Poincaré on `𝔾_m`, closing the one item
  three notes called untouched.
- **Local invariants of `𝓕^{(i,k)}`** from Katz's *Travaux de Laumon*: rank `k`,
  **tame at `∞`**, `Swan_0 = i`, break `i/(k−i)`.
- **Finiteness**: for fixed `n, κ` the set of primes admitting off-diagonal sign
  completions is finite (fixed `α`-set in `ℤ[ζ_n]`; an accident needs `p ∣ N(α)`).

## 3. Measured

- **Target E's LO ≡ `δ_N` at `κ=3`** — same atoms, alphabet, conditioning,
  diagonal exclusion. And **Target E is `√p` weaker**: it needs `LO ≤ C/s`, while
  `δ_N ≤ o(1)` gives `LO ≈ 1/p`. *A crude LO bound that could never reach
  annealed may still clear `C/s`.*
- **Exact `δ_N` at `κ=3`** — 9 informative rows, all `≤ 0`, up to `2.7·10⁸`
  off-diagonal pairs. The corpus had **zero** non-vacuous `κ=3` points.
- **Admitting-prime density rises 0.13% → 61%** over `n = 8…64`; from `n = 16`
  the largest admitting prime exceeds `n²`. **So the finiteness does *not* rescue
  Target E at the prize scaling** — a negative result that closes a false hope.
- **Fold rung stress test**: the bottom rung `(w=2)→(w=1)` contracts excess by
  **16–110×**, favourable. But rungs above it are **untestable** — informativeness
  needs `κ > w`, so a chain topped at `w = 2^j` needs `κ > 2^j`.

## 4. Falsified / withdrawn

| claim | fate |
|---|---|
| **P1**: `gas ≡ 0 (mod s)` (mine, pre-registered) | **FALSE** — 80,736 counterexamples. Replaced by `(s/e) ∣ T_e`, proved and Lean'd |
| `Λ_max = coset count, exact to s=42` (corpus) | **WITHDRAWN** — `argmax = 0` fails 7/15 rows; `Λ_max > X00` at `(24,4)`, `(36,4)` where the condensate is nonzero. **The refutation already existed** in `direction_condensate_certified_fri.md` from five hours after the origin, and never reached the originating note |
| `C₀ = k²` is "a genuine obstruction" (mine) | **RETRACTED** same day — the assembler's `16^κ(2κ)!` absorbs `k^{2κ}` since `κ > w ≥ k` |
| `(2,3)` shows `G_geom ⊊ SL₃` (mine) | **RETRACTED** — finite-`p` artifact; at `p ≥ 16193` the raw moments are `SU(3)` |
| `X(0) = C(s/d₀,j/d₀)` is machine-checked (mine) | **OVERCLAIM** — the converse is char-0; over 𝔽_p only `≥` is proved |
| κ=3 vacuity is "a regime effect" (mine) | **WRONG DIAGNOSIS** — it is the finiteness phenomenon, sporadic in `p` |

## 5. Infrastructure

`experiments/vacuity.py` — a harness making the session's recurring failure
impossible: mandatory calibration, fatal if the calibration is *absent*, per-row
informative/vacuous tagging, **fatal stratum-level vacuity**, logged cost drops,
and nonzero exit status so `run.py && git commit` cannot commit a vacuous result.
`expect(..., ok=False)` declares a known-negative control.

10/10 failure paths self-tested. It has already caught a composite prime
(`64753 = 13·17·293`) and, in retrofit, a whole vacuous parameter slice.

---

## 6. Error record

**Seven vacuity instances** — checks that could not have failed: `w≥4` converse
rows (75/90 vacuous, discovered on rerun); `s=24` void rows; the P1 stabiliser
census; the dropped `i=1` calibration; the composite prime; `δ_N = −1` points;
the first fold-rung chain. This is *endemic*, not sloppiness: §12.3 says the
accessible parameters are the trivial corners, so an under-designed check lands
in one by default.

**Four object-conflations — the same error four times.** Each was correct
arithmetic about object `X`, reported as a fact about `Y`:

| computed about | reported as | propagated to |
|---|---|---|
| `N_j`'s local invariants | `𝓕_j`'s | the `C₀` derivation |
| the char-0 fiber | the 𝔽_p fiber `X(0)` | **8 documents** |
| `∑_{Sol} S` (total) | `∑_{Sol,nd} S` | the `δ_N` character attempt |
| my parameters (κ=2,3) | their evidence base (κ=4,5) | a false vacuity warning |

The fix is not more care at write-up: **name the object at the point of
computation.** In the `δ_N` case the error was already made the moment I wrote
`E[S|Sol]` in the derivation; everything after was correct arithmetic on the
wrong object.

**Five duplications with the parallel track** — A0(5)/A2, `CosetVanishing` vs
`Condensate`, my "Idea 1" vs `fold_moment_recursion.md` (13 rounds), the `(2,3)`
refutation, and Target E ≡ `δ_N` (found independently ~simultaneously). Twice the
corpus already contained the answer; once it contained a *refutation* that never
reached the note it refuted. **Prior-art grep before starting is worth more than
it looks.**

**One process failure worth naming**: a commit message described note edits that
never applied, because a failing heredoc was followed by an *unchained*
`git commit`. Verify the diff before writing the message.

---

## 7. Where the prize stands

The structure collapsed dramatically this session, mostly via the parallel track:

    w = Θ(n)  --[2-adic fold descent]-->  w = 2  --[E_3^+ annealed]-->  ONE LO bound

and that LO bound **is** `δ_N` at `κ = 3` (§3). So list-track and fold-track have
one common core.

**Status of that core**: `δ_N ≤ 0` is measured exactly at 9 informative `κ=3`
points and at §21's `κ=4,5` points, and is *not* proved. The character route to
it is circular (§17 of `fold_moment_recursion.md`, re-derived independently here:
characters give the Sol-*total*, which is 89–100% diagonal). The finiteness route
does not reach the prize scaling. What remains is the combinatorial
(Shkredov/Konyagin-school) route the corpus already named.

**And Target E needs `√p` less than that** — the single most actionable thing
this session produced.

## 8. Next

1. **`δ_N` at `κ=3` in the `s ≈ √p` band** — the 9 informative rows are all at
   `s/√p ∈ [1.5, 8]`. Whether they reach the critical band is the open question.
2. **Exploit the `√p` slack.** Stop pursuing annealed-level sharpness for Target
   E; look for a crude LO bound clearing `C/s`.
3. **Ledger re-audit** — 28 of 49 Lean modules are unlisted in `lean_status.md`
   (flagged, named, not fixed).
4. `k_scan_layer1.py`'s measurement is **unreproducible** (docstring stub, code
   never committed). Its numbers back a claim now superseded by proof, but they
   should not be re-quoted.
