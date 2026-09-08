# THE GENERAL CHAIN — one proof chain for the smooth domain, read by the prize, by Crystalline, and by FRI/STARKs

**2026-09-05.** Written after `notes/PRIZE_PROOF_O026_20260902.md` §§77–81; elementary synthesis of §§81–87 in `SYNTHESIS_SESSION_O026_81_87_20260905.md`. One chain of four links on the smooth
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

> **Link 2 — the eigen-law `[P]`.** Newton–Girard turns `e_j(T) = 0` into a polynomial relation among the power sums
> `p_ℓ = e₁(ℓT)` of the dilates, with leading term `f^j`, `f = p₁` (O026 §60, §80(a), §81(d)). At `j = 3`:
> `2p₃ = f(3p₂ − f²)`. On the smooth domain the odd dilates are Galois conjugates (`p₃ = σ₃(f)`) and the even ones are
> fold-shadows — a reading, not an ingredient: **link 3 never uses the Galois action** (§82(a)).

> **Link 3 — the mass bound `[P]`, at every rung, uniform in `h`.** Read the eigen-law at every embedding, sum with
> Hölder against link 1, divide by `Σ|f|^j ≥ h|T|^{j/2}`: every conductor cancels and every correction carries a negative
> power of `\sqrt{|T|}`. Hence `|T| ≤ C(j)`: `12` at rung 3 (§77), `57, 483, 5581` at rungs 4, 5, 6 (§81(d), not sharp).
> An exact zero is a **small** object at **every** conductor. **This holds at every `N`, not only smooth ones** (§82(b)):
> the Parseval sum is the Ramanujan identity `Σ_c|p_ℓ|² = nφ(N) + Σ_{s≠t}c_N(ℓ(s−t))`, so the bound needs only that the
> dilates of `T` be flat. Smoothness makes flatness checkable — at `N = p^a` it is **fold-injectivity** (one point per
> coset of `(N/p)ℤ`; pair-freeness at `p = 2`), with `C_p(3) = 12` at every prime.

> **Link 4 — the finite step `[P]` at `j = 3`; partial above.** With the mass bounded, the 2-adic digits (Kummer:
> `j` is not a submask of `|T|`; the mass law `|T| ≡ 2 \pmod 4`; equal-parity halves) leave finitely many half-splits
> `T = 2A ⊔ (2B+1)`, and the endgame kills each uniformly in `h`: the pair equations plus the duality
> `e_k(X) = y^{ΣX}e_{|X|−k}(X)^*` force a symmetric function of a half to have all conjugates of modulus 1, Kronecker makes
> it a root of unity, and pair-freeness (coordinate count) or a Pell condition in `ℤ[\sqrt2]` (trace `2|A|`, norm 1)
> contradicts it (§§78–80). At rung 3 every split dies: **ℤ-safety(3) is a theorem** (§79). At rung `j ≥ 4` the endgame
> is proved for a half of size `≤ 3` (§80 A, B) and open beyond — the binomial wall of §80(e′).

> **Link 4 is now closed at every prime for rung 3 (§§84–86).** Split by residue mod `p` into `p` halves; the shadow law,
> descent and single-term groups kill everything at `p ≥ 7`; the patterns left at `p = 3, 5` die at the ramified prime within
> the first `p` digits, one of them after a second fold. **Theorem: for every prime `p` and every `a`, a fold-injective
> `T ⊆ ℤ/p^a` with `|T| ≥ 3` has `e₃(T) ≠ 0`.**

