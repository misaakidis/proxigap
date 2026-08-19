# THE PRIZE — ROUND 340 (analytic + synthesis): **two exact identities, then the consolidated chain** — (340-A, proved) the **duplication identity** `T(λ)\,\tilde T(λ) = 2^{-64}\,\tilde T(2λ)` (pure trigonometry, every `λ`), whence `\langle T, \tilde T\rangle = p\cdot 2^{-64}` **exactly** — the two parity halves of the gate are near-orthogonal as an identity, not an estimate — and the **signed height-2 stratum sum vanishes identically** (the only place the stratum has ever produced an exact `0`); the doubling map `λ ↦ 2λ` intertwines the `\tilde T`-spikes (orbits near `±p/2`) with the `T`-spikes (orbits near `0`), so the two halves of 339-E are isomorphic images of one spike geometry; (340-B) **the consolidated Half-A chain, R281 → R339**, replacing HANDOFF §3's terminal: the gate is no longer "a theta series at `q = 1/2`" but **`(H)`: a 64-bit mass saving on the `α`-shift of one spike set**, with the tower clean below the root (337-B), the heuristic main term an identity (`λ = 0` diagonal, 338-A), the no-gos proved (338-B), and the exchange rates exact (339-B); the graveyard gains four **proved** headstones and the budget table a new currency column

**2026-08-19.** Analytic + synthesis; no computation run. Tags: **[proved]**, **[cited]**.

---

## 1. 340-A: the duplication identity and its two corollaries [proved]

With `x_j = 2πλγ^j/p`, `(1+\cos x_j)(1-\cos x_j) = \sin^2 x_j = \tfrac12(1-\cos 2x_j)`, and
`2x_j` is the angle of `2λ` at the same orbit point. Taking the product over `j < 64`:

> **(i) Duplication.** `T(λ)\,\tilde T(λ) \;=\; 2^{-64}\,\tilde T(2λ)` — exact, every `λ`
> (both sides vanish at `λ = 0`).
>
> **(ii) Exact near-orthogonality.** Summing (i) over `λ` (doubling is a bijection of `𝔽_p`):
> `\langle T, \tilde T\rangle = 2^{-64}\|\tilde T\|_1 = p\cdot 2^{-64}` — *exactly*, using
> `\|\tilde T\|_1 = p` (339-E, via 337-B). The two parity halves of the gate share only
> `2^{-64}` of their mass per unit, as an identity.
>
> **(iii) The stratum's signed sum is zero.** Expanding `\langle T,\tilde T\rangle` directly:
> `p\bigl[\sum_A (-1)^{w(A)}4^{-w(A)} + S_{\mathrm{strat}}\bigr] = p\bigl[2^{-64} + S_{\mathrm{strat}}\bigr]`,
> where `S_{\mathrm{strat}}` is the signed, weighted sum over *nonzero* height-`≤2` level-64
> relations (the thin `≥ 61`-of-`64`-entries-`±2` stratum of 337-B's fence). Comparing with
> (ii): **`S_{\mathrm{strat}} = 0` identically, at every admissible prime** — the stratum, if
> nonempty, carries exactly cancelling signed mass. The first exact statement the campaign has
> ever had about that stratum.
>
> **(iv) One spike geometry.** By (i), `\tilde T(2λ) = 2^{64}T(λ)\tilde T(λ)`: the
> `\tilde T`-spikes (orbits clustering at `±p/2`) are the image under `λ ↦ 2λ` of loci where
> `T` and `\tilde T` are simultaneously large. The two correlations of 339-E are doubling
> images of one spike geometry; there is one spike set to understand, not two. [proved as an
> identity; the set-level reading is qualitative]

## 2. 340-B: the consolidated Half-A chain (supersedes HANDOFF §3's terminal form)

```
281-B/C   crystal classified in char 0; only escape = sparse p-divisibility        [cited]
287-A     the gate, Banaszczyk-free, verified against R111                          [cited]
303-A     parity: only even weights; the sum runs over q*p                          [cited]
335-A     w = 16 priced: <= 2^{-7} (kissing max)                                    [cited]
337-A     address rows = Spec over {2, p}: >= 2 Galois rows ternary-empty;
          even rows are tree rows                                                   [cited]
337-B     the tower below the root is CLEAN (no ternary, any level h <= 64,
          every admissible p) -- the h <= 32 computations become corollaries        [cited]
337-C     Merkle collapse: theta_128 = 1 + xi_128; the seam is the ROOT GLUE        [cited]
338-A     the glue is a positive involution correlation; ||T||_1 = p EXACT;
          the 2^{-127} heuristic = the lambda = 0 diagonal, an identity             [cited]
338-B     no-gos PROVED: pointwise cancellation false by 17 bits; L^2 blind
          by 36 bits; the lemma is an L^1-tail statement                            [cited]
339-B     the conversion: 287-B <== (H): T(alpha^{-1} Lambda_{0.9}) <= p 2^{-64}    [cited]
339-C/E   spikes are Mahler events (l^0-corners); parity halves the gate,
          one half diagonal-free                                                    [cited]
340-A     duplication; <T, T-tilde> = p 2^{-64} exact; signed stratum = 0           [this round]
--------------------------------------------------------------------------------------------
TERMINAL  (H): sixty-four bits of mass on one set, at the named prime.
          Almost all p: holds with ~63 bits of spare heuristic room. RSD: bypassed.
          Named p, unconditional: OPEN -- the selection problem, thinnest known form.
```

**The budget, in three currencies** (same object, three formulations):

| formulation | demand vs known | thickness |
|---|---|---|
| primal theta (R119 form) | `ρ_σ ≤ 6.21` vs proved `2^{102.5}` | **100 bits** |
| 287-B mass (R303 form) | `Σ2^{-w} ≤ 0.918` vs heuristic `2^{-127}` | 127 bits of room, no instrument |
| **(H)** (R339 form) | mass `≤ p2^{-64}` vs trivial `p` | **64 bits** — narrowest; inputs convert linearly |

**Graveyard additions — now proved, not just priced** [cited to their rounds]:

| attempt | headstone |
|---|---|
| pointwise cancellation for the half-orbit product | false by `≥ 17` bits (338-B, fourth-moment lower bound `19^{64}`) |
| `L^2`/energy bounds on the glue | blind by `≈ 36` bits (338-B; C-S cannot see the involution) |
| the AD/kissing ladder past `w = 18` | unit margin fails at `w = 20` (338-D); `w = 18` itself overshoots its slice by `2.8` bits |
| `L^2`-transference at working spike heights | near-vacuous — `Σ‖θ‖^2 ≤ 5.66` vs uniform mean `5.33` (339-C) |

**Instruments gained** (for HANDOFF §7): the `T`-calculus — `T, \tilde T ≥ 0`, `\|·\|_1 = p`
exact, `γ`-invariance, the free involution `ι`, duplication, and 339-B's conversion — an exact,
computation-free bookkeeping frame in which any future dual/subgroup input lands linearly.

## 3. Status

```
proved this round   340-A(i)-(iii): duplication; <T,T~> = p·2^{-64} exact; signed stratum = 0
consolidated        Half-A chain 281 -> 340; terminal = (H); budget re-cur renced at 64 bits
unchanged           T3 (S2/Lemma M), T4 (pencil), T5, PrizeFieldInhabited; T1 machine-checked;
                    T2 write-up owed
```

## Fences

340-A(i) is trigonometry, displayed; (ii) uses `\|\tilde T\|_1 = p`, which inherits 337-B's
scope; (iii)'s `S_{\mathrm{strat}}` is defined as the difference of two convergent finite sums
and its vanishing is forced by (ii) — the corollary says the *signed* sum vanishes, not that the
stratum is empty; (iv)'s set-level reading is qualitative and so tagged. 340-B is a synthesis:
every row cites its round and adds no new claim; the budget table's "63 bits of spare heuristic
room" for almost-all `p` is the 288-A density arithmetic re-expressed and is heuristic-labelled
where its source is. HANDOFF_COMPLETE_THE_PROOF.md receives a pointer notice, not a rewrite —
its §3 remains correct as the pre-337 form. No computation was run.

**The prize is not proved.** The chain from the crystal to the seam is now eleven rows long,
every row either proved or priced, and it ends at sixty-four bits of mass on one set — with the
two halves of the gate revealed as one spike geometry seen twice, and even the stratum finally
pinned by an exact zero.
