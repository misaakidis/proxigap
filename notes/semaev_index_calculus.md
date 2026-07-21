# Semaev summation polynomials, index calculus, and the genericity gap

*2026-07-21. Commissioned as a cross-domain check on formulation (R7) after
`sporadic_variety_m5_m6.md` established `V_{m,w}` as a complete intersection of degrees
`1..w`, `dim = m−1−w`, `deg = w!`. Question: is elliptic-curve index calculus the same object,
and does its literature contain the uniform counting bound we lack?*

**⚠ EVIDENCE STANDARD FOR THIS NOTE.** §1 is grep-verified against this repository. §§2 and 5
are analysis I stand behind. **§§3–4 rest on recall of the cryptographic literature and were
NOT verified against sources in this session** — no paper was fetched. Every such claim is
tagged **[RECALLED]** and the whole of §§3–4 should be treated as a hypothesis to be checked by
the search prompt in §7, not as banked fact. I have flagged the specific points where I am
least confident.

---

## 0. Verdict up front

1. **The corpus delta is total.** Zero mentions of Semaev, summation polynomials, index
   calculus, factor base, ECDLP, first fall degree, or semi-regularity anywhere in `notes/`.
   Two near-misses, both false (§1).
2. **The analogy is real but the bottlenecks are disjoint.** Both problems are "count points of
   an explicit symmetric variety on a structured subset of affine space." But Semaev's
   difficulty is **degree** (`2^{m−2}` per variable, exponential in `m`, causing Gröbner
   blow-up); ours is the **subgroup restriction** at *low* degree (`w!`, independent of `m`).
   Techniques aimed at their bottleneck do not touch ours. **Structural at the level of
   problem statement, not at the level of method.** (§2)
3. **⚠ I must correct the framing in the commission.** The first fall degree assumption is a
   statement about the **cost of solving** a system, not about the **number of its solutions**.
   It is *not* the analogue of our residue. The genuine analogue is a different and less famous
   heuristic — the **decomposition-probability / relation-count heuristic** — and conflating the
   two would import the wrong lesson. (§3.1)
4. **The literature almost certainly does not contain what we need, for a reason we have
   already banked: direction mismatch.** Index calculus needs *typical* or *lower* bounds on
   solution counts (enough relations to collect); we need a *worst-case upper* bound. This is
   the same type error recorded for restricted sumsets in `THE_RESIDUE.md` §5. (§3.2)
5. **The most valuable transfer is a concrete counterexample target** (§4.3): failures of
   genericity in cryptography occur in *structured* families and are found *by construction,
   never by sampling*. Our analogue is sharp and testable: **does `V_{m,w}` ever acquire a
   component that is a torsion translate of a subtorus?** At `w = 2` I proved it cannot
   (`Q_m` is never binomial). **At `w ≥ 3` this is completely unexamined and is a live
   counterexample mechanism** — the more so since `sporadic_variety_m5_m6.md` §2.1 could not
   even establish absolute irreducibility there.
6. **The meta-observation is TWO-THIRDS right and I decline to endorse it as stated** (§5). The
   multivariate and index-calculus legs are genuine. The code-based leg is a different kind of
   assumption. And there is a disanalogy across all three that cuts against the comforting
   reading: **cryptography assumes genericity for random objects, where first-moment arguments
   deliver it on average; we need it for one explicit object, where they do not.**

---

## 1. Corpus check — the delta is everything

`grep -rin` over `notes/`, `experiments/`, and root `*.md`:

| term | hits |
|---|---|
| `semaev`, `summation polynomial` | **0** |
| `index calculus` / `index-calculus` | **0** |
| `ECDLP`, `elliptic curve discrete`, `factor base` | **0** |
| `first fall`, `first-fall`, `semi-regular`, `semiregular`, `degree of regularity`, `solving degree` | **0** |
| `gaudry`, `diem` | **0** |
| `Gröbner` / `groebner` | 1 (unrelated, see below) |
| `Weil descent`, `GHS` | 1 (unrelated, see below) |

**Two near-misses, both false:**

