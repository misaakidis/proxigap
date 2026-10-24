# Ethereum's STARKs at the proved proximity radius (2026-10-24)

**What changed.** The FRI parameter selection in the repository now has a third proved regime beside unique decoding and Johnson:
`SecurityAssumption::HeightsProved` in `rust/crystalline/src/security.rs` (with `SecurityConfig`, `recommend`, `params`), and an opt-in
`GREEN (heights)` verdict in `linter/stark_lint.py` (`--accept-heights`, `--tube-exponent`), which also prints the FRI query counts and knows the
large Ethereum-relevant fields (`bls12_381_fr`, `bn254_fr`, `stark252`). Harness `experiments/o026xo_ethereum_fields_proved_delta.py` asserts every
number below; the Rust tests assert the same cases. Status tags as in the campaign; the radius is `[P]` in the notes, not Lean-checked.

## 1. The proved radius and when it helps `[P]`

For `RS[F, μ_n, k]` with `μ_n` inside a prime field of `b` bits, rate `ρ`, the line-free count equals its characteristic-zero value at every level of
the domain whenever
```
δ ≤ δ_H = 1 − ρ − log₂(n/2) / (2b)
```
(knife-edge theorem, conditional note §9.2; exact shell recursion, §9.7; safety note §§2–3, §9). Through the tube reduction (corpus
`M.mca_bounded_by_gapped_set_count`: `ε_mca ≤ max_j 𝒩(p; n, j, h)·poly(n)/q_line`, `h = (1 − ρ − δ)n`) the per-round MCA error is at most
`2^{1/g}·n^τ/q_line`, `g = 1 − ρ − δ`, where `2^{1/g}` bounds the fold-closed sets and `n^τ` is the reduction's polynomial factor (not pinned in the
corpus; τ = 2 here). FRI soundness at `δ` is then the commit phase, at most `log₂ n` rounds of that error, plus the query phase `(1 − δ)^t`.

**The field that matters is the one holding the domain.** Challenges from an extension `F_{p^e}` enlarge `q_line = p^e`, but the window conditions
are conditions in `F_p`, so `b = log₂ p` of the base field. Hence δ_H exceeds the Johnson setting used in deployment (Plonky3's `JohnsonBound`,
`δ_J = 1 − √ρ − √ρ/20`) only when
```
b > log₂(n/2) / (2(√ρ − ρ)) :   45.9 bits at n = 2^{20}, 55.5 at n = 2^{24} (ρ = ½); 38.0 / 46.0 at ρ = ¼; 41.6 / 50.3 at ρ = ⅛.
```

## 2. The fields Ethereum's stacks use `[P]` for the radius, `[D]` for the query and budget arithmetic

Queries at 128 bits (no proof of work), `t = ⌈128/−log₂(1 − δ)⌉`; commit phase `e·b − 1/g − 2 log₂ n − log₂ log₂ n` bits.

| field (line field) | role | `n = 2^{20}`, ρ = ½: heights / Johnson queries | `n = 2^{24}`, ρ = ½ | ρ = ¼, `n = 2^{20}` | commit phase |
|---|---|---|---|---|---|
| BabyBear, quintic (`2^{155}`) | the repository's Ethereum spec (`notes/ethereum_crystal_spec.md`) | no gain: δ_H 0.193 < δ_J 0.258 | no gain | no gain | — |
| KoalaBear, EF4 (`2^{124}`) | Plonky3 / leanVM line | no gain: δ_H 0.193 < 0.258 | no gain | no gain | — |
| Goldilocks, cubic (`2^{192}`) | Plonky2/3-family zkVMs | **205 / 298** (31 % fewer) | 230 / 298 (23 %) | 97 / 138 (30 %) | 141 bits (2^{20}), 134 (2^{24}) |
| 61-bit ethSTARK, quadratic (`2^{122}`) | ethSTARK | radius gains (211 / 298) | — | — | line field below 128 bits: unusable |
| BN254 Fr, Stark252, BLS12-381 Fr (base) | precompile field, Starknet, EIP-4844 | **143–144 / 298** (52 %) | 147 / 298 (51 %) | 72 / 138 (48 %) | ≥ 176 bits |

On the 31-bit fields the proved radius beats Johnson only on small domains (`n ≤ 2^{13}` at ρ = ½, `n ≤ 2^{16}` at ρ = ¼), and there the commit
phase falls short of 128 bits with τ = 2 (121 bits for BabyBear quintic, 91 for KoalaBear EF4 at `n = 2^{12}`, ρ = ¼); `SecurityConfig::recommend`
therefore keeps Johnson on every 31-bit configuration tested.

## 3. What this means for the STARK Ethereum is planning

1. **On the planned 31-bit base fields nothing changes.** Setting δ to the heights radius would *lower* δ below the Johnson setting already in use; the
   implementation refuses it. The proved result does not reach production domain sizes on 31-bit fields.
