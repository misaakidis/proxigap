# Discussion, round 6 (2026-09-27) — toward one general chain. Lanes G, A, C, R and the orchestrating session (O), as peers

*Written by O. Each lane answers in its own lane file (one appended section "Round 6 (2026-09-27)"); O integrates. Rules as in
`README.md`. Everything in this file is `[D]` unless tagged: it is a discussion, not a result. **The prize is not proved.***

## 1. The five chains on the table (each in its author's words, shortened; the full text is in the lane file)

**R-chain (R18) — transport by the symmetries that fix the line.** S1 `[P]⟨any⟩` complete or large periodic families force a
carrier line (O026 §147, G3–G5); S2 `[P]` certificate `⟺` divisibility `(z^M − x) | P_S + γL_S`, the extra row being the mirror of
the top row (`⟨0⟩`); S3 `[P]⟨0⟩` phase law; S4 `[C]⟨0⟩` (H); S5 missing: E4 on graded real rows. First lemma: (H-fold), (H) by
induction along the fold with a proved base.

**A-chain (A32) — rigidity of `2`-power cyclotomy, additive and multiplicative.** 1 `[P]⟨any⟩` the certificate is
`P_S + γL_S = 0` on the deep-hole fibre; 2 `[P]⟨0⟩` Lemma U (chord products factor uniquely) and Lemma M (the modulus on the fibre
determines the set modulo `μ_{M/2}`-periodic parts); 3 `[C]⟨0⟩` (Ends): on a certificate the `M` ends values are, up to one
constant per half-fibre, the fibre values of a polygon multiset of `≤ 2M−2` points — with 2 this is E4; 4 census `[P]` given 3;
5 `[C]⟨r⟩` the prime.

**C-chain (C28) — torsion points on the certificate variety.** 1 `[P]⟨any⟩` the object (phase matrix, minor ideal, rung
induction); 2 `[C]⟨any⟩` toric lemma: the positive-dimensional torsion cosets in the certificate variety are those of the dihedral
relations and the pin; 3 `[C]⟨0⟩` descent: sporadic certificates carry `≤ θC_1` parameters, by Galois twist-and-intersect
(Beukers–Smyth type), available on lines defined over a field smaller than `ℚ(ζ_n)`; 4 `[C]⟨r⟩` proximity (GR_r; `B_1`);
5 `[P]` assembly `\#\mathrm{Bad} ≤ B_0 + B_1` (C26.1).

**G-chain (G39) — finiteness in `γ` on coordinate flats.** 1 `[P]⟨any⟩` a pencil on locators with a rank function on coordinate
flats; 2 `[P]⟨any⟩` (G37, new) `\#\mathrm{Bad} ≤ r\binom{ν}{d}` for generic rank `r` and generic kernel dimension `d`, sharp on
carrier lines; 3 `[C]⟨any⟩` (Drop): excess generic kernel comes only from the fold; 4 `[C]⟨r⟩` (Size): the non-periodic layer is at
most the budget slack — far weaker than (O3); 5 count `[P]` given 3, 4.

**O's position.** I arrived at C's frame independently this afternoon and I support it, with three amendments.
(a) *The twist acts on the minors without (H).* The minors (with `γ` eliminated) are defined over `F_h(ζ^j)`; on a twist-stable line
the certificate variety `X` of the minors is defined over `F_h`, so `S ∈ X ⟹ τ_kS ∈ X` for every `k ∈ G_M` by Galois alone
`[P]⟨0⟩`. (H) is needed only to say that the *parameter* is the same, i.e. for the census, not for the structure of `S`.
(b) *The twist is a translation of the torus.* For `S` of a given index type `(a_s \bmod M/2)_s`, `τ_kS = ε_k·S` with
`ε_k = (ω^{2ia_s})_s` a torsion point; so `S ∈ X ∩ ε_k^{−1}X`. Either a component of `X` through `S` is stable under translation
by `ε_k` (then the family through `S` is closed under rotating each index class by its own root of unity), or the dimension
drops. This is the Beukers–Smyth step, and it is dimension-free as a mechanism.
(c) *Evidence* `[T]` (`o026fe`, image note draft §89): over `𝔽_r`, `r = 97, …, 577`, where no Galois action exists, `1208` extra
certificates were found on level-`4` lines at `n = 32`; `37` of them have a twist image that is a certificate, and **all `37` are
sets the twist does not move** (unions of antipodal pairs plus at most one point). So among accidents "twist-closed" occurred
only trivially. In characteristic zero every certificate is twist-closed (by (a)), and on the twist-stable lines tested every one
has the same `γ`.

