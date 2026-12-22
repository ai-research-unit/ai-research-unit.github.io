# __The Complete Lagrangian Density of the Standard Model (simplified)__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$; the rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, so $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$.


----> <a href="../articles_physics/the-complete-lagrangian-density-of-the-standard-model.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The complete broken-phase Lagrangian density is five terms:

$$
\mathcal L
=\mathcal L_{1}
+\mathcal L_{1/2}
+\mathcal L_{0}
+\mathcal L_{1/2\otimes0}
+\mathcal L_{1,\mathrm{top}}.
$$

The five terms are the five blocks. $\mathcal L_1$ is the spin-1 term, the gauge kinetic term with the gauge self-interactions inside its curvatures. $\mathcal L_{1/2}$ is the spin-1/2 term, the fermion kinetic term with the gauge interactions inside $D_{\imath}$. $\mathcal L_0$ is the spin-0 term, the Higgs kinetic term, the vector masses and the Higgs potential. $\mathcal L_{1/2\otimes0}$ is the spin-1/2–spin-0 interaction term, the Yukawa term. $\mathcal L_{1,\mathrm{top}}$ is the spin-1 topological term, the $\theta_{\mathrm{QCD}}$ term. The first four are the spin blocks; the fifth is the topological term.

## The Load-Bearing Ideas

### 1. The five blocks

| Symbol | Name | Spin | Content |
|---|---|---|---|
| $\mathcal L_1$ | spin-1 term | $1$ | gauge kinetic and the six gauge self-interactions |
| $\mathcal L_{1/2}$ | spin-1/2 term | $1/2$ | fermion kinetic and gauge interactions inside $D_{\imath}$ |
| $\mathcal L_0$ | spin-0 term | $0$ | Higgs kinetic, vector masses, Higgs potential |
| $\mathcal L_{1/2\otimes0}$ | spin-1/2–spin-0 interaction term | $1/2\otimes0$ | nine masses and nine $h\bar ff$ terms |
| $\mathcal L_{1,\mathrm{top}}$ | spin-1 topological term | $1$ (top) | $\theta_{\mathrm{QCD}}$, a total derivative |

The gauge interaction is inside the spin-1/2 term: with $D_{\imath}$ it is already in the fermion kinetic term, and written separately it is the gauge-interaction rewriting. The six gauge self-interactions are inside the gauge curvatures. Neither is a sixth term.

### 2. The assembly from the two forces

The five blocks are the regrouped contributions of the strong and electroweak forces.

| block | strong force $\mathrm{SU}(3)_c$ | electroweak force $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ |
|---|---|---|
| $\mathcal L_1$ | $-\tfrac14\sum G G$ | $-\tfrac14\sum W W-\tfrac14\sum BB$ |
| $\mathcal L_{1/2}$ | quark kinetic with $g_sT_aG_a$ | quark and lepton kinetic with $g\tau_aW_a+g_YYB$ |
| $\mathcal L_0$ | none | Higgs kinetic, potential, vector masses |
| $\mathcal L_{1/2\otimes0}$ | none at tree level | Yukawa couplings |
| $\mathcal L_{1,\mathrm{top}}$ | $\theta g_s^2G\tilde G/32\pi^2$ | none |

Write $\mathcal L^{s}$ for the strong part and $\mathcal L_{ew}$ for the electroweak part. Then $\mathcal L=\mathcal L^{s}+\mathcal L_{ew}$, and the five blocks are the sum of the two contributions where both exist. The quark kinetic term carries both connections, so the split of $\mathcal L_{1/2}$ is a bookkeeping split of one covariant derivative, not a partition into two theories.

### 3. The five writings

The writings are not rival theories. They are the same density in different variables, different gauges and different groupings. Each shows one thing and hides another.

| Writing | Shows | Hides |
|---|---|---|
| compact | the five terms and the symmetry content | the three gauge factors, the physical masses and the vertices |
| unbroken gauge basis | the three gauge factors and the fermion representations | the physical vector masses and $A,Z,W_\pm$ |
| unitary gauge | the physical scalar and the absence of Goldstones | the gauge symmetry and the Goldstone origin of the masses |
| gauge vertices expanded | every triple and quartic vertex | the compactness of the curvature |
| mass eigenbasis | the physical masses and the $W/Z/\gamma$ separation | the gauge symmetry and the flavour origin of the Yukawa couplings |

### 4. The compact writing

