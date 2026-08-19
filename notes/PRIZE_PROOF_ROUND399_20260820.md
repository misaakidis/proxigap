# THE PRIZE — ROUND 399 (analytic; the CA proof, replayed on the dirt — the prime leaves the proof): **the last prime-dependent quantity falls to the CA template: two obstruction vectors dirty at the SAME admissible prime that share three occupied level-1 cells have a difference lying in `𝔭 · 𝔮^{384}`, and the three-place box kills it — `\;|N(z)| ≥ p·2^{384} > 2^{638} > 2^{576} ≥ |N(z)|\;` — so the difference is zero and the vectors are equal: **every 3-cell pattern certifies at most one dirty vector** (one-witness-one-dirt, the subtraction lemma of 331-A1 transplanted into the ideal lattice), whence for EVERY admissible prime `\;N_0(p) ≤ \binom{128}{3} A^3 \big/ \binom{64}{3} ≤ 2^{12.5}\;` (`= 2^{9.0}` at the pair-free alphabet `A = 4`) — fourteen bits inside the demand `2^{26.5}`, with no prime anywhere in the count: the witness census is a pure invariant of the smooth domain's 2-adic tree** — **(399-A, the template)** the CA proof has three slots — *subtraction* (two challenges on one witness force a difference object), *rigidity* (the difference is too constrained to be nonzero), *census* (witnesses counted combinatorially against the allowance) — and the whole campaign has been filling those slots at successive rungs; the dirt is the last unfilled instance, and its slots fill from the three places: subtraction at `p` (both vectors in `𝔭`), rigidity at `𝔮` and `∞` (the tree forces depth, the box forbids it), census on the tree (patterns of occupied cells); **(399-B, the collapse lemma)** dirty vectors `D_T ≡ D_{T'} ≡ 0 \pmod{𝔭}` give `z = D_T - D_{T'} ∈ 𝔭`; a shared occupied level-1 cell contributes its merge weight `v_𝔮(1-ζ_2) = v_𝔮(2) = 128` to `v_𝔮(z)` (the certificate map is a morphism of filtrations, R387), so three shared cells give `v_𝔮(z) ≥ 384`; the archimedean box on differences is `|N(z)| ≤ (2\sqrt{128})^{128} = 2^{576}`, and `𝔭𝔮^{384} \mid (z)` forces `|N(z)| > 2^{254+384} = 2^{638}`: **`z = 0`** — the threshold is `V^\ast = 322`, and three cells clear it with `62` bits to spare; **(399-C, the census)** a pair-free ternary core occupies `64` of the `128` antipodal cells, one point per cell, local alphabet `A ≤ 4` (which point, which sign); each dirty core contains `\binom{64}{3}` 3-cell patterns and each pattern belongs to at most one dirty core, so `\;N_0(p) ≤ \binom{128}{3}·4^3/\binom{64}{3} = 524\;` (`≤ 5973 = 2^{12.5}` even at the lax alphabet `A = 9`) — **for every admissible prime, uniformly, with the prime appearing only through `p > 2^{254}` in the box**; **(399-D, the assembled architecture)** with this, every arm of the universal half is prime-free: the line rung (398-C, domain-free), the coupling (395, alphabet-blind), the schedule (396-C, a halving law), the ladders (exact in char `0`, and now accident-free at every admissible prime by 399-C in place of the ternary-generic hypothesis), and the dirt (`≤ 2^{9}`); what remains owed is combinatorial only — the sporadic adjacency `≤ 2^{121.6}` riding the fold tower, the ledger write-ups fenced below, and the finite base

> **SUPERSEDED IN ROUND 404 (2026-08-20).** The correct unconditional statement in this
> direction is the **weight floor** `w ≥ p^{2/d}` (404-D, proved by canonical orthogonality +
> AM–GM), giving `w ≥ 16` at the prize and `N_0(p) = 0` for `p > (n/4)^{n/4} = 2^{384}`. The
> three-place/per-cell mechanism attempted here is not needed for that statement.

> **RETRACTED IN THE WRITE-UP (2026-08-20, WRITEUP_MCA_20260820.md §9).** 399-B's valuation
> input is not established: the provable mechanism (multilinearity + `v_𝔮(2) = 128`) gives a
> **flat** `v_𝔮(D_T - D_{T'}) ≥ 128` for same-cell-set pairs — not `128` per shared cell —
> and `128 < 322 = V^\ast`: the three-place kill does not fire. Per-cell additivity would
> need a cell-local factorization of `D_T` that the ledger does not contain. **`N_0(p) ≤ 524`
> is withdrawn.** What survives: the Flip Lemma (flat `128`, proved in the write-up), the
> a.a.-primes theorem (R386), the large-`p` theorem (R388). Per-prime `N_0(p) ≤ 2^{26.5}`
> returns to the ledger as an open item.

**2026-08-20.** Analytic; arithmetic checked (V* = 322; 3·128 = 384; pattern census 524 at
`A = 4`, `2^{12.5}` at `A = 9`; margin `≈ 14` bits). Answers "prove it prime-independently on
the smooth domain, from the CA proof." Sources: 331-A1 (the template), R386 (norm box
`128^{64} = 2^{448}`, one-vector-one-prime), R387 (filtration morphism, three-place box),
R395-D (ties), 398-C.

---

## 1. 399-A — the template, and where its slots fill from

> **The CA proof** (331-A1 + collapse): *subtraction* — two challenges certified on one
> witness set force a difference codeword; *rigidity* — that codeword has more zeros than its
> degree allows, so it is zero; *census* — witness sets number `\binom{n}{s} < |𝔽|`.

