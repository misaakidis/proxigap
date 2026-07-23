# Black-hole/rate axis as a quantum-holographic capability: probe

*2026-07-24. Charge: audit whether the black-hole/rate framing supplies a
quantum-holographic capability of the machine, without importing a false
melting/horizon, RT/list, or erasure/error correspondence. Sources read:
`black_holes_in_our_research.md`, `information_gravity_in_crystals.md`,
`holography_connection.md`, `ads_cft_connection.md`,
`machine_has_a_hamiltonian.md`, `holographic_past_threshold.md`,
`hologram_memory_or_processor.md`, and
`heterogeneous_holographic_vs_our_crystals.md`.*

**Tags:** `[EXACT]` same stated property · `[GROUNDED]` faithful reframing of
an established corpus fact · `[ANALOGY]` structural picture only ·
`[NO-BRIDGE]` no theorem/parameter transfer.

## 0. Verdict first

1. **“The certifier proves the prover stayed in the vacuum (low-rate) phase” is
not a literal restatement of proximity testing.** A proximity test establishes
(with its stated completeness/soundness probability) closeness of the committed
word to a *fixed*, low-rate RS code. Calling that code the vacuum is a
`[GROUNDED]` rate-axis framing. “Stayed,” “phase,” and “never made the
capacity trade” add a dynamical and resource-accounting claim the test does not
measure. Use the qualified version in §1; retire the unqualified one.

2. **Steinberg et al.'s finite-rate black-hole deformation yields no
transferable inequality or parameter for our melting curve, blowup, or
`\Lambda_{\max}`. `[NO-BRIDGE]`** Their rate is logical/physical qubits in a
heterogeneous quantum erasure code after removing central tensors; our rate and
blowup are classical RS parameters, while the melting curve and
`\Lambda_{\max}` concern adversarial *error/list* behavior. The shared
high-rate/less-protection direction is useful framing, not a bound.

3. **BH-3 has no sharper theorem-grade import than the already banked
Brakerski bridge.** Hayden--Preskill supplies an information-theoretic
recoverability/scrambling thought experiment; Brakerski proves a conditional
cryptographic equivalence for *Hawking-radiation decoding*. Neither supplies a
reduction from this machine's Fiat--Shamir quench or hash layer to radiation
decoding, a scrambling-time theorem, or a new security capability. The exact
ledger entry is §3, deliberately conditional.

4. **Adopt one narrow Appendix-B sentence (§4); refuse the four stronger
readings (§5).** The quantum capability is a cited vocabulary/architecture
bridge, not a new soundness, capacity, or cryptographic theorem.

## 1. What proximity certification actually says

Let `C` be the designated low-degree RS code on `\mu_n`, with its fixed
dimension/rate. An IOPP/FRI proximity statement has the form:

* an honest committed word close to `C` is accepted with high probability;
* a word far from `C` is rejected with the protocol's soundness probability,
  whose sharp analysis uses correlated agreement/proximity gaps and the
  relevant list bounds.

Thus the exact operational conclusion is:

> **[GROUNDED] Conditional on acceptance at the advertised soundness level, the
> verifier certifies that the committed oracle is close to the designated
> low-rate codeword family, rather than to an arbitrary far word.**

The holographic-code dictionary legitimately calls a high-information-density
region a black-hole deformation: protection is traded for logical capacity.
Relative to that dictionary, the designated code family is a *low-rate vacuum
block*. This makes the following a useful but nonliteral paraphrase:

> **[ANALOGY, grounded in the rate direction] The certifier checks that the
> claimed boundary data remain near the chosen protected, low-rate sector.**

It must not say that the prover *stayed* there: the protocol sees a committed
oracle and sampled consistency relations, not a temporal path, an actual
Hamiltonian evolution, or an independently observable logical-rate budget. It
also does not prove that no other implementation spent capacity elsewhere.
“Vacuum phase” is therefore **new framing layered on proximity**, not a theorem
synonym. This correction matters especially because proximity gaps can fail
near capacity on some smooth prime-field families; no universal
“no-collapse” claim is licensed.

## 2. Steinberg finite rate: compare the axes, then stop

Steinberg--Fan--Eisert--Feld--Jahn--Cao (arXiv:2504.10386) obtain
finite-rate, multiply-addressable universal fault-tolerant holographic blocks
by a black-hole deformation: central tensors are removed, producing additional
logical degrees of freedom. Their construction trades exact perfect-tensor/MDS
protection for heterogeneous qubit transversal structure and analyzes quantum
erasure fault tolerance.

| quantity | Steinberg deformation | our corpus |
|---|---|---|
| rate axis | logical qubits / physical qubits | RS dimension / block length; reciprocal blowup |
| loss model | qubit erasure and FT distance | adversarial symbol errors and list decoding |
| object counted | bulk logical capacity / tensor legs | codewords in a Hamming ball: `\Lambda_{\max}` |
| threshold | erasure/FT threshold | proximity/list/melting curve |

