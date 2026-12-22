# __Electromagnetism in Media: The Local Complex Structure at Work (simplified)__

----> <a href="../articles_physics/electromagnetism-in-media-the-local-complex-structure-at-work.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A medium does not modify the biquaternionic Maxwell equation $\tilde\nabla_\Phi\tilde F=-Z\tilde J_\Phi$ — it supplies the unit $c=1/\sqrt{\epsilon\mu}$ of the local complex structure and the impedance $Z=\sqrt{\mu/\epsilon}$, and every medium effect (dispersion, the magnetoelectric term, inhomogeneity) is a change in that unit and in the constitutive map, not in the algebra.

**Symbols:** $\tilde F=i\vec E-c\vec B=i\vec E-Z\vec H$ the field strength, with $\vec B=\mu\vec H$; $\tilde\nabla_\Phi$ the biquaternionic gradient with $\partial/\partial R_t=-i\partial/\partial r_t^{\prime}$, and $\Box_\Phi=\Delta_\Phi-\partial^2/\partial{r_t^{\prime}}^2$; $\epsilon$, $\mu$ the permittivity and permeability, $c=1/\sqrt{\epsilon\mu}$, $Z=\sqrt{\mu/\epsilon}=1/(c\epsilon)$; $\vec D=\epsilon\vec E$; $W$ the energy density, $\vec S=\vec E\times\vec H$; $\beta$ the chirality measure; $D$ the Moisil–Theodoresco operator; $\mathcal M$ the chiral operator; $\mathcal F$ the Vekua carrier field; $\xi$ the carrier function, $\vec\alpha=\operatorname{grad}\xi/\xi$, $v=\Delta_\Phi\xi/\xi$.

## The Load-Bearing Ideas

### 1. The medium is the unit of the local complex structure

On the material sector the time derivative takes the value $\partial/\partial R_t=\partial/\partial(ir_t^{\prime})=-i\partial/\partial r_t^{\prime}$, so $\Box_\Phi=\Delta_\Phi-\partial^2/\partial{r_t^{\prime}}^2$ is the d'Alembertian in the temporal length, and in clock time it is $\Delta_\Phi-c^{-2}\partial^2/\partial t^{\prime 2}$ — the d'Alembertian of a medium with speed $c$. The medium enters the operator in exactly one way: through the conversion $r_t^{\prime}=ct^{\prime}$ with which the temporal slot is measured. The algebra — units, the scalar imaginary $i$, the decompositions — is unchanged; because $c>0$ is real, the medium rescales the embedding but does not rotate it, so the phase of the complex structure is the fixed $i$ and its unit is the local $c$. The factorisation $\Box_\Phi=\tilde\nabla_\Phi(\tilde\nabla_\Phi)^\natural$ holds for any real positive $c$, which is why the biquaternionic Maxwell equation keeps its form in every medium: with $\tilde J_\Phi=ic\rho e_t+\vec J$ and $Z\tilde J_\Phi=R_0+\vec R$, $R_0=i\rho/\epsilon$, $\vec R=Z\vec J$, the medium factors cancel and only $c$ survives inside $\tilde F$ and $\tilde\nabla_\Phi$.

### 2. The two halves of the field, and the energy they carry

