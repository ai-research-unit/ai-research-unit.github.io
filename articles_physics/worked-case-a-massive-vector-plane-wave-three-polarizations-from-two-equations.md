# __Worked Case: A Massive Vector Plane Wave — Three Polarizations from Two Equations__

## Introduction

This worked case takes one concrete Proca problem, a massive vector plane wave with a chosen wavevector and a chosen mass, and solves it twice: with the mainstream four-vector and its field strength, and with the corpus's material element $\tilde A_\Phi$ and its pure-vector field strength $\tilde F$. The numbers are the exact $3$-$4$-$5$ triple

$$
\mu=1.2,\qquad |\vec k|=1.6,\qquad \omega=2,
\qquad
\vec k=(0,0,1.6),
$$

so that

$$
\omega^2=4=1.6^2+1.2^2=\vec k^{\,2}+\mu^2.
$$

The wavevector is along $\vec e_z$, and the three polarisations are one along $\vec e_x$, one along $\vec e_y$, and one along $\vec e_z$. The first two are transverse; the third is longitudinal. The point of the exercise is that the third is not added by hand: it is the third component of the spatial amplitude, and the Lorenz condition fixes its time component to $0.8$.

**The physical situation.** A massive vector field of angular mass $\mu=1.2$ propagates along $+\vec e_z$ with angular wave number $1.6$ and angular frequency $2$. The three states have unit amplitude in their respective directions. The transverse states have electric and magnetic fields of magnitudes $2$ and $1.6$; the longitudinal state has electric field $0.72$ and no magnetic field. The three have different energy densities, and that is the physical content of the mass: the longitudinal state is the one the mass supplies, and its field is proportional to $\mu^2/\omega$.

**What is asked.** Five questions, each answered in both formalisms:

1. What are the four-vector amplitudes, and what does the Lorenz condition fix?
2. What are the electric and magnetic fields of the three states?
3. What are the invariants $I_1=\vec E^{\,2}-\vec B^{\,2}$ and $I_2=\vec E\cdot\vec B$?
4. What are the corpus elements $\tilde A_0$, the field strengths $\tilde F_0$, and the scalar parts $S$?
5. Do the corpus equations $K\tilde F_0=\mu^2\tilde A_0$ reproduce the tensor equations, component by component?

The answers are in the tables of §*The Two Answers, Side by Side*; the residuals are in §*Checks*.

**The conventions.** The metric is the series's unit metric, the minus is made once on the time by the weight $\varepsilon_t=-1$ of the sums, and no index is raised: every index is low and every contraction names its summed index. The phase is $\theta=\omega t-\vec k\cdot\vec r$, the field strength is $F_{\imath\jmath}=\partial_{\imath}A_{\jmath}-\partial_{\jmath}A_{\imath}$, and the Proca equation is $\sum_{\imath}\partial_{\imath}F_{\imath\jmath}=\mu^{2}A_{\jmath}$. The electric and magnetic amplitudes are $\vec E=\omega\vec A_0-\vec kA_{t,0}$ and $\vec B=\vec k\times\vec A_0$, the two vector parts of the six numbers $F_{t\imath}$ and $F_{\imath\jmath}$. The corpus's letters are $\nu_m=\mu/(2\pi)=1.2/(2\pi)$ and $\vec\nu_\Phi=\vec k/(2\pi)=(0,0,1.6/(2\pi))$.

## The Problem

The real four-vector is written as a plane wave,

$$
A_{\imath}(x)=A_{\imath,0}\cos\theta,\qquad \theta=\omega t-\vec k\cdot\vec r.
$$

The Lorenz condition is

$$
\sum_{\jmath}\partial_{\jmath}A_{\jmath}=\partial_tA_t+\nabla\cdot\vec A=0
\quad\Longrightarrow\quad
-\omega A_t+\vec k\cdot\vec A_0=0,
$$

so

$$
A_t=\frac{\vec k\cdot\vec A_0}{\omega}.
$$

With $\vec k=(0,0,1.6)$ and $\omega=2$, the condition is $A_t=0.8A_{0z}$. The three amplitudes are

$$
A_{\imath,+}=(0,1,0,0),\qquad
A_{\imath,-}=(0,0,1,0),\qquad
A_{\imath,L}=(0.8,0,0,1),
$$

