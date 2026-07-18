# Session direction (updated 2026-07-18 — post T1–T5)

**OPERATIVE ROADMAP: [descent_certificate_roadmap.md](descent_certificate_roadmap.md).**
**KERNEL FORM: [core_object.md](core_object.md) + [s_census_pricing.md](s_census_pricing.md).**

*One page. Read by all tracks working in this worktree. Falsifiable
milestones only.*

## North star

**Prove an almost-all-fiber-words S-bound** (s_census_pricing §7): for a
random quotient disorder \(f\), all but an explicit \(o(1)\) fraction of
fiber words \(r=f(x^t)\) satisfy
\[
\#\{(q_0,q_1):\,S\ge g+2\text{ against }r\}\le\text{per-rung budget},
\]
via moments \(\mathbb E_f[T],\,\mathbb E_f[T^2]\) (intra-cell: rs-mca
quotient locators; inter-cell / pair coincidences: §A.5.3 resonance).
This is the tractable weakening after the no-go for word-independent
annealed pricing at deployed shape.

## Completed (do not reopen)

- T1–T5 descent stack: transition-edge collapse; Rung Theorem; Λ₁₄(128,5)=0
  exhaustive; CA/line merge variants; experimental Curve packet.
- Kernel-equivalence lemma (S-form is the minimal usable kernel).
- Polynomial-class S-ceiling true but **dominated by trivial degree** —
  retracted as a deployed product; fiber class remains the contentful one.
- Lit polarity deep-read (Zhu–Wan / GPP / 858): no transferable max-fiber
  theorem in the prize regime.

## Priority stack

1. **Primary — price \(\mathbb E[T]\sim 96/p+4384/p^{2}\).**
   §16 dictionary + §17 weight-matching lemma CLOSED: fiber-codim\(=1\)
   iff \(\langle v_{\mathrm{om}}|_\Sigma,W\rangle=0\) with
   \(v_{\mathrm{om}}=y\wedge y^{3}\) on the three full cells. Next: stratified
   rates \(1/p\) and \(1/p^{2}\) with Weil error; concentration already
   improves with \(p\) (`frac0`→0.95 at 641).
2. **Background:** cheaper Curve certificates (analytic emptiness) —
   exhaustive \(C(n/2,5)\) is polynomial in \(n\) (T3 wall-clock FAIL);
   not blocking the almost-all-\(f\) theorem.
3. **Lean:** formalize Rung Theorem / kernel-equivalence only after the
   paper-level almost-all-\(f\) statement freezes. ListToMCA builds; keep
   as MCA dual, not the north star. `Proxigap/Rung.lean` already has
   `rung_agr` (0 `sorry`).
4. **Submission:** §A.5.3 frozen; Link A / descent evidence enter as
   top-level only after the corrected \(N_1/p\) pricing lands.
## Standing discipline

- Predict-then-run; contradictions are headlines.
- Every claim tagged; every computation a `notes/verify_*.py`.
- One commit per completed step, verdict-first messages.
- Parallel sessions: `git add` own files only.

## Kill / pivot

- If \(\mathbb E_f[T]\) at toys stays \(\gg1\) with no concentration →
  pivot to characterizing the exceptional \(f\) set explicitly (unsafe
  witnesses), not grinding larger \(n\).
- If s=128 census falsifies a genuine Poisson accident → outranks;
  reopen accident channel.
- Do not claim word-independent class-staircase at deployed shape
  (no-go lemma).
