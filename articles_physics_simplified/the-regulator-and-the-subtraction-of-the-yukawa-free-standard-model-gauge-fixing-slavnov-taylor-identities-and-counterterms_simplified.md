# __The Regulator and the Subtraction of the Yukawa-Free Standard Model: Gauge Fixing, Slavnov-Taylor Identities and Counterterms__ (simplified)

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$; the rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, so $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$.


----> <a href="../articles_physics/the-regulator-and-the-subtraction-of-the-yukawa-free-standard-model-gauge-fixing-slavnov-taylor-identities-and-counterterms.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Dimensional regularisation and Faddeev–Popov gauge fixing preserve Slavnov–Taylor identities; counterterms cover the five parameters and wavefunctions with no fermion mass or Yukawa counterterm.

## The Load-Bearing Ideas

1. **Gauge fixing.** Faddeev–Popov ghosts and BRST symmetry; Slavnov–Taylor identities ensure gauge independence.
2. **Regularisation.** Dimensional regularisation with $d=4-\epsilon$; anomalies cancel generation by generation.
3. **Counterterms.** $\delta Z$ for gauge, fermion and scalar fields; $\delta g_s,\delta g,\delta g_{\mathrm Y},\delta\mu^2,\delta\lambda$.
4. **No Yukawa terms.** Chiral symmetry forbids a fermion mass counterterm; no Yukawa counterterm is generated.
5. **Fermion loops.** Still renormalise gauge and scalar couplings through gauge vertices.
6. **Subtraction.** $\overline{\mathrm{MS}}$ poles removed; five running parameters.

## Preserved Numbers and Qualifications

The renormalisation constants are defined from gauge, scalar and fermion–gauge correlators. The ghost and Goldstone sectors cancel gauge dependence. The fermion wavefunction renormalisation is nonzero despite zero mass.

## The Main Equation

$$
\boxed{\;
\mathcal L_{\mathrm{ct}}=-\frac14\delta Z_G G^2-\frac14\delta Z_W W^2-\frac14\delta Z_B B^2
+\delta Z_\psi\sum_f \bar\psi_f\mathbf D\psi_f
+\delta Z_H|D H|^2-\delta\mu^2H^\dagger H-\delta\lambda(H^\dagger H)^2;\;}
$$

## Additional Review Points

- The counterterm Lagrangian is $\mathcal L_{\mathrm{ct}}=-\frac14\delta Z_GG^2-\frac14\delta Z_WW^2-\frac14\delta Z_BB^2+\delta Z_\psi\sum_f\bar\psi_f i\mathbf D\psi_f+\delta Z_H|DH|^2-\delta\mu^2H^\dagger H+\delta\lambda(H^\dagger H)^2$.
- The fermion wavefunction counterterm is present and equal to the massless limit of the parent; no fermion mass counterterm exists because $m_f=0$.
- The gauge-field and ghost counterterms satisfy the Slavnov–Taylor identities; the photon remains massless and the gluon remains massless.
- No Yukawa vertex counterterm appears because the classical Yukawa block is identically zero and counterterms are proportional to the operators present.
- The scalar mass and quartic counterterms receive gauge and scalar loops with no top-Yukawa contribution.

## Key Checks and Limits

**Derivation snapshot.** Continue spacetime to $d=4-\epsilon$ and keep the gauge couplings with their $d$-dimensional normalization; the gauge and scalar curvature terms preserve the Slavnov–Taylor identities. List the counterterms: $\delta Z_G,\delta Z_W,\delta Z_B$ for the gauge fields, $\delta Z_\psi$ for the massless fermions, $\delta Z_H$ for the scalar, and parameter renormalisations $\delta g_s,\delta g,\delta g_{\mathrm Y},\delta\mu^2,\delta\lambda$. Because the Yukawa matrices vanish, no fermion mass counterterm and no Yukawa vertex counterterm is generated; the fermion wavefunction counterterm is the only fermionic counterterm. Choose a subtraction scheme, for example $\overline{\mathrm{MS}}$ with $\mu^{2\epsilon}$ factors; the poles in $1/\epsilon$ cancel in physical amplitudes and the finite parts define the renormalised parameters. Check the Ward and Slavnov–Taylor identities: the gauge-fixing and ghost counterterms are related to the gauge-field wavefunction counterterms, and the photon remains massless. Verify the renormalisation of the scalar sector: $\delta\mu^2$ and $\delta\lambda$ absorb the scalar and gauge loops; no top-quark loop contributes because $y_t=0$.

**Counting check.** The subtraction basis has counterterms for $g_s,g,g_{\mathrm Y},v,m_h$ and the wavefunctions; there is no Yukawa counterterm and no fermion mass counterterm. The fields are twelve gauge bosons, $45$ massless Weyl components and one complex scalar doublet; all Yukawa matrices vanish.

**Limit check.** Restoring the Yukawa matrices adds fermion mass counterterms and Yukawa vertex counterterms; the gauge and scalar counterterms acquire the corresponding top-Yukawa pieces. Deleting the weak and scalar sectors gives the QCD+QED subtraction with gluon, photon and massless fermion counterterms and two gauge couplings. Taking the free limit removes all divergent loops; the counterterms reduce to wavefunction normalisations.

**Consistency check.** Verify that the counterterm operator list matches the classical operator list with no Yukawa operator. Check that the photon and gluon mass counterterms vanish by gauge invariance and that the Slavnov–Taylor identities relate the ghost and gauge counterterms. Check that the $1/\epsilon$ poles cancel in the one-loop gauge boson self-energies and in the scalar mass and quartic renormalisation. Check that the number of independent renormalised parameters remains five.

**Place in the category.** This simplified account keeps the claim, the main equation, the load-bearing facts and the limits; the full article supplies the detailed derivation, the consistency audit, the internal links and the convention notes.

## Why This Article Is Longer Than a Bare Definition

The full article defines every symbol, writes the expanded equations and vertices, separates the classical density from the promoted quantum action where relevant, and states the parameter ledger, the sign conventions and the limits that connect this slot to the parent Standard Model and to the neighbouring categories. The simplified version keeps those load-bearing facts and compresses the derivation; it does not introduce a different convention.

**Parent and neighbour check.** Regulator: dimensional regularisation and scheme — $d=4-\epsilon$ preserves gauge invariance and Slavnov–Taylor identities; $\overline{\mathrm{MS}}$ subtraction. Counterterms: operator basis and parameters — gauge, scalar, ghost and massless fermion wavefunctions plus five parameters; no Yukawa or mass counterterm. Restoring Yukawa couplings gives the Standard Model parent with massive fermions; deleting fields or interactions gives the QCD+QED, Bosonic Electroweak, Yukawa-free Electroweak or Free Layer boundary described above. The massless chiral fermions remain unless explicitly deleted, so the gauge beta functions keep their fermion-loop contributions whenever the corresponding gauge group and matter are present.

## Five-Sentence Summary

Gauge fixing requires ghosts and BRST identities. Counterterms are needed for five parameters and wavefunctions. Chiral symmetry keeps fermion masses and Yukawa couplings zero. Fermion loops still contribute to gauge renormalisation. Gauge anomalies cancel generation by generation.

## One-Sentence Version

Regulator and subtraction of the Yukawa-free Standard Model: Slavnov–Taylor identities and five-parameter counterterms with no Yukawa block.

## What This Simplification Omits

The explicit one-loop pole calculation and BRST proof.

The full article writes the counterterm Lagrangian, the $d$-dimensional normalisations, the pole cancellations and the comparison with the parent Standard Model counterterms.
