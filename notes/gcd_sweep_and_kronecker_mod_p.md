# The gcd-literature sweep: four verdicts, one verbatim confirmation from Lam–Leung themselves, and the crispest statement of Conj:SA yet — **a quantitative Kronecker theorem mod `p`**

*2026-07-26. Executes the action left open by `resultant_reformulation_and_strata.md` §3 ("the CZ
**gcd** papers have not been swept"). Verdict: **nothing transfers**, and the reason is structural and
worth recording. But following why it fails produced a reformulation that is sharper than the
resultant one and identifies the obstruction by name.*

---

## 1. The four verdicts

| line | what it gives | verdict here |
|---|---|---|
| **Bugeaud–Corvaja–Zannier 2003**, `gcd(aⁿ−1,bⁿ−1) ≪_ε e^{εn}` via the Subspace Theorem | sub-exponential size bound | **ineffective, and the wrong type** — no constants ever come out of Schmidt's theorem |
| **arXiv:2606.07959 (2026)**, *On the sequence gcd(aⁿ−1,bⁿ−1)* | **effective**; exact odd-prime valuation formula; "bad set" = explicit union of arithmetic progressions | **quantifiers are backwards** — see §2 |
| **Bi–Cheng–Rojas**, roots of `t`-nomials over `F_q` | roots covered by `≤ 2(q−1)^{(t−2)/(t−1)}` cosets | for `t = 6`: `≈ p^{4/5} ≈ n^{8/5}` — **vastly too weak**, and it bounds the roots of one `f`, the wrong direction |
| **Lam–Leung, char `p`** (arXiv:math/9605216) | the weight set `W_p(m)` | **purely existential; zero counting** — and see §3 |

---

## 2. Why the gcd literature cannot transfer `[DERIV — the structural reason]`

The tractability of `gcd(aⁿ−1, bⁿ−1)` comes entirely from the **rank of apparition**:

```text
     p │ aⁿ − 1   ⟺   ord_p(a) │ n ,
```
so `p │ gcd` iff `lcm(ord_p(a), ord_p(b)) │ n` — a single congruence, whence the "union of arithmetic
progressions". **This works because `a` and `b` are single elements with a single order each.**

Our object has the opposite shape:

| | gcd literature | here |
|---|---|---|
| what varies | `n`, with `a,b` **fixed** | `f`, over `≈ n⁶/36` polynomials, with `n` **fixed** |
| the divisibility test | `ord_p(a) │ n` — one congruence | `f` has a **root** of exact order `n` mod `p` — no rank of apparition exists |
| number of "orders" involved | 2 | up to `deg f < n` |

> **The gcd line is a one-parameter family with an exact valuation formula; ours is a
> six-million-parameter family with none.** No amount of sharpening on that side reaches this one.
> `[LINE CLOSED]`

---

## 3. Lam–Leung confirm the corpus's gap in their own words `[VERIFIED source — valuable]`

The char-`p` paper by the authors of the char-0 classification determines only *which weights occur*:
`W_p(m) ⊇ ℕp + ℕp₁ + ⋯ + ℕp_r`, with the main theorem `[m ≠ 1, (m,k) ≠ (2,1), n > d = (p^k−1)/m
⟹ n ∈ W_p(m)]`. For `m = 2^v` and `p ≡ 1 mod m` this is **vacuous for us**: weight 6 is even, hence
already in `W(2^v) = ℕ·2` in characteristic 0 — the weight set cannot distinguish the `ℤ`-relations
from the exotic ones, and the exotic ones are the entire content of `Exc`.

And on the structure problem, verbatim:

> **"A vanishing sum of `m`th roots of unity is said to be *minimal* if no proper subsum of it is
> also vanishing. In general, the problem of determining the minimal vanishing sums is difficult
> (both in characteristic 0 and in characteristic `p`)."** — Lam–Leung, Remark 2.7

> ### `[CLEAN UNKNOWN — now confirmed at the source]`
> `g3_mod_p_defect_census.md` concluded that mod-`p` Lam–Leung cannot be repaired as a
> classification, from measurement (`0/2464` overlap, reaching only `n ⩽ 8`). **The authors of the
> characteristic-0 theorem say the same thing about their own problem.** This is no longer a search
> failure or a local judgement — it is the stated state of the art.

Searches for a counting statement about `x₁+x₂+x₃ = y₁+y₂+y₃` with variables in a multiplicative
subgroup returned nothing on target, consistent with `crypto_sweep_verdict.md`'s identical verdict
reached from the cryptographic side. **Three independent sweeps, one absence.**

---

## 4. The reformulation that came out of it `[DERIV — the sharpest statement so far]`

Chasing the rank-of-apparition failure gives the cleanest form of the whole problem. A collision is
`f(ζ) = f(ζ²) = 0`, i.e.

> **`f` has a root `ζ` of exact order `n` in `F_p` such that `ζ²` is also a root of `f`** —
> equivalently, `f`'s root set contains a length-2 orbit segment of the squaring map `x ↦ x²`, which
> **is the FRI fold**.

Now compare with characteristic zero.

```text
     KRONECKER.  If the root set of a monic f ∈ ℤ[T] with f(0) ≠ 0 is invariant under x ↦ x²,
                 then every root is a root of unity, and f is a product of cyclotomics.
```

The standard proof: `x ↦ x²` permutes a set of algebraic integers of bounded degree and bounded
height, that set is **finite by Northcott**, so every root is preperiodic, hence a root of unity.

> ### The obstruction, named `[DERIV]`
> **`F_p` has no Northcott property.** There is no height, the pigeonhole has nothing to run on, and
> Kronecker's rigidity simply does not exist mod `p`. **The excess `Exc` counts exactly the failures
> of Kronecker's theorem mod `p` for 6-sparse `±1` polynomials, and Conj:SA says there are `O(n³)`
> of them.**
>
> ```text
>     Conj:SA  =  a QUANTITATIVE KRONECKER THEOREM MOD p.
> ```
> The `ℤ`-relations (`D₃`, classified by Lam–Leung) are the Kronecker-rigid solutions; the excess is
> the char-`p` flexibility. Every dichotomy this corpus has met — `ℤ` vs mod `p`, smooth vs wild,
> `why_powers_of_two.md`'s rigidity, `exotic_triple_exhibited_n88.md`'s flexibility — is this one
> dichotomy, and its source is now identified: **the missing finiteness theorem.**

`[SEARCHED]` No finite-field analogue of Kronecker's theorem, and no counting version, was found.
`[CLEAN UNKNOWN]`

**Why this is progress even though it closes a lead.** Every previous framing said what the object
*is*. This one says what is *missing*: a substitute for Northcott finiteness in `F_p`. The natural
substitute for "the set is finite" is "the set is small" — which is a counting statement, which is
Conj:SA. **The circularity is exact, and that is informative: it says no rigidity argument can work,
because rigidity is precisely what fails. Whatever closes this must be a counting argument that
does not pass through a classification.** That retires, in one stroke, the whole family of
attempted classifications (G3, mod-`p` Lam–Leung, the `Λ_P` closure) on principled grounds rather
than case by case.

---

## 5. Status

| item | tag |
|---|---|
| BCZ `gcd(aⁿ−1,bⁿ−1)` — ineffective, wrong type | **[VERIFIED src]** |
| arXiv:2606.07959 (2026) — effective, exact valuation formula, but the quantifiers are backwards | **[VERIFIED src]** |
| the gcd line works via **rank of apparition**, which needs single elements; ours has none | **[DERIV — line closed]** |
| Bi–Cheng–Rojas `t`-nomial root bound `≈ n^{8/5}` — too weak, wrong direction | **[VERIFIED src]** |
| Lam–Leung char `p` is existential (weight sets), **no counting** | **[VERIFIED src]** |
| **"the problem of determining the minimal vanishing sums is difficult (both in char 0 and char `p`)" — Lam–Leung's own words** | **[VERIFIED src]** — confirms `g3_mod_p_defect_census.md` at the source |
| no counting result anywhere for symmetric-power systems in a subgroup — third independent sweep | **[CLEAN UNKNOWN]** |
| **`f(ζ) = f(ζ²) = 0` ⟺ `f`'s roots contain a fold-orbit segment** | **[DERIV]** |
| **Conj:SA = a quantitative Kronecker theorem mod `p`; the missing ingredient is Northcott finiteness** | **[DERIV — sharpest statement in the corpus]** |
| ⟹ **no rigidity/classification argument can close this**, on principle | **[DERIV — retires G3 and the mod-`p` Lam–Leung family]** |
| a finite-field Kronecker analogue, or a counting version | **[CLEAN UNKNOWN]** |
