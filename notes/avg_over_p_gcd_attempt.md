# Brainstorm G rerun with Theorem L: the norm-GCD average-over-p is CIRCULAR

*2026-07-20. Rerun of brainstorm G (`layer2_brainstorm_2026-07-20.md` §G) with Theorem L
(`prize_face_torsion_attempt.md` §2: for `n>N₀`, char-0 excess `=0`, so every mod-`p` excess is a
genuine two-form accident) and the GCD literature (`lit_sweep23_Laurent_GCD.md` §3: BCZ/CZ/Levin
NF-GCD `[FOUND]`; mod-`p` torsion GCD `[NOT FOUND]`; Silverman: char-`p` FF GCD is *large*).
Scripts: `experiments/avg_over_p_gcd.py`, `avg_over_p_excess_truth.py`, `avg_over_p_union_loss.py`
(all exact). ~50% retraction rate assumed. **Verdict: negative — the average bound is structurally
circular; the favorable (CZ) GCD distribution concerns the wrong primes.**

Setup: `V={Σa_i=Σb_i, Σa_i²=Σb_i²}⊂𝔾_m^6`, forms `F₁=Σa−Σb` (deg 1), `F₂=Σa²−Σb²` (deg 2).
`ζ=(a,b)∈μ_n^6`, `a_i=ζ_n^{α_i}`, `b_i=ζ_n^{β_i}`. `N_i(ζ)=Norm_{ℚ(ζ_n)/ℚ}(F_i(ζ))∈ℤ`.
`excess(p,n)=#{ζ nondeg : 𝔭_p|F₁(ζ), 𝔭_p|F₂(ζ)}` (`𝔭_p` = the prime fixing `μ_n↪𝔽_p`).

---

## 0. Verdict (read first)

- **The average bound is exact but CIRCULAR.** `Σ_{p∈[P,2P]} excess(p,n) ≤ Σ_{ζ nondeg}
  ω_{[P,2P]}(gcd(N₁,N₂))`, and the RHS **equals `φ(n)·Σ_p excess(p,n)`** — measured ratio `=8=φ(16)`
  at *both* critical accident primes (`p=257,337`). So it bounds the average excess by `φ(n)≈n/2`
  times itself: it **loses a factor `φ(n)` at the norm relaxation and gains nothing.**

- **The GCD distribution IS favorable (CZ/Levin holds empirically) — but for the wrong primes.**
  `log gcd(N₁,N₂)` stays `≈2` (a few small primes) while `log|N|~n`, so the CZ ratio
  `log gcd/log|N| → 0` (`0.42, 0.20, 0.094, 0.050, 0.030` for `n=16..256`). This confirms
  `log gcd ≪ ε log N` at torsion arguments. **But this smallness is about SMALL primes;** the
  accident primes (`p≍n²`) are *large*, and counting them is exactly counting excess.

- **No GCD theorem rescues it.** The tail the average theorem needs (`Σ_ζ log gcd ≤ C n⁴`) fails by
  `n²` (measured `Σ_ζ log gcd ≈ 1.6 n⁶`, small-prime dominated). Even a full CZ/Levin bound
  `gcd≤N^ε` gives `Σ_ζ log gcd ≤ εn·n⁶ = εn⁷` — off by `n³`. Even `gcd=O(1)` for *every* `ζ` gives
  `~n⁶` — still off by `n²`, **and** is blocked mod `p` by Silverman (FF `deg gcd ≥ cn`). The loss
  is the `φ(n)` norm-relaxation, orthogonal to GCD size, so no GCD input closes it.

- **Ground truth (independent of all this): the prize bound HOLDS.** `excess(p,n)=0` for most `p`
  and `O(n²)` at rare accident primes (`144=0.56n²` at `p=257`, `576=2.25n²` at `p=337`, `n=16`) —
  always `≪n³`. The face is fine; the *norm-GCD average machinery* is what fails to prove it.

---

## 1. The average bound and where it loses (Job 1, structural)

`𝔭_p|F_i(ζ) ⟹ p|N_i(ζ)`, so `𝔭_p|F₁ ∧ 𝔭_p|F₂ ⟹ p|gcd(N₁,N₂)`. Summing the fixed-`𝔭_p` count over
`ζ`:
```
   Σ_{p∈[P,2P]} excess(p,n)  ≤  Σ_{ζ nondeg} #{p∈[P,2P] : p|gcd(N₁,N₂)}  =  Σ_{ζ} ω_{[P,2P]}(gcd).   (★)
```
**The single inequality `𝔭_p|F_i ⟹ p|N_i` is the whole loss:** it relaxes "`F_i≡0` under the *one*
embedding `𝔭_p` that defines `μ_n⊂𝔽_p`" to "`F_i≡0` under *some* embedding" (`p|N_i` ⟺ some Galois
conjugate `σ(ζ)` solves `F_i=0`). There are `φ(n)` embeddings, and the RHS of (★) counts all of them.

