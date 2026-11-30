# __The Path Integral and the Klein–Gordon Equation in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-path-integral-and-the-klein-gordon-equation-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The biquaternion content of the Klein–Gordon path integral is a statement about the configuration space and the quadratic form rather than about the phase: the field is central-valued, so the measure is a measure on complex scalars, the exponent's symbol is the biquaternion norm shifted by the mass, the Wick rotation is the relabelling of the material sector as the quaternion subspace, and everything is central with the state module a spectator.

**Symbols:** $\tilde\Xi=\xi e_t$ with $\xi=\xi_1+i\xi_2$ a complex scalar; $S[\tilde\Xi]$ the action; $\nu_m=mc/h$; $\Box_\Phi$ the d'Alembertian; $\tilde J_\Phi=Je_t$ a central source; $Z[J]$ the generating functional; $A$ the quadratic form; $G$ and $G_E$ the Minkowski and Euclidean Green's functions; $\theta_{\mathrm{act}}=\frac{2\pi\operatorname{Re}S}{h}$ the action's angle; $S_E$ the Euclidean action; $\mathbb{B}_C$ the centre, $\mathbb{B}_\Phi$ the material sector, $\mathbb{B}_H$ the quaternion subspace.

## The Load-Bearing Ideas

### 1. The configuration space is the centre, and the action is a central scalar

The field is a function into the centre, $\tilde\Xi(\tilde R_\Phi)=\xi(\tilde R_\Phi)e_t$ with $\xi:\mathbb{R}^{1,3}\to\mathbb{C}$, and the configuration space is the space of such functions; because the centre is the fixed space of the framework's conjugations and the unique rotationally invariant subspace, the field carries no index of any kind — the complex scalar is two real scalars, one in each sector's scalar direction. The action carries the quantum of action $\frac{h}{2\pi}$ and is $S[\tilde\Xi]=\frac{h}{2\pi}\int d^4r[-\frac12\sum_\imath\partial_\imath\xi^*\partial_\imath\xi-\frac12 4\pi^2\nu_m^2|\xi|^2]$, equivalently $\int d^4r[-\frac12\sum_\imath\operatorname{Sc}(\partial_\imath\tilde\Xi^*\partial_\imath\tilde\Xi)-\frac12 4\pi^2\nu_m^2\operatorname{Sc}(\tilde\Xi^*\tilde\Xi)]$ — central because every ingredient is: the field is central, the derivatives act coefficient-wise, the metric contraction is a real number, and the trace is the pairing formula's scalar projection.

Variation gives the equation of motion: with $\delta\tilde\Xi$ vanishing at the boundary, $\delta S=\frac12\int d^4r\,\delta\xi^*[(\Box_\Phi-4\pi^2\nu_m^2)\xi]$ after integrating by parts and discarding the boundary term, so $\delta S/\delta\xi^*=0$ if and only if $(\Box_\Phi-4\pi^2\nu_m^2)\xi=0$; the overall factor is immaterial for stationarity but kept so the displayed variation is the variation of the action above. The derivation was checked against three independent on-shell modes — a superposition with $|2\pi\vec\nu_n|=(1.3,2.1,0.8)$ along $(0.2,-0.5,0.7)$, $(-0.9,0.4,0.1)$, $(0.6,0.6,-0.3)$, amplitudes $(1.0,0.7,-0.5)$ and $2\pi\nu_m=1.1$ — to a residual of order $10^{-7}$.

### 2. The quadratic form is the biquaternion norm

Integrating the kinetic term by parts, $S[\tilde\Xi]=\frac12\int d^4r\operatorname{Sc}(\tilde\Xi^*(\Box_\Phi-4\pi^2\nu_m^2)\tilde\Xi)$, so the operator in the exponent is exactly the Klein–Gordon operator whose Green's functions the companion constructs. Its symbol vanishes on $4\pi^2\nu_t^{\prime 2}-4\pi^2\nu_\Phi^2-4\pi^2\nu_m^2=0$, equivalently $\langle\tilde\Upsilon_\Phi\rangle_\natural=-4\pi^2\nu_m^2$, equivalently $\langle\tilde P_\Phi\rangle_\natural=-m^2c^2$ — a level set of the biquaternion norm on the material four-wavevector, read indifferently as wave number or as momentum.

### 3. The free Gaussian, exactly, and the lattice inverse

The rigorous content of the free functional integral is the finite-dimensional Gaussian identity, of which the continuum integral is the formal limit: on $N$ sites, $Z_N[J]=\int\prod_id\xi_i\exp(-\frac12\xi^TA\xi+J^T\xi)$ evaluates to $Z_N[J]=(2\pi)^{N/2}(\det A)^{-1/2}\exp(\frac12J^TA^{-1}J)$, and the two-point function is the inverse of the quadratic form, $\langle\xi_i\xi_j\rangle=(A^{-1})_{ij}$. For $N=2$ with $A=\begin{pmatrix}1.7&0.4\\0.4&1.1\end{pmatrix}$ and $J=(0.3,-0.8)$, direct two-dimensional quadrature gave $7.191119$ and the closed formula $7.191119$, a relative error of $4.8\times10^{-13}$; for a four-site lattice Klein–Gordon form with spacing $h=0.25$ and $2\pi\nu_m=0.7$, $AA^{-1}$ differed from the identity by at most $5.6\times10^{-16}$. So the Gaussian identity is the exact backbone of the free theory, and the lattice is the regulator making the formal continuum statement well defined.

