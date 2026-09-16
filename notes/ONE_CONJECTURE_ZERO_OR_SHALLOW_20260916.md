# One conjecture: **zero or shallow** — `[X]` REFUTED

> ## `[X]` 2026-09-16, same day: the depth half of (ZOS) is FALSE.
>
> The falsification search this note itself specified ("What would falsify it: one pair-free `S` and
> one `λ` with `8 \mid s_λ(ζ^S)` and `s_λ ≠ 0`") found 16 055 of them. **Witness**, verified in exact
> integer arithmetic:
>
> `S = \{0,1,5,7,10,11,12,13,18,19,20,24,25,31\} ⊂ ℤ/32` (pair-free), `h = 16`, `Q = 5`, `w = 3`:
> `τ` is **nonzero**, is **divisible by 8**, and has `v = 50 ≥ 3h = 48`.
>
> Sweep: at `h = 8`, exhaustively, 1 408 of 187 024 minors were `≡ 0 \bmod 8` and **all 1 408 were
> exactly zero** — clean. At `h = 16`, over 40 000 random pair-free `S`, 16 203 of 1 762 893 minors
> were `≡ 0 \bmod 8` and **only 148** of those were zero: **16 055 kills**, about 0.9 % of minors.
> Not a rare accident.
>
> **What survives: the `Q = 1` case, (DEPTH2).** Every kill is at `Q ≥ 2`. On the witness itself the
> maximum over all layers at `Q = 1` is 24 against `3h = 48`, and an exhaustive `Q = 1` sweep at
> `h = 8` (10 206 layers) finds none. `Q = 1` is exactly `e_j(T)` — which is what crystalline
> requires and what implies (K1).
>
> **What is lost.** (ZOS)'s whole selling point was that one statement carried S1b + S1c + S2 +
> crystalline. The extension from `Q = 1` to general minors is what carried **S1c** and **S2**, and
> that extension is false. So **there is no longer one conjecture for the char-0 structural
> column** — §4 below overstates, and this is the correction. (DEPTH2) carries S1b and crystalline
> and nothing more.
>
> Harness `experiments/ns1003ej_zeroorshallow.py` §Z7; scratch `kill.py → kill.log`,
> `verify_kill.py`. Everything below is kept unaltered as the record of what was claimed.

---


*2026-09-16. Harness `experiments/ns1003ej_zeroorshallow.py` (0.3 s, `PASS Z1 … Z6`). Scratch runs
`llschur.py`, `rect.py`, `cell.py`. Supersedes nothing; it generalises
`notes/THE_ONE_OPEN_PROBLEM_20260916.md`'s (DEPTH2) from `Q = 1` to all minors.*

---

## 1. Where the whole problem actually sits

§183(d) of `notes/PRIZE_PROOF_NS1003_20260907.md` reduces the entire prize — both halves — to one
functional, and splits it two ways:

| | **(S) structure** — which `T` pierce a line | **(C) count** — how many values the form takes |
|---|---|---|
| **over `ℚ̄`** | `(O2ℤ)`: base §99 `= (K1)`, plus `(TOE)` — **open** | Lam–Leung `3^{N/2}` — **proved** |
| **over `𝔽_p`** | `(O2𝔭)`: the modular residue | `(C𝔭)`: a 128-dimensional lattice count |

The `(C)` column is either proved or a lattice count. **All of the open mathematical content is the
`(S)` column over `ℚ̄`** — and that column is one question:

> **which minors of the pair-free DFT matrix degenerate?**

Because: `S ⊂ ℤ/n` pair-free, `n = 2h = 2^{k+1}`; every minor of `(ζ^{sc})_{s∈S,\,c∈ℤ/n}` equals a
**Schur value** `s_λ(ζ^S)` times the never-vanishing Vandermonde (§77). A *coordinate window* is a
rectangular `λ` — that is `(K1)` (`λ = (1^j)`) and `(TOE)`. A **general line** is a
codimension-`(a−1)` *linear section* (S2), i.e. a general column set, i.e. a general `λ`. So one
statement about these minors covers S1b, S1c and S2 together; and its 2-adic half covers
crystalline, whose requirement is `8 ∤ e_j(T)`.

---

## 2. What is already known, and what is already dead

- **Lam–Leung at `p = 2` `[P]`.** `Σ_c N_c ζ^c = 0` ⟺ `N_c = N_{c+h}`. *No accidental vanishing* —
  for a plain sum.
- **`(TOE)` is FALSE `[X]`** (`notes/TOE_REFUTED_20260911.md`). With
  `μ := min(\#even(V), \#odd(V))` on the fold `V = S mod h`, `τ(Q,w) := s_{(Q^w)}(ζ^S)` vanishes for
  **every** pair-free lift whenever `μ < w ≤ m/2` and `h−m+w ≤ Q ≤ h−w`. So "no minor vanishes" is
  not available.
- **`(K1^{++})` is FALSE `[X]`** — depth `∈ [2h, 5h/2−6]` is refuted at `k = 6` (160) and again at
  `k = 7` (324 > 320), `THE_ONE_OPEN_PROBLEM_20260916.md` §3.

The refutation of `(TOE)` is the useful part: it is a **vanishing criterion**, which is exactly the
shape the missing theorem must have.

---

## 3. New: the criterion is sound but incomplete `[T]`

Harness Z3–Z5. Exhaustively at `h = 8` over every pair-free `S` and every `(Q,w)` with `Q ≤ m`
(that is `(TOE)`'s own range):

| `m` | cases | zero | in rectangle | **rectangle-but-nonzero** | max `v` (nonzero) |
|---|---|---|---|---|---|
| 4 | 17 920 | 0 | 0 | **0** | 8 |
| 5 | 44 800 | 512 | 256 | **0** | 10 |
| 6 | 64 512 | 896 | 768 | **0** | 15 |
| 7 | 50 176 | 0 | 0 | **0** | 12 |

Two readings, both new:

1. **The rectangle never lies** — it predicts no zero that is not one. Verified directly at its
   smallest in-range cell (`m = 5`, `μ = 1`, `w = 2`, `Q = 5`): all 128 pair-free lifts vanish.
2. **But it misses 384 zeros** — 256 at `m = 5`, 128 at `m = 6`; e.g. `V = \{0,1,2,4,6\}`, `μ = 1`,
   `Q = 5`, `w = 3`. **The vanishing locus is strictly larger than the one criterion anybody has
   written down.** That is an open half, and it is stated here as one.
3. **And no non-vanishing minor is ever deep.** Max `v` over every scan — `n = 8` exhaustive
   (`Q ≤ m`), `n = 16` exhaustive (`Q ≤ m`), `n = 8, 16` exhaustive for `Q ≤ 4` over all sizes — is
   4, 16, 15, against `3h = 12, 24, 24`. **Depth 3 has not appeared anywhere, for any `Q`, at any
   conductor.**

---

## 4. The conjecture

> ### (ZOS) — zero or shallow
> Let `n = 2h = 2^{k+1}` and `S ⊂ ℤ/n` be pair-free. Every minor of the pair-free DFT — equivalently
> every Schur value `s_λ(ζ^S)` — is
>
> **either `0`, for a purely combinatorial reason (parity imbalance of the fold),
> or shallow: `v(s_λ(ζ^S)) < 3h`, i.e. not divisible by `8`.**
>
> **No accidental vanishing, and no accidental near-vanishing.**

It is the exact quantitative upgrade of Lam–Leung: Lam–Leung says a sum of 2-power roots of unity
vanishes only when antipodally forced; (ZOS) says the same about the *minors*, and adds that
everything else stays shallow.

### What it carries

| input | how |
|---|---|
| **S1b = `(K1)`** | `λ = (1^j)` is `Q = 1`, where the criterion **provably cannot fire** (Z2, `[P]`): `Q = 1` forces `h−m+w ≤ 1` and `w ≥ μ+1 ≥ 1`, so `m ≥ h`, hence `m = h`, `w = 1`, `μ = 0`; but `m = h` means `V = ℤ/h`, which has `μ = h/2 > 0`. So the minor is nonzero. |
| **Crystalline depth** | the depth half at `Q = 1`: `8 ∤ e_j(T)` — §85(b)'s exact requirement, no slack |
| **S1c = `(TOE)`** | in its **repaired** form: not "no minor vanishes" (refuted) but "the vanishing is combinatorial" |
| **S2 = general lines** | general column sets **are** general `λ`; the codim-`(a−1)` linear sections are minors |

That is the entire `(S)` column over `ℚ̄`, plus crystalline's depth statement, from one sentence.

### What it does not carry — and why no single arithmetic conjecture could

- **The `(C)` column.** Over `ℚ̄` it is Lam–Leung and is already proved. At the named prime it is
  `(C𝔭)`: `\#(L ∩ [−2,2]^{128}) ≤ 2^{67}` — a **128-dimensional lattice count**, a different object
  in a different ring. No statement about `ℤ[ζ_{2^k}]` implies it. (It is landed on the attack side:
  `λ_1(L_{[0,83)}) > 14` certified, `≥ 2^{126.967} > 2^{126.857}`.)
- **S3 = `(K2)`/`(O3)`** — `THE_OCTAVE_CHAIN.md` §4.3 calls it "finite and decided, out of reach"
  (≈ `2^{84}` nodes). A conjecture cannot imply a computation.
- **S4** — bookkeeping: propagation, `s' ≠ 1` (FB3), `(O5)`, `(O6)`.
- **The protocol assert crystalline owes** — that S074's compile goes through verbatim at depth `k`
  (`notes/PRIZE_PROOF_O026_20260902.md:3796-3799`).

### A document conflict I am not resolving

§183(d) (`[D]`) says *"the named prime enters the chain in only one place: `(C𝔭)`"*.
`THE_OCTAVE_CHAIN.md` §4.3 lists **S1e = `(O2𝔭)`** and **S3 = `(K2)`** as separately open. These
disagree, and which is right changes how much (ZOS) buys. Flagged, not decided.

---

## 5. How to attack it, and how to kill it

**Attack.** The two halves are different in kind.
- *Vanishing half*: find the complete criterion. The rectangle is a `2`-quotient phenomenon — the
  fold splits by parity into `μ_h` and `ζμ_h` parts, and Schur functions on such a union factor
  through the 2-quotient of `λ`. The 384 missed zeros at `h = 8` are the data to fit.
- *Depth half*: §93(b) already proves order-three flips carry `8`, so **depth 3 is unreachable by
  flips** of a fixed fold, and §93(c) gives `γ ∉ W` ⟹ depth `≤ 2` for all `2^{|V|}` sections. Only
  the ground term `c_∅` is missing. That is two-bit `𝔽_2` linear algebra, per stratum.

**Kill.** One pair-free `S` and one `λ` with `8 | s_λ(ζ^S)` and `s_λ ≠ 0`. Look at `Q = 1` on
`V = ℤ/h ∖ \{0, h/2\}` for `k ≥ 8` (where every depth maximum sits), and at `Q` just below the
rectangle's lower edge `h−m+w`, where the minor is near-degenerate without being degenerate.

## Fence

§1's dictionary is `[P]` (§77, Jacobi–Trudi). §2's two refutations are `[X]` and cited at source.
§3 is `[T]`, exhaustive at `h = 4` and `h = 8` in the stated ranges. Z2 is `[P]`. (ZOS) is `[C]`,
and its vanishing half is not merely unproved but **not yet stated completely** (§3.2).

**The prize is not proved.**
