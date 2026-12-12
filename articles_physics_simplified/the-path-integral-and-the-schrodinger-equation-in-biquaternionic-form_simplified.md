# __The Path Integral and the Schrödinger Equation in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-path-integral-and-the-schrodinger-equation-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** The functional integral $Z=\int\mathcal{D}\Xi\,\mathcal{D}\Xi^{*}\exp(2\pi iS)$ with $S=\int\mathrm{d}t'\mathrm{d}^{3}x\,\Xi^{*}A\Xi$ and $A=i\frac{1}{2\pi}\partial_{t'}-H$ is not a Gaussian: its value is $\det(A)^{-1}$, the power of the determinant counts the time derivatives, and on a central Hamiltonian the kernel is a central scalar times $e_t$, so the module factor is a spectator.

**Symbols:** $\Xi$ the field; $\Xi^{*}$ its conjugate; $S$ the action; $A=i\frac{1}{2\pi}\partial_{t'}-H$ with $H=-\frac{1}{8\pi^{2}\nu_m}\Delta_\Phi+V$ central; $V$ the potential; $J$ a complex source; $G=A^{-1}$ the propagator; $\tilde Q$ the evolution operator; $K$ the scalar kernel; $\nu_m$ the mass frequency; $m$ the mass; $\omega$ the oscillator frequency; $S_{\mathrm{cl}}$ the classical action; $i\epsilon$ the convergence factor.

Throughout, the boost factor $\tilde U_{\Psi,\mathrm b}$ is the rotor of the rapidity $\theta_{\mathrm{rap}}$, $\tilde U_{\Psi,\mathrm b}=\cosh\tfrac{\theta_{\mathrm{rap}}}{2}e_t+i\sinh\tfrac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm{rap}}$, with $\vec u_{\mathrm{rap}}$ its direction.

## The Load-Bearing Ideas

### 1. The integral, and why it is not a Gaussian

The action's kinetic term is antisymmetrised, $\frac{i}{4\pi}(\Xi^{*}\partial_{t'}\Xi-(\partial_{t'}\Xi^{*})\Xi)$: $\partial_{t'}$ alone would give a complex density, and the half-difference of the two orderings is what makes the action real. The integral is over one element and its conjugate with the flat product of the eight real differentials at each point, and it is bosonic because the components commute as numbers: no Grassmann variable, no Berezin rule. The weight is a central phase of scale one, its word being $r=1$, $\theta_{\mathrm{pha}}=2\pi S$, $\tilde U_{\Psi,\mathrm b}=e_t$, $\tilde u_{\mathrm r}=\pm e_t$; no scale and no rotor. It is not a Gaussian, because a Gaussian pairs the field with itself and gives a determinant to the half power, whereas this action pairs it through the first-order operator $A$; the value is the inverse operator, and with a saddle $\Xi_{\mathrm{cl}}=-GJ$ it is $Z[J]=\det(A)^{-1}\exp(-2\pi i\int\mathrm{d}t'\mathrm{d}^{3}x\,J^{*}GJ)$ with $G=(i\frac{1}{2\pi}\partial_{t'}-H+i\epsilon)^{-1}$. The Gaussian's fluctuation factor is absent and its place is taken by the inverse operator. The $i\epsilon$ is central, real and small, and it is the only object in the definition not in the action.

### 2. The power of the determinant counts the order in time

The exponent's magnitude counts the time derivatives in the quadratic form, and its sign counts the statistics:

| Theory | Order in time | Statistics | Determinant |
| --- | --- | --- | --- |
| Klein–Gordon | second | bosonic | $\det^{-1/2}$ |
| Schrödinger | first | bosonic | $\det^{-1}$ |
| Dirac | first | fermionic | $\det^{+1}$ |

Two time derivatives make the form bilinear twice, and the Gaussian gives the half power; one time derivative gives the first power; and a fermionic integral flips the sign. The Klein–Gordon half exponent is also the statement that a complex field with two real components is counted twice, while the Schrödinger field's pair of real components is counted once because the first-order operator counts them together. The vacuum energies differ by the same factor of two, between $\frac{1}{4\pi}2\mathrm{Sc}\ln$ and $\frac{1}{2\pi}2\mathrm{Sc}\ln$.

### 3. The kernel is central because the Hamiltonian is

