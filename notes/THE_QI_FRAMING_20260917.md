# The problem in quantum-information framing

*2026-09-17. Harness `experiments/ns1003fm_qi.py` (`PASS Q1 … Q6`, 20 s, stdlib). Most of the QI
reading is already banked and is **credited, not claimed**; three pieces of the dictionary were not,
and are verified here. **`(K1)` and the prize are not proved.**

---

## The statement, in one paragraph

> Take a register of **`k+1` qubits**. Apply the **QFT phase ladder**
> `D = Z \otimes S \otimes T \otimes T^{1/2} \otimes \cdots` — qubit `i` carries `R_z(π/2^{k-i})`.
> Choose a set `T` of computational basis states **no two of which differ only in the most
> significant qubit**. Read the resulting diagonal free-fermion circuit's trace in each
> particle-number sector. **`(K1)` says no sector is dark.**

It is **false** for qutrit-flavoured phases and open for the qubit ladder.

---

## Already banked, credited

- **The dark state.** `SYNTHESIS_THE_DARK_STATE_20260831` already names the open core *"the
  no-dark-state theorem — a maximally polarized chord cannot stay dark at the first quantum
  correction; the unpaired spin must shine."*
- **The comb and the uncertainty principle.** `THE_BOOLEAN_CHART` §1410: `e_j = 0` says the spectrum
  is a **comb-filter output** (`1+z^h`, stopband the odd frequencies); ~~`(K1)` is the **additive
  uncertainty principle at prime-power order on the locus that excludes the combs**, with
  fold-injectivity replacing primality;~~ and *"the obstruction is the residue field `𝔽_2`, not the
  group."*
  `[X]` *corrected 2026-09-17:* the struck clause is **refuted** — `UP_LOCUS_REFUTED_20260915:56`,
  the fold-injective locus does not exclude the combs (half-combs `\{0,2,4,6\} ⊂ ℤ/16` are
  fold-injective and violate the bound by `3`; exhaustive at `n = 8, 16`; no threshold in `k`). The
  residue-field half, quoted above, **stands**. See `THE_PARAMETRIC_CONDITION_20260917` §5(a).
- **The generalized-Pauli dictionary** (`ns1003fd`, `ns1003fe`): `g` is a principal submatrix of the
  clock matrix `Σ_3`, the fold is `Σ_1^{d/2}`, and every Weyl–Heisenberg relation is
  conductor-agnostic.

## Q1 — the fold is a **single-qubit** Pauli `[P]`

`t \mapsto t+h` is XOR with `2^k`: it flips **exactly the top qubit**. So the fold operator is `X` on
qubit `k` alone, and

> **fold-injectivity ⟺ the low `k` qubits of `T` are pairwise distinct ⟺ `T` is the *graph* of a
> function `f : V \to \{0,1\}`** with `V \subseteq \{0,1\}^k`.

That is the corpus's "fold `V` plus section `f`", in qubits. Verified for `k = 2…5` and on every
subset at `k = 2,3`.

## Q2 — the phase is the QFT ladder `[P]`

`ζ_H^{\,t} = \langle t|D|t\rangle` factors over the qubits:

| qubit | `q_k` | `q_{k-1}` | `q_{k-2}` | `q_{k-3}` | `q_{k-4}` |
|---|---|---|---|---|---|
| gate | `Z` | `S` | `T` | `T^{1/2}` | `T^{1/4}` |

The "smooth domain" **is** the Clifford+`T` phase hierarchy, and these are exactly the diagonal
phases of the QFT.

## Q3 — the record is a particle-number sector trace `[P]`

With `n` modes at phases `φ_t = 2πt/H` and `U = \prod_t e^{iφ_t \hat n_t}`:

$$\operatorname{Tr}\bigl[z^{\hat N}U\bigr] = \prod_{t\in T}\bigl(1+zζ^{t}\bigr) = E_T(z),
\qquad \operatorname{Tr}\bigl[P_J\,U\bigr] = e_J(T).$$

Verified on 150 configurations by building the `2^n`-dimensional Fock space explicitly.

> **`U = \bigotimes_t \operatorname{diag}(1,ζ^t)` is a tensor product of single-qubit phase gates.
> There is no entangling gate anywhere.** The hardest open link in the whole chain is a statement
> about a completely unentangling circuit; the difficulty is entirely the arithmetic of the phases.

## Q4 — the dark state exists at qutrit phases `[P]`

At `H = 6`, three modes at `0, 2π/3, 4π/3` are antipodal-free and the **1-particle sector trace is
exactly zero**. At `H = 8` and `16`, no antipodal-free configuration has a dark sector (exhaustive).

So the phenomenon is about the **phase group being a 2-group**. A qutrit-flavoured phase admits
perfect destructive interference; the `Z/S/T` ladder conjecturally does not.

## Q5 — the comb, verified `[P]`

`e_J(T) = 0` exactly when the `J`-subset-sum spectrum is annihilated by the comb filter `1+z^h`.
Banked reading confirmed.

## Q6 — and the dictionary cannot decide it `[P]`

`\operatorname{Tr}[z^{\hat N}U] = \prod(1+zζ^t)` holds **verbatim** at `H = 6, 10, 12`, where `(K1)`
is false. The QI framing is conductor-agnostic, so by the acceptance test of
`THE_REPRESENTATION_DICTIONARY` §3 it names the problem exactly and cannot prove it — the same
verdict as every other import this session.

---

## What the framing is good for

Not a proof, but three things worth keeping:

1. **It makes the hypothesis trivial to state.** "No two basis states differ only in the top qubit"
   is a one-line condition on a register; "pair-free in `ℤ/2^{k+1}`" is not.
2. **It locates the difficulty.** No entanglement, no measurement, no noise — a tensor product of
   `Z`, `S`, `T`, … and one trace. Whatever is hard here is arithmetic, not quantum.
3. **It gives the security statement its physical name.** A *conflict* (`ns1003fg`) is a **dark
   sector**: perfect destructive interference among the `\binom nJ` paths of a non-entangling
   circuit. Fabricating one needs a coset of a `μ_p` with `p` odd — a qutrit's worth of phase — and
   a 2-power register does not contain one.

**Fence.** Q1–Q6 verified at the stated ranges; the dark-state and comb readings are cited from
`SYNTHESIS_THE_DARK_STATE` and `THE_BOOLEAN_CHART`, not re-derived. **`(K1)`, `(KS)` and the prize
are not proved.**
