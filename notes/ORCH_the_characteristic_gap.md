# THE CHARACTERISTIC GAP: I was wrong twice about Lam–Leung, and the theorem I called "the missing
# critical path" is **already proved and machine-checked in our own repo** — in characteristic zero.
# `Condensate.lean` is char-free; `Converse.lean` needs `CharZero`. So step (ii) is not missing, it is
# **FALSE in characteristic `p`** — and its failure IS the sporadic. The higher-order-MDS frame gives a
# better statement of the existing problem, not a new route. Correcting my own last note.

*My adjudication of the scanner's Lam–Leung report. It corrected me twice and surfaced a file in this
repository that changes what the previous note should have said. I checked the Lean at source before
writing. This round is mostly retraction, and the retraction is the useful part.*

---

## 1. Two corrections to me, both accepted

**(a) I had the wrong section of Lam–Leung, and I propagated it from an earlier scan without
checking.** The paper's own text: *"Our work is divided into three cases, depending on whether
`gcd(p−1,m)` is 1, 2, or bigger. The estimates on `n₀` differ from case to case, and are given
respectively in (5.6), (4.1), and (3.1)–(3.3)."* Respectively — so **`gcd = 1` is §5.6**, and the
"bigger" case, which is ours (`p ≡ 1 mod 2^{20}` gives `gcd = m`), is **§3**. Theorem 5.6 even opens
*"Assume that `gcd(p−1,m) = 1`"*, the exact negation of our hypothesis. Two of my notes say otherwise
and are wrong on this point.

**(b) Worse: it is the wrong *kind* of theorem.** Lam–Leung's `W_p(m)` is a **weight set** — which
*sizes* `n` admit *some* vanishing sum, repeats allowed. Our step (ii) is a **structure/classification**
question: does *every* relation decompose into cosets? Those are different theorems in the same
lineage. **"Specialize Lam–Leung §5.6" was wrong twice over**, and no amount of scanning that section
would have helped.

**(c) And one place where I will not accept the scanner's reassurance.** It reports that the classical
rigidity is stated for 0/1 subsets, *"so your step is not automatically harder than the classical case
… contrary to the coordinator's worry."* That answers about the corpus's older object (subsets
`M ⊂ μ_s`). **My object in the previous note was different** — column dependencies with *arbitrary*
field coefficients `λ_a`. The nonnegativity worry stands for the object I actually raised; the scanner
was answering a question I had phrased loosely. My fault, and the gap is real on that axis.

## 2. THE FIND: the theorem is in this repository, machine-checked

`Proxigap/Converse.lean`, verified by reading it:

```
theorem converse (hζ : IsPrimitiveRoot ζ (2^(T+u))) (hM : ∀ a ∈ M, a^(2^(T+u)) = 1)
    (hminimal : 2^T ≤ 2*w) (hsums : ∀ i, 1 ≤ i → i ≤ w → ∑ a ∈ M, a^i = 0) :
    ∀ a ∈ M, ζ^(2^u) * a ∈ M
```

*If the first `w` power sums of `M ⊆ μ_{2^V}` vanish, then `M` is `μ_{2^T}`-invariant.* With
`Condensate.lean` (invariant ⟹ `E_w = 0`) and `CondensateCount.lean` (there are `C(s/d, j/d)` such
subsets), this makes **`X(0) = C(s/d₀, j/d₀)` an equality, not a lower bound.**

> **That is exactly step (ii) of last note's plan — "every relation is comb-generated" — and it has
> been proved and formalized here all along. We did not know it was the higher-order-MDS statement.**

**But now read the type signatures, which is the whole point:**

| module | content | hypothesis |
|---|---|---|
| `Condensate.lean` | invariant ⟹ `E_w = 0` — **the construction** | `[Field F]` — **any characteristic** |
| `CondensateCount.lean` | the count `C(s/d, j/d)` | combinatorial |
| `Converse.lean` | `E_w = 0` ⟹ invariant — **the exactness** | `[Field K] [CharZero K]` |

> **The lower bound is characteristic-free. The matching upper bound is characteristic-zero only.**

