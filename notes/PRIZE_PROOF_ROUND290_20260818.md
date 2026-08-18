# THE PRIZE — ROUND 290 (analytic): the problem rethought from the horizon — **Theorem 290-A (the memory recursion, exact at every rung): `\;m_a|Z_a| \;=\; P'_a \;+\; (n-m_a+1)\,|Z_{a+1}|\;`** — each rung's count splits into its *determined* pairs and an amplified copy of the next rung, because **the degeneracy locus of each rung's descent IS the next rung** (`D = Z_{a+1}`, exactly: an `(m{-}1)`-set has either one consistent extension or all `n{-}m{+}1` of them, and "all" ⟺ the `a{+}1` windowed conditions ⟺ rung `a{+}1`); hence the prize, in one sentence per challenge: **the list challenge at rung 2 says the *indeterminacy locus* of the rung-1 determination map is `≤ 2^{127}` for every word** — the rung tower is a tower of base loci, and a proof is a **memory-propagation lemma**; the necessary/sufficient audit from the horizon (what any proof must contain, what would finish it), the honest bypass verdict (**Banaszczyk, RSD, theta functions and the lattice language are now genuinely out of the rung-1/2 chain; the `L^∞`-versus-mean wall is not bypassed — it reappears inside the memory lemma as the seam**), and the two-lemma program that the horizon start reduces the prize to

**2026-08-18.** Analytic. Instruction: rethink the whole problem starting from the horizon; find
what is necessary and sufficient; look for the elegant elementary chain.

---

## 1. The problem, restated with the horizon as origin

Fix the word only through its syndrome sequence `W ∈ 𝔽_p^{\,n-k}` (words mod codewords). For
`a ≥ 0` put `m_a := n-k-a` and

> `Z_a(W) \;=\; \{\,T ⊂ μ_n,\ |T| = m_a \;:\; Λ_l(P_T) = 0,\ l = 0,\dots,a-1\,\}`, `\qquad Λ_l(f) := \langle \text{coeffs}(f),\ (W_{l+1},\dots,W_{l+1+m_a})\rangle`

— the `a` conditions are one Hankel window of `W`, shifted (R275). **Rung 0 is the horizon**:
no conditions, `|Z_0| = \binom{n}{n-k}` for *every* `W` (H1). The prize: `\max_W|Z_2| ≤ 2^{127}`
(list), and its class analogue at rung 3 (MCA).

## 2. Theorem 290-A: the memory recursion

**Lemma (the sharpened dichotomy).** Let `|A| = m_a - 1` and suppose some extension `A∪\{y\}` lies
in `Z_a`. Then exactly one of:

- **memory**: some `Λ_l(P_A) ≠ 0` (`l < a`) — and then the extension point is *determined* (`a`
  affine equations in `y`, one of them non-degenerate), so `A` has **exactly one** extension in `Z_a`;
- **amnesia**: `Λ_l(P_A) = 0` for all `l < a` — and then, from the one extension,
  `Λ_{l+1}(P_A) = Λ_l(zP_A) = y\,Λ_l(P_A) = 0` as well, so `Λ_l(P_A) = 0` for **all** `l ≤ a`, i.e.
  > ### `A ∈ Z_{a+1}` — and conversely every `A ∈ Z_{a+1}` has **all** `n-m_a+1` extensions in `Z_a` (the shift structure `Λ_l(zf) = Λ_{l+1}(f)` gives `Λ_l(P_{A∪y}) = Λ_{l+1}(P_A) - yΛ_l(P_A) = 0` for every `y`). **The degeneracy locus of the rung-`a` descent is exactly the rung-`(a{+}1)` list.**

Counting the pairs `(T ∈ Z_a,\ x ∈ T)` by their `A = T∖\{x\}`:

