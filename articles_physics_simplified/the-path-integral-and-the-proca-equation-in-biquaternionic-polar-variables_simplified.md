# __The Path Integral and the Proca Equation in Biquaternionic Polar Variables (simplified)__

----> <a href="../articles_physics/the-path-integral-and-the-proca-equation-in-biquaternionic-polar-variables.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Substituting the polar word into the Proca functional integral changes no value and produces no second integral; what it does is locate each object — the weight has no chart coordinate because the chart is a chart of the carrier and the weight is not in it, the measure's radial power is $\varrho^3$ because the carrier has four dimensions, the constraint is a displayed square $\frac12S^2$ whose saddle is the Lorenz condition, and the kernel is outside the chart because a bivector is not a material-sector element.

**Symbols:** $\tilde A_\Phi=\varepsilon i\varrho\tilde U_{\Psi,\mathrm b}$ timelike and $\varrho\tilde U_{\Psi,\mathrm b}\vec u$ spacelike; $\varrho>0$ the scale; $\varepsilon=\pm1$ the branch label; $\tilde U_{\Psi,\mathrm b}=\cosh u+i\sinh u\,\vec u_{\mathrm b}$ the boost of rapidity $2u$ about unit axis $\vec u_{\mathrm b}$; $\vec u$ a real unit vector; parameters $(\varrho,u,\vartheta_1,\vartheta_2)$ per branch; $S=\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi)$ the divergence; $\Gamma_{\imath}=\tilde U_{\Psi,\mathrm b}^{-1}\partial\tilde U_{\Psi,\mathrm b}/\partial R_{\imath}$; $\nu_m=m$; $P$ the Proca operator; $h$ Planck's constant.

Throughout, the boost factor $\tilde U_{\Psi,\mathrm b}$ is the rotor of the rapidity $\theta_{\mathrm{rap}}$, $\tilde U_{\Psi,\mathrm b}=\cosh\tfrac{\theta_{\mathrm{rap}}}{2}e_t+i\sinh\tfrac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm{rap}}$, with $\vec u_{\mathrm{rap}}$ its direction.

## The Load-Bearing Ideas

### 1. The word of a value, and why the branch is a label

The chart is a bijection and its two branches are the two signs of the Minkowski form: the timelike norm is $- \varrho^2$ because the boost is a $\natural$-unit, the spacelike norm $+\varrho^2$ for the same reason with $\vec u\vec u^{\natural}=+1$ — checked on random values, giving $-0.810000000000$ for $\varrho=0.9$ and $+0.810000000000$.

The lightlike set is outside both branches and of measure zero: where $\langle\tilde A_\Phi\rangle_{\natural}=0$ the field is a zero divisor of $\mathbb{B}$ with no polar reading, and being a cone in four dimensions its four-volume is zero, so the chart misses nothing the integral sees.

The branch is a label and not a coordinate: $\varepsilon$ is not varied, it is summed, because the two signs of the scalar potential are two pieces of the timelike region covered once by the pair, and the parameter count is four on each branch, the count of components.

### 2. The weight has no chart coordinate

The weight of a configuration is $e^{2\pi iS[\tilde A_\Phi]}e_t$: central and $*$-unitary, while the chart's coordinates are those of an anti-Hermitian element. The chart is a chart of the carrier, and the weight does not live in the carrier, so the scalar chart's statement that every path has scale one, and its Maslov bookkeeping, have no counterpart here.

### 3. The measure: three powers of $\varrho$, and no cancellation needed

Inverting the two charts gives $d^4A=\varrho^3\sinh^2u\,d\varrho\,du\,d\Omega_2$ timelike and $\varrho^3\cosh^2u\,d\varrho\,du\,d\Omega_2$ spacelike, with $d\Omega_2$ the measure on the axis's sphere and $d^4A=da_t^{\prime}dA_xdA_ydA_z$. The $\varrho^3$ was checked pointwise and exactly: the $4\times4$ Jacobian of the timelike chart at three random parameter points matched $\varrho^3\sinh^2u\sin\vartheta$ to a relative $5.6\times10^{-10}$, and the four pieces — timelike with $\varepsilon=\pm1$, spacelike with its two signs — were checked to sum to the Cartesian integral in two dimensions, where the chart is the hyperbolic analogue of polar coordinates.

The measure does not cancel against the exponent, and the reason is the order in time: the mass term is $\mp\frac12\nu_m^2\varrho^2$ on the two branches, a function of $\varrho^2$ alone, so $\int_0^\infty\varrho^3d\varrho\,e^{\mp\frac{i}{2\frac{1}{2\pi}}\nu_m^2\varrho^2}\propto 1/(\nu_m^2)^2$, which is the $a^{-2}$ a four-component Gaussian carries — the Jacobian's three powers and the exponent's one power of $\varrho^2$ together give exactly four components' worth. The rapidity's integral is not convergent on the mass term alone, which is flat in $u$ so that $\int du\,\sinh^2u$ diverges; the kinetic term is what converges it.

### 4. The exponent's three pieces and the two saddles

