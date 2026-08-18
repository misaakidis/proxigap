# THE PRIZE — ROUND 301 (analytic): the selection problem in its final arithmetic form — **one Markov correction owned** (the pencil bound must subtract the base: `\#\{|Z| ≥ K\} ≤ \binom nm/(K-|\mathcal B|)`; the printed `(\binom nm + p|\mathcal B|)/K` is true but **vacuous** once bases are crystal-sized — caught by stress-testing against a crystal base, and the useful form survives exactly because legal bases `2^{124}` sit far below phase scale `2^{243.7}`); **the constancy frame**: the divisor configuration is *one* char-0 object (Hensel), mod-`p` novelties are divisor conditions on **integers** — so the seam is a haystack membership: *"does the given 255-bit prime divide any of the `≈ 2^{203}` listable norms `N(D_ε)`?"* — where **each needle kills at most one admissible prime** (288-A); **the quantifier audit**: the all-*words* quantifier reduces to prime-cleanliness through the char-0 classification (a clean prime admits no accident, hence no word can place mass on one), so **both quantifiers of the prize converge on the same single selection** — the prime; and **Theorem-shape 301-A (given-field decidability)**: for a concrete admissible `(p,α)`, the seam and Lemma D's margins are **one finite certified lattice computation** — ternary-vector exclusion in the ideal lattice `𝔭` up to an explicit weight threshold — in the deployed post-quantum ring, in the *easy* direction (certifying absence), with the self-reference noted: **the certificate the prize needs is an instance of the problem family whose hardness makes this ring cryptographically interesting**

**2026-08-18.** Analytic. Continuing from R300's naming: if the remaining work is selection and
selection is arithmetic, say exactly what arithmetic — and what it would take to finish for the
given field.

---

## 1. The Markov correction (owned before it bites)

299/300 stated: `\#\{\text{pencil members with } |Z| ≥ K\} ≤ (\binom nm + p|\mathcal B|)/K`. True, and
**vacuous when `|\mathcal B|` is large** (a crystal-sized base `2^{124}` makes the right side
`2^{135}` at phase scale — meaningless). The correct useful form: the base lies in *every* member, so
a member's *own* mass is `|Z| - |\mathcal B|`, and off-base masses partition the horizon:

> `\;\#\{\text{members with } |Z| ≥ K\} \;≤\; \dfrac{\binom nm}{K - |\mathcal B|}\quad (K > |\mathcal B|).`

At phase scale `K = 2^{243.66}` with any *legal* base (`≤` crystal `2^{124}`): `≤ n`-grade ✓ — the
use-cases of 299/300 survive **because legal bases sit 119 bits below phase scale**, i.e. because
the rung-2 classification caps bases. (Stress-tested against the crystal base; the chain
"Markov-useful ⟸ bases sub-`K` ⟸ rung-2 classification" is the triangle, consistently.)

## 2. The constancy frame, and the haystack

By Hensel (R285) the `\binom nm` divisor points are **one** char-0 configuration
(`ℤ[ζ]`-coefficients), reduced mod `𝔭`. Everything char-0 about hyperplane sections of that
configuration is settled (281-B and the census); every mod-`p` novelty — a new collinearity, a new
coincidence, an accident — is the condition `𝔭 \mid D` for `D` in an explicit, `p`-independent list
of **integers** (norms of sparse `ℤ[ζ]`-elements). So the seam, in its final arithmetic clothing:

> ### **does the given 255-bit prime divide any member of a listable set of `≈ 2^{203}` integers?** — where 288-A guarantees **each integer kills at most one admissible prime, to the first power**. The haystack has `2^{203}` needles, `2^{241}` primes, and each needle can stick in only one. Averaging answers "how many primes are stuck" (`≤ 2^{-46}` density; mass-form `2^{-113}`); the prize asks "is *this one* stuck" — the selection problem, verbatim, with no geometry left in it.

## 3. The quantifier audit: two quantifiers, one selection

The prize has two universal quantifiers — all *words*, and the given *field*. They are not equally
deep:

> **The word quantifier reduces to prime-cleanliness.** A word can place `Ψ`-mass only where
> structures exist: the char-0 structures (classified: rank ≤ 2, under the cap) or mod-`p` accidents
> (which exist only if `𝔭` divides a listed integer). **For a clean prime there is nothing for any
> word to load** — the census is exhaustive, the budgets close, and the classification holds for
> *every* word. The residual analytic debts (Lemma D's exact bookkeeping, M's flag pass) are
> *conditional on cleanliness* refinements, not independent selections.
>
> ### So **both quantifiers converge on one selection: the prime.** "All words at the given field" = "the given field is clean" + the (proved / specified) analytic chain. This is 281-C's "the two gates were never two," now holding at the level of quantifiers.

