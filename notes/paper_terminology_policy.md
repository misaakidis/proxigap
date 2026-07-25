# Paper terminology policy: standard-language grounding + the translation table

*2026-07-22, standard-language / literature-grounding agent. For the paper in preparation,
working title "Cyclotomic rigidity and arithmetic self-averaging: worst-case list decoding of
Reed–Solomon codes on smooth domains." This note is the single authority reconciling the two
existing in-repo naming systems (`map_680.md` §Terminology policy for the coding/proof-systems
side; `CANON.md` for the arithmetic-self-averaging narrative) with the STANDARD term of the
field that owns each concept.*

**The user-mandated rule (verbatim charge):** do not reinvent terms — every concept uses the
standard term of the field that owns it; any concept with NO standard term is **FLAGGED** for the
user to decide (2–3 candidate names), never coined silently. "Arithmetic self-averaging" is a
user-approved coinage and stays.

**Tag key.** [VERIFIED at source] = confirmed this session against the cited paper/abstract;
[VERIFIED, corpus] = re-used from an existing corpus source-audit (not re-fetched); [STANDARD,
textbook] = uncontested textbook usage, not separately fetched; [RECALLED] = from training, not
re-verified this session. Verdicts: **KEEP** (term already standard) / **TRANSLATE** (a standard
term exists — use it) / **FLAG** (no standard term — user decides).

---

## 0. HEADLINE FOR THE USER — read this first