On the lattice the Klein–Gordon form is the discretisation of $-\Box_\Phi+4\pi^2\nu_m^2$ in the Euclidean formulation, with $A_{ij}=\frac{2}{h^2}+4\pi^2\nu_m^2$ on the diagonal and $A_{i,i+1}=A_{i+1,i}=-\frac{1}{h^2}$, Dirichlet endpoints, and its inverse is the lattice propagator; the continuum limit at fixed physical volume gives $G_E=-\Box_\Phi+4\pi^2\nu_m^2$ inverse with $G_E(p)=\frac{1}{\vec p_E^2+4\pi^2\nu_m^2}$, so the path integral's two-point function is $\langle\tilde\Xi\tilde\Xi^*\rangle=G_E(\tilde Q_E-\tilde R_{\Phi,E,2})e_t$ — a central scalar times $e_t$, the identity with the inverse of the quadratic form being the path-integral proof that the free propagator is the Green's function of the operator.

In the continuum the same completion of the square gives $Z[J]=Z[0]\exp(\frac{i}{2}\int d^4r\,d^4y\,J(x)G(x-y)J(y))$, with $G$ fixed by the boundary condition (the $i\epsilon$ prescription) the Gaussian's analytic continuation requires.

### 4. The semiclassical expansion about the classical field

For a source, the classical field is the stationary point of the exponent: $\frac{\delta}{\delta\xi^*}(S[\xi]+\int J^*\xi+\xi^*J)=0$ if and only if $(\Box_\Phi-4\pi^2\nu_m^2)\xi=-J$ — the Klein–Gordon equation with a source, solved by convolution with the retarded kernel — and the expansion writes $\xi=\xi_{\mathrm{cl}}+\zeta$. The saddle is where the biquaternion norm is stationary, so the semiclassical expansion is the expansion of the norm about its level set.

### 5. The Wick rotation is the sector relabelling

The oscillatory integral is converted into a decaying one by the Wick rotation, which is the passage from the material sector to the quaternion subspace: $\tilde R_\Phi=ir_t^{\prime}e_t+\vec r\in\mathbb{B}_\Phi$ maps to $\tilde Q_E=c\tau e_t+\vec r\in\mathbb{B}_H$, on which the biquaternion norm is positive definite — exactly what the Euclidean integral needs. The action becomes $iS_E$ with $S_E=\frac12\int d^4r_E\operatorname{Sc}(\tilde\Xi^*(-\Box_\Phi+4\pi^2\nu_m^2)\tilde\Xi)$, and the phase factor becomes a decaying weight, $\exp(i\theta_{\mathrm{act}})\mapsto\exp(-\frac{2\pi S_E}{h})$ with $S_E\ge0$. The Euclidean quadratic form is positive definite for $\nu_m^2\ge0$; for a negative mass squared, $\nu_m^2<0$, $-\Box_\Phi+4\pi^2\nu_m^2$ has a negative eigenvalue in the long-wavelength mode — the tachyon. The Euclidean two-point function is $G_E=(-\Box_\Phi+4\pi^2\nu_m^2)^{-1}$, and its analytic continuation back to Minkowski time gives the Feynman propagator, with the $i\epsilon$ prescription.

### 6. The biquaternion reading

Four statements: the configuration space is the centre, so the measure is on central-valued functions and the complex scalar is two real scalars, one in each sector's scalar direction; the quadratic form is the biquaternion norm, with the mass shell its level set $\langle\tilde P_\Phi\rangle_\natural=-m^2c^2$; the Wick rotation is the sector relabelling, and the Euclidean form is positive definite because the norm is; and everything is central, with the state module on which spinor fields live not acted on at all.

## Five-Sentence Summary

1. The field is central-valued, so the configuration space is a space of complex scalars and the action is a central scalar.
2. Its variation gives the Klein–Gordon equation, checked on three on-shell modes to order $10^{-7}$.
3. The exponent's quadratic form is the Klein–Gordon operator and its symbol is the biquaternion norm, whose level set is the mass shell.
4. The free Gaussian is exact on a lattice — the closed formula and quadrature agree to $4.8\times10^{-13}$ — and its inverse is the Euclidean Green's function.
5. The Wick rotation is the relabelling of the material sector as the quaternion subspace, where the norm is positive definite and the weight decays.

## One-Sentence Version

The Klein–Gordon path integral in biquaternionic form is an integral over central-valued fields whose exponent is the biquaternion norm, evaluated exactly as a Gaussian and made convergent by the identification of the material sector with the quaternion subspace.

## What This Simplification Omits

- The open questions, the summary, the notation table, the further reading, and the detailed determinant and effective-action discussion.

Kept: the claim; the symbol list; the field and configuration space with the two-real-scalars reading; both forms of the action with the centrality reasoning; the variation, the boxed equation of motion and the three-mode check with its parameters; the integrated-by-parts form and the three equivalent mass-shell statements; the Gaussian identity with both displays; the $7.191119$ agreement at $4.8\times10^{-13}$; the four-site lattice check at $5.6\times10^{-16}$; the lattice form, its inverse, the continuum propagator and the two-point function; the continuum $Z[J]$ formula with the $i\epsilon$ remark; the classical field with the sourced equation and the retarded convolution; the saddle-as-norm-stationarity remark; the Wick rotation with both coordinates; the Euclidean action, the decaying weight, the positivity condition and the tachyon; the Euclidean two-point function and its continuation; and all four reading statements.
