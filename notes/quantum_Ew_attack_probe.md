# Quantum probe: can Shor attack `E_w`?

*2026-07-24. Charge: adversarial follow-up to `pq_security_lens.md` §3c and
`quantum_diamantane.md` §7. Object: for a vector `M` supported on the public
cyclic domain `μ_n ⊂ F_p^×`,*

`E_w(M) = (p_1(M),...,p_{2w}(M)),   p_k(M) = Σ_i M_i ω_i^k.`

*The intended security question is not whether a quantum computer can run the
public decoder: it plainly can. It is whether an HSP/period/hidden-shift
construction yields a new forgery or a changed IOP counting bound. Tags:
`[VERIFIED source]`, `[VERIFIED corpus]`, `[COMPUTED]`, `[OBSTRUCTION]`,
`[OPEN]`, `[KILLED]`.*

---

## 0. Verdict first

> **The flagged Shor/HSP question is CLOSED for the stated map.** `E_w` is a
> public linear syndrome map on `F_p^n`; its additive kernel is the public
> split BCH/RS-check code. Fourier sampling that kernel returns only the known
> row space. On cyclic rotations of the support it is *equivariant*, not
> periodic: `E_w(R_a M)=diag(a,...,a^{2w})E_w(M)`. Thus there is no hidden
> subgroup or shift for Shor to recover. [COMPUTED] [KILLED]
>
> **A quantum decoder also does not attack soundness.** Berlekamp--Massey /
> Prony is already polynomial time in the injective (`2w`) regime; a coherent
> reversible implementation is known to be useful *inside other quantum
> algorithms*, but it merely recovers the same public sparse word. A faster
> search cannot alter a list-size/counting bound against an unbounded prover.
> [VERIFIED source] [COMPUTED]
>
> **Do not over-close the larger claim.** The literature now contains
> decoded-quantum-interferometry (DQI) algorithms using RS decoders to solve
> specially prepared *inhomogeneous coset-sampling/optimization* problems.
> No reduction found maps a fixed `E_w` fibre, a two-opening forgery, or the
> fold game to that promise. This is evidence against the slogan “all quantum
> use of RS syndromes is irrelevant,” not an `E_w` break. [VERIFIED source]
> [OPEN: no general no-quantum-algorithm theorem]
>
> **Security consequence.** §3c may say **“HSP/period-finding killed; generic
> search priced/misdirected; arbitrary bespoke quantum algorithm open by
> non-existence type.”** It must not say that raw public `E_w` is a hiding or
> binding commitment: above the melting curve it exposes `M` by public
> classical decoding. Any opening forgery attacks the commitment/FS shell,
> not the syndrome map.

## 1. Classification before algorithms

| target claimed by an attacker | what it would mean | outcome |
|---|---|---|
| Change `Λ_max`, `δ`, or `(1-δ)^t` | make a true count have a different value | **[KILLED]**: information-theoretic statement against an unbounded prover |
| Recover a sparse `M` from `E_w(M)` | run Prony/BM (possibly coherently) | **[KILLED as security attack]**: public polynomial-time task in unique range |
| Find another sparse `M'` in the same fibre | exploit non-injectivity/list | **[KILLED above melting curve]**: none exists; below it this is a classical witness/list issue |
| Find one member of a known bad list faster | accelerate a prover-side search | **[PRICED/misdirected]**: may improve runtime, never list cardinality or IOP error |
| Open a commitment two ways | collide/equivocate in Merkle/VC or bias FS | **[SHELL]**: Grover/BHT/QROM accounting, outside `E_w` |
| Extract a secret period/shift | valid HSP/HSSP promise with unknown valuable subgroup | **[KILLED]** for public `E_w`; details below |

The first row is the key type distinction from `pq_security_lens.md` §1.1:
the theorem quantifies over all provers, so it does not assume that an
adversary fails to *find* a word.  The map can affect deployment only by
invalidating the mathematical count or by bypassing the IOP through its
commitment shell; an algorithm does neither merely by being quantum.