**Measured (`avg_over_p_union_loss.py`, `n=16`, exact):** for `ζ` **nondegenerate**,
```
   #{ζ nondeg : p|N₁ ∧ p|N₂}  =  φ(n)·excess(p,n)      exactly.
```
| `p` | `#{p\|N₁∧p\|N₂}` (incl. char-0 `D=22336`) | nondeg `= −D` | `excess(p,n)` | ratio | `φ(16)` |
|---|---|---|---|---|---|
| 257 | 23488 | 1152 | 144 | **8.0** | 8 |
| 337 | 26944 | 4608 | 576 | **8.0** | 8 |

So `Σ_ζ ω_{[P,2P]}(gcd) = φ(n)·Σ_p excess`. Inequality (★) becomes `Σ_p excess ≤ φ(n)·Σ_p excess`
— **trivially true, and useless.** To extract a bound one must control the RHS *independently* of
excess; but the RHS *is* `φ(n)·`(what we want), so any independent bound `≤ target` is a **stronger**
statement than the target itself (`avg excess ≤ Cn²/log n` vs the target `≤ Cn³`). Averaging over `p`
does not decouple the two conditions — it re-expresses the pointwise excess and pays `φ(n)`.

## 2. The GCD distribution (Job 1, measurement)

`avg_over_p_gcd.py` — exact norms via CRT (`N_i=Res(x^{n/2}+1, g_i)` over primes `q≡1(n)`),
sampled `ζ∈μ_n^6`:

| `n` | frac `gcd=1` | mean `log gcd` | mean `log\|N\|` | ratio | # `ζ` w/ prime `≥n²/2` | max prime | `n⁶·mean` | `n⁴` |
|---|---|---|---|---|---|---|---|---|
| 16 | 0.000 | 1.57 | 3.8 | **0.416** | 0 | 97 | 2.6e7 | 6.5e4 |
| 32 | 0.000 | 1.56 | 7.9 | **0.199** | 2 | 1217 | 1.7e9 | 1.1e6 |
| 64 | 0.000 | 1.57 | 16.8 | **0.094** | 4 | 65537 | 1.1e11 | 1.7e7 |
| 128 | 0.000 | 1.77 | 35.7 | **0.050** | 0 | 2689 | 7.8e12 | 2.7e8 |
| 256 | 0.000 | 2.19 | 74.0 | **0.030** | 0 | 3329 | 6.2e14 | 4.3e9 |

- **CZ/Levin prediction confirmed:** `ratio = log gcd/log|N| → 0`. `log gcd ≪ ε log N` holds at
  torsion args (the `[NOT FOUND]` theorem is empirically true).
- **But `gcd` is never 1** (`frac gcd=1 = 0`): every `ζ` shares small primes (`2,3,…`). `log gcd≈2`
  ⇒ typical `gcd≈e²≈7 ≪ n²`, so typical `ζ` has **no** prime factor in the accident window
  `[n²,2n²]` — only rare `ζ` do (the `#large-p` column: `0–4` per thousands).
- **The needed tail fails by `n²`:** `Σ_ζ log gcd ≈ (mean)·n⁶ ≈ 1.6 n⁶`, but the average theorem
  needs `Σ_ζ log gcd ≤ C n⁴` (col `n⁶·mean` ≫ col `n⁴`). The excess is `Σ_ζ log gcd/(Σ_ζ ω_{≥P})`
  = the small primes, which (★)'s crude step `ω_{[P,2P]} ≤ log gcd/log P` cannot discard.

## 3. Ground-truth excess (independent check)

`avg_over_p_excess_truth.py` — exact `#(V∩μ_n^6 mod p)` minus the char-0 diagonal `D`:

| `n` | `p` | `ρ=n/√p` | `#V=R` | `D` | `excess` | `/n²` | `/n³` |
|---|---|---|---|---|---|---|---|
| 16 | 241 | 1.03 | 22336 | 22336 | **0** | 0 | 0 |
| 16 | 257 | 1.00 | 22480 | 22336 | **144** | 0.56 | 0.035 |
| 16 | 337 | 0.87 | 22912 | 22336 | **576** | 2.25 | 0.141 |
| 16 | 353 | 0.85 | 22336 | 22336 | **0** | 0 | 0 |

