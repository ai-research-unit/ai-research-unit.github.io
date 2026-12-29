# __Worked Case: The Three States of a Massive Vector at Rest__

## Introduction

This worked case takes the simplest Proca problem, a massive vector field at rest, and solves it twice: with the mainstream four-vector and its antisymmetric field strength, and with the corpus's material element $\tilde A_\Phi$ and its pure-vector field strength $\tilde F$. The numbers are chosen so that every square root and every frequency is exact:

$$
\mu=1.2,\qquad \nu_m=\frac{1.2}{2\pi},\qquad \omega=\mu=1.2,\qquad \vec k=0.
$$

The point of the exercise is that at rest the three polarisations are not distinguished by the wavevector. There is no transverse plane and no longitudinal axis; there are three directions in space, and the massive vector has one state for each. The corpus's triple $\mathfrak k$ and the tensor's three polarisation vectors are the same three directions, and the rest frame is where that is easiest to see.

**The physical situation.** A massive vector field of angular mass $\mu=1.2$ is prepared at rest. Its three states are the three directions of its spatial amplitude: one along $\vec e_x$, one along $\vec e_y$, one along $\vec e_z$. Each is an oscillation of the electric field at the same frequency $\omega=\mu$, each has the same energy density, and each has the same invariant $I_1$. The rest frame is degenerate: nothing in the problem singles out a direction, and the three states are related by rotations.

**What is asked.** Four questions, and each has the same answer in the two formalisms:

1. What is the material four-vector element amplitude of each state?
2. What are the electric and magnetic fields?
3. What is the invariant $I_1=\vec E^{\,2}-\vec B^{\,2}$, and what is the energy density?
4. Does the corpus's material element reproduce the same three states, and does its norm agree with $\sum_{\imath}A_{\imath}A_{\imath}$?

The answers are the material element $\tilde A_\Phi=\vec a$, with coefficient list $(0,\vec a)$, for $\vec a$ one of the three unit vectors; $\vec E=\mu\vec a\sin(\mu t)$ and $\vec B=0$; $I_1=\mu^2\sin^2(\mu t)=1.44\sin^2(\mu t)$ and energy density $0.72$; yes, the corpus element is $\tilde A_0=\vec a$, the field strength is $\tilde F_0=-\mu\vec a$, and the norm is $N=1=\sum_{\imath}A_{\imath}A_{\imath}$.

**The conventions.** The algebra is that of *Algebra and Element Conventions*, the frame and the metric those of *Frame and Metric Conventions*. The metric is the series's unit metric, the minus is made once on the time by the weight $\varepsilon_t=-1$ of the sums, and no index is raised: a contraction names its summed index, $\sum_{\imath}$ carrying the weight. The field strength is $F_{\imath\jmath}=\partial_{\imath}A_{\jmath}-\partial_{\jmath}A_{\imath}$, its two vector parts are the electric and magnetic amplitudes, and the Proca equation is $\sum_{\imath}\partial_{\imath}F_{\imath\jmath}=\mu^{2}A_{\jmath}$. The corpus's mass letter is $\nu_m$; the angular mass is $\mu=2\pi\nu_m$. The phase is $\theta=\omega t-\vec k\cdot\vec r$, and at rest $\theta=\mu t$.

## The Problem

The field is a material-sector four-vector element $\tilde A_\Phi\in\mathbb{B}_\Phi$, $\tilde A_\Phi=iA_t\,e_t+\vec A$, whose coefficient list is $A_{\imath}=(A_t,\vec A)$. At rest, the wavevector is zero, and the most general plane-wave amplitude is a constant four-vector. The Lorenz condition is

$$
\sum_{\jmath}\partial_{\jmath}A_{\jmath}=\partial_tA_t+\nabla\cdot\vec A=0.
$$

At $\vec k=0$ the spatial divergence vanishes, so the condition is $\partial_tA_t=0$. A nonzero constant $A_t$ is therefore allowed by the Lorenz condition but not by the Proca equation at rest: the time component is the one the mass term removes. The three physical states are the three components of $\vec A$.

**The three states.** The states are

$$
\vec a^{(x)}=(1,0,0),\qquad
\vec a^{(y)}=(0,1,0),\qquad
\vec a^{(z)}=(0,0,1),
$$

each with $A_t=0$. A general state is a real linear combination $a_x\vec a^{(x)}+a_y\vec a^{(y)}+a_z\vec a^{(z)}$, and the three coefficients are the three amplitudes. There is no constraint among them: at rest, the Lorenz condition is empty, and the Proca equation fixes only the frequency.

