# P-FREE — the universal discriminant, the crystal at the ramified prime, and a better tube
**2026-08-13. INTERIM NOTE, written as the exploration runs** (per instruction; HANDOFF still
untouched). Explores the "p-free breakthrough" flagged in `DELTA_SANDWICH` §3 and a candidate
better "tube" object. Experiment: `experiments/pfree_universal_disc.py` (results §4 — filled in
after the run; everything before §4 was written first).

---

## 0. What "p-free" can and cannot mean — the target, fixed first

**Uniform-in-`p` bounds are impossible.** At `p = 17, n = 16, h = 1` there are 688 accidental
solutions at `j = 8` — the accidental count for small `p` is genuinely `≈ C(n,j)/p^h`,
exponential. So no theorem can bound accidentals by `poly(n)` uniformly in `p`. The correct
p-free target is different:

> **Find a single p-free OBJECT whose per-prime slices are the solution sets, and prove the
> bound as a structure theorem about that object** — so that `p` enters only through the
> trivially-correct annealed factor, never through the argument.

## 1. The object exists: the universal discriminant

For `A ⊆ μ_n` (as exponents, `|A| = j`) and window index `i`, put

> **`d_i(A) := |N_{ℚ(ζ_n)/ℚ}(Â(i))| ∈ ℤ`** — one integer per subset, no `p` anywhere —

and the **universal discriminant** `Δ_{n,j,h} := ∏_{A non-crystal} ∏_{i≤h} d_i(A)`. Then:

- **`A` is an accidental solution over `𝔽_q`, `q = p^f`** (any finite field containing `μ_n`)
  **iff `p | d_i(A)` for all `i ≤ h` through compatible primes.** The one integer `d_i(A)` sees
  *every* finite field at once — the object is universal over `Spec ℤ`, not per-`p`.
- **Theorem B′ is a height bound on it:** `d_i(A) ≤ ‖ε‖₂^{n/2}`, attained.
- **Theorem C is its horizontal-degree bound:** a nonzero `d_i(A)` has `O(1)` prime factors of
  size `2^{B}`; summing over `A` is exactly the field-averaging count.
- **S-B″ becomes a factorization statistic:**
  > `#accidentals at p ≤ Σ_A v_p(∏_i d_i(A))`, so S-B″ ⟺ **no large prime appears in
  > `Δ_{n,j,h}` with multiplicity exceeding the annealed prediction `≈ φ(n)·C(n,j)/p` (h=1).**
  The mass formula `Σ_p v_p(Δ)·log p = log Δ ≤ C(n,j)·(n/2)·log j` is the product formula,
  packaged; the open problem is that the mass is not *concentrated* on any single prime.

**This is the p-free breakthrough in statement form**: one explicit integer sequence, one
equidistribution question about its prime factorizations — no `p` in the hypothesis. Whether it
is a breakthrough in *proof* depends on §3's literature and on the reciprocity structure §4
measures.

## 2. The conjecture this frame makes visible: **the crystal lives at the ramified prime**

`2` is the *unique ramified prime* of `ℚ(ζ_{2^b})`. Everything structural in this program — the
fold `ε_β = 1_A(β) − 1_A(β+n/2)`, the coset tower, Theorem A's descent — is 2-adic. Everything
gaseous — accidentals, equidistribution — happens at *split* primes `p ≡ 1 (mod n)`. So:

> ### CONJECTURE R (registered; tested in §4)
> The divisor of `d_i(A)` on `Spec ℤ` decomposes as **structure at 2 + gas at split primes**:
> the 2-adic valuation `v₂(d_i(A))` is a *structural* function (large ⟺ `A` is near-crystal,
> computable from the fold tower), while the odd part behaves annealed (per-prime masses
> `≈ φ(n)·C(n,j)/p`, no concentration).

