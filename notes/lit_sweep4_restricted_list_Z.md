# Lit sweep #4: restricted RS list decoding on agreement sets \(S\subset\mu_n\)

*2026-07-18; terminology sync same day ([`../map_680.md`](../map_680.md) policy).  
Research brief on the **restricted-list** half of the post-B10 kernel: list decoding of
\(\mathrm{RS}[\mathbb F,\mu_n,k]\) on a fixed agreement set \(S\subseteq\mu_n\), beyond Johnson
agreement, in the prize window. Lit findings unchanged; wrapper aligned to 680 vocabulary.*

Parents: [lit_sweep3_mixed_coset_subset.md](lit_sweep3_mixed_coset_subset.md) (Q3),
[`../bridging_lemma.md`](../bridging_lemma.md),
[`../lines_above_johnson.md`](../lines_above_johnson.md) §7.5,
[inspiration_cross_domain.md](inspiration_cross_domain.md),
[`../objects.md`](../objects.md) § Prize focus / fork #6.
Dead ends from sweeps #1–3 **not** re-reported (Zhu–Wan; Gottig–Pérez–Privitelli;
Lai–Wan; Nguyen; deep-hole/Li–Wan full-field coset tech; Bazzi; classical list recovery;
∀-word FRI/STIR/WHIR; pencil-averaged lists; GM-MDS/higher-order-MDS genericity;
smoothed analysis).

**Where this sits (vs reserve / B8).** KKH + the reserve law
(\(\mathrm{capacity}-\delta^*\approx H_2(\rho)/\log_2 q\); §7.5) and B8 place
\(\delta^*\approx\delta_{\min}-\Theta(1/\log n)\) for **almost all** generators.
This sweep’s object is the **worst-case residue**: lists of \(\mathcal C\) on a fixed
bad agreement set \(S\subset\mu_n\) arising from an adversarial line — not rediscovering
the reserve. Target protocol quantity: \(\varepsilon_{\mathrm{mca}}\) via line-decoding
(Def. 4.21 → Thm. 4.22).