Neither half of $\tilde F$ carries a medium factor: $i\vec E$ is the measured electric field and $-c\vec B=-Z\vec H$ the measured induction times the local speed, so the older practice of absorbing $\sqrt{\epsilon}$ and $\sqrt{\mu}$ into the two halves is a rescaling, not a different field. The split is structural: since $\vec E$ and $\vec B$ are real, $i\vec E$ lands in the informational sector $\mathbb B_\Psi$ and $-c\vec B$ in the material sector $\mathbb B_\Phi$; the electric half is Hermitian, the magnetic half anti-Hermitian, with $\frac12(\tilde F+\tilde F^*)=i\vec E$ and $\frac12(\tilde F-\tilde F^*)=-c\vec B$. Hence the projection onto $\mathbb B_\Psi$ measures the electric field and the projection onto $\mathbb B_\Phi$ the magnetic one, and this holds for every real $\epsilon,\mu>0$. The energy is carried by the Hermitian form: $\tilde F\tilde F^*=\frac{2W}{\epsilon}e_t+\frac{2i}{c\epsilon}\vec S$ with $W=\frac12(\epsilon\vec E^2+\mu\vec H^2)=\frac{\epsilon}{2}\sum_{\imath}|F_{\imath}|^2$ and $\vec S=\vec E\times\vec H$. The single equation splits back into Gauss's law $\operatorname{div}\vec E=\rho/\epsilon$, $\operatorname{div}\vec H=0$, Ampère–Maxwell $\operatorname{rot}\vec H=\epsilon c\partial\vec E/\partial r_t^{\prime}+\vec J$ and Faraday $\operatorname{rot}\vec E=-\mu c\partial\vec H/\partial r_t^{\prime}$, and the potential form is $\Box_\Phi\tilde A_\Phi=-\mu\tilde J_\Phi$ — the two formulations carry the medium differently and neither hides it.

### 3. What each medium class changes

| medium | what is changed | what survives |
| --- | --- | --- |
| homogeneous, non-dispersive | nothing: constant $\epsilon$, $\mu$ | the single equation with constant $c$, $Z$ |
| dispersive | $\epsilon=\epsilon(\omega)$, $\mu=\mu(\omega)$, hence $c(\omega)=1/\sqrt{\epsilon(\omega)\mu(\omega)}$ and $n(\omega)=\sqrt{\epsilon(\omega)\mu(\omega)}$ | the same operator at each frequency |
| chiral | $\vec B=\mu(\vec H+\beta\operatorname{rot}\vec H)$, $\vec D=\epsilon(\vec E+\beta\operatorname{rot}\vec E)$, with $\beta$ the chiral parameter, a length and not a velocity ratio | one quaternionic equation, but of higher order |
| inhomogeneous | $\epsilon$, $\mu$ differentiable positive functions of position, so $c$ and $Z$ vary | a Vekua equation, not the free equation |
| nonlinear | $\vec D$, $\vec B$ acquire terms quadratic in the fields | first order kept, linearity and the reduction lost |

In the dispersive case the local structure is frequency-dependent but the shape of the theory is not: $\vec D=\epsilon(\omega)\vec E$ and $\vec B=\mu(\omega)\vec H$ define a medium whose speed and refractive index are functions of frequency. In the chiral case the magnetoelectric couplings couple each field to its partner's curl, and the reduced equation for $\vec E$ gains terms $2\beta\epsilon\mu\,\partial^2\operatorname{rot}\vec E/\partial t^{\prime 2}$ and $\beta^2\epsilon\mu\,\partial^2\operatorname{rot}\operatorname{rot}\vec E/\partial t^{\prime 2}$, so it is no longer the same operator with new coefficients. But it still collapses into one equation: with $\mathcal M=\beta\sqrt{\epsilon\mu}\,\partial/\partial t^{\prime}D+\sqrt{\epsilon\mu}\,\partial/\partial t^{\prime}-iD$ acting on $\vec{\mathcal N}=\vec E-i\sqrt{\mu/\epsilon}\vec H$, the chiral system is equivalent to $\mathcal M\vec{\mathcal N}=-\sqrt{\mu/\epsilon}\vec J-\beta\sqrt{\mu/\epsilon}\,\partial\rho/\partial t^{\prime}+i\rho/\epsilon$ exactly and two-way, not as a weak-coupling approximation in $\beta$. At $\beta=0$, $\mathcal M_0=\sqrt{\epsilon\mu}\partial/\partial t^{\prime}-iD$ and $\mathcal M_0\bar{\mathcal M}_0=-\Box_\Phi$.

