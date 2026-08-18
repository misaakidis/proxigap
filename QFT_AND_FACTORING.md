# THE QUBIT FACTORISATION, POINTED AT FACTORING
### `ℂ[μ_{2^v}] ≅ (ℂ^2)^{⊗v}` applied to Shor — what it yields, verified, and why it is a *no-go* rather than an algorithm

**2026-08-18, round 314.** Instruction: *use our QFT discovery for RSA prime factorization.*

Done. It yields one clean, verified law about Shor's algorithm — and that law is precisely a
statement of **where the quantum resource lives**, which turns out to be the exact complement of the
corner our own object occupies. The honest headline:

> ### **314-A (verified, `351/351`).** Write Shor's period as `r = 2^{e}m` with `m` odd. Under `ℂ[μ_{2^v}] ≅ (ℂ^2)^{⊗v}` the post-measurement state has Schmidt rank
> `\;\mathrm{rank}_k \;=\; \min\bigl(2^{k},\; 2^{\,v-k-e},\; m,\; S\bigr)\;` across the cut after `k` qubits (`S` the support size),
> so its **maximum bond dimension is exactly `m`, the odd part of the order.**
>
> **The `2`-part of the period is free** — it freezes `e` low qubits into a computational-basis
> product state and carries *zero* entanglement. **All of Shor's quantum resource is carried by the
> odd part of `r` alone.**

And the consequence for the question asked:

> Our object is `n = 256`, transform size `256`, `ζ` of order dividing the transform size — **`m = 1`**.
> That is the bond-dimension-one corner: fully de-entangled, classically free. It is *why* FRI is a
> classical protocol and why the qubit factorisation is clean for us. **The discovery characterises
> exactly the corner where the quantum resource vanishes, so it cannot be turned into a factoring
> algorithm — RSA is, by construction, the opposite corner.**

---

## 1. The discovery, stated precisely

From the earlier session (R307):

- **Qubit factorisation.** `ℂ[μ_{2^v}] ≅ (ℂ^2)^{⊗v}`: writing `j = \sum_t j_t 2^t` identifies the
  group algebra of `ℤ/2^v` with `v` qubits, and the size-`2^v` DFT factors as the QFT circuit
  (Hadamards, controlled phases, bit reversal) — Cooley–Tukey read as a circuit.
- **The code is a stabilizer projector.** An RS code of rate `2^{-r}` inside `μ_{2^v}` is
  `P = \mathrm{QFT}^\dagger\bigl(|0\rangle\langle0|^{⊗r} ⊗ I^{⊗(v-r)}\bigr)\mathrm{QFT}` — the top `r`
  qubits pinned to `|0\rangle`. Hence `τ(BW_{2^m}) = \prod_i (2^i+2) = \#` real stabilizer states.
- **FRI is a de-entangled QFT.** The fold `D(z) = A(z^2) + zB(z^2)` is decimation-in-frequency —
  peeling one qubit per layer — with the entangling controlled-phase gates *discarded*, because at
  each level the code projector is diagonal in the computational basis.
- **R307-A.** Bond dimension across a cut = **Prony rank**.

That last line is the one that does the work below.

---

## 2. Pointing it at Shor

Shor's state after the modular exponentiation and the measurement of the second register is the
uniform superposition over an arithmetic progression,

> `|ψ\rangle \;∝\; \sum_{j\,≡\,j_0 \ (\mathrm{mod}\ r)} |j\rangle, \qquad j < 2^{v}.`

The amplitude is the indicator of a residue class mod `r`, and

> `\mathbf 1[j ≡ j_0] \;=\; \frac1r\sum_{t=0}^{r-1} ω_r^{\,t(j-j_0)}` — **a sum of `r` exponentials in `j`.**

By R307-A the bond dimension is the Prony rank, so the naive prediction is `\min(2^k, 2^{v-k}, r)`.
**That prediction is wrong, and the way it is wrong is the result.**

### The measurement

