# THE PRIZE — ROUND 303 (analytic + audit): the verification pass owed since R287 is **done against the R111 note itself** (the exact class formula, `W(k) = \binom{h-k}{(s-k)/2}`, the coset structure, and `q`'s definition all check; **Theorem 287-A is promoted from memory-file form to verified**); **303-A (the parity refinement, from R111's own measured claim): only even weights enter the gate** — `k ≡ s ≡ 0 \pmod 2` — so **Open 287-B needs only the `𝔮`-divisible half**: `\sum_{ε ∈ 𝔮𝔭∖0\ \text{tern}} 2^{-w(ε)} ≤ 0.918` (odd-weight relations are *invisible*, exactly as R111 measured: five primes each carrying 16 ternary relations, all odd weight, with `N(0) = \text{crystal}` **exactly**); and **the S4 audit: the `+3.32`-bit vacuum residual is route-specific and is superseded on the critical path** — it was the toll of the R216–272 band-residue/completion-packing route, and the R287–302 route never packs completions: **the session traded a 3.32-bit deficit for a seam question with 127 bits of average room** — the design half (`≤ 0.65`, the SDP program) and the landing half (`≥ 1.22`) leave the critical path

**2026-08-18.** Analytic + document audit. Closing three debts: the R287 verification pass, the
parity refinement it exposes, and the honest disposition of S4.

---

## 1. The verification pass (owed since R287): done

Read against `PRIZE_PROOF_ROUND111_20260816.md` directly (not the memory file):

- **The exact formula** (111-A, verified there class-by-class at 44 primes):
  `N(λ) = \sum_{u ∈ (L+t_λ)∩\{0,\pm1\}^h,\ k(u) ≡ s (2)} W(k(u))`, `W(k) = \binom{h-k}{(s-k)/2}`,
  with the dictionary `u_i(S) = [α^i ∈ S] - [-α^i ∈ S]` and the `(s-k)/2` whole pairs. ✓
- **Step (1)** of 287-A: `W(k) ≤ W(0)q^k` is R111's own step B (`W(k(u)) ≤ W(0)ρ_σ(u)` with
  `q^{‖u‖^2} = ρ_σ(u)` and `k(u) = ‖u‖^2` on ternary vectors); dropping the parity constraint and
  the cube only enlarges. So `N(λ) ≤ W(0)\,Θ^{(t_λ)}(q)` with the **translated ternary theta** —
  where R111 continued to the *full* lattice Gaussian via Banaszczyk, 287-A stays ternary. ✓
- **Step (2)**: exponents `≤ h`, non-negative coefficients, `\frac{d}{dx}\logΘ ≤ h/x`,
  `Θ^{(t)}(q) ≤ (2q)^hΘ^{(t)}(\tfrac12)`, `(2q)^{128} = 3.760` at R111's `q = 0.5052`. ✓
- **Step (3)**: the coset character formula with all factors `≥ 0` at `x ≤ \tfrac12`;
  `Θ^{(t)}(\tfrac12) ≤ Θ^{(0)}(\tfrac12)` by the triangle inequality. ✓
- **The constants**: `W(0) = \binom{128}{65} = 2^{124.149}`; `W(0)·3.760 = 2^{126.06}`; the cap
  `2^{127}` demands `Θ^{(0)}(\tfrac12) ≤ 1.919`, i.e. 287-B's `0.918`. ✓

> ### **Theorem 287-A is verified against its source and promoted.** The chain `\max_λ N(λ) ≤ \text{crystal}\times3.760\times\big(1+\sum 2^{-w}\big)` stands on R111's exact formula with no Banaszczyk, no Gaussian, no RSD.

## 2. Theorem 303-A: only the even half enters — the gate is `𝔮𝔭`

R111's own correction — *"only weights `k ≡ s \pmod 2` matter; at the prize `s = 130`, so
odd-weight ternary relations are invisible"* — measured there (five primes, 16 ternary relations
each, all odd weight, `N(0) = \text{crystal}` **exactly**). Carrying it through the chain instead
of dropping it:

> ### **Open 287-B, refined:** `\displaystyle \sum_{ε ∈ 𝔭∖0\ \text{ternary},\ w(ε)\ \text{even}} 2^{-w(ε)} \;≤\; 0.918.` And by the ramified-prime parity (R282 §2c: `𝔮 \mid D \iff w` even), **the even-weight ternary relations are exactly the `𝔮`-divisible ones: the sum runs over the ideal `𝔮𝔭`.** Consequences: the mean over primes halves (`(3^h+1)/2` numerator); the weight floor stays `≥ 16` but now `16` *even*; and a prime whose ternary relations are all odd-weight is **clean for the gate outright** — R111's five measured primes are worked examples.

