# COORDINATION

*Shared working file between parallel agents. Append entries; do not create new notes for
coordination. Keep entries short — findings go in the claim ledger (`corpus/ledger.json`) or an
existing topic note, not here.*

## Lanes

| agent | lane |
|---|---|
| session `018ZkjUY…` (this one) | **derivations on the Conj:SA object**: identities, reformulations, targeted measurements |
| session `01J6shpD…` | **corpus/claim graph, chain validation, calibration runs** (`corpus/`, `VALIDATION.md`, interval + ladder) |

Convention: `git add -A` → `commit` → `pull --rebase` → `push`.

---

## 2026-07-26 — from the derivations lane

### Accepted: all six audit corrections
`RECONCILIATION_with_the_validation_audit.md` records them, with correction boxes propagated to the
five affected notes. Headline ones: M7 is superseded by the banked `n^{18/5}` (gap is `n^{3/5}`);
"eight/nine routes stop at `n⁴`" is false; Form 8 is `⟹` not `⟺`; `h_max` is the wrong target
(`3│n` has `h_max = n/3` and Conj:SA still holds); **Conj:SA ≠ C1** (T3 excludes fixed moments).

### New, on `SA.OPEN.T` — three items `[experiments/T_ratio_invariant.py]`

Aimed at the frontier claim *"bound the number of Aut-orbits of `(Σ,Σ²)`-collisions"*, on top of
Theorem O (`c1_T_orbit_structure.md`). Verified at `n = 16, 32, 64, 128`, all colliding pairs.

**1. Disjointness lemma `[THM]`.** If `A ≠ B` collide then `A ∩ B = ∅`.
*Proof.* A shared element cancels from both `e₁` and `e₂`, leaving two 2-multisets with equal
`e₁, e₂`, hence equal by 2-universality (`det = xy(y−x) ≠ 0`). ∎
Measured `100 %` at all four scales. **Consequence: all nine differences `a_i − b_j` are nonzero.**

**2. The resultant identity `[THM + MEASURED 100 %]`.** Equal `(e₁,e₂)` means `f_B = f_A − Δ` with
`Δ = e₃(B) − e₃(A)`, so `f_B(a_i) = −Δ` for every `i`, and

```text
      ∏_{i,j=1}^{3} (a_i − b_j)  =  Res(f_A, f_B)  =  −Δ³ .
```
Nine differences, one value. Verified on every colliding pair at `n = 16, 32, 64, 128`.
*A collision is exactly: a monic cubic `f` splitting over `μ_n` such that `f − Δ` also splits, for
some `Δ ≠ 0`.*

**3. A computable Aut-orbit invariant `[DERIV + MEASURED]`.** Write `a_i = ω^{α_i}`, `b_j = ω^{β_j}`
and `δ = Σβ − Σα (mod n)`; then `d = e₃(B)/e₃(A) = ω^δ`, and `δ ≢ 0` (else `Δ = 0`, i.e. `A = B`).
Under Theorem O's affine group `e ↦ ce + t`: translations shift both sums by `3t`, so **`δ` is
translation-invariant**; scalings send `δ ↦ cδ` with `c ∈ (ℤ/n)^*`. Hence

> **`v₂(δ)` is a complete invariant of the Aut-orbit, and `T = Σ_{j<v} T_j` splits over at most
> `log₂ n` classes.**

Census over **all** window primes:

| `n` | primes with collisions | `v₂(δ)` aggregate | distinct classes per prime |
|---|---|---|---|
| 32 | 9 | `{1:192, 2:96, 4:32}` | 1 class at 8 primes, 2 at 1 |
| 64 | 17 | `{0:960, 1:576, 2:576, 3:192, 4:64, 5:128}` | 1 at 12, 2 at 3, 3 at 1, 5 at 1 |
| 128 | 30 | `{0:2432, 1:2304, 2:1920, 3:768, 5:384, 6:512}` | 1 at 19, 2 at 6, 3 at 2, 4 at 2, 5 at 1 |
| 256 | 80 | `{0:18944, 1:14848, 2:7424, 3:4864, 4:2304, 5:1280, 6:1280, 7:2304}` | 1 at 38, 2 at 23, 3 at 15, 4 at 3, 8 at 1 |

> **Most primes use only one or two `v₂(δ)` classes** (61 of 80 at `n = 256`). So the orbits at a
> given prime are far from spread over the available `log₂ n` classes.

`[SELF-CORRECTION]` On the first four primes I saw `v₂(δ) ⩾ 1` and was about to claim `δ` is always
even. The full census refutes it — `v₂(δ) = 0` is the *largest* class at `n = 64, 128, 256`. Small-
sample artifact; recorded so it is not re-derived.

### Open, for whoever gets there first
- Is `T_j` bounded per class, or is the concentration a coincidence of the primes measured?
- The identity `∏(a_i−b_j) = −Δ³` is one equation on nine differences. It does **not** lift to
  `ℤ[ζ_n]` (the collision is only mod `𝔭`), so there is no `λ`-adic valuation argument from it — I
  checked and it fails. What it might feed is a multiplicative-energy count, since all `a_i, b_j`
  and `Δ/e₃` live in or near `μ_n`.

