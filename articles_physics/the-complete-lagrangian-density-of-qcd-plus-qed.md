# __The Complete Lagrangian Density of QCD+QED__

----> <a href="../articles_physics_simplified/the-complete-lagrangian-density-of-qcd-plus-qed_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** This article writes the complete QCD+QED Lagrangian density with every definition in one place. It is the Standard Model's strong and electromagnetic blocks with the weak and scalar sectors deleted. The complete density is five blocks and twelve parameters; the gauge-fixing and ghost terms are not part of it.

**The one-line statement.** Glue, light, matter and angle:
$$
\boxed{
\mathcal L_{\mathrm{QCD+QED}}
=-\frac14\sum_{a,\imath\jmath}G_{a,\imath\jmath}G_{a,\imath\jmath}
-\frac14\sum_{\imath\jmath}F_{\imath\jmath}F_{\imath\jmath}
+\sum_{f=u,d,s,c,b,t}\bar q_f\left(\mathbf D-m_f\right)q_f
+\sum_{\alpha=e,\imath,\tau}\bar\ell_\alpha\left(\mathbf D-m_\alpha\right)\ell_\alpha
+\frac{\theta_{\mathrm{QCD}}g_s^2}{32\pi^2}\sum_{a,\imath\jmath}G_{a,\imath\jmath}\tilde G_{a,\imath\jmath}.
}
$$

**Where this sits.** It collects the results of [The Density and the Action of QCD+QED](the-density-and-the-action-of-qcd-plus-qed-two-curvatures-one-dirac-term-and-the-theta-term.html) and [The Gauge Self-Interactions](the-gauge-self-interactions-of-qcd-plus-qed-the-gluon-triple-and-quartic-vertices-and-no-photon-self-coupling.html). The field equation follows in [The Field Equation of QCD+QED](the-field-equation-of-qcd-plus-qed-yang-mills-with-a-colour-current-and-maxwell-with-an-electric-current.html).

## Definitions

**Connections and curvatures.** With $a=1,\dots,8$ and $T_{a}=\lambda_{a}/2$ the Gell-Mann generators,
$$
G_{a,\imath\jmath}=\partial_{\imath} G_{a,\jmath}-\partial_{\jmath} G_{a,\imath}+g_s f_{abc}G_{b,\imath} G_{c,\jmath},
\qquad
F_{\imath\jmath}=\partial_{\imath} A_{\jmath}-\partial_{\jmath} A_{\imath}.
$$
The structure constants satisfy $[T_{a},T_{b}]=if_{abc}T_{c}$ and $\mathrm{Tr}(T_{a}T_{b})=\tfrac12\delta_{ab}$.

**Covariant derivative.** On quarks, with colour index $i=1,2,3$ and charge $Q_f$,
$$
(D_{\imath} q_f)_i=\left(\delta_{ij}\partial_{\imath}-i g_s T_{a,ij}G_{a,\imath}-i e Q_f\delta_{ij}A_{\imath}\right)q_{f,j}.
$$
On charged leptons, which are colour singlets,
$$
D_{\imath}\ell_\alpha=\left(\partial_{\imath}-i e Q_\alpha A_{\imath}\right)\ell_\alpha,\qquad Q_\alpha=-1.
$$
The quark charges are $Q_{u,c,t}=+\tfrac23$ and $Q_{d,s,b}=-\tfrac13$.

**Dual field strength and theta.**
$$
\tilde G_{a,\imath\jmath}=\tfrac12\sum_{\rho\sigma}\varepsilon_{\imath\jmath\rho\sigma}G_{a,\rho\sigma},
\qquad
\theta_{\mathrm{QCD}}\in\mathbb R,\quad \text{period }2\pi.
$$
The normalisation $g_s^2/(32\pi^2)$ makes the theta term's integral $32\pi^2$ times an integer, so the theta action is $\theta_{\mathrm{QCD}}$ times the topological charge.

**Masses and couplings.** The nine masses are $m_u,m_d,m_s,m_c,m_b,m_t,m_e,m_\mu,m_\tau>0$. The two couplings are $g_s>0$ and $e>0$. $N_c=3$ is fixed. There is no scalar, no weak boson, no neutrino and no CKM matrix.

