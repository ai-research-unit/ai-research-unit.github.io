# __Maxwell's Equations in the Biquaternionic Formulation (simplified)__

----> <a href="../articles_physics/maxwells-equations-in-the-biquaternionic-formulation.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** In a linear, isotropic, non-dispersive medium Maxwell's four equations collapse into the single biquaternionic equation $\tilde\nabla_\Phi\tilde F=-Z\tilde J_\Phi$, whose causal solution is a retarded convolution and whose vacuum half is a four-dimensional Cauchy–Riemann condition.

**Symbols:** $\tilde F=\vec F=i\vec E-c\vec B$ the field-strength biquaternion (imaginary electric part, real magnetic part); $\tilde A_\Phi=A_0+\vec A$ the potential biquaternion; $\tilde\nabla_\Phi=e_t\partial/\partial R_t+\vec e_{\imath}\partial/\partial R_{\imath}$ the biquaternionic gradient with $(r_t^{\prime})$ the physical time and $\partial/\partial R_t=-i\partial/\partial r_t^{\prime}$; $\operatorname{Sc}$ the scalar part and $\operatorname{Vect}$ the vector part; $\tilde J_\Phi=ic\rho e_t+\vec J$ the four-current; $Z=\sqrt{\mu/\epsilon}$; $c=1/\sqrt{\epsilon\mu}$; $\Box_\Phi$ the d'Alembertian; $G_{\Box,\Phi}=(4\pi R)^{-1}\delta(r_t^{\prime}-R)$ the scalar retarded kernel; $R=|\vec r|$ and $\vec u_R=\vec r/R$.

## The Load-Bearing Ideas

### 1. The field strength is the antisymmetric part of a gradient

The field is a pure-vector biquaternion $\tilde F=\vec F=i\vec E-c\vec B$, and it is built as $\tilde F=c((\tilde\nabla_\Phi)^\natural\tilde A_\Phi-\operatorname{Sc}((\tilde\nabla_\Phi)^\natural\tilde A_\Phi))$ — the vector part of the conjugate gradient of the potential, times the speed $c$. The computation has three steps: with $\tilde A_\Phi=A_0+\vec A$ and $(\tilde\nabla_\Phi)^\natural=e_t\partial/\partial R_t-\vec e_{\imath}\partial/\partial R_{\imath}$, the scalar part is $\partial A_0/\partial R_t+\operatorname{div}\vec A$ and the vector part is $\partial\vec A/\partial R_t-\vec\nabla_\Phi A_0-\operatorname{rot}\vec A$, the rotation being the antisymmetric part of $\vec e_{\imath}\vec e_j$; then $\partial/\partial R_t=-i\partial/\partial r_t^{\prime}$ turns the two derivative terms into $\frac{i}{c}\vec E$; and the third step fixes the normalisation constant $c$. The imaginary electric part and the real magnetic part follow from the $ir_t^{\prime}$ convention, in which the electric field carries the time index.

### 2. The source, and the single equation

The source is the four-current $\tilde J_\Phi=J_0e_t+\vec J=ic\rho e_t+\vec J$, carrying charge density in its scalar part and current density in its vector part, and the field equation is $\tilde\nabla_\Phi\tilde F=-Z\tilde J_\Phi$.

| object | what it carries | where the medium enters |
| --- | --- | --- |
| $\tilde F=i\vec E-c\vec B$ | the field, as one pure vector | through the speed $c$ |
| $\tilde J_\Phi=ic\rho e_t+\vec J$ | charge and current density | not at all |
| $Z=\sqrt{\mu/\epsilon}$ | the mismatch of the two constitutive constants | the single normalisation factor |

The factor $Z$ is the whole difference between the four-current and the combination $i\rho/\epsilon\,e_t+Z\vec J$ the component equations require, since $Z\,ic=i/\epsilon$ by $c=1/\sqrt{\epsilon\mu}$. No explicit $\epsilon$ appears in the field equation: the medium is carried by the definition of $\tilde F$ through $c$, and by the one factor $Z$. Taking scalar and vector parts separately recovers the Hamiltonian form, $-\operatorname{div}\vec F=-R_0$ and $\partial/\partial R_t\vec F+\operatorname{rot}\vec F=-\vec R$, which are equivalent to the four standard equations.

### 3. Charge conservation is the integrability condition

The four-current is not arbitrary: $\operatorname{div}\vec J+c\partial\rho/\partial r_t^{\prime}=0$ becomes $\operatorname{Sc}((\tilde\nabla_\Phi)^\natural\tilde J_\Phi)=0$, whose components are $c\partial\rho/\partial r_t^{\prime}+\operatorname{div}\vec J$ because the two factors of $i$ give $i^2=-1$ and the $c$ of the time component stays in place. That is the integrability condition for $\tilde\nabla_\Phi\tilde F=-Z\tilde J_\Phi$: applying $(\tilde\nabla_\Phi)^\natural$ gives $\Box_\Phi\tilde F=-Z(\tilde\nabla_\Phi)^\natural\tilde J_\Phi$, whose left side is a pure vector since $\Box_\Phi$ is scalar, so the scalar part of the right side must vanish.