1. **The title's own word "Cyclotomic rigidity" is a FLAG, and a hard one.** "Cyclotomic
   rigidity" is an **established technical term in anabelian geometry** — Mochizuki's *cyclotomic
   rigidity isomorphism* Λ(M) ≃ Λ(G_F), central to mono-anabelian reconstruction and IUT
   [VERIFIED at source: RIMS-1973; IUT III; Yamashita's abc exposition]. Using it for our
   phenomenon (vanishing sums of roots of unity are Galois-classified in char 0, and complete
   splitting destroys that classification) collides head-on with a prominent existing meaning, and
   it is a **second coinage** on top of "arithmetic self-averaging" — which `CANON.md` §5 ruled
   out ("the paper coins exactly ONE term"). Candidates in §5 below.
2. **The field owns a precise, citable name for our char-0 phenomenon already:** *vanishing sums
   of roots of unity* (Mann 1965; Conway–Jones 1976; Lam–Leung 2000), and the mod-𝔭 collapse is
   *sums of roots of unity vanishing modulo a prime* (Dvornicich–Zannier; the Archiv der Math
   line). We do not need to coin anything for it.
3. **Adopt 680 vocabulary wholesale on the proof-systems side** — confirmed (§2b). No coinage
   there survives audit as necessary.
4. **Six repo-internal objects have NO standard term and are FLAGGED** (§5): block-free stratum,
   seed / seed formula, sporadic/accident, core-invisibility, the condensate/gas pair (as *names*),
   and the title word. Everything else either KEEPs (already standard) or TRANSLATEs to a named
   standard.

---

## 1. Which in-repo authority governs what

The repo carries two terminology notes that do not fully agree. They partition cleanly by subject,
and this note ratifies that partition:

| Subject matter | Governing authority | Standard-language anchor |
|---|---|---|
| Proximity gaps, CA/MCA, line-decoding, list/MCA challenges, the protocol | **`map_680.md`** (adopt ePrint 2026/680 = ABF notation wholesale) | ABF26 / GG25 / Haböck; §2b |
| The counting object (fibre, syndrome, blocks, Λ_max, list-decoding radius) | coding-theory standard | Charpin coset-weight lineage; MacWilliams–Sloane; §2a |
| The char-0 mechanism, heights, PTE, the prime ensemble | number-theory standard | Conway–Jones / Lam–Leung; Bombieri–Gubler; Borwein; §2c |
| The one conjecture and its disorder framing | **`CANON.md`** (one coinage: arithmetic self-averaging) | quenched/annealed math precedent; §2d |

`CANON.md`'s narrative vocabulary (system/disorder/condensate/gas/accident) is **internal
shorthand**, exactly as `CANON.md` §5 itself already ruled. This note upgrades that ruling to a
row-by-row disposition against the literature.

---

## 2. Standard vocabulary by field (with sources)

### (a) Coding theory

- **List-decoding radius / list size.** Standard: the *list-decoding radius* is the largest
  relative agreement (or error) radius at which every Hamming ball contains at most `L` codewords;
  `L` is the *list size*. 680 writes the list `Λ(𝒞, δ, f)` and its size `|Λ|`. The *generalized
  Singleton bound* ρ ≤ (L/(L+1))(1−R) (Shangguan–Tamo; SIAM J. Comput. "Generalized Singleton
  Bound and List-Decoding RS Beyond the Johnson Radius") is the capacity target; Roth's
  *higher-order MDS* / `LD-MDS` is the equivalent code property [VERIFIED at source].
  **List-decoding capacity** δ_LDC = H_q⁻¹(1−ρ); **Johnson radius** J = 1−√ρ; **Guruswami–Sudan**
  is the algorithmic bound that caps at Johnson [VERIFIED, corpus: `audit_refs_listdecoding.md`,
  README].
- **Coset weight distribution.** The standard home of our fibre object. Charpin, "Weight
  distributions of cosets of two-error-correcting binary BCH codes" (IEEE-IT 40, 1994);
  Charpin–Zinoviev, "On coset weight distributions of the 3-error-correcting BCH codes" (SIAM J.
  Discrete Math. 10, 1997); Charpin, "Open problems on cyclic codes," *Handbook of Coding Theory*
  I (Pless–Huffman, eds.), 1998; Zinoviev–Helleseth–Charpin on weight-4 cosets [VERIFIED at
  source]. Our `Λ_max(m,w)` = max over syndromes `z` of the number of weight-`m` words in the
  coset of syndrome `z` — a **coset weight-distribution maximum**. Also directly relevant:
  "Distance Distribution to Received Words in Reed–Solomon Codes" (arXiv:1806.00152).
- **BCH defining set / consecutive roots** = our "window." Standard: a BCH code of designed
  distance δ has generator with δ−1 *consecutive roots* β^b,…,β^{b+δ−2}; the **defining set** is
  the union of the corresponding cyclotomic cosets; *narrow-sense* means b=1 [VERIFIED at source].
  Our `{g^0,…,g^w}` is exactly a narrow-sense run of consecutive roots; "window" = **defining set**.
  ⚠ collision guard below on "cyclotomic coset."
- **Deep holes.** Standard term for a received word at maximal distance from the code; the
  `1/(x−a)` evaluation is the canonical deep hole [VERIFIED, corpus: `crites_stewart.md` §3].
- **Zero-error list recovery.** Standard: the ρ=0 list-recovery regime; Guruswami–Rudra's
  R ≤ 1/ℓ impossibility and the ℓ^{Ω(1/ε)} exponential lower bounds live here — **vacuous at
  ℓ=1**, which is our regime [VERIFIED at source; VERIFIED, corpus: `condenser_lower_bound_verdict.md`].
- **Syndrome / error-locator polynomial.** Both textbook-standard (MacWilliams–Sloane): the
  syndrome is `H·rᵀ`; for RS/BCH the syndromes are the power sums `S_j = Σ_{i∈M} α_i^j`; the
  *error-locator polynomial* σ(X) = ∏_{i}(X − α_i) has roots at the support [STANDARD, textbook].

### (b) Proof systems — 680 is canonical; adopt wholesale (CONFIRMED)

The paper **should adopt 680 notation wholesale** here. Confirmed terms, all KEEP:
*proximity gaps*, *correlated agreement (CA)*, *mutual correlated agreement (MCA)*, *smooth
evaluation domain*, *line-decodable (δ,α,β)* (680 Def. 4.21 = GG25 Def. 3.1), *agreement set S*
(CA/MCA `(S,δ)`-close), *ε_pg ≤ ε_ca ≤ ε_mca* (680 Fact 4.5), *interleaving / IRS* (680 Def. 2.13).
The two boxed grand challenges keep 680's names: the **list-decoding (LIST) grand challenge** and
the **mutual-correlated-agreement (MCA) grand challenge** [VERIFIED, corpus: `map_680.md`, README,
`CHALLENGES_IN_IT_TERMS.md`]. No repo-local proof-systems coinage (ε_ll, "pencil," "certification
game," "rung," "floor/cliff/minting," "two-fluid") survives as necessary — all already retired in
`map_680.md`.

### (c) Number theory

- **Vanishing sums of roots of unity** — the standard name for our root (the char-0 collision
  equation Σ_A ζ^{ij} = Σ_B ζ^{ij}). Mann, "On linear relations between roots of unity"
  (Mathematika, 1965); Conway–Jones, "Trigonometric diophantine equations (on vanishing sums of
  roots of unity)" (Acta Arith. 30, 1976); Lam–Leung, "On vanishing sums of roots of unity"
  (J. Algebra, 2000; arXiv:math/9511209) [VERIFIED at source].
  - **"minimal vanishing sums."** The field's word is **primitive**: a vanishing sum is *primitive*
    if no proper subsum vanishes [VERIFIED at source]. Use "primitive vanishing sum," not
    "minimal." Statement forms: Conway–Jones give the classification as an inequality in (#roots,
    common order); Lam–Leung's **weight set** `W(m) = ℕp_1+…+ℕp_r`, with **Cor. 5.6:** for a
    2-power `m`, `W(2^v)=2ℕ` (every vanishing sum has even weight). The stronger *structural*
    fact we use (a 2-power 0/1 vanishing sum is a disjoint union of antipodal pairs `{ζ^j,−ζ^j}`)
    is **NOT** in Lam–Leung — it is a 4-line Φ_{2^v}=X^{n/2}+1 argument; cite it inline, not to
    Lam–Leung [VERIFIED, corpus: `audit_refs_listdecoding.md` §2].
  - **mod-𝔭 form.** "Sums of roots of unity vanishing modulo a prime" (Archiv der Math., 2002 line)
    and Dvornicich–Zannier are the standard home of the *reduction* phenomenon. Cite the dichotomy
    as a **pair**: mod-ℓ rigidity via DZ (squarefree level; Conway–Jones-type inequality mod a
    rational prime, per KKPR arXiv:2011.14232) + mod-𝔭 no-rigidity via Voloch / Derksen–Masser
    [VERIFIED, corpus: `condenser_lower_bound_verdict.md` §5].
- **Completely split primes / decomposition group.** Textbook algebraic number theory (Neukirch):
  `n | p−1` ⟺ Φ_n splits completely mod p ⟺ p *splits completely* (equivalently *totally split*)
  in ℚ(ζ_n) ⟺ the *decomposition group* is trivial ⟺ Frobenius acts trivially on μ_n. All standard;
  KEEP verbatim [STANDARD, textbook; used correctly in `THE_ROOT.md` §1.1].
- **Heights / Mahler measure.** Standard conventions (Bombieri–Gubler *Heights in Diophantine
  Geometry*; Everest–Ward): *Mahler measure* `M(f)`, `M(f) ≤ ‖f‖_2`, `M(Φ)=1` for cyclotomics;
  *Weil height*; the *resultant* `Res(Φ_n, f)` as a rational integer with `v_p = v_𝔭` at a split
  prime. Corpus uses all of these correctly [VERIFIED, corpus: `heights_and_the_window.md` §7
  audit]. KEEP.
- **Prouhet–Tarry–Escott (PTE).** Standard terms confirmed: for two multisets equal in power sums
  1..k, **k is the degree and n the size**; a solution is **ideal** when size = degree + 1 (the
  minimal solutions; Borwein–Ingalls 1994; Borwein–Lisoněk–Percival) [VERIFIED at source:
  arXiv:2304.11254; MDPI review; MathWorld]. Our collision `(M,M')` on μ_n is a **cyclotomic /
  roots-of-unity PTE** — the object has no established name (§5). The Borwein–Ingalls *constant*
  `K_n` (ideal-solution resultant) is the classical analogue of our `Res(Φ_n, f_D)`.
- **Erdős–Szekeres / pure products.** Standard: the *pure product* ∏(1−z^{s_j}) and its sup-norm;
  Erdős–Szekeres 1959 and the recent improvement (arXiv:2509.14182) are the archimedean *lower*
  bounds [VERIFIED, corpus: `pte_bridge_and_pure_products.md`]. Our condensate = a pure product of
  binomials; cite E–S/Belov–Konyagin for the sup-norm functional.
- **Wieferich phrasing.** Standard: `p` is a *Wieferich prime (to base a)* if a^{p−1} ≡ 1 (mod p²),
  else *non-Wieferich*; Silverman's abc-conditional lower bound gives ≥ c·log x non-Wieferich
  primes ≤ x [VERIFIED at source]. Our "Wieferich-class evidence" = the analogy that abc/heights
  turns a would-be conjectural input into a theorem; state it as an *analogy to the
  Wieferich/non-Wieferich abc-conditional counts*, not as a claim about literal Wieferich primes.

### (d) Probability loans

- **quenched / annealed.** The pair has **genuine mathematics precedent** and may be used without a
  physics apology, *provided* it is pinned to a real disorder ensemble (here: the prime `𝔭`).
  [VERIFIED at source] Aimino–Nicol–Vaienti, "Annealed and quenched limit theorems for random
  expanding dynamical systems" (Probab. Theory Relat. Fields, 2015); "quenched vs. annealed
  universality" in random matrix theory; the quenched vs. annealed spectral form factor
  (arXiv:2509.14406); the *quenched* Montgomery pair-correlation question for the Hardy Z-function
  (arXiv:2511.18275). [RECALLED, standard] random walk in random environment (Sznitman, Zeitouni,
  Bolthausen) is the cleanest rigorous math home for the pair. **Precedent is solid; keep the pair.**
  Note: `map_680.md` still lists "quenched/annealed" as *retired as primary jargon on the
  proof-systems side* — that ruling stands for the CA/MCA prose; the pair is admissible in the
  self-averaging section, where the ensemble is real.
- **self-averaging.** The standard (physics / disordered-systems) definition: a quantity `X` is
  *self-averaging* if its relative variance `R_X = Var(X)/E[X]² → 0`; *strongly* (∼N⁻¹) /
  *weakly* (∼N^{p}, p<1) / *non*-self-averaging (∼const) [VERIFIED at source: Wikipedia
  "Self-averaging"; Aharony–Harris lineage]. **Precedent as a *named* concept in a pure-math paper
  is thin:** the closest are (i) RMT "quenched vs. annealed universality," (ii) the
  Keating–Snaith / RMT-moments philosophy that an ensemble average predicts individual L-values
  (but *not* under the name "self-averaging") [VERIFIED at source]. **Report to user:** the
  precedent strengthens quenched/annealed but does *not* supply a pure-math precedent for
  "self-averaging" itself; the coinage "arithmetic self-averaging" is a genuine (approved)
  adaptation. Anchor it to the standard `R_X → 0` definition when first introduced and it needs no
  apology.

---

## 3. THE TRANSLATION TABLE (core deliverable)

corpus term → standard term → source → verdict. Rows ordered as charged.

| # | corpus term | standard term (use this) | field / source | verdict |
|---|---|---|---|---|
| 1 | **condensate** (Λ₀) | *the structured (symmetry-forced, exactly enumerated) part*; the coset-exchange codewords; notation `Λ₀` | coding: "structured sublist" (KKH App. C style); NT: pure product of binomials | **TRANSLATE** for prose; `Λ₀` KEEP as notation. Name "condensate" → **FLAG** (§5) |
| 2 | **gas** | *the exceptional (residual) part*; the generic remainder | coding: "generic remainder" (`map_680.md`) | **TRANSLATE**. Name "gas" → **FLAG** (§5, paired with condensate) |
| 3 | **blocks** | *cosets of μ_{d₀}* / *root sets of the binomial factors X^{d₀}−c of X^n−1* | coding/NT, standard (subgroup cosets) | **TRANSLATE**. ⚠ do NOT call these "cyclotomic cosets" — that standard term means q-Frobenius orbits {s,sq,…} in the BCH defining set, a different object |
| 4 | **block-free stratum** | *(no standard term)* — configurations whose locator σ_M has no binomial factor X^{d₀}−c | repo-specific; nearest: "coset-free" / "no full subgroup-coset" | **FLAG** (§5) |
| 5 | **window** | *(BCH) defining set* / *run of consecutive roots {g^1,…,g^w}* / *consecutive power-sum constraints* | coding, BCH standard [VERIFIED at source] | **TRANSLATE** → "defining set" (narrow-sense consecutive roots) |
| 6 | **seed formula** / **seed** | *(no standard term)* for "seed"; the formula is the coset-weight generating identity | repo-specific; "seed" collides with the extractor *seed* (MCA γ) | **FLAG** (§5) |
| 7 | **sporadic / accident** | *(no standard term)* — a mod-𝔭 collision with no char-0 (vanishing-sum) explanation | NT-adjacent; "accidental coincidence mod 𝔭" descriptive | **FLAG** (§5) |
| 8 | **fibre** | *fibre of the syndrome map* = *coset of the BCH code C_w* | standard math (preimage) = coding (code coset) | **KEEP** (identify once as a code coset) |
| 9 | **syndrome** | *syndrome* (= the power sums S_1..S_w) | coding, textbook | **KEEP** |
| 10 | **locator** (σ_M) | *error-locator polynomial* σ(X)=∏(X−α_i) | coding, textbook | **TRANSLATE** → "(error-)locator polynomial" |
| 11 | **the fold** | *folding* / *interleaving (IRS)* (680 Def. 2.13); even–odd decimation x↦x² | list-decoding: Folded RS (Guruswami–Rudra); FRI folding; 680 IRS | **KEEP** ("fold/folding" standard). "rung" → "fold level / interleaving" (retired in map_680) |
| 12 | **rigidity** | *rigidity/classification of vanishing sums of roots of unity* (as a described phenomenon) | NT: Mann / Conway–Jones / Lam–Leung [VERIFIED at source] | **TRANSLATE** to the described phenomenon. As a standalone noun / title word → **FLAG** (§5; "cyclotomic rigidity" collides with anabelian usage) |
| 13 | **core-invisibility** | *(no standard term for the name)*; the underlying fact is *vanishing of complete coset power sums* (character orthogonality: Σ_{coset} x^j=0 for 0<j<d₀) | NT/harmonic: orthogonality, standard | **FLAG** the name (§5); the FACT is standard, cite orthogonality |
| 14 | **Λ_max notation** | *worst-case list size* = max over received words of `|Λ(𝒞,δ)|`; = LDR functional of TR25-169 Def. 1.8 | 680 `Λ(𝒞,δ,f)`; TR25-169 `LDR_{𝔽,D,L}` | **KEEP** `Λ_max` as notation; **TRANSLATE** the words to "worst-case list size," define via 680's Λ |
| 15 | **the two grand challenges** | *the list-decoding (LIST) grand challenge* and *the mutual-correlated-agreement (MCA) grand challenge* | 680 (ABF26), boxed challenges | **KEEP** (680-native) |

Supporting rows (frequently used, for completeness):

| corpus term | standard term | verdict |
|---|---|---|
| the pencil | line `ℱ_lines={f_1+γf_2}` (680) | TRANSLATE (already retired) |
| ε_ll (line-annealed) | ε_mca (via line-decoding, 680 Def. 4.21→Thm 4.22) | TRANSLATE (already retired) |
| reserve / floor / cliff | *reserve* ≈ H_2(ρ)/log₂q (KKH necessity Ω(1/log n)) | TRANSLATE → "reserve"; = Crites–Stewart's H_q(ρ)−ρ [VERIFIED, corpus] |
| N_t / cluster count | *collinearity of proximates* / count non-collinear proximates (680/GG25/Haböck) | TRANSLATE |
| critical density ρ=s/√p=1 | *(descriptive)* — no standard name; state as a sentence | KEEP as description (CANON §5) |
| the root / rank collapse | *complete splitting kills the Galois rigidity of the vanishing-sum classification* | TRANSLATE to the sentence; = "the price of FFT-friendliness" |

---

## 4. How each literature informs the work (one paragraph per field)

**Coding theory.** The paper's counting object must be introduced as a **coset weight-distribution
maximum** and positioned in the **Charpin lineage** (Charpin 1994; Charpin–Zinoviev 1997; Charpin
"Open problems on cyclic codes," Handbook 1998; Zinoviev–Helleseth–Charpin): our `Λ_max(m,w)` is
the maximum, over syndromes, of the weight-`m` count in a coset of the split narrow-sense BCH/RS
code with defining set `{g^0,…,g^w}`. Cite MacWilliams–Sloane for the syndrome/locator apparatus
and for **MacWilliams-blindness** (the MDS enumerator depends only on (n,k,q), hence is blind to
the evaluation set — the impossibility that frames why classical enumerator technology cannot see
our answer). Position the list-decoding brackets against **Guruswami–Sudan/Johnson** (lower
envelope, caps at 1−√ρ) and the **generalized Singleton / list-decoding capacity** line
(Shangguan–Tamo; Brakensiek–Gopi–Makam STOC 2023 — generic RS achieve capacity over exponential
fields, which by contrast proves our μ_n domain is provably *non-generic*). Deep holes (cite
Crites–Stewart) are a live *counterexample-construction* tool, not just an upper-bound dead end.

**Proof systems.** Adopt ABF ePrint 2026/680 wholesale (proximity gaps; ε_pg ≤ ε_ca ≤ ε_mca;
CA/MCA; line-decodable (δ,α,β); smooth evaluation domain; IRS interleaving; the two boxed grand
challenges). Position against **BCIKS** (the capacity conjecture, now disproved at ρ→0 by
Diamond–Gruen and restricted to constant rate — exactly our regime), **KKH** (ePrint 2026/782, the
unconditional Ω(1/log n) reserve / near-capacity list blow-up — the authoritative boundary result),
**Crites–Stewart** (ePrint 2025/2046: CA ⟹ list decoding, and their corrected boundary H_q(ρ)−ρ =
our reserve, verified to six decimals), and **TR25-169 = 2025/2055** (gaps-beyond-Johnson ⟹
list-decoding-beyond-Johnson: our Λ_max-first framing is *forced*, not chosen). Reuse the audits in
`audit_TR25-169.md`, `crites_stewart.md`, `diamond_gruen_2025_2010.md`,
`condenser_lower_bound_verdict.md` rather than re-fetching.

**Number theory.** The mechanism section is grounded in **vanishing sums of roots of unity** (Mann
1965; Conway–Jones 1976; Lam–Leung 2000 — cite Lam–Leung only for the *weight set* `W(2^v)=2ℕ`, and
give the 4-line Φ_{2^v} argument for the antipodal-pair *structure*). The char-0-vs-mod-𝔭 dichotomy
is a **pair** of published results: Dvornicich–Zannier (mod-ℓ, squarefree level; via KKPR
arXiv:2011.14232) and Voloch / Derksen–Masser (mod-𝔭, no order bound). Heights use standard Mahler
measure / resultant conventions (Bombieri–Gubler; Everest–Ward); the PTE bridge cites Borwein–Ingalls
1994 and the Borwein PTE school (size/degree/ideal-solution vocabulary — arXiv:2304.11254, MDPI
review) and Erdős–Szekeres / pure products (arXiv:2509.14182) for the archimedean floor. The
self-averaging evidence is stated as **Wieferich/non-Wieferich abc-conditional** in kind (Silverman).
Reuse `heights_and_the_window.md`, `pte_bridge_and_pure_products.md`, `audit_refs_listdecoding.md`.

**Probability.** Use **quenched/annealed** with a real disorder ensemble (the prime 𝔭), citing the
math precedent (Aimino–Nicol–Vaienti PTRF 2015; RWRE; RMT quenched/annealed universality; the
quenched Montgomery pair-correlation question) so no physics apology is needed. Introduce
**self-averaging** via the standard `R_X = Var/E² → 0` definition; the coinage "arithmetic
self-averaging" then reads as a precise adaptation, not a metaphor. Be explicit that "self-averaging"
as a *named* concept is a physics import with only adjacent (not identical) pure-math precedent.

---

## 5. THE FLAG LIST — items needing the user's decision (PROMINENT)

Each has NO settled standard term. Candidates given; **do not silently coin.**

**FLAG 1 — the title word "Cyclotomic rigidity" (highest priority).**
Collides with Mochizuki's *cyclotomic rigidity isomorphism* in anabelian geometry/IUT [VERIFIED at
source], and is a second coinage against `CANON.md` §5's one-coinage ruling. The phenomenon has a
standard *descriptive* name (rigidity/classification of vanishing sums of roots of unity). Candidate
title terms:
  (a) **"Vanishing-sum rigidity"** (names the actual object; no anabelian collision);
  (b) **"The price of FFT-friendliness"** (mechanism-first; `NAME_v2_assessment.md`'s own
      recommendation) — e.g. *"The price of FFT-friendliness: worst-case list decoding of
      Reed–Solomon codes on smooth domains"*;
  (c) **"Cyclotomic obstruction"** / "splitting obstruction" (keeps the cyclotomic flavour, drops
      the collided word "rigidity").
Recommendation: (b) leads with the theorem and keeps "arithmetic self-averaging" for the conjecture
section, matching the already-approved narrative in `NAME_v2_assessment.md` §4.

**FLAG 2 — the condensate / gas pair (as names).**
The objects TRANSLATE cleanly (structured/exactly-enumerated part; residual part) and `Λ₀` is fine
notation, but if a short *noun pair* is wanted, it must be chosen, not defaulted to the physics
words. Candidates: (a) **structured / residual** (plain, matches `CANON.md` §5); (b) **structured
sublist / generic remainder** (KKH-adjacent); (c) keep **condensate/gas** but only as explicitly
flagged internal shorthand, introduced once as an analogy. Note `CANON.md` §5 already leans (a).

**FLAG 3 — "block-free stratum."**
No standard term for "configurations whose locator has no binomial (subgroup-coset) factor."
Candidates: (a) **coset-free configurations**; (b) **block-free stratum** (keep, define once);
(c) **binomial-free locus** (σ_M has no binomial factor). The paired term "blocks" TRANSLATEs to
"μ_{d₀}-cosets" regardless.

**FLAG 4 — "seed" / "seed formula."**
"Seed" collides with the extractor *seed* (the MCA challenge's γ, used in
`CHALLENGES_IN_IT_TERMS.md`). Candidates for the object M∖(full cosets): (a) **reduced
configuration** (and "reduction formula" for G(z)); (b) **coset-free core**; (c) keep **seed** but
only in the LIST section where no extractor seed appears. The formula itself can be named neutrally
as the **coset-weight generating identity**.

**FLAG 5 — "sporadic" / "accident."**
No standard term for "a mod-𝔭 collision with no characteristic-zero (vanishing-sum) explanation."
Candidates: (a) **accidental collision** (mod 𝔭); (b) **sporadic collision**; (c) **characteristic-p
coincidence**. `CANON.md` already prefers "accident" over "sporadic"; either is descriptive, but
pick one and gloss it against the char-0/mod-𝔭 dichotomy on first use.

**FLAG 6 — "core-invisibility" (the name only).**
The *fact* is standard (complete coset power sums vanish — character orthogonality; equivalently a
full μ_{d₀}-coset lies in frequencies that are multiples of d₀). If a *noun* for the phenomenon is
wanted: (a) **coset transparency**; (b) **syndrome-invisibility of full cosets**; (c) state it as
the lemma with no name and cite orthogonality. Recommendation: (c) — no coinage needed; it is a
one-line orthogonality lemma.

*(Not flagged, resolved above:) window→defining set; locator→error-locator polynomial; fibre,
syndrome, fold, Λ_max, the two challenges → KEEP; the root → the descriptive sentence; rigidity →
described via vanishing sums (only the title NOUN is FLAG 1).*

---

## 6. Source ledger (this session)

| claim | tag |
|---|---|
| Charpin coset-weight lineage (1994; 1997 w/ Zinoviev; Handbook 1998) is the standard home of the fibre object | [VERIFIED at source] |
| BCH "defining set" / "consecutive roots" / "designed distance" / "narrow-sense" standard | [VERIFIED at source] |
| "cyclotomic coset" = q-Frobenius orbit (BCH), DIFFERENT from our μ_{d₀}-coset "blocks" — collision guard | [VERIFIED at source] |
| PTE: size / degree / ideal solution (=size−1, Borwein–Ingalls minimal) | [VERIFIED at source] |
| generalized Singleton bound ρ≤(L/(L+1))(1−R) (Shangguan–Tamo); Roth higher-order MDS; BGM capacity | [VERIFIED at source] |
| zero-error list recovery R≤1/ℓ (Guruswami–Rudra), ℓ^{Ω(1/ε)} — vacuous at ℓ=1 | [VERIFIED at source] |
| Wieferich / non-Wieferich a^{p−1}≡1 mod p²; Silverman abc ⇒ ≥c·log x non-Wieferich | [VERIFIED at source] |
| vanishing sums of roots of unity: Mann/Conway–Jones/Lam–Leung; "primitive" = no proper subsum vanishes | [VERIFIED at source] |
| "cyclotomic rigidity" = Mochizuki anabelian cyclotomic-rigidity isomorphism (COLLISION) | [VERIFIED at source] |
| quenched/annealed math precedent (Aimino–Nicol–Vaienti PTRF 2015; RMT; Montgomery pair-corr. quenched) | [VERIFIED at source] |
| self-averaging = physics R_X→0; thin pure-math precedent as a named concept | [VERIFIED at source] |
| Lam–Leung gives only weight set W(2^v)=2ℕ; antipodal-pair structure is the 4-line Φ argument | [VERIFIED, corpus: audit_refs_listdecoding.md] |
| DZ mod-ℓ + Voloch/Derksen–Masser mod-𝔭 = the dichotomy as a PAIR | [VERIFIED, corpus: condenser_lower_bound_verdict.md] |
| Mahler/resultant conventions, deep holes, Crites–Stewart reserve, TR25-169 forced framing | [VERIFIED, corpus: heights_and_the_window / crites_stewart / audit_TR25-169] |
| 680 vocabulary wholesale on proof-systems side | [VERIFIED, corpus: map_680.md, README] |

---

## RESOLUTIONS (user decisions, 2026-07-22 — supersede the flag list above)

| flag | decision |
|---|---|
| 1 (title) | **"Vanishing-sum rigidity and arithmetic self-averaging: worst-case list decoding of Reed–Solomon codes on smooth domains"** — "cyclotomic rigidity" dropped (Mochizuki collision); "arithmetic self-averaging" remains the single coinage |
| 2 (list parts) | **structured / residual** (condensate/gas retired to internal shorthand) |
| 3 (stratum) | **block-free stratum** — kept, defined once |
| 4 (seed) | **reduced configuration**; the formula = the **coset-weight reduction identity** |
| 5 (collisions) | **exceptional collision** (USER-CHOSEN over accidental/sporadic/unforced); the conspiracy family = **exceptional primes** (Serre-echo intentional and apt: primes where generic behavior fails, characterized by the resultant discriminator) |
| 6 (core-invisibility) | unnamed one-line orthogonality lemma |

Propagation rule for the paper: the forced/exceptional dichotomy replaces forced/accidental
everywhere; "accident(al)" and "sporadic" survive only in corpus-internal notes, never in the
paper. The conjecture reads: *primes are interchangeable disorder, up to a classified sparse
family of exceptional primes with bounded effect.*

## AMENDMENT (user decision, 2026-07-22, supersedes RESOLUTIONS row 1)

**Title: "Information Crystals: worst-case list decoding of Reed–Solomon codes on smooth
domains."** USER-SET. Register note: this is a title-level name for the theory (titles may name;
the in-text one-coinage rule is untouched — "arithmetic self-averaging" remains the paper's sole
coined term, and "information crystal" is DEFINED in the abstract's first sentence as a code
whose redundancy is organized by a lattice domain, then used descriptively). The former title's
components become what they structurally were: **vanishing-sum rigidity** = Act II section name;
**arithmetic self-averaging** = Act III section name and the coinage. The crystal frame is
grounded in `glass_reading_of_self_averaging.md` (exact pieces stamped) and the opacity
principle ("perfect crystals are informationally opaque" — the delineation theorem's narrative
form) anchors the introduction.

