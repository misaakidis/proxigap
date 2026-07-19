# From Boneh’s prize to theorem (G)

*2026-07-19. Bridge: MCA / list decoding on smooth RS (Boneh transcript,
ABF 2026/680) ↔ Gram matrix of twist tensors (`core_problem_gram.md`).
Honest about what is theorem, what is reduction, what is still missing.
Parents: `primer_approach_680.md`, `prize_face_hamming_agreements.md`,
`primer_monodromy_mellin_V.md`.*

---

## 1. What Boneh asks (prize face)

For Reed–Solomon on a **smooth** evaluation domain \(\mathcal L\) (2-power
subgroup / coset):

| Challenge | Ask |
|---|---|
| **MCA** | Largest δ with \(\varepsilon_{\mathrm{mca}}(\mathcal C,\delta)\) negligible |
| **List** | Largest δ with \(\lvert\Lambda(\mathcal C,\delta)\rvert\le\varepsilon\cdot q\) |

Known: both well-behaved up to the **Johnson** radius; MCA fails near capacity;
smooth plain RS is open **between** Johnson and capacity. That interval is the
prize. (Boneh: line decoding ⇒ MCA for free; coding theorists prove line
decoding; the hard part is the radius.)

## 2. Two routes in this repo (do not conflate)

```
                    Boneh prize face
                    MCA / |Λ| above Johnson
                           │
           ┌───────────────┴───────────────┐
           ▼                               ▼
    Route N_t (680)                  Route (V) / Vinogradov
    primer_approach_680              monodromy / (G)
           │                               │
    N_t + nearby |Λ|                 moments R_k of P on μ_s
    ⇒ line decoding                  = power-sum coincidences
    ⇒ MCA (Thm 4.22)                 on the moment curve
           │                               │
    Track A/B in Nt_attack           seed (G) at w=2, k=3
    + two-fluid / A.5.3**            then A3, then w↑
```

| Route | Native object | What (G) is |
|---|---|---|
| \(N_t\) | sporadic codewords on a line in \(\mathbb F^n\) | **not** (G); combinatorial / FRI |
| (V) | \(R_k=p^{-w}\sum_\xi\lvert P(\xi)\rvert^{2k}\) for \(P=\sum_{a\in\mu_s}\psi(\sum_j\xi_j a^j)\) | **(G) is the seed** of this route |

Both aim at the same Boneh window. Route \(N_t\) is the direct MCA packaging.
Route (V) is the classical analytic engine: control accidental solutions of
\[
\sum_{i=1}^k a_i^{j}=\sum_{i=1}^k b_i^{j},\qquad j=1,\ldots,w,\quad a_i,b_i\in\mu_s,
\]
which is exactly what \(R_k\) expands to. Excess solutions ⇒ excess lists /
structured clusters on smooth domains; \(D_k+N_k\) control ⇒ no excess.

**There is no formula** \(E^+(\mu_s)\mapsto\lvert\Lambda\rvert\) and no formula
\((G)\mapsto\varepsilon_{\mathrm{mca}}\) as a single citation
(`prize_face_hamming_agreements.md` §4). The bridge is a **chain of lemmas**,
not a dictionary entry.

## 3. Where (G) sits on the (V) route

\[
\begin{align*}
\text{(G)}
&\;\Longleftrightarrow\;
\text{(V) at }w=2,\;k=3\text{ (dense)}\\
&\;\xrightarrow{\text{A3}}\;
\text{(V) at }w=2\text{ (all }k\text{)}\\
&\;\xrightarrow{w\uparrow}\;
\text{(V) in the prize range }w=\Theta(s),\;s\sim\sqrt p\text{ or STARK scales}\\
&\;\Longrightarrow\;
\text{subgroup Vinogradov / no excess power-sum coincidences}\\
&\;\Longrightarrow\;
\text{input to list / }N_t\text{ upper bounds on smooth }\mathcal L
\quad\text{[Gap B — still open as a packaged theorem].}
\end{align*}
\]

Why the seed is \(w=2\), \(k=3\): for \(k\le w\) the system is diagonal by
Newton–Girard (no analysis). First place cancellation can fail is
\(k=w+1\). Template \(w=2\) ⇒ triple twist tensors \(T_J\) and theorem (G)
(`core_problem_gram.md`).

## 4. Meaning for the Boneh transcript (one paragraph)

