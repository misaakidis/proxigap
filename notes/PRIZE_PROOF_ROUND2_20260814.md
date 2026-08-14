# THE PRIZE, RIGOROUSLY — ROUND 2: slope independence, the exceptional set, and the first resonance law
**2026-08-14.** Round 2 of the proof effort. Three registered plan items adjudicated — one closed
negative with honesty, two converted into theorems — plus a new law that was not planned:

> **Theorem P-B1** (slope independence): closeness events at *distinct slopes* are exactly pairwise
> independent. **Theorem P-B2** (exceptional measure): all but a `2^{−284.6} / 2^{−321.2} /
> 2^{−269.9} / 2^{−138.1}` fraction of pairs (rates ½,¼,⅛,1/16) satisfies the prize allowance at
> the threshold radius. **The 3-Term Law** (first rung of the resonance classification): 3-term
> vanishing sums of `2^m`-th roots of unity in `𝔽_p` exist **iff `p` divides a fixed computable
> resultant**, whose admissible prime divisors at `m=4` are exactly `{17, 257}` — the season's
> coboundary-flat primes, recovered from a different direction with matching multiplicities.

Verification: `experiments/prize_round2_20260814.py` → `data_prize_round2.txt`. **The prize is not
proved**; the safe half remains open, now with a sharper map. HANDOFF untouched per instruction.

---

## 1. Theorem P-B1: distinct slopes are pairwise independent

> **Theorem P-B1.** Fix `γ ≠ γ'`. Over a uniform pair `(f₁,f₂)`, the words `g = f₁+γf₂` and
> `g' = f₁+γ'f₂` are independent and uniform. Hence the events "`g` is `t`-close to `𝒞`" and "`g'`
> is `t`-close to `𝒞`" are **exactly independent**.
>
> *Proof.* The matrix `[[1,γ],[1,γ']]` is invertible (`γ ≠ γ'`), so `(f₁,f₂) ↦ (g,g')` is a
> bijection of `𝔽^n × 𝔽^n`, and the image of the uniform measure is uniform-product. ∎

One line, and it is the second independence gift of this proof effort: Round 1's was *flats at one
slope* (saturation ⟹ pairwise independence of `{g ∈ V_T}`); this is *slopes at all flats*.
Measured: joint frequency `0.0275` vs product `0.0260`, within 2 s.e. at 4000 pairs.

> **Proposition P-B3 (the ceiling of this route).** For `r ≥ 3` distinct slopes there is no such
> bijection: `g_{γ₃}` is an affine function of `(g_{γ₁},g_{γ₂})` — three points of a pencil are
> functionally dependent — so the map to `(g_1,…,g_r)` has image of measure `q^{n(2−r)}` and no
> `r`-wise product structure exists. **The second moment is this technique's ceiling**, which is
> exactly where the registered union-bound barrier says all averaging must stop. (The measured
> near-independence of a triple at the small instance is a `2t > n` artifact and is not used.)

## 2. Theorem P-B2: the exceptional set has measured size

Let `B⁺ = #{γ : f₁+γf₂` is `t*`-close`} ≥ B` (badness implies closeness, so bounding `B⁺` bounds
`B` — and `B⁺`'s indicators are *exactly* pairwise independent by P-B1, with no mutual-condition
correction needed).

> **Theorem P-B2.** `E[B⁺] = q·μ'` with `μ' ≤ μ = C(n,t*)q^{−s*}`, `Var[B⁺] = qμ'(1−μ') ≤ qμ`.
> By Chebyshev, at the threshold radius per rate:
>
> | `ρ` | `E[B⁺]` | allowance `2^{127}` | `Pr[B⁺ ≥ 2^{127}]` |
> |---|---|---|---|
> | 1/2  | `2^{−30.6}` | — | `≤ 2^{−284.6}` |
> | 1/4  | `2^{−67.2}` | — | `≤ 2^{−321.2}` |
> | 1/8  | `2^{−15.9}` | — | `≤ 2^{−269.9}` |
> | 1/16 | **`2^{+115.9}`** | 11.1 bits above the mean | `≤ 2^{−138.1}` |

So **the safe half of the prize is now the statement that one exceptional set — of measure at most
`2^{−138}` (worst rate) — contains no line over the allowance.** Note rate 1/16 again: its *mean*
close-count is `2^{115.9}`, only 11 bits under the allowance — the typical line there carries
astronomically many close slopes and is saved by the allowance's size, not by rarity. Any safe-side
proof must survive that.

**Honesty.** P-B2 does not close the prize and cannot: the number of lines is `q^{2n} ≈ 2^{5·10⁸}`,
and P-B3 caps this route at the second moment — precisely the union-bound barrier, now with its
mechanism identified (affine dependence of three pencil points). P-B2's value is that it pins the
adversary's habitat: any counterexample line is exceptional at the `2^{−138}` level and must carry
structure worth that many bits — which is what the resonance classification (§4) is for.

## 3. Plan item 1 adjudicated: the pair dichotomy is vacuous — closed negative

