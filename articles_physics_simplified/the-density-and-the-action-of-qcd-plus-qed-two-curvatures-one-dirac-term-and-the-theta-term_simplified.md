# __The Density and the Action of QCD+QED: Two Curvatures, One Dirac Term and the Theta Term (simplified)__

----> <a href="../articles_physics/the-density-and-the-action-of-qcd-plus-qed-two-curvatures-one-dirac-term-and-the-theta-term.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The QCD+QED Lagrangian density is exactly five blocks — the gluon curvature square, the photon curvature square, one covariant Dirac term for nine charged species, their nine Dirac masses, and the theta term — with the gauge-fixing and ghost terms outside it.

$$
\mathcal L_{\mathrm{QCD+QED}}
=-\frac14 G_{a,\imath\jmath}G_{a,\imath\jmath}
-\frac14 F_{\imath\jmath}F_{\imath\jmath}
+\sum_\psi\bar\psi(\mathbf D-m_\psi)\psi
+\frac{\theta_{\mathrm{QCD}}g_s^2}{32\pi^2}G_{a,\imath\jmath}\tilde G_{a,\imath\jmath},
$$
with
$$
G_{a,\imath\jmath}=\partial_{\imath} G_{a,\jmath}-\partial_{\jmath} G_{a,\imath}+g_s f_{abc}G_{b,\imath} G_{c,\jmath},\qquad
F_{\imath\jmath}=\partial_{\imath} A_{\jmath}-\partial_{\jmath} A_{\imath},
$$
$$
D_{\imath}=\partial_{\imath}-i g_s T_{a} G_{a,\imath}-i e Q_\psi A_{\imath}.
$$

## The Load-Bearing Ideas

### 1. Two curvatures, one non-abelian and one abelian
The colour curvature contains the commutator term $g_s f_{abc}G_{b,\imath} G_{c,\jmath}$; the photon curvature does not. Squaring the colour curvature gives the inverse gluon propagator, the three-gluon vertex and the four-gluon vertex in the fixed ratio $1:g_s:g_s^2$. The photon square has only the inverse propagator.

### 2. One Dirac term for nine species
The sum over $\psi$ runs over six quark flavours (each with a colour index) and three charged leptons (colour singlets). Expanding $D_{\imath}$ gives the free Dirac kinetic term, the quark–gluon vertex with factor $g_sT_{a}$, and the fermion–photon vertex with factor $eQ_\psi$. Minimal coupling means there is no independent four-fermion or magnetic-moment term at dimension four.

### 3. Nine masses are allowed because the fermions are vector-like
The mass terms $-\sum_\psi m_\psi\bar\psi\psi$ require left- and right-handed components in the same representation. Here $Q_L=Q_R$ and the colour representation is the same for both chiralities, so all nine Dirac masses are gauge invariant.

### 4. The theta block
$$
\mathcal L_\theta=\frac{\theta_{\mathrm{QCD}}g_s^2}{32\pi^2}G_{a,\imath\jmath}\tilde G_{a,\imath\jmath}
$$
is a total derivative, so it does not affect the classical equations of motion; its integral is $32\pi^2$ times an integer, it weights instanton sectors, and it is physical through the axial anomaly.

### 5. What is outside the density
The gauge-fixing term $-\frac1{2\zeta}(\partial_{\imath} G_{a,\imath})^2$ and the ghost term belong to the quantum promotion. They depend on the gauge parameter and are not physical fields. The classical density has the five blocks above; the quantum action adds the fixing and ghost blocks.

### 6. Relation to the parent
Starting from the complete Standard Model density, delete the weak bosons, the scalar and Higgs blocks, the Yukawa terms, the neutrinos and the CKM matrix, and replace the covariant derivative by $D_{\imath}$ above. The remaining expression is exactly this five-block density, with twelve parameters: $g_s$, $e$, nine masses and $\theta_{\mathrm{QCD}}$.

### 7. Checks
Each block is gauge invariant. The gluon and photon kinetic terms have canonical normalisation $-\tfrac14$ with $\mathrm{tr}(T_{a}T_{b})=\tfrac12\delta_{ab}$. The theta normalisation $g_s^2/(32\pi^2)$ makes its action $\theta_{\mathrm{QCD}}$ times an integer on an instanton. No weak, scalar, neutrino or CKM term appears.


### 6. Additional review points
- The density has five blocks: colour curvature square, photon curvature square, quark Dirac term, lepton Dirac term, and theta term.
- The Dirac term contains the nine masses and both gauge couplings through the covariant derivative.
- The theta term is a total derivative and does not enter the local equations of motion.
- Gauge-fixing terms and ghosts belong to the quantum action, not to the classical density.
- Deleting the weak and scalar blocks of the Standard Model leaves exactly this density.

### Why this article is longer than a bare definition

The full article defines every symbol, writes the expanded vertices, explains the biquaternion form of the Dirac term, and separates the classical density from the promoted quantum action and its ghost sector.


### 7. Key checks and limits

**Derivation snapshot.** Writing the two curvature squares explicitly, the colour term expands into the gluon propagator inverse, the three-gluon vertex and the four-gluon vertex, while the photon term gives the photon propagator inverse and no self-vertex. The Dirac term expands into the free kinetic term plus two minimal-coupling vertices: a quark–gluon vertex with colour generator $T_{a}$ and a quark–photon vertex with charge $Q_f$, while the charged lepton has only the photon vertex.

**Counting check.** The density has five blocks and twelve parameters; the gauge-fixing and ghost terms are absent from the classical list but present in the quantum action.

**Limit check.** Setting $g_s=0$ removes the colour curvature and theta, leaving the photon curvature plus the Dirac term for nine species; setting $e=0$ removes the photon curvature and the lepton coupling, leaving the colour curvature and six quark species.


**Place in the category.** The density assembles The Fields and Admissible Terms and the gauge vertices in The Gauge Self-Interactions; the complete boxed form is in The Complete Lagrangian Density. The parent limits are obtained by setting the other coupling to zero, and the boundary statements above identify which fields and parameters are deleted.

## Five-Sentence Summary
The QCD+QED density consists of two curvature squares, one covariant Dirac term for nine charged fermion species, their nine Dirac masses, and the theta term. The colour curvature is non-abelian and contains the gluon self-interactions; the photon curvature is abelian and has no self-coupling. The Dirac term contains both the quark–gluon and fermion–photon vertices through one covariant derivative. The theta term is a total derivative whose integral is quantised and whose coefficient is physical through the axial anomaly. Gauge-fixing and ghost terms are not part of the density but are added by the quantum promotion.

## The One-Sentence Version
The QCD+QED density is two curvature squares, one covariant Dirac term with nine masses, and the theta term — the Standard Model density with its weak and scalar rows deleted.

## What This Simplification Omits
The explicit component expansion of the curvature square, the trace-normalisation discussion, the biquaternion writing of the Dirac operator, the sign-rule remarks, and the detailed comparison with the parent density are compressed. The full article also states the action integral and the block-by-block invariance checks.