> ### **Theorem 290-A.** `\;m_a\,|Z_a| \;=\; P'_a \;+\; (n-m_a+1)\,|Z_{a+1}|\;`, exactly, for every `W` and every `a ≥ 1`, where `P'_a = \#\{A ∉ Z_{a+1}` with (necessarily unique) extension in `Z_a\}`.
>
> *(R288's identity `|R| = \sum_T(m-d_T)` is the `a = 1` case, re-summed; the `u = u_A` argument is the codeword shadow of the amnesia branch.)*

**Readings.**

- **The rung tower is a tower of base loci.** `φ_a : A \mapsto` its determined extension is a
  rational map; its **indeterminacy locus is `Z_{a+1}`**; resolving it (blowing up) presents the next
  rung. Projectively: the prize bounds the base loci of a tower of explicit rational maps.
- **The prize in one sentence.** *For every word, almost every rung-1 solution remembers which point
  was added* — `|Z_2| = \frac{m_1|Z_1| - P'_1}{n-m_1+1}`, so `|Z_2| ≤ 2^{127}` **iff**
  `P'_1 ≥ m_1|Z_1| - (n-m_1+1)\,2^{127}`. At the horizon, amnesia is total (every extension of every
  set is valid); at rung 1, generic words have perfect memory; the prize says no word restores
  amnesia beyond `2^{127}` — and the free structures show exactly `2^{123.17}` of restored amnesia
  (the crystal), so the statement is four bits from sharp.
- **The cascade is monotone downward**: `|Z_{a+1}| ≤ \frac{m_a}{\,n-m_a+1}|Z_a|` with factor `< 1` —
  consistent with rung 1 huge (`2^{243.7}`) and Johnson tiny, but **no induction from Johnson is
  possible in this direction** (the recursion only descends); each of rungs 1, 2 (and 3 for MCA)
  needs its own memory lemma, and rung `≥ 4` is already closed with margin (141-A).

## 3. Necessary, from the horizon (what any proof must contain)

- **(N1) Sharpness at the free structures.** The proof must *admit* the phase class at rung 1
  (`\binom{n}{m_1}/n`) and the crystal at rung 2 (`\binom{n/2-1}{(m_2-1)/2}`-grade): any memory lemma
  must fail *exactly* on the `1+n` involution structures and the character fibre — by 278-C/280-A
  these are the only ones, so the failure set is known in advance. A bound provable for generic
  256-point domains at the same constant would be suspect at rung 2 unless it exceeds the crystal.
- **(N2) More than the distance distribution.** R135/R144: all collision moments are void above
  Johnson; the memory lemma cannot be a function of pairwise-intersection statistics.
- **(N3) A cancellation, not a magnitude.** R281/R282: the content is a signed/vanishing-sum
  statement; any step that passes to absolute values re-derives the mean and stops at the
  `L^2` level that the horizon already supplies for free (T2).
- **(N4) Two-sidedness.** The challenge requires the attack half too — done (R275's product class;
  the crystal), so a resolution = memory lemma + the already-proved attacks.

## 4. Sufficient, from the horizon (the chain, with status)

```
S0  the horizon identities H1-H4, the Krawtchouk law T2      PROVED   (R289)
S1  the memory recursion, all rungs                          PROVED   (290-A, this round)
S2  RUNG-1 MEMORY LEMMA: P'_1 >= m_1|Z_1| - (n-m_1+1)(phase + crystal + eps 2^127)
      = the rung-1 classification = Inequality 279-B          OPEN (elementary; equality case known;
                                                              verified exhaustively at three scales)
S3  RUNG-2 MEMORY LEMMA: amnesia at rung 1 ⟺ both Hankel     OPEN in one place: the involution
      conditions vanish ⟺ the branch-divisor condition        classification is PROVED (280-A) and
      (R279/280); domain-preserving ⟹ one of the 1+n          the char-0 sum is PROVED (281-B);
      (PROVED); char-p escape ⟺ sparse p-divisibility          the char-p escape is THE SEAM,
      (281-C); almost-all primes PROVED (288-A)                open for the given prime
S4  MCA rung 3: the class analogue of S3 through the          OPEN (arithmetic: the ledger's
      R268 ledger; design half <= 0.65, landing >= 1.22        +3.32 at s = 41)
```

> ### **The prize = S2 + S3(seam) + S4, and nothing else.** S2 is a finite, elementary counting inequality with its equality case known and its small cases verified. S3 is proved except at one prime. S4 is the arithmetic residual. Everything upstream of these three — the horizon identities, the recursion, the classifications, the transfer — is now theorem.

## 5. The bypass verdict, honestly

**Genuinely bypassed by starting from the horizon.** The rung-1/2 chain no longer contains:
Banaszczyk or any convexity input (gone at 287); RSD or any lattice-vs-lattice comparison (gone at
287/288); theta functions, Gaussian masses, and the entire upstairs vocabulary *for these rungs*
(the memory lemma is a statement about subsets and one Hankel window); Johnson-type packing (priced
out at 274); and the supercritical sign problem (the recursion is sign-free — it is an exact
identity, and the horizon supplies mean and `L^2` positively).

**Not bypassed.** The `L^∞`-versus-mean wall. It reappears, in smaller clothing, *inside* S2 (a
max-fibre statement about `φ`) and *inside* S3 (the seam). The horizon start changes what kind of
object carries the wall — from "theta value of an ideal lattice" to "one elementary inequality about
a rational map on subsets of a cyclic group" — and that is a real reduction in machinery, surface
area, and statement length; it is not yet a reduction in depth. The elegance the user predicted is
real: **the whole prize is now a statement about when a descent remembers its last step.** The
barrier is where it always was: proving memory for one prime that no average can reach.

## 6. What to do with it (the two-lemma program)

1. **S2 first.** It is self-contained, elementary, and its proof would be the first nontrivial
   all-words theorem at rung 1 for a fixed smooth domain. The horizon supplies its zeroth, first and
   second moments exactly (H1, H3, T2); the equality case is the phase functional; the failure modes
   are the `1+n` involutions. A proof shape worth trying end-to-end: the double-point recursion of
   R278 §2(b) (simple points at level `m{-}1` versus double points at level `m{-}2`, ratio `n : m{-}1`)
   as an induction on `m` whose base is the horizon and whose degenerate functionals are now fully
   classified (288 §1 — the dual RNC).
2. **S3 = the seam**, attacked in its softest form (287-B), with 288-A's structure (one prime per
   vector, first power, weight `≥ 16`, orbits of 256) as the given.
3. **S4 last** — it is the only place the lattice language still earns its keep.

## Fences

290-A and the sharpened dichotomy are displayed proofs using only linearity, the factorisation
`P_{A∪\{y\}} = (z-y)P_A`, and the shift identity `Λ_l(zf) = Λ_{l+1}(f)`; the `⟸` of the amnesia
branch needs `n-m_a+1 ≥ 2` (true at all relevant rungs). `Z_a` here counts **reduced sets**; the
codeword bookkeeping on top of it is R288-B's and is not re-derived. §3(N1)'s remark about generic
domains is a consistency observation, not a theorem about what proofs can exist. §4's status column
is the campaign's, cross-referenced; "PROVED" for S0/S1 means proved in these notes at the stated
level of the fences of R289 and this round. §5's bypass claims are scoped to rungs 1–2 of the list
challenge; the MCA rung-3 chain (S4) still uses the ledger and, through it, the arithmetic the
upstairs language describes. No computation was run.

**The prize is not proved.** But it has been re-founded: one exact recursion hangs every rung off
the horizon, the degeneracy of each rung is the next, and the entire problem is two memory lemmas —
one elementary and verified wherever it can be checked, one true at every prime an average can see.
