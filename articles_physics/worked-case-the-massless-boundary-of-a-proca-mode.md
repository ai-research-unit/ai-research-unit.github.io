# __Worked Case: The Massless Boundary of a Proca Mode__

## Introduction

This worked case takes the plane wave of *A Massive Vector Plane Wave* and sends the mass to zero while holding the wavevector fixed:

$$
\vec k=(0,0,1.6),\qquad \omega=|\vec k|=1.6,\qquad \mu=0.
$$

The wave four-vector is null, $\omega^2-\vec k^{\,2}=0$, and the Proca equation becomes the Maxwell equation. The point of the exercise is to see what happens to the third state. In *A Massive Vector Plane Wave* the longitudinal state had electric field $0.72$ and no magnetic field; here its electric field is zero, its potential is a pure gauge shift, and the physical count drops from three to two. The corpus reproduces the same boundary: the longitudinal element is in the kernel of the conjugate gradient, its field strength vanishes, and the equation is invariant under the shift it generates.

**The physical situation.** A massive vector of mass $\mu$ has three states because the little group at $\vec k\ne0$ is the rotation group about $\vec k$, and the vector representation is three-dimensional. At $\mu=0$ the little group is larger, the mass shell is the N-null cone, and the longitudinal state becomes the gauge direction. The two transverse states become the two circular polarisations of the Maxwell field. The count is $3\to2$, and the missing state is not lost: it is the gauge orbit.

**What is asked.** Four questions, each answered in both formalisms:

1. What are the transverse states at $\mu=0$, and what are their invariants?
2. What happens to the longitudinal state of *A Massive Vector Plane Wave*?
3. What is the gauge shift, and why is it not a symmetry at $\mu\ne0$?
4. What is the count of physical states, and how does the corpus's carrier statement give the same count?

The answers are: the transverse states have $|\vec E|=|\vec B|=1.6$, $I_1=0$, and they propagate at the speed of light; the longitudinal state becomes the pure gauge element $i e_t+e_z$ with vanishing field strength; the shift is $\tilde A\mapsto\tilde A+\tilde\nabla_\Phi\Gamma$, and it is a symmetry only at $\mu=0$; the count is two physical states, and the corpus's material sector gives two after the gauge direction is removed.

**The conventions.** The metric, the phase, the field strength and the Proca equation are those of *A Massive Vector Plane Wave* and of the Proca transition: every index is low, a contraction names its summed index, and the weight $\varepsilon_t=-1$ sits in the sum. The only change is $\mu=0$, so the mass term is absent and the equation is $\sum_{\imath}\partial_{\imath}F_{\imath\jmath}=0$. The corpus's mass letter is $\nu_m=0$; the angular mass is $\mu=0$.

## The Problem

At $\mu=0$ the dispersion relation is

$$
\omega^2=\vec k^{\,2}=1.6^2=2.56,
$$

so $\omega=|\vec k|=1.6$. The Lorenz condition is still

$$
A_t=\frac{\vec k\cdot\vec A_0}{\omega},
$$

but now it is not implied by the equation: the Maxwell equation is gauge invariant, and the condition is a gauge choice. The three amplitudes of *A Massive Vector Plane Wave* are still formal solutions of the Lorenz-gauged equation:

$$
A_{\imath,+}=(0,1,0,0),\qquad
A_{\imath,-}=(0,0,1,0),\qquad
A_{\imath,L}=(1,0,0,1),
$$

where the longitudinal amplitude now has $A_t=1$ because $|\vec k|/\omega=1$. The first two are transverse; the third is along $\vec k$.

**The fields.** With $\mu=0$ and $\omega=|\vec k|=1.6$,

$$
\vec E=\omega\vec A_0-\vec kA_t,\qquad
\vec B=\vec k\times\vec A_0.
$$

For the three states:

| state | $\vec A_0$ | $A_t$ | $\vec E$ | $\vec B$ |
|---|---|---|---|---|
| $+$ | $(1,0,0)$ | $0$ | $(1.6,0,0)$ | $(0,1.6,0)$ |
| $-$ | $(0,1,0)$ | $0$ | $(0,1.6,0)$ | $(-1.6,0,0)$ |
| $L$ | $(0,0,1)$ | $1$ | $(0,0,0)$ | $(0,0,0)$ |

The transverse fields have equal electric and magnetic magnitudes; the longitudinal fields vanish. The invariants are