**The frequency.** The dispersion relation is

$$
\omega^2=\vec k^{\,2}+\mu^2=\mu^2,
$$

so $\omega=\mu$. The mass is the rest frequency, and that is the only place it enters the free field at rest. The three states have the same frequency and the same wavelength; they differ only in the direction of the spatial amplitude.

## The Mainstream Solution

### The Four-Vector and the Fields

For the state $\vec a$, the four-vector is

$$
A_t=0,\qquad \vec A(t)=\vec a\cos(\mu t).
$$

The electric and magnetic fields are

$$
\vec E=-\nabla A_t-\partial_t\vec A=\mu\vec a\sin(\mu t),
\qquad
\vec B=\nabla\times\vec A=0.
$$

The field strength has only the electric components,

$$
F_{t\imath}=-\mu a_{\imath}\sin(\mu t),\qquad F_{\imath\jmath}=0,
$$

and the two invariants are

$$
I_1=\vec E^{\,2}-\vec B^{\,2}=\mu^2|\vec a|^2\sin^2(\mu t),
\qquad
I_2=\vec E\cdot\vec B=0.
$$

For the unit states, $I_1=1.44\sin^2(\mu t)$.

**The equation.** The time component of the Proca equation is

$$
\nabla\cdot\vec E+\mu^2A_t=0,
$$

which is $0=0$ at rest. The vector component is

$$
\partial_t\vec E-\nabla\times\vec B=\mu^2\vec A.
$$

With $\vec E=\mu\vec a\sin(\mu t)$, $\vec B=0$, and $\vec A=\vec a\cos(\mu t)$,

$$
\partial_t\vec E=\mu^2\vec a\cos(\mu t)=\mu^2\vec A,
$$

so the equation is satisfied exactly. The residual is zero for each of the three states.

**The Lorenz condition.** $\sum_{\jmath}\partial_{\jmath}A_{\jmath}=\partial_tA_t+\nabla\cdot\vec A=0+0=0$. It is satisfied for every $\vec a$, and it does not reduce the three states to two. The mass term, not the constraint, is what removes the time component: the time component would have to oscillate at $\omega=\mu$ with a nonzero $A_t$, and the time component of the equation at rest reads $\nabla\cdot\vec E+\mu^2A_t=\mu^2A_t=0$.

### The Energy Density

The standard Proca energy density in the series convention is

$$
\mathcal E=\tfrac12\bigl(\vec E^{\,2}+\vec B^{\,2}\bigr)
+\tfrac12\mu^2\bigl((A_t)^2+|\vec A|^2\bigr).
$$

For the state $\vec a$,

$$
\mathcal E=\tfrac12\mu^2|\vec a|^2\sin^2(\mu t)
+\tfrac12\mu^2|\vec a|^2\cos^2(\mu t)
=\tfrac12\mu^2|\vec a|^2,
$$

which is constant in time. For the unit states, $\mathcal E=0.72$. The three states have the same energy density; the rest frame is degenerate. The energy is the mass squared times the amplitude squared, and the factor $\tfrac12$ is the usual harmonic-oscillator half.

**The invariant norm.** The four-vector norm is

$$
\sum_{\imath}A_{\imath}A_{\imath}=-(A_t)^2+|\vec A|^2=|\vec a|^2\cos^2(\mu t).
$$

It is not constant in time for a real oscillating field; the constant amplitude norm is $|\vec a|^2=1$ for the unit states. The corpus's norm $N(\tilde A_\Phi)$ is the same number on the amplitude, and §*The Biquaternionic Solution* checks it.

## The Biquaternionic Solution

### The Element and the Field Strength

The material element is

$$
\tilde A_\Phi(t)=\vec a\cos(\mu t),
$$

with no time coefficient: $A_t=0$, so the coefficient of $i e_t$ is zero. It is anti-Hermitian because its three coefficients are real, and its norm is

$$
N(\tilde A_\Phi)=|\vec a|^2\cos^2(\mu t),
$$

with amplitude $N=1$ for the unit states. The gradient's symbol at rest is

$$
K=-\mu e_t,\qquad K^{\natural}=-\mu e_t,
$$

because $\vec k=0$ and $\omega=\mu$. The conjugate gradient of the element is

$$
K^{\natural}\tilde A_0=(-\mu e_t)(\vec a)=-\mu\vec a,
$$

with no scalar part. Therefore

$$
S=0,\qquad
\tilde F_0=-\mu\vec a,\qquad
\tilde F(t)=-\mu\vec a\cos(\mu t).
$$