## Block Structure

| Block | Name | Expression | Coefficient count |
|---|---|---|---:|
| $\mathcal L_G$ | colour curvature square | $-\tfrac14G_{a,\imath\jmath}G_{a,\imath\jmath}$ | $g_s$ inside curvature |
| $\mathcal L_A$ | photon curvature square | $-\tfrac14F_{\imath\jmath}F_{\imath\jmath}$ | $e$ inside $D_{\imath}$ |
| $\mathcal L_q$ | quark Dirac term | $\sum_f\bar q_f(\mathbf D-m_f)q_f$ | six masses |
| $\mathcal L_\ell$ | lepton Dirac term | $\sum_\alpha\bar\ell_\alpha(\mathbf D-m_\alpha)\ell_\alpha$ | three masses |
| $\mathcal L_\theta$ | theta term | $\theta_{\mathrm{QCD}}g_s^2/(32\pi^2)G_{a}\tilde G_{a}$ | one angle |

**Expanded vertices.** The density contains:
- the gluon propagator inverse, the three-gluon vertex $\propto g_s f_{abc}$ and the four-gluon vertex $\propto g_s^2$;
- the photon propagator inverse and no photon self-vertex;
- the quark–gluon vertex $-g_s\sum_{\imath}\varepsilon_{\imath}\bar q\mathbf{g}_{\imath} T_{a} q\,G_{a,\imath}$ and the quark–photon vertex $-eQ_f\sum_{\imath}\varepsilon_{\imath}\bar q\mathbf{g}_{\imath} q\,A_{\imath}$;
- the lepton–photon vertex $-eQ_\alpha\sum_{\imath}\varepsilon_{\imath}\bar\ell\mathbf{g}_{\imath}\ell A_{\imath}$;
- the nine mass terms $-\sum m\bar\psi\psi$;
- the theta term, a total derivative.

**Not in the density.** Gauge fixing and ghosts:
$$
\mathcal L_{\mathrm{gf}}=-\frac1{2\zeta}\sum_a\big(\partial_{\imath} G_{a,\imath}\big)^2-\frac1{2\xi}\big(\partial_{\imath} A_{\imath}\big)^2,
\qquad
\mathcal L_{\mathrm{ghost}}=\sum_a\bar c_{a}(-\partial^2)c_{a}+\cdots,
$$
are added by the promotion and are not physical. Their role is to make the quadratic kernels invertible; they appear in [The Promotion of the Quark-Gluon-Photon System](the-promotion-of-the-quark-gluon-photon-system-mode-expansions-gauge-fixing-and-the-ghosts.html).

## Biquaternion Writing

The biquaternion algebra writes the spacetime-spinor part compactly:
$$
\mathcal L_q+\mathcal L_\ell
=\sum_{\psi}\bar\psi\left(\sum_{\imath}\varepsilon_{\imath} L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}D_{\imath}-m_\psi\right)\psi,
$$
with the colour index inert and $D_{\imath}$ carrying both internal connections. The two curvature squares are written as in the QCD and QED parent articles; the colour octet is transcribed because the algebra has no $\mathfrak{su}(3)$, while the photon connection and charge matrix are the algebra's $\mathrm{U}(1)$ data. The sign rule $\sum_{\imath} X_{\imath} Y_{\imath}=-X\cdot Y$ applies throughout.

## Comparison With the Parent

The complete Standard Model density in [The Complete Lagrangian Density of the Standard Model](../articles_physics/the-complete-lagrangian-density-of-the-standard-model.html) contains the same five blocks plus the weak and scalar blocks. Deleting the weak bosons, scalar, symmetry breaking, Yukawa terms, neutrinos and CKM matrix leaves exactly the displayed density, with the charged leptons and quarks as Dirac fields and their masses as Dirac parameters. Nothing in the displayed density introduces a field or term absent from the parent.

## Checks

**Parameter count.** $g_s,e$ (2) $+$ nine masses (9) $+$ $\theta_{\mathrm{QCD}}$ (1) $=12$.

**Field count.** $8$ gluons $+1$ photon $=9$ gauge fields; six quark Dirac species with colour plus three charged-lepton Dirac species $=9$ species.

