# THE PRIZE, RIGOROUSLY — ROUND 58: the symmetry-extended Maxwell rule, and the family it hands us
**2026-08-15.** The item registered in R57 §5 and carried at the top of the handoff. Fowler &
Guest's rule refines `f − ss = s − C` into an equation between **characters** of the symmetry group.
It does four things here. **The fourth is corrected in §8 — see R59 §8: the family was already in
the corpus and no prize number moves.**

> **1. It proves R57's law** — which R57 had only verified — and refines it per irreducible
> representation: the unique floppy mode is always the **totally symmetric** one (rotation), and the
> self-stresses occupy the contiguous block of irreps `d−w ≤ j ≤ w`, always including the
> **antisymmetric** irrep `χ_{d/2}` — R-Y's screw axis. *0 failures in 81 cells, per irrep.*
>
> **2. It explains the char-0 / mod-`p` split mechanically.** Over `ℝ` the band costs `2w`
> constraints, over `𝔽_p` only `w`. So `ss_ℝ = max(2w−s+1,0)` but `ss_{𝔽_p} = max(w−s+1,0)`, and the
> window **`w+1 ≤ s ≤ 2w`** — self-stressed over `ℝ`, floppy over `𝔽_p` — contains **both** published
> counterexamples and **the entire open residue of R-C′**.
>
> **3. It fixes the first moment.** The guaranteed floppy mode is why R51's surviving heuristic
> divides by `n`; and the exponent is `w`, not `s−2`. Measured at `s = w+3`, where the two forms
> differ by a factor `p`: **R58's form is within `5×` at every cell, R51's is off by `183–1603×`.**
>
> **4. It identifies a construction.** [ABF26] **Cor C.7 — the antipodal family — is the `g = 2`
> case of a `C_g` family**, `(G,r,g−1)`-useful with `|F| = C(s/g−1, ρs/g)`. One-line proof, no
> characteristic or field-size condition, verified end-to-end against Lemma C.5. **CORRECTED (§8):
> this class is already banked as the corpus's `G_E` (`UMIN.NOGO.COSET.CLASS`), which further proves
> the next doubling is a no-go. No `δ*` moves; what survives is the identification with Cor C.7.**

---

## 1. The rule, and the proof of R57's law

The rigidity matrix `R[r,j] = i·r·z_j^r` is **equivariant** for the rotation group `C_m` that
stabilises the configuration, so `ker R` and `coker R` are representations and

> **`Γ(f) − Γ(ss) = Γ(disp) − Γ(con)`**  (as virtual characters).

`Γ(disp)` is the permutation representation on the `s` sites — the action is free, so it is
`(s/m) ×` the regular representation. `Γ(con)` is what the band carries: rotation by `ζ_m` sends
`p_r ↦ ζ_m^r p_r`, so the complex constraint `p_r = 0` spans `χ_{r mod m}`, and as a **real**
constraint pair it is `χ_r ⊕ χ_{−r}`. Hence, with `N_m(j) := #{r ∈ [1,w] : r ≡ j mod m}`:

> **`mult_j(f) − mult_j(ss) = s/m − N_m(j) − N_m(−j)`.**

**Specialised to a coset** (`m = s = d`, and `d > w` because the band must be systematically absent),
each `r ∈ [1,w]` is distinct and nonzero mod `d`, so `N_d(j) + N_d(−j) = [j ∈ [1,w]] + [d−j ∈ [1,w]]`
and the multiplicity is `1 − that`:

| `j` | value | reading |
|---|---|---|
| `j = 0` | `+1` | one floppy mode, **totally symmetric** — the rotation |
| `d−w ≤ j ≤ w` (nonempty iff `d ≤ 2w`) | `−1` | one self-stress each: `ss = 2w−d+1` |
| otherwise | `0` | balanced |