$$
I_{(+),1}=I_{(-),1}=1.6^2-1.6^2=0,\qquad
I_1^{(L)}=0,
\qquad
I_2=0
$$

for all three. The transverse field strengths are null; the longitudinal one is zero.

**Why the longitudinal field vanishes.** In *A Massive Vector Plane Wave* the longitudinal electric field was $\mu^2/\omega$. At $\mu=0$ this is zero, and the magnetic field was zero for every $\mu$. The longitudinal potential is not zero, but its field strength is. That is the signal that the state has become pure gauge: a nonzero potential with zero field strength is a gauge orbit, not a physical state.

## The Mainstream Solution

### The Transverse States

For the $+$ state,

$$
\vec E_+=(1.6,0,0)\sin\theta,\qquad
\vec B_+=(0,1.6,0)\sin\theta,
$$

with $\theta=\omega t-\vec k\cdot\vec r=1.6(t-z)$. The two magnitudes are equal, the two vectors are orthogonal, and the Poynting vector is along $\vec k$:

$$
\vec E_+\times\vec B_+=(1.6,0,0)\times(0,1.6,0)=(0,0,2.56)\sin^2\theta,
$$

which is $2.56\sin^2\theta\,\vec e_z$. The energy density is

$$
\mathcal E_+=\tfrac12\bigl(\vec E^{\,2}+\vec B^{\,2}\bigr)
=2.56\sin^2\theta,
$$

with time average $1.28$. The field is null: $I_1=0$, and the energy density is the only nonzero invariant.

For the $-$ state, the same with $\vec E_-=(0,1.6,0)\sin\theta$ and $\vec B_-=(-1.6,0,0)\sin\theta$; the Poynting vector is again along $+\vec e_z$, and the energy density is the same. The two states are the two circular polarisations when combined with $\pm i$; in the real basis they are the two linear polarisations.

**The Maxwell equation.** The time component is $\vec k\cdot\vec E=0$, which holds because $\vec E$ is transverse. The vector component is

$$
\omega\vec E+\vec k\times\vec B=0.
$$

For the $+$ state, $\omega\vec E=(2.56,0,0)$ and $\vec k\times\vec B=(0,0,1.6)\times(0,1.6,0)=(-2.56,0,0)$; the sum is zero. For the $-$ state, the same. The residuals are zero.

### The Longitudinal State and the Gauge Shift

The longitudinal amplitude is $A_{\imath,L}=(1,0,0,1)$. Its field strength is zero, so it solves the Maxwell equation trivially. It is not a physical state; it is a gauge shift. To see that, take the gauge function

$$
\Gamma(x)=\Gamma_0\sin\theta,\qquad \Gamma_0=-\frac{1}{\omega}=-0.625.
$$

The gauge transformation is $A_{\imath}\mapsto A_{\imath}+\partial_{\imath}\Gamma$. At the amplitude level,

$$
\partial_{t}\Gamma=-\omega\Gamma_0=1,\qquad
\partial_{z}\Gamma=-k_z\Gamma_0=1,
$$

so

$$
\delta A_{\imath}=(1,0,0,1)=A_{\imath,L}.
$$

The longitudinal amplitude is exactly the gauge shift of the zero potential by $\Gamma$. Its field strength is zero for the same reason: $\delta\vec E=\omega\delta\vec A-\vec k\delta A_t=1.6(0,0,1)-1.6(0,0,1)=0$, and $\delta\vec B=\vec k\times\delta\vec A=0$.

**The gauge invariance.** At $\mu=0$ the equation is invariant under $A_{\imath}\mapsto A_{\imath}+\partial_{\imath}\Gamma$ for any $\Gamma$, because $F_{\imath\jmath}$ is invariant and there is no mass term. At $\mu\ne0$ the mass term is not invariant:

$$
\mu^2(A_{\imath}+\partial_{\imath}\Gamma)\ne\mu^2A_{\imath}
$$

unless $\partial_{\imath}\Gamma=0$. The shift that removes the longitudinal state at $\mu=0$ is not a symmetry at $\mu\ne0$; the longitudinal state is physical there, and its field strength is $\mu^2/\omega$, not zero. This is the precise sense in which the mass is the third state: the mass term breaks the gauge symmetry and makes the gauge direction physical.

### The Count

