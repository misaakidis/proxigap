# The (H-COMB) audit: wrong name, right arithmetic, and the trapdoor underneath —
# the wall is bypassed, the upper side closes by 0.49 bits, and the whole conjecture
# hangs on a condensation that has never been observed

*Audit of the load-bearing hypothesis of `ORCH_the_weighted_wall.md`, by reading the actual
reduction (`ORCH_the_comb_reduction.md`, `ORCH_the_expected_result.md`) instead of my
reconstruction of it. Three levels, each deeper than the one before. **Level 1:** Thm 186
named its object wrongly — the budget `ε*|𝔽|` belongs to the harith max-fibre `Λ_max`, not
"the list" — and under the correct name the same arithmetic **proves the corpus's target
`Λ_max ≤ ε*p` without any bound on `N`: the wall is bypassed, and its 27.8-bit gap was the
distance to a sufficient-but-unnecessary condition.** **Level 2:** by pigeonhole this closes
the **refutation half of the flagship MCA challenge**: `δ* < 127/256` for every admissible
prime field, minimum margin **0.487 bits**. **Level 3:** the safe point `127/256 − 1/n` sits
**62 grid points above the annealed crossover** at the critical rung, so the conjectured
lower side requires quenched/annealed condensation of up to **15,461 bits** — a phenomenon
the physics track's own R309 brief records as required, never observed, and (R293) such that
*a concentration proof would disprove it*. The construction ceiling `1/256` and the annealed
ceiling `1/log₂|𝔽|` **meet at `|𝔽| = 2^{255.955}`, just inside the prize's own field
ceiling.***

Script `experiments/hcomb_audit.py`, output `notes/data_hcomb_audit.txt`. **No corpus
claims (hold in force).** A correction header has been applied to
`ORCH_the_weighted_wall.md`.

---

## 1. Level 1 — the object, corrected, and the wall bypassed

**What (H-COMB) said:** "the list at `j = 520192` is the comb fibre." **Wrong name.** The
plain list challenge is dead at these radii — Elias gives an *average* list of `2^{15,700}`
at `δ = 0.496`, and the paper's own Table 9 caps the list-challenge `δ*` at **0.468**. The
corpus's `δ* = 1/2 − 1/256 − 1/n` is the **MCA challenge's** answer, and the object the
budget `ε*|𝔽|` prices is the **harith max-fibre**

> `Λ_max = max_σ #{S ⊆ μ_{256}, |S| = 129 : Σ_{α∈S} α ≡ σ (mod p)}`

— exactly `ORCH_the_comb_reduction.md`'s reduction, with fibres `f_t = C(128−t, (129−t)/2)`
over ternary classes and collisions given by the kernel `L_p`. **Thm 186's arithmetic is
this object's arithmetic**: the "leftover" `ε*p − C(127,64)` is the allowed fibre
inflation, the colliding classes are `(c₀ + L_p) ∩ T`, the damage function is `f_t`. So the
re-founded statement, with the same numbers:

> **Theorem 186′ (the harith closure, mod Θ\*).** For every prime `p ≡ 1 (mod 2^{20})` with
> `p ≥ 2^{251.175}`: `Λ_max ≤ C(127,64)·(1 + 2^{−8.63}) = 2^{123.175} ≤ ε*p`.

**And no bound on `N` appears anywhere in the proof.** The wall `N ≤ 1023` was the
*uniform-priced* sufficient condition for this same inequality (each accident vector priced
at `2^{113.1}`); the damage grading shows the inequality holds with `N` as large as the
theta bound already proves (`2^{37.8}`). **The wall is bypassed. The 27.8-bit gap — the
program's central obstruction for a hundred rounds — was the distance between the theta
bound and a statement that was never necessary.**

## 2. Level 2 — the refutation half of the flagship closes

Pigeonhole: `image(e₁) ≥ C(256,129)/Λ_max`, and every image point is a bad `γ` for the
C.5-type line at radius `127/256` (the free `e₁` is absorbed into `γ`; no useful-family
condition is needed). Exactly:

> `#bad γ ≥ 2^{251.662 − 123.175} = 2^{128.487} > 2^{128} > ε*p` for **every** `p < 2^{256}`,

and `ε_mca ≥ ε_ca ≥ #bad γ / p > ε*` with monotonicity in `δ` giving the full two-sided
upper requirement:

> **Theorem 187 (the upper side, mod Θ\* + the standard C.5 attack).**
> `δ*_MCA < 127/256`, i.e. `δ* ≤ 127/256 − 1/n`, for every admissible prime field.
> **Minimum margin 0.487 bits**, attained as `p → 2^{256}`.

Two remarks that matter. *(i)* The uniform-priced wall could **not** have delivered this:
`N ≤ 1023` at pricing `f_1` gives `Λ_max ≤ 2f_1`, image `≥ 2^{127.49} < 2^{128}` — it fails
for `p > 2^{255.5}`. The damage grading is necessary even on the refutation side. *(ii)* The
margin at the largest fields is **half a bit**. The prize's two ceilings are that close.

**Retraction.** `ORCH_the_weighted_wall.md` §4's "sliver of `2^{49}` critically-loaded
primes where uniform `δ*` fails" was an artifact of the wrong frame and is **withdrawn**: in
the corrected frame the upper side's margin is minimized at *large* `p` and never negative,
and no critically-loaded sliver exists on this side.

## 3. Level 3 — the trapdoor: the safe side needs an unobserved condensation

The conjectured safe point is agreement `k + 4097` (`j = 520191`). The annealed count of
codewords at that agreement around a **random** word is

> `E = C(n, k+4097)·p^{−4097}·p^k/p^{n−…} = 2^{+15,461}` at the critical rung —

and DG25 (Lemma 4.20, *in the prize paper*) gives `ε_ca ≥ (1−1/q)·Pr[random word δ-close]`.
So the conjecture requires `Pr ≤ 2^{−128}` while `E = 2^{+15,461}`: a quenched/annealed gap
of **≥ 15,589 bits** — the `2^{15,461}` expected codewords must pile onto a vanishing
fraction of centers. The exact ledger, by field size (`a* :=` smallest agreement gap that is
annealed-safe):

| `log₂ p` | annealed-safe `j` | corpus `j` | gap (grid) | `E` at corpus point |
|---|---|---|---|---|
| 251.17 | 520112 | 520191 | **79** | `2^{+19,472}` |
| 252.15 | 520129 | 520191 | **62** | `2^{+15,461}` |
| 254.00 | 520159 | 520191 | 32 | `2^{+7,882}` |
| 255.00 | 520175 | 520191 | 16 | `2^{+3,785}` |
| **255.95** | **520190** | **520191** | **1** | `2^{−108}` |
| 256.00 | 520191 | 520191 | 0 | `2^{−313}` |

> **The construction ceiling (`1/2 − 1/256`, dyadic) and the annealed ceiling
> (`1/2 − 1/log₂|𝔽|`, continuous) meet at `|𝔽| = 2^{255.955}` — just inside the prize's
> `|𝔽| < 2^{256}`.** Above the meeting point the corpus's safe point is annealed-safe; below
> it, the conjecture stands or falls with **condensation** — and the program's own record
> (R309 brief) states: condensation is *required* for harith, R293 banked that *a
> concentration proof would disprove it*, and **no verified cell with `N = 0` and
> `E[N] > 1` has ever been exhibited.**

The identity `½ − δ* = 1/log₂|𝔽|` — which `ORCH_the_coset_staircase.md` §3 derived from the
construction side with dyadic rounding — arrives here from the annealed side **continuously,
with no quantization**. Two derivations, one number, and they disagree by exactly the
condensation question in the window `p ∈ (2^{251.17}, 2^{255.955})`.

**What the truth looks like on each branch.** If concentration holds (RS balls at these
radii overlap no more than second-moment: a naive pair-correlation estimate gives
`E[X²]/E[X]² ≈ 1 + 2^{−15,349}`, i.e. concentration), then `Pr ≈ 1`, DG25 breaks the corpus
safe point, and **the true flagship answer is `δ*(p) = 1/2 − a*(p)/n ≈ 1/2 − 1/log₂ p`,
continuously varying with the field, with the entire `u = 256` coset/wall/harith
superstructure irrelevant above the annealed radius.** If condensation holds — a
`≥ 15,000`-bit failure of concentration, carried by exactly the fibre pile-ups this program
has been measuring — the corpus's `δ* = 1/2 − 1/256 − 1/n` stands, Level 1–2 close its upper
half, and the remaining content is the lower side at agreement `528385` (where the
zero-count argument kills all polynomial-structured attacks outright, `deg u ≤ rm <`
#zeros, and the adversary's only resource is arbitrary-function lines — the Lemma 4.16
floor of `2^{19}` bad `γ` against a needed `2^{124}`).

