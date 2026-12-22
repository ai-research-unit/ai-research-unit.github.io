# __The Complete Lagrangian Density of the Standard Model__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


----> <a href="../articles_physics_simplified/the-complete-lagrangian-density-of-the-standard-model_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The assembly.** The complete density is the regrouped contributions of the strong and electroweak forces, assembled in §*The Assembly from the Two Forces* below: the strong force supplies the colour curvature and the quark current, the electroweak force supplies the two curvatures, the chiral currents, the Yukawa block and the scalar block.

**The result.** The complete broken-phase Lagrangian density is five terms:

$$
\mathcal L
=\mathcal L_{1}
+\mathcal L_{1/2}
+\mathcal L_{0}
+\mathcal L_{1/2\otimes0}
+\mathcal L_{1,\mathrm{top}}.
$$

The five terms are the five blocks. $\mathcal L_{1}$ is the spin-1 term; $\mathcal L_{1/2}$ the spin-1/2 term; $\mathcal L_{0}$ the spin-0 term; $\mathcal L_{1/2\otimes0}$ the spin-1/2–spin-0 interaction term; and $\mathcal L_{1,\mathrm{top}}$ the spin-1 topological term. The first four are the spin blocks; the fifth is the topological term.

**The writing without a field strength.** One of the writings below is not in the usual list: the density with
every curvature replaced by the connection that defines it. Two of the five blocks change under it and three do not, and
§*The Writing Without Field Strengths* states what the replacement shows and what it costs.

**The question.** The writings below are not rival theories. They are the same density in different variables, different gauges and different groupings. No one of them is more correct than another. The question is what each one makes visible.

**The domain.** The Standard Model exists below $M_{\mathrm{VR}}$, the energy of the vacuum restructuring. Above it the group is $\mathrm{SU}(4)$ and the fifteen directions are massless; below it the group is $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{B-L}$, and the five terms below are the theory. Every term here is a below-VR object.

"Complete" means complete at dimension four, with the field content of the minimal Standard Model. The tower above dimension four, and the covariant-gauge form with its ghosts, lie outside this article. The first is a different truncation; the second is the same theory in another gauge.

## The Five-Block Decomposition

| Symbol | Name | Spin | Content | Strong content | Electroweak content |
|---|---|---|---|---|---|
| $\mathcal L_{1}$ | spin-1 term | $1$ | gauge kinetic and the six gauge self-interactions | gluon kinetic and gluon self-interactions | $W,B$ kinetic and self-interactions |
| $\mathcal L_{1/2}$ | spin-1/2 term | $1/2$ | fermion kinetic and gauge interactions inside $D_{\imath}$ | quark kinetic with colour | quark and lepton kinetic with $\mathrm{SU}(2)\times\mathrm{U}(1)$ |
| $\mathcal L_{0}$ | spin-0 term | $0$ | Higgs kinetic, vector masses, Higgs potential | none | Higgs kinetic, potential, vector masses |
| $\mathcal L_{1/2\otimes0}$ | spin-1/2–spin-0 interaction term | $1/2\otimes0$ | nine masses and nine $h\bar ff$ terms | none at tree level | Yukawa couplings |
| $\mathcal L_{1,\mathrm{top}}$ | spin-1 topological term | $1$ (top) | topological term | $G\tilde G$, i.e. $\theta_{\mathrm{QCD}}$ | none, unless electroweak $\theta$ terms are added |

The gauge interaction is inside the spin-1/2 term. With $D_{\imath}$ it is already in the fermion kinetic term. Written separately it is the gauge-interaction rewriting. The six gauge self-interactions are inside the gauge curvatures.

**Index convention.** All spacetime indices are written low as $\imath$ and $\jmath$. Every contracted block names its sum and carries the plain weight $\varepsilon=(1,-1,-1,-1)$; no index is raised. Group indices are low as well, and repeated group indices are summed explicitly.

## The Assembly from the Two Forces

**The density is assembled from the two forces.** Below $M_{\mathrm{VR}}$ the group has two factors, and each contributes the terms its connection and its matter representations allow. The strong force contributes a curvature and a quark current; the electroweak force contributes two curvatures, the chiral fermion currents, the Yukawa block and the scalar block. The five blocks are the regrouping of those contributions by spin.

| block | strong force $\mathrm{SU}(3)_c$ | electroweak force $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ |
|---|---|---|
| $\mathcal L_1$ | $-\tfrac14\sum_a\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}G_{a,\imath\jmath}G_{a,\imath\jmath}$ | $-\tfrac14\sum_a\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}W_{a,\imath\jmath}W_{a,\imath\jmath}-\tfrac14\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}B_{\imath\jmath}B_{\imath\jmath}$ |
| $\mathcal L_{1/2}$ | quark kinetic with $g_sT_aG_{a,\imath}$ | quark and lepton kinetic with $g\tau_aW_{a,\imath}+g_YYB_{\imath}$ |
| $\mathcal L_0$ | none | $\sum_{\imath}\varepsilon_{\imath}(D_{\imath} H)^\dagger(D_{\imath} H)-\lambda(H^\dagger H-v^2/2)^2$ |
| $\mathcal L_{1/2\otimes0}$ | none at tree level | $-\sum_{u,d,e}(y_u\bar Q_L\tilde\omicron_{\mathrm{hgs}} u_R+\dots)+\mathrm{h.c.}$ |
| $\mathcal L_{1,\mathrm{top}}$ | $\frac{\theta g_s^2}{32\pi^2}\sum G\tilde G$ | none, unless electroweak theta terms are added |