At $\mu=0$ on the null shell the Maxwell equation has a three-dimensional space of Lorenz-gauged amplitudes, and one of the three is pure gauge. The physical count is $3-1=2$. Off the null shell the Maxwell equation has a one-dimensional kernel (the pure gauge direction) and no physical states; the physical states live on the null shell. The count is summarized in the table.

| reading | amplitudes | gauge | physical |
|---|---|---|---|
| tensor, $\mu=0$, null shell | $3$ | $1$ | $2$ |
| tensor, $\mu=0$, off shell | $1$ | $1$ | $0$ |
| tensor, $\mu\ne0$, on shell | $3$ | $0$ | $3$ |
| corpus material, $\mu=0$, null shell | $3$ | $1$ | $2$ |
| corpus material, $\mu\ne0$, on shell | $3$ | $0$ | $3$ |

The first and fourth rows are the same count; the third and fifth rows are the same massive count. The second row is the massless off-shell boundary, where only the gauge direction remains.

## The Biquaternionic Solution

### The Transverse Elements

At $\mu=0$ the gradient's symbol is

$$
K=-\omega e_t+i\vec k=-1.6e_t+1.6i\vec e_z,
\qquad
K^{\natural}=-1.6e_t-1.6i\vec e_z,
$$

and

$$
K K^{\natural}=\omega^2-\vec k^{\,2}=0.
$$

The symbol is null on the shell, $KK^{\natural}=0$, a zero divisor rather than a nilpotent element. For the $+$ element $\tilde A_{(+),0}=\vec e_x$,

$$
K^{\natural}\tilde A_{(+),0}=-1.6\vec e_x-1.6i\vec e_y,
$$

with no scalar part. The field strength is

$$
\tilde F_{(+),0}=(-1.6,-1.6i,0)
=-\bigl(\vec E+i\vec B\bigr),
\qquad
\vec E=(1.6,0,0),\quad \vec B=(0,1.6,0).
$$

For the $-$ element $\tilde A_{(-),0}=\vec e_y$,

$$
K^{\natural}\tilde A_{(-),0}=1.6i\vec e_x-1.6\vec e_y,
\qquad
\tilde F_{(-),0}=(1.6i,-1.6,0),
$$

which is $-\vec E-i\vec B$ with $\vec E=(0,1.6,0)$ and $\vec B=(-1.6,0,0)$. The dictionary is exact, and the two field strengths are null:

$$
\operatorname{Re}\tilde F^{\,2}-\operatorname{Im}\tilde F^{\,2}=1.6^2-1.6^2=0,
\qquad
\operatorname{Re}\tilde F\cdot\operatorname{Im}\tilde F=0.
$$

The equation $K\tilde F_0=0$ holds because $K K^{\natural}=0$; the residual is zero.

### The Longitudinal Element

The longitudinal element of *A Massive Vector Plane Wave* was $\tilde A_0^{(L)}=0.8i e_t+\vec e_z$. At $\mu=0$ the Lorenz condition gives $A_t=1$, so

$$
\tilde A_0^{(L)}=i e_t+\vec e_z.
$$

The conjugate gradient is

$$
K^{\natural}\tilde A_0^{(L)}
=(-1.6e_t-1.6i\vec e_z)(i e_t+\vec e_z)=0,
$$

so the scalar part and the field strength both vanish:

$$
S^{(L)}=0,\qquad \tilde F_0^{(L)}=0.
$$

The equation $K\tilde F_0^{(L)}=\mu^2\tilde A_0^{(L)}$ is $0=0$, because both sides are zero. The element is not zero, but its field strength is; it is the gauge direction.

**The gauge shift in the algebra.** The gauge function $\Gamma=\Gamma_0\sin\theta$ has the gradient

$$
\tilde\nabla_\Phi\Gamma
=-i\omega\Gamma_0\cos\theta\,e_t-\vec k\Gamma_0\cos\theta.
$$

At the amplitude level, with $\Gamma_0=-1/\omega$,

$$
\tilde\nabla_\Phi\Gamma=i e_t+\vec e_z=\tilde A_0^{(L)}.
$$

So the longitudinal element is exactly the gradient of a scalar: it is in the image of $\tilde\nabla_\Phi$, and therefore in the kernel of $\operatorname{Vect}\circ(\tilde\nabla_\Phi)^{\natural}$ at $\mu=0$. The field strength is the projection of the conjugate gradient, and the projection of a gradient is zero when the wave is null.

