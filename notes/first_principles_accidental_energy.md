# Accidental energy from first principles

*Teaching derivation of the combinatorial core of the Proximity Prize arithmetic program.*  
Status tags: `[FACT-C]` computation, `[FACT-L]` literature, `[DERIV]` derived here, `[CONJ]` conjecture, `[OPEN]` open, `[THEOREM]` claimed proved in the submission draft.  
Lean spine: `Proxigap/EnergyIdentity.lean` (builds; **0 `sorry`**). Full statements and averages: `submission_stark_prime_admissibility.md` §A.

---

## 0. What this note is for

Reed–Solomon codes on FFT-friendly domains evaluate polynomials on a **small multiplicative subgroup** \(\mu_s\subset\mathbb{F}_p^*\). That subgroup has rigid additive structure: some sum-to-zero relations are forced by cyclotomic algebra for every prime; others appear only for special \(p\).

This note derives, step by step:

1. the **exact energy identity** that splits forced relations from accidents (mechanized in Lean);
2. the **two-fluid** picture (condensate + gas);
3. what is **proved on average** vs what remains open for the sharp rate \(s^4/p\).

It does **not** claim a determination of the prize radius \(\delta^*\), full MCA soundness, or a proof of KKH. Those sit in the literature / open funnel (§8).

---

## 1. Setup: field, subgroup, roots of unity

Fix a prime \(p\) and an integer \(s=2^v\ge 4\) with
\[
p\equiv 1\pmod s.
\]
Then \(\mathbb{F}_p^*\) is cyclic of order \(p-1\), so it contains a unique cyclic subgroup of order \(s\):
\[
\mu_s \;=\; \{\,1,\omega,\omega^2,\ldots,\omega^{s-1}\,\}\subset\mathbb{F}_p^*,
\]
where \(\omega^s=1\) and no smaller positive exponent works. [FACT-L]

Because \(s\) is even, \(-1=\omega^{s/2}\in\mu_s\). In particular \(\mathrm{char}\,\mathbb{F}_p\neq 2\) (automatic for odd \(p\)), so \(1\neq -1\).

**Lean mirror.** The structure `EnergyDomain G` axiomatizes exactly what we need of \(G=\mu_s\) as a finite subset of a field: \(0\notin G\), closed under multiplication and inversion, \(-1\in G\), and \(1\neq -1\). [FACT-C]

---

## 2. Additive energy and vanishing 4-sums

### 2.1 Ordered additive energy

For a finite set \(G\subset F\) in a field \(F\), the **ordered additive energy** is
\[
E^+(G)
\;:=\;
\#\bigl\{\,(x,y,z,w)\in G^4 : x+y=z+w\,\bigr\}.
\]
[FACT-L / standard]

Every diagonal tuple \((x,y,x,y)\) contributes, so \(E^+(G)\ge |G|^2\). For subgroups containing \(-1\) there is a much larger forced floor (§3–4).

**Lean:** `additiveEnergy G`.

### 2.2 Projective vanishing 4-sets