**The sum is one density.** Write the strong part $\mathcal L^{s}$ and the electroweak part $\mathcal L_{ew}$. Then
$$
\mathcal L=\mathcal L^{s}+\mathcal L_{ew},
$$
and the five blocks are
$$
\mathcal L_1=\mathcal L_1^{s}+\mathcal L_{1,ew},\quad
\mathcal L_{1/2}=\mathcal L_{1/2}^{s}+\mathcal L_{1/2,ew},\quad
\mathcal L_0=\mathcal L_{0,ew},\quad
\mathcal L_{1/2\otimes0}=\mathcal L_{1/2\otimes0,ew},\quad
\mathcal L_{1,\mathrm{top}}=\mathcal L_{1,\mathrm{top}}^{s}.
$$
The quark kinetic term carries both connections, so the split of $\mathcal L_{1/2}$ is a bookkeeping split of one covariant derivative; the gauge-invariant object is the sum. The table is a ledger of where each term comes from, not a partition into two theories: the quark kinetic term carries both connections, and the gauge-invariant object is the one covariant derivative, not either cell alone.

## The Compact Writing

$$
\mathcal L
=\mathcal L_{1}
+\mathcal L_{1/2}
+\mathcal L_{0}
+\mathcal L_{1/2\otimes0}
+\mathcal L_{1,\mathrm{top}},
$$
with
$$
\begin{aligned}
\mathcal L_{1}&=-\tfrac14\sum_a\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}F_{a,\imath\jmath}F_{a,\imath\jmath},\\
\mathcal L_{1/2}&=-\sum_f\sum_{\imath}\varepsilon_{\imath}\bar{\tilde{Ξ}}_f\,\vec e_{\imath}\,(D_{\imath}\tilde{Ξ}_f)\,\vec e_{\mathrm{spt}(\imath)},\\
\mathcal L_{0}&=\sum_{\imath}\varepsilon_{\imath}(D_{\imath} H)^\dagger(D_{\imath} H)-\lambda\left(H^\dagger H-\frac{v^2}{2}\right)^2,\\
\mathcal L_{1/2\otimes0}&=
-\sum_{u,d,e}\left(y_u\bar Q_L\tilde\omicron_{\mathrm{hgs}} u_R+y_d\bar Q_L H d_R+y_e\bar L_L H e_R\right)\\
&\quad-\sum_{u,d,e}\left(y_u^*\bar u_R\tilde\omicron_{\mathrm{hgs}}^\dagger Q_L+y_d^*\bar d_R H^\dagger Q_L+y_e^*\bar e_R H^\dagger L_L\right),\\
\mathcal L_{1,\mathrm{top}}&=\frac{\theta g_s^2}{32\pi^2}\sum_a\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}G_{a,\imath\jmath}\tilde G_{a,\imath\jmath}.
\end{aligned}
$$

One curvature symbol $F_{a,\imath\jmath}$ stands for all gauge fields. It is the curvature of the connection it belongs to,
$$
F_{a,\imath\jmath}=\partial_{\imath} A_{a,\jmath}-\partial_{\jmath} A_{a,\imath}+g\,f_{abc}A_{b,\imath}A_{c,\jmath},
$$
with $(A_{a,\imath},g,f_{abc})$ equal to $(G_{a,\imath},g_s,f^{\mathrm{SU}(3)}_{abc})$ in the colour factor,
$(W_{a,\imath},g,\varepsilon_{abc})$ in the weak factor and $(B_{\imath},g_Y,0)$ in the hypercharge factor. The last has no
commutator term, because $\mathrm U(1)_Y$ is Abelian; the first two have the triple and quartic self-couplings that the
commutator produces, and those are the vertices of $\mathcal L_1$ that are not written separately. The sign of the
commutator term is the convention tied to the sign of $ig$ in $D_{\imath}$, and nothing in this article depends on it,
because only $\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}F_{a,\imath\jmath}F_{a,\imath\jmath}$ and $\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}G_{a,\imath\jmath}\tilde G_{a,\imath\jmath}$ appear.

The covariant derivative is
$$
D_{\imath}=\partial_{\imath}+ig_s\sum_aT_aG_{a,\imath}+ig\sum_a\tau_aW_{a,\imath}+ig_YYB_{\imath},
$$
with $\tau_a$ the three weak-isospin generators on the doublet, $[\tau_a,\tau_b]=i\varepsilon_{abc}\tau_c$, and in $\mathcal L_0$ the quartic coupling is $\lambda=m_h^2/(2v^2)$.

