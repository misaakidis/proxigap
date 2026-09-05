# THE GENERAL CHAIN — one proof chain for the smooth domain, read by the prize, by Crystalline, and by FRI/STARKs

**2026-09-05.** Written after `notes/PRIZE_PROOF_O026_20260902.md` §§77–81. One chain of four links on the smooth
domain, then the same chain read three times: as the safety half of the EF Proximity Prize (ePrint 2026/680), as the
binding theorem of Crystalline (`CRYSTALLINE.md`, `THE_PROTOCOL.md`), and as the soundness of FRI-style STARKs beyond
the Johnson radius. Statuses inline, `SAFETY.md` vocabulary: **[T]** proved and machine-asserted · **[P]** proved
symbolically · **[P as marked]** proved with named measured inputs · **[finite]** a finite computation, run where said ·
**[M]** measured, no proof · **[C]** open. Reading rule of the corpus: a later statement wins; nothing here retracts §79.

---

## 0. The object, in the vocabulary of `LANDING.md`

- **The smooth domain** `μ_{2h} ≅ ℤ/2h`, `h = 2^m`, is a complete binary **fold tower**: the fold is squaring,
  `μ_{2h} → μ_h`, and its fibres are the antipodal pairs `{ζ^t, −ζ^t}`.
- **The only cancellation is the fibre.** A vanishing sum of 2-power roots of unity is a sum of antipodal pairs
  (Rédei, de Bruijn, Lam–Leung). So a **pair-free** `T ⊆ ℤ/2h` — no two elements `h` apart — is exactly a **section
  of the fold** over its shadow `S = T \bmod h`: the fold is injective on `T`, and the sign word is the top address bit.
- **The records** are the elementary symmetric functions `e_j(T) = Σ_{|X|=j} ζ^{ΣX} ∈ ℤ[ζ_{2h}]`; `e_j(T) = 0` says the
  `j`-subset-sum count is `h`-periodic. **Safety(`j`)**: no pair-free `T` with `|T| ≥ j` has `e_j(T) = 0` over `ℤ`.
- **Three places** see a record: the ramified prime `𝔮 = (1−ζ)` above 2 (digits, Lucas, the carry automaton), the
  archimedean embeddings `ζ ↦ ω^c`, `c` odd (energy, Parseval), and a split prime `𝔭 | p` of degree 1 (the deployed
  field `𝔽_p ⊇ μ_{2h}`). The Galois group `(ℤ/2h)^× = ⟨−1⟩ × ⟨3⟩` acts on all three; `σ₃: ζ ↦ ζ³` is at once the
  Frobenius at 3, the shift operator of the digit ring, and a permutation of the embeddings.

## 1. The chain — four links

> **Link 1 — flatness `[P]`.** Pair-freeness is injectivity of the fold on `T`, so the records' power sums are flat in
> the mean: `Σ_c |e₁(ω^c)|² = h|T|`, and for every `ℓ = 2^a m` (`m` odd) `Σ_c |p_ℓ(ω^c)|² ≤ κ_ℓ\,h\,|T|` with
> `κ_ℓ = 2^{\max(a−1,0)}` (O026 §75(a), §80(c), §81(d)). Nothing in a generic subset of a generic group has this.

> **Link 2 — the eigen-law `[P]`.** For odd `j`, `p_j = σ_j(e₁)` is a Galois conjugate, and even power sums are
> `e₁` of fold-shadows. Newton–Girard therefore turns `e_j(T) = 0` into a polynomial relation among `f = e₁(T)`, its
> conjugates and its shadows, with leading term `f^j` (O026 §60, §80(a), §81(d)). At `j = 3`: `2σ₃(f) = f(3p₂ − f²)`.

> **Link 3 — the mass bound `[P]`, at every rung, uniform in `h`.** Read the eigen-law at every embedding, sum with
> Hölder against link 1, divide by `Σ|f|^j ≥ h|T|^{j/2}`: every conductor cancels and every correction carries a negative
> power of `\sqrt{|T|}`. Hence `|T| ≤ C(j)`: `12` at rung 3 (§77), `57, 483, 5581` at rungs 4, 5, 6 (§81(d), not sharp).
> An exact zero is a **small** object at **every** conductor.

> **Link 4 — the finite step `[P]` at `j = 3`; partial above.** With the mass bounded, the 2-adic digits (Kummer:
> `j` is not a submask of `|T|`; the mass law `|T| ≡ 2 \pmod 4`; equal-parity halves) leave finitely many half-splits
> `T = 2A ⊔ (2B+1)`, and the endgame kills each uniformly in `h`: the pair equations plus the duality
> `e_k(X) = y^{ΣX}e_{|X|−k}(X)^*` force a symmetric function of a half to have all conjugates of modulus 1, Kronecker makes
> it a root of unity, and pair-freeness (coordinate count) or a Pell condition in `ℤ[\sqrt2]` (trace `2|A|`, norm 1)
> contradicts it (§§78–80). At rung 3 every split dies: **ℤ-safety(3) is a theorem** (§79). At rung `j ≥ 4` the endgame
> is proved for a half of size `≤ 3` (§80 A, B) and open beyond — the binomial wall of §80(e′).

