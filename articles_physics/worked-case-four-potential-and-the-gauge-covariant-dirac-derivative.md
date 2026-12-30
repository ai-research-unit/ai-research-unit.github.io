# __Worked Case: The Four-Potential and the Gauge-Covariant Dirac Derivative__

## Introduction

This is the sixth worked case in the series that reads one pair of elements — one material and one informational — and uses both sides as working objects. The pair is the four-potential and its Hermitian reading:

$$
\tilde A_\Phi=i a'_t\,e_t+\vec A_\Phi\in\mathbb{B}_\Phi,
\qquad
i\tilde A_\Phi=-a'_t\,e_t+i\vec A_\Phi\in\mathbb{B}_\Psi,
\qquad
-i\tilde A_\Phi=a'_t\,e_t-i\vec A_\Phi\in\mathbb{B}_\Psi
\quad\text{(positive representative)} .
$$

The material side is the connection: it transforms by a gradient, its curvature is the gauge-invariant field strength, and the field strength is the commutator of covariant derivatives. The informational side is the same connection inserted into the covariant derivative acting on the biquaternion Dirac field: the local $U(1)$ phase is central, the covariant derivative is covariant, the field-strength commutator is the curvature, and the mass term preserves the phase while breaking the axial symmetry. The case is the minimal-coupling article read through the switch.

The conventions are those of *The Switch Between the Material Elements and Their Informational Reading* and *Correspondences between the Common Elements of the Material and the Informational Sectors*. The reading of $\tilde A_\Phi$ is $+i\tilde A_\Phi$; its negative is the positive representative. The connection, the covariant derivative, the curvature and the local phase are those of *The Minimal Coupling in Biquaternionic Form*; the Dirac pair is that of *The Free Dirac Equation in Biquaternionic Form*; the field-strength biquaternion and the gauge transformation are those of *Maxwell's Equations in the Biquaternionic Formulation*.

## The Pair and Its Form

**The material four-potential.** Write

$$
\tilde A_\Phi=i a'_t\,e_t+\vec A_\Phi,
\qquad
a'_t\in\mathbb{R},
\qquad
\vec A_\Phi=A_x\vec e_x+A_y\vec e_y+A_z\vec e_z,
$$

so the temporal coefficient is imaginary and the vector coefficients are real: $\tilde A_\Phi\in\mathbb{B}_\Phi$. A pure gauge shift by a real scalar function $\Gamma$, $\tilde A_{\Phi,2}=\tilde A_\Phi-\tilde\nabla_\Phi\Gamma$, stays in $\mathbb{B}_\Phi$, because

