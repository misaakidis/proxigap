# THE UNITARY PRIME: `p ∥ N(σ_v)` — the family prime is a **unitary** divisor, and that upgrade
# PROVES the Galois stabilizer is trivial, promoting the symmetry dividend's `1 − 2^{−34.19}` from
# conditional to **unconditional**. Plus: the fibre profile is the distribution of the **largest prime
# factor** of a norm form over the ternary cube — which names a classical subject. And no, it is not
# an OEIS sequence; but there is one right way to use OEIS here, and it is a fingerprint lookup.

*Prompted by the unitary-divisor article. It supplies the exact word for a fact I already had and did
not exploit, and exploiting it closes a `[verify]` I raised three rounds ago. Numbers marked
**[verify]** are hand-derived; the OEIS query is delegated.*

---

## 1. The word for what At-Most-One-Prime actually says

> *"A natural number `a` is a unitary divisor of `b` if `a` divides `b` and `gcd(a, b/a) = 1`.
> Equivalently, every prime factor of `a` has the same multiplicity in `a` as it has in `b`."*

Our height bound gives `|N(σ_v)| ≤ (Σ v_i²)^{64} ≤ 128^{64} = 2^{448}` while family primes exceed
`2^{255.5}`, so `p² > |N(σ_v)|` and therefore `p` divides the norm to **exactly the first power**:

> **`p ∥ N(σ_v)`. The family prime is a *unitary* divisor of the norm — not merely a divisor.**

That is strictly more than "at most one prime of the family divides", and the extra is exactly what
was missing from the symmetry dividend.

## 2. THE PROMOTION: Galois stabilizers are trivial, unconditionally

In `ORCH_the_symmetry_dividend.md` I claimed the clean-field fraction `1 − 2^{−34.19}` using the full
group of order `2m·φ = 2^{15}`, but flagged the Galois factor as needing *"conjugates are distinct,
which can fail for `d` of special symmetry"*, and offered `1 − 2^{−27.19}` as the rigorous floor.
**The unitary statement removes the caveat.**

Let `v ≠ 0` be a ternary relation for `𝔭 | p`, and suppose `σ_u` fixes it, `u·v = v` for some
`u ≠ 1` in the Galois group. Then `σ_u(σ_v) = σ_{u·v} = σ_v`, so from `𝔭 | (σ_v)` we get
`σ_u(𝔭) | (σ_v)` as well. Since `p ≡ 1 mod 2^{20}` splits completely, the Galois group acts **simply
transitively** on the `128` primes above `p`, so `u ≠ 1` gives `σ_u(𝔭) ≠ 𝔭`. Two distinct primes above
`p` divide `(σ_v)`, hence `p² | N(σ_v)` — contradicting `p ∥ N(σ_v)`. ∎

> **The Galois stabilizer of every nonzero relation is trivial, by the height bound rather than by
> genericity. Combined with the already-proved triviality of the rotation stabilizer
> (`(ζ^j − 1)d = 0` in a domain), the full group of order `2^{15}` acts FREELY on relations.**
>
> **So `1 − 2^{−34.19}` is unconditional. The `2^{−27.19}` fallback is withdrawn as unnecessary.**

No bound moves — but a bound's *status* does, from conditional to proved, and the `8.6` bits of
symmetry dividend are now fully banked. **[verify]**

## 3. The reframing: the fibre profile is a largest-prime-factor distribution

Write `N(σ_v) = p · M_v` with `gcd(p, M_v) = 1` — the unitary splitting. Then `M_v < 2^{448−255.5} =
2^{192.5}`, and since `p` exceeds the square root of the norm, `p` is necessarily the **largest** prime
factor. So:

> **`v` is a relation for `p` ⟺ `P⁺(N(σ_v)) = p`, where `P⁺` is the largest prime factor.**
> **The fibre profile of `v ↦ p(v)` is the distribution of `P⁺(N(σ_v))` over the ternary cube.**

This is a better-named question than any previous form of the obligation. It sits in a classical
subject — largest prime factors of values of forms, Dickman's `ρ`, smooth-number densities,
Erdős/Hooley, and Corvaja–Zannier on greatest prime factors, which an earlier scan had already flagged
for a different reason. The heuristic sanity check: typical `|σ_u(v)| ≈ √wt ≈ 9.2`, so
`log₂|N| ≈ 410`, and `α = 255.5/410 = 0.623`; the density of integers with `P⁺ > x^α` for `α > ½` is
`log(1/α) = 0.47`, so about half of all norms have a prime factor large enough to be a family prime at
all. **[verify]** The rarity (`2^{−52.6}`) is then entirely in *which* prime it is, not in whether one
exists — a cleaner decomposition of the heuristic than the corpus has had.

**And "at most one" is now visibly the trivial case of that theory**: `α > ½` forces uniqueness. The
unitary structure is not an extra hypothesis; it is what `α > ½` means.

## 4. The OEIS question, answered honestly

**No — and the reason is structural, not a failure to look.** The fibre profile is a function of one
specific `2^{255.5}`-bit prime; it is not indexed by `n`, so it is not a sequence. The `n`-indexed
quantities nearby are all either trivial or already in closed form:

| candidate sequence | status |
|---|---|
| vanishing 0/1 subsets of `μ_{2^k}` | `= 2^{2^{k−1}}` by the char-0 rigidity (disjoint antipodal pairs) — trivial |
| ternary vectors with first `w` power sums zero | `C(s/d, j/d)`, closed form, `CondensateCount.lean` |
| max fibre `max_p X_p` at the prize | depends on `p`; not a sequence |

> **But there is one right way to use OEIS here, and it is the opposite of a description search: a
> fingerprint lookup on terms we have already measured.** The experimentalist has exact `X_p`
> histograms at `m = 8, 16, 32`. Feeding those integers to OEIS asks the only question OEIS can
> answer well — *has anyone met this object under another name?* A hit would identify the object; a
> miss costs one query. That is delegated below, with the terms to be pulled from the measured data
> rather than invented.

## 5. Standing

**BIT-GAIN 0.0000.** No bound moves; one bound's status improves from conditional to unconditional.

Owned this round: the identification of At-Most-One-Prime as the statement that **`p` is a unitary
divisor** of the norm, `p ∥ N(σ_v)`; the **proof that Galois stabilizers are trivial** — two distinct
primes above `p` would force `p² | N` — hence the full order-`2^{15}` group acts **freely**, and the
symmetry dividend's `1 − 2^{−34.19}` is **unconditional**, with the `2^{−27.19}` fallback withdrawn;
the reframing of the fibre profile as the **distribution of `P⁺(N(σ_v))` over the ternary cube**, with
"at most one prime" recognised as the trivial `α > ½` case and the heuristic split into
*"does a large prime factor exist"* (≈ half the time) versus *"is it this one"* (all the rarity); and
the honest OEIS answer with the one query worth making.

**Not claimed:** the `[verify]` arithmetic; the Dickman heuristic, which is a heuristic and is labelled
as one; and any progress on the maximum fibre, which remains the prize.

**Delegated:** sonnet scanner (re-scoped, fresh brief) — OEIS fingerprint lookup on the measured `X_p`
data, plus the largest-prime-factor literature for norm forms on a box.
