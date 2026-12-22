# __The Neutral-Current Piece: Two Coefficient Tables and the Two Zeros That Are Not the Same (simplified)__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$; the rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, so $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$.


----> <a href="../articles_physics/the-neutral-current-piece-two-coefficient-tables-and-the-two-zeros-that-are-not-the-same.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The list has one neutral-current row for all twelve species,

$$
\mathcal{L}_{\mathrm{NC}}=-\frac{g}{\cos\theta_W}\sum_{\imath}\varepsilon_{\imath}\sum_f\bar f\mathbf{g}_{\imath}\Bigl(T_{3,f}\frac{1-\mathsf{V}_{\mathrm{vol}}}{2}-Q_f\sin^2\theta_W\Bigr)f\,Z_{\imath},
$$

with two coefficient tables inside it — one for the vector coupling and one for the axial — and its two zeros are not the same kind of zero: the neutrino's is definitional, since $Q=0$ makes its vector coupling equal its axial coupling, and the right-handed one is content, since the right-handed neutrino is absent and the right-handed axial current has no field to be built from.

$$
c_{f,V}=T_{f,3}-2Q_f\sin^2\theta_W,\qquad c_{f,A}=T_{f,3},\qquad 12+9=21.
$$

One row and not twelve because the species share one coefficient and one operator structure and differ only in the two numbers $T_3$ (weak isospin) and $Q$ (charge): a row is a term with definite field content and definite coefficient, the coefficient here being the common $g/\cos\theta_W$, and the species dependence carried by the quantum numbers inside the sum.

**The block.** This row is one of the five gauge-interaction rows inside $\mathcal L_{1/2}$ in [The Complete Lagrangian Density of the Standard Model](../articles_physics/the-complete-lagrangian-density-of-the-standard-model.html).

## The Load-Bearing Ideas

### 1. Where $1/\cos\theta_W$ comes from

In the unbroken basis the neutral couplings are $gW_{3,\imath} T_3+g_{\mathrm Y}B_{\imath} Y$, with $Y=Q-T_3$ and $g_{\mathrm Y}=g\tan\theta_W$; substituting $W_{3}=\cos\theta_WZ+\sin\theta_WA$ and $B=-\sin\theta_WZ+\cos\theta_WA$ and collecting the $Z$ terms gives

$$
g\cos\theta_WT_3-\frac{g\sin^2\theta_W}{\cos\theta_W}(Q-T_3)=\frac{g}{\cos\theta_W}\Bigl[T_3(\cos^2\theta_W+\sin^2\theta_W)-Q\sin^2\theta_W\Bigr],
$$

and the identity $\cos^2\theta_W+\sin^2\theta_W=1$ collapses the bracket to $T_3-Q\sin^2\theta_W$. That identity is the whole derivation: the $Z$ coupling is not a new coupling but the $T_3$ coupling divided by $\cos\theta_W$, and the division is what the sum of the two squares produces.

The $A$ terms cancel in the same step: collecting them gives $g\sin\theta_WT_3+g_{\mathrm Y}\cos\theta_WY=g\sin\theta_W(T_3+Q-T_3)=g\sin\theta_WQ$, which is $eQ$ after the identification $e=g\sin\theta_W$ — the photon's coupling is the charge and nothing else.

### 2. The two couplings per species

$$
T_3\frac{1-\mathsf{V}_{\mathrm{vol}}}{2}-Q\sin^2\theta_W=\frac12\Bigl[\bigl(T_3-2Q\sin^2\theta_W\bigr)-T_3\mathsf{V}_{\mathrm{vol}}\Bigr],
$$

so with the convention $\mathcal{L}\supset-\frac{\hat g}{2\cos\theta_W}\sum_{\imath}\varepsilon_{\imath}\bar f\mathbf{g}_{\imath}(c_V-c_A\mathsf{V}_{\mathrm{vol}})fZ_{\imath}$ the two numbers are $c_V=T_3-2Q\sin^2\theta_W$ and $c_A=T_3$.

