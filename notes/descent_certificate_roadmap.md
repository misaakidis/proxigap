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

## 1. Step 1 — coordinate merge [bookkeeping, days]

Per ledger (list / CA / MCA / line, never mixed): identify the
divisibility-passing kernel count of the v12/M5 underdetermined Hankel
system at agreement \(a\) with the excess-collinearity count
\(\Lambda_a\) of `linkA_quenched_transfer.md` §1 (interpolation
bijection + `X^n−1` filter are the same object in two coordinates).
Deliverable: a lemma per ledger, making proxigap censuses consumable by
the v12 Hankel packet grammar.

## 2. Step 2 — the rung theorem [the crux]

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
at \(v_2(p-1)=5\) (e.g. 97), by level-64 gating. Results: see below /
`verify_rung32.py`.
