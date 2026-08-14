# LITERATURE-REVIEW PROMPT (self-contained; hand to a researcher or research agent)

You are doing a focused literature review for a research program on the Ethereum Foundation
**Proximity Prize** (ePrint 2026/680: mutual correlated agreement / list decoding of Reed–Solomon
codes on *smooth domains* — multiplicative subgroups of 2-power order in a prime field `𝔽_p`,
`n = 2^20`, `|𝔽| < 2^256`, error budget `ε* = 2^{−128}`). The program has derived several
results internally and needs to know, for each, whether it is **KNOWN** (give the primary
source and exact statement), **PARTIALLY KNOWN** (cite and state the difference precisely), or
**apparently NEW**. Quote exact theorem statements from primary sources; do not rely on
secondary summaries. Also sweep 2025–2026 eprints citing 2026/680, 2026/782 (KKH), 2025/2046
(CS), 2025/2055 (BCHKS), 2025/2054 (GG) for anything superseding the below.

## Claims to classify

**C-A (counting full-support ±1 vanishing sums of roots of unity).** Let
`char0(M) = #{η ∈ {±1}^M : Σ_{c<M} η_c ζ_M^c = 0}`. We prove: for `M = 2^a·m`, `m` odd,
`char0(M) = T(m)^{2^{a−1}}` where `T(m) = #{(β,β′) ∈ ({±1}^m)² : Σβ_vζ_m^v = Σβ′_vζ_m^v}`,
with `T(1) = 2` and `T(p) = 2^p + 2` for odd prime `p` (so `char0(2^a) = 2^{2^{a−1}}`,
`char0(2^a p) = (2^p+2)^{2^{a−1}}`); `T` is super-multiplicative (`T(15) = 146,854`).
Search: *vanishing sums of roots of unity* (Rédei; de Bruijn 1953; Schoenberg 1964; Conway–Jones
1976; Lam–Leung "On vanishing sums of roots of unity" J. Algebra 2000; Steinberger; Poonen–
Rubinstein). **Highest priority adjacent field:** constrained coding / *spectral-null codes* —
binary/±1 sequences with spectral nulls at rational submultiples of the symbol frequency
(Marcus–Siegel IEEE-IT 1987 "On codes with spectral nulls at rational submultiples"; Immink;
Roth–Siegel–Vardy high-order spectral-null codes IEEE-IT 1994; Karabed–Siegel). Our `char0(M)`
is exactly the enumeration of length-`M` ±1 words with a first-order null at frequency `1/M`;
our moment-refined `char0(M; k=1,3,…)` matches their higher-order/multi-frequency null sets. Is
the exact count (not just the capacity/growth rate) known? Is the capacity `log₂T(m)/(2m)`
formula in their tables?

**C-B (accident primes / finite audit).** We show: primes `p ≡ 1 (mod M)` where the mod-`p`
count exceeds the characteristic-0 count are exactly prime divisors of a finite, height-bounded
catalogue of cyclotomic-integer norms (`Norm(Σ ε_cζ_M^c)`, `ε` ternary), hence finite per `M`;
computed completely at `M=16` (eleven primes, max 881). Search: *primitive prime divisors*
(Zsygmondy; Bilu–Hanson–Voutier; Stewart on Lucas/Lehmer), *largest prime factor of cyclotomic
norms*, *Aurifeuillian factorization*, and any prior work characterizing "exceptional primes"
for subset-sum or Prouhet–Tarry–Escott systems on roots of unity mod `p`.

**C-C (the crossover as answer shape).** We conjecture (and prove two-sidedly for almost all
fields, model level) that the largest safe radius on smooth domains is
`δ_comb = 1 − ρ − 1/log₂p`, where the deterministic char-0 floor overtakes the annealed count.
Note `δ_comb` coincides to `2·10⁻⁷` at rate 1/2 with the entropy radius `H_q(δ)=1−ρ−128/(n
log₂q)`. Search: post-KKH26 refinements of near-capacity failures for smooth domains; any paper
computing the deterministic (field-independent) near-codeword population of RS on subgroups;
Guo–Guruswami-style or Häböck-style beyond-Johnson statements specialized to multiplicative
cosets; anything naming the "1/log q" gap explicitly.

**C-D (field-averaged list decoding).** We use averaging over the prime `p` (norm mass +
Markov) to get almost-all-fields bounds. Search: *list decoding for random/most primes*,
average-case over the field, "for a positive proportion of primes" statements in coding theory
or in character-sum literature (e.g., Erdős–Ko-style averaging over moduli; large sieve over
prime moduli applied to codes). Is the "field-averaging" proof pattern for RS proximity/list
bounds in print anywhere?

**C-E (incidence framing).** We recast MCA as line-incidences with the arrangement of `t`-secant
flats of `n` marked points on a rational normal curve, marks = a 2-power torsion packet.
Search: secant varieties of rational normal curves over finite fields; incidence bounds for
lines vs unions of flats (finite-field Szemerédi–Trotter variants for flats); "syndrome variety"
/ Hankel-rank formulations of RS decoding; torsion points in linear sections (Manin–Mumford-type
in `𝔾_m^n` intersected with linear spaces — Laurent's theorem quantitative versions:
Amoroso–Viada, Martínez, Schefer — anything with counts for *linear* varieties specifically).

**C-F (physics-adjacent).** Two-population (deterministic "crystal" + annealed "gas") structure
in constraint-satisfaction counts with sharp crossovers; "hard gap plus finitely many impurity
levels" analogies in combinatorics (e.g. eigenvalue gaps of circulants, spectra of Cayley
graphs of `μ_M`). Low priority; flag only strong matches.

## Deliverable format
For each claim: verdict (KNOWN / PARTIAL / NEW-apparent), primary citations with exact theorem
numbers and quoted statements, the precise delta between the literature and our claim, and any
2025–2026 eprint that bears on it. End with a ranked list of the five most load-bearing papers
we should read in full, and any result that would *change our program's conclusions* (not just
priority claims). Do not pad: a short accurate report beats coverage.
