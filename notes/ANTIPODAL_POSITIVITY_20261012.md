# Antipodal positivity: what worked, the insight, and the directions for an inductive proof

*2026-10-12, session wrap-up. Harness `experiments/o026qs_antipodal_positivity.py` (about 3 s, claims A1–A7, B1–B10).
Companion to `notes/KUMMER_TRACE_POINT_FORM_20261011.md` §27.8–27.11 (harnesses `o026qn`, `o026qo`, `o026qp`, `o026qr`) and to
`THE_COMPLETE_CHAIN.md` with its audit `notes/AUDIT_COMPLETE_CHAIN_SCOPE_20260911.md`. Tags: `[P]` proved, `[T]` computed exactly
(harness named), `[D]` derived reading, `[C]` conjecture, `[X]` retracted. **The prize is not proved.***

---

## 0. One sentence

Every remaining piece of the prize outside the prime certificate is one principle, **antipodal positivity**: *a sum of
2-power roots of unity cancels only through antipodal pairs, and such pairs must be inherited from antipodal pairs of points*
(for a valid, pair-free configuration nothing cancels completely). At 2-power order the only exact cancellation is pairwise
(Lam–Leung); the 2-adic substitute for a sign is **the parity of the valuation** across each fold.

## 1. What worked this session (banked, with harnesses)

- **R2, the squeeze.** σ₃'s top-split law at every node, the first two Stieltjes coefficients `g₁ ≥ 1`, `g₂ ≥ 1`, and the
  `S_k` law for every odd `k` (Lucas on `C(k,3)`) are `[P]` (o026qp 158–176); committee sums are matching polynomials in power
  sums and glue by a coproduct; `τ_m, σ_m` are square roots of power-sum Hankel determinants; `σ_{2k+1} ≡` staircase Schur
  mod 2; the carry law (o026qn 50–57).
- **R1, the lift kinks.** (M2-G) for every `|A|` at every `n ≥ 128` by the square-over-two-cubes factorisation, its second
  layer and the quarter-turn trace, hence **lemma (F) for `e = 1` odd-attainment seed births is `[P]` at `n ≥ 128`** (o026qo 61–66).
- **Four mechanisms carried every proof:** (i) valuation parity as a 2-adic sign (`σ = E² + ε⁻¹O²`; the one-tick law;
  the trace pairing); (ii) the fold is Frobenius — doubling below one turn, translation by a turn above (carries); R2 and R1 are
  its two regimes; (iii) orders are root multiplicities at `x = 1` (Lucas mod 2, Kummer for carries); (iv) gluing is an
  inf-convolution with the strictly convex cross term `j(m−j)d = m²/2 − j²/2 − (m−j)²/2`.

## 2. New in this wrap-up (harness `o026qs`)

**The characteristic-2 Stieltjes data (Part A).**
- `[T]` (A1) The 2-adic Stieltjes property is **not generic**: random centred points fail it; Box points pass. So no
  general-position argument can prove R2; the proof must use the Box (cosine) structure.
- `[T]` (A2), (A3) The data are invariant under translations `K+4`, dilations `3K` and every random 2-adic **tree isometry**.
  `[X]` Fold-time `K ↦ 2K−1` is *not* exact doubling (a counter bug in a scratch run had suggested it): odd excess ticks are
  carried as `2e+1` (`σ₃: 13 → 27` at `(5,9,37,49,69,81,105)`; `τ₅: 25 → 51` at `(5,25,45,53,65)`). The exact Frobenius is
  `K ↦ 2K`: `chord_{2K} = s·chord_K²` `[P]`.
- `[P]`/`[T]` (A4) **Tropical Hermite–Biehler.** With `E = (ord σ₁, ord τ₁, ord σ₃, ord τ₃, …)` and step-2 slopes
  `F_i = E_{i+1} − E_{i−1}` (alternately σ- and τ-slopes), `ord g_i = F_{i+1} − F_i`. **Stieltjes ⟺ the σ- and τ-slopes
  interlace strictly.** σ is the even/cos channel, τ the odd/sin channel.
- `[T]` (A5) **A birth costs at most one tick**: at a root split of depth `d = 1`, `ord σ_m` is the tropical gluing value
  `min_j[ord σ_j(A) + ord σ_{m−j}(B) + j(m−j)]` or one more.
- `[T]` (A6) **σ-convexity**: every σ-profile `f(j) = ord σ_j(X)` (on `j ≡ |X|` mod 2) has second differences `≥ 2`, minimum
  exactly 2, for both parities of `|X|`.