$$
\begin{aligned}
\mathcal L_{1}&=-\tfrac14\sum_a\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}F_{a,\imath\jmath}F_{a,\imath\jmath},\\
\mathcal L_{1/2}&=\sum_f\sum_{\imath}\varepsilon_{\imath}\bar\psi_f\,\mathbf D\psi_f,\\
\mathcal L_{0}&=\sum_{\imath}\varepsilon_{\imath}(D_{\imath} H)^\dagger(D_{\imath} H)-\lambda\left(H^\dagger H-\frac{v^2}{2}\right)^2,\\
\mathcal L_{1/2\otimes0}&=
-\sum_{u,d,e}\left(y_u\bar Q_L\tilde H u_R+y_d\bar Q_L H d_R+y_e\bar L_L H e_R\right)+\mathrm{h.c.},\\
\mathcal L_{1,\mathrm{top}}&=\frac{\theta g_s^2}{32\pi^2}\sum_a\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}G_{a,\imath\jmath}\tilde G_{a,\imath\jmath},
\end{aligned}
$$
with
$$
D_{\imath}=\partial_{\imath}+ig_s\sum_aT_aG_{a,\imath}+ig\sum_a\tau_aW_{a,\imath}+ig_YYB_{\imath},
\qquad
\lambda=\frac{m_h^2}{2v^2}.
$$

The gauge interaction is already inside $D_{\imath}$. Written separately it is
$$
\mathcal L_{1/2,\mathrm{gi}}
=-\sum_f\sum_{\imath}\varepsilon_{\imath}\varepsilon_{\imath}\bar\psi_f\mathbf{g}_{\imath}\left(g_s\sum_aG_{a,\imath}T_a+g\sum_aW_{a,\imath}\tau_a+g_YB_{\imath} Y\right)\psi_f,
$$
which is the same term as vertices and not a sixth block.

### 5. The unbroken gauge basis

The three gauge factors are written separately:
$$
\begin{aligned}
\mathcal L_{1}={}&
-\tfrac14\sum_a\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}G_{a,\imath\jmath}G_{a,\imath\jmath}
-\tfrac14\sum_a\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}W_{a,\imath\jmath}W_{a,\imath\jmath}
-\tfrac14\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}B_{\imath\jmath}B_{\imath\jmath},\\
\mathcal L_{1/2}={}&
\sum_f\sum_{\imath}\varepsilon_{\imath}\bar\psi_f\,\mathbf D\psi_f,\\
\mathcal L_{0}={}&
\sum_{\imath}\varepsilon_{\imath}(D_{\imath} H)^\dagger(D_{\imath} H)
-\lambda\left(H^\dagger H-\frac{v^2}{2}\right)^2,\\
\mathcal L_{1/2\otimes0}={}&
-\sum_{u,d,e}\left(y_u\bar Q_L\tilde H u_R+y_d\bar Q_L H d_R+y_e\bar L_L H e_R\right)+\mathrm{h.c.},\\
\mathcal L_{1,\mathrm{top}}={}&
\frac{\theta g_s^2}{32\pi^2}\sum_a\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}G_{a,\imath\jmath}\tilde G_{a,\imath\jmath}.
\end{aligned}
$$
The curvatures contain the gauge self-interactions, so no triple or quartic vertex is written separately. The writing shows the three gauge factors and the fermion representations; it hides the physical vector masses and the separation into $A$, $Z$ and $W_\pm$.

### 6. Unitary gauge

$$
\begin{aligned}
\mathcal L_{1}={}&
-\tfrac14\sum_a\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}G_{a,\imath\jmath}G_{a,\imath\jmath}
-\tfrac14\sum_a\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}W_{a,\imath\jmath}W_{a,\imath\jmath}
-\tfrac14\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}B_{\imath\jmath}B_{\imath\jmath},\\
\mathcal L_{1/2}={}&
\sum_f\sum_{\imath}\varepsilon_{\imath}\bar\psi_f\,\mathbf D\psi_f,\\
\mathcal L_{0}={}&
\sum_{\imath}\varepsilon_{\imath}\tfrac12\partial_{\imath} h\,\partial_{\imath} h
+\sum_{\imath}\varepsilon_{\imath}\tfrac{g^2}{8}(v+h)^2\left(W_{1,\imath}W_{1,\imath}+W_{2,\imath}W_{2,\imath}\right)
+\sum_{\imath}\varepsilon_{\imath}\tfrac18(v+h)^2\left(gW_{3,\imath}-g_YB_{\imath}\right)^2\\
&-\tfrac12m_h^2h^2-\tfrac{m_h^2}{2v}h^3-\tfrac{m_h^2}{8v^2}h^4,\\
\mathcal L_{1/2\otimes0}={}&
-\sum_f m_f\bar\psi_f\psi_f-\sum_f\tfrac{m_f}{v}h\,\bar\psi_f\psi_f,\\
\mathcal L_{1,\mathrm{top}}={}&
\frac{\theta g_s^2}{32\pi^2}\sum_a\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}G_{a,\imath\jmath}\tilde G_{a,\imath\jmath}.
\end{aligned}
$$
The Goldstones are absent. The vector masses are the constant terms of the two $(v+h)^2$ squares, and expanding those squares gives the $hVV$ and $hhVV$ couplings. The writing shows the physical scalar; it hides the gauge symmetry and the Goldstone origin of the masses.

