# The proof chain, proposed in full — one organizing principle, seven links, two theorems, one computation

*2026-09-08. Status tags as in AGENTS.md. This note proposes the complete chain from the prize statement
(`LANDING.md` §1.1) to a proof, names the links that are proved, reduced, or open, and says for each open link
what the structural theorem is and why it is the natural place for a general proof. It does not prove the prize.*

## 0. The organizing principle

Everything in the prize is the arithmetic of one ring, `ℤ[ζ_n]` with `n = 2^m`, at its three kinds of places, and
each cell of the campaign's `2×2` (`(S)` which sets pierce × `(C)` how many distinct certificates; over `ℚ̄` × over
`𝔽_p`) is governed by one of them:

| place | symmetry / structure | what it decides | status |
|---|---|---|---|
| **Galois** (`(ℤ/n)^× ≅` dilations; subgroup chain `=` the fold tower) | **shell closure**: `\hat f(i) = 0 ⟹ \hat f(bi) = 0`, `b` odd (NS1003 §65) | `(S/ℚ̄)` for every coset/moment-map line, every rung, every conductor | **proved** |
| **the ramified prime over `2`** (`(1−ζ)`, totally ramified; residue field `𝔽_2`) | **depth**: `v(e_j(T))/h`; the `2`-adic tree; the fold as Frobenius (§54, §67–§70) | non-vanishing of records `(K1)`, hence non-lacunarity, hence `(S/ℚ̄)` for general lines | open: **bounded depth** |
| **the split primes over `p`** (`𝔭_c = (p, ζ − g^c)`, `n/2` of them, permuted by Galois) | **no symmetry** (`⟨p⟩ = 1` exactly for NTT-friendly `p`, §66); only the norm (effective from conductor `2n/a` down, §59) and certificates (§62) | the bottom row `(O2𝔭)`, `(C𝔭)`: accidental pierced sets and coincident certificates | reduced to lattice counts; one certificate in progress |

The attack half and the safety half are the same count (§31): a subset sum of roots of unity, distinct over `ℚ̄`
by Lam–Leung, distinct modulo `𝔭` iff no ternary vector lies in the ideal lattice `𝔭 ∩ [−2,2]^{h}`.

## 1. The chain

`(E0)` **exact rung** — proved. The rest:

| link | statement | mechanism | status |
|---|---|---|---|
| **L1** `(S/ℚ̄)`, coset lines | pierced at rung `a` ⟺ union of `μ_{2^{⌊\log_2 a⌋+1}}`-cosets | shell closure (§65) | **proved**, all rungs and conductors |
| **L2** `(S/ℚ̄)`, general lines | block rigidity: affine branch (NS1002 §24) **proved**; first branch ⟸ `s' ≠ 1` (§33); non-lacunarity of `E_S·H` ⟸ **`(Θ1)`**; defect count **proved** (§30) | Galois for the branches; the ramified prime for `(Θ1)` | open: `(Θ1)`, `s' ≠ 1` |
| **L3** `(C/ℚ̄)` | `3^{N/2}` distinct certificates | Lam–Leung | **proved** (§31) |
| **L4** propagation | the fold tower transports piercing between conductors (NS1001 §14(b),(e)) | the transport identity on null sets | open, untouched |
| **L5** `(E1)` attack | the two-term line has `> 2^{126.857}` distinct certificates at the rung | **§71**: Plotkin's clique bound needs only `λ_1(L_I) > 13.5` on `\|I\| = 84` (`≥ 2^{127.55}`), not the full radius `18.11` | **closes with one enumeration of hours** (running); radius `14` certified on `\|I\| = 82` |
| **L6** `(S/𝔽_p)` `=` `(O2𝔭)` | accidental pierced sets at the named prime are few enough on every line | the residue at the base is the ternary count `\#(𝔭 ∩ \{0,±1\}^{128})` (B140); **§72**: the sub-box clique bound gives `≤ 5·3^{46} = 2^{75.2}` from the certified radius `14`, `51` bits below budget | **closed for the coordinate-section lines** (§72; the attack's family included); **open for general lines** (§76: the base residue is a rung-`j` silence against the line's data — the modular `(TOE)` at conductor `256`) |
| **L7** `(E2)/(E4)` effectivity | the `ℚ̄` theorem transfers to `r_{\rm BLS12-381}` | `=` L5 + L6; no other route exists (§66: any equivariant argument treats all `n/2` primes at once, i.e. is the norm) | open `=` L6 |