**Why there is no fifth link.** Both refuted conjectures of this arc (§§71–72) tried to close at a single non-archimedean
place. The closing move is archimedean and Galois-theoretic: the fold makes `T` flat, the Galois orbit makes the rung a
growth law, energy bounds the mass, and duality finishes. The 2-adic tower is the *address* of the configuration, not the
*reason* it cannot exist.

**Two statements with one name (§81).** ℤ-safety(3) is the record never `h`-periodic over `ℤ` — proved. **Mod-4
safety(3)** is the record never `h`-periodic mod 4 (`SAFETY_CHAIN.md` §0's elementary form) — strictly stronger,
`[T-enum]` at `h ≤ 16`, `[M]` at `h = 32`, `[C]` above. The chain proves the first and cannot reach the second: link 3
needs the exact eigen-law.

---

## 2. Reader one — the prize (`THE_PROOF.md`)

The prize is two-sided: name `δ^*` and prove correlated agreement below it and an attack above it. `THE_PROOF.md` names
`δ^* = 1 − ρ − a^*/n`, `a^* = 2^{s^*−1}+1`, and holds the argument as six steps under one principle — *everything
distributes over the fold* — with the ledger of §11. Where the chain above sits in it:

| piece of the prize argument | what it is | status |
|---|---|---|
| a lie is a gapped locator; the fold preserves the gap (`\mathrm{Res} = ±∏(u_i+u_j) ≠ 0`, the strong antichain) | link 0: pair-freeness is a section of the fold | `[P]` (§§3–5) |
| pin or pay; the slack law; corners or emptiness | the fold's carry calculus | `[P]` (§§6–7) |
| the staircase is Lucas; base `3^{N/2}`; `a^*` | the census half, the attack half's construction | `[P as marked]` (rungs 3–4 entry factors measured) |
| **the integral half of the residue**: no pair-free configuration has a silent record over `ℤ` | **ℤ-safety(3)**, links 1–4 | **`[P]` (§79)** |
| **the modular-only residue**: `p ∣ N(\text{record})` for the deployed prime | TIV / Theorem B — a finite divisibility certificate per prime | `[finite]`, **not run at deployment size** |
| the free-strata count's error term (exponential sums over `μ_N`, `N = p^{1/32}`) | why TIV has no general theorem yet | `[C]` (R537–R538) |

Two fences, stated plainly. (i) The identification of the safety side's integral obligation with **rung 3** is the S
lane's reduction (`SAFETY_2ADIC.md`, `SAFETY_CHAIN.md` §0: "the whole prize obligation on the safety side"), at the
statuses those documents give it; it is not re-audited here. (ii) `SAFETY_CHAIN` §0 states that obligation in the mod-4
form; for the prize, whose records live in `𝔽_p`, the relevant statement is the ℤ-form plus TIV, and that is what is now
proved plus finite. **The prize is not proved**: TIV is unrun and the attack half is `[P as marked]`.

## 3. Reader two — Crystalline (`CRYSTALLINE.md`, `THE_PROTOCOL.md`)

Commit = the folded record; open = the digits along a path; verify = unit divisions; **bind ⟺ no pair-free configuration
has a silent record at the depth the protocol carries** (the forgery compiler, S074 U-2, is extractor-free and
deterministic). The chain gives three different answers for three depths:

| protocol depth | binding statement at the ramified place | status |
|---|---|---|
| two digits (`𝔽₂[w]/(w^n)` and `ℤ/4`, the protocol as written) | mod-4 safety(3) | `[T-enum]` `h ≤ 16`, `[M]` `h = 32`, **`[C]` above** |
| `k = ⌈\log_2(C(h,3)+1)⌉ ≤ 3\log_2 h` digits (one machine word per coefficient) | ℤ-safety(3), because a mod-`2^k` zero of coefficients bounded by `C(h,3)` is an exact zero | **`[P]`** (§81(c); the compiler at depth `k` is the same unit-division argument, assert owed) |
| the deployed prime `𝔭 \| p` | ℤ-safety(3) **and** `p ∤ N(e₃(T))` (TIV) | `[P]` + `[finite]`, not run |

Everything else in `CRYSTALLINE.md` is unconditional and unchanged: completeness, canonical transcripts, recursion, the
zero quantum delta (S074 U-1), the hedge. **Crystalline's binding is a theorem at `3\log_2 h` digits and open at two.**

## 4. Reader three — FRI and traditional STARKs

FRI's commit phase is the randomized shadow of the fold (`CRYSTALLINE.md` §3): the same butterflies, with challenges
where Crystalline has digits. Its soundness is a proximity-gap statement at distance `δ`, and the literature's ledger
(`LANDING.md` §1.3) is:

| regime | error | status |
|---|---|---|
| below unique decoding, `δ < δ_{\min}/2` | `O(n)/|𝔽|` | theorem [BKS18; BCIKS20; ACFY25] |
| up to Johnson, `δ = 1 − \sqrt ρ − η` | `n·\mathrm{poly}(1/η)/|𝔽|` | theorem [BCIKS20; Hab25; BCHKS25; BCGM25] |
| beyond Johnson, up to `δ^*` | this corpus's chain | as in §2 |
| approaching capacity, `δ ≈ 1 − ρ − 1/Ω(\log n)` | `≥ n^{Ω(1)}/|𝔽|` | theorem [KKH26; CGHLL26; Kam26] |

What the chain says to a STARK implementer:

1. **Deployed parameters sit at or below Johnson** (`THE_PROOF.md` §1 scope). Their soundness is a published theorem
   and does not depend on anything in this repository. Nothing here weakens or strengthens a system in use.
2. **Beyond Johnson** the safety side is links 1–4 (integral, proved at rung 3) plus TIV at the deployed prime (finite,
   unrun). The prime enters exactly once: through the norm of a record. The Goldilocks, BabyBear and Mersenne-31 style
   fields are each one certificate away from the beyond-Johnson guarantee at their conductor — a computation, not a
   theorem, and not yet performed.
3. **The attack band** `(δ^*, 1−ρ)` is a sliver of relative width `≈ 3.9·10^{−3}` below capacity
   (`notes/PRIZE_SCOPE_ATTACK_APPLICABILITY_20260825.md`): a tightness counterexample for capacity-seeking proposals,
   not an exploit.
4. **A deterministic alternative exists at the encoding layer.** Carrying `3\log_2 h` 2-adic digits of the record
   instead of sampling makes the structural rounds query-free with binding a theorem (§3, row 2), and the Fiat–Shamir
   and grinding surface shrinks to the mod-`p` compression rounds (`CRYSTALLINE.md` §2). The hedge (a digest over the
   canonical transcript) keeps FRI's posture meanwhile.

---

## 5. The ledger, in one table

| statement | status |
|---|---|
| ℤ-safety(1), (2) | `[P]` (pair-freeness; O026 §75(b)) |
| **ℤ-safety(3)** — no pair-free `T`, `|T| ≥ 3`, has `e₃(T) = 0` over `ℤ`, every `h = 2^m` | **`[P]`** (§79) |
| mass bound at every rung, `|T| ≤ C(j)` independent of `h` | `[P]` (§77, §81(d)) |
| ℤ-safety(`j`), `j ≥ 4` | `[C]` — finite step open past a half of size 3 (§80) |
| mod-4 safety(3) (elementary form; two-digit Crystalline) | `[T-enum]` `h ≤ 16`, `[M]` `h = 32`, `[C]` above |
| Crystalline binding at `3\log_2 h` digits | `[P]` modulo the depth-`k` compiler assert (§81(c)) |
| TIV at a named prime | `[finite]`, not run at deployment size |
| the prize's attack half, `δ^* = 1 − ρ − a^*/n` | `[P as marked]` (`THE_PROOF.md` §11) |
| **the prize** | **not proved** |

## 6. What would close each open row

- **ℤ-safety(`j`)**: a uniform-in-`j` endgame — the pair equations at rung `j` are `⌈(j+1)/2⌉`-term sums, and the
  divide-by-the-conjugate move needs binomials. The candidate replacement is to apply link 3 *inside a half* (the halves
  are pair-free in `ℤ/h` and inherit an eigen-law from the pair equations), descending the tower until a half is small.
- **Mod-4 safety(3)**: not reachable by the chain; a genuinely 2-adic statement. The census's kill depth `d^* ≤ 5 ≪ h`
  says it holds with an enormous margin where measured; a proof would have to explain the margin. Or bypass it: carry
  `3\log_2 h` digits.
- **TIV**: run Theorem B at the deployed conductor and prime; a general theorem needs subgroup exponential-sum bounds at
  `N = p^{1/32}`, below the range where they are known.
- **The attack half**: replace the measured rung-3/rung-4 entry factors of the staircase by derivations.

**ℤ-safety(3) is proved. Mod-4 safety(3) is not proved. Safety(`j ≥ 4`) is not proved. The prize is not proved.**
