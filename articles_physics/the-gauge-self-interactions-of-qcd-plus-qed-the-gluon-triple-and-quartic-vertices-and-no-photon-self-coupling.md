# __The Gauge Self-Interactions of QCD+QED: The Gluon Triple and Quartic Vertices and No Photon Self-Coupling__

----> <a href="../articles_physics_simplified/the-gauge-self-interactions-of-qcd-plus-qed-the-gluon-triple-and-quartic-vertices-and-no-photon-self-coupling_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** The gauge self-interactions of QCD+QED are entirely those of the colour octet: a three-gluon vertex and a four-gluon vertex, both inside the square of the non-abelian curvature. The photon has no self-coupling of any kind at dimension four, and there is no mixed photon–gluon self-coupling. Expanding the two curvature squares is the whole derivation.

**The one-line statement.** The commutator term $g_s f_{abc}G_{b,\imath} G_{c,\jmath}$ in $G_{a,\imath\jmath}$ produces one cubic and one quartic gluon vertex with coefficients fixed in the ratio $1:g_s:g_s^2$; the abelian curvature has no commutator, so the photon is free of self-interaction.

**Where this sits.** This article expands the gauge blocks of [The Density and the Action of QCD+QED](the-density-and-the-action-of-qcd-plus-qed-two-curvatures-one-dirac-term-and-the-theta-term.html). It is the vertex-level companion to the QCD article [The Gauge Self-Interactions](../articles_physics/the-gauge-self-interactions-two-triple-vertices-and-four-quartic-vertices.html). It writes only the tree-level vertices contained in the classical density; the ghost–gluon vertex belongs to the promotion and is treated in [The Promotion of the Quark-Gluon-Photon System](the-promotion-of-the-quark-gluon-photon-system-mode-expansions-gauge-fixing-and-the-ghosts.html).

## The Curvature Square Expanded

Write the colour curvature as two pieces,
$$
G_{a,\imath\jmath}=G_{a,\imath\jmath}^{(1)}+G_{a,\imath\jmath}^{(2)},
\qquad
G_{a,\imath\jmath}^{(1)}=\partial_{\imath} G_{a,\jmath}-\partial_{\jmath} G_{a,\imath},
\qquad
G_{a,\imath\jmath}^{(2)}=g_s f_{abc}G_{b,\imath} G_{c,\jmath}.
$$
Then
$$
-\frac14\sum_{a,\imath\jmath}G_{a,\imath\jmath}G_{a,\imath\jmath}
=-\frac14\sum G^{(1)}G^{(1)}-\frac12\sum G^{(1)}G^{(2)}-\frac14\sum G^{(2)}G^{(2)}.
$$

**The first piece.** Quadratic in $G$ with two derivatives. In momentum space its kernel is $k^2\delta_{\imath\jmath}-k_{\imath} k_{\jmath}$ times the colour delta, the inverse gluon propagator. It is identical in form to the photon's inverse propagator.

**The second piece.** One derivative and three fields: the three-gluon vertex. The coefficient is fixed by the cross-term factor $\tfrac12$ and the $g_s$ in $G^{(2)}$, so the vertex is linear in $g_s$ and carries the colour tensor $f_{abc}$.

**The third piece.** No derivatives and four fields: the four-gluon vertex. The coefficient is $g_s^2$ and the colour tensor is a combination of products $f_{abe}f_{cde}$ with the three pairings of the four legs.

**Why the split is not a choice.** The three pieces have different numbers of derivatives and different powers of the fields. No field redefinition can move weight between them. The only freedom is the overall normalisation of $G_{a,\imath}$, fixed by the canonical normalisation of the quadratic term.

## The Three-Gluon Vertex