The gauge-interaction rewriting is not independent:
$$
\mathcal L_{1/2,\mathrm{gi}}
=\mathcal L_{1/2}(D)
-\mathcal L_{1/2}(\partial)
=-\sum_f\sum_{\imath}\varepsilon_{\imath}\bar{\tilde{Ξ}}_f\,\vec e_{\imath}\left(g_s\sum_aG_{a,\imath}T_a+g\sum_aW_{a,\imath}\tau_a+g_YB_{\imath} Y\right)\tilde{Ξ}_f\,\vec e_{\mathrm{spt}(\imath)}.
$$
Here $\mathcal L_{1/2}(\partial)$ is the same block with $D_{\imath}$ replaced by $\partial_{\imath}$. It is the same term written as vertices. Using $D_{\imath}$ shows that the split between the fermion kinetic term and the gauge interaction is artificial: the gauge interaction is already inside $D_{\imath}$. The five-block table therefore places the gauge interaction inside the spin-1/2 term.

This writing shows the five terms and the symmetry content in one display. It hides the separation of the three gauge factors, the physical vector masses and the individual vertices.

## The Unbroken Gauge Basis

$$
\begin{aligned}
\mathcal L_{1}={}&
-\tfrac14\sum_a\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}G_{a,\imath\jmath}G_{a,\imath\jmath}
-\tfrac14\sum_a\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}W_{a,\imath\jmath}W_{a,\imath\jmath}
-\tfrac14\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}B_{\imath\jmath}B_{\imath\jmath},\\
\mathcal L_{1/2}={}&
-\sum_f\sum_{\imath}\varepsilon_{\imath}\bar{\tilde{Ξ}}_f\,\vec e_{\imath}\,(D_{\imath}\tilde{Ξ}_f)\,\vec e_{\mathrm{spt}(\imath)},\\
\mathcal L_{0}={}&
\sum_{\imath}\varepsilon_{\imath}(D_{\imath} H)^\dagger(D_{\imath} H)
-\lambda\left(H^\dagger H-\frac{v^2}{2}\right)^2,\\
\mathcal L_{1/2\otimes0}={}&
-\sum_{u,d,e}\left(y_u\bar Q_L\tilde\omicron_{\mathrm{hgs}} u_R+y_d\bar Q_L H d_R+y_e\bar L_L H e_R\right)\\
&-\sum_{u,d,e}\left(y_u^*\bar u_R\tilde\omicron_{\mathrm{hgs}}^\dagger Q_L+y_d^*\bar d_R H^\dagger Q_L+y_e^*\bar e_R H^\dagger L_L\right),\\
\mathcal L_{1,\mathrm{top}}={}&
\frac{\theta g_s^2}{32\pi^2}\sum_a\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}G_{a,\imath\jmath}\tilde G_{a,\imath\jmath},
\end{aligned}
$$
and
$$
\mathcal L
=\mathcal L_{1}
+\mathcal L_{1/2}
+\mathcal L_{0}
+\mathcal L_{1/2\otimes0}
+\mathcal L_{1,\mathrm{top}}.
$$

This separates the three gauge factors. The curvatures contain the gauge self-interactions, so the triple and quartic vertices are not written separately. The covariant derivative is
$$
D_{\imath}=\partial_{\imath}+ig_s\sum_aT_aG_{a,\imath}+ig\sum_a\tau_aW_{a,\imath}+ig_YYB_{\imath},
$$
and for the Higgs field
$$
D_{\imath} H=\left(\partial_{\imath}+ig\sum_a\tau_aW_{a,\imath}+\tfrac{i}{2}g_YB_{\imath}\right)H.
$$

This writing shows the three gauge factors and the fermion representations. It hides the physical vector masses and the separation into $A$, $Z$ and $W_\pm$.

## The Unitary Gauge

$$
\begin{aligned}
\mathcal L_{1}={}&
-\tfrac14\sum_a\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}G_{a,\imath\jmath}G_{a,\imath\jmath}
-\tfrac14\sum_a\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}W_{a,\imath\jmath}W_{a,\imath\jmath}
-\tfrac14\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}B_{\imath\jmath}B_{\imath\jmath},\\
\mathcal L_{1/2}={}&
-\sum_f\sum_{\imath}\varepsilon_{\imath}\bar{\tilde{Ξ}}_f\,\vec e_{\imath}\,(D_{\imath}\tilde{Ξ}_f)\,\vec e_{\mathrm{spt}(\imath)},\\
\mathcal L_{0}={}&
\sum_{\imath}\varepsilon_{\imath}\tfrac12\partial_{\imath} h\,\partial_{\imath} h
+\sum_{\imath}\varepsilon_{\imath}\tfrac{g^2}{8}(v+h)^2\left(W_{1,\imath}W_{1,\imath}+W_{2,\imath}W_{2,\imath}\right)
+\sum_{\imath}\varepsilon_{\imath}\tfrac18(v+h)^2\left(gW_{3,\imath}-g_YB_{\imath}\right)^2\\
&-\tfrac12m_h^2h^2-\tfrac{m_h^2}{2v}h^3-\tfrac{m_h^2}{8v^2}h^4,\\
\mathcal L_{1/2\otimes0}={}&
-\sum_f m_f\bar{\tilde{Ξ}}_f\tilde{Ξ}_f-\sum_f\tfrac{m_f}{v}h\,\bar{\tilde{Ξ}}_f\tilde{Ξ}_f,\\
\mathcal L_{1,\mathrm{top}}={}&
\frac{\theta g_s^2}{32\pi^2}\sum_a\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}G_{a,\imath\jmath}\tilde G_{a,\imath\jmath},
\end{aligned}
$$
and
$$
\mathcal L
=\mathcal L_{1}
+\mathcal L_{1/2}
+\mathcal L_{0}
+\mathcal L_{1/2\otimes0}
+\mathcal L_{1,\mathrm{top}}.
$$

