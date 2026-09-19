# The parametric frame — one statement, nine mechanisms, two missing theorems

*2026-09-19. A synthesis of `notes/THE_ORTHOCENTRE_THEOREM_20260918.md` (§ numbers below refer to it) with the campaign's scoreboard
(`PRIZE_GRAPH.md`, O026). Status tags as in `AGENTS.md`. **The prize is not proved; this note proves nothing new.** Its purpose is to say, in one
place and uniformly in the parameters, what the proof would be: every mechanism identified so far is a lemma, and what is missing is two
statements, each given here in its most economical form.*

## 0. Parameters and statement

`n = 2^m` (the polygon `μ_n`), rate `ρ = k/n`, `N = n − k` syndromes, rung `a = N − t` (`t = |T|`, `δ = t/n`), prime `p = κ·2^v + 1` with `v ≥ m`
(Proth form; `κ` the coprime cofactor), allowance `ε^*`, budget `A = \log_2(ε^*p)` bits. A **certificate** of a line `(u,w)` is `(T, γ)` with
`u + γw ∈ W_T`, `ℓ ⊄ W_T`; `ε_{mca}·p = \max_ℓ\#\{γ\}`.

> **Target.** `a^*(m, ρ, p, ε^*) :=` the least rung at which every line has at most `2^A` bad `γ`; `δ^* = 1 − ρ − a^*/n`.
> **Shape of the answer `[C]`:** `a^* = 2M^*+1` for a power of two `M^*` determined by comparing `A` with the censuses of the periodic families on the
> folded circles `μ_{n/M}` (the campaign's closed form: `a^* = 2^{s^*}+1`, `s^* = ⌈\log_2(c\,n/A)⌉`, `c = \tfrac12\log_23`; "bracketed, not pinned").
> At the prize (`m = 20`, `ρ = ½`, `\log_2p = 254.857`, `ε^* = 2^{−128}`): `a^* = 8193`, with `2.3` bits of margin.

Everything below is uniform in `m` and `ρ`. The prime enters in exactly three places: the budget `A`, the alias threshold (M7), and the second
missing theorem (K).

## 1. The mechanisms, as lemmas

| | lemma | status | where |
|---|---|---|---|
| **M1** | *Certificates are eigenvectors.* `(T,γ)` is a certificate iff `(H_u + γH_w)c_T = 0`, `H` the `a×(t+1)` Hankel window; equivalently `U+γW` is a measure on `T`. Three regimes: point spectrum `t+1 ≤ a` (`≤ t+1` bad `γ`), spectral curve `N = 2t` (`≤ n`), continuous `t+1 ≥ 2a` (linear algebra selects nothing). | `[P]` | §64, §69 |
| **M2** | *Duality.* For a family `F` with distinct `γ_i`: `\dim\mathrm{Lines}(F) = h^1(Z_F)`, the failure of `Z_F = \{(γ_i,x): x∈T_i\}` to impose independent conditions in bidegree `(r−3, N−1)`. Generic value `\max(0, 2N−ra)`: the **free budget** `2N/a`. | `[P]` `[T]` | §69 |
| **M3** | *The fold.* If every `T_i` is a pullback, `\mathrm{Lines}(F) ≅ \mathrm{Lines}(F')^2` with `(n,N,a) ↦ (n/2,N/2,a/2)`: rate and relative rung are invariant, the line upstairs is the (even, odd) pair downstairs. | `[P]` `[T]` | §69 |
| **M4** | *Octave normal form.* Every `T` is uniquely pullback part + pair-free part, level by level: `L_T = ∏_jL_{W_j}(Y^{2^{m−j}})`, `t = Σ|W_j|2^{m−j}`. Counting by type is `(1+x)^n = (1+2x+x^2)^{n/2}`; mod `2` only pullbacks count (Lucas = the fold). | `[P]` | §59 |
| **M5** | *The price of a window row.* For a period-`M` family a row is **empty** (lacunarity), **defining** (`γ =` a ratio of consecutive records of the folded set), a **root-of-unity condition** (cost `\log_2 n` bits, a discount of `\log_2κ`), or **generic** (cost `\log_2p`: aliases only). Defects do not create new `γ`. Hence period `M` reaches rung `M` on a plain two-term line and `2M` with one sign row, and no further. | `[P]` (two-term, mirror lines: §67, §74); general: O026 §116, §136 | §67–68, §74 |
| **M6** | *Counting at the bottom.* Bad `γ` = distinct values of the defining ratio. Centres of gravity are injective on pair-free parts and blind to antipodal pairs: `B(\hat n, s) = Σ_{w≡s(2)}\binom{\hat n/2}{w}2^w`. With a sign row: `3^{n/2M}/(n/M)` (O026 §115). Near the top the counts are central binomials, so the comparison with `A` happens at the scale of `\tfrac12\log_2(π\hat n/2)` bits. | `[P]`/`[T]`; the extremal constant (`1.35`) is O026 §162 | §61, §67 |
| **M7** | *Aliases.* For a uniform line `E\#\{T\} = \binom nt(p^a−1)/p^{2a−1}`, compound Poisson over the rungs below, bad `γ` Poisson. Threshold `a_0 = n/\log_2p`. | `[P]` `[T]` | §62, §65 |
| **M8** | *The large-field theorem.* `\#\text{bad }γ ≤ \binom nt`, so every rung `a ≥ 2` is safe once `A ≥ \log_2\binom n{N−a}`: the limit `κ → ∞`. | `[P]` | §75 |
| **M9** | *The split prime is the worst case.* Accident primes per record `≈ (h/f)p^{−f}`; at `f = 1` every spin is frozen and one sheet can vanish alone; an accident is a path of forced spins from `p \mid N(α)` (Pohlig–Hellman on the `2`-part). Energy: `p^{\#\text{sheets}} ≤ |N(α)| ≤ ‖α‖_2^{h}`. | `[P]` `[T]` | §54, §58 |

## 2. What is missing, in parametric form

**(R) Rigidity over `\barℚ`.** *Let `F` be a family of certificates on one line with `|F|` beyond the free budget `2N/a`. Then all but `O(1)` classes of `F`
consist of sets whose pair-free part is a bounded defect of a pullback of period `M ≥ a/2`; the exceptional classes are of mirror or root-of-unity type
(M5) and are explicitly listed.* In the language of M2: an inverse Cayley–Bacharach theorem for point sets on (line) × (polygon) whose fibres have
non-trivial pair-free part. **As a parity/sign dichotomy (§79):** sign `ι` acts on the index parity of the records, parity `τ` on their value parity, both through the fold character `χ`; the locator splits under `⟨ι,τ⟩` into four pure products; a pullback is trivial for both, a pair-free set has all four components alive and its residues on the even and odd lines are locked by the section `x(y)`, whose spectrum has no zero. Its instances:

| instance | status |
|---|---|
| fibres of two points: at most `3` chords through a point | `[P]` Theorem O (§1–3) |
| one record, degree `2`: `e_2, h_2 ≢ 0 \bmod 4` on pair-free sets | `[P]` §51 |
| one record, degree `3`: `e_3 ≠ 0` on pair-free sets | `[P]` O026 §79 |
| all records of one set (non-lacunarity, `(K1)`) | `[C]`; `|T| ≤ 7` by the three rows above and the mirror law. `[X]` the node inequality (BF) proposed as its inductive step is **false** at conductor `64` (§91); (TD) is not violated |
| `t = 3`: a line is three chords; certificates = collinear polygon triples on a `3`-nodal quartic; concurrent case `≤ 3` bad `γ` | `[P]` normal form, `[P]` concurrent case, `[C]` general (non-effective: Aliev–Smyth) | 
| the prize rung: layer-2 residue, (IB′), (β″) | `[C]` O026 §§145–170 |

**(K) Independence at the prime.** *The rank conditions of M2 that fail over `\barℚ` fail mod `p` only thermally, also in the worst case over lines:*
a family needs `≈ ra − 2N` simultaneous accidental rank drops, each an event of the type M9. This is `(K2)` / `(★′)` / the residue of O026 §170.
It is a statement about short vectors in ideal lattices, it is false uniformly in the prime (special-form primes carry short vectors, §72), and it
disappears as `κ → ∞` (M8).

## 3. How the answer falls out, given (R) and (K)

1. By M1–M2 a line carries at most `2N/a` certificates for free; anything larger is a dependent family.
2. By (R) a dependent family is, up to listed exceptions, periodic with bounded defect; by M3–M4 it descends to the folded circle `μ_{n/M}` with the
   rate and the relative rung unchanged, until the folded rung is `≤ 1` (plain) or `≤ 2` (with a sign row): M5.
3. By M5–M6 the number of bad `γ` of a period-`M` family is a count of record ratios on `μ_{n/M}`: `≈ 3^{n/2M}/(n/M)` at rungs `≤ 2M`, nothing at `2M+1`.
   So the census is a **staircase in `a` with steps at `2M+1`**, and `a^*` is the first step at which every family's count is below `2^A`.
4. By M7 and (K) nothing else contributes at `a ≥ a_0 = n/\log_2p`, which lies one octave below the step (the ratio is `\log_2p/A`).
5. The comparison at the step is between central binomials on `μ_{n/2M}` and `2^A`; when it is within `\tfrac12\log_2(π\hat n/2)` bits — as at the
   prize — the exact constant of the extremal family decides (O026 §162: `1.35`; budget allows `6.84`).

The geometry behind each step: the fold halves the circle and doubles the window (1–3); pair-free sets are sections of the spin double cover and
cannot be lacunary (R); the prime sees the tree only through its frozen spins, and its accidents are overflows of the archimedean energy (K).

## 4. The fundamental question

*When roots of unity of `2`-power order cancel additively, is the fold the only reason — and does reduction modulo the prime add nothing in the worst case?* What has to be pinned down first is an inductive invariant for (R) that is closed under the fold: (TD) is unviolated but its node step (BF) is false, because the fold creates antipodal pairs out of quarter-turn partners (orthocentre note §91, §96, §105).

## Fence

Nothing here is a proof of the prize. (R) is proved in the instances listed and open in general; (K) is open. M5–M6 in their general form are the
campaign's (O026), not this note's; the closed form for `a^*` is the campaign's and is bracketed, not pinned. The prize is not proved.