With $H$ central, $A$ is central, its inverse is central, and the two-point function is a complex scalar times $e_t$: $G_{\mathrm{prop}}(\vec r_f,r'_{t,f};\vec r_i,r'_{t,i})=\langle\vec r_f\lvert\tilde Q(r'_{t,f}-r'_{t,i})\rvert\vec r_i\rangle=Ke_t$; a central element commutes with everything, so its exponential does too, and a central operator has central matrix elements. Left multiplication by the kernel is scalar multiplication on the state module, which is the content. For a non-central Hermitian element with real vector part $\vec w\ne0$ the evolution operator is a central phase times a real rotor, $\tilde Q(t')=e^{-i2\pi Et'}(\cos\theta\,e_t+\sin\theta\,\vec u)$ with $\theta=2\pi\lvert\vec w\rvert t'$; the kernel is then $K\tilde Q$, the rotor being position-independent and riding along. The free kernel is $K_0=(\frac{2\pi\nu_m}{2\pi i r'_t})^{3/2}\exp(\frac{i2\pi\nu_m\lvert\vec r\rvert^{2}}{2r'_t})$ with $\vec r=\vec r_f-\vec r_i$; a Euclidean quadrature of the composition of two factors on a $400001$-point grid reproduces the single factor. The oscillator kernel has caustic poles where $\omega r'_t=n\pi$, its composition was verified to a relative $3.3\times10^{-11}$ in the Euclidean chart, and expanding the free kernel at a step $\varepsilon$ returns the parent's equation with the module factor untouched.

### 4. The semiclassical expansion

The saddle of the field integral is source-fixed, not boundary-fixed: varying the exponent gives $A\Xi_{\mathrm{cl}}=-J$, the stationary field solving the equation with the source over the whole of spacetime. Read in the position representation the same integral becomes a boundary-value problem, and the stationary point between two endpoints is the classical trajectory: $K\approx(\frac{1}{i})^{3/2}\lvert\det\frac{\partial^{2}S_{\mathrm{cl}}}{\partial x_{i,\imath}\partial x_{f,l}}\rvert^{1/2}\exp(2\pi iS_{\mathrm{cl}})$. The determinant is real and the prefactor central, so the semiclassical kernel is central too; the branch is the Maslov phase. The first-order structure survives: the determinant is the fluctuation of a first-order operator and enters the amplitude to the first power.

### 5. What the form adds and what it does not

Adds the centrality of the kernel as a theorem rather than a convenience, the identification of the determinant's power with the order in time as one rule read three times, and the location of the convergence factor in the centre. Does not add a value, a prediction or a spectrum: the integral is the standard one of a non-relativistic scalar field, its free and oscillator values are the standard kernels, and the semiclassical form is van Vleck's. The continuum field measure is formal in four dimensions, and the algebra does not change that; what is well defined is the short-time product, a cut interval with a resolution of the identity at each intermediate time and $N\to\infty$, and that is where every number in the article comes from. No new particle is claimed.

## Five-Sentence Summary

1. The weight is a central phase of unit scale, and the action is paired through a first-order operator rather than a symmetric bilinear.
2. Its value is therefore the inverse operator, not a half-power determinant times a fluctuation kernel.
3. The determinant's power counts time derivatives and its sign counts statistics, as Klein–Gordon, Schrödinger and Dirac show together.
4. The kernel is central exactly when the Hamiltonian is central, with the rotor riding along as a position-independent factor.
5. The semiclassical form is van Vleck's, the measure is formal, and the short-time product is the only well-defined object.

## One-Sentence Version

The biquaternionic path integral is the standard first-order scalar integral, and what the algebra adds is that its kernel is central and its determinant power counts the order in time.

## What This Simplification Omits

- The rearrangement of the action from the variational companion; the zero-dimensional sign check; the Euclidean rotation; the measure discussion's detail; the open questions on a measure from the algebra and a biquaternionic regulator; the notation table and further reading.

Kept: the claim; the symbol list; the non-Gaussian argument with the boxed $Z[J]$; the determinant table; the kernel's centrality, free and oscillator formulas with the $400001$-point grid and $3.3\times10^{-11}$; the semiclassical saddle; and the adds/does-not-add ledger.

*The frame is a double cover: a rotation by $2\pi$ is $U(2\pi)=-e_t$, which acts as $-1$ in the left slot and $+1$ in the right slot.*