With all momenta incoming, the vertex for legs $(a,\mu)$, $(b,\nu)$, $(c,\rho)$ is
$$
g_s f_{abc}\Big[(p_1-p_2)_\rho\,\delta_{\imath\jmath}+(p_2-p_3)_{\imath}\,\delta_{\jmath\rho}+(p_3-p_1)_{\jmath}\,\delta_{\rho\imath}\Big],
$$
up to the overall momentum-space factor $i$ carried by the Feynman rule. The colour factor is antisymmetric in $a,b,c$; the Lorentz structure is antisymmetric under exchange of two legs, as required by Bose symmetry for three identical gluons. Flipping $g_s\to-g_s$ flips this vertex; it is an odd vertex.

**Why there is no three-photon vertex.** The abelian curvature is linear in $A_{\imath}$, so its square is quadratic in $A$ and contains no cubic term. Equivalently, the photon is neutral under its own $\mathrm{U}(1)$: the commutator of two $\mathrm{U}(1)$ connections vanishes. No term $A^3$ is gauge invariant with a single abelian connection.

## The Four-Gluon Vertex

For legs $(a,\mu)$, $(b,\nu)$, $(c,\rho)$, $(d,\sigma)$, the vertex is
$$
-ig_s^2\Big[
f_{abe}f_{cde}\big(\delta_{\imath\rho}\delta_{\jmath\sigma}-\delta_{\imath\sigma}\delta_{\jmath\rho}\big)
+f_{ace}f_{bde}\big(\delta_{\imath\jmath}\delta_{\rho\sigma}-\delta_{\imath\sigma}\delta_{\jmath\rho}\big)
+f_{ade}f_{bce}\big(\delta_{\imath\jmath}\delta_{\rho\sigma}-\delta_{\imath\rho}\delta_{\jmath\sigma}\big)
\Big].
$$
It is even in $g_s$. Its colour structures are the three pairings of the four adjoint legs; the two independent colour tensors are linked by the Jacobi identity, which is why the vertex is often written with two structures and a swapped term.

**Why there is no four-photon vertex.** The photon kinetic term is quadratic in $A$ and contains no $A^4$ term. A term like $(A_{\imath} A_{\imath})^2$ would have dimension four but is not gauge invariant under $A_{\imath}\mapsto A_{\imath}+\partial_{\imath}\Lambda$; its gauge variation cannot be cancelled by any other dimension-four term. Hence the classical photon has no self-interaction.

**Why there is no mixed vertex.** A term $A_{\imath} G_{a,\jmath} G_{b,\rho}$ would require a colour tensor carrying a free adjoint index and an electromagnetic field; gauge invariance of the $\mathrm{U}(1)$ factor requires the colour part to be a singlet, and no adjoint singlet exists. Because the two factors commute and $Q$ is the identity in colour, a single photon cannot couple to two gluons through a dimension-four local term.

## Loop-Induced Photon Self-Interactions and the Boundary

The absence of a photon self-coupling is a statement about the **dimension-four classical density**. At higher order the photon does self-interact through a closed charged-fermion loop: the Euler–Heisenberg effective Lagrangian contains terms quartic in $F$ with coefficient proportional to $(2\pi\alpha_u)^{2}/m^4$, suppressed by four powers of a fermion mass. This is an effective-theory operator, not a missing term of the dimension-four density. Its structure and coefficient are treated in [The Effective Theory of QCD+QED](the-effective-theory-of-qcd-plus-qed-chiral-perturbation-theory-euler-heisenberg-and-the-matching-at-the-decoupling-scale.html). Likewise, loop-induced mixed photon–gluon couplings exist in the effective theory, suppressed by the scale of the heavy fermions integrated out.

**Gauge invariance of the sum.** None of the three pieces of the gluon curvature square is separately gauge invariant. The quadratic, cubic and quartic terms each transform into the others; their sum is invariant. This is why the curvature writing is used for the classical density: the invariance is manifest before expansion, and a truncation that keeps some vertices and drops others destroys the symmetry.

## Colour Factors and Coupling Ratio

