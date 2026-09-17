# Guessing the prize proof, and backtracking: carry versus section

*2026-09-17. Harness `experiments/ns1003fr_backtrack.py` (`PASS B1 … B6`, 40 s, stdlib).
**A conjectured shape, not a proof.** Two of its three links are proved here; the third is missing
and is the whole of `(K1)`. **`(K1)` and the prize are not proved.**

---

## The guess

> The finished proof is a **carry-versus-section theorem**, in three links.
>
> **(L1) Lam–Leung at `p = 2`** *(needs `H = 2^{k+1}`)*: `e_J(T) = 0 ⟺ N_c = N_{c+h}` for all `c`.
>
> **(L2) The carry–section identity** *(needs only `H = 2h`)*: writing the pair-free `T` as
> `T = \{v + h f(v) : v ∈ V\}`, `F = f^{-1}(1)`, every `J`-subset satisfies
> $$σ(S) \bmod h = σ_V(S) \bmod h, \qquad \text{top bit of } σ(S) = \Bigl\lfloor \tfrac{σ_V(S)}{h}\Bigr\rfloor + |S\cap F| \pmod 2 .$$
> **The top bit is the carry XOR the section parity.**
>
> **(L3) The missing theorem**: `π_F(S) = |S\cap F| \bmod 2` is `𝔽_2`-**linear**; the carry is not.
> A linear functional cannot cancel a carry on every residue class.

## Why this guess

`SAFETY.md:2121` already carries the dictionary entry *"Death = common Walsh zero of the carry
functions; the tree is an adder"* — marked `[D]`, **unexploited**. The guess says that entry **is**
the proof, and `(L3)` is the theorem it has been waiting for.

## The backtrack

| link | status |
|---|---|
| **(L1)** Lam–Leung at `p = 2` | **HAVE** — classical, and the only place two-power-ness enters the chain |
| **(L2)** the carry–section identity | **HAVE** — proved here, two lines, verified on `42\,656` subsets |
| **(L3)** degree-1 cannot cancel the carry | **MISSING** — and it is the entire remaining content of `(K1)` |

**(L2) is exact and elementary.** `σ(S) = σ_V(S) + h|S\cap F|` as *integers*; writing
`σ_V = qh + r` gives `σ(S) = r + h(q + |S\cap F|)`. So the carry `q` and the section parity land in
**the same bit** and can only cancel each other there. Verified: `B2a`, `B2b`.

**(B3)** Consequently `e_J(T) = 0` ⟺ **`carry ⊕ π_F` is balanced on every residue class mod `h`**.
Verified to coincide with the algebraic condition on every pair-free set. So:

> ### `(K1)` is: *the carry is never cancelled by the section, in at least one class.*

**(B4) The degree gap this would exploit**, measured:

| `h` | weights `V` | `n` | `\deg_{𝔽_2}(\text{carry})` | `\deg_{𝔽_2}(π_F)` |
|---|---|---|---|---|
| 4 | `[0,1,2,3]` | 4 | 3 | **1** |
| 8 | `[1,3,5,7,2]` | 5 | 5 | **1** |
| 16 | `[0,1,2,3,5,8,13]` | 7 | 6 | **1** |

The section parity is always degree 1; the carry's degree grows with `n`.

## What (L3) wants, precisely

> Let `V = \{v_1<\dots<v_n\}` be distinct in `[0,h)`, `h = 2^k`, and `F ⊆ V`. For each `r` mod `h`
> let `C_r = \{S ⊆ V : |S| = J, \sum S ≡ r \ (h)\}`. **Show that for some `r` the function**
> $$S \longmapsto \Bigl\lfloor \tfrac{\sum S}{h}\Bigr\rfloor + |S\cap F| \pmod 2$$
> **is unbalanced on `C_r`.**

Named technique it wants: **`𝔽_2`-degree / correlation-with-linear lower bounds on the slices of a
modular level set** — the Razborov–Smolensky family, restricted to a subset-sum slice. `Smolensky`,
`Boolean degree`, `approximate degree` and `correlation with parity` all have **zero hits** in the
corpus.

## `[X]` A correction to my own acceptance test

`B5` settles where two-power-ness enters, and it corrects something I asserted two notes ago.

- **(L2) still holds at `H = 6`** — it needs only `H = 2h`. Verified.
- **(L1) fails at `H = 6`** — `e_1(\{0,2,4\}) = 0` while `N_c = N_{c+h}` is false. Verified.

So the test as I stated it in `WHAT_MATH_IS_MISSING` §0 — *"does the tool know the conductor is a
power of two? if not it cannot close `(K1)`"* — judges a tool used **alone**, as the engine. **In a
chain, one link may supply the conductor-sensitivity and leave the rest free to be agnostic.** The
twelve verdicts stand, because each of those was proposed as the engine; but the statement needed
the qualifier, and it now has it, in place.

---

## Honest status

This is a **guess**, offered as a guess. What makes it worth banking is that the backtrack is
concrete: it says which two links are already in hand (and proves them), states the third as a
self-contained combinatorial problem, names the literature it belongs to, and identifies the banked
dictionary entry it would activate. It is the first candidate shape this session in which the
*hypothesis* and the *conclusion* meet inside a single identity rather than across a translation.

What it is not: progress on `(L3)`. Nothing here bounds any correlation, and the degree gap in `B4`
is a measurement on five weight sets, not a theorem.

**Fence.** B1–B4 verified at the stated ranges; B5 is two explicit witnesses; B6 is the backtrack,
assessment. **`(K1)`, `(KS)` and the prize are not proved.**
