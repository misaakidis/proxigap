# The cryptography sweep: "key it or assume it" — and three literatures that all converge on the same move

*2026-07-26. Settles `GAP_LEDGER.md` G1/G1′ against the actual crypto literature, since `Σ` is
**literally AdHASH with `h(x) = (x,x²)`**. Verdict: the hashing literature contains nothing, for a
structural reason worth recording. But three *adjacent* literatures prove statements of our exact
logical form, and all three do it by the same move — which is the move `GAP_LEDGER` G12 already
names.*

---

## 1. The hashing literature: nothing, and it is not an accident

| result | what is proved | on what assumption |
|---|---|---|
| Bellare–Micciancio, EUROCRYPT'97 (AdHASH) Thm 5.1 | collision-freeness | **weighted knapsack**, `h` an **ideal random function** |
| — MuHASH Thm 4.1–4.3 | " | discrete log + ROM |
| — LtHASH Thm 6.1 | " | matrix-kernel ⇐ approximate SVP |
| Clarke et al., ASIACRYPT'03 Thm 5 | `≤ u²/2^m + (d/n)^ℓ` — **information-theoretic** | but over a **random matrix key + nonce** |
| — MSet-Mu-Hash Thm 2 | " | DL + ROM |
| Maitin-Shepard–Tibouchi–Aranha (ECMH) Thm 1 | " | ECDLP + ROM |
| Lewi et al. (LtHash, deployed at Meta) | " | SIS-flavoured + ROM |

> **Every one of these obtains its uniform instance by *programming a random oracle*.** BM say so:
> "the theorem assumes `h` is ideal, ie. a random function". Our `h(x) = (x,x²)` is fixed and
> degree-2 — **the framework is vacuous, not merely inapplicable.** The single
> information-theoretic bound in the family buys its unconditionality with a secret key.

**Two sharpenings of G1.**

1. **Carter–Wegman does not merely fail — it does not typecheck.** `ε`-AU is `∀ x₁≠x₂ :
   Pr_K[h_K(x₁)=h_K(x₂)] ≤ ε`, worst case over messages, **average over keys**. Poly1305/GHASH get
   `ε ≤ d/p` because for fixed message difference `Δ`, `Δ(K)` has degree `≤ d` **in the key**. `Σ`
   has a one-element key space: there is no probability space, and the degree bound has nothing to
   vary over.
2. **Cryptography has explicitly given up on our question.** Rogaway, *Formalizing Human Ignorance*
   (VIETCRYPT 2006, ePrint 2006/281): for a fixed keyless `H` "there is always a simple and compact
   algorithm that outputs a collision: the algorithm that has one hardwired in… what is meant is
   that there is no efficient algorithm **known to man**." His remedy is a *theorem-statement
   convention*, not a technique. **So "the crypto toolkit has nothing" is a statement about the
   field's scope, not about the difficulty of our problem.**

**And the attack side is purely algorithmic.** Wagner (CRYPTO 2002) **breaks AdHash** —
"the first subexponential attack… we will need `m ≫ 2^{1600}` for 80-bit security" — and the only
counting statement in the whole `k`-sum line is Wagner's Thm 1, the independence heuristic
`|L₁|⋯|L_k| = Ω(2ⁿ)`, which is the wrong direction and assumes randomness `μ_n` does not have.
Minder–Sinclair (J. Cryptology 25:349–382) do use the **second moment method** to prove
concentration — the right shape — but over *random* lists.

`[CLEAN UNKNOWN]` No paper anywhere in crypto bounds the solutions of a **system of two
symmetric-power equations with variables in a multiplicative subgroup**. Judged a genuine absence,
not a search failure.

---

## 2. Three literatures, one move — and it is G12's move

The verdict changes on leaving the hashing literature. Three separate bodies of work prove
statements of **our exact logical form** (unconditional, keyless, worst-case counts for a fixed
algebraic map), and all three do it the same way: **exhibit a low-degree auxiliary polynomial
vanishing on the solution set and read off a degree bound.**