This is unitary gauge with the gauge sector still in the unbroken basis. The Goldstones are absent. The vector masses are the constant terms of the two $(v+h)^2$ squares; expanding them gives the $W$ and $Z$ masses and the $hVV$ and $hhVV$ couplings. The gauge curvatures still contain the gauge self-interactions.

This writing shows the physical scalar and the absence of the Goldstone fields. It hides the gauge symmetry and the Goldstone origin of the vector masses.

## The Gauge Vertices Expanded

$$
\begin{aligned}
\mathcal L_{1}={}&
\mathcal L_{\mathrm{exp},G}+\mathcal L_{W,\mathrm{exp}}
-\tfrac14\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}B_{\imath\jmath}B_{\imath\jmath},\\
\mathcal L_{1/2}={}&
-\sum_f\sum_{\imath}\varepsilon_{\imath}\bar{\tilde{Ξ}}_f\,\vec e_{\imath}\,(D_{\imath}\tilde{Ξ}_f)\,\vec e_{\mathrm{spt}(\imath)},\\
\mathcal L_{0}={}&
\sum_{\imath}\varepsilon_{\imath}(D_{\imath} H)^\dagger(D_{\imath} H)
-\lambda\left(H^\dagger H-\frac{v^2}{2}\right)^2,\\
\mathcal L_{1/2\otimes0}={}&
-\sum_{u,d,e}\left(y_u\bar Q_L\tilde\omicron_{\mathrm{hgs}} u_R+y_d\bar Q_L H d_R+y_e\bar L_L H e_R\right)\\
&-\sum_{u,d,e}\left(y_u^*\bar u_R\tilde\omicron_{\mathrm{hgs}}^\dagger Q_L+y_d^*\bar d_R H^\dagger Q_L+y_e^*\bar e_R H^\dagger L_L\right),\\
\mathcal L_{1,\mathrm{top}}={}&
\frac{\theta g_s^2}{32\pi^2}\sum_a\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}G_{a,\imath\jmath}\tilde G_{a,\imath\jmath},
\end{aligned}
$$
and
$$
\mathcal L
=\mathcal L_{1}
+\mathcal L_{1/2}
+\mathcal L_{0}
+\mathcal L_{1/2\otimes0}
+\mathcal L_{1,\mathrm{top}},
$$
with
$$
\begin{aligned}
\mathcal L_{\mathrm{exp},G}={}&
-\tfrac14\sum_a\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}(\partial_{\imath} G_{a,\jmath}-\partial_{\jmath} G_{a,\imath})^2\\
&-\tfrac{g_s}{2}\sum_{a,b,c}\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}f_{abc}(\partial_{\imath} G_{a,\jmath}-\partial_{\jmath} G_{a,\imath})G_{b,\imath}G_{c,\jmath}\\
&-\tfrac{g_s^2}{4}\sum_{a,b,c,d,e}\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}f_{abc}f_{ade}G_{b,\imath}G_{c,\jmath}G_{d,\imath}G_{e,\jmath},
\end{aligned}
$$
and
$$
\begin{aligned}
\mathcal L_{W,\mathrm{exp}}={}&
-\tfrac14\sum_a\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}(\partial_{\imath} W_{a,\jmath}-\partial_{\jmath} W_{a,\imath})^2\\
&-\tfrac{g}{2}\sum_{a,b,c}\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}\varepsilon_{abc}(\partial_{\imath} W_{a,\jmath}-\partial_{\jmath} W_{a,\imath})W_{b,\imath}W_{c,\jmath}\\
&-\tfrac{g^2}{4}\sum_{a,b,c,d,e}\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}\varepsilon_{abc}\varepsilon_{ade}W_{b,\imath}W_{c,\jmath}W_{d,\imath}W_{e,\jmath},
\end{aligned}
$$
with the coupling $g$ and the weak structure constants $\varepsilon_{abc}$ standing where $g_s$ and $f_{abc}$ stand,
and
$$
\mathcal L_{B,\mathrm{exp}}
=-\tfrac12\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}(\partial_{\imath} B_{\jmath})(\partial_{\imath} B_{\jmath})
 +\tfrac12\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}(\partial_{\imath} B_{\jmath})(\partial_{\jmath} B_{\imath}),
$$
the Abelian square split into its two contractions, whose derivation is §*The Writing Without Field Strengths*. This
is the full unbroken-basis writing with every gauge vertex visible. It shows the triple and quartic vertices one by one; it hides the compactness of the curvature.

## The Writing Without Field Strengths

**The question.** The field strength is not an independent field. It is a definition applied to the connection,

$$
F_{a,\imath\jmath}=\partial_{\imath} A_{a,\jmath}-\partial_{\jmath} A_{a,\imath}+g\,f_{abc}A_{b,\imath}A_{c,\jmath},
$$

