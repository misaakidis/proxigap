# PRIZE_GRAPH — the authoritative dependency graph of the prize

**2026-08-30, S039 (Wave 0 of the prove-the-prize campaign); last updated 2026-09-01, S154 (post-TWO-CHARTS synthesis).**
One graph, every edge with a status and an anchor; the three phrasings of the safety gap
reconciled into one canonical open list. **Reading rule inherited from CHAIN.md: a later
statement always wins.** Document dates: CHAIN_PAPER 2026-08-23 · CHAIN rev (s) 2026-08-24 ·
THE_PROOF 2026-08-26 · SAFETY 2026-08-29/30 · THE_PROTOCOL 2026-08-30 · **SAFETY_2ADIC
2026-08-31** (the mechanism capstone of the safety half). This file is the campaign
scoreboard; update it at every wave gate.

> ## **2026-12-03 update (round note §349, o026zzzzzzxr): the answer point `8193` is retracted `[X]`; `δ* ≤ 0.488282` `[P]`.** The better.codes `OrbitPencil` record transplants to `F_r`. Take a core of `M − 1` points in the fibre `z = x^M = 1`, `N = k/M + 2` other fibre labels with a fixed product, `f_2 = −R/(z − α)`, `f_1 = R·V_{U_0}(z)/(z(z − α))` and `γ(U) = (V_{U_0}(α) − V_U(α))/α` with `α ∉ μ_L ∪ \{0\}`. Then every member is bad with agreement `k + 3M − 1`, and `f_2` agrees with no codeword on more than `k + M − 1` points. At BLS12-381, `M = 4096`, a product class of `C(255, 130)/256 = 2^{242.6}` subsets and averaging over `α` (58.4 expected colliding pairs in a `2^{127.36}` sub-family) give more than `r·2^{−128}` distinct bad challenges at **rung 12287**. Rung monotonicity then makes 8193 unsafe. This settles update 3's `(256, 3)` cell as an attack, with distinctness proved rather than heuristic. Rates 1/4 and 1/8 also reach 12287; 1/16 reaches 6143. Every later statement of safety at 8193 (CONDITIONAL_SAFETY, the Nyquist answer-point reading, the four-rate table below) is superseded. The prize is not proved.

> ## **2026-10-20 update 3 (round note §176, o026uk): the answer point is a horizon statement, and `8193` is under challenge.** Pull-back monotonicity `[P]⟨any⟩`: `ε_mca(RS[F, μ_n, n/2], δ) ≥ ε_mca(RS[F, μ_{n'}, n'/2], δ)` for every `n' | n` and every `δ`. An attack on `RS[F_r, μ_{256}, 128]` at agreement 131 (`δ = 0.48828`) is an attack on the deployed code at rung 12288, hence at 8193. The mixed-stratum draft (06dd051c) claims `2^{143}/s` such certificates and survived its direct check at `n = 256` (`[M]`: pin rule exact on 68 000 samples, zero collisions); only its distinct-`γ` count beyond `2^{31}` is unverified. **If it holds — in distinct values modulo `𝔭_r`, which for these ratio values is a birthday heuristic `[C]`, not a height certificate — `δ* < 0.4883` and `a^* = 8193` is retracted.** The prize is not proved.
>
> ## **2026-10-20 update 2 (round note §175, o026uj): the list follows MCA one rung later after all.** Product words (one residue class mod `B`, one window row made a product condition at level `n/B`) attack the list through rung `8191` at rates ½, ¼, ⅛ and `4095` at 1/16, in every field; with §174(b)(ii) the list answer is `a^*_{MCA} − 1` given CA safety of `RS[n/2−1]` at `a^*_{MCA}`. `[X]` update 1's "R536 is `[X]`" and its `[4114, 8192]` range. O6 stays closed in the prize range. The prize is not proved.

> ## **2026-10-20 update (round note §174, o026ui): the list challenge at `8193`.** **O6 is closed in the prize's range:** a random projection `π_r(V) = Σr_jV_j` keeps `L_0` interleaved list members distinct unless `r` hits one of `C(L_0,2)` hyperplanes, so for `ε^{*2}|𝔽| < 1` (exactly `|𝔽| < 2^{256}` at `ε^* = 2^{−128}`) the list answer is the same for every `m`. **R536 is `[X]` at `8193` in its attack direction:** the two-term bracket is bought by the free certificate, which a list pays (`e_M(T) = 0`); the list is attacked by counting at every rung `≤ 4113` (BLS12-381, rate ½) and is safe at rung `a` whenever `RS[n/2−1]` is CA-safe at `a+1` (monomial identity + [CS25] Thm 2). The list challenge's answer is rung `∈ [4114, 8192]` given that, `[C]` `4114`; its safety half between them is a second open problem, not a corollary of MCA. The prize is not proved.

