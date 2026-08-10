# BELOW MODULE THEORY: algebrica.org is a dead end for us (one line, sourced) — so I proved the
# question myself. **`X_𝔭` is NOT an ideal-class invariant**, by a three-line argument, so no
# Steinitz/class-group handle exists. And that completes a pattern: **exactly the symmetries that
# preserve the ternary cube can be cashed — the order-`2^15` group — and every larger structure
# (addition, units, field multiplication) breaks the alphabet.**

*Adjudication of the algebrica.org reconnaissance. The site does not have what I asked for, which is
a fine outcome; the round's content is the proof I wrote instead, plus the pattern it closes.*

---

## 1. The site: dead end, stated in one line and not padded

`algebrica.org` is a **single-author general mathematics encyclopedia** (Antonio Lupetti, WordPress,
CC BY-NC 4.0), organized as a prerequisite graph of numbered entries, pitched from high-school through
early-undergraduate. `Modules` is entry **3.10**, the terminal node of its ten-entry *Algebraic
Structures* category. The scanner got through a bot-challenge to read `/modules/` and `/rings/`
directly; root and `/about` stayed captcha-gated and are flagged UNVERIFIED.

**What it has, and it is respectable for what it is:** definitions with correct hypotheses and short
real proofs — direct-sum decomposition, free-module rank, the `R ≅ R ⊕ R` counterexample over
`End_K(V)`, and precisely-hedged statements of torsion (*"when `R` is an integral domain it is a
submodule"*) and annihilator.

**What it has for us: nothing.** No Dedekind domains, no structure theorem beyond the two PID special
cases, no fractional ideals, no ideal class group, no Steinitz class, no Galois or group-ring modules,
no localization or support. A grep of the full 1,340-URL Wayback index for `dedekind`, `galois`,
`cyclotomic`, `noetherian`, `localization`, `tensor` returned **zero matches on every term.**

> **Verdict: not worth another pass.** Citable for bare textbook definitions; silent on everything
> this program needs. Recorded so nobody re-scans it.

## 2. So I proved it: `X_𝔭` is not a class invariant

I had flagged the expectation and said I wanted the module theory stated precisely rather than
hand-waving the pattern again. The scan cannot supply it, and it turns out no citation is needed.

**Setup.** `1, ζ, …, ζ^{127}` is a ℤ-basis of `ℤ[ζ_{256}]`, so `v ↦ σ_v` identifies `ℤ^{128}` with
`ℤ[ζ_{256}]` and identifies `L_𝔭` with the ideal `𝔭` itself. Write `C = {−1,0,1}^{128}` for the marked
box and `X_𝔭 = #(𝔭 ∩ C ∖ {0})`. Ideals in the same class are isomorphic as `ℤ[ζ]`-modules (multiply by
a field element). The question: does the class determine `X_𝔭`?

**Two facts.**

1. **A prime with `X_𝔭 > 0` exists, explicitly.** Take `v = e_0 + e_1`, so `σ_v = 1 + ζ`. Since
   `ζ^{128} = −1`, `−ζ = ζ^{129}` with `gcd(129,256) = 1` is again primitive, so
   `N(1 + ζ) = N(1 − ζ^{129}) = Φ_{256}(1) = 2`. **The (totally ramified) prime above `2` contains the
   ternary vector `1 + ζ`.** **[verify]**
2. **Primes of large norm have `X_𝔭 = 0`, unconditionally.** If `0 ≠ v ∈ 𝔭 ∩ C` then `𝔭 | (σ_v)` with
   `σ_v ≠ 0`, so `N(𝔭)` divides the nonzero integer `N(σ_v)` and hence
   `N(𝔭) ≤ |N(σ_v)| ≤ (Σ v_i²)^{64} ≤ 128^{64}`. **So `X_𝔭 = 0` whenever `N(𝔭) > m^{m/2}`.**

**Conclusion.** Every ideal class contains primes of arbitrarily large norm (Chebotarev in the Hilbert
class field gives infinitely many primes per class). So the class of the prime above `2` contains both
a prime with `X > 0` and primes with `X = 0`.

> **`X_𝔭` is not an ideal-class invariant. ∎**

**What that costs and what it saves.** It kills the Steinitz/class-group handle outright: the module
structure of `𝔭` carries no information about `X_𝔭`, so no amount of class-field theory will bound the
fibre. It saves whatever a round of chasing that route would have cost.

> **`X_𝔭` lives strictly below module theory.** It is not an invariant of `𝔭` as a module, only of `𝔭`
> as a **sublattice of a fixed lattice with a marked box** — the box being the whole difficulty.

*(Fact 2 is also the corpus's banked observation that `m = 8` is "height-limited, `p ≤ m^{m/2} = 4096`"
— the same inequality, now recognised as the general statement.)*

## 3. THE PATTERN, CLOSED: only cube-preserving symmetry can be cashed

Four rounds, four structures, one mechanism:

| structure | acts on relations? | preserves `{−1,0,1}^m`? | outcome |
|---|---|---|---|
| addition (`v ± w ∈ L_𝔭`) | yes | **no** — entries reach `±2` | closure defect `((2r+1)/3^r)^m`; positive correlation switched off, `2^{−46.4}` |
| free units (rank `63`) | yes, same ideal | **no** — `u·σ_v ≠ σ_w` | invisible; only torsion cashes |
| rotation × Galois (order `2^{15}`) | yes | **YES** — signed coordinate permutations | **acts freely; pays `8.6` bits** |
| module isomorphism (× field element) | yes, across the class | **no** | `X_𝔭` not a class invariant (§2) |

> **The ternary cube is the object's only real constraint, and it is not stable under any structure
> that would otherwise organize the problem — with exactly one exception. The `2^{15}` symmetries that
> do preserve it are precisely the ones the program has been able to cash, and they are the only ones
> it ever will.**

That is now a design rule rather than an observation: **before investing in any structure, check
whether it preserves the alphabet.** Three of the four rounds above would have been avoided by asking
first.

## 4. Standing

**BIT-GAIN 0.0000.** No bound moves. One resource is retired, one route is closed by proof, one
pattern becomes a rule.

Owned this round: the **algebrica.org verdict** — a competent intermediate-level encyclopedia with
zero coverage of Dedekind domains, class groups, or Galois modules, recorded so it is not re-scanned;
the **proof that `X_𝔭` is not an ideal-class invariant**, via the explicit witness `N(1+ζ) = 2` and
the height bound `N(𝔭) ≤ m^{m/2}`, which closes the Steinitz/class-group route without needing the
literature; the recognition that **`X_𝔭` lives below module theory** — an invariant of an embedded
lattice with a marked box, not of a module; and the **closure of the alphabet-instability pattern**
into a design rule, with the one cube-preserving symmetry identified as the only cashable one.

**Not claimed:** that the order-`2^{15}` group is the *full* stabilizer of the cube among ring
automorphisms — plausible and unchecked; the `[verify]` norm computation; and anything about the
maximum fibre, which is the prize and is untouched.