so a density written with curvatures is a density in which that definition has been left unexpanded. Insert it
everywhere and what remains is built from connections, fermions and the scalar, and from nothing else. The question is
what the resulting writing shows that the curvature writing does not, and what it costs.

| block | contains a field strength | which one | what the elimination produces |
|---|---|---|---|
| $\mathcal L_{1}$ | yes | $G_{a,\imath\jmath}$, $W_{a,\imath\jmath}$, $B_{\imath\jmath}$ | kinetic, cubic and quartic pieces per non-Abelian factor; two first-derivative terms for the Abelian factor |
| $\mathcal L_{1/2}$ | no | — | nothing; $D_{\imath}$ holds connections and no curvature |
| $\mathcal L_{0}$ | no | — | nothing; $g$ and $g_Y$ stand in $D_{\imath} H$ and reappear as $M_W=\hat g\,v/2$ and $M_Z=\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,v/2$ |
| $\mathcal L_{1/2\otimes0}$ | no | — | nothing; the block carries no derivative |
| $\mathcal L_{1,\mathrm{top}}$ | yes | $G_{a,\imath\jmath}$ and its dual | a divergence, the Chern–Simons form |

**The count is two of five.** The two blocks that carry a curvature are the two whose terms are built from one. The
other three are built from a connection, from a scalar, or from neither, and they are already written in the form the
substitution produces. So the writing without field strengths is a rewriting of two blocks and not of the density as a
whole; three of the five blocks are the same display in both writings, and that fact is itself a statement about
where the gauge field enters the theory.

**Three levels, and they are three different statements.** *Substitution.* Replace $F$ by the definition wherever it
stands. Nothing is dropped, nothing is integrated, no boundary term appears; the expression is the same expression in
other letters, and calling it "the density without a field strength" is exact at this level and says nothing more.
*Expansion.* Multiply out. For a non-Abelian factor the square produces three pieces — quadratic in the derivatives of
the connection, cubic in the connection, quartic in the connection — and at this level the identity is exact
pointwise, with no total derivative and no boundary condition. For the Abelian factor the cubic and quartic pieces are
absent, because the commutator vanishes, and the quadratic part splits into two contractions. This is the level of
§*The Gauge Vertices Expanded*. *Integration by parts.* Integrate the quadratic piece by parts and obtain a quadratic
form in the connection alone, $B\,\mathcal K\,B$. This level is exact only in the action: the difference from the
expansion is a total derivative, which the density does not annihilate and the integral does. It is the level at which
the operator, its kernel and the count of states become visible, and
[the action article](the-complete-action-of-the-standard-model-the-integral-of-the-density.html) carries that step.
Mixing the three levels is the usual source of error: the expansion is the honest pointwise writing, the quadratic
form is the honest writing of the action, and the substitution is a change of letters that proves nothing.

### The Abelian factor

$$
-\tfrac14\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}B_{\imath\jmath}B_{\imath\jmath}
=-\tfrac12\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}(\partial_{\imath} B_{\jmath})(\partial_{\imath} B_{\jmath})
 +\tfrac12\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}(\partial_{\imath} B_{\jmath})(\partial_{\jmath} B_{\imath}).
$$

The right side is built from the gradient of the connection and from nothing else, and the identity is exact
pointwise. The two terms are the two contractions a two-index object admits, the direct one and the transposed one,
and their difference is the square of the antisymmetric part: this is what the field strength is, written out. The
first term is the one the propagator is built from and the second is the one that makes the quadratic form
transverse, and both are needed — either alone is not the density.

**What the factor loses and what it keeps.** The curvature $B_{\imath\jmath}$ is gauge invariant; neither term on the right
is, and only their combination is. So the Abelian block is the case in which the invariance is a cancellation between
two terms of the same order, and the cancellation is the whole content of the statement $\mathrm U(1)_Y$ is a gauge
theory. In the curvature writing that fact is invisible, because a gauge-invariant object was used to write it.

### The non-Abelian factors

The three pieces are written out in §*The Gauge Vertices Expanded*, for the colour factor and for the weak factor
separately. Read as a table of coefficients, one non-Abelian factor contributes

| piece | coefficient | powers of the connection |
|---|---|---|
| kinetic | $-\tfrac14$ | two, both differentiated |
| cubic | $-\tfrac{g}{2}$ | three, one differentiated |
| quartic | $-\tfrac{g^2}{4}$ | four, none differentiated |

and the three readings that follow are the reason the writing is worth having.

**The interaction is the non-quadraticity.** In the curvature writing the gauge self-interaction is inside one symbol
and the block has one term per factor. In the expanded writing the same factor has three terms, and the two extra ones
are the interaction. There is no separate interaction term and no potential: the cubic and quartic vertices are what
the square of a connection-dependent object does when it is multiplied out, and the only reason they are absent in the
Abelian case is that the commutator is zero there.

**The coupling becomes a coefficient, not a letter inside a symbol.** In $-\tfrac14\sum_a\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}F_{a,\imath\jmath}F_{a,\imath\jmath}$
the number $g$ stands inside the symbol $F$; from the printed density alone a reader cannot see that the theory has a
coupling, nor how the three pieces of the square weigh against one another. In the expansion the coupling is a
coefficient, and one number produces three coefficients in the fixed ratio $1:g:g^2$. That ratio is what "the gauge
group has a single coupling" means, and §*Counting Conventions* states why this article keeps $g$ in $F$ and in
$D_{\imath}$ rather than rescaling it away.

