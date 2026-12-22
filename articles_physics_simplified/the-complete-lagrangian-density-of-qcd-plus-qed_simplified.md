# __The Complete Lagrangian Density of QCD+QED (simplified)__

----> <a href="../articles_physics/the-complete-lagrangian-density-of-qcd-plus-qed.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The complete QCD+QED density is two curvature squares, one covariant Dirac term for six coloured quarks and three charged leptons with nine Dirac masses, and the theta term, with twelve parameters and no scalar or weak sector.

$$
\mathcal L_{\mathrm{QCD+QED}}
=-\frac14 G_{a,\imath\jmath}G_{a,\imath\jmath}
-\frac14 F_{\imath\jmath}F_{\imath\jmath}
+\sum_{f}\bar q_f(\mathbf D-m_f)q_f
+\sum_{\alpha}\bar\ell_\alpha(\mathbf D-m_\alpha)\ell_\alpha
+\frac{\theta_{\mathrm{QCD}}g_s^2}{32\pi^2}G_{a,\imath\jmath}\tilde G_{a,\imath\jmath}.
$$

## The Load-Bearing Ideas

### 1. Definitions
With $T_{a}=\lambda_{a}/2$, $a=1,\dots,8$, $\mathrm{Tr}(T_{a}T_{b})=\tfrac12\delta_{ab}$:
$$
G_{a,\imath\jmath}=\partial_{\imath} G_{a,\jmath}-\partial_{\jmath} G_{a,\imath}+g_s f_{abc}G_{b,\imath} G_{c,\jmath},
\qquad
F_{\imath\jmath}=\partial_{\imath} A_{\jmath}-\partial_{\jmath} A_{\imath},
$$
$$
D_{\imath} q_f=\left(\partial_{\imath}-i g_s T_{a} G_{a,\imath}-i e Q_f A_{\imath}\right)q_f,
\qquad
D_{\imath}\ell_\alpha=\left(\partial_{\imath}-i e Q_\alpha A_{\imath}\right)\ell_\alpha.
$$
The charges are $Q_{u,c,t}=+\tfrac23$, $Q_{d,s,b}=-\tfrac13$, $Q_{e,\imath,\tau}=-1$.

### 2. The five blocks and their contents
| Block | Expression | What it contains |
|---|---|---|
| colour curvature | $-\tfrac14G_{a,\imath\jmath}G_{a,\imath\jmath}$ | gluon propagator, three- and four-gluon vertices |
| photon curvature | $-\tfrac14F_{\imath\jmath}F_{\imath\jmath}$ | photon propagator, no self-coupling |
| quark Dirac | $\sum_f\bar q_f(\mathbf D-m_f)q_f$ | quark kinetic, quark–gluon and quark–photon vertices, six masses |
| lepton Dirac | $\sum_\alpha\bar\ell_\alpha(\mathbf D-m_\alpha)\ell_\alpha$ | lepton kinetic, lepton–photon vertex, three masses |
| theta | $\theta_{\mathrm{QCD}}g_s^2/(32\pi^2)G_{a}\tilde G_{a}$ | total derivative, topological angle |

There are no photon self-vertices, no mixed photon–gluon self-vertices, no scalar and no four-fermion terms at dimension four.

### 3. The twelve parameters
$g_s$, $e$, nine masses $m_u,m_d,m_s,m_c,m_b,m_t,m_e,m_\mu,m_\tau$, and $\theta_{\mathrm{QCD}}$. With $\tilde G_{a,\imath\jmath}=\tfrac12\sum_{\rho,\sigma}\varepsilon_{\imath\jmath\rho\sigma}G_{a,\rho\sigma}$, the theta normalisation makes its integral $32\pi^2$ times an integer.

### 4. What is not in the density
The gauge-fixing terms $-\frac1{2\zeta}(\partial_{\imath} G_{a,\imath})^2-\frac1{2\xi}(\partial_{\imath} A_{\imath})^2$ and the ghost term belong to the promotion, not the classical density. They depend on gauge parameters and are not physical fields.

### 5. Relation to the parent
Deleting the weak bosons, scalar and Higgs blocks, Yukawa terms, neutrinos and CKM matrix from the complete Standard Model density, and using the covariant derivative above, gives exactly this density. No retained term is absent from the parent.


### 6. Additional review points
- The complete density has five blocks: colour curvature, photon curvature, quark Dirac, lepton Dirac, and theta.
- The quark covariant derivative carries both colour and electric connections; the lepton carries only the electric one.
- The nine masses sit inside the two Dirac terms, and the two gauge couplings sit in the covariant derivatives and curvature.
- The theta term uses the dual colour curvature and has period $2\pi$.
- Gauge-fixing and ghost terms are absent from this classical density and appear only in the quantum promotion.

### Why this article is longer than a bare definition

The full article expands the boxed density block by block, states every normalisation and sign convention, and verifies that the expression matches the separate field, vertex, and equation articles.


### 7. Key checks and limits

**Derivation snapshot.** The boxed expression is checked by expanding each block in components and comparing with the separate articles. The colour curvature square gives the gluon kinetic term and the two self-vertices; the photon curvature square gives the photon kinetic term and no self-vertex; the quark Dirac operator $\mathbf D-m_f$ with $D_{\imath}=\partial_{\imath}-ig_sT_{a}G_{a,\imath}-ieQ_fA_{\imath}$ gives the free quark kinetic term, the quark–gluon vertex and the quark–photon vertex; the charged-lepton operator with $D_{\imath}=\partial_{\imath}-ieQ_\alpha A_{\imath}$ gives the lepton kinetic term and the lepton–photon vertex.

**Counting check.** Count the blocks: two curvature squares, one quark Dirac term, one lepton Dirac term, one theta term. Count the parameters: two couplings, nine masses, one angle.

**Limit check.** Set $g_s=0$ and remove the theta term: the density reduces to QED with six quark species that have become electrically charged colour labels and three charged leptons. Set $e=0$: it reduces to QCD with six quarks and no lepton coupling.


**Place in the category.** The article is the reference summary for The Density and Action, The Gauge Self-Interactions, and The Field Equation. Its parent comparison is The Complete Lagrangian Density of the Standard Model. The parent limits are obtained by setting the other coupling to zero, and the boundary statements above identify which fields and parameters are deleted.

## Five-Sentence Summary
The QCD+QED density has five blocks: a non-abelian curvature square, an abelian curvature square, quark and lepton covariant Dirac terms, and the theta term. The Dirac terms contain the nine masses and all fermion–gauge vertices. The density has twelve parameters: two couplings, nine masses and one angle. Gauge-fixing and ghost terms are added only by the quantum promotion. It is exactly the Standard Model density with the weak and scalar rows deleted.

## The One-Sentence Version
The complete QCD+QED density is the Standard Model density restricted to the gluon, photon and nine charged fermions, with five blocks and twelve parameters.

## What This Simplification Omits
The full block-by-block consistency checks, the biquaternion writing of the Dirac operator, the sign conventions, and the expanded form of every vertex are compressed. The full article also lists the gauge-fixing and ghost action explicitly and compares term by term with the parent.
