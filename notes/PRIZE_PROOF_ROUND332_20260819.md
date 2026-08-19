# THE PRIZE — ROUND 332 (verification): the challenge re-read from ePrint 2026/680 itself, page by page — **the campaign's understanding of the prize is CONFIRMED at the source, and R331's correction is validated by the paper's own machinery**: Lemma C.1 — the paper's one concrete CA/MCA attack lemma — defines its bad-challenge set as `Λ_ℱ := {Σ_{α∈S} α : S ∈ ℱ}`, a set of **distinct field elements**, one per subset-sum *value*, exactly 331-A1's semantics and exactly not R142-A's; Remark 6.14 states in so many words that **"no attack that succeeds all the way to `ε_mca`, assuming `ε_mca > ε_ca`, is currently known"**; Fact 4.5 (`ε_ca ≤ ε_mca`) makes every CA attack an MCA attack **for free**, so 331-C is a legitimate attack on the MCA challenge, and its separation step *is* the paper's own Claim B.1 while its quotient *is* [KKH26] App. A; the paper concedes at p. 36 that it **cannot instantiate the KKH `ε_ca` lower bound at concrete parameters** — *"we do not know a large family of sets `ℱ` so that `Λ_ℱ` is large"* — which is precisely the gap the R125-list-plus-quotient route fills at our instance; **at our instance (`m = 1`, `s = n`) the paper's own constructions land at `δ = 127/256` and produce at most `C(127,64) = 2^{123.13}` list elements — R125's product-fiber word is load-bearing for BOTH attack sides**; the challenges are per-instance over a regime `{smooth ℒ, ρ ∈ \{1/2,1/4,1/8,1/16\}, k ≤ 2^{40}, |𝔽| < 2^{256}\}` that our instance legitimately inhabits, while the paper's own §6.4 concrete tables live on a *different* instance (sextic extension of KoalaBear, `|𝔽| ≈ 2^{186}`, `n = 2^{18}`–`2^{21}`); the "largest `δ*`" is literally unsatisfiable for the step function `ε(δ)` — grid semantics are forced, not chosen; and every in-paper attack theorem is **inert at our instance**: Lemma 4.16's floor gives `126/p ≈ 2^{-248}`, Theorem 4.17 needs `|𝔽| = poly(n)`, Theorem 4.18 needs a small base field