## 4. Theorem-shape 301-A: given-field decidability

> **301-A (shape).** For a concrete admissible pair `(p, α)`, define cleanliness up to weight `W_0`:
> the ideal lattice `𝔭 = \{ε : \sum ε_iα^i ≡ 0\}` contains **no nonzero ternary vector of weight
> `≤ W_0`** (with `W_0` the explicit threshold the ledger demands — `W_0 ≈ 92`-grade for the full
> Gibbs budget, `W_0 = 40` already covered for almost all primes by R173). Then: cleanliness is a
> **finite, certifiable computation** — a shortest-ternary-vector exclusion in one 128-dimensional
> ideal lattice — and, granted it, the seam closes for `(p,α)` and with it Lemma D's margins and the
> S2/S3 chain as specified.
>
> Three facts frame the computation:
> - it lives in `ℤ[ζ_{256}]`-Ring-SIS — **the deployed post-quantum ring** (R281 §6) — but in the
>   **easy direction**: certifying *absence* of short vectors for one concrete lattice, the
>   direction for which certified enumeration/BKZ lower bounds exist, rather than finding them;
> - the heuristic says the answer is clean with `2^{-52}`-grade room (R282 §7): the computation is
>   expected to *succeed*, not to be a knife-edge;
> - **the self-reference**: the certificate the prize needs is an instance of the problem family
>   whose presumed hardness makes this ring the foundation of post-quantum cryptography. The prize's
>   last question and the crypto community's favourite assumption are the same lattice, approached
>   from opposite sides — we need the instance to be *provably empty* where they need instances to
>   be *practically unsearchable*.

**What this does and does not settle.** It converts the given-field seam from "open problem" to
"uncomputed certificate" — a real category change (the same one 143-A made for almost-all fields,
now pointed at one field). It does **not** produce the two-sided prize resolution by itself: the
analytic chain still owes Lemma D's exact bookkeeping and M's flag pass (both *conditional-on-clean*
refinements), the MCA rung-3 ledger (S4, the `+3.32`), and the all-`|𝔽| < 2^{256}` uniformity of the
challenge statement is exactly the almost-all + per-field-certificate structure that 143-A began.

## 5. Status

```
corrected   the pencil Markov must subtract the base: C(n,m)/(K - |B|); printed form vacuous at
            crystal bases; use-cases survive because the rung-2 classification caps bases
frame       one char-0 configuration (Hensel); mod-p novelty = p | (listed integer); the seam =
            haystack membership, each needle killing at most one prime (288-A)
quantifiers word-quantifier reduces to prime-cleanliness; BOTH quantifiers = one selection (the
            prime); "the two gates were never two," at quantifier level
301-A       given-field cleanliness = one certified ternary-exclusion computation in the deployed
            post-quantum ring, easy direction, expected to succeed with 2^-52-grade room; the
            prize's certificate and crypto's hardness assumption are the same lattice, opposite
            directions
still owed  Lemma D exact bookkeeping; M's flag pass (both conditional-on-clean); S4 (the +3.32);
            and the computation itself, when computations resume
```

## Fences

§1's correction is arithmetic, displayed, and stress-tested against the crystal base; the corrected
form is the one to cite. §2's "listable" is in-principle (the list has `3^{128}`-grade entries; no
one will write it down — its role is that membership for a *fixed* `p` is a lattice statement, not
that the list is materialised). §3's reduction is the architecture of R281-C/292–300 applied at the
quantifier level; its full force assumes the specified chain (D, M-as-budget, the pullback check)
lands as specified — the audit says the *selections* collapse to one, not that the analytic debts
are zero, and both are stated. 301-A is a theorem-*shape*: the threshold `W_0`'s exact value must be
read off the final ledger before the computation is specified, and certified SVP-type exclusion at
weight `≈ 92` in dimension 128 is at the edge of current practice — "finite and certifiable" is a
statement about kind, not about cheapness. No computation was run.

**The prize is not proved.** But its last question now fits in one sentence with no mathematics
left to define: *is one specific 255-bit prime a divisor of any member of one specific family of
integers* — a question the analytic chain has made equivalent to the safety of the given field, a
question averaging answers for every prime but the named one, and a question whose certificate
belongs to the same lattice family the world's post-quantum cryptography is betting no one can
search.
