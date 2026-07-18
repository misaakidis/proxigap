# The Descent Certificate roadmap (operative, 2026-07-17)

*Supersedes the priority stack of `DIRECTION.md` (which now points here).
Joint object of proxigap and `rs-mca/`: the adjacent-staircase resolution
of \(\delta^*_C(2^{-128})\) for deployed smooth rows. Status tags as in
CORPUS.*

## 0. The core question, reduced

Per deployed row the prize question is one integer comparison
\[
U(a_0+1)\;\le\;B^*\;<\;L(a_0),
\]
with the unsafe staircase \(L\) certified (rs-mca Papers A/D; KoalaBear
\(a_0=1116047\), margins 3–22 bits). The open object is the **complete
safe upper ledger** \(U(a_0+1)\) as an exact integer. No `poly(n)` slack
survives the margins; no averaged-over-\(p\) analytic input exists
(three literature passes). Therefore: structural theorem + finitely many
exact certificates at the deployed prime.

## 1. Step 1 — coordinate merge [DERIV; list ledger done, others to write]

**Merge Lemma (list ledger).** For a word \(r\) on \(\mu_n\), degree
\(<k\), agreement \(A\ge k\): codewords with agreement set
\(S\), \(|S|\ge A\), are in bijection (Prony/Berlekamp–Massey duality,
via the \(\mu_n\)-DFT) with kernel vectors of the Hankel system
\(H_{t,j}(\hat s(r))\) built from the fixed syndromes
\(\hat r_k,\dots,\hat r_{n-1}\), that pass the validity filters
(locator \(\Lambda\mid X^n-1\) with distinct roots; value consistency).
The exact dictionary:

| Link A (`linkA_quenched_transfer.md`) | v12 Hankel (`rs-mca/towards-prize.md` §4) |
|---|---|
| excess \(g\) | \(t=A-k\) (row count) — **equal**: the \(g\) divided-difference syndromes *are* the \(t\) Hankel rows |
| co-agreement \(n-a\) | \(j=n-A\) (column count \(-1\)) |
| \((m{+}g)\)-subsets \(S\) | complements of locator root sets |
| interpolation bijection | Prony/BM duality |
| syndrome vanishing \(\mathrm{Syn}_{0..g-1}(S)=0\) | \(\lambda\in\ker H_{t,j}\) |
| "\(r|_S\) on a curve" filter | \(\Lambda\mid X^n-1\) + Cramer validity |
| curve sector of the rung | degree-2 power-curve ledger (Paper B v4) |

**Regime preservation under descent [DERIV].** The rung halves
\(n\to n/2\), \(A\to A/2\), \(k\to\lceil k/2\rceil\), hence
\(t\to\approx t/2\), \(j\to j/2\): **both Hankel dimensions halve and the
underdetermined ratio \(t/j\) is preserved.** The descent therefore never
leaves the prize band; it transports the underdetermined census from
deployed \(n\) (intractable) to \(n\le64\) (exhaustible), which is
exactly what the assembly in Step 3 needs. MCA/line version: apply the
rung per slope \(z\) to the pencil \(u+zv\) (evenness of the pair
required — fiber words qualify). **CA and line Merge Lemma variants:
written in `merge_lemma_CA_line.md` [DERIV]** — ledgers kept separate;
evenness of *both* pencil words needed for slope-uniform even-word Cor. 1;
two-word identity applies without evenness but with \(z\)-dependent odd
parts.

## 2. Step 2 — the rung theorem [THEOREM — see `rung_theorem.md`]

**Status 2026-07-18: written and proved at submission rigor in
[`rung_theorem.md`](rung_theorem.md)** (general words, all thresholds,
odd-\(a\) handling, E-type lemma with the \(m\le5\) enumerator scope
and the generalized \(a\ge m+2E_{\max}\) form, Lean statement sketch).
The subsections below are retained as the original derivation record.

