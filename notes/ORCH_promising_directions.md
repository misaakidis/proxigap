# PROMISING DIRECTIONS: the effectivity bar does not only close doors — it **selects** one, and it is
# exponential sums. Plus the structural fact that reorganizes everything: ternary vectors are
# **antipodally-thin subsets**, char-0 rigidity says vanishing subsets are **unions of antipodal
# pairs**, and those two conditions are complementary — so `X_∞ = 0` is a COROLLARY of Lam–Leung and
# **the entire fibre is a pure characteristic-`p` phenomenon with no char-0 shadow at all.**

*My own strategic round, asked for directly. Honest ranking, with the reasoning that produced it.
Numbers marked **[verify]** are hand-derived.*

---

## 1. What the closed routes leave

Eleven routes are now closed with reasons: Euclidean/Johnson (`r = 2` is the family optimum),
geometry of numbers (the gate *is* the Hadamard floor), packing, negative association (proven positive
correlation nearby), congruence-Rogers (`k = 2` in the literature), the determinant method (no
variety), Subspace/S-unit (ineffective), module theory (`X_𝔭` not a class invariant), the
multiplicative disproof family (dies at `q = 2`), OEIS (uncatalogued), and higher-order MDS
(genericity-gated, silent on structured domains).

Two design rules came out of them: **the effectivity bar** (the prize needs an explicit `2^{128}`;
ineffective theorems are barred by kind) and **alphabet preservation** (only structures preserving
`{−1,0,1}^m` can be cashed).

**The first rule is usually read as a restriction. It is also a selector.** Ask which toolkits are
effective *by construction*: exponential and character sums (Weil, Deligne, the large sieve) and the
circle method. That is essentially the list. **The effectivity bar points at exponential sums** — and
the corpus already has the machinery (`Weyl.lean` invokes Deligne; `Moment.lean` separates what
follows "from Weil, from Deligne").

## 2. THE STRUCTURAL FACT: the fibre is pure characteristic `p`

Before ranking, the observation that reorganizes the map.

Since `−ζ^i = ζ^{i+m}`, a ternary vector `v ∈ {−1,0,1}^m` **is** a subset of `μ_{2m}` containing **at
most one element of each antipodal pair** — call it *antipodally thin* — and `σ_v` is its sum. So the
ternary relation problem is the subset problem with a thinness constraint.

Now recall what char-0 rigidity says (Lam–Leung / Sivek / `Converse.lean`): for `2`-power order, a
vanishing subset of `μ_{2^k}` is a **disjoint union of full antipodal pairs**.

> **Antipodally thin and "union of antipodal pairs" are complementary conditions. They intersect only
> in the empty set.**
>
> **So `X_∞ = 0` — no nonzero ternary vector has `σ_v = 0` in characteristic zero — is a COROLLARY of
> the classical rigidity theorem, not an independent fact about power bases. And therefore every
> relation in characteristic `p` is a pure characteristic-`p` phenomenon with no char-0 shadow
> whatever.**

This corrects the framing I used two rounds ago. I described the obligation as "bound the char-`p`
**deficit** of a char-0 theorem", which suggests a perturbation. It is not a perturbation: **the char-0
count is exactly zero and the whole fibre is the deficit.** Any attack that tries to lift, specialize,
or reduce to char 0 is attacking a vacuum. That is worth knowing before spending a round on it.

## 3. The exact formula the effectivity bar hands us

`p ≡ 1 mod 2^{20}` splits completely, so `𝔭` has residue degree `1` and reduction mod `𝔭` sends `ζ` to
an `x ∈ 𝔽_p^×` of order `2m`. Then `σ_v ≡ 0 mod 𝔭` reads `Σ v_i x^i ≡ 0 mod p`, and orthogonality
gives an **exact** expression:

> **`X_p = (1/p) Σ_{t=0}^{p−1} ∏_{i=0}^{m−1} ( 1 + 2 cos(2π t x^i / p) )`**

