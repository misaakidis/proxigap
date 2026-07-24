# Amplifier for `max|P|` — menu §2

*2026-07-24. Path (A) pointwise EV. Parent: `c1_inspiration_menu.md` §2,
`c1_chebotarev_exc.md` §5. Script: `experiments/c1_amplifier_probe.py`.
Related emp: `targetE_central_moment.py` (`max|P|/√(n log p)≈1.3`).*

---

## 0. Verdict

**μ_n-dilation is vacuous** as an amplifier: `P(ζ t, ζ² u) = P(t,u)`
identically (reindex `a ↦ ζ a` on `μ_n`). The menu’s “orbit of size `n` on
which `|P|` is constant” is actually constancy of **`P` itself**.

**`F_p^*`-dilation works:** `P^{(λ)}(t,u)=P(λt,λ²u)` is the theta sum on the
coset `λ μ_n`, a genuinely different function for `λ∉μ_n`. Short amplifiers
`A_L=Σ_{k<L} P^{(g^k)}` are L2-incoherent (`𝔼|A|²=L·𝔼|P|²`) with strong peak
cancellation (`max|A|/(L max|P|)` decays in `L`).

---

## 1. Emp snapshot

| `n` | `p` | `L` | `𝔼|A|²/(L 𝔼|P|²)` | `max|A|/(L max|P|)` | `max|P|/√(n log p)` |
|---|---|---|---|---|---|
| 16 | 257 | 8 | 1.000 | 0.288 | 1.30 |
| 16 | 257 | 16 | 1.000 | 0.087 | 1.30 |
| 16 | 337 | 16 | 1.000 | 0.162 | 1.36 |
| 32 | 1153 | 16 | 1.000 | 0.194 | 1.33 |

Same pattern on all tested cells. L2 ratio exactly `1` (to float noise) =
Parseval orthogonality of distinct dilates, or near-orthogonality under the
Haar average.

---

## 2. What this buys for Conj:SA

Standard amp logic: positivity / Fejér on the dilated second moment yields

```text
max|P|²  ≪  L^{-1} · (amplified 2nd moment) + dual error.
```

With `𝔼|A|² ≍ L n` and a pointwise bound `max|A|≪√(L n log(p²))` one recovers
at best `max|P|≪√(n log p)` — **the empirical EV scale, not log-removal**.
To beat the log one needs either:

- structured weights `c_k` (Iwaniec–Sarnak amplifier, not flat Fejér), or
- a dual estimate that saves on the amplified off-diagonal, or
- AFE / van der Corput input (menu §3) feeding the amp.

So §2 is **alive** after correcting the symmetry group, but flat `F_p^*`
amplification alone does not remove the log. Path (A) remains “Conj up to
1-log” unless the dual/amp weights improve.

---

## 3. Distinction from banked “amplification CLOSED”

`CAMPAIGN_STATE_AND_NEWMATH_INTUITION.md` closes amplification for the
**sheaf / Gauss-pair / Lemma X** Fejér identity (off-diagonal = the large
sieve object). That is a different family. Here the object is the
**restricted theta** `P` on `μ_n`; the usable Hecke-like action is
`F_p^*`-dilation / coset sums, not the closed sheaf amplifier.

---

## 4. Next

1. Replace flat weights by an Iwaniec–Sarnak amp on `λ∈F_p^*` (or on
   `(ℤ/p)^*` via Dirichlet polynomials) and remeasure `max|A|`.
2. Exact identity for `𝔼|A|²` / off-diagonal as a character sum — prove
   ratio`=1`.
3. Parallel: menu §3 AFE for the dual piece.
4. Accept 1-log and combine with Part I interpolation if prize allows
   `Rk3≪n³ log n`.

Status: **μ_n amp dead; `F_p^*` amp live and L2-orthogonal; log-removal
still needs better weights/dual [OPEN].**