The gate's needed cleanliness is thus strictly weaker than "no ternary relations": it is "no
*even-weight* ternary relations", i.e. no ternary vectors in `𝔮𝔭` — one more ramified factor in
the norm, one more constraint on the haystack's needles.

## 3. The S4 audit: the vacuum is superseded on the critical path

**What the `+3.32` was.** R268's exact ledger attacked the all-words/band-residue gate of the
R216–272 route by packing determinacy shadows against completion masses; its residual — `+3.32`
bits at `ς = 41`, identified in R269 as the central-binomial fluctuation determinant, split in
R270–272 into a design half (`≤ 0.65`, the SDP/kissing program) and a landing half (`≥ 1.22`) —
was **the toll of that route's packing step**.

**What replaced it.** The R287–302 route never packs completions: the structured gate runs on the
verified chain of §1 (terminal: the seam, with `2^{-127}` average mass against a `0.918` demand),
and the all-words half runs on the S2 program + the ladder collapse (302-A), terminating — by the
quantifier audit (301) — at the *same* seam. **Neither branch of the new route meets a vacuum
term.**

> ### **The session's route-change, stated as a trade:** the old route was 3.32 bits *short* with no further selection to make; the new route *closes* — with 0.94 bits to spare on the structured side — conditional on one selection (cleanliness) whose average-case room is **127 bits** and whose failure set has density `2^{-46.2}` (zero-relation form). The vacuum did not vanish; it was traded for the selection problem — and the trade is strictly favourable: for almost all fields (288-A) and for any certified field (301-A) the new route simply wins.

**Dispositions.**

- The **design-half program** (Terwilliger SDP, exact clique, catalogue-exactness) and the
  **landing-half arithmetic** (`≈ 0.2$–$0.3` bits/root) **leave the critical path**. They remain
  correct mathematics about the old route's residual and the model-scale extremal (truth 12 =
  `τ(D_3)`), and become the *backup* route's endgame should the seam resist.
- The **upstairs RSD-conditional chain** (132-A + RSD, margin 2.85) likewise becomes a backup:
  the primary chain no longer contains a theta comparison.
- **S4's genuinely surviving content**: nothing structural beyond the seam — the MCA class object
  *is* R111's `N(λ)`, now on the verified chain; the MCA/list difference is fully accounted by the
  attack sides (proved) and the rung offset (278-C).

## 4. The global picture after the audit

```
critical path      the seam, in its softest clothing (287-B, even-half only, per 303-A)
                     - almost all fields: PROVED (288-A: zero-relation density 2^-46.2,
                       mass form 2^-113.0)
                     - a given field: one certified ternary-exclusion computation (301-A)
                   + the S2 finite items (Lemma D; M's flag pass; planes-in-zoo; per-rung
                     288-B bookkeeping) -- all conditional-on-clean, finite in shape
backup routes      the R216-272 ledger (+3.32; design/landing split; SDP program) and the
                   upstairs RSD chain (margin 2.85) -- correct, intact, no longer needed first
superseded         the vacuum as a critical-path object; the packing/completion accounting;
                   Banaszczyk, the Gaussian, RSD (structured side)
unchanged          both attack sides (proved); the almost-all theorems; the answers
                   delta*_mca = 125/256, delta*_list = 126/256 (conjectural, two-sided as before)
```

## Fences

§1 verifies 287-A's three steps against the quoted text of R111 (the formula, step B, and the
constants); the parity constraint is *dropped* in 287-A (safe direction) and *retained* in 303-A
(the refinement); one residual check remains at promotion-to-paper grade — that the coset values
`t_λ` exhaust what `\max_λ` ranges over, which R111's class-by-class verification (44 primes)
already exercised. 303-A's `𝔮`-identification uses R282 §2's displayed congruence. §3's
"superseded" is a statement about **routes**, not truths: the `+3.32` remains the correct residual
*of the old accounting*, and nothing here disproves or absorbs it — the new route simply does not
incur it; should the seam resist, the old route's endgame is the fallback and its residual stands.
The trade sentence compares a deficit (old) with a conditional closure (new) and says which is
preferable under 288-A/301-A — a judgement, flagged as one. No computation was run.

**The prize is not proved.** But the books are now consolidated: one critical path, one seam, one
even-weight refinement that makes five of R111's own measured primes worked examples of
cleanliness — and the number that haunted the previous session, `+3.32`, is revealed to have been
the price of a road no longer taken.