### 4. The retarded Green's function, and the causal solution

The equation is first order and linear, so its solution is a convolution with the kernel solving $\tilde\nabla_\Phi\tilde G_{\Phi,\tilde\nabla_\Phi}(\tilde Q)=-\delta(\tilde Q)e_t$: the retarded one, vanishing for $r_t^{\prime}<0$ and supported on the future light cone, is $\tilde G_{\Phi,\tilde\nabla_\Phi}=(\tilde\nabla_\Phi)^\natural G_{\Box,\Phi}=\frac{1}{4\pi Rc}\delta^{\prime}(r_t^{\prime}-R)(-ie_t+\vec u_R)+\frac{1}{4\pi R^2}\delta(r_t^{\prime}-R)\vec u_R$. The solution is then $\tilde F(\tilde Q)=+Z\int\tilde G_{\Phi,\tilde\nabla_\Phi}(\tilde Q-\tilde R_{\Phi,2})\tilde J_\Phi(\tilde R_{\Phi,2})d^4R_2$, integrated over the past light cone, so the field at a point depends only on the sources in its past. The scalar part of that formula is where the integrability condition acts: $\operatorname{Sc}(\tilde F)=Z\int G_{\Box_\Phi}(\tilde Q-\tilde R_{\Phi,2})\operatorname{Sc}((\tilde\nabla_\Phi)^\natural\tilde J_\Phi)(\tilde R_{\Phi,2})d^4R_2$, so the boxed solution is a pure vector exactly when the condition holds, and when it fails the field returned carries a scalar equal to the retarded average of the violation. The retarded kernel is distinct from the Cauchy kernel $\tilde Q^\natural/\lVert\tilde Q\rVert^4$ of the elliptic theory: one is the fundamental solution of the hyperbolic operator, the other of the elliptic one.

### 5. The potential is redundant, and the Lorenz condition removes the redundancy

Two potentials give the same field if they differ by a local gradient, $\tilde A_{\Phi,\mathrm g}=\tilde A_\Phi-\tilde\nabla_\Phi\Gamma$ with $\Gamma$ an arbitrary scalar, which is the biquaternionic form of $A_{\imath}\to A_{\imath}-\partial\Gamma/\partial R_{\imath}$. The field is invariant because the gradient of a gradient is central under $(\tilde\nabla_\Phi)^\natural$ — the term $(\tilde\nabla_\Phi)^\natural\tilde\nabla_\Phi\Gamma=\Box_\Phi\Gamma$ is a scalar and drops out of the vector part. The scalar part is not invariant: $S=\operatorname{Sc}((\tilde\nabla_\Phi)^\natural\tilde A_\Phi)$, with components $\partial A_0/\partial R_t+\operatorname{div}\vec A$, transforms as $S_2=S-\Box_\Phi\Gamma$, so $S$ is a redundant degree of freedom and not a physical field. The Lorenz fixing is $S=0$, that is $\frac{1}{c}\partial\xi_{\mathrm{scp}}/\partial r_t^{\prime}+\operatorname{div}\vec A=0$, and with it the potential obeys $\Box_\Phi\tilde A_\Phi=-\mu\tilde J_\Phi$, the factor $\mu$ explicit because the tensor form is $\Box_\Phi A_{\imath}=-\mu J_{\imath}$.

### 6. Dirac is Maxwell with a mass, and the mass is a condition

$\tilde\nabla_\Phi\tilde\Xi_R=2\pi\nu_m\tilde\Xi_L$ at $\nu_m=0$ *is* $\tilde\nabla_\Phi\tilde F=0$; the object differs (vector vs. general element), not the operator. On time-harmonic fields the two Beltrami pairs coincide **iff** $4\pi^2\nu_\Phi^2=\alpha^2$, i.e. **iff** $E^2=p^2c^2+m^2c^4$ — **the dispersion relation is the price of the correspondence, not an input.** Lanczos read the mass as a feedback strength, and his superposed form names the **spin quantisation axis** that a fixed-frame pair cannot show.

### 7. The vacuum equation is a Cauchy–Riemann condition, and it fixes only the left action