where the first two are the transverse states and the third is the longitudinal one. A general state is a real linear combination; the Lorenz condition is linear, so the three-dimensional space of amplitudes is the kernel of the constraint.

**The dispersion relation.** The Proca equation on the mode gives

$$
\omega^2=\vec k^{\,2}+\mu^2=1.6^2+1.2^2=4,
$$

so $\omega=2$. The three states have the same frequency; they differ in the direction of $\vec A_0$ and in the time component the constraint fixes.

**The field strengths.** The electric and magnetic amplitudes are

$$
\vec E=\omega\vec A_0-\vec kA_t,\qquad
\vec B=\vec k\times\vec A_0.
$$

For the three states:

| state | $\vec A_0$ | $A_t$ | $\vec E$ | $\vec B$ |
|---|---|---|---|---|
| $+$ | $(1,0,0)$ | $0$ | $(2,0,0)$ | $(0,1.6,0)$ |
| $-$ | $(0,1,0)$ | $0$ | $(0,2,0)$ | $(-1.6,0,0)$ |
| $L$ | $(0,0,1)$ | $0.8$ | $(0,0,0.72)$ | $(0,0,0)$ |

The transverse fields are orthogonal to $\vec k$ and to each other; the longitudinal electric field is along $\vec k$ and has no magnetic partner. The longitudinal magnitude is

$$
|\vec E_L|=\omega A_L-\frac{|\vec k|^2}{\omega}A_L
=\frac{\mu^2}{\omega}A_L
=\frac{1.44}{2}=0.72,
$$

which is the mass in motion.

## The Mainstream Solution

### The Transverse States

For the state $A_{\imath,+}=(0,1,0,0)$,

$$
\vec E_+=(2,0,0)\sin\theta,\qquad
\vec B_+=(0,1.6,0)\sin\theta.
$$

The invariants are

$$
I_1=\vec E^{\,2}-\vec B^{\,2}=(4-2.56)\sin^2\theta=1.44\sin^2\theta,
\qquad
I_2=\vec E\cdot\vec B=0.
$$

For the state $A_{\imath,-}=(0,0,1,0)$,

$$
\vec E_-=(0,2,0)\sin\theta,\qquad
\vec B_-=(-1.6,0,0)\sin\theta,
$$

and the invariants are the same: $I_1=1.44\sin^2\theta$, $I_2=0$. The two transverse states are related by a quarter turn about $\vec k$; their fields are the same up to that rotation.

**The equation.** The time component is

$$
\vec k\cdot\vec E=\mu^2A_t=0,
$$

which holds because both $\vec E$ and $\vec k$ are transverse. The vector component is

$$
\omega\vec E+\vec k\times\vec B=\mu^2\vec A_0.
$$

For the $+$ state: $\omega\vec E=(4,0,0)$, $\vec k\times\vec B=(0,0,1.6)\times(0,1.6,0)=(-2.56,0,0)$, and the sum is $(1.44,0,0)=\mu^2\vec A_0$. For the $-$ state: $\omega\vec E=(0,4,0)$, $\vec k\times\vec B=(0,0,1.6)\times(-1.6,0,0)=(0,-2.56,0)$, and the sum is $(0,1.44,0)=\mu^2\vec A_0$. The residuals are zero.

### The Longitudinal State

For the state $A_{\imath,L}=(0.8,0,0,1)$,

$$
\vec E_L=(0,0,0.72)\sin\theta,\qquad
\vec B_L=0.
$$

The invariants are

$$
I_1=0.72^2\sin^2\theta=0.5184\sin^2\theta,
\qquad
I_2=0.
$$

The time component of the Proca equation is

$$
\vec k\cdot\vec E=1.6\times0.72=1.152,
\qquad
\mu^2A_t=1.44\times0.8=1.152,
$$

so it holds. The vector component is

$$
\omega\vec E+\vec k\times\vec B=(0,0,1.44)=\mu^2\vec A_0,
$$

because $\vec k\times\vec B=0$ and $\omega\vec E=(0,0,1.44)$. The residual is zero.

**The mass dependence.** The longitudinal electric field is

$$
|\vec E_L|=\frac{\mu^2}{\omega},
$$

