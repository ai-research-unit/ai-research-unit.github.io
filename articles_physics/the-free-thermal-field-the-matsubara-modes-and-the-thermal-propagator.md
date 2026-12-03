# __The Free Thermal Field: The Matsubara Modes and the Thermal Propagator__

----> <a href="../articles_physics_simplified/the-free-thermal-field-the-matsubara-modes-and-the-thermal-propagator_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The Gases article gives the partition function and the equation of state. How is the free field's
thermal state computed mode by mode? The computation uses imaginary time, the Matsubara frequencies and the thermal
propagator, and the three are the article's content.

**The answer.**

$$
\boxed{\;
\tau\in[0,\beta),\qquad
\omega_n=\frac{2\pi n}{\beta}\ \text{(bosons)},\quad
\omega_n=\frac{(2n+1)\pi}{\beta}\ \text{(fermions)},\qquad
\Delta(\omega_n,\mathbf k)=\frac{1}{\omega_n^2+\mathbf k^2+m^2}.\;}
$$

The imaginary time is compact; the fields are periodic or antiperiodic; the Matsubara frequencies are the discrete
modes; the thermal propagator is the free propagator at those modes.

**Where the result sits.**
This is the thermodynamic rung's second band. The rung's first article states the partition function; this one
computes it with the imaginary-time formalism. The thermal field is the mode-by-mode face of the gas. The formalism is
[*The Matsubara Thermal Formalism in Biquaternionic Form*](the-matsubara-thermal-formalism-in-biquaternionic-form.html),
and this article evaluates the free gas in it.

**What the article does not do.** It does not add an interaction; the propagator is the free one. It does not compute a
phase transition; the free layer has none. It states the imaginary time, the Matsubara modes, the thermal propagator
and the free energy.

## The Imaginary Time

The thermal state is the exponential of the Hamiltonian:

$$
\rho=\frac{1}{Z}e^{-\beta H}.
$$

The trace is written as a path integral over imaginary time:

$$
Z=\int\mathcal D\phi\,e^{-S_E[\phi]},
\qquad
S_E=\int_0^\beta\mathrm d\tau\int\mathrm d^3x\,\mathcal L_E .
$$

The imaginary time is compact, $\tau\in[0,\beta)$, and the field is periodic for bosons and antiperiodic for fermions.
The periodicity is the trace's, and the antiperiodicity is the fermion sign's.

The imaginary time is the gas rung's central device. The real-time thermal field is obtained by analytic continuation
at the end; the imaginary-time computation is the one that factorises over the modes.

## The Matsubara Modes

The compact imaginary time admits a Fourier series:

$$
\phi(\tau,\mathbf x)=\frac{1}{\beta}\sum_n\int\frac{\mathrm d^3k}{(2\pi)^3}
e^{i(\omega_n\tau+\mathbf k\cdot\mathbf x)}\tilde\phi_n(\mathbf k).
$$

The frequencies are the Matsubara frequencies:

$$
\omega_n=\frac{2\pi n}{\beta}\ \text{(bosons)},
\qquad
\omega_n=\frac{(2n+1)\pi}{\beta}\ \text{(fermions)}.
$$

The bosonic frequencies are even multiples of $\pi/\beta$; the fermionic are odd. The difference is the periodicity:
the boson is periodic and the fermion is antiperiodic.

The Matsubara modes are the gas rung's modes. The four-dimensional momentum is replaced by $(i\omega_n,\mathbf k)$, and
the free propagator becomes the inverse of the Euclidean operator.

## The Thermal Propagator

The free thermal propagator is

$$
\Delta(\omega_n,\mathbf k)=\frac{1}{\omega_n^2+\mathbf k^2+m^2}
=\frac{1}{\omega_n^2+E_{\mathbf k}^2},
$$

with $E_{\mathbf k}=\sqrt{\mathbf k^2+m^2}$. The propagator is the Euclidean inverse, evaluated at the Matsubara
frequencies.

The sum over the frequencies gives the real-time thermal propagator:

$$
\Delta(\tau,\mathbf k)=\frac{1}{2E_{\mathbf k}}\left[
(1+n(E_{\mathbf k}))e^{-E_{\mathbf k}\tau}
+n(E_{\mathbf k})e^{E_{\mathbf k}\tau}\right],
$$