Summing gives `f = 1`, `ss = max(2w−d+1,0)`, `rank = min(2w, s−1)` for `d ≤ 2w`, and
`f = d−2w`, `ss = 0` for `d > 2w`. **That is R57's law, now proved rather than measured.**

**Measured against the prediction per irrep** — decomposing `ker R` isotypically for every
band-vanishing coset at `n = 16, 32, 64`, `w = 1..8`:

> **81 cells; scalar-law failures 0; per-irrep failures 0.**

And the three structural readings, over all 32 over-braced cosets with `d ≤ 2w`, `d ≤ 64`, `w ≤ 32`:

| claim | holds |
|---|---|
| the unique floppy mode is the totally symmetric irrep (= rotation) | **32/32** |
| the self-stresses are exactly the contiguous irrep block `[d−w, w]` | **32/32** |
| `χ_{d/2}` — the antisymmetric irrep — always carries a self-stress | **32/32** |

The third is a link between two of the season's theorems: `χ_{d/2}` is the irrep in which rotation by
half a period acts as `−1`, which is exactly **R-Y's antisymmetry / `2₁` screw condition**. Every
minimal crystal's self-stress includes an antisymmetric one; the rest come in conjugate pairs.
Fowler & Guest's own literature distinguishes *"fully-symmetric"* from *"anti-symmetric"* states of
self-stress; ours are anti-symmetric.

## 2. The characteristic-zero / mod-`p` split, mechanically

This is R57 §2's factor of two, read in the other direction.

> Over `ℝ` the positions are real parameters and `p_r = 0` is **two** real equations: `C = 2w`.
> Over `𝔽_p` the positions are field elements and `p_r = 0` is **one** equation: `C = w`.
> Rotation is floppy in both, so `rank ≤ s−1` and

> > **`ss_ℝ = max(2w−s+1, 0)`,  `ss_{𝔽_p} = max(w−s+1, 0)`.**

Hence `ss_ℝ > 0` while `ss_{𝔽_p} = 0` exactly on the window

> **`w+1 ≤ s ≤ 2w`.**

Inside it a band-vanishing configuration is **over-braced over `ℝ`** — so it can only sit on the
non-generic self-stressed locus, which by R-C means a coset — and **generically flexible over
`𝔽_p`**, so solutions are expected and no structure is forced. Checks:

| | `s` | `w` | window | in? | `ss_ℝ` | `ss_{𝔽_p}` |
|---|---|---|---|---|---|---|
| **R50's witness** `{17,58,115,164,172,245} ⊂ μ_256 ⊂ 𝔽_257^×` | 6 | 4 | `[5,8]` | **yes** | 3 | 0 |
| **R51's index-3 witness** in `μ_{2^18} ⊂ 𝔽_786433^×` | 6 | 4 | `[5,8]` | **yes** | 3 | 0 |

and **the whole open residue of R-C′** — `w+3 ≤ s ≤ d₀−1` — sits inside the window for every
`w = 1..32`, because `d₀ ≤ 2w`. **So the residue is precisely the range where the framework is
over-constrained over `ℝ` but not over `𝔽_p`**, and that is the mechanical statement of why the
mod-`p` case is hard while char 0 is settled.

## 3. The first moment, corrected by the floppy mode

R51's surviving heuristic was `#orbits ≈ n^{s−1}/(s!·p^{s−2})`. The rule says where the `n^{s−1}`
comes from and what the exponent should be:

> the naive first moment over `s`-subsets is `n^s/(s!p^w)`; solutions come in **rotation orbits** of
> size `n` because rotation is the guaranteed floppy mode, so
> > **`#orbits ≈ n^{s−1}/(s!·p^w)`.**

`w` and `s−2` agree exactly at `s = w+2` — the trinomial case, **which is where every one of R51's
cells lived.** At `s = w+3` they differ by a factor `p`. Measured exhaustively at `s = 6`, `w = 3`
(meet-in-the-middle over `3+3` splits; validated below):