`excess = 0` for most `p`, `O(n²)` at rare accident primes — always `≪ n³`. So the prize face holds
pointwise (`excess ≤ Cn²`) and a fortiori on average; the average-over-`p` route was meant to *prove*
this without the pointwise bound, and it is exactly this that fails.

## 4. Conditional theorem (Job 2) — it is circular / vacuous

> **"Conditional theorem."** IF, for each prime `p≡1(n)`, `p≍n²`,
> `#{ζ∈μ_n^6 nondeg : p|N₁(ζ) ∧ p|N₂(ζ)} ≤ C n³`, THEN `avg_p excess(p,n) ≤ C n³` for `p∈[P,2P]`
> (Markov ⇒ `excess ≤ C'n³` for all but `ε·π` primes).

But the hypothesis **equals** `φ(n)·excess(p,n) ≤ Cn³`, i.e. `excess(p,n) ≤ 2Cn²` — the **pointwise
excess bound itself** (in stronger `n²` form). So the conditional's hypothesis is its own conclusion
(× `φ(n)`): **no averaging gain.** The tail hypothesis stated GCD-side — `Σ_ζ ω_{[P,2P]}(gcd) ≤ Cn⁴`
— is likewise just `φ(n)·Σ_p excess ≤ Cn⁴`, i.e. `avg excess ≤ 2Cn²/log n` (stronger than target).

## 5. Unconditional-average verdict (Job 2)

**No GCD theorem — not CZ, not Levin, not even FF-char-0 strength — closes the average bound**, for
two independent reasons:

1. **GCD size is the wrong quantity.** The loss in (★) is the `φ(n)` **norm-relaxation** (fixed `𝔭_p`
   → any `𝔭`), which is *orthogonal* to `gcd(N₁,N₂)`. Even `gcd(N₁,N₂)=1` for every `ζ` would give
   `Σexcess=0` — contradicting measured `excess>0` — so the accident `ζ` necessarily have `p|gcd` at
   the large accident prime; counting those `=φ(n)·excess`. A GCD-*size* theorem never sees this.
2. **The size tail fails anyway, by powers of `n`.** Needed `Σ_ζ log gcd ≤ Cn⁴`; measured `≈1.6n⁶`
   (off `n²`); CZ `gcd≤N^ε` gives `≤ εn·n⁶=εn⁷` (off `n³`); even `gcd=O(1)` gives `~n⁶` (off `n²`).
   The `n⁶` factor (one per `ζ`) is fatal — there is no `ε` small enough. And FF-strength `gcd=O(1)`
   is **provably false mod `p`** (Silverman NYJM 2004, `deg gcd ≥ cn` infinitely often in `𝔽_q[T]`).

**What would actually be needed** (and is `[NOT FOUND]`): a bound that keeps the fixed embedding
`𝔭_p` — i.e. a mod-`p` two-form incidence count `#{ζ : 𝔭_p|F₁ ∧ 𝔭_p|F₂} ≤ Cn²` directly. That does
**not** factor through Galois-symmetric norms, so the whole norm-GCD apparatus (BCZ/CZ/Levin, which
live on `N(·)`) is the wrong tool. This matches `prize_face_torsion_attempt.md` §3: the residual is a
*mod-`p` two-form GCD/incidence* with no norm/Diophantine handle, and `lit_sweep23` §3.7's
`[NOT FOUND]` verdict.

## 6. Net

- The averaging-over-`p` direction (brainstorm G), sharpened with Theorem L to a clean two-form
  accident count, **remains lossy — now diagnosed exactly**: the norm relaxation loses `φ(n)=n/2`,
  and the resulting bound is circular (`RHS = φ(n)·Σexcess`). This is the mechanism behind
  brainstorm G's flagged "`loses n^{3.4}`", pinned to a single inequality.
- The **GCD distribution is genuinely favorable** (CZ ratio `→0`), confirming the truth mechanism —
  but it controls small primes, while the accident primes are large; the two are decoupled.
- **No banked or literature GCD input** (CZ/Levin NF, or FF-char-0) transfers, because the obstruction
  is embedding-fixing, not GCD size; and the mod-`p` version is Silverman-blocked. **[NOT FOUND stands.]**
- **Not a prize statement.** The first almost-all-`p` prize bound is *not* delivered by this route;
  it would require the fixed-embedding mod-`p` two-form incidence bound, which is the same critical
  object the pointwise face needs. Averaging buys nothing here.
