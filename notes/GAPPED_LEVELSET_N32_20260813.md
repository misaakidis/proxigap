# THE GAPPED-LEVEL-SET TEST AT n = 32 — refuted, and the independence law refined
**2026-08-13.** Executes the registered test from `GAPSHAPE` §6.1. Code
`experiments/gapped_levelset_n32_20260813.py`, data `notes/data_gapped_levelset_n32.txt`.
HANDOFF untouched per instruction.

> **Verdict: the gapped-level-set observation is REFUTED — it was an artifact of my own
> baseline.** Against an assumption-free null the "gapped" shapes turn out to be precisely the
> ones sitting at `corr = 1.00`, and the apparent 16× / 32× / 106× effect inverts to
> 0.10× / 0.06× / 0.03×. What the test *did* produce is a sharper statement of the
> level-independence law, a new exact tool, and an exact identity for where independence fails.

---

## 1. Two validations before any claim

- **char-0 tree DP.** Level-`t` symmetry of `v_t` says: writing positions as residues mod `2^d`
  (a binary tree of depth `b`), every node at **depth `d = b−1−t`** splits its count evenly. So
  with `D = {b−1−t : t ∈ T}`, `f_b(0)=f_b(1)=1`, `f_d(c) = Σ_{c₁+c₂=c} f_{d+1}(c₁)f_{d+1}(c₂)`
  off `D`, `f_d(2c') = f_{d+1}(c')²` on `D`, and `char0 = Σ_c f_0(c)`. **Reproduces all six
  exhaustive `n = 16` values** (256, 16, 36, 70, 1296, 4900). This is a new exact tool: char-0
  counts for *arbitrary* level sets at any `n`.
- **MITM.** Reproduces the earlier tower census exactly: `N({1}) = 406 783` and
  `N({1,2}) = 383` at `n = 32, p = 12289`.

## 2. Why the original observation was an artifact

The old baseline was `(2^n − char0)/p^{|K|}` — it assumes **every** condition costs a factor `p`.
The measured single-frequency marginals say otherwise (`p = 97`, `1/p = 0.01031`):

| level `t` | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| `N({2^t})/2^n` | 0.01031 | 0.01031 | 0.01070 | **0.03857** | **0.13995** |

Levels 0 and 1 sit at exactly `1/p` — purely arithmetic. Levels 3 and 4 sit at exactly
`char0({t})/2^n` (`165 636 900/2^32 = 0.038565`, `C(32,16)/2^32 = 0.139950`) — **zero accidentals,
purely combinatorial**. A deep-level condition costs a *density*, not a factor `p`, and
`char0({t})/2^n ≫ 1/p`. So the old baseline under-predicts by orders of magnitude for exactly the
shapes containing a deep level — and those are exactly the "gapped" ones, since a gapped level set
at `n = 32` must reach a deep level.

**The assumption-free null** is the level-independence law (`FLATWEIGHT` §2) evaluated with the
*measured* marginals: `corr := N(K)·(2^n)^{|K|−1} / ∏_{k∈K} N({k})`, which should be 1.

| `T` | gap? | old acc/annealed | **corr** |
|---|---|---|---|
| (0,1) | – | 1.000 | **1.0000** |
| (0,2) | YES | 1.034 | **0.9994** |
| (0,3) | YES | 3.728 | **0.9994** |
| (0,4) | YES | 13.547 | **1.0000** |
| (1,3) | YES | 3.347 | **1.0149** |
| (1,4) | YES | 12.924 | **1.0179** |

| aggregate (`p` = 97 / 193 / 641) | gapped vs consecutive |
|---|---|
| old baseline | 15.9× / 31.5× / 106.0× |
| independence null | **0.10× / 0.06× / 0.03×** |

The `|K| = 3` check agrees: gapped mean `corr` 1.46 against consecutive 2.49 — again no gapped
excess. **There is no gapped-level-set phenomenon.**

## 3. What is actually there: the refined independence law

> **Level independence holds across levels for *arithmetic* conditions, and fails in exactly two
> ways — both predicted by Theorem T.**
>
> - **Same level.** Two conditions at level `t` constrain the *same* difference vector `d_t`, so
>   they are not independent. Measured `corr` at `p = 97`: **1.16, 3.83, 48.85, 25.93** for
>   `t = 0,1,2,3` — growing with depth as the level's object shrinks and becomes char-0 forced.
> - **Two char-0-dominated levels.** `(2,3) ↦ 1.91`, `(3,4) ↦ 1.94`: the correlation here is
>   between *combinatorial* tree-splitting events, which are genuinely dependent, not between
>   arithmetic ones.
>
> Everywhere else — at least one genuinely arithmetic condition, all conditions at distinct
> levels — `corr = 1.00 ± 0.02` across three primes and both `|K| = 2, 3`.

**An exact identity falls out.** Once level `t` is fully char-0 forced, a single level-`t`
condition has `N({k}) = char0({t})`, so for two conditions at that level
`corr = 2^n/char0({t})` — *purely combinatorial and independent of `p`*. Measured: level 3 gives
**25.93 at both `p = 97` and `p = 641`**, and `2^32/165 636 900 = 25.93` on the nose.

**Why this matters for the program.** The graded product formula (`FLATWEIGHT` §4) is a statement
about the **arithmetic factors only**. The char-0 part does not factorize and must be counted
exactly — which the §1 tree DP now does for any level set. The prize's interval has
`c_t ≈ h/2^{t+1} ≫ 1` conditions *per level*, so it is dominated by the same-level regime where
independence provably fails; the cross-level factorization we verified is the *easy* direction.
That is a genuine narrowing of what the product formula can be asked to do.

## 4. Corrections recorded

1. **The registered observation is withdrawn.** `GAPSHAPE` §5 flagged it as "a hypothesis, not a
   finding" on counts of 0/32/128; at `n = 32` with counts of `10^5–10^8` it is refuted. The
   cause was my baseline, not the data.
2. My pre-registration for *this* run said I expected the ratios to "track the deepest level
   present, not the gappiness". That was half right — the deepest level is what drives the old
   ratio, but only because the deepest level's marginal is char-0, which was not the reason I
   gave.

## 5. Registered next

1. **Same-level correlation is the real object.** Measure `corr` for `c_t = 2, 3, 4, …` conditions
   at a single level as a function of `t` and `p` — that is the factor the product formula needs
   and the only one that does not trivially factorize.
2. The tree DP makes `char0(T)` cheap at any `n`; use it to get the exact char-0 term at prize
   scale for the interval's level set (it is `2^{n/2^r}`, but the DP gives the graded refinement
   for truncated level sets).

**Fences.** Both validations are exact. All `N(K)` are exact MITM counts including `A = ∅`. The
independence measurements are `|K| = 2` over 14 profile classes × 3 primes (≤ 4 shapes per class)
plus 15 focused `|K| = 3` shapes at one prime; `corr = 1.00 ± 0.02` is an empirical statement at
`n = 32`, not a theorem, and `n = 32` has only 5 levels so "deep" here means `t ≥ 3`. The exact
identity `corr = 2^n/char0({t})` for fully-forced levels is proved and verified at two primes.
The strip is untouched. HANDOFF untouched.