The vacuum equation $\tilde\nabla_\Phi\tilde F=0$ is the four-dimensional generalisation of the Cauchy–Riemann analyticity condition, as Lanczos observed in 1919, with the function theory that behind it — Fueter's for real quaternions (1932), later extended to biquaternions — supplying a regularity content: the homogeneous Maxwell pair says the field is a regular biquaternionic function of position, with the Cauchy representation $\tilde F(X)=\frac{-1}{2\pi^2}\int_\Sigma\frac{R}{|R|^4}d^3\Sigma\,\tilde F(Y)$, $R=Y-X$, $|R|^2=R\bar R$. The factor $-1/2\pi^2$ is the Cauchy kernel's normalisation and does not conflict with the $1/4\pi^2$ of the d'Alembertian's fundamental solution. Written with the time derivative alone, $i\partial/\partial r_t^{\prime}\tilde F+D\tilde F=0$; at fixed frequency, $(D_3-\omega/c)\tilde F=0$ with $D_3=\vec e_x\partial/\partial R_x+\vec e_y\partial/\partial R_y+\vec e_z\partial/\partial R_z$ and $2\pi\nu_\Phi=\omega/c=\omega\sqrt{\epsilon\mu}$, whose scalar part is $\operatorname{div}\vec F=0$ — so the field is regular for the shifted three-dimensional Cauchy–Riemann operator. The internal freedom: the equation is Lorentz covariant, a change of frame acting on the left, and since a constant passes through the operator, $\tilde\nabla_\Phi(\tilde F\tilde q_0)=(\tilde\nabla_\Phi\tilde F)\tilde q_0=0$ for any constant $\tilde q_0$ with $\langle\tilde q_0\rangle_\natural=1$, the residual of that identity being at the level of the finite-difference truncation. So the homogeneous equations fix only the left action and leave the right one free up to that constant, and the choice of $\tilde q_0$ decides which Lorentz object the field is: the vacuum Maxwell equation does not determine the spin content of its own solution.

## What the Article Does Not Claim

- It does not take the fluid correspondence as an explanation of electromagnetism.
- It does not present the elimination route as equivalent.
- It does not claim the vacuum equation determines the spin content of its solutions.
- It does not close the source's biquaternionic system.

## Five-Sentence Summary

1. The field strength is a pure-vector biquaternion built from the antisymmetric part of the potential's gradient, with imaginary electric and real magnetic parts.
2. The source is a four-current, and the four Maxwell equations become $\tilde\nabla_\Phi\tilde F=-Z\tilde J_\Phi$ with $Z=\sqrt{\mu/\epsilon}$ the only trace of the medium besides $c$.
3. Charge conservation is exactly the integrability condition $\operatorname{Sc}((\tilde\nabla_\Phi)^\natural\tilde J_\Phi)=0$, which makes the retarded convolution a pure vector.
4. The causal solution is a convolution with $(\tilde\nabla_\Phi)^\natural G_{\Box,\Phi}$, the retarded kernel, whose support is the past light cone.
5. The potential is redundant up to a gradient with a redundant scalar $S$, removed by the Lorenz condition, and the vacuum equation is a Cauchy–Riemann condition fixing only the left action.

## One-Sentence Version

Maxwell's four equations are the single biquaternionic equation $\tilde\nabla_\Phi\tilde F=-Z\tilde J_\Phi$, solvable by a retarded convolution whenever charge is conserved, and its vacuum half is a Cauchy–Riemann condition that fixes only the left action on the field.

## What This Simplification Omits

- The fluid form of the equations, the energy–momentum biquaternion and energy conservation, the Cauchy problem, the Lorentz transformation of the potential, the complexified-spacetime section, the open questions, the notation table and the further reading.

Kept: the claim; the symbol list; the field-strength construction with all three steps and both parts; the current, the single equation, the $Z$ identity, the medium remark and the scalar/vector split; the conservation-as-integrability argument with its component display; the Green's function equation, the explicit two-term retarded kernel, the convolution over the past cone, the scalar-part formula and the Cauchy-kernel contrast; the gauge transformation, the invariance argument, $S$ and its transformation, the Lorenz condition and the potential wave equation; and the Cauchy–Riemann reading with Lanczos and Fueter, the $-1/2\pi^2$ versus $1/4\pi^2$ remark, the time-split and fixed-frequency forms with $2\pi\nu_\Phi$, the right-multiplication freedom at unit norm, and the spin-content conclusion.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra; the law above names none. It is one axis $\vec u_{\mathrm r}$ with one ordered completion, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$. Here the declared axis is the axis of the propagation, which is null, and the projection read is the helicity weight. The two future rays along that axis are the null elements $\tilde{\mathcal L}_{\Phi,+}=i\tilde\Pi_{\mathrm{id},++}=\tfrac12(i e_t-\vec u_{\mathrm r}),\quad \tilde{\mathcal L}_{\Phi,-}=i\tilde\Pi_{\mathrm{id},--}=\tfrac12(i e_t+\vec u_{\mathrm r})$, with vanishing natural norm; in vacuum the wave covector is the ray $\tilde{\mathcal L}_{\Phi,-}=i\tilde\Pi_{\mathrm{id},--}$ up to the frequency, so the axis names one ray and its opposite is the other projector. The identity is derived in [the particular null direction](the-particular-null-direction-one-declared-axis-its-idempotent-and-the-light-ray-it-names_simplified.html).

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ give the operator array in which the statements are read; the mass is the off-diagonal entry coupling the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ are a basis: squares zero, mixed products the two projectors, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=e_t$ their sum. They give the ideals, the $2+2$, the spinor plane and the creation/annihilation pair. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
