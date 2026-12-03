# __Local Transformations of the First and Second Kind in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/local-transformations-of-the-first-and-second-kind-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The transformation Tanişli calls a local transformation of the first kind is the corpus's duality rotation, and because its parameter is an arbitrary function of the coordinates it is a transformation of the second kind by Weyl's classification, so its alleged consequence — the Poynting theorem — is not a conservation law but the field equation contracted with its own conjugate.

**Symbols:** $F=\vec E+i\vec B$ the source's bivector, with $\vec B$ quoted in units of $\vec E/c$ so that it is the Riemann–Silberstein vector $\vec N=\vec E+ic\vec B$; $\vec\nabla_\Phi=i\partial/\partial r_t^{\prime}e_t+\partial/\partial r_x\vec e_x+\partial/\partial r_y\vec e_y+\partial/\partial r_z\vec e_z$ the biquaternionic gradient; $\alpha=\theta_{\mathrm{cph}}$ the transformation's infinitesimal parameter, a function of $x$ and $r_t^{\prime}$; $\mathrm{Lag}=F^*\cdot\nabla F$ the complex first-order density; $u=\frac12(E_x^2+E_y^2+E_z^2+B_x^2+B_y^2+B_z^2)$ the energy density; $I_1=\vec E^2-c^2\vec B^2$, $I_2=\vec E\cdot\vec B$.

## The Load-Bearing Ideas

### 1. What the source does

The paper writes the source-free Maxwell equations as the single biquaternion equation $\vec\nabla_\Phi F=0$, takes the first-order density $\mathrm{Lag}=F^*\cdot\nabla F$ with $F$ and $F^*$ varied independently, and applies the transformation $F\to F_2=(1+\alpha)e_tF$ with $\alpha$ an arbitrary infinitesimal function of $x$ and $r_t^{\prime}$. Substituting, $\delta\mathrm{Lag}=F^*\cdot(\vec\nabla_\Phi\alpha)F+\alpha(\vec\nabla_\Phi F)$, and the second term vanishes by the field equation. The action variation is then $\delta A=-\int dr_t^{\prime}\int dx\,F^*\cdot(\vec\nabla_\Phi\alpha)F=0$, and after an integration by parts the paper reports $F^*\cdot(\vec\nabla_\Phi F)=0$, which it calls the conservation of energy. Expanded with the two curl equations this is $\partial u/\partial r_t^{\prime}+\operatorname{div}(\vec E\times\vec B)=0$ — the Poynting theorem, with $\vec S=\vec E\times\vec B$ — and the paper's conclusion is that energy conservation has been obtained without Noether's theorem applied to a second-order Lagrangian.

### 2. The transformation is the duality rotation

With the magnetic field in units of $\vec E/c$, the source's $F=\vec E+i\vec B$ is exactly $\vec N$, so the transformation is the corpus's duality rotation $\vec N\mapsto e^{-i\theta_{\mathrm{dua}}}\vec N$, which at $\theta_{\mathrm{dua}}=\pi/2$ is the classical exchange of electricity and magnetism. Under a rotation by $\alpha$ the invariants move as $I_1\mapsto I_1\cos2\alpha-2cI_2\sin2\alpha$ and $2cI_2\mapsto 2cI_2\cos2\alpha+I_1\sin2\alpha$, while $\vec E^2+c^2\vec B^2$ is unchanged, as it must be since that is the length of $\vec N$. A remark on $(1+\alpha)$: to first order it is $\exp(\alpha)$, and the paper identifies that with $\exp(i\alpha)$, but the two agree only when $\alpha$ is purely imaginary — for real $\alpha$ they are different transformations.

### 3. The two kinds, and the inversion of names

Weyl's classification fixes the vocabulary, and the paper inverts it.

| kind | parameter | conclusion |
| --- | --- | --- |
| first kind | finitely many constants | one conserved current per parameter |
| second kind | arbitrary functions of the coordinates | one differential identity per function, no conservation law |

The transformation $F\to(1+\alpha)F$ with $\alpha=\alpha(r_x,r_t^{\prime})$ depends on an arbitrary function of the coordinates, so it is a transformation of the second kind by that definition, whatever it is called. The consequence for the argument is direct: the paper's transformation is local and the paper's conclusion is a conservation law, which is the combination the second theorem excludes; a local transformation does carry a differential identity, and an identity is what the result actually is.

### 4. A local phase is not a symmetry of the free equation

There is a sharper objection than the naming, and it is checkable: with $\alpha$ varying, the transformation does not preserve the equation it is applied to. In the corpus's variables the free equations are $i\partial\vec N/\partial r_t^{\prime}=c\operatorname{rot}\vec N$ and $\operatorname{div}\vec N=0$; under $\vec N\mapsto e^{i\theta_{\mathrm{cph}}}\vec N$ the two sides become $e^{i\theta_{\mathrm{cph}}}(i\partial\vec N/\partial r_t^{\prime}-(\partial\theta_{\mathrm{cph}}/\partial r_t^{\prime})\vec N)$ and $e^{i\theta_{\mathrm{cph}}}(c\operatorname{rot}\vec N+ic(\vec\nabla_\Phi\theta_{\mathrm{cph}})\times\vec N)$, so the equation survives only when $-(\partial\alpha/\partial r_t^{\prime})\vec N=ic(\vec\nabla_\Phi\alpha)\times\vec N$, which is not an identity. For constant $\alpha$ every derivative vanishes and the equation is preserved. On a free plane wave with $\vec\nu_\Phi\cdot\vec E_0=0$ and $\vec B_0=2\pi\vec\nu_\Phi\times\vec E_0/\omega$, the residual $|i\partial\vec N/\partial r_t^{\prime}-c\operatorname{rot}\vec N|$ is $5.6\times10^{-12}$ at constant phase — the finite-difference floor — and $2.4\times10^{-1}$ at the local phase $\alpha=0.5x-0.3z$, against a field scale of $5.1\times10^{-1}$. Smallness of $\alpha$ does not remove this: the extra terms are first order in the derivatives of $\alpha$, not in $\alpha$ itself, so they survive the infinitesimal limit.