## 2. The strongest HSP steelman, written as an oracle

Extend `E_w` from sparse words to the additive group
`G=(F_p^n,+)`.  With `H` the `2w × n` Vandermonde check matrix,

`E_w(x)=Hx^T`.

Then for all `x,y`,

`E_w(x)=E_w(y)  <=>  x-y ∈ ker(H).`

So this is indeed an abelian HSP-looking oracle: its level sets are cosets of
`K=ker(H)`.  But it is the **degenerate public-instance case**:

1. `H`, its rows, and therefore `K` are specified by the public domain and
   public `ω_i`; Gaussian elimination computes them classically.
2. Abelian Fourier sampling of this oracle returns `K^⊥`, the row span of
   `H`, which is also already printed in the parameters.
3. Restricting the oracle domain to weight-`w` vectors destroys the HSP
   promise: an affine coset is not closed under the weight restriction, so
   fibres are `K`-cosets **intersected** with a sparse set, not cosets of a
   subgroup.

Therefore a quantum circuit may prepare/fourier-sample the public syndrome
oracle, but has no unknown subgroup to learn and produces no second sparse
preimage. [COMPUTED] [KILLED]

This corrects an imprecise but harmless shorthand in the earlier audit: the
unrestricted fibres are cosets of the public code; the restricted sparse
fibres are not themselves cosets.

### 2.1 Multiplicative rotation does not restore a period

Let `(R_aM)(x)=M(a^{-1}x)` for `a∈μ_n`.  Changing variables gives

`p_k(R_aM)=a^k p_k(M)`, hence
`E_w(R_aM)=D(a)E_w(M)`, `D(a)=diag(a,a^2,...,a^{2w})`.

It is **equivariance**, not `E_w(R_aM)=E_w(M)`.  A period of a particular
output would require `(a^k-1)p_k(M)=0` for every `k`; generically `p_1(M)≠0`
forces `a=1`.  Exceptional symmetric inputs can have a stabilizer, but it is
a property of that publicly supplied input, not a secret shared by oracle
fibres.  In the injective range, decode the locator polynomial and test its
finite stabilizer classically. [COMPUTED] [KILLED]

The fold is likewise public: squaring maps `μ_n` onto `μ_{n/2}` and splits
even from signed odd moments (`newton_obstruction_audit.md` §1).  It is an
explicit quotient/equivariant transform, not a hidden shift.  A QFT of its
known cyclic group can at most diagonalize a known operation.

## 3. Other plausible quantum routes

| route | best steelman | evidence and obstruction | verdict |
|---|---|---|---|
| Coherent BM/Prony | reversible decoder on a syndrome superposition | RS syndrome decoding is classically polynomial in the unique radius; DQI work explicitly compiles RS BM/EEA decoders reversibly | **[KILLED as forge]** |
| Grover over supports | search `C(n,w)(p-1)^w` for a fibre member | Grover can quadratically reduce an *unstructured* search, but it cannot return a distinct member of a singleton fibre or modify its count | **[PRICED/misdirected]** |
| Quantum walk / element distinctness | find a collision in `E_w` | collision output is a pair of sparse words. Above injectivity it does not exist; below, any resulting pair is a classical soundness witness already quantified over | **[KILLED for core]** |
| RS list decoding | accelerate GS/KV/list enumeration | classical GS/BM are polynomial in their respective radii. A speedup to find an existing list entry affects only prover work, not `Λ_max` | **[PRICED/misdirected]** |
| DQI / Regev reduction | use the decoder to sample a dual coset then solve an RS optimization instance | DQI needs a deliberately prepared amplitude distribution and an inhomogeneous coset-sampling/optimization promise; neither is supplied by a fixed sparse `E_w` target or an opening game | **[OBSTRUCTION] [OPEN boundary]** |
| Hidden polynomial/symmetry | view moments as nonlinear oracle data | HSSP/HPP algorithms require a promise that oracle level sets encode an *unknown* symmetry/polynomial. `E_w` and its symmetries are public; sparse restriction is not orbit/coset partition | **[KILLED]** |
| Fold/NTT hidden shift | use `a↦a²` or Fourier coordinates | both quotient map and roots are public; the displayed equation is equivariance, not `f(x+s)=g(x)` for unknown `s` | **[KILLED]** |