A **nondegenerate vanishing 4-set** in \(G\) is a 4-element subset \(S\subset G\) with
\[
\sum_{x\in S}x = 0
\quad\text{and}\quad
x+y\neq 0\text{ for all }x,y\in S
\]
(no antipodal pair inside \(S\)). Scaling by \(G\) (multiply every element by a fixed \(g\in G\)) preserves both conditions. After normalizing so that \(1\in S\), each free orbit contributes four normalized sets, so one defines the **projective count**
\[
V_4(G)
\;:=\;
\frac{\#\{\text{normalized nondegenerate vanishing 4-sets}\}}{4}.
\]

**Lean:** `nondegVanishing4`, `nondegVanishing4Normalized`, `V₄`.

### 2.3 Normalized pairs and \(T\), \(T_{\mathrm{acc}}\)

Quotient the equation \(x+y=z+w\) by scaling so the first coordinate is \(1\). Non-antipodal solutions are encoded by pairs \((u,v)\in (G\setminus\{-1\})^2\) with
\[
\frac{1+u}{1+v}\in G.
\]
Write \(T(G)\) for the number of such pairs, and split into **trivial** (diagonal \(u=v\), or inversion \(v=u^{-1}\)) vs **accidental**:
\[
T = T_{\mathrm{triv}} + T_{\mathrm{acc}}.
\]

**Lean:** `normalizedPairs`, `T`, `trivialNormalizedPairs`, `accidentalNormalizedPairs`, `Tacc`.

The always-integer excess energy (preferred over \(V_4\) when stabilizers are atypical) is
\[
T_{\mathrm{acc}}^{\mathrm{(energy)}}(G)
\;:=\;
E^+(G) - \bigl(3s^2-3s\bigr),
\qquad s=|G|.
\]
**Lean:** `TaccEnergy` (same quantity); submission §A.1 writes \(T_{\mathrm{acc}}(\mu_s,p):=E^+-(3s^2-3s)\).

---

## 3. Forced structure vs accidents

### 3.1 Antipodal pairs (always present)

For every \(\zeta\in\mu_s\),
\[
\zeta + (-\zeta) = 0,\qquad -\zeta=\zeta^{s/2}\in\mu_s.
\]
So antipodal cancellations are **algebraically forced** in every field of odd characteristic. Unions of two distinct antipodal pairs give vanishing 4-sums that exist for every \(p\). [FACT-L]

### 3.2 Lam–Leung condensate [FACT-L]

Over \(\mathbb{C}\), for \(s\) a 2-power, the only vanishing sums of \(s\)-th roots of unity are antipodal pairings (Lam–Leung). Translating to ordered energy of \(\mu_s\) as a set of complex roots of unity, one gets the **forced floor**
\[
E^+_{\mathrm{forced}} = 3s^2 - 3s
\]
with **no** excess: \(V_4=0\) over \(\mathbb{C}\). [FACT-L; also verified numerically for small \(s\) in §A.2 tool checks]

These relations reduce modulo every prime \(p\equiv 1\pmod s\). Call them the **condensate**: rigid, \(p\)-independent, present in every \(\mathbb{F}_p\).

### 3.3 Accidents / gas

Any other solution of \(x+y=z+w\) in \(\mu_s^4\), or any nondegenerate vanishing 4-set that is not antipodal, can hold in \(\mathbb{F}_p\) without holding over \(\mathbb{C}\). Such solutions are **modular accidents**: they depend on \(p\). Call them the **gas**.

**Heuristic scale.** If \(\mu_s^4\) behaved like random \(s^4\) samples in \(\mathbb{F}_p\), the expected number of solutions to a nontrivial linear equation would be \(\sim s^4/p\). After removing the condensate and accounting for the \(24s\) orbit factor in the energy identity below, this suggests
\[
\mathbb{E}_p\bigl[T_{\mathrm{acc}}(\mu_s,p)\bigr]
\;\sim\;
\frac{s^4}{p},
\qquad
\mathbb{E}_p[V_4]
\;\sim\;
\frac{s^3}{24p}.
\]
[CONJ — ensemble-anchored; see §5–7]

---

## 4. Exact energy identity (Lean spine)

Throughout, let \(G\subset F\) satisfy `EnergyDomain`, and write \(s=|G|\).

### 4.1 Trivial pairs: \(|T_{\mathrm{triv}}|=2s-3\)

The trivial normalized pairs are exactly the diagonal \(\{(u,u):u\neq -1\}\) and the inversion pairs \(\{(u,u^{-1}):u\neq -1\}\), which intersect only at \((1,1)\). Hence
\[
|T_{\mathrm{triv}}|
=
(s-1)+(s-1)-1
=
2s-3.
\]
**Lean theorem:** `card_trivialNormalizedPairs`.  
Unconditional split: `T_eq_triv_add_acc` (\(T=T_{\mathrm{triv}}+T_{\mathrm{acc}}\)).

### 4.2 Scaling: \(E^+=s^2+s\cdot T\)

Every energy quadruple \((x,y,z,w)\) with \(x\neq 0\) scales to a fiber with first coordinate \(1\):
\[
1 + \frac{y}{x} = \frac{z}{x} + \frac{w}{x}.
\]
The fiber at \(1\) splits into an **antipodal** piece of size \(s\) (when \(y=-1\)) and a **non-antipodal** piece in bijection with `normalizedPairs`, of size \(T\). Multiplying by the free scale \(x\in G\) yields
\[
E^+(G) = s^2 + s\cdot T(G).
\]
**Lean theorem:** `additiveEnergy_eq_sq_add_mul_T`.

*Sketch of the bijections (expanding the Lean proof in math).*

- Antipodal fiber: \(\{((-1,z),-z):z\in G\}\), size \(s\) (`card_antipodalFiber`).
- Non-antipodal \(\leftrightarrow\) normalized pairs via
  \[
  (u,v)\;\longmapsto\;\Bigl(\bigl(u,\tfrac{1+u}{1+v}\bigr),\; v\cdot\tfrac{1+u}{1+v}\Bigr)
  \]
  and inverse \(((y,z),w)\mapsto(y,w/z)\) (`card_nonAntipodalFiber`).
- Full energy \(\leftrightarrow\) \(G\times\{\text{fiber at }1\}\) by scaling (`scaleEnergyQuad` / `unscaleEnergyQuad`).

### 4.3 Forced-floor identity

Substitute \(T=T_{\mathrm{triv}}+T_{\mathrm{acc}}\) and \(|T_{\mathrm{triv}}|=2s-3\):
\begin{align*}
E^+
&=
s^2 + s\bigl((2s-3)+T_{\mathrm{acc}}\bigr)
=
s^2 + 2s^2 - 3s + s\cdot T_{\mathrm{acc}}
=
3s^2-3s + s\cdot T_{\mathrm{acc}}.
\end{align*}
**Lean theorem:** `additiveEnergy_eq_forcedFloor_add_s_mul_Tacc`, with `forcedFloor s := 3*s*s - 3*s`.

Equivalently, `TaccEnergy_eq_s_mul_Tacc`: excess energy \(= s\cdot T_{\mathrm{acc}}\).

### 4.4 Boxed form under generic stabilizers

**Hypothesis `GenericStabilizer`:** \(T_{\mathrm{acc}}=24\cdot V_4\).  
Intuition: each accidental projective class contributes \(4!=24\) ordered normalized pairs (3 pairings \(\times\) 8 orderings), with trivial residual \(S_4\) / pairing stabilizers. This fails only at atypical small primes; \(T_{\mathrm{acc}}\) itself is always an integer. [DERIV / submission §A.1]

Under that hypothesis,
\[
\boxed{E^+(G)=3s^2-3s+24s\cdot V_4(G).}
\]
**Lean theorem:** `additiveEnergy_eq_forcedFloor_add_24_mul_s_mul_V₄`.

For \(G=\mu_s\subset\mathbb{F}_p\) this is the finite half of the two-fluid bookkeeping. [FACT-C when checked against exact energy tables; mechanized identity always]

---

## 5. Two-fluid law and the gas heuristic

### 5.1 Condensate + gas [DERIV / CONJ]

The identity says: **all** of \(E^+\) beyond the Lam–Leung floor \(3s^2-3s\) is carried by accidents, counted by \(T_{\mathrm{acc}}\) (or by \(24s\cdot V_4\) when stabilizers are generic).

Physics language (see `physics_primer_rem_two_fluid.md` for flavor only):

| Fluid | Origin | Dependence on \(p\) | Scale |
|---|---|---|---|
| Condensate | Lam–Leung / antipodal | none | \(E^+=3s^2-3s\) exactly when \(V_4=0\) |
| Gas | modular accidents | yes | heuristically \(T_{\mathrm{acc}}\sim s^4/p\) |

### 5.2 Poisson onset [CONJ, ensemble]

Empirically, for even weight \(m\),
\[
V_m(\mu_s,p)\;\sim\;\mathrm{Poisson}\Bigl(\frac{s^{m-1}}{m!\,p}\Bigr),
\qquad
\text{onset }s_m(p)=\Theta\bigl((m!\,p)^{1/(m-1)}\bigr).
\]
[FACT-C fits at \(m=4,6\) across NTT primes; CONJ in general — submission §4.2]

For \(m=4\), \(\lambda=s^3/(24p)\) and \(T_{\mathrm{acc}}=24s\cdot V_4\) give the average form
\[
\mathbb{E}_p[T_{\mathrm{acc}}]\;\sim\;\frac{s^4}{p}.
\]
[CONJ]

### 5.3 Ensemble anchor [FACT-C]

Averaging exact \(T_{\mathrm{acc}}\) over primes \(p\equiv 1\pmod s\) in dyadic windows (`verify_avg_v4.py`): \(\mathrm{obs}/\sum(s^4/p)\) sits near \(1\) (range \(\approx 0.53\)–\(1.32\) for \(s\in\{64,128,256\}\)), while \(\mathrm{obs}/\sum(s^3/p)\) diverges with \(s\). Weight \(6\) matches \(s^6/p\) similarly. This calibrates the conjectural main term; it is **not** a proof of Conjecture A.5.

---

## 6. What is proved: average bounds

The combinatorial identity above is \(p\)-exact. To bound **how often** accidents occur, pass to cyclotomic integers.

### 6.1 Cyclotomic dictionary [DERIV]

For \(\tau=(i,j,k,l)\in(\mathbb{Z}/s\mathbb{Z})^4\) set
\[
\alpha_\tau=\zeta^i+\zeta^j-\zeta^k-\zeta^l\in\mathbb{Z}[\zeta_s],
\]
with \(\zeta\) a primitive complex \(s\)-th root. Forced \(\tau\) have \(\alpha_\tau=0\); non-forced norms satisfy \(|N(\alpha_\tau)|\le 2^s\). An accidental solution mod \(p\) means some prime \(\mathfrak{p}\mid p\) contains \(\alpha_\tau\).

**Incidence identity** (submission §A.4): for \(p\equiv 1\pmod s\),
\[
\frac{s}{2}\,E^+(\mu_s,p)
=
\sum_{\tau}\#\{\mathfrak{p}\mid p:\alpha_\tau\in\mathfrak{p}\},
\]
hence
\[
T_{\mathrm{acc}}(\mu_s,p)
\le
\frac{2}{s}\sum_{\tau\text{ non-forced}}v_p\bigl(N(\alpha_\tau)\bigr).
\]

### 6.2 Crude first moment [THEOREM A.4]

Summing over \(p\equiv 1\pmod s\) in a Thorner–Zaman window \(X\ge s^{12/5+\varepsilon}\) and using \(|N|\le 2^s\) yields
\[
\mathbb{E}_p\bigl[T_{\mathrm{acc}}(\mu_s,p)\bigr]
=
O\!\Bigl(\frac{s^5}{p}\Bigr).
\]
Same shape for every even weight: \(\mathbb{E}_p[T_{\mathrm{acc}}^{(m)}]=O(s^{m+1}/p)\) [THEOREM A.7].

**Funnel consequence [DERIV].** At protocol scales \(s=\Theta(\log q)\) with \(q\ge 2^{192}\), the crude gas is \(o(1)\) on average — only the condensate can threaten a \(2^{-128}\) list budget. This is an **average-case** statement, not a worst-case \(\delta^*\) theorem.

### 6.3 Hybrid improvement [THEOREM A.5.2−]

Murphy–Rudnev–Shkredov–Shteinikov give a pointwise subgroup energy bound \(E^+(\mu_s)\ll s^{49/20}(\log s)^{1/5}\) for \(s\le\sqrt{p}\). Averaging and combining with A.4:
\[
\mathbb{E}_p[T_{\mathrm{acc}}]
\ll
\min\Bigl(\frac{s^5}{X},\; s^{49/20}(\log s)^{1/5}\Bigr).
\]
At the TZ edge \(X=s^{12/5}\) this saves a factor \(s^{3/20}/(\log s)^{1/5}\) over crude A.4 — still a power of \(s\) above the sharp \(s^4/X\). [THEOREM; not the sharp law]

---

## 7. Why the sharp \(s^4/p\) needs more

### 7.1 Where the factor \(s\) is lost [DERIV]

The crude proof charges every non-forced norm with up to \(\sim s/\log X\) large prime factors in one dyadic window. Empirically those factors **spread** across \(\asymp s\) windows, so only a \(1/s\) fraction fall in any given window — exactly the gap between \(O(s^5/p)\) and \(\sim s^4/p\).

**Conjecture A.5** (dyadic equidistribution of \(\Omega\)-mass of \(\{N(\alpha_\tau)\}\) among \(p\equiv 1\pmod s\)) would close the gap. [CONJ]  
A weaker large-sieve target \(S_\Omega=O(s^m/\log X)\) (Conjecture A.5.2 shape) already upgrades averages to \(O(s^m/p)\). [OPEN]

### 7.2 Bilinear route: \(\rho(p)\) and off-diagonal gcds [OPEN / CONJ]

Write \(\rho(p)=\#\{\tau\text{ non-forced}:p\mid N(\alpha_\tau)\}\). Cauchy–Schwarz on \(\sum\rho\) reduces sharp averages to a bound on \(\sum_p\rho(p)^2\), which expands into diagonal \(\Gamma\)-orbits plus **off-diagonal**
\[
\sum_{\tau\not\sim\tau'}\Omega\bigl(\gcd(N_\tau,N_{\tau'})\bigr).
\]

