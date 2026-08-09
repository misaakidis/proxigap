# SCAN: the per-prime multiplier at n = 64, m = 8

Read-only. Ledger queried directly from `corpus/ledger.json` (794 claims). Nothing banked,
nothing committed. All computations below are exact integer arithmetic, scripts in the
session scratchpad, reproducible from the code quoted inline.

---

## 0. TWO BLOCKING CORRECTIONS TO STEP 0 — please read before anything else

**(i) Both of my previous scan files are GONE. Neither was ever committed.**

```
$ ls notes/SCAN_technique_sweep.md notes/SCAN_reach_to_last_orbit.md
ls: cannot access ...: No such file or directory
$ git log --all --oneline --diff-filter=A -- 'notes/SCAN_*'
(empty)
```

`git log --all` shows no commit ever added either file, `git stash list` is empty, and HEAD is
`2e08014` (R301 addendum). The two deliverables from my previous two tasks — including the
technique sweep you asked me to re-read in STEP 0 — **do not exist in the repository.** I
still hold their content in this session, so no work was redone; but if this scan is
committed the same way, it will be lost too. **Recommend committing this file before the
session ends.**

**(ii) `THE_RESIDUE.md` §5 has NOT been updated. It does not have nineteen classes.**

The file is byte-identical to what I read in my previous task (23,706 bytes, mtime Jul 21
18:18). §5 still contains **18 table rows = 17 distinct classes** (moment methods appears
twice, rows 1 and 15, with two different reasons). Neither R306's ghost/Witt class nor the
M-convexity kill I derived last task has been written into it. So:

- The ghost/Witt exclusion lives **only** in the ledger, as `THE.GHOST.WITT.ADAMS.FRAMING.IS.CLOSED...` (THM).
- The M-convexity/Lorentzian kill lives **nowhere** — it was in the lost file.

I have screened against the 17 classes actually present plus the ledger rows.

---

## 1. THE OBJECT IS ALREADY IN THE LEDGER — four rows, one of which names all three primes

You describe this as a sharp new object from four rounds of measurement. **It is banked,
under its own name, and has been for some time.**

| row | grade | operative sentence (verbatim) |
|---|---|---|
| `N8.P7937` | MEASURED | "p=7937 leads N_8(0) by 4.7x over the runner-up (23.5n vs 5n) and 21.4x over the counting mean - the same prime that maximises Exc/n^3, T and clustering at m=3. **The exceptionality survives changing m from 3 to 8**" |
| `P7937.FOURTH` | MEASURED | "p=7937 leads max_j T_j by 4x (8 against <=2 at every other n=64 prime) and is NOT the smallest window prime, so it is not a p_min bias artifact. **Fourth statistic it leads**, after Exc/n^3, T, and N_8(0) at m=8" |
| `N8.SHORT.ORBITS` | MEASURED | "N_8(0)/n is NOT always an integer: 4.5 at p=4993 and 23.5 at p=7937 (n=64). So sporadic orbits at m=8 have nontrivial dilation stabiliser" |
| `THE.EXCEPTIONAL.SET.DENSIFIES.WITH.N.NOT.THINS.AND.THE.MINIMAL.VECTOR.STOPS.GENERATING.THE.IDEAL.AT.N64` | MEASURED | "at n = 64 the squared minimum takes THREE values, 3, 4 and 5, and **lambda^2 = 3 HOLDS EXACTLY AT THE THREE PRIMES WHERE THE MINIMAL VECTOR GENERATES Lambda_1 (7937, 14657, 15809)**, 3/3 and 46/46 the other way" |

`N_8(0)` **is** your fibre count. The last row **names your exact three primes**, in a full
window of 49 primes, 3/3 and 46/46 — and it does so through a *lattice* criterion, which is
the mechanism you are asking for. Your measurement is a fourth independent confirmation of a
banked anomaly, not a new one.

⚠ Note also `N8.SHORT.ORBITS`: `N_8(0)/n = 23.5` at 7937 is **not an integer**, so sporadic
orbits have nontrivial dilation stabiliser. Any multiplier model that assumes free μ_n-orbits
is already refuted for this cell.

---

## 2. THE MECHANISM, VERIFIED HERE — short characteristic-p relations, Lam–Leung, and a finite norm ledger

I reproduced the selection of the three primes from first principles, exactly.