$$
\tilde\nabla_\Phi\Gamma
=-i\frac{\partial\Gamma}{\partial r'_t}e_t+\sum_{\imath\in\{x,y,z\}}\vec e_{\imath}\frac{\partial\Gamma}{\partial r_{\imath}}\in\mathbb{B}_\Phi .
$$

**The reading.** Multiplication by $i$ gives the Hermitian element

$$
i\tilde A_\Phi=-a'_t\,e_t+i\vec A_\Phi\in\mathbb{B}_\Psi,
\qquad
(i\tilde A_\Phi)^{*}=i\tilde A_\Phi,
\qquad
N\bigl(i\tilde A_\Phi\bigr)=a_t'^{2}-\lvert\vec A_\Phi\rvert^{2},
$$

and the positive representative is $-i\tilde A_\Phi=a'_t e_t-i\vec A_\Phi$. The reading returns the potential: $i(-i\tilde A_\Phi)=\tilde A_\Phi$, and $i(i\tilde A_\Phi)=-\tilde A_\Phi$. The matrix image is

$$
\mathsf M_2\bigl(i\tilde A_\Phi\bigr)=-a'_t I_2+\vec A_\Phi\cdot\boldsymbol\sigma,
\qquad
\mathsf M_2\bigl(-i\tilde A_\Phi\bigr)=a'_t I_2-\vec A_\Phi\cdot\boldsymbol\sigma,
$$

with eigenvalues $-a'_t\pm\lvert\vec A_\Phi\rvert$ and $a'_t\pm\lvert\vec A_\Phi\rvert$ respectively, and determinant $a_t'^{2}-\lvert\vec A_\Phi\rvert^{2}$ for both. The eigenvalues are gauge-dependent; the determinant is not invariant either, because the potential itself is not gauge invariant. The invariant is the curvature below.

**Sign convention.** The corpus's covariant derivative is $D\tilde\Xi=\tilde\nabla_\Phi\tilde\Xi+i\kappa\tilde A_\Phi\tilde\Xi$, multiplying the field on the left. The coupling constant $\kappa$ is the charge of the field; setting $\kappa=0$ restores the global theory. The connection transforms as $\tilde A_{\Phi,2}=\tilde A_\Phi-\tilde\nabla_\Phi\Gamma$, with $\Gamma$ the real gauge function, and the local phase is the central element $\digamma_{\mathrm{cph}}=\exp(i\kappa\Gamma)$.

## The Material Side: Connection and Curvature

**The connection is not invariant.** Under a local phase the potential shifts by a gradient:

$$
\tilde A_{\Phi,2}=\tilde A_\Phi-\tilde\nabla_\Phi\Gamma,
\qquad
a'_{t,2}=a'_t+\frac{\partial\Gamma}{\partial r'_t},
\qquad
\vec A_{\Phi,2}=\vec A_\Phi-\vec\nabla_\Phi\Gamma .
$$

The decomposition of the shift into its temporal and spatial parts is one equation in $\mathbb{B}_\Phi$; the scalar part shifts by the time derivative and the vector part by the spatial gradient. A potential is a representative of a class, not a gauge-invariant object.

**The curvature is invariant.** The field strength is the vector part of $(\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi$:

$$
\tilde F=\mathrm{Vect}\bigl((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi\bigr)
=\frac{1}{2}\sum_{\imath,\jmath\in\{t,x,y,z\}}F_{\imath\jmath}\,\bar e_{\imath}e_{\jmath},
\qquad
F_{\imath\jmath}=\frac{\partial A_{\jmath}}{\partial R_{\imath}}-\frac{\partial A_{\imath}}{\partial R_{\jmath}} .
$$

Under the gauge shift, $(\tilde\nabla_\Phi)^{\natural}\tilde A_{\Phi,2}=(\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi-(\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi\Gamma$, and the second term is $-\Box_\Phi\Gamma\,e_t$, its vector part is zero. Hence $\tilde F_2=\tilde F$ exactly. The scalar part of the same product is the divergence $\sum_{\imath}\partial A_{\imath}/\partial R_{\imath}$, the quantity the corpus calls $S$; it is an artefact of the representative and transforms as $S_2=S-\Box_\Phi\Gamma$. The Lorenz fixing condition $S=0$ is a choice of representative; the curvature $\tilde F$ does not depend on it.

**The curvature is the commutator.** In the abelian case the covariant derivative components are

$$
D_{\imath}=\frac{\partial}{\partial R_{\imath}}+i\kappa A_{\imath},
\qquad
[D_{\imath},D_{\jmath}]=i\kappa F_{\imath\jmath},
\qquad
\tilde F=\frac{1}{2i\kappa}\sum_{\imath,\jmath}[D_{\imath},D_{\jmath}]\,\bar e_{\imath}e_{\jmath}.
$$

The field strength is the failure of covariant derivatives to commute, packaged into the vector part of $(\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi$. Composing the derivative with its conjugate gives

$$
D^{\natural}D=\sum_{\imath}D_{\imath}^{2}+i\kappa\tilde F,
$$

so the curvature is also the central term in the quadratic covariant operator. The material sector carries the connection, the transformation law, the curvature and the commutator identity.

## The Informational Side: Minimal Coupling and Covariant Dirac Equation

**The covariant derivative.** The minimal coupling replaces the gradient on the field by

$$
D\tilde\Xi=\tilde\nabla_\Phi\tilde\Xi+i\kappa\tilde A_\Phi\tilde\Xi .
$$

The chiral Dirac pair of *The Free Dirac Equation in Biquaternionic Form* is the massless pair $\tilde\nabla_\Phi\tilde\Xi_R=0$, $(\tilde\nabla_\Phi)^{\natural}\tilde\Xi_L=0$, or the massive pair

$$
\tilde\nabla_\Phi\tilde\Xi_R=2\pi\nu_m\tilde\Xi_L,
\qquad
(\tilde\nabla_\Phi)^{\natural}\tilde\Xi_L=2\pi\nu_m\tilde\Xi_R .
$$

The mass term is **linear** in the field, so the central phase passes through it; the continuous phase symmetry survives the mass. The coupled equations are $D\tilde\Xi_R=2\pi\nu_m\tilde\Xi_L$ and $D^{\natural}\tilde\Xi_L=2\pi\nu_m\tilde\Xi_R$, with $D^{\natural}$ the conjugate covariant derivative.

**Covariance under the local phase.** Let $\digamma_{\mathrm{cph}}=\exp(i\kappa\Gamma)$ be central. Because it is central and of modulus one, $\tilde\nabla_\Phi(\digamma_{\mathrm{cph}}\tilde\Xi)=\digamma_{\mathrm{cph}}\tilde\nabla_\Phi\tilde\Xi+i\kappa\digamma_{\mathrm{cph}}(\tilde\nabla_\Phi\Gamma)\tilde\Xi$. With the transformed connection $\tilde A_{\Phi,2}=\tilde A_\Phi-\tilde\nabla_\Phi\Gamma$,

$$
\begin{aligned}
D_2\bigl(\digamma_{\mathrm{cph}}\tilde\Xi\bigr)
&=\tilde\nabla_\Phi(\digamma_{\mathrm{cph}}\tilde\Xi)+i\kappa\tilde A_{\Phi,2}\digamma_{\mathrm{cph}}\tilde\Xi\\
&=\digamma_{\mathrm{cph}}\tilde\nabla_\Phi\tilde\Xi+i\kappa\digamma_{\mathrm{cph}}(\tilde\nabla_\Phi\Gamma)\tilde\Xi
+i\kappa\tilde A_\Phi\digamma_{\mathrm{cph}}\tilde\Xi
-i\kappa(\tilde\nabla_\Phi\Gamma)\digamma_{\mathrm{cph}}\tilde\Xi\\
&=\digamma_{\mathrm{cph}}\bigl(\tilde\nabla_\Phi\tilde\Xi+i\kappa\tilde A_\Phi\tilde\Xi\bigr)
=\digamma_{\mathrm{cph}}D\tilde\Xi .
\end{aligned}
$$

The two $\tilde\nabla_\Phi\Gamma$ terms cancel, and the equation $D\tilde\Xi=0$ is covariant. The same covariance holds for the massive pair, because each mass term carries one factor of the field and one factor of the central phase $\digamma_{\mathrm{cph}}$. The local $U(1)$ is realized on the pair.

**The curvature of the coupled operator.** The commutator of the components of $D$ is the field strength:

$$
[D_{\imath},D_{\jmath}]=i\kappa F_{\imath\jmath},
\qquad
\tilde F=\frac{1}{2i\kappa}\sum_{\imath,\jmath}[D_{\imath},D_{\jmath}]\,\bar e_{\imath}e_{\jmath}.
$$

The field strength is the curvature of the connection, and the curvature is the commutator of the covariant derivatives acting on the Dirac field. The quadratic operator $D^{\natural}D=\sum_{\imath}D_{\imath}^{2}+i\kappa\tilde F$ has the same curvature term as in the material sector.

**The phase and the axial symmetry.** The central phase multiplies both chiral parts by the same factor, $\digamma_{\mathrm{cph}}\tilde\Xi_{L,R}$. It survives the mass term. The axial rotation multiplies the two parts by opposite phases, $\tilde\Xi_R\mapsto e^{i\theta}\tilde\Xi_R$, $\tilde\Xi_L\mapsto e^{-i\theta}\tilde\Xi_L$; the mass term pairs the two values and carries the relative factor $e^{2i\theta}$, so the continuous axial symmetry is broken by the mass. The mass breaks the axial symmetry and not the central $U(1)$. The local phase derived above therefore applies to the massive Dirac field as well as to the massless one.

**The field strength in the Maxwell normalization.** The same potential is the four-potential of the Maxwell field; the field strength is the biquaternionic $\tilde F=i\vec E-c\vec B$ of *Maxwell's Equations in the Biquaternionic Formulation*, the equation is $\tilde\nabla_\Phi\tilde F=-Z\tilde J_\Phi$, and in the Lorenz fixing condition $\Box_\Phi\tilde A_\Phi=-4\pi\mu\tilde J_\Phi$. The gauge freedom of the potential is the redundancy that *Canonical Quantization of the Biquaternion Maxwell Field* records as the framework's inability to fix the gauge; the minimal-coupling article identifies it as the local form of the central global symmetry.

## A Numerical Instance: Gauge Dependence of the Reading

Take the material potential

$$
\tilde A_\Phi=i\,0.8\,e_t+0.5\,\vec e_x,
\qquad
a'_t=0.8,
\qquad
\vec A_\Phi=0.5\,\vec e_x .
$$

The reading is $i\tilde A_\Phi=-0.8e_t+0.5i\vec e_x$. Its eigenvalues are

$$
\eta_\pm=-0.8\pm0.5=-0.3,\,-1.3,
\qquad
\det\mathsf M_2\bigl(i\tilde A_\Phi\bigr)=0.8^{2}-0.5^{2}=0.39 .
$$

Now shift by the gauge function $\Gamma=0.3\,r_x$. Since $\tilde\nabla_\Phi\Gamma=0.3\vec e_x$,

$$
\tilde A_{\Phi,2}=i\,0.8\,e_t+0.2\,\vec e_x,
$$

and the reading is $i\tilde A_{\Phi,2}=-0.8e_t+0.2i\vec e_x$, with eigenvalues $-0.6$, $-1.0$ and determinant $0.8^{2}-0.2^{2}=0.60$. The reading and its spectrum changed; the potential changed; the curvature did not. Both potentials are constant, so $\tilde F=0$ for both, and the shift is a pure gradient. The gauge-invariant object is the curvature, not the Hermitian reading of the potential.

The covariant-derivative check in the same instance: with $D\tilde\Xi=\tilde\nabla_\Phi\tilde\Xi+i\kappa\tilde A_\Phi\tilde\Xi$, the local phase $\digamma_{\mathrm{cph}}=\exp(i\kappa\Gamma)$ with $\Gamma=0.3r_x$ has gradient $0.3\vec e_x$; the derivative of the field produces the term $i\kappa\digamma_{\mathrm{cph}}(0.3\vec e_x)\tilde\Xi$, the shifted connection contributes $-i\kappa(0.3\vec e_x)\digamma_{\mathrm{cph}}\tilde\Xi$, and the two cancel. At $\kappa=0$ the connection decouples and the global theory is restored.

## Checks

1. **Reading and spectrum.** $i\tilde A_\Phi\in\mathbb{B}_\Psi$; eigenvalues $-a'_t\pm\lvert\vec A_\Phi\rvert$; determinant $a_t'^{2}-\lvert\vec A_\Phi\rvert^{2}$; matrix image $-a'_tI_2+\vec A_\Phi\cdot\boldsymbol\sigma$.
2. **Gauge transformation.** $\tilde A_{\Phi,2}=\tilde A_\Phi-\tilde\nabla_\Phi\Gamma$ stays in $\mathbb{B}_\Phi$; $\tilde A_\Phi$ and its reading are gauge-dependent.
3. **Curvature invariance.** $\tilde F_2=\mathrm{Vect}((\tilde\nabla_\Phi)^{\natural}\tilde A_{\Phi,2})=\mathrm{Vect}((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi)=\tilde F$, because $(\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi\Gamma=\Box_\Phi\Gamma\,e_t$ is scalar.
4. **Commutator.** $[D_{\imath},D_{\jmath}]=i\kappa F_{\imath\jmath}$ in the abelian case; $\tilde F=\frac{1}{2i\kappa}\sum_{\imath,\jmath}[D_{\imath},D_{\jmath}]\bar e_{\imath}e_{\jmath}$.
5. **Covariance.** $D_2(\digamma_{\mathrm{cph}}\tilde\Xi)=\digamma_{\mathrm{cph}}D\tilde\Xi$ for $\digamma_{\mathrm{cph}}=\exp(i\kappa\Gamma)$; the massless equation $D\tilde\Xi=0$ and the massive pair are covariant.
6. **Phase and mass.** The phase is central and survives the mass term; the axial rotation is broken by the mass, the relative factor being $e^{2i\theta}$.
7. **Limits.** $\kappa\to0$ restores the global theory; $S=\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi)$ transforms as $S_2=S-\Box_\Phi\Gamma$, so the Lorenz fixing $S=0$ is a representative choice.
8. **Numerical.** For $\tilde A_\Phi=i0.8e_t+0.5e_x$: eigenvalues $-0.3,-1.3$, determinant $0.39$. After $\Gamma=0.3r_x$: eigenvalues $-0.6,-1.0$, determinant $0.60$; curvature unchanged.

## What the Case Does Not Say

The four-potential is not a state and its Hermitian reading is not a density matrix. The reading's eigenvalues are gauge-dependent; the case does not attach a probability to them. The curvature $\tilde F$ is the gauge-invariant object of the material sector, and the covariant derivative and its commutator are the quantum objects of the informational side.

The case does not derive non-abelian connections or compact gauge groups. The algebra supplies the non-commutativity of $\mathfrak{gl}(2,\mathbb{C})$, not the compactness of a simple algebra such as $\mathrm{SU}(2)$; the reality condition needed to select a compact group is an open question of the minimal-coupling article and is not settled here.

The case does not make the model predictive for the coupling constant. The parameter $\kappa$ measures the charge and is inserted by the principle; the algebra does not supply its value.

## Summary

The material four-potential $\tilde A_\Phi=ia'_t e_t+\vec A_\Phi$ is the connection; under a local phase it shifts by a gradient, $\tilde A_{\Phi,2}=\tilde A_\Phi-\tilde\nabla_\Phi\Gamma$, and its curvature $\tilde F=\mathrm{Vect}((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi)=\frac{1}{2}\sum F_{\imath\jmath}\bar e_{\imath}e_{\jmath}$ is gauge invariant and equals the commutator of the covariant derivatives. Its Hermitian reading $i\tilde A_\Phi=-a'_te_t+i\vec A_\Phi$ has eigenvalues $-a'_t\pm\lvert\vec A_\Phi\rvert$ and determinant $a_t'^{2}-\lvert\vec A_\Phi\rvert^{2}$; it is gauge-dependent, and its matrix image is $-a'_tI_2+\vec A_\Phi\cdot\boldsymbol\sigma$. The covariant derivative $D\tilde\Xi=\tilde\nabla_\Phi\tilde\Xi+i\kappa\tilde A_\Phi\tilde\Xi$ acts on the biquaternion Dirac pair; the local central $U(1)$ phase $\digamma_{\mathrm{cph}}=\exp(i\kappa\Gamma)$ makes $D\tilde\Xi$ covariant, the field strength is the curvature $[D_{\imath},D_{\jmath}]=i\kappa F_{\imath\jmath}$, and the quadratic operator is $D^{\natural}D=\sum D_{\imath}^{2}+i\kappa\tilde F$. The mass preserves the central phase and breaks the axial symmetry. The material sector carries the connection, the transformation and the curvature; the informational sector carries the covariant derivative, the covariance of the Dirac equation and the commutator curvature; the potential is representative-dependent, the curvature is not.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\tilde A_\Phi=ia'_t e_t+\vec A_\Phi$ | material four-potential / connection |
| $i\tilde A_\Phi=-a'_t e_t+i\vec A_\Phi$ | reading, Hermitian, eigenvalues $-a'_t\pm\lvert\vec A_\Phi\rvert$ |
| $\tilde A_{\Phi,2}=\tilde A_\Phi-\tilde\nabla_\Phi\Gamma$ | local gauge transformation |
| $\tilde F=\mathrm{Vect}((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi)$ | gauge-invariant field strength / curvature |
| $F_{\imath\jmath}=\partial A_{\jmath}/\partial R_{\imath}-\partial A_{\imath}/\partial R_{\jmath}$ | curvature components |
| $D=\tilde\nabla_\Phi+i\kappa\tilde A_\Phi$ | covariant derivative, left multiplication |
| $D_{\imath}=\partial/\partial R_{\imath}+i\kappa A_{\imath}$ | covariant derivative components |
| $[D_{\imath},D_{\jmath}]=i\kappa F_{\imath\jmath}$ | curvature as commutator (abelian) |
| $D^{\natural}D=\sum_{\imath}D_{\imath}^{2}+i\kappa\tilde F$ | quadratic covariant operator |
| $\digamma_{\mathrm{cph}}=\exp(i\kappa\Gamma)$ | local central $U(1)$ phase |
| $\tilde\nabla_\Phi\tilde\Xi_R=2\pi\nu_m\tilde\Xi_L$, $(\tilde\nabla_\Phi)^{\natural}\tilde\Xi_L=2\pi\nu_m\tilde\Xi_R$ | massive Dirac pair |
| $\mathsf M_2$ | matrix image, $\mathsf M_2(e_t)=I_2$, $\mathsf M_2(\vec e_{\imath})=-i\sigma_{\imath}$ |

## Further Reading

In *Biquaternion Universe Informational-Material Relations*. [The Switch Between the Material Elements and Their Informational Reading](the-switch-between-the-material-elements-and-their-informational-reading.html) fixes the reading and its sign; [Correspondences between the Common Elements of the Material and the Informational Sectors](correspondences-between-the-common-elements-of-the-material-and-the-informational-sectors.html) places the four-potential and its reading in the two lists; the earlier worked cases place the four-momentum, the mechanical momentum and the four-velocity in the same framework.

In *Biquaternion Universe Informational Quantum Physics*. *The Minimal Coupling in Biquaternionic Form* derives the central global phase, the connection, the covariant derivative, the curvature and the commutator; *The Free Dirac Equation in Biquaternionic Form* supplies the chiral pair and the mass term; *Maxwell's Equations in the Biquaternionic Formulation* supplies the field-strength biquaternion and the gauge transformation; *The Covariant Derivative and Connection in Biquaternionic Form* is the companion on the covariant derivative.