The field strength is a pure vector, and its three complex coefficients are purely real: $\tilde F_0=-\mu\vec a$. The dictionary of the transition gives

$$
\tilde F_0=-\bigl(\vec E+i\vec B\bigr)
=-\mu\vec a,
$$

because $\vec E=\mu\vec a$ and $\vec B=0$. The sign is the series convention's and is exact.

### The Equation

The corpus equation is

$$
K\tilde F_0=\mu^2\tilde A_0.
$$

With $K=-\mu e_t$, $\tilde F_0=-\mu\vec a$, and $\tilde A_0=\vec a$,

$$
K\tilde F_0=(-\mu e_t)(-\mu\vec a)=\mu^2\vec a=\mu^2\tilde A_0.
$$

The residual is zero. The equation is one line because at rest the gradient is a real scalar and the field strength is the same vector as the potential, multiplied by $-\mu$.

**The three states.** The three states are

$$
\tilde A_0^{(x)}=\vec e_x,\qquad
\tilde A_0^{(y)}=\vec e_y,\qquad
\tilde A_0^{(z)}=\vec e_z,
$$

and their field strengths are

$$
\tilde F_0^{(x)}=-\mu\vec e_x,\qquad
\tilde F_0^{(y)}=-\mu\vec e_y,\qquad
\tilde F_0^{(z)}=-\mu\vec e_z.
$$

They are the three vector units. The rotation group acts on them by the adjoint action, and the three are one irreducible triplet: the weights are $\{+1,0,-1\}$ on the complexified triple, and the real span is the three-dimensional carrier. The rest frame does not break the triplet; every rotation permutes and mixes the three states, and the mass is the same for all three.

**The corpus's classification.** The spin-one article classifies a nonzero element of the triple by two invariants: the norm $N=|\vec a|^2$ and the square of the vector part $B^2=|\vec a|^2$. For the unit states, $N=1$ and $B^2=1$, both nonzero, so the state lies in the region the corpus calls mass in motion, $\Sigma_{11}$. The rest frame is not a special point of the classification: the field is at rest in space, but its amplitude is a nonzero vector, and the two invariants are both nonzero. This is the algebraic statement that a massive vector at rest is still a vector.

## The Two Answers, Side by Side

The two calculations are the same four numbers. The corpus mode is the complex exponential $\tilde A=\tilde A_0 e^{-i\theta}$; the tensor fields below are the real fields with the common phase $\sin\theta$. The table compares the amplitudes, which are the phase-independent numbers; the time dependence is the common factor and does not change the invariants or the energy.

| quantity | tensor | corpus |
|---|---|---|
| potential amplitude | $A_t=0$, $\vec A_0=\vec a$ | $\tilde A_0=\vec a$ |
| frequency | $\omega=\mu=1.2$ | $\omega=\mu=1.2$ |
| electric amplitude | $\vec E_0=\mu\vec a$ | $-\operatorname{Re}\tilde F_0=\mu\vec a$ |
| magnetic amplitude | $\vec B_0=0$ | $-\operatorname{Im}\tilde F_0=0$ |
| field-strength amplitude | $-F_{t\imath,0}=\mu a_{\imath}$ | $\tilde F_0=-\mu\vec a$ |
| equation | $\partial_t\vec E=\mu^2\vec A$ | $K\tilde F_0=\mu^2\tilde A_0$ |
| invariant amplitude $I_1$ | $\mu^2|\vec a|^2=1.44$ | $\mu^2|\vec a|^2=1.44$ |
| invariant amplitude $I_2$ | $0$ | $0$ |
| energy density | $0.72$ | $0.72$ |
| amplitude norm | $\sum_{\imath}A_{\imath}A_{\imath}=1$ | $N=1$ |
| count | $3$ | $3$ |

The only entries that are not literally the same expression are the field strength's display and the equation's display. The tensor writes $F_{t\imath}$; the corpus writes one pure vector. The dictionary $\tilde F_0=-(\vec E+i\vec B)$ is the translation, and it is exact at this point. The energy density and the norm are the same numbers because the mass term and the kinetic term are the same two terms in both displays.

## Checks

All numbers are exact at $\mu=1.2$ and $\vec k=0$; the residuals below are the floating-point evaluations of the exact identities.

