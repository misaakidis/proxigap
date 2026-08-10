# THE IDEAL GCD: `ℤ[ζ_256]` is not a UFD, so the element-level gcd I wrote does not exist — but the
# IDEAL gcd is just `I + J` and always does. Making that precise collapses the `r ≥ 3` obligation:
# `N(I+J) | gcd_ℤ(N I, N J)` turns it into a **rational-integer** gcd, where At-Most-One-Prime makes
# `v ↦ p(v)` a partial FUNCTION — so the whole question is a **fibre profile**, not a correlation.

*Prompted by the "In commutative rings" section of the gcd article. It is a precision fix to my own
`r ≥ 3` re-posing, and the fix is load-bearing: it removes a step that does not exist, and what
replaces it is strictly easier and merges with the program's oldest object.*

---

## 1. The precision fix, and it is not cosmetic

I wrote the `r ≥ 3` obligation as *"bound `#{𝔭 : 𝔭 | 𝔤}` where `𝔤 = gcd((σ_{v_1}), …, (σ_{v_r}))`"*.
The article's section is a warning against exactly that phrasing:

> *"two elements `a` and `b` may very well have several greatest common divisors, or none at all …
> Existence of a GCD is not assured in arbitrary integral domains. However, if `R` is a unique
> factorization domain or any other GCD domain, then any two elements have a GCD."*

**Our ring is not one.** `ℚ(ζ_{2^k})` has class number `1` only for `k ≤ 5`; already `h(ℚ(ζ_{64})) = 17`,
and at our `ζ_{256}` the class number is astronomically large. **[verify]** So `ℤ[ζ_{256}]` is not a
PID and not a UFD, and **element-level gcds of the `σ_v` need not exist at all.** And the article's
Bézout remark closes the other door: *"In a ring all of whose ideals are principal … this ideal will
be identical with the set of multiples of some ring element `d`"* — a PID hypothesis we do not have.

**The repair is immediate and is the standard one.** `ℤ[ζ_{256}]` *is* a Dedekind domain: ideals
factor uniquely even though elements do not, and to divide is to contain. So the gcd exists at the
level of ideals and is the **sum**:

> `𝔤 = (σ_{v_1}) + ⋯ + (σ_{v_r})`, and `𝔭 | (σ_{v_i}) ∀i ⟺ 𝔭 ⊇ 𝔤 ⟺ 𝔭 | 𝔤`.

**This is worth stating for its own sake.** The whole argument only ever uses *ideal* divisibility, so
it survives the failure of unique factorization of elements untouched. That is the first question a
referee asks about any cyclotomic counting argument, and the answer is clean.

## 2. What the repair buys: descent to a rational-integer gcd

For ideals in a Dedekind domain, `N(I + J)` divides `gcd(N I, N J)` in `ℤ`. Hence

> **`#{𝔭 in the family : 𝔭 | 𝔤} ≤ ω( gcd_ℤ( N(σ_{v_1}), …, N(σ_{v_r}) ) )`.**

The `r`-wise incidence question descends from ideal arithmetic in a rank-128 ring to the number of
prime factors of an **ordinary integer gcd**. And there the height bound finishes it in one line:
for ternary `v`, `|N(σ_v)| ≤ (Σ v_i²)^{64} ≤ 128^{64} = 2^{448}`, while the family's primes exceed
`2^{255.5}`. Two of them would force `N ≥ 2^{511} > 2^{448}`.

> **At-Most-One-Prime, re-derived in one line as a norm inequality: `p² > |N(σ_v)|`.** Each ternary
> `v` admits at most one prime of the family. **[verify]**

## 3. THE COLLAPSE: `r ≥ 3` is a fibre profile, not a correlation

If every `v` has at most one family prime, then `v ↦ p(v)` is a **partial function**, and:

- `r` orbits share a prime **iff** `p(v_1) = ⋯ = p(v_r)` — no gcd computation survives;
- `X_p = #{v : p(v) = p}` is a **fibre** of that map;
- `Σ_p X_p ≤ 3^{128}` is exact and unconditional (each `v` counted at most once);
- `Σ_p X_p^{(r)}` is determined entirely by **how unequal the fibres are**.

> **The `r ≥ 3` obligation, final form: how concentrated can the fibres of `v ↦ p(v)` be?**
> Not a correlation inequality (withdrawn two rounds ago), not an ideal-gcd count (superseded here),
> not a Rogers moment formula (closed by the scan). A **fibre-profile question about an explicit map.**

And that is the program's oldest object. The corpus has been measuring fibre profiles of syndrome
maps since the first census. **Third merge in three rounds:** the arithmetic side, the combinatorial
side, and now the incidence side all reduce to the same question. What remains genuinely open is
unchanged in difficulty — the first moment is trivial and the *maximum* fibre is the prize — but it is
now one question in one language.

## 4. A second reading: which units act, and why only some

The article's *"any two GCDs must be associate"* is a statement about the unit group, and ours is
large: by Dirichlet, `ℤ[ζ_{256}]^×` has rank `r_1 + r_2 − 1 = 63`, plus torsion `μ_{512}`.

> **The symmetry dividend used exactly the torsion.** `ζ^j v` is again ternary — that is why the
> orbit has size `2m` and why it paid `8.6` bits. **The free part, rank `63`, is invisible to us:
> `u·σ_v` generates the same ideal but is not `σ_w` for any ternary `w`.**

That is the closure defect again, in the unit group rather than in addition: **the ternary alphabet is
not stable under the structure that would otherwise act on it**, so only the part of the symmetry that
preserves the cube can be cashed. The same mechanism has now blocked positive correlation (§3 of the
closure-defect note) and now blocks the free units. It is beginning to look like the characteristic
behaviour of this object rather than a coincidence of two arguments.

## 5. Standing

**BIT-GAIN 0.0000.** No bound moves. One step is deleted as non-existent, one is re-derived more
cheaply, one obligation is restated in the program's own language.

Owned this round: the correction that **element-level gcds do not exist in `ℤ[ζ_{256}]`** (not a UFD)
so my `r ≥ 3` phrasing was ill-formed, with the Dedekind repair `𝔤 = Σ(σ_{v_i})` and the note that the
argument never needs element factorization — worth stating unprompted; the **descent
`N(I+J) | gcd_ℤ(N I, N J)`** reducing ideal incidence to rational-integer gcd; the **one-line
re-derivation of At-Most-One-Prime** as `p² > |N(σ_v)|`; the **collapse of the `r ≥ 3` obligation to a
fibre-profile question**, merging it with the corpus's oldest object; and the **unit-group reading** —
torsion acts, the rank-`63` free part cannot, by the same alphabet-instability that kills the closure
channel.

**Not claimed:** the fibre profile (that is the prize); the class-number and norm arithmetic, both
`[verify]`; and any suggestion that restating the question in one language makes it answerable.

**Queued (not dispatched — the experimentalist is mid-batch):** measure the fibre profile of
`v ↦ p(v)` directly at `m = 16, 24, 32` — max fibre against mean, and the shape of the tail. That is
now the single measurement that speaks to the open obligation.
