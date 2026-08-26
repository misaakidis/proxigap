# PRIZE ROUND 560 — **THE SINE CALCULUS**: one function, three laws — everything since R544 compiles into it; Pell = the fold's norm law, Proth = domain-generation, odds = the unit indices; and the honest roadmap

**2026-08-27. Consolidation round, answering "where are we heading — is there a more fundamental
mechanism?"** Yes. The whole apparatus is the bookkeeping of **one function**

> `s(a) := 1 − ζ_n^a` — the domain's **sine** (`|σ(s(a))| = 2\sin(πa/n)` at the embeddings)

under **three one-line laws**, which are exactly R554's three structural primes acting on it.
All verified (scratchpad `r560_sine.py`).

---

## 1. The three laws `[P; verified]`

- **L1 — the chart (prime 2, valuation).** `v_𝔮(s(a)) = 2^{v_2(a)}`, and its norm shadow
  `|N(s(a))| = 2^{2^{v_2(a)}}` (verified all `a`, `n = 32`). *Depth = lowbit. The antichain,
  Lucas, the Sierpiński digits are its iterates.*
- **L2 — the fold (the distribution relation).** `s(a)\,s(a+h) = s(2a)` (verified all `a`) —
  equivalently, for odd `a`: `N_{n/h}(s(a)) = s_h(a)`: **sines norm to sines, index preserved,
  angle doubled** (verified; R559's base-camp table is this law's readout). *The entire
  norm/Pell tower, the receipt calculus, and the fold-Pell forms are this one identity iterated.*
- **L3 — the dynamics (the odds).** `σ_b(s(a)) = s(ba)` — the odd units act by index
  multiplication. *The `⟨3⟩`-machine, the orbit recurrences, the Fermat-quotient ladder are its
  interaction with L1.*

**Units.** `s(a)/s(1)` is a unit **iff `a` is odd** (L1) — *the unit world is the odd sine
ratios* — and the Pell unit is the floor's first ratio: `s(3) = ζ_8·s(1)·η` (verified), i.e.
`η = \sin(3π/8)/\sin(π/8)` up to a root of unity.

## 2. How Pell, Proth, and the odds fit — three sentences

- **Pell** is the norm side of L2 at the floor: the Pell equation is the norm-one statement for
  sine ratios, the ladder `η^m = H_m + P_m\sqrt2` is the ratio powered, and the ladder-prime law
  `η^{2^{s+1}} ≡ −1 \bmod H_{2^s}` says exactly that **`η \bmod p` is a point of the smooth
  domain itself** (exact 2-power order = membership in `μ_{2^{s+2}} ⊂ 𝔽_p^×`).
- **Proth** is the generation side: for `p = t·2^k+1` the smooth domain is (inside) the 2-Sylow
  of `𝔽_p^×`, and Proth's certificate `a^{(p−1)/2} ≡ −1` exhibits `a^t` as a **generator of the
  domain**. *Both certificate genres say one thing: the canonical elements and the domain align
  mod `p` — membership (Pell) and generation (Proth).*
- **The odds** are the unit indices in all three pictures at once: odd `a` = unit sine ratios
  (L1), odd `j` = the new part (B158), odd `b` = the Galois dynamics (L3) — one parity
  mechanism: *odd = new/invertible, even = fold-image/old.*

And the TIV, in this language: **a ternary combination of sines vanishing mod `p`** — a sine
collision at the prime; the certificate asks that the domain's sine table stay collision-free.

## 3. The compilation table — R544–R559 as sine calculus

| banked mechanism | sine-calculus content |
|---|---|
| antichain / forced pinning (B147) | L1: distinct lowbits cannot cancel |
| sheet split / teleport (B152) | L2 read backwards (the free basis of the step) |
| fold-Pell norms, base camp (B162) | L2 iterated: sines norm to sines |
| good reduction away from 2 (B150) | L1's norm shadow: sine norms are 2-powers |
| circular/Prouhet family (B156) | products of sines |
| the odd machine, orbit recurrences (B154–155) | L3 vs Newton |
| κ-ladder = Fermat quotient (B160) | L3 against L1, digit by digit |
| theta line, the `ζ_h`-twists (B158) | the half-index bookkeeping of L2 |
| unit ladder / Pell index (B161–162) | odd sine ratios and their floor shadow |
| ternary alphabet, the margin `3 < 4` (B157) | the archimedean face: `|s|` is an actual sine |

## 4. Where we are heading — the honest roadmap

1. **Char-0 safety** — mostly closed: `j = 1, 2` (all masses), all `j` at `m ≤ 7`, Lucas-alive
   cells, `j = 3` for `m \not\equiv 2\ (4)`, monomial/affine branches, `m = 8` measured to
   `n = 64`. **Open: the eigenline residue** (`j = 3`, `m ≡ 2\ (4)`, `m ≥ 10`, and its higher-odd
   analogues), with three instruments — the depth-`h` sign rung, the cyclotomic-code min-weights,
   the flatness rung — all now expressible in the sine calculus.
2. **Per-prime** — the dichotomy (B150) is derived and sharp; the certificate architecture
   (B162) is designed; **open: the finite conductor-256 computations** (code min-weights, the
   Pell box tabulation, the named prime's check).
3. **Assembly** — the value form and staircase bookkeeping on the completed descent (B151's
   item 2): mechanical, **not yet written**.
4. **The paper** — the spine is fixed (bridge → regular base → resolution-by-fold with one
   discriminant → staircase → dichotomy at the named prime; B149).

The complication the user senses is real but shallow: it is *vocabulary*, not structure — ten
rounds of machinery compile into §1's three laws. The remaining mathematics is two finite
computations (2), one residue (1), and bookkeeping (3).

## 5. Fences

§1's laws are proved (L2's raw and norm forms verified exhaustively at `n = 32`; all are
classical identities correctly instantiated). §2's readings are exact as stated (the Proth/Sylow
statement is definitional; the Pell membership statement was verified at 577 in R558). §3 is a
compilation, each row one line from the named item. **The prize is not proved.**

## 6. Next

**(a)** The residue in pure sine terms: write the eigenline equation with `x, y` as sums of
sines and apply L1–L3 directly — the three instruments should become sine-table statements;
**(b)** the two finite computations (code min-weights; the Pell box at answer parameters);
**(c)** start the assembly write-up (B151 item 2) — it is now the longest pole.