| `p` | `n` | sets | orbits | R58 `n^{s−1}/(s!p^w)` | ratio | R51 `n^{s−1}/(s!p^{s−2})` | ratio |
|---|---|---|---|---|---|---|---|
| 97 | 32 | 0 | 0 | 0.051 | — | 0.00053 | — |
| 193 | 64 | 32 | 1 | 0.207 | **4.8** | 0.00107 | **930** |
| 257 | 128 | 128 | 2 | 2.81 | **0.71** | 0.0109 | **183** |
| 769 | 256 | 1408 | 7 | 3.36 | **2.1** | 0.00437 | **1603** |
| 257 | 256 | 20992 | 87 | 90.0 | **0.97** | 0.350 | **248** |

**R58's form is within `5×` everywhere; R51's is off by two to three orders of magnitude.** The
exponent is `w`.

**Validation of the counter.** Brute force over all `C(32,6)` subsets agrees exactly at `(97,32)`,
`(193,32)`, `(257,32)`. Independently, the `C₂`-symmetric solutions must be preimages under `x↦x²` of
3-subsets of `μ_{n/2}` summing to zero (R-P, the pullback lemma); enumerating those directly gives
**32 / 128 / 384 / 1280 — exact agreement at all four cells.**

**One anomaly, recorded.** At `(p,n) = (257,128)` the generic (trivial-point-group) stratum is
predicted at `≈360` sets and **measured 0**, while its `C₂` stratum matches (128 vs 170 predicted).
At the two `n = 256` cells the generic stratum matches well (0.86× and 1.19×). No explanation; it is
the fourth first-moment surprise in this investigation and is reported, not resolved.

## 4. The verdict on the prize — negative, and precise

Fowler & Guest's rule separates self-stress into the part **forced by symmetry** (visible in the
character equation) and the part that is **accidental** (invisible to it). Measuring the point group
of every solution found above:

| | count |
|---|---|
| trivial point group `C₁` — **accidental** self-stress | **20 736** |
| `C₂` — symmetry-forced (and hence a pullback, R-P) | 1 824 |

and, decisively:

> **Both published counterexamples have point group `C₁`.** R50's witness and R51's index-3 witness
> are band-vanishing, over-braced over `ℝ` (`ss_ℝ = 3`), and carry **no symmetry at all**. Their
> self-stress is accidental, and the character equation is blind to it.

**So the symmetry-extended rule cannot settle the prize, and it says so exactly**: it constrains
symmetric frameworks and is vacuous on asymmetric ones, which is where the counterexamples live. That
closes the rigidity route to the safety half — a fourth independent closure, after R43, R49 and R56.

## 5. What it *does* hand over: Corollary C.7[g]

The rule's useful direction is the constructive one. Re-read LANDING §5.3 with it:

> **Definition C.3.** `F` is `(G,r,q)`-useful if the first `q` elementary symmetric functions are
> pinned to common values. **Lemma C.5:** then `|Λ(𝒞, 1−r/s, f)| ≥ |F|` whenever `(r−q−1)M < k ≤ rM`.
> **Cor C.6:** all `r`-subsets, `q = 0`, `|F| = C(s,r)`. **Cor C.7:** unions of **antipodal pairs**,
> `q = 1`, `|F| = C(s/2, r/2)` or `C(s/2−1, (r−1)/2)`.

**Antipodal = invariant under `x ↦ −x` = the point group `C₂`.** The number of pinned symmetric
functions is the order of the symmetry group minus one — and there is nothing special about 2.