**Gauge invariance.** Both curvature squares are invariant; the Dirac terms are invariant under $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$; the mass terms are invariant because the fermions are vector-like; the theta term is a total derivative of a gauge-invariant density.

**Absence checks.** No $W_{\pm}$, $Z$, scalar doublet, Yukawa coupling, neutrino or CKM entry appears. No photon self-coupling appears. No gluon or photon mass term appears. No four-fermion operator appears at dimension four.

## Summary

The complete QCD+QED density is two curvature squares, two covariant Dirac terms (six coloured quarks and three charged leptons) with nine Dirac masses, and the theta term. Its parameters are $g_s$, $e$, the nine masses and $\theta_{\mathrm{QCD}}$. It is the parent Standard Model density with the weak and scalar rows deleted; gauge fixing and ghosts are not part of it.

## Extended Review: Derivation, Limits, and Consistency

This article collects the complete Lagrangian density in one boxed expression with every definition beside it. It contains two curvature squares, the covariant Dirac term for six coloured quarks and three charged leptons, the nine mass terms inside those Dirac operators, and the theta term, with twelve parameters and no scalar or weak content.

On the derivation side, the logic is the gauge principle followed by the census. One writes the most general local density of dimension four that is invariant under $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$, allows the nine charged Dirac species their colour and electric charges, and includes every renormalisable term compatible with the field content. The curvature squares are forced by the kinetic terms, the covariant Dirac bilinears are forced by minimal coupling, the nine mass terms are permitted because the retained representations are vector-like, and the theta term is the single dimension-four total derivative in the colour sector. Nothing else survives: no second scalar, no four-fermion term at dimension four, no gauge-field mass term, and no mixing between the two gauge curvatures. The classification is the complete answer to a finite enumeration problem.

Conventions matter more in this calculation than in a numerical estimate. The generators are normalised by $\mathrm{Tr}(T_{a}T_{b})=\tfrac12\delta_{ab}$, the curvature is $G_{a,\imath\jmath}=\partial_{\imath} G_{a,\jmath}-\partial_{\jmath} G_{a,\imath}+g_s f_{abc}G_{b,\imath} G_{c,\jmath}$, and the theta term uses $\tilde G_{a,\imath\jmath}=\tfrac12\sum_{\rho,\sigma}\varepsilon_{\imath\jmath\rho\sigma}G_{a,\rho\sigma}$. A change of generator normalisation rescales $g_s$ and every colour trace together, leaving physical ratios unchanged. A change of theta normalisation would change the period of the angle, so the conventional period $2\pi$ is part of the parameter's definition. The metric signature changes index placement and signs of summed pairs, not the operator content or the parameter count.

Field-by-field bookkeeping is the cleanest audit of the census. The gauge sector contributes eight adjoint colour fields and one real abelian vector: nine Lorentz vectors and eighteen massless physical polarisations. The matter sector contributes six quark Dirac species, each a colour triplet, and three charged-lepton Dirac species, each a colour singlet: nine Dirac species, eighteen particle-antiparticle helicity labels before masses and thirty-six massive one-particle states after masses. The discrete data — three colours, quark charges $+\tfrac23$ and $-\tfrac13$, lepton charge $-1$ — are not continuous parameters. The continuous list is exactly $g_s$, $e$, the nine masses, and $\theta_{\mathrm{QCD}}$, giving twelve. Any different count has included a derived scale such as $\Lambda_{\mathrm{QCD}}$, a group constant such as $N_c=3$, or a redundant coupling absorbed by a field redefinition.

The boundary of the category is equally important. Every statement must reduce to the QCD or QED parent when the other sector is switched off, and to the Standard Model when the deleted weak, scalar, neutrino, and flavour-mixing data are restored. The deletion is not a dynamical decoupling limit with a new scalar left behind: it is the restriction of the field list and symmetry group. That is why the retained fermions are vector-like, why their masses are Dirac parameters, why there is no Goldstone mode, and why the axial anomaly survives as a real quantum effect even though the mixed vector anomalies cancel.