### 5. What the construction actually establishes

The Lagrangian is not a real action: $\mathrm{Lag}=F^*\cdot\nabla F$ is complex-valued and linear in $F^*$ and in the derivatives of $F$, so varying $F^*$ gives the field equation algebraically. The "conservation law" is then a consequence of that equation, not of the symmetry: $F^*\cdot(\vec\nabla_\Phi F)=0$ is the field equation contracted with the conjugate field, and its expansion is the Poynting identity. The corpus's own route to the same law is translation invariance, the real part of the biquaternion balance obtained from Noether's first theorem with translation symmetry. What is worth keeping from the paper is the naming issue — calling a transformation with a position-dependent parameter one "of the first kind" is precisely the inversion Weyl's classification forbids — and the observation that a local phase is not a symmetry of the free Maxwell equation.

### 6. Three printed defects

These are recorded, not resolved; the paper's final result is correct and does not depend on them. First, the product rule contradicts the basis rule: the basis rule $\vec e_{\imath}\vec e_{\jmath}=-\delta_{\imath\jmath}e_t+\epsilon_{\imath\jmath k}\vec e_{\imath}$ gives $\vec e_x\vec e_y=\vec e_z$, while the printed product rule $PQ=P_0Q_t-\vec P\cdot\vec Q+P_0Q+PQ_0+iP\times Q$ gives $i\vec e_z$ — the two differ by a factor $i$ on the cross term and cannot both hold. Second, the sign of the imaginary part: with the printed gradient and $F=\vec E+i\vec B$, $|\vec\nabla_\Phi F|=9.4\times10^{-1}$ on a free plane wave against a field scale of $4.8\times10^{-1}$, whereas $F=\vec E-i\vec B$ gives $3.3\times10^{-10}$, so the consistent object is $\vec E-i\vec B$. Third, the sign of the expansion: the printed second block $\vec E\cdot\operatorname{rot}\vec B-\vec B\cdot\operatorname{rot}\vec E$ equals $-\operatorname{div}(\vec E\times\vec B)$ by $\operatorname{div}(\vec A\times\vec B)=\vec B\cdot\operatorname{rot}\vec A-\vec A\cdot\operatorname{rot}\vec B$, so with the first block equal to $\partial u/\partial r_t^{\prime}$ the printed expansion reads $\partial u/\partial r_t^{\prime}-\operatorname{div}(\vec E\times\vec B)=0$, the wrong sign against the Poynting theorem.

## What the Article Does Not Claim

- It does not resolve the printed algebra's internal inconsistencies.
- It does not establish the source's claim that the construction eliminates translational invariance.
- It does not claim a new conservation law.
- It does not treat the source's complex Lagrangian as a real action.

## Five-Sentence Summary

1. The paper writes free Maxwell as $\vec\nabla_\Phi F=0$ with a complex first-order Lagrangian and applies a transformation whose parameter is an arbitrary function of position.
2. That transformation is the duality rotation of the Riemann–Silberstein vector, and the $(1+\alpha)$ spelling matches the exponential only for imaginary $\alpha$.
3. A position-dependent parameter makes it a transformation of the second kind, whose consequence is a differential identity, not a conservation law.
4. The local phase does not preserve the free equation, since the extra terms are first order in the derivatives of the parameter and do not vanish as it shrinks.
5. What the construction yields is the field equation contracted with its conjugate — the Poynting identity — and the printed algebra carries three internal defects that the final result does not depend on.

## One-Sentence Version

The paper's "local transformation of the first kind" is the duality rotation, and being local it is a transformation of the second kind whose consequence is the Poynting identity implied by the field equation, not a conservation law derived from a symmetry.

## What This Simplification Omits

- The open questions on the Noether current of the duality rotation, the scaling symmetry of the free field and the first-order Lagrangian; the summary, the notation table and the further reading.

Kept: the claim; the symbol list; the source's equation, Lagrangian, transformation, variation, integration by parts, the reported result and the Poynting expansion; the identification with the duality rotation, the rotated invariants, the unchanged $\vec E^2+c^2\vec B^2$ and the $(1+\alpha)$ remark; the two-kinds table and the inversion; the non-preservation argument with both transformed sides, the constant-$\alpha$ case and the residual numbers $5.6\times10^{-12}$, $2.4\times10^{-1}$, $5.1\times10^{-1}$; the complex-Lagrangian, contraction and translation-invariance readings; and all three printed defects with $9.4\times10^{-1}$, $4.8\times10^{-1}$, $3.3\times10^{-10}$ and the sign identity.
