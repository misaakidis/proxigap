# THE PRIZE, RIGOROUSLY — ROUND 3: the m-term resonance law, complete at (5,16), and the tower resonating with itself
**2026-08-14.** Round 3, with one adjustment made mid-round exactly as licensed: the planned giant
resultant computation turned out to be **unnecessary** — a canonical-lifting argument gives a
proved finite ceiling, below which an exhaustive scan *is* the complete law. Delivered:

> **Theorem P-C1 (the m-term law, general).** For any `n` coprime to `p` and any `m`-term vanishing
> sum of `n`-th roots of unity in `𝔽̄_p`: either it is the reduction of a char-0 vanishing sum
> (for 2-power `n`: a union of antipodal pairs), or it is **sporadic** and then **`p ≤ m^{φ(n)}`**.
>
> **Theorem P-C2 (the complete 5-term law at `n=16`).** The 5-term sporadic primes are **exactly**
> the 32 primes `{17, 97, 113, …, 10193, 65537}` — a finite, fully determined list whose maximum
> is **`65537 = F₄`, the Fermat prime of the tower itself.**

Plus a correction to Round 2 (its "extinction at 449" was a distinct-exponent artifact), the
3-term cross-check against Round 2's resultant (exact match), and the geometric reading that makes
the whole classification drawable. `experiments/prize_round3_20260814.py` →
`data_prize_round3.txt`. **The prize is not proved**; the map toward its safe half sharpened again.
HANDOFF untouched per instruction.

---

## 1. Theorem P-C1: the m-term law by canonical lifting

> **Theorem P-C1.** Let `p ∤ n` be prime, `ζ̄ ∈ 𝔽̄_p` of order `n`, and suppose
> `Σ_{i=1}^m ζ̄^{a_i} = 0` in `𝔽̄_p`. Then either
> **(i)** the corresponding char-0 sum vanishes — and for `n = 2^k` Lam–Leung forces it to be a
> union of antipodal pairs `ζ^a + ζ^{a+n/2}` — or
> **(ii)** the sum is *sporadic*, and **`p ≤ m^{φ(n)}`**.
>
> *Proof.* `X^n − 1` is separable mod `p` (as `p ∤ n`), so its roots lift bijectively and
> multiplicatively: `μ_n(𝔽̄_p) ≅ μ_n(ℚ̄)` canonically (Hensel/Teichmüller). Lift each term; let
> `ς := Σ ζ^{a_i} ∈ ℤ[ζ_n]`. Then `ς ≡ 0 (mod 𝔭)` for a prime `𝔭 | p` of `ℚ(ζ_n)`. If `ς = 0` we
> are in (i). If `ς ≠ 0`, then `𝔭 | (ς)`, so `N𝔭 ≤ |N_{ℚ(ζ_n)/ℚ}(ς)| ≤ m^{φ(n)}`, every conjugate
> of `ς` being a sum of `m` unit vectors; and `N𝔭 = p^f ≥ p`. ∎

Three features worth naming. It is **general** — any `n`, any `p ∤ n`, no primality-of-structure
assumptions; the 2-power specialization only enters through Lam–Leung's parity classification in
case (i). It is **effective** — the ceiling `m^{φ(n)}` is explicit. And it converts classification
into **computation**:

> **Corollary (completeness by scan).** For fixed `(m,n)`, scanning all `p ≡ 1 (mod n)` up to
> `m^{φ(n)}` determines the *complete* list of sporadic primes. Nothing above the ceiling exists.

## 2. Theorem P-C2: the complete 5-term law, and what it shows

Ceiling `5⁸ = 390625`; all 4119 admissible primes scanned; elimination form
`∃(a,b,c): S = 1+ζ^a+ζ^b+ζ^c ≠ 0, S¹⁶ = 1`. The complete list (32 primes):

> `17, 97, 113, 193, 241, 257, 337, 353, 401, 433, 449, 577, 593, 641, 673, 769, 977, 1009, 1153,
> 1201, 1217, 1249, 1697, 2017, 2273, 3361, 6449, 6577, 7537, 8753, 10193,` **`65537`**.

**Cross-check:** the same machinery at `m=3` (ceiling `3⁸ = 6561`) returns exactly `{17, 257}` —
matching Round 2's resultant `R₃ = −3⁷5³7⁶·17¹⁵·257³` on the nose.

**Correction of Round 2.** Its measured "5-term extinction at `p ≥ 449`" used *distinct* exponents;
the law's natural object is **multisets** (a repeated exponent is an integer coefficient), and
under multisets `257, 337, 353, 449` are all sporadic. The corrected picture is better than the
one it replaces:

> **The non-Fermat bulk dies by `~10⁴` (last member 10193), the sporadic fraction is 0.78% of
> admissible primes, and the unique survivor above the bulk is `65537 = F₄ = 2¹⁶+1` — with
> `17 = F₂` and `257 = F₃` also on the list. Every Fermat prime of the tower is sporadic, and the
> largest sporadic prime IS the tower's Fermat prime.**

