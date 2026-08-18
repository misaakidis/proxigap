# QUANTUM_ALGOS — ROUND 1 (computed + proved): **the period's entanglement is its Pohlig–Hellman residue, Reed–Solomon states are bond dimension `deg+1`, and the Darmstadt challenge turned out to be reconnaissance we had never done** — the previous round's measured rank law is now *proved* for arbitrary mixed-radix transforms (Fiber Lemma; **12036/12036** cuts, exact SVD, radices 2/3/5/6 and three mixed) and its tempting global corollary is *refuted* off radix 2 (a prime power of `r` is free only when it divides an actual **place value**, not a radix digit — 53 counterexamples in 295); the same lemma prices `|f⟩ ∼ Σ f(ω^j)|j⟩` at Schmidt rank `≤ deg+1` at every cut (**216/216**), so **the prize's own low-degree regime is an MPS and closed to quantum advantage**; and on the public side, round 312's "we have no edge on the Hall of Fame" was right about our levers and wrong about the challenge — the SVP hall is **empty at `d = 52, 58, 70`** because those seed-0 instances miss their own bar by 0.3–0.8 %, while **half of all seeds at `d = 52` sit under it**, giving exactly-verified sub-bar vectors in all three (plus three unfilled Approx-SVP dimensions that fall to one LLL run on the *official* file); **T4, the campaign's one offensive idea, is refuted on external data** (`corr(Δ, log‖v‖) = +0.011`, loses 6/6) and R311's `e^γ` normalised-minimum reading is corrected (the quantity crosses `e^γ` at `d = 26` and is 3.70 at `d = 52`)

**2026-08-18.** Instruction: *explore how our findings can be used for new and for improving quantum
algorithms, e.g. for cryptography and lattice problems, or more broadly; attempt public challenges
and report once you have a successful challenge result.*

Full documents: [`QUANTUM_ALGOS.md`](../QUANTUM_ALGOS.md) ·
[`IDEAL_LATTICE_CHALLENGE.md`](../IDEAL_LATTICE_CHALLENGE.md).

---

## 1. QA-1 — the Fiber Lemma (proved)

For `|ψ⟩ ∼ Σ_{j<N, j≡j₀ (r)} |j⟩` and a cut at place value `L` (`j = aL+b`, `a < H = N/L`):

> the Schmidt rank equals the number of **distinct nonempty fibers** `F_b = {a < H : aL+b ≡ j₀ (r)}`.

*Proof.* With `g = gcd(L,r)`, `aL ≡ j₀−b (mod r)` is solvable iff `g | (j₀−b)`, and then `a` is a
single residue class mod `r/g`. So each nonempty fiber is an AP of difference `r/g`; two are equal or
**disjoint**; disjoint 0/1 vectors are orthogonal. ∎

Closed form, `s = r/g`, `h = gcd(L/g, s)`, `S` the support: `rank = min(H, L/(gh), s/h, S)`.
`h = 1` whenever `L` is a prime power — why radix 2 never sees it.

**Verified 12036/12036** against exact SVD (radix 2 to `N = 2^14`, radix 3/5/6, mixed `2·3·4·5·7`,
`4·9·25`, `8·27·5`). The previous round's law (radix 2, `v ≤ 12`, `r ≤ 39`, no proof) is the
special case.

## 2. QA-2 — the correction

Per cut, `rank ≤ r/gcd(r,L)`: **0 violations in 295 instances**. But the global reading *"max bond
dimension = `r` divided by its radix-prime part"* is **false off radix 2** — 53/295 counterexamples.
Sharpest: mixed radix `8·27·5·7`, `r = 56 = 8·7`; every prime of `r` divides the radix so the naive
rule says 1, but the place values are `7, 35, 945`, none divisible by 8, and the true maximum is 8.

> A prime power of `r` is free only when it divides an actual **place value**. And the max over cuts
> is a **max of mins** — a cut that frees more of `r` shrinks a block. Exact form verified 295/295.

## 3. QA-3 — the keepable sentence

`r | L ⇒ rank 1`: a period dividing a place value is a product state across that cut.

> **The entanglement of quantum period finding is exactly the Pohlig–Hellman residue of the period.**
> Where the classical reduction works there is nothing to entangle; where it fails, the entanglement
> is the failure, and the lemma measures it.

## 4. QA-4 — the no-go that points the right way

`f(ω^j) = Σ_{i≤deg} f_i (ω^i)^j` is an exponential sum of `deg+1` frequencies, so at every
place-value cut `rank ≤ deg+1`, independent of block length. **216/216** respect it; with randomly
spread frequency support the rank is *exactly* `min(2^k, 2^{v−k}, #distinct freqs mod 2^k)`, 64/64.

> An FRI/STARK codeword state is an MPS of bond dimension `≤ deg+1`, simulable exactly in
> `O(v·deg²)`. **The prize's regime is closed to quantum advantage** — and that is the correct
> direction for a soundness result: the protocol is classical because its states are.