And the module's own docstring records the sharpness: *"This is a 2-power statement and cannot be
improved. The converse is false for general `s`: it holds iff `s` is a prime power or squarefree with
two primes."* Our `s = 2^{20}` is a prime power, so on the *domain* axis we are in the good case.

## 3. THE CORRECTION TO MY OWN LAST NOTE: step (ii) is not missing, it is false

Our field has characteristic `p` with `p ≡ 1 mod 2^{20}`, so `μ_{2^{20}} ⊂ 𝔽_p^×`: **the roots of
unity are ordinary field elements, and a "vanishing sum of roots of unity" is just a sum in `𝔽_p` that
happens to be `0`.** There is no archimedean rigidity left to exploit — the `CharZero` hypothesis in
`Converse.lean` is not a formalization convenience, it is the mathematics.

> **Step (ii) cannot be proved, because in characteristic `p` it is false. And its failures are exactly
> what this program has been calling sporadics for months: a char-`p` vanishing relation that is not
> comb-generated.**

So my previous note oversold. **The higher-order-MDS frame did not hand the program a new critical
path; it handed it a better statement of the path it was already on.** Corrected reading:

> **In characteristic zero we have already proved — and machine-checked — that comb-generated lists
> are ALL the lists, so `Λ = C(s/d₀, j/d₀)` exactly. The entire prize is the characteristic-zero →
> characteristic-`p` transition, and the sporadics are precisely the char-`p` failure of
> `Converse.lean`.**

That is the clearest statement of where this program stands that I have been able to write, and it is
consistent with everything measured: sporadics are rare (`2^{−52.6}` per prime), the construction
survives into char `p` (because `Condensate.lean` needs no `CharZero`), and only the exactness is lost.

**What survives from the last note, unaffected:** the identification `L = u/2 − 1`; Roth's integer
bound giving `τ ≤ 520192` exactly at `L = 127`, with `520193` the first radius forcing `L ≥ 128`; the
non-existence of any upper bound in the literature; and the mechanism derivation (intersections →
dependencies → dual codewords → combs). **What is withdrawn:** "one critical path", "a single named
theorem whose proof would close the prize", and the Lam–Leung §5.6 target in both its wrong forms.

## 4. What is genuinely gained, stated without inflation

1. **Our condensate trio is a higher-order-MDS theorem for `μ_{2^v}`, in char 0** — an exact
   determination of the list at every dyadic radius. Nobody in that literature has treated a
   structured domain (the scanner confirmed the silence twice). **That is publishable on its own**, and
   it is the "generic" side of the comparison the prize needs.
2. **The remaining obligation is sharply localized**: bound the char-`p` failure of a theorem we have
   proved in char `0`. Not "bound `Λ`" — bound the *deficit* between char `p` and char `0`.
3. **The coefficient axis is a real second gap** (arbitrary `λ_a` vs 0/1 subsets), now named rather
   than assumed away.

## 5. A process note I am recording against myself

I propagated the `§5.6` error from one scan into two notes without checking the hypothesis line of the
theorem I was citing — the negation of our own standing assumption, visible in its first sentence. And
the theorem I called missing was in our repository. **Before naming any target as the critical path, I
will grep the repo and read the type signature first.** The scanner also answered four stale tasks
from an older assignment this round, which suggests its context needs resetting; I will re-scope it
rather than keep appending.

## 6. Standing

**BIT-GAIN 0.0000.** No bound moves. One note is corrected, one target is withdrawn, one theorem is
relocated from "missing" to "proved here, in the wrong characteristic".

Owned this round: acceptance of both Lam–Leung corrections (wrong section, wrong kind of theorem) and
the refusal of the one reassurance that addressed a different object than mine; the **location of
`Converse.lean`** and the reading of the three modules' type signatures, giving the sharp split —
**construction characteristic-free, exactness characteristic-zero**; the **correction of my own last
note**, replacing "one missing theorem" with "a theorem that is false in char `p`, whose failures are
the sporadics"; the resulting clean statement of the program's position; and the process rule in §5.

**Not claimed:** any bound; that the char-0 result transfers; or that localizing the obligation makes
it easier. It does not — it makes it *nameable*, which is a smaller thing than I claimed yesterday.
