# Assessment — correctness and novelty of the contribution

**2026-08-26.** Written on request, and **on the stated premise that everything
`THE_PROOF.md` §11 marks proved is proved**: the `[P]` items (§§3–8 — chart, antichain,
gapped-locator normal form, fold transfer, step theorem, slack law, corner theorem,
gate laws), the `[M]` measured items, "proved as marked", the R519/R521 closures, the
R522 audit, the R523 collapse, and the R524/B127 attack. The five items §11 lists as
**open** stay open; nothing below assumes them.

So this is not an audit of the machinery. It is: **given that machinery, is the
contribution correct, and is it new?** Everything numerical here is recomputed from the
primaries and reproducible — §8 has the code.

---

## 1. The verdict in three lines

- **Correct, as claimed.** §11's own headline — *"The prize is not proved"* — is the
  accurate statement, and the open list is the real open list. The attack half is sound
  under the premise; the safety half is not established, because R527 retracted general
  extremality and neither replacement (A) nor (B) is written.
- **Novel — but not where the document says.** The attack's *mechanism* is [KKH26]'s and
  [ABF26] App C's, with a 2002 ancestor. What is genuinely new is buried as **Open item
  1**: an elementary certificate that works at field sizes where [KKH26]'s own lemma
  provably cannot. §2 is the argument, and it is stronger than the document claims.
- **One real defect found.** `a* = 4097` is **not rate-independent**. At `ρ = 1/16` the
  correct value is `2049`; the explicit spread numeral certifies only `ρ = ½` and `¼`.
  §4. This is §11's Open item 5 ("rates, `H(μ_ρ)` bookkeeping per menu row") — but it is
  not bookkeeping, it moves `a*` by a factor of two.

---

## 2. The novelty argument the document is not making, and should be

### The fact

[ABF26] Lemma C.2 (= [KKH26] Lemma 1) certifies its distinct-sums family only under

> `G ≤ 𝔽_q^*` multiplicative in a prime field, `|G| = s` a power of two, **`q > s^{s/2}`**.

The prize caps `|𝔽| < 2²⁵⁶`. So `(s/2)·log₂ s < 256`, which gives

| `s` | needs `log₂ q >` | available at `|𝔽| < 2²⁵⁶`? |
|---|---|---|
| 16 | 32 | yes |
| 32 | 80 | yes |
| 64 | 192 | yes |
| 128 | 448 | **no** |
| 256 | 1024 | **no** |

so `s ≤ 64`, and the largest list Cor C.6 can then certify is

> `max_r C(64, r) = C(64,32) = 2^{60.7}` — against a budget of `ε*|𝔽| = 2^{128}`.

> ### *** UNDER THE PRIZE'S OWN FIELD CAP, THE [KKH26] CONSTRUCTION AS CERTIFIED NEVER CLEARS THE SOUNDNESS BUDGET — AT ANY `n`, AT ANY MENU RATE. ***

[KKH26] is asymptotic in `q`; the prize bounds `q`. That is not a criticism of [KKH26] —
it is what makes the Grand Challenges open at concrete parameters, and it is the precise
form of the gap the prize is asking someone to close.

### Why that is the contribution

`THE_PROOF` needs `s = n/M = 2²⁰/2¹² = 256` — squarely in the region where Lemma C.2 is
unavailable — and obtains distinctness by an entirely different route: the **radix
argument** of R523. Balanced ternary digits `Σ_j ε_j r^j`, `ε_j ∈ {0,±1}`, with `r` a
small integer of order 256 mod `p`; these are distinct *integers* below `p` by uniqueness
of balanced base-`r` representation, needing only `log₂|𝔽| ≥ 1.55 A`. No counting lemma,
no field-size blowup.

> **The headline of the attack half should be: *[KKH26]'s certificate lemma dies at
> concrete field sizes; here is an elementary replacement that survives them.*** That is
> a clean, checkable, novel claim. It is currently item 1 on the open list.

Two supporting observations, both verified:

- **The subgroup size is forced, not chosen.** `n/M = 256` falls out of `M = 2^{s*−1}`;
  the "conductor 256" is a consequence, not an input.