with the Bose distribution $n$. The two terms are the vacuum and the thermal parts.

The thermal propagator is the gas rung's propagator. The vacuum part is the zero-temperature propagator; the thermal
part is the distribution's. The two are the same propagator at two temperatures.

## The Free Energy

The free energy is

$$
F=-T\ln Z .
$$

The partition function is the Gaussian integral over the modes:

$$
\ln Z=-\frac12\sum_n\int\frac{\mathrm d^3k}{(2\pi)^3}
\ln\left(\omega_n^2+E_{\mathbf k}^2\right).
$$

The sum over the Matsubara frequencies gives

$$
\ln Z=-\sum_{\mathbf k}\left[\frac{\beta E_{\mathbf k}}{2}
+\ln\left(1-e^{-\beta E_{\mathbf k}}\right)\right],
$$

which is the Gases rung's result. The first term is the zero-point energy; the second is the thermal part.

The free energy is exact, because the integral is Gaussian. The interactions would add a corrections; the free layer
has none.

## The KMS and the Continuation

The Matsubara propagator is periodic in $\tau$ up to the fermion sign:

$$
\Delta(\tau+\beta,\mathbf k)=\pm\Delta(\tau,\mathbf k).
$$

The periodicity is the KMS condition in imaginary time. The real-time propagator is obtained by analytic continuation:

$$
\Delta(t)=-i\,\Delta(\tau\to it).
$$

The continuation is the bridge between the imaginary-time and the real-time formalisms. The bridge is exact for the
free field, and it is the gas rung's last statement.

## The Case Tree

The thermal field is one branch of the case tree, and its position is fixed by the statistics.

**The parent.** The display's thermal field has the interactions and the Matsubara sums; the free thermal field has
the sums and no interactions.

**The children.** The bosonic and fermionic Matsubara modes are the two statistics. The four leaves have their own
Matsubara propagators.

**The siblings.** The interacting thermal fields have the self-energies and the phase transitions; the free thermal
field has neither. The difference is the vertex.

## Five Checks

**The periodicity check.** The boson is periodic and the fermion antiperiodic. The check is the boundary condition.

**The frequency check.** The Matsubara frequencies are the even and odd multiples. The check is the Fourier series.

**The propagator check.** The thermal propagator is the Euclidean inverse. The check is the pole.

**The free-energy check.** The Gaussian integral gives the Gases result. The check is the sum.

**The continuation check.** The analytic continuation gives the real-time propagator. The check is the KMS condition.

## The Thermal Field's Ledger

| column | the free thermal field |
|---|---|
| time | imaginary, compact |
| modes | Matsubara |
| propagator | Euclidean inverse |
| free energy | Gaussian integral |
| continuation | exact |
| self-energy | zero |

## The Thermal Field's Radius

The radius is the interaction. Inside are the compact time, the Matsubara modes, the thermal propagator and the free
energy; outside are the self-energy, the phase transition and the transport coefficients. The boundary is the vertex.

## Summary

The free thermal field is computed in imaginary time. The time is compact, the fields are periodic or antiperiodic, the
Matsubara frequencies are the discrete modes, and the thermal propagator is the Euclidean inverse at those modes. The
free energy is the Gaussian integral, and the analytic continuation gives the real-time propagator.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\beta$ | the inverse temperature |
| $\tau$ | the imaginary time |
| $\omega_n$ | the Matsubara frequency |
| $\Delta$ | the thermal propagator |
| $E_{\mathbf k}$ | the mode energy |

## Further Reading

- Takeo Matsubara, “A New Approach to Quantum-Statistical Mechanics,” *Progress of Theoretical Physics* 14 (1955), for the Matsubara frequencies.
- Joseph I. Kapusta and Charles Gale, *Finite-Temperature Field Theory* (Cambridge University Press, 2nd ed. 2006), for the imaginary-time formalism and the thermal propagator.
- Michel Le Bellac, *Thermal Field Theory* (Cambridge University Press, 1996), for the KMS condition and the continuation.
- The internal note *Reducing the Complete Standard Model Density to Its Cases*, for the free-layer thermal branch.