**Proved:** L1, L3, half of L2, `(E0)`, and (§72) L6 for the coordinate-section lines (§76 for the scope). **One computation, hours (§71):** L5 — the lower half of the prize. **What remains is characteristic zero:** `(Θ1)`, `s' ≠ 1`, L4; `(Θ4)` only if NS1003's own descent needs the `\{−2..2\}` count on the safety side. **Two
structural links:** `s' ≠ 1` and L4.

## 2. `(Θ1)` — the bounded-depth theorem (the `2`-power Chebotarev)

> **`(Θ1)`.** For every fold-injective `T ⊂ ℤ/2^m` (no antipodal pair) and `0 < j < |T|`: `8 ∤ e_j(T)` — the
> `2`-adic depth `⌊v(e_j(T))/h⌋` is at most `2`. Hence `(K1)`: `e_j(T) ≠ 0`; and with `H` of degree `< |S|`, the
> Toeplitz form `(TOE)`.

This is Chebotarev's theorem on Vandermonde minors at prime-power order, restricted to the sets on which it can
hold (Tao's uncertainty principle fails for combs, §50). Why it is the natural theorem, and what is now known:

- **Depth is a tower.** The Frobenius identity (§54, §67(FS)) `(−1)^je_j(T)^2 + 2Σ_{i<j}(−1)^ie_i(T)e_{2j−i}(T)
  = (−1)^je_j(V)` makes the second layer at conductor `n` the first at `2n`; `e_j(V)`, the fold's record, is an
  explicit complete homogeneous symmetric function of the fold's complement (§67, §70), zero on every divisible
  layer of a two-point fold (§68).
- **Depth `1` is a fold property and is classified for two points** (§68): `2 \mid e_j(T) ⟺ v_2(j+1) + v_2(a−b) ≥
  \log_2 h + 1`, by a leading-term argument whose only ties cancel by parity.
- **Depth `2` lives on the exact middle layer `j = |T|/2`** — exact for every fold with `|W| ≤ 7` at `h = 32` and
  `|W| ≤ 5` at `h = 64` (§69–§70 and the scans of 2026-09-08): two-point folds with `16 \mid (a−b)`, four-point folds
  `\{0,c,2c,c+h/2\}`, six-point folds at `j = h/2−3`; never at odd `|T|`, never off the middle. Every depth-`2`
  value seen lies in `[2h, 5h/2 − 2]` (`158` at `h = 64`, `76` at `h = 32`, `276` at `h = 128`).
- **The middle layer is the real layer.** By reciprocity `e_{k−i}(T) = ±ζ^{ΣT}σ_{−1}(e_i(T))`, so at `j = k/2` the
  convolution `Σ_{i<j}(−1)^ie_ie_{2j−i}` is `ζ^{ΣT}` times a **sum of relative norms** `N_{ℚ(ζ)/ℚ(ζ)^+}(e_i)`, and
  `ζ^{−ΣT/2}e_{k/2}` lies in the real subfield, where valuations are even. This is why depth `2` is confined to the
  middle layer and why every depth-`2` valuation is even.

**Proposed proof shape** `[X]` **(NS1003 §74: false as stated — on every divisible record the convolution's minimal terms tie and its valuation exceeds the minimum; the second layer is cancellation, §§55–56's carry law, not a leading term).** Induction on the conductor through the Frobenius identity: assume depth `≤ 2` at `n`
for all fold-injective sets; at `2n`, depth `3` of `e_j(T̃)` needs `v(Σ_{i<j}(−1)^ie_ie_{2j−i}) ≥ 5h` with every
factor of depth `≤ 2`; off the middle layer the pairs `(i, 2j−i)` are not reciprocal and the leading term of the
convolution is a single product (to be proved: no ties); on the middle layer the sum is a sum of norms and the
`2`-adic leading term of a sum of norms is decided by the parity of the number of minimal-valuation summands. The
two-point case is the test bed: `e_j(T) = Σ_{k≥1}D^kq(α)(απ)^{k−1}` (§70) makes the middle-layer depth the
cancellation among *multiple-removal* records weighted by `π^{k−1}`, `v(π) = 2^{v_2 d}`. What is **not** in hand
is the no-tie statement off the middle layer and the norm-parity statement on it; both are finite, exact
computations at any conductor (the `τ ∈ \mathrm{im}\,L_V` test of §69 is the depth-`2` version) and the symbolic
proof is the open work.

**Added 2026-09-08 (NS1003 §77) — the object, named.** `(Θ1)`'s minors are the rectangular Schur functions
`s_{((q+1)^j)}(ζ^S)`, i.e. the minors of the `2^k`-point DFT with pair-free rows and two-interval columns — so the
"`2`-power Chebotarev" above is literally a Chebotarev-type statement about `F_{2^k}`. Rung `0` of its `2`-adic ladder is
the Weyl dimension mod `2` (empty at `m = 128`), Lascoux's expansion is the whole ladder, and the depth tower is the
`2`-adic Taylor expansion of the minor in the top-bit signs over the fold (depth `2` = §69's linear layer). The
bounded-depth statement is now `(TOE^{++})`, measured to `n = 64`; the proof shape to try next is the decimation
recursion `[A \| ΣD_0B]` (transversality at conductor `h`), and the external check is Delvaux–Van Barel (2008).

**Added 2026-09-08 (NS1003 §78) — the row rung.** The DFT-minor form is symmetric; on the row side Chebotarev's
argument gives: a set with the `2`-adic difference profile of an interval is full-spark in `F_{2^k}`, with every
`𝔭`-adic digit of every minor in closed form. Every full section and every odd-step-AP fold has the profile, so
`(Θ1)` is **closed at `\|U\| = 128`** and on the AP-fold family; the remaining case is the doubly-even pairs.

## 3. `(Θ2)` — the certificate (one computation)

`λ_1(L_I) > 18.11` for `I = [0,82)` and two random `82`-subsets, `L_I = 𝔭 ∩ ℤ^I` the prime ideal `(p, ζ_{256} − g)`
in the power basis (§59–§62). Certified: radius `12` on all three (§62), **radius `14` on `I = [0,82)`** (today,
`8571` s from a BKZ-`40` basis). Measured scaling from radius `12` to `14` is `75× ≈ (14/12)^{28}`, not
`R^{22}`: the remaining factor to `18.11` is `≈ 2^{10.4}`, i.e. **months of one core at this speed**, and O026 §161(a)
prices the full Gama–Nguyen–Regev enumeration on a BKZ-`40` basis at `2^{55.5}` nodes `≈ 70` core-years; a BKZ-`60`
basis cuts bits, not orders of magnitude. `[X]` §62's "workstation-week" and this note's first "workstation-month"
are both too optimistic. Expected to hold with probability `≈ 1 − 2^{−9}`
(GH `18.89`). This closes L5, the attack half at the named prime, with no further theory.

## 4. `(Θ4)` — the named-prime safety count (the wall)

> **`(Θ4)`.** `\#(𝔭 ∩ [−2,2]^{128}) ≤ 2^{67}` for `𝔭 = (p, ζ_{256} − g)`, and its descent form for every line.

Heuristic value `5^{128}/p = 2^{42}`; the Galois average gives `\#(𝔭_c ∩ \text{box}) = \frac{1}{64}\#\{v : p \mid
N(α_v)\}`, and `p \mid N(α_v)` iff the ternary polynomial `F_v` has a root among the primitive `256`-th roots of
unity in `𝔽_p`. Three facts fix what a proof can and cannot be:

1. **No symmetry can do it** (§66): `⟨p⟩ = 1`, so every equivariant argument is the norm, and the norm is
   effective only from conductor `2n/a` down — which is exactly why the descent stops at `256` and the count
   lives in dimension `128`.
2. **Poisson summation is the same wall**: `\#(𝔭 ∩ \text{box}) = \frac1p Σ_k ∏_{i<128} D_2(kg^i/p)`; the
   absolute-value bound gives `‖D_2‖_1^{128} ≈ 2^{81} > 2^{67}` — the signed cancellation is the whole content,
   and it is the distribution of the order-`256` cosets `k⟨g⟩` in `𝔽_p`, which no exponential-sum theorem controls
   at `|⟨g⟩| = 256 ≪ p^{ε}`.
3. **What is in reach is certification of sub-boxes** (`(Θ2)` is the `|I| = 82` case) and the effective floors
   (`Σv_i^2 ≥ 16`, §59). A proof of `(Θ4)` in full is a new idea, not a longer computation.

So the honest shape of L6 is: the `ℚ̄` theorem (L1–L4) plus `(Θ4)`; and `(Θ4)` is where the prize is genuinely
open at the named prime, independent of everything on the `2`-adic side.

**What `THE_SYNTHESIS.md` (pushed by the parallel session, 2026-09-08) adds to this link.** O026 §106 proved, for
every deployed field, that the safety obligation at the unramified place *is* "no ternary vector in the prime ideal
`𝔭 = (p, ζ − g)`" — so the bottom row of the `2×2` is **one** statement, `(K2) = (C𝔭)`, for both halves — and that
Minkowski certifies it one rank-bracket below the answer rung (`a' = 8193` for BLS12-381): correlated agreement
holds **unconditionally** at `δ' = 1 − ρ − a'/n`, beyond Johnson in every menu row, and the band `(δ', δ*)` of
width `≈ 3.9 × 10^{−3}` is exactly what `(Θ4)` must close. Two arcs landed on the same ideal at the same rung
independently. The first thing to do on this link is the synthesis's thread 4: check whether §106's bracket and
§62's dimension-`82` certificate are the same lattice at two rigor levels.

## 5. Order of work, and what to stop doing

1. **Finish `(Θ2)`** off-session on a BKZ-`60` basis (scripts and bases in the scratchpad must be copied out).
   Closes the attack half at `r_{\rm BLS12-381}`.
2. **Prove `(Θ1)`** through the Frobenius identity in the two forms above (no-tie off the middle layer; norm
   parity on it). Stop classifying the depth-`2` locus: the exact test of §69 answers any instance, and the
   locus is not the theorem. Bank only the two lemmas.
3. **Close `s' ≠ 1` and L4** with the block-rigidity machinery of NS1002 §22–§25; both are Galois arguments.
4. **`(Θ4)`**: a new idea. Candidates that are *not* it: symmetry (§66), Poisson with absolute values (above),
   packing bounds (§59). Candidates worth one honest attempt each: (i) a **second-moment over lines** — the
   variance of the incidence count over the Galois orbit of a line is a norm of a resultant, computable; (ii)
   **descent of `(Θ4)` itself** — whether the count at conductor `256` is a sum over conductor-`128` counts with
   the same energy floor (the family `𝓛(n,a)`, §65(c)); (iii) **the sub-box union** — whether `[−2,2]^{128}` is
   covered by `2^{c}` sub-boxes of dimension `≤ 83` on which `(Θ2)`-type certificates apply, with `c ≤ 67 − 42`.


## 6. Prior art in the other arcs — has any of this been proved already? (checked 2026-09-08 against `THE_SYNTHESIS.md`, the O026 note, the S-series ledgers and the prize-track arc)

**`(Θ1)` — no.** No arc proves a depth ceiling beyond `j = 1`. The closest proved results:
- **Prize-track Corollary 35.1**: `v_λ(σ_1(S)) ≤ u/2 − 1` for every antipodal-free `S` — a *sharp* depth ceiling at
  `j = 1` (attained by the half-subgroup, Theorem 37: `v_λ(σ_1(S_m)) = (u/2)(1 − 1/m)`); Theorems 34–35 (submask
  inversion, `= §54`'s shallow law at `j = 1`); Theorem 36 (separation at `a ≡ 6 \pmod 8`: `v(σ_3) ≥ v(σ_1) + 1` by
  Newton's identity and "every unit is `≡ 1 \pmod λ`") — the same leading-term calculus as §68, at `j ≤ 3`.
- **S-series `[P, S113]` depth–weight bound**: `v(m_A) ≤ h − h/|A|` with equality **iff `A` is a coset of a
  `2`-power subgroup** — a five-line parity-split induction, in the shadow ring, at `j = 1`.
- **NS1003 §29(e)** already recorded that every mod-`2` counterexample sits **at the middle coefficient
  `j = k/2`** — the middle-layer phenomenon was seen in the shadow before §69–§70 saw it in the depth.
- **Constraints on any proof** (`THE_SYNTHESIS.md` §9): no argument factoring through the mod-`2` shadow (§29(e)); the
  parity lever is exhausted (§47(f)) — a proof must use *values* beyond mod `2`. The proof shape of §2 above complies:
  it works with exact valuations through the Frobenius tower, and its middle-layer input (reciprocity `= ⟨−1⟩`, the
  duality face) is the second face the synthesis says is necessary.

**`(Θ4)` — no.** Not proved; three proved neighbours, none of which reaches the answer rung:
- **O026 §106** `[P as marked]`: injectivity at the unramified place is exactly "no ternary vector in `𝔭 = (p, ζ−g)`";
  Minkowski certifies it iff `p > L^{L/2}`, i.e. at rank `L_{cert} = 64` for 256-bit fields — **correlated agreement
  unconditionally at `δ' = 1 − ρ − a'/n`** — `a' = 16385 = 2a^* − 1` under the correct reading (census
  differences are ternary, so `d ∈ \{−2..2\}^L`, rank `L_{cert} = 32`), one bracket below `δ^*`; the binary reading in
  §106's table (`L_{cert} = 64`, `a' = 8193 = a^*`) would reach the answer rung but does not apply. Beyond Johnson in
  every menu row either way; the band `(δ', δ^*)` is the open part.
- **O026 §100** `[P]`: the `𝔭`-silent fraction of pair-free configurations is `≤ (5/2)\log_p n ≤ 5/64` — the one proved
  quantitative statement on the modular half (its hypothesis, ℤ-safety(3), is now unconditional by §39).
- **O026 §161** `[P]+[D]`: the layer theorem — safety for all sufficiently large `r ≡ 1 \pmod{256}` given the char-`0`
  count, with the effective threshold **`r_0 ≈ 2^{10^3}` provable** against `r ≈ 2^{255}`; and pigeonhole: on all `128`
  coordinates a nonzero `d ∈ \{−2..2\}^{128}` with `Σ d_ag^a ≡ 0` *exists* for every prime `< 2^{256}`, so `(Θ4)` is a
  count, never an emptiness — the attack's `84` coordinates sit `61` bits below the pigeonhole threshold.

So the two theorems are genuinely open, and the arcs converge: the same ideal, the same rung, the same ceiling shape
(`j = 1` proved sharp, `j` general open), the same effectivity gap (`2^{1000}` vs `2^{255}`). **Do not re-derive**:
§104 = §59 (energy floor), Cor 35.1 = safety(1)'s depth form, Thm 34–35 = §54 at `j = 1`.


## 7. The characteristic-zero half — two chains, one decisive audit (added 2026-09-08, after §§72–74)

The two chains do not need the same characteristic-zero input:

- **NS1003's chain** (THE_COMPLETE_CHAIN §2) lets the gap of `E_{T⊎D}` sit **anywhere** (Prony/Hankel/Wronskian
  forms; §34: at the prize a silent run begins no earlier than index `544`), so a general line needs `(TOE)`, whose
  base case is `(K1)` for **every** `j` — the open keystone.
- **THE_PROOF's chain** (`THE_PROOF.md` §§4–9, `CHAIN.md` A9, B126–B151) writes the rung-`a` failure as a locator whose
  **first `a−1` coefficients vanish** (`e_1 = ⋯ = e_{a−1} = 0`, the gap at the bottom — A9 for the monomial pair; for a
  general line the *proportionality* `Λ_{f_0} = −γΛ_{f_1}` of syndrome polynomials, §2¾), and descends it by the
  parity split with the window always at the bottom (`Ā(y)B(y) ≡ 1 \bmod y^{⌈a/2⌉}`, §6). At every level the only
  non-vanishing it uses is **`e_1` of a pair-free carry** (Lam–Leung, the antichain) plus the slack law; its
  characteristic-zero residue is "horizon-corner rigidity at conductor `≤ 256`" (B151(iv)) and the **measured** entry
  factors at rungs `3–4` (§11) — **no `(K1)` for general `j` anywhere**. Its terminal cells (B151(iii)) are the
  `e_1`-face of the base injectivity, which is why B140's residue count is the ternary count (§72 bounds it).

**The decisive audit.** Whether THE_PROOF's descent covers a general line `(f_0, f_1)` — i.e. whether the "shared
locator / truncated band stack" of §5 and the free-branch row rank of B151(i) hold for arbitrary words, or only for the
monomial pair on which A9's bottom-gap form is derived — decides which residue the prize actually has: `(K1)` for all
`j` (NS1003) or corner rigidity at conductor `≤ 256` plus two measured factors (THE_PROOF). §74 shows the general-`j`
depth route has no leading-term proof; §§32/38/O026 §79 prove the `e_1, e_2, e_3` faces at every conductor. **If the
audit passes, the characteristic-zero half is one finite conductor-`256` statement plus the replacement of two measured
factors by proofs; if it fails at a named step, that step is the exact place where `(K1)` beyond `j ≤ 3` is forced.**
Do this audit before any further work on `(K1)`.

**Audit done (NS1003 §75, `notes/AUDIT_THEPROOF_GENERAL_LINE_20260908.md`): `[X]` the conditional above fails.** THE_PROOF's descent covers only the coordinate-section lines (its normal form is the monomial specialization); a general line would need B129(b)'s extremality (retracted on measurement) or a section-free bound (open); and its terminals are `(K1)` at conductor `≤ 256` for every interior `j`. **Both chains rest on `(K1)`.** The characteristic-zero core of the prize is: `(K1)` at conductor `256`, `|U| ≤ 128`, interior `j` (proved for `j ∈ \{1,2,m−2,m−1\}`, `j = 3` reduced); plus `(TOE)` or a section-free bound for general lines; plus `s' ≠ 1` and propagation.

**The prize is not proved.** The chain above is complete in the sense that nothing else is needed; it is
conditional on `(Θ1)`, `(Θ4)`, `s' ≠ 1`, L4, and the finite computation `(Θ2)`.
