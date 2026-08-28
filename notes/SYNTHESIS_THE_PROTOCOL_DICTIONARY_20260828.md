# SYNTHESIS — THE PROTOCOL DICTIONARY (R628–R630): the safety theorem read as an IOP with no assumptions anywhere; its one **empty** row (batching, provably unavailable) is why the kill layer is a case analysis, and its one **prime-dependent** row is exactly where the field's own proofs become prime-dependent too — where they *select* a prime and we are handed one

**2026-08-28. Consolidation of the arc following `HANDOFF_THE_UNIVERSAL_EQUATION_20260827.md`
(R586–R626) and `PRIZE_PROOF_ROUND627`.** Rounds in `notes/PRIZE_PROOF_ROUND628..630`; scripts in
`experiments/r628_*.py`, `r629_lemmas.py`, `r630_tiv.py`. The digital tower stays digital: R628–R629
add no archimedean input and no counting against a real place. R630 is deliberately *outside* the
tower — it is the first quantitative round on the per-prime residue, and it is separated from the
tower's ledger for that reason.

---

## I. The state in one paragraph

The arc began as an audit: the safety proof had been written in FRI/AIR/Merkle language since R586,
and the question was whether the naming did any work. It did. **Three rows of the dictionary were
missing**, and supplying them produced two theorems and one impossibility. *(i)* Unwrapping the
group ring turns the collision condition into algebraic linking — `v_Ω | Ẽ₃` with
`v_Ω = y^h − 1` — and **the carry vector the kill layer has read since R610 *is* the ALI quotient**
`Ẽ₃ div v_Ω`; the terminal record `j = 3` is the first non-degenerate ALI rate `1/j`. *(ii)* In
characteristic 2 the domain `μ_h` is one point of multiplicity `h`, so FRI's `h` queries are the `h`
digits of one filtration and the only out-of-domain direction is the **dual** ball tree; the sampler
that reaches it is `×3`, and it has **zero entropy** — R599's Galois filter, restated in protocol
coordinates. *(iii)* Batching is **provably unavailable** (the node equation is `𝔽₂`-rational, the
sampler has no entropy), which is the structural reason the kill layer is a case analysis rather
than one random check. The DEEP lens then paid for itself twice: it collapsed the kill layer's four
regime-specific value laws into **one certifier law** — the kill class is the ternary shadow of the
half-ball the defect *avoids* — which R629 **proved**, closing two handoff items; and, turned on the
one place where the incumbent literature's own proofs stop being prime-free, it produced the first
unconditional statements about the per-prime residue: **`log₂p > (L/2)log₂L ⟹ TIV-free`** (tight)
against **`2^L > p ⟹ a TIV exists`**, with the deployed-prime table between them.

## II. The ledger of the arc