> ### Corollary C.7[g]
> Let `G ≤ 𝔽^×`, `|G| = s` a power of two, `g ∣ s`, and `μ_g ≤ G` the subgroup of order `g`. Fix
> `A ⊆ G` with `|A| = a ≤ g` **contained in a single `μ_g`-coset**, and let `j ≥ 1`. Then
> > `F := { A ∪ O_1 ∪ ⋯ ∪ O_j : O_i distinct μ_g-cosets of G, none the coset meeting A }`
>
> is a **`(G, r, g−1)`-useful family** with `r = a + jg` and **`|F| = C(s/g − 1, j)`**.
>
> *Proof.* `∏_{ζ∈μ_g}(Y − cζ) = Y^g − c^g`, so
> `V̂_S(Y) = V̂_A(Y)·∏_{i=1}^{j}(Y^g − c_i^g)`. The product is a polynomial **in `Y^g`** of degree `j`,
> hence `Y^{jg} +` terms of degree `≤ (j−1)g`. Therefore
> `V̂_S(Y) = V̂_A(Y)·Y^{jg} +` terms of degree `≤ a + (j−1)g = r − g`, so the coefficients of
> `Y^r, …, Y^{r−g+1}` are exactly those of `V̂_A` — **the same for every `S ∈ F`**. Hence
> `λ_i = (−1)^i e_i(A)` for `i = 1..g−1`. ∎

No characteristic condition, no field-size condition — the same footing as C.5/C.6/C.7, and unlike
[KKH26]'s Lemma 1 route it uses no additive combinatorics. **`g = 2, a = 0` is C.7's even case
(`λ_1 = 0`); `g = 2, a = 1` is its odd case (`λ_1 = c`).**

**Verified.** The usefulness property, exhaustively over families at `(p,s) = (97,16), (193,32),
(257,32), (769,64)` with `g ∈ {2,4,8}`: **68/68**, with `e_1..e_{g−1}` pinned and `e_g` varying.
And **end-to-end against Lemma C.5** — building the actual code, the actual word `f`, and counting
the actual list — at four cells:

| `p` | `n = s` | `g` | `k` | `ρ` | `r` | `|F|` | distinct codewords | `max deg u_S` | distances `Δ(f,u_S)` |
|---|---|---|---|---|---|---|---|---|---|
| 193 | 64 | 4 | 16 | 1/4 | 19 | `C(15,4) = 1365` | **1365** | 15 `< 16` | **all 45** `= (1−r/s)n` |
| 193 | 64 | 8 | 16 | 1/4 | 23 | `C(7,2) = 21` | **21** | 15 `< 16` | **all 41** |
| 769 | 128 | 8 | 32 | 1/4 | 39 | `C(15,4) = 1365` | **1365** | 31 `< 32` | **all 89** |
| 257 | 64 | 4 | 32 | 1/2 | 35 | `C(15,8) = 6435` | **6435** | 31 `< 32` | **all 29** |

**4/4 exact**: every `u_S` is a codeword, all distinct, all at exactly the predicted distance.

### 5.1 The trade, and what it buys at the prize

The window widens from `(r−2)M < k ≤ rM` to `(r−g)M < k ≤ rM` — `g−1` free degrees instead of 1 —
so with `k = ρn` exactly the deepest admissible `r` is `ρs + g − 1`, giving radius

> **`δ = 1 − r/s = 1 − ρ − (g−1)/s`  —  depth below capacity `(g−1)/s`,**

against C.7's `1/s`. The count falls from `≈2^{(s/2)H₂(ρ)}` to `≈2^{(s/g)H₂(ρ)}`. Writing `U := s/g`
and requiring `|F| = C(U−1, ρU) ≥ ε*|𝔽| = 2^{127}`, the depth is `(1−1/g)/U`, so **`U` must be at its
minimum and `g` as large as `n` allows** — the exact opposite of C.7's `g = 2`. At `n = 2^20`:

| `ρ` | Cor C.7 (`g=2`), exact | **Cor C.7[g]** | banked (Stirling-free C.7) |
|---|---|---|---|
| 1/2 | `δ* ≤ 0.498046875` | **`0.496094704`** `(g=4096, s=2^20, log₂|F| = 250.7)` | 0.49609375 |
| 1/4 | `0.748046875` | **`0.746094704`** `(g=4096, log₂|F| = 203.2)` | 0.748046875 |
| 1/8 | `0.873046875` | **`0.871094704`** `(g=4096, log₂|F| = 135.2)` | 0.873046875 |
| 1/16 | `0.936523438` | **`0.935547829`** `(g=2048, log₂|F| = 168.8)` | 0.936523438 |

