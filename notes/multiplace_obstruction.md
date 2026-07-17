# Multi-place Bass-box obstruction (Lemma A.5.3.9)

**Date.** 2026-07-17.  
**Verdict.** Strategy S1 as stated is **obstructed**; S2/S3 not closed. No polylog \(\|c\|_\infty\) theorem.  
**Scripts.** `verify_small_places.py`, `verify_multiplace.py`, `verify_rigidity.py`, `verify_bass_coords.py`.

---

## Goal recalled

Prove \(\|c\|_\infty\ll\mathrm{polylog}\,s\) (ideally \(O(1)\)) for resonance units
\[
\alpha'=u\,\pi^k\sigma_t(\alpha),\qquad
u=\pm\zeta^j\prod_a\eta_a^{c_a},
\]
with non-forced weight-4 sums \(\alpha,\alpha'\). Equivalent gap (Lemma A.5.3.9): prove
\[
\|\lambda(u)\|_2=O\bigl((|k|+1)\mathrm{polylog}\,s\bigr).
\]

---

## S1 — Fourier / small-place shortcut [OBSTRUCTED]

### Claim tested

If only \(O(1)\) places have \(|\alpha|_w<s^{-\delta}\), then \(\|\lambda(\alpha)\|_2=O(\log s)\), killing the \(\sqrt{s}\) in A.5.3.8.

### Numerics [FACT-C, `verify_small_places.py`]

| \(s\) | places | \(\max\#\{|\alpha|<s^{-1}\}\) | \(\max\#\{|\alpha|<1\}\) | mean \(\|\lambda(\alpha)\|_2\) | mean\(/\!\sqrt{r}\) |
|---:|---:|---:|---:|---:|---:|
| 16 | 4 | 0 | 2 | 1.53 | 0.76 |
| 32 | 8 | 0 | 4 | 2.18 | 0.77 |
| 64 | 16 | 1 | 8 | 3.09 | 0.77 |
| 128 (sample) | 32 | 1 | 16 | 4.35 | ~0.77 |
| 256 (sample) | 64 | 1 | 32 | 6.17 | ~0.77 |

- Near-Myerson dips (\(|\alpha|<s^{-1}\) or \(<2f(4,s)\)): **\(O(1)\)** per orbit (max \(\le1\) at \(\delta=1\) through the range).
- Fixed-threshold dips (\(|\alpha|<c\) for \(c\in\{0.1,0.25,0.5,1\}\)): **\(\Theta(s)\)** (e.g. \(\max\#\{|\alpha|<1\}=s/8\) at \(s=16,32,64\)).
- \(\|\lambda(\alpha)\|_2\sim\Theta(\sqrt{s})\), ratio to \(\sqrt{r}\) stable \(\approx0.77\).

### Kill example [DERIV]

Take \(\alpha=4=(0,0,0,0)\) (non-forced). Then \(|\alpha|_w=4\) at **every** place, so
\[
\#\{w:|\alpha|_w<s^{-\delta}\}=0,
\qquad
\|\lambda(\alpha)\|_2=\sqrt{s/4}\,\log4=\Theta(\sqrt{s}).
\]
Zero small places, yet \(\ell^2\) is already the full bulk scale. (This \(\alpha\) is \(2\)-smooth / odd-part \(1\), so it is not itself an odd resonance; it falsifies only the **implication** “\(O(1)\) small places \(\Rightarrow\|\lambda\|_2=O(\log s)\)”.)

### Controlling quantity

The Myerson floor \(f(4,s)\asymp1/s^2\) constrains only the **worst** place (\(\|\lambda\|_\infty=O(\log s)\)). The \(\ell^2\) mass is carried by the **bulk** of places where \(|\alpha|_w=\Theta(1)\) and \(\log|\alpha|_w=\Theta(1)\). Norm bookkeeping alone gives only
\[
\#\{w:|\alpha|_w<s^{-1}\}\le O\Bigl(\frac{s}{\log s}\Bigr)
\]
(from \(|N|\ge1\) and \(|\alpha|\le4\) elsewhere) — far from \(O(1)\), and even a theorem \(O(1)\) would not yield \(\|\lambda\|_2=O(\log s)\).

### Fourier diagonalization does not bypass this

\(M=(\log|\eta_a|_w)\) is \(G\)-equivariant and diagonalizes over even characters with Gauss-sum/\(L(1,\chi)\)-type eigenvalues. Recovery \(\hat c(\chi)=\widehat{\lambda(u)}(\chi)/\mu(\chi)\) still needs
\[
\bigl|\widehat{\lambda(u)}(\chi)\bigr|\ll\mathrm{polylog}\,s
\]
uniformly in \(\chi\). Triangle inequality on \(\lambda(u)=\lambda(\alpha')-k\lambda(\pi)-\lambda(\sigma_t\alpha)\) only gives \(\|\lambda(u)\|_2=O((|k|+1)\sqrt{s}\log s)\) — each summand has bulk \(\Theta(\sqrt{s})\) profile (\(\lambda(\pi)_w=\log|2\sin(\pi w/s)|\) included). Character bounds from \(\|\lambda\|_\infty\) alone lose more factors of \(s\). **Cancellation among the three archimedean profiles is exactly the original gap**; Fourier rephrases it, does not create it.

---

## S2 — \(\pi\)-adic / 2-adic [NOT CLOSED; no win]

Reducing \(\alpha'=u\pi^k\sigma_t(\alpha)\) modulo \(\pi^m\) constrains \(u\bmod\pi^m\). Weight-4 sums have structured binomial expansions in \(\pi=1-\zeta\), and Bass generators satisfy \(\eta_a\equiv a\pmod\pi\). In principle the 2-adic logarithm of circular units could trap \(c\) in a small box.

**Obstruction to a quick win.** Empirics already show short Bass words (\(\|c\|_\infty\le2\)) with **huge** power-basis expansions (\(\sim10^{13}\) at the \(k=15\) resonance, \(s=64\)). So “sparse in \(\zeta\)-basis” is false for \(u\), while “sparse in Bass basis” is the desired conclusion — a \(\pi\)-adic argument must work **natively in circular units / Coleman–Stickelberger coordinates**, not in the power basis. No such effective bound was obtained here; S2 remains open as a method, not refuted.

---

## S3 — Interpolation [BLOCKED by S1]

Combining the A.5.3.8 polynomial box with an \(\ell^1\)/sparsity constraint would trap \(c\). The only sparsity inputs considered were S1 (failed to supply polylog \(\|\lambda\|_2\)) and S2 (not established). Without a new sparsity source, interpolation cannot beat \(\|c\|_2=O(\sqrt{s}\log s)\).

---

## What remains true

| Statement | Status |
|---|---|
| (M4) Myerson/Barber \(f(4,s)=4\sin^2(\pi/s)\) | [FACT-L] |
| \(\sigma_{\min}(M)\asymp\mathrm{const}\in[0.88,0.99]\) | [FACT-C]; [OPEN] absolute \(c_1>0\) |
| A.5.3.8: \(\|c\|_2\le\sqrt{s}\,(|k|+3)\log s/(2c_1)\) | [DERIV] |
| A.5.3.9: \(\|c\|_\infty\le\|\lambda(u)\|_2/c_1\); need \(\|\lambda(u)\|_2\) polylog | [DERIV] + [OPEN] |
| Empirics \(\|c\|_\infty\le2\) on 253 resonances \(s\le64\) | [FACT-C] |
| S1 small-place count \(O(1)\) at scale \(s^{-1}\) | [FACT-C] |
| S1 \(\Rightarrow\|\lambda(\alpha)\|_2=O(\log s)\) | **False** [DERIV + FACT-C] |

**Live gap (unchanged).** Prove archimedean cancellation
\[
\|\lambda(\alpha')-k\lambda(\pi)-\lambda(\sigma_t\alpha)\|_2=O((|k|+1)\mathrm{polylog}\,s)
\]
for resonant weight-4 pairs — or a 2-adic Bass-coordinate substitute (S2 done properly).

**Next step.** Either (a) exploit that both sides are 4-nomials in a single identity over \(\mathbb{Z}[\zeta]\) to get pointwise approximate matching of log-profiles beyond the \(\ell^\infty\) Myerson box, or (b) run an effective Coleman/2-adic log of circular units and bound the image of weight-4 ratios.
