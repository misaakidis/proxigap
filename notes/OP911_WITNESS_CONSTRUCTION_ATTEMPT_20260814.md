# The naive accident-to-MCA-witness bridge fails — two clean obstructions, and why Cho26's own construction can't cross either
**2026-08-14.** Follow-up to `OP911_APERIODICITY_MECHANISM_20260814.md` §4, which named the
remaining step: build an explicit RS codeword pair whose MCA agreement set (Cho26's Definitions
2.1/2.2) literally *is* an accident's `η`-support, and check it against their Theorem 9.2
machinery. Attempted it directly at `M = 16`
(`experiments/explicit_mca_witness_20260814.py`, `notes/data_explicit_mca_witness.txt`). The naive
bridge **fails, structurally, by two clean and general obstructions** — not a computational
accident, and not specific to which accident prime is used. Both are proved below and then checked
by direct brute-force enumeration against Cho26's own Definition 2.2, at every `K ∈ {1,2,3,4}` and
three primes (including the two extremes of the named spectrum, `97` and `881`), with zero
exceptions. A third check confirms the positive half of the picture: Cho26's *own* canonical
construction (Lemma 3.1's monomial pencil, at the exact fold scale `a=2` our `char0` recursion
uses) **never escapes the periodic bucket**, checked exactly (not asymptotically) at all 11 named
accident primes. HANDOFF untouched.

---

## 1. Lemma A: a trivial `f1` can never carry MCA badness

**Claim.** If `f1` is identically a codeword of `C` (e.g. `f1 = 0`), then no slope `γ ≠ 0` can be
MCA-bad for `(f1,f2)`, for *any* `f2`, *any* `K`, *any* witness `S`.

**Proof.** Whether `f2|_S` lies in the linear subspace `RS[F,S,K]` (i.e. is itself exactly a
degree-`<K` codeword restricted to `S`) does not depend on `γ`: since subspaces are closed under
nonzero scaling, `f2|_S ∈ RS[F,S,K] ⟺ γ·f2|_S ∈ RS[F,S,K]` for `γ ≠ 0`. Cho26's Definition 2.2
needs *both* `f1+γf2 = γf2|_S` a codeword (condition a) *and* `f2|_S` **not** a codeword (condition
b) — but with `f1 ≡ c1 ∈ C`, condition (a) reduces to exactly `γf2|_S ∈ RS[F,S,K]`, which by the
scaling fact is equivalent to `f2|_S ∈ RS[F,S,K]`, the negation of condition (b). The two conditions
are mutually exclusive whenever `f1` is trivially a codeword. ∎

**Checked:** 30 random `(f2, γ, S)` trials at each of `K ∈ {1,2,3,4}` and `p ∈ {97,337,881}` (360
trials total), direct Definition 2.2 evaluation by brute-force interpolation: **zero** MCA-bad
slopes found, as the lemma requires.

## 2. Lemma B: a level set of the received word is self-defeating

**Claim.** Taking the candidate witness `S` to be a *level set of `f2` itself* — in particular
`S = {c : η_c = +1}`, the natural first guess for "the accident's witness support" — kills badness
regardless of `f1`.

**Proof.** `f2|_S` is constant on `S` by construction (that is what defines the level set), hence
trivially a degree-`0` codeword there — a fortiori in `RS[F,S,K]` for any `K ≥ 1`. Condition (b)
of Definition 2.2 (`f2|_S ∉ RS[F,S,K]`) fails identically. ∎

**Checked:** using the actual reconstructed accident witnesses at `p = 881` (5 real `η` patterns
from `witnesses_at_prime`, both sign classes `S₊`/`S₋` as candidate witnesses, `K ∈ {1,2,3}`,
random `f1` and `γ`): **zero** of 180 trials found an MCA-bad slope.

**Consequence.** The earlier note's proposed translation — "the accident support `{c : η_c=1}` is
the MCA witness" — was the wrong guess, for a reason that has nothing to do with accidents
specifically: *no* level set of the tested word can ever be an MCA witness for that same word. This
rules out an entire naive family of constructions, not just the one tried.

