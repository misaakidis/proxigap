# PRIZE ROUND 574 — THE ODD LADDER, derived from the antipode alone: `[t^j]∏(1+t(1+w)^{x_i}) ≡ 0` in `𝔽₂[w]/(w^h)`; L1 and κ are Lucas' BINARY CONTAINMENT; the residue collapses to ONE symmetric function `e_3(g)`; and a sharp depth conjecture REFUTED

**2026-08-27. Horizon route, continuing R573 into the odd sector.** The question was the
*elementary* mechanism of odds. It turns out the whole `𝔮`-digit apparatus — B158(iii)'s truncated
field of norms, B159's κ-ladder, B160's sign-blindness, B163's L1 — is forced by the antipodal
matching plus Lucas, with no `(φ,Γ)` theory imported and no measurement. Verification:
`experiments/r574_ladder.py`, `r574_rungs.py`, `r574_depth.py`, `r574_survivors.py`, `r574_valuation_n16.py`, `r574_depthcap.py`.

---

## 1. The ladder `[P; verified 778/778, and a real filter]`

Reduce the matching equation `⟨χ_A − χ_B, x⟩ ≡ h (mod n)` modulo `2^r`. Since `2^r | h` for every
`r ≤ k−1`, matched `j`-subsets have **equal subset sums mod `2^r`**, so every fibre of
`A ↦ ⟨χ_A,x⟩ mod h` has even size. The generating function over `ℤ/h` lives in
`𝔽₂[t][y]/(y^h − 1)`, and in characteristic 2, `y^h − 1 = (y−1)^h`. With `w = y − 1`:

> ### `e_j(U) = 0` ⟹ `[t^j] ∏_i (1 + t(1+w)^{x_i}) ≡ 0` in `𝔽₂[w]/(w^h)`.

That ring is B158(iii)'s truncated field of norms, **derived from the antipode alone**. Verified:
all 778 vanishing configurations at `n = 8, 16, m ≤ 6` satisfy it, zero failures; and it is a hard
filter, not a formality — it kills **78,342 of 79,262** non-vanishing configurations (98.8%).

## 2. The mechanism of odds `[P; two lines]`

Lucas: `[w^d](1+w)^x = C(x,d) mod 2 = 1` iff **`d ⊆ x` in binary**. Hence with
`g_i := (1+w)^{x_i} + 1`:

> ### `v(g_i) = 2^{v₂(x_i)}` — **L1 is Lucas' binary containment**, and `g_i` is the sine mod 2. An **odd** `d` cannot be contained in an **even** `x`, so odd `w`-degree is carried *only* by odd addresses: if every address is even, every odd rung vanishes identically — **B158(i)'s "pure lifts kill the odd part", in one line.**

*The odd sector is the binary-containment shadow of the odd-address set.*

## 3. The rungs in closed form — κ falls out `[P; verified, 200 random cases]`

`[t^j][w^d]P = Σ_r C(m−r, j−r)·[w^d] e_r(g)`, and with `e = #odd addresses`,
`B₁ = #{i : bit 1 of x_i}`, `T₃ = #{i : x_i ≡ 3 (mod 4)}`:

| rung | value (mod 2) | banked name |
|---|---|---|
| `w^0` | `C(m,j)` | **Lucas** |
| `w^1` | `e·C(m−1,j−1)` | = R573 §3(ii)'s parity lemma, re-derived |
| `w^2` | `B₁·C(m−1,j−1) + C(e,2)C(m−2,j−2)` | — |
| `w^3` | `T₃·C(m−1,j−1) + (eB₁+T₃)C(m−2,j−2) + C(e,3)C(m−3,j−3)` | — |

> ### the combination `T₃ + e·B₁` in rung 3 is **exactly B159(iii)'s `κ(A) = #{c ≡ 3 (4)} + #odd·#bit₁`** — the campaign's *measured* Sierpiński statistic, here derived from Lucas with no measurement.

## 4. The residue is ONE symmetric function `[P; verified m = 6…22]`

For `j = 3` and `m ≡ 2 (mod 4)`, both `C(m−1,2)` and `C(m−2,1)` are even, so every term but
`r = 3` drops:

> ### at the residue masses the entire mod-2 ladder is **`e_3(g) ≡ 0` in `𝔽₂[w]/(w^h)`** — one elementary symmetric function of the sines-mod-2, uniform in conductor and in mass.

Leading rung: `[w³]e_3(g) = C(e,3)` (verified, 0/400 mismatches), so `e_3(U) = 0` forces
**`e ≢ 3 (mod 4)`**.

## 5. What the ladder sieves, and what it leaves `[M; exhaustive n = 16, m = 6]`

1,792 pair-free configurations; **256 survive**, with an exact counting-free description:

> ### two pair-free points from each of **three of the four residue classes mod 4** — 4 choices of omitted class × 4³ pair-free choices = 256.

The true valuations are `v_𝔮(e_3(U)) ∈ {3 : 1024, 6 : 512, 8 : 256}` with `h = 8`, matching the
ladder exactly. So **the ladder is precisely the test `2 | e_3(U)`**, and its survivors are where
the descent must continue — B160(iii)'s sign-blindness, made operational, with an explicit
256-element test set for the sign channel.

## 6. A sharp conjecture, REFUTED `[own correction, same round]`

From `max v_𝔮(e_3) = h` at `(16,6)`, `(32,6)` and `(64,6)` I conjectured
**`v_𝔮(e_j(U)) ≤ h` for pair-free `U`** — which would close everything at once, since vanishing
needs `v = ∞`.

> ### **FALSE.** At `n = 32, m = 10`: `max v_𝔮(e_3) = 21 > h = 16`. The descent takes more than one round.

It stays far under the product-formula ceiling `h·log₂C(m,j) = 110`, so the ladder remains a
*finite* decision procedure — the round count is small but not 1. No zeros appeared anywhere
(0 vanishing configurations across ≈1.4M sampled), consistent with rigidity.

## 7. Fences

§1 is proved and verified at one scale. §2 is Lucas. §3 is derived and spot-verified. §4's
collapse is verified for `m ≤ 22`; it is a binomial-parity fact and should be provable for all
`m ≡ 2 (4)` in a line — **not yet written**. §5 is exhaustive at one cell only. §6 is a
refutation of this round's own conjecture, owned. Sampling at `n = 32, 64` is random, not
exhaustive.

**The prize is not proved.**

## 8. Next

**(a)** prove §4's collapse for all `m ≡ 2 (4)`; **(b)** the sign channel against §5's explicit
256-element stratum; **(c)** whether the descent's round count admits a bound better than
`log₂C(m,j)`.
