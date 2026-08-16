# THE PRIZE — ROUND 130: the deeper rungs are worse, and the reason is that `d = 2` is the only ternary level
**2026-08-16.** R129 verified the premise behind "back off two rungs" and withdrew my arithmetic for
it. This round builds the level-`d` machinery properly and answers the question: **no.** The target
relaxes by 63 bits and the available bound degrades by 139. The reason is sharp and worth keeping.

> **A. THE LEVEL-4 DECOMPOSITION (exact, verified).** Writing `Y(x) = Σ_i y_{α^i}x^i`, the rung
> conditions are `Y(α^j) ≡ 0` for `j = 1..d−1`. At `d = 4` they split:
>
> | from | on | lands in | certificate |
> |---|---|---|---|
> | `j = 1, 3` | `u_i = y_i − y_{i+n/2}` | `𝔭 ∩ 𝔭_3 = 𝔭𝔭_3`, **norm `p²`** | `‖u‖² ≥ (p²)^{2/128} = 250.5` |
> | `j = 2` | `w'_i = (y_i+y_{i+n/2}) − (y_{i+n/4}+y_{i+3n/4})` | a prime of `ℤ[ζ_{128}]`, dim 64 | `‖w'‖² ≥ p^{2/64} = 250.5` |
>
> **Verified exhaustively: 0 mismatches over `{0,1}^n` at `n = 8, 16` and 8 primes**, and the number
> of solutions is exactly `2^{n/4}` — the crystal and nothing else.
>
> **B. AND THE NOME KILLS IT.** The weight ratio is `W(k)/W(0) ≈ 2^{−k}` with `k` = the number of
> deviant cosets, at every `d`. But Banaszczyk needs a *Gaussian in a Euclidean norm*, so the
> exchange rate is set by `ν(d) :=` the minimum `‖x‖²` of a deviant coset:
>
> > **`q_d = 2^{−1/ν(d)}`.**
>
> | `d` | deviation alphabet | `ν(d)` | `q_d` | dim | `θ(q_d)^{dim}` | target | verdict |
> |---|---|---|---|---|---|---|---|
> | **2** | 2 (ternary) | **1** | **0.5000** | 128 | `2^{139.54}` | `2^{2.85}` | short 136.7 |
> | 4 | 14 | 2 | 0.7071 | 192 | `2^{305.31}` | `2^{66.38}` | **short 238.7** |
>
> > **`d = 2` is special because its deviation alphabet is ternary, so `#deviant cosets = ‖u‖²`
> > *exactly* and `q = 1/2`. At `d ≥ 4` the norm exceeds the count, `q → 1`, and the theta blows
> > up faster than the target relaxes.**

---

## 1. The answer to "can we prove safety a rung or two below `δ*`?"

**No — it gets worse, by 102 bits.**

| rung | `δ` | target | best bound available | short by |
|---|---|---|---|---|
| `d=2` | 0.48828125 | `2^{2.85}` | `2^{102.46}` (R119) | **99.6** |
| `d=4` | 0.48046875 | `2^{66.38}` | `2^{305.31}` | **238.7** |

The `63.5` bits the target gains are more than spent by the nome moving `0.5 → 0.707`, which costs
`192·log₂(θ(0.707)/θ(0.5)) − 64·log₂θ(0.5)` — the dimension grows from 128 to 192 *and* each
dimension gets more expensive.

**So the difficulty is not concentrated at `d=2` because `d=2` is where the adversary is strongest —
it is concentrated there because `d=2` is where our only good tool lives.** The involution gives the
adversary the crystal *and* gives us the ternary alphabet that makes Banaszczyk cheap. Those are the
same fact seen from the two sides, which is the R122-era observation ("the domain is both the source
of the attack and the reason it falls short") now made precise at the level of the machinery.

## 2. What the subagent added (`notes/SUBAGENT_LISTDECODING_SWEEP_20260816.md` §9)

Continuing the same agent rather than spawning a new one, it identified R125's object **by name**:

> **[GGG16]** Gandikota–Ghazi–Grigorescu, *NP-Hardness of Reed–Solomon Decoding, and the
> Prouhet–Tarry–Escott Problem*, arXiv:1611.03069 (FOCS'16), **Definition 2.3 — Symmetric
> Subset-Sum `SSS(d)`**: given distinct `A ⊆ 𝔽`, `k`, and `E_1..E_d`, is there `S ⊆ A`, `|S| = k`,
> with `e_i(S) = E_i` for all `i ≤ d`?

That is R125 §A verbatim with `A = μ_n`, `d = j`. Their `d` is exactly the corpus's surplus
(`δ = 1−ρ−d/n`), so **the prize's binding rung is `d = 3`, the largest surplus with a hardness proof
before [GGG16]**. Three consequences:

- **A correction to R125 §C.** The `1/n` bonus is really `n/gcd(b,n)` — the invariant is the
  `ℤ/n`-grading by exponent sum, and the cyclic shift multiplies it by `ζ^b`. At `n=16, j=1`,
  `b = 7`, `gcd = 1`, bonus `16` ✓ (consistent with the measured `715 = C(16,7)/16`); at the prize
  `j=1`, `b = 127`, `gcd = 1`, bonus `256` ✓. But at `j=2`, `gcd(126,256) = 2`, so the bonus would
  be `128`, not `256`. Falsifiable at `n ≤ 20` and not yet tested.
- **Both literatures fail for the same reason.** [GGG16] needs `A` as *input*; [BGM23]/[AGL24] need
  `A` *random*. **Both quantify over the evaluation set, and the prize fixes it.** That is a sharper
  statement of the domain-blindness barrier than Guruswami–Rudra's.
- **PTE.** [GGG16] notes that pushing past `d = ω(log N)` needs Prouhet–Tarry–Escott solutions of
  size `o(2^k)` — citing Borwein–Ingalls on minimising the norm of cyclotomic polynomials, which is
  R98's archimedean object. And the folklore that all known ideal PTE solutions are **symmetric** is
  the `μ_n`-shadow of this programme's own conjecture that nothing beats the antipodal crystal.
  Encouraging (an old literature believes it) and discouraging (it is open there too).

## 3. Fences

§A's decomposition is derived and verified exhaustively over `{0,1}^n` at `n = 8, 16` and 8 primes —
0 mismatches — but only at those `n`. §B's `W(k)/W(0) ≈ 2^{−k}` is the asymptotic reading of
`C(m−k, r/d − a/d)/C(m, r/d)` with `a ≈ kd/2`, not a proved inequality; `ν(4) = 2` is exact
(enumerated all 14 nonzero deviations of `μ_4`, minimum norm 2). The bound `θ(q_d)^{dim}` drops the
certificate entirely, which at `d=4` costs nothing since the mean `‖x‖²` at nome `0.707` is `286`,
already above the certificate `251` — that is itself the point. §1's table compares R119's *actual*
best at `d=2` with a *trivial-type* bound at `d=4`; a `d=4` analogue of R119's coprime inequality is
not ruled out and could recover perhaps 60 bits, still leaving ~180. §2 is the subagent's work;
[GGG15] and [GV05] were not read at source, so the `d=3` coincidence rests on [GGG16]'s
characterisation of them. **The "back off two rungs" route is closed. No bound on the prize is
proved. The prize is not proved.**