**Why it is not a symmetry at $\mu\ne0$.** The mass term is $\mu^2\tilde A_0$. Under the shift,

$$
\mu^2(\tilde A_0+\tilde\nabla_\Phi\Gamma)\ne\mu^2\tilde A_0
$$

unless $\mu=0$ or $\tilde\nabla_\Phi\Gamma=0$. The shift is a symmetry of the field strength for every $\mu$, but not of the equation. That is the algebraic statement of the mass breaking the gauge symmetry. At $\mu\ne0$ the longitudinal element is not in the kernel of the conjugate gradient: its field strength is $-\mu^2/\omega\,\vec e_z\ne0$, and it is physical.

### The Count in the Algebra

The corpus's material sector has real dimension four. At $\mu=0$ on the null shell, the kernel of the symbol is three-dimensional; one of the three directions is the image of $\tilde\nabla_\Phi$ on scalars, and the other two are the transverse elements. The gauge direction is removed by the equivalence $\tilde A\sim\tilde A+\tilde\nabla_\Phi\Gamma$, and the physical count is two. The algebra gives the same table as the tensor:

| reading | kernel | gauge | physical |
|---|---|---|---|
| corpus material, $\mu=0$, null shell | $3$ | $1$ | $2$ |
| corpus material, $\mu=0$, off shell | $1$ | $1$ | $0$ |
| corpus material, $\mu\ne0$, on shell | $3$ | $0$ | $3$ |

The off-shell row is the statement that at $\mu=0$ the only solution off the null shell is the pure gauge one; the on-shell row is the statement that the null shell carries the two transverse states.

## The Two Answers, Side by Side

The corpus mode is the complex exponential $\tilde A=\tilde A_0 e^{-i\theta}$; the tensor fields below are the real fields with the common phase $\sin\theta$. The table compares the amplitudes, which are the phase-independent numbers.

| quantity | tensor | corpus |
|---|---|---|
| $+$ amplitude | $A_{\imath,+}=(0,1,0,0)$ | $\tilde A_{(+),0}=\vec e_x$ |
| $-$ amplitude | $A_{\imath,-}=(0,0,1,0)$ | $\tilde A_{(-),0}=\vec e_y$ |
| $L$ amplitude | $A_{\imath,L}=(1,0,0,1)$ | $\tilde A_0^{(L)}=i e_t+\vec e_z$ |
| $+$ field amplitudes | $\vec E_0=(1.6,0,0)$, $\vec B_0=(0,1.6,0)$ | $\tilde F_{(+),0}=(-1.6,-1.6i,0)$ |
| $-$ field amplitudes | $\vec E_0=(0,1.6,0)$, $\vec B_0=(-1.6,0,0)$ | $\tilde F_{(-),0}=(1.6i,-1.6,0)$ |
| $L$ field amplitudes | $\vec E_0=0$, $\vec B_0=0$ | $\tilde F_0^{(L)}=0$ |
| $I_1$ | $0$ for all three | $0$ for all three |
| $I_2$ | $0$ for all three | $0$ for all three |
| gauge shift | $\delta A_{\imath}=\partial_{\imath}\Gamma$ | $\delta\tilde A=\tilde\nabla_\Phi\Gamma$ |
| dispersion | $\omega^2=\vec k^{\,2}$ | $K K^{\natural}=0$ |
| physical count | $2$ | $2$ |

The table is the boundary of the table in *A Massive Vector Plane Wave*. The longitudinal row changes from a physical field with $E_z=\mu^2/\omega$ to a gauge shift with zero field strength; the transverse rows change from $I_1=1.44\sin^2\theta$ to $I_1=0$; the count changes from three to two. Everything else is the same, including the dictionary and the equation.

## Checks

All numbers are exact at $\vec k=(0,0,1.6)$, $\omega=1.6$, $\mu=0$. The residuals are the floating-point evaluations.

| check | sample | residual |
|---|---|---|
| Maxwell equation, $+$ | $A_{\imath,+}$ | $0$ |
| Maxwell equation, $-$ | $A_{\imath,-}$ | $0$ |
| Maxwell equation, $L$ | $A_{\imath,L}$ | $0$ |
| corpus equation, $+$ | $\tilde A_{(+),0}$ | $0$ |
| corpus equation, $-$ | $\tilde A_{(-),0}$ | $0$ |
| corpus equation, $L$ | $\tilde A_0^{(L)}$ | $0$ |
| dictionary, transverse | both | $0$ |
| $\tilde F_0^{(L)}=0$ | $L$ | $0$ |
| gauge shift $\delta A_{\imath}=A_{\imath,L}$ | $\Gamma_0=-0.625$ | $0$ |
| $K K^{\natural}=0$ | the point | $0$ |
| $I_1=0$ | all three | $0$ |