so it is smaller than the transverse field by the factor $\mu^2/\omega^2=1.44/4=0.36$. The longitudinal magnetic field is zero. At $\mu=0$ the field vanishes and the state becomes a gauge orbit; *The Massless Boundary of a Proca Mode* follows that limit.

### The Energy Densities

The standard Proca energy density in the series convention is

$$
\mathcal E=\tfrac12\bigl(\vec E^{\,2}+\vec B^{\,2}\bigr)
+\tfrac12\mu^2\bigl((A_t)^2+|\vec A|^2\bigr).
$$

For the three states, with the time averages $\langle\sin^2\rangle=\langle\cos^2\rangle=\tfrac12$,

| state | $\langle\vec E^{\,2}\rangle$ | $\langle\vec B^{\,2}\rangle$ | $\langle(A_t)^2+|\vec A|^2\rangle$ | $\langle\mathcal E\rangle$ |
|---|---|---|---|
| $+$ | $2$ | $1.28$ | $0.5$ | $2.0$ |
| $-$ | $2$ | $1.28$ | $0.5$ | $2.0$ |
| $L$ | $0.2592$ | $0$ | $0.82$ | $0.72$ |

The two transverse states have the same energy, $2.0$; the longitudinal state has $0.72$, which is the rest-frame energy of *The Three States of a Massive Vector at Rest*. The ratio of the total energies is $0.72/2.0=0.36=\mu^2/\omega^2$. The energy is not degenerate when the wavevector is nonzero; the rest frame is the only frame in which the three states have the same energy.

## The Biquaternionic Solution

### The Elements and the Symbols

The three material elements are

$$
\tilde A_{(+),0}=\vec e_x,\qquad
\tilde A_{(-),0}=\vec e_y,\qquad
\tilde A_0^{(L)}=0.8\,i e_t+\vec e_z.
$$

The first two have no time coefficient; the third has the imaginary time coefficient $0.8i$ required by the Lorenz condition. All three are anti-Hermitian. The gradient's symbol is

$$
K=-\omega e_t+i\vec k=-2e_t+1.6i\vec e_z,
\qquad
K^{\natural}=-2e_t-1.6i\vec e_z.
$$

The conjugate gradient of each element is computed by the quaternion product. The scalar parts are

$$
S_{(+)}=0,\qquad S_{(-)}=0,\qquad S^{(L)}=0,
$$

so the Lorenz condition holds for all three. The field strengths are

$$
\tilde F_{(+),0}=(-2,-1.6i,0),\qquad
\tilde F_{(-),0}=(1.6i,-2,0),\qquad
\tilde F_0^{(L)}=(0,0,-0.72),
$$

in the coefficient order $(x,y,z)$ of the pure vector. Each is of the form $-\vec E-i\vec B$:

| state | $\tilde F_0$ | $\vec E$ | $\vec B$ |
|---|---|---|---|
| $+$ | $(-2,-1.6i,0)$ | $(2,0,0)$ | $(0,1.6,0)$ |
| $-$ | $(1.6i,-2,0)$ | $(0,2,0)$ | $(-1.6,0,0)$ |
| $L$ | $(0,0,-0.72)$ | $(0,0,0.72)$ | $(0,0,0)$ |

The dictionary is exact for all three; the real parts are $-\vec E$ and the imaginary parts are $-\vec B$. The component table of the transition sends these to the six tensor components.

### The Equations

The corpus equation is $K\tilde F_0=\mu^2\tilde A_0$. For the $+$ state,

$$
K\tilde F_{(+),0}
=(-2e_t+1.6i\vec e_z)(-2\vec e_x-1.6i\vec e_y)
=1.44\vec e_x,
$$

because the scalar part cancels and the vector part is $1.44\vec e_x$. For the $-$ state, the same computation gives $1.44\vec e_y$. For the longitudinal state,

$$
K\tilde F_0^{(L)}
=(-2e_t+1.6i\vec e_z)(-0.72\vec e_z)
=1.152i e_t+1.44\vec e_z
=1.44(0.8i e_t+\vec e_z)
=\mu^2\tilde A_0^{(L)}.
$$

The time component $1.152i$ is the mass term's time part, and it matches the tensor's $\mu^2A_t=1.152$. The vector part $1.44\vec e_z$ matches $\mu^2\vec A_0=1.44\vec e_z$. The residual is zero.

