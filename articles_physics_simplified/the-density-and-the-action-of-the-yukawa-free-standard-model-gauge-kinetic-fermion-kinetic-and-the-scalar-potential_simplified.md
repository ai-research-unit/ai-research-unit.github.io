# __The Density and the Action of the Yukawa-Free Standard Model: Gauge Kinetic, Fermion Kinetic and the Scalar Potential__ (simplified)

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$; the rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, so $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$.


----> <a href="../articles_physics/the-density-and-the-action-of-the-yukawa-free-standard-model-gauge-kinetic-fermion-kinetic-and-the-scalar-potential.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The density is three gauge curvature squares plus massless fermion kinetic, scalar kinetic and scalar potential terms; the action is its integral, with no Yukawa block and no physical theta term.

## The Load-Bearing Ideas

1. **Gauge kinetic.** $-\frac14(G^2+W^2+B^2)$.
2. **Fermion kinetic.** $\sum_f\bar\psi_f\mathbf D\psi_f$ over $45$ Weyl components; no mass term.
3. **Scalar.** $(D_{\imath} H)^\dagger(D_{\imath} H)+\mu^2H^\dagger H-\lambda(H^\dagger H)^2$.
4. **Derivative.** $D_{\imath}=\partial_{\imath}-ig_sT_{A}G_{A,\imath}-ig\tau_{a}W_{a,\imath}/2-ig_{\mathrm Y}YB_{\imath}$.
5. **Absent.** Yukawa terms, fermion masses, $h\bar f f$ vertices, physical theta term.
6. **Parameters.** Five: $g_s,g,g_{\mathrm Y},v,m_h$.

## Preserved Numbers and Qualifications

The scalar potential is identical to the Standard Model, so breaking and vector masses are unchanged. Theta is removed by chiral rephasing. The fermion stress has zero trace because $m_f=0$. Gauge-fixing and ghosts belong to the quantum promotion.

## The Main Equation

$$
\boxed{\;
\mathcal L_{\mathrm{YF}}=-\frac14G^2-\frac14W^2-\frac14B^2+\sum_f \bar\psi_f\mathbf D\psi_f
+(D_{\imath} H)^\dagger(D_{\imath} H)+\mu^2H^\dagger H-\lambda(H^\dagger H)^2.\;}
$$

## Additional Review Points

- The boxed classical density is $\mathcal L_{\mathrm{YF}}=-\frac14G^2-\frac14W^2-\frac14B^2+\sum_f\bar\psi_f i\mathbf D\psi_f+(D_{\imath} H)^\dagger(D_{\imath} H)+\mu^2H^\dagger H-\lambda(H^\dagger H)^2$.
- The three curvature squares encode the entire gauge self-interaction: gluon cubic and quartic vertices from $G_{A,\imath\jmath}$ and weak cubic and quartic vertices from $W_{a,\imath\jmath}$.
- The scalar potential is unchanged from the parent, so electroweak breaking gives the same $v,M_W,M_Z,m_h$ at tree level; only fermion mass terms are absent.
- The theta term is a total derivative removed by chiral rephasing of massless quarks and does not appear in the density.
- Every term in the density has mass dimension four, so the action is dimensionless in natural units.

## Key Checks and Limits

**Derivation snapshot.** Assemble the gauge block $-\frac14G_{A,\imath\jmath}G_{A,\imath\jmath}-\frac14W_{a,\imath\jmath}W_{a,\imath\jmath}-\frac14B_{\imath\jmath}B_{\imath\jmath}$ with standard curvatures and generator normalisations. Add the massless chiral fermion kinetic block $\sum_f\bar\psi_f i\mathbf D\psi_f$ with the covariant derivative acting in the representation of each field. Add the scalar kinetic block $(D_{\imath} H)^\dagger(D_{\imath} H)$ and the potential $V=-\mu^2H^\dagger H+\lambda(H^\dagger H)^2$. Integrate over four-volume to obtain $S_{\mathrm{YF}}=\int d^4x\,\mathcal L_{\mathrm{YF}}$; boundary conditions and the variational principle are supplied by the action. Separate the classical density from the quantum action: gauge-fixing and ghost terms are added in the promotion and are not part of the physical density. Verify that no Yukawa block, theta term or fermion mass term is present, and that breaking is driven solely by the scalar potential.

**Counting check.** The density contains the five continuous parameters $g_s,g,g_{\mathrm Y},\mu^2,\lambda$, equivalently $g_s,g,g_{\mathrm Y},v,m_h$; no fermion mass, Yukawa coefficient or physical theta angle appears. The fields are twelve gauge bosons, $45$ massless Weyl components and one complex scalar doublet; all Yukawa matrices vanish.

**Limit check.** Restoring the Yukawa block adds $-\bar Q_LY_{d}Hd_R-\bar Q_LY_{u}\widetilde Hu_R-\bar L_LY_{e}He_R+\mathrm{h.c.}$ and gives the Standard Model density with massive fermions. Deleting the weak and scalar blocks leaves the QCD+QED density with massless quarks and charged leptons, eight gluons and the photon. Setting every coupling and the scalar potential to zero leaves the free kinetic density of the free layer.

**Consistency check.** Check dimensions: every term in $\mathcal L_{\mathrm{YF}}$ has mass dimension four. Check gauge invariance of the curvature squares, the covariant fermion kinetic term and the scalar terms. Check the scalar potential sign: $V=-\mu^2H^\dagger H+\lambda(H^\dagger H)^2$ gives $v^2=\mu^2/\lambda$ and $m_h^2=2\lambda v^2$. Check the absence of the theta term: the only dimension-four total derivative is removed by chiral rephasing of massless quarks.

**Place in the category.** This simplified account keeps the claim, the main equation, the load-bearing facts and the limits; the full article supplies the detailed derivation, the consistency audit, the internal links and the convention notes.

## Why This Article Is Longer Than a Bare Definition

The full article defines every symbol, writes the expanded equations and vertices, separates the classical density from the promoted quantum action where relevant, and states the parameter ledger, the sign conventions and the limits that connect this slot to the parent Standard Model and to the neighbouring categories. The simplified version keeps those load-bearing facts and compresses the derivation; it does not introduce a different convention.

**Parent and neighbour check.** Density blocks: gauge, fermion and scalar terms — three curvature squares, massless chiral kinetic term, scalar kinetic and potential; no Yukawa block. Restoring Yukawa couplings gives the Standard Model parent with massive fermions; deleting fields or interactions gives the QCD+QED, Bosonic Electroweak, Yukawa-free Electroweak or Free Layer boundary described above. The massless chiral fermions remain unless explicitly deleted, so the gauge beta functions keep their fermion-loop contributions whenever the corresponding gauge group and matter are present.

## Five-Sentence Summary

The density has three gauge kinetic terms. It has the massless fermion kinetic term. It has scalar kinetic and potential terms. No Yukawa or fermion mass term is present. The action is the four-volume integral with five parameters.

## One-Sentence Version

Yukawa-free density: three curvature squares plus massless fermion kinetic, scalar kinetic and potential terms, with no Yukawa block.

## What This Simplification Omits

The stress-tensor derivation and broken-phase expansion.

The full article writes each block explicitly, verifies gauge invariance, explains the action integral and separates the classical density from the gauge-fixed action.