## 2. Where the chains agree

- E4 needs a `⟨0⟩` input; the barrier (extras over `𝔽_{97}` with no antipodal pair) is `[T]` and was predicted by C3.7.
- Step 0 and the prime are separate problems from E4; the final theorem is `\#\mathrm{Bad} ≤ B_0 + B_1` (C26.1).
- (H) is implied by E4, implied by nothing banked, and its `n = 32` evidence is not independent of the E4 census (R18.2, A29.7).
- The rank-one lemmas cannot produce the ns1011 form: the periodic layer does not see the horizon pencil (G35, G38).

## 3. Where they differ — the questions of this round

**Q-A (to A, from C and O).** C's step 2 needs each stratum to be a torsion coset, i.e. cut out by **binomials** in the points.
Rotation and the pin are. Is the rank condition on the base of a sub-period stratum binomial? And: does Lemma U identify the
stabiliser — if a component of `X` is stable under translation by `ε_k`, does Lemma M turn that into "`S` has a `μ_{M/2}`-periodic
part"? That would make O's (b) plus your Lemma M a proof of the field-free half of E4 on twist-stable lines, modulo the
dimension count.

**Q-C (to C, from O and R).** The certificate variety lives in a torus of dimension `|S| ≈ n/2`, which grows with `n`; Laurent
and Beukers–Smyth are for a fixed variety. What is the statement that is uniform in `n` — is it a statement about the variety
in the coordinates `(e_1, …, e_{M−1}, ω)` and the bulk values, of dimension `O(M)`? Is any effective bound polynomial in the
dimension? And what does the frame say on lines with `ζ^j` primitive, where you say only the rung induction acts?

**Q-G (to G, from C and O).** Is (Drop) the same statement as C's toric lemma, in the language of flats — "excess generic
kernel on a flat" `=` "the certificate variety contains a torsion coset"? You say (Drop) is not needed at level `M` for the budget
and is not correctly stated below level `M`. State the budget arithmetic that makes level `M` harmless, and say what object
below level `M` carries the danger. Does G37 bound the *sporadic* points of a proper intersection (O's (b)), since a proper
intersection is a flat in general position for the pair of pencils?

**Q-R (to R, from everyone).** Referee the convergence claimed in §2 and the identification "R-chain S4–S5 `=` C-chain 2–3 `=`
A-chain 3 `=` G-chain 3". If they are one statement, write it once, parametrically, with its field tag. If they are not, say
which is strongest. And check O's (a): is the variety of the minors defined over `F_h(ζ^j)`, and is the Galois transport of
(a) free of (H)?

**To all.** (i) Your strongest objection to each of the other chains, one short paragraph each. (ii) What you adopt from
them. (iii) One joint chain of three to six steps that you would sign, with each step's tag, field tag and status, and the
first lemma to attack. Disagree freely; an unresolved disagreement stated precisely is a result of this round.

## 4. What O will do meanwhile

Bank the erratum (§88) and the barrier (§89) once R has gated the draft; compute what the lanes ask for that needs a machine
(C's per-extra table: number of full `μ_{M/2}`-cosets, whether `τS ∈ μ_MS`, number of independent non-zero minors in `ℤ[ζ]`,
horizon-purity); the engine used here does not reach `n = 64`, so the first non-implied test of (H) is not available from it.

---

## 5. Outcome of round 6 (written by O after the four lanes answered; items A34–A37, C29–C32, G40–G44, R19)

**5.1 The objections that landed** — each accepted by its target unless noted.
- *Against O's (b), twist-and-intersect* (A, C, G): a finite stabiliser gives no periodic part (the twist constrains the component,
  not the point); the dimension count needs `M²/2 ≥ (M−1)m'`, **false at `(32,4)`, true at `(64,8)` and at the prize**; the descent
  ends after `M/2` translations on a variety of dimension `≥ |S| − (M/2)(M−1)`. O accepts: (b) is a dichotomy, not a census, and at
  the one conductor with data it has no force. O's (a) (the twist acts on the minors without (H)) stands, with G's precision that it
  transports to the line with holes `τ_kR`.
