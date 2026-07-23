# Constrained quantum C1: the interface forces opacity two

*2026-07-24. Charge: close or sharpen the residual OPEN in
`quantum_c1_probe.md` / Quantum Diamantane §2.2. “Rate” below counts
base-`F_p` syndrome symbols (hence `r log₂ p` qubits). Tags distinguish an
elementary derivation [COMPUTED] from an established cited mechanism
[VERIFIED source].*

---

## 0. Verdict first

**[FORCED ≥2 under interface.]** If the preserved interface means one fixed
global `F_p`-linear syndrome map `E:F_p^n→F_p^r`, exact recovery of every
`wt≤w` residual, and the emitted syndrome is the complete updateable
representation, then `r≥2w`. The coherent lift inherits this classical
kernel-distance/Singleton converse verbatim; RS/BCH at `r=2w` is sharp.

**Paper sentence.** *Diamantane's opacity two is forced by its exact,
global-linear, syndrome-as-state interface, not by a quantum entropy bound.*

**Sequel sentence.** *A rate near `S(ρ)` has a route only after naming a
relaxation—source-distribution/average-error coding, approximate fidelity, or
abandoning the single exact syndrome state—and is not a replacement theorem
for Diamantane.*

There is therefore no residual OPEN of the form “can quantum mechanics beat
two while preserving the stated interface?” The useful residual question is:
what relaxed interface retains enough merge/update semantics to be useful?

---

## 1. What “preserve Diamantane” exactly means

The relevant object is not merely an efficient compressor. It is the
two-part, syndrome-state representation

```text
M  ↦  (condensate index c(M), E_w(M)),
E_w(M) = (p_1(M), …, p_{2w}(M)).
```

For the residual after the condensate peel, preservation requires:

1. **One global linear residual map.** `E(x+y)=E(x)+E(y)` over `F_p`;
   it is fixed by the `μ_n` domain and is not selected per message.
2. **Composable updates.** An insert/delete at location `a` with value `v`
   adds/subtracts `v( a, a², … )` to the stored syndrome. On the smooth
   domain, its coordinate generation/update path is `O(log n)` as in the
   implementation. No decode–recode cycle is permitted.
3. **Syndrome as the complete mutable state.** Merge, verification, and
   recovery operate from the stored syndrome plus the small condensate
   side-channel, not from an uncompressed copy of the residual.
4. **Exact all-support recovery above melting.** Every allowed residual of
   `wt≤w` is recovered exactly, coherently as well as on basis inputs. The
   quantum decoder is `V†`, restoring rather than copying the state.
5. **Condensate side-channel only carries the peeled component.** It records
   the finite full-coset pattern that is syndrome-invisible; it must not grow
   with the gas support or encode a collision-disambiguation table.

Items 1–4 are the load-bearing constraint. The rigid, verifiable syndrome
lattice plus flowing linear updates is the grounded content of the
“supersolid-like” analogy; the physical label itself is only [ANALOGY].

---

## 2. Exact interface converse

Let `A_w={x∈F_p^n: wt(x)≤w}` and let `H` be the linear map underlying the
residual syndrome. Exact recovery says `H|A_w` is injective. Equivalently,

```text
Hx = Hy for x,y∈A_w  ⇒  x=y
                 ⇔  ker(H) has no nonzero vector of weight ≤2w
                 ⇔  d(ker H) ≥ 2w+1.
```

`ker H` is an `[n,n-r,d]_p` linear code. Singleton gives `d≤r+1`, so
`r≥2w`. A Reed–Solomon/BCH parity-check map with `2w` checks reaches the
bound in the present domain regime. [COMPUTED; standard Singleton/RS fact]

For the coherent lift `|x⟩↦|Hx⟩`, a collision maps two orthogonal basis
states to one output state and destroys reference entanglement. Thus quantum
coherence changes neither hypothesis nor bound: exact isometry on the sparse
subspace requires the same injectivity. [COMPUTED]

For the flat sparse-vector ensemble, `S(ρ)≈w log₂p` when `log p≫log n`,
while `2w` syndrome symbols cost `2w log₂p`; hence opacity tends to two.
This is a restriction-class cost, not a claim that all exact compressors cost
two.

### No loopholes within the named interface

* **Condensate index:** a constant-size index can distinguish only the
  syndrome-invisible full-coset sector. If it distinguishes gas collisions,
  the transmitted state is `(c,Hx)`, whose total output dimension/rate must
  be counted; a growing index simply moves the missing information outside
  `H`. It does not evade the syndrome-only premise. [COMPUTED]