`experiments/prize_round314_shor_bond_dimension_20260818.py` — exact SVD of the reshaped amplitude
tensor at every cut, `v ∈ \{8,10,12\}`, `r = 1\dots39`, `j_0 ∈ \{0,1,5\}`: **351 instances, 351
agreements, zero mismatches** with the refined law of 314-A.

| `r` | `= 2^e m` | measured max bond dimension |
|---|---|---|
| 1, 2, 4, 8, 16 | `m = 1` | **1** — a product state, no entanglement at all |
| 3, 6, 12, 24 | `m = 3` | 3 |
| 5, 10, 20 | `m = 5` | 5 |
| 7, 14, 28 | `m = 7` | 7 |
| 15, 30 | `m = 15` | 15 |
| 21 | `m = 21` | 21 |

**Why the `2`-part is free, in one line.** `j ≡ j_0 \pmod{2^e m}` forces `j ≡ j_0 \pmod{2^e}`, which
*fixes the low `e` bits of `j`*. Fixed bits are a computational-basis product state. The qubit
factorisation is a factorisation *by powers of two*, so a period's `2`-part is aligned with it and
factors out; the odd part is transverse to it and cannot.

---

## 3. Three consequences, in decreasing order of solidity

### 3.1 Shor's arithmetic requirement and its quantum resource are disjoint *(solid)*

Shor needs `r` **even** to finish — the extraction step is `\gcd(a^{r/2} \pm 1, N)`, and an odd `r`
forces a restart with a fresh `a`. But by 314-A the even part of `r` is exactly the part that
contributes **nothing**. So:

> the factor of `r` the *algorithm* needs is the factor the *physics* gets for free, and vice versa.

### 3.2 Classical MPS simulation of Shor costs `O(m)` — and `m` is the answer *(solid; the conclusion is known, the exact law is what we add)*

An MPS of bond dimension `m` stores the state in `O(v m^2)` and simulates it in polynomial time. So
Shor's pre-QFT state is classically simulable at cost governed by the odd part of the order. This is
**self-defeating as an attack**: you can cheaply simulate exactly those instances whose answer you
already know, and the cost of simulation grows with the very quantity you are trying to learn.

It also scores the published demonstrations, and reproduces a known critique quantitatively:

| `N` | `a` | `r = \mathrm{ord}(a)` | odd part `m` | max bond dimension |
|---|---|---|---|---|
| 15 | 7, 2 | 4 | 1 | **1 — literally a product state** |
| 15 | 4, 11 | 2 | 1 | **1** |
| 21 | 2, 5 | 6 | 3 | 3 |
| 21 | 4 | 3 | 3 | 3 |
| 35 | 2, 3 | 12 | 3 | 3 |
| 143 | 5 | 20 | 5 | 5 |

The `N = 15` entries carry **zero entanglement**, which is exactly Smolin–Smith–Vargo's
"oversimplifying quantum factoring" objection — here derived, and given a number, from the qubit
factorisation. *(Citation flagged, unverified. MPS simulation of Shor has certainly been studied
before; what 314-A adds is the exact rank law and its one-line derivation.)*

### 3.3 A free consistency check for near-term Shor runs *(modest, and genuinely new as far as we know)*

In the semiclassical QFT — Griffiths–Niu measurement-and-feedforward, which is *literally* our
"de-entangled QFT" and is how Shor is run with one control qubit (Kitaev/Beauregard) — the bits are
emitted one at a time from the least significant end. By 314-A, **the first `e` emitted bits are
deterministic**: they are the frozen low bits of `j_0`. On hardware that gives a free, zero-cost
error check — *if the leading emitted bits fluctuate across shots, that is noise, not signal* — and
it identifies `e = v_2(r)` before the run finishes.

---

## 4. The constructive attempts, and where each dies

Each was tried; none survives. Recorded so they are not retried.