- `notes/stepanov_cube.md` §128 records "a dedicated recon (Weil descent/GHS, trace-zero/
  Frobenius towers, Garcia–Stichtenoth Kummer towers…)". This was a search for a **degree-
  reducing recursion under the fold `x ↦ x²`**, not index calculus. Its conclusion (*"the
  nearby descent/tower/Frobenius literatures optimize a different morphism — constant-field
  Frobenius `x↦x^q`, not multiplicative squaring on `μ_s`"*) is about a different question
  entirely. **Not a hit.**
- `notes/lit_2026_proximity_papers.md` §193 mentions a Gröbner elimination in a Diophantine
  non-vanishing check. Unrelated.

**`lit_sweep19` — the designated cross-domain elliptic-curve/coding/crypto sweep — does not
cover this.** Its section headers are: A Salié/Kloosterman moments, B folded RS list decoding,
C dual-BCH/Kasami weight distributions, D subgroup-curve incidence, E **STARK/FRI proximity
gaps**, F vanishing sums of roots of unity. The "cryptography" thread was STARK/FRI, i.e. the
*application* side of the prize, **not** elliptic-curve cryptanalysis. So the commission's
suspicion is confirmed: **this is a genuine, complete blind spot of the corpus.**

---

## 2. The dictionary

### 2.1 Semaev's object [RECALLED, standard]

For `E/𝔽_q` in Weierstrass form, the `m`-th **summation polynomial** `S_m(x_1,…,x_m)` is
characterised by

> `S_m(x_1,…,x_m) = 0` ⟺ there exist `y_i` with `P_i = (x_i,y_i) ∈ E(𝔽̄_q)` and
> `P_1 + ⋯ + P_m = O`.

`S_2 = x_1 − x_2`; `S_3` is the classical degree-2-in-each-variable form; and for `m ≥ 3`,
`S_m` is **symmetric**, of degree **`2^{m−2}` in each variable**, built by the resultant
recurrence `S_m = Res_X(S_{m−k}(x_1,…,x_{m−k−1},X), S_{k+2}(x_{m−k},…,x_m,X))`.

Index calculus (Gaudry; Diem) works over `𝔽_{q^n}` with **factor base**
`F = {P ∈ E(𝔽_{q^n}) : x(P) ∈ 𝔽_q}`. To decompose a random point `R` one solves
`S_{n+1}(x_1,…,x_n, x(R)) = 0` **with all `x_i` constrained to the subfield `𝔽_q`**, then Weil-
restricts to a polynomial system over `𝔽_q` and runs a Gröbner basis computation.

### 2.2 The correspondence

| | **Semaev / index calculus** | **ours (R7)** |
|---|---|---|
| ambient group | `E(𝔽_{q^n})`, elliptic | `μ_n ≤ 𝔽_p^×`, multiplicative, **split** (`n \| p−1`) |
| coordinate map | `x : E → 𝔸¹`, **2:1**, forgets `y` | identity — our "points" *are* the coordinates |
| relation encoded | `ΣP_i = O` — **one** condition | `e_1 = ⋯ = e_w = 0` — **`w`** conditions |
| the variety | `{S_m = 0}`, a hypersurface | `V_{m,w}`, complete intersection, codim `w` |
| symmetry | symmetric in all `m` variables | symmetric in `x_2,…,x_m` (after `a_1 = 1`) |
| **restriction** | coordinates in a **subfield** `𝔽_q ⊂ 𝔽_{q^n}` | coordinates in a **subgroup** `μ_n ⊂ 𝔽_p^×` |
| **degree** | **`2^{m−2}` per variable — exponential in `m`** | **`w!` total — independent of `m`** |
| what is counted | # decompositions of `R` over the factor base | `N_sp` = # sporadic collisions |
| **direction needed** | **lower / typical** (need enough relations) | **worst-case upper** |
| what fails | Gröbner cost blows up | no tool bounds subgroup points for `dim ≥ 2` |

### 2.3 Where it is tight, and where it breaks — honest verdict

**Tight.** At `w = 1` the correspondence is close to exact. Our condition `p_1(M) = 0` says
"`m` elements of `μ_n` sum to `0` in `(𝔽_p, +)`" — that is *precisely* a relation-search step:
decompose a target over a factor base, with the factor base being the subgroup `μ_n` and the
group being `𝔾_a`. So "count representations of a target as a sum of `m` factor-base elements"
is genuinely the shared skeleton, and `N_sp` genuinely is a relation count.

**Breaks, three ways, and the breaks matter:**

1. **Subfield vs subgroup — this is the whole difficulty and it does not transfer.** `𝔽_q` is
   an **additive** subgroup as well as multiplicative; it is `𝔽_p`-linear; Weil restriction
   turns "`x_i ∈ 𝔽_q`" into *polynomial equations* (`x^q = x`), which is exactly why the problem
   becomes a solvable algebraic system. `μ_n` is **not** additively closed, and "`x ∈ μ_n`" is
   `x^n = 1` — a single equation of degree `n = Θ(p^{1/2})`, i.e. degree comparable to the field
   size. That is precisely the "degree `Θ(n)` at challenge parameters" barrier already banked in
   `THE_RESIDUE.md` §5. **The restriction that makes index calculus tractable is the one we do
   not have.**
2. **Degree runs the opposite way, and it exonerates the variety.** Semaev's degree is
   exponential in `m`; ours is `w!`, *independent of `m`*. So our varieties are dramatically
   *better behaved*. The consequence is not encouraging but clarifying: **our difficulty
   provably is not the variety.** It is the subgroup. Any technique whose leverage comes from
   taming degree — which is most of the index-calculus toolkit — addresses a bottleneck we do
   not have.
3. **One condition vs `w`.** Semaev encodes a single group-law relation; we impose `w`
   independent power-sum conditions. Ours is far more over-determined, which is why our
   dimension is `m−1−w` rather than `m−1`.

> **Verdict: structural at the level of problem statement, suggestive-only at the level of
> method.** Both are "point count of an explicit symmetric variety on a structured subset", and
> that framing is genuinely shared and worth having. But the two problems are hard for
> *disjoint reasons* — degree there, subgroup here — and I would not describe the analogy as
> licensing any technique transfer. I decline to stretch it further.

---

## 3. What the literature actually bounds

**[RECALLED throughout — not verified this session. Treat as hypothesis.]**

### 3.1 ⚠ Correction: first fall degree is the wrong analogue

The commission proposes the **first fall degree assumption** (FFDA) as our parallel. I think
this is a misidentification, and an important one to fix:

- **FFDA is about algorithmic cost.** It asserts that the *degree of regularity* of the
  Gröbner computation is close to the *first fall degree* — the lowest degree at which a
  nontrivial degree drop occurs. It bounds **how expensive the solve is**. It says nothing
  about how many solutions there are.
- **Our residue is a counting statement.** `N_sp ≤ poly(n)`. There is no algorithm in it and no
  solving cost.

Index calculus *does* contain a counting-generic heuristic of exactly our shape, but it is a
different and less-celebrated one:

> **The decomposition-probability heuristic.** A random point `R ∈ E(𝔽_{q^n})` decomposes over
> the factor base `F` with probability approximately `|F|^m/(m!·|E|)` — i.e. **the number of
> solutions of the Semaev system with coordinates in `𝔽_q` behaves like the naive density
> count.** This is assumed, and it is the statement that makes the complexity analysis go
> through.

**That** is our analogue: it is exactly `MAIN = n^{m−1}/p^w`, the density main term that
`sporadic_variety_m5_m6.md` §4.2 measured our truth to track. So the parallel survives — but it
lands on the decomposition heuristic, not on FFDA. Getting this right matters because §4's
"failures of genericity" literature is largely about FFDA/semi-regularity, i.e. about the
*wrong* heuristic; lessons from it transfer to us only with care.

### 3.2 The direction mismatch — why the bound we want is probably not there

Index calculus needs the relation count to be **large enough**: the algorithm collects `≈|F|`
relations, so it needs a *lower* bound (or a typical-case estimate) on the number of
decompositions. An adversarial *upper* bound, uniform over all targets and all parameters, is
**of no use to a cryptanalyst and there is therefore no incentive to prove one.**

We need exactly the upper bound. This is the same type error the corpus already recorded for
Erdős–Heilbronn/restricted sumsets (`THE_RESIDUE.md` §5: *"bounds `|supp|` from below; we need
`max` from above; a type error, not a shortfall"*). **[DERIV]** I expect this to be the
finding, and it is a structural prediction rather than a guess: the literature optimises a
quantity we do not care about, in a direction we cannot use.

**One genuine exception to look for: Diem.** `[RECALLED, MODERATE CONFIDENCE]` C. Diem's
subexponential ECDLP over extension fields (*Compositio Math.* 147 (2011); and his work on
class groups of curves) is, as the commission says, the deepest and the most rigorous use of
this machinery — my recollection is that Diem **proves** rather than assumes several of the
counting statements the others assume, using dimension/Bézout arguments on the decomposition
variety. If so, the technique is worth extracting. But note the likely shape of such a proof:
*Bézout on a variety of known degree* — which is exactly the trivial bound `w!·n^d` we already
have, and which §3.2 of `sporadic_variety_m5_m6.md` showed is the binding bound for us at
`m ≥ 5`. **So even the rigorous end of this literature probably gives us only what we have.**
Flagged for verification, with expectation managed.

### 3.3 Names, and what I believe each contributes

| source | what I recall it does | confidence |
|---|---|---|
| Semaev, *Summation polynomials and the DLP on elliptic curves* (ePrint 2004/031) | defines `S_m`, the resultant recurrence, degree `2^{m−2}` | **high** |
| Gaudry, *Index calculus for abelian varieties…* (J. Symb. Comput. 2009) | decomposition attack via Weil restriction; `Õ(q^{2−2/n})` for fixed `n`; relies on decomposition heuristic | **high** |
| Diem, *On the DLP in elliptic curves* (Compositio 2011) | subexponential for `n ≈ log q`; the most rigorous analysis | **moderate** on the rigour claim |
| Faugère–Perret–Petit–Renault; Petit–Quisquater (ASIACRYPT 2012) | subexponential ECDLP over `𝔽_{2^n}` **under FFDA** | **moderate–high** |
| Shantz–Teske (2013, experimental) | experimental study; my recollection is it found the predicted complexity **not** borne out | **moderate** |
| Kosters–Yeo, *Notes on summation polynomials* | critical re-examination of the heuristics | **moderate**, details hazy |
| Huang–Kosters–Yeo (CRYPTO 2015) | **last fall degree** as a more robust invariant than first fall degree | **moderate** |
| Semaev (2015 ePrint), new claimed algorithm | claimed subexponential ECDLP; **my recollection is the analysis was disputed and did not stand** | **low–moderate — verify carefully before repeating** |

---

## 4. The cautionary parallel — the most valuable part, and it does survive

### 4.1 Genericity PROVED: Fröberg, and an exact structural match to our own result

Semi-regularity (Bardet–Faugère–Salvy) is, at bottom, **Fröberg's conjecture**: that a generic
sequence of forms has the smallest possible Hilbert function. Status **[RECALLED, high
confidence]**:

- **Proved for 2 variables** (Fröberg), **for 3 variables** (Anick), and in the "first
  nontrivial degree" case (Hochster–Laksov).
- **Open in general.**
- Some proofs (Stanley) go through the **Hard Lefschetz theorem** on the cohomology of
  projective space — a genuinely different technique from anything in this corpus.

> **[DERIV] The structural match is exact and worth recording.**
> ```
>   Fröberg:  genericity PROVED in low dimension (n ≤ 3), OPEN in general.
>   R7:       point count WORKS at dim 1 (m = 4), VACUOUS at dim ≥ 2 (m ≥ 5).
> ```
> Both are "the generic/expected behaviour is visibly true, provable by ad hoc means in the
> lowest dimensions, and open the moment dimension exceeds a small threshold." We independently
> derived our threshold (`d² < (m−1)/2`, giving `m = 4`) without knowing theirs. That two
> unrelated fields hit a wall at dimension 2–3 on the same shape of question is at least
> suggestive that the wall is about dimension, not about either subject.

**But the disanalogy is fatal for import, and I want it on the record.** Fröberg concerns
**generic** forms — a Zariski-open condition, so "almost all" is available and the theorems
prove things about a general member of a family. We need the statement for **one specific,
explicitly constructed** variety over **one specific** prime. Every proof technique in that
literature is a general-position argument. **None of them applies to a named object.** This is
the same wall as `THE_ROOT.md` §4.3's pseudorandomness remark, arrived at independently.

### 4.2 Genericity REFUTED: HFE, and why the known failure direction is the safe one

**[RECALLED, high confidence]** The canonical failure is **HFE**: Faugère–Joux (CRYPTO 2003)
broke HFE Challenge 1 because HFE systems are **not semi-regular** — their degree of regularity
is far *lower* than a random system of the same parameters. **Mechanism: a hidden univariate
structure over an extension field**, invisible in the public system, which creates early degree
falls. The Weil-descent systems in ECDLP are likewise highly structured and are widely believed
not to behave generically; this is what the last-fall-degree work responds to.

**Direction analysis — and this is the honest bad news for the counterexample hunt:** in every
failure I can recall, the hidden structure made the instance **weaker/easier/smaller** than
generic. Translated to us, "easier" means *fewer* solutions — the **safe** direction. The known
failure modes of cryptographic genericity therefore do **not**, as recalled, supply a mechanism
for anomalously *large* `Λ_max`.

So the commission's hope — that the crypto failure literature hands us a counterexample
mechanism — is **not** borne out by the direction of the known failures. I record this as a
negative rather than dress it up.

### 4.3 But there IS a concrete counterexample target, and it is ours, not theirs

The transferable lesson is methodological, and it is sharp:

> **Failures of genericity are found by construction in structured families, never by random
> sampling.** HFE was not discovered by testing random multivariate systems.

The corpus's own standing caveat is the matching vulnerability: `rem_extreme_value.md` §16,
*"`max_p N_sp` is a max over a finite prime sample, never over all `p`."* **Random sampling over
primes is precisely the search that would never have found HFE.**

And the mechanism, for us, is nameable. A component of `V_{m,w}` that is a **torsion translate
of a subtorus** would carry `≈ n^{dim}` subgroup points instead of `O(1)` — an anomalously large
`N_sp`, i.e. a counterexample. Status:

**⚠ SUPERSEDED 2026-07-21 by `torsion_translate_components.md`.** The hunt was carried out. The
table below is **wrong in its "EXCLUDED" rows**: absolute irreducibility rules out a torsion
translate being a *component*, but not `V` **containing** one, and containment is what matters for
counting — `V_{8,2}` contains the 1-dimensional coset `M = aμ_4 ⊔ bμ_4`. The mechanism is real at
every `w`. It is nevertheless **closed by a theorem**: every subtorus coset in `V_{m,w}` has
`dim ≤ ⌊m/(w+1)⌋ − 1 = O(1)` at challenge parameters, hence carries only poly(n) points, and the
maximal ones are exactly the condensate. Absolute irreducibility for `w = 3..7` is also now proved
there by monodromy. Read that note instead of this table.

| regime | is the mechanism excluded? |
|---|---|
| `w = 2`, all `m ≥ 4` | ~~EXCLUDED~~ **RETRACTED** — `Q_m` has `1 + r + r(r+1)/2` monomials, never binomial, so never a torsion translate; and it is absolutely irreducible so it has no proper components at all (`sporadic_variety_m5_m6.md` §2) |
| `w = 2`, bad reduction | **EXCLUDED [THM]** — the only degeneration is `p \| m`, where the Gram matrix `(I+J)/2` drops to rank `m−2 ≥ 3`; still absolutely irreducible for `m ≥ 5` |
| **`w ≥ 3`** | **NOT EXCLUDED — and entirely unexamined.** Degree is `w! ≥ 6`, the rank argument is unavailable, and `sporadic_variety_m5_m6.md` §2.1 could not even establish absolute irreducibility (Lang–Weil test inconclusive at reachable `p` for `w ≥ 4`) |

> **[ACTIONABLE] The counterexample search, stated precisely.** Determine whether `V_{m,w}` for
> `w ≥ 3` ever acquires a component that is a torsion translate of a subtorus of `𝔾_m^{m−1}` —
> either identically, or for special primes `p` (bad reduction). This is a finite,
> Gröbner-tractable question at small `(m,w)`, it has never been asked in this corpus, and a
> positive answer would be a **counterexample to the challenge**, which the commission rightly
> notes is worth at least as much as a proof.

Two caveats before anyone gets excited. (i) The corpus has already measured the multiplier group
of sporadics as trivial and found no subgroup descent (`THE_RESIDUE.md` §5), which is weak
evidence against such components existing. (ii) A component of this kind at `w ≥ 3` would have
to be compatible with the char-0 classification (Conway–Jones), which is complete and permits
only `μ_{d_0}`-coset exchanges — so any such component must be a purely characteristic-`p`
phenomenon, visible only for special `p`. That is a narrow target, but a *named* one, which is
more than the corpus had.

---

## 5. The meta-observation — assessed, and only partly endorsed

The proposal: post-quantum cryptography (code-based, multivariate, index calculus) rests on
unproven counting-generic assumptions of the same shape as our residue, so our failure is an
instance of a systemic gap rather than a local defeat.

**Leg-by-leg:**

| leg | assumption | same shape as ours? |
|---|---|---|
| **Multivariate** | semi-regularity = Fröberg's conjecture | **YES.** A genuine counting-generic statement about an explicit algebraic system, open in general, proved only in low dimension. The strongest leg. |
| **Index calculus** | decomposition probability (§3.1) — *not* FFDA | **YES, with the correction of §3.1.** As stated in the commission (via FFDA) it would be **NO**, since FFDA is about solving cost. |
| **Code-based** | hardness of syndrome decoding | **NO, not as stated.** This is a *computational hardness* assumption, not a counting one. |

**On the code-based leg specifically.** The relevant counting fact — that a random linear code
has ≈1 solution below the GV distance — is **provable** by a first-moment computation, not
assumed. What is assumed is that *finding* it is hard. That is a different kind of statement
and the two should not be merged. The corpus's proved identity `GV = Johnson`
(`THE_ROOT.md` §5) is real and I do not dispute it, but a **coincidence of thresholds is not an
identity of assumptions**. I decline to endorse "the correspondence is not loose" on the basis
of the threshold identity alone; that inference does not follow.

**And a disanalogy that runs through all three legs, which cuts against the comforting reading:**

> Cryptography assumes genericity for **random** objects — random systems, random codes, random
> instances — where first-moment and general-position arguments deliver the expected behaviour
> on average or for a Zariski-generic member. We need it for **one explicit, highly structured
> object** (`μ_n`, `n = 2^v`, one prime `p`), where none of those arguments apply, and where
> `THE_ROOT.md` §1 shows the structure is exactly what destroys the rigidity.

So the honest reframing is *narrower* than proposed, and slightly less flattering:

> **[DERIV, endorsed in this restricted form]** Two of the three cited pillars (multivariate
> semi-regularity; the index-calculus decomposition heuristic) do rest on unproven
> counting-generic assumptions structurally similar to our residue, and in the Fröberg case the
> "proved in low dimension, open beyond" boundary matches ours remarkably closely. To that
> extent our failure is an instance of a recognised systemic gap. **But we are on the harder
> side of it:** those fields need genericity for random objects and can often get it on average;
> we need it for a named object and cannot. Our problem is not merely an instance of the
> systemic gap — it is a *strictly harder* instance.

I would put this in a paper as motivation. I would not put it in as a defence.

---

## 6. Ledger

| item | tag |
|---|---|
| corpus has **zero** coverage of Semaev / index calculus / FFDA / semi-regularity; `lit_sweep19`'s crypto thread was STARK/FRI | **[VERIFIED by grep]** |
| `stepanov_cube.md`'s Weil-descent recon is about the fold `x↦x²`, not index calculus | **[VERIFIED]** |
| dictionary `V_{m,w}` ↔ `S_m`: shared skeleton "symmetric variety ∩ structured subset" | **[DERIV]** |
| break 1: subfield is additively closed and Weil-restrictable, subgroup is not — `x∈μ_n` is degree `Θ(√p)` | **[THM, elementary]** |
| break 2: their degree `2^{m−2}` exponential in `m`, ours `w!` independent of `m` — **our difficulty is provably not the variety** | **[THM, from `sporadic_variety_m5_m6.md`]** |
| verdict: structural at problem level, **no method transfer** | **[DERIV, my honest call]** |
| FFDA is about solving cost, **not** solution count — wrong analogue | **[DERIV — corrects the commission]** |
| the right analogue is the decomposition-probability heuristic = our density main term `n^{m−1}/p^w` | **[DERIV]** |
| literature needs *typical/lower* counts, we need *worst-case upper* — direction mismatch | **[DERIV, predicted; not yet literature-verified]** |
| Diem is the rigorous end; but his likely tool is Bézout, which we already have | **[RECALLED, moderate confidence — VERIFY]** |
| Fröberg proved for `n ≤ 3`, open beyond; matches our "dim 1 works, dim ≥ 2 vacuous" | **[RECALLED, high confidence]** |
| Fröberg proofs are general-position arguments — **inapplicable to a named object** | **[DERIV]** |
| HFE refutes semi-regularity; mechanism = hidden extension-field structure | **[RECALLED, high confidence]** |
| **known failure directions make instances EASIER, i.e. the safe direction for us** — no counterexample mechanism imported | **[DERIV — negative result]** |
| **counterexample target: does `V_{m,w}`, `w ≥ 3`, acquire a subtorus-translate component (identically or at special `p`)?** Excluded at `w=2` | **[ACTIONABLE, OPEN, never asked here]** |
| failures are found by construction, never by sampling — our `max_p` over finite prime samples is exactly the blind search | **[DERIV, methodological]** |
| meta-observation: **2 of 3 legs endorsed**; code-based leg rejected as a different kind of assumption | **[DERIV, partial endorsement]** |
| all of §§3–4 | **[RECALLED — NOT verified this session; see §7]** |

## 7. External-literature search prompt (for a human to relay)

> **(A) The counting bound.** In the elliptic-curve index-calculus literature (Semaev's
> summation polynomials `S_m`; Gaudry's decomposition attack; Diem's subexponential ECDLP over
> extension fields, *Compositio Math.* 147 (2011); Faugère–Perret–Petit–Renault;
> Petit–Quisquater ASIACRYPT 2012), is there any theorem giving a **uniform worst-case UPPER
> bound** on the number of solutions of `S_m(x_1,…,x_m) = 0` with all `x_i` restricted to a
> subfield `𝔽_q ⊂ 𝔽_{q^n}` — uniform over the curve `E`, the target point, and `q`? Or is the
> relevant statement always a heuristic *estimate* of the decomposition probability
> (`≈ |F|^m/(m!|E|)`), used in the lower/typical direction to guarantee enough relations?
> Specifically: **which of Diem's counting statements are theorems rather than assumptions, and
> what is the proof technique** — is it Bézout/dimension on the decomposition variety, or
> something stronger?
>
> **(B) Subgroup rather than subfield.** Is there *any* work counting solutions of Semaev-type
> or other explicit symmetric polynomial systems with coordinates restricted to a **multiplicative
> subgroup** `H ≤ 𝔽_p^×` (rather than a subfield)? This is our actual situation and I expect it
> to be absent.
>
> **(C) Failures of genericity, and their direction.** Catalogue known families where
> semi-regularity or the first-fall-degree assumption provably FAILS (HFE and Faugère–Joux
> CRYPTO 2003 is the known one; also Shantz–Teske's experimental study, Kosters–Yeo *Notes on
> summation polynomials*, Huang–Kosters–Yeo's "last fall degree", CRYPTO 2015). **For each, in
> which DIRECTION does the failure go** — does the hidden structure make the instance easier
> (lower degree of regularity, fewer solutions) or harder (excess solutions, positive-dimensional
> components where finiteness was expected)? Is there ANY documented case where structure
> produces *anomalously many* solutions rather than anomalously fast solving? Also: what became
> of Semaev's 2015 ePrint claiming a new subexponential ECDLP algorithm — was the analysis
> refuted?
>
> **(D) Proved genericity.** Current status of Fröberg's conjecture: which cases are proved
> (Fröberg `n=2`, Anick `n=3`, Hochster–Laksov first nontrivial degree, Stanley via Hard
> Lefschetz), and is there **any** technique in that literature that proves the expected Hilbert
> function for a **specific named** family of forms rather than for generic ones? That last point
> is the crux — general-position arguments are useless to us.
>
> **(E) Torsion translates in complete intersections.** For a complete intersection cut by the
> elementary symmetric polynomials `e_1,…,e_w` of `(1,x_2,…,x_m)` in `𝔾_m^{m−1}`: is there
> literature on when such a variety contains a translate of a positive-dimensional subtorus,
> especially in characteristic `p` where it may occur only for special `p` (bad reduction)?
> Relevant: Bombieri–Zannier, Aliev–Smyth, Zannier's *Some Problems of Unlikely Intersections*,
> and the effective torsion-anomalous literature.

*Companions:* `sporadic_variety_m5_m6.md` (the variety, its geometry, the `m ≤ 4` closure),
`THE_RESIDUE.md` §§2, 5 (formulation R7; the direction-mismatch precedent),
`THE_ROOT.md` §§4.3, 5 (pseudorandomness framing; `GV = Johnson`),
`rem_extreme_value.md` §16 (the finite-prime-sample caveat this note weaponises),
`lit_sweep19` (the cross-domain sweep that did **not** cover this).