> **Link 4 at large primes is three lines (§82(c)).** Digit 0 at `p` is Lucas: `e_j(T) = 0 ⟹ p \mid C(|T|, j)`. With
> `|T| ≤ C(j)` this is impossible for `p > C(j)`: **safety(`j`) holds for fold-injective sets in `ℤ/p^a`, every `a`, every
> prime `p > C(j)`** — at rung 3, every `p ≥ 13`. The hard primes are the small ones, `p = 2` hardest, because Lucas at `p`
> says least there; `p = 2` is §§78–79, `p ∈ \{3,5,7,11\}` is open at rung 3 (exhaustive at `N = 9, 25, 27`).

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
| **the modular-only residue**: records silent mod `p` but not over `ℤ` | TIV, **quantitative**: the count of `p`-silent configurations against the budget `ε^*|𝔽|` (exact avoidance is impossible once `3^h > p`, by counting) — main term `3^L/p` | main term `[P as marked]`; error term `[C]` = §6 |
| **the unconditional TIV bound** (O026 §100): by the transfer identity and the product formula, ℤ-safety(3) gives that at most `\frac52\log_p n ≤ 5/64` of the pair-free configurations are silent at the deployed prime | `[P]` — a constant, not the budget |
| the free-strata count's error term (exponential sums over `μ_N`, `N = p^{1/32}`) | why TIV has no general theorem yet | `[C]` (R537–R538) |
| **the error term supplied** (O026 §101): the count of `p`-silent pair-free subsets of `μ_{2h}` is `(3^h/p)(1 + O(p²e^{−h/36}))` for `h > p^ε`, by the class-product formula and the subgroup exponential-sum estimates of Bourgain–Glibichuk–Konyagin and Bourgain (Mordell); fixed size likewise | `[P as marked]` — ineffective constants; the prize's budget accounting (§§8–9) to be re-read against it |
| **the audit (O026 §103)**: R537's residue is the rung-1 class product; §§101–102 hold in the dense regime `L > 4\ln p`, while the prize's arena `3^L ≤ ε^*p` is sparse, where no sup-norm bound certifies TIV-freeness (Parseval); **the residue stays open** | `[P]` — scope of §§101–102 fixed |
| **explicit constants for `h > \sqrt p`** (O026 §102): Gauss and Weil replace Bourgain, relative error `≤ p²e^{−(h−\sqrt p−1)/18}`; the error is governed by the subset sums of the fold subgroup `μ_h` (convexity); every rung covered | `[P]` for `h > \sqrt p + 1` (BabyBear-type fields); Goldilocks-type (`h < \sqrt p`) stays `[P as marked]` |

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
| `k = 2\log_2 h − 2` digits (§83(c); §81 had `3\log_2 h`) | ℤ-safety(3), because a mod-`2^k` zero of coefficients bounded by `n(n−1)/6` is an exact zero | **`[P]`** (§81(c), §83(c); the compiler at depth `k` is the same unit-division argument, assert owed) |
| the deployed prime `𝔭 \| p` | ℤ-safety(3) **and** TIV: the count of `p`-silent records within the budget (quantitative — exact avoidance is impossible once `3^h > p`); this is the probabilistic budget of `CRYSTALLINE.md` §2(1) | `[P]` + `[C]` (§6) |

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
| **non-lacunarity of `F_T`** (all rungs at once, O026 §99) | `[T-enum]` at `N = 16, 32, 25, 27` (every set), `49` (`n ≤ 7`); `[C]` |
| the unit criterion `σ₃(e₁) = e₁(p₂ − e₂)`; Kummer + mass law as one parity (§98) | `[P]` |
| the transfer bound: `p`-silent fraction `≤ \frac12\log_p C(n,3)` (§100) | `[P]` |
| the alignment conjecture (one-dilation energy kills `n ≥ 6`) (§97) | `[M]` |
| **safety(3) for fold-injective sets in `ℤ/p^a`, every prime `p`, every `a`** | **`[P]`** (§79 `p = 2`; §82 `p ≥ 13`; §84 `p = 7, 11`; §§85–86 `p = 3, 5`) |
| safety(`j`) for fold-injective sets in `ℤ/p^a`, every prime `p > C(j)` | `[P]` (§82(c)) |
| fold-injective safety(3) at `p = 3, 5, 7, 11` | `[C]`; exhaustive at `N = 9, 27, 25`, sampled at `81, 125, 49` |
| the mass bound for `j`-flat sets at arbitrary conductor `N` | `[P]` (§82(b)) |
| the jet principle: an exact zero at `p^a` makes the shadow `T \bmod p^{a−1}` (a set) silent in `F_p[ℤ/p^{a−1}]` | `[P]` (§87(a)) |
| the odd-phase conjecture: no set of size `≥ 3` is silent in `F_p[ℤ/p^m]`, `p` odd — the no-counting termination | `[C]`, exhaustive evidence (§87(d)); false at `p = 2` |
| the `p`-group statement (fold-injective `T` in a finite abelian `p`-group, no periodic triple count) | `[P]` cyclic 2-groups, cyclic `p ≥ 13`, `ℤ/2^k × (ℤ/2)^r`; mass `≤ 12` in every abelian 2-group; `[C]` elsewhere (§83) |
| **failure outside `p`-groups** | `[finite]`: `\{2,5,7,8,9,16\} ⊆ ℤ/20`, the `(3,3)` split with `aa^* = φ^{±4}` (§83(b)) |
| coefficient bound of `e₃`: `M_u ≤ n(n−1)/6`, interval attains `n(n−2)/8` | `[P]` (§83(c)); Crystalline binds at `2\log_2 h − 2` digits |
| mod-4 safety(3) (elementary form; two-digit Crystalline) | `[T-enum]` `h ≤ 16`, `[M]` `h = 32`, `[C]` above |
| Crystalline binding at `3\log_2 h` digits | `[P]` modulo the depth-`k` compiler assert (§81(c)) |
| TIV: the count of `p`-silent records against the budget | main term `3^L/p` `[P as marked]`; **error term now `[P as marked]` for `h > p^ε` (O026 §101, BGK + Bourgain–Mordell) and `[P]` explicit for `h > \sqrt p + 1` (§102)**; the prize's budget accounting not re-audited |
| the prize's attack half, `δ^* = 1 − ρ − a^*/n` | `[P as marked]` (`THE_PROOF.md` §11) |
| **the safety half one bracket up** (O026 §106): correlated agreement up to `δ' = 1 − ρ − a'/n`, `a' = 2a^* − 1` at 256-bit fields (`32769`, `65537` for Goldilocks, BabyBear), with the residue empty by Minkowski's bound | `[P as marked]` — inherits every mark of `THE_PROOF.md` §11 and B150(iv)'s identification |
| **the exact-rung residue per prime** (O026 §107): empty for BabyBear, KoalaBear (rank 16, exhaustive) and Goldilocks (rank 32, meet-in-the-middle); open for the 256-bit fields (rank 128) | `[T]` / `[C]` |
| **Theorem B of `CHAIN_PAPER.md` at an admissible prime** (O026 §108): with ℤ-safety(3) in place of the collision law, the only hypothesis is cleanness — no ternary vector of weight `≤ 64` in `𝔭 = (p, ζ_{256} − g)` — implied by `λ_1(𝔭)² > 64`; the exact enumeration at BLS12-381 `r` costs `≈ 2^{84}` nodes and is out of reach | `[P as marked]` modulo item 62 `[C]` |
| **the answer point, corrected** (O026 §115): the two-term line `x^{k+M} − x^{n−M}`, `x^k` is pierced by every coset union of `μ_M` with one sign condition (census `3^{n/2M}/(n/M)`, the coordinate staircase one bracket up); at the menu it attacks rung `8192`, so `a^* = 2^{s^*}+1 = 8193`, `δ^* = 0.49219`, not `THE_PROOF.md` §9's `2^{s^*−1}+1`; the corrected rung is §106's Minkowski-certified rung | `[P]` row algebra + `[T]` at `n = 32, 64`; O2 open at the corrected rung |
| **O2 on periodic sets** (O026 §116): the lines pierced by every `μ_M`-periodic set are `span\{X^{t+i} − (−1)^tωX^i : a−M ≤ i ≤ M\}`, none beyond rung `2M`; Galois shells make the two-term and coordinate censuses exact over `ℤ[ζ]`; ground truth at `(16,8,4)/𝔽_{17}`: periodic family extremal | `[P]` + `[T]`; O2 off periodic sets (the gap principle, the residue) open |
| **O2ℤ as a gap theorem** (O026 §117): an `(a−1)`-gap in `E_T E_D` forces `T ⊎ D` periodic of order `≥ 2^{⌈\log_2 a⌉−1}` up to a census-free defect; reciprocal lines impose `⌈(a−1)/2⌉` conditions; the silent-middle-record family is one bracket below the two-term line (13 → 2797 vs 113 → 277,537) | `[C]`; `[P]` on periodic sets and for `D = ∅`, cosets, `\{n/2\}` |
| **the descent** (O026 §119): windows halve on periodic sets down to one silent record; the terminal family at `N = 16` is 4 cosets + 48 pair-and-mirror sets, at `N = 32` it has 11,188 members (`1.7·3^{N/4}`); O2ℤ for coordinate lines = (L1) classification + (L2) the count `≤ N^{O(1)}3^{N/4}` | `[T]`; (L2) open |
| **lattice cost / terminal family / decimation** (O026 §120): search at `β ≈ 100` vs certificate at `2^{68}`–`2^{84}` nodes; terminal family `≥ 2^{27.6}` at `N = 64` (binomial `0.52N`), mirror theorem `[P]`; census = product of the prices of `M` decimated terminal conditions | `[T]`/`[P]`/`[D]` |
| **the annihilator module** (O026 §121): piercing = the locator's recurrence on the line's sequence; `\mathrm{Ann}(s)` two-generated (Hankel kernel); O2 = (SPLIT), the completely split members of `\{Au_1 + Bu_2\}` with `\gcd = 1`; decimation of the recurrence = the descent on lines | `[P]` identities, `[D]` target |
| **(SPLIT) targeted** (O026 §122): apolar pair with degrees summing to `t+a`; distance `⟹` bracket; energy-defect theorem (`e_2 = 0 ⟹ D ≤ \sqrt{2t}`, `e_3 = 0 ⟹ D ≤ 3\sqrt{2t}+2`); the unit rows as the blind spot; (S1) = abundance carries a unit relation | `[P]` for the three theorems; `[D]` target |
| **the pencils** (O026 §123): free-row pencils (`a ≤ 2M−1`, words on one residue class mod `M` after the defect factor) are pierced by every periodic-plus-defect set of every class with `γ` a ratio of linear forms in the base records — census `= C(N, r)`, fibre one; rungs `4097…8191` attacked by `≈ 2^{254}`, rung 8193 census `≈ 2^{124.2}`: answer point `8193`, margin `3.8` bits; safety half = pierced sets of a pencil `≤` largest class, exactly | `[P]` construction; `[D]` landscape; scope correction of §§109–122 |
| **pencils on a class** (O026 §124): rank-one lemma; outer-product coefficient array with coincidences; (ND₂) by pair variation for `r ≤ (N−3)/2`; census `C(N,r)` / ternary / 1 by bracket position; ★ unavoidable at `8192`; safety at `8193` = (S1) with `≤ 14` classes | `[P]`; (S1) open |
| **TIV in hand** (O026 §125): exact even/odd descent (pair-free defect's odd power sums vanish/prescribed, pair-base prescribed by `A_U^{−1}`, free base); shell theorem without Galois; the prime enters as (TIV`^{(k)}`) at every level, density `0.79`, floor `16`, expected violations `2^{−52·2^{s−1−k}}`; corpus's `K3` = last level; ★ closes the attack at 8192 | `[P]` descent; `[D]` reading; higher levels unlisted, uncertified |
| **the pencil descent** (O026 §126): rows = coefficients of `C(X)Ẽ_T(1/X)`; even/odd rows on `T` = rows of the twisted words `G_e, G_o` on the pair-base; a rung-`a` pencil = two twisted rung-`a/2` pencils with a shared certificate; `2^s` base pencils after `s` levels; (S1) = (S1-rec) | `[P]` descent; `[D]` recursion, open |
| **the four tools on (S1-rec)** (O026 §127): Kummer law of a line; records = Fourier coefficients of the chord product; energy gives `u^{2−j/2} ≤ j·j!` (records `j ≤ 3`) and stops at `j = 4` where additive energy enters; the twist's price is the additive energy of the pair-free part | `[P]` for the three identities; `[D]` obligation |
| **the overlap** (O026 §128): augmentation principle for every line (`T ⊎ R̂`); set and line one configuration in `\bar F^×`; pairs = symmetry, unpaired = twist, origin = free row; aligned defects `≤ 2^{\#\text{partial orbits}}`; keystone = symmetry from lacunarity with a fixed part | `[P]` augmentation and alignment bound; `[D]` reformulation |
| **the places of the descent** (O026 §129): `\mathrm{Res}_Y(A_U,B_U) = ε·Π_{i<j}(u_i+u_j)`, a 2-unit when the twist is pair-free; the odd spectrum is the twist alone, the even spectrum the fold; the twist's odd frequencies are nonzero over `ℤ[ζ]`; the norm transfer cleans a level iff `|U_k|^{φ(n_k)} < p`, no level of the prize's tower | `[P]` determinant, split, reach of the transfer; `[D]` readings |
| **the twist condition, directly** (O026 §130): TIV`^{(k)}` = negacyclic RS code over `𝔽_p` with no ternary codeword, BCH floor `⌊h_k/2⌋+1`; Wronskian theorem `\mathrm{Wr}(V_U(X),V_U(−X)) = −2V_UV_U(−X)Σ_{m\ \mathrm{odd}}p_mX^{−m−1}`, odd shell ⟺ degree drop; shadow form `D_S \mid F^2 − YD_S'^2`; `[X]` §129(c) → floor 16 | `[P]` code, floors, Wronskian; `[D]` light/uncertainty reading |
| **the fibre theorem** (O026 §131): line through `x^k` ⟺ Padé condition `Ẽ_T ≡ L/F^{rev} \pmod{Z^d}`; same low records ⟹ differ by cosets of order `M_d`; certificate class-constant unless `d = 2^j`; words of degree `≤ a` have census `≤ 1` or `≤ 2^{n/d}`; (O2ℤ-star) as an incidence count of classes in Padé subspaces | `[P]` (a)–(c); `[D]` (d)–(e) |
| **alternatives to counting** (O026 §132): distance dichotomy `|T∖T'| ≥ a` or `≤ d−a`; cores pierced at rung `a+s`, fibres = stars through cores, certificates `a`-separated; pierced sets = torsion points on `X_{F,a}`, Laurent = periodic cosets + bounded exceptions | `[P]` dichotomy and cores; `[D]` torus framing, ranking |
| **the free points** (O026 §133): pierced at degree `d = a+r` ⟺ `p_m(T) = p_m(G) + p_m(Y)`, `m ≤ d−1`, `Y` an `r'`-point configuration; middle gap = bottom gap of `T ⊎ R̂ ⊖ Y`; certificate = first discrepancy at `m = d`; fold hyperbola `2y_ey_o = −p_2(G)_o` | `[P]` (a), (b), (d); `[D]` (c) |
| **the free points are Galois-equivariant** (O026 §134): `p_m(σ̃_cY) = p_m(Y^c)` for `cm ≤ d−1`; cyclotomic words with `r(r+1) ≤ d−1` have polygon free points, periodic pierced sets up to the parts, census `≤ Σ_{j≤r}C(n+1,j)`; general `r` = PTE rigidity; odd-rung certificate of `X^a` is `∓e_a(U)` | `[P]` (a)–(c), (e); `[D]` (d), (f) |
| **Galois–norm compatibility** (O026 §135): (GN) subgroup; power sums of `Y` Galois-generated; odd part of `Y` = class multiset of `p_1` when `d ≥ 2r+2w`; top-supported cyclotomic words closed (`3^{n/2^{⌈\log_2 a⌉}}`); long words are the regime, statement = (BAL`_j`) | `[P]` (a)–(d); `[D]` (e) |
| **the block theorem** (O026 §136): decimated word at rung `M+1`: pierced ⟺ `𝐔𝐠' = 0`, certificate `g(0) + (\text{shifted row})·𝐠'`; small and block-independent twists invisible; residue only from self-pierced twists; census `≤ 2^{n/M} + R_{sp}` over every field | `[P]` (a)–(c); `[D]` (d) |
| **self-pierced sets** (O026 §137): self-pierced ⟺ `g̃ + X^{|S|−1}Γ(X^M)` vanishes on the missing set `S`; closed for `|S| ≤ M` and `q = 1` over every field; Claim A = the general case, codimension `M−q−1` | `[P]` (a), (b), (d); `[D]` (c) |
| **the self-pierced twists are the finer layer** (O026 §138): `[X]` Claim A; `𝐔 = XΛ`, two-MDS criterion; half-coset unions self-pierced; residue = finer layers under `2^r` conditions = (S1-rec) at the base conductor with the labels as twist; (A1′) stated | `[P]` (a)–(e); `[D]` (f) |
| **the finer layer closes over the ring** (O026 §139): lift-minus-a-point sets of the class-`0` two-term line descend to `T'' ⊆ μ_{2N}` with (A′),(B); Lam–Leung ⟹ pair-free part `≤ 2` points, certificates functions of the pair part; census `≤ 2^{125}` over `ℤ[ζ]`; free-row pencils ⟹ `a_1b_2 = a_2b_1` (open) | `[P]` (a)–(c); `[P]`+`[D]` (d) |
| **the census-bearing pencil, reduced** (O026 §140): free-row pencils — small twists invisible (top coefficients must vanish), half-coset twists ⟺ Plücker incidence `⟨Ω(W',c), Φ⟩ = 0`, certificate a ratio; remaining: incidence bound at conductor 256, `T ⊉ D`, deeper levels, (A1′), ★ | `[P]` (a)–(c); `[D]` (d) |
| **the Plücker coordinates of the descended set** (O026 §141): monomial pencil `(j_1,j_2)` ⟺ minor `ω_{j_1j_2}(T'') = 0`, certificate `−\bar e_{2j_1}/\bar e_{2j_2}`; `ω_{0j'} = e_{2j'+1}(T''⊎\{−e_1\})`; `ω_{01} = 0 ⟹ σ_3(e_1) = e_1^3 ⟹` impossible for even pair-free part | `[P]` (a)–(c); `[D]` (d) |
| **one free point, two silent records** (O026 §142): `ω_{jj'}(S) = 0` ⟺ two silent odd records of `S ⊎ \{y\}` (or two silent even records of `S`); any pencil: pierced ⟺ `E − yO = O_{T''⊎\{y\}} ∈ K_φ`, some `y ∈ ℙ^1`; minor identities = relations among `x_a = p_{2^a}(T'')` and dilation conjugates, single-generator only for `(0,1)`; structured attacks = bigger defects or correlated lines; (IB) at conductor 256 is the field-side residue, self-similar under descent | proved (a),(b),(d), parts of (c),(e); (IB) open |
| **the unaligned sets** (O026 §143): `T ⊉ D` ⟹ `T ∪ D_0` pierced at rung `M+1−m` by the same `γ` + `m` evaluation rows (Vandermonde in `Θ_γ(x)`, `x` missing); small non-gapped and restricted-block-independent twists carry an aligned certificate; residue: gapped small twists and restricted self-pierced twists, coincidence-only | proved; residue mapped |
| **the deeper levels, polyphase self-piercing** (O026 §144): level-`k` twist pierces ⟺ `2^k`-plane of residue parts `⊆ \ker φ^γ` (codim `2^k−1`); `(0,1)` at level `k` = `2^k−1` free points + `μ_{2^k}`-symmetric part; self-pierced ⟺ polyphase rank `≤ q` ⟺ full-block record gap of `V_U\tilde G(X^M)`; level-`k` unions self-pierced iff `q ≥ 2^k` (generic); (A1′) = rank statement | proved (a),(b); (A1′) open |
| **the field statement, isolated** (O026 §145): (IB) = fewer than `2^{128} − C(128,62)` members of the pencil of hyperplanes through `K_φ` contain a twisted plane `Π_{T''}` = rung-2 piercing of the decimated word at conductor 256 = subspace-design bound; `2^{251.5}` twisted sets, `≈ 122` designable, `2^{−3.5}` expected accidents; no symbolic tool reaches it; obligations listed | map; (IB) open, TIV-shaped |
| **the quadratic pencils force twists** (O026 §146): `[X]` §142(d); `|c| = 2` ⟹ `≤ C(128,61)` certificates unconditionally; `K_φ = q𝔽[Y]` ⟹ `B_φ(W̃A_c,W̃B_c) = N_q(W̃)B_φ(A_c,B_c)`, twist forced iff `q ∣ A_c − yB_c`; two (four at `β=0`) twist-classes designable; extremal census `≥ 1.25·C(128,62) ≈ 2^{124.4}` given distinctness; (IB′) | proved; distinctness and (IB′) open |
| **the locator-spanning theorem** (O026 §147): `\{V_S^{⊗D}\}` over `m`-subsets of an `(m+D)`-set is a basis of `\mathrm{Sym}^D`; no degree-`D` form vanishes on all `m`-subset locators of `≥ m+D` points; forcing on an `(m+2)`-label sub-polygon ⟹ forcing everywhere (quadratic pencil); §146(d) unconditional | proved |
| **the link dichotomy** (O026 §148): incident one-label extensions of a core = polygon points of `ℙ(K ∩ U_g) ∩ 𝒬` (Segre): `≤ 2`, or ruling (locally forced / correlated), or full star; full stars on an `(m+2)`-sub-polygon ⟹ global forcing; link degree `≤ 2` ⟹ `|ℱ_c| ≤ 2C(124,m−1)/m`, sharp for designs; (IB′) = no design-like incidence | proved; (IB′) open |
| **the valuation method** (O026 §149): `ω_{02} = 0 ⟺ 6p_5(c^+) = 5p_3(c^+)(p_2(c^+)+2P)`; valuations `128+v` vs `≥ 129+v` at `(1−ζ)` ⟹ impossible; `(e_0,e_2)` pencil twist-free in char 0; general `(0,j')` a digit-law comparison | proved |
| **block theorem for every census-bearing word** (O026 §150): direction `Δ`, `\mathrm{row}_i = Σ_λ g(λ)(V_UΔ)_{i+λM}`; `Δ`-block-independent twists invisible; `Δ`-rank `≤ 2·`rank; §§136–149 extend with `V_U ↦ V_UΔ`; all rank-one words at 8193 covered | proved |
| **the two counts as problems** (O026 §151): attack ⟸ `N_p = \#(𝔭 ∩ \{−2..2\}^{128}) < 2^{74.9}` (knapsack/SIS enumeration, expected `2^{42}`); safety ⟺ `d_2(C_𝒱) > |𝒱| − 2^{127.88}` (generalized Hamming weight, Max-2-Lin); distinctness ★ not needed; both properties of `𝔭` | reformulated; open |
| **the ring side is a count too** (O026 §152): `(e_0,e_3)` has `≥ 2^{35}` twisted certificates over `ℤ[ζ]`; pair split `e_k(S) = Σ(−1)^ie_i(L)e_{k−2i}(R)`; (L1) for `k=2` closed; monomial incidences = towers of weighted silent records; char-0 safety = (L2) over twists (monomial) / O2ℤ (general) | proved (a)–(c); count open |
| **(L2) for the second record** (O026 §153): first record exact (Lam–Leung); `e_2(L) = σ ⟺ e_1(L_1) = Q_Λ(ε) − σ`; count dominated by near-silent sign forms; needs exponential quadratic Littlewood–Offord over `ℤ[ζ]`; local bound saves `N'−m+1` only | proved (a),(b),(d); anticoncentration open |
| **the energy bound** (O026 §154): `‖x^2‖^2 = \tfrac1{64}Σ|ψ(x)|^4 ≥ ‖x‖^4` ⟹ ternary weight `ρ ≤ 8B`; `e_2`-silent sets have pair-free part `≤ 18`; `e_2`-silent 61-sets `≤ 2^{99.3}`; `(e_0,e_3)` twisted census over `ℤ[ζ]` `< 2^{100}`; tower levels controlled | proved; bookkeeping for all minors open |
| **the chain in final form** (O026 §155): budget `ε*|𝔽| = 2^{126.86}` at BLS12-381; extremal known census `2^{124.41}`, room `2.45` bits; steps 1–8 theorems; 9 = (★_{8192}) `N_p < 2^{76.0}`; 10 = (IB′) `d_2(C_𝒱) > |𝒱| − 2^{126.57}`; no field-free chain; corpus reconciled | map; two conditions on `𝔭` open |
| **monomial pencils, `|c| = 4` identity, attack certificate price** (O026 §156): `(e_0,e_{j'})` fibres by coset swaps; `|c|=4`: `e_{j'−1}(L)/e_{j'−2}(L) = ρ(c)`; `ℓ^1` fibre bound `2^{66.8}` heuristic, `π^2/9` = variance of `\log|D_1|`; moments fail; enumeration only | proved (a),(b); (c) heuristic where labelled |
| **attack at 8192 on a generic-absence lattice** (O026 §157): witnesses on 82 pairs, gadgets realize every ternary vector, census `≥ 3^{82} = 2^{129.96}` vs `2^{126.86}`; (★′) = rank-84 lattice has no vector in `\{−2..2\}^{82}×\{−1,0,1\}^2` (box `2^{193.6}` vs `r`; 61-bit margin; one SVP in dim 84) | proved modulo (★′); (★′) decidable, feasible |
| **(IB′) at `|c|=4` as point–line incidence in `ℙ^2(𝔽_r)`** (O026 §158): `⟨β_S, I(c)⟩ = 0`, net of quadrics | reformulation |
| **the problem from all its faces** (O026 §159): four places, three domain structures, the prime's factorization, the rank face, all margins, what a safety proof must be; coset invariance and the height lemma | map; two lemmas |
| **the transfers** (O026 §160): every transfer keeps the prime (accident) or forgets it (density); bounded-height lifting lemma; smoothness `n ∣ r−1` ⟺ Frobenius trivial on the polygon | map; two lemmas |
| **the layer theorem; effectivity form** (O026 §161): census `≤ Σ_j C(128−2j,62−j)·N^{(j)}_{max}`, attacker-free layer maxima; allowance `Σ w_j N_j ≤ 4.92`; ineffective universality for large smooth primes; `(★′)` certificate `2^{55}` nodes | proved as stated; effective threshold open |
| **the structural lines at layer 2** (O026 §162): five-set identity (five forced classes), reflection families (8064 on a line via layer-1 piercing), extremal census `≥ 1.35·C(128,62)`; residue = quadratic accidents + linear-capture concentration at `2^{−12}` (Halász regime) | identities proved; residue open |
| **layer-1 census is the crux; Littlewood–Offord** (O026 §163): (β′) rank-2 layer-1 census `≤ 2^{114}`; two-point pencils → 1-dim subset-product concentration `2^{−20}` via Cauchy–Schwarz on collision energies; Halász `k=4`; relation counts ≤ 3× trivial | reductions proved; Halász in `ℤ/(r−1)` unwritten |
| **the `π`-pencil; (β″); explicit moment inequality** (O026 §164): `[X]` §163(b),(β′); `π`-pencil census `0.94·C(128,62)` (verified at conductor 32); (β″) with multiplier `m_S(m_S−1)`; `ρ ≤ 2^{−24.85}·R_4^±/R_4^{triv}` proved; coefficient-type pencils conditional on relation counts | proved / conditional |
| **twist invariants at 256; (β″) as aligned capture** (O026 §165): exact fibres (8064 polygon, ≤ 40 else; `I` all 4); polygon-ratio (β″) = locators of 61-sets with ≤ 1 odd point in `K_P`; constant term the only non-collapsing polynomial capture; conjecture (β″ sharp) | computed / conjecture |
| **the geometric form** (O026 §166): even/odd lines vs a codim-2 flat; `(τ,I)`-arrangement (slopes, intercepts, infinity); Cauchy–Schwarz: excess = collisions of the annihilator map = aligned captures `N_60(K/q)`; fixed-point principle | proved / map |
| **ideal pencils in closed form** (O026 §167): forced ⟺ `μ`-product on the `μ`-curve; hubs; five-set census `1.35·C(128,62)` exact up to (α); certificate `= [O_T mod K]`; census = product-set size | proved |
| **non-ideal pencils: induced small pencil, self-similar census** (O026 §168): `census = Σ_j Σ_S N_j(P∘W̃_S)`; degenerate loci and their cost; final form of the safety half | proved / statement |
| **the shift recursion** (O026 §169): `P_n(φ) ≤ 1/(N+1−n) + joint`; two-point non-polygon zero-fibre `≤ 1/(N+1−n)` (theorem); layer-1 census = polygon roots of `Q_{S''}`; `2/69` bound, 0.6–2.5 bits short | proved; gap stated |
| **Möbius rigidity; constant-term characterization; handoff** (O026 §170): record ratio = Möbius map of the last point; dihedral ⟺ shift-vanishing; residue = three-incidence loci | proved / residue |
| **the master congruence of a tiling pencil** (NS1002 §21): `X^n − 1 ≡ −(G^*)^N (mod X^sG)`; `p_k(G) = 0` for `k < s` hence `s ≥ (M+1)/2 ⟹` cosets; star identity `r^n − 1 = −G^*(r)^N`; Szegő `Res(G,G^*) = exp(−Σ|p_k|²/k)`; `d = 1` impossible (so `M = 2, s = 1` needs no Poonen–Rubinstein) | proved |
| **the first branch is the self-inversive pencil** (NS1002 §22): equal products ⟹ `E(0) = 0`, real collinear parameters, `F` and `E` both `α`-self-inversive, `σ = −F/E : T → ℝ`; `E = X^{s'}Ẽ`, `deg Ẽ = M−2s'` even, `p_k(F) = 0` for `k < s'`, `F` lacunary; `deg Ẽ = 0 ⟺` dihedral; Cayley unifies both branches into one unimodular degree-`M` map | proved |
| **the Blaschke radius is pinned from both sides** (NS1002 §23): energy identity `NΣ|p_k|²/k = ReΣp_{nj}/j`, harmonic identity from Löwner; roots forced away from `0` (`m^{n−2d} ≥ N/2d⁴`) and away from `T` (`Σlog\frac1{1−m_i^2} ≤ \frac{N}{N−1}d(d−1)log2`); closes `d = O(√log n)` | proved |
| **BLOCK RIGIDITY IN THE AFFINE BRANCH** (NS1002 §24): the Galois dilation intertwines with the `a`-th power map (`ρ_a(x^a) = ρ(x)^a`), giving `G(X)^a = σ_a(G)(X^a)` for every odd `a ≤ r/2`, hence `a \mid deg G` and `G ∈ ℂ[X^a]`; `lcm{odd a ≤ r/2} > M−1 ⟹ deg G = 0`. `r ≥ 26`, `M ≤ 15015` suffice — **at the prize (`n = 2^{20}`, `M = 2^{13}`, `r = 63` of `N = 128` fibres; `r ≥ 26` suffices) the blocks are the cosets of `μ_M`**; no fold tower, no 2-adic input, no Poonen–Rubinstein | **proved** |
| **the first branch, measured** (NS1002 §25): exhaustively, `deg Ẽ ≥ 1 ⟹ r ≤ 2`; conjecture (FB3) `r ≥ 3 ⟹` dihedral; §24's argument degenerates (values not roots of unity), replacement = vanishing `3×3` minors over `ℚ(ζ_n)^+` | measured / conjecture |
| **the gap theorem (O2ℤ) in exact form; the fold descent for gaps** (NS1002 §27): `[X^{2j}]F = [X^j](GH_e)`, `[X^{2j+1}]F = [X^j](GH_o)` turns one gap at conductor `n` into **two** at `n/2` with `L ↦ ⌊L/2⌋`, `q ↦ ⌊(q+|Q|)/2⌋`; telescoping `2^jq_j ≤ q + (|S|−2^j|S_j|)` **is** the periodic-plus-defect bookkeeping, the depth is `⌈log₂a⌉` (the staircase as a corollary of the product structure), and conditions are conserved (`2^jL_j = L`); exact conjecture `|D|+q = M−1−L` exhaustive at `n = 8, 16`; base = §99, quantitative base = (TOE) (verified, and its unrestricted form refuted) | proved / measured |
| **the parity criterion for non-lacunarity** (NS1002 §28): `e_j(T) = 0 ⟺ N_j(v) = N_j(v+n/2)`, so for every `d \mid n/2` each residue class of `j`-subset sums mod `d` is hit an even number of times; `d = 1` gives `\binom{|T|}{j}` even. Hence **`e_j(T) ≠ 0` whenever `\binom{k}{j}` is odd** — every multiset, no fold-injectivity, uniform in the conductor, sharp at `T = μ_n`; first infinite family (`k = 2^a−1`) for which O026 §99 is a theorem; `d = 2` is a mod-`4` condition | **proved** |
| **the record calculus at the ramified prime** (NS1003 §29): the displacement identity `e_j(T) = Σ_i\binom{k−i}{j−i}ζ^{t(j−i)}\tilde e_i` at any base point `t`, exact over `ℤ[ζ_n]`; `v(ζ^s−ζ^t) = 2^{v_2(s−t)}`, so the `𝔭`-adic **Newton polygon of a record is the `2`-adic distance profile of `T`**, and since the residue field is `𝔽_2` every leading coefficient is a parity count: `v(\tilde e_i) ≥ W_i` with equality iff the minimal-weight `i`-subsets are odd in number, and `v(e_j) = \min_i(\tfrac n2v_2\binom{k−i}{j−i} + v(\tilde e_i))` when that minimum is attained oddly. NS1002 §28(b) is the `i = 0` rung. Decides `41 296/41 552` pair-free records at `n = 16`; the mod-`2` shadow `𝔽_2[ℤ/(n/2)]` is **strictly weaker** (4 fold-injective counterexamples at `n = 16`, 564 at `n = 32`) | proved |
| **THE DEFECT COUNT** (NS1003 §30): a gap of length `L` forces `L` consecutive non-submasks of `|T|`, so `L ≤ maxrun(|T|)`; with `|T| = Mc+q`, `maxrun` recurses as `\max(maxrun(q), M(maxrun(c)+1)−q−1)`, giving **`q + L ≤ M − 1` — defect + gap ≤ period − 1 — whenever `c = 2^t−1`**, sharp with exactly NS1002 §27(c)'s extremal families (`140, 112, 56, 16` at `n = 16`). At the prize (`a = 8193`, `L = 8192`) the period is forced up to `2^{14}` and the defect to `≤ 8191`. This is the upper bound O026 §126(d)'s `(S1-rec)` was missing — the third of the three pieces of `(O2ℤ)` | **proved** |
| **BOTH HALVES ARE ONE COUNT** (NS1003 §31): the two-term line's certificate is `∓e_1(\widehat Y)`, a **subset sum of roots of unity**, because `E_T = ∏_{y∈Y}(1−(−1)^My^MX^M)` for a coset union; so every census is a distinct-subset-sums count, evaluated by Lam–Leung as `3^{N/2}` (size-restricted: `Σ_uC(h,u)2^{h−u}`) — **the `3` in every census of the campaign is the ternary redundancy of subset sums on a `2`-power polygon**. Hence the attack at rung `8192` is closed-form algebra, not `(E1)`'s `2^{55}`-node enumeration, and the answer point is closed-form for all four prize rates: `δ^* = 0.4921865` (`ρ=1/2`), `0.7421865` (`1/4`), `0.8671865` (`1/8`), `0.9335928` (`1/16`), all far above Johnson. The chain reduces to `(S)` structure `+` `(C)` count, over `ℚ̄` and over `𝔽_p`; `(E1)`/`(E3)` are the same theorem at different quantifiers and the **named prime enters only through `(C𝔭)`**, a `128`-dimensional lattice count `#(L ∩ [−2,2]^{128}) ≤ 2^{67}` | **proved over `ℚ̄`** / `(C𝔭)` open |
| **the archimedean face of a record** (NS1003 §32): `Σ_{u∈(ℤ/n)^×}|σ_u(e_j(T))|^2 = \tfrac n2(R_j−R'_j)` by Ramanujan sums, so the Galois mean of `|e_j|^2` is the integer `R_j−R'_j` and **O026 §99 is exactly `R_j > R'_j`** (equal-sum pairs of `j`-subsets outnumber antipodal-sum pairs); vanishing is stable under every dilation; **safety(2) in five lines at every conductor** — `e_2 = 0 ⟺ e_1(T)^2 = e_1(2T)`, whose right side has modulus `< k` at every place while the left has Galois mean exactly `k` — which settles precisely the `(k,j) = (4,2)` ties §29's ramified ladder leaves; and the quadratic fold identity `Σ_i(−1)^ie_ie_{2j−i} = (−1)^je_j(2T)`, giving a gap descent that halves the conductor at constant `|T|` | proved (§99 still open at the middle coefficients) |
| **the 2-adic potential, and the first branch reduced to `s' = 1`** (NS1003 §33): collinear locators evaluated at `ζ^t`, `t ∈ B_1`, give `P_3(ζ^t) = θP_2(ζ^t)`, so at the ramified prime the blocks are **equipotential sets** of `D(B,t) = Σ_{s∈B}2^{v_2(s−t)} = |B| + Σ_a2^{a−1}N_a(B,t)` (selective: `12 216` of `120 120` disjoint triples at `(16,2)`, keeping all `1 328` collinear ones). In the first branch under `(TIL)`, `s' ≥ 2` makes all block sums equal, hence `0`, hence (Lam–Leung) every block antipodally closed, hence `F`, `E` even and the family folds with `M`, `s'`, `\deg Ẽ` all halving: `s'` is a power of two, `\deg Ẽ = 2` forces `M = 4`, and **(FB3) under `(TIL)` is exactly `s' ≠ 1`** — the mirror of NS1001 §20(d)'s affine reduction | proved (reduction; `s' = 1` open) |
| **a gap puts the power sums on a rank-`g` recurrence** (NS1003 §34): if `e_{g+1} = ⋯ = e_{g+L} = 0` then Newton only looks back `g` steps, so `p_j(T) = Σ_{i≤g}α_i^j` for all `j ≤ L' = g+L`, the `α_i` being the roots of the truncation `Σ_{j≤g}e_jX^j = ∏(1+α_iX)`. Since `p_j = e_1(jT)` has `|p_j| ≤ k` at every place while §32(a) pins its Galois mean at exactly `k`, the two collide: **`g ≤ 1` is impossible for a pair-free set with `k ≥ 2`** (unconditional — it contains `e_2 ≠ 0` and extends it to runs), and by Turán's power-sum method `k^{1−2/L'} ≤ g^2(2eL'/g)^{2g/L'}`, so `k ≲ g^2`: a long gap can only sit at positions `≳ \sqrt k`. At the prize's rung a silent run cannot begin before index `544` nor end after `515 551`. In **multiset** form the same argument bounds the *antipodal imbalance* `\mathcal E(T) = \tfrac12Σ_v(m_v−m_{v+n/2})^2 ≲ g^2`: a long silent run makes all but `≈g^2` of `T` pair up antipodally — the first step of periodic-plus-defect, with the defect bounded by the gap's position | proved (`(d)` modulo Turán) |
| **a gap, count-free — and the safety keystone IS block rigidity** (NS1003 §35): the gap condition has four equivalent forms with no counting — Wronskian (`A'B−AB' = X^{g+L}[⋯]`, degree exactly `k+g−1`, Riemann–Hurwitz closing on the nose `(g+L)+(k−L−1)+(k−g−1) = 2k−2`), Prony (`p_r = Σ_{i≤g}α_i^r` on a window of length `g+L`: the Fourier data is `g`-sparse), Hankel (`rank(p_{a+b+1}) ≤ g`), and the **two-block squeeze**: `E_T` being self-inversive the gap drags its mirror, and once they meet (`2(g+L)+1 ≥ k`) `supp E_T ⊆ [0,g]∪[k−g,k]`, i.e. `E_T = G + ωX^{k−g}G^*`, so **`T` is a single full fibre of `ρ = X^{k−g}G^*/G`** — verbatim NS1002 §21's block-locator pencil. Extremal case `L = k−g−1`, `2g < k`: two lines give `e_j = 0` for all `0<j<k`, hence a full `μ_k`-coset. The elementary Prony rigidity would close everything at `L ≥ k−2g` and the mirror forces `L ≤ k−2g−1`: **the subgroups saturate it by exactly one** | proved |
| **the named prime is an ideal lattice** (NS1003 §59): `(C𝔭)`'s `L` **is** `𝔭 = (p,ζ−g) ⊂ ℤ[ζ_{2h}]` in the power basis (`\det L = p` forces a half-system), `p` splits completely, `\mathrm{Gal}` is simply transitive on the `h` primes and preserves the box, so all box-counts are equal; **energy floor `Σv_i^2 ≥ p^{2/h}` (`≥ 16` at the prize, attained at small parameters) — the first effective statement at the named prime**; `k = 3` primes impossible, so `T = hA − B`; packing fails by `2^{61.6}` (Minkowski caps `λ_1` at `44.98`, need `103.5`) and absolute values overshoot by `2^{24.6}` (`\mathbb{E}|D| = 1.6422`) | `[P]`+`[T]`+`[D]`; `(C𝔭)`, `(E2)`, `(E4)` open | `ns1003ab_ideal_lattice_descent.py` |
| **the exact growth law** (NS1003 §58): `M(h) = \min(h/2 + 2M(h/2), 5h/2 − 6)`, `M = 2, 8, 24, 64, 154, 314, 634, 1274` (`h = 4..512`), `M(h) = 5h/2 − 6` for `h ≥ 64` — depth saturates at `2`; component laws `v(ζQ_j) = h + 2^{v_2(j+1)+1} − 6 (+h/2 \text{ at the middle})`, `v(P_{\rm mid}) = h/2 + 2M(h/2)`; the `Q`-law's finite-difference cancellation is the remaining symbolic step | `[P]`+`[M]`+`[X]`; `(K1)` open beyond `n = 32` | `ns1003z_growth_law.py` |
| **the ground state and the refutation of `(K1^+)`** (NS1003 §57): `v(e_l([0,h))) = h − 2^{v_2 l}`; `E_T = E_H·E_s(−X)/(E_WE_s)` for every fold-injective `T`; **`[X]` `(K1^+)` false at `n = 64`** (`[0,32)∖\{0,16\}`, `j = 15`, `4 \mid e_{15} ≠ 0`); the family `[0,h)∖\{0,h/2\}` reaches depth `2` (`[X]` "unbounded" corrected in §58: `M(h) = 5h/2 − 6`, depth saturates at `2`) | `[P]`+`[T]`+`[X]`; `(K1)` open beyond `n = 32` | `ns1003y_ground_state.py` |
| **the integer form of `(K1^+)`** (NS1003 §56): `z^h ≡ 2(1+z^{h/2})` mod `4`; `4 \mid e_j(T)` iff the Hasse counts `D_m = Σ_{|S|=j}\binom{ΣS}{m}` are even below `h` and `D_m/2 + D_{m+h} + [m≥h/2]D_{m+h/2}` are even below `h` (never, in tests); the half-arc identity needs full resolution for some pairs at `n = 32`; `v(e_1(T))` explicit | `[P]`+`[T]`+`[D]`; `(K1)` open | `ns1003x_hasse_form.py` |
| **the carry law, decomposed** (NS1003 §55): `R = Σ_{2^a≤j}Σ_{|I|=j−2^a}u^{2ΣI}ē_{2^{a+1}}(T̃∖I)` (Lucas on block sizes); half-arc form in `𝔽_2[ℤ/h]`: `4 \mid e_j(T) ⟺` deep and lower-half-arc shadow `≡ u^{h/2}·`halved split-pair shadow; antipodally closed sets satisfy it, fold-injective sets never (tested) — `(K1^+)` = the antipode's parity identity fails without the antipode | `[P]`+`[T]`+`[D]`; `(K1)` open | `ns1003w_carry_law.py` |
| **the Frobenius tower** (NS1003 §54): `e_j^{(n)}(T) = e_j^{(2n)}(T̃)^2 + 2Σ_{i<j}±e_i(T̃)e_{2j−i}(T̃)` exactly — layer `2` at `n` is layer `1` at `2n`; digit formula `d_m = \#\{S : m ⊆ ΣS\} \bmod 2`; **shallow valuation law** `v(e_j(T)) = \min\{m : d_m = 1\}` when `< h` (proved, `0` failures); `(K1^+)` over `𝔽_2`: `4 \mid e_j(T) ⟺ ē_j(T̃) = νw ∧ (1+ν)w^2 = Σ_{i<j}ē_iē_{2j−i}` (the carry law); Newton form: the section enters only through `p_1(s)`; lemma `D(R) = F_j^{\rm os}F_j^{\rm es}` ⟹ the carry law is one equation, **in counts `N_j(m) ≡ N_j(m+h) ≡ R_{2m−h}`**. `(R1)` open | `[P]`+`[T]`; `(K1)` open | `ns1003v_frobenius_tower.py` |
| **the section ladder** (NS1003 §53): `e_j(T_s) = Σ_{R⊂s}(−2)^{|R|}ζ^{ΣR}e_{j−|R|}(V∖R)`; rung `1` (mod `4`) is `𝔽_2`-linear in the section — reached iff `E' = e_j(V)/2 \bmod 2 ∈ \mathrm{span}\{ζ^ve_{j−1}(V∖v) \bmod 2\}`; **never reached** at `n = 16, 32` (exhaustive) and `64` (sampled), so `(K1)` at `n ≤ 32` follows from two section-free rungs and `4 ∤ e_j(T)` everywhere tested (extremal `v = 2h−2` at `(10,5)`); `(R1)`: `E' ∉ W` is the layer-`2` leading coefficient, identified, not proved | `[P]`+`[T]`+`[M]`; `(K1)` open | `ns1003u_section_ladder.py` |
| **the smooth-domain properties on the minimal core problem** (NS1003 §52): minimal form = full Walsh support of the layer wave `ζ^{ΣS}` on the cube of a fold `V`, section `s` the only parameter; "signs cost `h` digits" is exact: `e_j(T_s) = e_j(V) − 2e_j^{\mathrm{odd}}(V,s)`, the shadow is the sign-free part, the problem is `e_j(V) ≠ 2e_j^{\mathrm{odd}}`; the antichain kills runs of holes, not one hole; the fold forgets the section. Filter: `⟨−1⟩×⟨3⟩`, `ℚ(\sqrt2)`, Pell, orthogonal power basis, parity of energy have no `p`-analogue and cannot be essential; ultrametric, antichain, fold, split, digit cost, Lucas, duality, carry, periodicity, uncertainty survive | `[P]`+`[T]`+`[D]`; `(K1)` open | `ns1003t_minimal_core.py` |
| **the parametric generalisations of the core problem** (NS1003 §51): `(K1)` is `ℚ`-linear, not geometric — positive real weights give zeros at every `j` (exact `\{0,2,5\}`, `a = (1,1,\sqrt2)`), so no convexity/potential-theory proof exists; positive integer weights and multiplicities keep it (`n = 8, 16`); it is a **prime-power** statement (one-per-coset `T ⊂ ℤ/p^m ⟹ e_j ≠ 0` exhaustively at `9, 27, 25, 49`); its shadow is the group-algebra statement `Σ(p,M)`, **proved at `M = p`** for every `p`, failing above at every `p` — seeded by complements of partial cosets of the order-`p` subgroup (the nilpotent norm element) and proliferating at `p = 2`; carry formulation: no common zero of the residue-indexed exponential sums on the cube | `[P]`+`[M]`+`[S]`; `(K1)` open | `ns1003s_parametric_generalisations.py` |
| **the uncertainty principle, and why Chebotarev does not transfer** (NS1003 §50): the comb (S051) adds nothing beyond §32(a). `(K1)` = Chebotarev at prime-power order = Tao's additive uncertainty principle `|\mathrm{supp}f|+|\mathrm{supp}\hat f| ≥ p+1`, **false at `2`-power order for combs, restored on the fold-injective locus** — fold-injectivity replaces primality. Frenkel's `p`-adic proof **is §29's ladder**: it closes because the residue field is `𝔽_p`, fails at `2`-power order because it is `𝔽_2` (§29(e)). `[M]` `(CT)`'s interference cosine is nearly saturated for `r ≥ 4` (`−0.99` at `r = 5`); the constant-modulus obstruction is a finite difference-set list | proved / cited / measured |
| **the geometric dictionary** (NS1003 §49): three centres of gravity — the log-landscape is balanced *exactly, always* (Jensen), the point cloud *never* (Lam–Leung), the signed wave iff `e_{k/2} = 0` (the core problem); the landscape is hilly, the spectrum a bell with a lacuna as a hole in its middle; moments are `\widehat{μ_T}(r)` and **the fold is the second moment**; total wave energy `W = 2^k + Σ_{l≥2}2^{k−2l}(D_l−D'_l)`, coset `2`, `[M]` half-systems `≥ 2^{k−1}`; `ℤ[ζ_{2^m}]` is **cubic**, so the only culprit lattice is `(C𝔭)`'s; the Fekete ground state is forbidden to every half-system, but excess energy is not the monovariant | proved / measured |
| **the core problem geometrically, and the third value identity** (NS1003 §48): a fold-injective `T` is a half-system of `μ_n`; on the circle `P(e^{iφ}) = c\,e^{ikφ/2}Φ(φ)` with `Φ = ∏\sin\frac{φ−θ_t}2` real of degree `k/2` and `k` simple zeros — **extremal** — and `e_{k−j} = ±c\widehatΦ(j−k/2)`, so **safety is "an extremal sine product with dyadic antipodal-free zeros has full Fourier support"**; fold-injectivity is exactly what rules out `\sin(dφ)` (coset zeros, equal humps, `|e_{k/2}| = 2^k|Σ(−1)^iA_i| = 0`). In the `L^2` geometry (= the Euclidean geometry of the coefficient vector, §47), Newton gives **`\mathrm{mean}|e_2(V)|^2 ≥ (|V|−\sqrt{|V|})^2/4`** — §47(f)'s third value identity, quadratic against `\mathrm{mean}|e_1|^2 = |V|` linear, within a factor 2 of the truth; and the `L^2` recursion is **Pascal on average**, so the whole difficulty is the cross term `⟨e_r(V),ξ^ae_{r−1}(V)⟩` `(CT)`. Yield: no new mass, 25 of 26 remain | proved (no new kill) |
| **the parity lemma in general form, and its measured yield** (NS1003 §47): for every `x ∈ ℤ[ζ_{2^m}]`, `\mathrm{mean}_c|σ_c(x)|^2 = Σ_ix_i^2 ≡ x \bmod (1−ζ)` — Parseval in the power basis **is** the ramified residue, so the Galois energy is odd iff `x` is a `𝔭`-adic unit; §45(c) is the record case. The energy splits at every depth (`R_j − R'_j = Σ_i\mathrm{mean}|C_i|^2`), so every named energy carries a parity, and all are automatically consistent except where two *different* energies are pinned equal — now an engine (union-find on the log-moduli + parity/unit tests, `0` disagreements against exact `ℚ` linear algebra on `1 206` profiles) that rediscovers every hand kill and yields, at `j = 4`, **exactly the mass `k = 9`** at depths `1,2,3`. **The two faces meet precisely in the mod-`2` shadow §29(e) proved too weak, so the parity lever is exhausted**; progress needs a third *value* identity, most naturally one pinning `\mathrm{mean}|e_2(V)|^2` | proved (lever exhausted) |
| **the soundness currency and the 2-power Galois group** (NS1003 §46): `(E0)` makes `ε_{\mathrm{mca}}` an exact **count** over `|𝔽|`, so a SWIFFT-style hardness reduction cannot be substituted (information-theoretic quantity, inverted SIS regime, and hardness of search never implies non-existence) — **but the requirement is the threshold `ε^*|𝔽| = 2^{126.857}`, not zero collisions**, with safety(`j`) an ingredient of `(S)`. And `(ℤ/2^m)^× = ⟨−1⟩ × ⟨3⟩` makes §45's horizontal/vertical dichotomy a **decomposition of the group**: the modulus profile is a function on the cyclic `⟨3⟩ ≅ ℤ/2^{m−2}`, duality moves nothing in it, Newton is the only vertical mechanism, and the missing datum is exactly `p_4`. `ℚ(\sqrt2)` is the unique real quadratic subfield, so §79's Pell equation is forced by the field. Fermat audit: little theorem = the smooth domain (already load-bearing, = SWIFFT's condition); two-square = the `m = 2` descent norm condition, a second arithmetic test on `R_j − R'_j`; Kummer/Lucas already in; the rest decorative | proved |
| **the parity of the Galois energy, and why field descent does not apply** (NS1003 §45): Schmidt's hypothesis `α\barα = n ∈ ℤ` **is** "`|σ_c(α)|` constant", while the two-term relation and duality are both **horizontal in the embedding** (`|σ_c(\bar x)| = |σ_c(x)|` always) — so field descent has no input at `\min(p,q) ≥ 4`. The lever that works instead is new: **`\mathrm{mean}_c|σ_c(e_j(V))|^2 = R_j − R'_j ≡ \binom{|V|}{j} \pmod 2`**, of which §28(b) is the `e_j = 0` case. With duality it kills **`(4,q)` for every `q ≡ 1 \bmod 4`**, and with §41(c)'s `(3,6)` the whole mass **`k = 9`** — §40's 26 masses become **25**. By-product: the mod-`2` shadow per butterfly component, `Σ_{r∈R_i}∏\binom{n_c}{r_c} ≡ 0` at every depth | proved (+ one retraction) |
| **the sparsity criterion** (NS1003 §43): given safety at `n/2^d`, every product indexed by a fibre `R_i` of §42(b) is a nonzero element of the domain `ℤ[ξ]`, so `e_j(T) = 0` forces `|R_i| ≠ 1` at every depth: **a singleton fibre kills, a two-element fibre is O026 §79's two-term relation**. Depth `1`: `|R| = ν+1` with `ν = \min(j,|S|,|U|,|T|−j)`, so `ν ≥ 3` — **safety(`1`), safety(`2`) and their duals with no analysis**, `\min(|S|,|U|) ≥ 3` for every `j`, and §41(a)'s "the template needs a `3`-half" as a composition count. Maximal depth is the mod-`2` shadow (every fibre even; recovers §28(b)). The fibre-size multiset is an **exact affine invariant**. `[X]` But the criterion's reach decays with the conductor (`100%`, `96.8%`, `54.8%` at `n = 16, 32, 64`; witness `\{0,…,5\} ⊂ ℤ/16`, `j = 3`), so **the keystone is not a sparsity statement** — §42(g)'s reading retracted | proved (+ one refutation) |
| **the double butterfly** (NS1003 §42): splitting `T` by its residue mod `D = 2^d` gives `E_T(X) = ∏_{c<D}E_{V_c}(ζ^cX)` with `Σ_c|V_c| = |T|` exactly and every part fold-injective, so `e_j(T) = Σ_{i<D}ζ^iC_i` over `ℤ[ξ]` and `e_j(T) = 0` is `D` equations one `d`-fold conductor down. **Index lemma:** the pure term `e_j(V_c)` sits in `C_{jc\bmod D}`, so `D \mid j` puts *all* index-`j` records in `C_0` and leaves `C_1,…,C_{D−1}` carrying index `≤ j−1` only — the blocker §41(d) named, removed at depth `\log_2 j`. At `j = D` those are a `ξ^{−1}`-twisted **Hankel** system `C = Hx + R + Δe_0`, `x_c = ξ^ce_{j−1}(V_c)`, `A_m = ξ^{−⌊m/D⌋}e_1(V_{m\bmod D})`, whose **symbol is the record itself** (`Hv^{(η)} = S(η)u^{(η)}`, `S(ζθ) = Σ_tθ^{t\bmod D}ζ^t`, `S(ζ) = e_1(T)`) and never vanishes for fold-injective `T` at `n ≥ D^2`. So `H` is invertible, `x = −H^{−1}(R+Δe_0)`: **the vanishing is transported, never destroyed**, and safety(`j`) needs a descent with a monovariant rather than an inconsistency. Unconditional consequence: a primitive fold-injective zero of `e_4` of mass `≥ 4` meets **at least three** of the four classes mod `4`. Keystone `(KS)` stated; the constant-modulus form of its lever refuted | proved (`(KS)` open) |
| **the butterfly split** (NS1003 §37): splitting `T` by **parity** (not folding it) gives `E_T(X) = E_S(X)E_U(ζX)` with `S = T_e/2`, `U = (T_o−1)/2 ⊂ ℤ/(n/2)` — the Cooley–Tukey butterfly at the level of records — and **`T` fold-injective at `n` `⟺` `S` and `U` fold-injective at `n/2`**, which the squaring fold does NOT give: this is the recursion O026 §99's induction has been missing. Consequences one conductor down: `e_j(T) = P + ζQ` with `P,Q ∈ ℤ[ξ]` and `e_j(T) = 0 ⟺ P = Q = 0` (relative norm the anisotropic `P^2 − ξQ^2`); and the Galois energy splits additively, `R_j − R'_j = M(P) + M(Q)`, every cross term carrying `c_n(\text{odd}) = 0`. §99 is now one convolution lemma from an induction on the conductor | proved (the lemma open) |
| **the prize** | **not proved** |

## 6. What would close each open row

- **ℤ-safety(`j`)**: a uniform-in-`j` endgame — the pair equations at rung `j` are `⌈(j+1)/2⌉`-term sums, and the
  divide-by-the-conjugate move needs binomials. Applying link 3 *inside a half* does **not** work: the other half enters
  the half's eigen-multiplier at leading order with weight 3 (§82(d)), so the endgame is Galois-theoretic by necessity.
  The remaining candidate is a uniform Galois descent: at rung `j` the pair equations still force a symmetric function of
  a half into a proper subfield, and the question is which subfield and which norm form.
- **Mod-4 safety(3)**: not reachable by the chain; a genuinely 2-adic statement. The census's kill depth `d^* ≤ 5 ≪ h`
  says it holds with an enormous margin where measured; a proof would have to explain the margin. Or bypass it: carry
  `3\log_2 h` digits.
- **TIV — the one open mathematical object, and its shape.** A record silent mod `p` is an `𝔽_p`-zero of `e₃` on the ternary
  cube `v ∈ \{−1,0,1\}^h` (`v` the signed indicator of `T` on `μ_{2h} ⊂ 𝔽_p^×`). By Newton, `e₃ = (p₁³ − 3p₁p₂ + 2p₃)/6`
  with `p₁ = Σ v_iω^i`, `p₂ = Σ v_i²ω^{2i}` (the shadow's `p₁` at conductor `h`) and `p₃ = Σ v_iω^{3i} = p₁(v∘σ₃)` (the same
  linear form on the `×3`-permuted configuration, since `v_i³ = v_i`). So **the rung-3 modular question is about three
  linear forms, not a cubic form**: the count of `p`-silent records is the pushforward of the joint distribution of
  `(p₁, p₂, p₃) ∈ 𝔽_p³` on the cube under one fixed cubic, and its main term `3^h/p` is exact iff the three forms
  equidistribute jointly. That is `STATE.md`'s statement **(V)** on the moment curve `(a, a², a³)` over `μ_s` at
  **`w = 3`** — reached there from additive combinatorics and from monodromy, and reached here from the S lane's TIV.
  The two lanes name one object. What is new on this side: `σ₃` is a *permutation of the coordinates*, `p₂` sees only the
  support, and the error term is a complete sum `Σ_{ξ ≠ 0} Π_i (1 + 2\,\mathrm{Re}\,ψ(ξ₁ω^i + ξ₂ω^{2i} + ξ₃ω^{3i}))` whose
  `ξ₂`-factor is sign-free. The obstruction stands as R537–R538 state it (`N = p^{1/32}` is below classical subgroup
  bounds), but Bourgain–Glibichuk–Konyagin give a power saving for any fixed exponent, and whether that saving suffices
  for the budget is a computation to write down, not a mystery. Whether the `𝔽_p`-zeros of one record are the *whole*
  residue of `THE_PROOF.md` (which counts values on a line) is the one identification to audit first.
- **The attack half**: replace the measured rung-3/rung-4 entry factors of the staircase by derivations.

## 7. Correction (same day) `[X → P]`

The first version of this document, of O026 §81(b) and of the banners in `CRYSTALLINE.md`, `THE_PROTOCOL.md` wrote TIV
as an exact per-prime certificate "`p ∤ N(e₃(T))`". As an exact statement that is **false at deployment size**: there are
`3^h` pair-free configurations and `p` values, so `p`-silent records exist as soon as `3^h > p`. TIV is, and in
`THE_PROOF.md` always was, the **count** of `p`-silent records against the budget — the census-vs-budget arithmetic. The
rows above are corrected; the old wording is left in the note and banners with this pointer.

**ℤ-safety(3) is proved. Mod-4 safety(3) is not proved. Safety(`j ≥ 4`) is not proved. The prize is not proved.**
