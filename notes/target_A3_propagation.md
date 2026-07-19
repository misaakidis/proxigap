# Target A3 / B3: propagation \(k=w+1\to\) all \(k\) (\(w=2\))

*2026-07-19. Conditional step on the Boneh←(G) path (`boneh_to_gram.md`).
Parent plan: `plan_V.md` A3. Attack note: `prove_A3_pert.md`.*

---

## Statement

Assume seed control
\[
R_3=(1+o(1))\bigl(D_3+N_3\bigr)
\]
along \(s\sim\sqrt p\) (full B2 / B2\(_{\mathrm{assemble}}\)).

> **Target (A3 / B3, \(w=2\)).** Then for every \(k\le(\log p)^{O(1)}\),
> \[
> R_k\;\le\;
> \mathrm{poly}(k)\,(D_k+N_k),
> \]
> and ideally \(R_k=(1+o(1))(D_k+N_k)\).

Together with B2_assemble, this is target B4 (`target_B4_vinogradov_w2.md`).

**(G) is proved** (`theorem_G_tame.md`). **B2_weak** (\(d\le p^{1/4-\varepsilon}\))
is proved. **Prize seed** still needs B2_assemble before A3 can fire at
\(d\sim\sqrt p\).

## Upstream: B2 status (do not skip)

| claim | status |
|---|---|
| each non-paired \(\lvert F_3\rvert\ll p^{5/2}\) | **[THM]** G_tame |
| B2\(_{\mathrm{weak}}\) (\(d\le p^{1/4-\varepsilon}\)) | **[THM]** `prove_A3_pert.md` |
| B2\(_{\mathrm{assemble}}\) (coherent \(\sum F_3\) at \(d\sim\sqrt p\)) | **[OPEN]** — blocks prize A3 |

Triangle inequality loses a factor \(d^2/\sqrt p\); prize needs phase /
operator-norm cancellation among non-paired classes.

## Two mechanisms for A3 proper (either suffices)

### A3-mono (Deligne / equidistribution)

If the joint law of the twist family is governed by a fixed compact monodromy
group whose moments match the complex Gaussian through order \(4\) (\(M_4\to 2\)
elementary), Larsen-type equidistribution upgrades **all** moments at once —
and typically proves B2_assemble for free (`monodromy_w2_problem.md`).

**Blocker:** \(P=\frac1d\sum_j T_j\) with \(T_0\) abelian — need a **joint**
Larsen alternative (A1), not a single-sheaf monodromy.

### A3-pert (tilted assembler)

Plan P11: if \(\eta(p)=\lvert R_3-(D_3+N_3)\rvert/(D_3+N_3)\to 0\), a tilted
Halász / moment-comparison assembler lifts poly-bounded \(R_3\) to
poly-bounded \(R_k\). Empirics: `experiments/b4_moment_ratio.py`
(\(\eta:0.19\to 0.04\) as \(p:73\to 577\)).

**Needed:** (i) B2_assemble so \(\eta\to 0\) at prize \(d\); (ii) a written
comparison lemma for the \(w=2\) subgroup sum \(P\).

## What A3 is *not*

- Not uniformity in \(w\) (that is A4 / prize).
- Not MCA / \(N_t\) (that is B5 after B4).
- Not a substitute for B2_assemble at \(d\sim\sqrt p\).

## Status

| item | status |
|---|---|
| A3 stated | this note |
| B2_assemble | **[OPEN]** = seed Vinogradov (`prove_B2_assemble.md`); Door A from G_tame **[REFUTED]** |
| B2_MM (\(R_3\ll s^{4-1/9}\)) | **[THM]** `prove_B2_assemble.md` |
| A3-mono / MM upgrade / poly-slack pert | **[OPEN]** live doors |
| A3-mono | open — joint Larsen |
| A3-pert | open — needs \(\eta\to 0\) at prize \(d\) + comparison lemma |
| Empiric \(R_k/(D_k+N_k)\), \(\eta(p)\) | `experiments/b4_moment_ratio.py` |
