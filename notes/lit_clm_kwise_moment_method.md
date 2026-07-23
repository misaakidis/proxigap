# CLM (Chung–Liu–Mitzenmacher) "Testing k-Wise Independence over Streaming Data": the annealed second-moment method, worked tight, in the EXACTLY-independent world

*2026-07-23. Paper provided by the user (PDF, 13 pp; Chung, Liu, Mitzenmacher). Assessed
against C1 with the pun guard. Verdict: NOT a pun — this is our moment object at low order,
written over the ±1 group instead of F_p^*. It is a RIGOROUS, TIGHT worked instance of the
local-fails/global-succeeds large-sieve move Layer-2 needs, but it is a magnitude-only (AG)
SECOND-MOMENT method = ANNEALED by construction, free precisely because its independence is
EXACT (no exceptional set = no glass). As a C1 transfer: TEMPLATE + third independent
confirmation that quenched info lives in the phases the moment method discards; NOT a
resolution. Tags per RESEARCH_METHODOLOGY.md §3.*

## 0. Front-loaded verdict

`[VERIFIED source; STRUCTURAL-PARALLEL (not a pun); ANNEALED-METHOD; DOES-NOT-CROSS-THE-GATE
but is a borrowable template + a third independent confirmation of the phase-wall]`.

## 1. What the paper proves `[VERIFIED source]`

Estimator `D = (Σ_{i∈[n]^k} z_i v_i)^2` with `z_i = Π_{j} x_j^{i_j}`, the `x_j` independent
4-wise-independent Rademacher vectors in {−1,1}^n. Then `E[D] = Σ_i v_i^2 = ||v||^2` and the
main lemma (3.3): **`Var[D] ≤ 3^k · E[D]^2`, uniformly in n and in v (worst-case over the data
vector), and TIGHT** (v ≡ 1 gives `E[D^2] ~ 3^k E[D]^2`). Improves Braverman–Ostrovsky's
`2^{O(k^2)}`. Proof route: `Var[D] ≤ Σ_{(A,B,C,D)∈D_k} |v_A v_B v_C v_D|`, `D_k` = the
collision set {`E[z_A z_B z_C z_D] ≠ 0`}, partitioned into `3^k` classes (ordered 3-partitions
of [k]), each bounded by `E[D]^2` via a GLOBAL double-AG transformation.

## 2. The exact dictionary to our object `[DERIV]`

| CLM | ours (monodromy k=3 checkpoint / moment routes) |
|---|---|
| `z_i = Π_j x_j^{i_j}` Rademacher tensor character | trace function `P(ξ)` / character sum on μ_n |
| collision set `D_k` (`E[z_Az_Bz_Cz_D]≠0`) | sum-resonant twist classes `(J;J')`, `Σj≡Σj'` (torus rule Q4) |
| "good"/coplanar tuples → local diagonal | **paired** classes → Gaussian main term `k!·s^k` |
| "bad"/non-coplanar tuples (k≥3) | **non-paired** classes → the error `F_3` |
| `Var[D] ≤ 3^k E^2` (4th-moment bound) | `R_k` = 2k-th moment at low order (annealed) |
| local AG fails: `Θ(n^6)` bad vs `Θ(n^5)` axis-diagonals ⇒ `Var≤Θ(n)E^2` | naive per-class overshoot `d^5` |
| global stripe-regroup ⇒ `Θ(n^6)` abundant diagonals ⇒ tight `3^k` | the OPEN `d^5→d^4` Layer-2 saving |

The plot is identical: a **local** charging of 4-tuples to diagonals is short by a factor of `n`
(their `Θ(n)`; our `d`), and a **global** regrouping that matches #diagonals to #tuples recovers
the tight bound. CLM is a rigorous, tight, worked instance of exactly the large-sieve move the
monodromy note (`monodromy_layer2_attack.md` §5, the decisive `w=2` computation) flags as open.

## 3. Why it is nonetheless the SAME WALL (the honest disanalogy) `[DERIV]`