### 4. Inhomogeneous media: a Vekua equation and a Schrödinger reduction

With $\epsilon$ and $\mu$ functions of position, the carrier identity $D[\xi g]=(D\xi)g+\xi Dg$ — that is $\frac1\xi D(\xi g)=Dg+\frac{\operatorname{grad}\xi}{\xi}g$ — lets a scalar carrier be moved through the field, and the divergence equations enter through the scalar-product identity $\langle\vec p,\vec q\rangle=-\frac12(\vec p\vec q+\vec q\vec p)$ for real vectors. Writing $\vec\epsilon=\frac12\operatorname{grad}\ln\epsilon$ and $\vec\mu=\frac12\operatorname{grad}\ln\mu$, the time-harmonic system becomes the exact pair $D\vec{\mathcal E}+\vec{\mathcal E}\vec\epsilon=-ik_\Phi Z_\star\vec{\mathcal H}-\xi_\epsilon\rho/\epsilon$ and $D\vec{\mathcal H}+\vec{\mathcal H}\vec\mu=\frac{ik_\Phi}{Z_\star}\vec{\mathcal E}+\xi_{\imath}\vec J$. One further combination collapses it: with $\mathcal F=\vec{\mathcal E}+iZ_\star\vec{\mathcal H}$, $\vec c=\frac12\operatorname{grad}\ln c$ and $\vec Z=\frac12\operatorname{grad}\ln Z$, one has $(\partial/\partial r_t^{\prime}+iD)\mathcal F-\mathcal F(i\vec Z)-\bar{\mathcal F}(i\vec c)=-(Z_\star\xi_{\imath}\vec J+i\xi_\epsilon\rho/\epsilon)$, using $\vec\epsilon+\vec\mu=-2\vec c$ and $\vec\epsilon-\vec\mu=-2\vec Z$. This is a Vekua equation: the vacuum operator acted on the field, with lower-order right-multiplications by the medium gradients — the operator is unchanged and the medium appears as a coefficient. In the static case both components reduce to the single operator problem $\mathcal D_{\vec\alpha}\vec F=\vec G$ with $\mathcal D_{\vec\alpha}g=Dg+g\vec\alpha$ and $\vec\alpha=\operatorname{grad}\xi/\xi$, which is not removable by a conjugation because the coefficient sits on the right; and it reduces to the Schrödinger equation: if $-\Delta_\Phi\tilde\Xi+v\tilde\Xi=0$ with $v=\Delta_\Phi\xi/\xi$, then $\vec F=D\tilde\Xi-\vec\alpha\tilde\Xi$ solves $\mathcal D_{\vec\alpha}\vec F=0$, and a fundamental solution of $-\Delta_\Phi+v$ gives a fundamental solution of $\mathcal D_{\vec\alpha}$ — the operator identity being $\mathcal D_{\vec\alpha}(Du-\vec\alpha u)=(-\Delta_\Phi+v)u$ provided $D\vec\alpha+\vec\alpha^2=-v$, a Riccati condition satisfied identically by $\vec\alpha=\operatorname{grad}\xi/\xi$.

### 5. An interface changes the structure, not the fields

Across a surface between two media the physical fields obey the standard conditions: $\vec u\cdot(\vec D_2-\vec D_1)=0$, $\vec u\cdot(\vec B_2-\vec B_1)=0$, $\vec u\times(\vec E_2-\vec E_1)=0$, $\vec u\times(\vec H_2-\vec H_1)=0$, with surface charge and current replacing the zeros where present. The biquaternionic field strength is assembled from the local $\epsilon$ and $\mu$, so it jumps even though the physical fields are continuous: $\vec u\times\tilde F=i(\vec u\times\vec E)-c(\vec u\times\vec B)$ has continuous factors but a discontinuous $c$, and likewise $\vec u\cdot\tilde F=iE_n-cB_n$. The jump in $\tilde F$ is therefore not a physical discontinuity of the fields but the expression of a change of the local complex structure — the same fields weighted by the local speed. Two homogeneous media give Snell's law $n_1\sin\theta_1=n_2\sin\theta_2$ and, at normal incidence, $r=\frac{Z_2-Z_1}{Z_2+Z_1}$, $t_{\mathrm{tr}}=\frac{2Z_2}{Z_1+Z_2}$ with $R=|r|^2$, $T=(Z_1/Z_2)|t_{\mathrm{tr}}|^2$ and $R+T=1$.