because `Σ_{v_i ∈ {−1,0,1}} e_p(t v_i x^i) = 1 + 2cos(2π t x^i/p)`. The `t = 0` term is
`3^m/p = 2^{−52.63}` — exactly the banked `λ_rel`. Everything else is the deviation, and

  `X_p ≤ 3^m/p + max_{t ≠ 0} | ∏_i (1 + 2cos(2π t x^i/p)) | =: 3^m/p + B`.

**So bounding `B` bounds the fibre directly, with no probabilistic step anywhere.** The trivial cap is
`B ≤ 3^{128} = 2^{202.87}`; we need `B ≤ 2^{128}`. **The target is a 74.9-bit saving on an explicit
finite maximum.** **[verify]**

**And the alphabet is cyclotomic, which fixes the scale for free.** `1 + z + z² = Φ_3(z)` has all
roots on the unit circle, so its Mahler measure is exactly `1`, and

  `∫₀^{2π} log|1 + 2cos θ| dθ/2π = log M(Φ_3) = 0`.

> **The geometric mean of the factors is exactly `1`.** So `log ∏_i` is a sum of `m` terms of mean
> zero — the product is `O(1)` for typical `t`, and all of `B` is a **large deviation** over the `p−1`
> values of `t`. The extremal `t` are those forcing many `t x^i` near `0`, which is precisely the
> coset/condensate configuration the corpus has been measuring. **[verify]**

That is a completely explicit, effective, finite problem, in the one toolkit the effectivity bar
permits, with the difficulty located exactly where the program's measurements already say it is.

## 4. The ranking, honestly

**1. Write the paper on what is already proved.** Highest expected value, and independent of the
prize. We hold: the char-0 higher-order-MDS determination for `μ_{2^v}` (machine-checked —
`Condensate` + `CondensateCount` + `Converse`); the non-genericity comparison, generic list `L` versus
subgroup `C(L,⌈L/2⌉)`, reproducing three independently-banked constants; the exact anchoring of
`j = 520192` as the integer generalized-Singleton threshold at `L = 127`; and the unconditional
clean-field density `1 − 2^{−34.2}`. The literature has **no** structured-domain result at all — the
scanner confirmed that silence twice. This is a paper now, with the remaining `4.82` bits stated as a
clean conjecture at the end. The program should not be all-or-nothing on the last bits.

**2. The exponential-sum attack on `B`.** The prize, in the only admissible toolkit, with an explicit
`74.9`-bit target and an exact formula. This is where new mathematics would have to happen.

**3. The fibre-profile measurement.** Already queued for the experimentalist: `max_p X_p` against
mean, and the tail shape, at `m = 16, 24, 32`. The only measurement that speaks to the open
obligation, and it now has a second use — it directly measures `B`.

**4. Not promising, recorded so they are not re-opened:** anything reducing to char 0 (§2 — there is
nothing there); anything through the class group (proved irrelevant); anything ineffective.

## 5. Standing

**BIT-GAIN 0.0000.** No bound moves.

Owned this round: the reading of **the effectivity bar as a selector** — the admissible toolkit is
exponential/character sums, which the corpus already has machinery for; the structural identification
of **ternary vectors as antipodally-thin subsets** and the observation that thinness is
**complementary** to the char-0 rigidity's antipodal-pair structure, making `X_∞ = 0` a corollary of
Lam–Leung and **the entire fibre a pure characteristic-`p` object** — which corrects my own "deficit"
framing; the **exact character-sum formula** for `X_p` with the reduction of the prize to a
`74.9`-bit saving on an explicit finite maximum `B`; the **Mahler-measure fact** `M(Φ_3) = 1` fixing
the geometric mean of the factors at exactly `1`, so `B` is a pure large deviation; and the ranking,
with writing the existing results first.

**Not claimed:** the `[verify]` arithmetic; that the exponential-sum route will succeed — only that it
is the one the two design rules leave standing; and any bound on `B`.