**2026-08-19.** Verification round, per instruction: *double-check that our understanding of the
prize and what we need to prove is correct.* Method: read the reference document `2026-680.pdf`
([ABF26], the document the prize is defined by) in full — pages 1–50 — and check every
load-bearing item of the campaign's understanding against the paper's own text, not against our
transcriptions (`LANDING.md`, the digest) of it. No computation run; the two numbers quoted from
the campaign (R125's count, the antipodal cap) are the proved/stated ones.

---

## 1. Claim-by-claim verification table

| # | campaign's understanding | source locus | verdict |
|---|---|---|---|
| 1 | Grand MCA challenge: for given `𝒞` and `ε*`, largest `δ*` with `ε_mca(𝒞,δ*) ≤ ε*`; resolving = specify `δ*` + prove `ε_mca(𝒞,δ) > ε*` for all `δ > δ*` | p. 5, boxed + following paragraph | **✓ verbatim** |
| 2 | Grand list challenge: per `(𝒞, ε*, \text{constant } m)`, largest `δ*` with `\|Λ(𝒞^{≡m},δ*)\| ≤ ε*·\|𝔽\|`; two-sided likewise | p. 5, boxed | **✓ verbatim**; each `m` is its own instance |
| 3 | The challenge is **per code**, regime `\{`smooth `ℒ`, `ρ ∈ \{1/2,1/4,1/8,1/16\}`, `k ≤ 2^{40}`, `\|𝔽\| < 2^{256}\}`; "ideally for every choice of `𝔽, ℒ, k`" | p. 5 | **✓**; our instance (`n=256, k=128, p ≈ 2^{255}, ℒ = μ_{256}`) is in-regime and legitimate |
| 4 | `ε_mca` counts **bad `γ` for one fixed pair**, badness = `∃S, \|S\| ≥ (1{-}δ)n: Δ_S(f_1{+}γf_2,𝒞) = 0 ∧ Δ_S((f_1,f_2),𝒞^{≡2}) > 0` | Def 4.3, p. 17 | **✓ verbatim** — 331-A1's semantics are the definition's |
| 5 | MCA is with respect to **lines** | p. 4 ("for simplicity we will only consider MCA with respect to `ℱ_{lines}`"); §7 lists curve-MCA as separate | **✓** |
| 6 | `ε_ca` (Def 4.1): combo `δ_{fld}`-close ∧ pair **globally** `> δ_{int}`-far; `ε_{pg} ≤ ε_{ca} ≤ ε_{mca}` | Defs 4.1, Fact 4.5, pp. 17–18 | **✓**; CA-bad ⟹ MCA-bad (two lines, §2 below) |
| 7 | `Λ` = codeword count, max over words; `𝒞^{≡m}` = alphabet `Σ^m`, error if **any row** disagrees; `\|Λ(𝒞,δ)\| ≤ \|Λ(𝒞^{≡m},δ)\| ≤ \|Λ(𝒞,δ)\|^m` | Defs 2.8/2.9, pp. 8–9 | **✓ verbatim** — the diagonal inheritance of the `m`-attack is **in-paper** |
| 8 | RS: degree `< k`, `ρ = k/n`, `δ_{min} = 1-ρ+1/n` ("capacity"); smooth = coset of a 2-power-order subgroup of `𝔽^*` | Defs 2.11/2.12, p. 9; p. 4 | **✓** |
| 9 | Soundness formula `ε_{mca}(𝒞,δ) + \|Λ(𝒞^{≡2},δ)\|/\|𝔽\| + (1{-}δ)^t`; both challenges are its two terms; `m=2` is the operationally motivated list instance | Lemmas 6.6/6.8, pp. 27–29 | **✓** |
| 10 | GGR11 transfer: `\|Λ(𝒞^{≡m},δ)\| ≤ \binom{b+r}{r}\|Λ(𝒞,δ)\|^r`, `b = ⌈δ/η⌉`, `r = ⌈\log_2(δ_{min}/η)⌉` | Lemma 2.10, p. 9 (logs base 2 per p. 6) | **✓** — R331-L4's numbers (`b{=}42, r{=}6, \binom{48}{6}{=}2^{23.55}`) are per the paper's own formula |
| 11 | `[Jo26]`: `ε_{mca}(𝒞^{≡t},δ) = ε_{mca}(𝒞,δ)` | Thm 4.7, p. 18 — now **in the reference document**, "resolves a previous open question in this document" | **✓**, status upgraded but still external; challenge MCA is for `𝒞` itself, so nothing on our path changes |
| 12 | Distances are multiples of `1/n`; `ε` and `\|Λ\|` are step functions of `δ` | Rem 4.2, p. 17; Defs 2.3/2.8 | **✓** — and see §4: grid semantics are *forced* |
| 13 | The MCA linear floor `ε_{mca} ≥ \min\{⌊δn⌋/\|𝔽\|, 1\}` | Lemma 4.16, p. 21 | **✓**; at our instance `126/p ≈ 2^{-248} ≪ ε*` — inert. Its **proof** builds one bad `γ_x` per one set `S_x` — one more source-level instance of one-γ-per-set |
| 14 | KKH's near-capacity CA attack | Thm 4.17, p. 21 | **✓**, and **inapplicable to us**: needs `\|𝔽\| = poly(n)`; existence-only |
| 15 | CS25's base-field CA attack | Thm 4.18, pp. 21–22 | **✓**, and **vacuous at prime `𝔽 = 𝔹`**: the subtracted term is `≫ 1` at our `δ` |
| 16 | C.5's engine: `(𝒢,r,q)`-useful family ⟹ word with `\|Λ(𝒞, 1-r/s, f)\| ≥ \|ℱ\|`, window `(r{-}q{-}1)m < k ≤ rm`; distinct sets ⟹ distinct codewords | Def C.3, Claim C.4, Lemma C.5, pp. 48–49 | **✓ verbatim** |
| 17 | The CA/MCA attack lemma: `ε_{ca}(𝒞, 1-r/s) ≥ \|Λ_ℱ\|/\|𝔽\|` with `Λ_ℱ = \{Σ_{α∈S}α : S ∈ ℱ\}` — **distinct sums**, window `(r{-}2)m < k ≤ (r{-}1)m` | Lemma C.1, p. 47 | **✓ — and it settles R331 vs R142**: the paper's bad-challenge set is a set of *values*, never of subsets |
| 18 | KKH's distinct-sums count `\|Λ_ℱ\| ≥ 2^r\binom{s/2}{r}` needs `q > s^{s/2}` | Lemma C.2, p. 48 | **✓**; at our instance `s^{s/2} = 2^{1024} ≫ p` — **hypothesis fails**, so even the rung-1 γ-count is not given by C.2 at our field |
| 19 | Toy-protocol attack: `\|Λ(𝒞^{≡2},δ)\|/(\|𝔽\|+2\|Λ\|)` via a value-separation argument | Lemma 6.12 + Claim B.1, pp. 31–32, 46 | **✓**; Claim B.1 is exactly 331-C's Cauchy–Schwarz step, `\|φ(S)\| ≥ \|S\|/(1+(\|S\|{-}1)ε)` |
| 20 | "No attack reaching `ε_{mca}` beyond `ε_{ca}` is known" | **Remark 6.14, p. 33, verbatim** | **✓** — the source itself says the MCA attack side has no tool beyond CA-level value-counting |

`LANDING.md` is a faithful transcription on every item checked; no patch needed there.

---

## 2. The three source-level validations of R331

**(a) The bad-challenge set is a set of values.** Lemma C.1's proof: for `γ ∈ Λ_ℱ` *choose* `S`
with `γ = Σ_{α∈S}α` and exhibit the codeword `u_S = V̂_S(x^m) - f_0 - γf_1`. A class of sets
sharing one sum contributes **one** `γ`. R142-A's "MCA needs no realisation" — the premise under
which `2^{251.66}` *sets* were booked as an MCA attack — is contradicted by the definition (item
4) and by the paper's own attack semantics (item 17). The R331 retraction stands on the source.

**(b) CA attacks transfer up for free; 331-C is legitimate and is made of the paper's own parts.**
If `γ` is CA-bad (combo `δ`-close, pair globally far), then for every `S` of size `≥ (1-δ)n`,
`Δ_S((f_1,f_2),𝒞^{≡2}) > 0` (a jointly-agreed `S` would make the pair `δ`-close), and the combo's
closeness supplies some agreeing `S` — so `γ` is MCA-bad. Hence Fact 4.5, and hence an
`ε_{ca} > ε*` line resolves the MCA challenge's attack side. 331-C's three steps map onto the
sources: the quotient pair `(w/(x-z), 1/(x-z))` is [KKH26] Appendix A's device (LANDING §8); the
deep-hole degree count is Lemma C.1's pair-far step; the distinct-value extraction over `z` is
**Claim B.1** with `ε = 127/(\|𝔽\|-n)`, giving `≥ L/(1+127L/p) = 2^{243.59}` bad `γ` from R125's
`L = 2^{243.66}` codewords. `ε_{mca}(𝒞,127/256) ≥ 2^{243.59}/\|𝔽\| ≥ 2^{-12.4}` for every
admissible `p` — unconditional, monotone in `δ`, covering every grid point above.

**(c) The paper's p. 36 admission is exactly our gap-fill.** *"We are not able to apply the
[KKH26] lowerbound on `ε_{ca}` to this setting … as we do not know a large family of sets `ℱ` so
that `Λ_ℱ` is large."* At prize-shaped parameters C.2's hypothesis `q > s^{s/2}` fails (item 18),
so distinct-sums counts are unavailable *directly* — and the quotient-from-a-proved-list route
(331-C) is the substitute that works. The campaign's contribution on the attack side is real and
needed, not a restatement.

---

## 3. New facts gained from the source

- **R125 is load-bearing for BOTH attack sides at our instance.** The paper's own constructions,
  instantiated at `m = 1, s = n = 256, k = 128`: C.6 forces `r = 128`, radius `δ = 1/2` — rung 0,
  trivial; C.7 gives `r = 128` (again `δ = 1/2`) or `r = 129` odd with
  `\|ℱ\| = \binom{127}{64} = 2^{123.13}` at `δ = 127/256` — **below the allowance**; C.1/C.5 with
  `q = 1` would need a large *sum*-fiber, which at our `p` has expected size
  `\binom{256}{129}/p ≈ 2^{-3.3}`. Only the campaign's product-fiber word `w = x^{n-1}+x^k`
  (the `μ_n`-valued `e_{\|T\|}`, fiber `\binom{256}{127}/256 = 2^{243.66}`, verified as distinct
  codewords at `n = 16`) crosses `ε*\|𝔽\|` at `δ = 127/256`. T1 rests on it; T2 (331-C) quotients
  it.
- **The paper's own concrete instance is not ours.** §6.4: `𝔽` a sextic extension of KoalaBear
  (`\|𝔽\| ≈ 2^{186}`), `k = 2^{20}`, `s·n = 2^{21}`, extension code over base `𝔹 = 𝔽_q` — where
  Lemma 2.21 says the **base code's interleaved list governs**. Our instance (prime `p ≈ 2^{255}`,
  `n = 256`) is the clean in-regime mathematical target the challenge text itself invites
  ("for every choice of `𝔽, ℒ, k`"); any resolution must state its instance, and the answer is
  genuinely instance-dependent (R331 §2.5: at `n ≥ 262`-grade the antipodal pencil crosses and
  the answers split again).