- **Lemma A.5.2\*** asks for \(\sum\rho^2\ll s^{2m+1+\theta}/(X\log X)\) with some \(\theta<2\). [OPEN]
- Averaged Off from per-pair log-gcd bounds alone loses a factor \(X\) (Thm A.5.3−) and cannot unlock \(\theta<2\). [THEOREM + honesty]
- Tail max·sum (Thm A.5.3.6) proves an Off budget at \(\kappa=9/20\), reproducing effective \(\theta=1.85\) — already known strength, **not** past A.5.2− at TZ. [THEOREM]
- **Conjecture A.5.3\*** (recalibrated): average good-gcd height with \(\kappa<9/20\); the bar that would beat A.5.2− at the TZ edge is \(\kappa<3/10\). [CONJ]

Sparse-resultant height technology does **not** shrink \(\log|R_v|\) below \(O(s)\) for our \(4\)-nomials — dead end for unlocking A.5.2\*. [FACT-L + DERIV]

### 7.3 One-paragraph status

The Lean identity is complete and unconditional. The average gas is proved at rate \(O(s^{m+1}/p)\), with a hybrid \(m=4\) saving of size \(s^{3/20}\) at the PNT-in-AP edge. The ensemble insists the truth is \(s^m/p\). Closing that last factor of \(s\) is an analytic number theory problem about spreading of prime factors of a **fixed finite** list of cyclotomic norms among primes \(p\equiv 1\pmod s\) — not a coding-theory theorem, and not implied by KKH, BCHKS, or MCA.