## AMENDMENT 2 (user decisions, 2026-07-22)

- **The engineered STARK is named "Crystaline"** (user spelling as given — one ell; a name, not
  the English adjective). It carries every transferable lesson from the domain analysis; the
  paper's Part III presents it with a lessons-transfer table (theory lesson → design decision)
  and a fully-tagged parameter card. Its soundness statement cites T1–T5 + C1 explicitly and
  never a refuted-family conjecture — the anti-drift design principle made into a product rule.
- **Narrative style ruling:** build from fundamentals, then show how they combine and what they
  do together — applied where it fits, not overdone. Adopted as: Pass-1 miniature (the paper in
  5 pages, phase-diagram cartoon, micro-example), then a fundamentals→composition body
  (five short fundamentals, each with its one figure; theorems presented as their
  compositions), closing at Crystaline.

## AMENDMENT 3 (user corrections/decisions, 2026-07-22)

- **Spelling: "Crystalline"** (double ell) — corrects Amendment 2.
- **No failure catalogue in the paper.** The impossibility results appear as neutral structural
  lemmas where positioning requires them (e.g. "distance-only bounds cap at Johnson: GV=Johnson
  identity"), never as narrative ("we tried X"). The tool-map figure is demoted to an appendix
  or cut.
- **The narrative is a constructive JOURNEY, not a hunt**: begin at full generality (a field, a
  code, the list question — opening C), narrow only by necessity (the domain enters when
  efficiency forces it), introduce each concept exactly when the journey needs it, and let
  "information crystals" be NAMED mid-paper at the earned moment — the title's object emerges
  rather than opens. Destination: Crystalline.

## AMENDMENT 4 (precedence rule, RATIFIED 2026-07-22)

**The precedence rule (user-set):** terms selected by field rank (1) science-general + information
theory, (2) number theory, (3) cryptography; where a physics term and another field's term compete
for the same concept, the physics term wins. User decisions outrank the rule. Sole-owner concepts
keep their owner's term regardless of rank (ratified: 680 keeps the prize-facing layer).

**Flips ratified:** (i) the **two-fluid decomposition**, **condensate** and **gas**, are the paper's
names for the structured/residual split (first use glossed; Tisza–Landau and Matsubara–Matsuda
attributed once); (ii) the phase boundary is the **melting curve**, its threshold the **freezing
threshold**; "vanishing-sum rigidity" remains the Act II name and NT gloss; (iii) the **defect
split**: *exceptional prime* = the prime (user-chosen, unchanged); **defect** = the collision
configuration in crystal-frame prose, *exceptional collision* the formal alias; the family's
measured profile = the **defect spectrum**; (iv) **quenched/annealed** admissible paper-wide
(680-facing statements still spell out quantifiers); (v) the core-invisibility lemma is the
**systematic-absence lemma** (crystallographic extinction rule), proved by the one-line
orthogonality argument.

**Unchanged:** all KEEPs (defining set, syndrome, fibre, error-locator polynomial, Λ_max, 680
wholesale, block-free stratum, reduced configuration); all NT citations; title, Crystalline,
journey narrative, one-coinage rule ("arithmetic self-averaging" sole coinage; physics winners are
imported standard terms). Stamp discipline per glass_reading §3 carried. External-recognizability
ledger: see the terminology agent's verification pass (condensate/two-fluid, defect, melting curve,
quenched/annealed, self-averaging, glass = non-self-averaging, systematic absences — all
[VERIFIED at source] or [STANDARD, textbook]).