- **The `m ≥ 2` attack side is in-paper** (Def 2.9's displayed inequality), so T5 is purely a
  safety statement, per constant `m`, as R331 recorded.
- **Every in-paper attack theorem is inert at our instance** (items 13–15, 18): the floor is
  `2^{-248}`; Thm 4.17 needs polynomial fields; Thm 4.18 needs a proper base field; C.2 needs
  `q > 2^{1024}`. Nothing in the source constrains `δ^*` from below beyond what the campaign
  itself has proved. Symmetrically, nothing in the source proves safety above Johnson (Table 1's
  open window) — the two open T-bounds are genuinely open in the literature the prize cites.

## 4. The grid-semantics point, now forced rather than chosen

`ε_{mca}(𝒞,·)` and `\|Λ(𝒞^{≡m},·)\|` are step functions, constant on `[j/n,(j{+}1)/n)` (Def 4.3's
only `δ`-dependence is the threshold `\|S\| ≥ (1-δ)n` with `\|S\|` an integer; Def 2.8 likewise
through `⌊δn⌋`). Therefore the literal conjunction "`ε(δ^*) ≤ ε*` and `ε(δ) > ε*` for all
`δ > δ^*`" has **no real solution**: any candidate `δ^*` is followed by equi-safe points inside
its own constancy interval. The only coherent reading — matching Remark 4.2 and the paper's own
`δ^*` tables (0.468, 0.492, …) — is on the `1/n` grid:

> **Resolution format (confirmed):** name the largest safe grid point `j/n` (safety proof at
> `j/n`) and prove the attack at `(j{+}1)/n`; monotonicity (the `∃S` event grows with `δ`;
> Def 2.8's displayed monotonicity) extends the attack to every larger `δ`.

## 5. What we must prove — the definitive list (instance `RS[𝔽_p, μ_{256}, 128]`, `ε^* = 2^{-128}`)

```
T1  |Λ(C, 127/256, w*)| > eps*|F|                 PROVED   (R125: 2^{243.66} distinct codewords;
                                                            also covers every m >= 1 by Def 2.9)
T2  eps_mca(C, 127/256) > 2^{-128}                PROVED   (R333: 331-C written; >= 2^{-12.38}
                                                   for every admissible p)
T3  max_w |Λ(C, 126/256, w)| <= eps*|F|           OPEN     (the S2 program; rank-0 strata, 288-B)
T4  eps_mca(C, 126/256) <= 2^{-128}               OPEN     (all pencils, rank-exactly-1 count;
                                                            extremal known: antipodal 2^{124.15})
T5  |Λ(C^{=m}, 126/256)| <= eps*|F|, constant m   OPEN     (m-row rank-0; GGR11 provably short)
------------------------------------------------------------------------------------------------
answers if T3-T5 land:  delta*_list(m) = delta*_mca = 126/256   (grid semantics, per Section 4)
branch rule:  if T4's extremal question instead produces a pencil > eps*|F| at threshold 130,
              delta*_mca = 125/256 and T4 moves to threshold 131 -- same program, one rung down
quantifier over the field:  answers are per admissible p; 143-A covers almost all; the seam
              (287-B / cleanliness) is the per-field instrument inside T3/T4
scope:        the resolution speaks for THIS instance of the per-code challenge; state it so
```

## 6. Dispositions

- `LANDING.md`: verified faithful; untouched.
- `THE_ANSWERS.md`: one line appended to the R331 notice — the retraction is now source-validated.
- R331's note stands as written; nothing in the source contradicts any of its items, and items
  17/19/20 of §1 confirm its three pillars.

## Fences

The verification is a human read of the rendered PDF pages against our documents; transcription
errors on unchecked minor items (§§3–5 of the paper's survey material, the FRS tables) remain
possible — every item *on the campaign's critical path* was checked directly and is listed in §1.
C.1/C.5–C.7 were re-derived line by line above at our instance; the instantiation arithmetic
(`r = 129`, `\binom{127}{64} = 2^{123.13}`, `\binom{256}{129}/p = 2^{-3.3}`) is hand arithmetic.
331-C's write-up at theorem grade is `notes/PRIZE_PROOF_ROUND333_20260819.md` (T2 proved).
T3/T4/T5 assembly is R334–R335; T3 and T4 are not proved (debts: Lemma M at codeword-precision,
Open 287-B). The verification below is unchanged. [Jo26]'s Thm 4.7 now appears in the reference document but stays off the
critical path. The `2^{243.59}` constant assumes `p ≥ 2^{254}`; the attack margin holds for every
admissible `p ≤ 2^{256}`. No computation was run.

**The prize is not proved.** But what it asks is now verified against its own defining text: two
per-instance step-function thresholds, resolved on the grid, whose attack sides we hold at
`127/256` — with the paper's own lemmas counting bad challenges exactly as round 331 said they
must be counted — and whose safety sides at `126/256` are the three rank-stratum bounds, open in
the source's own survey exactly where they are open on our ledger.
