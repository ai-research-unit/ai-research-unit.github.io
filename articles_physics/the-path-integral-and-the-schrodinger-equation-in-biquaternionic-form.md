# __The Path Integral and the Schrödinger Equation in Biquaternionic Form__

----> <a href="../articles_physics_simplified/the-path-integral-and-the-schrodinger-equation-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The path integral is the third formulation of the same quantum dynamics, and for a field it is a functional integral rather than a sum over trajectories. *The Lagrangian and the Schrödinger Equation* gives the action of the biquaternionic Schrödinger field. This article sums $\exp(\frac{2\pi iS}{h})$ over field configurations, computes the generating functional, identifies the free two-point function with the propagator, and evaluates the two kernels that can be computed exactly: the free particle and the harmonic oscillator.

The division of labour with the three companions is fixed at the start. *The Path Integral and the Schrödinger Equation in Biquaternionic Polar Variables* reads the same integral in the word and adds nothing to its value. *The Path Integral and the Coupled Schrödinger Equation in Biquaternionic Form* puts the electromagnetic connection into this integral, and its polar companion reads that. This article is the free element-form integral: the action, the measure, the determinant, the two-point function and the semiclassical form. No connection, no word.

The action is first order in time, and that fixes the shape of the whole integral. Four consequences follow and each is developed below. The weight is linear in $\partial_{t'}$ and not quadratic, so the integral is not a Gaussian in the usual sense; it is the first-order integral whose value is an operator inverse rather than a fluctuation determinant. The determinant enters to the first power and not to the half power, and the power is a count of the time derivatives. The stationary field is fixed by the source and not by two boundary data, which is the opposite of the Klein–Gordon case. And the short-time product is finite at every slice, so the one object that can be built exactly — the single-particle kernel — is exact.

No new prediction, no new solution, no new particle. The functional integral is the standard one of a non-relativistic scalar field, written in the algebra's letters. What the algebra contributes is the centrality of the kernel, the scalar reduction of the integral on the state module, and the identity of the determinant's power with the order in time. Each is stated where it is used.

The two settings are kept apart. The parent distinguishes a constant-element setting, in which the Hamiltonian is a fixed element $\tilde H_\Psi=h_t\,e_t+i\vec h_\Psi$, from an operator setting, in which it is $\tilde H_\Psi=\hat H\,e_t$ with $\hat H=-\frac{h^{2}}{4\pi^{2}}\Delta_\Phi/2m+V$. The integral below is written in both, but every closed-form kernel is a kernel of the operator setting, where the Hamiltonian is central, and no result is transferred from one setting to the other. The general constant element is treated once, in §*The Kernel and Its Centrality*, because its kernel is the central kernel times a rotor and that exception states the rule.

Conventions. The algebra is $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ with $e_t=1$ and $\vec e_{\imath}^{2}=-e_t$; $i$ is the central scalar imaginary, $i^{2}=-e_t$. $\mathbb{B}_{C}=\mathrm{span}_{\mathbb{R}}\{e_t,ie_t\}$ is the centre, $\mathbb{B}_{\Psi}$ and $\mathbb{B}_{\Phi}$ the Hermitian and anti-Hermitian fixed subspaces. The asterisk is Hermitian conjugation, $\natural$ quaternion conjugation, $\mathrm{Sc}$ the coefficient of $e_t$, $2\,\mathrm{Sc}(\tilde Q)=2Q_t$. The variable is $r'_t=c\,t'$, and $i \frac{h}{2\pi} c\,\partial_{r'_t}=i \frac{h}{2\pi}\,\partial_{t'}$; $\nu_m=\frac{mc}{h}$ is the mass wave number, the inverse of the mass length. The density is $n=\mathrm{Sc}(\tilde\Xi^{*}\tilde\Xi)$, and the parent's $\rho=2\,\mathrm{Sc}(\tilde\Xi^{*}\tilde\Xi)=2n$ is twice it. The step variables are lengths along $r'_t$, and $\mathrm{Lag}$ is the Lagrangian per unit $r'_t$, that is $L/c$.

## The Integral and Its Weight

The action is the variational companion's, cited and not re-derived. In the operator setting it is

$$
S[\tilde\Xi,\tilde\Xi^{*}]=\int dt'\,d^{3}x\;\mathrm{Sc}\Bigl[\frac{i h}{4\pi}\bigl(\tilde\Xi^{*}\partial_{t'}\tilde\Xi-(\partial_{t'}\tilde\Xi^{*})\tilde\Xi\bigr)-\frac{hc}{8\pi^{2}\nu_m}\sum_{\imath\in\{x,y,z\}}(\partial_{\imath}\tilde\Xi)^{*}(\partial_{\imath}\tilde\Xi)-V(\vec x)\,\tilde\Xi^{*}\tilde\Xi\Bigr],
$$

and in the constant setting the two spatial terms collapse into $-\tilde\Xi^{*}\tilde H_\Psi\tilde\Xi$ with $\tilde H_\Psi=h_t\,e_t+i\vec h_\Psi$. The antisymmetrised kinetic term is the point: $\partial_{t'}$ alone would give a complex density, and the half-difference of the two orderings is what makes the term Hermitian. That is the variational companion's first check, and it is what the exponent below inherits.

The integral is over one element and its conjugate, point by point. Write

$$
Z=\int\mathcal{D}\tilde\Xi\,\mathcal{D}\tilde\Xi^{*}\;\exp\Bigl(\frac{2\pi i}{h}S[\tilde\Xi,\tilde\Xi^{*}]\Bigr),
$$

with $\mathcal{D}\tilde\Xi\,\mathcal{D}\tilde\Xi^{*}$ the flat product over the eight real coordinates of the element at each point. The measure is flat in the coordinates and not in the word, which is the point the polar companion takes up; here it is the product of the eight real differentials at each point of spacetime.

The field is a commuting element, and here that costs nothing. The biquaternion $\tilde\Xi$ multiplies as an algebra element and its components commute as numbers, so the integral is a bosonic integral: no Grassmann variable, no Berezin rule, no sign from reordering. For the Dirac field the same fact is a limitation, because the standard Dirac field integral is fermionic and the commuting integral is a different object. For the Schrödinger field there is no such gap: the non-relativistic scalar field is a commuting field at the level of the single-particle theory, and the many-body statistics is imposed at second quantisation by the choice of the Fock space, not by the path integral. The distinction is recorded because the Dirac companion records the opposite, and the two articles should be read against one another.

The weight is a central phase of scale one. The integrand is $\exp(\frac{2\pi iS}{h})$ and nothing else, so the weight of one configuration carries no scale and no rotor: its word is $r=1$, $\theta_{\mathrm{pha}}=\frac{2\pi S}{h}$, $\tilde U_{\Psi,\mathrm b}=e_t$, $\tilde u_{\mathrm r}=\pm e_t$. The whole of the amplitude is in the sum over configurations and not in any one of them, and the polar companion makes that its first finding.

The convergence factor is the centre's. The integral is oscillatory, and it is defined by the usual device: $V\to V-i\epsilon$, or the equivalent rotation of the contour, which gives $i \frac{h}{2\pi}\partial_{t'}\to i \frac{h}{2\pi}\partial_{t'}+i\epsilon$ in the operator. The factor is central, real and small, and it is the only place where the integral's definition uses something outside the action. Every closed form below is stated with the prescription understood and dropped from the display.

## Why the Integral Is Not a Gaussian

**A Gaussian integral needs a symmetric bilinear, and this action is not one.** A Gaussian over a field pairs the field with itself, $\exp(\frac{i}{2\frac{h}{2\pi}}\tilde\Xi^{*}M\tilde\Xi)$, and its value is a determinant to the half power. The Schrödinger action pairs the field with itself once but carries one time derivative, so its quadratic form is

$$
S=\int dt'\,d^{3}x\;\tilde\Xi^{*}A\tilde\Xi,
\qquad
A=i \frac{h}{2\pi}\,\partial_{t'}-\hat H,
$$

with $\hat H=-\frac{hc}{8\pi^{2}\nu_m}\Delta_\Phi+V$ central. The operator $A$ is first order in the time derivative and second order in the space derivatives, and it is self-adjoint for the pairing $\mathrm{Sc}(\cdot^{*}\cdot)$ because the kinetic term was antisymmetrised. This is a first-order quadratic form, and the name for its integral is the first-order or Feynman-type integral, not the Gaussian.

Its value is the inverse operator, and that is the exact statement. Completing the square in the field at fixed source gives the saddle $\tilde\Xi_{\mathrm{cl}}=-GJ$ and

$$
\boxed{\;Z[J]=\det(A)^{-1}\exp\Bigl(-\frac{2\pi i}{h}\int dt'\,d^{3}x\;J^{*}G\,J\Bigr),\qquad G=A^{-1}=\bigl(i \frac{h}{2\pi}\partial_{t'}-\hat H+i\epsilon\bigr)^{-1},\;}
$$

with $J$ a complex source and the sign of the exponent fixed by the same $i\epsilon$ that defines $G$. The Gaussian's fluctuation factor is absent and its place is taken by the inverse operator: the integral does not produce $\det^{-1/2}$ times a kernel, it produces $\det^{-1}$ times the kernel itself.

The zero-dimensional case verifies the sign and the normalisation. Take one point, one real frequency $w>0$ and one source, and integrate $\exp[-\mathrm{Sc}(w\tilde\Xi^{*}\tilde\Xi+J^{*}\tilde\Xi+\tilde\Xi^{*}J)]$ over the two real coordinates of $\tilde\Xi$, which is the Euclidean rotation of the one-point integral above. The value is $\frac{\pi}{w}\exp(|J|^{2}/w)$, and a two-dimensional quadrature of the same integrand on a $1601^{2}$ grid reproduces it to a relative $8.0\times10^{-15}$. The exponent's sign, the determinant's power and the source's normalisation are all in that identity, and all three are checked.

The Euclidean rotation turns it into a Gaussian without changing the order. With $t'\to-i\tau$, $A\to \frac{h}{2\pi}\partial_\tau-\hat H$, which is positive for a confining $\hat H$, and the integral is a genuine Gaussian of a first-order operator, $\det(\frac{h}{2\pi}\partial_\tau-\hat H)^{-1}$. The Matsubara sum of the propagator is this determinant's logarithm, the free case being $\sum_{\omega_n}\ln(hf_{\mathrm{frq},n}+\vec p^{2}/2m)$ with no fermionic shift, because the field is bosonic. The rotation is a computation device and it does not make the action second order: the operator stays first order in the rotated time too.

## The Power of the Determinant Counts the Order in Time

**The exponent of the determinant is the number of time derivatives in the quadratic form, with the sign from the statistics.** The three theories of this corpus put the rule on display, and the comparison is worth one table.

| Theory | Order in time | Statistics | Determinant |
| --- | --- | --- | --- |
| Klein–Gordon | second | bosonic | $\det^{-1/2}$ |
| Schrödinger | first | bosonic | $\det^{-1}$ |
| Dirac | first | fermionic | $\det^{+1}$ |

The magnitude counts the derivatives and the sign counts the statistics. A quadratic form with two time derivatives is bilinear twice, and the Gaussian over it gives the half power; one time derivative gives the first power; and a fermionic integral gives the inverse power of the bosonic integral of the same order, $\det$ instead of $\det^{-1}$, because the Berezin integral's sign is the opposite of the Fresnel integral's. The Schrödinger field sits between the other two: half the Klein–Gordon power, and the bosonic sign.

The factor of two is the two real components. The Klein–Gordon half exponent is the statement that a complex field with two real components is counted twice, while the Schrödinger field's pair of real components is counted once because the first-order form already pairs them. This is the functional-integral shadow of the parent's remark that the Schrödinger field is the square root of the Klein–Gordon field, and it is the only place in the four articles of this set where that relation becomes a numerical coefficient.

The vacuum energies of the two theories differ by the factor of two between $\frac{h}{4\pi}2\,\mathrm{Sc}\ln$ and $\frac{h}{2\pi}\,2\,\mathrm{Sc}\ln$, and the Casimir-type sums inherit it. Nothing below needs the statement, and it is recorded because it is the cheapest test of the rule and the easiest to get wrong.

## The Measure

**The field measure is formal in four dimensions, and the article says so once.** The product of the flat differentials at each point of a continuum does not exist as a countably additive object; the determinants above are formal, the momentum integrals need their prescriptions, and no non-perturbative statement is made. This is the same gap as in the Klein–Gordon companion, and the algebra does not repair it: the algebra supplies the coordinates of the element, not the topology of the space of configurations.

What is well defined is the short-time product. Cut the interval into $N$ steps of length $\varepsilon_{\mathrm{stp}}$ in $r'_t$, insert a resolution of the identity at each intermediate time, and take $N\to\infty$: the resulting object is the single-particle kernel, a limit of finite-dimensional Fresnel integrals, and it converges in the standard sense. The field measure is the shadow of that construction, and where the two differ the kernel is the one that carries the meaning.

The measure is flat in the coordinates of the element and not in the word. The eight real coordinates of $\tilde\Xi$ carry the flat measure; the eight parameters of the polar word carry it with a Jacobian. That is the whole content of the polar companion's section on the measure, and it is why the chart has to be discussed separately at all.

## The Kernel and Its Centrality

**The single-particle kernel is the two-point function read in the position representation.** With $\hat H$ central the operator $A$ is central, its inverse is central, and the two-point function is a complex scalar times $e_t$:

$$
G_{\mathrm{prop}}(\vec r_f,r'_{t,f};\vec r_i,r'_{t,i})=\langle \vec r_f|\,\tilde Q(r'_{t,f}-r'_{t,i})\,|\vec r_i\rangle=K\,e_t,
\qquad
\tilde Q(r'_t)=\exp\Bigl(-\frac{2\pi i\tilde H_\Psi r'_t}{h c}\Bigr).
$$

The kernel is central because the Hamiltonian is, and the reason is structural. A central element commutes with everything, so its exponential does too, and a central operator has central matrix elements. The content for the module is immediate: left multiplication by a central element is scalar multiplication, so the integral propagates the state module's factor unchanged and acts on the scalar envelope alone. Whatever orientation the initial module carries, it arrives at the final time unchanged.

The general constant element is the exception that states the rule. For $\tilde H_\Psi=h_t\,e_t+i\vec h_\Psi$ with $\vec h_\Psi\neq0$ the evolution operator is not central: the polar companion reads it as

$$
\tilde Q(t')=\exp\Bigl(-i\frac{2\pi h_t t'}{h}\Bigr)\Bigl(\cos\theta\,e_t+\sin\theta\,\vec u_\Psi\Bigr),
\qquad
\theta=\frac{2\pi |\vec h_\Psi|t'}{h},
$$

a central phase times a real rotor. The kernel is then $K\,\tilde Q$ with $K$ the central scalar kernel: the rotor is position-independent and rides along, and the position integral is untouched. Centrality of the kernel is therefore exactly centrality of the Hamiltonian, no more and no less, and for the Dirac field neither holds.

The free kernel, exactly. For $\hat H=-\frac{hc}{8\pi^{2}\nu_m}\Delta_\Phi$ the kernel is the free propagator,

$$
\boxed{\;K_0(\vec r,r'_t)=\Bigl(\frac{2\pi\nu_m}{2\pi i\,r'_t}\Bigr)^{3/2}\exp\Bigl(\frac{i\,2\pi\nu_m|\vec r|^{2}}{2\,r'_t}\Bigr),\qquad \vec r=\vec r_f-\vec r_i,\;}
$$

with the one-dimensional case the square root of the same expression with one power of the prefactor. Its composition law is exact, and a Euclidean quadrature of the composition of two factors on a $400001$-point grid reproduces the single factor to a relative $2.3\times10^{-12}$. The Maslov phases are the phases of the square root of the central $i$: the prefactor is $(2\pi i\,r'_t)^{-3/2}$ and the root is taken in the centre, where $i$ has two branches and the choice of branch is the choice of the kernel's overall phase.

The oscillator kernel, exactly. For $\hat H=-\frac{hc}{8\pi^{2}\nu_m}\Delta_\Phi+\frac{m\omega^{2}}{2}|\vec r|^{2}$ the kernel is

$$
K_{\mathrm{osc}}=\Bigl(\frac{m\omega}{2\pi i \frac{h}{2\pi}\sin(\omega r'_t/c)}\Bigr)^{3/2}\exp\Bigl[\frac{im\omega}{2\frac{h}{2\pi}\sin(\omega r'_t/c)}\bigl((|\vec r_f|^{2}+|\vec r_i|^{2})\cos(\omega r'_t/c)-2\vec r_f\cdot\vec r_i\bigr)\Bigr],
$$

with caustic poles where $\omega r'_t/c=n\pi$. Its composition was verified to a relative $3.3\times10^{-11}$ in the Euclidean chart, its free limit falls back on $K_0$ as $\omega\to0$, and after the rotation $r'_t\to-i\tau$ it becomes the Mehler kernel. Both kernels are central, and both are closed forms of one construction: the short-time kernel's Fresnel integral, iterated.

The kernel reproduces the equation, and that is the equivalence of the two formulations. Expanding the free kernel at a step $\varepsilon_{\mathrm{stp}}$,

$$
\tilde\Xi(\vec r,r'_t+\varepsilon_{\mathrm{stp}})=\tilde\Xi-\frac{i\varepsilon_{\mathrm{stp}}}{h}V\tilde\Xi+\frac{i\,c\,\varepsilon_{\mathrm{stp}}}{4\pi\nu_m}\Delta_\Phi\tilde\Xi+O(\varepsilon_{\mathrm{stp}}^{2}),
$$

which is the parent's equation rearranged, with the module factor untouched on both sides. The path integral and the state-vector equation are the same statement for a central Hamiltonian, and the equivalence is a statement about the scalar envelope alone.

## The Semiclassical Expansion

**The saddle of the field integral is source-fixed and not boundary-fixed.** Varying the exponent in the field gives $A\tilde\Xi_{\mathrm{cl}}=-J$: the stationary field solves the equation with the source, on the whole of spacetime, and there is no pair of boundary data to impose. The Klein–Gordon companion's saddle is a boundary-value problem, and the difference is the order in time: a second-order equation needs two data, a first-order one needs one, and the source supplies it.

The single-particle saddle is the classical path. Reading the same integral in the position representation turns the source-fixed problem into a boundary-value one, and the stationary point of the action between two endpoints is the classical trajectory. Expanding about it leaves a quadratic fluctuation integral, and for a central Hamiltonian that integral is a Gaussian with the van Vleck determinant:

$$
K(\vec r_f,r'_{t,f};\vec r_i,r'_{t,i})\approx\Bigl(\frac{1}{2\pi i \frac{h}{2\pi}}\Bigr)^{3/2}\Bigl|\det\frac{\partial^{2}S_{\mathrm{cl}}}{\partial x_{i,\imath}\,\partial x_{f,l}}\Bigr|^{1/2}\exp\Bigl(\frac{2\pi iS_{\mathrm{cl}}}{h}\Bigr)=A_{\mathrm{wkb}}\exp\Bigl(\frac{2\pi iS_{\mathrm{cl}}}{h}\Bigr).
$$

The determinant is real and the prefactor is central, so the semiclassical kernel is central too. The action is a real scalar, the determinant is real, and $(2\pi i \frac{h}{2\pi})^{-3/2}$ is central; the choice of branch is the Maslov phase, and it changes by $\pi/2$ per caustic crossed in three dimensions. The free kernel is exact at all times, and the oscillator kernel is exact away from its poles, which is why the two exact cases are the test of the semiclassical form rather than an illustration of it.

The first-order structure survives the semiclassical limit. The determinant is the fluctuation of the field, of a first-order operator, and it enters the kernel's amplitude to the first power; the van Vleck form above is the position-space reading of that determinant, not a second object. The two statements agree because for a first-order operator $\det(A)^{-1}$ and the inverse's matrix elements carry the same information.

## What the Form Adds and What It Does Not Add

Adds, first, the centrality of the kernel as a theorem rather than a convenience. The kernel is $K e_t$ because the Hamiltonian is central, the integral acts on the state module as scalar multiplication, and the module factor is a spectator. That is a statement the standard formalism can only make by choosing a representation.

Adds, second, the identification of the determinant's power with the order in time. The $\det^{-1/2}$ of Klein–Gordon, the $\det^{-1}$ of Schrödinger and the $\det^{+1}$ of Dirac are one rule read three times, and the rule is a count of time derivatives plus a sign from the statistics.

Adds, third, the location of the convergence factor. The $i\epsilon$ is central, real and small, and it is the only object in the definition that is not in the action. In the algebra's terms the integral is defined by moving the contour in the centre, which is where the kernel's branch also lives.

**Does not add a value, a prediction or a spectrum.** The integral is the standard one, its free and oscillator values are the standard kernels, and the semiclassical form is van Vleck's. The framework supplies the letters, the centrality and the count of derivatives, and it supplies no number that the standard formalism does not.

The continuum field measure is formal, and the algebra does not change that. The defence is the short-time product, which is well defined and which is where every number in this article comes from.

## Open Questions

1. Can the field measure be built from the algebra's own structure? The element's eight real coordinates carry a flat measure, and the centre carries a two-dimensional one. Whether the zero-divisor cone of $\mathbb{B}_{\Phi}$, which is the light cone of the material sector, supports a distinguished measure for the integral is open. The Schrödinger equation has no light cone of its own, so the question enters here only through the relativistic parent.

2. Does the first-order determinant admit a biquaternionic regulator? The determinant of $i \frac{h}{2\pi}\partial_{t'}-\hat H$ is a formal object, and the algebra offers a natural cutoff in the finite number of coordinates of the element. Whether that number can be used as a regulator, rather than as a fact about each point, is not known.

3. What is the second-quantised statement? The integral here is over a commuting field with no many-body content. The Fock-space structure and the choice of statistics belong to a second quantisation that the corpus has not written for the Schrödinger field, and the Dirac companion's limitation is the same gap seen from the other side.

4. Is there an obstruction to a non-central source? The source is taken central, so the saddle and the two-point function are central. A non-central source would couple to the module, and whether the integral remains defined is open.

5. Empirical content. Nothing in this reformulation distinguishes it from scalar non-relativistic quantum field theory.

## Summary

The Schrödinger field's functional integral is the sum of $\exp(\frac{2\pi iS}{h})$ over the elements of $\mathbb{B}$, with the variational companion's first-order action. Because the action carries one time derivative the integral is not a Gaussian: its value is $\det(A)^{-1}\exp(-\frac{2\pi i}{h}\int J^{*}GJ)$ with $A=i \frac{h}{2\pi}\partial_{t'}-\hat H$ and $G=A^{-1}$, so the determinant enters to the first power and the kernel is the inverse operator itself. The power counts the time derivatives and the sign counts the statistics, which places Schrödinger's $\det^{-1}$ between Klein–Gordon's $\det^{-1/2}$ and Dirac's $\det^{+1}$.

The kernel is central whenever the Hamiltonian is, and only then: for the operator setting it is $K e_t$ and the integral acts on the state module as scalar multiplication; for a general constant element it is the central kernel times the parent's rotor. The free kernel is $K_0=(2\pi\nu_m/2\pi i r'_t)^{3/2}\exp(2\pi i\nu_m|\vec r|^{2}/2r'_t)$, exact, with its composition verified to $2.3\times10^{-12}$; the oscillator kernel is the standard closed form with caustics at $\omega r'_t/c=n\pi$, its composition verified to $3.3\times10^{-11}$. The semiclassical form is van Vleck's determinant times the phase of the classical action, central for the same reason as the exact kernel, with the Maslov phases read off the central square root of $i$.

The saddle of the field integral is source-fixed rather than boundary-fixed, which is the first-order structure seen in the variation, and the single-particle kernel recovers the parent's equation in the infinitesimal step. The measure is formal and the short-time product is the well-defined object. Nothing here predicts anything the standard formalism does not.

## Summary of Notation

| Symbol | Meaning |
| --- | --- |
| $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ | Biquaternion algebra |
| $e_t=1,\ \vec e_{\imath}^{2}=-e_t$ | Quaternion units |
| $i$ | Central scalar imaginary |
| $\mathbb{B}_{C},\ \mathbb{B}_{\Psi},\ \mathbb{B}_{\Phi}$ | Centre, Hermitian sector, anti-Hermitian sector |
| $\tilde\Xi$ | The Schrödinger field, one element of $\mathbb{B}$ |
| $n=\mathrm{Sc}(\tilde\Xi^{*}\tilde\Xi)$, $\rho=2n$ | Density, and the parent's normalisation |
| $S[\tilde\Xi,\tilde\Xi^{*}]$ | The first-order action; $\mathrm{Lag}$ per unit $r'_t$ |
| $A=i \frac{h}{2\pi}\partial_{t'}-\hat H$ | The first-order quadratic form's operator |
| $G=A^{-1}$ | The free two-point function; the propagator |
| $Z[J]=\det(A)^{-1}\exp(-\frac{2\pi i}{h}\int J^{*}GJ)$ | Generating functional |
| $K e_t$ | The position kernel; central when the Hamiltonian is |
| $K_0=(2\pi\nu_m/2\pi i r'_t)^{3/2}\exp(2\pi i\nu_m|\vec r|^{2}/2r'_t)$ | Free kernel |
| $K_{\mathrm{osc}}$ | Oscillator kernel; poles at $\omega r'_t/c=n\pi$ |
| $A_{\mathrm{wkb}}$ | Van Vleck amplitude, $|\det\partial^{2}S_{\mathrm{cl}}/\partial x_i\partial x_f|^{1/2}$ |
| $\det^{-1/2},\ \det^{-1},\ \det^{+1}$ | Klein–Gordon, Schrödinger, Dirac determinants |
| $i\epsilon$ | The central convergence factor |

## Further Reading

- *The Lagrangian and the Schrödinger Equation*, for the action integrated here and for its four reality checks.
- *The Path Integral and the Schrödinger Equation in Biquaternionic Polar Variables*, for the same integral read in the word.
- *The Path Integral and the Coupled Schrödinger Equation in Biquaternionic Form*, for the connection inside this integral.
- *The Path Integral and the Klein–Gordon Equation in Biquaternionic Form*, for the second-order integral whose determinant is the half power of this one.
- *The Free Particle and Wave Packets in Biquaternionic Form*, for the free propagator and its packet algebra.
- *The Unstable State and the Complex Energy Pole in Biquaternionic Form*, for the $i\epsilon$ and the pole's movement off the real axis.
- R. P. Feynman, "Space-Time Approach to Non-Relativistic Quantum Mechanics," *Reviews of Modern Physics* **20** (1948) 367–387, for the sum over paths.
- R. P. Feynman and A. R. Hibbs, *Quantum Mechanics and Path Integrals* (McGraw-Hill, 1965), for the short-time kernel and the oscillator.
- L. S. Schulman, *Techniques and Applications of Path Integration* (Wiley, 1981), for the measure and the first-order integrals.
- H. Kleinert, *Path Integrals in Quantum Mechanics, Statistics, Polymer Physics, and Financial Markets* (World Scientific, 2009), for the oscillator and the Mehler kernel.
- J. H. Van Vleck, "The Correspondence Principle in the Statistical Interpretation of Quantum Mechanics," *PNAS* **14** (1928) 178–188, for the fluctuation determinant.
- L. D. Faddeev and A. A. Slavnov, *Gauge Fields: An Introduction to Quantum Theory* (Benjamin, 1980), for the first-order functional integral and its determinant.
- M. Reed and B. Simon, *Methods of Modern Mathematical Physics I* (Academic Press, 1972), for the Trotter product.
- P. Lounesto, *Clifford Algebras and Spinors* (Cambridge, 2001), for the algebra and its conjugations.