The colour arithmetic is the QCD parent's:
$$
f_{acd}f_{bcd}=C_A\delta_{ab},\quad C_A=3,\qquad
\mathrm{tr}(T_{a}T_{b})=\tfrac12\delta_{ab},\qquad
C_F=\frac43,\qquad T_R=\tfrac12.
$$
The three-gluon vertex carries one $f_{abc}$, the four-gluon vertex carries two structure constants, and the fermion–gluon vertex carries one $T_{a}$. The fixed ratio of coefficients is $1:g_s:g_s^2$ for quadratic, cubic and quartic respectively, which is the operational meaning of "one coupling per factor".

**The abelian limit.** Setting $f_{abc}=0$ deletes the cubic and quartic pieces and leaves Maxwell's quadratic photon term; setting $g_s=0$ in the colour sector leaves eight free gluons. This is the term-count comparison between the two factors: three terms in the colour curvature square, one in the electromagnetic.

## Checks

**Vertex count.** Two gluon self-vertices: cubic and quartic. Zero photon self-vertices. Zero mixed self-vertices at dimension four.

**Colour tensor check.** Cubic: antisymmetric $f_{abc}$, consistent with Bose symmetry. Quartic: symmetric under exchange of leg pairs, with the three $f f$ contractions satisfying the Jacobi identity.

**Coupling-power check.** Cubic $\propto g_s$; quartic $\propto g_s^2$; quadratic inverse propagator independent of $g_s$ after canonical normalisation. Flipping $g_s\to-g_s$ changes odd vertices only.

**Abelian check.** $f_{abc}\to0$ leaves $-\tfrac14F_{\imath\jmath}F_{\imath\jmath}$ with no self-coupling, matching QED.

**Ghost check.** The ghost–gluon vertex is outside the classical density and is treated in the promotion; it is not a fourth classical gluon self-interaction.

## Summary

The gauge self-interactions of QCD+QED are the cubic and quartic gluon vertices obtained by expanding $-\tfrac14G_{a,\imath\jmath}G_{a,\imath\jmath}$ with $G_{a,\imath\jmath}=\partial_{\imath} G_{a,\jmath}-\partial_{\jmath} G_{a,\imath}+g_s f_{abc}G_{b,\imath} G_{c,\jmath}$. Their coefficients are fixed in the ratio $1:g_s:g_s^2$ by the single colour coupling. The photon curvature is abelian, so there is no three-photon or four-photon vertex and no mixed photon–gluon vertex at dimension four; photon self-interactions appear only in the loop-induced Euler–Heisenberg effective theory. Gauge invariance holds only for the sum of the three pieces of the curvature square.

## Extended Review: Derivation, Limits, and Consistency

Expanding the curvature squares shows that the colour sector has three-gluon and four-gluon self-vertices with coefficients fixed by $g_s$ and $f_{abc}$, while the photon sector has no self-vertex because $\mathrm{U}(1)_{\mathrm{em}}$ is abelian. There is no photon–gluon mixing vertex.

On the derivation side, the logic is the gauge principle followed by the census. One writes the most general local density of dimension four that is invariant under $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$, allows the nine charged Dirac species their colour and electric charges, and includes every renormalisable term compatible with the field content. The curvature squares are forced by the kinetic terms, the covariant Dirac bilinears are forced by minimal coupling, the nine mass terms are permitted because the retained representations are vector-like, and the theta term is the single dimension-four total derivative in the colour sector. Nothing else survives: no second scalar, no four-fermion term at dimension four, no gauge-field mass term, and no mixing between the two gauge curvatures. The classification is the complete answer to a finite enumeration problem.

Conventions matter more in this calculation than in a numerical estimate. The generators are normalised by $\mathrm{tr}(T_{a}T_{b})=\tfrac12\delta_{ab}$, the curvature is $G_{a,\imath\jmath}=\partial_{\imath} G_{a,\jmath}-\partial_{\jmath} G_{a,\imath}+g_s f_{abc}G_{b,\imath} G_{c,\jmath}$, and the theta term uses $\tilde G_{a,\imath\jmath}=\tfrac12\sum_{\rho,\sigma}\varepsilon_{\imath\jmath\rho\sigma}G_{a,\rho\sigma}$. A change of generator normalisation rescales $g_s$ and every colour trace together, leaving physical ratios unchanged. A change of theta normalisation would change the period of the angle, so the conventional period $2\pi$ is part of the parameter's definition. The metric signature changes index placement and signs of summed pairs, not the operator content or the parameter count.

