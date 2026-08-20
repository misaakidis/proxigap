# THE PRIZE — ROUND 418 (fresh attempt on the Keystone, per instruction to find "an elementary, fundamental and elegant proof chain using the digital framing"): **one genuinely elementary lemma recovered — a purely-antipodal configuration kills every odd `e_j` EXACTLY, over any ring, in two lines, with no prime `2`, no ramification, no residue field, and no cyclotomic machinery at all — plus a clean confirmation, at the smallest instructive instance (`n=16`, `j=3`), of exactly how much the Keystone's two open inequalities (K1, K2) already narrow the search (`280` candidate cell-position patterns → `40` pass the horizon (K1, this instance) → `24` are actually realized (K2 cuts `40 → 24`)); no general formula for K1 or K2 was found, and the Keystone is not closed.

**2026-08-20.** Direct response to the instruction to continue independently toward an elementary,
fundamental, elegant proof chain. This round re-derives one piece of the existing machinery more
elementarily than the corpus's own mod-`2` route, and spends the rest of its budget trying —
honestly, and without success — to turn that elegance into a closed form for K1/K2. Written up in
full because a clearly-scoped negative result (with the exact place the difficulty bites, measured)
is worth more to the next session than a claim that doesn't survive rereading.

---

## 1. 418-A — the Pairing Lemma [proved; the cleanest fact in the corpus]

> ### **Lemma.** Let `R` be any commutative ring and `T = \{x_1,-x_1,\dots,x_h,-x_h\} \subset R` a
> finite multiset closed under negation. Then `\prod_{x \in T}(1+xz) = \prod_{i=1}^h (1-x_i^2z^2)`
> is a polynomial in `z^2` alone, so **`e_j(T) = 0` for every odd `j`, exactly, as an identity in
> `R`.**
>
> *Proof.* `(1+x_iz)(1-x_iz) = 1-x_i^2z^2` for each pair; take the product over `i`. A polynomial
> in `z^2` has no odd-degree terms. ∎