**Gauge invariance becomes a cancellation.** None of the three pieces is separately invariant. The kinetic piece
alone is not, the cubic piece is not, the quartic piece is not; only the sum is, and the invariance of the sum is the
cancellation among the three. In the curvature writing the same cancellation is invisible, because the curvature
transforms homogeneously and its square is invariant on the nose. This is the practical danger of the expanded
writing: a truncation that keeps some pieces and drops others destroys the symmetry, and the dropped piece does not
look like a symmetry-restoring term. The symmetry is a property of the sum and of nothing smaller.

**The Abelian factor is the exception, and only at the level of the action.** For $\mathrm U(1)_Y$ the two writings
differ by a total derivative and the two actions are literally equal, because there are no cubic or quartic pieces to
differ about. For $\mathrm{SU}(3)_c$ and $\mathrm{SU}(2)_L$ the difference between the curvature writing and the
expanded writing is not a total derivative, since the cubic and quartic pieces are not total derivatives. So "the field
strength can be replaced" is true of all three factors as an identity of the density, and the difference it makes is
of a different kind in the two cases.

### The complete density with no field strength

$$
\mathcal L=\mathcal L_{\mathrm{exp},G}+\mathcal L_{W,\mathrm{exp}}+\mathcal L_{B,\mathrm{exp}}
+\mathcal L_{1/2}+\mathcal L_{0}+\mathcal L_{1/2\otimes0}+\mathcal L_{\mathrm{top},\mathrm{CS},1},
$$

with the three expanded gauge blocks as written out in §*The Gauge Vertices Expanded*, and with the three blocks that
carry no curvature restated here so that the display is one object:

$$
\begin{aligned}
\mathcal L_{1/2}&=-\sum_f\sum_{\imath}\varepsilon_{\imath}\bar{\tilde{Ξ}}_f\,\vec e_{\imath}\,(D_{\imath}\tilde{Ξ}_f)\,\vec e_{\mathrm{spt}(\imath)},\\
\mathcal L_{0}&=\sum_{\imath}\varepsilon_{\imath}(D_{\imath} H)^\dagger(D_{\imath} H)-\lambda\left(H^\dagger H-\frac{v^2}{2}\right)^2,\\
\mathcal L_{1/2\otimes0}&=
-\sum_{u,d,e}\left(y_u\bar Q_L\tilde\omicron_{\mathrm{hgs}} u_R+y_d\bar Q_L H d_R+y_e\bar L_L H e_R\right)+\mathrm{h.c.},
\end{aligned}
$$

and with $\mathcal L_{\mathrm{top},\mathrm{CS},1}$ the divergence form of the next paragraph. This is the complete
Standard Model density at dimension four with no field strength anywhere in it. The field content, the gauge group,
the representations, the parameters, the dimension of every operator and the on-shell amplitudes are those of the
density of §*The Unbroken Gauge Basis*; the difference is which quantity is named.

### The topological block as a divergence

This block needs a statement of its own, because its elimination is not a substitution but an identity of a different
kind. With the dual

$$
\tilde G_{a,\imath\jmath}=\tfrac12\sum_{\rho\sigma}\varepsilon_{\imath\jmath\rho\sigma}G_{a,\rho\sigma}
$$

and the Chern–Simons current

$$
K_{a,\imath}=2\sum_{\jmath\rho\sigma}\varepsilon_{\imath\jmath\rho\sigma}
\left(G_{a,\jmath}\partial_\rho G_{a,\sigma}
+\tfrac{g_s}{3}f_{abc}G_{a,\jmath}G_{b,\rho}G_{c,\sigma}\right),
$$

one has

$$
\sum_a\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}G_{a,\imath\jmath}\tilde G_{a,\imath\jmath}=\sum_a\sum_{\imath}\varepsilon_{\imath}\partial_{\imath} K_{a,\imath}.
$$

The identity is exact pointwise, the weight cancels in the pair of indices it multiplies, and the right side contains
no field strength — only connections and their gradients. The density is therefore a total derivative in both
writings; the elimination is what makes the fact visible, because in the curvature writing the left side looks like a
density of the same kind as the others.

**What follows, and what does not.** Because the density is a total derivative, $\theta$ multiplies a surface term and
has no effect on the classical equations of motion in the interior. It does not follow that $\theta$ is unobservable:
the integral of the density over a configuration with a non-trivial bundle is a count of quanta of action, the
instanton number, so the parameter weights sectors and not field values. The distinction is exactly the distinction
between a total derivative and a vanishing integral, and
[the action article](the-complete-action-of-the-standard-model-the-integral-of-the-density.html) draws it.

**One caution.** The current $K_{a,\imath}$ is not gauge invariant, so the divergence form of the block is gauge
invariant only as a whole — which is the status the curvature form has as well, and neither writing is more local than
the other in this block.

## What That Writing Shows, and What It Costs

**It shows five things that the curvature writing hides.**