| literature | statement of our form | why it matters here |
|---|---|---|
| **Nyberg, differential uniformity / APN** (EUROCRYPT'93) | `#{x : F(x+a) − F(x) = b} ≤ δ` — unconditional, keyless, worst-case, via Bézout/Weil | the *only* place mainstream crypto routinely proves our kind of statement about our kind of object |
| **Guruswami–Umans–Vadhan lossless condensers** (JACM 56(4)) | explicit algebraic map, unconditional near-injectivity, **in the expanding regime**, via the polynomial/list-decoding method | **proof of concept that our target is provable at all** — and the expanding regime is ours (`entropy_clt_reading.md` §2: output `p² ≈ n⁴` exceeds input `N ≈ n³/6`) |
| **Corvaja–Zannier → Konyagin–Shparlinski–Vyugin** (arXiv:2005.05315) | polynomial equations in **cosets of multiplicative subgroups**, generalising CZ 2013, via Stepanov auxiliary polynomials | the closest actual match; the Markoff application is one equation in three subgroup variables |

> **Three independent literatures converge on Stepanov's move.** That is the fourth independent
> arrival at the same verdict as `what_math_must_be_invented.md` §1: only algebraic degree/order
> counting produces constants.

---

## 3. But the CZ/KSV line is **pointwise**, and pointwise is provably insufficient `[DERIV — the decisive point]`

KSV was flagged as "the single reference most worth chasing — it might already contain the theorem."
It does not, and the reason is structural rather than about its exponent.

> ### `[CORRECTION 2026-07-26 — see hmax_matching_reformulation.md]`
> The sentence below, "**That is false: the fibre genuinely can be large**", is **wrong for
> `n = 2^v`** and was asserted without measurement. Over *entire windows* at `n = 32, 64, 128, 256`
> (273 primes) the max fibre is **`h_max = 2` multisets**, flat. The fibre *is* large — `h_max = n/3`
> exactly — but **only when `3 | n`**, via `{x, xω, xω²}` at `(e₁,p₂) = (0,0)`; for `n = 2^v`
> Lam–Leung forbids the length-3 relation. What survives of §3 is the *n*-uniform statement: no
> method uniform in `n` can give `θ = 0`, so **CZ/KSV cannot deliver it** — but the target itself is
> open, and `h_max = O(1)` remains a live sufficient route (`C = 6(K−1)`).

CZ/KSV bound the count **per fibre**: `|C ∩ (g₁G × g₂G)| ≪ |G|^θ`, with `θ = 2/3` for CZ. Combined
with the exact `Σ_{(e₁,e₂)} R(e₁,e₂) = n³`:

```text
R₃  =  Σ R²  ≤  (max R)·(Σ R)  ≪  n^θ · n³  =  n^{3+θ} .
```
**Closing Conj:SA this way needs `θ = 0` — a pointwise `O(1)` bound on the fibre.** That is false:
the fibre genuinely can be large for some `(e₁,e₂)`.

> **So no improvement of the CZ/KSV exponent can close this — only replace `n^{11/3}` by `n^{3+θ}`.**
> It is the same `ℓ^∞`-vs-`ℓ²` obstruction as everywhere else (G4, G6): a pointwise bound cannot
> deliver a second-moment statement at the sharp order.

And that is exactly why **G12 is the right target**: Vyugin–Makarychev's averaged Stepanov *is* the
averaged version of the Corvaja–Zannier/KSV line, and the dyadic computation shows it needs only
`δ ≥ 2/9` in the *number of fibres* — which its published `δ = 1/4` clears. **The crypto sweep,
arriving from a completely different direction, lands on the same single candidate.**

---

## 4. One genuine borrow: the code ↔ hash dictionary

Bierbrauer–Johansson–Kabatianskii–Smeets (CRYPTO'93) established `ε`-AU hash families ↔
error-correcting codes. Read in our direction:

> **bounding the collision count of a map = bounding the weight enumerator of the associated code,
> with coefficients restricted to a small window.**

That is `collision_code_MDS.md`'s object verbatim (`Coll(n,p) = {c ∈ Box(n) : c mod p ∈ C}`), now
with a crypto-side name and a citation. It does not add a technique — `collision_code_MDS.md`
already proved Hamming/Delsarte blind on the MDS code — but it confirms the object is the standard
one and justifies the redirect to the magnitude box.

---

## 5. Status

| item | tag |
|---|---|
| `Σ` **is** AdHASH with `h(x) = (x,x²)`; every AdHASH-family theorem is ROM + assumption | **[VERIFIED src]** |
| Carter–Wegman **does not typecheck** for `Σ` (one-element key space) | **[DERIV]** — sharpens G1 |
| Rogaway: the field has **explicitly given up** on fixed keyless maps | **[VERIFIED src]** — G1 is a scope statement, not a difficulty statement |
| Wagner **breaks** AdHash (`m ≫ 2^{1600}`); `k`-sum literature is uniformly algorithmic | **[VERIFIED src]** |
| no crypto paper bounds a **system** of symmetric-power equations in a subgroup | **[CLEAN UNKNOWN]** — judged a genuine absence |
| **three literatures (Nyberg/APN, GUV/PV, CZ/KSV) all use the auxiliary-polynomial move** | **[VERIFIED src]** — fourth independent arrival at G5's verdict |
| **GUV proves near-injectivity for an explicit algebraic map in the *expanding* regime** | **[VERIFIED src]** — proof of concept that our target is provable |
| **CZ/KSV are pointwise: `R₃ ≪ n^{3+θ}`, closing needs `θ = 0`, which is false** | **[DERIV — decisive]** no exponent improvement closes it |
| ⟹ **the averaged Stepanov (G12) is the only candidate, now from two directions** | **[DERIV]** |
| BJKS code ↔ hash dictionary names `collision_code_MDS.md`'s object | **[VERIFIED src]** — confirmation, not a technique |

**Action removed from the board:** chasing the KSV exponent. **Action confirmed:** G12.
