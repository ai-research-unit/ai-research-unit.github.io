# __The Schrödinger Equation in Biquaternionic Polar Variables (simplified)__

----> <a href="../articles_physics/the-schrodinger-equation-in-biquaternionic-polar-variables.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives. With $h=1$ the energy is a frequency and $\hbar=1/(2\pi)$.

**Claim.** Substituting the polar form $\Xi=\varrho\,e^{i\theta_{\mathrm{pha}}}$ of one complex number into $i\,\partial_{r'_t}\Xi=\left(-\frac{1}{4\pi m}\Delta_\Phi+2\pi V\right)\Xi$ turns the equation into two real brackets equated to the conjugated operator, and in the constant setting the propagator is a pure phase whose rate is the energy. The field has one amplitude, one phase, one rate, and an exact Madelung pair follows from the same substitution with nothing dropped.

**Symbols:** $\varrho>0$ the amplitude; $\theta_{\mathrm{pha}}$ the phase; $S=\theta_{\mathrm{pha}}/(2\pi)$ the action variable; $-\frac{1}{4\pi m}\Delta_\Phi+2\pi V$ the real operator in the operator setting and $2\pi E$ in the constant setting; $E$ the energy, a real constant; $V$ the real potential; $m$ the mass; $\digamma_{\mathrm{qnt}}$ the quantum potential; $\vec j$ the current; $\nu_m$ the mass frequency.

## The Load-Bearing Ideas

### 1. The equation in polar variables is two brackets, exactly

Differentiating the form once gives $\partial_{r'_t}\Xi=\Xi\left(\partial_{r'_t}\ln\varrho+i\,\partial_{r'_t}\theta_{\mathrm{pha}}\right)$, so the equation becomes

$$
i\left(\partial_{r'_t}\ln\varrho+i\,\partial_{r'_t}\theta_{\mathrm{pha}}\right)=\Xi^{-1}\left(-\frac{1}{4\pi m}\Delta_\Phi+2\pi V\right)\Xi ,
$$

and the right-hand side is real because the operator is real. **One bracket is real and one is imaginary**: the first fixes the rate of the amplitude and the second the rate of the phase. The element-valued writing had four brackets, and the two it had besides these were a boost connection and a rotor connection, which a field with no vector part does not carry. There is no third bracket because there is nothing else in the field.

### 2. The propagator is one phase and one rate

**For the constant operator $2\pi E$ the solution is a phase and nothing else.**

$$
\Xi(t')=e^{-i2\pi E t'}\,\Xi(0),\qquad \varrho(t')=\varrho(0),\qquad \theta_{\mathrm{pha}}(t')=\theta_{\mathrm{pha}}(0)-2\pi E t'.
$$

The amplitude is frozen, the phase runs at $-2\pi E$, and the propagator is a unit complex number. **That one rate is the whole of the time dependence**, and it is the energy: a real operator has one eigenvalue, so there is no gap to drive a second rate.

### 3. The energy is read off the phase, and it is a definition

For a plane wave $\Xi=\Xi_{0}e^{i(\vec k\cdot\vec r-\omega t')}$ the operator setting gives $\omega=2\pi\left(\frac{k^{2}}{8\pi^{2}m}+V\right)=2\pi E$. **The relation defines the frequency; it does not constrain the field**, which is the difference between a first-order equation and a mass shell.

### 4. The central field gives the exact Madelung pair

Put $\Xi=\varrho\,e^{i\theta_{\mathrm{pha}}}$ with $S=\theta_{\mathrm{pha}}/(2\pi)$ and separate real and imaginary parts:

$$
\frac{\partial S}{\partial t'}+\frac{\lvert\vec\nabla_\Phi S\rvert^{2}}{2m}+V+\digamma_{\mathrm{qnt}}=0,\qquad
\frac{\partial \varrho^{2}}{\partial t'}+\vec\nabla_\Phi\cdot\Bigl(\varrho^{2}\frac{\vec\nabla_\Phi S}{m}\Bigr)=0,
\qquad \digamma_{\mathrm{qnt}}=-\frac{1}{8\pi^{2}m}\frac{\Delta_\Phi \varrho}{\varrho}.
$$

The first is a Hamilton–Jacobi equation with one extra term, the second a continuity equation for $\rho=\varrho^{2}$, and **neither is an approximation**: no small parameter is expanded and the only place the pair fails is the nodal set, where $\varrho$ vanishes and $\digamma_{\mathrm{qnt}}$ is undefined. The second derivative in $\digamma_{\mathrm{qnt}}$ is spatial and not temporal because the equation is first order in time and second order in space, which is a fact about the equation and not a choice of notation.

### 5. The current, the irrotational flow, and what is absent

$$
\rho=\lvert\Xi\rvert^{2}=\varrho^{2},\qquad
\vec j=\frac{1}{4\pi m\,i}\left(\Xi^{\star}\vec\nabla_\Phi\Xi-\Xi\,\vec\nabla_\Phi\Xi^{\star}\right)=\varrho^{2}\frac{\vec\nabla_\Phi S}{m}=\rho\,\vec v ,
\qquad
\frac{\partial\rho}{\partial t'}+\vec\nabla_\Phi\cdot\vec j=0 .
$$

The flow is irrotational, $\vec\nabla_\Phi\times\vec v=0$, and the circulation vanishes around any loop not enclosing a node. **There is no spin density and no spin current**: the field is a scalar, the only bilinear available is $\lvert\Xi\rvert^{2}$, and a multiplying scalar carries no direction. The absence is a statement about the field and not a defect of the writing.

## The Probability Fluid and the Pilot Wave

The probability fluid (as well as the pilot wave) is a reading — an optional approach, and there is nothing wrong with an optional approach. The pair $(\rho,\vec j)$ with $\vec v=\vec j/\rho=\vec\nabla_\Phi S/m$ is the flow of the polar word and its flow line is the beable; continuity carries $\rho$ along the flow, the frequency statement is the empirical bridge and is used by neither, and the reading is exact off the nodal set, of measure zero and never crossed. No particle beable, no configuration space, no slicing is added.

## Five-Sentence Summary

1. One differentiation puts the polar form into the equation as two brackets, a real amplitude rate and an imaginary phase rate, exactly and with nothing dropped.
2. In the constant setting the propagator is a pure phase $e^{-i2\pi Et'}$: the amplitude is frozen and the energy is the one rate.
3. The plane-wave frequency is $2\pi E$, so the dispersion relation defines the frequency rather than constraining the field.
4. The operator setting gives the exact Madelung pair, a quantum Hamilton–Jacobi equation and a continuity equation, with a spatial quantum potential $\digamma_{\mathrm{qnt}}=-\frac{1}{8\pi^{2}m}\frac{\Delta_\Phi\varrho}{\varrho}$.
5. The current is $\varrho^{2}\vec\nabla_\Phi S/m$, the flow is irrotational, and a scalar field carries no spin density to be conserved.

## One-Sentence Version

In polar variables the scalar Schrödinger equation is one real and one imaginary bracket, its propagator is a single phase running at the energy, and the same substitution gives the exact Madelung pair with no spin current.

## What This Simplification Omits

- The room-by-room roadmap; the differentiation of each factor in the element-valued word; the domain discussion of the invertibles; the Gaussian-packet numerical check; the periodicity and node discussion; the open questions; the notation table and further reading.

Kept: the claim; the symbol list; the two brackets; the propagator's phase and its one rate; the plane-wave reading; the exact pair with the quantum potential; the current and its irrotationality; and the absence of a spin current.