* **Adaptive syndromes:** choosing `H_x` from `x` requires transmitting the
  choice and makes an insert/delete unable to update a single fixed state by
  addition. If the choice is fixed from `c`, apply the same converse in each
  sector; a finite `c` cannot repair the asymptotic gas collision budget.
  [COMPUTED]
* **Extension fields:** viewing `F_{p^m}` coordinates as `m` `F_p` qudits
  only repackages output dimension. An `F_{p^m}`-linear `[n,n-r,d]` kernel
  still has `r≥2w` extension symbols; counting base qudits gives `mr≥2mw`.
  If the source alphabet changes, entropy and sparsity must be recounted in
  that alphabet; no free rate appears. [COMPUTED]
* **A retained external register:** it can make a smaller emitted syndrome
  reversible, but it is part of the encoded state. Excluding it from opacity
  is not compression and breaks the self-contained update interface.
  [COMPUTED]

---

## 3. Named relaxations: what Ancheta and quantum coding do allow

Ancheta's syndrome-source coding is important precisely because it addresses
a different promise: a source law with distortion/average performance, where
a matched linear syndrome code can approach source entropy. It does not
contradict the zero-error, all-`A_w`, fixed-map Singleton argument.

| relaxation | can rate beat two? | composable update retained? | what is lost |
|---|---|---|---|
| source law + average error (classical matched syndrome coding) | yes, potentially near entropy | encoder syndrome addition: yes | exact recovery of every sparse support |
| coherent lift of that encoder | yes on accepted/typical sector | coherent addition: yes | a decoder failure/error branch; not exact isometry on all `A_w` |
| Schumacher block coding | yes, rate → `S(ρ)` | not as one messagewise syndrome state | only asymptotic high fidelity; typical-subspace projection/block buffering |
| reversible enumeration | yes for flat alphabet, exactly | no linear syndrome update | syndrome/verification/PinSketch interface |

The coherent lift of a *matched* average-case syndrome encoder is legitimate:
compute the linear syndrome reversibly, and run a reversible (or coherently
dilated) decoder. But if collisions have nonzero source probability, its
restriction to the whole sparse span cannot be an exact isometry. Its fidelity
claim must be ensemble/entanglement-fidelity averaged and block-asymptotic,
not “exact recovery above melting.” [COMPUTED]

So there is a **[ROUTE]** worth studying: *distribution-matched,
blockwise linear syndrome coding with coherent decoding and an explicit
average entanglement-fidelity guarantee*. It preserves additive syndrome
updates during encoding, but not Diamantane's exact all-support decoder or
its one-shot mutable-state semantics. Whether its decoder can retain useful
streaming merge/verification operations is a new engineering/specification
question, not an escape from the lower bound.

---

## 4. Placement and claim ledger

* **Main paper:** state the exact-interface theorem-shaped fact—global linear
  syndrome plus exact all-sparse recovery entails `2w` symbols—and keep
  “opacity price” as the deliberately purchased cost of composability.
* **Quantum sequel:** distinguish the closed exact-interface result from the
  route above; formulate the sequel problem with a source model, permitted
  error/fidelity, block size, and which update operations must remain exact.
  Do not call it a quantum improvement of Diamantane unless those changed
  requirements are made explicit.

| claim | status |
|---|---|
| Exact global linear syndrome recovery on all `wt≤w` residuals needs `r≥2w` | [FORCED / COMPUTED] |
| Coherent lifting, a condensate byte, adaptivity, or field packing does not evade that bound under total-state accounting | [COMPUTED] |
| Ancheta permits matched, average/distortion syndrome source coding; it is not this converse | [VERIFIED source; scope distinction] |
| Coherent average-case/approximate coding can approach entropy under named relaxations | [ROUTE] |
| A near-entropy scheme retaining every Diamantane guarantee | [CLOSED as impossible under the stated interface] |

## Sources carried forward

1. `quantum_c1_probe.md` §§0–4: kernel-distance/Singleton proof, coherent
   injectivity, and the exact/Schumacher distinction.
2. `quantum_diamantane.md` §§0, 2: `E_w` coherent lift, recovery threshold,
   and quantum supersolid/update interpretation.
3. Ancheta, *Syndrome-source-coding and its universal generalization* (1976),
   as audited in `mdl_two_part_reading.md` §2.5.
4. `inverter_and_helium.md`: rigid syndrome plus flowing updates, with the
   supersolid terminology fenced as analogy.
5. `diamantane_prior_art_and_benchmark.md` §1: PinSketch/RS syndrome,
   additive merge/update, and the exact recovery mechanism.
