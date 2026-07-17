# Archimedean cancellation mid-flight (Lemma A.5.3.9)

**Date.** 2026-07-17.  
**Verdict.** Target \(\|\lambda(u)\|_2=O((|k|+1)\mathrm{polylog}\,s)\) is **obstructed empirically** (and for all nontrivial Bass words structurally).  
**Scripts.** `verify_archimedean_cancel.py` (exact associate path \(s\le32\) done; \(s=64\) census slow — same conclusion already forced by Bass column norms).  
**Context.** Continues `multiplace_obstruction.md` (S1 dead). Parent redirected primary effort to prize-face Hamming agreements (`prize_face_hamming_agreements.md`); this note freezes the cancellation finding as an A.5.3\*\* input.

---

## Goal tested

For resonance units \(u=\alpha'/(\pi^k\sigma_t\alpha)\),
\[
\|\lambda(u)\|_2
=\|\lambda(\alpha')-k\lambda(\pi)-\lambda(\sigma_t\alpha)\|_2
\stackrel{?}{=}
O\bigl((|k|+1)\mathrm{polylog}\,s\bigr).
\]
By identity, \(\lambda(u)_w=\log|u|_w\) at every place.

---

## Numerics [FACT-C]

Exact resonances (`Ring.associate_twist`) at \(s=16,32\):

| \(s\) | \(n\) | med \(\|\lambda(u)\|_2\) | max \(\|\lambda(u)\|_2\) | med cancel ratio | max \(\|\lambda\|_2/((|k|+1)\log s)\) | max \(\|c\|_\infty\) |
|---:|---:|---:|---:|---:|---:|---:|
| 16 | 18 | 2.35 | 3.82 | 0.53 | 0.68 | 1 |
| 32 | 69 | 3.94 | 14.55 | 0.64 | 1.06 | 2 |

- Cancel ratio \(\|\lambda(u)\|_2/(\|\lambda(\alpha')\|_2+\|k\lambda(\pi)\|_2+\|\lambda(\sigma_t\alpha)\|_2)\) stays **\(\Theta(1)\)** (median \(\sim0.5\)–\(0.6\)) — no dramatic \(\ell^2\) cancellation among the three profiles.
- At fixed \(|k|=0\): med \(\|\lambda(u)\|_2\) equals the median **Bass column** norm (\(1.88\) at \(s=16\), \(3.15\) at \(s=32\)).

---

## Structural kill [DERIV + FACT-C]

Bass matrix columns (circular units \(\eta_a\)):

| \(s\) | min \(\|\mathrm{col}\|_2\) | med | max | max\(/\!\sqrt{s}\) |
|---:|---:|---:|---:|---:|
| 16 | 1.88 | 1.88 | 2.35 | 0.59 |
| 32 | 2.84 | 3.16 | 3.80 | 0.67 |
| 64 | 4.10 | 4.81 | 5.77 | 0.72 |
| 128 | 5.86 | 6.89 | 8.47 | 0.75 |
| 256 | 8.33 | 9.98 | 12.24 | 0.77 |

So every nontrivial Bass word with \(\|c\|_1\ge1\) has
\[
\|\lambda(u)\|_2=\|Mc\|_2=\Theta(\sqrt{s})
\]
(not polylog). Resonance units with \(\|c\|_\infty\le2\) (253 units, \(s\le64\)) inherit this bulk scale.

**Lemma A.5.3.9† (polylog-\(\|\lambda\|_2\) upgrade fails) [DERIV].**  
The implication “weight-4 resonance \(\Rightarrow\|\lambda(u)\|_2=O(\mathrm{polylog}\,s)\)” is false for the family of Bass generators themselves (hence for any resonance unit with a nontrivial Bass factor). Triangle inequality on \(\lambda(\alpha')-k\lambda(\pi)-\lambda(\sigma_t\alpha)\) is essentially sharp up to a constant factor in \(\ell^2\).

---

## Reframed live gap

Lemma A.5.3.9’s useful form \(\|c\|_\infty\le\|\lambda(u)\|_2/c_1\) cannot yield polylog Bass boxes via a polylog-\(\|\lambda\|_2\) hypothesis, because that hypothesis is false. Remaining routes to \(\|c\|_\infty=O(1)\):

- direct / 2-adic control of Bass coordinates of weight-4 ratios (S2 done properly);
- sparse support of \(c\) with a **normalized** embedding bound (e.g. \(\|\lambda\|_2/\sqrt{s}=O(1)\), already true for \(\|c\|_1=O(1)\), but does not improve A.5.3.8’s \(\sqrt{s}\) without new input).

Empirics \(\|c\|_\infty\le2\) remain the strongest positive signal; they are not explained by archimedean \(\ell^2\) cancellation.

---

## Next (if resuming this track)

Prove \(\|c\|_\infty=O(1)\) by Coleman/2-adic logarithm in Bass coordinates, or produce a family of resonances with \(\|c\|_\infty\to\infty\) (would kill the census scaling hope).
