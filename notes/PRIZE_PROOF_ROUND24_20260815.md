# THE PRIZE, RIGOROUSLY — ROUND 24: six techniques evaluated end-to-end, the residue form, and two honest answers
**2026-08-15.** A brainstorming round: describe candidate techniques in words to their end, then
work the survivors analytically and experimentally. Run alongside the 8-hour structure instrument.

> **Two direct answers first.**
> **Is the structure complete?** *No.* We have a complete **classification of the known
> mechanisms** — two tower functors (quotient, fibre) plus the entropy floor and the localized
> `t+1` sector — matching measurement to `0.8–1.7×` at every reachable cell and rate. We have **no
> completeness proof**: nothing rules out a sixth mechanism invisible at `n ≤ 32`, and Round 16
> showed exactly that failure mode once already (the quotient mechanism is invisible at `n = 16`
> and dominant at `n = 2^20`).
> **Has number theory been tried?** *Partly, and the part that was tried is the part that works.*
> Cyclotomic rigidity (Lam–Leung/Conway–Jones) is what makes the comb reduction a theorem; the
> sporadic primes, the Fermat-factor theorem and the Teichmüller ceiling are all in the ledger.
> **Four number-theoretic techniques had not been evaluated**; §2 takes each to its end, and each
> dies for a reason that can be stated in one line.

`HANDOFF.md` untouched per instruction.

---

## 1. The object, in one paragraph

For a pair `(f₁,f₂)` and a slope `γ`, badness is: the word `f = f₁+γf₂` agrees with a codeword on
a set `S`, `|S| = k+σ`. Eliminating the codeword leaves `σ` conditions. Round 23 and this round
give them three equivalent shapes — Hankel/Padé (`Λ·w ≡ ω mod X^L`), spectral
(`Σ_{x∈μ_n}x^j f(x)Λ_U(x) = 0`, `j = 1..σ`), and now **residue** (§3). `B` is the number of slopes
admitting such an `S`, and the prize is `B ≤ 2^{127} ≈ √q`.

## 2. Six techniques, taken to their end

**(T1) Unit equations / the subspace theorem (Evertse–Schlickewei–Schmidt).** *In words:* every
condition is a vanishing linear combination of products of elements of `μ_n`; ESS bounds the
non-degenerate solutions of `a₁x₁+⋯+a_kx_k = 1` with `x_i` in a group, **independently of the
coefficients** — exactly the shape we want, since our coefficients (the syndromes) are adversarial.
*Where it dies:* the bound is `exp((6k)^{3k}(r+1))` in the number of terms `k`. Writing
`Σ_r c_r e_r(U) = 0` in product form needs `t+1 ≈ 10⁶` terms (each `e_r` is a sum of `C(t,r)`
monomials). **The bound is astronomically worse than trivial.** ESS is usable only where the
condition has few terms — i.e. in the comb/aligned sector, where the corpus already used it.

**(T2) Unlikely intersections in tori (Manin–Mumford, Bombieri–Masser–Zannier).** *In words:* the
divisors supported on `μ_n` are the torsion points of `𝔾_m^t/S_t`; the conditions cut out a
subvariety; Raynaud's theorem says a subvariety carries few torsion points unless it contains a
translated subgroup — which would say exactly "many bad slopes ⟹ the configuration is
tower-aligned", the dichotomy we want. *Where it dies:* Manin–Mumford is **false over `𝔽̄_p`**,
where every point of `𝔾_m` is torsion. The season banked this as barrier 5; the derivation above
shows it is not a coincidence but the precise obstruction — our "torsion" is a *fixed* finite
subgroup, so the correct char-`p` substitute is the vanishing-sums theory, which is T1.

**(T3) Heights, Northcott, Liouville lifting.** *In words:* lift the whole configuration to
characteristic zero, where the divisor set has bounded height and the char-0 rigidity is a theorem;
a bad configuration of bounded height cannot exist by Northcott, and reduction mod `p` controls the
rest. *Where it dies:* the divisors lift canonically (Teichmüller), **but the syndromes do not** —
a generic prize pair has arbitrary `𝔽_p` coordinates with no small-height lift. This is exactly the
"T3 wall" in `PROOF_CHAIN`, and it is structural: the adversary is allowed to be arithmetically
generic.

**(T4) `p`-adic: Teichmüller lift and Newton polygons.** *In words:* `μ_n ⊂ 𝔽_p^×` lifts uniquely
to `μ_n ⊂ ℤ_p^×`, so `Div_t` is the reduction of a canonical `p`-adic object; lift the key equation
and read off Newton polygons / use Hensel to count solutions. *Where it dies:* the same asymmetry
as T3 — the locator side lifts canonically, the syndrome side does not, so the lifted equation has
an arbitrary right-hand side and its Newton polygon carries no information. **The 2-adic tower of
the domain and the `p`-adic structure of the field are unrelated** (`Frobenius acts trivially on
μ_n`, since `μ_n ⊂ 𝔽_p`), so there is no Galois leverage either.