### 2.1 The banked λ²=3 criterion is a 3-term vanishing sum of roots of unity mod p

`Λ_1 = {c ∈ Z^{32} : Σ_r c_r ζ_64^r ≡ 0 mod p}`. Squared minimum 1 and 2 are impossible
(shown by hand: `ζ^{a−b} = ∓1` needs `a−b ≡ 32 (mod 64)`, unreachable for `a,b ∈ [0,31]`), so
**λ² = 3 ⟺ ∃ distinct a,b,c and signs with `±ζ^a ± ζ^b ± ζ^c ≡ 0 (mod p)`** — a **weight-3
vanishing sum of 64th roots of unity mod p**.

Direct search over all 65 admissible primes (one fixed ζ per p; the family is Galois-stable so
this is exhaustive):

```
primes admitting a 3-term ±1 vanishing sum of 64th roots of unity mod p:
   193, 257, 449, 641, 7937, 14657, 15809      (7 of 65)
```

Restricted to the banked window `[n², 4n²] = [4096, 16384]` this is **exactly
{7937, 14657, 15809}** — reproducing the banked row's 3/3 and 46/46 independently, by a
different method than the row used.

### 2.2 Lam–Leung is what makes these relations characteristic-p-only, and it IS banked

**Answer to your direct question: yes, Lam–Leung is banked — including the mod-p version, with
the primary source.** The owning row is
`THE.MARKER.ROW.COORDINATE.IS.INFORMATION.NEUTRAL.THE.LEVEL.VALUATION.IS.A.NULL.AND.THE.13.ROW.LEMMA.HAS.A.1996.PEDIGREE`
(**MEASURED**), verbatim:

> "the mod-p Lam-Leung is NOT a coinage but **arXiv:math/9605216 BY LAM AND LEUNG THEMSELVES** (primary-verified in the scanner's prior-session cache), whose **Theorem 1.1** gives the char-0 weight set as N p_1 + ... + N p_r, whose **Theorem 1.3** says W_p(m) contains all integers >= d+1 for d = (p^k-1)/m, and whose **Theorem 2.6** is the one clean case (m = l^a with Phi_m IRREDUCIBLE mod p gives W_p(m) = N p + N l); MANN MIS-CITATION PREVENTED"