**Setting.** Level \(n\) (power of two), even received word \(r\)
(\(r(-x)=r(x)\); all fiber words through \(x^t\), \(t\ge2\) even,
qualify), codeword degree \(<m\), threshold \(a\) even. Push-down word
\(\tilde r(y):=r(\sqrt y)\) on \(\mu_{n/2}\) (well defined by evenness).

**Decomposition.** Write \(c(x)=q_0(x^2)+x\,q_1(x^2)\),
\(\deg q_0\le\lfloor(m-1)/2\rfloor\), \(\deg q_1\le\lfloor(m-2)/2\rfloor\).

**(a) Even sector — exact bijection [DERIV].** \(q_1=0\): agreement
pairs \(\{\pm x\}\) act jointly, \(\mathrm{agr}_n(c,r)=2\,
\mathrm{agr}_{n/2}(q_0,\tilde r)\). Hence
\[
\Lambda^{\mathrm{even}}_a(n,m;r)\;=\;\Lambda_{a/2}\bigl(n/2,\;
\lfloor(m{-}1)/2\rfloor{+}1;\;\tilde r\bigr).
\]

**(b) Mixed sector = curve census one level down [DERIV].** \(q_1\ne0\):
at \(y=x^2\in\mu_{n/2}\), the pair \(\{\pm x\}\) contributes
\[
2\cdot\mathbf 1\{q_1(y)=0\wedge q_0(y)=\tilde r(y)\}
\;+\;
\mathbf 1\{q_1(y)\ne0\wedge(\tilde r(y)-q_0(y))^2=y\,q_1(y)^2\}
\]
agreements. So the mixed count is a **norm-form / curve-MCA census at
level \(n/2\)**: solutions of \(P(y):=(\tilde r-q_0)^2-y\,q_1^2\)
vanishing on enough of \(\mu_{n/2}\), \(\deg P\le 2(m'-1)+1\). The rung
closes on objects rs-mca Papers B/D already treat (degree-2 power-curve
ledgers).

**Rung theorem (target statement).**
\[
\Lambda_a(n,m;r)\;=\;\Lambda_{a/2}(n/2,m';\tilde r)\;+\;
\mathrm{Curve}_a(n/2;\tilde r),
\]
an identity (not an inequality) under the even-word hypothesis, with
\(\mathrm{Curve}\) the explicit norm-form census. The *theorem work* is
bounding \(\mathrm{Curve}\) by (i) condensate families (pair linear
algebra, gated by \(v_2(p-1)\) at level \(2n\)) and (ii) a gas term
certified by the weight-\(\le M\) spectrum census at the deployed prime.
Prefix-fiber rigidity (rs-mca, proved) is the rigidity input per rung.

## 3. Step 3 — assembly [certificates]

Band depth \(\approx6.7\times10^4\) becomes \(\log_2\) rungs
(\(\approx16\) for deployed rows). \(U(a_0+1)=\) base case (\(n\le64\),
exhaustive/certified on both sides) \(+\) per-rung Curve certificates at
the deployed prime. KoalaBear first (22-bit slack); Mersenne-31
(3.3 bits) only once tight.

## 4. Step 4 — verification

The rung theorem is Finset/Vieta algebra (Lean target, EnergyIdentity
style; candidate for the UlamAI-Prover pipeline). Curve certificates ship
in the v12 Hankel packet grammar with replayable scripts.

## 4.5 Scope caveats and novelty audit (added after skeptical review)

**(i) Even-word restriction — REPAIRED at the identity level
(2026-07-17, `verify_rung2w.py`) [DERIV + FACT-C].** For **arbitrary**
\(r\) on \(\mu_n\), write \(r(x)=r_e(y)+x\,r_o(y)\), \(y=x^2\)
(pointwise pair split, char \(\ne2\)); with \(A=q_0-r_e\),
\(B=q_1-r_o\), the pair \(\{\pm x\}\) contributes
\(2\cdot\mathbf1\{A(y)=B(y)=0\}\) (interleaved agreement) \(+\)
\(\mathbf1\{A^2=yB^2,\,(A,B)\ne0\}\) (norm-form point). Hence the
**two-word rung identity**, valid for all words and all thresholds:
\[
\Lambda_a(n,m;r)=\#\Bigl\{(q_0,q_1):\;
2\,\mathrm{agr}^{(2)}\bigl((q_0,q_1),(r_e,r_o)\bigr)+S\ge a\Bigr\},
\]
i.e. the descent target for general words is the **2-interleaved RS code
at level \(n/2\)** — exactly the interleaved-list objects of the rs-mca
ledgers and the Lean track's m-way lift. The even-word rung is the case
\(r_o=0\). Iterating doubles interleaving arity per rung (the full
recursion is the FFT decimation of the census); the per-rung
certificate obligation is unchanged in kind (the \(S\)-sector).
**Verified: 8/8 word/class combinations at \((32,5,a{=}6)\), exact
member-by-member accounting**, including pure-random words; the
pure-interleaved (\(S{=}0\)) sector shrinks gracefully with odd-noise
distance from evenness (\(349\to170\to\sim4\) members at \(1/4/16\)
perturbed pairs) — the condensate lives in the interleaved sector, as
the structure predicts. Remaining for the worst case: the interleaved-code curve
enumerator (the \(\deg q_1\le1\) exhaustiveness argument generalizes
per component — note it **breaks for \(m\ge6\)** — audit-corrected from the earlier \(m\ge7\) claim, `lit_verify_dyadic_object.md` R1 — and needs the generalized \(C(n/2,a-2E_{\max})\cdot2^{a-2E_{\max}}\) form there). **Subcritical check for general words [FACT-C]: at
\((32,5,a{=}10)\) both the pure-random and the odd-perturbed word give
\(\Lambda=0\) — empty list, empty \(S\)-sector.** Combined with the
even-word runs, the complete subcritical picture at this instance:
survivors exist only for even words and only in the interleaved
(condensate) sector; general words have nothing. The gap is no longer a
scope restriction but a bounded work item.

**(ii) Novelty — audited (`lit_verify_dyadic_object.md`, c2373f6)
[FACT-L].** The even/odd split is the FRI fold and rs-mca Paper B has the
unsafe-side dyadic descent — but the citation-verified audit found **no
prior art** for the deterministic per-word census identity with the
\(S\)-sector accounted (FRI/BCIKS/Haböck/STIR/WHIR all bound agreement
*in probability over folding challenges*). The safe-side exact rung
identity stands as new relative to the folding-soundness literature.
Also from the audit: Masser–Zannier/Barroero–Capuano Pell-at-torsion
finiteness is real but **does not transfer** to subcritical
\(S\)-emptiness (wrong field, wrong variable, wrong output) — the
kernel remains this program's own; no worst-case interleaved-RS list
bound above Johnson exists to import (Q2); Vasiga–Shallit's squaring-map
trees of height \(v_2(p-1)\) support the gating language; the GREM face
is **demoted to decorative analogy** (R3) — cite the tree census and the
Kummer/\(S\)-sector structure as load-bearing, never GREM.

**(iii) rs-mca dependence.** The staircase targets and budgets are from
AI-assisted drafts that self-describe as needing revision (and have a
removed-false-theorem history). Treat \(a_0\), \(B^*\) as
[FACT-L pending audit]; the descent machinery is independent of the
specific integers.

## 5. Kill criteria

1. **Curve growth:** measure the rung exactly at 32→16 and 64→32. If the
   curve census grows across rungs faster than the per-rung budget from
   the 22-bit slack, the descent dies as a quantified finding; revert to
   direct Q/BC/SP deepening.
2. **Ledger mismatch:** if the Step-1 identification is lossy for MCA,
   run the list ledger first — still a prize row.
3. **A genuine accident** at a deployed prime in the weight-\(\le M\)
   census breaks the gas certificate — and is itself the explicit new
   floor rs-mca's falsifiability clause demands. Either way progress.

## 6. Rung (32→16): instance status

Prediction (recorded before running, 2026-07-17): the even-sector
identity holds exactly; the mixed/curve sector is larger at
\(v_2(p-1)\ge6\) primes (\(\mu_{64}\subset\mathbb F_p\), e.g. 193) than
at \(v_2(p-1)=5\) (e.g. 97), by level-64 gating.

**Results (`verify_rung32.py`, 2026-07-17) [FACT-C].**
**Identity: verified exactly, 6/6 words, both primes** — claim (a)
even-sector bijection PASS everywhere (e.g. \(7436=436+7000\) at
\(p{=}97\); \(4448=464+3984\) at \(p{=}193\)); claim (b) per-member
norm-form accounting PASS for every mixed member. The rung theorem's
identity layer is real. **Prediction: FAILED in direction** — the curve
sector is *smaller* at \(p=193\) (\(\approx4000\) vs \(\approx7000\)),
scaling \(\sim1/p\): at \((32,5,a{=}6)\) the curve sector is
**annealed/gas-dominated**, not condensate-dominated; the gating
prediction was made for the wrong regime. Lesson (feeds Step 3): the
per-rung Curve certificates only matter — and are only small — in the
**subcritical regime** where the annealed count is \(\ll1\); that is
exactly the prize regime (safe side must sit below the tiny budget
\(B^*\)). Next instance: rerun the rung at \((32,5,a{=}10)\)
(\(a'=5\) at level 16; annealed \(\approx C(32,10)/p^5\ll1\)), where the
curve census should collapse to its condensate families and the
\(v_2(p-1)\) gating becomes testable in the regime that matters.

**Subcritical verdict (\(a=10\), 2026-07-17) [FACT-C]: GO.**
\(p=193\): \(\Lambda=0\) (identity \(0=0+0\)); \(p=97\): \(\Lambda=1\),
the lone survivor **even-sector** (\(1=1+0\)) — a condensate object
descending to a level-16 deep-agreement member. **The curve sector is
empty subcritically at both primes.** In the regime that decides the
staircase (safe ledger below tiny \(B^*\)), the rung reduces the census
entirely to the level-down problem plus an *empty* curve certificate.
Caveats: one word per prime; \(a=10\) sits well below the annealed
crossover (\(\approx9\)) — the transition edge \(a\in\{8,9\}\) and the
\((64\to32)\) rung are the next probes before declaring per-rung Curve
certificates generically near-empty. Kill criterion 1 (curve growth
across rungs) is so far unchallenged in the regime that matters.

**Rung (64→32) and the enumerator (2026-07-17) [FACT-C, `verify_rung_curve.py`].**
P1 — the curve-census enumerator (5-subsets-with-signs; exhaustive since
\(\deg q_1\le1\) forces \(\ge a{-}2\) S-type points) reproduces every
known direct mixed count **digit-exactly**, 6/6 words
(\(7000/7196/6948\) at \(p{=}97\); \(3984/4068/4056\) at \(p{=}193\)),
in 15s. P2 — **first descent-computed census beyond direct reach**:
\(\Lambda_{12}(64,5)=1+0=1\) at \(p=193\) in 260s (even sector = level-32
census at \(a'=6\) gives \(1\); curve sector **empty**), where direct
enumeration needs \(C(64,12)\approx3.3\times10^{12}\) subsets. The
subcritical-curve-emptiness pattern now holds **two rungs deep** with a
validated enumerator; the assembly mechanism of Step 3 is demonstrated
end-to-end at toy scale.

**Transition edge (\(a\in\{8,9\}\), 2026-07-17) — PREDICTIONS (before run).**
Target: curve-sector size as a function of \(a-a_{\mathrm{crit}}\) at
\((32,5)\), \(p\in\{97,193\}\), via both direct \(C(32,a)\) and descent
(level-16 RS + curve enumerator). Annealed proxy
\(C(32,a)/p^{a-5}\):

| \(a\) | annealed \(p{=}97\) | annealed \(p{=}193\) | regime (vs \(a{=}6\) gas / \(a{=}10\) empty) |
|---|---:|---:|---|
| 6 | \(\approx9340\) | \(\approx4700\) | annealed-dominated (measured) |
| 8 | \(\approx11.5\) | \(\approx1.46\) | crossover: annealed \(\sim1\) |
| 9 | \(\approx0.32\) | \(\approx0.020\) | just subcritical |
| 10 | \(\approx0.0075\) | \(\approx2\cdot10^{-4}\) | empty (measured) |

Predictions (record before `verify_rung_transition.py`):
1. **Identity exact at every \(a\)** (even words): for even \(a=8\),
   \(\Lambda_8=\Lambda_4(16)+\mathrm{Curve}_8\); for odd \(a=9\), even-sector
   agreements are always even so the threshold lifts,
   \(\Lambda_9^{\mathrm{even}}(32)=\Lambda_{\lceil9/2\rceil}(16,3)=\Lambda_5(16)\)
   and \(\Lambda_9=\Lambda_5(16)+\mathrm{Curve}_9\) (odd-\(a\) clause; full
   statement in T2).
2. **Curve sector interpolates** between annealed-dominated (\(a{=}6\)) and
   empty (\(a{=}10\)): at \(a{=}8\) expect \(O(1)\)–\(O(10)\) survivors
   (order of the annealed proxy, \(\sim1/p\) across the two primes); at
   \(a{=}9\) expect \(0\) or a handful (annealed \(\ll1\)), i.e. the
   certificate obligation collapses within one step of
   \(a_{\mathrm{crit}}\approx9\).
3. Direct and descent agree digit-exactly on every word.

**Transition-edge RESULTS (`verify_rung_transition.py`, 2026-07-17) [FACT-C]: GO.**
Identity **12/12 PASS** (direct \(C(32,a)\) = descent, both primes, 3 fiber
words each, \(a\in\{8,9\}\)). Curve-sector histogram (exact counts):

| \(a\) | \(a-a_{\mathrm{crit}}\) | curve \(p{=}97\) (3 words) | curve \(p{=}193\) | even-sector (typical) |
|---|---:|---|---|---|
| 6 | \(-3\) | \(\sim7000\) | \(\sim4000\) | \(\sim400\)–\(500\) |
| 8 | \(-1\) | \(12,12,8\) | \(0,8,0\) | \(\sim30\)–\(42\) |
| 9 | \(0\) | \(0,0,0\) | \(0,0,0\) | \(1,0,0\) / \(0,0,0\) |
| 10 | \(+1\) | \(0\) | \(0\) | \(1\) / \(0\) |

**Predictions: all three HOLD** (no failed-prediction headline). The
curve-sector obligation at the crossover is \(O(10)\) one step above
\(a_{\mathrm{crit}}\) and **empty at and below** — against KoalaBear's
22-bit slack this is negligible (kill criterion 1 unchallenged at the
staircase step where the deployed comparison lives). Odd-\(a{=}9\) used
the \(\lceil a/2\rceil\) even-sector lift now in `rung_theorem.md`
Corollary 1; that clause is empirically exact here.

**T1 verdict.** Certificate shape near a real staircase step: collapse
from annealed thousands \(\to O(10)\to 0\) within one agreement of
\(a_{\mathrm{crit}}\). Per-rung Curve packets in the prize regime are
empty or tiny.

**T2 verdict.** Landed in parallel (`rung_theorem.md`, commit
`5cd59c1`): two-word identity for arbitrary words; even-word Corollary
with \(\lceil a/2\rceil\); E-type / enumerator scope. No further T2 work
here.

**T3 — third rung (128→64) PREDICTIONS (before `verify_rung128.py`).**
Prime gate: need \(128\mid p-1\). Candidates: \(p{=}257\) (\(v_2{=}8\);
one weight-4 accident orbit at \(s{=}16\) per Link A census), \(p{=}641\)
(\(v_2{=}7\)), \(p{=}769\) (\(v_2{=}8\)). Primary run: \(p{=}257\),
fiber word, \(a{=}14\) (annealed \(C(128,14)/p^9\approx3.6\cdot10^{-4}\ll1\);
subcritical). Double descent:
\[
\Lambda_{14}(128,5)=\Lambda_7(64,3)+\mathrm{Curve}_{14}(64),
\quad
\Lambda_7(64,3)=\Lambda_4(32,2)+\mathrm{Curve}_7(32).
\]
Predictions:
1. Identity exact under even-word Cor. 1 at both rungs.
2. Both curve sectors empty (subcritical; same pattern as \(a{=}10\) at
   32 and \(a{=}12\) at 64).
3. Even sector \(0\) or a handful of condensate objects.
4. **Scaling:** enumerator cost \(C(n/2,5)\cdot2^5\) grows
   \(\sim(n/2)^5\) (ratio \(C(64,5)/C(32,5)\approx38\)), so per-rung
   wall-clock is **not** flat under the current \(m{=}5\) exhaustive
   5-subset enumerator — predict \(\sim30\)–\(60\) min (8-core) for the
   level-64 curve census vs \(\sim4\) min single-thread at level 32.
   If the run is exhaustive, claim [FACT-C]; if subsampled, downgrade
   explicitly.

**T3 RESULTS (`verify_rung128.py`, 2026-07-18) [FACT-C, exhaustive]: GO
on emptiness; FAIL on wall-clock prediction.**
\(p{=}257\) (\(v_2{=}8\), \(128\mid p-1\); one w4 accident at \(s{=}16\)),
fiber word, \(a{=}14\):
\[
\Lambda_{14}(128,5)\;=\;0+0\;=\;0
\]
(middle rung \(\Lambda_7(64,3)=\Lambda_4(32,2)+\mathrm{Curve}_7(32)=0+0\)
in 0.9s; top \(\mathrm{Curve}_{14}(64)=\emptyset\) over all
\(C(64,5)\cdot2^5=243984384\) sign-subsets, 8 workers, **33882s ≈ 9.4h**).
No subsample — claim stays exhaustive [FACT-C].

Predictions 2–3 **HOLD** (both curve sectors empty; even sector 0).
Prediction 4 **FAILED in magnitude**: direction (not flat) correct, but
wall-clock was \(\sim10\times\) the 30–60 min forecast (\(\sim140\times\)
the level-32 single-thread baseline, vs the combinatorial \(\approx38\times\)
subset-count ratio — overhead from 64-point agreement checks + process
shipping). Assembly lesson: per-rung exhaustive \(m{=}5\) enumeration is
**polynomial in \(n\)**, not flat; deployed-scale rungs need a cheaper
Curve certificate (analytic emptiness / condensate classification), not
raw \(C(n/2,5)\) replay. Kill criterion 1 still unchallenged on the
*size* of the curve sector (empty three rungs deep subcritically).

**T3 verdict.** Double descent works; \(\Lambda_{14}(128,5)=0\); curve
empty; scaling claim of flat per-rung cost is **false** for the current
enumerator.

**T4 verdict.** CA and line Merge Lemma variants landed in
`merge_lemma_CA_line.md` [DERIV]: same Prony/BM dictionary per pencil
slope; evenness of both \(u,v\) required for slope-uniform even-word
descent; otherwise two-word identity with \(z\)-dependent odd parts.
Ledgers remain separate (Paper C). Empirical CA/line descent instances
still [OPEN] — not blocking list-side assembly.

**T5 verdict.** Experimental per-rung Curve packet draft in
`descent_rung_packet_experimental.md` (`schema_version =
descent-rung-curve-v0`): rung level, word class, threshold, curve-census
result, replay script hash; worked example at (64→32, \(p{=}193\),
\(a{=}12\)) with \(\mathrm{Curve}=0\). **Not** rs-mca / Paper D authority
— proposed for maintainers to promote into the v12 Hankel grammar.

**Targets T1–T5.** Complete for this session stack.