| result | round |
|---|---|
| The dictionary audited against [BBHR18a]/[Hab22]/[BGKS20]/[BCS16]/[BCIKS20]; **three rows missing** | R628 |
| **THE CARRY IS THE ALI QUOTIENT** `K = Ẽ₃ div v_Ω` (telescoping proof); collision ⟺ `ord_{y=1}(Ẽ₃) ≥ h`; `j = 3` = the first non-degenerate ALI rate | R628 |
| Socle identity `Z = w^{h−1}` (the deep line is the top digit); `λ = 0` in support coordinates; the division-free selector form `u·κ₂ = τ^v σ₃(u)` | R628 |
| **THE DEEP QUERY IS A NODE OF THE DUAL BALL TREE**; the `⟨3⟩` sampler has **zero entropy** (equivariance, 32/32 and 176/176) | R628 |
| **THE CERTIFIER LAW** measured at four conductors; the root corollary; `ord_{y=1}(Ẽ₃) = h` as a third equivalent form; excess profile `{0,2,4,5}` | R628 |
| **The batching impossibility**; the Merkle layer is arithmetic, not cryptographic (`TieMin` binds by a lemma, not by a random oracle) | R628 |
| **CLAUSE 2 PROVED** — `val(j) = j + hb` by the four-piece split; the **source principle** made general | R629 |
| **`W = [t = a+1]` PROVED**; the complement class in six lines, no partition count | R629 |
| The literature's three postures on the prime: prime-free positive proofs, capacity-by-genericity, attack-side norm certificates | R630 |
| The TIV criterion + Galois-stability of the ternary cube (discharges Galois-naturality) | R630 |
| **The norm bound `\|N(v)\| ≤ w^{L/2}`, tight** ⟹ the certificate `log₂p > (L/2)log₂L` | R630 |
| **The pigeonhole ceiling** `2^L > p ⟹ TIV exists`; the deployed-prime table; **Goldilocks provably has a TIV at rank 64** | R630 |
| At `L = 128`: no TIV of weight `≤ 15`; the merit-factor door and the `ℓ₂/ℓ∞` door both closed | R630 |
| The bad-prime density `≤ 2^{−37.6}` for 256-bit primes ([KKH26] §2.3's template, run our way) | R630 |

## III. The mechanism stack

1. **Unwrap.** Work in `ℤ[y]` against the vanishing polynomial `v_Ω = y^h − 1`, not in `𝔽₂[ℤ/h]`.
   The cyclic wrap *is* the quotient; making it a quotient gives it a name and a degree bound.
2. **Pushforward.** `π_g : ℤ[ℤ/h] ↠ ℤ[ℤ/g]` commutes with every `σ_c` and with the squaring carry
   `γ(F) = (F²−σ₂F)/2`, hence with the record itself: `π_g(𝒟) = 𝒟(π_g f)`. Class sums are a ring
   operation — which is what kills the count part mod 4.
3. **Top-bit freedom.** `h/2 ≡ 0 (mod g)` for every kill scale, so flipping a point's top bit never
   changes a triple's class. Every involution in the proof is free of charge.
4. **One band lemma.** Exactly one of `Σ, Σ+d'` lies in `[h,2h)` ⟺ `Σ mod h ∈ [h−d', h)` — covers
   `d' = h` (the two-bit flip), `d' = h/2` (the single flip) and `d' = d` (the `p ↔ p'` swap).
5. **Ternary avoidance.** The window class `ρ ≡ 3β` pulls a point back into the very ball that was
   removed — which is why the bulk and the both-defect triples pay nothing.
6. **Ternary shadow parity.** `Ψ(n,γ) ≡ 1 + γ` because `3^{-1}` is odd, so the two boundary
   preimages sit exactly `n/2` apart. This is the whole content of the root cancellation.
7. **Product of conjugates.** The same instrument at the prime: `Σ_{j odd}|v(ζ^j)|² = L·w` plus
   AM–GM bounds the norm — the tower matches digits, the per-prime side bounds sizes, and both are
   statements about the same product.

## IV. What remains (the complete list)

1. **The realization theorem** (R627) — unchanged, and still the campaign's single remaining
   mathematical statement for terminal `j = 3`. R628 §8 supplies new coordinates for it: the carry
   side is now an explicit polynomial of degree `< 2h`, and degree bounds are what the ALI form buys.
2. **(EXH)** and the co-ball law's `⊆` beyond `h = 16` — untouched by this arc.
3. **Odd records `j = 5, 7`** — inherit R628 §3 verbatim (`deg Ẽ_j < jh`, ALI rate `1/j`, carry again
   the quotient).
4. ~~The rank question~~ — **SETTLED, R631**: conductor 256, **rank 128**, set by the budget
   (`N* = n/(a*−1) = 2A/H`), so `L = ½·log₂|F|` at the menu row and the question is **scale-invariant**
   — the norm certificate can never bite above 32-bit fields and the pigeonhole never bites, leaving
   a `0.2075·log₂|F|` heuristic margin (53 bits) and B140's per-instance BKZ decision at density
   `0.7925` at every scale. What moves the residue is the **rate**: at `ρ = 1/16` the rank is 256 and
   the heuristic predicts `≈2^{149.8}` TIVs. **Remaining on that side: a verifier, not a bound.**
5. Outside the tower, unchanged: the assembly document and the per-prime finite check.

**Closed by this arc:** handoff item 2 (the `3μ` value derivation — closed *and* superseded: there
is no `3μ` law, there is one law) and handoff item 3 (the flagged partition count
`δ_{h/2}(e₃(I)) = −(h²−4)/12`, permanently off the critical path — the complement class dies at the
root). Layer 4 on the habitat is now proved rather than measured.

## V. Corrections ledger (owned in-arc)

- **R628 §§1, 3 used `K` for two different elements** — the node carry `κ₂ = f² + e₂` of
  `σ₃(f) = f·κ₂`, and the wrap vector `K` (the ALI quotient's image). Only the latter is the subject
  of the quotient identity. Owned in R629 §10; R628 edited to disambiguate.
- **R628's first pass reported a spurious order for the full circle**, from a divisibility test on
  the wrong root (`y` instead of `y+1`). Caught by the census cross-check (219 against 218) before
  anything was built on it.
- **The per-prime target was first stated backwards** — as "a lower bound on `min |N(v)|`", which is
  the `ℓ∞`-SVP phrasing for which no tools exist. The workable form is an **upper** bound on
  `max |N(v)|` over *all* nonzero ternary `v` (R630 §2), and that one is provable and tight.

## VI. Cross-validation

The certifier law was **found by measurement** (R628, four conductors, three clauses independently),
then **proved** (R629), then **every lemma of the proof independently machine-checked**
(`r629_lemmas.py`: L1–L6 and both theorems, 1040 habitat members and 3760 window classes at
`h = 16/32/64`, sub-lemmas to `h = 4096`, zero failures) — the arc's measure → pattern → prove loop
run to completion for the first time on a value law. The root corollary is derived three equivalent
ways (`root fires ⟺ t = a+1 ⟺ W = 1 ⟺ ord_{y=1}(Ẽ₃) = h`), each checked member-wise. The
carry/ALI-quotient identity is proved by telescoping and verified on 1,200 random supports plus the
full habitat at two conductors. R630 §3's certificate is proved and then confirmed **exhaustively**
against the complete `3^8 − 1 = 6560`-vector census at `N = 16`, which also reproduces B137/R534's
published accident table (`p = 17, 97, 193, 353, 577 → 2560, 512, 256, 256, 128`) — an independent
re-derivation of a banked number from a different direction.

## VII. The one-sentence takeaway

> ### Every component of the safety proof is unconditional — the fold is an identity, the AIR carries no error term, and the Merkle hash binds by a lemma rather than a random oracle; the field's one component that *is* an assumption (the commitment layer) we do not need, and the field's one tool we cannot have (batching) is exactly what the per-node case analysis replaces. The single place where our proof and theirs both become prime-dependent is the same place — and there the literature chooses its prime, while the prize hands us one.

**The prize is not proved.** Distance after this arc: the realization theorem, (EXH), the odd-`j`
routing, the rank question, then assembly and the per-prime computation.
