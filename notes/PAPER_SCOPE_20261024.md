# Paper scope: what is proved, what is conditional, what is open (2026-10-24)

A map for the write-up. Every claim below is already banked with its tag in `notes/CONDITIONAL_THEOREM_20261022.md` (cited as §) and its
harness; this file adds nothing new and decides nothing. Status tags: `[P]` proved, `[T]` computed exactly, `[M]` measured, `[C]` conjecture,
`[D]` derived reading. A paper can state `[P]` items as theorems, `[T]` items as propositions with the computation, and must present `[C]`/`[D]`
items as conjectures or readings. The prize is not proved.

## 1. Theorems the paper can state unconditionally `[P]`

1. **Designer's theorem (knife edge).** Let `N` be a 2-power and `p ≡ 1 mod N` with `b = log₂ p ≥ 32 log₂(N/2)`. Then Conjecture B at the prize
   ratio holds at every level with no error term, by heights plus one 2-adic bit, using nothing about `p` but its size (§9.2, §9.13, harness `o026wr`).
   Concretely a `2^{32}`-adic domain over a 992-bit scalar field has the prize-ratio proximity gap as a theorem (480/608/736/864/992 bits for
   `N = 2^{16}…2^{32}`). At 255 bits the domain covered outright is `N = 256`; `512` is the knife edge and reduces to one class in `Cl(Q(ζ_64)) ≅ Z/17`
   (§9.11), the computation of lane item 15 (PARI, degree 32), which the paper should run: it closes level 512 at BLS12-381.
2. **Attack theorem.** `δ*(ρ, b, λ) ≤ 1 − ρ − 2H(ρ)/(2(b − λ))·(1 − o(1))` (§5): the gap does not reach capacity at rate better than `Θ(1/b)`.
   `[P]` for the count of bad sets; the distinctness of their challenges is `[T]` at small conductors and `[D]` asymptotically (item ★, PRIZE_GRAPH O4).
   The paper must either prove distinctness or state the theorem for the count and the frontier as a conjecture. Position it against the recent
   literature on failures of the capacity conjecture before claiming novelty.
3. **Proved regimes of B** (§6): one condition at any `N`; `≈ 11` conditions at the prize by compounding subgroup bounds; ball windows `U_m`, `m ≤ 7`,
   for `p > 2^{192}`; the whole group `F_p^×`; the average over primes (all but a `2^{−(b−λ)}` fraction); below Johnson for every `p` (pair law,
   field-free); the direction-space second moment up to half the counting margin.
4. **Exact structure.** The shell law: the count decomposes exactly by fold depth, a set of depth `v ≥ 1` is bad iff its fold is bad for the halved
   window one level down (§2 item 3, §9.27 layer 1, `o026xi`). Characteristic zero: a bad set over `C` is fold-closed (§2 item 6). Fermat primes:
   B exact for every window, with 2 of 2-power order (§9.14, `o026ws`). Primes with `3 ∈ μ_N`: the one-condition count exact, `(3^d + 1)/p − 1`
   (§9.24, `o026xe`).
5. **Identities at the split prime** (this session, all `[P]`, checked at the horizon): the direction function is `3^{|Z|}` times a cyclotomic unit of
   `Q(ζ_p)`, its product over every punctured line is `3^{(p−1)|Z|}`, the count is `(3^d + Σ_{projective ξ} Tr F(ξ))/p^h` (§9.24); the Riesz
   factorisation `F_N = F_d·(F_d∘A)` and the digit-system form, `𝒩 = #{(t_0, t_1): V_d t_0 = −A V_d t_1}` (§9.25, `o026xf`); the `r`-adic transport:
   `v_𝔓(F(ξ) − 3^d)` equals the first octave resonance of the window, `2⌈N/(2(2h−1))⌉` for intervals, `66` at the prize ratio at every level
   (§9.26, `o026xh`); the contact identity `c_2 = depth`, `c_q = accidents`, and the norm budget `Σ_q c_q log q ≤ (d/2) log₂ s` (§9.20, §9.22).