It is useful to separate three questions that are often conflated in a field-list article: which fields exist, which symmetries act on them, and which parameters are independent. The field list is fixed by the representation content of $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$; the symmetry group is fixed by the gauge principle and by the choice of representations; the parameter list is fixed by the census of gauge-invariant dimension-four operators plus the topological angle. A reader who changes one of the three must redo the others, because the three are linked by gauge invariance. For example, adding a coloured scalar would enlarge the field list and add a scalar quartic and mass, but it would also add a new contribution to the colour beta function and a new gauge-invariant operator to the census. Deleting the gluon would remove the theta angle and the colour axial anomaly along with the colour coupling.

The distinction between a parameter and a derived quantity is especially sharp here. The two couplings and nine masses are inputs that must be measured or fixed by matching; $\theta_{\mathrm{QCD}}$ is a dimensionless angle whose periodicity follows from the topology of the colour gauge group; $\Lambda_{\mathrm{QCD}}$ is generated by dimensional transmutation and is not an independent entry. The group constants $N_c=3$, $C_F=4/3$, $C_A=3$, and $T_F=1/2$ are fixed by the representation and normalisation, while the electric charges are quantised discrete data of the retained fermions. A careful count therefore lists only $2+9+1=12$ continuous parameters and treats every other number as either discrete data, a convention, or a derived scale.

The boxed expression is checked by expanding each block in components and comparing with the separate articles. The colour curvature square gives the gluon kinetic term and the two self-vertices; the photon curvature square gives the photon kinetic term and no self-vertex; the quark Dirac operator $\mathbf D-m_f$ with $D_{\imath}=\partial_{\imath}-ig_sT_{a}G_{a,\imath}-ieQ_fA_{\imath}$ gives the free quark kinetic term, the quark–gluon vertex and the quark–photon vertex; the charged-lepton operator with $D_{\imath}=\partial_{\imath}-ieQ_\alpha A_{\imath}$ gives the lepton kinetic term and the lepton–photon vertex. The theta term is written with $\tilde G_{a,\imath\jmath}=\tfrac12\sum_{\rho,\sigma}\varepsilon_{\imath\jmath\rho\sigma}G_{a,\rho\sigma}$ and coefficient $\theta_{\mathrm{QCD}}g_s^2/(32\pi^2)$, so its integral is an integer multiple of $2\pi$ times the coupling factor. The covariant derivative on quarks carries both connections; on leptons it carries only the abelian connection; the colour index is contracted within each quark bilinear. The sign and normalisation conventions are the same as in the parent articles: $\mathrm{Tr}(T_{a}T_{b})=\tfrac12\delta_{ab}$, the metric contractions follow the sign rule, and the sum over flavour runs over $u,d,s,c,b,t$ while the lepton sum runs over $e,\mu,\tau$. No gauge-fixing or ghost term appears in the box because those are not part of the classical density. The mass parameters are positive Dirac masses; the theta parameter is real with period $2\pi$.

### Consistency Audit

| Check | What is verified | Result in this article |
|---|---|---|
| Field content | gauge fields, fermion species, colour and charge assignments | nine gauge fields (eight gluons, one photon) and nine charged Dirac species; discrete colour and charge data as stated above |
| Parameter count | couplings, masses, angle; no derived scale counted | twelve continuous parameters: $g_s$, $e$, nine masses, and $\theta_{\mathrm{QCD}}$ |
| Gauge invariance | curvature squares, covariant Dirac terms, mass terms, theta term | every retained term is invariant under $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$ |
| Limits | $g_s\to0$, $e\to0$, both to zero; QCD and QED parents | reduce to the stated parent or particular case |
| Forbidden content | weak bosons, scalar doublet, Yukawa terms, neutrinos, flavour mixing | absent except in statements of what is deleted |
| Quantum checks | vector anomalies, axial anomaly, beta signs, Ward/Slavnov–Taylor identities | vector anomalies cancel; axial anomaly remains; signs as stated |

Three independent limits organise consistency. Setting $g_s=0$ removes the colour interaction while retaining the photon and the charged spectrum; setting $e=0$ removes the electromagnetic interaction while retaining the colour octet and its self-couplings; setting both to zero leaves the free layer with nine massless vectors and nine massive Dirac fermions. The theta angle is a colour topological parameter and disappears with the gluon field. In each limit the parameter count drops by the expected number of couplings, while the discrete colour and charge assignments remain bookkeeping labels.