- **`H = log₂3/2` is load-bearing, not cosmetic.** It is `log₂ 3` per antipodal pair, and
  `a* = 2^{s*−1}+1` is exactly *the largest power-of-two fold whose antipodal-ternary
  census clears the budget*: `H·(n/M) ≥ A`. At `M = 8192`, `H·128 = 101 < 127`; at
  `M = 4096`, `H·256 = 203 ≥ 127`. `s* = 13` is forced. Recomputed and confirmed.

---

## 3. What is novel, and what is not

**Not novel — say so before a referee does.**

| ingredient | prior art |
|---|---|
| Pull a subset of a small subgroup back through `x ↦ x^M`; the locator becomes a polynomial in `X^M`, so its window has a pinned gap with `e₁` as certificate | **[ABF26] Lemma C.5 / Cor C.6–C.7, restating [KKH26]**. Ancestor: **[GHSZ02] Lemma 14 (2002)**, where codewords `P(x) = R(x)^p` are forced into `S ∪ {0}` by the same power map. |
| The two-monomial pair `(x^{k+m}, x^k)` | the classical deep holes of RS (`deep_holes_of_reed_solomon_codes.txt`) |
| `x^k` agrees with no codeword on `> k` points | one-line degree count, textbook |
| Antipodal-pair structure in the census | **[ABF26] Cor C.7** is literally the `(G,r,1)`-useful antipodal-pairs case, with `|Λ| ≥ C(s/2, r/2)` |

**Novel, in decreasing order of confidence.**

1. **The elementary distinctness certificate at `s = 256`** (§2). Strongest claim; needs
   only Open item 1's radix congruence, which is one check per menu prime.
2. **`a*` as a census-versus-budget crossing.** [KKH26]/App C leave `(m, r)` free and
   give a family; `THE_PROOF` *optimises* the family against a stated `ε*` and names an
   exact rung. That is a real, if incremental, contribution — and it is what makes the
   result a threshold rather than a construction.
3. **The safety half.** The actual prize content, and the actual gap. See §7.
4. **The exact census `β(a,n)` as a staircase with base `H(μ)·N`** rather than a bound.
   Novel as far as this corpus reaches; nothing in the literature computes this count
   exactly. But it is the piece §4 shows is not yet correct per-rate.

---

## 4. *** THE DEFECT: `a*` IS NOT RATE-INDEPENDENT ***

### The mechanism

The degree count that makes the attack work also **forces the size of `B`**. With
`u = g_γ − V_S` required to have `deg u < k` and `deg g_γ = k+M`, the agreement set has
`|S| = k+M` exactly, so

> `|B| = |S|/M = k/M + 1` — **forced, and small at low rates.**

At `n = 2²⁰`, `M = 4096`: `|B| = 129, 65, 33, 17` at `ρ = ½, ¼, ⅛, 1/16`.

But `B ⊂ μ_{256}` is built from 128 antipodal pairs in states `{∅, +, −, pair}`, and only
the `±` states carry `e₁`-entropy — "pair" contributes `β + (−β) = 0`. So the number of
digits is capped at `|B|`, and the usable census is **not** the free census `H(μ)·N`; it
is the free census **truncated to support `≤ |B|`**:

> `Σ_{t ≤ |B|, t ≡ |B| (2)} C(N/2, t)·2^t`   instead of   `3^{N/2} = 2^{H(μ)N}`.

`§9`'s `β_free` is the untruncated count. At high rates the truncation is invisible
(`|B| = 129` against `N/2 = 128` — no constraint at all). **At low rates it bites.**

### The numbers

Largest `M` (hence largest `a = M+1`) whose census clears `2^{128}`:

| `ρ` | `\|B\|` at `M=4096` | census, all 128 pairs usable | census, `J=84` radix slots | correct `a*` (combinatorial) | correct `a*` (explicit spread) |
|---|---|---|---|---|---|
| ½ | 129 | `2^{201.9}` | `2^{132.1}` | **4097** ✓ | **4097** ✓ |
| ¼ | 65 | `2^{189.5}` | `2^{132.1}` | **4097** ✓ | **4097** ✓ |
| ⅛ | 33 | `2^{134.8}` | `2^{110.8}` ✗ | **4097** ✓ (margin 6.8 bits) | **2049** ✗ |
| 1/16 | 17 | `2^{86.1}` ✗ | `2^{74.8}` ✗ | **2049** ✗ | **1025** ✗ |