Four further rows use the char-0 half: `CODE.CRYSTAL.GENERAL.DEFINITION` (THM) — "Lam-Leung
classifies vanishing sums of m-th roots of unity with NON-NEGATIVE coefficients... which is the
q = 1 UNSIGNED analogue of d0, not the generalization of it";
`CONFINEMENT.IS.UNSIGNED.HARITH.AND.CHEAP` (MEASURED) — "In CHAR 0 harith_conf is a THEOREM by
R38's own shell descent plus Lam-Leung"; `SHELL.DESCENT.EXACT.AND.DEFICIT.INVARIANT` (THM) —
"Lam-Leung degenerates to precisely this. **BUT THIS IS CHARACTERISTIC ZERO**";
`SYMPLECTIC.FRAME.IS.FINITE...` (DERIV) — "our statement's characteristic-zero version is TRUE
at 2-power dimension (R40.1, via Lam-Leung's classification)".

**The relevant consequence:** `n = 2^6`, so Theorem 1.1 gives char-0 weight set `N·2` — **only
even weights vanish in characteristic zero.** Weight 3 is odd, hence `α = ±ζ^a ± ζ^b ± ζ^c` is
**nonzero in Z[ζ_64]** for every choice. Theorem 2.6 does not apply here (it needs Φ_m
irreducible mod p; ours splits completely, `p ≡ 1 mod 64`), and Theorem 1.3's guarantee starts
at weight `(p−1)/64 + 1` — 125 at p = 7937, far above 3. **So Lam–Leung tells us these
relations cannot exist in char 0 and does not tell us which primes admit them mod p.** That
last question is answered by the norm ledger.

### 2.3 The primes are a FINITE NORM LEDGER — computed exactly

`α ≠ 0` in `Z[ζ_64]`, so the relation holds mod p **iff the prime above p divides α**, i.e.
`p | N(α)`. I computed `N(α) = det(mult-by-α on Z[x]/(x^32+1))` by fraction-free Bareiss over
the whole weight-3 family:

```
distinct |Norm| values over the weight-3 family: 24
any zero norm (would contradict Lam-Leung)?      False
primes ≡ 1 mod 64 dividing some weight-3 norm, ≤ 16384:
   [193, 257, 449, 641, 7937, 14657, 15809]      <-- identical to the direct mod-p search
full list (any size), first 20:
   193, 257, 449, 641, 7937, 14657, 15809, 21569, 27457, 33409,
   48449, 63361, 65537, 65921, 204353, ...
```

**Exact agreement between the norm prediction and the direct search**, and the "no zero norm"
line is a computational confirmation of Lam–Leung on this family. So the multiplier primes are
**not a density-zero mystery — they are the prime factors of a fixed finite list of 24
integers, computable in advance, independent of p.**

This is structurally identical to the banked
`THE.NORM.LEDGER.IS.AN.EXACT.REFORMULATION.AND.THE.N16.CRASH.IS.LEDGER.EXHAUSTION.BUT.THE.CUTOFF.IS.VACUOUS.AT.THE.PRIZE`
(**MEASURED**): "the sporadic norms are a FIXED FINITE list of NONZERO integers; therefore for
admissible p above every prime factor of that list, N(p) = 0 NECESSARILY, for every p, tested
or not."

### 2.4 The mechanism transfers to your actual two-condition object, and selects your three primes

Your object has **two** conditions (`p_1` and `p_2`), and a difference of two 8-subsets is a
**balanced** `{−1,0,1}` vector — support must be **even**. I searched for the minimum-support
balanced relation killing both power sums, **excluding characteristic-zero solutions** (tested
exactly: `(x^32+1) | P(x)` and `(y^16+1) | Q(y)`).

Two findings, the first a sanity check:

- **Support 4 is always available and is always char-0** — the μ₄-coset. This is exactly
  `THE_RESIDUE.md` §3, "collisions in characteristic zero are exactly `μ_{d_0}`-coset
  exchanges, `d_0` = least power of two exceeding `w`" with `w = 2, d_0 = 4`. My first run
  (before filtering) returned min 4 at all 65 primes, which is that theorem reappearing.
- **After filtering, the genuinely mod-p minimum is 6 or 8** — never 4.

Minimum support does *not* isolate your primes (16 of the 49 large primes reach 6). **The
count does.** Number of sporadic (non-char-0) balanced support-6 relations, over the 49 primes
`p > n² = 4096`:

```
   p =  7937   count = 960     <<<< ANOMALOUS
   p = 15809   count = 224     <<<< ANOMALOUS
   p = 14657   count = 160     <<<< ANOMALOUS
   p =  5441   count = 128
   p =  5953   count = 128
   p =  4481, 4673, 4993, 6337, 6977, 7489, 7873, 8641, 9473, 12289, 14401   count = 64
   33 further primes             count = 0
```

**Your three anomalous primes are exactly the top three, and 7937 leads by a factor of 4.3
over the runner-up** — matching `N8.P7937`'s banked "leads by 4.7x over the runner-up" and
matching your reported excess ordering, where 7937's excess (7.09 / 8.25 / 13.66) is far above
14657's (5.4) and 15809's (4.8).

**And this is precisely why the multiplier is species-blind.** A relation δ acts by
`S ↦ S Δ δ`. That map is defined on *every* 8-subset with the right local pattern, regardless
of which characteristic-zero stratum `S` belongs to; the number of `S` it applies to is
`C(64−6, 8−3)`, the same for every stratum. **δ acts on the syndrome map, not on any property
of the configuration — which is your key structural fact, derived rather than assumed.**

### 2.5 What I could NOT confirm — stated plainly

- **I did not reproduce your fibre measurement.** `C(64,8) ≈ 4.4 × 10⁹`; exhaustive enumeration
  was out of budget here. My confirmation is **structural** (which primes, and why), not a
  replication of your excess factors.
- **The count is a selector, not yet a quantitative predictor.** Two gaps: (a) 14657 has 160
  relations and excess 5.4 while 15809 has 224 and excess 4.8 — **the ordering inverts between
  the two close primes**; (b) 5441 and 5953 have 128 relations and are *not* flagged anomalous,
  while 160 is. I have no account of where the threshold between 128 and 160 comes from, and
  I am not going to invent one. A model predicting the *magnitudes* is not established.
- The chain "weight-3 relation ⟹ large support-6 count" is **observed** (all three weight-3
  primes in the window are the top three by count; none of the 64/128-count primes is a
  weight-3 prime) and **not derived**. Plausible mechanism: a weight-3 relation generates many
  weight-6 relations by multiplication and combination. Unverified.

---

## 3. CANDIDATE-BY-CANDIDATE SCREENING against the banked spec

Screened against `THE.WALLS.ARE.THE.SPEC.FOUR.CONSTRAINTS` (DERIV) + `JOHNSON.THREE.CONSTRAINTS`
(THM), as instructed, plus §5's 17 classes.

### C-1. Vanishing sums of roots of unity / Lam–Leung — **ALREADY BANKED; is the mechanism, buys zero**
Mechanism: classify which weights of vanishing sums are possible; char 0 gives even weights
only at `n = 2^v`, so odd-weight relations are char-p-only. **Already in the corpus** (§2.2,
six rows, primary source arXiv:math/9605216 — https://arxiv.org/abs/math/9605216). **This is
the correct explanation of the multiplier.** Spec: satisfies **structural** (it is a theorem,
not an estimate), **split-seeing** (it identifies individual relations, not a total),
**p-specific** (the whole content is which p divides which norm), **trivial-decomposition-surviving**
(nothing here uses Frobenius). It passes all four banked constraints — *as an explanation*.
**But its payoff is priced at zero**, see §4.

### C-2. Norm-divisibility / the finite ledger — **ALREADY BANKED, priced BIT-GAIN 0.0000**
Mechanism: the multiplier primes are the prime factors of finitely many fixed nonzero
cyclotomic norms. Row: `THE.NORM.LEDGER.IS.AN.EXACT.REFORMULATION...CUTOFF.IS.VACUOUS.AT.THE.PRIZE`
(MEASURED). Its fence is decisive and must be carried: "**THE REFORMULATION IS q = 1 ONLY**; at
the prize's q = 4096 the ledger of integers does not exist and its replacement is
unconstructed"; "its one inequality is vacuous at the prize by ~10.5 million bits";
"**BIT-GAIN 0.0000**". Note your object is `w = q = 2`, so it is *not* the `q = 1` case the
ledger was proved for — my §2.4 computation is evidence the ledger structure extends to
`q = 2`, which is a small genuine extension of that row's scope, and **nothing more**.

### C-3. Lang–Weil / Weil II / Katz — extra components becoming F_p-rational — **no class fully covers it, but it is REFUTED BY MEASUREMENT here**
Mechanism: excess over the main term as failure of absolute irreducibility, or geometrically
irreducible components acquiring F_p-rationality at special primes. This would be the right
shape for a species-blind multiplier. **But it is not what is happening**: the excess is
produced by explicit short lattice relations whose existence is a *divisibility* condition on a
fixed integer, not by a change in the component structure of a variety — and the number of
components of a fixed variety over `F̄_p` does not depend on `p` for all but finitely many `p`
in a way that reproduces a *finite explicitly-computable* prime list of the norm-factor shape.
Corpus status: Lang–Weil is a **REGISTERED TARGET on an OPEN row**, not a result —
`THE.VALUATION.GAP.AND.THE.INCREMENT.LEMMA.ARE.REGISTERED.TARGETS.AND.THE.PRIMES.ANALOGY.IS.CLOSED`
(**OPEN**), and `THE.TWO.INFINITIES.DISAGREE.AND.HARITH.LIVES.IN.THE.GAP.THE.PRIZE.PATH.AVOIDS.THE.LANG.WEIL.REGIME`
(DERIV) says the prize path **avoids** the Lang–Weil regime. Also §5 row 2 kills the
exponential-sum family: "degree Θ(n) at challenge parameters; completed Weil vacuous for every
w ≥ 1". **Dead, and additionally unnecessary — the phenomenon is explained without it.**

### C-4. Character sums over multiplicative subgroups (Heath-Brown–Konyagin, BGK) — **covered by §5 row 2 and by a banked deficit**
Mechanism: nontrivial cancellation in `Σ_{x ∈ μ_n} χ(x)` beyond Weil. Covered by `COUNTING.FRAME.UNGATED.LP.LIVE`
(MEASURED), verbatim: "STEPANOV GATED... subgroup versions (Heath-Brown-Konyagin, Burgess) need
exponent >= 0.25 against our 0.078, deficit 0.172 in the exponent". Glibichuk–Konyagin is
banked in `THE_RESIDUE.md` §0 as "the record on Conj 1.12's own (support, w=1) turf" —
i.e. explicitly on a **neighbouring, disjoint** parameter range. **Dead on the exponent
deficit.** Also fails **split-seeing**: a character-sum bound is a *total*.

### C-5. Chevalley–Warning and refinements for symmetric systems — **covered, twice**
Covered verbatim by `COUNTING.FRAME.UNGATED.LP.LIVE`: "the system is LINEAR in the indicators
so sum of degrees = q = 4096 < n = 2^20 and CW yields only 'p divides the number of F_p^n
solutions', trivially true for a linear system and silent on {-1,0,1}-solutions". Additionally
CW gives a **congruence on a total**, so it fails **split-seeing** outright. **Dead.**

### C-6. "Exceptional primes" for a fixed variety / Galois representation — **NO CLASS COVERS THIS, and it is the honest general name — but it is the wrong shape here**
Mechanism: a density-zero set of primes where an equidistribution statement fails (Serre's
exceptional primes for a Galois representation; supersingular primes; etc.). No §5 class covers
it and no ledger row names it — **genuinely un-swept**. Spec: plausibly satisfies **p-specific**
and **split-seeing**; **unverified on structural**; **fails trivial-decomposition-surviving**
in every concrete instance I know, because exceptional-prime phenomena are defined by the image
of Frobenius in a Galois group, and ours is trivial (`p ≡ 1 mod n` ⟹ splits completely). More
decisively: **the exceptional-prime framework produces sets defined by a congruence or a
Chebotarev condition — infinite sets of positive density. Our set is finite and is a list of
norm factors.** Those are different objects. Recorded as swept, named, and not applicable.

### C-7. Your flagged Chebotarev question — **the paragraph you asked for**

You are right that the §5 exclusion is about reducing *configurations* and that a *point count*
might be different. **My finding is that the distinction does not rescue anything here, and the
exclusion's reason survives verbatim.**

§5 row 7 reads: "Chebotarev / reduction | sporadics are genuinely char-`p`; no char-0
configurations exist to reduce (Conway–Jones: `n = 2^v` has no cube roots of unity)". The
mechanism I verified **agrees with this and sharpens it**: the elements `α = ±ζ^a ± ζ^b ± ζ^c`
are **nonzero in characteristic zero** (Lam–Leung, verified — no zero norm in 24 values), and
the sporadic exists *precisely because* `p | N(α)`. So there is indeed **no char-0
configuration being reduced** — the char-0 object is a *nonvanishing* algebraic integer, and
what happens mod p is its *divisibility*, not its reduction.

That is why the phenomenon is a **norm ledger and not a Chebotarev condition**: the set
`{p : p | N(α)}` for a *fixed* α is finite, whereas Chebotarev describes infinite
positive-density sets cut out by Frobenius conjugacy classes. Here Frobenius is trivial
(`p ≡ 1 mod n`) and carries no information — exactly banked constraint (4). **Verdict: the
distinction you drew is real, the point-count side is genuinely not covered by the
configuration-reduction exclusion, and it still yields nothing, because the correct home is
the norm ledger, which is banked at BIT-GAIN 0.** This is a case where the exclusion's
*conclusion* is right for a *different* reason than its stated one — worth recording.

---

## 4. WHY THIS EXPLAINS THE ANOMALY AND STILL BUYS NOTHING

The mechanism is real, verified, and **priced at zero at the prize** by rows already banked:

1. **It is `q`-local and does not scale.** The norm ledger is proved for `q = 1`; I extended
   the *structure* to `q = 2` computationally at one `n`. At the prize `q = 4096` the row's own
   fence says "the ledger of integers does not exist and its replacement is unconstructed."
2. **The cutoff it produces is vacuous at the prize** "by ~10.5 million bits" (same row).
3. **It is an identity, not a bound.** Same row: "AN IDENTITY RESTATES ITS SUBJECT RATHER THAN
   BOUNDING IT." Knowing *which* primes are exceptional at `n = 64` does not bound `Λ_max`.
4. **The direction is wrong for harith.** These primes are where sporadics are *more* numerous.
   A theory of the multiplier explains *excess*, i.e. it locates counterexamples to smallness —
   it is a tool for showing `Λ_max` is **large**, and harith needs an **upper** bound. This is
   §5's restricted-sumsets reason ("direction mismatch: bounds support from below, we need max
   from above") reappearing.
5. **Banked warning, directly on point.** The owning row's own note:
   "**going to the NEXT n killed two results that looked structural at n = 32.** Both the
   'minimal vector generates the ideal' theorem and the lambda^2 in {4,5} dichotomy were n = 32
   artifacts. **Anything measured at a single n should be assumed to be about that n until a
   second n is run.**" Your multiplier is measured at **one n**. Before any of this is treated
   as structural, **run n = 128.** That is the cheapest decisive test available and it is
   pre-registered by the corpus's own methodology.

---

## 5. Domains swept and found empty (recorded so the next round does not re-sweep)

| domain | result | reason |
|---|---|---|
| Lam–Leung / vanishing sums of roots of unity | **pre-banked, and IS the mechanism** | 6 rows incl. mod-p version, primary source arXiv:math/9605216 |
| norm-divisibility / finite ledger | **pre-banked** | `THE.NORM.LEDGER...` — q=1 only, BIT-GAIN 0.0000 |
| Lang–Weil / Weil II / Katz equidistribution | **empty** | registered target on an OPEN row; prize path avoids the regime; §5 row 2; and the phenomenon is explained without it |
| character sums over subgroups (HBK, BGK, Glibichuk–Konyagin) | **empty** | exponent deficit 0.172 (banked); output is a total ⇒ fails split-seeing |
| Chevalley–Warning + refinements | **empty** | system is linear in indicators; yields a congruence on a total |
| exceptional primes for a variety / Galois rep | **empty** | needs nontrivial Frobenius; produces positive-density sets, ours is a finite norm-factor list |
| Manin–Mumford / unlikely intersections in G_m | **empty (re-confirmed)** | over `F̄_p` every point is torsion; char-p repair is Frobenius-based, ours trivial |

---

## 6. Ranked first

**The mechanism in §2 — short characteristic-p relations selected by a finite norm ledger, with
Lam–Leung supplying the nonvanishing — and I rank it first because it is not a candidate, it is
the answer, and it is verified rather than proposed.**

It reproduces your three primes twice by independent routes (weight-3 relations mod p; sporadic
support-6 relation counts), it reproduces the banked `λ² = 3` rule 3/3 and 46/46, it agrees
numerically with `N8.P7937`'s banked "4.7× over the runner-up" (I get 4.3×), and it **derives**
your key structural fact — species-blindness — rather than assuming it: a relation δ acts by
`S ↦ S Δ δ` on every configuration with the right local pattern, independent of stratum.

**But the honest headline is the second half.** The question "what mathematics explains the
multiplier" has an answer, the answer was already in the corpus in four rows, and the answer is
banked at **BIT-GAIN 0.0000** at the prize because the ledger is `q = 1`-only and vacuous at
`q = 4096` by ten million bits. The one action I would put ahead of any further literature
search is the corpus's own pre-registered test, quoted above: **run n = 128.** Two results that
looked structural at n = 32 died at n = 64; this one is measured at n = 64 alone.

---

## 7. File written, and one environment note

`/home/user/proxigap/notes/SCAN_per_prime_multiplier.md` (this file). Nothing banked, nothing
committed, ledger untouched. **Please commit — my two previous scan files were lost (§0.i).**

Environment: the **Wolfram MCP server requires authentication** and is unusable in this
non-interactive session. It was not needed (all arithmetic was done exactly in Python), but if
you want symbolic cyclotomic-norm work in a future round, authorize it via claude.ai connector
settings or `/mcp` in an interactive session first.

**Sources:**
- [T.Y. Lam and K.H. Leung, *On vanishing sums of roots of unity*, arXiv:math/9605216](https://arxiv.org/abs/math/9605216) — Thm 1.1 (char-0 weight set `Np_1 + … + Np_r`), Thm 1.3 (`W_p(m) ⊇ {≥ d+1}`, `d = (p^k−1)/m`), Thm 2.6 (`Φ_m` irreducible mod p ⇒ `W_p(m) = Np + Nl`). Cited here from the banked row's primary verification, not re-fetched.