Another check is operator uniqueness at dimension four. The two curvature squares are the only gauge-invariant four-derivative structures; the Dirac kinetic terms are the only fermion bilinears with one derivative; the mass terms are the only Lorentz scalars formed from one left and one right field; and the theta term is the only total derivative not fixed as the divergence of a gauge-covariant current alone. There is no dimension-four operator mixing colour and electromagnetic field strengths, because the only singlet contractions vanish by the tracelessness of the generators and the abelian curvature is colour-neutral. A term such as $G_{a,\imath\jmath}F_{\imath\jmath}$ would require a colour octet source, which the photon does not supply.

Finally, the quantum numbers of the retained fields close under the gauge group without additional matter. A quark triplet with charge $Q_f$ and its Dirac conjugate are in the same colour representation, so the mass bilinear is invariant and no scalar is needed to pair them. The charged lepton is a colour singlet with the same structure. Consequently the gauge anomalies of the vector currents cancel between left and right for each Dirac species, while the axial anomaly remains and is accounted for by the triangle diagram. This is the structural reason the category is anomaly-free without a Green–Schwarz term, extra fermions, or a scalar sector.

### Worked Checks and Exercises

1. **Counting check.** Count the blocks: two curvature squares, one quark Dirac term, one lepton Dirac term, one theta term. Count the parameters: two couplings, nine masses, one angle. Reproduce the count from the terms displayed in the article and explain why the derived scale $\Lambda_{\mathrm{QCD}}$, the group constant $N_c=3$, and the normalisation constants are not parameters.
2. **Limit check.** Set $g_s=0$ and remove the theta term: the density reduces to QED with six quark species that have become electrically charged colour labels and three charged leptons. Set $e=0$: it reduces to QCD with six quarks and no lepton coupling. Identify which terms disappear and which discrete labels remain, then compare with the corresponding QCD, QED, or free-layer article.
3. **Boundary and review check.** Verify that no retained equation contains a scalar, weak boson, neutrino, Yukawa, or flavour-mixing entry. If a sentence mentions such an object, it must be stating only what is deleted or comparing with the Standard Model parent.

### Relation to the Rest of the Category

The article is the reference summary for [The Density and Action](the-density-and-the-action-of-qcd-plus-qed-two-curvatures-one-dirac-term-and-the-theta-term.html), [The Gauge Self-Interactions](the-gauge-self-interactions-of-qcd-plus-qed-the-gluon-triple-and-quartic-vertices-and-no-photon-self-coupling.html), and [The Field Equation](the-field-equation-of-qcd-plus-qed-yang-mills-with-a-colour-current-and-maxwell-with-an-electric-current.html). Its parent comparison is [The Complete Lagrangian Density of the Standard Model](../articles_physics/the-complete-lagrangian-density-of-the-standard-model.html).

The review standard for this article is agreement with the two parent descriptions: [the QCD category](../physics.html#biquaternion-universe-quantum-chromodynamics-qcd) and [the QED category](../physics.html#biquaternion-universe-quantum-electrodynamics-qed), together with the full Standard Model comparison in [The Complete Lagrangian Density of the Standard Model](../articles_physics/the-complete-lagrangian-density-of-the-standard-model.html). The article is complete when every displayed equation is fixed by those definitions, every number is either derived or clearly labelled as an input or a corner approximation, and every cross-link points to an existing article in the corpus.

## Further Reading

- [The Complete Lagrangian Density of the Standard Model](../articles_physics/the-complete-lagrangian-density-of-the-standard-model.html) — the parent with every block.
- [The Density and the Action of QCD+QED](the-density-and-the-action-of-qcd-plus-qed-two-curvatures-one-dirac-term-and-the-theta-term.html) — block-by-block discussion.
- [The Gauge Self-Interactions of QCD+QED](the-gauge-self-interactions-of-qcd-plus-qed-the-gluon-triple-and-quartic-vertices-and-no-photon-self-coupling.html) — the expanded gauge vertices.
- [The Field Equation of QCD+QED](the-field-equation-of-qcd-plus-qed-yang-mills-with-a-colour-current-and-maxwell-with-an-electric-current.html) — the equations this density implies.