**The two equations in words.** The corpus equation contains the same two equations as the tensor: the time equation $\vec k\cdot\vec E=\mu^2A_t$ is the scalar part of $K\tilde F_0=\mu^2\tilde A_0$, and the vector equation $\omega\vec E+\vec k\times\vec B=\mu^2\vec A_0$ is the vector part. The residual identity of the transition, $\mathcal P_{\mathrm{corp}}=\operatorname{diag}(i,1,1,1)\mathcal P_{\mathrm{tens}}$, is the precise statement that the two are the same equations up to the time-slot factor.

**The scalar part.** The scalar part of $K^{\natural}\tilde A_0$ is $S=i(\vec k\cdot\vec A_0-\omega A_t)$. For the longitudinal state, $\vec k\cdot\vec A_0=1.6$ and $\omega A_t=2\times0.8=1.6$, so $S=0$. For the transverse states both terms are zero. The Lorenz condition is the vanishing of $S$ in all three cases.

## The Two Answers, Side by Side

The corpus mode is the complex exponential $\tilde A=\tilde A_0 e^{-i\theta}$; the tensor fields below are the real fields with the common phase $\sin\theta$. The table compares the amplitudes, which are the phase-independent numbers.

| quantity | tensor | corpus |
|---|---|---|
| $+$ amplitude | $A_{\imath,0}=(0,1,0,0)$ | $\tilde A_{(+),0}=\vec e_x$ |
| $-$ amplitude | $A_{\imath,0}=(0,0,1,0)$ | $\tilde A_{(-),0}=\vec e_y$ |
| $L$ amplitude | $A_{\imath,0}=(0.8,0,0,1)$ | $\tilde A_0^{(L)}=0.8i e_t+\vec e_z$ |
| $+$ field amplitudes | $\vec E_0=(2,0,0)$, $\vec B_0=(0,1.6,0)$ | $\tilde F_{(+),0}=(-2,-1.6i,0)$ |
| $-$ field amplitudes | $\vec E_0=(0,2,0)$, $\vec B_0=(-1.6,0,0)$ | $\tilde F_{(-),0}=(1.6i,-2,0)$ |
| $L$ field amplitudes | $\vec E_0=(0,0,0.72)$, $\vec B_0=0$ | $\tilde F_0^{(L)}=(0,0,-0.72)$ |
| $+$ invariant amplitude $I_1$ | $1.44$ | $1.44$ |
| $-$ invariant amplitude $I_1$ | $1.44$ | $1.44$ |
| $L$ invariant amplitude $I_1$ | $0.5184$ | $0.5184$ |
| $+$ energy | $2.0$ | $2.0$ |
| $-$ energy | $2.0$ | $2.0$ |
| $L$ energy | $0.72$ | $0.72$ |
| dispersion | $\omega^2=\vec k^{\,2}+\mu^2=4$ | $K K^{\natural}=\omega^2-\vec k^{\,2}=\mu^2=1.44$ |
| count | $3$ | $3$ |

The dispersion row is worth reading twice. The tensor writes $\omega^2=\vec k^{\,2}+\mu^2$; the corpus writes $K K^{\natural}=\omega^2-\vec k^{\,2}$, which equals $\mu^2$. On the $3$-$4$-$5$ point, $4-2.56=1.44$, and the mass shell is the statement that this number is $\mu^2$. The two are the same equation with the mass on the other side.

## Checks

All numbers are exact at the $3$-$4$-$5$ point. The residuals are the floating-point evaluations of the identities.

| check | sample | residual |
|---|---|---|
| tensor Proca equation, $+$ | $A_{\imath,+}$ | $0$ |
| tensor Proca equation, $-$ | $A_{\imath,-}$ | $0$ |
| tensor Proca equation, $L$ | $A_{\imath,L}$ | $0$ |
| corpus equation, $+$ | $\tilde A_{(+),0}$ | $4.4\times10^{-16}$ |
| corpus equation, $-$ | $\tilde A_{(-),0}$ | $4.4\times10^{-16}$ |
| corpus equation, $L$ | $\tilde A_0^{(L)}$ | $5.0\times10^{-16}$ |
| dictionary $\tilde F_0=-(\vec E+i\vec B)$ | all three | $0$ |
| Lorenz $S=0$ | all three | $0$ |
| $\omega^2=\vec k^{\,2}+\mu^2$ | the point | $0$ |
| $|\vec E_L|=\mu^2/\omega$ | $0.72=1.44/2$ | $0$ |
| energy, transverse | $+$ and $-$ | $2.0$ |
| energy, longitudinal | $L$ | $0.72$ |