1. **Magnitude-only ⇒ annealed by construction.** CLM bound `|v_Av_Bv_Cv_D|` via AG, which
   **discards signs**. AG on |·| is a pure second-moment (annealed) operation; it can never see
   the cancellation our quenched gate needs. Porting the regrouping naively reproduces the
   annealed bound because our `F_3` is a signed/complex cohomological quantity and the AG step
   deletes exactly the Gauss-sum phases where the `d^4`-vs-`d^5` question lives.
2. **Exact vs approximate independence = no-glass vs the-open-question.** CLM's `z_i` are
   **exactly** 4-wise independent (a designed hash), so `E[z_Az_Bz_Cz_D] ∈ {0,1}` EXACTLY — no
   error term, **no exceptional set, no Griffiths regions**, and the `3^k` bound is tight. That
   is the **infinite-decoherence limit** on the campaign's coherence axis (`log p` = coherence
   strength): designed independence = maximal decoherence = self-averaging for free, because
   there is no coherent arithmetic left to glass. Our problem is hard precisely at FINITE
   coherence, where independence is only approximate (Deligne discrepancy `C^k/√p`, the error
   CLM makes identically zero) and the exceptional primes {1217,1249,2113,2273,2657} are the
   arithmetic residue with no CLM analog.
3. **Fixed low moment vs the tail.** CLM's `3^k` is exponential in the VECTOR dimension `k`, but
   the MOMENT order is fixed at 4 (it is a variance). Our gate needs the `2k`-th moment at
   `k ~ log N` (the tail-resolving order). CLM says nothing about high-moment/tail uniformity —
   the very thing that fails in `monodromy_layer2_attack.md`.

## 4. What is genuinely useful

- **Third independent confirmation of the phase-wall.** Streaming-sketch variance (CLM),
  AG equidistribution (`monodromy_layer2_attack.md`), and RMT/QECC (`quantum_rmt_attack.md`) all
  top out at annealed at the SAME place, for the SAME reason: the second moment / magnitude
  method discards the signs/phases that carry the quenched information. Three unrelated
  literatures converging on one diagnosis is worth banking. `[DERIV]`
- **A borrowable combinatorial skeleton.** CLM's stripe-grouping + double-AG onto abundant
  non-axis-parallel diagonals is a discrete large sieve whose combinatorics provably CLOSE
  (tight `3^k`). The falsifiable open question it hands us: does a **phase-preserving** version
  (track the Gauss-sum signs of `F_3` instead of AG-magnitudes) make `Σ_{non-paired} F_3` cancel
  to `d^4 p^{7/2}` or leave it at `d^5 p^{7/2}`? CLM proves the *regrouping* closes; the open
  part is whether the *phases* cooperate — exactly the monodromy note's decisive `w=2` residue.
  `[HEURISTIC lead, = the existing OPEN computation, not new]`

## 5. Ledger

| claim | tag |
|---|---|
| CLM Var[D] ≤ 3^k E^2, uniform in n and v, TIGHT | [VERIFIED source] |
| CLM `z_i`/`D_k`/good-bad-tuples ≅ our char-sum/twist-resonance/paired-nonpaired | [DERIV] |
| local-fails (`Θ(n)`) / global-regroup-succeeds (`3^k`) ≅ the `d^5→d^4` Layer-2 move | [DERIV] |
| CLM is magnitude-only AG ⇒ annealed by construction; discards the phases | [DERIV] |
| tight `3^k` free ⇐ EXACT independence ⇒ no exceptional set/no glass = ∞-decoherence limit | [DERIV] |
| CLM = 3rd independent confirmation the quenched signal is in the discarded phases | [DERIV] |
| does not resolve C1; borrowable skeleton = the already-OPEN phase-preserving `w=2` computation | [HEURISTIC] |

## Source
- Chung, Liu, Mitzenmacher, "Testing k-Wise Independence over Streaming Data" (PDF, user-provided,
  read in full this session). Builds on Indyk–McGregor (SODA 2008), improves Braverman–Ostrovsky
  (arXiv 0806.4790, 0903.0034). [VERIFIED source]