- `[D]` **The σ half of Stieltjes by induction across folds, modulo (L2).** Let 𝓕 be the class sets whose pairwise sums share
  one 2-adic valuation and whose differences lie deeper (chiral sets and their half-step rotations; closed under halving and
  subsets). Every member is an exact Frobenius power of a birth, and a birth is two Frobenius images glued at the root.
  Subtract the uniform sum-factor part `f̂`. Then: Frobenius doubles `f̂` exactly, so the halves' second differences are `≥ 4`;
  `f̂_A(j) − j²/2` is convex, an inf-convolution of convex functions is convex, so the tropical gluing has second differences
  `≥ 4`; the birth tick costs at most 2. Hence second differences `≥ 2`, i.e. `ord g_{2k−1} + ord g_{2k} ≥ 2` for every `N`,
  **given (L2): at a birth in 𝓕, σ is tropical or one tick above** (`[P]` at `m = 3`, o026qp 159–160 with every shift `r`;
  `[T]` beyond). The τ half needs the interlacing of (A4); τ is σ with one probe point at the centroid (exactly:
  `τ_m(X)` is the coefficient of `z` in `σ_{m+1}(X ∪ \{z\})`), which explains the τ cross term `(j+1)(m−j)d`; whether gluing
  preserves the interlacing is open.
- `[P]`/`[T]` (A7) **Circle formula**: `σ_m(K) = t^{C(m,2)} Σ_B SV(p_B)·W(B)²`, `p_a = t^a`, `SV` the symmetric Vandermonde,
  `W(B) = Π_{a<b}[(a+b)/2]_t` the sum-class twist. `[X]` "the sum class is invisible" in its literal form: dropping `W` moves
  `(25,57,69,81,113)`, `m = 3`, from 52 to 56.

**Records of pair-free sets and (K1) (Part B).** `e_j(T) = Σ_{|S|=j} ζ^{σ(S)}` in `ℤ[ζ_{2h}]`, `v(π) = 1`, `v(2) = h`.
- `[P]` (B1) **One-tick law.** The radix split `e_j(T) = P + ζQ` (`P, Q ∈ ℚ(ζ²)`, even valuations) gives
  `v(e_j) ∈ \{\min(vP, vQ), \min + 1\}`; `e_j = 0` iff `P = Q = 0`.
- `[P]` (B2) **Wick**: `J!·e_J(T) = haf[z_a + z_b]` — the middle layer is the hafnian of the half-angle cosine Gram matrix
  (pair-free = no zero entry). 2-adically the hafnian is forced divisible by `J!`, so as an honest sum it is worse than `e_J`.
- `[P]` (B3) **The fold as an exp map**: `E_T(X) = E_{2T}(−X²)^{1/2}·exp Σ_{k odd} p_k X^k/k`, and
  `XB/A = tanh Σ_s artanh(ζ^s X)` — the tangent of the record is the Möbius (Einstein) sum of the points, composition of
  hyperbolic translations along one geodesic; our S-fraction is Lambert's continued fraction of this tanh.
- `[T]` (B4) **RSC and DAP** at `h = 16`, `|T'| = 5`: 292 classes, 12 self-conjugate = 12 reflective, DAP holds. Scratch:
  `h = 16`, `|T'| = 7`: 36/36; `h = 32`, `|T'| = 5`: 33/33.
- `[T]` (B5) **Rigidity**: the middle record coincides under a tree isometry only for dihedral images (sample; scratch: 0 of
  15,025 non-dihedral images at `h = 16, 32`). RSC is its reflection case.
- `[T]` (B6) **Fold-by-fold inheritance**, `h = 8` exhaustive: no record vanishes; a whole parity class with terms present
  cancels in 64 records, always inside a 3-term radix expansion (two-term relations inherited from one level down — the halves'
  total sums antipodal, or two lower records antipodal up to rotation); classes of `≥ 3` terms (128) and 4-term expansions
  (1792) never cancel. Scratch: on the middle layer larger cancellations do occur (twisted-trace sums), 67 of 72 with both
  halves reflective, 5 balanced exceptions with no visible symmetry — **positivity is a property of the butterfly pair
  `(P, Q)`, not of each wing**.
- `[T]` (B7) **Shortest swap**: for sets *with* antipodes, every vanishing record's minimum-swap antipodal pairing of
  `j`-subsets contains a single swap `a ↦ a + h` (131/131 at `h = 8`). So `(K1)` is the **exchange lemma**: *if the `j`-subset
  sums of `T` pair antipodally, some pairing uses a single swap (a diameter)* — impossible for a pair-free `T`.
- `[T]` (B8) Records are shallow but can pass one turn: deepest `v = 24 = 1.5` turns at `h = 16`, exactly one record `≥ 1` turn.
- `[P]` (B9) **Clark**: the boundary fibre of a Blaschke product with an `L`-fold zero at the centre carries a positive design of
  strength `L − 1`. With the corpus's squeeze, **error sets of long gaps are boundary fibres of Blaschke products**; the attack
  is the fold `z^M` (fibres = cosets = 2-adic balls); safety is **Blaschke rigidity** (weighted Lam–Leung).