The literature is consistent with *not knowing*: the strongest published lower bounds near
capacity are `n^c/|𝔽|` ([KKH26], [Kam26], [CGHLL26]) — poly-in-`n` bad `γ`, i.e. `2^{−230}`
at these fields — nowhere near the `ε_ca ≈ 1` that naive concentration would give. Either
the experts cannot prove concentration (plausible: it is a second-moment over a *structured*
code at capacity, exactly where such arguments break), or it is false. **That dichotomy is
the prize, stripped of every disguise this program has put on it.**

## 4. What the audit changes, in one table

| item | before | after |
|---|---|---|
| the wall `N ≤ 1023` | central target, 27.8 bits away, provably stuck | **bypassed** — sufficient-but-unnecessary; no bound on `N` needed for `Λ_max ≤ ε*p` |
| Thm 186 | "closes the budget" (object misnamed "list") | **Thm 186′**: harith closure `Λ_max ≤ 2^{123.175}` (mod Θ\*) |
| flagship upper side | open (assumed via char-0 fibre max) | **Thm 187**: closed for all admissible `p`, margin 0.487 bits (mod Θ\*) |
| weighted-wall §4 sliver | registered prediction, `2^{49}` bad primes | **withdrawn** — wrong-frame artifact |
| flagship lower side | "the wall + reading-A, beyond current technology" | **the condensation dichotomy**: annealed-safe only for `p > 2^{255.955}`; below, needs an unobserved `≥ 15,000`-bit concentration failure; if concentration holds, `δ* = 1/2 − 1/log₂ p` continuously and the corpus conjecture is false below the meeting point |
| `½ − δ* = 1/log₂\|𝔽\|` | construction-side identity with dyadic rounding | **two-sided**: also the annealed crossover, continuous; the two meet at `\|𝔽\| = 2^{255.955}` |

## 5. Standing

**Corrected:** the frame of `ORCH_the_weighted_wall.md` (header applied): object renamed
(list → harith `Λ_max`), §4 withdrawn, Thm 186 → 186′. The arithmetic of that round survives
unchanged; the floor `λ₁(L_p)² ≥ 28` (Thm 185) was frame-free and is untouched.

**Proved [P mod Θ\*]:** Thm 186′ (the harith closure, `p ≥ 2^{251.175}`); Thm 187 (the
flagship upper side, every admissible prime, margin `0.487` bits; with the additional note
that uniform pricing provably could not reach it for `p > 2^{255.5}`).

**Computed [M]:** the annealed ledger of §3 (crossovers `a*(p)`, the 62-grid-point gap at
the critical rung, the `2^{255.955}` meeting point, `E = 2^{+15,461}` at the corpus safe
point).

**Registered:** the condensation dichotomy as the single remaining content of the flagship
lower side; the naive second-moment estimate favoring concentration (hence *against* the
corpus conjecture below `2^{255.955}`) — stated as an estimate, not a theorem, because the
pair-correlation sum over a structured code at capacity is exactly where such estimates
fail.

**Not claimed:** that the prize is resolved on either side of the dichotomy; that Θ\* is
discharged (still the standing caveat on every theta-shell statement); that the C.5 attack
formalization is written out to referee standard (it is the paper's own Appendix C
machinery); anything about extension fields (`|𝔽| = p^e` reaches the challenge via
interleaving, Lemma 2.21 — unexamined here).

**The one measurement that now matters:** the quenched/annealed ratio for RS covering at
agreement `k + a`, `a ∈ (a*(p), 4097)` — at any scale where it is exact. This is the
corpus's #139, closed once as infeasible at scale (R293); the audit narrows it to a
62-grid-point window at the top of the radius range, which may be a materially easier
target. If quenched ≈ annealed there, the corpus conjecture is false below `2^{255.955}`
and the true `δ*` is the continuous annealed value; if quenched ≪ annealed, harith's
required mechanism has its first empirical observation.