> ## **2026-09-05 update (O026 §§77–108; the safety campaign and its aftermath).**
> **(O1) is closed in the ℤ-form.** O026 §79 proves ℤ-safety(3) on every `2^m`-gon and §86 on every `p^a`-gon (fold-injective
> sets): `e₃(T) ≠ 0` over `ℤ`. *Precision (O026 §81):* the four-line chain's item 4 and the O1 row below state the **mod-4**
> form ("not `h`-periodic mod 4"), which is strictly stronger, is the two-digit Crystalline's binding statement, and remains
> `[T-enum]` at `h ≤ 16`; for the prize, whose records live in `𝔽_p`, the obligation is the ℤ-form **plus (O3)** — that is what
> is proved. Five-step geometric proof: `THE_GEOMETRIC_PROOF.md`; the unit criterion: O026 §98.
> **(O3) is characterized, not closed.** Cleanness at an admissible prime (`p ∈ (2^{254}, 2^{256})`, `256 \mid p−1`; BLS12-381 `r`)
> is "no ternary vector of weight `≤ 64` in the prime ideal `(p, ζ_{256} − g)`" (CHAIN_PAPER item 62): weight `≤ 15` is
> certified by the floor (Minkowski, O026 §104); the rest follows from `λ_1² > 64`, below the Gaussian `118`, decidable by exact
> enumeration whose cost on a BKZ-40 basis is `≈ 2^{84}` nodes — out of reach (O026 §108). In the **dense regime** `3^L ≫ p`
> (not the prize's arena) the TIV *count* is a theorem at every rung, explicit for `h > \sqrt p` (O026 §§101–103). At the
> deployed small fields (outside the prize's range) the exact-rung residue is empty by computation (O026 §107), and one
> bracket up Minkowski certifies every field (O026 §106). [2026-10-18: §106 certifies the base term of O026 §125's level conjunction only; every level of the coordinate line is certified by the multi-place norm bound from rung `39 282` (BN254), `39 088` (BLS12-381), `155 650` (Goldilocks), framework §385, harness o026tm.]
> **(O4)** at BLS12-381 `r`: no integer below `2^{191}` has order 256 (O026 §107(c)), so ★ is not elementary there; the
> `N_2`-certificate route stands. **(O2), (O5), (O6): untouched by O026.**
> **(O2) corrected (O026 §115):** the two-term lines beat the coordinate staircase by one bracket; the answer point is
> `a* = 2^{s*}+1`, not `2^{s*−1}+1`, and O2 is open at that rung. **The periodic side of O2 is closed (§116): no line of any shape reaches rung `2M+1` on `μ_M`-periodic sets, and at `(16, 8, 4)` over `𝔽_{17}` the periodic family is extremal among all `17^7` lines.** **O2 over `ℤ[ζ]` is now one conjecture, the gap theorem for augmented multisets (§117(d)), verified for every line at conductor 16 over `𝔽_{97}`, `𝔽_{113}` at rates ½ and ¼ (§118); its proof — structure from the vanishing-sum principle, count from the structure — is the safety half's remaining mathematics, together with the residues (O2𝔭), (O3) and the distinctness ★ at the prime ideal `(p, ζ_{256} − g)`.** **(O5), (O6): untouched by O026** (O5 inherits the shift).
> **O2 at the answer point, after O026 §§136–145:** for the census-bearing free-row pencils at `8193` the block theorem and its descent
> reduce the safety half to one field statement at conductor 256, **(IB)** (§145: fewer than `2^{128} − C(128,62)` hyperplanes of the
> attacker's pencil contain a twisted 124-subset's even/odd plane), plus (A1′) and the §143 coincidence families; over `ℤ[ζ]` the linear and
> `(e_0,e_1)` pencils are closed (§§139, 141). (IB) is TIV-shaped and has no known symbolic route.
> **§157:** the attack half at `8192` now rests on (★′), an 84-dimensional lattice statement where absence is generic (box `2^{193.6}`
> against `r = 2^{254.9}`) and one exact SVP certifies it; the census of the restricted family is `3^{82} = 2^{129.96}` against `ε*r = 2^{126.86}`. [2026-10-18: **(★′) holds at BLS12-381** — the exact enumeration finished on 2026-09-24 (145534 jobs, 0 leaves, no box vector; `notes/o026_scripts/star/RESULT_bkz60_20260924.md`, harness o026tx), so rung `8192` is attacked there and the attack half of the answer point is closed at that field; BN254 needs its own run. See `notes/CLOSING_PROOF_ASSEMBLY_20261018.md`.]
> **§146:** the quadratic pencils `K_φ = q𝔽[Y]` force every twist with `q ∣ A_c − yB_c` for all pair parts, so the extremal census at
> `8193` is at least `≈ 1.25·C(128,62) ≈ 2^{124.4}` (given distinctness) [distinctness proved for all but 1/16 of free-row pencils at every p > 2^249, framework §351, 2026-10-17]: margin `≈ 3.6` bits, and (IB) becomes (IB′).
> **Scoreboard note (O026 §§162–164):** the five-set identity raises the extremal census at 8193 to `≥ 1.35·C(128,62) = 2^{124.5}` (margin 2.35 bits to `2^{126.86}`); the `π`-pencil is a second family at `0.94·C(128,62)`; §146(a)'s "layer 1 harmless" is retracted (layer-1-pierced sets carry the reflection family at layer 2); the layer-2 safety residue is (β″). The prize is not proved.

> **Scoreboard: O1 closed (ℤ-form); O3 reduced to one named computation of cost `2^{84}`; O2, O4, O5, O6 open. The prize is
> not proved.**

## 0. Tag glossary (the vocabularies collide — anchors matter)

| file | tags |
|---|---|
| THE_PROOF.md | `[P]` proved · `[M]` measured exact exhaustive · `[open]` |
| SAFETY.md / THE_PROTOCOL.md | `[T]` proved + machine-asserted · `[D]` derived, assert owed · `[M]` measured only · `[C]` open · `[X]` retracted |
| CHAIN.md / CHAIN_PAPER.md | `[P]` proved · `[P₀]` char-0 only · `[M]` measured · `[O]` open · `[C]` **clerical** · `[D]` definition |

## 1. The statement being proved

Both Grand Challenges of ePrint 2026/680 (LANDING §1), **two-sided**, at `ε* = 2^{−128}`,
`k ≤ 2^40`, `|𝔽| < 2^256`, `ρ ∈ {1/2, 1/4, 1/8, 1/16}`:

- **MCA**: determine the largest `δ*` with `ε_mca(𝒞, δ*) ≤ ε*` — and prove `ε_mca(𝒞,δ) > ε*`
  for all `δ > δ*`.
- **List**: determine the largest `δ*` with `|Λ(𝒞^{≡m}, δ*)| ≤ ε*|𝔽|`, constant `m`.

**The answer point** (THE_PROOF §9): `δ* = 1 − ρ − a*/n`, `a* = 2^{s*−1}+1`,
`s* = ⌈log₂(c·n/A)⌉`, `c = log₂3/2`, `A = log₂(ε*|𝔽|)` — above Johnson at every menu row.
Bracketed, not pinned, until (O5).
> **Margin (O026 §123, 2026-09-06):** with general pencils (second word not `x^k`) the bad set at rung 8193 is the whole family `C(128, 62) ≈ 2^{124.2}`, fibre one; [fibre one proved by counting the forms: framework §351, 2026-10-17;] the answer point `8193` stands with **3.8 bits** of margin, and every census below must be read fibre-free.
> **Corrected 2026-09-05 (O026 §115):** the two-term line `x^{k+M} − x^{n−M}`, `x^k` is pierced by every coset union of `μ_M`
> with one sign condition, census `3^{n/2M}/(n/M)` — the coordinate staircase one bracket up; at the menu it attacks rung
> `8192` (`2^{194.9} > 2^{128}`), so the safety half at `a* = 4097` is **false** and the answer point is
> **`a* = 2^{s*}+1 = 8193`, `δ* = 0.49219`** — the rung O026 §106 certifies by Minkowski at 256-bit fields. Every statement of
> `a*` below is to be read with this shift; the attack half (§11) is unchanged and gains a bracket.

## 1½. The safety proof, general form (added 2026-09-05)

**Theorem (ℤ-safety(3), every prime power; O026 §§79, 86).** Let `p` be prime, `a ≥ 1`, and `T ⊆ ℤ/p^a` with `|T| ≥ 3` and
no two elements congruent mod `p^{a−1}` (fold-injective; pair-free at `p = 2`). Then `e_3(T) = Σ_{\{x,y,z\}⊆T} ζ^{x+y+z} ≠ 0`
in `ℤ[ζ_{p^a}]` — the triple-sum count is never `p^{a−1}`-periodic. Sharp: it fails at composite conductors
(`\{2,5,7,8,9,16\} ⊆ ℤ/20`, O026 §83).

**The proof in its shortest form (the fold at three places).**
1. *Cocycle (O026 §98).* Newton with `p_3 = σ_3(e_1)` gives `e_3 = 0 ⟺ σ_3(f) = f·(p_2 − e_2)`, `f = e_1(T) ≠ 0`, so
   `u = p_2 − e_2` is a unit; its augmentation `n(3−n)/2` must be odd: `n ≡ 1, 2 \pmod 4` (Kummer and the mass law in one parity).
2. *Energy (O026 §77, §97).* Summing the triple-angle identity `6e_3 = f^3 − 3fp_2 + 2p_3` over the dilations with
   Parseval (`Σ_c|f_c|^2 = hn`) forces `n ≤ 12`; the constant is rigid for every summed argument.
3. *The finite band (O026 §§95–96, 98; `THE_GEOMETRIC_PROOF.md`).* At `p = 2`, the masses `6, 9, 10` split into halves;
   closed polygons on the `2h`-gon kill every `(3,m)` and `(4,5)`, the symmetric hexagon kills `(4,6)`, and `(5,5)` needs
   `|a_c||a_{3c}| = 1`, a Pell number, impossible on the `2^m`-gon. At odd `p` (O026 §§84–86) the split is by residue, the
   shadow law and descent kill `p ≥ 7`, and the first `p` ramified digits kill `p = 3, 5`.
Five steps at `p = 2` with the circle, Euclidean triangles, closed polygons and one tree; the tree is used only to split.

**What it is the instance of (`THE_BAND_THEOREM.md`).** A self-similar coarsening (the fold), an exclusion at the finest
scale (one point per fibre), a correlation record (`e_3`): the record cannot be silent, because the archimedean place
bounds the mass, the ramified place decides the finite band by digits, and the unramified place only counts (O026
§§101–103: the `p`-silent fraction is `3^h/p` up to `p^2e^{−h/36}` in the dense regime). The whole ladder, every rung at
once, is the non-lacunarity conjecture (O026 §99): a fold-injective set at a prime-power conductor has a non-lacunary
polynomial `Π(X − ζ^t)` — Chebotarev's theorem on roots of unity moved to prime powers.

**Where it sits in this graph.** (O1) closed in this form. The mod-4 form in §3½(4) is stronger, is Crystalline's two-digit
binding statement, and is `[T-enum]` at `h ≤ 16` only. Read with O026 §81: the prize needs the ℤ-form plus (O3).

## 2. The graph

```
PRIZE  (both challenges, two-sided, ε* = 2^{−128})
│
├─ MCA CHALLENGE at δ* = 1 − ρ − a*/n
│   ├─ ATTACK HALF (δ > δ*) ................ THE_PROOF §11 [P — verified end-to-end]
│   │   = CHAIN_PAPER item 66 Theorem A (unconditional, every rate, every field ⊇ μ_n)
│   │   ├─ two-monomial pair + spread numeral .......... [P] (credit [BCHKS25] Thm 7.1 — B21)
│   │   └─ ★ numeral distinctness mod p ................ CLOSED at BLS12-381 by (★′), 2026-09-24 run (o026tx); OPEN elsewhere (O4) — prime-special;
│   │        Goldilocks carries r ≥ 5, ord_p(r) = 256 (B131); h⁺(256)=1 (Miller) banked
│   ├─ SAFETY HALF (δ ≤ δ*) ................ NOT PROVED — three components:
│   │   ├─ the machinery [P]: bridge Bad(L) = im(S ↦ γ_S) (§2¾); chart/antichain (§3);
│   │   │    gapped locator (§4); fold transfer (§5); pin-or-pay (§6, derived R533);
│   │   │    slack law/corner/overshoot (§7); gate laws (§8); census base c = log₂3/2 (R532);
│   │   │    list-follows-MCA (R536: "MCA pays a−1, the list pays a"; DEEP free)
│   │   ├─ SAFETY(3) over ℤ: e₃(U) ≠ 0 for pair-free U ........ **CLOSED** (O1) 2026-09-05
│   │   │    (O026 §79 at 2-powers, §86 at every pᵃ; see the header update and §4. The word
│   │   │     "OPEN" stood here until 2026-09-11 and misled a reader; the mod-4 form is
│   │   │     Crystalline's, not the prize's — O026 §81.)
│   │   │    ├─ two-digit reduction, elementary form, induction/transport ... [T]
│   │   │    ├─ protocol: completeness/rigidity [T]; binding ⟸ exit
│   │   │    ├─ the chain: SAFETY_2ADIC.md — twelve mechanisms + ONE GATE
│   │   │    │    (TIV-freeness of χ₋₂, conductor 8, decided in the [T-enum] base;
│   │   │    │     Ext-bookkeeping delivered S109 — panel/coordinate/Bockstein)
│   │   │    └─ OPEN remainder [C]: (V) verification pass S083–S110 + member scope
│   │   │         (dictionary written S110: dark operator = perturbed sampler
│   │   │          coboundary; coker = TIV ladder; flip = a transposition)
│   │   ├─ THE UNIFORM BOUND (per-line → all lines) ............. OPEN (O2)
│   │   │    (THE_PROOF §11.3 target (B), section-free; = CHAIN_PAPER 69's lossy
│   │   │     wide-stratum spread; K6's image data is the evidence base)
│   │   └─ TIV / CLEANNESS at the named prime ................... OPEN (O3)
│   │        (= CHAIN K3 = CHAIN_PAPER "THE CERTIFICATE" = THE_PROOF §11.1 dichotomy;
│   │         finite per instance; no averaging over primes (C5); BKZ-decidability fenced)
│   └─ THE MENU (a*(ρ) per row) ................................. OPEN (O5)
│        ρ=1/16 defect (a* = 2049 — rate-independence fails below ⅛, ASSESSMENT);
│        ρ=½ field-size hypothesis (log₂|𝔽| ≥ 255.893); intermediate-rung attacks below ½
│
└─ LIST CHALLENGE ............................ follows MCA (R536 [P]) except:
    │   [X] 2026-10-20 (§174): "follows MCA one rung later" fails at 8193 (the two-term bracket does not transfer);
    │       counting attacks rung ≤ 4113; safe at a ⟸ RS[n/2−1] CA-safe at a+1; answer rung ∈ [4114, 8192], [C] 4114
    │   [X] of the line above (§175): product words attack the list through 8191 (every rate: a*_MCA − 2);
    │       R536 stands; list answer = a*_MCA − 1 given RS[n/2−1] CA-safe at a*_MCA
    ├─ K4 universal half (every word, not only monomials) ....... verify absorbed by
    │     R536 + the census at the Wave-4 gate; else OPEN inside (O6)
    └─ K5/interleaving C^{≡m} ................................... OPEN (O6)  → CLOSED in the prize range (§174(a): projection, ε*²|𝔽| < 1)
          ([GGR11] route pays (b+r choose r)|Λ|^r strictly inside the distance only —
           the attack band sits at the boundary; direct interleaved bound may be needed)
```

## 3. The reconciliation — one gap, three costumes (the Wave-0 ruling)

| ledger | phrasing of the safety gap | ruling |
|---|---|---|
| CHAIN K1 ("Prouhet rigidity": kernel = symmetries; depth bookkeeping of B38's induction) | ℤ-side rigidity | **superseded as the statement** by SAFETY's exit theorem (later, rebuilt chain); K1's proved sub-items (t = 1 B34; t = 2 B39; B40 symplectic/Arf; B42 skeleton) remain **instruments** |
| CHAIN_PAPER item 68 "forcing" + 68c residue (antipodally-balanced j/(j+1) count differences ⟹ rotation) | ℤ-side rigidity | **superseded** likewise; CHAIN_PAPER itself retires the forcing/binding formulation; 68c's cap `v_𝔮(ε(x)) ≤ h·log₂w(ε)` stays banked `[P]` (it is the S037 ledger's ancestor) |
| SAFETY §7 / THE_PROTOCOL §9.1: **the exit theorem** | ℤ-side rigidity | **OPERATIVE = (O1)** |
| CHAIN K6 (fibre/image law; "budget cannot close on K1 alone") | budget side | evidence base for (O2); measured collapse factors are the answer key |
| CHAIN_PAPER 69 "THE CENSUS — lossy wide-stratum spread ≤ poly(n)·level-down image; ~60 bits headroom" | budget side | **the quantitative target form of (O2)** |
| THE_PROOF §11.3 "(B) section-free uniform bound" (extremality retracted R527) | budget side | **OPERATIVE = (O2)**, attacked in the lossy form |
| K3 / THE CERTIFICATE / §11.1 dichotomy | per-prime | **one object = (O3)** |

Key structural fact ratified by the reconciliation (SAFETY §7's rebuilt chain): **(O1) and
(O2) are independent obligations** — the census *count* is load-bearing only on the budget
side; the exit needs no counting; neither implies the other.

**Stale-headline ruling (Wave-0 audit finding):** THE_PROOF's closing line ("the distance, as
of R538: one arithmetic question about one prime, and writing") is **inconsistent with its own
open item 3** — a retracted extremality claim with two unwritten replacements is mathematics,
not writing — and is superseded by SAFETY §7 / THE_PROTOCOL §9. The graph above is the
operative statement of the distance.

## 3½. The four-line chain (the presentation layer — every referee-facing summary starts here)

1. **The grid** `[P; Lean Chain/PartA]`: `δ` enters only through `s = ⌈(1−δ)n⌉`; the challenge
   asks for one integer; a resolution is two adjacent entries of one monotone vector.
2. **The bridge** `[P; Lean Chain/Bridge]`: `rank M(S) ∈ {0, 1}` ⟹ `Bad(L) = image(S ↦ γ_S)`
   — the MCA error **is** the census of certificate values over `|𝔽|`. Every line; no
   smoothness; no prime.
3. **The attack** `[P mod ★]`: the two monomials `(x^{k+m}, x^k)`, `m = a*−1` — CA fails by
   one degree count; `≥ 2^A` distinct certificates.
4. **The safety** `[C]` — in the elementary form and only there: *for every `T ⊆ ℤ/2h` with
   no two elements `h` apart, the triple-sum count is not `h`-periodic (mod 4).*

Three proved, one open; no ring, valuation, fold, family, or protocol appears in any
statement — those are instruments for proving (4), not part of it. *Status of (4) after
S110: reduced to `SAFETY_2ADIC.md`'s twelve-mechanism chain + one gate (TIV-freeness of
the conductor-8 character `χ₋₂`); the Ext-bookkeeping (S109) and the dictionary (S110)
are written; the open remainder is the verification pass and the member-scope
quantifier — see the O1 row.* Paper-phase note: lead the
budget derivation with **B141's census-free accounting** (`a*−1 = n/log₂|𝔽|` — horizon-only
freedom vs one field element per gap condition), the corpus's most elegant asset, currently
buried as a confirmation.

## 4. The canonical open list

| id | statement | owner wave | shape |
|---|---|---|---|
| **O1** | safety(3) over ℤ — the gate — **CLOSED 2026-09-05 in the ℤ-form (O026 §79 at 2-powers, §86 at every `p^a`); the mod-4 form stated in §3½(4) stays `[T-enum]` `h ≤ 16` and is Crystalline's, not the prize's (O026 §81)** | Waves 1–3 | **state after S109** (history: SAFETY §7 + the synthesis chain through THE ONE CHARACTER; the S044–S103 instrument stack is banked there, not here): safety ⟺ ONE operator congruence (`Ψ(E₁) ≢ 2Ψ(G)` mod 4, the no-self-halving law) ⟺ the elementary form — circle closed (S097); the operative chain = **`SAFETY_2ADIC.md`: twelve mechanisms + one gate** — TIV-freeness of **`χ₋₂`** (TIV = the quadratic character of −2 = the antipode coordinate of the sampler splitting; conductor 8; decided in the `[T-enum]` base, transparent above); **Ext-bookkeeping delivered (S109, the Ext ledger)**: the panel theorem (`G² = {a ≡ 1 mod 8}` ⟹ the whole 𝔽₂-extension panel = the three conductor-8 characters — inflation is an identity), the coordinate theorem (`ker(res to ⟨3⟩) = ⟨χ₋₂⟩` — the sampler structurally TIV-blind), the gluing cocycle (`i·χ₋₁`; S094's `C(a,2) ≡ bit₁(a)` is the ladder's glue), the Bockstein (`ker β = ⟨χ₂⟩` = phase rides free; `im β = ⟨β(χ₋₂)⟩` — the kill charges only TIV²; the base boundary = where the Bockstein table changes); **the dictionary written (S110)**: the dark operator = the sampler coboundary + mass perturbation; coker = the TIV ladder; the flip = a transposition (L6 derived); **THE SURGERY ARC (S111–S127, synthesis SYNTHESIS_THE_SURGERY, operative doc SAFETY_2ADIC.md)**: the local frame (the shadow ring is ONE local ring; ruler = its filtration); structure theorems all `[T]` (~175k asserts: dependency lemma, ultrametric, confinement, depth–weight bound with **equality iff coset**, shell-0 exclusion, the line laws, `𝔖 = E₃/2 + W`); 4 corrections owned (S117 window retraction; S120 mirror refuted at h=32 → the block decomposition; S127 inflow bit + gauge scope); measured landscape robust h ≤ 64 (mass quantization `\|S\| ≡ 2 mod 4`; h=16 census = 40 members/4 families; lift law; taxonomy = lifts/packets/coset blocks); the physics (TIV = the topological parity charge; "the bit must shine" = topological protection); **THE BLOCK-SURGERY PROGRAM: lift move CLOSED `[T]` (dark(lift) ⟺ dark(base), zero ledgers) · packet move VERIFIED `[T]` (one degree per octave) · parity-coset move counts-exact `[T]` (coherent charge-line loading, mod-8 inflow, index-flow law)**; **THE MASS ARC (S128–S140, synthesis SYNTHESIS_THE_MASS_LAW)**: **THE MINIMAL-MASS SAFETY THEOREM `[P]` — the first completed infinite stratum: every mass-6 phase member at every conductor is a lift-tower over the enumerated base, hence safe** (mass-6 lift law ∀h: pair-rigidity + σ-filter + the (4,2) parity-clash case tree with the base *derived*; + the lift equivalence); **THE EVEN-BRANCH MASS THEOREM `[P]`** (no phase set has mass ≡ 0 mod 4; multiset case exact; with rung 0: phase masses ≡ 1, 2 mod 4, minimal mass 6 `[P]`) via the Olson ladder + the six-line step symmetry; the odd branch reduced to **the cluster descent** (every odd member folds to one equation; passing clusters are lift-shaped; both maximizer families dead); the CMSvS import + half-depth corollary (`v(m_S) ≤ h/2`); ~~OPEN remainder: the cluster descent~~ **EXECUTED — THE KILL ARC (S142–S153, synthesis SYNTHESIS_THE_TWO_CHARTS, capstone `SAFETY_CHAIN.md`)**: **THE MASS THEOREM `[P]` (S142)** — the cluster descent executed (mono-parity theorem via the cocycle proportionality + the carry equation + lift + base): **every phase set has mass ≡ 2 mod 4, minimal 6 — mass quantization CLOSED** (sets exactly); **THE SAFETY CRITERION `[P]` (S144): safety(3) ⟺ (MK) — no mixed-parity member is ever dark** (induction on the conductor via the lift equivalence, base `[T]`; domain: m ≥ 10, m ≡ 2 mod 4, mixed; mass-6 stratum closed); the kill machinery (the kill equation `[P]` S145 — dark = two ring equations at the doubled conductor, `P₁ = m·P₂₂ + c(m) + N^{odd}` closed, `P₀` the last unstructured object; the mismatch + slope lemmas S148; **the parity pincer S152 = SAFETY §2's node system read at the kill digit** — (MK) as an induction on the minority count `n₁`; the section-word lemma `v(d) = n−1` exact + the `e₁`-law S151–S152); **kills: `n₁ = 1` dead `[P]`; branch A re-killed by a 3-line valuation (alternative certificate — SAFETY §5½ had it closed `[T]` already)**; corrections owned ×3 (S148's half-turn law promoted-without-probe, refuted S150 by the program's own eigen-equation — the classification it produced = branch A, banked; the coverage-table fence now standing); **the reconciliation (S153): (MK) and SAFETY §7's first-fold exit (`fold(F) ∉ L₁`, `[M]` 700+2016) are two charts of the completeness link**; leverage wired in (`e₁ ∣ e₃`, the engine lemma, the odd-kernel law, the affine system, the fiber/kernel-window bookkeeping). **OPEN remainder `[C]`, in order: `n₁ = 2` (via `e₁ ∣ e₃` + level-2 completeness) · the reconciliation theorem ((MK) ⟺ first-fold exit) · THE CONSOLIDATED MACHINE PASS (S138 + S142–S152 queues + SAFETY §8 backlog — gates several `[P]`s) · the bottom-576 Kummer front (mass-theorem-pruned) · `n₁ ≥ 3` · higher-mass connectivity · sum rule · P5 · scope** |
| **O2** | section-free uniform bound, lossy wide-stratum form — **closed form (O026 §109): `\max_ℓ\#\{T : V_T·(F_1+γF_2) \text{ has an } a\text{-gap at } [t,t+a−1]\}/⟨\text{fibre}⟩ ≤ 2^A` over all lines; the coordinate line is the staircase; two-term lines do not beat it at `(16,8,3),(16,8,4)`, (a three-term census `5` at `p = 97` was a modular accident, retracted in O026 §112: over `ℂ` and at large `p` the coordinate line's integral `4` stands); **every line's census = integral census + modular residue, the residue `≈ 1` per line at the answer rung (B141), so O2 = (S₂ᶻ) integral lines + (S₂ᵖ) per-line record-window equidistribution mod `p` (§112)**; the fold sends a line to a conic (§110); **the statement to prove is a kernel descent with halving windows followed by Bézout at the base, `|\mathrm{Bad}| ≤ 2^{s^*}·3^L ≤ 2^{A−13.5}` (§111)**; **the two-term lines (§115) are pierced by every coset union of `μ_M` with one sign condition and have census `3^{n/2M}/(n/M)`, the coordinate staircase one bracket up: the remark above that they "do not beat it" is `[X]` beyond `n = 16`; at the menu they attack rung `8192`, so O2 is false at `a^* = 4097` and open at `a^* = 8193`**; **the periodic side is closed (§116): the lines pierced by every `μ_M`-periodic set form a `(2M+1−a)`-dimensional space, empty beyond rung `2M`, with the two-term line its only census-bearing direction, and the Galois-shell theorem makes the staircase exact; ground truth at `(16, 8, 4)` over `𝔽_{17}`: the periodic family is extremal among all lines. What remains is (O2ℤ) the gap principle off periodic sets and (O2𝔭) the per-line residue**; **(O2ℤ) stated as one conjecture (§117): an `(a−1)`-gap in `E_T E_D` forces `T ⊎ D` periodic of order `≥ 2^{⌈\log_2 a⌉−1}` up to a census-free defect — true for `D = ∅` (§99), `D` a coset (§115–116), `D = \{n/2\}` (§117), all `≤ 3`-term ternary lines at `n = 32`, all lines at `(16,8,4)/𝔽_{17}`; the reciprocal lines impose only `⌈(a−1)/2⌉` conditions and sit one bracket down; ground truth for every line at conductor 16 over `𝔽_{97}`, `𝔽_{113}` at rates ½ and ¼ (§118): the periodic family is extremal, the residue ≤ 3; the terminal family is binomial (`2^{0.52N}`, §120) and the gap theorem splits into the decimation lemma and the terminal price bound; **in closed form (§121): piercing is a linear recurrence of the line's sequence, the annihilators are a two-generated module because the window is shorter than `2t`, and O2 is (SPLIT) — count the completely split members of a two-generated module with trivial gcd; **the prize's pairs are pencils (§123): free-row pencils realize every pierced set as a distinct bad `γ`, so the census is the family size `C(N, r)` with no fibre, the margin at `a^* = 8193` is 3.8 bits, and the safety half is: the pierced sets of any pencil number at most the largest periodic-plus-defect class, exactly; **pencils on a class are classified (§124): census `C(N,r)` below the bracket edge, ternary at it, 1 beyond — the attack at 8192 is necessarily ternary, and safety at 8193 is (S1): every pencil's pierced family lies in `≤ 14` classes; **the even/odd descent (§125) is exact mod `p`, so the field content of the coordinate line is the level-wise TIV conjunction and (S1) is field-independent**; still open** | Wave 4 | counting with ~60 bits headroom; pushdown/stratum machinery |
| **O3** | cleanness/TIV at the named prime — **identified (O026 §113): `1 + \#\mathrm{TIV} = (3^L + 2L\,\mathrm{Tr}_{K/ℚ}(u_0))/p` with `u_0 = ζ^{−Σx}σ_3(η)/η` a unit of the Gauss-period field; characterized 2026-09-05 (O026 §§104, 108): weight `≤ 15` certified; the rest = exact enumeration at radius² 64 in rank 128, `≈ 2^{84}` nodes; TIV count a theorem in the dense regime (§§101–102)** | Wave 5 | finite per prime; dichotomy + computation; structured-instance fence; **= the split-prime face of `χ₋₂`** (S104; SAFETY_2ADIC §4: Goldilocks `≡ 1 mod 8` splits the field of the free bit — ramified gauge = safety, split certificate = O3; the certificate is unchanged as a computation) | **Cost reconciled (§120): the corpus's one-BKZ-run decision is a search (a witness is found from `β ≈ 100`), certified absence is `2^{68}`–`2^{84}` enumeration nodes.** **Located exactly (§125): the mod-`p` content of the coordinate line's safety at rung `a` is one ternary-vector statement per level `k < ⌈\log_2 a⌉` — no ternary vector in the intersection of `⌊a/2^{k+1}⌋` conjugate primes at conductor `n/2^k` — all of density `0.79` and weight floor `16`; O3 is the last level, the least clean (`2^{−52}` expected) and the only computable one; the higher levels are unlisted and heuristically vacuous (`2^{−104}` and beyond).**
| **O4** | ★ distinctness at the named prime — at BLS12-381 `r` not elementary (no integer `< 2^{191}` of order 256, O026 §107) | Wave 5 | instant per menu prime (Goldilocks: `r = 8`-family); else N₂-certificate |
| **O5** | the menu (a*(ρ) rows; ρ=1/16 fix; ρ=½ hypothesis; intermediate rungs) | Wave 5 | bookkeeping + attack instantiations |
| **O6** | list side: interleaving (K5) [+ K4 absorption check] — **CLOSED in the prize range 2026-10-20 (round note §174(a)): `|Λ(C^{≡m},δ)| ≤ ε^*|𝔽| ⟺ |Λ(C,δ)| ≤ ε^*|𝔽|` for every `m` when `ε^{*2}|𝔽| < 1`; the m = 1 list itself is reopened (§174(e)): counting attacks it at rung `≤ 4113`, safety at `4114`–`8191` is its own problem** `[X]` §175: the m = 1 list is attacked through `8191` by product words and follows MCA one rung later; its safety is CA safety of `RS[n/2−1]` | Wave 5 | write-out + one verification gate |

### Scoreboard note (NS1002 §§21–25, 2026-09-06) — **block rigidity in the affine branch is proved at the prize**

The census-bearing block families of the safety half (NS1001 §15(b)) are the fibre families of a degree-`M` rational map
`ρ` on the polygon. NS1001 §20 split them into the **affine branch** (block products pairwise distinct) and the **first
branch** (all equal) and reduced the affine branch to "`s ≠ 1` at every level of the fold tower", open for `M ≥ 4` and
resting on Poonen–Rubinstein at `M = 2`. NS1002 §24 closes the affine branch outright:

> the Galois dilation `σ_a` of `ℚ(ζ_n)` carries the pencil of the blocks to the pencil of the dilated blocks, and since the
> fibre values `ω_j = e_M(B_j)` are **roots of unity** it intertwines with the `a`-th power map: `ρ_a(x^a) = ρ(x)^a` on the
> blocks. Clearing denominators gives a polynomial of degree `≤ 2a\,\deg G` vanishing at `rM` points, so for every odd
> `a ≤ r/2` it vanishes identically: **`G(X)^a = σ_a(G)(X^a)`**, whence `a \mid \deg G` and `G ∈ ℂ[X^a]`. With
> `\mathrm{lcm}\{3,5,7,11,13\} = 15015 > M − 1` and `r ≥ 26` this forces `\deg G = 0`: **every block is a coset of `μ_M`.**

At the prize (`n = 2^{20}`, `M = 2^{13}`; the census-bearing family uses `r = 63` of the `N = 128` fibres, and `r ≥ 26` is all that is needed) the hypotheses hold with room, so **O2's block-rigidity link is proved
in the affine branch**, with no fold tower, no `2`-adic input and no external citation. What remains of block rigidity is
the **first branch** (conjecture (FB3): three equal-product blocks are dihedral orbits — exhaustively true at
`(16,2),(16,4),(32,2),(32,4)`), and then **propagation** (NS1001 §14(e)) from block rigidity to the census bound, plus
`(E2)`'s effectivity and `(E4)`. The prize is not proved.

### Scoreboard note (NS1003 §43, 2026-09-07) — sparsity is a sufficient condition of vanishing density

The butterfly equation `C_i = Σ_{r∈R_i}ξ^{⌊⟨r⟩/D⌋}∏_ce_{r_c}(V_c)` has, by induction on the conductor, **only nonzero
terms**: every part is fold-injective one conductor down, so every admissible product is a unit multiple of a nonzero
element of the domain `ℤ[ξ]`. Hence a **singleton fibre** contradicts `e_j(T) = 0` outright, and a **two-element
fibre** is verbatim O026 §79's two-term relation. Depth `1` gives the closed form `|R| = \min(j,|S|,|U|,|T|−j) + 1`,
so **safety(`1`), safety(`2`) and their duals follow with no analysis at all**, `\min(|S|,|U|) ≥ 3` holds for every `j`
(not just `j = 4`), and §41(a)'s "the `§79` template needs a `3`-half" is arithmetic on compositions. Maximal depth is
the mod-`2` shadow (every fibre even), recovering NS1002 §28(b). The fibre-size multiset is an exact affine invariant,
so the dilation orbit is a closed direction. **But the criterion's reach decays with the conductor** — `100%` of
`(T,j)` pairs at `n = 16`, `96.8%` at `n = 32`, `54.8%` at `n = 64`, with an explicit witness
(`T = \{0,…,5\} ⊂ ℤ/16`, `j = 3`) that no depth and no affine position makes sparse. So the keystone is **not** a
counting statement; §42(g)'s reading is retracted, and what is left is the fibre-`≥ 3` regime, where only the
cancellation faces (§29 ramified, §32 archimedean) can work — on §42(e)'s inversion read as an identity. The prize is
not proved.

### Scoreboard note (NS1003 §§37–42, 2026-09-07) — safety(`j`) is a termination problem, not an existence problem

The smooth domain's own recursion is the **radix-`2^d` split**, not the squaring fold: `E_T(X) = ∏_{c<2^d}E_{V_c}(ζ^cX)`
with `V_c = \{(t−c)/2^d : t ≡ c\}`, mass conserved *exactly* and every part fold-injective. Reading `e_j(T) = 0` in the
`ℚ(ξ)`-basis `1,ζ,…,ζ^{2^d−1}` gives `2^d` equations one `d`-fold conductor down, and the **index lemma** — the pure
term `e_j(V_c)` lands in `C_{jc\bmod 2^d}` — puts *every* index-`j` record in `C_0` as soon as `2^d \mid j`. That is the
exact obstruction §41(d) named at depth `1`, gone at depth `\log_2 j`. The remaining `2^d−1` equations are a
`ξ^{−1}`-twisted **Hankel** system whose **symbol is the record itself** (`S(ζ) = e_1(T)`, the other symbols its twists
by the characters of `ℤ/2^d`), and every symbol is nonzero for a fold-injective set. So the system is **invertible**:
`e_j(T) = 0` *determines* the parts' `e_{j−1}` rather than obstructing them. **The vanishing is transported, never
destroyed** — which rules out, for the whole campaign, any proof of safety(`j`) by exhibiting an inconsistency at one
level. What is left is a **descent with a monovariant**, and the mass is the only quantity the butterfly conserves. New
kills this round: `j = 3` closed outright (§39, O026 §79 transfers verbatim); `e_4(T) = 0 ⟹ |T| ≤ 57`, `26` masses
(§40); the split `(3,6)` (§41); and a primitive fold-injective zero of `e_4` of mass `≥ 4` meets **at least three of the
four classes mod `4`** (§42). The keystone `(KS)` is now a single sentence: the `σ_3`-semilinear butterfly system must
pin `N_V = e_1(V)\overline{e_1(V)}` for some part, whereupon `\mathrm{mean}_cσ_c(N_V) = |V|` collapses it. The prize is
not proved.

### Scoreboard note (NS1003 §§34–35 + THE_COMPLETE_CHAIN.md, 2026-09-07)

`THE_COMPLETE_CHAIN.md` states the prize as **one parametric theorem with exactly two open hypotheses**: `(K1)`, O026
§99 (Chebotarev moved to prime-power order), and `(K2)`, dissociativity of `μ_{n/M}` in `𝔽_p`. Everything else is proved
here. New this round: a gap has four count-free forms (Wronskian / Prony / Hankel / two-block squeeze), and the squeeze
shows **the safety keystone and block rigidity are the same equation** — `T` is one full fibre of `X^{k−g}G^*/G`. The
extremal case is a full `μ_k`-coset in two lines. The elementary Prony rigidity closes at `L ≥ k−2g`; the mirror forces
`L ≤ k−2g−1`: **the subgroup families saturate it by exactly one**, which is why the keystone is hard. The prize is not
proved.

### Scoreboard note (NS1003 §§32–33, 2026-09-07)

Two faces of a record. **Archimedean** (§32): `Σ_{u∈(ℤ/n)^×}|σ_u(e_j)|^2 = \tfrac n2(R_j−R'_j)`, so O026 §99 is exactly
`R_j > R'_j`; safety(`2`) follows in five lines at every conductor and settles precisely the ties the ramified ladder of
§29 leaves. **Ramified** (§33): collinear locators make the blocks *equipotential sets* of `D(B,t) = Σ_s2^{v_2(s−t)}`.
And the first branch folds — `s' ≥ 2` forces zero block sums, hence antipodal closure — so **(FB3) under (TIL) is exactly
`s' ≠ 1`**, the mirror of the affine branch's `s ≠ 1`: both branches of block rigidity are now the one statement
`ord_0 ρ̃ ≠ 1`. O026 §99 remains open at the middle coefficients `j ≈ k/2`. The prize is not proved.

### Scoreboard note (NS1003 §31, 2026-09-07) — the answer point for all four rates

The two-term line's certificate is a **subset sum of roots of unity** (`e_M(T) = ∓e_1(Ŷ)` for a `μ_M`-coset union), so
every census is a distinct-subset-sums count, evaluated exactly by Lam–Leung as `3^{N/2}` (size-restricted:
`Σ_{u≥d,u≡d(2)}C(h,u)2^{h−u}`). The attack at rung `8192` therefore needs no enumeration, and the answer point is
closed form. At `n = 2^{20}`, `ε* = 2^{−128}`, `|𝔽| = r_BLS12-381`:

| rate | last attacked rung | `a*` | `δ*` | Johnson |
|---|---|---|---|---|
| `1/2` | 8192 | 8193 | **0.4921865** | 0.2929 |
| `1/4` | 8192 | 8193 | **0.7421865** | 0.5000 |
| `1/8` | 8192 | 8193 | **0.8671865** | 0.6464 |
| `1/16` | 4096 | 4097 | **0.9335928** | 0.7500 |

The `1/2` row reproduces this scoreboard's answer point; the other three are new (the prize asks for all four rates).
These are the **attack** side — they upper-bound `δ*`; equality needs the safety half. The chain now reads `(S)`
(structure of the pierced family) `+ (C)` (count of distinct certificates), over `ℚ̄` and over `𝔽_p`; the named prime
enters only through `(C𝔭)`. The prize is not proved.

### Scoreboard note (NS1003 §§29–30, 2026-09-07)

O026 §126(d)'s `(S1-rec)` needed an **upper bound on the defect**; NS1003 §30 proves it. A gap of length `L` in
`E_T = ∏(1+ζ^sX)` forces `L` consecutive non-submasks of `|T|` (NS1002 §28(b) + Lucas), so `L ≤ maxrun(|T|)`, and the
base-`M` recursion gives **defect + gap ≤ period − 1** (`q + L ≤ M − 1` for `|T|/M` a Mersenne number), sharp with
exactly the extremal families §27(c) measured. At the prize's rung `a = 8193` this forces the period up to `2^{14}` and
the defect down to `≤ 8191`. **So `(O2ℤ)` now has one of its three pieces proved**; the other two are O026 §99
(non-lacunarity) and (TOE). NS1003 §29 supplies the tool — the `𝔭`-adic Newton polygon of a record is the `2`-adic
distance profile of `T` — and also a negative result to respect: the reduction mod `2` of a record is strictly weaker
than the record, so §99 cannot be proved by a mod-`2` argument. Block rigidity is unchanged: affine branch proved
(NS1002 §24), first branch (FB3) open. The prize is not proved.

## 5. Non-blocking verification backlog ([D] → [T] chores)

SAFETY §8 remaining after the S035 sweep: items 2–4 (**discharged S039** — `Ψ_j` canonical =
leave-one-out for `j = 3,5,7,9`; splitting form; contraction + gain, see
`experiments/s039_psi_asserts.py`), 5 (middle-band convention), 6 (`λ_O` identity), 8
(multiset carry-tree bookkeeping), 9 (L3 folded values), 14's derivation half (Lucas `L_j`,
Kummer `fold^j(Q)` — owned by Wave 1). THE_PROTOCOL §9.2's stack: discharged by S035/S039
except as mirrored above. Pre-submission chores (paper phase, out of campaign scope):
ACTION_ITEMS A13, B21, B41, B99, C4.

## 5½. The compass, and the named joint

The corpus's own `[T]`-marked structural facts (SAFETY §2½.5/6/8) fix what any (O1) proof must
look like: zero entropy ⟹ **the proof must be an enumeration**; identities pin but never
refute; the digit ladder is exact but circular — **one inequality must be injected from
outside** the identity calculus. The campaign's instruments are graded by that compass: the
ledger/shallow-point/clustering results (S037–S038) *are* outside inequalities (they consume
the support's ruler profile); so is any counting statement.

~~**The named unexploited joint**~~ **KILLED (S041 audit, findings A–C)**: "kernel window"
names two objects (R625's address-class window vs S035's `dim ker A`); R625's theorem is
proved only on the classified menu — using it for completeness is circular; and
`Ψ(V_S) = im(A)` identically (verified, all 700), so the Ψ frame was renamed, not removed.
**Replaced by the one-fold target (S041)**: every member measured exits at the FIRST fold —
the central statement is now `fold(F) ∉ im A_{h/2}(πS)` on phase members, with the image in
closed form (S040's profile table) and the 16/64/576 spectrum reinterpreted as persistence
depth. Survivors of the audit's redirect route: the shallow-point confinement (a)–(b) and
GAP 1's row-realization repair; its (c)–(f) tail was refuted by membership checks (S041 —
four size-coincidences killed in one round). New named target: prove `|ker ψ| = 2^{3κ−4}`
(the spine-count mechanism; graded ruler cascade = S040's Lucas machinery).

## 6. Fences (campaign-wide)

No identity-rearrangement-only argument can close (O1) (S036 degeneration + the consistency
theorem). No averaging over primes for (O3) (C5). The [LO85]/BKZ decidability claim is
average-case — structured instances fenced (THE_PROOF §11.1). Poisson/volume heuristics are
locally meaningless at toy scale (B137 calibration fence). Never cite rs-mca or the
circulant-Hadamard genre as support. The SPHINCS⁺ miscounted-quantifier precedent guards
every "done". LANDING's fates table: the conjectures this prize lives under were refuted in
their strong forms — the two-sided answer is the only citable form.

**Safety(3) is proved (ℤ-form, 2026-09-05); the prize is not proved.** This graph says exactly what remains:
O2 the counting (untouched), O3 one named computation of cost `2^{84}` (or a merit-factor theorem), O4–O6 finite or
bookkeeping. *(Superseded text, kept for the record: O1 reduced to verification + scope (`SAFETY_2ADIC.md`; bookkeeping
S109, dictionary S110) — closed by O026 §§79/86.)*