The registered resonant-core route rested on two witnesses overlapping on `≥ n−2t*` coordinates.
Arithmetic at the prize: `n−2t* = 8226` at rate ½ (0.78% of `n` — thin but nonzero, registered as
a rate-½-only lever) and **negative** at the other three rates (`−517572 / −781910 / −914686`).
The saturation barrier already said pair-joins die at `2δ > 1−ρ`; this measures how far past death
the threshold sits. **Plan item 1 is closed negative** — the safe half cannot route through pairs
of witnesses, at any rate, in any variant.

## 4. The first resonance law — and the norm door, formally open

The one unblocked route is classifying resonant lines, whose engine is vanishing sums of roots of
unity in `𝔽_p`. Two rigorous steps this round:

**The norm door is open (proposition).** If `Σ_{i=1}^m ζ^{a_i} = 0` in `𝔽_p` (`ζ` of order
`n | p−1`) and the complex lift is nonzero, then `p = N(𝔭) ≤ |Norm| ≤ m^{φ(n)}`, i.e.
**`m ≥ p^{1/φ(n)}`** — because `p ≡ 1 (mod n)` forces residue degree `f = 1`. At the prize,
`p^{1/φ(n)} = 2^{255/2^{19}} ≈ 1.0003`: **heights and norms exclude nothing.** Whether sporadics
occur is a counting question, not a height question — this is now a proved statement about methods,
the fourth of its kind.

**The 3-Term Law (theorem, the first rung of the classification).** For `p ≡ 1 (mod 16)`: a
3-term vanishing sum of 16th roots of unity in `𝔽_p` (as a multiset) exists **iff
`p | R₃ := Res(X¹⁶−1, (X+1)¹⁶−1)`** — a common root of the two polynomials automatically lies in
`𝔽_p` once `μ₁₆` does. Computed exactly (Bareiss on the Sylvester matrix):

> `R₃ = −3⁷·5³·7⁶·17¹⁵·257³`

whose admissible (`≡ 1 mod 16`) prime divisors are **exactly `{17, 257}` — the divisors of
`2¹⁶−1`, i.e. the season's coboundary-flat primes, recovered by resultant arithmetic** with
matching multiplicities: at `p=17` every `u ∈ μ₁₆∖{−1}` is a common root (15 of them = the exponent
of 17 in `R₃`); at `p=257` the roots are `{1,−2,−1/2}` (3 = the exponent of 257), all giving the
degenerate multiset `1+2u = 0` — which is why the distinct-exponent scan saw zero there. **For
every other admissible prime — all of `97…977` scanned, and any prize-scale prime not dividing
`R₃` — 3-term resonance is impossible, as a theorem.**

**Measured beyond the law:** 5-term sporadics exist at `p ∈ {97,113,193,241,401,433}` (in
rotation-orbits of 16; exhibit: `ζ⁰+ζ²+ζ⁴+ζ⁹+ζ¹³ = 0` at `p=97` — an *odd*-length sum, impossible
over ℂ by Lam–Leung parity for 2-power `n`) and are **extinct at every scanned `p ≥ 449`**, faster
than the counting heuristic (`C(16,5)/449 ≈ 10` expected, 0 seen). Short resonance dies with `p`
ahead of schedule.

## 5. The Round-3 target, sharpened by all of the above

The pattern is now legible: the `m`-term resonance locus is a **fixed arithmetic scheme** (cut out
over `ℤ[ζ_n]`), and the primes admitting `m`-resonance are those dividing fixed resultant-type
invariants of that scheme — with the degenerate branch `1+2u=0` occurring exactly for
`p | 2^n−1`, which at the prize (`n = 2²⁰`) reads: **`p` divides a Fermat number `F_j`, `j ≤ 19`**
(`2^{2²⁰}−1 = F_0·F_1⋯F_{19}`) — connecting to the season's registered Fermat-flatness item.

> **Round 3 aim.** Prove the `m`-term law for general `m`: an explicit invariant `R_m(n) ∈ ℤ` with
> *`m`-term resonance in `𝔽_p` ⟺ `p | R_m`*, plus a growth threshold `m₀(p)` below which the
> char-0 (antipodal-pairing) classification holds mod `p`. Even `m₀(p) ≥ polylog(p)` would confine
> the resonant lines of P-B2's exceptional set to *long*-sum structure, where the Part-A entropy
> accounting operates — the two halves of the proof would finally face each other.

## 6. Fences

P-B1, P-B3, the norm proposition and the 3-Term Law are complete proofs (the law's forward
direction: a common root `u` yields the multiset `{1,u,−1−u}`; backward: a vanishing triple forces
a common root after rotation; `R₃` computed by exact integer arithmetic and its factorization
checked by multiplication). P-B2 is Chebyshev on exactly-pairwise-independent indicators; its `μ`
values are the banked cliff arithmetic. The 5-term extinction is a scan (16 primes), not a theorem;
the Fermat connection at prize scale is arithmetic identity plus a registered — not completed —
proof item. Nothing here closes the safe half. **The prize remains half-proved: unsafe side done
(Round 1); safe side open, now equivalent to controlling one `2^{−138}`-measure exceptional set
whose short-resonance structure is provably absent away from an explicit finite set of primes.**
HANDOFF untouched per instruction.