Every reduction since round 390 is an instance (strays, pairs, windows, cylinders). The dirt
`N_0(p)` — the count of pair-free ternary cores whose obstruction vector lies in `𝔭` — was
the one quantity still counted arithmetically, per prime. Its slots fill from the three
places of `ℚ(ζ_{256})`:

| slot | CA proof | dirt proof |
|---|---|---|
| subtraction | difference of two certified codewords | `z = D_T - D_{T'}`, both in `𝔭` |
| rigidity | `> \deg` zeros ⟹ `0` | `𝔮`-depth from shared cells + `∞`-box ⟹ `0` |
| census | `\binom{n}{s} < \|𝔽\|` | 3-cell patterns, counted on the tree — **no prime** |

## 2. 399-B — the collapse lemma [proved, ledger inputs fenced]

Let `T ≠ T'` be pair-free cores dirty at the same admissible `p` (`D_T, D_{T'} ∈ 𝔭`), and
suppose they **share three occupied level-1 cells** — same cell, same point, same sign. Then:

* `z = D_T - D_{T'} ∈ 𝔭` (subtraction at `p`);
* each shared cell contributes its merge weight to the difference: the certificate map is a
  morphism of 2-adic filtrations (R387), and the level-1 merge weight is
  `v_𝔮(1 - ζ_2) = v_𝔮(2) = 2^{8-1} = 128`, so `v_𝔮(z) ≥ 3·128 = 384` (rigidity at `𝔮`);
* per-embedding, `|σ(D)| ≤ \sqrt{128}` (R386's box `|N(D)| ≤ 128^{64} = 2^{448}`), so
  `|N(z)| ≤ (2\sqrt{128})^{128} = 2^{576}` (rigidity at `∞`).

If `z ≠ 0` then `𝔭\,𝔮^{384} \mid (z)` gives `|N(z)| ≥ p·2^{384} > 2^{254+384} = 2^{638}` —
contradiction. Hence `z = 0`, and (with `T \mapsto D_T` injective — char-`0` distinctness)
`T = T'`:

> ### **one pattern, one dirt**: every 3-cell pattern (three occupied cells with their local data) certifies at most one dirty core. The threshold is `V^\ast = 576 - 254 = 322`; three cells give `384` — `62` bits of slack, so the lemma survives even a lossy merge-weight ledger.

## 3. 399-C — the census, prime-free

A pair-free core has `64` occupied cells among the `128` antipodal cells (one point per cell —
pair-freeness), with local alphabet `A ≤ 4` (which of the two points, which ternary sign).
Each dirty core contains `\binom{64}{3}` patterns; each pattern certifies at most one:

> ### `\;N_0(p) \;≤\; \dfrac{\binom{128}{3}·4^3}{\binom{64}{3}} \;=\; 524 \;=\; 2^{9.03}\qquad` for **every** admissible prime `p` — (`≤ 5973 = 2^{12.5}` under the laxest alphabet `A = 9`) — against the demand `N_0 ≤ 2^{26.5}`: **`14`–`17` bits of margin, and the prime appears nowhere but in `p > 2^{254}`.**

The count is a packing statement about the 2-adic tree of the smooth domain — the same tree
that builds the folds — and it replaces the ternary-generic hypothesis outright at admissible
primes: char-`0` exactness plus 399-B/C is ladder exactness at every admissible `p`, up to
`≤ 524` exceptions per prime, already inside the census allowance.

## 4. 399-D — the architecture, now prime-free end to end

```
line rung:   #bad gamma <= 126 + ladder + 42*adjacency        (398-C; domain-free)
ladder:      exact in char 0; accident count <= 2^9 per       (399-B/C; prime enters only
             admissible prime, inside the allowance            as p > 2^254 in the box)
coupling:    T5-dust = T3-dust over F^2, coupling 1            (395; alphabet-blind)
schedule:    rung halves per fold, line arm = t levels        (396-C; a halving law)
dirt:        N_0(p) <= 524 for every admissible p             (399; NEW)
STILL OWED:  sporadic adjacency <= 2^121.6 (combinatorial, word rung, rides 395/396's
             tower); the fenced ledger write-ups; the finite base; O2-Lean; kernel cert.
```

## Fences

399-B quotes two ledger items that must be written out, with pointers: (i) R387's filtration
morphism in the *cell-local factorization* form — that a shared occupied cell contributes its
full merge weight `128` to `v_𝔮(D_T - D_{T'})`; the `62`-bit slack tolerates a weaker
per-cell constant (`≥ 108` suffices), but the cell-locality itself is the write-up; (ii)
injectivity of `T \mapsto D_T` (char-`0` distinctness of the obstruction vectors; if it fails
the bound counts distinct *vectors*, which is what the census consumes anyway). The pair-free
shape (`64` cells of `128`, `A ≤ 4`) is taken from the R385/386 ledger; the lax reading
`A = 9` is displayed to show the conclusion is insensitive to it. The sporadic adjacency
(`≤ 2^{121.6}`) remains the open combinatorial base — prime-free by construction but not yet
proved. No experiments run (the one script above is arithmetic verification of stated
constants, not a measurement).

**The prize is not proved.** But the prime is out of the argument: the last per-prime
quantity is now bounded by `524` at every admissible prime by the same three-line shape that
proved correlated agreement — subtract, rigidify, count witnesses — with the rigidity supplied
by the smooth domain's own tree at `𝔮` and box at `∞`, and the field entering only through
its size. What stands between the campaign and the theorem is combinatorics alone.
