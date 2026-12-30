# __Worked Case: The Wave Number and the Plane-Wave Momentum Eigenvalue__

## Introduction

This is the eighth worked case in the series that reads one pair of elements — one material and one informational — and uses both sides as working objects. The pair is the wave-number biquaternion and its Hermitian reading:

$$
\tilde\Upsilon_\Phi=i\nu'_t\,e_t+\vec\nu_\Phi\in\mathbb{B}_\Phi,
\qquad
i\tilde\Upsilon_\Phi=-\nu'_t\,e_t+i\vec\nu_\Phi\in\mathbb{B}_\Psi,
\qquad
-i\tilde\Upsilon_\Phi=\nu'_t\,e_t-i\vec\nu_\Phi\in\mathbb{B}_\Psi
\quad\text{(positive representative)} .
$$

The material side is the four-momentum with the action divided out: the gradient acts on a plane wave by left multiplication by $2\pi i\tilde\Upsilon_\Phi$, the norm is the mass shell, and the three wave numbers form the energy–momentum right triangle. The informational side is the Hermitian wave-number observable: its eigenvalues, its determinant, the plane-wave momentum and energy eigenvalues, the de Broglie length and the propagator pole set. The case shows that the wave number is the momentum measured in quanta of action and that the two sectors are the two ways of stating that one number.

The conventions are those of *The Switch Between the Material Elements and Their Informational Reading* and *Correspondences between the Common Elements of the Material and the Informational Sectors*. The reading of $\tilde\Upsilon_\Phi$ is $+i\tilde\Upsilon_\Phi$; its negative is the positive representative. The three wave numbers, the triangle and the plane wave are those of *The Three Wavenumbers of a Particle* and *Wave–Particle Duality and the Fourier Transform*; the mass shell and the propagator pole are those of *The Mass Shell and the Scalar Part* and *The Feynman Propagator in Biquaternionic Form*.

## The Pair and Its Form

**The material element.** In the Original Planck Units the action quantum is one, and the wave-number biquaternion is the four-momentum in inverse-length dress:

$$
\tilde\Upsilon_\Phi=\tilde P_\Phi=i\nu'_t\,e_t+\vec\nu_\Phi,
\qquad
\nu'_t=p'_t=E,
\qquad
\vec\nu_\Phi=\vec p_\Phi=m\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}},
\qquad
\nu_\Phi=\lvert\vec\nu_\Phi\rvert .
$$

It lies in $\mathbb{B}_\Phi$; its quaternionic norm is

$$
\langle\tilde\Upsilon_\Phi\rangle_\natural
=-\nu_t'^{2}+\lvert\vec\nu_\Phi\rvert^{2}
=-\nu_m^{2},
\qquad
\nu_m=m .
$$

The mass wave number $\nu_m$ is the inverse Compton wavelength; the momentum wave number is $\lvert\vec\nu_\Phi\rvert$; the energy wave number is $\nu'_t$. The three are related by

$$
\nu_t'^{2}=\nu_\Phi^{2}+\nu_m^{2},
$$

the right triangle of energy, momentum and mass. The dispersion relation is the same statement.

**The reading.** Multiplication by $i$ gives the Hermitian element

$$
i\tilde\Upsilon_\Phi=-\nu'_t\,e_t+i\vec\nu_\Phi\in\mathbb{B}_\Psi,
\qquad
(i\tilde\Upsilon_\Phi)^{*}=i\tilde\Upsilon_\Phi,
\qquad
N\bigl(i\tilde\Upsilon_\Phi\bigr)=\nu_t'^{2}-\lvert\vec\nu_\Phi\rvert^{2}=\nu_m^{2},
$$

and the positive representative is $-i\tilde\Upsilon_\Phi=\nu'_t e_t-i\vec\nu_\Phi$. The reading $i\tilde\Upsilon_\Phi$ has eigenvalues