### 6. The vacuum limit, and the limits of the linear scheme

The vacuum is the case $\epsilon=\mu=1$, $c=1$, $Z=1$, and every formula must reduce to its vacuum statement — the consistency check on all the conventions. Beyond a linear constitutive map there are three departures: rescale the parameters (position or frequency dependence), which keeps order and kernel and recovers the vacuum limit point by point; raise the order (the chiral relations), which is why that case is developed separately; and lose linearity, where the displacement and induction acquire quadratic terms, the equations keep their first order but the reduction performed here does not apply. Two warnings follow: plane waves can survive a nonlinearity, so "plane wave" does not imply a linear theory; and an energy density exists only if the constitutive map is integrable, that is only if $\vec E\cdot\delta\vec D+\vec H\cdot\delta\vec B$ is an exact one-form.

## What the Article Does Not Claim

- It does not settle whether $c$ or $(\epsilon,\mu)$ is fundamental.
- It does not apply its reduction to a non-linear constitutive map.
- It does not replace the four interface conditions with a single biquaternionic statement.
- It does not repeat the time-harmonic chiral reduction.

## Five-Sentence Summary

1. The medium enters the biquaternionic operator only through $c=1/\sqrt{\epsilon\mu}$ in the temporal slot, so the single Maxwell equation keeps its form in every medium.
2. The field splits structurally into a Hermitian electric half in $\mathbb B_\Psi$ and an anti-Hermitian magnetic half in $\mathbb B_\Phi$, and the Hermitian form carries the energy and the Poynting vector.
3. Dispersion makes $c$ and $n$ frequency-dependent, while the magnetoelectric term raises the order and still yields one quaternionic equation with an exact equivalence.
4. Inhomogeneous media yield a Vekua equation — the vacuum operator plus right-multiplications by the medium gradients — which reduces in the static case to a Schrödinger problem via the Riccati condition.
5. Interfaces make $\tilde F$ jump without any physical discontinuity, and beyond linearity the scheme survives only as rescaling or as a higher-order equation.

## One-Sentence Version

A medium in this formulation supplies the local unit $c=1/\sqrt{\epsilon\mu}$ and the impedance $Z=\sqrt{\mu/\epsilon}$ of the algebra's complex structure, so the single equation and the two-sector split of the field hold in every medium, while dispersion, the magnetoelectric coupling, inhomogeneity and nonlinearity change only the constitutive map and the order of the reduction.

## What This Simplification Omits

- The generating quartet and pseudoanalytic inverse reduction, the full fundamental-solution construction for $\mathcal D_{\vec\alpha}$, the plane-wave convention section, the Pauli–gamma legacy discussion, and the summary, notation table and further reading.

Kept: the claim; the symbol list; the $r_t^{\prime}=ct^{\prime}$ reading, $c$ as unit, the factorisation and the cancelled medium factors; the two halves, the projections, the Hermitian energy form and the split Maxwell equations; the five-row medium table with the dispersive, chiral and nonlinear detail including $\mathcal M$; the carrier identity, the scalar-product identity, the exact pair, the Vekua equation with both coefficients, the $\mathcal D_{\vec\alpha}$ problem and the Schrödinger reduction with the Riccati condition; the interface conditions, the jump of $\tilde F$, Snell and the Fresnel coefficients with $R+T=1$; the vacuum limit, the three departures and the two warnings.
