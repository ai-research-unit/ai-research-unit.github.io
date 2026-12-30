# __Worked Case: The Four-Momentum and the Mass Shell__

## Introduction

This is the third worked case in the series that reads one pair of elements — one material and one informational — and uses both sides as working objects. The pair is the four-momentum and its Hermitian reading:

$$
\tilde P_\Phi=iE\,e_t+\vec p_\Phi\in\mathbb{B}_\Phi,
\qquad
i\tilde P_\Phi=-E\,e_t+i\vec p_\Phi\in\mathbb{B}_\Psi,
\qquad
-i\tilde P_\Phi=E\,e_t-i\vec p_\Phi\in\mathbb{B}_\Psi
\quad\text{(positive representative)} .
$$

The material side is the phase gradient, the conserved four-momentum of a collision, and the object whose quaternionic norm is the mass shell. The informational side is the Hermitian four-momentum observable: its eigenvalues, its determinant, and its matrix image, which is the spinor-helicity matrix and has rank one exactly on the massless cone. The case shows that mass is the determinant of the observable and the invariant interval of the four-vector, and that the massless limit is the rank-one limit of the matrix.

The conventions are those of *The Switch Between the Material Elements and Their Informational Reading* and *Correspondences between the Common Elements of the Material and the Informational Sectors*. The reading of $\tilde P_\Phi$ is $+i\tilde P_\Phi$; its opposite is the positive representative used as the Hamiltonian in *Helicity in Biquaternionic Form*. The phase gradient, the mass shell and the collision sum are those of *The Three Wavenumbers of a Particle*, *The Mass Shell and the Scalar Part* and *The Klein–Gordon Equation in Biquaternionic Polar Variables*; the spinor-helicity matrix is that of *Helicity in Biquaternionic Form*.

## The Pair and Its Two Forms

**The material element.** The four-momentum is

$$
\tilde P_\Phi=i p'_t\,e_t+\vec p_\Phi
=iE\,e_t+\vec p_\Phi,
\qquad
p'_t=E,
\qquad
\vec p_\Phi=m\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}},
$$

with $\vec u_{\mathrm{rap}}$ the unit direction of motion and $E=m\cosh\theta_{\mathrm{rap}}$. It lies in $\mathbb{B}_\Phi$: the scalar coefficient is imaginary and the vector coefficient is real. Its quaternionic norm is

$$
\langle\tilde P_\Phi\rangle_\natural=\tilde P_\Phi\tilde P_\Phi^{\natural}
=-E^{2}+\lvert\vec p_\Phi\rvert^{2}
=-m^{2}.
$$

The norm is the mass shell and is invariant under every Lorentz rotor.

**The two Hermitian representatives.** Multiplication by $i$ gives

$$
i\tilde P_\Phi=-E\,e_t+i\vec p_\Phi\in\mathbb{B}_\Psi,
\qquad
-i\tilde P_\Phi=E\,e_t-i\vec p_\Phi\in\mathbb{B}_\Psi .
$$

Both are Hermitian because the coefficients of $e_t$ are real and the coefficients of $\vec e_{\imath}$ are imaginary. The representative $i\tilde P_\Phi$ has scalar coefficient $-E<0$ and is the reading fixed by the switch; the representative $-i\tilde P_\Phi$ has scalar coefficient $+E$ and is the future-timelike, positive representative. The corpus's four-momentum observable in the helicity article is $\tilde H_{\Psi,\mathrm{ham}}=-i\tilde P_\Phi$. The two representatives are negatives of one another; their spectra are negatives term by term, and both have the same determinant and the same matrix image up to sign. The case names which one is in use at each display.

**The matrix image.** With $\mathsf M_2(e_t)=I_2$ and $\mathsf M_2(\vec e_{\imath})=-i\sigma_{\imath}$,