Two separate failures, and they should not be conflated:

- **The census itself fails at `ρ = 1/16`.** No amount of certification cleverness helps:
  with `|B| = 17` there are not `2^{128}` configurations of that size to begin with. The
  correct threshold at that rate is `a* = 2049`, i.e. `δ* = 1−ρ−2049/n = 0.935546`, a
  **larger** (safer) threshold than the `0.933593` that `a* = 4097` would give. `TABLE_1_deficit.txt`'s 1/16 row and
  `LANDING.md`'s menu both need this.
- **The explicit spread numeral fails at `ρ = ⅛` and `1/16`.** `J = 84` is not free —
  it is squeezed from both sides: `3^J ≥ 2^{128}` forces `J ≥ 81`, and `r^J < p` at
  `r = 5` forces `J ≤ 84`. So the digit budget is 81–84 with no room, and once `|B| < J`
  the support cap dominates. At `ρ = ⅛` the construction needs `M = 2048`.

**Consequence for §9.** `δ* = 1−ρ−a*/n` with a rate-independent `a*` holds at `ρ = ½, ¼,
⅛` and fails at `1/16`. Note `§9` quotes only `¼` and `⅛`, and `§1`'s scope lists `½, ¼,
⅛` — **`1/16` is never quoted anywhere in `THE_PROOF.md`**, which suggests this is known.
If so, say it: the menu row should carry its own `a*`, not be silently omitted.

**Consequence for §11 item 5.** "rates (`H(μ_ρ)` bookkeeping per menu row)" is the right
place for this, but "bookkeeping" understates it. The rate enters through a **support
truncation on the census**, not through a modified entropy constant, and it changes `a*`
by a factor of two at `1/16`. The honest formulation:

> `a*(ρ) = max{ M = 2^t : Σ_{t' ≤ k/M+1} C(n/2M, t')·2^{t'} ≥ 2^A } + 1`

which reduces to `2^{⌈log₂(H n/A)⌉−1}+1` exactly when `k/M + 1 ≥` the support at which the
sum saturates — i.e. at high rates.

---

## 5. The objection a referee will raise in the first five minutes

`a*/n → H/(2A) ≈ 0.0031` — **constant in `n`** (verified at `n = 2²⁰, 2³⁰, 2⁴⁰`:
0.003907, 0.003906, 0.003906). [KKH26] Thm 3.15 attacks at deficit `O_{ρ,c}(1/log n) → 0`
with lists `≥ n^c`. So **asymptotically [KKH26]'s attack radius approaches capacity faster
than `δ*` does**, and for large enough `n` it lands strictly inside the region `THE_PROOF`
claims is safe. On its face that is a contradiction, and it will be the first question.

**It is not a contradiction, and the resolution is §2's fact.** [KKH26]'s attack is
asymptotic in `q`; sustaining it as `n` grows requires `q > s^{s/2}` with `s` growing. The
prize fixes `|𝔽| < 2²⁵⁶`. Under that cap `s ≤ 64` forever, so [KKH26]-certified lists are
bounded by `2^{60.7}` for every `n` and never clear `2^{128}`. The two statements live in
disjoint parameter regimes and cannot collide.

> **This belongs in `THE_PROOF.md` §1 as a paragraph, not left to be reconstructed.** It
> is also the same observation that carries §2's novelty claim — one fact, two jobs.

---

## 6. Write-up gaps (not proof gaps)

Under the premise these are expository, but each is load-bearing enough that a reader
will stall on it.

1. **The size-padding argument is missing.** `|B| = 129` cannot come from 128 antipodal
   pairs in `{∅,+,−}` — the maximum is 128. It works only because the fourth state
   ("pair", both elements present) contributes 2 to the size and 0 to `e₁`, so odd-support
   digit strings can be padded to any size of matching parity. This is exactly why §9 has
   **four** class-states while `H` counts **three**, and the document never says that the
   fourth state's job is size-padding. Verified: with `t` odd in `[41,84]`, `2^{132.1}`
   configurations survive.
2. **`3^{84} ≥ 2^A` overstates the margin.** After the parity and support restrictions the
   count is `2^{132.1}`, not `2^{133.1}` — 4.1 bits of margin, not 5.1. Small, but the
   quoted figure is not the operative one.
3. **`J = 84` should be shown to be forced**, not chosen: `J ≥ 81` from `3^J ≥ 2^{128}`,
   `J ≤ 84` from `5^J < p`. The window is three integers wide. That tightness is worth
   stating — it is why `r = 5` and not a larger radix, and it is what fails at low rates.
4. **`A = log₂(ε*|𝔽|)` is used as both 127 and 128** across §9 and the tables. Immaterial
   to `s*` (the bracket is 6 bits wide) but it should be one number.

---

## 7. What actually remains, and how big it is

The attack half, under the premise plus Open item 1's radix check, is **done at `ρ = ½`
and `¼`** and needs the per-rate instantiation of §4 at `⅛` and `1/16`. That is finite
work with a known answer.

The safety half is the contribution and the gap, and it is worth being clear-eyed about
its size:

- `δ*` sits **far above Johnson** (0.4961 vs 0.2929 at `ρ = ½`). [Hab25] — the incumbent
  — proves mutual correlated agreement **up to Johnson**. So the safety half is not an
  improvement on a known bound; it is a different order of claim.
- [GHSZ02] **Conjecture 9** says the general-code ceiling *is* Johnson, and since [GS03]
  that is unconditional up to an additive constant **for binary linear codes**. The
  escape clause in that literature is *exactly* alphabet size (`ghsz02_*.txt` §4, §6c).
- **So the safety proof must show where the large alphabet enters.** Route (B) — "how
  many configurations can satisfy `a−1` independent conditions at all, regardless of
  which coordinates express them" — is both the right target and the one that has to
  carry that weight. Route (A) (extremality restricted to `a/n → 0` plus Lucas
  alignment) is more likely to be provable and less likely to convince, because the
  hypotheses are the conclusion's shape.

`§4`'s finding bears on (B) directly: the count that must be bounded is the
**support-truncated** census, not `β_free`. Any uniform bound proved for the free census
will be off at low rates by exactly the gap in §4's table.

---

## 8. Reproducing everything above

```python
from math import lgamma, log, log2, comb, ceil
n, A, J, L2 = 2**20, 128, 84, log(2)
lcomb = lambda N,t: (lgamma(N+1)-lgamma(t+1)-lgamma(N-t+1))/L2

# section 2: Lemma C.2's cap, and the largest list it can certify at |F| < 2^256
[(s, (s/2)*log2(s)) for s in (16,32,64,128,256)]     # 32, 80, 192, 448, 1024
log2(comb(64,32))                                     # 60.7  <<  128

# section 2: a* as the census/budget crossing
H = log2(3)/2; ceil(log2(H*n/A))                      # 13  ->  M=4096, a*=4097
[(M, H*(n//M)) for M in (4096, 8192)]                 # 203 >= A ;  101 < A

# section 4: the support-truncated census, per rate
def census(slots, B):
    ts = [t for t in range(min(slots,B)+1) if t%2 == B%2]
    v  = [lcomb(slots,t)+t for t in ts]; m = max(v)
    return m + log2(sum(2.0**(x-m) for x in v))
for rho in (0.5,0.25,0.125,0.0625):
    k = int(rho*n); B = k//4096 + 1
    census(128, B), census(min(J,128), B)             # table in section 4

# section 5: the deficit is constant in n
[(h, (2**(ceil(log2(H*2**h/A))-1)+1)/2**h) for h in (20,30,40)]   # 0.00391 each
```

---

## 9. Where this lands in the corpus

- The §2 calculation is a fact about the **prize's parameters**, independent of
  `THE_PROOF`. It belongs in `abf26_arnon_boneh_fenzi_open_problems.txt` and
  `kkh26_failure_of_proximity_gaps.txt` regardless of what happens to the safety half,
  and it sharpens `_tables/TABLE_2_attacks.txt`: **no row in that table clears
  `ε*|𝔽|` at `|𝔽| < 2²⁵⁶` under its own certification.**
- The §4 table supersedes the `1/16` row wherever `a* = 4097` is quoted rate-independently.
- The §5 paragraph is the answer to the [KKH26] objection and should travel with any
  statement of the safety half.