| Species | $T_3$ | $Q$ | $c_V$ | $c_A$ |
|---|---|---|---|---|
| $\nu_L$ | $+\tfrac12$ | $0$ | $+\tfrac12$ | $+\tfrac12$ |
| $e_L$, $\mu_L$, $\tau_L$ | $-\tfrac12$ | $-1$ | $-\tfrac12+2\sin^2\theta_W$ | $-\tfrac12$ |
| $u_L$, $c_L$, $t_L$ | $+\tfrac12$ | $+\tfrac23$ | $\tfrac12-\tfrac43\sin^2\theta_W$ | $+\tfrac12$ |
| $d_L$, $s_L$, $b_L$ | $-\tfrac12$ | $-\tfrac13$ | $-\tfrac12+\tfrac23\sin^2\theta_W$ | $-\tfrac12$ |
| all right-handed | $0$ | as charged | $-2Q\sin^2\theta_W$ | $0$ |

Two entries per Dirac species and one per right-handed fermion: the table separates the chiral components because they carry different quantum numbers, a Dirac field being not one entry but two, and its right-handed half having no axial coupling — which is why the neutral current is not simply proportional to the charge.

### 3. The two zeros, and the near-zero that is not a zero

First zero, content: $c_A=0$ for right-handed fields. $T_3$ vanishes on a right-handed field, so the axial coupling vanishes and the right-handed neutral current is purely vector; for the charged fermions this follows from their being singlets, for the neutrino from the field not existing at all — the right-handed neutrino is absent, so there is no right-handed neutrino current to have a coupling.

Second zero, definitional: $c_V=c_A$ for the neutrino. The neutrino has $Q=0$, so the vector coupling equals the axial coupling and the combination $(1-\mathsf{V}_{\mathrm{vol}})$ survives as a whole; this is the photon's zero read through the $Z$ — the same entry of the charge matrix that removes the photon coupling removes the neutrino's vector coupling, and the equality is a rewriting of $Q=0$.

The count: twelve left-handed species and nine right-handed ones, since the three neutrinos have no right-handed partner, so twenty-one independent numbers — the count of the independent currents of the twelve fermion kinetic pieces, and the agreement is no coincidence, the same bilinears being counted. The near-zero for the electron, $c_V=-\tfrac12+2\sin^2\theta_W\approx-0.038$, is small because $\sin^2\theta_W\approx0.23$ is close to $\tfrac14$: a reader who sees a number of order $10^{-2}$ will look for a symmetry that would make it zero and will not find one, since the smallness is an accident of the measured angle. The row is the twenty-ninth of the forty-seven.

## Five-Sentence Summary

1. One row covers all twelve species with a common coefficient $g/\cos\theta_W$, which is the $T_3$ coupling divided by $\cos\theta_W$ because $\cos^2\theta_W+\sin^2\theta_W=1$.
2. The same substitution leaves the photon with coupling $eQ$, so the $Z$ and the photon come from one step.
3. Inside the row sit two tables, $c_V=T_3-2Q\sin^2\theta_W$ and $c_A=T_3$, with two entries per Dirac species and one per right-handed fermion.
4. The two zeros differ in kind: $c_A=0$ for right-handed fields because the content has no right-handed neutrino, while $c_V=c_A$ for the neutrino because $Q=0$ is definitional.
5. Twelve left-handed and nine right-handed species give twenty-one independent numbers, and the electron's $c_V\approx-0.038$ is a near-zero of accident rather than of symmetry.

## One-Sentence Version

A single neutral-current row carries both coefficient tables, and its two zeros come from opposite places — one from a charge that is zero by definition, the other from a field the content does not contain.

## What This Simplification Omits

- The summary, notation table, further reading, the checks section, and the cross-references to the complete-Lagrangian, photon-piece and twelve-kinetic-pieces articles.

Kept: the claim with the full row and both boxed coefficient formulae; the one-row-not-twelve argument; the standing; the three-line derivation of $1/\cos\theta_W$ including the bracket identity and its reading; the $A$-term cancellation giving $eQ$; the projector split with the $c_V$/$c_A$ convention; the full five-row table with both chiral entries; the two-entries-per-Dirac-species remark; both zeros with their separate reasons, including the singlet and absent-field cases and the $Q=0$ rewriting; the $12+9=21$ count and its agreement with the current count; the electron near-zero with $\sin^2\theta_W\approx0.23$ and the $10^{-2}$ warning; and the row numbering.