- `[T]` (B10) **Archimedean positivity fails**: real lines at 0°, 1°, 32° and ≈103° (`|cos| ≥ 0.2` for every pair) have
  vanishing middle hafnian. The truth is arithmetic.

## 3. The insight

- **One configuration, every place.** In the Poincaré disk the points are ideal points and the fold is the Blaschke product
  `z²`; in the Bruhat–Tits tree of `PGL₂(ℚ₂)` they are ends and the fold is Frobenius below one turn and translation by a turn
  above; at odd primes the fold is an isometry (2 is a unit), which is why odd moduli carry no fold information and enter only
  through (K2). **The disk and the tree read the same binary digits from opposite ends**: antipodes are the farthest pair in the
  disk and the closest pair (a cherry) in the tree, so "pair-free" is the same condition at both places.
- **FFT.** `ζ^s = Π_i (ζ^{2^i})^{s_i}`; replacing the twiddle factors by square waves (Walsh–Hadamard) kills (K1) at once
  (`T = \{0,1\}` gives `e₁ = 0`). The content of (K1) is the twiddles, i.e. the carries — the corpus's carry–section identity.
- **Physics.** The record is the grand-canonical partition function of free fermions with levels `T` at real time `π/h`; `e_j` is
  the canonical amplitude; (K1) is "no accidental selection rules" (Curie in reverse: a symmetry of the effect must be present
  in the cause); Galois twins are the hidden symmetry making all odd bins vanish together; Parseval turns it into
  `R_j − R'_j > 0`.
- **Positivity, classically and here.** Total positivity of the Hurwitz matrix of a stable polynomial gives both its
  coefficients (our (K1)) and its minors (our Stieltjes) at once — nothing cancels. The 2-adic analogue: nothing cancels beyond
  inherited antipodal pairs, with valuation parity as the sign.

## 4. Promising directions for an elegant inductive proof (ranked)

1. **Positivity of the butterfly pair by induction across folds.** Carry an invariant on `(P, Q)` at each radix level, not
   on each class. Template: the σ-convexity proof (exact Frobenius, a birth costs at most one parity tick, inf-convolution).
   The missing piece is a quantitative invariant that survives balanced ties; candidate: the pair's valuation is within one
   tick of a tree-determined value (valuations are tree functions except on the middle layer).
2. **The exchange lemma (shortest swap).** Purely combinatorial on the Johnson graph of `j`-subsets, with deletion
   `e_j(T) = e_j(T−s) + ζ^s e_{j−1}(T−s)` as the induction. Within one pair the moves uncross (sum-preserving), so a shortest
   transport has non-crossing chords; the proof must use the *global* pairing, since two non-crossing quarter turns also make a
   half turn.
3. **Reflection inheritance on the middle layer**: both halves reflective and one class cancels ⟹ the other survives (U4
   generalised; 67/72 of the cases), plus a mechanism for the 5 balanced exceptions.
4. **Weighted Lam–Leung / Blaschke rigidity** for general lines (needed regardless of (K1)): equal weights is a theorem
   (fold + Lam–Leung); unequal weights (off-centre zeros) is open; first case `ρ = z^L(z−a)/(1−āz)`.
5. **Cartwright's theorem** `[D]`, untested (raised at the close of the session). Cartwright: an entire function of exponential
   type `< π` bounded on the integers is bounded on the real line (with the Cartwright–Levinson regularity of zeros for functions
   of Cartwright class). The record is a sample of an exponential polynomial: `F_j(θ) = Σ_{|S|=j} e^{iσ(S)θ}` at `θ = πu/h`,
   `u` odd, and Lam–Leung is exactly **aliasing at the odd bins**. Each fold halves the frequency range by aliasing (radix
   split), so after enough folds the surviving piece has type below the Nyquist rate of its sampling lattice, where a
   Cartwright-type estimate controls the function by its samples. A Cartwright lower bound would be an archimedean input, and
   (B10) shows archimedean information alone cannot suffice, so it must be combined with the arithmetic of the fold — the
   product formula across places is the natural glue.

## 5. What still stands between this and the prize (outside the prime certificate)

(K1)'s middle layer (DAP / the exchange lemma), the general-line bridge (weighted Lam–Leung), (L2) for σ at general `m`, the τ
interlacing, and the bookkeeping items O5, O6. Retractions owned this session: o026qp claim 139, the node inequality of claim
171, o026qn 52b's shallow-lead line, the Hankel parity fold, claim 167's `S_k` upper bound, L1 in its literal form, and the
exact fold-time doubling of (A2). **The prize is not proved.**