If R holds, the crystal/gas dichotomy — the whole sandwich — is the ramified/split dichotomy of
`ℚ(ζ_{2^b})`, which is about as fundamental (and as p-free) as the program could hope: **the
smooth domain's structure is the shadow of ramification at 2.** A first consequence is already a
theorem: at `j = 2`, `Â(1) = ζ^a(1 + ζ^{d})` and `N(1+ζ^d)` is a power of 2 for every
`d ≠ n/2` (it is `Φ_{2^t}(−1) = 2` on the subfield), so **every non-crystal pair has 2-smooth
discriminant ⟹ no accidental pairs at any odd prime** — D1 re-proved from the ramified side,
with no combinatorics.

## 3. Priced this round (dead ends recorded before the experiment)

- **Smith normal form / elementary divisors.** Tempting: extra mod-`p` kernel of an integer
  matrix ⟺ `p` divides an elementary divisor — a p-free invariant. **Dead for us:** the
  `𝔽_p`-kernel of the moment map is *always* huge (dim `≥ n − 2h`); accidentals are extra
  **0/1 points** of that kernel, not extra kernel dimensions. SNF controls rank drops, not
  lattice points in boxes. (Recorded so nobody re-walks it.)
- **Switching/swap chains between fibres** (the Wormald-style p-free ratio argument): a single
  swap changes `Φ_h` by `γ(x) − γ(y)`; reaching a generic fibre needs `t` swaps with
  `2t·log₂n ≥ h·b`, i.e. `t ≈ 26 000` at the prize — chain losses `poly^t` kill it.
- **Slice rank over ℤ.** Specialization mod `p` can only *lower* rank, and lower rank means
  *more* solutions — the inequality points the wrong way. A p-free slice-rank proof would need
  an upper bound surviving specialization; none is in sight. (The CLP shape remains beautiful
  and remains priced out.)
- **Literature to fetch (named, not yet read):** integer **circulant determinants** — Dedekind's
  group determinant, Newman ("On circulants"), Kaiblinger — study exactly which integers arise
  as `Res(P_A, x^n−1)` and their congruence constraints; the `d_i(A)` are their cyclotomic-field
  factors. Also Lehmer-problem literature on small norms of cyclotomic integers (the *lower*
  tail of `d(A)`, complementary to our upper-tail question).

## 4. The experiment — factorization statistics of `d₁(A)` at `n = 16` (exact, exhaustive)

*(Written after the run; script `experiments/pfree_universal_disc.py`, data
`notes/data_pfree_universal_disc.txt`. Computed `d₁(A) = |N(Â(1))|` exactly — negacyclic
determinant over ℤ — for ALL subsets of `ℤ/16`, `j = 3..8`; factored every value.)*

**The dictionary is exact.** `#{A : 17 | d₁(A)}` at `j = 6` via factorization = **3136** =
the per-field census over all odd dilated windows. The universal object and the census agree
to the integer.

**(R1) confirmed, with a bonus.** The odd primes appearing are exactly those with
`μ_16 ⊆ 𝔽_{P^f}`, `f = ord(P mod 16) ∈ {1, 2, 4}` — including **inert-degree primes the
per-`p` census never saw**: `P = 3 (f=4)`, `7, 23, 31 (f=2)`. The universal object
automatically counts accidentals over extension fields `𝔽_{P^f}`. No degenerate primes.

**(R2) confirmed sharply — and one claim is now a THEOREM.**
> **Parity law at the ramified prime [PROVEN, one line].** Modulo the ramified prime
> `𝔭₂ = (1−ζ)`: `Â(1) = Σ ε_β ζ^β ≡ Σ ε_β ≡ ‖ε‖₂² (mod 𝔭₂)`. Hence
> **`v₂(d₁(A)) = 0 ⟺ ‖ε‖₂² is odd`**, and `‖ε‖₂²` even forces `v₂ ≥ 1`.
Measured: all four odd-`‖ε‖²` rows have `v₂ = 0` identically (17 368 subsets); all even rows
have `v₂ ≥ 1`. Beyond parity, `v₂` is **quantized with gaps** (`‖ε‖² = 2`: `v₂ ∈ {1,2,4}`,
never 3; `‖ε‖² = 4`: `{1,2,3,5,6}`, never 4) and at the full fold weight `‖ε‖² = 8` it is
**exactly 7 for all 256 subsets** — the 2-part is a deterministic function of the fold tower,
as Conjecture R's structural half asserts. (The gap pattern is the iterated-fold valuation;
deriving its exact law is a clean self-contained exercise, queued.)