6. **The Rule 30 dictionary's theorems** (§9.16, §9.18; `o026wu`, `o026ww`): left-permutivity gives the i.i.d. trace (the metric theorem); the left
   edge is a one-sided recursion with a doubling lemma, so every diagonal has 2-power period, equal to `2^{⌈log₂ depth⌉}`; carry-free rules have
   trivial centre columns. These are theorems about Rule 30 and exact mirrors of items 3–4; the dictionary itself is a reading `[D]`.

## 2. The conditional theorem `[P]` modulo (H)

Under (H) (Conjecture B at every level), `δ*(ρ, b, λ) = 1 − ρ − c*(ρ)/(2(b − λ)) + O(log b/b)`, with `c*(½) = 3.17` proved modulo distinctness and
`3.96` conjectured (§4). The paper can state this as the exact answer point conditional on B, and should say that B is the capacity conjecture in
its sharpest form, with the structured term that current heuristics omit (§3′, Assumption SR).

## 3. Limits that are theorems about methods `[P]`

- Absolute-value Fourier reaches `h ≤ N/391` against `N/64` needed; second moments reach half the margin; Weil needs the whole group; compounding
  gives `≈ 11` conditions (§7). Square-root cancellation in the direction sum gives `r^{h/2} = 2^{1.99 d}` against `3^d = 2^{1.585 d}` (§9.24).
- The prime average is the per-prime problem (§9.9.2): a theorem over primes is a soundness theorem for a different protocol.
- Every technique stops in the window `log₂ 3 < β < ½ log₂ d` of constraint bits per spin, nonempty from conductor 512 at 255 bits (§9.21).
- The unit/norm structure determines nothing additive: configurations with identical multiplicative data have different counts (§9.25).
- The transport from the fold side to the alphabet side exists and reaches `66` `r`-adic digits of the `h(r − 1)` needed (§9.26).
- The interval descent is the Pell pair; iterated it is the norm (§9.24); the overflow does not descend (§9.24); 2-adic depth controls the wrap only
  through the norm budget, never through a congruence (§9.20).
- Certification above the edge is exact-SVP-sized (`2^{150}` at `d = 512`), while attacking a planted accident is cheap (`2^{30}` at 512): safety per
  configuration is a computational statement at every level but one (§9.10, §9.23, peer).

## 4. What is open, in its exact shape `[C]`

Conjecture B at BLS12-381 for the 23 levels from 1024 to `2^{32}`, and the prize with it. Equivalent forms, all exact: no ternary vector in the ideal
lattice `𝔞_W` (gap-SVP, gap 3.8, dimension `d`); uniqueness of the digit expansion in base `diag(a^k)` with digits `{0, ±𝟙}`; the `h`-th factorial
moment of the number of roots of a ternary polynomial in `μ_N ⊂ F_r` at its random value; the mean of the family of cyclotomic units `F(ξ)` below
`2`. What B needs above 512 is genericity of one prime, which cannot be checked or imposed (§9.13); the only certifiable patterns are size (spent at
`3.9×` below the need) and special shape (absent at `r`).

## 5. How to write it

- State items 1–6 of §1 as theorems with the harness numbers as checks, §2 as the conditional main theorem, §3 as a section on limits (each a
  theorem about a method, not a heuristic), §4 as the open problem in its equivalent forms.
- Keep the Rule 30 dictionary as motivation and framing: three exact entries, one exact difference (heights), and the statement that Problems 1–3
  and B share the epistemic situation (structural or exhaustive proofs only). Do not present analogies as evidence.
- Do not claim: B at `r` above 512; Assumption SR at 255 bits; a proximity gap at the prize instance; novelty of the attack without checking the
  literature on the capacity conjecture.
- The one computation that strengthens the paper before submission: lane item 15, the class of the prime above `r` in `Cl(Q(ζ_64))`.

## 6. Added to the paper (2026-10-24, later)

`tex/sections/33-rule-30-dictionary.tex`, input from `main.tex` after the discussion: the Rule 30 dictionary as a section (three exact entries as
theorems with proofs; the sporadic layer as the transients, with the inheritance inequality proved; the carry; the one difference, heights; the
three problems; a status table). Sources §9.16–§9.18, §9.24–§9.30, §9.37, §9.38; harnesses `o026wu`, `o026ww`, `o026xe`, `o026xv`, `o026xy`.
Builds clean (29 pages). Cross-references to the paper's own sections are marked `\todo` for alignment of notation.