Boneh wants MCA/list size past Johnson for smooth RS so FRI/BaseFold-style
extractors need fewer queries. That is a statement about **lines of words**
and **Hamming agreements**. Conjecture (G) is the smallest nontrivial
**cancellation lemma** on the subgroup/moment-curve side of the same story:
if the twist tensors \(\{T_J\}\) are nearly orthonormal uniformly in the twist
order \(d\), the first cohomological moment of the \(w=2\) subgroup sum has no
excess — the analytic seed for a Vinogradov bound that prize-face reductions
want as input. It does **not** replace line decoding, MCA definitions, or the
\(N_t\) count; it supplies the number-theoretic fuel those reductions lack
above Johnson on structured domains.

## 5. Theorem schema (what “proceeding” means)

Record obligations in prize language:

| ID | Statement | Status |
|---|---|---|
| **B0** | Line decoding \((a,b=n+1)\) ⇒ \(\varepsilon_{\mathrm{mca}}\le a/q\) | **[THM]** Boneh / 680 Thm 4.22 |
| **B1** | \(N_t+\lvert\Lambda\rvert\) ⇒ line decoding above Johnson | **[THM]** bridging lemma |
| **B2** | seed \(R_3\) at \(w=2\) | **[PARTIAL]** B2_weak + B2_MM [THM]; sharp B2_assemble [OPEN] = Vinogradov (Door A from G_tame [REFUTED]) |
| **B3** | (V) at seed ⇒ (V) all \(k\) for fixed \(w=2\) | **[OPEN]** A3 |
| **B4** | (V) for \(w=2\) ⇒ Vinogradov mean value on \(\mu_s\) at \(s\sim\sqrt p\) (ordered energies) | **[OPEN]** packaging; Mudgal–Mansfield partial — needs B2_assemble + A3 |
| **B5** | Subgroup Vinogradov / fiber control ⇒ \(\lvert\Lambda\rvert\) or \(N_t\) bound in the Johnson–capacity window | **[OPEN]** = Gap B of prize face |
| **B6** | Lift \(\lvert\Lambda\rvert\) ⇒ MCA without fatal √-loss (or accept GCXK loss) | **[OPEN]** / **[FACT-L]** with √-loss |

**Proceeding in this direction** = push **B2_assemble → A3 → B4 → B5** —
not more \(d=4\) specializations, not outreach.

## 6. Next load-bearing lemma (immediate)

**(G) is proved** (`theorem_G_tame.md`). Triangle inequality upgrades (G) to
\(R_3\) only for \(d\le p^{1/4-\varepsilon}\) (B2\(_{\mathrm{weak}}\)). Prize seed
needs **B2_assemble** (coherent sum of non-paired \(F_3\)); then **A3** lifts
to all \(k\). Details: [`prove_A3_pert.md`](prove_A3_pert.md).

> **Lemma (target B4).** Assume B2_assemble and A3 for \(w=2\). Then for
> \(s\mid(p-1)\) with \(s\sim\sqrt p\),
> \[
> R_k
> \;=\;
> (1+o(1))\bigl(D_k+N_k\bigr)
> \qquad\text{for all }k\le\mathrm{poly}(\log p).
> \]

Precise packaging: [`target_B4_vinogradov_w2.md`](target_B4_vinogradov_w2.md).
A3: [`target_A3_propagation.md`](target_A3_propagation.md).
B5 / mini-B5: [`target_B5_gapB.md`](target_B5_gapB.md),
[`mini_B5_reverse_PF2.md`](mini_B5_reverse_PF2.md).
**B5** turns the Vinogradov count into \(\lvert\Lambda\rvert\) or \(N_t\).

## 7. What not to do on this path

- Prove more fixed-\(d\) Gram entries and call the prize closer — specializations
  of (G), not B4–B5.
- Conflate two-fluid \(E^+(\mu_s)\) (gas/condensate of *additive* 4-sums) with
  (G) (Mellin Gram of *twist tensors*) — related program, different object.
- Claim MCA from (G) in one step — violates §2 honesty.

## 8. Pointers

| Need | File |
|---|---|
| (G) itself | `core_problem_gram.md` · `theorem_G_tame.md` |
| B2 / A3 assembly | `prove_A3_pert.md` |
| Boneh vocabulary | `boneh_transcript.md`; ABF 2026/680 |
| MCA → \(N_t\) | `primer_approach_680.md` |
| Prize-face gaps A/B | `prize_face_hamming_agreements.md` |
| (V) vocabulary | `primer_monodromy_mellin_V.md` |
| Assembly = (G) | `moment_assembly_w2.md` |