Wrinkle, recorded honestly: for *consecutive* degree support the ε-rank at `1e-9` falls **below** the
algebraic bound at 47/216 cuts. Not a degeneracy — clustered frequencies make the Vandermonde ill
conditioned. Low-degree states are *more* compressible than the bound.

## 5. The challenge run

- **A1 closed.** The challenge basis *is* the relation lattice — identity, `Φ_n(α) ≡ 0 (mod det)`,
  `ord(α) = n`, all TRUE on downloaded files at `d = 52, 58, 70`. Round 312 §2 was a reading of a
  paper; it is now a fact about public instances.
- **Threshold model validated**: 0 of 100 posted SVP and 0 of 202 posted Approx-SVP entries lie above
  the bars we compute from the paper's formulas.
- **The gap nobody had looked at**: the SVP hall has no entry at `d = 52, 58, 70`. Their seed-0
  instances miss the bar by 0.3–0.8 % — and BKZ-60 confirms the published `1975` at `d = 52` *is*
  that instance's `λ₁`. But the bar is per-instance and any seed is permitted, and **51 % of `d = 52`
  seeds are under it**.
- **Result** (exactly verified: `Σ vᵢαⁱ ≡ 0 mod det`, integer norms): `d = 52` `‖v‖ = 1829.73`
  (0.9846 GH), `d = 58` `1928.86` (0.9824), `d = 70` `2100.56` (0.9807) — all under their bars, in
  the three unfilled dimensions. Plus `d = 196, 198, 204` under the Approx-SVP bar from **one LLL run
  on the official seed-0 file**, no selection at all; those dimensions are simply unclaimed.
- **Nothing was submitted.** Vectors recorded submission-ready in
  `data/quantum_algos_ilc_results_20260818.json`.
- **The top of the challenge is out of reach, measurably.** 199 of 276 offered dimensions are
  unclaimed in the Approx-SVP hall, everything above the `d = 796` record included — but `d = 1020`
  needs BKZ-90–100 in dimension 1020, and plain LLL (fitted cost `d^{6.1}`: 63 s at 196, 304 s at
  256, 850 s at 300 → **17 days** at 1020) still overshoots the bar by `1.9 × 10⁶`. LLL-only frontier
  `d ≈ 266`, bracketed by measurement. Reachable ceiling on this hardware `d ≈ 480–520`. The high
  dimensions are unclaimed because they cost GPU sieving; only the *low* ones were overlooked.

## 6. Two things we owed and paid

**T4 refuted.** Scoring by the AM–GM defect vs by length, identical budget, real challenge instances:
`Δ` loses 6/6 (2.8×–6.1× longer), `corr(Δ, log‖v‖) = +0.011`, `corr(ι, log‖v‖) = +0.979`, variance
sd 6.2 bits in `Δ` against 30.4 in the norm index. The mechanism: **`Δ` is scale-invariant**, so it
never could have ordered by length. Retracted as a search objective (`LATTICE_TRANSFER.md` §5 bullet
2; Algorithm S's flatness lever, R311). **Not** retracted: the BDD/LWE *distinguisher* claim, which
this does not test, nor **Algorithm F** (`THE_ALGORITHM.md` §2), a filter that maximises `log|N|`
rather than a length score. Round 312's pointer to "`THE_ALGORITHM.md` §S-4" is a dangling
reference — that file has no such section.

**R311's `e^γ` corrected.** `λ₁²/det^{2/d} = (λ₁/GH)²·Γ(d/2+1)^{2/d}/π`; the second factor grows like
`d/2πe` and **crosses `e^γ = 1.781` at `d = 26`**. R311's `h = 8, 16` points are both below the
crossing. Real instances give **3.70 at `d = 52`**. The scale-free quantity is `λ₁/GH` (0.98–1.10),
not the normalised minimum.

**Bonus:** the I1 floor `ι ≥ 0` held on ~24 000 external candidate vectors, zero violations.

## Fences

- QA-1 and QA-4's bounds are **proved**; QA-2's correction and all counts are **computed**
  (exact SVD, float tolerance `1e-9`). Nothing is in Lean.
- The Pohlig–Hellman *framing* is our reading. **No citation was checked this round**, and no prior-art
  search was done for the Fiber Lemma — it is elementary and may be known.
- The challenge result is **not an algorithmic advance**: stock fplll, no campaign lever used. What was
  exploited is that the bar is per-instance and seeds are free. Legal under the posted rules, thin as
  science; the transferable parts are the validated model, the `λ₁/GH` distribution and the two
  corrections.
- `d = 58` and `d = 70` sweep rows are reduction-limited, not `λ₁` measurements; only `d = 52` was
  checked against BKZ-60. The two indices at one dimension share a determinant and are not
  independent samples.
- Hall of Fame state fetched 2026-08-18. It was **not** verified that the site's checker regenerates
  the same lattice from `(index, seed)` — nothing was submitted.
- No subagents, no workflows, no corpus-ledger claims.

**The prize is not proved.** This round proves what was measured, refutes what generalised wrongly,
retracts what we owed, and shows the prize's own regime is one a quantum computer cannot help with.