**The determinant check.** The corpus symbol at the point has determinant

$$
-\mu^2(k_L^2-\mu^2)^3=-1.44(1.44-1.44)^3=0,
$$

and spectrum $\{-1.44,0,0,0\}$. The tensor symbol has the same determinant and the same spectrum $\{-1.44,0,0,0\}$. The rank is one in both cases and the kernel is three-dimensional in both cases. The three amplitudes of this example are a basis of that kernel.

**The off-shell check.** At $\omega=1$ with the same $\vec k$ and $\mu$, $k_L^2=1-2.56=-1.56$, and the spectrum is $\{-3,-3,-3,-1.44\}$ with determinant $38.88$. The symbol is invertible off shell; the three states are not solutions there, and neither formalism has a propagating mode. The on-shell point is the only one at which the rank drops.

## Summary

A massive vector plane wave at the exact $3$-$4$-$5$ point $\vec k=(0,0,1.6)$, $\mu=1.2$, $\omega=2$, solved twice — the mainstream four-vector with its antisymmetric field strength and the corpus's material element $\tilde A_\Phi$ with its pure-vector field strength $\tilde F$. The Lorenz condition fixes $A_t=0.8A_{0z}$ and offers three amplitudes: the two transverse ones $(0,1,0,0)$ and $(0,0,1,0)$ and the longitudinal one $(0.8,0,0,1)$, which is not added by hand but is the third component of the spatial amplitude. All three reproduce the same invariants and energies in both formalisms: $I_1=1.44$ for each transverse mode and $0.5184$ for the longitudinal one, energies $2.0$, $2.0$ and $0.72$, and the dispersion $\omega^{2}=\vec k^{\,2}+\mu^{2}$, which the corpus writes $K K^{\natural}=\omega^{2}-\vec k^{\,2}=\mu^{2}$.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mu$ | angular mass, $1.2$ |
| $\nu_m$ | mass wave number, $1.2/(2\pi)$ |
| $\vec k$ | angular wavevector, $(0,0,1.6)$ |
| $\omega$ | angular frequency, $2$ |
| $\theta$ | $\omega t-\vec k\cdot\vec r$ |
| $A_{\imath,\pm},A_{\imath,L}$ | the three four-vector amplitudes |
| $\vec E,\vec B$ | electric and magnetic amplitudes |
| $\tilde A_0$ | material element amplitude |
| $\tilde F_0$ | pure-vector field strength amplitude |
| $K,K^{\natural}$ | gradient symbols, $-2e_t\pm1.6i\vec e_z$ |
| $S$ | scalar part of $K^{\natural}\tilde A_0$ |
| $I_1,I_2$ | $\vec E^{\,2}-\vec B^{\,2}$ and $\vec E\cdot\vec B$ |
| $k_L^2$ | $\omega^2-\vec k^{\,2}=1.44$ |

## Further Reading

- [The Proca Transition: From the Four-Vector Equation to the Biquaternionic Material-Sector Equation](the-proca-transition-from-the-four-vector-equation-to-the-biquaternionic-material-sector-equation.html), for the dictionary, the residual identity and the count.
- [Worked Case: The Three States of a Massive Vector at Rest](worked-case-the-three-states-of-a-massive-vector-at-rest.html), for the same three states at $\vec k=0$.
- [Worked Case: The Massless Boundary of a Proca Mode](worked-case-the-massless-boundary-of-a-proca-mode.html), for the same wavevector at $\mu=0$.
- [The Third Polarization and the Self-Dual Split of the Massive Field Strength](the-third-polarization-and-the-self-dual-split-of-the-massive-field-strength.html), for the longitudinal field and the self-dual split.
- [The Fourier Transform and the Proca Equation in Biquaternionic Form](the-fourier-transform-and-the-proca-equation-in-biquaternionic-form.html), for the symbol and its eigenvalues.
