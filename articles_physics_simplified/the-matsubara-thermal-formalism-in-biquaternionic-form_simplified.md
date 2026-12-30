# __The Matsubara Thermal Formalism in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-matsubara-thermal-formalism-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The Matsubara formalism — thermal field theory on a Euclidean time compactified to a circle of circumference $\beta=\frac{1}{2\pi T}$ ($h$ Planck's constant, $T$ the temperature) — uses the algebra's central imaginary axis, the same direction that appears as $i t'$ in the biquaternionic gradient and that the material sector also uses as its time coordinate. The **circle** is not supplied by that axis: it is the period $\beta$ of an informational Gibbs state, whose KMS strip has width $\beta$. The material sector has no positive cone, no state and no KMS condition, and its imaginary-time heat semigroup has continuous spectrum; the article therefore belongs to Informational Quantum Physics. The thermal wave biquaternion stays in $\mathbb{B}_{\Phi}$, its positivity carried by the Hermitian form rather than by a rotated metric.

## The Load-Bearing Ideas

### 1. The material imaginary axis, and the state's period: the route that never leaves $\mathbb{B}_{\Phi}$

The standard route, quoted, is the Wick rotation $t'=-i\tau$ ($\tau$ the real parameter along the circle): the material-time coefficient $i t'$ becomes the real $\tau$, the material interval becomes the unit form, and the wave biquaternion is read on the real scalar axis, $\tilde P_{\Phi,E}=-\omega_ne_t+\vec p$ ($\omega_n$ the Matsubara frequency, $\vec p$ the momentum, $e_t$ the algebra's unit), with $\tilde P_{\Phi,E}\tilde P_{\Phi,E}^{\natural}=\omega_n^2+\vec p^2=k_{\mathrm{eu}}^2\ge0$ — the norm of the rotated element is positive there, and the standard route takes the positivity from that rotated metric. It is correct, and it is what the literature does.

The route taken here complexifies the material time along its own imaginary direction instead of rotating the axes. The material-time coefficient is $i t'$, along $\mathbb{B}_{\Phi}$'s imaginary scalar direction, the physical $t'$ real while the coefficient carries the $i$. The imaginary axis is material; the period is informational: thermal equilibrium attaches a Gibbs state to this coordinate, $t'\mapsto t'+is$ with $0<s<\beta$ is its KMS strip for $F_{\tilde Q_1\tilde Q_2}(t'+i\beta)=F_{\tilde Q_2\tilde Q_1}(-t')$, and $t'\sim t'+i\beta$ is the state's periodic identification. No coordinate leaves the algebra; the thermal frequency is the conjugate variable of the period along the same direction:

$$
\tilde P_{\Phi,E}=i\omega_ne_t+\vec p\in\mathbb{B}_{\Phi},\qquad \beta=\frac{1}{2\pi T},\qquad t'\sim t'+i\beta .
$$

On this element the interval keeps its sign, $\langle\tilde P_{\Phi,E}\rangle_{\natural}=-\omega_n^2+\vec p^2$ (the biquaternion norm), indefinite; the norm cannot supply the positivity the rotated route got from the metric. The definite form does, $\langle\tilde P_{\Phi,E},\tilde P_{\Phi,E}\rangle_{*}=\omega_n^2+\vec p^2=k_{\mathrm{eu}}^2$. The two routes agree on the propagator, $D_E=1/(k_{\mathrm{eu}}^2+m^2)$, and differ in what they change: the standard route rotates the metric and leaves the form implicit, this one keeps the metric and names the form — which is why it is used, needing no change of sector and naming the form for which the companion Bochner theorem is stated. Both are successful; the alternative is the one taken. The configuration manifold is $S^1_\beta\times\mathbb{R}^3$. The circle is the state's period, not an orbit of the material sector: the material imaginary direction alone produces the continuous heat semigroup of *The Imaginary-Time Direction and the Heat Semigroup*, with no circle and no state; $Z=\mathrm{tr}\exp(-\beta H)$ is the functional integral on the state's manifold, the circumference playing the role of inverse temperature.

### 2. The Euclidean mass-shell operator is a Hermitian form, and that is why there is no pole

The Lorentzian denominator's zero set is the shell; the Euclidean operator is definite and has none. On the thermal grid,

$$
\mathcal{M}_E(\tilde P_{\Phi,E})=\langle\tilde P_{\Phi,E},\tilde P_{\Phi,E}\rangle_{*}+m^2=\omega_n^2+\vec p^2+m^2=k_{\mathrm{eu}}^2+m^2>0,\qquad D_E=\frac{1}{\mathcal{M}_E}=\frac{1}{k_{\mathrm{eu}}^2+m^2},
$$

positive because the Hermitian form is positive definite of inertia $(8,0)$ and not because the axes are rotated. The two forms are not interchangeable: the biquaternion norm of the same element, $-\omega_n^2+\vec p^2$, is the interval and not the probability, and cannot serve. The operator is central and positive for real frequencies and momenta, so $D_E$ is bounded and real-analytic on the grid, with no pole there; the Lorentzian mass shell $\tilde P_{\Phi}\tilde P_{\Phi}^{\natural}=-m^2$ becomes $k_{\mathrm{eu}}^2=-m^2$, reached only at complex momentum. This is the framework's statement that the analytic structure of the thermal propagator is a statement about the complexification of a material direction: the circle is the state's period drawn along the material imaginary axis, and the pole is at complex momentum on that axis.

### 3. Periodicity fixes the frequencies, and statistics is the grading

Fields on the circle must be single-valued up to the statistics sign. The KMS boundary relation is the operator-exchange identity whose resolution is periodicity for the bosonic (commuting) grading and antiperiodicity for the fermionic (anticommuting) one, $\tilde\Xi_{\text{boson}}(\tau+\beta)=+\tilde\Xi_{\text{boson}}(\tau)$, $\tilde\Xi_{\text{fermion}}(\tau+\beta)=-\tilde\Xi_{\text{fermion}}(\tau)$. The framework's grading is the even/odd decomposition of the algebra and of the spinor module, so the two periodicity classes are the two grading classes — the finite-temperature face of the spin–statistics theorem, needing no new input beyond the grading and the KMS relation. Hence the two Fourier sets, and the replacement of the continuous integral by a sum:

| | boson | fermion |
|---|---|---|
| boundary condition | $\tilde\Xi(\tau+\beta)=+\tilde\Xi(\tau)$ | $\tilde\Xi(\tau+\beta)=-\tilde\Xi(\tau)$ |
| Matsubara frequency | $\omega_n=\frac{2\pi n}{\beta}$ | $\omega_n=\frac{(2n+1)\pi}{\beta}$ |
| single-mode $Z$ | $1/[1-\exp(-\beta E)]$ | $1+\exp(-\beta E)$ |
| occupation | $n_{\mathrm B}=1/[\exp(\beta E)-1]$ | $n_{\mathrm F}=1/[\exp(\beta E)+1]$ |
| sum rule | $\frac{1}{2E}\coth\frac{\beta E}{2}$ | $\frac{1}{2E}\tanh\frac{\beta E}{2}$ |

$$
\int\frac{dp_0}{2\pi}f(p_0)\ \longrightarrow\ \frac{1}{\beta}\sum_{n\in\mathbb{Z}}f(i\omega_n).
$$

The angle is $\theta_{\mathrm{mat}}=\omega_n\tau$, real because both factors are real.

### 4. The partition function, and the free energy as $-\tfrac12\mathrm{tr}\log\mathcal{M}_E$

$$
Z(\beta)=\mathrm{tr}\exp(-\beta H)=\int_{\text{periodic}}\mathcal{D}\tilde\Xi\;\exp(-S_E[\tilde\Xi]),\qquad \log Z(\beta)=-\tfrac12\mathrm{tr}\log\mathcal{M}_E=-\frac12\sum_n\sum_{\vec p}\sum_j\log(\omega_n^2+\vec p^2+m^2)=-\beta F(\beta),
$$

the trace over the module, $S_E$ the Euclidean action, $F=E-TS$ the free energy; the index $j$ runs over the directions the module's traces contribute — a component count, not a sum over independent fields, the central eigenvalue repeated as many times as the trace requires, the sectors graded parts of one field related by the central $i$. The single-mode results are the geometric sums of the table, both checked numerically against the sums, and the occupation numbers follow. The thermal state whose correlators are the KMS functions is the Gibbs state $\rho=\exp(-\beta H)/Z$, with modular Hamiltonian $H_{\mathrm{modular}}=-\log\rho=\beta H+\log Z\in\mathbb{B}_{\Psi}$ — the Matsubara formalism is the Euclidean evaluation of that state's correlation functions, and it reproduces the Unruh and Hawking results when $\beta$ is the appropriate $2\pi/\kappa$ ($\kappa$ the surface gravity): the temperature is *not* produced by the formalism, it is the input $\beta$.

### 5. The sums and their thermal factors: $\tfrac12$ vacuum plus $n$ thermal

A sum over frequencies is evaluated by a contour integral whose kernel has poles exactly at the frequencies, with residue $1/\beta$ after the factor $\tfrac12$:

$$
\frac{1}{\beta}\sum_n f(i\omega_n)=\frac{1}{2\pi i}\oint f(z)\tfrac12\coth\frac{\beta z}{2}\,dz\ \ (\text{bosons}),\qquad \frac{1}{\beta}\sum_n f(i\bar\omega_n)=\frac{1}{2\pi i}\oint f(z)\tfrac12\tanh\frac{\beta z}{2}\,dz\ \ (\text{fermions}),
$$

with $\bar\omega_n=(2n+1)\pi/\beta$. On $f(z)=1/(z^2+E^2)$ the bosonic contour gives poles at $z=\pm iE$ and

$$
\frac{1}{\beta}\sum_n\frac{1}{\omega_n^2+E^2}=\frac{1}{2E}\bigl(1+2n_{\mathrm B}(E)\bigr)=\frac{1}{2E}\coth\frac{\beta E}{2},
$$

the fermionic one $\frac{1}{2E}\tanh(\beta E/2)=\frac{1}{2E}(1-2n_{\mathrm F}(E))$. The bracket $(1+2n_{\mathrm B})$ is the vacuum zero-point piece plus the thermal excitation: the $\tfrac12$ is the vacuum energy and the $n$ the thermal population. Both were checked by direct summation: over $\omega_n=2\pi n/\beta$ for $\lvert n\rvert\le2\times10^{6}$, $0.4463328$ against the closed form $0.4463329$; the fermionic rule gave $0.3314319$ against $0.3314320$ — the residual is the truncation of the sum, and the check confirms the frequency sets used here. The kernel is a central scalar, commuting with the module structure and multiplying each mode independently, so the same thermal factor is repeated once per complex dimension the trace runs over; where the framework makes a difference is a non-central operator — a spinor loop, whose sum runs over fermionic frequencies with the spinor module's matrix structure in the numerator.

### 6. Positivity of the correlator is Bochner at the central root; continuation is movement in the material complexification

The thermal Green's function has the spectral representation $G(i\omega_n)=\int_{-\infty}^{\infty}\frac{d\omega}{2\pi}\frac{A(\omega)}{i\omega_n-\omega}$ with $A\ge0$ the spectral function, the discrete $\omega_n$ the points where it is known; its analytic structure is fixed by $A$ — analytic off the real axis with discontinuity $A$ across the cut.

The positivity is not an extra assumption. $F_{\tilde Q_1\tilde Q_1}(t')=\langle\tilde Q_1(t')\tilde Q_1\rangle_\beta$ is positive definite by the positivity of the state-space inner product — the hypothesis of Bochner's theorem, whose conclusion is that $F$ is the transform of a positive measure on the circle, the discrete measure with weights $A(\omega_n)\ge0$. In the framework it is the central-root case of the biquaternion Bochner theorem, quoted as the companion proves it: the transform of a positive measure is positive definite exactly for the degenerate roots — the central imaginary $\rho=\pm i$ and the unit pure real quaternions $\rho=\pm\mu$ — while the non-degenerate roots $\rho=b\mu+d\jmath i$ fail. The Matsubara kernel is the central-root character: $\exp(i\theta_{\mathrm{mat}})$ is the exponential of $\rho=i$, and the central root is degenerate. No passage to another sector is involved: the kernel is central, the root is degenerate, and the measure is the one the state supplies.

Continuation: $G_{R/A}(\omega)=G(\omega\pm i\epsilon)$ by $i\omega_n\to\omega+i\epsilon$; the KMS relation is what makes it well posed, being the statement that $G(z)$ is analytic in the strip $0<\mathrm{Im}\,z<\beta$ up to the physical cut, whose width is the circle's circumference — in the framework a strip in the complexified imaginary direction, with the period supplied by the state. A caution: the continuation is unique only given the spectral function's decay and the analyticity; the grid determines $G$ on the grid, and the real-time response follows from the spectral representation, not from the grid alone — the same point that the $i\epsilon$ orientation is not algebraic data, here in the thermal setting.

## What the Framework Does and Does Not Supply

Two further transcriptions: the finite-temperature Feynman rules are the vacuum rules with $D_E$ and $(1/\beta)\sum_n$; the zero mode $n=0$, $\omega_0=0$, is static with $D_E=1/(\vec p^2+m^2)$ and, for a massless field, is the non-analytic origin of thermal infrared problems and of dimensional reduction — the mode whose phase is constant along the circle, the material-sector analogue of a topological sector; and as $\beta\to0$ the spacing diverges and the sum approaches the integral, the leading corrections being the standard $T^4$ (radiation) and $T^2$ (mass) terms. The framework adds the module's counting to these and nothing else; the algebra is not a theory of the equation of state.

What the framework does not supply: the value of $\beta$. Temperature is a state parameter fixed by the physical situation (a heat bath, a horizon, an acceleration); the algebra determines neither the existence of a thermal state nor its temperature — the same statement the Unruh and Hawking articles make when they insist that they house thermality rather than derive it. The finite-dimensional modular Hamiltonian is not extended here to the field algebra; the thermal state is used as the standard Gibbs state of the standard field theory. Reading the state's period as drawn along the material imaginary axis, and the Euclidean pole structure as a statement about the complexified imaginary direction, are the framework's structural interpretations; they are consistent with the KMS and Unruh articles and do not by themselves force a thermal interpretation.

## Five-Sentence Summary

1. The Matsubara circle of circumference $\beta=\frac{1}{2\pi T}$ is the period of an informational Gibbs state, drawn along the material imaginary axis $i t'$; its circumference is the KMS strip width, while the material sector has no positive cone, no state, no KMS condition and no circle — just a continuous heat semigroup.
2. On that grid the wave biquaternion is $\tilde P_{\Phi,E}=i\omega_ne_t+\vec p$, whose Hermitian form $\omega_n^2+\vec p^2=k_{\mathrm{eu}}^2$ gives the positive operator $\mathcal{M}_E=k_{\mathrm{eu}}^2+m^2$, while its indefinite norm $-\omega_n^2+\vec p^2$ cannot — so the propagator $D_E=1/(k_{\mathrm{eu}}^2+m^2)$ has no real pole and the Lorentzian shell lies at complex momentum.
3. Periodicity with the statistics sign gives $\omega_n=2\pi n/\beta$ for bosons and $(2n+1)\pi/\beta$ for fermions, the two gradings' Fourier sets, with $\log Z=-\tfrac12\mathrm{tr}\log\mathcal{M}_E=-\beta F$ and the single-mode partition functions and occupations following.
4. The contour kernels $\tfrac12\coth$ and $\tfrac12\tanh$ give the sum rules $\coth(\beta E/2)/(2E)$ and $\tanh(\beta E/2)/(2E)$, checked numerically at $0.4463328$ vs $0.4463329$ and $0.3314319$ vs $0.3314320$, with the $\tfrac12$ the vacuum piece and $n$ the thermal population.
5. The correlator's positivity is the biquaternion Bochner theorem at the degenerate central root $\rho=i$, the continuation to real frequencies is a movement within the complexified imaginary direction made well posed by KMS analyticity, and the temperature itself is an input the algebra does not derive.

## One-Sentence Version

The Matsubara circle is an informational state's period drawn along the material imaginary axis — the KMS strip and the circle are one state-period — while the material sector has no state and no circle; thermal field theory follows unchanged, with its propagator the inverse of the Hermitian form of a material wave biquaternion and its correlator positivity the Bochner theorem at the central root, while the temperature remains an input.

## What This Simplification Omits

- The introduction's organisation, the full derivation of the contour method, the spectral-representation context, the detailed finite-temperature Feynman rules and high-temperature expansion, the Euclidean/thermal split section, and the summary, notation table and further reading.

Kept: both routes to the circle with the reason for choosing the material-axis one; the definite versus indefinite forms and the absence of a real pole; the frequency sets with the grading identification; the partition function, one-loop free energy and single-mode results; both sum rules with their numerical checks and the vacuum/thermal split of the bracket; the Bochner central-root positivity with the degenerate and non-degenerate roots; the continuation with its uniqueness caution; the zero mode and high-temperature terms; and all four "does not supply"/"interpretation" qualifications.