Consequences:

- `rate_Steinberg \leq? f(blowup)` has no defined common normalization.
- Removed tensors/free legs do **not** map to corrupted RS symbols or a list
  center, so neither `\Lambda_{\max}` nor its blowup follows.
- Their finite-rate deformation is not evidence for, nor a counterexample to,
  the melting curve. **No melting = horizon.**
- Their tensor-network min-cuts and RT-like entropies remain distinct from
  `\Lambda_{\max}`. **No RT = `\Lambda_{\max}`.**

The sole transferable statement is direction-only:

> **[ANALOGY] Both frameworks expose the generic coding tradeoff that increasing
> encoded information density can consume protection; their parameters and
> inequalities remain non-transferable.**

This is weaker than the existing “black-hole axis is the rate axis” slogan, but
precise enough to retain it as framing. The slogan names the orientation, not a
map.

## 3. BH-3 quench: the strongest rigorous ledger entry

There are three distinct claims that must remain separated.

1. **Scrambling physics `[VERIFIED literature]`.** Fast-scrambling and
Hayden--Preskill describe how information thrown into an old black hole can
become recoverable from sufficiently much radiation plus early radiation.
This is an information-theoretic/recovery statement about a unitary scrambling
model, not a theorem about an arbitrary cryptographic hash or quench.

2. **Cryptographic theorem `[VERIFIED literature]`.** Brakerski, *Black-Hole
Radiation Decoding is Quantum Cryptography* (CRYPTO 2023, arXiv:2211.05491),
gives an existential/conditional equivalence connecting the computational
hardness of decoding Hawking radiation with quantum-cryptographic primitives
(including commitments, OT, and EFI pairs). This strengthens “scrambling looks
like crypto” into a theorem **for the radiation-decoding task**.

3. **Our machine `[NO REDUCTION]`.** Its quench is a deterministic
commitment/challenge-freezing or nonlinear confusion organ, followed by
classical FRI verification. The corpus contains no unitary radiation model,
black-hole decoder, EFI-pair construction, or reduction from forging/breaking
the quench to Brakerski's decoding assumption.

Accordingly, the sharp usable bridge is:

> **[GROUNDED, external theorem cited] Black-hole radiation decoding supplies a
> theorem-grade example in which decoding a highly scrambled quantum encoding is
> cryptographically equivalent to quantum primitives; our quench has the
> architectural role of engineered scrambling, but no such reduction is claimed
> for it.**

This is not made sharper by calling the quench Hayden--Preskill: a
Hayden--Preskill decoder recovers a quantum message from radiation/side
information, whereas the quench commits/hides classical protocol data. Nor may
we call black holes “hash functions”; the rigorous literature speaks of
decoding hardness, one-way functions, pseudorandom states, and primitives.

## 4. One Appendix-B capability sentence to adopt

> **The machine’s low-rate Reed--Solomon sector is certified by proximity rather
> than dynamically maintained: in the holographic-code rate dictionary it is a
> protected “vacuum” block, while a black-hole deformation names the opposite
> capacity-for-protection tradeoff; its quench is only architecturally analogous
> to a scrambler, for which Hawking-radiation decoding has an independent
> quantum-cryptographic theorem (Brakerski 2023).**

This sentence has three deliberately visible limits: “rate dictionary,”
“rather than dynamically maintained,” and “architecturally analogous.” It is
Appendix-B/ledger material, not a paper soundness claim.

## 5. Refusals to keep adjacent to the sentence

- **Do not say:** “the certifier proves the prover stayed in the vacuum phase,”
  without the closeness-to-a-fixed-code qualification.
- **Do not derive:** a melting-curve, blowup, `\Lambda_{\max}`, or C1 bound
  from Steinberg's finite-rate deformation. `[NO-BRIDGE]`
- **Do not say:** melting is a horizon, RT is `\Lambda_{\max}`, or a list is an
  entanglement-wedge/non-isometric reconstruction list. Erasure is not error;
  capacity excess and complexity are not Hamming-ball counts.
- **Do not claim:** that this quench realizes Hayden--Preskill, Hawking
  radiation decoding, an EFI pair, a commitment scheme from Brakerski, or a
  quantum advantage/security reduction.

## References

- D. Harlow and P. Hayden, *Quantum Computation vs. Firewalls*, JHEP 06
  (2013) 085, arXiv:1301.4504.
- P. Hayden and J. Preskill, *Black holes as mirrors*, JHEP 09 (2007) 120,
  arXiv:0708.4025.
- Z. Brakerski, *Black-Hole Radiation Decoding is Quantum Cryptography*,
  CRYPTO 2023, arXiv:2211.05491.
- D. Steinberg et al., *Heterogeneous holographic codes*, arXiv:2504.10386
  (2025 preprint).