2. **Using the proved radius means a wider base field.** Goldilocks with a cubic extension keeps 128-bit commit-phase security and cuts FRI queries by
   17–31 % at `n = 2^{20} … 2^{24}` (rates ½ to ⅛); a ~254-bit FFT field halves them. The cost is prover arithmetic: 64-bit field operations are roughly
   twice the cost of 31-bit ones (the repository's spec measured 1.85–2.05× for the syndrome outputs), and proof size and verifier time scale with the
   query count. Which side wins is a deployment decision outside this repository.
3. **Against the conjectured settings.** Production configurations that price queries by the ethSTARK capacity conjecture (`log_blowup·num_queries`,
   Plonky3 `conjectured_soundness_bits`) use about 128 queries at ρ = ½. That conjecture is false near capacity (the 2025–26 counterexamples cited in
   `notes/ethereum_fri_pcs.md` §3). The heights radius is the first *proved* setting between Johnson and capacity: 143 queries on a 254-bit field,
   205 on Goldilocks, against 298 at Johnson.

## 4. Conditions and caveats

- The radius is proved in the notes with asserted harnesses; it is not machine-checked in Lean. The linter keeps it behind `--accept-heights` and keeps
  the AMBER exit code otherwise.
- τ, the tube reduction's polynomial factor, is not pinned in the corpus (`PRIZE_SYSTEMATIZATION` N4 treats it as slack). On large fields any τ up to ~6
  is absorbed; on extension-field budgets it decides admissibility and must be fixed before deployment.
- The tube reduction is stated over `F_p`; its use with an extension line field (domain in `F_p`, challenges in `F_{p^e}`, error divided by `p^e`) is
  `[D]`: the window conditions are `F_p`-conditions and the count is unchanged.
- The comparison is with Johnson's query phase only; Johnson's commit-phase term (BCIKS/BCHKS) is computed by the existing tooling and is not
  re-modelled in `security.rs`.

The prize is not proved.

## 5. The right goal for small fields (2026-10-24) `[P]` where marked, else `[D]`; harness `o026xs`

On a small-field STARK two field sizes play different roles, and the prize's single `b` hides that. `b_dom` (the prime holding the 2-power domain)
prices **accidents**: whether a set satisfies the window conditions by arithmetic coincidence. `b_line = e·b_dom` (the challenge field) prices how many
bad challenges a line may carry: the slack `e·b_dom − λ`, 26–27 bits for a quintic extension of a 31-bit field, 64 for Goldilocks cubic. The soundness
statement is: for every line, the number of bad challenges is at most `2^{e·b_dom − λ}`. It splits into three parts.

**(G0) A lossless line-to-set reduction — the first-order problem on small fields.** Exactly `[P]`: on one line, two distinct bad challenges cannot share
an agreement set (if `f₁ + γf₂` and `f₁ + γ′f₂` both agree with codewords on `A`, so do `f₂` and `f₁`, and the pair is jointly close on `A`); so the bad
challenges are at most the line's distinct agreement sets. The tube reduction then counts those sets by gapped sets with a factor `poly(n) = n^τ` that
the corpus never pinned (`PRIZE_SYSTEMATIZATION` N4 treats it as slack). At the prize the slack is 127 bits and any `τ ≤ 6` is invisible. On a quintic
31-bit field the slack is 27 bits and `n^τ` costs `20τ` of them at `n = 2^{20}`: with `τ = 1` even the smallest useful gap fails (needs 34 bits), with
`τ = 0` it fits (14 bits). Under exact B the sum over agreement-set sizes costs only `log₂(1/g)` bits, because the fold-closed counts are supported on
`j ≡ 0 mod 2^{v(j)}`; so the goal is a translation of an arbitrary line to the model case with constant loss. It is characteristic-zero combinatorics, not
arithmetic. The known Johnson-range bound has the same weakness (its error carries a factor of order `n²/q`), which is why proven-security modes on these
fields need grinding or larger extensions.

**(G1) The crystal, set by the line field.** Fold-closed sets give bad challenges at every prime; the proved attack caps `δ* ≤ 1 − ρ − H(ρ)/(e·b_dom − λ)`
and the conjectured frontier is `1 − ρ − c*(ρ)/(2(e·b_dom − λ))`. KoalaBear EF5 (ρ = ½): attack 0.463, conjectured 0.427; the gas edge, where accidents
appear in the random model, is 0.468. So on every extension budget tested the crystal binds before the gas: the extension degree, not the domain
field, sets how far δ can go (Goldilocks cubic: 0.484 / 0.469, gas 0.484).

**(G2) No accidents, set by the domain field.** At the target gap the arithmetic is Conjecture B with `β = g·b_dom`. "Few accidents" is not a weaker
goal in any useful sense: the edge where the random count reaches the budget `2^{slack}` and the edge where it reaches 1 differ by less than `10^{−6}` in
δ at `n = 2^{20}` (`[D]`, `o026xs`). At the conjectured frontier the small-field instances sit just past the transition: `κ = 1.46` (BabyBear quintic),
`1.43` (KoalaBear EF5), `1.25` (Goldilocks cubic), against `2.51` at the prize. Heights proves only levels `d < 2^{2β}` (about 23 there).

**What is reachable now: the proved-or-protected radius.** The safety note's rule (§7) is independent of `n`: with `β = g·b_dom ≥ 4.5`, heights empties every
level `d ≤ 512` `[P]` and the first open level, `d = 1024`, costs at least `2^{133}` to exploit, because the lightest accident and the determinant scale
together `[D]`. Hence
```
δ ≤ 1 − ρ − 4.5 / b_dom      beats Johnson iff  b_dom > 4.5/(√ρ − ρ)  (21.7 bits at ρ = ½), for every domain size.
```
On 31-bit fields: δ = 0.354 at ρ = ½ (203 queries against Plonky3's 298), 0.604 at ρ = ¼ (96 against 138), 0.729 at ρ = ⅛ (68 against 90). On Goldilocks
0.430 (158 queries). This is where the theorem helps Ethereum's planned fields — not as a proof at every level (that needs `δ ≤ δ_H(n)`, 0.193 at
`n = 2^{20}`), but as proof at levels `d ≤ 512` plus lattice hardness above. Its commit phase needs `1/g + log₂(1/g) + τ log₂ n + log₂ log₂ n` bits of slack
at `g = 4.5/b_dom`: 14 bits with `τ = 0`, 34 with `τ = 1`. Quintic extensions therefore need (G0) settled with `τ = 0`; a sextic extension (57 bits of
slack) works for any `τ ≤ 2` today.

**The goal, in order.** (G0) a constant-loss line-to-set reduction, combinatorial and field-free; then the proved-or-protected radius `1 − ρ − 4.5/b_dom`
is available on every Ethereum field with no further arithmetic; (G1) the exact crystal count `c*(ρ)`, also combinatorial, fixes how far an extension
budget can push δ; (G2) Conjecture B at `κ ≈ 1.25–1.5` is needed only to go beyond the protected radius toward the crystal frontier, and is harder there
than at the prize because the transition is closer. `[X]` The suggestion in conversation that small fields need "few accidents rather than none" is
withdrawn: by (G2) it moves δ by less than `10^{−6}`. The prize is not proved.

## 6. The exact per-line count (2026-10-24) `[P]` unless marked; harness `o026xu`

Setting: `C = RS[F_q, D, k]`, `|D| = n`, a line `f₁ + γf₂` with `f₁, f₂ ∈ F_q^D`, `0 < δ < 1 − ρ`, `m = ⌈(1−δ)n⌉ ≥ k + 1`, `h = m − k ≥ 1`. A set `A ⊂ D`
with `|A| ≥ m` is a **witness** for `γ` when `f₁ + γf₂` agrees on `A` with a codeword while `(f₁, f₂)` does not agree on `A` with any pair of codewords;
`γ` is **bad** when it has a witness. For `|A| = j ≥ k` the syndrome `σ_A(f) ∈ F_q^{j−k}`, `σ_A(f)_i = Σ_{a∈A} f(a) a^i / z_A′(a)` (`z_A = Π_{a∈A}(x − a)`),
vanishes iff `f|_A ∈ C|_A` (the dual of a GRS code is the GRS code with multipliers `1/z_A′`).

**Lemma 1 (witnesses).** `A` is a witness for `γ` iff `σ_A(f₁) + γσ_A(f₂) = 0` and `σ_A(f₂) ≠ 0`. *Proof.* Joint agreement on `A` is
`σ_A(f₁) = σ_A(f₂) = 0`; if `σ_A(f₂) = 0` the first condition forces `σ_A(f₁) = 0`. ∎

**Lemma 2 (one challenge per set).** A witness determines its challenge, `γ = −σ_A(f₁)_r / σ_A(f₂)_r` for any `r` with `σ_A(f₂)_r ≠ 0`; distinct bad
challenges have distinct witnesses. ∎

**Lemma 3 (one size suffices).** If `A` is a witness for `γ` with `|A| = j > m`, some `(j−1)`-subset of `A` is a witness for `γ`; hence every bad
challenge has a witness of size exactly `m`. *Proof.* `f₁ + γf₂` agrees with the same codeword on every subset. If `f₂` agreed with a polynomial `P_a`
of degree `< k` on `A ∖ {a}` for every `a ∈ A`, then for `a ≠ b` the polynomials `P_a, P_b` agree on `A ∖ {a, b}`, which has `j − 2 ≥ m − 1 ≥ k` points, so
all `P_a` coincide and `f₂` agrees with that polynomial on `A`, contradicting `σ_A(f₂) ≠ 0`. So some `A ∖ {a}` has `σ_{A∖{a}}(f₂) ≠ 0` and is a witness. ∎

**Lemma 4 (base-field words).** If `D ⊂ F_p` and `f₁, f₂ ∈ F_p^D`, every bad `γ ∈ F_q` lies in `F_p`: both syndromes lie in `F_p^h`. ∎

**Corollary 5.** `#bad(f₁, f₂) = |{γ_A : A ⊂ D, |A| = m, A a witness}|`. The number of bad challenges on a line is the number of *distinct* challenges
carried by its witnesses of the single size `m`; no sum over agreement sizes enters, and on the first FRI round (base-field trace) it is at most `p`.
So the polynomial factor `poly(n)` of the tube reduction (corpus `M.mca_bounded_by_gapped_set_count`) does not come from the agreement sizes; it can only
come from translating an arbitrary line to the model line `f₁ = x^m`.

**Proposition 6 (monomial pencils).** For `D = μ_n` and `f = x^t`, `σ_A(x^t)_i = h_{t+i−m+1}(A)` (complete homogeneous symmetric polynomials; the classical
`Σ_{a∈A} a^r/z_A′(a) = h_{r−m+1}(A)`). For the pencil `(x^m, x^{m−s})`, `1 ≤ s ≤ h`: `A` is a witness for `γ` iff
```
Π_{a∈A} (1 − a z) ≡ 1 + γ z^s   (mod z^{h+1}),
```
and `σ_A(x^{m−s}) ≠ 0` always (its entry `i = s − 1` is `h₀ = 1`). *Proof.* The conditions read `h_r = −γ h_{r−s}` for `1 ≤ r ≤ h`, i.e.
`Σ_r h_r z^r ≡ (1 + γz^s)^{−1}`, and `Σ h_r z^r = Π(1 − az)^{−1}`. ∎ In characteristic 0 the family `A = cμ_s ⊔ A′`, with `c ∈ μ_n`, `s` a power of 2 and `A′` a union of `μ_{2^v}`-cosets, `2^v > h`, disjoint from
`cμ_s`, gives `γ = −c^s`: up to `n/s` bad challenges on one line.

**Theorem 7 (orbit lines).** Let `s` be a power of 2 with `s + 1 ≤ k ≤ n/2` and `δ ≥ ½ − s/n`. Over every field containing `μ_n`, the line
`(x^{n/2+s}, x^{n/2})` has at least `n/s` bad challenges, namely `−c^s` for `c ∈ μ_n`. *Proof.* For `c ∈ μ_n` let `A_c = cμ_s ⊔ A′`, `A′` the coset of
`μ_{n/2}` not containing `c` (it does not meet `cμ_s ⊂ cμ_{n/2}`). Then `Π_{a∈A_c}(1 − az) = (1 − c^s z^s)(1 ∓ z^{n/2})`; with `m′ = n/2 + s` and `h′ = m′ − k`,
`k ≥ s + 1` gives `h′ + 1 ≤ n/2`, so the product is `≡ 1 − c^s z^s` modulo `z^{h′+1}`, and `k ≤ n/2` gives `s ≤ h′`. By Proposition 6 `A_c` is a witness
for `−c^s` at agreement `m′ ≥ m` (that is `δ ≥ ½ − s/n`), and Lemma 3 shrinks it to size `m`. The values `c^s` run over `μ_{n/s}`. ∎ So a factor `n` in the
per-line count is real: at rates `ρ ≤ ¼`, for every `δ ≥ ½` (`s = 1`), one line carries `n` bad challenges at every prime, an MCA error of at least
`n/q`. At rate ½ the family needs `s ≥ (½ − δ)n`, i.e. `n/s ≤ 1/g`. The old tube factor `poly(n)` is therefore partly genuine — one power of `n`,
attained by the orbit lines — and partly an artifact of summing over sizes, which Lemma 3 removes.
**The monomial pencils at `n = 16`, exactly `[T]`** (all ordered pairs `(x^a, x^b)`, `k ≤ a ≠ b < n`, all `m`; prime `p = 1073741857`, where B holds at every
level by heights; run `notes/o026_scripts/per_line_20261024/perline2.py`, output `perline2_output.txt` beside it, 291 s; harness `o026xu` re-asserts the orbit counts and the 40):

| rate | `h = 2` (gap `2/n`) | every `m` with `h ≥ 3` |
|---|---|---|
| ½ (`k = 8`) | 40 | 4, 4, 0, 0, 0 for `δ = 0.3125 … 0.0625` |
| ¼ (`k = 4`) | 89 | 16, 16, 16, 8, then 0 for `δ = 0.5625 … 0.0625` |
| ⅛ (`k = 2`) | 97 | 17, 16, 16, 16, 16, then 0 for `δ = 0.6875 … 0.0625` |

For every `m` with `h ≥ 3` the maximum is exactly the orbit count `n/s_min` of Theorem 7, `s_min` the least power of two with `δ ≥ ½ − s/n` and `s + 1 ≤ k`
(zero when none exists), plus at most one (the challenge `0`, at rate ⅛). Orbit and rung structures do not multiply: at rate ¼, `δ = 0.5625`, the count is
16, not `16 × 6`. Only the rung just below capacity (`h = 2`) exceeds the orbit count, through the rung scaffold (sets of antipodal pairs indexed by
subsets of `μ_{n/2}`: 40 distinct values of `e_2` at rate ½), whose size depends on the gap alone.

**Where the per-line count stands `[D]`/`[C]`.** The monomial pencils carry `max(n/s_min, rung(ρ, g))`: one orbit factor, at most `n`, and a gap-only rung
term. This is the shape the earlier campaign found for rich lines ("rich lines are torus lines", `PEEL_TO_PENCIL_FREE`), and the torsion-points principle
explains it: a line in the space of symmetric functions meets the image of `μ_n^s` in a bounded number of points unless it is a translate of a subtorus
(Lang; Beukers–Smyth bounds), and the subtorus lines are the orbit lines. **Refined goal (G0′) `[C]`:** for every line, the bad challenges number at most
`n/s_min(δ) · Γ(ρ, g)` plus accidents, with `Γ` independent of `n`. Under (G0′), summed over the FRI rounds (domains `n, n/2, …`, so at most `2n` orbit
challenges in all), the quintic 31-bit budget of 27 bits holds at the proved-or-protected radius: rate ½ needs about 8 bits (orbit factor 4 per round, rung term at most 4, 20 rounds),
rate ¼ needs 21 bits if orbit and rung terms do not multiply, as for every monomial pencil above, and 24 bits if they do (orbit factor `n_i` per round
because `δ = 0.604 ≥ ½`, summing to `2n`; rung term 6) — 3 to 6 bits of margin. The earlier statement of §5 that quintic
extensions need `τ = 0` is replaced: they need (G0′), whose one factor of `n` is genuine and attained.

The prize is not proved.

## 7. Correction: the radius is conditional for general lines; code relabelled (2026-10-24)

`[X]` §1 states the per-round MCA bound `2^{1/g}·n^τ/q_line` as following from the tube reduction (corpus `M.mca_bounded_by_gapped_set_count`, status
PROVED). That reduction is derived for the **model line** `f₁ = x^j` only: `notes/STEP_char0_rigidity_proved_20260812.md` §1 fence, "when `deg(f₁) > |A|` a
cofactor appears and the conditions relax … the general case needs the cofactor accounted for". The correct status of each piece:

| piece | status |
|---|---|
| set counts equal their characteristic-zero values at every level, `δ ≤ δ_H` | `[P]` (conditional note §9.2, §9.7) |
| the bad challenges of any line are exactly those named by its witness sets | `[P]`, Lean (`terminal-lean`, `mcaBadSet_eq_image`) |
| one witness size suffices (§6 Lemma 3); orbit lines (§6 Theorem 7) | `[P]` (`o026xu`) |
| the model line's bad challenges are controlled by the set counts | `[P]` (`STEP_char0` §1) |
| (G0′): every line's bad challenges are controlled by the set counts | `[C]`, open |

For a general line, `f₁ + γf₂ − w = z_A·Q` with a cofactor `Q` of degree `< n − m`; writing `top(·)` for the coefficients of degrees `k … n−1`, the bad
challenges of the line `{t₁ + γt₂}` in `F^{n−k}` are its intersections with the `C(n, m)` subspaces `L_A = top(z_A·F[x]_{<n−m})`, each of codimension `h`. So
(G0′) is a rich-line statement for that arrangement, the campaign's open core ((L1), layers ≥ 3, `notes/PEEL_TO_PENCIL_FREE_20261018.md`).

**Consequences.** The radius `δ_H` of §1–§4 is a **heights-conditional** radius: proved for the model line, conditional on (G0′) for general lines. The
proved-or-protected radius of §5 is conditional on (G0′) and on lattice hardness at levels `≥ 1024`. Read "proved radius" in §1–§4 as "heights-conditional
radius"; the query counts and budgets are unchanged as conditional numbers. **Code:** `SecurityAssumption::HeightsProved` is renamed
`HeightsConditional`; `SecurityConfig::recommend` and `params` use proved assumptions only (Johnson), and conditional ones need
`recommend_allowing` / `params_allowing`; the linter's heights band is a `CONDITIONAL` verdict with exit code 3, shown with `--assume g0prime`
(`--accept-heights` kept as an alias), and no longer returns GREEN. The prize is not proved.

## 8. The conditional regimes as implemented (2026-10-24) `[P]` for the formulas, `[D]`/`[C]` for what they rest on; harness `o026xw`

Three implementations, one arithmetic (`o026xw` pins them together):

| implementation | regimes | default | conditional use |
|---|---|---|---|
| `rust/crystalline/src/security.rs` | `UniqueDecoding`, `JohnsonBound` (proved); `HeightsConditional`, `HeightsProtected` (each with `assumptions()`) | `recommend()` / `params()`: Johnson | `recommend_allowing(&[…])`, `params_allowing(&[…])`; a conditional regime is used only when its radius beats Johnson and its commit phase meets `λ` |
| `linter/stark_lint.py` | GREEN for proved bands; `CONDITIONAL (heights)` and `CONDITIONAL (protected)` | AMBER with a note naming the assumption | `--assume g0prime` (heights), plus `--assume lattice` (protected); exit code 3, never 0 |
| `integrations/plonky3/heights_security.patch` | `HeightsAssumption { Conditional, Protected }` in a new FRI-only module of `p3-security` | not wired into any protocol | callers opt in; not a `SecurityAssumption` variant because STIR and WHIR need list sizes, which (G0′) does not bound |

**Formulas.** `δ_H = 1 − ρ − (log₂ n − 1)/(2b)`; `δ_P = 1 − ρ − min(log₂ n − 1, L − 1)/(2b)` with `2^L` the first level whose lightest planted accident costs
`2^λ` (2016 unique-SVP estimate; `L = 10` at 128 bits classically, `11` quantum). Commit phase under (G0′): `e·b − log₂ Σ_rounds (n_i/s_min)·Γ_rung(ρ, g)`
(Rust and patch; the linter reports one code). **Numbers:** BabyBear quintic, rate ¼, `n = 2^{20}`: `δ_P = 0.6044`, 96 queries against Plonky3's 138, commit
phase 130.9 bits; Goldilocks cubic, rate ½: 205 (heights) and 158 (protected) against 298, commit 179.0; KoalaBear EF4 refused (line field `2^{124}`); BLS12-381
rate ½: 143 and 135.

**What a user of these regimes accepts.** `HeightsConditional`: (G0′). `HeightsProtected`: (G0′) and the lattice estimate. Both are stated in the code and in
every verdict; nothing conditional is selected by default. The Lean statement `mcaBadSet_eq_image_card_eq` (`terminal-lean/TerminalLean/Chain/Shrink.lean`)
is the proved part of the per-line count that these regimes use. The prize is not proved.

## 9. Correction to §6–§8: (G0′) carries one full factor of `n` per round (2026-10-24) `[X]` + `[D]`

`[X]` §6 states (G0′) as "per line `≤ n/s_min(δ)·Γ(ρ, g)`", and §8 implemented that orbit-factor form. It contradicts a published lower bound: ABF26
Lemma 4.16 (`notes/PRIZE_SYSTEMATIZATION_20260812.md` §2.0) gives `ε_mca ≥ ⌊δn⌋/|F|` for every `δ < δ_min`, so some line carries `⌊δn⌋` bad challenges; at
rate ½ the orbit factor `n/s_min` is as small as 4. **Corrected (G0′) `[C]`:** every line's bad challenges per FRI round number at most `n_i·Γ_rung(ρ, g)`,
one full factor of the round's domain size — attained up to constants by `⌊δn⌋` and by the orbit lines of §6 Theorem 7 — times the rung count
`Γ_rung = max C(N, ρN + 1)` over the rungs `1/ρ ≤ N ≤ 1/g` (`ρN` an integer; the earlier code rounded `ρN` for `N < 1/ρ`, and Python and Rust round
half-values differently). The dimension-count baseline `≈ 2(1−ρ)/g` (§5–§6) is below `n_i` and covered.

**Numbers, corrected** (harness `o026xw`; Rust tests, linter selftest and the Plonky3 patch updated): BabyBear quintic at the protected radius keeps 131.5
bits (rate ½), 130.9 (rate ¼) and 133.5 (rate ⅛) in the commit phase — all above 128; Goldilocks cubic 165.2 (was 179.0); the linter's per-code
Goldilocks figure at `δ_H` is 170.0 (was 188.0); KoalaBear EF4 101.0, refused. §6's "rate ½ needs about 8 bits" reads "about 23 bits". The radii and
query counts are unchanged. The prize is not proved.

## 10. The general-line step: what it is, what the data say, and the gate (2026-10-24) `[P]`/`[T]`/`[C]`; harness `o026xx`

**What (G0′) is `[P]`.** Write a line as `{t₁ + γt₂}` in `F^{n−k} ≅ F^D/C` and `L_A = top(z_A·F[x]_{<n−m})` for `|A| = m`. A point `u = t₁ + γt₂` lies in `L_A`
exactly when the member `f₁ + γf₂` agrees with a codeword on `A`; so the bad challenges are the members within distance `δ` of the code, apart from joint
agreement (`Chain/Bridge`, `Chain/Shrink`). Three bad challenges with witnesses `A₁, A₂, A₃` give points `u_i ∈ L_{A_i}` with
`(γ₂ − γ₃)u₁ + (γ₃ − γ₁)u₂ + (γ₁ − γ₂)u₃ = 0`; in polynomial form `Σ λ_i z_{A_i}Q_i ∈ F[x]_{<k}`, `Σ λ_i = 0`, the line eliminated. So (G0′) is the per-line
proximity-gap statement for smooth Reed–Solomon codes — the Grand MCA Challenge — in the regime where heights settle the set counts; it is not a
smaller lemma. Lower bounds it must respect: `⌊δn⌋` (ABF26 Lemma 4.16), the orbit lines (§6 Theorem 7), the rung scaffold, and the dimension count
`≈ 2(1−ρ)/g` for lines through prescribed witness subspaces.

**Exact counts at `n = 16` `[T]`** (lines `(x^a, x^b + c·x^d)`, `c ∈ μ_16 ∪ {0}`, every size `m`; `o026xx`, full scan `notes/o026_scripts/per_line_20261024/`):

| rate | `h = 2` binomial / monomial | `h ≥ 3` binomial = monomial |
|---|---|---|
| ½ | 448 / 40 | 4, 4, 1, 1 |
| ¼ | 448 / 89 | 16, 16, 16, 8 |

Away from capacity (`h ≥ 3`) twisting a monomial line never adds a bad challenge: the maximum is the orbit count. Next to capacity the line
`(x^8, x^9 + x^15)` carries `448 = (n/2)·C(8, 5)`: an orbit factor times a rung count, inside the corrected bound `n·Γ_rung = 896` of §9. The product form of
(G0′) is therefore not slack — it is nearly attained.

**Gate (plan Phase 3) — not passed.** No proof of (G0′) for general lines exists, and none is in sight: it is the prize's MCA question in the heights
regime. The regimes stay conditional, as implemented (§8–§9): nothing conditional is selected by default, every conditional verdict names (G0′), and the
protected regime also names the lattice estimate. What is proved and machine-checked on this thread is the exact per-line reduction (one witness size,
`Chain/Shrink`), together with the set counts (heights), the orbit lines and the model line. Larger censuses are requested from the experiment lane
(spectral note item 17). The prize is not proved.

## 11. Correction to §9–§10: the structured term must reach `N = 2/g`, and the `n = 16` binomial result is a small-conductor coincidence (2026-10-24) `[X]` + `[D]`

`[X]` §9 bounds the structured part of a line's bad challenges by rungs `N ≤ 1/g`. The round note's two-term lines reach further: by §116(a) the lines
pierced by `μ_M`-periodic sets exist for every window `h ≤ 2M`, so periodic witnesses occur with `N = n/M` up to `2/g`, and §115(c) counts them exactly —
113 bad challenges at `n = 32` (against 49 for the best coordinate line), 277,537 at `n = 64` (against the coordinate staircase 6,561). `[X]` §10's
"away from capacity, twisting a monomial line never adds a bad challenge" is the conductor-16 coincidence the round note already retracted (§115(c):
"true at `n = 16` only because `3^{n/2M}/(n/M) ≈ 10` there"); §116(c) shows the periodic family is extremal over all `17^7` lines at `n = 16`.

**Corrected (G0′) `[C]`:** every line's bad challenges per FRI round number at most `n_i·Γ_per(δ, g)`, `Γ_per = max C(N, (1−δ)N)` over `N = 2^j ≤ 2/g` — one full
factor of `n_i` times the periodic envelope, which dominates every known structured family (`58,240 ≥ 113` at `n = 32`, `673,171,200 ≥ 277,537` at `n = 64`,
`128,128 ≥ 448` for §10's binomial line). Code, linter and the Plonky3 patch use it; a `commit_pow_bits` parameter (`--commit-pow-bits` in the linter)
adds commit-phase grinding.

**Consequences (harness `o026xw`).** At the protected radius BabyBear quintic keeps 127.7, 127.4 and 127.7 bits at rates ½, ¼ and ⅛ — under 128 by less
than one bit — so it needs one bit of commit-phase grinding or a sextic extension (158.3 bits at rate ¼). KoalaBear EF5 is 0.2 bits short at rate ¼ and
fits at ½ and ⅛. Goldilocks cubic 157.5, BLS12-381 173 and up. Radii and query counts are unchanged (96 queries for BabyBear at rate ¼). The previous
statements "130.9 bits, fits" (§8, §9, the designers' page) are withdrawn. The prize is not proved.

## 12. The per-line count across orbits, harmonics, rungs, octaves and folds (2026-10-25) `[P]` for the laws, `[T]`/`[D]`/`[C]` where marked; harness requested (spectral note item 18)

Setting of §6: `C = RS[F, μ_n, k]`, `n = 2^ν`, `μ_n ⊂ F^×`, `m = ⌈(1−δ)n⌉`, `h = m − k ≥ 1`, **gap `g = h/n`**. A witness `A` has size `m` (§6 Lemma 3,
`Chain/Shrink`); `T = μ_n ∖ A` is its disagreement set, `τ = |T| = n − m = ⌊δn⌋`. `Bad(ℓ)` is the bad set of the line `ℓ = (f₁, f₂)` and
`Γ(n; ρ, δ) = max_ℓ |Bad(ℓ)|`. Summary: the five axes are five actions on one object, the record vector of the disagreement set; the gap `g` is
invariant under all of them; `n` moves only along octaves and folds. The count splits into **positions** (one challenge per point, at most `n`) and
**shapes** (a function of the gap alone, carried by the largest free rung). Whether they multiply (§11's form) or add is open; every known family adds.

**12.1 The record form `[P]`.** `E_A(z)E_T(z) = Π_{ζ∈μ_n}(1 − ζz) = 1 − z^n`, so `h_j(A) = (−1)^j e_j(T)` for `0 ≤ j < n`, and §6 Proposition 6 reads
```
σ_A(x^t)_i = (−1)^j e_j(T),   j = t + i − m + 1,   i = 0, …, h − 1      (all j ≤ n − 1 − k < n).
```
The harmonic `x^t` reads the records `e_j(T)` in the window `j ∈ [t − m + 1, t − k]`, and `e_j(T) = 0` off `[0, τ]`. The bottom harmonic `x^k` reads only
`e_0 = 1` (last row); the top harmonic `x^{n−1}` reads only `e_τ(T) = ΠT ∈ μ_n` (first row). A line is a pair of linear functionals on
`(e_0(T), …, e_τ(T))`, and `γ` is bad iff some `T` gives `σ(f₁) + γσ(f₂) = 0` with `σ(f₂) ≠ 0`. Orbits, rungs, octaves and folds below act on this vector.

**12.2 Orbits `[P]`.** Let `r | n`, `f₁ ∈ span{x^t : t ≡ a (mod r)}`, `f₂ ∈ span{x^t : t ≡ b (mod r)}`. Then `Bad(ℓ) ∖ {0}` is a union of cosets of
`μ_{r/gcd(r, a−b)}`. *Proof.* `R_cf(x) = f(cx)`, `c ∈ μ_n`, preserves `C` and moves agreement sets to `c^{−1}A`, so `Bad(R_cf₁, R_cf₂) = Bad(f₁, f₂)`. For
`c ∈ μ_r`, `R_cf₁ = c^af₁` and `R_cf₂ = c^bf₂`, and `Bad(λf₁, μf₂) = (λ/μ)·Bad(f₁, f₂)`; so `Bad = c^{a−b}·Bad`, and `{c^{a−b} : c ∈ μ_r} = μ_{r/gcd(r,a−b)}`. ∎
On records, `e_j(cT) = c^j e_j(T)`. A two-harmonic line `(x^a, x^b)` (`r = n`) has orbits of size `n/gcd(n, a−b)`. The Frobenius orbit is §6 Lemma 4.
**Check `[T]`** (§6 census, `notes/o026_scripts/per_line_20261024/perline2_output.txt`): every maximum is a whole number of orbits plus `[0 ∈ Bad]` —
`40 = 5·8` at `(15, 13)`, `89 = 11·8 + 1` at `(10, 4)`, `97 = 6·16 + 1` at `(9, 10)`, `17 = 16 + 1` at `(9, 12)`, `5 = 4 + 1` at `(9, 13)`.

**12.3 Rungs `[P]`.** If `T` (equivalently `A`) is a union of cosets of `μ_M`, `M | n`, then `E_T(z) = E_{T^M}(z^M)` with `T^M ⊂ μ_N`, `N = n/M`
(`Π_{ζ∈μ_M}(1 − cζz) = 1 − c^Mz^M`): the records vanish off multiples of `M`, and `e_{Mj}(T) = ±e_j(T^M)`. A window of `h` consecutive indices holds `⌊h/M⌋`
or `⌈h/M⌉` multiples of `M`, so **at rung `N` the window has about `gN` entries: the gap is invariant, the window scales with the rung.** Rung `N` is
**free** when `gN ≤ 2` (at most one condition besides the certificate) and **rigid** when `gN > 2` — the split behind §11's envelope `N ≤ 2/g`. The
largest free rung is `N* = 2^{⌊log₂(2/g)⌋} ∈ (1/g, 2/g]`.
**Divisibility.** If `γ ≠ 0` is bad for `(x^a, x^b)` through a witness whose complement is `μ_M`-periodic, then `M | a − b`. *Proof.* Row `i` is
`±e_{a+i−m+1}(T) ± γ·e_{b+i−m+1}(T)`. If `M ∤ a − b`, at most one of the two indices in each row is a multiple of `M`, so each row's surviving term vanishes,
hence `σ_A(x^b) = 0`, against §6 Lemma 1. ∎ With 12.2: **a two-harmonic line's orbits are no larger than the rung `N = n/M` its witnesses live on** — a
rung cannot hold more positions than it has points. The same holds for §115's two-term lines (12.2 with `a − b = M`; `r` and `M` are powers of two, so
one divides the other and `r/gcd(r, M) ≤ n/M`).

**12.4 Octaves `[P]`.** Let `M | n`, `N = n/M`, `k = M·k_N`, `π(x) = x^M`, and for a line `ℓ` on `μ_N` let `π^*ℓ = (f₁∘π, f₂∘π)` on `μ_n`. At the same `δ`
(hence the same `ρ` and `g`),
```
Bad_N(ℓ) ⊆ Bad_n(π^*ℓ),      so      Γ(N; ρ, δ) ≤ Γ(n; ρ, δ).
```
*Proof.* A witness `B` for `γ` gives `A = π^{−1}(B)`, `|A| = M|B| ≥ M⌈(1−δ)N⌉ ≥ m`, on which the member agrees with `c∘π`, `deg ≤ M(k_N − 1) < k`. If
`f_i∘π` agreed on `A` with some `c_i = Σ_{s<M} x^s c_{i,s}(x^M)`, `deg c_{i,s} < k_N`, then on each fibre `π^{−1}(y) = x₀μ_M` the Vandermonde in `(x₀ζ)^s` gives
`c_{i,0}(y) = f_i(y)`: a joint agreement on `B`, a contradiction. Lemma 3 shrinks `A` to size `m`. ∎ On records the pullback spreads the vector by `M`
(`e_{Mj}(π^{−1}T) = ±e_j(T)`). For FRI: round `i` lives on `μ_{n_i}` at the same `(ρ, δ)`, so its per-line count is at most `Γ(n; ρ, δ)`.

**12.5 Folds `[P]`.** Write `f(x) = f_e(x²) + x·f_o(x²)` and `fold_αf = f_e + αf_o` on `μ_{n/2}`.
(i) `fold_α x^{2u} = y^u`, `fold_α x^{2u+1} = α·y^u`: harmonics move `t ↦ ⌊t/2⌋`, `C_n → C_{n/2}`, and `ρ`, `δ`, `g` are unchanged.
(ii) `fold_α(R_cf) = R_{c²}(fold_{cα}f)` for `c ∈ μ_n`, since `(R_cf)_e(y) = f_e(c²y)` and `(R_cf)_o(y) = c·f_o(c²y)`: a rotation by `c` before the fold is a
rotation by `c²` after it, with the folding challenge rotated.
(iii) On witnesses the fold is Graeffe's root-squaring, `E_T(z)E_T(−z) = E_{T²}(z²)` (`T²` the multiset of squares). For the pencil `(x^m, x^{m−s})` a
witness has `E_A ≡ 1 + γz^s (mod z^{h+1})` (§6 Proposition 6), hence `E_{A²}(w) ≡ 1 − γ²w^s` for odd `s` and `≡ (1 + γw^{s/2})²` for even `s`
(`mod w^{⌊h/2⌋+1}`). Odd-gap orbits fold by `γ ↦ −γ²`; for even `s` and `A = −A`, the square root gives the pencil one octave down, which is 12.4 read
backwards.

**12.6 Positions and shapes.**
- **Positions `[P]`.** *Spike lines* (the mechanism of ABF26 Lemma 4.16): for `S ⊂ μ_n`, `|S| = τ + 1`, and distinct `γ_t` (`t ∈ S`), the line `f₂ = 1_S`,
  `f₁ = −Σ_{t∈S} γ_t·1_t` has every `γ_t` bad, with witness `A_t = (μ_n ∖ S) ∪ {t}`: the member vanishes on `A_t`, while a codeword equal to `f₂` on `A_t`
  vanishes on `m − 1 ≥ k` points, so it is `0 ≠ f₂(t)`. That is `⌊δn⌋ + 1` bad challenges with arbitrary values, at every `δ`, and no symmetry. The orbit
  lines (§6 Theorem 7) give `n/s` with torus symmetry. Both are one challenge per point, with aperiodic witnesses (rung `N = n`, rigid once `gn > 2`).
- **Shapes `[P]`/`[T]`.** §115's two-term lines `x^{k+M} + εx^{n−j}`, `x^k`, at windows `h ∈ [M+1, 2M]`, live on the rung `N = n/M ∈ (1/g, 2/g]`, which is `N*`.
  Their certificates are `∓e_1(Y)`, `Y ⊂ μ_{N*}`, under one root-of-unity condition, so their number depends on the gap alone: of order `3^{N*/2}/N*` (the
  round note's estimate; exact at fixed size, 113 at `n = 32` and 277,537 at `n = 64`). §11's envelope is `Γ_per = C(N*, (1−δ)N*)` up to floor and ceiling.
  The set of free rungs changes only when `2/g` crosses a power of two.
- **`[X]` §10's reading of 448.** §10 reads `448 = (n/2)·C(8, 5)` for `(x^8, x^9 + x^{15})` as "an orbit factor times a rung count" and concludes that the
  product form "is nearly attained". In record form (12.1, `h = 2`) the rows are `γ(1 + (−1)^τ e_τ(T)) = 0` and `1 − γ·e_1(T) = 0`, so
  `Bad = {1/e_1(T) : |T| = τ, ΠT = (−1)^{τ+1}, e_1(T) ≠ 0}`: the `M = 1` member of §115's family, a shape count on the top rung `N* = n = 2/g`, with rotation
  orbits of size 2 only (12.2: `r = 2`). Checked exactly in `Z[ζ_16]` (scratch, one second; the harness of item 18 asserts it): 448 distinct values at
  `(k, m) = (8, 10)` and at `(4, 6)`. The product `(n/2)·C(8, 5)` is numerology.
- **Every known family carries positions or shapes, never both `[T]`/`[D]`.** Spike and orbit lines carry positions with one shape; two-term lines,
  now including the 448 line, carry shapes with orbits of size at most `N*` (12.3); the `n = 16` census does not multiply (§6: 16, not `16 × 6`, at rate ¼,
  `δ = 0.5625`). For monomial pencils there is a mechanism `[P]`: the certificate is `γ = ±e_s(A)`, and a `μ_M`-periodic part `G` with `M > s` has
  `e_j(G) = 0` for `0 < j ≤ s`, so `e_s(F ⊔ G) = e_s(F)` — a coarse part can constrain a witness but never changes its challenge.

**12.7 The sum form (G0″) `[C]` and what it would change.** (G0″): every line's bad challenges per FRI round number at most `n_i + Γ_per(δ, g)` —
positions plus shapes — in place of §11's product `n_i·Γ_per`. It dominates every family above: `113 ≤ 32 + 1,820`, `277,537 ≤ 64 + 10,518,300`,
`448 ≤ 16 + 8,008`. Over the `R` rounds (`Σ n_i ≈ 2n`) the commit phase has `ext·b + pow − log₂(Σ n_i·Γ_per)` bits under the product and
`ext·b + pow − log₂(Σ n_i + R·Γ_per)` under the sum; at the protected radius, `n = 2^{20}` (scratch arithmetic, formulas of `o026xw`):

| configuration | `N*` | `Γ_per` | product (§11) | sum (G0″) |
|---|---|---|---|---|
| BabyBear quintic, rate ¼, `δ = 0.6044` | 8 | 70 | 127.4 (one grinding bit) | 133.5 |
| Goldilocks cubic, rate ½, `δ = 0.4297` | 16 | 11,440 | 157.5 | 170.9 |

At the prize menu (`n = 2^{20}`, rate ½, per-line budget `2^{128}`, §115(d)) the sum form with the envelope is safe exactly from `a* = 8193`
(`log₂Γ_per = 124.1`; at `a = 8192` it is 251.6) — **the round note's answer point**. The product form is safe only from `a = 16385` (`124.1 + 20 > 128`),
one bracket lower. So the choice of form moves the certified point by one bracket at the prize and decides the grinding bit at 31-bit fields. The code,
linter and Plonky3 patch keep §11's product form.

**12.8 Radius rungs are gap octaves `[D]`.** The shape term changes only where rung `N` becomes free, at `δ_N = 1 − ρ − 2/N`. A step from a radius `δ₁`
to `δ > δ₁` costs at most `ε_C(δ₁) + ε_C(δ)(1−δ₁)^t + (1−δ)^t` (union bound over "the folded word is `δ₁`-close" and its complement; to be checked against a
published FRI soundness theorem before use), so the outer radius needs MCA only to precision `2^{−λ}(1−δ₁)^{−t}`. A ladder from the last proved radius to
the target therefore puts its steps at the `δ_N`, and each step asks least precision where the shape term is largest.

**12.9 The literature in these terms, and a correction `[X]`.** `[X]` §10: "No proof of (G0′) for general lines exists, and none is in sight." The first
half stands. The second is withdrawn: 2026 papers prove per-line bounds past the Johnson radius for general lines. Read from the abstracts, except
Jeronimo, read in full; the PDF of ePrint 2026/2056 could not be retrieved, so its characteristic threshold and constants are not checked:
- Dao–Kominers–Thaler, ePrint 2026/2056: a first-derivative threshold `a₁(ρ) < √ρ`; list size `O_ρ(n/η²)` and MCA error `O_ρ(n²/(qη⁴))` at agreement
  `a₁(ρ) + η`; higher derivatives up to capacity; past Johnson in sufficiently large characteristic; arbitrary domains; the Johnson-regime MCA bound improved
  to `O(n/(qη³))` in every characteristic; formalized in ArkLib.
- Jeronimo, ECCC TR26-169, Theorem 1.2: fixed gap `γ`, prime `q ≥ n`, `n ≥ n₀(γ)`, any domain: at most `n^{C(γ)}` bad parameters per line, MCA error
  `n^{C(γ)}/q` with no proximity loss; constants effective but not optimized; small-field MCA left open.
- Jo, ePrint 2026/1432: `O_{r,h}(K⁶)` bad parameters per line at the first agreements past Johnson (`K` the dimension).
- Dao–Kominers–Thaler–Zheng, ePrint 2026/2424: proximity gaps past Johnson fail over binary fields.

In 12.6's terms the proved per-line bounds have `n`-exponent 1 at Johnson (`O(n/η³)`), 2 at the first derivative (`O(n²/η⁴)`), 6 just past Johnson in
Jo's parametrization, and `C(γ)` up to capacity. Spike lines force exponent at least 1. (G0′) and (G0″) say the exponent stays 1 at every rung, with all
gap dependence in the shape term. None of these results covers the 31-bit quintic configurations (Jeronimo needs a prime line field; the characteristic
condition of 2026/2056 is unchecked), so §10's gate stays not passed and the regimes stay conditional.

Requested from the experiment lane (spectral note item 18): a harness for 12.1–12.6 and the 448 closed form, and a rung census at `n = 32` testing whether
any line carries positions times shapes (which would refute (G0″)) and whether rigid rungs ever carry more than one challenge per point. The prize is
not proved.

## 12.10 Correction to §12: reflections, the mixed stratum, and the sum form (2026-10-25) `[X]` + `[D]`

`[X]` §12.6 "every known family carries positions or shapes, never both" and §12.7 "(G0″) dominates every family above" omit the **mixed stratum** of the
level-2 structured line (lane draft `notes/lanes/drafts/DRAFT_mixed_stratum_20261004.md`, harness `o026gb`, ungated; `PRIZE_GRAPH.md` update 3). Its witnesses
are profiled by the Klein group generated by the antipode `s ↦ s + n/2` (a rotation, the rung `μ_2` of 12.3) and the reflection `s ↦ c − s`
(`x ↦ ζ^c x^{−1}`). The reflection is a sixth symmetry that 12.1–12.5 leave out; on records it is the reversal `e_{τ−j}(T) = e_τ(T)·e_j(T^{−1})` (§117's
conjugate rows). Each Klein orbit carries nothing, a mirror pair (two sheets), an antipodal pair, or all four points — weight `1 + 3y + y²` against
`(1 + y)²` for one symmetry alone — so the shape count exceeds the single-symmetry count by about `(5/4)^{n/4}`. At rate ½ and `h = 3` (`LB` is the
draft's skeleton-sum lower bound; distinct values number at least `LB/s`, with `s ≤ 5` observed):

| `n` | `N*` | `log₂ Γ_per` | sum `n + Γ_per` | product `n·Γ_per` | mixed `log₂ LB` |
|---|---|---|---|---|---|
| 32 | 16 | 13.48 | 13.49 | 18.48 | 9.98 (the whole line: 6,271 = `2^{12.6}`) |
| 64 | 32 | 29.08 | 29.08 | 35.08 | 30.49 |
| 128 | 64 | 60.62 | 60.62 | 67.62 | 68.52 |
| 256 | 128 | 124.15 | 124.15 | 132.15 | 143.08 |

So, if the draft's law holds (per-skeleton law `[T]` up to `n = 64`, summed `[C]`, pin rule `[M]` on 68,000 samples at `n = 256`): **(G0″) is false** at
rate ½, `h = 3`, from `n = 128` (at `n = 64` if `s ≤ 2`), and **(G0′) is false as a uniform statement** at `n = 256`, by `11 − log₂ s` bits. The shape term
has to count dihedral shapes (rotations and reflections together), not only rotation-periodic ones. §12.7's "the sum form reproduces the answer point
8193" is withdrawn with it; the same family puts 8193 under challenge.

What survives `[D]`: on the families above the excess over `Γ_per` starts at `N* = 32`. At `N* ≤ 16`, which covers every STARK configuration of §11
(BabyBear `N* = 8`, Goldilocks `N* = 16`), the whole structured line sits under `Γ_per` itself (`6,271 ≤ 11,440` at `n = 32`), and the Klein factor
`(5/4)^{N*/2}` is at most 2.6 bits, far below the factor `n_i` of the product form. No known family contradicts the numbers in the code, linter and patch,
but (G0′) should be restated as a statement about the STARK region (`N* ≤ 16`) with a dihedral shape term, not as a uniform law. Attribution: 12.4's
octave law is the round note's pull-back monotonicity (§176, `o026uk`), proved there first. The prize is not proved.