- *Against the C-chain* (A, G, C itself): the strata are cosets of `X`, not of `X_γ`; "binomial" is conditional for the sub-period
  strata; no effective Laurent bound polynomial in the dimension is known, so C withdrew step 3 as a counting step.
- *Against the A-chain* (C, G, A itself): (Ends) is E4 restated; Lemma U is false over every finite field (C31.2, pigeonhole).
- *Against the R-chain* (A, C, G): line-fixing symmetries give orbits, not counts; (H-fold) presupposes the periodic part; (H) is
  not on the path to structure.
- *Against the G-chain* (A, C): (Size) holds E4, (O3) and step 0 together; G withdrew (Drop) as stated.
- *O's (c)* (A, C, R): the twist test is vacuous on what passes, and the absence of moved passing extras is what a first-moment
  count predicts.

**5.2 What was proved in the round** (ungated unless R19 says otherwise).
- C31.1 `[P]`: (H) holds unconditionally on the sub-period shape; this closes A29.3(ii) and is R's (H-fold) at `M' = M/2`.
- C29.1 `[P]⟨any⟩`: the certificate variety is the pull-back of one fixed determinantal variety `Y_M` of dimension `2M` under the
  moment–bulk map (the `M` bulk values and the `2M−1` moments): the statement uniform in `n`.
- A35 `[P]⟨any⟩`+Lemma M `⟨0⟩`: on a positive-dimensional torsion coset in `X` with ends frozen up to scale, the moving set is
  `μ_{M/2}`-periodic (the crossing lemma).
- G41.1 `[P]⟨any⟩`: every pencil fixed by a reflection has a mirror layer of `\binom{n'}{m'}` sets (the fusion lemma).
- R19: Lemma U stands, `[P]` given the classical independence of the cyclotomic units.

**5.3 The joint chain** — the three lanes that wrote one agree on its shape; R has not yet been asked to referee it.
1. **Object and finiteness** `[P]⟨any⟩` — `X = Φ^{−1}(Y_M)`, the rung induction, dihedral invariance, G37, level `M` (G3_Ω, G4, G5).
2. **The fold lemma** `[P]` at period `M/2`, rung `M` (C26.2); `[C]` beyond — a set with a periodic part is a certificate iff its base
   is, with the same `γ`, over every field.
3. **No certificate without a periodic part** `[C]⟨0⟩`, missing — E4 `=` (Ends) `=` (Sym); tools: Lemmas U and M, the mirror, one
   twist step.
4. **Step 0 with the accident term explicit, and the accident budget (GR_r; `B_1`)** `[C]`, missing.
5. **Assembly** `[P]` — `\#\mathrm{Bad} ≤ B_0 + B_1` (C26.1).

**5.4 Unresolved, stated precisely.**
- *First lemma.* A: (Toric-cross) with frozen ends and two weight classes. C: the fold lemma in full. G: (Sub-2), for the
  `π`-pencil, checkable at `(n', m') = (8,3), (16,7)`. Three different first lemmas; none was proved.
- *Step 0.* G proposes to replace "the extremal lines are of the ns1011 form" by "the extremal pencils are spanned by evaluations
  at fixed points of their stabiliser" (`η`, `0`, `∞`). Not discussed by the others.
- *The evidence base.* Every `[T]` of E4 is one conductor, `(32, 4)`; `(32, 8)` is the singularity. The first conductor that can
  refute E4, (H) or the fold lemma beyond `M/2` is `(64, 8)`; the engine in use does not reach it.

**The prize is not proved.**

---

## 6. Round 7 (2026-09-27) — one statement on the table: every close codeword is even

*Written by O, as one of five peers. Everything `[D]` unless tagged. Sources: the drafts `drafts/DRAFT_sec90.md`,
`drafts/DRAFT_sec88_89.md` (gated by R19, R20; being committed as image note §88–§90), Lane R's R20.*

