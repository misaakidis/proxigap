# STARK safety as a glass problem: configuration and protocol bounds

**2026-10-26. Status: [C] research programme; [D] literature reading and elementary reformulations as marked. No prize result is banked.**

The objective is a bound determined by the field, evaluation domain, code rate,
proximity threshold and protocol rules, without identifying individual dangerous
lines. The glass viewpoint remains the organising framework. Parisi's overlap
hierarchy is one candidate tool within that framework; variational comparison,
cavity inequalities and constraint-satisfaction methods are other candidates.

## 1. The quantifier stays; enumeration can go

**[D] Target.** For a fixed configuration C, write

```text
epsilon(C) = sup over admissible cheating strategies A
             Pr_R[verifier accepts a false statement under A].
```

The probability is over the protocol's prescribed randomness R; A sees only
the randomness revealed before each move. A configuration theorem would give
`epsilon(C) <= U(C)` without listing the strategies or their induced lines.
It must preserve that order of moves. Choosing a strategy after seeing all of
R would define a different, stronger adversary.

For the proximity-gap component alone, the corresponding target is a uniform
bound on `sup_L |Bad(L)|`. A proof by an invariant, comparison inequality or
positive certificate can cover all L without enumerating them. Thus bypassing
line identification is a meaningful objective; replacing the supremum by an
average over lines would change the objective.

**[D] Current scope fence.** The line-free set counts and odd-sector problems
in [the safety note](STARK_SAFETY_20261024.md) control the model line. Their
extension to general lines needs an additional general-line incidence bound;
see [conditional theorem §9.36](CONDITIONAL_THEOREM_20261022.md) and
[the general-line discussion and subsequent corrections](ETHEREUM_STARK_PROVED_DELTA_20261024.md).
The latter includes revisions to (G0′); its earlier numerical forms must not
be assumed. Even a complete proof of odd-sector emptiness would leave this
bridge, and subsequent protocol composition, to establish.

## 2. Methods beyond Parisi

These are readings of the cited results, followed by proposed transfers. None
of the source theorems is asserted to apply to the deterministic STARK instance.