$$
\eta_\pm=-\nu'_t\pm\lvert\vec\nu_\Phi\rvert,
\qquad
\eta_+\eta_-=\nu_t'^{2}-\lvert\vec\nu_\Phi\rvert^{2}=\nu_m^{2},
$$

and the positive representative has eigenvalues $\nu'_t\pm\lvert\vec\nu_\Phi\rvert$, with the same determinant. On the future-timelike shell $\nu'_t>\lvert\vec\nu_\Phi\rvert$, the positive representative has both eigenvalues positive; the reading has both negative. At rest $\nu'_t=\nu_m$, and both eigenvalues are $-\nu_m$ for the reading and $+\nu_m$ for the positive representative. On shell at rapidity $\theta_{\mathrm{rap}}$, the positive representative's eigenvalues are $\nu_m e^{\pm\theta_{\mathrm{rap}}}$.

**The matrix image.** With $\mathsf M_2(e_t)=I_2$ and $\mathsf M_2(\vec e_{\imath})=-i\sigma_{\imath}$,

$$
\mathsf M_2\bigl(i\tilde\Upsilon_\Phi\bigr)=-\nu'_t I_2+\vec\nu_\Phi\cdot\boldsymbol\sigma,
\qquad
\mathsf M_2\bigl(-i\tilde\Upsilon_\Phi\bigr)=\nu'_t I_2-\vec\nu_\Phi\cdot\boldsymbol\sigma,
$$

with determinant $\nu_t'^{2}-\lvert\vec\nu_\Phi\rvert^{2}=\nu_m^{2}$. The matrix of the positive representative vanishes in determinant exactly when $\nu'_t=\lvert\vec\nu_\Phi\rvert$, that is $\nu_m=0$: the massless mode is a zero divisor and the matrix has rank one.

## The Material Side: Gradient, Plane Wave and Mass Shell

**The gradient acts as left multiplication.** On a plane wave the biquaternionic gradient is the left multiplier

$$
\tilde\nabla_\Phi\;e^{2\pi i\,\mathrm{S}(\tilde\Upsilon_\Phi\tilde R_\Phi^{\natural})}
=2\pi i\,\tilde\Upsilon_\Phi\,e^{2\pi i\,\mathrm{S}(\tilde\Upsilon_\Phi\tilde R_\Phi^{\natural})},
$$

where $\tilde R_\Phi=i r'_t e_t+\vec r$ is the four-position and the phase is

$$
2\pi\,\mathrm{S}\bigl(\tilde\Upsilon_\Phi\tilde R_\Phi^{\natural}\bigr)
=2\pi\bigl(\vec\nu_\Phi\cdot\vec r-\nu'_t r'_t\bigr).
$$