## Amendment 5 (2026-07-22) — the two artifacts, user-named

- **Diamantane** [USER-SET]: the information-theoretically optimal compressor of §9.1
  (M ↦ E_w(M) + condensate index). Supersedes all orchestrator candidates ("crystal
  compressor", "condensate coder"). Chemistry reading is apt and may be stated once:
  a diamondoid is a finite, self-contained fragment of the diamond lattice — a molecule
  carrying the crystal's geometry.
- **Crystalline** [USER-SET, spelling fixed]: the STARK/prover of §9.2.
- Canonical relation sentence (paper-ready): *Crystalline is Diamantane iterated along the
  canonical renormalization flow (G4), together with challenges and commitment.* The shared
  guarantee is read twice: statically it is losslessness (Diamantane), interactively it is
  soundness (Crystalline); both meet arithmetic self-averaging (§8) at their optimum.
- Presentation order per fundamentals-first ruling: §9.1 Diamantane (primitive) before
  §9.2 Crystalline (composition).

## Amendment 6 (2026-07-22) — "rung" retired, canon replacements

"Rung" was orchestrator shorthand (ladder imagery) with no canon standing. Replacements,
per the precedence rule, apply everywhere including code:
- One application of the fold μ_m → μ_{m/2}: **decimation step** (canon on two floors:
  decimation-in-time FFT in signal processing; decimation RG in physics — no conflict).
- The committed object at each level of the tower: **layer** (established FRI usage).
- The interactive challenge/commit step in Crystalline: **round** (interactive proofs).
- "Norm-per-rung rigidity" is retitled the **norm rigidity theorem**; its statement reads
  "each decimation step contributes a full factor log p".
- "A Diamantane per rung" → "a Diamantane emitted per layer".
Subject to user override; user remains the naming authority.

## Amendment 8 (2026-07-25, RATIFIED) — placement rule for "information crystal"

*Numbered 8 to leave candidate Amendment 7 ("norm residue", `norm_residue_naming_guard.md`)
free for its own ratification. Derivation and rationale:
`NARRATIVE_general_vs_specimen_balance.md` §0.*

**The rule.**

> "Information crystal" (and "code crystal", "trace crystal", … as class or species names)
> appears in **definitions, section titles, and prose**. It **never** appears in a theorem's
> hypotheses, statement, or proof. Theorems say *Reed–Solomon code on `μ_n ⊂ F_p^×`*.

**Why.** The risk to the paper is not generality but *unpaid* generality: a class definition is
tolerated exactly as far as something quantifies over the class. Under this rule nothing is
claimed of the class in any theorem, so the generality cannot be attacked as unearned — while
the name still does its organizing work in the exposition. Mechanically enforceable: grep the
theorem environments.

**Corollaries.**

1. Lean names and docstrings follow the theorem side: `μ_n`/RS vocabulary, not crystal
   vocabulary (consistent with Amendment 6's precedence rule applying to code).
2. The **acceptance test** (`RESEARCH_hm_formalization_gaps.md` §2) is the definition's only
   guard against metaphor drift; state it wherever the class definition is stated.
3. Part I §3 carries an explicit **scope label**: *"No theorem below quantifies over this
   definition."*
4. The class definition earns its place through **witnesses**, not breadth of analogy —
   currently G1–G4 (class-level structure theorems) and the ring-crystal / CRYSTALS `f=2`
   correspondence. Physical-crystal recurrence is `[NO-BRIDGE]` decoration (see the retracted
   `2^k` pun, `CORRECTION_only_math_certifies.md`).

**Companion ratifications, same date, same source note §8** — recorded here because they bind
the paper's structure, not only its vocabulary:

- **The three-stratum spine is Part I's thesis.** Host dependence factors into *type*
  (congruence-visible, `p mod 2^k`), *scale* (`log p`), and *residue* (visible only to
  `ℤ[ζ_n]` arithmetic). **Retired:** the two-way type/scale (earlier "chemistry/mass") split,
  which implied soundness is a function of the residue class — it is not (scale-blindness of
  `(ε,t)`; the exceptionals' resultant discriminator; the `log₂p` capacity term). The single
  proved crossing from type into soundness is **T3**'s melting-boundary factor `1/(fγ)`.
- **C1 is the name of the residue stratum**, not an auxiliary hypothesis.
- **The impossibility fence precedes the class definition** in Part I, so the lattice frame
  arrives as forced rather than preferred.
- **The ring-crystal (CRYSTALS) witness is main text**, ~2 paragraphs, with its honest gap
  (their disorder is the LWE sample over a fixed ring; ours is the prime ensemble; no theorem
  ties them).
- **The deployment inversion is its own numbered section** of Part I.
