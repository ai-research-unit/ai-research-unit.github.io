# __The Census Rule of the Yukawa-Free Standard Model: Dimension-Four Terms Without a Yukawa Block__ (simplified)

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$; the rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, so $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$.


----> <a href="../articles_physics/the-census-rule-of-the-yukawa-free-standard-model-dimension-four-terms-without-a-yukawa-block.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The dimension-four census has three curvature squares, the fermion kinetic term for 45 Weyl components, the scalar kinetic term, scalar mass and quartic; theta is removable and no Yukawa term exists.

## The Load-Bearing Ideas

1. **Filters.** Lorentz, gauge, locality, dimension at most four, fixed field roster.
2. **Kept.** $G^2,W^2,B^2$, $i\bar\psi\gamma D\psi$, $|DH|^2$, $\mu^2H^\dagger H$, $-\lambda(H^\dagger H)^2$.
3. **Removed.** Yukawa terms, fermion masses, bare vector masses, scalar cubic, dimension-five/six operators.
4. **Theta.** Total derivative, removed by chiral rephasing of massless quarks.
5. **Parameters.** Five: $g_s,g,g_{\mathrm Y},v,m_h$.
6. **Contained couplings.** Gauge self-interactions and Higgs–vector vertices sit inside retained terms.

## Preserved Numbers and Qualifications

Gauge-fixing and ghost terms belong to the quantum promotion. Fermion kinetic normalisation is fixed. No flavour-dependent coefficients exist beyond gauge quantum numbers.

## The Main Equation

$$
\boxed{\;
\mathcal L^{(4)}=-\frac14G^2-\frac14W^2-\frac14B^2+\sum_f \bar\psi_f\mathbf D\psi_f
+(D_{\imath} H)^\dagger(D_{\imath} H)-\lambda(H^\dagger H)^2+\mu^2H^\dagger H.\;}
$$

## Additional Review Points

- The curvature squares carry no dimensionful coefficient; their normalisation is fixed by $\mathrm{tr}(T_{A}T_{B})=\frac12\delta_{AB}$ and the canonical $-\frac14$.
- The fermion kinetic term has one derivative and no mass coefficient; the $45$ Weyl components enter with colour and weak indices contracted by $D_{\imath}$.
- The scalar potential has two parameters, $\mu^2$ and $\lambda$; breaking trades $\mu^2$ for $v=\sqrt{\mu^2/\lambda}$ and gives $m_h^2=2\lambda v^2$.
- No dimension-four operator mixes the gauge curvatures with $H$ or fermion bilinears because gauge and Lorentz invariance forbid it.
- The theta term is a total derivative and is absorbed by the axial phase of the massless quark fields.

## Key Checks and Limits

**Derivation snapshot.** List the fields with their gauge representations and enumerate all local Lorentz-scalar operators of mass dimension four invariant under $\mathrm{SU}(3)_c\times\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$. The gauge kinetic terms are the three curvature squares $-\frac14G^2-\frac14W^2-\frac14B^2$; no gauge-field mass term is allowed by gauge invariance. The fermion terms of dimension four with one derivative are the chiral kinetic terms $\sum_f\bar\psi_f i\mathbf D\psi_f$; mass bilinears are forbidden because the Yukawa matrices vanish. The scalar terms are $(D_{\imath} H)^\dagger(D_{\imath} H)$, $-\mu^2H^\dagger H$ and $\lambda(H^\dagger H)^2$; no odd powers of $H$ are gauge invariant. The single dimension-four total derivative in the colour sector is $\theta_{\mathrm{QCD}}g_s^2G\tilde G/(32\pi^2)$; with massless quarks it is removed by a chiral rephasing. Count the independent coefficients: $g_s,g,g_{\mathrm Y},\mu^2,\lambda$, or $g_s,g,g_{\mathrm Y},v,m_h$ after breaking, giving five.

**Counting check.** The independent coefficients are the three gauge couplings $g_s,g,g_{\mathrm Y}$ and the two scalar potential parameters $\mu^2,\lambda$, equivalently $v$ and $m_h$; the theta angle is removed by chiral rephasing. The fields are twelve gauge bosons, $45$ massless Weyl components and one complex scalar doublet; all Yukawa matrices vanish.

**Limit check.** Restoring the Yukawa block adds three additional dimension-four operators per generation, while the gauge and scalar blocks are unchanged. Setting $\lambda=0$ and keeping $\mu^2$ gives a free scalar mass term without a quartic; setting both to zero removes the scalar potential. Turning off all gauge couplings leaves the free layer with only kinetic terms and independent bosonic masses.

**Consistency check.** Verify completeness: the only gauge-invariant scalar built from $H$ at dimension four is $H^\dagger H$ and powers thereof, and no fermion bilinear without a Yukawa insertion is invariant. Verify the scalar potential sign: $V=-\mu^2H^\dagger H+\lambda(H^\dagger H)^2$ with $\mu^2>0$, $\lambda>0$, $v^2=\mu^2/\lambda$ and $m_h^2=2\lambda v^2$. Verify the theta removal: $\sum_A G_{A,\imath\jmath}\tilde G_{A,\imath\jmath}=\partial_{\imath} K_{\imath}$ and axial rotation of massless quarks shifts $\theta$. Verify the parameter count: five continuous parameters; no derived scale such as $\Lambda_{\mathrm{QCD}}$ and no group constant counted.

**Place in the category.** This simplified account keeps the claim, the main equation, the load-bearing facts and the limits; the full article supplies the detailed derivation, the consistency audit, the internal links and the convention notes.

## Why This Article Is Longer Than a Bare Definition

The full article defines every symbol, writes the expanded equations and vertices, separates the classical density from the promoted quantum action where relevant, and states the parameter ledger, the sign conventions and the limits that connect this slot to the parent Standard Model and to the neighbouring categories. The simplified version keeps those load-bearing facts and compresses the derivation; it does not introduce a different convention.

**Parent and neighbour check.** Census completeness: gauge-invariant dimension-four terms — three curvature squares, massless chiral kinetic term, scalar kinetic and two potential terms; no Yukawa block. Restoring Yukawa couplings gives the Standard Model parent with massive fermions; deleting fields or interactions gives the QCD+QED, Bosonic Electroweak, Yukawa-free Electroweak or Free Layer boundary described above. The massless chiral fermions remain unless explicitly deleted, so the gauge beta functions keep their fermion-loop contributions whenever the corresponding gauge group and matter are present.

## Five-Sentence Summary

The census lists all dimension-four gauge-invariant terms. It contains three curvature squares, fermion kinetic, scalar kinetic and quartic. The scalar mass is the only dimension-two term. No Yukawa or fermion mass term is allowed. Five parameters remain.

## One-Sentence Version

Dimension-four census of the Yukawa-free Standard Model: gauge, fermion and scalar terms with five parameters and no Yukawa block.

## What This Simplification Omits

The operator-by-operator invariance audit and forbidden-term proof.

The full article enumerates the operators, checks gauge invariance, explains the theta removal and discusses the equivalences among the scalar parameters.
