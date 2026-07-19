# Target B5 / Gap B: from Vinogradov moments to \(\lvert\Lambda\rvert\) or \(N_t\)

*2026-07-19. The missing coding lemma on the Boneh←(G) path after B4.
Parents: `boneh_to_gram.md`, `prize_face_hamming_agreements.md` §4 Gap B,
`primer_approach_680.md`. Not proved — shape of the lemma only.*

---

## What B4 gives (analytic)

Under (G)+A3, for \(w=2\) and \(s\sim\sqrt p\),
\[
R_k=(1+o(1))\bigl(D_k+N_k\bigr):
\]
the number of \(\mu_s\)-solutions to the quadratic power-sum system of length
\(k\) is diagonal + annealed — **no excess coincidences**.

## What the prize needs (coding)

Either:

- an upper bound on \(\lvert\Lambda(\mathrm{RS}[\mathbb F,\mathcal L,k],\delta)\rvert\) in the
  Johnson–capacity window for smooth \(\mathcal L\), or
- an upper bound on the sporadic cluster count \(N_t\) on non-degenerate lines
  (`primer_approach_680.md`), which with nearby \(\lvert\Lambda\rvert\) yields line
  decoding and then MCA (B0–B1).

Gap B (`prize_face_hamming_agreements.md`): **no packaged theorem** turns
subgroup Vinogradov / fiber control into those bounds.

## Target lemma (shape)

> **(B5).** Assume B4 for \(w=2\) (and, later, its \(w\)-uniform upgrade). Let
> \(\mathcal L\) be a smooth domain containing a subgroup \(\mu_s\) at the
> operative scale. Then in the band
> \(\delta\in\bigl(J(\delta_{\min}),\,\delta_{\min}-\Omega(1/\log n)\bigr)\),
> \[
> \lvert\Lambda(\mathcal C,\delta)\rvert
> \;\le\;
> \mathrm{poly}(n)\cdot A_{\mathrm{annealed}}(\delta)
> \]
> and/or
> \[
> N_t
> \;\le\;
> \mathrm{poly}(n)\cdot\max_B A_B(t),
> \]
> with the annealed benchmarks of `primer_approach_680.md` / BCHKS.

The precise constants and whether the hypothesis is B4 alone or B4 +
coset-reduction-completeness (prize-face Lemma A) are part of the work.

## Why this is not automatic

1. **\(R_k\) counts power-sum coincidences**, while \(\lvert\Lambda\rvert\) counts
   Hamming agreements of a received word with deg\(<k\) polynomials
   (PF.1: roots of \(f-p\)). The dictionary needs a reduction that extremal
   lists are coset-/subgroup-structured (reduction completeness — **[OPEN]**).
2. **\(N_t\) is about lines in \(\mathbb F^n\)**, not about \(\xi\in\mathbb F_p^2\).
   Connecting Vinogradov on \(\mu_s\) to ratio-word level sets on \(\mathcal L\) is a
   separate geometric lemma.
3. **Scale mismatch:** B4 is stated at \(s\sim\sqrt p\); STARK admissibility often
   wants \(s\sim\log p\). Extending B4 downward in \(s\) (easier analytically) or
   lifting coding lemmas upward is an explicit obligation.

## Minimal useful special case (mini-B5)

Even short of full B5, a lemma of the form

> If every \(w=2\) power-sum fiber on \(\mu_s^{t}\) has size \(\le D+N\), then every
> coset-cluster list at radius \(1-t/n\) has size \(\le F(D,N,s)\)

would close the KKH-shaped **upper** bound direction for coset lists (Gap B
restricted to coset-structured received words). That is the smallest coding
payload that makes proving (G) prize-relevant rather than only number-theoretic.

**Link to existing PF.2.** Prize-face Lemma PF.2 already gives the *lower*
bound direction: large fibers of elementary-symmetric maps on \(\mu_s\) produce
large coset lists. Newton–Girard converts power-sum control (B4) into
elementary-symmetric fiber control for \(t\) in the range where the Newton map
is invertible. Mini-B5 is the **matching upper bound**: fiber \(\le D+N\) ⇒
list \(\le F(D,N)\). So the coding gap after B4 is literally “PF.2 with the
inequality reversed under a fiber-size hypothesis.”

## Status

| item | status |
|---|---|
| Gap B named | prize face §4 |
| B5 shape | this note |
| Coset-only special case (mini-B5) | **[OPEN]** — highest leverage; = reverse PF.2 |
| Full \(N_t\) form | **[OPEN]** — Track A in `Nt_attack.md` |
| Reduction completeness (extremal = coset) | **[OPEN]** |

**Do not claim:** B4 ⇒ MCA. Claim at most: B4 ⇒ mini-B5 ⇒ list control on
coset clusters ⇒ (with GCXK) MCA with √-loss, or (with B0–B1) MCA if \(N_t\)
is controlled.

## Next concrete step on B5

Write mini-B5 as a formal lemma with hypotheses copied from PF.2 (same
\(n=ms\), \(\psi(x)=x^m\), radius \(1-r/s\)) and a fiber bound supplied by B4 via
Newton identities — then prove or find the obstruction. File when stated
tightly: `notes/mini_B5_reverse_PF2.md` (not yet).