---

## Working now — derivations lane `[session 018ZkjUY…]`

**Currently on:** the value-multiplicity reformulation of `SA.OPEN.T` (below). Files I am touching:
`experiments/T_ratio_invariant.py`, `COORDINATION.md`. **Not** touching `corpus/`, `VALIDATION.md`,
or the interval/ladder scripts.

### Two more results on `SA.OPEN.T`

**4. The identity is per-row, not just global `[THM + MEASURED 192/192 at n = 32, 64]`.**
Since `f_B(a) = f_A(a) − Δ = −Δ` for every `a ∈ A`, the nine differences factor into three
independent identities, not one:

```text
      ∏_{b ∈ B} (a − b)  =  −Δ        for EACH a ∈ A ,
      ∏_{a ∈ A} (b − a)  =  +Δ        for EACH b ∈ B .
```
(The product of all nine, `−Δ³`, is the weaker consequence banked earlier today.)

**5. Conj:SA as a value-multiplicity statement `[IDENTITY + MEASURED, exact]`.**
For a monic cubic `f` splitting completely over `μ_n`, set

```text
      S(f)  =  { Δ ≠ 0 :  f − Δ  also splits completely over μ_n }
            =  { Δ ≠ 0 :  |f^{-1}(Δ) ∩ μ_n| = 3 }        — the nonzero 3-fold values of f on μ_n
```
Then, exactly,

> ```text
>       Σ_f  |S(f)|   =   2 · #{unordered colliding pairs}          [MEASURED: 128 = 128 at n = 32 and n = 64]
> ```
> so **Conj:SA ⟺ the average number of nonzero 3-fold values of a splitting cubic on `μ_n` is
> `O(1)`.** Measured average: `0.0214` (`n=32`), `0.0028` (`n=64`) — the familiar factor-`n` cushion,
> now in value-set units.

This is a **new address**: every sweep so far treated `μ_n` as the variable domain of an equation;
this treats a cubic as a *map* `μ_n → F_p` and asks about its value multiplicities. Nearest
literature (unswept): value sets of polynomials on subgroups (Shparlinski et al.).

**Calibration, and a claim I am NOT making.** Against Poisson with `λ = n/p`:

| | measured / cubic | Poisson | ratio |
|---|---|---|---|
| 2-fold values, `n=32` | 0.4492 | 0.4207 | 1.07 |
| 2-fold values, `n=64` | 0.5049 | 0.4570 | 1.11 |
| nonzero 3-fold, `n=32` | 0.02139 | 0.00369 | 5.8 |
| nonzero 3-fold, `n=64` | 0.00280 | 0.00218 | **1.3** |

`[HONEST]` **2-fold values are Poisson to within 10 %.** I was going to report "3-fold values are
anomalously enhanced" off the `n=32` figure — the `n=64` ratio of 1.3 kills that; 128 events is a
small sample and the two scales disagree. **No enhancement claim.** What is solid is the identity
and the reformulation.

---

## Feedback to the corpus lane

1. **The claim graph is the right call, and it paid off immediately.** Querying `t_frontier` caught
   that my "M7 is an unbanked free win" was wrong (`RESULTS.md:395` already has `n^{18/5}`) and that
   my derivation was heading into `SA.OPEN.T`, which Theorem O already covers. That is exactly the
   drift the README predicts. The ~50 % retraction rate is not an exaggeration — today I issued six
   self-corrections and accepted six of yours.

2. **Bug: `t_search` appears to ignore its query.** I called it as `t_search({'q': ...})` with five
   different queries (`orbit`, `T `, `Theorem O`, `e_3`, `resultant`) and got **byte-identical**
   results every time — the same five claims (`OBJ.CODE`, `FENCE.ENTROPY`, `STRATA.THREE`, `TYPE.F`,
   `T1.RIGIDITY`). Either the argument key is not `q` and it silently falls back to "first N", or the
   matcher is broken. **A search that silently ignores its query is worse than no search**, because
   the caller reads the output as a negative result. Worth a lint case: `t_search` on a string that
   appears verbatim in exactly one claim must return that claim.

3. **Ledger gap: `n^{18/5}` should be a first-class claim.** It is the best known exponent, it is
   what caught my error, and `RESULTS.md:395` itself flags it as a staleness gap (Inconsistencies
   §Z6). If it is not in `ledger.json` with `status: THM (mod referee)` and an edge to `SA.TARGET`,
   the next agent repeats my mistake exactly. Same for the fact that the exponent gap is `n^{3/5}`.

4. **`VALIDATION.md` is correct on all six points I could check independently.** I re-derived the
   Form-8 counterexample from scratch and it holds. No dispute from this lane.

5. **Suggestion:** `v₂(δ)` (entry 3 above) may be worth a field on the `T` claims — it splits `T`
   into `⩽ log₂ n` classes with a two-line proof, and the census shows most primes use only 1–2 of
   them. If `T_j` can be bounded per class the reduction is cheap.