**(T5) Schubert calculus / the degree of the incidence variety.** *In words:* by Round 21 U2 the
kernels `K_γ` sweep a rational curve of degree `≤ σ` in a Grassmannian, so their union `V = ∪_γK_γ`
is a variety of codimension `σ−1` and **degree `≤ σ`**. Then `B ≤ #(Div_t ∩ V)`, and a Bezout-shaped
bound "*a finite set meets a degree-`D` variety in at most `D ×` the expected number*" would give
`B ≤ σ·C(n,t)q^{1−σ}` — at the prize `2049 × 2^{−160619}`, i.e. **the prize with astronomic room**.
*Where it stands:* this is the only technique of the six that is not already dead. It is refuted in
the **aligned** sector (the tower families beat any such bound, because there `V` degenerates and
acquires components), so the statement can only be true in the generic sector — which is precisely
the dichotomy. §4 reports the experiment.

**(T6) The residue form and the uncertainty principle.** *In words:* rewrite the `σ` conditions as
vanishing residue sums on `ℙ¹` (§3) and read them as an uncertainty statement between the degree
filtration (the code) and the support (the witness). *Where it dies as a bound:* uncertainty
(`|supp f|·|supp f̂| ≥ n`) bites only in the unique-decoding regime; at `δ ≈ 0.936` we are far from
extremal, and the extremisers are exactly the subgroup indicators — the tower again. *What it
gives:* the cleanest statement of the object, and the identity `Y1` below.

## 3. Theorem Y1 — the residue form

> **Theorem Y1.** For `S ⊆ μ_n` with complement `U`, and every `x ∈ S`,
> > **`π'_S(x)·π_U(x) = n·x^{n−1}`**  (differentiate `X^n−1 = π_S π_U`).
>
> Consequently the `σ` badness conditions are **residue conditions on `ℙ¹`**:
> > `γ` is bad ⟺ `Σ_{x∈S} g(x)·f(x)/π'_S(x) = 0` for every `g` with `deg g < σ`,
>
> i.e. the rational function `f·g/π_S` has vanishing residue sum over `S`; equivalently, in
> spectral form, `Σ_{x∈μ_n} x^{j}·f(x)·Λ_U(x) = 0` for `j = 1,…,σ`.

**Verified**: the identity `π'_S(x)π_U(x) = n x^{n−1}` holds at every `x ∈ S` for 5 random `S`
(`q=97, n=16`), and the residue sums vanish exactly (`[0,0,0]`) for both bad slopes of a random
pair at `q=97, n=16, k=4, σ=3`.

The residue form is the most symmetric shape the problem has taken: the code is the pole order at
`∞`, the witness is the divisor of poles on `μ_n`, and badness is the vanishing of `σ` residues —
a Riemann–Roch-shaped statement on `ℙ¹` with the domain as a fixed reduced divisor.

## 4. The experiment, and its honest result

The T5 degree conjecture predicts `max B ≤ D · (entropy floor)` in the generic sector with `D`
bounded. Measured over **250 random pairs per cell**, no structured seeds (`n=16`, `k ∈ {4,8}`,
`σ ∈ {2,3,4}`, `q ∈ {97,193,769,3329}`):

| `σ` | floors spanned | max `B` | max/floor |
|---|---|---|---|
| 2 | 2.4 – 82.6 | 7 – 71 | **0.82 – 4.16** |
| 3 | 0.0004 – 1.22 | 0 – 6 | 4.9 – 135 |
| 4 | 5e-8 – 0.014 | 0 – 1 | 0 – 3950 |

**The ratio is not the right statistic once the floor drops below 1**, and the table shows why: at
`σ ≥ 3` the floor is `≪ 1`, `B` is an integer, and a single bad slope in 250 draws produces a ratio
of hundreds while being exactly what `Poisson(floor)` predicts (`Pr[B≥1] ≈ floor`; e.g. floor
`0.019`, one hit in 250 ⟹ `≈5` expected hits, observed max 1). **So the generic sector at reachable
cells is Poisson in the floor, and the degree conjecture is invisible to random sampling** — it can
only be tested adversarially, which is what the running instrument does. Recorded as a null result,
not as support.

## 5. State and registration

**This round:** Y1 (proved and verified); T1–T4 evaluated to their end and closed, each with a
one-line reason; T5 isolated as the single live technique and its first test returning null.

**Round 25 registration.**
1. **T5 adversarially.** From the instrument's `model` rows, extract `max B / floor` in the generic
   sector under hill-climbing (not sampling) and test whether it stays bounded as `σ` grows.
   *Kill criterion:* if the adversarial ratio grows with `σ` at fixed floor, T5 is false and the
   last live technique closes.
2. **The `image` and `profile` rows** (running): do bad locators have flatter fold profiles than
   random ones? A yes constrains the witness family and supports Round 23's W3 selection route; a
   no makes both W3 and T5 unlikely.
3. **Do not re-attempt:** LP/weight enumerators; moments/union bounds; pairwise/Johnson/gcd;
   Fourier/equidistribution over `Div_t`; the tower/`Λ_o` induction; and now T1–T4.

## 6. Fences

Y1 is a complete proof, verified as stated. §2's evaluations are arguments about method classes,
not theorems: T1's failure is a comparison of the ESS bound's shape with our term count, T2's is
the known failure of Manin–Mumford over `𝔽̄_p`, T3 and T4 rest on the absence of a canonical
small-height (resp. `p`-adic) lift of the syndrome, which is a property of the adversary's freedom
and not proved impossible to circumvent. T5's degree claim `deg V ≤ σ` uses Kronecker's generic
minimal-index bound (Round 21 U2), which is not re-proved here. §4 is 250 random pairs per cell at
`n = 16` only: it is a **null result about sampling**, and says nothing about the adversarial
maximum. **The prize is not proved.** `HANDOFF.md` untouched per instruction.