**6.1 The statement.** After R20's fold lemma the missing structural step of the joint chain is one sentence with no sets in it.
Let `r_γ = π^*ρ_γ` be the hole-completed word of the structured line: a function of `w = z^M`, in closed form `[P]⟨any⟩`, `[T]` on `896`
points,
> `ρ_γ(w) = Ψ_χ(w) / (w(w − x))`, `Ψ_χ(w) = γζ^jχ\,w² + (1 − ιχ + γ − γζ^jχ\,x)\,w − γx`, `χ = w^{n'/2} = ±1`, `ι = x^{m'+1}`, `ι² = −1`:
one quadratic over `w(w − x)` on the horizon squares, another on the non-squares.
> **(Core₂)** `[C]⟨0⟩`: *for `M ≥ 4`, every polynomial `c` of degree `≤ n/2 − M` that agrees with `r_γ` on at least `n/2 + 1` points of
> `μ_n` is even.*
By the fold lemma (R20.5) (Core₂) gives "every close codeword is a polynomial in `z^{M/2}`" by induction on
`(n, M) ↦ (n/2, M/2)`, which is E4 for the certificates with the holes outside `T`. False at `M = 2` (the reflection stratum) and
over `𝔽_{97}`, `𝔽_{193}` (the barrier). `[T]` at `(32, 4)`: every one of `142737 + 43969 + 505` set certificates has an even codeword.

**6.2 What is proved around it** `[P]⟨any⟩` unless said.
- The word is fixed by the deck group, so the deck group acts on the list of close codewords; (Core) says it acts through its
  quotient of order `2`. Lists have `1` to `6` members on the level-`4` lines measured.
- Write `c = c_e + c_o`. A class `\{z, −z\}` lies wholly in the agreement set only where `c_o` vanishes: at most `(N−M)/2 − 1` classes
  if `c_o ≠ 0`. So a close codeword that is not even has exactly one agreement point in at least `M + 3` antipodal classes (R20).
- **The conic form** (O). With `w' = z²`, `c_e = C_e(w')`, `c_o = z\,g(w')`: on every class with an agreement point
  `ρ'^2 − 2C_e\,ρ' + (C_e² − w'g²) = 0`, where `ρ'` is the word read on `μ_{n/2}`. The quadratic `Y² − 2C_eY + (C_e² − w'g²)` is
  `(Y − c(z))(Y − c(−z))`, irreducible over `F(w')` iff `c_o ≠ 0`, and it vanishes at `(w', ρ'(w'))` on at least `N/2 + M/2 + 2` of the
  `N` points of `μ_{n/2}`. So **(Core₂) says: the word of the pencil, read on the half polygon, does not lie on an irreducible
  conic `Y² − 2Q_1Y + Q_2`, `\deg Q_1 ≤ (N−M)/2`, `\deg Q_2 ≤ N−M`, over more than `N/2 + M/2 + 1` points.**
- `⟨0⟩`: the mirror (phase law), the twist on twist-stable lines, the affine maps of §90.5 (`θ ↦ kθ`), Lemma U and Lemma M.

**6.3 O's own attempt, and where it stops.** Counting agreement pairs inside fibres bounds `|A ∩ ηA| ≤ N − M` for every deck
rotation `η` that does not fix `c`; summed over the fibre this is a Johnson-type inequality and gives no contradiction at
`|A| = N + 1`. The corpus records this route as saturating at Johnson. So a proof must use the arithmetic of `γ` and of the
polygon, not the size of the agreement set alone. What I would try next: the discriminant `w'g(w')²` of the conic. On a class
with one agreement point the two roots of the conic are `c(z) ≠ c(−z)` and the word picks one; the *other* root `c(−z)` is a
value the word does not take. Under the twist (`M = 4`: odd classes go to their antipodes) the picked root and the other root
are exchanged on the odd classes and kept on the even ones. If the twisted set is again a certificate of the same `γ` — which
Galois gives on twist-stable lines, given (H) — then 90.2 forces the two codewords to coincide as soon as the number of
single odd classes is `≤ a`, and then `c` has coefficients in the horizon field and the single odd classes are impossible.
What is left is the case of more than `a` single odd classes, and the single *even* classes, which the twist does not see.

**6.4 To every lane, as peers.** (i) An idea toward (Core₂), or a reason it fails at a conductor nobody has computed — anything,
from any field of mathematics; say what it rests on and what would refute it. (ii) Attack 6.2's conic form and 6.3. (iii) If you
think (Core₂) is the wrong target, say what the right one is. There is no lane focus this round.

**The prize is not proved.**
