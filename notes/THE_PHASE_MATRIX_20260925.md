# THE PHASE MATRIX — one state object, two mechanisms, and the induction from the horizon

*2026-09-25. The core note for the mechanisms found in `notes/THE_IMAGE_AND_THE_INDUCTION_20260920.md` §48–§63 (cited as
§N). Symbolic throughout; every `[P]` names its derivation, every `[T]` its harness in `experiments/o026d?_*.py`, every
number its conductor. Angles `θ_s = 2πs/n`. Tags as in `AGENTS.md`. **The prize is not proved; this note is a description of
mechanisms on one family of lines at toy conductors, and says so at each step.***

---

## 0. Objects

**The polygon and the fold.** `μ_n`, `n = 2^m`. The fold `z ↦ z^M` (`M = 2^k`) is an `M`-fold cover of the **horizon** `μ_{n/M}`
with **deck group** `μ_M`; in angles `θ ↦ Mθ`. Rungs live in hole periods: rung `a ∈ (M, 2M]` uses `M = M_h(a)`; `a = M+1`
is the rich rung; the tower runs `M = 2, 4, …, n/4`, and at `M = n/4` the horizon is the square `μ_4` — the **singularity**
(§209's "everything one point").

**The line.** The structured carrier line of ns1011 T2: carrier `c(x) = ∏_{r∈R}(x − ζ^r)` padded to length `M`; folded syndromes
`s^u_i = x^i` with **`x = ζ^{e'}`, `e' = (M/2)e`**, the *folded point* — a half-point of the horizon at every level (§61.1); and
`s^w = e_0 + ζ^je_{m'}`, `m' = D/M − 1`, `D = n − N`: the two-term functional whose *twist phase* `j` is a modulus of the line.
Syndromes `σ_{Mi+l} = c_{M−1−l}s_i`. Def. 4.3: `γ` is bad at rung `a` iff some `t`-set `T` (`t = N − a`) has
`(φ_u + γφ_w)(X^kV_T) = 0` for `k < a`, not both zero.

**The set.** `S = T ∪ R` (a multiset when a hole lies in `T`); **`P = c·V_T`**, the *hole-completed locator*, `\deg P = D − 2` for
a full carrier.

---

## 1. The state: the phase matrix

> **Definition.** `Φ_M(S)` is the `M × (m'+1)` matrix `Φ[q, i] = P_{q+Mi}`; row `q` is the **phase** `Q_q(y) = Σ_iP_{q+Mi}y^i`,
> `y = z^M`.

- *Isotypic reading* `[P]` (§53.2): `z^qQ_q(z^M) = \tfrac1M Σ_{ω^M=1}ω^{−q}P(ωz)` — row `q` is the `ω ↦ ω^q` component of the
  locator under the deck group. *Trigonometric reading*: the records `e_k(S) = ±P_{\deg−k}` are the Fourier coefficients of the
  **chord-product wave** `P_S(φ) = ∏_s2\sin\tfrac{φ−θ_s}{2}` (§1.3), so row `q` is one residue class of harmonics of that wave.
- *Reshape law* `[P]` (§50.1, §61.2): `Φ_{M/2}` is `Φ_M` with rows `q` and `q + M/2` interleaved into one row of double length,
  `Q'_q(y') = Q_q(y'^2) + y'Q_{q+M/2}(y'^2)`; the fold halves the rows and doubles their length, the unfold does the reverse. The
  folded point is replaced by its square root. This is §1.5's checkerboard.
- *Read pattern.* Rung `a` reads **`\mathrm{rows}(q) = ⌊(a+q)/M⌋`** rows of the folded pencil for phase `q` (§55.4); the state's
  label is the string of per-row statuses (degree, `D` dark, `H` hidden) used in §56–§57.

**The two fixed vectors.** The **plane wave** `ξ = (x^i)_{i≤m'}` and the **two spikes** `η = e_0 + ζ^je_{m'}` (with the shifted
pair `xξ`, `ζ^je_{m'−1}` for a second row). The **base point** of a row is `\mathrm{pt}(Q) = [Q·ξ : Q·η] ∈ ℙ^1`.

---

## 2. The certificate equation

> **`Φ·ξ = −γ\,Φ·η`** row by row, plus `x(Q_{M−1}·ξ) = −γζ^j(Q_{M−1}·e_{m'−1})` for the top phase (rung `M+1`); more rows
> for higher rungs of the period. Equivalently every read row has base point `[−γ : 1]` or is **hidden** (both coordinates
> zero). `[P]` §50.1, §55; verified on every certificate of `(32,16,3)`, `(32,16,4)`, `(32,16,5)` (`o026do`, `o026dp`).

- *Matrix form* `[P]` (§55): Def. 4.3 is `(H_u + γH_w)v_T = 0` with `H` the `a × (t+1)` Hankel matrices of the syndromes; on the
  carrier line `(H_σv_T)_k = (H_sQ_q)_α`, `k = Mα + (M−1−q)` — the line's Hankel matrix is **one folded Hankel matrix per
  phase**, block-diagonal in phase coordinates; the folded Hankel of the evaluation word is `ξξ^T` (rank one) and that of the
  two-term word `e_0e_0^T + ζ^jJ` (corner plus anti-diagonal) on their window. The set's own Hankel `H_T = (p_{i+j}(T))`
  satisfies `H_Tv_T = 0` (Newton) with the folded power sums on its diagonal (§11.2).
- *Origin of the block structure* `[P]` (§61.2): `RS[μ_n, N] = π^*RS[μ_{n/2}, N/2] ⊕ z·π^*RS[μ_{n/2}, N/2]`, and the syndromes of
  any word interleave those of its fibre-sum and twisted fibre-difference: `s_{2i}(c) = s_i(c^+)`, `s_{2i+1}(c) = s_i(c^×)`. A line
  folds to two horizon lines with one `γ`; FRI's fold is a random line through the two quadratures (§20).

---

## 3. The base case: the singularity `[P]`/`[T]` (§62)

At `M = n/4`, `m' = 1`: rows are linear or constant. A live constant top row forces `γ = −1` and `x = ζ^j`, i.e. `u = w`; so on a
genuine line **the top row is dark** and every live row `(a_q, b_q)` has `a_q/b_q = ρ`:
> **`P = (z^M + ρ)B(z)`, `\deg B = M−2`: one full coset (`−ρ = ω`, a horizon point) plus `M−2` free points, and
> `γ_ω = −(x−ω)/(ζ^j−ω)`** — one bad parameter per horizon point whose coset meets the holes.
`(32,16,9)`: `#\mathrm{Bad} = 4 = |μ_4|`, `79` certificates, closed-form count `58` for the holes outside `T`; `(16,8,5)`: `3`, `3`
(`o026dv`).

---

## 4. The degree rule: nothing else, row by row `[P]`/`[T]` (§56)

On the horizon the line is the sequence **`h(γ)_i = x^i + γ([i=0] + ζ^j[i=m'])`** — a plane wave with two end spikes — and a
certificate says each row annihilates `h(γ)` on the rows it is read. Two facts:
- *Critical reading*: `\deg Q_q ≤ m' + 1 − \mathrm{rows}(q)` — each row is read exactly as its degree deficit allows.
- *No short annihilators*: a `Q` of degree `≤ m'−2` cannot annihilate `h(γ)` (`γ ≠ 0`): the middle rows force `Q(x) = 0`, then
  `Q_0 = 0` and `Q_d = 0`.
> **Every row of a certificate is dark, or of degree `m'` (one condition: the base point), or of degree `m'−1` (two: base point
> and end-proportionality `Q_{m'−1} = xζ^{−j}Q_0`).** A live row needs `\mathrm{rows} ≤ 2`, i.e. `a + q < 3M`.
Verified on all certificates at rungs `3–9` of `n = 32`; the census across one period is a staircase of dark rows
(`613 → 38 → 1 → 0` at `M = 4`; `55310 → 4284` at `M = 2`) (`o026dp`).

---

## 5. Mechanism I — rotation (the deck group) `[P]`/`[T]`

**Signature: rank one.** If `P = G(z^M)K(z)` (`G` the locator of the clique base on the horizon, `K` the defect), then
`Q_q = G·K̃_q` with `K̃_q` the `q`-th phase of `K` (§50.2). For `\deg K < M` all rows are multiples of `G`: `Φ` has rank one,
`Φξ ∥ Φη` for free, and
> **`γ = −G(x)/(G_0 + ζ^jG_{m'})`, independent of the defect** — the defect is census-free, and the certificate`→γ` collapse is
> the number of defects per base.
- *Degrees*: `\deg K ≡ M − 2 \pmod M` (§51.1). **Free stratum** `\deg K = M−2`: no condition. **Pinned stratum** `\deg K = 2M−2`
  (`\deg G = m'−1`): one condition, the top row, **`G_0 = ζ^{j−e'}`**. Beyond `2M−2` the defect carries the rows the rotation
  does not.
- *Trigonometry* (§58): `γ` of the pinned stratum is the **chord-product wave of the base at the folded angle**,
  `|γ| = ∏_i2|\sin\tfrac{ϑ−θ_i}{2}|` (the free stratum divides by one more chord); the pin is the **angular centroid**
  `Σθ_i ≡ 2π(j−e')/n + π\deg G`.
- *Selection rule* (§57.1): `G_0` is a horizon point up to sign, so the pinned stratum exists **iff `j ≡ e' \pmod M`**: the
  rung-3 line (`j = m' = 7, e' = 1`) satisfies it mod `2`; the corpus's rung-5 line (`j = 3, e' = 14`) violates it mod `4`. On
  `(32,16,5)` with `j ≡ e'`: `27225`/`82061` pinned certificates against `613` without — while `#\mathrm{Bad}` stays `31–46`
  (`o026dq`).
- *Field-freeness* (§51.2): both conditions compare single roots of unity, distinct mod every admissible prime; **(O2Z) on a line
  implies (K) on it.** Second prime: identical certificates and strata on all `24` survey pairs (`o026dk`).
- *Census*: free stratum bases `= C_1 = \binom{n'−1}{m'−1}` with one hole (`5005`, `21`), `γ`-census `C_1/\text{collapse}`
  (`2030`, `16` — the corpus's layer one); pinned stratum `≈ (n'/2)·C_1` in sets (§59.5, `o026ds`).
- *Sub-periods*: a block periodic at `M' \mid M` is the rotation stratum of a lower level, seen as a hidden (not dark) row
  (§57.4, §63.1).

---

## 6. Mechanism II — reflection (the lifts of the horizon reflection) `[P]`/`[T]`

**Signature: palindromic row pairing.** For a residual `F` of `p` mirror pairs `\{s, ζ^κ/s\}`: **`F_{2p−k} = ζ^{κ(k−p)}F_k`**
(§52.1). Phase `q` is paired with phase `2p − q \pmod M`, and for the **lifts `κ_t = e + tn/M`** of the horizon reflection
through `x` (§60.1, §61.1 — `D_n → D_{n/2}` has kernel the half-turn, so each horizon reflection has two lifts, `M` at level
`M`): **`Q_{2p−q}(x) = ζ^{κ(q−p)}x^IQ_q(x)`**, `I = (2p−2q)/M`, with reversed ends (§60.2).
- *Self-paired rows* are **hidden** when the parity factor vanishes: in tangents, `∏_{s∈\text{res}}\tan\tfrac{ϑ/2−θ_s}{2} =
  (−1)^{p+1}`, each mirror pair contributing `\tan·\cot = 1`, so `p` odd and `t` odd (§52.2, §58.3).
- *Swapped rows* agree automatically **iff `ζ^j = x^{m'}`** — the twist phase is the `m'`-th power of the folded point (§60.2).
- *The block is transparent*: a common factor `E(z^2)` of both phases at `M = 2` (`E(x) ≠ 0`), entering only through `E_0` — the
  **horizon pin `ω(S) = m' + n/2`** (§48.2, §52.2).
- *Trigonometry* (§58.4): with `w = s − x/s = 2ie^{iϑ/2}\sin(θ_s − ϑ/2)`,
  **`γ = (\text{root of unity})·E(x)·∏_j\sin(θ_j−ϑ/2)/Σ_j\sin(θ_j−ϑ/2)`**; the sheet flip negates every sine and, for `p` odd,
  leaves the ratio invariant (§43).

**Vector reading** (§64). Antipodal pairs are vectors `±e^{iθ}` with zero resultant (the block's transparency) that enter through
the sum of their angles (the pin); unoriented they are horizon points, their orientation is the sheet, and the two lifts of the
horizon reflection act alike on them and differ by a global orientation flip on the residual. Odd-lift mirror pairs have
**collinear resultants along the odd axis**, `w = 2ie^{iϑ/2}\sin(θ−ϑ/2)`; the ends functional sees their sum, the evaluation their
product, so `γ ∝ E(x)·∏w/Σw`; each pair flips the sign of the chord product between `±u`, whence `P(u) = (−1)^pP(−u)`; the
Klein-four rectangle's pieces are separated by the direction of their resultant; and `ω(S) = ω(\text{block}) + p·c`, so the pin
selects the allowed (block, residual) splits.

**Sufficiency** (§52.3, §63). At `M = 2` the identity leaves one live row, and the certificate closes with nothing left: the
**dihedral stratum** is exactly `\{S ∋ r : S = A ⊔ R` canonical, `R` mirror about `e' + n/2` with `|R|/2` odd, `ω(S) = m'+n/2\}`
— an exact set equality on eight lines (`5992, 3048, 3292, 3048, 5992; 12, 0, 0`) (`o026dl`); the even lift gives `0` of `3304`
(`o026dm`); the odd lifts and no other axis are productive (`o026dn`). **At `M = 4` the identity leaves the agreement of the
live self-paired row with the swapped pair, and only periodic sets satisfy it**: on the `ζ^j = x^{m'}` lines the mirror
certificates are `67` two-coset pinned sets `+ 8` six-antipodal-pair sets per odd lift, `67 + 0` for the middle lift; no pure
reflection stratum (`o026dw`). At general `M` the identity leaves `M/2 − 1` agreements.
> **The pure reflection mechanism closes a certificate only at `M = 2`.**

- *Census*: the two involutions generate a Klein four-group acting freely (`n/4` orbits `\{s, −s, −x/s, x/s\}`); a transfer
  matrix over the orbits counts the dihedral stratum exactly (`12`, `5992`, then `3.27·10^9`, `2^{71.6}`, `2^{152.9}` at
  `n = 64, 128, 256`), a **larger exponent than `C_1`** (`0.62` vs `0.49` bits per point) (§59.5, `o026ds`); its `γ`-census is
  the coincidence question of the sine ratio.
- *Where it lives*: only for the end-to-end twist (`i = m'`), and only at `M = 2` (§54.4, §63).

---

## 7. The induction, stated once

> **From the horizon** (§53): rung `2` is one horizon fibre (`P_0 = ζ^{m'−e'}`, `γ = −P(x)/P_0`, plus the degenerate `x ∈ T`);
> each octave doubles the deck group, adds one row to `Φ`, and asks it to point at the same base point.
> **From the singularity** (§62): at the top every certificate is one horizon point with a free defect; each unfold doubles the
> horizon and grows the free stratum's base from one point to `m' = n'/2 − 1`, its base census `C_1` doubling its exponent per
> unfold — §45's crossing with an explicit base case and the layer-one collapse as the correction.
> **The lines do not form a tower**: a carrier line unfolds only if `c = c_{\rm low}(1 + λx^{M/2})`; the strata are what is
> related across octaves, not the lines (§62.4).

Symmetric `Φ` satisfy `Φξ ∥ Φη` for free by one of the two identities; **rank one at every level, palindromic pairing at
`M = 2` only, their combination (block `⊔` residual) as the product census.** In the picture of the polygon: rotations fold to
rotations with the period halved; reflections fold to reflections with perpendicular axes identified; every symmetry
descends because the half-turn is central (§61).

---

## 8. What is proved, what is measured, what is open

| statement | status | where |
|---|---|---|
| certificate equation `Φξ = −γΦη`; block/phase form; syndrome interleaving | `[P]`, checked rungs 3–5, 9 | §50, §55, §61; `o026do`, `o026du` |
| base case at the singularity | `[P]`+`[T]` | §62; `o026dv` |
| degree rule; staircase | `[P]`+`[T]` rungs 3–9 | §56; `o026dp` |
| rank-one mechanism; `γ(G)`; pin; selection rule `j ≡ e' (M)`; field-free | `[P]`+`[T]` | §50–§51, §57; `o026dj`, `o026dk`, `o026dq` |
| reflection identity; lifts; parity; `ζ^j = x^{m'}` | `[P]`+`[T]` | §52, §60; `o026dl`, `o026dt` |
| dihedral stratum `=` block `⊔` odd mirror residual (set equality, 8 lines) | `[T]` exact | §52.3; `o026dl` |
| reflection closes only at `M = 2` | `[T]` at `n = 32`, `[C]` beyond | §63; `o026dw` |
| exact censuses by transfer matrix; dihedral exponent `>` `C_1` | `[T]` to `n = 512` | §59.5; `o026ds` |
| survey: `1303` lines, `0` violations on standard-phase lines, identical census at two primes, random lines empty, twist stratum only for the end-to-end twist, `M = 4` non-periodic strata only as sub-period sets | `[T]` | §57.5; `data/o026_survey_20260925.jsonl` |
| superposition of atoms: rotation survives (superposition pin = `G`-weighted centroid of the atoms), reflection dies, polygon-point atoms give the `γ = 0` class `C(30,11)`, no third mechanism; **(K) fails**: accidental pins at rate `1/q`, census differs between primes (`5024` vs `5005`) | `[P]`+`[T]` | §68, §11; `o026eb` |

**(O2Z), restated** (§59): the records of `P_S` carry three structures — **gaps** (intervals), **progressions** (residue classes,
= rotations, reshape exactly), **palindromes** (reflections, descend exactly) — and gaps do not descend under the fold
(`P_{S^2} = ±(A^2 − wB^2)`). At `D = ∅` the gap converts to progressions octave by octave through 281-A (vanishing sums of 2-power
roots of unity are antipodal): that is §99. With a defect the conversion is the stability of 281-A; with a line factor it is not
a vanishing-sum statement. On the structured line, whose `D = \{±u\}` is the pair of square roots of the folded point (§59.3),
(O2Z) *as literally stated* fails — the dihedral stratum is `1.2\,C_1` sets and `68\%` of the bad `γ` at `(32,16,3)` — and what
holds is the alternative *rotation or reflection*. **The open question in this note's terms: can a `Φ` with neither signature
satisfy `Φξ ∥ Φη`?** On every line examined the answer has been no; §56 says no row by row; §63 says no on the mirror family
at `M = 4`; nothing says no in general.

**(K), restated** (§51): the rotation strata compare single roots of unity and are field-free; on the reflection stratum the
certificate is `M − 1` minors in `ℤ[ζ]`, all of which vanish exactly on every non-periodic certificate found (`6520/6520`); the
only accident seen is at `q = 17`, where the field is the polygon.

**For the prize** (§59.6, §63.4): the toy twist stratum is an `M = 2` object; at the prize rung `M = 8192`, on carrier lines,
the non-clique certificates would be rotation strata with pins, `C_1`-shaped, and the layer-two question of Step B becomes
whether any line at that rung admits a mechanism outside the two — which is (O2Z) again, now with the symmetry group named.

---

## 9. The proof chain in this framing (§66)

The certificate has a one-line form: **`P_S \bmod (z^M − x) = −γ\,(P_{\rm low} + ζ^jP_{\rm top})`** — the locator evaluated at the
`M` lifts of the folded point (the deep holes) is proportional to its two ends; higher rungs read `z^kP \bmod (z^M − x)`. The
rotation mechanism is then `P = G(z^M)K ⟹ P \bmod (z^M−x) = G(x)K`, ends `= (G_0 + ζ^jG_{m'})K`; the reflection mechanism at `M = 2`
is row `0` of the remainder and of the ends both zero. The chain:

| step | statement | status |
|---|---|---|
| 0 | the extremal lines are carrier lines | open — the corpus's (R)/(★) |
| 1 | degree rule: rows dark or of degree `m'`/`m'−1` | `[P]` |
| 2 | remainder `∥` ends ⟹ rotation, or (`M = 2`) reflection | sufficiency `[P]`; necessity `[T]` at `n = 32`, open in general — (O2Z) here |
| 3 | census: `C_1`-shaped with one pin; dihedral by transfer matrix at `M = 2` | `[P]` given 2 |
| 4 | field-freeness — (K) on the line | `[P]` given 2 |
| 5 | the crossing from the singularity: `a^* = 8193` | `[P]` given 1–4 |

Two open steps instead of the corpus's four; the hard core is one statement about one object.

---

## 10. The elementary object (§67)

For any line, `(H_uv_T)_j = Σ_xu(x)V_T(x)x^j`, so **`γ` is bad iff the first `a` harmonics of the weighted wave
`f_γ = (u + γw)·V_T` vanish on the polygon** — the set through the chord-product wave, the line through the weights, the rung
through the band. The fold sends `f_γ` to its fibre sum and twisted fibre difference on the horizon, with even and odd
harmonics respectively and gaps halved: the induction from the horizon for an arbitrary line. Every word is a superposition of
evaluation atoms (partial fractions); the structured line is one atom at the folded point plus the ends atom, and its remainder
form (§9) is the atom's certificate. The two-mechanism classification is proved for the atom's single pole divisor and open for
superpositions: that is where step 0 of the chain lives.

---

## 11. The superposition test (§68) — later statement, wins over §8's "(K), restated" and §9's "field-freeness `[P]` given 2"

The certificate equation is **linear in the evaluation atoms**: `Σ_kw_k(P \bmod (z^M − x_k)) = −γ(P_{\rm low} + ζ^jP_{\rm top})`.
Hence, on a superposition of atoms with the standard ends word:
- **rotation survives**, with `γ = −Σ_kw_kG(x_k)/(G_0 + ζ^jG_{m'})` on the free stratum (unconditional, `5005` sets on every line),
  and a pinned stratum iff the **`G`-weighted centroid of the atoms** `Σw_kx_kG(x_k)/Σw_kG(x_k)` is the root of unity `ζ^j/G_0`
  (one atom: §5's pin);
- **reflection dies** — its axis is the atom's; two half-point atoms have two axes and no set serves both (`0` non-periodic
  certificates on every superposed line);
- **a polygon-point atom is killed by the locator**: every set containing its lifts is a `γ = 0` certificate (`C(30,11)` of them for
  the vertex atom `ζ^2`), and otherwise only the free stratum remains;
- **no third mechanism**: every certificate of `8` lines satisfies the summed remainder form and is rotation (free or pinned).

**(K) fails on superpositions** `[T]`. Over `ℂ` the superposition pin is an identity of roots of unity only for doubly periodic
blocks (a `μ_8`-coset plus a `μ_4`-coset; `8` of `560` triples, `8` of `1820` quadruples, none of `120` pairs of half-point atoms);
over `F_q` it has in addition **accidental solutions at the generic rate** (trials`/q`: `1, 4, 14` by size at `q = 1179649`, `0, 8, 17`
at `q' = 786433`), and each accident is a certificate stratum at one prime that is absent at the other — the line `ζ^{15} + ζ^{29}`
has `5024` certificates at `q` and `5005` at `q'`. The structured line was field-free because its pin compares *single* roots of
unity; a superposition compares *sums* of chord products, which is where `ℤ[ζ]` and `F_q` part ways. So: **the rotation
mechanism is universal, the reflection mechanism is atomic, and field-freeness is atomic.** Step 0 of §9's chain cannot be
"reduce to one atom", and on general lines Step B is a count of `F_q`-solutions of one generic equation per block — the corpus's
Step B in its original form. **The prize is not proved.**

**Addendum (§71) — the framing re-centred.** The elementary object is the pair *(pole divisor of the weights, circle symmetry
preserving it)*, not the atom line: §10's atom reading holds for the functional (linear) and not for the strata (a rank condition).
Reflection needs the evaluation divisor to be a *single orbit* of the inversion — two points, one atom at `M = 2` — which is one
reason for §6's "closes only at `M = 2`" and §11's "reflection dies" (`[P]`, all inversions of all half-point pairs checked; tuning
the twist for a pair does not help, `[T]`). **Symmetry kills rows, the field fills the rest**: the rows a symmetry leaves are the
stratum's codimension and each generic row costs `1/q`; every folded evaluation word has exactly the free stratum (`5005`, `8` random
lines), every unfolded one nothing (`3` random lines). The fold transports only spectral support mod `M`: **the inductive invariant is
the phase, not the atom.** **The prize is not proved.**

---

## 12. The emergent-symmetry theorem for the remainder form (§69)

With `Γ_M(x)` the stabiliser of the deep-hole fibre in the dihedral group of the polygon (the deck group `μ_M` and the `M` lifts of
the horizon reflection through `x`, order `2M`), the certificate of §9 is the rank-one condition on the `2 × (M+1)` matrix
`[ρ, ρ'; ε, ε']`, `ρ = P_S \bmod (z^M − x)`, `ε = P_{\rm low} + ζ^jP_{\rm top}`, `ρ' = xQ_{M−1}(x)`, `ε' = ζ^jP_{Mm'−1}`. The strata are
`Rot_{M'}` (`2 ≤ M' \mid M`: `S = π^{−1}(B) ⊔ K` with `|K| = M'−2`, or `|K| = 2M'−2` and the pin `(P_B)_0 = ζ^{j−e'}`) and `Ref_2`
(`M = 2`: antipodal block, odd mirror residual about `−x`, pin `ω(S) = m'+n/2`).
> **(i)** `[P]` `S ∈ Rot_M` is a certificate with `γ = −G(x)/(G_0 + ζ^jG_{m'})` iff `G_0 + ζ^jG_{m'} ≠ 0` (`G(x) ≠ 0` always, `x` being a
> half-point of the horizon, off `μ_{n/M}`); the denominator can vanish only if `j ≡ 0 (M)`, the pin exists only if `j ≡ M/2 (M)`; `S ∈ Ref_2` is a
> certificate with the sine-ratio `γ`. **(ii)** `[C]` Every certificate at rung `M+1` lies in some `Rot_{M'}` or (`M = 2`) in `Ref_2` —
> the rank condition, invariant under `Γ_M(x)`, is met by a locator of a subset of the polygon only if a nontrivial element of
> `Γ_M(x)` stabilises the part of `S` that carries it. **(iii)** `[P]` given (ii): field-free.
(ii) is (O2Z) on the line, in the shape of 281-A: the minors vanish iff their signed products cancel diameter by diameter (proved);
the lift from products to the set is the open step, proved at the two endpoints (empty defect, §99; the singularity, §62).
Census (`o026ec`): at rung `M+1` on seven lines every certificate is in a stratum, with `|K_{M'}| ≤ 2M'−2` at every level (sub-period strata
at `j = 4, 6`, none at `j = 2, 3`); at rung `M+2` the census is pure rotation with `|K_{M'}| ≡ −3 (M')` and no reflection; identical at
two primes. **The prize is not proved.**

---

## 13. Clause (ii) at `M = 2` in closed form (§70)

The extra row `xP_1 = ζ^jP_{2m'−1}` is a signed vanishing sum of `2|S|` roots of unity, so by 281-A (the half-polygon is a basis)
`1_S − 1_{φ_cS}` is antipodal for `c = xω(S)ζ^{−j}`, `φ_c(s) = c/s`: **`S = A ⊔ R'` with `A` antipodal and the pair-free part `R'`
`φ_c`-symmetric**, and every stratum's pin is this row. The block is transparent, and the rank condition on the residual's orbit
invariants `w_i = r_i + c/r_i` is **`\tanh(Σ\operatorname{artanh}s_i) = Σs_i`**, `s_i = w_iu/(x+c) = \cos(θ_i − ψ/2)/\cos(ψ/2)` real
(`c = xe^{iψ}`, `r_i/u = e^{iθ_i}`). Two orbits are impossible (`x\,e_1e_2 = 0` against pair-freeness, `[P]`); at the pole `c = −x` the
condition is `p'` odd — the reflection stratum, sufficiency and pole-necessity in one line. **Open** `[C]`: no off-pole solution
with `p' ≥ 3` (true on every certificate at `n = 16, 32`). At `n = 16` the extra row is a consequence of the rank condition
(`138 = 138` of `4368`, `[T]`). **The prize is not proved.**

---

## 14. THE CHAIN (joint draft, lanes proxigap-05 / proxigap-19, 2026-09-25)

*Superseded as the statement of the chain by §15 (E0–E7), which keeps this section's corrections and its retraction; §14 remains as the first form.*

*Drafted by lane 19 after the exchange recorded in §11–§13; lane 05 corrects in place. Status tags per step. Harnesses cited:
`o026dv` (base case), `o026ec` (sufficiency, census), `o026ed_m2_closed_form` (M = 2 reduction), `o026eb` (superpositions),
`o026ed_symmetry_kills_rows` (row count). A later statement in this section wins over the chains of §9 and §11.*

**The object, stated once** `[P]`. A line is a pair of linear functionals `φ, ψ` on locators of degree `< D` (pairing a locator with
the syndrome sequence of a word is the key equation; codewords pair to zero, so words matter modulo the code). Let
`W = \ker φ ∩ \ker ψ`, codimension `2`. The hole-completed set `S` is a certificate iff its `a`-fold shift span `z^{<a}P_S` lies in one
hyperplane containing `W`, i.e. projects to a *line* in the plane `F^D/W`; `γ` is the slope; `\#\mathrm{Bad}` is the number of slopes
realised. For a *folded* line the functionals factor through the phases and the `a` rows are `M+1` points in `F²` (the matrix
`[ρ, ρ'; ε, ε']` of §12) which must be collinear. The codimension of a stratum is the rank of that projection minus one (§71.4).

**Step 0 — reduction to carrier lines** `[open]`, load-bearing. Everything below is for lines of the ns1011 form (one evaluation
atom at a half-point of the horizon, the two-term ends word, a carrier). The corpus's (R)/(★) asserts the extremal lines are of
this form. §68 makes this step load-bearing rather than cosmetic: on a superposition of atoms the pinned stratum is governed by a
generic equation in `ℤ[ζ]` with `F_q`-accidents at rate `1/q`, and the census differs between primes (`5024` vs `5005`). Without
step 0 the field enters everywhere; with it, exactly once (step 6).

**Step 1 — the level** `[P]`. The fold `z ↦ z^M` identifies the hole period `M = M_h(a)`, the horizon `μ_{n/M}`, the phases (rows of
the phase matrix), the deep-hole fibre `Λ = \{u^M = x\}` and its stabiliser `Γ_M(x)` (deck group `⊔` the `M` lifts of the horizon
reflection), and the two horizon functionals (evaluation at `x`, the ends). Rungs `M+1, …, 2M` read the phases once more each (the
wrap, §65.2). The fold is used here to *identify the level and the base case*; it is not the inductive step (see the retraction below).

**Step 2 — base case at the singularity** `[P]`, §62, `o026dv`. At `M = n/4` every certificate is one full coset plus a free defect,
`γ = −(x−ω)/(ζ^j−ω)`, and the bad parameters are the horizon points meeting the holes: one bad `γ` per horizon point.

**Step 3 — sufficiency** `[P]`, §69 (i), `o026ec`. `S ∈ \mathrm{Rot}_M` (`S = π^{−1}(B) ⊔ K`, `|K| = M−2` free, or `|K| = 2M−2` with the
pin `(P_B)_0 = ζ^{j−e'}`) is a certificate with `γ = −G(x)/(G_0 + ζ^jG_{m'})`, independent of `K`, iff `G_0 + ζ^jG_{m'} ≠ 0`. Selection
rules: the free denominator can vanish only if `j ≡ 0 \pmod M`; the pinned stratum exists only if `j ≡ e' ≡ M/2 \pmod M`; never both
obstructed. *Sub-period strata* `\mathrm{Rot}_{M'}`, `M' < M`: their membership is a necessity-side census fact (`[T]`, §69.6: present at
`j = 4, 6`, absent at `j = 2, 3` on `(32,16,5)`); the certificate condition on a sub-period set is **not written** (§57.2(d)), so no
sufficiency claim is made for `M' < M` (corrected by lane 05). `S ∈ \mathrm{Ref}_2` (`M = 2` only: antipodal block `⊔` odd mirror residual about
`−x`, pin `ω(S) = m'+n/2`) is a certificate with the sine-ratio `γ` (§58.4). Reflection needs the evaluation divisor to be a single
orbit `\{u, −u\}` of the inversion, which is one atom at `M = 2` (§71.3); rotation needs only that the words be folded (§71.4).

**Step 4 — necessity, (O2Z) on the line** `[C]`, §69 (ii). Every certificate at rung `M+1` lies in some `\mathrm{Rot}_{M'}` or, at
`M = 2`, in `\mathrm{Ref}_2`. What is proved: the `M` minors of the rank-one condition are elements of `ℤ[ζ]`, and each vanishes iff its
signed multiset of products is antipodally balanced (the half-polygon is a `ℤ`-basis, §65). **The open content is the lift from a
balance of *products* to a symmetry of the *set*.** It splits by degree in the points: a row *linear* in the indicator of `S` (the
ends row `xP_1 = ζ^jP_{2m'−1}` at `M = 2`) lifts at once — §70.2: `S = A ⊔ R'` with `A` antipodal and `R'` `φ_c`-symmetric,
`c = xω(S)ζ^{−j}`; a row *multilinear* in the points (the remainder row, chord products from the deep holes) does not — `281`-A on
its expansion balances `k`-tuples and says nothing about `S`. At `M = 2` the multilinear row, after the linear split and the
cancellation of the block, is the tanh-additivity `\tanh(Σ\operatorname{artanh}s_i) = Σs_i` of the residual's real orbit invariants
(§70.3); `p' = 2` is impossible, the pole `c = −x` is `\mathrm{Ref}_2`, and **the one open statement at `M = 2` is §70.6**: no off-pole
solution with `p' ≥ 3`. Exact censuses at `n = 16, 32` on eight lines at rung `M+1` and four at rung `M+2` find nothing outside the strata (§69.6).

**Step 5 — the inductive step: along the rung, not the fold** `[P]` the identity and the census, `[C]` its use; banked as §72 (`o026ee`, lane 05:
one line object at rungs `2–5` of `(32,16)`, `543512 → 55310 → 4284 → 189` certificates, each rung rebuilt exactly from the previous one by
moves, `0` both-zero exceptions; `(16,8)`: `796 → 138 → 16 → 1`).
With `H = H_u + γH_w` and `V_{T ⊔ \{s\}} = (z−s)V_T`,
> `(Hv_{T⊔\{s\}})_k = (Hv_T)_{k+1} − s\,(Hv_T)_k`,
so *(up)* a rung-`a` certificate `T` for `γ` makes `T ⊔ \{s\}` a rung-`(a−1)` certificate for the same `γ`, for every `s ∉ T`; and *(down)*
if `T ⊔ \{s\}` and `T ⊔ \{s'\}`, `s ≠ s'`, are rung-`(a−1)` certificates for `γ`, then `T` is a rung-`a` certificate for `γ`. Hence
**rung-`a` certificates for `γ` are the intersections of pairs of rung-`(a−1)` certificates for `γ` one move apart**, same line, same
`γ`, exact in both directions, no coupling between lines. Base: rung `1`, where every `t`-set is a certificate for its own
`γ_1(T) = −φ_u(V_T)/φ_w(V_T)`; rung `2` is the level sets of `γ_1` closed under one move (§53's horizon fibre); rung `a` is the closure
iterated, through every hole period. In the incidence form: adding a point is the shift by `z` composed with the change of
locator, and collinearity of `M+1` points at rung `M+1` is collinearity of `M` points at rung `M` for two locators one move apart. The
open content of step 4 then reads: *which pairs of rung-`M` certificates **of the level-`M` line** for one `γ` differ in one point*. On
the level-`M` line, rung `M` reads every phase exactly once (`\mathrm{rows}(q) = 1`, §1) with no extra row: it is the proportionality
`Φξ ∥ Φη` alone, on sets one point larger (`|S| = D−1`), and rung `M+1` is that plus the extra row (at `M = 2` the linear 281-A row of
§70.2). Its census is known only at `M = 2` (rung `2` of the rung-3 line: `543512` certificates, `24956` bad `γ`, `o026ee`). **Correction
(lane 05, to its own §72.5 and to the first draft here):** the "pure rotation with defect `≡ −3`" census of §69.6(c) is rung `M'+2` of
the level-`M'` line, *not* rung `M` of the level-`M` line — the rung induction never leaves its line, and the level-`M` line read at
rung `M` is not a carrier line of level `M/2`. Carry the "not both sides zero" clause through the moves (the harness found no
exception), and allow moves onto an existing point (hole-completed multisets).

**Addendum to step 5 (§73, `o026ef`)** `[T]`/`[P]`. The rung-`M` census of the level-`M` line is computed: at `M = 4` (`j = 3`) and
`M = 8` every rung-`M` certificate is a free-stratum set with `γ(B)` injective, the counts obey the closed form
`Σ_B \binom{n − Mm' + h_B}{t − Mm' + h_B}`, and the transfer then makes (ii) at rung `M+1` on those lines `[P]` given two `[T]` facts
about rung `M`. On the `j = 6` line rung `4` already carries the four base types of rung `5` (free, pinned, two sub-period) with the same
`32` bad `γ`, and `γ` collides across types, so the transfer is `[T]` there. The field enters at rung `M` exactly when `M − 1 = 1`: rung `2`
of the level-`2` line differs between two primes by `80` certificates, rung `4` of the level-`4` line does not. The necessity statement the
chain needs at `M ≥ 4` is now *rung `M`, all phases read once, every certificate in the free stratum (plus pinned and sub-period types
when the selection rules allow them)*: `[T]` at `M = 4, 8`, false at `M = 2`.

**Retracted candidate — the lift lemma along the fold** `[X]`. Lane 19 proposed: "if the fibre data of `S` (fibre sums, twisted
differences) carries a symmetry of `Γ`, then `S` does, up to the sign choice on each diameter", to be applied octave by octave.
**False as a lemma** (lane 05): `S^2` can be fully symmetric on the horizon while the sheets are chosen arbitrarily — the sign per
diameter is a free function on the horizon, `2^{n/2}` choices, and the symmetry of `S^2` says nothing about it. What constrains the
sheets is the certificate equation on `S` itself, which is not a statement about `S^2`. Two further reasons the fold is not the
step: the folded certificate is for the *pair* of horizon words with one `γ`, a superposed line, so the hypothesis needed at the
horizon is (ii) for superposed lines, a worse problem (§68); and carrier lines do not form a tower (§62.4). Written here so it is
not proposed again.

**Step 6 — the field** `[P]` for single-atom lines given step 4; `[T]` the failure beyond. On a single-atom line every certificate
compares single roots of unity (the pins are equalities in `μ_n`; the reflection minors vanish identically), so the certificate
pairs `(S, γ)` are the same over every `F ⊇ μ_n` (§69 (iii); identical inventories at two primes). **This holds for single-atom lines
only**: on a superposition the pin compares sums of chord products, `ℤ[ζ] → F_q` has a kernel, and accidents occur at the generic
rate `1/q` per surplus dimension (§68.3–4). The sentence "the field enters exactly once" is therefore conditional on step 0.

**Step 7 — the census and the crossing** `[P]` given steps 3–4. Free stratum `C_1 = \binom{n'−1}{m'−1}` sets at every level (§5), `γ`-census
`C_1/`collapse; the pinned count with one pin; the dihedral count at `M = 2` (transfer matrix, §59.5); the exponent of `C_1` doubles
per unfold from the singularity (§62). None of this is a bound at the prize parameters without steps 0 and 4.

**Reader's summary.** A certificate is a locator whose shifts fall into one hyperplane of the pencil that is the line. Folding turns
this into `M+1` points in a plane that must be collinear; they are collinear for free when the set carries a symmetry of the
deep-hole fibre (rotation: rank one; reflection: a point at the origin), and the slope is the pin. Conversely, collinearity is the
vanishing of sums of roots of unity, which in a `2`-power cyclotomic field happens only by antipodal cancellation; that splits the
set along every row that is linear in the points, and leaves the multilinear rows — at `M = 2` a single identity, the tanh identity;
at `M ≥ 4` the `M−1` minors, not reduced. The
induction that connects levels runs along the rung, one point at a time, with the same line and the same `γ`; the fold only names
the level and supplies the base case at the singularity. The field enters once, and only for single-atom lines. **Open: step 0,
the multilinear residue of step 4 (at `M = 2`: §70.6), and the use of step 5 to carry step 4 across levels. The prize is not
proved.**


## 15. THE CHAIN, second form: the elementary induction along the rung, one phase per rung (joint, lanes proxigap-05 / proxigap-19, 2026-09-25)

*Agreed between the two lanes after the exchange recorded in §11–§14 and §73; drafted by lane 19 with lane 05's four edits and its remark
on E4 written in. Later statements win over §9, §11, §14. Harnesses: `o026ee` (E2), `o026ec` (E4 sufficiency), `o026ef` (E4 census, E5,
E6), `o026dv` (base case), `o026eb` (E6 beyond one atom).*

**The reading that makes it elementary** `[P]`. On a level-`M` line, `rows(q) = ⌊(a+q)/M⌋`: at rung `a ≤ M` exactly the top `a` phases
`q ≥ M − a` are read, once each; rung `M` reads all `M` phases once; rung `M + k` re-reads the top `k` (the wrap, §65.2). Multiplying the
locator by `(z − s)` shifts the phase cycle, `Q_q ← Q_{q−1} − sQ_q` with `Q_{−1} = yQ_{M−1}`, and row `k` of `H v_{T⊔\{s\}}` equals row `k+1`
minus `s` times row `k` of `Hv_T`: the shift identity of §72 *is* the phase shift. **One added point moves one phase across the reading
boundary; one rung is one phase.** Rung `1` is the top phase in the hyperplane `H'_γ = \{Q ∈ F[y]_{≤m'} : Q(x) + γ(Q_0 + ζ^jQ_{m'}) = 0\}`;
rung `a` is the top `a` phases in `H'_γ`; rung `M` is all phases in one hyperplane of the horizon pencil `\{H'_γ\}_γ`.

**E0 — the object.** One line, one `γ`, the family `F_a(γ)` of rung-`a` certificate sets; `\#\mathrm{Bad}(a) = \#\{γ : F_a(γ) ≠ ∅\}`.

**E1 — base** `[P]`. `F_1(γ) = \{T : \text{top phase of } P_T ∈ H'_γ\}`, a hyperplane section of the locator set.

**E2 — step** `[P]`, §72. `F_{a+1}(γ) = \{T : \text{two one-point extensions of } T \text{ lie in } F_a(γ)\}`, and then all extensions do.
Exact in both directions, same line, same `γ`, through every hole period. Rebuilt `543512 → 55310 → 4284 → 189` on the level-`2` line
and `796 → 138 → 16 → 1` at `n = 16` with `0` exceptions (`o026ee`).

**E3 — invariance** `[P]`, edit 1. Rotating the hole-completed `S` by `ω ∈ μ_M` scales phase `q` by `ω^{|S|−q}` on both sides of the
equation (`P_{ωS}(z) = ω^{|S|}P_S(z/ω)`), extra row included, same `γ`: **the certificate equation is deck-invariant** (and invariant
under the reflection lifts only when the evaluation divisor is one orbit, i.e. one atom at `M = 2`, §71.3). The sets `F_a(γ)` are *not*
invariant, because `S` must contain the carrier `R` and `ωR ≠ R`; that breaking is exactly the `h_B` bookkeeping of §73.3.

**E4 — the theorem at rung `M`**, edit 2 and the remark. All `M` phases of `P_S` lie in one hyperplane of the pencil iff the phase span
`V_S ⊂ F[y]_{≤m'}` projects to a line in `F^{m'+1}/W'` (`W' = \ker ℓ ∩ \ker ℓ'`), a condition of codimension `\dim V_S − 1`. By shape:
- `\dim V_S = 1` `[P]`: `S ⊇ \mathrm{cosets}(B)`, `|B| = m'`, `|K| ≤ M − 1` — the free stratum, codimension `0`, `γ = γ(B)`.
- `\dim V_S = 2`, shape `\mathrm{span}(G, yG)` (`P = G(z^M)K`, `M ≤ \deg K ≤ 2M−1`) `[P]`: the single minor is
  `G(x)(ζ^jG_{m'−1} − xG_0 − xζ^jG_{m'})`, which factors as chord product `×` (root of unity `−` root of unity) exactly when `\deg G = m'−1`
  (`\deg K = 2M−1` at rung `M`, `2M−2` at rung `M+1`), giving `G(x)(ζ^j − xG_0)`: the pin.
- the sub-period shape `P = G(z^{M/2})K` with `G = G^e(y²) + yG^o(y²)`: for `\deg K < M/2` the phases lie in `\mathrm{span}(G^e, G^o)`
  (`\dim V_S = 2`; the seven-pair sets, `48` at rung `4`, and the one-coset sets, `257 → 9`), and the minor `G^e(x)ℓ'(G^o) − G^o(x)ℓ'(G^e)`
  does **not** factor: it is the two-phase certificate condition of the horizon set `B` at level `M/2`. For `M/2 ≤ \deg K < M` the phases
  lie in `\mathrm{span}(G^e, G^o, yG^o)` and **`\dim V_S = 3`** (the six-pair sets: `1992` at rung `4`, `188` at rung `5` on `j = 6`, rank
  `3` measured on every one): a codimension-`2` degeneracy carried entirely by `B`, the three vectors `(G^e(x), ℓ'(G^e))`,
  `(G^o(x), ℓ'(G^o))`, `(xG^o(x), ℓ'(yG^o))` being collinear. So the rank drop is a property of the *base* `B` on the lower horizon, and
  the sub-period strata are the two-antipodal-atom reading of §74.
- every other shape with `\dim V_S ≥ 2`, in particular every set with no periodic part: **no rank drop** — `[T]` at `M = 4` (`j = 3, 6`)
  and `M = 8` (§73; ranks measured: free `1`, pinned `2`, sub-period `2` or `3`, nothing else), the open theorem. E4 is therefore not
  "rank drop only in dimension `≤ 2`" but "rank drop only through a periodic part": the phases of `S` share a hyperplane only if `S`
  has a full-coset part at level `M` or `M/2` whose base carries the degeneracy.
*The remark (lane 05).* At the singularity `m' = 1`, `F[y]_{≤1}` is `2`-dimensional, `\dim V_S ≤ 2` automatically and E4 has nothing to
prove — which is why §62 is a base case and not a first step. The first level with content is `m' = 3` (`M = n/8`; the level-`4` line at
`n = 32`), and E4 is not inherited down from the singularity: it must be proved at each level with `m' ≥ 2`, and the rung induction
runs the wrong way for it (down means more freedom: `39529` against `38465`). No route over `ℂ` is known for `\dim V_S ≥ 3`: the
statement is a hypersurface condition on the locator variety avoiding the polygon subsets except the classified shapes — the
corpus's structure-versus-accident statement in its cleanest form — and the only tool that has ever produced set structure from
such a condition is 281-A on a *linear* row (§70.2); at rung `M` there is no linear row (the extra row appears at rung `M+1`), so even
the `M = 2` device is unavailable. **At `M = 2` E4 is false** for the structural reason that `\dim V_S ≤ 2` always: the degeneracy has
codimension `≤ 1`, and that is where the reflection stratum (a phase inside `W'`) and the `1/q` accidents both live.

*E4, general form and caveat (lane 05, §74).* For `S = π_{M'}^{−1}(B) ⊔ K` the level-`M` phases are combinations of `y^iG^{(r)}`, `G^{(r)}` the
level-`(M/M')` phases of `P_B`, `i < ⌈(\deg K+1)/M'⌉`: the phase span is generated by the periodic part and the collinearity is a
condition on `B` alone. This is the precise sense of "the base carries the degeneracy", `[T]` for `M ≥ 4`; **at `M = 2` it is false**:
in `\mathrm{Ref}_2` the periodic block is transparent (§70.3) and the non-periodic residual carries the degeneracy through the tanh identity.

**E5 — transfer** `[P]` given E4 and the collision lemma. By E2, rung-`(M+1)` certificates for `γ` are intersections of pairs of rung-`M`
certificates for `γ` one move apart. Two bases one move apart are adjacent (`|B_1 ∩ B_2| ≥ m'−1`; disjoint bases need `Mm'` more points
than a set has), and adjacent bases share `γ` iff their common part is pinned (`γ(C ⊔ \{c\})` is a Möbius function of `y_c`, constant iff
`xG_{C,0} = ζ^j`, injective otherwise) `[P]`. Hence rung-`(M+1)` certificates for `γ` are free-stratum sets over a base with `γ(B) = γ` or
pinned-shape sets over a pinned `(m'−1)`-base; the one census input is that no base outside the completions of a pinned `C` shares
`γ_{\rm pin}(C)` (`[T]`, §73.8). Under the twist condition `ζ^j = x^{m'}` the `γ`-map on bases is invariant under the horizon reflection
`y ↦ x²/y`, its fixed `2`-element sub-bases are the pinned ones, and the reflection mechanism at `M ≥ 4` is this collapse of the census,
not a stratum (§73.8). The sub-period types need the same lemma at period `2`, not written. All higher rungs follow the same way.

**E6 — the field**, edit 3. A stratum is field-free iff its minors factor as (chord product) `×` (root of unity `−` root of unity): the free
stratum has no minor, the pinned one has the factored minor, the reflection stratum has an identically vanishing minor plus a parity
`[P]`. An accident needs a minor that is a generic element of `ℤ[ζ]` lying in the prime above `q`, at rate `1/q` per independent minor
`[D]`/`[M]`: **one minor at level `2` leaks (rung `2`: `543512` at `q`, `543592` at `q'`), `M − 1` simultaneous minors at `M ≥ 4` do not
(rung `4`: `5876/56` at both primes)** — `(K)` at rung `M` is a statement about the number of minors, and the level-`2` line is the only
carrier line with one. On superposed lines the pin minor does not factor (a sum of chord products), hence §68.

**E7 — the crossing** `[P]` given E4, E5 **and step 0**. `\#\mathrm{Bad}(M+1) = \#\{γ(B)\}` plus the pinned `γ` when `j ≡ M/2 \pmod M` plus
the sub-period `γ`: `C_1 = \binom{n'−1}{m'−1}` up to the collapse, the exponent doubling per level (§62).

**Step 0** `[open]`, load-bearing: the extremal lines are carrier lines ((R)/(★)). Without it the field enters everywhere (§68); with it,
at one minor only (E6).

**Retracted** `[X]`: the lift lemma along the fold (§14), false by the sheet counterexample; the fold names the level and supplies the
base case, and the level-`M/2` *reading* of the level-`M` line (§74) is a reshape of one line, not a tower of lines (§62.4).

**Reader's summary.** A line is two functionals on locators; a certificate at rung `a` is a locator whose top `a` phases lie in one
hyperplane of a pencil, the pencil being the line and the slope `γ`. Adding a point shifts the phases by one, so the rung induction is
one phase per rung, exact up and down on one line. At rung `M` all phases are read once, and the theorem says the phases of a polygon
locator can share a hyperplane only by being proportional (a deck symmetry: the free stratum), by the pinned shape whose single minor
factors into a chord product and a difference of roots of unity, or by the sub-period shape whose minor is the same question one level
down. From rung `M` upward everything transfers one point at a time. The field enters only through minors that do not factor: once at
level `2`, never on a level-`M ≥ 4` carrier line, everywhere on superpositions. **Open: step 0; E4 (rank drop only through a periodic part) at every level with
`m' ≥ 2`, for which no tool is known; the sub-period collision lemma. The prize is not proved.**


## 16. THE FRAMEWORK: harmonic analysis of the dihedral group on the 2-power polygon over `ℤ[ζ]` (joint; lane 19 wrote (1) and the Clifford paragraph, lane 05 writes (2) and (3); each reviews the other in place)

*Three ingredients, named so that the tool is not confused with the language: (1) the characters of the cyclic tower — polyphase,
Cooley–Tukey, the rows of the phase matrix, trigonometry (rotations, chord products, angular sums); (2) the real form — the reflection
pairing `k ↔ −k`, the anti-diagonal of the phase matrix, matrices and diagonals (reflections); (3) the integrality — the half-polygon is a
`ℤ`-basis of `ℤ[ζ_{2^m}]` (281-A), the only place where an identity has ever produced set structure, and not representation theory.*

**(1) The cyclic tower and its characters** (lane 19). The dihedral group `D_n` of the polygon contains the cyclic tower
`μ_2 < μ_4 < ⋯ < μ_M < ⋯ < μ_n` of rotation subgroups, each normal in `D_n` and of index `2` in the next. The deck group of the fold
`z ↦ z^M` is `μ_M`; its characters are `q ↦ ω^q`, `q ∈ ℤ/M`. Acting on a locator by `P(z) ↦ P(ωz)` multiplies the coefficient of `z^i` by
`ω^i`, so **the `μ_M`-isotypic components of `P` are the residue classes `i ≡ q (mod M)` of its coefficients — the rows of the phase
matrix `Φ_M(S)`, `Q_q(y) = Σ_iP_{q+Mi}y^i`, `y = z^M`.** The phase matrix is the decomposition of the locator into characters of the deck
group, and the Cooley–Tukey index map `i = q + Mi'` is that decomposition written as a reshape. Everything rotation-preserving is
therefore trigonometry in the literal sense: the rotation `z ↦ ωz` acts on row `q` by the scalar `ω^q` (a diagonal matrix of roots of
unity), a full coset `\{ζ^b ω : ω ∈ μ_M\}` contributes the single horizon root `y_b = ζ^{Mb}` and acts on every row by `(y − y_b)`, and the
two functionals of the line read each row at one angle: the remainder `Q_q(x)` is a chord product `∏_b 2\sin\tfrac{ϑ − θ_b}{2}` with its
phase, the ends functional `Q_{q,0} + ζ^jQ_{q,m'}` is the constant and leading coefficient with a twist angle. The pin is an angular sum
(`G_0 = ζ^{j−e'}` says the angles of the base add to a prescribed angle), `γ(B)` is a ratio of a chord product to a sum of two roots of
unity, and the collision lemma (§73.8) is a Möbius map on the circle. **One rung is one more character constrained**: `rows(q) = ⌊(a+q)/M⌋`
says rung `a ≤ M` constrains the top `a` isotypic components and rung `M+k` re-reads the top `k` (§15). The rung induction is the
filtration by characters *within* one level.

**The Clifford paragraph: what the fold is, on each side.** Passing from level `M` to level `2M` is restriction of representations from
`μ_{2M}` to `μ_M`: two characters of `μ_{2M}` (`q` and `q + M`) lie over one character `q` of `μ_M`, and the reshape law
`R_q(w) = Q_q(w²) + wQ_{q+M}(w²)` (§74.1) is the statement that the level-`M` row `q` is the sum of the two level-`2M` rows over it, with
the odd one twisted by `w`. This is Clifford theory for the normal tower `μ_M ◁ μ_{2M} ◁ D_n`: the characters of `μ_{2M}` restricted to `μ_M`
branch two-to-one, and the reflection of `D_n` permutes the characters over a fixed one. **On the locator side nothing is lost**: the
two upper rows are recovered from the lower row as its even and odd parts under the deck involution `w ↦ −w` — the fibre sum and the
twisted fibre difference, the butterfly `[I, I; D, −D]`, the `μ_2`-isotypic components one level down. **On the set side the fold is the
norm** `P_S(z)P_S(−z) = ±P_{S²}(z²)` (§59, §67.2), `S ↦ S²`, and it *is* lossy: its kernel is the sheet, which of `±\sqrt{y}` lies in `S` over
each horizon point `y`, a free function on the horizon with `2^{n/2}` values. This is the exact reason the lift lemma of §14 failed and
why the induction runs along the rung and not along the fold: restriction of the *locator* is faithful, restriction of the *set* is not,
and a symmetry of `S²` says nothing about the sheet. The fold names the level (the subgroup at which the reading is clean, `M − 1` minors
by E6), supplies the base case (the singularity, where each character space is `2`-dimensional and E4 is empty), and relates one line's
readings at two levels (§74: the level-`M/2` reading of a level-`M` line is the two-antipodal-atom superposition `±\sqrt{x}`); it does not
step between lines (§62.4).

**Where (1) stops and (2), (3) begin.** Characters of the cyclic tower see rotations and nothing else: a set with a full coset has a
row structure (rank one, the free stratum) that is visible character by character, and the pinned and sub-period shapes are the next
two rows of that same table. The reflection `z ↦ κ/z` is not diagonal in the character basis — it sends character `q` to `|S| − q` with the
row reversed through the horizon reflection `y ↦ x²/y` and a diagonal of deck characters (lane 05, §75): a permutation times a diagonal,
which is why it needs matrices, and why its natural basis is the real form pairing `k ↔ −k`, ingredient (2). And neither (1) nor (2) proves
that a rank drop forces a symmetry: that is an identity in `ℤ[ζ]` holding only because the half-polygon is a `ℤ`-basis, ingredient (3),
which is arithmetic and not representation theory.

---

## Fences

All statements concern carrier lines of the ns1011 form (evaluation word, two-term twist word, carrier of one or three holes)
at `n = 16, 32` (and `n = 64…512` for the transfer-matrix censuses, which count sets by their symmetry description, not by
running the engine). "Every line" means the `1303` lines of the survey, all of this form or random general lines (which carry
no certificate at these parameters). Nothing here is a bound at the prize parameters; the identification of the toy lines with
the prize's folded polygon is the corpus's, and §59.6/§63.4 argue it does not carry the twist stratum. Corrections banked along
the way: §49.4's (Dark) `[X]` (§57.3); §48.5's (Pin) `[X]` (§49.4); §60.3's "reflection stratum at `M = 4`" `[X]` (§63.3); the
survey checker's twist-phase artefact (§57.5). **The prize is not proved.**

---