| attempt | the idea | why it dies |
|---|---|---|
| **de-entangle Shor as FRI de-entangles the code** | FRI drops the controlled-phase gates and stays correct; do the same to period finding | FRI can drop them because it only needs *low-degree-ness*, a magnitude property. The period is encoded in the **phases**; dropping the entanglers destroys it. The most one recovers is Griffiths–Niu, which is already standard |
| **the fold on `ℤ[ζ_n]/(N)`** | our fold `A(γ)^2 - γB(γ)^2` is relative-norm descent; run it mod `N` and detect CRT inconsistency | this is **Bach–Shallit cyclotomic factoring** (`p-1`, `p+1` generalised): it needs `Φ_k(p)` smooth. At `k = 256`, `Φ_{256}(p) = p^{128}+1` is a `131{,}000`-bit number. Never smooth. The method is only practical for `k ≤ 6` |
| **class group / regulator** | T3's log-unit machinery is class-group computation, and Hallgren's regulator algorithm *does* factor | true, and it is a **peer** of Shor, not a replacement — same complexity class, same quantum primitive. We would again be a consumer |
| **`SNFS` and `Φ_n(2)`** | our universal prime `65537 = Φ_{32}(2)` is the Cunningham shape | SNFS has exploited `N = \prod_d Φ_d(b)` since 1988. Nothing added |
| **MITM on binary digits** | the fold is a radix-2 split; split a would-be factor's bits | factoring is not a knapsack — there is no linear relation to collide on. This is Fermat's method with extra steps |

---

## 5. The verdict, and why it is the *interesting* answer

The qubit factorisation is a statement about **when a cyclic group's algebra is compatible with
binary place value.** It is compatible exactly for the `2`-part. Therefore:

| | our object | RSA / Shor |
|---|---|---|
| group | `μ_{256}`, order a power of two | `\langle a\rangle ⊆ (ℤ/N)^\times`, order `r = 2^e m` |
| odd part | `m = 1` | `m > 1` generically, and `m` is what is secret |
| bond dimension | **1** | `m` |
| entanglement | none | all of it, carried by `m` |
| consequence | **FRI is a classical protocol** — the QFT de-entangles completely | **Shor needs a quantum computer** — the QFT cannot de-entangle |

> The discovery does not give an alternative to Shor. It gives the **boundary condition** for when a
> Shor-type algorithm is *unnecessary* — and our whole object was built, by choosing `n = 256`, to
> sit on the free side of that boundary. Asking it to factor RSA is asking the statement "this is the
> classical corner" to produce a quantum speedup.

The transferable form, which is worth keeping:

> ### **The 2-adic valuation of a period is classical; its odd part is quantum.** Binary place value is a factorisation of `ℤ/2^v`, and a period factors through it exactly to the extent that it is a power of two.

---

## 6. Fences

- **314-A is verified numerically, not proved.** `351/351` exact-SVD agreements at `v ≤ 12`,
  `r ≤ 39`. The one-line argument for why the `2`-part freezes is sound; the full rank formula
  (including the `S` and `2^{v-k-e}` caps) is **measured**, and a proof is not written.
- The state analysed is the **post-measurement** progression state, the standard textbook
  presentation. Variants that skip the second-register measurement, or use a non-power-of-two
  transform size, are not covered.
- **MPS simulation of Shor is known territory**, as is the Smolin–Smith–Vargo critique of small-`N`
  demonstrations and the Griffiths–Niu semiclassical QFT. Our contribution is the exact rank law and
  its derivation from `ℂ[μ_{2^v}] ≅ (ℂ^2)^{⊗v}` + R307-A. **None of these citations was checked this
  round.**
- §3.3's consistency check is stated as a suggestion. It has not been tried on hardware and we have
  not searched for prior art.
- §4 is a record of failed attempts, not an exhaustiveness claim. Nothing in this document factors
  anything, and nothing in it weakens RSA.

**The prize is not proved.** But the question "can the qubit factorisation attack RSA?" now has an
answer with a number attached: the resource it would need to find is the odd part of the order, and
the discovery is precisely the theorem that our object's odd part is `1`.