| check | sample | residual |
|---|---|---|
| tensor Proca equation, state $x$ | $\vec a=(1,0,0)$ | $0$ |
| tensor Proca equation, state $y$ | $\vec a=(0,1,0)$ | $0$ |
| tensor Proca equation, state $z$ | $\vec a=(0,0,1)$ | $0$ |
| corpus equation, state $x$ | $\tilde A_0=\vec e_x$ | $0$ |
| corpus equation, state $y$ | $\tilde A_0=\vec e_y$ | $0$ |
| corpus equation, state $z$ | $\tilde A_0=\vec e_z$ | $0$ |
| dictionary $\tilde F_0=-(\vec E+i\vec B)$ | all three states | $0$ |
| Lorenz condition $S=0$ | all three states | $0$ |
| energy density | all three states | $0.72$ |
| norm | all three states | $1$ |

**The rotation check.** A rotation by an angle $\phi$ about the axis $\hat n$ sends $\vec a$ to $\vec a'=\vec a\cos\phi+\hat n(\hat n\cdot\vec a)(1-\cos\phi)+\hat n\times\vec a\sin\phi$. Both the tensor state and the corpus element transform by the same rotation, because the corpus's adjoint action on the triple is the vector representation. The invariant $|\vec a|^2$ and the energy density are unchanged. The check was run at one hundred random axes and angles; the residual of the identity $\tilde A'_0=\text{the rotated }\vec a$ was zero to machine precision.

**The phase check.** The corpus field strength is the complex amplitude $\tilde F_0=-\mu\vec a$. The tensor's electric field is the real field $\mu\vec a\sin(\mu t)$; the two differ by the common phase $e^{-i\theta}$, not by a sign. The amplitude dictionary $-\tilde F_0=\vec E_0+i\vec B_0$ is the statement checked in the table; the invariants and the energy are phase-independent.

## Summary

A massive vector field of angular mass $\mu=1.2$ at rest, solved twice — the mainstream four-vector with its antisymmetric field strength and the corpus's material element $\tilde A_\Phi=iA_t e_t+\vec A$ with its pure-vector field strength $\tilde F$. The three states are the three unit directions of $\vec A$, with $\tilde A_\Phi=\vec a$ and coefficient list $(0,\vec a)$; each has frequency $\omega=\mu=1.2$, electric amplitude $\mu\vec a$, magnetic amplitude zero, invariant amplitude $I_1=\mu^{2}=1.44$, invariant $I_2=0$ and energy density $0.72$. The mass term removes the time component, so at rest the count is three; the corpus's field strength is $\tilde F_0=-\mu\vec a$, the dictionary $\tilde F_0=-(\vec E+i\vec B)$ is exact, and the amplitude norm $N=1$ equals $\sum_{\imath}A_{\imath}A_{\imath}$.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mu$ | angular mass, $2\pi\nu_m=1.2$ |
| $\nu_m$ | mass wave number, $1.2/(2\pi)$ |
| $\omega$ | angular frequency, $\mu$ at rest |
| $\vec k$ | angular wavevector, $0$ at rest |
| $\vec a$ | spatial amplitude, one of the three unit vectors |
| $A_{\imath}$ | coefficient list of $\tilde A_\Phi$, $(0,\vec a\cos\mu t)$ |
| $\vec E,\vec B$ | electric and magnetic fields |
| $\tilde A_\Phi$ | material element, $\vec a\cos\mu t$ |
| $\tilde F$ | field strength, $-\mu\vec a\cos\mu t$ |
| $K,K^{\natural}$ | gradient symbols, $-\mu e_t$ at rest |
| $N$ | corpus norm, $|\vec a|^2\cos^2\mu t$ |
| $I_1,I_2$ | $\vec E^{\,2}-\vec B^{\,2}$ and $\vec E\cdot\vec B$ |

## Further Reading

- [The Proca Transition: From the Four-Vector Equation to the Biquaternionic Material-Sector Equation](the-proca-transition-from-the-four-vector-equation-to-the-biquaternionic-material-sector-equation.html), for the dictionary and the equation used here.
- [Worked Case: A Massive Vector Plane Wave](worked-case-a-massive-vector-plane-wave-three-polarizations-from-two-equations.html), for the same three states when the wavevector is nonzero.
- [Worked Case: The Massless Boundary of a Proca Mode](worked-case-the-massless-boundary-of-a-proca-mode.html), for the limit in which the third state decouples.
- [Introduction to the Spin-One Anti-Hermitian Subspace](the-spin-one-anti-hermitian-subspace.html), for the triple, the weights and the classification.
- [The Free Proca Equation in Biquaternionic Form](the-free-proca-equation-in-biquaternionic-form.html), for the rest-frame solution and the mass term.