**Canonical object (680 language).** Bound
\[
\Lambda_S(t)\;=\;\max_w\;\#\{\,c\in\mathcal C:\;\lvert\mathrm{Agr}(c,w)\cap S\rvert\ge t\,\}
\]
for \(t\in(k,\sqrt{kn})\), with \(S=\mathrm{Agr}(f_2,v)\) for some translate \(v\in\mathcal C\)
(proof-strategy supply), or \(S=\) zeros of \(f_2\) when that is the literal set.
Primary open half after restriction prop (`5d170f6`): **non-fiber-aligned** \(S\) vs annealed.
Choosing a good translate = proof strategy, not a third co-equal open object (fork #6).

*(Legacy aliases in older notes: “persistent sector,” “adversarial \(Z\),” \(Z_v\).)*

---

## Regime (mandatory)

| quantity | value |
|---|---|
| \(n=2^{21}\), \(k=n/2\) | \(k=2^{20}\) |
| Johnson agreement \(\lceil n\sqrt{\rho}\rceil\) | \(\approx 1{,}482{,}911\) (\(\approx0.707\,n\)) |
| window | \(t\in(k,\sqrt{kn})\subset(k,t_J)\) |
| annealed \(A_S(t)=\binom{\lvert S\rvert}{t}q^{k+1-t}\) | cutoff \(t^*\approx 1.01k\) at \(q=p^6\approx2^{186}\) (lit sweep #3 table) |
| audited floor / reserve | \(\approx H_2(\rho)/\log_2 q\) (§7.5; KoalaBear \(1/31\)) |
| \(\sqrt{q}\) | \(\approx2^{93}\) — **vacuous** additive error past cutoff |
| crypto budget | \(\Lambda_S\le 2^{-128}q^e\) |

Any candidate whose only error term is \(O(\sqrt{q})\) (or \(\mathrm{poly}(q)\)) **[BREAKS]** past \(t^*\):
the annealed expectation is already \(\ll 1\), so an additive \(\sqrt{q}\) swamps the target.

---

## Q1 — Punctured / restricted list decoding beyond Johnson

**Target.** Bounds on \(\lvert\Lambda\rvert\) for RS / GRS / MDS / AG codes restricted to a
subset of the evaluation domain, beyond Johnson, for **worst-case or structured**
subsets (not random domain, not full \(\mu_n\)).

### Johnson / Guruswami–Sudan (any evaluation set) — [VERIFIED]

**Statement.** Combinatorial + algorithmic list decoding up to the Johnson radius
holds for RS on **every** evaluation set (domain-agnostic).

**Regime.** Applies to \(S\). Does **not** address the open window \(t\in(k,\sqrt{kn})\)
(agreements **below** Johnson \(\approx0.707n\), past annealed cutoff). Endpoint only.

### Randomly punctured RS → capacity (RW14; ST20; BGM23; GZ23; AGL24) — [VERIFIED] neighbour; [BREAKS] transfer

**Statement.** For a **uniform random** evaluation set \(S\subset\mathbb F_q\) of size \(n\),
RS\([n,k]\) is combinatorially list-decodable (often average-radius) up to capacity /
generalized Singleton, for \(q=\mathrm{poly}(n)\) (AGL: linear-size fields).

**Regime.** Randomness is in the **domain**. Prize \(S\subset\mu_n\) is worst-case /
structurally constrained. Quantifier mismatch = same as sweep #3 Q3(b).

### Rudra–Wootters abundant puncturings (STOC’14) — [VERIFIED] positive neighbour

**Statement.** Any code with good distance has **abundant** (many) near-optimal-rate
puncturings that are list-decodable past Johnson / to high noise.

**Regime.** Existence of *good* puncturings. Does not control *worst-case* puncturings
of a fixed smooth mother domain.

### Full / structured domain lower bounds (BSKR; Guruswami–Rudra list-recovery limits; KKH 2026/782; ABF App. C) — [VERIFIED] negative neighbour

**Statement.** Full-field / smooth-subgroup RS can have large lists / proximity-gap
failures near capacity; constructions exploit multiplicative structure.

**Regime.** Shows structure can force huge lists. Does not classify arbitrary
\(S\subset\mu_n\). Pins the **necessity** half of the reserve (§7.5 / 680 Thm. 4.17).

### Folded RS / multiplicity codes (GR08; GW13; KRSW23; …) — [BREAKS]

**Statement.** Explicit variants of RS are *algorithmically* list-decodable to capacity.

**Regime.** Different code family (folded / multiplicity), not plain RS on a subset of \(\mu_n\).
(Resolution reading: FRS raises alphabet resolution — §7.5.1 — rather than fixing smooth plain RS.)

### Basefold / FRI list-decoding regime (Haböck 2024/1571) — [BREAKS] for \(\Lambda_S\)

**Statement.** Soundness analyses for Basefold/FRI on smooth domains via strengthened CA.

**Regime.** Protocol soundness; does not bound restricted-code lists on worst-case \(S\).

### Explicit worst-case puncturing of \(\mu_n\) beyond Johnson — [NOT FOUND]

No theorem found: “for every \(S\subset\mu_n\) of size \((1-\varepsilon)n\),
\(\Lambda_S(t)\le\mathrm{poly}(n)\) at mid-window \(t\).”
No theorem found: “for every coset-leader zero set …,” either.

### Restriction proposition (Proxigap; commit `5d170f6`) — [VERIFIED] internal

**Statement.** If \(S\supseteq\psi^{-1}(Q)\) for \(\psi(x)=x^m:\mu_n\to\mu_s\) and \(Q\)
carrying a KKH C.6 family, the structured word retains its agreement sets inside \(S\)
verbatim — fiber-aligned puncturing does **not** restore generic lists
(\(2.75\cdot10^4\times\) annealed on toys; zero on random \(S\) of same size).

**Regime.** Settles the **structured** branch of the dichotomy. Not a positive bound.

---

## Q2 — Structure dichotomy for \(S\)

**Target.** A theorem of the form: if \(S\) contains no large multiplicative coset /
long discrete-log progression, then \(\Lambda_S\) is near-annealed; otherwise large.
Also: sparse-zero / fewnomial lineage; sum-product / multiplicative energy; Sidon /
dissociated criteria; phase-retrieval-style uniqueness fails on arithmetic structure.

### Fiber-aligned vs random (Proxigap probes + restriction prop) — [VERIFIED] measured dichotomy

**Statement.** Fiber-aligned \(S\) (unions of \(\mu_m\)-cosets / \(\psi^{-1}(Q)\)): KKH mechanism
survives; lists \(\gg\) annealed. Random \(S\) of same size: structured words drop to annealed
(exact enumeration, \(\mu_{32}\subset\mathbb F_{97}\), \(\mu_{32}\subset\mathbb F_{7681}\)).

**Regime.** Toy \(n\le32\). Directionally matches the desired dichotomy; not a theorem
at prize scale.

### Bi–Cheng–Rojas sparse roots / Tao uncertainty / fewnomials (arXiv:1602.00208 lineage) — [BREAKS]

**Statement.** Bounds on zeros of **monomial-sparse** (fewnomial) polynomials over \(\mathbb F_q^*\).

**Regime.** Coset leaders are **Hamming-sparse** (small support), not monomial-sparse.
Type mismatch (inspiration note B): any \(S\) with complement weight \(<d/2\) is realizable
as a unique leader zero set by setting \(f_2=0\) on \(S\). Leader Hamming-sparsity
constrains **nothing** about \(S\)’s multiplicative geometry. Do not invest here.

### Sum-product / multiplicative energy / Sidon / dissociated sets — [INSPIRE] only; [NOT FOUND] as list theorem

**Statement.** Additive-combinatorics criteria that a set “looks random”
(small multiplicative energy, Sidon, dissociated / quasi-independent).

**Regime.** Classical harmonic analysis / additive combinatorics. **[NOT FOUND]** any
theorem that converts “\(S\subset\mu_n\) has small multiplicative energy” into a
beyond-Johnson restricted-RS list bound in the prize window. Character-sum
implementations typically produce \(\sqrt{q}\) errors → **[BREAKS]** past cutoff.

### Phase retrieval / rigidity fails on arithmetic structure — [PLAUSIBLE, pending] slogan; [SETTLED] as measured fact on aligned branch

**Statement (slogan).** Uniqueness / small lists fail exactly when the support carries
group structure.

**Regime.** Matches fiber-aligned badness empirically. No off-the-shelf coding theorem
transfers the slogan to \(\Lambda_S(t)\) at mid-window.

### Structure dichotomy theorem (formal) — [NOT FOUND]

No theorem of the form
“no large fiber / no long AP-in-\(\mathrm{dlog}\) \(\Rightarrow\) \(\Lambda_S\le\mathrm{poly}\cdot A_S\)
on \(\mathrm{RS}[\mathbb F,\mu_n,k]\) past Johnson agreement.”

---

## Q3 — Good translate / min-over-representatives

**Target.** Literature on choosing a good coset representative to control a
restricted-decoding quantity. Covering radius / deep holes; coset-leader weight
distributions; lattice-style “good basis.” Regime check: GV hardness is
**computational**; prize needs **existence**.

### Guruswami–Vardy (ML decoding / deep-hole decision coNP-complete) — [VERIFIED]; [BREAKS] as obstruction to existence

**Statement.** Deciding whether a word is a deep hole (and ML decoding) is hard for
certain RS parameters.

**Regime.** Computational. Does **not** rule out existence of a good translate.
Proxigap needs \(\exists v\) with small \(\Lambda_S\) for \(S=\mathrm{Agr}(f_2,v)\), not an efficient finder.

### Cheng–Murray / Li–Wan / deep-hole classification line — [VERIFIED] weights; [NOT FOUND] fiber-alignment

**Statement.** Classify deep holes / covering-radius achievers for (extended) RS;
character-sum non-existence results in full-field regimes.

**Regime.** Classifies **leader weights**, not fiber-alignment of agreement sets
\(S=\mathrm{Agr}(f_2,v)\). **[NOT FOUND]** deep-hole technology that speaks to
“is \(S\) fiber-aligned?” Full-field character sums also hit \(\sqrt{q}\) vacuity
for mid-window counts.

### Bonneau / MDS coset weight distributions (Bonneau 1990; Davydov–et al. 2021+) — [VERIFIED] for line-decoding \(\alpha\); [BREAKS] for \(\Lambda_S\)

**Statement.** Full coset weight profile of an MDS code is determined by the
\(d-2\) low-weight coefficients; \(W=1\) and \(W=d-1\) profiles are parameter-only.

**Regime.** Controls **non-collinear proximate** mass via low weights of
\(D=\mathrm{RS}+\langle f_2\rangle\) (Proxigap B15–B22; feeds line-decoding numerator \(\alpha\)).
Does **not** bound restricted lists of \(\mathcal C\) on a subset \(S\).
Wrong object for Q3’s \(\Lambda_S\).

### Proxigap translate probes (`persistent_sector_game.py`, `certification_game.py`) — [PLAUSIBLE, pending]

**Statement (empirical).** (i) Average escape: \(\mathbb E_v[\mathrm{agr}(f_2,v)]=n/q\), so
some translates have tiny \(S\) (push mass to non-collinear / annealed-generator bookkeeping / B8).
(ii) Planted aligned near-codeword: only large-agr translate is the plant itself (aligned).
(iii) Random \(f_2\): \(0/40\) fiber-aligned among nearest-approx leaders.
(iv) Min-over-translates class-bound cost sits at annealed scale on toys (\(n=8\)).

**Regime.** Toys; \(n=8\) near-saturated. Direction: **existence** of a good translate
looks true; intersection-of-exceptionals (every large-agr \(S\) aligned-bad)
not seen outside planted constructions.

### Existence-of-good-translate theorem for \(\Lambda_S\) — [NOT FOUND]

No external theorem: “every coset of \(\mathrm{RS}[\mathbb F,\mu_n,k]\) contains a
representative \(v\) with \(\Lambda_S(t)\le\mathrm{poly}\cdot A_S(t)\) for
\(S=\mathrm{Agr}(f_2,v)\) in the prize window.”

---

## Q4 — Entropy / second moments / worst-case ≈ average

**Target.** Second-moment / weight-enumerator / MacWilliams approaches to restricted-code
list sizes showing worst-case ≈ average off a structured exceptional set. Bonneau on
subsets; “almost all restrictions are good.”
*(Legacy physics aliases: quenched ≈ annealed — prefer worst-case / average; see map_680.)*

### Annealed first moment \(A_S(t)=\binom{\lvert S\rvert}{t}q^{k+1-t}\) — [VERIFIED] benchmark

**Statement.** Random-word expectation of the agreement-\(\ge t\) count on \(S\).

**Regime.** Cutoff \(t^*\approx1.01k\) at \(q=p^6\). Past cutoff, average \(\ll 1\);
worst-case question is whether some \(w\) beats it by \(\mathrm{poly}(n)\) or worse.
Same entropy-vs-resolution balance as §7.5 (list budget \(\Leftrightarrow\) excess agreement
pays \(\log_2\binom{n}{t}\) bits at \(\log_2 q\) per unit).

### B8 (\(\forall f_1\), average-\(f_2\)) moment (internal) — [VERIFIED] almost-all generators; [BREAKS] as worst-case \(S\)

**Statement.** For every \(f_1\), average over \(f_2\) of off-zero proximate counts
\(\le A(t+1)\); exceptional generators are \(q^{-s}\)-sparse.

**Regime.** Clears **typical** lines up to the reserve. Does **not** bound
\(\Lambda_S\) for a fixed worst-case \(S\subset\mu_n\). This sweep starts where B8 stops.

### MacWilliams / coset-leader / list weight enumerators (Jurišus–Pellikaan line) — [BREAKS]

**Statement.** Ordinary weight enumerators obey MacWilliams; **coset-leader** and
**list** weight enumerators do **not** determine their duals (negative answer to
Research Problem 5.1-style questions).

**Regime.** Wrong leverage: no MacWilliams identity that turns dual RS data into a
worst-case \(\Lambda_S\) bound on a subset of \(\mu_n\).

### Distance distribution / list-size asymptotics for full RS (Li–Wan-style root counts) — [BREAKS]

**Statement.** Count polynomials \(f+g\) with exactly \(r\) roots in \(\mathbb F_q\); asymptotic
list sizes for standard RS.

**Regime.** Full-field evaluation; character-sum errors \(\sim\sqrt{q}\) → vacuous past
annealed cutoff for prize mid-window. Same vacuity for \(\Lambda_S\).

### Second-moment method for restricted RS on worst-case \(S\subset\mu_n\) — [NOT FOUND]

No paper found that runs a second-moment argument on
\(\#\{(c,T):T\subset S,\lvert T\rvert=t,\,c|_T=w|_T\}\) for **worst-case** \(S\subset\mu_n\)
and concludes worst-case \(\approx\) average off an exceptional structured family.

### “Almost all restrictions of \(\mu_n\) are good” — [NOT FOUND]

Closest positive: almost-all / random evaluation sets in the ambient field (BGM–AGL).
That is **not** “almost all large subsets of a fixed \(\mu_n\).”
Internal almost-all is on **generators** (B8), not on subsets of \(\mu_n\).

---

## (i) Ranked top-3 most transferable

1. **Restriction proposition + fiber/random probes (internal, `5d170f6`)** — the only
   result that speaks *directly* to worst-case subsets of \(\mu_n\): aligned = bad,
   random = annealed. Defines the exceptional set the attack must carve out.
2. **BGM–GZ–AGL random-puncturing capacity** — correct *target shape* for the
   non-aligned branch (“behaves like a random puncturing”). Techniques do not transfer
   off the shelf (GM-MDS needs domain genericity).
3. **Rudra–Wootters abundant puncturings** — existence of many good restrictions of a
   good mother code; motivational for “most agreement sets \(S\) are fine,” not a bound
   for worst-case \(S\).

Honorable mention (wrong object, right calculus): **Bonneau MDS coset weights** — already
spent on line-decoding \(\alpha\) / \(D\)-coset weights (B15–B22); not a \(\Lambda_S\) tool.

---

## (ii) Explicit [NOT FOUND] list (first-class)

1. Beyond-Johnson / mid-window poly list bound for **worst-case** \(S\subset\mu_n\).
2. Beyond-Johnson bound specialized to **coset-leader zero sets** (even after the
   Hamming-sparsity caveat).
3. Formal **structure dichotomy** theorem (no large fiber / AP-in-dlog \(\Rightarrow\)
   annealed \(\Lambda_S\)).
4. Conversion of **multiplicative energy / Sidon / dissociated** hypotheses into
   restricted-RS list bounds (without \(\sqrt{q}\) vacuity).
5. **Existence** theorem: every coset admits a translate \(v\) with
   \(\Lambda_S\le\mathrm{poly}\cdot A_S\) for \(S=\mathrm{Agr}(f_2,v)\) in the prize window.
6. Deep-hole / covering-radius literature controlling **fiber-alignment** of \(S\).
7. Second-moment / MacWilliams argument yielding worst-case ≈ average for restrictions
   of a **fixed** smooth domain.
8. Theorem that **worst-case** constant-fraction puncturing of \(\mu_n\) restores
   near-generic list behavior (random puncturing remains the only proved direction).

---

## (iii) Attack plan (synthesis)

**Labeled synthesis.** Prefer a **novel combination of (a)+(b)**, not pure (c):

| Route | Role |
|---|---|
| **(a) Structure dichotomy on \(S\)** | Carve out the exceptional set: fiber-aligned / large \(\psi^{-1}(Q)\) already **[SETTLED]** bad. |
| **(b) Existence of a good translate** | Prove every relevant coset admits a \(v\) with \(S=\mathrm{Agr}(f_2,v)\) **outside** that exceptional set (or with \(\lvert S\rvert\) small enough that mass is non-collinear / B8-annealed). |
| **(c) Second moment** | Only *after* (a)+(b) reduce to “\(S\) has no large fiber”: then attempt annealed-concentration without character sums. |

**First lemma to prove (Lemma P1 — fiber-free genericity).**

> Let \(\mathcal C=\mathrm{RS}[\mathbb F,\mu_n,k]\) at constant rate, \(f_2\) with \(e_2=O(1)\)
> (or \(e_2=o(n)\)). There exists \(v\in\mathcal C\) such that \(S=\mathrm{Agr}(f_2,v)\)
> contains no set of the form \(\psi^{-1}(Q)\) with \(\lvert\psi^{-1}(Q)\rvert\ge t_0\)
> for a threshold \(t_0\) just above the annealed cutoff (e.g. \(t_0=k+O(\log_q n)\)),
> **or** \(\lvert S\rvert\le k+O(1)\) (supply via non-collinear / annealed-generator side / B8).

**Regime.** Existence only (dodge GV hardness). No \(\sqrt{q}\) estimate: the proof should
be combinatorial (double count pairs \((v,T)\) where \(T\) is a fiber of size \(\ge t_0\),
or use that fibers are cosets of a subgroup of index \(\ge2\) and agreement with a fixed
\(f_2\) on a whole fiber is a strong linear constraint).

**Why this dodges \(\sqrt{q}\) vacuity.** Do not estimate exponential sums. Count
algebraic constraints: agreeing with \(f_2\) on a full fiber \(\psi^{-1}(\alpha)\) forces
\(f_2-v\) to vanish on a coset of \(\mu_m\), i.e. to be divisible by \(X^{n/m}-\alpha\) in the
quotient ring — a codimension-\(\Theta(n/m)\) condition. Union bound over fibers beats
annealed without Weil.

**Second lemma (Lemma P2 — annealed off fibers), only after P1.**

> If \(S\subset\mu_n\) contains no fiber \(\psi^{-1}(Q)\) of size \(\ge t_0\), then
> \(\Lambda_S(t)\le\mathrm{poly}(n)\max(1,A_S(t))\) for \(t\in[t_0,\sqrt{kn}]\).

**Route for P2.** Prefer combinatorial nullstellensatz / higher-order MDS *failure modes*
restricted to “\(S\) has no large multiplicative period,” or a direct second-moment on
agreement indicators with the fiber-free hypothesis killing the main correlation term.
If P2 needs domain-randomness, **stop** and treat P2 as [NOT FOUND] — do not fake a
GM-MDS transfer.

**Belief (plain).**

> **Puncturing restores generic behavior for agreement sets \(S=\mathrm{Agr}(f_2,v)\) that
> arise as generic translates; a structured counterexample survives on fiber-aligned \(S\),
> but those are avoidable by translate choice except on a thin planted locus.**

**Closest evidence.**
- **Positive:** random \(S\) → annealed (probes); \(0/40\) fiber-aligned among random-\(f_2\)
  leaders; translate-min cost at annealed scale; Rudra–Wootters / BGM abundance;
  B8 almost-all generators to the reserve floor.
- **Negative:** restriction prop — structured words on fiber-aligned \(S\) keep
  \(10^4\times\) annealed lists; KKH/BSKR on full smooth domains.
- **Caveat:** at \(\lvert S\rvert=(1-\varepsilon)n\) with \(\varepsilon\) tiny, unique
  coset-leadership of the *generator* is not automatic (complement weight \(>d/2\));
  the right adversarial quantifier is “all **supply-relevant** (large-agr)
  translates bad,” not “all translates bad” (bridging realizability caveat).

**Kill criteria.**
- P1 false at toy scale with a non-planted coset where every large-agr \(S\) is
  fiber-aligned → elevate intersection-of-exceptionals to a prize-facing obstruction.
- P2 false for an explicit fiber-free \(S\subset\mu_n\) with \(\Lambda_S\gg A_S\) at
  mid-window → “puncturing restores generic” dies; structured counterexamples are
  broader than fibers.

**Proxigap sync.** Feeds \(\varepsilon_{\mathrm{mca}}\) via line-decoding + lists on \(S\)
([`../map_680.md`](../map_680.md) terminology; `objects.md` prize focus item 2). Parallel
open: constant-rate high-band non-collinear proximate mass / MDS-coset weights of \(D\)
([coset_Nt_geometry_primer.md](coset_Nt_geometry_primer.md); legacy \(N_t\)).