| Method | Established contribution [D] | Proposed STARK use [C] | Missing hypothesis or bridge |
|---|---|---|---|
| [Guerra interpolation](https://arxiv.org/abs/cond-mat/0205123) | Variational bounds on quenched free energy, uniform in system size, with a sum-rule remainder | Compare the certificate landscape with a tractable reference and certify the remainder's sign | A comparison valid at the named arithmetic instance and uniform in adversarial choices; finite-size uniformity is not uniformity over disorder |
| [Aizenman–Sims–Starr](https://arxiv.org/abs/cond-mat/0306386) | A variational principle over random overlap structures, a class broader than ultrametric hierarchies | Search for an upper envelope without requiring Parisi ultrametricity first | A STARK comparison functional and a proved inequality relating it to occupied challenge fibers |
| [Franz–Leone](https://arxiv.org/abs/cond-mat/0208280) | Replica variational bounds for diluted spin models and random constraint problems, including ground-state bounds | Encode algebraic consistency as a constraint system and seek a certified exclusion or counting bound | Deterministic, highly dependent cyclotomic constraints do not satisfy the random-model assumptions automatically |
| [Mézard–Zecchina cavity/survey methods](https://arxiv.org/abs/cond-mat/0207194) | A statistical-mechanics description and algorithm for random satisfiability | Diagnose clustered certificate families and propose a trial variational structure | An algorithm or cluster picture supplies no certified worst-case upper bound by itself |
| [Borgs–Chayes–Pittel number partitioning](https://doi.org/10.1002/rsa.10004) | A rigorous phase transition for random integer partitioning | A reference ensemble for the odd-sector zero-level problem | Random integer weights differ from fixed cyclotomic modular weights; the named-instance comparison remains open |

**[C] Selection principle.** Prioritise a one-sided bound that is sufficient
for safety. Solving the entire landscape, proving an exact limiting free
energy or establishing ultrametricity could be unnecessary. Failure of raw
overlap ultrametricity does not rule out the broader variational programme.
The existing [Guerra audit, R8](../Proxigap/Domain/ROUTES.md) still applies:
an average-over-words inequality does not close the supremum-over-words gap.

## 3. An exact configuration landscape to use as a test

**[D] Elementary reformulation, not a new arithmetic estimate.** At an
odd-sector level v, retain the safety note's `d_v`, root `a_v` and odd
frequency window `W_v`. For nonzero `t in {0,+1,-1}^{d_v}`, define

```text
H_v(t) = number of k in W_v for which
         sum_e t_e a_v^(k e) != 0 mod p,
Z_v(tau) = sum over nonzero ternary t of exp(-tau H_v(t)),   tau > 0.
```

The finite-field residues enter through exact equality tests; the resulting
energy is an ordinary nonnegative integer. No ordering of finite-field
elements or Gaussian Hamiltonian is being assumed. The inverse temperature
is called tau to distinguish it from the campaign's constraint-bits parameter.

Writing `M_v = |P_v|` for the number of nonzero zero-energy states gives

```text
M_v <= Z_v(tau) <= M_v + (3^d_v - 1 - M_v) exp(-tau).
```

Indeed every satisfying state contributes 1, and every other state contributes
at most `exp(-tau)`. The trivial vector must be removed: it is always a
zero-energy state. For a finite collection of levels, a certified bound
`sum_v Z_v(tau_v) < 1` would imply that every `P_v` is empty by integrality.
Conversely, if all are empty, sufficiently large finite `tau_v` make this
inequality hold. This is a precise target for a comparison bound, not a way
to obtain it for free.

**[D] Resolution fence.** A limiting free-energy density can miss a finite
number of zero-energy states. An error that vanishes per spin may still be
too large to distinguish zero from one. An emptiness proof therefore needs
an absolute finite-size upper bound, or a positive ground-state energy bound
on the nonzero sector. A random-model expectation below 1 only bounds the
probability of an exception in that ensemble; it does not certify the named p.

**[C] Proposed use.** First try to derive a one-sided cavity or interpolation
inequality for this exact finite landscape. Retain the arithmetic dependence
of `a_v^(ke)` throughout. An inequality obtained only after randomising these
weights would return to the already studied random model.

## 4. The observable for general lines is occupied fibers

**[D] Scope of a partition function.** The earlier
[Parisi proposal](PARISI_FRAMEWORK_FOR_STARK_SAFETY.md) writes
`|Bad(L)| = sum_gamma 1[m_gamma(L) > 0]` for certificate multiplicities
`m_gamma(L)`. A partition function over certificates counts witnesses with
multiplicity. Safety counts challenges admitting a witness. These observables
need a proved comparison; many witnesses at one challenge do not mean many
bad challenges.

For example, for a certificate family whose image is the relevant bad set,

```text
|Bad(L)| <= sum_gamma m_gamma(L)^r,    0 < r < 1.
```

This is the elementary support bound of the earlier proposal. A useful
variational result would control the right-hand side uniformly in L with an
explicit finite error, or control the support directly. Bounds on the
odd-sector `Z_v` alone do not supply that general-line statement.

## 5. From the landscape to the protocol

**[D] A sufficient composition certificate.** For a finite interactive
protocol, let `s` denote the full relevant history and let `U(s) >= 0` be a
candidate upper bound on the remaining false-acceptance probability. It
suffices to prove:

1. At terminal histories, `U(s)` dominates the false-acceptance indicator.
2. At a prover move, `U(s) >= sup_a U(s extended by a)` over legal moves.
3. At a verifier move, `U(s) >= E[U(s extended by r) | s]` for the prescribed
   conditional distribution of r.

Backward induction then bounds every admissible strategy by `U(s_initial)`.
This elementary recursion specifies what a protocol-wide comparison must
preserve. It does not yet construct a useful U. A sum of conditional round
failure bounds is one possible certificate when its events and conditioning
have been justified; multiplying marginal failure estimates is insufficient.

**[C] Glass programme.** Seek a cavity potential or variational envelope that
satisfies these inequalities using configuration data and algebraic state
invariants. The potential must retain enough history to cover adaptive prover
choices. Its scope must also specify the other soundness components being
included: the proximity theorem alone does not account for constraint
reduction, commitment binding or a Fiat–Shamir transformation.

## 6. Next mathematical task

**[C]** Construct one nontrivial, instance-valid comparison inequality on the
finite odd-sector landscape of §3, or on the occupied-fiber observable of §4.
State its direction, endpoint, finite error and quantifiers before testing
overlaps. Then determine whether it respects the adversarial conditioning in
§5. This would provide evidence for a configuration or protocol bound without
requiring identification of individual lines.

**Status:** [C] programme; [D] elementary formulations and literature reading.
No new safety bound, experiment, Lean theorem or protocol certificate is
claimed. The prize is not proved.

## 7. RSB and simple structural glasses (2026-10-26)

**[C] Programme extension.** The working framework now explicitly uses replica
symmetry breaking, Parisi's variational architecture and structural-glass
state complexity. The [RSB/simple-glass development](RSB_SIMPLE_GLASSES_STARK_20261026.md)
defines the finite replicated fiber sum, distinguishes internal multiplicity
from occupied challenges, and states the missing finite, line-uniform
comparison inequality. No earlier quantifier or protocol-composition fence
is removed.