## 3. Cho26's own construction never escapes the periodic bucket either

If the naive route is closed, the natural next candidate is Cho26's *own* recipe: Lemma 3.1's
monomial pencil `u_z = X^{K+a} + zX^K` at `a = 2` — which is worth trying here because `a = 2` is
**exactly** the top-level fold pairing (`c ↔ c+M/2`) our `char0` recursion is built from (§1 of
`OP911_APERIODICITY_MECHANISM_20260814.md`). Enumerated *exactly* (not via their pigeonhole lower
bound) — all `C(8,5) = 56` five-subsets `A` of the quotient `Q = D² = μ_8`, their slopes
`z_A = −e₁(A) mod p`, and the resulting witness supports — at every one of the 11 named `(16,1)`
accident primes and both `K = 4, 8`:

> **Every single witness support produced is exactly a union of complete 2-fibers** — genuinely
> periodic, `c(S) ≥ 2`, checked directly against the fiber sets rather than assumed from the
> theorem statement. 22/22 configurations, no exceptions.

(Side observation, matching the expected pigeonhole behaviour: at the smallest field `p = 17` only
16 of the 56 subsets give distinct `z_A` — real collisions, i.e. genuine list-size-`≥2` events; at
every larger accident prime it's 40/56, closer to injective.)

This confirms, computationally, what §1 of the prior note argued structurally: Cho26's own
periodic-witness machinery **is** the comb mechanism (both are "constant on 2-fibers" objects, per
Theorem 9.4's fibre-constant-data hypothesis), and it is *definitionally* incapable of producing an
aperiodic witness — it only ever visits the population our `char0` already accounts for exactly.

## 4. Where this leaves the bridge

Two independent, general obstructions (§1, §2) close off the naive routes for constructing an
explicit accident-seeded MCA witness, and the one canonical construction actually available in the
literature (§3) is *provably* confined to the periodic bucket by its own design — it cannot be
retooled to reach the aperiodic side no matter which accident prime or parameter is fed into it.
**Constructing a genuine, explicit, aperiodic MCA-bad witness — the thing that would be needed to
literally identify our accident spectrum with Cho26's aperiodic bucket — is not a translation
exercise. It requires a construction that neither this program nor Cho26-Sandwich currently has**:
their own §12 records this as unsolved (Open Problem 12.1, "exhibit explicit deployed witnesses,"
answered only at the first staircase step and a narrower gap than the one certified), and Open
Problem 9.11 itself is precisely the question of whether the aperiodic population can even be
*bounded*, let alone explicitly constructed.

**Revised assessment.** The comb/gas ↔ quotient-periodic/aperiodic correspondence argued in
`OP911_VS_COMB_GAS_20260814.md` and sharpened in `OP911_APERIODICITY_MECHANISM_20260814.md` stands
at the level it was actually established: a structural and mechanistic correspondence (same fold
scale, same fibre-constant hypothesis, same subgroup-chain argument for why deviations are forced
aperiodic), backed by an exact closed accident spectrum on our side. It does **not** extend, by any
construction tried here, to a literal object-level identification via explicit witnesses — and the
two lemmas above suggest that no *simple* construction will supply one; a genuine bridge would
amount to independent progress on Cho26's own open problems, not a bookkeeping exercise. That is a
legitimate, if harder than hoped, place for this thread to rest until a substantively new idea for
the construction turns up.

## 5. Fences

Lemmas A and B are general and proved, not merely observed — the computational checks are sanity
checks on the proofs, not the source of the claims, and both passed with zero exceptions across
every trial. §3's periodicity claim is checked exactly (full enumeration of all `56` subsets at
`M=16`), not sampled. Nothing here proves Open Problem 9.11 true or false, and nothing here proves
or refutes the deeper identification between `char0`/`gas` and Cho26's periodic/aperiodic ledgers —
it narrows what *kind* of argument could establish it (not a witness-matching trick) and rules out
the two most obvious attempts. HANDOFF untouched per instruction.
