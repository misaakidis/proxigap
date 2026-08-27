# PRIZE ROUND 583 — THE HORIZON IS RIGID AT EVERY INDEX, every conductor: the constant coefficient of `e_j` has parity `N(h,j)` = #{`j`-subsets of `ℤ/h` summing to 0}, the NEGATION involution reduces that to `C(h/2−1, ⌊j/2⌋)`, and `h/2−1 = 2^{k−1}−1` is ALL ONES so Lucas makes every one of them odd. Symbolic, no computation. Generalises R582 (index 3) to all `j`

**2026-08-27. Horizon route, R573–R582 continued; the general mechanism, asked for and found.**
R582 closed index 3 at the horizon by a parity count specific to triples. That count turns out to be
one instance of a single statement, and the statement has a three-line symbolic proof with no
enumeration in it. The horizon corner is now closed outright. Verification (confirmatory only —
the proof is symbolic): `experiments/r583_all_indices.py`, `r583_mechanism.py`.

---

## 1. The parity of the constant coefficient `[P]`

At the horizon a configuration is a sign word, `z_c = ε_c ζ^c`, `c < h` (R579 §4). Write
`e_j(U) = Σ_{|A|=j} ε_A·ζ^{S_A}` with `S_A = Σ_{a∈A}a`, and reduce with `ζ^{s+h} = −ζ^s`.

A subset reaches the **constant coordinate** exactly when `S_A ≡ 0 (mod n)` (sign `+`) or
`S_A ≡ h (mod n)` (sign `−`) — together, exactly when `S_A ≡ 0 (mod h)`. Each contributes `±1`, so

> ### the constant coefficient has parity `N(h,j) := #\{A ⊆ ℤ/h : |A| = j, ΣA ≡ 0 \bmod h\}` — **the same for all `2^h` sign words.** The configuration disappears; only a count remains.

That is the whole reduction, and it is why the signs — which defeated depths, defects, matchings,
potentials and B172 across this arc — are powerless here: they enter only as `±1` summands, and
`±1` cannot change a parity.

## 2. THE THEOREM `[P; symbolic]`

> ### For `h = 2^k` and `0 ≤ j ≤ h−1`, **`N(h,j)` is odd.**

**Proof.** *Negation is an involution on the set counted.* `A ↦ −A` preserves size and negates the
sum, so it preserves `ΣA ≡ 0`; hence `N(h,j) ≡ #\{A : −A = A\} \pmod 2`.

*The fixed subsets.* `a = −a` iff `2a ≡ 0`, i.e. `a ∈ \{0, h/2\}`; every other element pairs with its
negative, giving `h/2 − 1` pairs. So a fixed `A` is a union of pairs together with possibly `0` and
possibly `h/2`.

*The sum condition.* Each pair contributes `a + (−a) = 0`, `0` contributes `0`, and `h/2`
contributes `h/2`. So `ΣA ≡ (h/2)·[h/2 ∈ A]`, and since `h/2 ≢ 0 \pmod h` the condition forces
`h/2 ∉ A`.

*The size condition.* Then `|A| = 2p + [0 ∈ A]`, so `0 ∈ A` iff `j` is odd and `p = ⌊j/2⌋`. Hence

> ### `#\{fixed A of size j\} = C(h/2 − 1, ⌊j/2⌋)`.

*Lucas.* `h/2 − 1 = 2^{k−1} − 1` is **all ones** in binary, so `C(h/2−1, r)` is odd for every
`0 ≤ r ≤ h/2−1`; and `⌊j/2⌋ ≤ h/2−1` precisely when `j ≤ h−1`. ∎

## 3. Corollary: the horizon corner is closed `[P]`

> ### `e_j(U) ≠ 0` for every `1 ≤ j ≤ h`, at every conductor, for every horizon configuration.

(`j = h` is the full product, a unit. Consistently `C(h/2−1, h/2) = 0`: no subset of full size has
sum `≡ 0`, since the full sum is `h(h−1)/2 ≡ h/2`.)

This supersedes R582 §3, which is the case `j = 3`: there `N(h,3) = C(h,3)/h = (h−1)(h−2)/6`, and
the theorem gives its parity as `C(h/2−1,1) = h/2−1`, odd. R581's index-1 and index-2 closures are
the cases `j = 1, 2`.

**Equivalent packaging** `[M; confirmatory, h ≤ 128]`: `Σ_j N(h,j)t^j ≡ (1+t)^{h−1} \pmod 2` —
every coefficient odd because `h−1 = 2^k−1` is all ones. Two all-ones words, `h−1` and `h/2−1`,
give the same conclusion; the proof uses the second.

## 4. What the mechanism actually is

Two facts, neither of them a count in any real sense:

- **Negation kills the signs twice.** It reduces the sum over all subsets to the sum over
  *negation-symmetric* ones — and those are exactly the antipodally-paired configurations, whose
  sums cancel by construction. The word's signs never enter.
- **`2^{k−1} − 1` is all ones.** Lucas then makes every binomial in sight odd.

That second fact is the same all-ones statement that has run through the whole arc (R574's binary
containment, R577's tie-breaker, B159's Lucas rung). **The 2-power circle is rigid at the horizon
because the number of antipodal cells, minus one, is all ones.**

## 5. Fences

§1 and §2 are proved symbolically; §3 follows. §3's parenthetical and the generating-function
packaging in §3 are verified numerically but not needed for the proof. **Scope: the horizon** —
maximal mass, one point per antipodal pair. At interior mass the address set is a proper subset of
`ℤ/h`, the negation involution no longer acts on it, and the fixed-point count changes; **nothing
here touches interior masses**. The telescoping that would carry the horizon closure upward is
banked (B147/CHAIN §1964) but was flagged for audit in R582 §6(d) and has not been re-derived.

**The prize is not proved.**

## 6. Next

**(a)** interior mass: redo §2 with the address set a proper subset — negation acts only if the set
is symmetric, so the first question is what replaces the involution; **(b)** R582 §6(d)'s audit of
the gap telescoping, which is what would carry §3 up the tower; **(c)** whether the negation
involution has an analogue at interior mass in the *ternary* coefficient vector rather than the
address set.