$$
\mathsf M_2\bigl(i\tilde P_\Phi\bigr)=-E\,I_2+\vec p_\Phi\cdot\boldsymbol\sigma,
\qquad
\mathsf M_2\bigl(-i\tilde P_\Phi\bigr)=E\,I_2-\vec p_\Phi\cdot\boldsymbol\sigma
=:\mathsf P_{\alpha\bar\beta}.
$$

The matrix $\mathsf P_{\alpha\bar\beta}=E\,\delta_{\alpha\bar\beta}-(\vec p_\Phi\cdot\boldsymbol\sigma)_{\alpha\bar\beta}$ is the standard spinor-helicity matrix: Hermitian, of determinant $E^{2}-\lvert\vec p_\Phi\rvert^{2}=m^{2}$, and of rank one exactly when $m=0$.

## The Material Side: Phase Gradient and Mass Shell

**The four-momentum is the phase gradient.** On the central field $\tilde\Xi=\varrho e^{i\theta_{\mathrm{pha}}}\varepsilon e_t$ the action is $S_{\tilde\Xi}=\theta_{\mathrm{pha}}/(2\pi)$, and

$$
\tilde\nabla_\Phi S_{\tilde\Xi}
=-i\frac{\partial S_{\tilde\Xi}}{\partial r'_t}e_t+\vec\nabla_\Phi S_{\tilde\Xi}
=iE\,e_t+\vec p_\Phi
=\tilde P_\Phi,
\qquad
E=-\frac{\partial S_{\tilde\Xi}}{\partial r'_t},
\qquad
\vec p_\Phi=\vec\nabla_\Phi S_{\tilde\Xi}.
$$

The gradient acts on a plane wave as left multiplication by $2\pi i\tilde P_\Phi$, and the mass term of the Klein–Gordon equation is $4\pi^{2}\nu_m^{2}$ with the same wave number $\nu_m=m$ that the norm of $\tilde P_\Phi$ fixes. The amplitude equation of the polar variables reads

$$
E^{2}-\lvert\vec p_\Phi\rvert^{2}=m^{2}-\frac{1}{4\pi^{2}}\frac{\Box_\Phi\varrho}{\varrho},
$$

which reduces to the mass shell when the quantum potential vanishes. The mass shell is thus the quaternionic norm of the phase gradient, and the quantum term is the additive correction read from the amplitude.

**Conservation is addition.** Four-momenta add in the algebra:

$$
\tilde P_{\Phi,\mathrm{tot}}=\sum_{\imath}\tilde P_{\Phi,\imath},
\qquad
E_{\mathrm{tot}}=\sum_{\imath}E_{\imath},
\qquad
\vec p_{\Phi,\mathrm{tot}}=\sum_{\imath}\vec p_{\Phi,\imath}.
$$

One sum replaces three because the three coefficients travel in one element. The mass shell of the total is the invariant of the sum, not the sum of the masses; an elastic collision preserves the coefficients and the invariant $\langle\tilde P_{\Phi,\mathrm{tot}}\rangle_\natural$ while the individual mass shells are carried by the external legs.

**Boost covariance.** Under a norm-one Lorentz rotor $\tilde U$,

$$
\tilde P_{\Phi,2}=\tilde U\tilde P_\Phi\tilde U^{*}
=iE_2\,e_t+\vec p_{\Phi,2},
\qquad
E_2=\gamma_b\bigl(E-\vec v_b\cdot\vec p_\Phi\bigr),
\qquad
\vec p_{\Phi,2}=\vec p_\Phi+(\gamma_b-1)\frac{\vec v_b\cdot\vec p_\Phi}{v_b^{2}}\vec v_b-\gamma_b E\,\vec v_b,
$$

and $\langle\tilde P_{\Phi,2}\rangle_\natural=\langle\tilde P_\Phi\rangle_\natural=-m^{2}$. The mass shell is preserved by the group, which is why the material sector never needs a projection step.

## The Informational Side: Hermitian Observable and Spinor-Helicity Matrix

**Two representatives, two spectra.** For the matrix image, the eigenvalues of $-i\tilde P_\Phi$ are the eigenvalues of $E I-\vec p\cdot\boldsymbol\sigma$:

$$
\eta_\pm=E\pm\lvert\vec p_\Phi\rvert
=m\,e^{\pm\theta_{\mathrm{rap}}},
\qquad
\eta_+\eta_-=E^{2}-\lvert\vec p_\Phi\rvert^{2}=m^{2}.
$$

The positive representative is positive definite on the future-timelike shell, and at rest both eigenvalues equal $m$. The reading $i\tilde P_\Phi$ has the opposite eigenvalues,

$$
\eta'_\pm=-E\pm\lvert\vec p_\Phi\rvert
=-m\,e^{\mp\theta_{\mathrm{rap}}},
\qquad
\eta'_+\eta'_-=m^{2},
$$

so at rest both equal $-m$. This is the sign statement of the switch: on the future-pointing material four-vector the bare reading is negative definite, and its negative is the positive representative. The determinant is $m^{2}$ for both.

**Rank and the massless cone.** The determinant of $\mathsf P_{\alpha\bar\beta}$ vanishes exactly when $m=0$, and a nonzero $2\times2$ matrix of determinant zero has rank one. The rank-one condition is the zero-divisor condition of the algebra: $\tilde P_\Phi$ is a zero divisor exactly when $\langle\tilde P_\Phi\rangle_\natural=0$, and the matrix image is rank one exactly then. A rank-one matrix factors as a product of two spinors,

$$
\mathsf P_{\alpha\bar\beta}=\varpi_{\mathrm{twz},\alpha}\bar\varpi_{\mathrm{twz},\bar\beta},
\qquad
$$

with the two factors the two rulings of the Segre quadric. The little-group scaling of the two spinors is the U(1) of the massless little group, and helicity is the weight of that scaling. In the matrix image, the rank drop from two to one is the signature of the light cone; the massive four-momentum has rank two and no one-term factorisation.

**The positive representative as Hamiltonian.** In *Helicity in Biquaternionic Form* the operator is $\tilde H_{\Psi,\mathrm{ham}}=-i\tilde P_\Phi$, and its matrix is $\mathsf P_{\alpha\bar\beta}$. The observable is Hermitian, has eigenvalues $E\pm\lvert\vec p_\Phi\rvert$, and its determinant is the mass squared. The spinor-helicity matrix is therefore not an auxiliary construction: it is the matrix image of the four-momentum reading, and the mass is its determinant.

**Four-momentum conservation in the reading.** Since the map $\tilde Q\mapsto i\tilde Q$ is linear, the collision sum is carried to the sum of the Hermitian representatives:

$$
i\tilde P_{\Phi,\mathrm{tot}}=\sum_{\imath}i\tilde P_{\Phi,\imath},
\qquad
\mathsf M_2(\tilde H_{\mathrm{tot}})=\sum_{\imath}\mathsf M_2(\tilde H_\imath).
$$

The reading of the total is the sum of the readings, and the on-shell constraint is the determinant of each summand and of the total. The material conservation law and the Hermitian sum are one statement in two sectors.

## The Massless Limit and the Rank One

**At $m=0$.** Put $E=\lvert\vec p_\Phi\rvert=p$. Then $\tilde P_\Phi=ip(e_t+\vec u_p)$ with $\vec u_p$ the unit direction, and

$$
\langle\tilde P_\Phi\rangle_\natural=-p^{2}+p^{2}=0,
\qquad
\det\mathsf P_{\alpha\bar\beta}=0,
\qquad
\operatorname{rank}\mathsf P_{\alpha\bar\beta}=1.
$$

The material element is null and a zero divisor; the Hermitian representative $\tilde H_{\Psi,\mathrm{ham}}=p\,e_t-ip\vec u_p$ is a rank-one Hermitian matrix, and its positive eigenspace defines one pure spinor projector. The second eigenvalue is zero, so the two spinor-helicity factors carry the whole momentum. For $m\neq0$ the matrix is invertible and of rank two; the passage from rank one to rank two is the singular limit that separates the massless helicity construction from the massive one.

**At rest.** For $\vec p_\Phi=0$ at $E=m$, the reading $i\tilde P_\Phi=-m e_t$ has both eigenvalues $-m$ and the positive representative $m e_t$ has both $+m$. The matrix image is $\pm m I_2$, of rank two and determinant $m^{2}$; the two helicities are degenerate and the spinor-helicity rank-one factorisation is absent.

## Checks

1. **Norm and determinant.** $\langle\tilde P_\Phi\rangle_\natural=-E^{2}+\lvert\vec p_\Phi\rvert^{2}=-m^{2}$; $\det\mathsf M_2(\pm i\tilde P_\Phi)=m^{2}$; both statements are the mass shell.
2. **Spectra.** On shell at rapidity $\theta_{\mathrm{rap}}$: the eigenvalues of $i\tilde P_\Phi$ are $-m e^{\mp\theta_{\mathrm{rap}}}$; those of $-i\tilde P_\Phi$ are $m e^{\pm\theta_{\mathrm{rap}}}$; the products are $m^{2}$.
3. **At rest.** $i\tilde P_\Phi=-m e_t$ and $-i\tilde P_\Phi=+m e_t$, with both eigenvalues $\mp m$; the matrix is $\mp m I_2$.
4. **Massless cone.** For $m=0$, $E=\lvert\vec p_\Phi\rvert$: $\langle\tilde P_\Phi\rangle_\natural=0$ and $\operatorname{rank}\mathsf P_{\alpha\bar\beta}=1$; for $m\neq0$ the norm is nonzero and the rank is two.
5. **Conservation.** $\tilde P_\Phi=\sum_i\tilde P_{\Phi,i}$ in $\mathbb{B}_\Phi$ iff $i\tilde P_\Phi=\sum_i i\tilde P_{\Phi,i}$ in $\mathbb{B}_\Psi$, and the matrix image of the sum is the sum of the matrices.
6. **Numerical instance.** For $m=3$, $E=5$, $\vec p_\Phi=4\vec e_x$: $\langle\tilde P_\Phi\rangle_\natural=-25+16=-9=-m^{2}$; $\mathsf P=5I-4\sigma_x=\begin{pmatrix}1&-4\\-4&9\end{pmatrix}$ has eigenvalues $1$ and $9$, determinant $9=3^{2}$, and $p_+=5+4=9$, $p_-=5-4=1$. For $m=0$, $E=p=4$: $\mathsf P=4I-4\sigma_x=\begin{pmatrix}0&-4\\-4&8\end{pmatrix}$ has eigenvalues $0$ and $8$, determinant zero and rank one.
7. **Reading returns.** $i(-i\tilde P_\Phi)=\tilde P_\Phi$; the switch and its inverse differ by the sign of the representative.

## What the Case Does Not Say

The four-momentum is not a state. Its Hermitian reading is an observable and its matrix image is the spinor-helicity matrix; the eigenvalues are energies and momenta, not probabilities. The determinant is the mass squared, and the case does not claim that a state's purity or a density matrix is obtained from it.

The case does not identify the four-momentum of a particle with the generator of a boost. The speed and direction of the momentum are the data; the boost rotor that carries one frame to another is a separate group element and acts on the four-momentum by congruence.

The sign of the reading is the corpus's sign. $i\tilde P_\Phi$ is the reading of the material element; $-i\tilde P_\Phi$ is the positive representative used as the Hamiltonian; the two are negatives and their spectra are negatives. No new convention is introduced.

## Summary

The material four-momentum $\tilde P_\Phi=iE e_t+\vec p_\Phi$ has norm $-m^{2}$, is the phase gradient, adds in collisions and is carried by Lorentz congruences. Its reading $i\tilde P_\Phi=-E e_t+i\vec p_\Phi$ is Hermitian with eigenvalues $-E\pm\lvert\vec p_\Phi\rvert=-m e^{\mp\theta_{\mathrm{rap}}}$ and determinant $m^{2}$; its positive representative $-i\tilde P_\Phi=E e_t-i\vec p_\Phi$ has eigenvalues $E\pm\lvert\vec p_\Phi\rvert=m e^{\pm\theta_{\mathrm{rap}}}$ and the matrix image $E I_2-\vec p_\Phi\cdot\boldsymbol\sigma$, the spinor-helicity matrix. The matrix has determinant $m^{2}$ and rank two for $m\neq0$, and collapses to rank one exactly on the massless cone, where the four-momentum is a zero divisor and the rank-one factorisation is the spinor-helicity factorisation. Mass is the invariant norm and the determinant; the massless cone is the rank-one locus; the material sector carries the conservation law and the invariant, and the informational sector carries the observable, its spectrum and its matrix.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\tilde P_\Phi=iE e_t+\vec p_\Phi$ | material four-momentum; phase gradient; norm $-m^{2}$ |
| $i\tilde P_\Phi=-E e_t+i\vec p_\Phi$ | reading; Hermitian; eigenvalues $-E\pm\lvert\vec p_\Phi\rvert$ |
| $-i\tilde P_\Phi=E e_t-i\vec p_\Phi$ | positive representative; Hamiltonian; eigenvalues $E\pm\lvert\vec p_\Phi\rvert$ |
| $\langle\tilde P_\Phi\rangle_\natural=-E^{2}+\lvert\vec p_\Phi\rvert^{2}=-m^{2}$ | mass shell |
| $\mathsf P_{\alpha\bar\beta}=E\delta_{\alpha\bar\beta}-(\vec p_\Phi\cdot\boldsymbol\sigma)_{\alpha\bar\beta}$ | spinor-helicity matrix $\mathsf M_2(-i\tilde P_\Phi)$ |
| $\det\mathsf P=m^{2}$ | mass squared as determinant |
| $\operatorname{rank}\mathsf P=1\iff m=0$ | massless cone / zero-divisor cone |
| $\varpi_{\mathrm{twz},\alpha}\bar\varpi_{\mathrm{twz},\bar\beta}$ | spinor-helicity factorisation of the rank-one matrix |
| $\theta_{\mathrm{rap}}$ | rapidity, $E=m\cosh\theta_{\mathrm{rap}}$, $\lvert\vec p_\Phi\rvert=m\sinh\theta_{\mathrm{rap}}$ |
| $\mathsf M_2$ | matrix image, $\mathsf M_2(e_t)=I_2$, $\mathsf M_2(\vec e_{\imath})=-i\sigma_{\imath}$ |

## Further Reading

In *Biquaternion Universe Informational-Material Relations*. [The Switch Between the Material Elements and Their Informational Reading](the-switch-between-the-material-elements-and-their-informational-reading.html) fixes the sign of the reading and its inverse; [Correspondences between the Common Elements of the Material and the Informational Sectors](correspondences-between-the-common-elements-of-the-material-and-the-informational-sectors.html) places the four-momentum and its Hermitian reading in the two lists; [Worked Case: The State, Purity and the Null Pure-State Four-Vector](worked-case-state-purity-and-the-null-pure-state-four-vector.html) is the first case on the state and its four-vector.

In *Biquaternion Universe Informational Quantum Physics*. *Helicity in Biquaternionic Form* derives the spinor-helicity matrix, the rank-one factorisation and the massless little group; *The Mass Shell and the Scalar Part* states the mass shell and the running of the scalar part; *The Klein–Gordon Equation in Biquaternionic Polar Variables* gives the phase gradient and the amplitude correction; *Exercise: Four-Momentum Conservation in a Collision* is the conservation exercise; *States, Observables and the Born Weight* fixes the Hermitian pairing and the matrix image.

In *Biquaternion Universe Relativity*. *The Three Wavenumbers of a Particle* reads the mass shell as the right triangle of the three wave numbers; *Four-Vectors and the Interval* fixes the four-vector convention.
