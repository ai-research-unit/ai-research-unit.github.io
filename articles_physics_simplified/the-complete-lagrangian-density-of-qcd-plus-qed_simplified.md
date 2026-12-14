# __The Complete Lagrangian Density of QCD+QED (simplified)__

----> <a href="../articles_physics/the-complete-lagrangian-density-of-qcd-plus-qed.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The complete QCD+QED density is two curvature squares, one covariant Dirac term for six coloured quarks and three charged leptons with nine Dirac masses, and the theta term, with twelve parameters and no scalar or weak sector.

$$
\mathcal L_{\mathrm{QCD+QED}}
=-\frac14 G^a_{\mu\nu}G^{a\mu\nu}
-\frac14 F_{\mu\nu}F^{\mu\nu}
+\sum_{f}\bar q_f(i\gamma^\mu D_\mu-m_f)q_f
+\sum_{\alpha}\bar\ell_\alpha(i\gamma^\mu D_\mu-m_\alpha)\ell_\alpha
+\frac{\theta_{\mathrm{QCD}}g_s^2}{32\pi^2}G^a_{\mu\nu}\tilde G^{a\mu\nu}.
$$

## The Load-Bearing Ideas

### 1. Definitions
With $T^a=\lambda^a/2$, $a=1,\dots,8$, $\mathrm{Tr}(T^aT^b)=\tfrac12\delta^{ab}$:
$$
G^a_{\mu\nu}=\partial_\mu G^a_\nu-\partial_\nu G^a_\mu+g_s f^{abc}G^b_\mu G^c_\nu,
\qquad
F_{\mu\nu}=\partial_\mu A_\nu-\partial_\nu A_\mu,
$$
$$
D_\mu q_f=\left(\partial_\mu-i g_s T^a G^a_\mu-i e Q_f A_\mu\right)q_f,
\qquad
D_\mu\ell_\alpha=\left(\partial_\mu-i e Q_\alpha A_\mu\right)\ell_\alpha.
$$
The charges are $Q_{u,c,t}=+\tfrac23$, $Q_{d,s,b}=-\tfrac13$, $Q_{e,\mu,\tau}=-1$.

### 2. The five blocks and their contents
| Block | Expression | What it contains |
|---|---|---|
| colour curvature | $-\tfrac14G^a_{\mu\nu}G^{a\mu\nu}$ | gluon propagator, three- and four-gluon vertices |
| photon curvature | $-\tfrac14F_{\mu\nu}F^{\mu\nu}$ | photon propagator, no self-coupling |
| quark Dirac | $\sum_f\bar q_f(i\gamma^\mu D_\mu-m_f)q_f$ | quark kinetic, quark–gluon and quark–photon vertices, six masses |
| lepton Dirac | $\sum_\alpha\bar\ell_\alpha(i\gamma^\mu D_\mu-m_\alpha)\ell_\alpha$ | lepton kinetic, lepton–photon vertex, three masses |
| theta | $\theta_{\mathrm{QCD}}g_s^2/(32\pi^2)G^a\tilde G^a$ | total derivative, topological angle |

There are no photon self-vertices, no mixed photon–gluon self-vertices, no scalar and no four-fermion terms at dimension four.

### 3. The twelve parameters
$g_s$, $e$, nine masses $m_u,m_d,m_s,m_c,m_b,m_t,m_e,m_\mu,m_\tau$, and $\theta_{\mathrm{QCD}}$. With $\tilde G^a_{\mu\nu}=\tfrac12\varepsilon_{\mu\nu\rho\sigma}G^{a\rho\sigma}$, the theta normalisation makes its integral $32\pi^2$ times an integer.

### 4. What is not in the density
The gauge-fixing terms $-\frac1{2\zeta}(\partial_\mu G^{a\mu})^2-\frac1{2\xi}(\partial_\mu A^\mu)^2$ and the ghost term belong to the promotion, not the classical density. They depend on gauge parameters and are not physical fields.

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

**Derivation snapshot.** The boxed expression is checked by expanding each block in components and comparing with the separate articles. The colour curvature square gives the gluon kinetic term and the two self-vertices; the photon curvature square gives the photon kinetic term and no self-vertex; the quark Dirac operator $i\gamma^\mu D_\mu-m_f$ with $D_\mu=\partial_\mu-ig_sT^aG^a_\mu-ieQ_fA_\mu$ gives the free quark kinetic term, the quark–gluon vertex and the quark–photon vertex; the charged-lepton operator with $D_\mu=\partial_\mu-ieQ_\alpha A_\mu$ gives the lepton kinetic term and the lepton–photon vertex.

**Counting check.** Count the blocks: two curvature squares, one quark Dirac term, one lepton Dirac term, one theta term. Count the parameters: two couplings, nine masses, one angle.

**Limit check.** Set $g_s=0$ and remove the theta term: the density reduces to QED with six quark species that have become electrically charged colour labels and three charged leptons. Set $e=0$: it reduces to QCD with six quarks and no lepton coupling.


**Place in the category.** The article is the reference summary for The Density and Action, The Gauge Self-Interactions, and The Field Equation. Its parent comparison is The Complete Lagrangian Density of the Standard Model. The parent limits are obtained by setting the other coupling to zero, and the boundary statements above identify which fields and parameters are deleted.

## Five-Sentence Summary
The QCD+QED density has five blocks: a non-abelian curvature square, an abelian curvature square, quark and lepton covariant Dirac terms, and the theta term. The Dirac terms contain the nine masses and all fermion–gauge vertices. The density has twelve parameters: two couplings, nine masses and one angle. Gauge-fixing and ghost terms are added only by the quantum promotion. It is exactly the Standard Model density with the weak and scalar rows deleted.

## The One-Sentence Version
The complete QCD+QED density is the Standard Model density restricted to the gluon, photon and nine charged fermions, with five blocks and twelve parameters.

## What This Simplification Omits
The full block-by-block consistency checks, the biquaternion writing of the Dirac operator, the sign conventions, and the expanded form of every vertex are compressed. The full article also lists the gauge-fixing and ghost action explicitly and compares term by term with the parent.
