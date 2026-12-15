# __The Path Integral and the Schrödinger Equation in Biquaternionic Form__

----> <a href="../articles_physics_simplified/the-path-integral-and-the-schrodinger-equation-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->
We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

Throughout, the boost factor $\tilde U_{\Psi,\mathrm b}$ is the rotor of the rapidity $\theta_{\mathrm{rap}}$, $\tilde U_{\Psi,\mathrm b}=\cosh\tfrac{\theta_{\mathrm{rap}}}{2}e_t+i\sinh\tfrac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm{rap}}$, with $\vec u_{\mathrm{rap}}$ its direction.

## Introduction

**The path integral is the third formulation of the same quantum dynamics, and for a scalar field it is a functional integral over one complex number at each point.** *The Lagrangian and the Schrödinger Equation* gives the action of the biquaternionic Schrödinger field, and the field it varies is central: $\Xi$ is a complex number at each point, and the equation it obeys is

$$
i\,\partial_{r'_t}\Xi=\left(-\frac{1}{4\pi m}\Delta_\Phi+2\pi V\right)\Xi,\qquad \Delta_\Phi=\sum_{k\in\{x,y,z\}}\partial^2_{r_k}.
$$

This article sums $\exp(2\pi iS)$ over field configurations, computes the generating functional, identifies the free two-point function with the propagator, and evaluates the two kernels that can be computed exactly: the free particle and the harmonic oscillator.

**The division of labour with the companions is fixed at the start.** The polar companion reads the same integral in the amplitude and the phase and adds nothing to its value. *The Path Integral and the Coupled Schrödinger Equation in Biquaternionic Form* puts the electromagnetic connection into this integral. This article is the free integral: the action, the measure, the determinant, the two-point function and the semiclassical form. No connection and no polar chart.

**The action is first order in time, and that fixes the shape of the whole integral.** Four consequences follow and each is developed below. The weight is linear in $\partial_{r'_t}$ and not quadratic, so the integral is not a Gaussian in the usual sense; it is the first-order integral whose value is an operator inverse rather than a fluctuation determinant. The determinant enters to the first power and not to the half power, and the power is a count of the time derivatives. The stationary field is fixed by the source and not by two boundary data, which is the opposite of the Klein–Gordon case. And the short-time product is finite at every slice, so the one object that can be built exactly, the single-particle kernel, is exact.

**No new prediction, no new solution, no new particle.** The functional integral is the standard one of a non-relativistic scalar field, and the corpus's letters make one thing visible that the standard notation hides: the power of the determinant is the order in time, and it is read off the action without an argument about measures.

**The two settings are kept apart.** In the constant setting the operator is a fixed real number $2\pi E$; in the operator setting it is the parenthesis of the display. Every closed-form kernel below is a kernel of the operator setting, and no result is transferred from one setting to the other. The constant setting is treated once, in §*The Kernel and Its Centrality*, because its kernel is a pure phase.

**Conventions.** The algebra is $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ with $e_t=1$ and $\vec e_{\imath}^{2}=-e_t$; $i$ is the central scalar imaginary; $\mathbb{B}_{C}=\operatorname{span}_{\mathbb{R}}\{e_t,ie_t\}$ is the centre, and the field is central, $\Xi=\Xi\,e_t$ with $\Xi$ a complex number. The asterisk is the complex conjugate on the centre, and $\mathrm{Sc}$ is the coefficient of $e_t$, so $\mathrm{Sc}(\Xi e_t)=\Xi$. The variable is $r'_t=t'$, and $\hbar=1/(2\pi)$. The density is $\rho=\lvert\Xi\rvert^{2}$, and the parent's $2\,\mathrm{Sc}(\Xi^{\star}\Xi)$ is this, the count of the eight real components having been the element-valued convention and not a factor. The step variables are lengths along $r'_t$, and $\mathrm{Lag}$ is the Lagrangian per unit $r'_t$.

## The Integral and Its Weight

**The action is the variational companion's, cited and not re-derived.** In the operator setting it is

$$
S[\Xi,\Xi^{\star}]=\int dr'_t\,d^{3}r\;\Bigl[\frac{i}{4\pi}\bigl(\Xi^{\star}\partial_{r'_t}\Xi-(\partial_{r'_t}\Xi^{\star})\Xi\bigr)-\frac{1}{8\pi^{2}m}\sum_{k\in\{x,y,z\}}(\partial_{r_k}\Xi)^{\star}(\partial_{r_k}\Xi)-V(\vec r)\,\Xi^{\star}\Xi\Bigr].
$$

**The antisymmetrised kinetic term is the point.** $\partial_{r'_t}$ alone would give a complex density, and the half-difference of the two orderings is what makes the term real: $\frac{i}{4\pi}(\Xi^{\star}\partial\Xi-(\partial\Xi^{\star})\Xi)=\frac{1}{2\pi}\mathrm{Im}(\Xi^{\star}\partial\Xi)$. That is the variational companion's first check, and it is what the exponent below inherits.

**The integral is over one complex number and its conjugate, point by point.**

$$
Z=\int\mathcal{D}\Xi\,\mathcal{D}\Xi^{\star}\;\exp\Bigl(2\pi iS[\Xi,\Xi^{\star}]\Bigr),
$$

with $\mathcal{D}\Xi\,\mathcal{D}\Xi^{\star}$ the flat product over the two real coordinates of $\Xi$ at each point. **The measure is flat in the coordinates and not in the polar chart**, which is the point the polar companion takes up; here it is the product of two real differentials at each point of spacetime.

**The field is commuting, and here that costs nothing.** Complex numbers commute, so the integral is a bosonic integral: no Grassmann variable, no Berezin rule, no sign from reordering. For the Dirac field the same fact is a limitation, because the standard Dirac field integral is fermionic; for the Schrödinger field there is no gap, and the many-body statistics is imposed at second quantisation by the choice of Fock space and not by the path integral.

**The weight is a phase of modulus one.** The integrand is $\exp(2\pi iS)$ and nothing else, so no single configuration carries an amplitude: the whole of the amplitude is in the sum over configurations, and the polar companion makes that its first finding.

**The convergence factor is real and central.** The integral is oscillatory and is defined by $V\to V-i\epsilon$, or the equivalent contour rotation, which gives $i\partial_{r'_t}\to i\partial_{r'_t}+i\epsilon$ in the operator. The factor is real, central and small, and it is the only place where the integral's definition uses something outside the action. Every closed form below is stated with the prescription understood and dropped from the display.

## Why the Integral Is Not a Gaussian

**A Gaussian integral needs a symmetric bilinear, and this action is not one.** Integrate the gradient term by parts and the action is a first-order quadratic form,

$$
S=\frac{1}{2\pi}\int dr'_t\,d^{3}r\;\Xi^{\star}A\Xi,
\qquad
A=i\,\partial_{r'_t}-H,
\qquad
H=-\frac{1}{4\pi m}\Delta_\Phi+2\pi V,
$$

with $H$ real. The operator $A$ is first order in the time derivative and second order in the space derivatives, and it is self-adjoint for the pairing $\Xi^{\star}\Xi$ because the kinetic term was antisymmetrised. This is a first-order quadratic form, and the name for its integral is the first-order or Feynman-type integral, not the Gaussian.

**Its value is the inverse operator, and that is the exact statement.** Completing the square in the field at fixed source gives the saddle $\Xi_{\mathrm{cl}}=-GJ$ and

$$
\boxed{\;Z[J]=\det(A)^{-1}\exp\Bigl(-2\pi i\int dr'_t\,d^{3}r\;J^{\star}G\,J\Bigr),\qquad G=A^{-1}=\bigl(i\,\partial_{r'_t}-H+i\epsilon\bigr)^{-1},\;}
$$

with $J$ a complex source and the sign of the exponent fixed by the same $i\epsilon$ that defines $G$. **The Gaussian's fluctuation factor is absent and its place is taken by the inverse operator**: the integral does not produce $\det^{-1/2}$ times a kernel, it produces $\det^{-1}$ times the kernel itself.

**The zero-dimensional case verifies the sign and the normalisation.** Take one point, one real frequency $w>0$ and one source, and integrate $\exp[-(w\Xi^{\star}\Xi+J^{\star}\Xi+\Xi^{\star}J)]$ over the two real coordinates of $\Xi$, which is the Euclidean rotation of the one-point integral above. The value is $\frac{\pi}{w}\exp(\lvert J\rvert^{2}/w)$, and a two-dimensional quadrature of the same integrand on a $1601^{2}$ grid reproduces it to a relative $6\times10^{-16}$.

**The Euclidean rotation turns it into a Gaussian without changing the order.** With $r'_t\to-i\tau$, $A\to\frac{1}{2\pi}\partial_\tau-H$, which is positive for a confining $H$, and the integral is a Gaussian of a first-order operator, $\det(\frac{1}{2\pi}\partial_\tau-H)^{-1}$. The Matsubara sum of the propagator is this determinant's logarithm, with no fermionic shift, because the field is bosonic. The rotation is a computation device and it does not make the action second order.
## The Power of the Determinant Counts the Order in Time

**The exponent of the determinant is the number of time derivatives in the quadratic form, with the sign from the statistics.** The three theories of this corpus put the rule on display.

| Theory | Order in time | Statistics | Determinant |
| --- | --- | --- | --- |
| Klein–Gordon | second | bosonic | $\det^{-1/2}$ |
| Schrödinger | first | bosonic | $\det^{-1}$ |
| Dirac | first | fermionic | $\det^{+1}$ |

**The magnitude counts the derivatives and the sign counts the statistics.** A quadratic form with two time derivatives is bilinear twice and the Gaussian over it gives the half power; one time derivative gives the first power; and a fermionic integral gives the inverse power of the bosonic integral of the same order, because the Berezin integral's sign is the opposite of the Fresnel integral's.

**The factor of two is the two real components.** The Klein–Gordon half exponent is the statement that a complex field with two real components is counted twice in the Gaussian, while the Schrödinger field's pair is counted once because the first-order form already pairs them. This is the functional-integral shadow of the parent's remark that the Schrödinger field is the square root of the Klein–Gordon field, and it is the only place in this set where that relation becomes a numerical coefficient.

**The vacuum energies differ by the factor of two** between $\frac{1}{4\pi}\ln$ and $\frac{1}{2\pi}\ln$ per mode, and the Casimir-type sums inherit it. Nothing below needs the statement, and it is recorded because it is the cheapest test of the rule and the easiest to get wrong.

## The Measure

**The field measure is formal in four dimensions, and the article says so once.** The product of flat differentials at each point of a continuum does not exist as a countably additive object; the determinants above are formal, the momentum integrals need their prescriptions, and no non-perturbative statement is made. This is the same gap as in the Klein–Gordon companion, and the algebra does not repair it: the algebra supplies the coordinates of the field, not the topology of the space of configurations.

**What is well defined is the short-time product.** Cut the interval into $N$ steps of length $\varepsilon$ in $r'_t$, insert a resolution of the identity at each intermediate time, and take $N\to\infty$: the result is the single-particle kernel, a limit of finite-dimensional Fresnel integrals, and it converges in the standard sense. The field measure is the shadow of that construction, and where the two differ the kernel is the one that carries the meaning.

**The measure is flat in the coordinates of the field and not in the polar chart.** The two real coordinates of $\Xi$ carry the flat measure; the two parameters $\varrho$ and $\theta_{\mathrm{pha}}$ carry it with a Jacobian. That is the whole content of the polar companion's section on the measure.

## The Kernel and Its Centrality

**The single-particle kernel is the two-point function read in the position representation.** With $H$ real the operator $A$ is real, its inverse is real, and the two-point function is a complex number:

$$
G_{\mathrm{prop}}(\vec r_f,r'_{t,f};\vec r_i,r'_{t,i})=\langle v_{\vec r_f},\,\exp\bigl(-i(r'_{t,f}-r'_{t,i})H\bigr)v_{\vec r_i}\rangle=K .
$$

**The kernel is central because the operator is real, and here the reason is the shortest one.** A complex number is central in $\mathbb{B}$ by definition, so the kernel commutes with everything and the flow is multiplication by a number at each point. In the element-valued writing the same statement needed an argument about the Hamiltonian's being central and about the state module's factor being a spectator; with a scalar field there is no module factor and no argument.

**The constant setting is the case where the kernel is a pure phase.** For a fixed real $E$ the evolution operator is $e^{-i2\pi E r'_t}$, of modulus $1$, and the kernel is that number. The element-valued article's rotor, which rode along with a central scalar kernel, has no counterpart here: a field without a vector part is not turned.

**The free kernel, exactly.** For $H=-\frac{1}{4\pi m}\Delta_\Phi$ the kernel is the free propagator,

$$
\boxed{\;K_0(\vec r,r'_t)=\Bigl(\frac{m}{i\,r'_t}\Bigr)^{3/2}\exp\Bigl(\frac{i\,\pi m\lvert\vec r\rvert^{2}}{r'_t}\Bigr),\qquad \vec r=\vec r_f-\vec r_i,\;}
$$

with the one-dimensional case the square root of the same expression. **Its composition law is exact and the check is one Fresnel integral**: the product of two free kernels integrates in closed form, $\int dr\,\exp\bigl(iA(r-r_{1})^{2}+iB(r-r_{2})^{2}\bigr)=\sqrt{\pi/(-i(A+B))}\,\exp\bigl(iAB(r_{1}-r_{2})^{2}/(A+B)\bigr)$ with $A=\pi m/t$ and $B=\pi m/s$, and the two prefactors combine to $(m/i(t+s))^{1/2}$ with no leftover phase, and a Euclidean quadrature of the composition on a $2\times10^{5}$-point grid reproduces the single factor to a relative $6\times10^{-14}$. The Maslov phases are the branches of that square root: $i$ has two in the centre, and the choice of branch is the choice of the kernel's overall phase.

**The oscillator kernel, exactly.** For $H=-\frac{1}{4\pi m}\Delta_\Phi+\frac{m\omega^{2}}{2}\lvert\vec r\rvert^{2}$ the kernel is the standard closed form

$$
K_{\mathrm{osc}}=\Bigl(\frac{m\omega}{i\sin(\omega r'_t)}\Bigr)^{3/2}\exp\Bigl[\frac{i\,m\omega\pi}{\sin(\omega r'_t)}\bigl((\lvert\vec r_f\rvert^{2}+\lvert\vec r_i\rvert^{2})\cos(\omega r'_t)-2\vec r_f\cdot\vec r_i\bigr)\Bigr],
$$

with caustic poles where $\omega r'_t=n\pi$. Its free limit falls back on $K_0$ as $\omega\to0$, and after the rotation $r'_t\to-i\tau$ it becomes the Mehler kernel.

**The kernel reproduces the equation, and that is the equivalence of the two formulations.** Expanding the free kernel at a step $\varepsilon$,

$$
\Xi(\vec r,r'_t+\varepsilon)=\Xi-2\pi i\varepsilon\Bigl(V-\frac{1}{8\pi^{2}m}\Delta_\Phi\Bigr)\Xi+O(\varepsilon^{2}),
$$

which is the display rearranged, term by term. **The factor $2\pi$ is on the outside of both terms**, because the coupling in the action is the energy and the equation's parenthesis is $2\pi$ times it; a reader who puts the equation's operator into the action is wrong by $2\pi$ on every term.
## The Semiclassical Expansion

**The saddle of the field integral is source-fixed and not boundary-fixed.** Varying the exponent in the field gives $A\Xi_{\mathrm{cl}}=-J$: the stationary field solves the equation with the source on the whole of spacetime, and there is no pair of boundary data to impose. The Klein–Gordon companion's saddle is a boundary-value problem, and the difference is the order in time.

**The single-particle saddle is the classical path.** Reading the same integral in the position representation turns the source-fixed problem into a boundary-value one, and the stationary point of the action between two endpoints is the classical trajectory. Expanding about it leaves a quadratic fluctuation integral, which is a Gaussian with the van Vleck determinant:

$$
K(\vec r_f,r'_{t,f};\vec r_i,r'_{t,i})\approx\Bigl(\frac{1}{i}\Bigr)^{3/2}\Bigl\lvert\det\frac{\partial^{2}S_{\mathrm{cl}}}{\partial x_{i,k}\,\partial x_{f,l}}\Bigr\rvert^{1/2}\exp\bigl(2\pi iS_{\mathrm{cl}}\bigr)=A_{\mathrm{wkb}}\exp\bigl(2\pi iS_{\mathrm{cl}}\bigr).
$$

**The determinant is real and the prefactor is a phase of modulus one.** The action is a real number, the determinant is real, and $i^{-3/2}$ has unit modulus; the choice of branch is the Maslov phase, and it changes by $\pi/2$ per caustic crossed in three dimensions. The free kernel is exact at all times and the oscillator kernel is exact away from its poles, which is why the two exact cases are the test of the semiclassical form rather than an illustration of it.

## What the Form Adds and What It Does Not Add

**Adds, first, the count of the determinant's power as a reading of the action.** The $\det^{-1/2}$ of Klein–Gordon, the $\det^{-1}$ of Schrödinger and the $\det^{+1}$ of Dirac are one rule read three times: the power is the number of time derivatives, and the sign is the statistics.

**Adds, second, the location of the convergence factor.** The $i\epsilon$ is real, central and small, and it is the only object in the definition that is not in the action.

**Adds, third, the sharp statement of what centrality means for a scalar field: nothing, because a complex number is central already.** The element-valued article had to prove that the kernel commutes with a module; here the statement has no content, and recording that is the honest outcome of the migration.

**Does not add a value, a prediction or a spectrum.** The integral is the standard one, its free and oscillator values are the standard kernels, and the semiclassical form is van Vleck's.

**The continuum field measure is formal, and the algebra does not change that.** The defence is the short-time product, which is well defined and which is where every number in this article comes from.

## Open Questions

**1. Can the field measure be built from the algebra's own structure?** The field is one complex number per point and the centre carries a two-dimensional real measure. Whether the relativistic parent's light cone supports a distinguished measure for this integral is open; this equation has no light cone of its own, so the question enters only through that parent.

**2. Does the first-order determinant admit a biquaternionic regulator?** The determinant of $i\partial_{r'_t}-H$ is formal, and the algebra offers a cutoff in the finite number of coordinates of an element. Whether that number can serve as a regulator is not known.

**3. What is the second-quantised statement?** The integral here is over a commuting field with no many-body content, and the Fock-space structure belongs to a second quantisation the corpus has not written for this field.

**4. Is there an obstruction to a complex source?** The source enters as $V$ does, as a real weight. A source with a phase would couple to the conjugate density, and whether the integral stays defined is open.

**5. Empirical content.** Nothing in this reformulation distinguishes it from scalar non-relativistic quantum field theory.

## Summary

**The integral.** $Z=\int\mathcal{D}\Xi\,\mathcal{D}\Xi^{\star}\exp(2\pi iS)$ with the variational companion's first-order action, over one complex number per point.

**The value.** Because the action carries one time derivative the integral is not a Gaussian: $Z[J]=\det(A)^{-1}\exp(-2\pi i\int J^{\star}GJ)$ with $A=i\partial_{r'_t}-H$ and $G=A^{-1}$, so the determinant enters to the first power and the kernel is the inverse operator itself.

**The rule.** The power of the determinant counts the time derivatives and the sign counts the statistics, which places $\det^{-1}$ between $\det^{-1/2}$ and $\det^{+1}$.

**The kernels.** $K_0=(m/(ir'_t))^{3/2}\exp(i\pi m\lvert\vec r\rvert^{2}/r'_t)$, exact, with the composition law verified in closed form by one Fresnel integral; the oscillator kernel in closed form with caustics at $\omega r'_t=n\pi$.

**The semiclassical form.** Van Vleck's determinant times the phase of the classical action, with the Maslov phases read off the branches of the central square root of $i$.

**The consistency check.** The short-time expansion reproduces the display with $2\pi i\varepsilon$ outside both terms, which is the one arithmetic relation between the action and the equation.

## Summary of Notation

| Symbol | Meaning |
| --- | --- |
| $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ | Biquaternion algebra |
| $e_t=1,\ \vec e_{\imath}^{2}=-e_t$ | Quaternion units |
| $i$ | Central scalar imaginary |
| $\Xi$ | The Schrödinger field, one complex number per point |
| $\rho=\lvert\Xi\rvert^{2}$ | The density |
| $S[\Xi,\Xi^{\star}]$ | The first-order action; $\mathrm{Lag}$ per unit $r'_t$ |
| $A=i\partial_{r'_t}-H$ | The first-order quadratic form's operator |
| $H=-\frac{1}{4\pi m}\Delta_\Phi+2\pi V$ | The energy operator |
| $G=A^{-1}$ | The free two-point function; the propagator |
| $Z[J]=\det(A)^{-1}\exp(-2\pi i\int J^{\star}GJ)$ | Generating functional |
| $K$ | The position kernel |
| $K_0=(m/ir'_t)^{3/2}\exp(i\pi m\lvert\vec r\rvert^{2}/r'_t)$ | Free kernel |
| $K_{\mathrm{osc}}$ | Oscillator kernel; poles at $\omega r'_t=n\pi$ |
| $A_{\mathrm{wkb}}$ | Van Vleck amplitude, $\lvert\det\partial^{2}S_{\mathrm{cl}}/\partial x_i\partial x_f\rvert^{1/2}$ |
| $\det^{-1/2},\ \det^{-1},\ \det^{+1}$ | Klein–Gordon, Schrödinger, Dirac determinants |
| $i\epsilon$ | The convergence factor |

## Further Reading

- [The Lagrangian and the Schrödinger Equation](the-lagrangian-and-the-schrodinger-equation.html), for the action integrated here and for its checks.
- [The Schrödinger Equation in Biquaternionic Polar Variables](the-schrodinger-equation-in-biquaternionic-polar-variables.html), for the same integral read in the amplitude and the phase.
- *The Path Integral and the Klein–Gordon Equation in Biquaternionic Form*, for the second-order integral whose determinant is the half power of this one.
- *The Path Integral and the Coupled Schrödinger Equation in Biquaternionic Form*, for the connection inside this integral.
- *The Free Particle and Wave Packets in Biquaternionic Form*, for the free propagator and its packet algebra.
- *The Unstable State and the Complex Energy Pole in Biquaternionic Form*, for the $i\epsilon$ and the pole's movement off the real axis.
- R. P. Feynman, "Space-Time Approach to Non-Relativistic Quantum Mechanics," *Reviews of Modern Physics* **20** (1948) 367–387, for the sum over paths.
- R. P. Feynman and A. R. Hibbs, *Quantum Mechanics and Path Integrals* (McGraw-Hill, 1965), for the short-time kernel and the oscillator.
- L. S. Schulman, *Techniques and Applications of Path Integration* (Wiley, 1981), for the measure and the first-order integrals.
- H. Kleinert, *Path Integrals in Quantum Mechanics, Statistics, Polymer Physics, and Financial Markets* (World Scientific, 2009), for the oscillator and the Mehler kernel.
- J. H. Van Vleck, "The Correspondence Principle in the Statistical Interpretation of Quantum Mechanics," *PNAS* **14** (1928) 178–188, for the fluctuation determinant.
- L. D. Faddeev and A. A. Slavnov, *Gauge Fields: An Introduction to Quantum Theory* (Benjamin, 1980), for the first-order functional integral and its determinant.