Two lines, no ring theory. Applied to `R = \mathbb{Z}[\zeta_n]` (or even just `\mathbb{C}`) and
`T` a **cell-closed** configuration (a union of complete antipodal pairs `\{\zeta^c,-\zeta^c\}`,
what the corpus calls the antipodal/ladder family), this reproduces — without the prime `2`,
without `R/\mathfrak q = \mathbb F_2`, without Lam–Leung, without even `n` being a `2`-power —
exactly the fact that makes the "ladder" a single family living inside **every** odd `\mathcal F_j`
simultaneously (`LANDING_DIGITAL.md` §8's premise). `LANDING_DIGITAL.md` §5 already has the
identity `(1+xz)(1-xz)=1-x^2z^2` on the page (as "the fold is the Frobenius", used mod `2` to prove
sign-blindness); what seems not to have been written down as its own labelled statement is that
**this identity is exact over `\mathbb Z`**, so the odd-vanishing of cell-closed configurations
needs no reduction at all. Verified exhaustively: **every** cell-closed `T` (all `\binom{d}{m/2}`
of them) vanishes at **every** odd `j`, at `n = 16` (`56` configs, `j\in\{1,3,5\}`) and `n = 32`
(`11{,}440` configs, `j \in \{1,3,5,7,9,11,13\}`) — script
`experiments/pairing_lemma_check_20260820.py`.

**Why this matters and why it doesn't close anything.** It is the most elementary possible
explanation for the even/odd split this whole program is built on — more elementary than the
digital route, since it needs no arithmetic at all. But it only ever reaches the **cell-closed**
configurations (the ladder). The actual open content — the "de-cohering" configurations that mix
doubled and single cells — is untouched by it; those need the singles' generating polynomial
`\prod_{s \in S}(1+x_sz)`, which has no such symmetry to exploit. This is exactly why the corpus's
own machinery moves to mod `2` at that point: the pairing trick is elementary but exhausts itself
on the easy half.

## 2. 418-B — the exact decomposition, made explicit

For **any** `T` split as `T = D \sqcup S` (`D` a union of complete pairs, `S` at most one point per
remaining cell), 418-A's identity gives, term by term,

> `e_j(T) \;=\; \sum_i e_i\!\big(\{\zeta^{2c} : c \in D\}\big)\cdot e_{j-2i}\!\big(\{\zeta^{s} : s
> \in S\}\big)` — **exact, over `\mathbb Z[\zeta_n]`, no reduction.**

`\{\zeta^{2c}\}` is a subset of `\mu_{n/2}` — the *same kind of problem, one level down* — so this
is the Frobenius descent `(n,j)\to(n/2,\lfloor j/2\rfloor)` already flagged as item 3 of every
"what's next" list since round 415, now with an elementary derivation (it is just the algebra of
418-A) instead of a mod-`2` one. **This does not sharpen the descent** — the mod-`2` route is
already using the same recursion, and reducing mod `2` is what makes the recursion *finite*
(`e_i(\{\zeta^{2c}\})` is a general algebraic integer here, exactly as hard to control as the
original problem, whereas mod `2` it collapses to a computable `\mathbb F_2`-polynomial). Recorded
because it is the honest reason the exact route stalls exactly where the corpus already stopped —
a negative result, not a new obstruction.

## 3. 418-C — K1/K2, measured at one instance [confirms the architecture; no formula found]

At `n = 16`, `j = 3` (the middle odd pencil, `d = 8`), restricted to the `(1\text{ double} + 4\text{
singles})` multiplicity pattern (budget `m=6` spent as `2\cdot1+4`):

| quantity | count | meaning |
|---|---:|---|
| all cell-**position** patterns (`1` doubled cell, `4` single cells, positions only) | `280` | `\binom81\binom74` |
| **K1** — horizon-passing (`\bar E_3(C) = 0` in `\mathbb F_2[x]/(x^8{-}1)`) | `40` | Block 1's necessary condition |
| actually realized (some sign choice puts `e_3(T)=0` exactly) | `24` | the true count |

Confirmed `24 \subsetneq 40 \subsetneq 280` (script
`experiments/keystone_horizon_20260820.py`): the horizon condition is a genuine, strict narrowing
(`280\to40`) but **not** the whole story — `16` of the `40` horizon-passing cell-position patterns
have **no** sign assignment landing in `\mathcal F_3` at all, for every one of their `2^4=16` sign
choices. That gap is exactly K2 (`\rho(C)` deficiency) doing real work, at a scale small enough to
see by hand. No pattern in **which** `16` fail was found — tried: parity of the single positions,
their sum mod `4`, mod `8`, distance to the doubled cell, and the induced sub-multiset's own
horizon rank; none separates the `24` survivors from the `16` failures cleanly. This is a genuine
miss, not a placeholder — the search was real and the fences below say so.

## 4. What this round does *not* establish

* No closed form for K1 (the count of horizon-passing cell-sets at general `n`, `j`).
* No proof of a K2 lower bound (`\rho(C) \geq \cdots`) — the "char-`2` PTE non-coincidence" the
  corpus already named as the crux is exactly as open after this round as before it.
* No progress on the middle-band de-cohering branch beyond one more measured instance.
* **The prize is not proved,** and — being specific about the instruction this round answers —
  **no elementary/elegant closing of the Keystone was found.** 418-A is real, checked, and
  strictly more elementary than what preceded it for the one fact it proves; it is not a route to
  K1 or K2, and honesty about that is the round's actual deliverable.

---

## Fences

418-A is a complete, elementary, ring-independent proof and needs no caveat beyond restating its
scope: cell-closed configurations only. 418-B is an exact identity, verified by construction (it is
just 418-A applied term-by-term) — not independently machine-checked beyond the `n=16,32`
cell-closed run, but it has no free parameters to get wrong. 418-C's numbers (`280, 40, 24`) are
exhaustive at the one instance stated (`n=16, j=3`, one multiplicity pattern) — not sampled, not
extrapolated; do not read a trend into three numbers from one instance. The "no pattern found"
claim in §3 is a report of what was tried, not a proof that no pattern exists — a sharper session
with more time on this exact instance, or the same search at `n=32`, could still find one.