### 7. The mass eigenbasis

$$
\begin{aligned}
\mathcal L_{1}={}&
-\tfrac14\sum_a\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}G_{a,\imath\jmath}G_{a,\imath\jmath}
-\tfrac14\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}F_{\imath\jmath}F_{\imath\jmath}
-\tfrac14\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}Z_{\imath\jmath}Z_{\imath\jmath}
-\tfrac12\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}W_{+,\imath\jmath}W_{-,\imath\jmath},\\
\mathcal L_{1/2}={}&
\sum_i\sum_{\imath}\varepsilon_{\imath}\bar\psi_i\,\mathbf D\psi_i,\\
\mathcal L_{0}={}&
\sum_{\imath}\varepsilon_{\imath}\tfrac12\partial_{\imath} h\,\partial_{\imath} h
+\sum_{\imath}\varepsilon_{\imath} M_W^2W_{+,\imath} W_{-,\imath}
+\sum_{\imath}\varepsilon_{\imath}\tfrac12M_Z^2Z_{\imath} Z_{\imath}\\
&+\sum_{\imath}\varepsilon_{\imath}\tfrac{2M_W^2}{v}h\,W_{+,\imath} W_{-,\imath}
+\sum_{\imath}\varepsilon_{\imath}\tfrac{M_Z^2}{v}h\,Z_{\imath} Z_{\imath}
+\sum_{\imath}\varepsilon_{\imath}\tfrac{M_W^2}{v^2}h^2W_{+,\imath} W_{-,\imath}
+\sum_{\imath}\varepsilon_{\imath}\tfrac{M_Z^2}{2v^2}h^2Z_{\imath} Z_{\imath}\\
&-\tfrac12m_h^2h^2-\tfrac{m_h^2}{2v}h^3-\tfrac{m_h^2}{8v^2}h^4,\\
\mathcal L_{1/2\otimes0}={}&
-\sum_f m_f\bar\psi_f\psi_f-\sum_f\frac{m_f}{v}h\,\bar\psi_f\psi_f,\\
\mathcal L_{1,\mathrm{top}}={}&
\frac{\theta g_s^2}{32\pi^2}\sum_a\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}G_{a,\imath\jmath}\tilde G_{a,\imath\jmath}.
\end{aligned}
$$
This writing shows the physical masses and the $W/Z/\gamma$ separation; it hides the gauge symmetry and the flavour origin of the Yukawa couplings.

## Five-Sentence Summary

1. The complete broken-phase Lagrangian is five blocks — spin-1, spin-1/2, spin-1/2–spin-0, spin-0 and spin-1 topological — assembled from the strong and electroweak forces.
2. The gauge interaction is inside the spin-1/2 block through $D_{\imath}$, and the gauge self-interactions are inside the spin-1 curvatures, so neither is a sixth block.
3. The same five blocks are written compactly, in the unbroken gauge basis, in unitary gauge, with the gauge vertices expanded, and in the mass eigenbasis.
4. Each writing is exact and none is a different theory; they differ by field basis, gauge choice, grouping and total derivatives.
5. The compact writing shows the symmetry, the unitary and mass writings show the physical spectrum, and the map between them is what the alternative writings exhibit.

## One-Sentence Version

The complete broken-phase Lagrangian density is five blocks — spin-1, spin-1/2, spin-1/2–spin-0, spin-0 and spin-1 topological — and the five standard writings are alternative views of those same blocks, each showing what the others hide.

## What This Simplification Omits

- The introduction's scope statement, the index convention, the full expanded gauge-vertex writing, the invariance and non-rewriting sections, the counting conventions, the summary table and the further reading.

Kept: the five-term claim with every block named; the five-block table; the assembly from the two forces; the gauge-interaction and self-interaction placements; the five-writing table with what each shows and hides; the compact, unbroken, unitary and mass-eigenbasis displays; and the summary.
