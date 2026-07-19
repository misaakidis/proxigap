# Mini-B5: reverse PF.2 (coset list upper bound from fiber size)

*2026-07-19. Smallest coding payload after B4 on the Boneh←(G) path.
Companion: `target_B5_gapB.md`, PF.2 in `prize_face_hamming_agreements.md` §5.2.
Status: **stated; not proved.***

---

## Setup (same as PF.2)

Let \(n=ms\), \(\mathcal L\) smooth with \(\psi(x)=x^m\) mapping \(\mathcal L\) onto a
subgroup \(G=\mu_s\subset\mathbb F^\times\), and rate band \((r-2)m<k\le(r-1)m\).
For \(T\subset G\) with \(\lvert T\rvert=r\), the vanishing construction of PF.2
produces a codeword \(c_T\) at distance \(1-r/s\) from a fixed center whenever
the elementary-symmetric data of \(T\) match a fixed \(\alpha\). Distinct \(T\) in
the same fiber give distinct codewords, hence
\[
\lvert\Lambda(\mathcal C,1-r/s)\rvert
\;\ge\;
\max_\alpha\,\lvert\mathrm{fiber}_\alpha\rvert.
\]

## Target (upper bound twin)

Let \(\mathrm{Pow}_w\) be the map sending an ordered \(r\)-tuple in \(G^r\) to its
first \(w\) power sums (for the Vinogradov face \(w=2\): \((\sum a_i,\sum a_i^2)\)).
Newton–Girard identifies fibers of elementary-symmetric maps with fibers of
\(\mathrm{Pow}_w\) in the range where the Newton map is bijective on the
relevant strata.

> **Mini-B5.** Suppose every fiber of \(\mathrm{Pow}_w:G^r\to\mathbb F^w\) has
> cardinality at most \(F\) (after removing the diagonal/multiset-coincidence
> locus already counted by \(D\)). Then
> \[
> \lvert\Lambda(\mathcal C,1-r/s)\rvert
> \;\le\;
> C(r)\,F
> \]
> for an absolute combinatorial \(C(r)\) (orbit sizes under permuting \(T\)).

**Input from B4.** The hypothesis “fiber \(\le F\)” with
\(F\asymp D+N\) is the content of subgroup Vinogradov / (V) at moment order
related to \(r\) — for \(w=2\), supplied by B4 once \(r\) is in range.

**Output for Boneh.** An upper bound on coset-structured lists at radius
\(1-r/s\). Still short of arbitrary received words (needs reduction
completeness) and short of \(N_t\), but enough to make (G)→B4 prize-facing on
the KKH coset locus.

## What must be checked before calling this a theorem

1. Newton–Girard range: for which \((w,r)\) power-sum fibers control
   elementary-symmetric fibers used in PF.2 (exact, not heuristic).
2. Ordered vs unordered: \(R_k\) counts ordered tuples; lists index unordered
   subsets — factor \(r!\) / stabilizer carefully into \(C(r)\).
3. Diagonal removal: \(D\)-locus already produces the Lam–Leung / pairing floor;
   mini-B5 bounds only the **gas** part of the fiber (excess over condensate).
4. Field vs prime: PF.2 is written over general \(\mathbb F\); B4 is prime-field
   \(\mu_s\subset\mathbb F_p\). Restrict or extend.

## Status

**Stated.** Proof = (1)–(4) bookkeeping + cite B4 for \(F\). Obstruction, if
any, will surface in (1) or (3).
