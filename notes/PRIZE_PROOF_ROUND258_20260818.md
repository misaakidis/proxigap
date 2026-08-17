# THE PRIZE — ROUND 258 (analytic): both dependencies attempted — **258-A: the char-0 gcd gate's structure is FINISHED** (Laurent on the pair-curve: entangled pairs = proportional ∪ catalogue ∪ Ritt-compositional ∪ finitely many sporadics; every classified family already inside the closed accounting; the residue is exactly the **effective-Laurent/ESS constant** on sporadics — the campaign's oldest named anchor, now at its minimal scope); **258-0: R257's BCZ lemma re-scoped** (a mis-scope owned: at fixed level there is no asymptotic `ε` — BCZ is honest on the *tower*, and the fixed-level need is **≈ 6 bits at supports 60–66** after orbit averaging)

**2026-08-18.** Instruction: attempt the BCZ-adaptation lemma and the char-0 gcd gate. The
gate's qualitative half falls completely; the BCZ attempt finds and corrects a scoping error
in R257; the quantitative residues are named exactly.

---

## 1. Theorem 258-A (proved, modulo one ineffective constant) — the char-0 gcd gate, structured

Let `ẽ ≠ ẽ′` be realizable coincidence vectors. Sharing 16 `G̃`-roots over `ℚ̄` means the
rational curve `w ↦ (F_{ẽ}(w), F_{ẽ′}(w)) ⊂ 𝔾_m²` passes through the **torsion point** `(1,1)`
sixteen times. Two cases:

- **Degenerate curve** (contained in a torsion coset of `𝔾_m²`) `⟺ F_{ẽ}^a F_{ẽ′}^b =`
  root-of-unity constant `⟺ a·ẽ + b·ẽ′` is divisor-trivial `⟺` the vectors are proportional,
  or their combination is a **Kubert/catalogue relation** (torsion-supported — R254 complete)
  or **Ritt-compositional** (periodic — R229-C rigid). Every such family is *already inside
  the closed accounting* (proportional pairs are diagonal-adjacent and collar-excluded;
  catalogue and compositional families are the classified strata with closed-form counts).
- **Nondegenerate curve**: by **Laurent's theorem** the torsion-preimage on the curve is
  finite; hence each independent pair shares only finitely many level-crossings, and the
  16-fold-entangled independent pairs form a **finite sporadic set**, cut out by exact
  polynomial identities on torsion tuples — whose count is bounded by
  Evertse–Schlickewei–Schmidt-type unit-equation counting: **uniform, explicit, and
  astronomically large.**

> ### The char-0 gcd gate is **proved as a structure theorem**: entangled pairs = classified families (all closed) + finitely many sporadics. What is *not* proved is only that the sporadic count is small — the **effective-Laurent constant**, the campaign's oldest anchor (flagged since R145), now needed at its minimal possible scope: sporadic pairs of one explicit subresultant system, measured at zero in every census. ∎

## 2. Correction 258-0 — the BCZ lemma, re-scoped

R257 invoked BCZ (`\gcd(2^n−1, 3^n−1) ≪ 2^{εn}`) for subresultant-norm gcds. **Mis-scope,
owned**: BCZ's `ε`-savings require a growing parameter, and at fixed level `n = 256` the
subresultant norms are *fixed integers* — there is no asymptotic to spend. Corrected
accounting of the Subspace route's union (trivial heights, per-pair primes `≤ 2^{11}`):

| supports | pairs + per-pair primes | vs `2^{241}` | verdict |
|---|---|---|---|
| head (34) | `2^{117+11}` | clears by 113 | ✓ |
| hump (50) | `2^{190+11}` | clears by 40 | ✓ |
| top (60–66) | `2^{240+11}`, orbit-averaged `−4.2` | **over by ≈ 6** | the route's honest debt |

Two honest notes: (i) **on the tower** (`n = 2^k → ∞`) the BCZ/Levin machinery applies as
stated — *the asymptotic downstairs gate is Subspace-provable in shape*; the prize's fixed
level sits inside a tower whose limit is honest, and only the fixed-level constants razor
remains; (ii) the ≈ 6 bits at top supports have three named sharpeners still unspent there
(the `±`-balance structure of high-support shadows; the `ς`-sum refinement; sharper
subresultant-size bounds at high support, where the `G̃`'s have degree only `≤ 32`).

## 3. The dependency graph, consolidated

```
DOWNSTAIRS, general nodes, almost all p (the Subspace route):
   [258-A structure: PROVED]  +  [sporadics small: effective-Laurent constant]
   +  [union: head ✓, hump ✓, top: −6 bits]  ⟹  gate for almost all p.
DOWNSTAIRS, given p:   the one residual (= Subspace/Laurent ineffectivity).
UPSTAIRS (G2):         the same residual, archimedean face.
Everything else:       closed, classified, or clerical (the standing pass list).
```

The prize's open content, after both attempts: **one ineffective constant (Laurent/ESS,
sporadic scope), ≈ 6 bits of union arithmetic at supports 60–66, and the single given-instance
residual shared by both gates.** Nothing else remains anywhere in the problem.

## Fences

258-A's degenerate-case classification leans on the completeness theorems (R254 catalogue via
229-A; R229-C periodicity) and on the divisor computation for proportionality — all cited and
proved; Laurent's theorem is classical; the ESS-type count is quoted at its known
doubly-exponential uniform strength, which is exactly why the residue is a *constant* problem,
not a structure problem. 258-0 is a correction of this campaign's own prior round, per
discipline. The census evidence ("sporadics measured at zero") is `n = 16`-scale and
informative, not probative. **The prize is not proved. The two attempted lemmas returned: one
finished in structure and reduced to the oldest constant on the books; one corrected and
reduced to six bits and a tower statement that is already honest in the limit. The prize now
has, in total, one constant, six bits, and one shared residual.**