The corpus writes the plane wave as $\exp\bigl(i(2\pi\vec\nu_\Phi\cdot\vec r-\omega r'_t)\bigr)$ with $\omega=2\pi\nu'_t$; the exponent above is that phase. The derivative with respect to $r'_t$ brings $-i\omega$ and each spatial derivative brings $+2\pi i\nu_{\Phi,\imath}$, and the identity is the symbol of the gradient on the mode. The wave number is the momentum measured in quanta of action: one turn of phase per length $1/\nu_\Phi$, and $2\pi\nu_\Phi$ radians per unit length.

**The plane wave is on shell.** Substituting into the Klein–Gordon equation $(\Box_\Phi-4\pi^{2}\nu_m^{2})\tilde\Xi=0$ gives the symbol

$$
-4\pi^{2}\tilde\Upsilon_\Phi\tilde\Upsilon_\Phi^{\natural}-4\pi^{2}\nu_m^{2}
=4\pi^{2}\bigl(\nu_t'^{2}-\lvert\vec\nu_\Phi\rvert^{2}-\nu_m^{2}\bigr),
$$

which vanishes exactly on $\nu_t'^{2}=\nu_\Phi^{2}+\nu_m^{2}$: the mass shell is the level set of the dispersion relation, its zero level is the light cone $\nu_t'=\lvert\vec\nu_\Phi\rvert$, and a field on it is a superposition of plane waves whose labels lie on it. In the Fourier variables the continuity equation becomes the dot product $\omega\tilde\rho-2\pi\vec\nu_\Phi\cdot\tilde{\vec J}=0$, the statement that the current is orthogonal to the four-wave-number.

**Conservation is addition.** Wave numbers add with the momenta:

$$
\tilde\Upsilon_\Phi=\sum_{\imath}\tilde\Upsilon_{\Phi,\imath},
\qquad
\nu'_t=\sum_i\nu'_{t,i},
\qquad
\vec\nu_\Phi=\sum_i\vec\nu_{\Phi,i}.
$$

One sum replaces three because the coefficients travel in one element; the mass shell of the total is the invariant of the sum. The wave-number form is the additive form; wavelengths do not add.

**The mass shell as a right triangle.** The three numbers $\nu_m$, $\nu_\Phi$ and $\nu'_t$ are the legs and hypotenuse of the energy–momentum triangle. $\nu_m$ answers how close the particle can be brought to a point; $\nu_\Phi$ answers how fast the state winds; $\nu'_t$ answers how fast the clock runs. The mass wave number is invariant under boosts; the other two move with the state.

## The Informational Side: Wave-Number Observable and Plane-Wave Eigenvalue

**The Hermitian observable.** The reading $i\tilde\Upsilon_\Phi=-\nu'_te_t+i\vec\nu_\Phi$ is the Hermitian wave-number observable. Its eigenvalues are the two light-cone combinations $-\nu'_t\pm\lvert\vec\nu_\Phi\rvert$, and its determinant is $\nu_m^{2}$. The positive representative $-i\tilde\Upsilon_\Phi=\nu'_te_t-i\vec\nu_\Phi$ has eigenvalues $\nu'_t\pm\lvert\vec\nu_\Phi\rvert$, positive on the future-timelike shell. The matrix image $\nu'_tI_2-\vec\nu_\Phi\cdot\boldsymbol\sigma$ is the wave-number form of the spinor-helicity matrix of the four-momentum case; on the massless cone it has rank one.

**The plane-wave momentum eigenvalue.** On a plane wave the spatial translation eigenvalue is the vector coordinate $\vec\nu_\Phi$ and the temporal translation eigenvalue is $\nu'_t$. The momentum is $\vec p_\Phi=\vec\nu_\Phi$ and the energy is $E=\nu'_t$ in the Original Planck Units; the de Broglie length is $1/\nu_\Phi$ and the angular wave number is $2\pi\nu_\Phi$. The Hermitian reading's two eigenvalues $\nu'_t\pm\lvert\vec\nu_\Phi\rvert$ are the light-cone combinations of those eigenvalues; they are the numbers that enter the mass-shell determinant. The plane-wave mode is labelled by the element $\tilde\Upsilon_\Phi$, and the reading is the observable built from that label.

**The mass shell as the propagator's pole set.** The Klein–Gordon operator has symbol $-4\pi^{2}(\tilde\Upsilon_\Phi\tilde\Upsilon_\Phi^{\natural}+\nu_m^{2})$; the propagator's denominator vanishes exactly on the mass shell $\nu_t'^{2}-\lvert\vec\nu_\Phi\rvert^{2}=\nu_m^{2}$. The pole set is therefore the same hypersurface as the mass shell of the material element and as the zero set of the Hermitian determinant. The massless limit $\nu_m=0$ is the light cone, where the determinant vanishes and the reading has rank one.

**The three wave numbers in the reading.** The eigenvalue gap is $2\lvert\vec\nu_\Phi\rvert$; the determinant is $\nu_m^{2}$; the trace of the positive representative is $2\nu'_t$. The three combinations recover the three wave numbers: the trace gives the energy wave number, the gap gives the momentum wave number, and the determinant gives the mass wave number. The informational sector thus reads the same triangle from the spectrum and the determinant.

## A Numerical Instance: The 3–4–5 Mode

Take $2\pi\nu_m=4$, $2\pi\nu_\Phi=3$, $2\pi\nu'_t=5$ along $\vec e_x$, so

$$
\nu_m=\frac{4}{2\pi}=\frac{2}{\pi},
\qquad
\vec\nu_\Phi=\frac{3}{2\pi}\vec e_x,
\qquad
\nu'_t=\frac{5}{2\pi}.
$$

The material element is $\tilde\Upsilon_\Phi=i\frac{5}{2\pi}e_t+\frac{3}{2\pi}\vec e_x$; its norm is

$$
\langle\tilde\Upsilon_\Phi\rangle_\natural
=-\frac{25}{4\pi^{2}}+\frac{9}{4\pi^{2}}
=-\frac{16}{4\pi^{2}}
=-\frac{4}{\pi^{2}}
=-\nu_m^{2},
$$

and the dispersion is $\nu_t'^{2}-\nu_\Phi^{2}=\frac{25-9}{4\pi^{2}}=\frac{16}{4\pi^{2}}=\nu_m^{2}$. The reading $i\tilde\Upsilon_\Phi=-\frac{5}{2\pi}e_t+\frac{3}{2\pi}i\vec e_x$ has eigenvalues

$$
-\frac{5}{2\pi}\pm\frac{3}{2\pi}
=-\frac{1}{\pi},\;-\frac{4}{\pi},
\qquad
\det=\frac{25-9}{4\pi^{2}}=\frac{4}{\pi^{2}}=\nu_m^{2}.
$$

The positive representative is $\frac{5}{2\pi}e_t-\frac{3}{2\pi}i\vec e_x$, with eigenvalues $\frac{1}{\pi}$ and $\frac{4}{\pi}$. The plane-wave phase is

$$
2\pi\,\mathrm{S}\bigl(\tilde\Upsilon_\Phi\tilde R_\Phi^{\natural}\bigr)
=2\pi\left(\frac{3}{2\pi}r_x-\frac{5}{2\pi}r'_t\right)=3r_x-5r'_t,
$$

so the wave advances by one turn per length $1/\nu_\Phi=2\pi/3$, and the angular wave number is $2\pi\nu_\Phi=3$. The Klein–Gordon symbol vanishes: $-4\pi^{2}\tilde\Upsilon_\Phi\tilde\Upsilon_\Phi^\natural-4\pi^{2}\nu_m^{2}=0$. The off-shell mode $2\pi\nu'_t=4$, $2\pi\nu_\Phi=3$, $2\pi\nu_m=4$ has symbol $-4\pi^{2}(-\frac{7}{4\pi^{2}})-4\pi^{2}\frac{4}{\pi^{2}}=7-16=-9$, which is the eigenvalue of $\Box_\Phi-4\pi^{2}\nu_m^{2}$ on that mode, as the duality article records.

At rest: $\nu'_t=\nu_m=2/\pi$, $\vec\nu_\Phi=0$; the reading is $-\frac{2}{\pi}e_t$ with both eigenvalues $-2/\pi$; the positive representative is $+\frac{2}{\pi}e_t$ with both $+2/\pi$; the determinant is $4/\pi^{2}=\nu_m^{2}$. Massless mode: take $2\pi\nu'_t=2\pi\nu_\Phi=4$; then $\nu'_t=\nu_\Phi=2/\pi$, the reading is $-\frac{2}{\pi}e_t+\frac{2}{\pi}i\vec e_x$ with eigenvalues $0$ and $-\frac{4}{\pi}$, determinant zero, rank one: the zero-divisor cone.

## Checks

1. **Norm and dispersion.** $\langle\tilde\Upsilon_\Phi\rangle_\natural=-\nu_t'^{2}+\nu_\Phi^{2}=-\nu_m^{2}$; $\nu_t'^{2}-\nu_\Phi^{2}=\nu_m^{2}$; the three numbers are one triangle.
2. **Spectra and determinant.** The reading has eigenvalues $-\nu'_t\pm\nu_\Phi$ and determinant $\nu_m^{2}$; the positive representative has $\nu'_t\pm\nu_\Phi$ and the same determinant; at rest the spectra are $\mp\nu_m$ doubly degenerate.
3. **On shell at rapidity.** The positive representative's eigenvalues are $\nu_m e^{\pm\theta_{\mathrm{rap}}}$, with product $\nu_m^{2}$.
4. **Massless limit.** For $\nu_m=0$, $\nu'_t=\nu_\Phi$: the norm vanishes, the determinant vanishes, and the reading has rank one: the zero-divisor cone.
5. **Gradient on a plane wave.** $\tilde\nabla_\Phi e^{2\pi i\mathrm{S}(\tilde\Upsilon_\Phi\tilde R_\Phi^\natural)}=2\pi i\tilde\Upsilon_\Phi e^{2\pi i\mathrm{S}(\tilde\Upsilon_\Phi\tilde R_\Phi^\natural)}$; the phase is $2\pi(\vec\nu_\Phi\cdot\vec r-\nu'_t r'_t)$.
6. **Propagator pole.** The Klein–Gordon symbol $-4\pi^{2}\tilde\Upsilon_\Phi\tilde\Upsilon_\Phi^\natural-4\pi^{2}\nu_m^{2}$ vanishes exactly on the mass shell and has the propagating pole set there.
7. **Conservation.** $\tilde\Upsilon_\Phi=\sum_i\tilde\Upsilon_{\Phi,i}$ component by component; the mass shell of the total is the invariant of the sum.
8. **Numerical.** The 3–4–5 mode has norm $-4/\pi^{2}$, spectrum $(-1/\pi,-4/\pi)$ for the reading, determinant $4/\pi^{2}$, phase $3r_x-5r'_t$; the off-shell 3–4–4 mode has symbol $-9$.

## What the Case Does Not Say

The wave-number element is not a state. Its Hermitian reading is an observable-like element; its eigenvalues are the light-cone combinations of energy and momentum, not probabilities. The case does not claim that the mass shell is a probability normalisation and does not identify the wave number with a density matrix.

The case does not derive the action quantum. The factor $2\pi$ and the value one of the action in the Original Planck Units are conventions of the corpus; the wave number is the momentum measured in quanta of action, and the case uses that identification without deriving the quantum of action.

The case does not introduce a fourth wave number. The three numbers $\nu_m$, $\nu_\Phi$ and $\nu'_t$ are the two coordinates and the norm of one element; the massless limit is the zero-divisor boundary of the same element, not a new sector.

## Summary

The material wave-number element $\tilde\Upsilon_\Phi=i\nu'_t e_t+\vec\nu_\Phi$ is the four-momentum in inverse-length dress: its norm is $-\nu_m^{2}$, the dispersion is $\nu_t'^{2}-\nu_\Phi^{2}=\nu_m^{2}$, the gradient acts on a plane wave by left multiplication by $2\pi i\tilde\Upsilon_\Phi$, the phase is $2\pi(\vec\nu_\Phi\cdot\vec r-\nu'_t r'_t)$, and wave numbers add with the momenta. Its reading $i\tilde\Upsilon_\Phi=-\nu'_t e_t+i\vec\nu_\Phi$ is Hermitian with eigenvalues $-\nu'_t\pm\nu_\Phi$ and determinant $\nu_m^{2}$; the positive representative $-i\tilde\Upsilon_\Phi=\nu'_t e_t-i\vec\nu_\Phi$ has eigenvalues $\nu'_t\pm\nu_\Phi$, equal to $\nu_m e^{\pm\theta_{\mathrm{rap}}}$ on shell. On a plane wave the spatial eigenvalue is $\vec\nu_\Phi$, the temporal eigenvalue is $\nu'_t$, the de Broglie length is $1/\nu_\Phi$, and the mass shell is the propagator's pole set. The 3–4–5 mode has spectrum $(-1/\pi,-4/\pi)$, determinant $4/\pi^{2}$ and phase $3r_x-5r'_t$; the massless mode lies on the zero-divisor cone with spectrum $(0,-4/\pi)$ and determinant zero. The material sector carries the gradient, the phase, the mass shell and the conservation sum; the informational sector carries the Hermitian observable, its spectrum, the determinant, the plane-wave eigenvalues and the pole set; the three wave numbers are one triangle in both sectors.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\tilde\Upsilon_\Phi=i\nu'_t e_t+\vec\nu_\Phi$ | material wave-number biquaternion, four-momentum / action |
| $\nu_m$ | mass wave number, inverse Compton wavelength, $\nu_m=m$ in Original Planck Units |
| $\nu_\Phi=\lvert\vec\nu_\Phi\rvert$ | momentum wave number, de Broglie length $1/\nu_\Phi$ |
| $\nu'_t$ | energy wave number, $\omega=2\pi\nu'_t$ |
| $i\tilde\Upsilon_\Phi=-\nu'_t e_t+i\vec\nu_\Phi$ | reading, Hermitian, eigenvalues $-\nu'_t\pm\nu_\Phi$ |
| $-i\tilde\Upsilon_\Phi=\nu'_t e_t-i\vec\nu_\Phi$ | positive representative, eigenvalues $\nu'_t\pm\nu_\Phi$ |
| $\langle\tilde\Upsilon_\Phi\rangle_\natural=-\nu_t'^{2}+\nu_\Phi^{2}=-\nu_m^{2}$ | mass shell |
| $\nu_t'^{2}-\nu_\Phi^{2}=\nu_m^{2}$ | dispersion / energy–momentum triangle |
| $2\pi\mathrm{S}(\tilde\Upsilon_\Phi\tilde R_\Phi^{\natural})=2\pi(\vec\nu_\Phi\cdot\vec r-\nu'_t r'_t)$ | plane-wave phase |
| $\tilde\nabla_\Phi e^{2\pi i\mathrm{S}(\tilde\Upsilon_\Phi\tilde R_\Phi^{\natural})}=2\pi i\tilde\Upsilon_\Phi e^{2\pi i\mathrm{S}(\dots)}$ | gradient as left multiplier |
| $\det\mathsf M_2(\pm i\tilde\Upsilon_\Phi)=\nu_m^{2}$ | mass squared as determinant; zero on the massless cone |
| $\mathsf M_2$ | matrix image, $\mathsf M_2(e_t)=I_2$, $\mathsf M_2(\vec e_{\imath})=-i\sigma_{\imath}$ |

## Further Reading

In *Biquaternion Universe Informational-Material Relations*. [The Switch Between the Material Elements and Their Informational Reading](the-switch-between-the-material-elements-and-their-informational-reading.html) fixes the reading and its sign; [Correspondences between the Common Elements of the Material and the Informational Sectors](correspondences-between-the-common-elements-of-the-material-and-the-informational-sectors.html) places the wave-number element and its reading in the two lists; [Worked Case: The Four-Momentum and the Mass Shell](worked-case-four-momentum-and-the-mass-shell.html) is the same triangle in momentum variables.

In *Biquaternion Universe Relativity*. *The Three Wavenumbers of a Particle* defines $\nu_m$, $\nu_\Phi$, $\nu'_t$, the triangle and the physical readings of each; *Wave–Particle Duality and the Fourier Transform* derives the gradient as left multiplication, the plane-wave phase, the mass-shell level set and the continuity dot product.

In *Biquaternion Universe Informational Quantum Physics*. *The Klein–Gordon Equation in Biquaternionic Polar Variables* supplies the polar current and the quantum potential; *The Feynman Propagator in Biquaternionic Form* supplies the propagator and its pole set; *The Mass Shell and the Scalar Part* states the mass shell and the Lorentz invariance of the norm.