Field-by-field bookkeeping is the cleanest audit of the census. The gauge sector contributes eight adjoint colour fields and one real abelian vector: nine Lorentz vectors and eighteen massless physical polarisations. The matter sector contributes six quark Dirac species, each a colour triplet, and three charged-lepton Dirac species, each a colour singlet: nine Dirac species, eighteen particle-antiparticle helicity labels before masses and thirty-six massive one-particle states after masses. The discrete data — three colours, quark charges $+\tfrac23$ and $-\tfrac13$, lepton charge $-1$ — are not continuous parameters. The continuous list is exactly $g_s$, $e$, the nine masses, and $\theta_{\mathrm{QCD}}$, giving twelve. Any different count has included a derived scale such as $\Lambda_{\mathrm{QCD}}$, a group constant such as $N_c=3$, or a redundant coupling absorbed by a field redefinition.

The boundary of the category is equally important. Every statement must reduce to the QCD or QED parent when the other sector is switched off, and to the Standard Model when the deleted weak, scalar, neutrino, and flavour-mixing data are restored. The deletion is not a dynamical decoupling limit with a new scalar left behind: it is the restriction of the field list and symmetry group. That is why the retained fermions are vector-like, why their masses are Dirac parameters, why there is no Goldstone mode, and why the axial anomaly survives as a real quantum effect even though the mixed vector anomalies cancel.

It is useful to separate three questions that are often conflated in a field-list article: which fields exist, which symmetries act on them, and which parameters are independent. The field list is fixed by the representation content of $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$; the symmetry group is fixed by the gauge principle and by the choice of representations; the parameter list is fixed by the census of gauge-invariant dimension-four operators plus the topological angle. A reader who changes one of the three must redo the others, because the three are linked by gauge invariance. For example, adding a coloured scalar would enlarge the field list and add a scalar quartic and mass, but it would also add a new contribution to the colour beta function and a new gauge-invariant operator to the census. Deleting the gluon would remove the theta angle and the colour axial anomaly along with the colour coupling.

The distinction between a parameter and a derived quantity is especially sharp here. The two couplings and nine masses are inputs that must be measured or fixed by matching; $\theta_{\mathrm{QCD}}$ is a dimensionless angle whose periodicity follows from the topology of the colour gauge group; $\Lambda_{\mathrm{QCD}}$ is generated by dimensional transmutation and is not an independent entry. The group constants $N_c=3$, $C_F=4/3$, $C_A=3$, and $T_F=1/2$ are fixed by the representation and normalisation, while the electric charges are quantised discrete data of the retained fermions. A careful count therefore lists only $2+9+1=12$ continuous parameters and treats every other number as either discrete data, a convention, or a derived scale.