**The null-symbol check.** $K=-1.6e_t+1.6i\vec e_z$ and $K^{\natural}=-1.6e_t-1.6i\vec e_z$. Their product is

$$
K K^{\natural}=2.56e_t+2.56i\vec e_z-2.56i\vec e_z+2.56\vec e_z^2
=2.56-2.56=0,
$$

where $e_z^2=-e_t$. The product $KK^{\natural}$ vanishes because the wave is null: $K$ is a zero divisor, not a nilpotent element, since $K^2=-2i\omega|\vec k|\,\hat k\ne0$. This is the algebraic form of the statement that the Maxwell equation has a gauge kernel on the null shell.

**The mass continuity check.** At the mass of *A Massive Vector Plane Wave*, $\mu=1.2$ with $\omega=2$, the longitudinal field strength is $-0.72\vec e_z$. As $\mu\to0$ at fixed $\vec k$, the frequency goes to $\omega=|\vec k|=1.6$ and the field strength goes to zero as $\mu^2/\omega$. At $\mu=0.01$, $\omega=\sqrt{1.6^2+0.0001}=1.6000312$, and the field strength is $-6.2499\times10^{-5}\vec e_z$, which is $\mu^2/\omega$ to machine precision. The magnitude scales as $\mu^2$, and the state becomes the gauge direction exactly at $\mu=0$.

## Summary

The plane wave of *A Massive Vector Plane Wave* is sent to $\mu=0$ at fixed wavevector $\vec k=(0,0,1.6)$, so $\omega=|\vec k|=1.6$ and the Proca equation becomes the Maxwell equation. The two transverse states survive with $|\vec E|=|\vec B|=1.6$, $I_1=0$, propagating at the speed of light; the longitudinal state becomes the pure gauge element $i e_t+e_z$, with vanishing field strength and a free scalar part; the shift $\tilde A\mapsto\tilde A+\tilde\nabla_\Phi\Gamma$ is a gauge symmetry only at $\mu=0$; and the physical count drops from three to two. The two formalisms agree at every step: the tensor equation loses its constraint term, the corpus's material sector loses one carrier after the gauge direction is removed.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mu$ | angular mass, $0$ in this example |
| $\vec k$ | angular wavevector, $(0,0,1.6)$ |
| $\omega$ | angular frequency, $|\vec k|=1.6$ |
| $\theta$ | $\omega t-\vec k\cdot\vec r$ |
| $A_{\imath,\pm},A_{\imath,L}$ | the three Lorenz-gauged amplitudes |
| $\Gamma$ | gauge function, $\Gamma_0\sin\theta$ |
| $\tilde A_0$ | material element amplitude |
| $\tilde F_0$ | pure-vector field strength amplitude |
| $K,K^{\natural}$ | gradient symbols, $-1.6e_t\pm1.6i\vec e_z$ |
| $S$ | scalar part of $K^{\natural}\tilde A_0$ |
| $I_1,I_2$ | $\vec E^{\,2}-\vec B^{\,2}$ and $\vec E\cdot\vec B$ |

## Further Reading

- [The Proca Transition: From the Four-Vector Equation to the Biquaternionic Material-Sector Equation](the-proca-transition-from-the-four-vector-equation-to-the-biquaternionic-material-sector-equation.html), for the massless boundary in the solution count.
- [Worked Case: The Three States of a Massive Vector at Rest](worked-case-the-three-states-of-a-massive-vector-at-rest.html), for the massive rest frame.
- [Worked Case: A Massive Vector Plane Wave](worked-case-a-massive-vector-plane-wave-three-polarizations-from-two-equations.html), for the same wavevector at $\mu=1.2$.
- [Degenerate Solutions of the Biquaternionic Proca Equation](degenerate-solutions-of-the-biquaternionic-proca-equation.html), for the degenerate locus and the massless limit.
- [The Third Polarization and the Self-Dual Split of the Massive Field Strength](the-third-polarization-and-the-self-dual-split-of-the-massive-field-strength.html), for the longitudinal state and its disappearance.