---

## 8. What this contribution is / is not

**Is.**

- An exact, mechanized split of additive energy into Lam–Leung floor + accidental excess (`EnergyIdentity.lean`).
- A two-fluid dictionary linking that split to cyclotomic norms and average gas rates.
- Unconditional average theorems \(O(s^{m+1}/p)\) and the hybrid A.5.2−; partial Off / tail structure in §A.5.3.
- Empirical admissibility evidence for BabyBear-scale STARK primes (separate computations).

**Is not.**

- A proof of sharp \(\mathbb{E}[T_{\mathrm{acc}}]\sim s^4/p\) (Conjecture A.5 / Lemma A.5.2\* / A.5.3\*).
- A determination of prize \(\delta^*\), full correlated-agreement / MCA thresholds, or a new near-capacity failure theorem (KKH is prior art [FACT-L]).
- A claim that annealed moments (`Moments.lean`) already control worst-case lists — those identities are the annealed scaffold; quenched \(\delta^*\) remains open.

---

## 9. Appendix: opening and checking `EnergyIdentity.lean`

From the repo root (with `elan` / `lake` available):

```bash
lake env lean Proxigap/EnergyIdentity.lean
# or build the library
lake build Proxigap.EnergyIdentity
```

**Definitions to look at first.**  
`additiveEnergy`, `forcedFloor`, `EnergyDomain`, `normalizedPairs`, `T` / `Tacc`, `V₄`, `GenericStabilizer`, `TaccEnergy`.