The non-abelian curvature $G_{a,\imath\jmath}=\partial_{\imath} G_{a,\jmath}-\partial_{\jmath} G_{a,\imath}+g_s f_{abc}G_{b,\imath} G_{c,\jmath}$ contains one term linear in the coupling. Squaring it produces $\partial G\,\partial G$ (the inverse propagator), a cross term $2\partial G\,g_s f G G$ with one derivative and one gluon self-vertex, and a term $g_s^2 f f G G G G$ giving the four-gluon vertex. The colour index contractions use $\mathrm{tr}(T_{a}T_{b})=\tfrac12\delta_{ab}$ and the Jacobi identity; the triple vertex is proportional to $g_s f_{abc}$ with the momentum-dependent tensor structure fixed by Lorentz covariance and antisymmetry under exchange of the three legs. The four-gluon vertex is proportional to $g_s^2$ and is a sum of terms with products of two structure constants, antisymmetric under appropriate exchanges. For the photon, $F_{\imath\jmath}=\partial_{\imath} A_{\jmath}-\partial_{\jmath} A_{\imath}$ contains no $A^2$ term because the abelian structure constants vanish; squaring it gives only the quadratic term and no photon self-vertex. A mixed term $G_{a,\imath\jmath}F_{\imath\jmath}$ is forbidden by colour: the photon is a colour singlet and the contraction with the adjoint gluon curvature would leave a free colour index. A term $f_{abc}A_{\imath} G_{b,\jmath} G_{c,\rho}$ is forbidden by the direct-product gauge symmetry. The theta term contains $G\tilde G$ and therefore also contributes to the $G^3$ and $G^4$ sector through its expansion, but because it is a total derivative its perturbative contributions cancel in local amplitudes; in the quantum theory its topological sectors remain physical.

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

1. **Counting check.** The gauge self-interaction list is: gluon triple vertex $\sim g_s f_{abc}$, gluon quartic vertex $\sim g_s^2$, and no photon triple or quartic vertex. Reproduce the count from the terms displayed in the article and explain why the derived scale $\Lambda_{\mathrm{QCD}}$, the group constant $N_c=3$, and the normalisation constants are not parameters.
2. **Limit check.** Set $g_s=0$: all gluon self-vertices disappear and the free gauge sector is nine massless vectors. Set $e=0$: the photon disappears but the gluon self-vertices remain. Identify which terms disappear and which discrete labels remain, then compare with the corresponding QCD, QED, or free-layer article.
3. **Boundary and review check.** Verify that no retained equation contains a scalar, weak boson, neutrino, Yukawa, or flavour-mixing entry. If a sentence mentions such an object, it must be stating only what is deleted or comparing with the Standard Model parent.

### Relation to the Rest of the Category

The vertices are used in [The Feynman Rules of QCD+QED](the-qcd-plus-qed-feynman-rules-three-propagators-the-quark-gluon-and-quark-photon-vertices-and-the-tree-amplitudes.html) and [The Chain of QCD+QED](the-chain-of-qcd-plus-qed-the-generating-functional-the-colour-and-electric-traces-and-the-cross-section.html). The pure colour comparison is in the QCD parent articles.

The review standard for this article is agreement with the two parent descriptions: [the QCD category](../physics.html#biquaternion-universe-quantum-chromodynamics-qcd) and [the QED category](../physics.html#biquaternion-universe-quantum-electrodynamics-qed), together with the full Standard Model comparison in [The Complete Lagrangian Density of the Standard Model](../articles_physics/the-complete-lagrangian-density-of-the-standard-model.html). The article is complete when every displayed equation is fixed by those definitions, every number is either derived or clearly labelled as an input or a corner approximation, and every cross-link points to an existing article in the corpus.

## Further Reading

- [The Gauge Self-Interactions: Two Triple Vertices and Four Quartic Vertices](../articles_physics/the-gauge-self-interactions-two-triple-vertices-and-four-quartic-vertices.html) — the parent derivation.
- [The Density and the Action of QCD+QED](the-density-and-the-action-of-qcd-plus-qed-two-curvatures-one-dirac-term-and-the-theta-term.html) — the blocks expanded here.
- [The Complete Lagrangian Density of QCD+QED](the-complete-lagrangian-density-of-qcd-plus-qed.html) — the expanded density.
- [The QCD+QED Feynman Rules](the-qcd-plus-qed-feynman-rules-three-propagators-the-quark-gluon-and-quark-photon-vertices-and-the-tree-amplitudes.html) — the vertex rules in momentum space.
- [The Effective Theory of QCD+QED](the-effective-theory-of-qcd-plus-qed-chiral-perturbation-theory-euler-heisenberg-and-the-matching-at-the-decoupling-scale.html) — where loop-induced photon interactions live.