### 3.1 Why DQI is a real caution but not an attack

Jorquera--Sánchez--Wehner et al.'s DQI line, and the later soft-decoder work,
show a genuine quantum use of efficiently decodable RS codes: a reversible
decoder uncomputes a bounded-weight error register, enabling interference
that biases samples for an **optimization** problem.  The 2024/25 soft-decoder
paper formulates the relevant input as a random syndrome plus a chosen error
distribution and obtains inhomogeneous dual-coset sampling.

That is materially different from:

* a fixed public `s=E_w(M)`,
* the request “find `M'≠M` of weight at most `w` with `E_w(M')=s`,” and
* a Merkle/FS opening game.

In the unique `2w` window, the requested second preimage set is empty.  Outside
it, DQI has not shown that it samples the sparse fibre, that it finds a
second word, or that it beats the classical algebraic/list algorithms for
this split, prime-field, constant-fraction BCH setting.  The corpus's
`lit_sweep28_BCH_ternary_near_min_weight.md` independently finds no theorem
even counting the relevant ternary gas.  So DQI blocks a blanket assertion
about *all* quantum RS algorithms, but not the E_w-specific conclusion.

## 4. Threat-model boundary: do not call the syndrome a commitment

`E_w` alone is deterministic and public.  In the above-melting/unique-decoding
regime, anyone receiving `E_w(M)` can recover `M`; it has **no hiding**.
Nor can it have two sparse openings there, by injectivity.  If a protocol
uses it as an auxiliary consistency check, a cheating opening must instead:

1. exploit a genuine non-injective parameter region (a classical arithmetic
   failure to be bounded by the core analysis), or
2. equivocate in its vector commitment / Merkle binding or bias FS challenges.

The latter is exactly the Grover/BHT/QROM shell in `pq_security_lens.md` and
`quantum_core_audit.md`, not a syndrome period. [VERIFIED corpus]

## 5. Sources checked

* `pq_security_lens.md` §1.1, §3c; `quantum_core_audit.md` rows A--H;
  `quantum_diamantane.md` §2.1, §7; `can_we_do_shor.md`;
  `quantum_shor_synthesis.md`; `machine_quantum_capabilities.md` §A.
  [VERIFIED corpus]
* Jorquera, Sánchez, Wehner et al., **Optimization by decoded quantum
  interferometry**, *Nature* (2025), DOI
  [10.1038/s41586-025-09527-5](https://doi.org/10.1038/s41586-025-09527-5):
  RS/Berlekamp--Massey decoding is used reversibly inside DQI; it is an
  optimization construction, not an E_w collision result. [VERIFIED source]
* **Quantum advantage from soft decoders**, arXiv:2411.12553:
  a decoder-to-inhomogeneous-coset-sampling reduction and RS
  Koetter--Vardy applications. [VERIFIED source]
* Decker--Draisma--Wocjan, **Quantum algorithms for hidden nonlinear
  structures**, arXiv:0705.2784; Ivanyos--Sanselme--Santha,
  **Hidden Symmetry Subgroup Problems**, arXiv:1107.2189.  These make the
  oracle promise explicit and show why merely being polynomial/nonlinear is
  insufficient. [VERIFIED source]
* `lit_sweep28_BCH_ternary_near_min_weight.md`: the split `p`-ary BCH,
  ternary, constant-fraction regime has no published polynomial gas count
  located. [VERIFIED corpus]

## 6. Resolution tag

**§3c E_w follow-up: CLOSED for Shor / abelian-HSP / hidden-shift /
period-finding; PRICED or misdirected for generic quantum search and
decoding; OPEN only for an unspecified future bespoke quantum algorithm, not
as an actionable security gap.**
