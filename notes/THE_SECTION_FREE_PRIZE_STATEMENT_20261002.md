# The section-free prize statement: one incidence number, what decides the prize, and where the chain stands

*2026-10-02. This note answers one charge. Take `THE_PROOF.md` §11 item 3 and `CHAIN.md` B128–B130, write the remaining open
problem once in its most fundamental and publishable form, say exactly what is necessary and sufficient for the prize, and
place the statement against the current proof chain. Status tags follow `AGENTS.md`: `[P]` proved, `[T]` computed exactly
(harness named), `[M]` measured, `[C]` conjecture, `[D]` derived reading, `[X]` retracted. In the charge's vocabulary `[P]`
is THM, `[M]`/`[T]` is MEASURED and `[C]` is CONJ. The harness is `experiments/sf_foldable_rung_bound.py`. A later
statement wins (CHAIN.md's reading rule). **The prize is not proved.***

---

## 0. In five lines

1. `[P]` The MCA error of Reed–Solomon codes on `μ_n` at radius `t/n` is exactly the largest number of points a projective
   line can have on the `t`-secant planes of the **2-power roots of unity on the rational normal curve**, divided by `|𝔽|`.
2. `[C]` The open problem is to bound that **secant-incidence number** in characteristic zero. It contains no pair, no
   coordinates, no section and no prime. Its conjectured answer is the staircase `2^{n/M + O(\log n)}` with
   `M = 2^{⌊\log_2(a−1)⌋}`.
3. `[P]` The safety half at a given field follows from the characteristic-zero number together with one divisibility
   `r ∤ 𝒫`. That transfer is a theorem but not effective.
4. `[P]` (new here) At the answer rung `a* = 8193`, Theorem 9 bounds the foldable part by a single binomial, `C(128,63) =
   2^{124.149}`, which is **2.71 bits inside** the allowance. The open content at the prize is therefore exactly the
   **non-foldable residue**, pinned between `2^{126.617}` (sufficient) and `2^{126.857}` (necessary).
5. `[D]` Every open node of the current chain is a piece of items 2–4: `(RES)`, Core₂, (IB′)/(β″), the all-lines bridge, (★′)
   and O3.

---

## 1. The statement

**Objects.** `n = 2^m`, `K` a field containing `μ_n`, `1 ≤ t < N ≤ n`. The rational normal curve is
`ν(x) = (1 : x : ⋯ : x^{N−1}) ∈ ℙ^{N−1}`. For `T ⊂ μ_n` with `|T| = t`, the secant plane `Σ_T := ⟨ν(T)⟩` has dimension
`t − 1`, since any `N` points of `ν` are independent (Vandermonde). For a line `ℓ ⊂ ℙ^{N−1}(K)` put

> `I_t(ℓ) := \{P ∈ ℓ(K) : P ∈ Σ_T \text{ for some } T \text{ with } ℓ ⊄ Σ_T\}`, and
> **`I_t(n, N; K) := \max_ℓ |I_t(ℓ)|`**, *the secant-incidence number of `μ_n`*.

**Theorem 0 — the prize is this number** `[P]` (NS1001 §6 / `THE_SECTION_FREE_FRAME_20260918.md` §1, which unpacks [ABF26]
Def 4.3; B128 is the coordinate form). Let `𝒞 = RS[K, μ_n, n−N]`, so `ρ = 1 − N/n`, and let `a = N − t`. Then the radius is
`δ = 1 − ρ − a/n = t/n`, and

> **`ε_mca(𝒞, t/n) · |K| = I_t(n, N; K)`** (an equality).

*Proof.* Send a word to its syndrome in `K^N`. A point error at `τ` has syndrome `ν(τ)` up to a relabelling `τ ↦ τ^{−1}` and a
unit, so "`u + γw` is `t`-close" says `[u+γw] ∈ Σ_T`. Mutual correlated agreement on the same `T` is `ℓ ⊂ Σ_T`. The challenge
`γ` ranges over the affine part of `ℓ`. The adversary can place the point at infinity outside `I_t(ℓ)` whenever
`|I_t(ℓ)| ≤ |K|`, and otherwise both sides exceed the prize's allowance. ∎

**Why this is section-free.** B129 wrote `Bad(L)` as the image of the locator variety under a codimension-`(a−1)` linear
section that depends on the pair. B130 then retracted the claim that the coordinate (monomial) section is extremal, on
counterexamples at `(16,4,4)` and `(32,25,3)`, and asked for **(B)**: *a bound on how many configurations can satisfy `a−1`
independent conditions at all, regardless of which coordinates express them.* `I_t` is that bound. The `a − 1` conditions are
incidence with fixed planes. The pair is one point `⟨u, w⟩` of `Gr(2, N)`, and no section or coordinate system is chosen. The
quantifier over lines can also be removed `[P]` (frame, the section "The coding-theoretic form: Schubert conditions on a Grassmannian"): `I_t ≥ k` iff some `k` secant planes
`Σ_{T_1}, …, Σ_{T_k}` have a **common transversal line** meeting them in `k` distinct points and lying in none of them.

> ### The Secant Incidence Problem (SIP)
> *How many `t`-secant planes of the `2^m`-th roots of unity on the rational normal curve of `ℙ^{N−1}(ℂ)` can one line meet,
> at distinct points and without lying in any of them?*

For **generic** points of the curve the answer is the dimension count. A line has `2(N−2)` parameters and each incidence
costs `a − 1`, so the answer is `⌊(2N−4)/(a−1)⌋` (higher-order MDS, Brakensiek–Gopi–Makam; the same frame section, consequence (i)) `[D]`.
For `μ_{2^m}` the answer is exponential. SIP asks exactly how far 2-power roots of unity are from general position with
respect to transversal lines.

**Conjecture (SIP-staircase)** `[C]`. *Write `a = N − t ∈ (M, 2M]` with `M` a power of two, `\hat n = n/M`, `\hat N = N/M`. Then*

> **`\log_2 I_{N−a}(n, N; ℂ) = \hat n · c_ρ(a/M) + O(\log n)`**, *with `c_ρ ≤ 1` an explicit staircase constant.*
> In particular `I_{N−a}(n,N;ℂ) ≤ n^{O(1)}·2^{n/M}`.

*Lower bounds* `[P]`+`[D]`: the periodic-plus-defect families give `C(\hat n, \hat N − 2)`-order counts at `a = M+1`
(O026 §123), and the two-term lines give `3^{\hat n/2}/\hat n` at `a = 2M` (O026 §115). *Upper bounds* `[P]`: the trivial
`C(n,t)` (CHAIN_PARAMETRIC M8), and Theorem 9 for the **foldable** sets, those whose tower mass `f_μ(T) ≤ a − M` (frame
§5⁹⁹⁹⁹⁹⁹⁄₁₀₀₀₀₀₀₀): at most `Σ_{\hat a ≥ 1}C(\hat n, \hat N − \hat a) < 2^{\hat n}`. **The conjecture is Theorem 9
without the foldability hypothesis, at polynomial loss.** Stated this way it is a field-free, line-free statement about one
classical curve and one finite point set. That is the form to publish, and it does not mention the prize.

---

## 2. What is necessary and sufficient for the prize

Take the instance the corpus prices: rate `½`, `n = 2^{20}`, `N = 2^{19}`, BLS12-381's `r` (`\log_2 r = 254.857`), `ε* = 2^{−128}`.
The allowance is `ε*r = 2^{126.857}` (O026 §155(a)), and the answer point is `a* = 8193`, `δ* = ½ − 8193/2^{20} = 0.49219`
(O026 §115, which moved it from `4097`). Other menu rows are the same statement with their own `a*` (O5). By Theorem 0, and
because `ε_mca` is constant between consecutive rungs (agreement is an integer):

> **Prize (MCA, this row)** `⟺` **(S)** `I_{N−8193}(2^{20}, 2^{19}; 𝔽_r) ≤ 2^{126.857}` **and (A)**
> `I_{N−a}(2^{20}, 2^{19}; 𝔽_r) > 2^{126.857}` for every `a ≤ 8192`. `[P]`

**(A), the attack half.** It holds over `\barℚ` at `8192`, where the census is `≥ 3^{82} = 2^{129.97}` (O026 §157) `[P]`. Over
`𝔽_r` it reduces to **(★′)**: an explicit 84-dimensional lattice of determinant `r` has no nonzero vector in
`\{−2..2\}^{82} × \{−1,0,1\}^2` (O026 §§157, 161(a)) `[D]`. That is a generic-absence statement, 61 bits below pigeonhole, and
its certificate is an exact enumeration of about `2^{55}` nodes. Rungs below `8192` are carried by the same staircase with more
margin, per the corpus's attack status (PRIZE_GRAPH §1); that monotonicity is not re-derived here.

**(S), the safety half, splits into a field-free part and a transfer.**

**Lemma T — transfer** `[P]`, *ineffective*. *For fixed `(n, N, t)` there is a nonzero integer `𝒫 = 𝒫_{n,N,t}` such that for every
prime `r ≡ 1 \pmod n` with `r ∤ 𝒫`, `I_t(n,N;\bar𝔽_r) = I_t(n,N;ℂ)`. Since an `𝔽_r`-line is an `\bar𝔽_r`-line,
`I_t(n,N;𝔽_r) ≤ I_t(n,N;ℂ)`.*
*Proof.* "`I_t ≥ k`" is a finite disjunction, over `k`-tuples of `t`-sets, of existential formulas with coefficients in
`ℤ[ζ_n]` (transversal line, distinct incidence points, non-containment). By Chevalley's theorem each has the same truth value
over `\bar ℚ` and over `\bar𝔽_𝔭` outside finitely many primes `𝔭` of `ℤ[ζ_n]`, and `k ≤ C(n,t) + 1` gives finitely many
formulas. Taking norms, `𝒫` is an integer. ∎ This is O026 §161(d)'s layer-wise theorem, lifted to the whole incidence number.
Effective bounds on `𝒫` are astronomically weak (§161(d): `r_0 ≈ 2^{10^3}` already at layer 2).

> **(S) ⟸ (S₀) ∧ (Eff):**
> **(S₀)** `I_{N−8193}(2^{20}, 2^{19}; ℂ) ≤ 2^{126.857}` `[C]`, the field-free content, **and**
> **(Eff)** `r ∤ 𝒫_{2^{20}, 2^{19}, N−8193}` `[C]`: no accidental incidence at the named prime (O3/(K2) in this language).

(S₀) is also necessary for the weaker statement over `\bar𝔽_r` at every `r ∤ 𝒫`. It is not formally necessary for the prize,
because an extremal complex line need not be `𝔽_r`-rational. Every extremal family known is defined over `ℤ[ζ_n]`, however,
so no gap between the two is known.

**(S₀) splits again, at the fold `M = 2^{13}`** (§4 below). For a line `ℓ`, write `Cert(ℓ) = Cert_{fold}(ℓ) ∪ Cert_{res}(ℓ)`,
according to whether the piercing set has `f_{13}(T) ≤ 1` or `f_{13}(T) ≥ 2`. Then:

> `|Cert_{fold}(ℓ)| ≤ C(128,63) = 2^{124.149}` for every line `[P]` (§4), so
> **(RES♯)** `[C]`: *for every line `ℓ ⊂ ℙ^{2^{19}−1}(ℂ)`, `|Cert_{res}(ℓ)| ≤ 2^{126.857} − C(128,63) = 2^{126.617}`*
> **is sufficient for (S₀), and `|Cert_{res}(ℓ)| ≤ 2^{126.857}` is necessary.**

The window between necessary and sufficient is `0.24` bits. The residue is known to be large, not a lower-order term. At layer 2
the five-set pencil carries `4·C(124,60)` and the `π`-pencil `≈ 0.94·C(128,62)` of non-foldable certificates (O026 §§162, 164).
The best known total, `1.35·C(128,62) = 2^{124.51}` (O026 §162), leaves `2.35` bits of room. **(RES♯) is the whole remaining
mathematics of the safety half at the answer point, apart from the transfer.** The list challenge then follows from MCA's rung
(B139) up to the interleaving write-out (O6).

---

## 3. How the current chain sits inside this

| chain node | its role in SIP | status |
|---|---|---|
| (E0) / B128 bridge | Theorem 0: the census is the error | `[P]` |
| B129 dual = locator | coordinate form of `Σ_T`, the coordinate section | `[P]` identities |
| B129 extremality of the coordinate section | not needed: SIP has no section | `[X]` B130, stands |
| free budget, separation, three-set independence (frame §§2–4, Schubert count) | the generic part: `⌊(2N−4)/(a−1)⌋` plus `t+1` sparse | `[P]` |
| Theorems 5, 6, 9 (the fold of a piercing, every line) | `Cert_{fold}`; at `a*` one binomial (§4) | `[P]` |
| census lower bounds O026 §§115, 123, 146, 157, 162, 164 | lower bounds on `I_t` | `[P]`+`[D]` |
| (RESIDUE) (frame §5⁹⁹⁹⁹⁹⁹⁄…) | (RES♯) in asymptotic form, at size `poly(n)` | `[C]` as stated. At `μ = 13`, the only fold whose foldable bound fits the allowance, `poly(n)` is **inconsistent** with the layer-2 families (`4·C(124,60) ≈ 2^{122.1}` non-foldable certificates, O026 §162, assuming the certificate values are distinct) `[D]`. At `μ ≤ 12` it may hold, but the foldable bound is then useless (`≈ 2^{250}`). Read it with the size corrected to `Θ(C(\hat n,\hat N))` |
| layer theorem, self-similar census (O026 §§161(b), 168) | exact bookkeeping of `Cert_{res}` by pair part `S` and twist `c` | `[P]` |
| (IB′), (IB″), (β″) (O026 §§145, 161, 163–164) | (RES♯) restricted to census-bearing pencils over `𝔽_r` | `[C]` |
| step 6 "all lines": rich line ⟹ pull-back (G3_Ω, G4, G5; MASTER_PLAN §2) | reduces an arbitrary `ℓ` to a carrier line, above count thresholds (`1.512·C_1`, `0.740·C_1`) | `[P]` above thresholds; below them `[C]` |
| Core₂ / Conjecture I (MASTER_PLAN §§1, 9) | on carrier lines: close codewords are even, so the residue folds | `[C]⟨0⟩`; **false over `𝔽_{97}, 𝔽_{193}`** (image note §89.1) — needs a char-0 input, consistent with (S₀)/(Eff) splitting |
| Conjectures II, IV, V; (HB) | the char-0 rigidity, accident rate and count that (S₀) and (Eff) need on carrier lines | `[C]` |
| (K1) | the cyclotomic-line route's keystone. Not implied by SIP and not needed by it (`THE_STATEMENT` §0, frame §5⁹⁹⁄₁₀₀) | `[C]` |
| O1 (`e_3 ≠ 0`, every prime power) | a single-record instance of rigidity | `[P]` closed |
| (★′), O3, O4, (K2), TIV | (A) at `𝔽_r`, and (Eff) | `[D]`, one enumeration each |

**In one sentence.** The chain proves Theorem 0, the generic part, the foldable part and every lower bound. What remains is
**(RES♯)** in characteristic zero, plus **(Eff)** and **(★′)** at the named prime. The structured-line programme (Core₂ and
Conjectures I–V) is a route to (RES♯) on carrier lines, and the step-6 theorems are the bridge from arbitrary lines to those.

---

## 4. The foldable part at a bracket-entry rung is one binomial `[P]` + `[T]`

**Proposition.** *Let `a = M + 1` with `M = 2^μ`, `M ∣ N`. Every set with `f_μ(T) ≤ a − M = 1` has `f_μ(T) = 1` and folded
rung exactly `1`. Hence, for every line, `|Cert_{fold}| ≤ C(\hat n, \hat N − 1)`.*

*Proof.* Theorem 9's descent sends rung `a_i` to `(a_i − α_i)/2`. If `f_μ = 0` then `T` is `μ_M`-periodic and `M ∣ t = N − M − 1`,
which is impossible. So `α_0 = 1`, all other `α_i = 0`, and the rungs are `M+1 ↦ M/2 ↦ ⋯ ↦ 1`. A folded set at rung `1` is a
`(\hat N − 1)`-subset of `μ_{\hat n}`, and it carries at most one certificate on a nonzero slot line (Theorem 9's corollary). ∎

At the prize `(\hat n, \hat N) = (128, 64)`, so the bound is `C(128,63) = 2^{124.149}`, which is **`2.708` bits below** the allowance
`2^{126.857}`. `THE_ORTHOCENTRE_THEOREM_20260918.md` §25 and its line 1524 used the summed form
`Σ_{\hat a ≥ 1}C(128, 64 − \hat a) = 2^{126.895}` and concluded that the generic bound "does not decide the rung", being 0.04
bits above the allowance. That figure is right for the sum, but at `a = M+1` only the term `\hat a = 1` occurs. **The foldable
part of the answer rung is unconditionally safe**, and the undecided content is exactly `Cert_{res}`. In O026's layer language (§161(b)) the foldable sets are exactly **layer 0**: `62` full `μ_{8192}`-cosets plus a defect
coset with one hole. A layer-`j` set with `j ≥ 1` has `2j` unpaired half-cosets at level 12, so `f_{13} ≥ 2^{13}j` and it lies
in the residue. Layer 1 is therefore already residue, even though O026 §146(a) bounds it by one certificate per pair part for
its pencils. The room after layer 0 alone is `2^{126.617} = 5.80·C(128,62)`. Subtracting O026's layer-1 term
`C(128,61) = 0.93·C(128,62)` gives its `4.92·C(128,62)`, and the two bookkeepings agree. The only difference is that O026
counts layer 0 by pair parts on a pencil with a fixed defect (`C(128,62)`), while the bound here holds for every line, with
the defect free (`C(128,63)`).

*Harness* `experiments/sf_foldable_rung_bound.py` (numpy, exact in `𝔽_{1179649}`):
- **C1** `[P]` asserts the arithmetic above (`124.149`, `126.895`, `126.857`, `126.617`, the margins `2.708` and `0.038`).
- **C2** `[T]` checks the bound by brute force on every sparse line `u = δ_i + zδ_j`, `w = δ_k (+ z'δ_l)` at
  `(n,N,a,M) = (16,8,5,4), (16,8,3,2), (32,8,5,4)`.
- **C3** `[T]` confirms that the non-foldable residue is non-empty on the same lines.

The results are in §6.

---

## 5. What a proof of (S₀)/(RES♯) has to look like (from the corpus's obstructions)

- **Characteristic zero is essential.** Core₂ is false over `𝔽_{97}` and `𝔽_{193}` (image note §89.1), so no argument valid
  over every field containing `μ_n` proves it. Lemma T explains why: the char-0 count and the accidents are separate
  statements, and only the first is structural.
- **No domination or single-record argument.** Records are set by cancellation (`THE_STATEMENT` §4). The fundamental
  statement must be about bulk, because single primitive cancellations without symmetry exist (128 of 775 at `ℤ/16`;
  frame §5⁹⁹⁄₁₀₀) `[X]` on the single-record form.
- **The regime is dimension ≍ order.** In torsion language, `I_t(ℓ)` is the set of `γ`-values of torsion points of the pencil
  variety `X_ℓ ⊂ 𝔾_m^t`. Laurent gives finitely many torsion cosets, but SIP needs a polynomial bound on their number when
  dimension and torsion order grow together (frame §5⁹⁄₁₀) `[D]`. That is the precise sense in which SIP is new mathematics
  and not a corollary of Manin–Mumford.
- **The size of the residue.** Any proof must allow `Θ(C(\hat n, \hat N))` non-foldable certificates (five-set and
  `π`-pencils), so it cannot be a "generic patterns obey the random-code bound" statement with `poly(n)` error.

---

## 6. Harness output

The bound held on every line tried. It is **attained** at `(16,8,5,4)`, where the maximum is 4 = `C(4,1)`. It is not
attained by sparse lines at `(16,8,3,2)` (19 of 56) or at `(32,8,5,4)` (4 of 8). C3 is non-vacuous at every point. Gating
run, 5 m 15 s:

```
C1 PASS  foldable at 8193 <= C(128,63) = 2^124.149; summed form 2^126.895; allowance 2^126.857; room for the residue 2^126.617
C2 PASS  (n,N,a,M)=(16,8,5,4), 103936 sparse lines: foldable certificates <= C(4,1) = 4, max seen 4
C3 PASS  non-foldable certificates on the same lines: max 2
C2 PASS  (n,N,a,M)=(16,8,3,2), 103936 sparse lines: foldable certificates <= C(8,3) = 56, max seen 19
C3 PASS  non-foldable certificates on the same lines: max 18
C2 PASS  (n,N,a,M)=(32,8,5,4), 53760 sparse lines: foldable certificates <= C(8,1) = 8, max seen 4
C3 PASS  non-foldable certificates on the same lines: max 2
ALL PASS
```

---

## Fence

- Theorem 0 is quoted, with its proof sketched, from NS1001 §6 and the frame's §1. Lemma T is proved here in outline, by
  Chevalley and the finiteness of the configuration space, and generalises O026 §161(d). It is ineffective.
- The Proposition in §4 is proved from Theorem 9 as stated in the frame; Theorem 9 itself is quoted, not re-proved. C2
  checks it only on sparse lines at three small parameter points, not exhaustively over lines.
- The SIP-staircase conjecture and (RES♯) are conjectures. The `c_ρ` of the staircase is not written in closed form here.
- Chain statuses in §3 are quoted from the cited sections and from the corpus scan of 2026-10-02; the step-6 thresholds are
  Lane G's.
- The rate-`½` BLS12-381 instance is the representative; the other menu rows (O5) and the list half's interleaving (O6) are
  not treated.
- Nothing here bounds `Cert_{res}`.

**The prize is not proved.**