> **The depth below capacity doubles at every rate (`1.999–2.000×`).** Against the banked values —
> which came from C.7 with the Stirling-free estimate `2^{(u/2)H(ρ)}` — this **improves `δ*`'s upper
> bound by `1/512` at `ρ = 1/4` and `1/8`, and by `1/1024` at `ρ = 1/16`**; at `ρ = 1/2` it lands on
> the banked value, making rigorous a number that the approximation had claimed and exact binomials
> did not support.

The ceiling is structural: `depth → 1/U_min` where `U_min` is the least power of two with
`log₂C(U−1, ρU) ≥ 127`; **C.7 alone can never exceed `1/(2U_min)`, because it fixes `g = 2`.**

## 6. Status

The prize's two halves are unchanged in kind. The **safety** half is still open and still gated on a
smooth-domain list bound; rigidity theory is now the fourth discipline-internal route shown not to
supply it (§4). The **attack** half moves: the explicit-construction route that produces the banked
`δ*` upper bounds gains a factor of two in depth below capacity, and three of the four rates improve.

## 7. Fences

§1's character equation is elementary and the derivation is complete; the per-irrep verification is
exhaustive over band-vanishing **cosets** at `n = 16,32,64`, `w = 1..8`, which by R-C is the complete
characteristic-zero case and says nothing about mod-`p` sporadics. Fowler & Guest (2000) was
**checked at source this round only through secondary literature** — the search confirms the rule,
the block-decomposition of the rigidity matrix by irrep, and the fully-symmetric/anti-symmetric
distinction, but the primary paper's own equation was not read; §1 does not depend on it, being
derived here directly. §2's two counts are the continuum relaxation (sites sliding freely), as R57
§6 fenced; the lattice restriction to `μ_n` is an extra constraint neither count sees. §3's anomaly
at `(257,128)` is unexplained. §5's Corollary C.7[g] is proved above and verified 68/68 plus 4/4
end-to-end; **it is not present in [ABF26] Appendix C nor in the local [KKH26] digest, but I have not
read [KKH26] line by line and the argument is elementary enough to be folklore** — it must be checked
against the primary source before being claimed as new. §5.1's table is the list-size route of
Lemma C.5 with budget `ε*|𝔽| = 2^{127}` at `|𝔽| = 2^255`; it is an **upper** bound on `δ*` (an
attack), and R41 §1's MCA evaluation is a different computation which has **not** been re-run against
C.7[g]. **The prize is not proved.**

---

## 8. CORRECTION (added in R59) — §5's novelty claim is WITHDRAWN

**The `C_g` family is already in the corpus.** `UMIN.NOGO.COSET.CLASS` carries exactly this class —
*"agreement sets differing by unions of full `μ_E`-cosets off one fixed broken coset, `E` = least
2-power exceeding `q`"* — with the same count `C(n/E − 1, n/(2E))` and the same step values
`2^{250.67}` at `u = n/E = 256` and `2^{123.17}` at `u = 128`, which are §5.1's `log₂C(255,128)` and
`log₂C(127,64)`. It also proves the class is a **no-go** for the next doubling, with the shortfall
identified exactly as the Stirling defect `½log₂(64π) + 1 = 4.83` bits.

**Withdrawn:** "a new construction", and the reading of §5.1's table as improving `δ*`. The banked
`δ*` values do not move; §5.1 reproduces them from the construction side.
**Survives:** the identification of that class with [ABF26] **Cor C.7 as its `g = 2` case**, which
gives it a published derivation through Lemma C.5; the one-line proof; and the 68/68 plus 4/4
end-to-end verifications. See `notes/PRIZE_PROOF_ROUND59_20260815.md` §8.