**Theorems that form the spine (all proved, 0 `sorry`).**

| Theorem | Statement |
|---|---|
| `T_eq_triv_add_acc` | \(T=T_{\mathrm{triv}}+T_{\mathrm{acc}}\) |
| `card_trivialNormalizedPairs` | \(|T_{\mathrm{triv}}|=2s-3\) |
| `additiveEnergy_eq_sq_add_mul_T` | \(E^+=s^2+s\cdot T\) |
| `additiveEnergy_eq_forcedFloor_add_s_mul_Tacc` | \(E^+=3s^2-3s+s\cdot T_{\mathrm{acc}}\) |
| `additiveEnergy_eq_forcedFloor_add_24_mul_s_mul_V₄` | boxed form under `GenericStabilizer` |
| `TaccEnergy_eq_s_mul_Tacc` | excess \(=s\cdot T_{\mathrm{acc}}\) |

**Related modules (context, not needed for the identity).**  
`Moments.lean` — annealed list-size moments (exact double counting; does not pin \(\delta^*\)).  
`Protocol.lean` / `Agreement.lean` — prize protocol / proximity-gap scaffolding.  
`CurveDecoding.lean` — curve-decoding definitions; **does not** raise the smooth-domain RS bracket.

**Further reading in this corpus.**  
`CORPUS.md` · `undergrad_smooth_domains_proximity.md` · `proximity_prize_report.md` · `submission_stark_prime_admissibility.md` §A.2–A.5.3.

---

*End. Keep claims tagged; prefer `T_acc` over \(V_4\) when in doubt about stabilizers.*
