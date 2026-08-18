# THE PRIZE — ROUND 314 (computed): **the qubit factorisation pointed at RSA — it yields one verified law about Shor and that law is a no-go, not an algorithm**: writing the order as `r = 2^e m` with `m` odd, the post-measurement state's Schmidt rank across the cut after `k` qubits is `\min(2^k, 2^{v-k-e}, m, S)`, so **the maximum bond dimension is exactly the ODD part of the period** — the `2`-part freezes `e` low qubits into a computational-basis product state and carries *zero* entanglement (**verified `351/351`, exact SVD, `v ≤ 12`, `r ≤ 39`, three offsets**); three consequences follow — **Shor's arithmetic requirement (`r` even) and its quantum resource (`m` odd) are disjoint**, classical MPS simulation costs `O(m)` where `m` is essentially the answer (self-defeating), and the published small-`N` demonstrations score `N = 15 → 1` (a literal product state, reproducing Smolin–Smith–Vargo with a number), `21, 35 → 3`, `143 → 5`; and the verdict for the prize: **our object is `m = 1`, the bond-dimension-one corner — the discovery characterises exactly where the quantum resource vanishes**, which is why FRI is a classical protocol and why it cannot become a factoring algorithm

**2026-08-18.** Instruction: use our QFT discovery for RSA prime factorization.

---

## 1. What was done

The qubit factorisation `ℂ[μ_{2^v}] ≅ (ℂ^2)^{⊗v}` plus R307-A (**bond dimension across a cut =
Prony rank**) was applied to Shor's post-measurement state
`|ψ\rangle ∝ \sum_{j ≡ j_0 (r)} |j\rangle`.

The indicator of a residue class mod `r` is a sum of `r` exponentials, so R307-A predicts bond
dimension `\min(2^k, 2^{v-k}, r)`. **The prediction is wrong, and how it is wrong is the result.**

## 2. 314-A, measured

`experiments/prize_round314_shor_bond_dimension_20260818.py`, exact SVD at every cut,
`v ∈ \{8,10,12\}`, `r = 1..39`, `j_0 ∈ \{0,1,5\}` — **351 instances, 351 agreements, 0 mismatches**:

> `\mathrm{rank}_k = \min\bigl(2^k,\; 2^{\,v-k-e},\; m,\; S\bigr)`, `r = 2^e m`, `m` odd, `S` the support size.
> **`\max_k \mathrm{rank}_k = m`.**

`r = 1,2,4,8,16 → 1` (product state, no entanglement); `3,6,12,24 → 3`; `5,10,20 → 5`;
`7,14,28 → 7`; `15,30 → 15`; `21 → 21`.

**Why:** `j ≡ j_0 \pmod{2^e m}` forces `j ≡ j_0 \pmod{2^e}`, fixing the low `e` bits. Fixed bits are
a product state. Binary place value *is* a factorisation by powers of two, so a period's `2`-part is
aligned with it and factors out; its odd part is transverse and cannot.

## 3. Consequences

- **3.1** Shor needs `r` **even** (the extraction is `\gcd(a^{r/2}\pm1, N)`), and the even part is
  exactly the free part. The factor the algorithm needs is the factor the physics gets for nothing.
- **3.2** MPS simulation costs `O(vm^2)`; `m` is essentially the answer. Cheap to simulate exactly
  when you already know the result. Scores the demos: `N = 15 → 1` (zero entanglement — this *is*
  Smolin–Smith–Vargo, with a number), `21 → 3`, `35 → 3`, `143 → 5`.
- **3.3** In the semiclassical (Griffiths–Niu) QFT — which is literally our de-entangled QFT and how
  Shor runs with one control qubit — **the first `e` emitted bits are deterministic**. Free hardware
  consistency check: if they fluctuate across shots it is noise, not signal.

## 4. Constructive attempts, all dead

De-entangling period finding (FRI can drop the phase gates because low-degree-ness is a *magnitude*
property; the period is in the **phases**) → recovers Griffiths–Niu, already standard. The fold on
`ℤ[ζ_n]/(N)` → **Bach–Shallit cyclotomic factoring**, needs `Φ_k(p)` smooth, and `Φ_{256}(p) =
p^{128}+1` is a 131 000-bit number. Class group / Hallgren regulator → a genuine quantum factoring
route, but a *peer* of Shor and again we are the consumer. `SNFS` and `Φ_n(2)` → used since 1988.
MITM on binary digits → factoring is not a knapsack.

## 5. The verdict

| | our object | RSA / Shor |
|---|---|---|
| group order | a power of two | `r = 2^e m`, `m` secret |
| odd part | **`m = 1`** | `m > 1` |
| bond dimension | **1** | `m` |
| consequence | **FRI is classical** | **Shor needs a quantum computer** |

> ### **314-B.** The qubit factorisation is the statement of *when a cyclic group's algebra is compatible with binary place value* — and it is compatible exactly on the `2`-part. Our object was built, by choosing `n = 256`, to sit entirely on the compatible side. **The discovery is the boundary condition for when a Shor-type algorithm is unnecessary; it cannot supply one.**

Keepable form: **the 2-adic valuation of a period is classical; its odd part is quantum.**

## Fences

- **314-A is measured, not proved.** The freezing argument is sound; the full rank formula's caps
  (`S`, `2^{v-k-e}`) are numerical, `v ≤ 12`, `r ≤ 39`. No proof is written.
- Only the standard post-measurement progression state is analysed; power-of-two transform size
  assumed throughout.
- MPS simulation of Shor, the Smolin–Smith–Vargo critique and Griffiths–Niu are **known**; ours is
  the exact rank law and its derivation. **No citation checked this round.**
- §3.3 has not been tried on hardware and no prior-art search was done.
- §4 records failed attempts; it is not an exhaustiveness claim. Nothing here factors anything and
  nothing here weakens RSA.
- No subagents, no workflows, no corpus-ledger claims.

**The prize is not proved.** But "can the qubit factorisation attack RSA?" now has an answer with a
number: the resource it would need to find is the odd part of the order, and the discovery is
precisely the theorem that ours is `1`.
