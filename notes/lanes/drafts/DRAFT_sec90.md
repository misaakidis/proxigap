# DRAFT for the gate — image note §90 (the core problem on the error side; the stabiliser of a line in the holomorph)

*Sent whole to Lane R together with the rewritten §89.4. Header contract: tags and field tags on every item, `fold:` / `place:`
lines on every `[P]`. Harness: `experiments/o026fg_core_and_holomorph.py` (~5 min, passes, exit 0). Nothing here is committed.*

---

## 90. The core problem on the error side: a hole-completed structured line is the pull-back of a horizon line, a set certificate is a codeword of degree `≤ N − M` agreeing with a fibre-constant word, the certificates of one `γ` are stars over the exact error supports of a short list of codewords; the error support is a union of cosets of `μ_P` iff the codeword is a polynomial in `z^P`, so the core statement is "every close codeword is even"; on every set certificate at `n = 32`, `M = 4, 8` the codeword is a polynomial in `z^{M/2}`; the affine maps `s ↦ ζ^cs^k` act on the twist defect `θ = j − m'e'` by `θ ↦ kθ`, and `θ` is the angle of the phase law (2026-09-27; `[P]`/`[T]`/`[C]`; lane 05, the fold lemma Lane R's)

*Asked to continue symbolically, targeting the fundamental core problem directly. Gated by Lane R (R20). `S` is the hole-completed
set and is assumed to be a **set**, i.e. the holes lie outside `T` (Lemma A1's hypothesis `T ∩ Z = ∅`); the certificates with a hole
inside `T` — Lane A's **hole-blind** certificates (A1, A8.3) — are outside this section, see 90.4; `n' = n/M`, `m' = n'/2 − 1`, `N = D = n/2`; `x = ζ^{e'}`, `e' = (M/2)e`, `e` odd; `h_i(γ) = x^i + γ(δ_{i,0} + ζ^jδ_{i,m'})`.*

**90.1 The hole-completed line is a pull-back** `[P]` `⟨any⟩`. `fold: → Lane A's Lemma A1 with Z = R, applied to the carrier line
c(X)U(X^M) of core note §0; new here is the explicit ρ_γ; place: → none.` The rows of a hole-completed certificate are `Θ_γ(z^kP_S)`, `k < a`, with
`Θ_γ(P) = Σ_{i ≤ m'}h_i(γ)P_{M−1+Mi}` (row `k ≤ M−1` is the phase `q = M−1−k` against `h_γ`, row `M` is the extra row). `Θ_γ` is the
functional of the word
> **`r_γ = π^*ρ_γ`, `ρ_γ(w) = n^{−1}Σ_{i ≤ m'}h_i(γ)\,w^{n'−1−i}`** — a function on the horizon lifted to the polygon, constant on
> every fibre of the fold,
and `S` with `|S| = D − a + M − 1` is a rung-`a` certificate iff `r_γ` agrees off `S` with a polynomial `c` of degree `≤ N − M`
(`r_γP_S` has no harmonic `−1, …, −a`, so `r_γP_S = cP_S` with `\deg c ≤ n − 1 − a − |S|`). The holes have been absorbed into the
dimension of the code, `N − M + 1`; a carrier line with holes `R` sees the certificates `S ⊇ R`. `[T]`: on `300` sampled
certificates of each of `M = 2` (rung `3`), `M = 4` (`j = 3, 6`, rungs `4, 5`) and all `58` of `M = 8`, `π^*ρ_γ` agrees with one
polynomial of degree `≤ N − M` on the complement of `S`.

**90.2 Lists, cores, stars** `[P]` `⟨any⟩`. `fold: → the silence criterion is Lane A's A8.4 ("the core is the support of the error",
A9); §72 is the case of one point; the disjoint union of stars and the radius |S' ∖ S| ≤ a were not found stated; place: → none.` Two rung-`a` certificates `S, S'` of one `γ` with `|S' ∖ S| ≤ a` have the same codeword (two polynomials of degree
`≤ N − M` agreeing off `S ∪ S'`, `|S ∪ S'| ≤ D + M − 1`), hence `S ∩ S'` is a certificate at rung `a + |S' ∖ S|`. So
> **the rung-`a` certificates of `γ` are the disjoint union, over the codewords `c` within distance `D − a + M − 1` of `r_γ`, of the
> stars `\{S ⊇ E_c\}` over the exact error supports `E_c = \{r_γ ≠ c\}`**;
a point of `S` is silent (§84.1) iff it is outside `E_c`. §72's step down is the case of one point.

**90.3 The fibre polynomial** `[P]` `⟨any⟩`. `fold: → core §15 E4 (the phase span), §61.2; place: → none.` Write
`c = Σ_{r<M}z^rc_r(z^M)`, `\deg c_0 ≤ m'`, `\deg c_r ≤ m'−1` for `r ≥ 1`. On the fibre over `y` the errors are the non-zeros on
`\{t^M = y\}` of `q_y(t) = Σ_{r<M}c_r(y)t^r − ρ_γ(y)`, of degree `< M` in `t`. Hence a dichotomy: **either `c_r ≡ 0` for every
`r ≥ 1`** — `c = π^*c_0`, every fibre is all error or all agreement, and the certificate is the horizon certificate of `c_0` lifted
(the rotation strata) — **or at most `m'−1` horizon points are common zeros of the `c_r`, `r ≥ 1`, and each of the other
`≥ m'+3` fibres contains an error** (a non-zero polynomial of degree `< M` cannot vanish on a fibre). In the sparse-tail form:
`F = c − t^NR_γ(t^M)`, `R_γ(w) = n^{−1}Σ_ih_i(γ)w^{m'−i}`, is a polynomial of degree `≤ n − M` with no term in the degrees
`N−M+1, …, N−1` and only multiples of `M` from `N` on, vanishing on at least `N + a − M + 1` polygon points.

**90.4 The fold on the error side, the core statement, and its census** `[P]`/`[C]`/`[T]`.
> **(Fold on the error side)** `[P]` `⟨any⟩`, `\mathrm{char} ≠ 2` (Lane R, R20.5; re-derived here). *Let `P \mid M` and `c` of degree `≤ N − M`
> with error support `E` against `π^*ρ_γ`, `|E| ≤ N − 1`. Then `E` is a union of cosets of `μ_P` iff `c ∈ F[z^P]`; and then `c = c'(z^P)`
> with `c'` a codeword at `(n/P, M/P)` against the pull-back of the same horizon pencil, with error support `E^P`.*
*Proof.* `π^*ρ_γ` is a function of `z^M`. If `ηE = E`, `η ∈ μ_P`, then `c(ηz) − c(z)` has degree `≤ N − M` and vanishes off `E`, on at least
`N + 1` points, so it is zero. Conversely `c ∈ F[z^P]` and the word are both `μ_P`-invariant. ∎ The word is fixed by the deck group,
so **the deck group acts on the list of close codewords**, and
> **(Core)** `[C]` `⟨0⟩`: *for `M ≥ 4`, every polynomial of degree `≤ n/2 − M` within distance `n/2 − 1` of a word `π^*ρ_γ` of the
> pulled-back pencil lies in `ℂ[z^{M/2}]`* — the deck group acts on the list through its quotient of order `2`.
> **(Core₂)** `[C]` `⟨0⟩`: *every such polynomial is even.*
(Core₂) implies (Core) by induction on `(n, M) ↦ (n/2, M/2)` down to level `2`, on the lines whose twist stays in the class at each
level (the twist-stable ones, `ζ^j ∈ μ_{2n/M}`); it is stated at radius `N − 1` (rung `M`) because `|E| ≤ N − 2` gives
`|E^2| ≤ N/2 − 1`. By 90.3 a close codeword that is not even has errors in at least `n/4 + M/2 + 1` antipodal classes. (Core) is E4
of core §15 on the error side **for certificates with the holes outside `T`**; core §15 E4 says "level `M` or `M/2`" and §69.4(ii)
"some `M' \mid M`": by the fold lemma the three readings are one statement about the codeword, and at `(32, 4)` they coincide.

`[T]`, every **set** certificate (`o026fg`):

| line, rung | sets | hole-blind, excluded | cores by `(|E|, \mathrm{defect}_M, \mathrm{defect}_{M/2})` | codewords per `γ` |
|---|---|---|---|---|
| `M = 4`, `j = 3`, `5` | `505` | `108` | `(12,0,0)`: `505` | `1` for all `46` |
| `M = 4`, `j = 6`, `5` | `43969` | `38902` | `(8,0,0)`: `43624`; `(12,0,0)`: `172`; `(12,12,0)`: `172`; `(14,10,0)`: `1` | `1`: `10`, `2`: `18`, `3`: `1`, `4`: `3` |
| `M = 4`, `j = 6`, `4` | `142737` | `166444` | `(8,0,0)`: `139251`; `(12,0,0)`: `1732`; `(12,12,0)`: `1732`; `(14,10,0)`: `22` | `1`: `4`, `2`: `24`, `4..6`: `4` |
| `M = 8`, `j = 1`, `9` | `58` | `21` | `(8,0,0)`: `58` | `1` for all `4` |
| `M = 2`, `j = 7`, `3` | `50687` | `4623` | `(12,0,·)`: `41895`; `(14,0,·)`: `2800`; `(14,6,·)`: `3192`; `(14,10,·)`: `2352`; `(14,14,·)`: `448` | `1`: `3640`, `2`: `1858`, up to `16` |

On every set certificate at `M = 4` and `M = 8` the core has `\mathrm{defect}_{M/2} = 0`, i.e. **the codeword is a polynomial in
`z^{M/2}`**. The bound of 90.3 is attained: the cores `(12,12,0)` and `(14,10,0)` at `M = 4` meet exactly `m'+3 = 6` fibres. At `M = 2`
the statement is empty, and the cores with `\mathrm{defect}_2 = 6, 10, 14` are the reflection stratum: whole sets, no silent point.
**One conductor**; `(32, 8)` is the singularity. **Not covered:** the hole-blind certificates. For them the equivalence of 90.1
fails — either the hole is a silent point and the support is a set certificate one rung up, or the certificate is one of the word
`(z − h)π^*ρ_γ`, which is not fibre-constant, against a code of one more dimension. They are not all padded (at `M = 2`: `4623` at
rung `3` against `4284` certificates of any kind at rung `4`, so at least `339` are not). Their error supports were not computed.

**90.5 The stabiliser of a line in the holomorph** `[P]` `⟨0⟩` for the action on certificates that hold in `ℤ[ζ]`; the bookkeeping is
`⟨any⟩`. `fold: → the holomorph acting on pairs (line, certificate) with γ ↦ ς_gγ is orthocentre §203.1, the action of Gal on Cert_γ §203.2, the
affine group {x ↦ c x^g} orthocentre §3, §129, Lane A A26.2; image §54.3, §86.2. Not found, and new: the action on the parameters
(e', j) of the chain's lines, the invariant θ, the compensating rotation, the stabiliser; place: → none.` For `c ∈ ℤ/n` and `k` odd let `A_{c,k}(s) = ζ^cs^k`. Rotation by `ζ^c`
sends `\mathrm{Cert}(e', j)` to `\mathrm{Cert}(e' + cM,\ j + cMm')` with the same `γ` (`P_{ζ^cS}(z) = ζ^{c|S|}P_S(z/ζ^c)`; both blocks of the ends scale
alike up to `ζ^{−cMm'}`), and `σ_k` sends it to `\mathrm{Cert}(ke', kj)` with `γ ↦ σ_kγ`. Hence
> **`A_{c,k} : \mathrm{Cert}(e', j) → \mathrm{Cert}(ke' + cM,\ kj + cMm')`, `γ ↦ σ_kγ`.** The folded point is fixed iff `c ≡ −(k−1)e/2 \pmod{n/M}`,
> and then the **twist defect `θ := j − m'e'`** goes to `kθ`.
So: (i) for every odd `k` there is a rotation, unique up to the deck group, such that the composite fixes the folded point;
(ii) the hole-completed certificate families over one folded point are classified, up to these maps, by `v_2(θ) ∈ \{0, 1, …, ∞\}`;
(iii) the stabiliser of the line is `\{k ≡ 1 \bmod n/\gcd(θ, n)\}` times the deck group; (iv) **at `θ = 0` — the twist condition
`ζ^j = x^{m'}` — every odd `k` occurs: a group of order `Mn/2` acts on the certificates, and the bad `γ` that hold in `ℤ[ζ]` are
closed under `\mathrm{Gal}(ℚ(ζ_n)/ℚ)`**; (v) `θ ↦ kθ` holds for every `c`, not only the compensating one, `θ` being rotation-invariant.
§86's twist is `k ≡ 1 \pmod{2n/M}` with `c = 0`; `A_{c,−1}` with `c ≡ e` is §75's reflection lift composed with the conjugation of `γ`, in
the stabiliser iff `2θ ≡ 0` (§75.2's `ζ^{2j} = x^{2m'}`). The phase law of §84 holds on every line and is not a stabiliser statement; what
ties it to this section is
> **`γ/\barγ = x^{m'}ζ^{−j} = ζ^{−θ}`: the twist defect is the angle of the phase law.**
The census of a carrier line with fixed holes is not an invariant of `θ`, because the maps move the holes.
`[T]` (`q_0`, rung `M+1`): for `k = 3, 5, 7, 15` and the lines `M = 4` with `j = 6, 3, 2`, `M = 2` with `j = 7, 4`, `M = 8` with `j = 1` —
twenty-four maps — the image of the certificate set of the line with holes `R` is exactly the certificate set of the line
`(x, j + (k−1)θ)` with holes `A_{c,k}R`. `\#\mathrm{Bad}` agrees except at `M = 2`, `j = 7`, where it is `6271 → 6270, 6270, 6270, 6269`
(the certificate sets are in bijection; the reductions of `σ_kγ` collide differently). At `M = 4`, `j = 6`, `k = 15` the `γ` is the
same on all `82871` (`k = 15 ≡ −17`: mirror and twist, `γ` real and in the horizon field).

**90.6 What this does to the chain** `[D]`. The joint chain of the lanes (discussion file, 5.3) has one missing structural step;
on the error side it is (Core), and Lane R (R20) referees it as the right single statement for that step, the strongest of the
four lanes' missing steps (E4 `⟺` (Ends) `⟺` (Core) extended to the hole-blind certificates; (H) is a consequence). By the fold lemma
the chain's fold step is `[P]` at every period on the error side; what stays `[C]` beyond period `M/2` in C26.2 concerns the padding,
which 90.2 makes free. 90.2 turns "which sets are certificates" into "which codewords are close to `π^*ρ_γ`", a list of
length `≤ 6` on every level-`4` line measured. 90.3 says the alternative to a lifted horizon certificate costs an error in at
least `m'+3` fibres. 90.5 gives the symmetry group under which (Core) and the census are to be stated; it relates different `γ`,
so by itself it proves no case of (Core). Not shown: (Core); any statement at `n = 64`; anything about lines that are not
pull-backs. No open item changes. Nothing here bounds anything at the prize parameters. **The prize is not proved.**