The action is $S=\int d^4r[\frac12\mathrm{Re}\,\mathrm{Sc}[((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi)^2]-\frac12S^2-\frac12 4\pi^2\nu_m^2\langle\tilde A_\Phi\rangle_{\natural}]$, and each piece has a chart reading: the first is a quadratic form in the four gradients with a metric the frame builds; the second is a square of a scalar; the third is $\mp\frac12\nu_m^2\varrho^2$.

The mass term's sign is the branch's and its magnitude the scale's: on the timelike branch the scale enters with the sign of a positive mass term and the scale equation has the massive form, on the spacelike branch the sign is reversed. The first piece is where the rapidity enters, its coefficients built from $\tilde U_{\Psi,\mathrm b}$ and its derivatives through $\Gamma_{\imath}$.

Stationarity in the scale gives $(\Box_\Phi-4\pi^2\nu_m^2)\varrho+\varrho\sum_{\imath}\mathrm{Sc}(\Gamma_{\imath}^2)=0$ — the polar companion's first equation, a Klein–Gordon equation with a frame-connection source — and stationarity in the frame gives $\sum_{\imath}(\frac{\partial\Gamma_{\imath}}{\partial R_{\imath}}+\Gamma_{\imath}^2-\mathrm{Sc}(\Gamma_{\imath}^2))+2\sum_{\imath}\frac{\partial\ln\varrho}{\partial R_{\imath}}\Gamma_{\imath}=0$, the companion's second. The pair is one statement and not two: the integral exhibits it as two nested integrals, and either order may be taken, the scale's integral at fixed frame being Gaussian in $\varrho$.

What is missing from the pair is what the missing coordinate would have carried: the scalar chart's pair had a continuity equation as the angle's saddle, coming from the phase's being a multiplier, and here there is no phase.

### 5. The Lorenz term is displayed and not imposed

The divergence's square is a term in the exponent and its saddle is the Lorenz condition: the piece $-\frac12\int S^2$ is quadratic in $S$ and has no derivative of $S$ outside the divergence, so integrating over the configurations that change the divergence is a Gaussian whose saddle is $S=0$.

The mechanism is not the scalar chart's, and the difference is the order in the divergence: there the phase entered linearly in $\dot n$, so integrating the density gave an exact delta on the phase's rate — a constraint, exact, in the constant setting — while here the quadratic term gives a Gaussian and hence a saddle rather than a delta. The element form has neither, because it has only the equation: there the divergence of the field equation forces $S=0$ in one line, and the chart displays the term whose variation does the forcing.

### 6. What the chart can and cannot read

The classical field is readable and it is the saddle: $\tilde A_{\mathrm{cl},\Phi}=-P^{-1}\tilde J_\Phi$, which lies in $\mathbb{B}_\Phi$ because $P$ maps the sector into itself, and its chart is a scale, a rapidity and an axis.

The kernel is not readable, and the count is the reason: the two-point function $\langle\tilde A_\Phi(x)\tilde A_\Phi(y)\rangle=i\frac{1}{2\pi}P^{-1}(x-y)$ is a bivector-valued distribution, sixteen real components at each pair of points, while the chart reads four. What can be read is the kernel's action on a fixed direction: for a fixed real unit $\vec u_e$ the object $P^{-1}\vec u_e$ is a material-sector element at each point, so the chart reads a column of the propagator and not the propagator.

The product of two field values leaves the sector, so the word cannot be multiplied at all: $\vec e_x\vec e_x=-e_t$ is central and real, and the product of two anti-Hermitian elements is Hermitian. The kernel composes, and its composition is outside the chart — a matrix product in the four-valued indices and a convolution in position. So this pair has no composition law of its own; the composition that matters is the kernel's, and the kernel is a bivector.

Adds: the weight's having no chart coordinate; the measure's radial power with its reason — $\varrho^3$ on four components, $\varrho^7$ on eight, the carrier's dimension less one, with the mass term's $\varrho^2$ completing the Gaussian; the Lorenz term as a displayed square whose saddle is the condition, with the quadratic-versus-linear difference from the scalar chart; and the negative statement that the chart reads a column and not the propagator, the count four against sixteen being the reason. Does not add a value — every closed form quoted is the element companion's — and does not decide the statistics, the measure's continuum limit or the ghost's phase, which the chart, being a chart of the carrier, cannot see.

## Five-Sentence Summary

1. The polar word is a two-branch bijection with four parameters per branch, and the branch is a summed label rather than a varied coordinate.
2. The weight is central and outside the carrier, so the chart has no coordinate for it, and the scalar chart's unit-scale and Maslov statements have no counterpart.
3. The measure carries $\varrho^3$, the carrier's dimension less one, checked to $5.6\times10^{-10}$, and the mass term's $\varrho^2$ completes the four-component Gaussian with a factor $1/(\nu_m^2)^2$.
4. The exponent's three pieces read as a frame-built quadratic form, a displayed square whose saddle is the Lorenz condition, and $\mp\frac12\nu_m^2\varrho^2$, whose two saddles are the companion's scale and transport equations.
5. The chart reads the classical field and a column of the propagator but not the propagator itself, because the kernel is a bivector with sixteen components while the chart reads four.

## One-Sentence Version

The polar reading of the Proca path integral adds no value and produces no second integral, but it locates the weight outside the carrier, the measure's $\varrho^3$ in the carrier's dimension, the constraint in a displayed square whose saddle is the Lorenz condition, and the kernel outside the chart altogether.

## What This Simplification Omits

- The conventions section, the detailed checks of the four pieces summing to the Cartesian integral, the open questions, the summary, the notation table and the further reading.

Kept: the claim; the symbol list; both branch norms with the $0.810000000000$ check; the lightlike set's measure-zero status; the branch-as-label argument; the weight's centrality; the volume elements with the $5.6\times10^{-10}$ Jacobian check; the radial integral and its $1/(\nu_m^2)^2$ behaviour; the divergent rapidity integral; the three exponent pieces with their chart readings; both saddle equations; the missing continuity equation; the $S^2$ mechanism and the delta-versus-Gaussian difference; the readable saddle and the unreadable kernel with sixteen against four; the column reading; the non-closure of the sector; the composition failure; and the adds/does-not-add list including $\varrho^3$ versus $\varrho^7$.
