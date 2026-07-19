# B2_assemble: coherent sum of non-paired \(F_3\)

*2026-07-19. Prize-seed gap after G_tame + B2_weak (`prove_A3_pert.md`).
Empirics: `experiments/b2_assemble_coherent.py`. Door A reviewed below.*

---

## 1. Exact bookkeeping [THM]

On the dense line write \(f_j(t)=\sum_{a}\rho^j(a)\psi(a+t a^2)\) and
\(T_J=\prod_{i=1}^3 f_{j_i}\). Selection rule: \(\langle T_J,T_{J'}\rangle=0\)
unless \(\sum j_i\equiv\sum j'_i\pmod d\). Then
\[
\sum_{J,J'}\langle T_J,T_{J'}\rangle
=\sum_{t\in\mathbb F_p^\times}\Bigl\lvert\sum_{j=0}^{d-1}f_j(t)\Bigr\rvert^6
=d^6\sum_{t}\lvert P_{\mathrm{dense}}(t)\rvert^6,
\]
since \(\sum_j f_j=d\,P_{\mathrm{dense}}\) and \(\sum_J T_J=(\sum_j f_j)^3\).

Split into **paired** (\(J'\sim J\)) and **non-paired** resonant \(\mathcal N\):
\[
\mathrm{Paired}
=\sum_{M}n_M^2\,\lVert T_M\rVert_2^2,
\qquad
\mathrm{NP}
:=\sum_{(J,J')\in\mathcal N}\langle T_J,T_{J'}\rangle
=\mathrm{Total}-\mathrm{Paired}.
\]
\[
R_3^{\mathrm{dense}}-D_3^{\mathrm{dense}}
=\frac{p-1}{p^2}\,d^{-6}\,\mathrm{NP}
+(\text{lower-order diagonal corrections}).
\]

> **B2\(_{\mathrm{assemble}}\).** 
> \(\lvert\mathrm{NP}\rvert\ll d^{4-\delta}\,p^{7/2}\) (one factor of \(d\) past
> triangle), uniformly for \(d\le p^{1/2+\varepsilon}\).
> Equivalently \(R_3=(1+o(1))(D_3+N_3)\) at \(s\sim\sqrt p\).

(Random-phase would give the stronger \(d^{3.5}\); prize only needs \(d^{4-\delta}\).)

---

## 2. B2_weak from triangle + G_tame [THM]

G_tame \(\Rightarrow\) each non-paired \(\lvert\langle T_J,T_{J'}\rangle\rvert\le B p^{7/2}\).
With \(\lvert\mathcal N\rvert\le d^5\),
\[
\lvert\mathrm{NP}\rvert\le B\,d^5\,p^{7/2}
\qquad\Rightarrow\qquad
\frac{\text{error}}{s^3}\ll\frac{d^2}{\sqrt p}.
\]
Hence \(R_3=(1+o(1))(D_3+N_3)\) for all \(d\le p^{1/4-\varepsilon}\).
This is valid (absolute values; no circularity). It is the only sharp
asymptotic range currently deduced from (G).

---

## 3. Door A autopsy [REVIEW]

### 3.1 Coset support of the twist sum [THM]

Let \(H=\ker\rho\) (\(\lvert H\rvert=s\)) and \(C_m\) its cosets. For
\(a\in(\mathbb F_p^\times)^3\),
\[
\sum_{\substack{J\\ \sum j_i=\sigma}}\chi_J(a)
=d^2\sum_{m}\omega^{-m\sigma}\,1_{a\in C_m^3}.
\]
Hence the full resonant kernel is supported on **matched cosets**:
\[
K_{\mathrm{res}}(a,b)
:=\sum_{\mathrm{resonant}\,(J,J')}\chi_J(a)\overline{\chi_{J'}(b)}
=d^5\sum_{m}1_{a\in C_m^3}\,1_{b\in C_m^3}.
\]
In particular \(K_{\mathrm{res}}=0\) unless all six coordinates lie in a
**single** coset of \(H\).

Matching expansion \(\langle T_J,T_{J'}\rangle=p\,S_{\mathrm{match}}-S_{\mathrm{full}}\) and
summing over resonant pairs therefore yields
\[
\sum_{\mathrm{resonant}}S_{\mathrm{match}}
=d^5\sum_{m}\sum_{\substack{(a,b)\in V\\ a,b\in C_m^3}}\psi\bigl(L(a,b)\bigr):
\]
the twist sum **collapses onto the matching variety inside the cosets**
\(C_m\cong\mu_s\). Subtracting the paired contribution, \(\mathrm{NP}\) is
proportional to \(\sum_m\bigl(R_3(C_m)-D_3(C_m)\bigr)\). By scaling, each
coset has the same \(R_3\) as \(\mu_s\).

> **Moral.** \(\mathrm{NP}\) **is** the seed Vinogradov error for \(\mu_s\).
> Summing G_tame classwise bounds cannot create a new Deligne input: after
> the twist sum, the Kummer data are trivial on the support that carries NP.

### 3.2 Door A as stated is circular

The proposal “bound \(\sum_{\mathcal N}F_3\) as one Katz sum in \((t,J,J')\)”
fails: the sum over \(J,J'\) kills every point of \(V\) outside the cosets, and
on the cosets the sum is a pure counting weight \(d^5\). What remains is
ordinary (untwisted) Vinogradov on \(\mu_s\) — exactly B2_assemble, not a
consequence of (G).

Operator-norm / random-phase heuristics for the Gram off-diagonal are
consistent with empirics but are not a proof route from G_tame.

### 3.3 What (G) actually buys

| output | from (G)? |
|---|---|
| each non-paired \(\lvert F_3\rvert\ll p^{5/2}\) | **yes** [THM] |
| B2_weak (\(d\le p^{1/4-\varepsilon}\)) via triangle | **yes** [THM] |
| sharp \(R_3\) at \(d\sim\sqrt p\) | **no** — needs Vinogradov |

(G) is the twist-Gram theorem. Seed (V) at prize \(d\) is a **different**
statement (Door B / monodromy of \(P\) / A3-mono).

---

## 4. Door B — Mudgal–Mansfield [THM, cited]

Mansfield–Mudgal (QJM 2024; arXiv:2310.02950): for \(A\subset\mathbb F_p\),
\(\lvert A\rvert\ll p^{1/2}\), \(r\ge 3\),
\[
J_r(A)\ll \lvert A\rvert^{2r-2-1/9}.
\]
For \(A=\mu_s\), \(r=3\): \(R_3\ll s^{4-1/9}\). Power saving past \(s^6\), not
sharp vs \(D_3\sim s^3\) (slack \(s^{1-1/9}\)).

> **Corollary B2_MM [THM].** \(R_3\le C\,s^{4-1/9}\) for \(s\ll\sqrt p\).

---

## 5. Empirics (`b2_assemble_coherent.py`)

Prize needs triangle ratio \(\lvert\mathrm{NP}\rvert/(d^5 p^{7/2})\ll 1/d\).

| \(p\) | \(d\) | \(s/\sqrt p\) | triangle ratio | \(1/d\) |
|---|---|---|---|---|
| 73 | 8 | 1.05 | 0.085 | 0.125 |
| 101 | 10 | 1.00 | 0.082 | 0.100 |
| 163 | 9 | 1.41 | 0.541 | 0.111 |

Often already near threshold (NP frequently negative); not uniform. Matches
`b4_moment_ratio.py` (\(\eta\to 0\)) as a soft check of B2_assemble, not a proof.

---

## 6. Shortcuts and improvements [REVIEW]

1. **Do not pursue Door A from G_tame.** Coset support makes it circular (§3).
2. **Target threshold is \(d^{4-\delta}\), not \(d^{3.5}\).** One factor past
   triangle suffices for prize; random-phase is stronger than needed.
3. **Best live routes** — see `live_routes_B2.md`:
   - character-sum / additive attack on \(J_3(\mu_s)\) (MM incidence hostile to
     subgroups: \(E_\times(\mu_s)=s^3\) maximal);
   - A3-mono / joint Larsen;
   - poly-slack only matters for growing \(w\) (fixed \(w\) Halász is \(R_2\)-only).
4. **B2_weak stays.** It is the correct, non-circular corollary of (G).
5. **Program-frame fix.** Chain is
   \(\mathrm{(G)}\Rightarrow\mathrm{B2\_weak}\); prize seed needs a separate
   Vinogradov input — not “\((\mathrm{G})\Rightarrow(\mathrm{V})\) at \(d\sim\sqrt p\)”.

---

## 7. Status

| claim | status |
|---|---|
| Total / Paired / NP identity | **[THM]** §1 |
| Coset support of \(K_{\mathrm{res}}\) | **[THM]** §3.1 |
| B2_weak | **[THM]** |
| B2_MM | **[THM]** Mansfield–Mudgal |
| Door A ⇒ B2_assemble from G_tame | **[REFUTED]** as a route (§3) |
| B2_assemble sharp at \(d\sim\sqrt p\) | **[OPEN]** = seed Vinogradov |
| Upgrade MM / A3-mono / poly-slack pert | **[OPEN]** — packaged in `live_routes_B2.md` |