**The mechanism, geometrically.** At `p = F₄`, the group `𝔽_p^*` has order `2¹⁶`: *every* nonzero
element is a 2-power root of unity — the integer `2` itself has order 32, sitting in `μ₃₂`. So
additive facts (`1+1 = 2`) become multiplicative facts (a rotation), and the hyperplane
`1+Σx_i = 0` slices through torsion it could never touch in char 0. **The tower resonates with
itself**: the season's coboundary law (`flat ⟺ p | 2^M − 1`) was the first floor of this
phenomenon, and the Fermat primes are its upper floors — `2^{2²⁰}−1 = F₀F₁⋯F₁₉` makes the
connection exact at the prize's `n`.

## 3. The geometric reading — the classification as a picture

`X_m := μ_n^{m−1} ∩ {1 + x_1 + ⋯ + x_{m−1} = 0}` — **the torsion points of a torus lying on a
hyperplane**, as a scheme over `ℤ`. Its **horizontal** components are the char-0 solutions —
antipodal pairings, the "rigid skeleton", present at every prime. Its **vertical** components live
over finitely many primes: the sporadics. Theorem P-C1 is then one sentence: *a vertical component
of an arithmetic intersection has bounded height* — the norm ceiling is literally the height of
the vertical locus. And P-C2 draws it: a skeleton running the length of `Spec ℤ`, a scatter of 31
short vertical fibres before `10⁴`, and one tall vertical fibre standing at `F₄`. This is the
promised elegant/general form: nothing about codes remains in the statement — it is intersection
theory of torsion with a hyperplane over `Spec ℤ`, and it holds for every `n`, every linear form,
every `m`.

## 4. What this buys the safe half — and the honest gap

The safe half needs: no line at radius `t*` carries `> 2^{127}` bad slopes. Resonant lines are
built from vanishing sums; the law now splits those by length:

- **Short sums, `m ≤ m₀(p)`:** sporadic-free at any `p` above the relevant ceiling, hence obeying
  the char-0 antipodal classification — *rigid, classifiable, countable*. This is the part the
  season's Mann/orbit machinery already handles.
- **Long sums:** carry entropy, and entropy is what Part A's machinery (budget identity, GV
  accounting) prices.

**The honest gap, stated plainly (the adjustment the instruction licensed):** inverting the
ceiling at prize scale gives `m₀(p) ≥ p^{1/φ(n)} = 2^{255/2^{19}} ≈ 1.0003` — **vacuous**, as
Round 2 already showed. The proved law organizes the classification but does not yet yield a
usable `m₀` at `n = 2²⁰`. What the *data* adds beyond the theorem is the real lead: the true
sporadic maximum (`65537`) sits 6× under the ceiling, the bulk dies at `~m^{α}` with `α` far below
`φ(n)`, and the survivors are **tower-structured** (Fermat). Registered as the

> **Fermat-concentration conjecture.** For `n = 2^k` and fixed `m`, every sufficiently large
> sporadic prime divides some Fermat number `F_j`. At the prize (`p < 2²⁵⁶`, `p ≡ 1 mod 2²⁰`,
> requiring `j ≥ 18`), the known factor tables of `F₁₈, F₁₉` would then decide short-resonance
> absence for **every admissible prize field** — closing the short-sum sector of the safe half.

Round 4 aims, in order: (i) test Fermat concentration at `m = 7` (ceiling `7⁸ ≈ 5.8M`; windowed
scan plus targeted tower-primes — a feasible computation); (ii) prove the conjecture's degenerate
branch (sums using only `±1, ±2`-type coefficients ⟹ `p | 2^j ± 1` divisibilities — this looks
provable by the same lifting argument applied to the subgroup generated by 2); (iii) connect the
classified short sector back to the line geometry: a bound "resonant lines with only-antipodal
short structure have `B ≤ poly(n)`" would be the season's Mann machinery, now with its hypothesis
*derived* instead of assumed.

## 5. Fences

P-C1's proof is complete as written (separability, canonical multiplicative lifting, norm bound;
Lam–Leung cited for the char-0 classification at 2-power `n`, as throughout the season). P-C2 is a
finite exhaustive computation below a proved ceiling — a computer-verified theorem; the scan and
its cross-check are banked. The Round-2 extinction claim is corrected, not retracted — it was true
as stated for distinct exponents; the multiset law supersedes it. The Fermat-concentration
statement is a **conjecture** with 3 data points of tower structure and one clean mechanism, not a
theorem; the `F₁₈/F₁₉` factor-table step would also need those tables source-verified. The
safe half of the prize remains **open**; this round classified its short-resonance sector
completely at one `(m,n)` and produced the general law that makes the classification finite at
every `(m,n)`. HANDOFF untouched per instruction.