1. **The vertices.** The cubic and quartic gauge couplings are lines of the expansion, with coefficients $-g_s/2$ and
   $-g_s^2/4$ fixed by the structure constants. They are not separate terms added to a free theory; they are the
   non-quadraticity of one object.
2. **The coupling.** One number produces three coefficients in the fixed ratio $1:g:g^2$, which is what a single gauge
   coupling means and what a rescaled connection would hide behind one $1/g^2$.
3. **The mechanism of invariance.** Gauge invariance of $\mathcal L_1$ is a cancellation among three pieces, none of
   which is invariant. This is why the covariant-gauge form of the theory is always written with the curvature: the
   invariance is then manifest and the cancellation need not be tracked.
4. **The degeneracy of the quadratic form, and with it the count.** The operator $\mathcal K$ of the Abelian factor is
   singular, its kernel is the pure-gauge direction, and gauge fixing is the choice of a complement. The count of
   $2$ for the massless vector and $3$ for the massive one follows from one matrix, as the action article shows.
5. **The boundary character of $\theta$.** The parameter multiplies a divergence, so it acts through the global
   sectors and not through field values. The curvature writing, with $\tilde G$ in it, does not display this.

**It costs four things.**

1. **The homogeneous transformation law.** In the curvature writing $F\mapsto UFU^\dagger$ and the invariance of the
   density is one line. In the connection writing $A\mapsto UAU^\dagger+\tfrac{i}{g}U\partial U^\dagger$: the
   connection transforms inhomogeneously and the invariance has to be verified term by term. The one-line proof that
   a gauge theory is renormalisable is a proof in the curvature writing.
2. **The Lorentz representation content.** $F_{\imath\jmath}$ is the $(1,0)\oplus(0,1)$ of the Lorentz group and carries six
   real numbers, the electric and magnetic amplitudes; $A_{\imath}$ is the $(\tfrac12,\tfrac12)$ and carries four. The
   curvature writing makes the spin content manifest and is the writing in which "spin one" is read off.
3. **The action of the symmetry without derivatives.** In the curvature writing the symmetry acts on $F$ with no
   derivative at all; in the connection writing every gauge transformation carries one. Ward identities, the Noether
   current and the Slavnov–Taylor identities are simpler statements about the curvature.
4. **Nothing else — but the qualification matters.** The Bianchi identity is a definition in this second-order theory
   and an equation of motion only in a first-order one, so no identity is lost here. What is lost is the manifest
   transformation law, the manifest spin content and the derivative-free symmetry, and no physics is lost with them.

## The Mass Eigenbasis

This is the mass basis for gauge bosons and fermions, with the Higgs in unitary gauge.

$$
\begin{aligned}
\mathcal L_{1}={}&
-\tfrac14\sum_a\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}G_{a,\imath\jmath}G_{a,\imath\jmath}
-\tfrac14\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}F_{\imath\jmath}F_{\imath\jmath}
-\tfrac14\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}Z_{\imath\jmath}Z_{\imath\jmath}
-\tfrac12\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}W_{+,\imath\jmath}W_{-,\imath\jmath},\\
\mathcal L_{1/2}={}&
-\sum_{f}\sum_{\imath}\varepsilon_{\imath}\bar{\tilde{Ξ}}_{f}\,\vec e_{\imath}\,(D_{\imath}\tilde{Ξ}_{f})\,\vec e_{\mathrm{spt}(\imath)},\\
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
-\sum_f m_f\bar{\tilde{Ξ}}_f\tilde{Ξ}_f-\sum_f\frac{m_f}{v}h\,\bar{\tilde{Ξ}}_f\tilde{Ξ}_f,\\
\mathcal L_{1,\mathrm{top}}={}&
\frac{\theta g_s^2}{32\pi^2}\sum_a\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}G_{a,\imath\jmath}\tilde G_{a,\imath\jmath},
\end{aligned}
$$
and
$$
\mathcal L
=\mathcal L_{1}
+\mathcal L_{1/2}
+\mathcal L_{0}
+\mathcal L_{1/2\otimes0}
+\mathcal L_{1,\mathrm{top}}.
$$
Here
$$
W_{\pm,\imath\jmath}=D_{\imath} W_{\pm,\jmath}-D_{\jmath} W_{\pm,\imath},
\qquad
D_{\imath} W_{\pm,\jmath}=(\partial_{\imath}\mp ieA_{\imath}\mp ig\cos\theta_W Z_{\imath})W_{\pm,\jmath},
$$
and
$$
F_{\imath\jmath}=\partial_{\imath} A_{\jmath}-\partial_{\jmath} A_{\imath},
\qquad
Z_{\imath\jmath}=\partial_{\imath} Z_{\jmath}-\partial_{\jmath} Z_{\imath}.
$$
The fermion covariant derivative contains $G,A,Z,W_\pm$; the charged current contains the CKM matrix, and the neutral currents are diagonal. This writing shows the physical masses and the $W/Z/\gamma$ separation. It hides the gauge symmetry and the flavour origin of the Yukawa couplings.

## What Is Invariant

The rewritings change the expression, not the theory. The invariant content is:

- the gauge group $\mathrm{SU}(3)\times\mathrm{SU}(2)\times\mathrm U(1)$ and the representations;
- the field content: twelve vectors, twelve fermions, one scalar;
- the parameters: $g_s,g,g_Y,v,m_h$, the nine fermion masses and the four CKM numbers, plus $\theta_{\mathrm{QCD}}$;
- the on-shell $S$-matrix.

The rewritings differ by:

- **field basis:** $B,W_a$ versus $A,Z,W_\pm$; flavour versus mass; Higgs doublet versus $h$ and Goldstones;
- **gauge choice:** unitary versus $R_\xi$; ghosts and Goldstones appear or disappear;
- **grouping:** a sum versus explicit terms; a curvature versus expanded vertices; a curvature versus the connection alone; a covariant derivative versus separate vertices;
- **total derivative:** the $\theta$ term;
- **integration by parts and field redefinitions:** the same $S$-matrix and a different density.

## What Is Not a Rewriting

Adding right-handed neutrinos, a second Higgs doublet, a dark sector, or higher-dimension operators changes the field content or the dimension of the theory. Those are different models, not different writings of this density. The same applies to a different gauge group or a different representation assignment.

## Counting Conventions

**Where the couplings stand.** The three gauge couplings are written into the definitions: $g_s$ into $G_{a,\imath\jmath}$
and $D_{\imath}$, $g$ into $W_{a,\imath\jmath}$ and $D_{\imath}$, $g_Y$ into $B_{\imath\jmath}$ and $D_{\imath}$, once per factor. They are
numbers and not fields, and they are not absorbed into rescaled connections. A rescaled $A/g$ would put one $1/g^2$ in
front of a block and hide the ratio $1:g:g^2$ that the expanded writing displays in
§*The Writing Without Field Strengths*. The group data are separate from the numbers: $f_{abc}$ and
$\varepsilon_{abc}$ are structure constants fixed by the group, $T_a$ and $\tau_a$ are its generators on the
multiplets they act on, and no coupling appears in any of them. So "the coupling is one number" is a statement about
three coefficients of one block, and not about the algebra that multiplies them.

A parameter is a number that multiplies a term, except $\theta_{\mathrm{QCD}}$, which is counted separately. The nine fermion masses and the four CKM numbers are parameters; the vector masses are images of $g,g_Y,v$ and are not. The number of blocks is five.

## Summary

| Block | Name | Compact writing | Expanded writing | Writing without field strengths |
|---|---|---|---|---|
| $\mathcal L_{1}$ | spin-1 term | $-\tfrac14\sum F^2$ | mass eigenstates or expanded vertices | $\mathcal L_{\mathrm{exp},G}+\mathcal L_{W,\mathrm{exp}}+\mathcal L_{B,\mathrm{exp}}$ |
| $\mathcal L_{1/2}$ | spin-1/2 term | $-\sum_f\sum_{\imath}\varepsilon_{\imath}\bar{\tilde{Ξ}}\,\vec e_{\imath}\,(D_{\imath}\tilde{Ξ})\,\vec e_{\mathrm{spt}(\imath)}$ | twelve explicit fields | unchanged |
| $\mathcal L_{0}$ | spin-0 term | $\sum_{\imath}\varepsilon_{\imath}(D_{\imath} H)^\dagger(D_{\imath} H)-\lambda(H^\dagger H-v^2/2)^2$ | $h$ kinetic, $hVV$, $hhVV$, $M_V^2VV$, $h$ mass, $h^3$, $h^4$ | unchanged |
| $\mathcal L_{1/2\otimes0}$ | spin-1/2–spin-0 interaction term | explicit chiral Yukawa | masses and $h\bar ff$ | unchanged |
| $\mathcal L_{1,\mathrm{top}}$ | spin-1 topological term | $\frac{\theta g_s^2}{32\pi^2}G\tilde G$ | explicit $G\tilde G$ | $\tfrac{\theta g_s^2}{32\pi^2}\sum_a\sum_{\imath}\varepsilon_{\imath}\partial_{\imath} K_{a,\imath}$ |

The density is one object. The decomposition is five blocks: four spin blocks plus the $\theta$ term. **The assembly is two forces**: the strong force supplies the colour curvature and the quark current, the electroweak force supplies the two curvatures, the chiral currents, the Yukawa block and the scalar block, and the five blocks are their regrouping by spin. Each block has a compact writing that shows the symmetry and an expanded writing that shows the physical terms. The writings are the map between them.

## Further Reading

- [The Unitary-Gauge Image](the-unitary-gauge-image-the-lineage-of-every-piece-and-where-the-three-goldstones-went.html). The same five blocks in unitary gauge, and where the three Goldstones go.
- [The Gauge Self-Interactions](the-gauge-self-interactions-two-triple-vertices-and-four-quartic-vertices.html). The vertices inside $\mathcal L_1$.
- [The Replacement of the Derivative](the-replacement-of-the-derivative-five-blocks-and-nothing-else.html). The gauge interactions inside $\mathcal L_{1/2}$.
- [The Complete Action of the Standard Model](the-complete-action-of-the-standard-model-the-integral-of-the-density.html). The integral of this density.
- [What the List Omits](what-the-list-omits-ghosts-the-theta-term-neutrino-mass-and-gravity.html). Ghosts, the $\theta$ term, neutrino mass and gravity.