**(R3) confirmed once the extension degree is priced.** The correct annealed mass is
`(φ(n)/f)·C(n,j)/P^f`. Split primes (`f=1`): ratios 0.3–1.8 across all `j` (e.g. `P=97, j=8`:
1024 vs 1061, ratio 0.97). Degree-2: `P=7, j=5`: 384 vs `4·C/49 = 356.6`, ratio 1.08.
Degree-4: `P=3, j=5`: 160 vs `2·C/81 = 107.9`, ratio 1.48. **No prime concentrates beyond a
factor ≈ 2 of annealed, at any degree** — the empirical form of S-B″, now a property of one
integer sequence. (All masses are multiples of 64 — the dilation-orbit quantization, itself
structural.)

## 5. A better tube object — two candidates, one preferred

**(i) The arithmetic incidence divisor (preferred).** Replace "the tube of codewords near a line
over `𝔽_p`" by

> **`𝒯 := {(A, 𝔭) : 𝔭 | (Â(1), …, Â(h))} ⊆ {j-subsets} × Spec ℤ[ζ_n]`** — the incidence
> divisor between the subset family and the arithmetic base.

Every theorem of the program is a slice or a projection of `𝒯`: vertical fibres over `𝔭` = the
solution sets (S-B″ = vertical fibre bound); horizontal fibres over `A` = the prime factors of
`d(A)` (Theorem B′/C = horizontal degree bound); the crystal = the components of `𝒯` lying over
the ramified prime 2 + the char-0 locus; the sandwich = "`𝒯` is flat away from 2 up to annealed
transversal intersections". The tube stops being a per-line, per-field set and becomes **one
arithmetic surface**, which is the object a p-free proof should manipulate. The product formula
is its degree theory; what is missing is — as ever — its *equidistribution* theory, but now
stated as: *the vertical fibres of `𝒯` all have the same size up to poly, except over 2.*

**(ii) The fibre-profile object.** Per line, replace the tube *set* by the function
`Λ : 𝔽_p → ℕ`, `γ ↦ #{codewords at distance ≤ δ from f₁ + γf₂}`. The three norms of `Λ` are the
three questions: `‖Λ‖₀` (support) = **mca**, `‖Λ‖₁` (mass) = **annealed**, `‖Λ‖_∞` = **list
decoding**. The crystal is the *flat* profile (support `2^{N H₂}`, height 1); the gas is the
*spiky* profile (small support, huge height). The sandwich says the extremal profile is
flat-plus-spike — and the reason "mca safety ⟹ list safety" (CS25 Thm 2) does not reverse is
that `‖·‖₀` and `‖·‖_∞` are the two extreme norms of the same function. This object is the right
*bookkeeping* frame (it is what the γ-fibre decomposition has been implicitly), but candidate
(i) is the one that changes what a proof could look like.

## 6. Where this leaves the p-free program

1. **Statement-level p-freeness: achieved.** S-B″ ⟺ factorization statistics of `Δ_{n,j,h}`;
   the hypothesis mentions no field.
2. **The dichotomy has an arithmetic name:** structure = ramification at 2, gas = split
   equidistribution (Conjecture R, supported by §4 and by the `j = 2` theorem).
3. **The proof-level gap is unchanged in difficulty but changed in shape:** it is now "no large
   prime concentrates in one explicit integer sequence" — the kind of statement circulant-
   determinant and Mahler-measure people have tools for, and the right question to carry to
   that literature (fetch list in §3).
4. **The better tube is `𝒯`**, the arithmetic incidence divisor — one object over `Spec ℤ`
   whose flatness-up-to-annealed *is* the sandwich.

**Fences.** §4 is `n = 16`, `h = 1` only, and its claims are the data file's summaries — the
per-prime annealed comparison is a shape check, not a proof of R. The `j = 2` two-smoothness is
proved; Conjecture R beyond it is registered, not proved. The switching/SNF/slice-rank verdicts
are priced arguments, not impossibility theorems. HANDOFF untouched per instruction.
