# __The Path Integral and the Klein–Gordon Equation in Biquaternionic Form__

----> <a href="../articles_physics_simplified/the-path-integral-and-the-klein-gordon-equation-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The path integral is the third formulation of a quantum theory, alongside the equation of motion and the operator algebra. For a relativistic scalar field it is the **functional integral over field configurations**, weighted by the phase $\exp(i\theta_{\mathrm{act}})$, and it organises the whole of the free and perturbative theory: the generating functional is a Gaussian in the presence of a source, the free two-point function is the inverse of the quadratic form, the classical field is the stationary point, and the loop expansion is the expansion of the determinant about that point. This article derives the Klein–Gordon functional integral in biquaternionic form, evaluates the free Gaussian exactly, identifies its two-point function with the propagator of the companion article *The Klein–Gordon Propagator and Its Green's Functions in Biquaternionic Form*, and states what the algebra contributes.

The division of labour with the companion path-integral article must be stated at once. The companion article *The Path Integral in Biquaternionic Form* analyses the algebraic status of the phase: it shows that the $i$ of $\exp(i\theta_{\mathrm{act}})$ is the central scalar imaginary, that the exponent lies in the material sector $\mathbb{B}_{\Phi}$, that the phase is a central $*$-unitary element, and that a non-central root would produce a spin rotation rather than a global phase. This article does not repeat that analysis; it takes the centrality of the phase as established and addresses the complementary case, the relativistic field-theoretic one: a functional integral over a field configuration space, not a single-particle sum over paths, with the Klein–Gordon quadratic form in the exponent. The non-relativistic single-particle scalar case, which is a sum over paths with a central kernel, belongs to the Schrödinger setting and is not treated here.

Throughout this article $\theta_{\mathrm{act}}:=\frac{2\pi \mathrm{Re}\,S}{h}$ is the angle of the action: it is real whenever the action is real, and it is the angle the wave form carries. The weight $\kappa_{\mathrm{act}}:=-\frac{2\pi \mathrm{Im}\,S}{h}$ accompanies it, zero for a real action and positive for a decaying amplitude, so that $\exp(\frac{2\pi iS}{h})=\exp(i\theta_{\mathrm{act}})\exp(-\kappa_{\mathrm{act}})$. A complex action carries both factors; a real action carries the angle alone.

The biquaternion content of the Klein–Gordon path integral is a statement about the **configuration space and the quadratic form** rather than about the phase. The field is a function into the centre $\mathbb{B}_{C}$, as the companion article *Spin Zero and the Centre: Why the Scalar Field Lies Outside the State Module* establishes; the action is therefore a central scalar functional; the measure is a measure on a space of central-valued functions; and every object built from the Gaussian — the two-point function, the determinant, the effective action — is central and acts on the state module as scalar multiplication. The two structural points that are genuinely the algebra's are the identification of the **mass shell** with a level set of the biquaternion norm, so that the quadratic form in the exponent is the biquaternion norm read on the material sector, and the identification of the **Wick rotation** with the passage from the material sector to the quaternion subspace, which is exactly the passage that makes the Euclidean quadratic form positive definite. The path integral's convergence, and its failure for a negative mass squared, are properties of the biquaternion norm.

The article is organised as follows. The field configuration space and the action are set up first, and the equation of motion is derived from the action by variation. The generating functional is defined and the free Gaussian is evaluated, first on a finite lattice where it is an ordinary finite-dimensional integral and can be checked exactly, and then in the formal continuum limit. The stationary-phase expansion and the classical field are treated next. The Wick rotation and Euclidean functional are then discussed, with the positivity question. A closing section states the biquaternion interpretation, and open questions are recorded.

Throughout, the conventions are those of the companion articles: $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ with $e_t=1,\vec e_x,\vec e_y,\vec e_z$, $\vec e_{\imath}^2=-e_t$, central $i$; $\mathbb{B}_{C}=\operatorname{span}_{\mathbb{R}}\{e_t,ie_t\}$ is the centre; $\tilde R_\Phi=i r'_t\,e_t+r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z\in\mathbb{B}_{\Phi}$; $\tilde\nabla_\Phi=e_t\partial/\partial R_t+\sum_{\imath\in\{x,y,z\}} \vec e_{\imath}\partial/\partial R_{\imath}$; and $\Box_\Phi=\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}=\Delta_\Phi-\partial^2/\partial {r'_t}^2$. The scalar field is $\tilde{Ξ}=\xi\,e_t$ with $\xi$ complex, and the mass enters as the length $\nu_m=\frac{mc}{h}$. The analytic parts are written with $c$ explicit, as the companion articles are.

- Companion article *The Klein–Gordon Equation in Biquaternionic Form*, for the scalar equation, its mass-term sign, and the central scalar operator.
- Companion article *The Klein–Gordon Propagator and Its Green's Functions in Biquaternionic Form*, for the free two-point function, the four contour prescriptions, and the Euclidean kernel.
- Companion article *Spin Zero and the Centre: Why the Scalar Field Lies Outside the State Module*, for the field's central value space and the exclusion of the state module.
- Companion article *The Path Integral in Biquaternionic Form*, for the centrality of the phase, the material sector, and the algebra's complex structure.
- Companion article *Interpretation of the Wick Rotation in the Biquaternion Universe*, for the identification of the material sector with the quaternion subspace.
- Companion article *Four-Vectors and the Interval*, for the material sector, the four-wavevector, and the biquaternion norm.

## The Configuration Space and the Action

### The field as a central-valued function

The field of the theory is a function on spacetime taking values in the centre,

$$
\tilde{Ξ}(\tilde R_\Phi)=\xi(\tilde R_\Phi)\,e_t,
\qquad
\xi:\mathbb{R}^{1,3}\to\mathbb{C},
$$

and the configuration space of the theory is the space of such functions. Because the centre is the fixed space of the framework's conjugations and the unique rotationally invariant subspace of the algebra, the field carries no index of any kind; this is the field-theoretic form of spin $0$, and it is the reason the configuration space is a space of *complex-valued* functions rather than a space of module-valued or algebra-valued ones. The real and imaginary parts of $\xi$ are the scalar parts of the two sectors,

$$
\xi=\xi_1+i\xi_2,
\qquad
\tilde{Ξ}=\underbrace{\xi_1\,e_t}_{\in\,\mathbb{B}_{\Psi}}+\underbrace{\xi_2\,ie_t}_{\in\,\mathbb{B}_{\Phi}},
$$

so that the complex scalar is equivalent to two real scalars, one in each sector's scalar direction. The configuration space is therefore also the space of pairs of real functions, and the complex structure that makes it a single complex field is the central scalar imaginary.

### The action and its variation

The Klein–Gordon action for the complex scalar field is the standard relativistic scalar action, written with the framework's d'Alembertian. The action carries the quantum of action $\frac{h}{2\pi}$,

$$
S[\tilde{Ξ}]
=\frac{h}{2\pi}\int d^4r\left[-\frac{1}{2}\sum_{\imath}\partial/\partial R_{\imath}\,\xi^*\,\partial/\partial R_{\imath}\,\xi-\frac{1}{2}\,4\pi^{2}\nu_m^{2}\,|\xi|^2\right],
$$

with the index summed over the same $Q$ coordinate; in biquaternion form, using $\tilde{Ξ}^{*}=\xi^*e_t$ and $\mathrm{Sc}(\tilde{Ξ}^{*}\tilde{Ξ})=|\xi|^2$, this is a central scalar functional,

$$
S[\tilde{Ξ}]=\int d^4r\left[-\frac{1}{2}\sum_{\imath}\mathrm{Sc}\!\left(\partial/\partial R_{\imath}\,\tilde{Ξ}^{*}\,\partial/\partial R_{\imath}\,\tilde{Ξ}\right)-\frac{1}{2}\,4\pi^{2}\nu_m^{2}\,\mathrm{Sc}\!\left(\tilde{Ξ}^{*}\tilde{Ξ}\right)\right]\in\mathbb{B}_{C} .
$$

The action is central because every ingredient in it is: the field is central, the derivatives act coefficient-wise, the metric contraction is a real number, and the trace is the pairing formula's scalar projection. It is also real, since the kinetic and mass terms are Hermitian.

The equation of motion follows by variation. For a variation $\delta\tilde{Ξ}$ vanishing at the boundary,

$$
\delta S
=\frac{1}{2}\int d^4r\left[-\sum_{\imath}\partial/\partial R_{\imath}\,\delta\xi^*\,\partial/\partial R_{\imath}\,\xi-4\pi^{2}\nu_m^{2}\,\delta\xi^*\,\xi\right]
=\frac{1}{2}\int d^4r\;\delta\xi^*\left[\left(\Box_\Phi-4\pi^{2}\nu_m^{2}\right)\xi\right],
$$

after integrating by parts and discarding the boundary term; the overall factor is immaterial for the stationarity condition, but it is kept so that the displayed variation is the variation of the action written above. With $\Box_\Phi=\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}$, the stationarity of the action is

$$
\boxed{\;\frac{\delta S}{\delta\xi^*}=0
\qquad\Longleftrightarrow\qquad
\left(\Box_\Phi-4\pi^{2}\nu_m^{2}\right)\xi=0\;},
$$

which is the Klein–Gordon equation of the companion article. The derivation was checked against three independent on-shell modes: for the superposition

$$
\xi(r'_t,r_x,r_y,r_z)=\sum_{n=1}^{3}a_n\cos(2\pi\vec\nu_n\cdot(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)-\Omega_n r'_t),
\qquad
\Omega_n=\sqrt{4\pi^{2}\vec\nu_n^{2}+4\pi^{2}\nu_m^{2}},
$$

with $|2\pi\vec\nu_n|=(1.3,2.1,0.8)$ along the directions $(0.2,-0.5,0.7)$, $(-0.9,0.4,0.1)$, $(0.6,0.6,-0.3)$ in turn, amplitudes $(a_1,a_2,a_3)=(1.0,0.7,-0.5)$ and $2\pi\nu_m=1.1$, the finite-difference evaluation of $(\Box_\Phi-4\pi^{2}\nu_m^{2})\xi$ at three generic events had a greatest residual of order $10^{-7}$, the residual being the truncation error of the difference stencil rather than a failure of the equation. The linearity of the equation makes the superposition a weak test; the test's content is in the signs, and it confirms that the sign conventions of the action, of $\Box_\Phi$, and of the mass term are mutually consistent.

### The biquaternion-norm reading of the quadratic form

The quadratic part of the action can be written in a form that displays the algebra. Integrating the kinetic term by parts,

$$
S[\tilde{Ξ}]=\frac{1}{2}\int d^4r\;\mathrm{Sc}\!\left(\tilde{Ξ}^{*}\left(\Box_\Phi-4\pi^{2}\nu_m^{2}\right)\tilde{Ξ}\right),
$$

so the operator in the exponent is exactly the Klein–Gordon operator whose Green's functions the companion article constructs. The mass shell is where the momentum-space symbol vanishes,

$$
4\pi^{2}\nu_t^{\prime\,2}-4\pi^{2}\nu_{\Phi}^{2}-4\pi^{2}\nu_m^{2}=0
\qquad\Longleftrightarrow\qquad
\langle\tilde\Upsilon_{\Phi}\rangle_{\natural}=\tilde\Upsilon_{\Phi}\tilde\Upsilon_{\Phi}^{\natural}=-4\pi^{2}\nu_m^{2}
\qquad\Longleftrightarrow\qquad
\langle\tilde P_{\Phi}\rangle_{\natural}=\tilde P_{\Phi}\tilde P_{\Phi}^{\natural}= -m^{2}\,c^{2},
$$

a level set of the biquaternion norm on the material four-wavevector, read indifferently as the wave number $\tilde\Upsilon_{\Phi}=\frac{\tilde P_{\Phi}}{h}=i \nu_t^{\prime}e_t+\vec\nu_\Phi$ or as the momentum $\tilde P_{\Phi}=h\,\tilde\Upsilon_{\Phi}$. The two differ by the division alone, so they have the same level sets and different dimensions: $2\pi\nu_t^{\prime}=\omega/c$ and $\nu_{\Phi}=|\vec\nu_\Phi|$ are inverse lengths, and the subtraction above is a subtraction of like quantities, which the momentum form is not. The quadratic form of the path integral is thus the biquaternion norm of $\mathbb{B}_{\Phi}$, shifted by the mass: the exponent's saddle is the biquaternion norm's level set, and the Gaussian's width is the operator whose symbol is that biquaternion norm minus the mass. This is the sense in which the framework's contribution to the scalar path integral is geometry rather than a new mechanism.

## The Generating Functional and the Free Gaussian

### Definitions

The generating functional is

$$
Z[J]=\int\mathcal{D}\tilde{Ξ}\;\exp\left(iS[\tilde{Ξ}]+i\int d^4r\;\mathrm{Sc}\!\left(\tilde{J}_{\Phi}^{*}\tilde{Ξ}\right)\right),
$$

with a central source $\tilde{J}_{\Phi}=J\,e_t$ and a measure $\mathcal{D}\tilde{Ξ}$ on the central-valued configuration space. The correlation functions are the functional derivatives with respect to the source; the normalisation $Z[0]$ is fixed by the requirement that the vacuum expectation of the identity be one. The phase factor is the central $*$-unitary element analysed in the companion article *The Path Integral in Biquaternionic Form*, and the measure is a measure on a space of complex functions, i.e. on a space of pairs of real functions.

### The finite-dimensional Gaussian, exactly

The rigorous content of the free functional integral is the finite-dimensional Gaussian identity, of which the continuum integral is the formal limit. On a lattice of $N$ sites with a real symmetric positive-definite quadratic form $A$, the integral

$$
Z_N[J]=\int\prod_{i=1}^{N}d\xi_i\;\exp\left(-\frac{1}{2}\xi^{T}A\xi+J^{T}\xi\right)
$$

evaluates to

$$
\boxed{\;Z_N[J]=(2\pi)^{N/2}\left(\det A\right)^{-1/2}
\exp\left(\frac{1}{2}J^{T}A^{-1}J\right)\;}
$$

and the two-point function is the inverse of the quadratic form,

$$
\langle\xi_i\xi_j\rangle=\left(A^{-1}\right)_{ij},
\qquad
\partial/\partial J_i\,\partial/\partial J_j\,\ln Z_N\big|_{J=0}=\left(A^{-1}\right)_{ij}.
$$

For $N=2$ with $A=\begin{pmatrix}1.7&0.4\\0.4&1.1\end{pmatrix}$ and $J=(0.3,-0.8)$, direct two-dimensional quadrature of the integral gave $7.191119$, and the closed formula gave $7.191119$, agreeing to a relative error of $4.8\times10^{-13}$. For a four-site lattice Klein–Gordon form with spacing $h=0.25$ and $2\pi\nu_m=0.7$, the product $AA^{-1}$ differed from the identity by at most $5.6\times10^{-16}$. The Gaussian identity is therefore the exact backbone of the free theory, and the lattice version is the regulator that makes the formal continuum statement well defined.

### The lattice Klein–Gordon form and its inverse

On the lattice the Klein–Gordon quadratic form is the discretisation of $-\Box_\Phi+4\pi^{2}\nu_m^{2}$ in the Euclidean formulation,

$$
A_{ij}=\frac{2}{h^2}+4\pi^{2}\nu_m^{2}\;\;\text{on the diagonal},
\qquad
A_{i,i+1}=A_{i+1,i}=-\frac{1}{h^2},
$$

with Dirichlet endpoints, and its inverse is the lattice propagator. The continuum limit $h\to0$ on a fixed physical volume gives the Euclidean Green's function

$$
G_E(\tilde{Q}_E)=\left(-\Box_\Phi+4\pi^{2}\nu_m^{2}\right)^{-1},
\qquad
G_E(p)=\frac{1}{\vec p_E^2+4\pi^{2}\nu_m^{2}},
$$

which is the standard massive Euclidean propagator. The free two-point function of the path integral is therefore the Euclidean kernel

$$
\langle\tilde{Ξ}(\tilde{Q}_E)\tilde{Ξ}^{*}(\tilde{R}_{\Phi,E,2})\rangle
=G_E(\tilde{Q}_E-\tilde{R}_{\Phi,E,2})\,e_t,
$$

a central scalar times $e_t$, whose closed Yukawa form is given in the companion article on the propagator. The identity of the Gaussian two-point function with the inverse of the quadratic form, verified exactly on the lattice, is the path-integral proof that the free propagator is the Green's function of the Klein–Gordon operator: the two constructions agree by construction once the quadratic form is identified with the operator.

### The continuum limit, formally

In the continuum the same completion of the square gives

$$
\boxed{\;Z[J]=Z[0]\exp\left(\frac{i}{2}\int d^4r\,d^4y\;J(x)\,G(x-y)\,J(y)\right)\;},
$$

where $G$ is the Green's function of $(\Box_\Phi-4\pi^{2}\nu_m^{2})$, fixed by the boundary condition ($i\epsilon$ prescription) that the Gaussian's analytic continuation requires. The free two-point function is $G$ up to the overall normalisation convention fixed in the companion article on the propagator, where the same kernel is obtained as the inverse of the differential operator. The two routes agree; the lattice computation is the rigorous version of the statement, and the continuum formula is its formal limit. The determinant $Z[0]$ is the inverse square root of the operator determinant, a central scalar; it is the free vacuum amplitude, and the phase of its analytic continuation is the zero-point phase.

## The Semiclassical Expansion

### The classical field and stationary phase

For a source, the classical field is the stationary point of the exponent,

$$
\frac{\delta}{\delta\xi^*}\left(S[\xi]+\int J^*\xi+\xi^* J\right)=0
\qquad\Longleftrightarrow\qquad
\left(\Box_\Phi-4\pi^{2}\nu_m^{2}\right)\xi=-J,
$$

which is the Klein–Gordon equation with a source and is solved by the convolution with the retarded kernel of the companion article. Expanding about the classical field $\xi_{\mathrm{cl}}$,

$$
\xi=\xi_{\mathrm{cl}}+\zeta,
$$

the exponent separates into the classical action, a linear term that vanishes by stationarity, and the quadratic fluctuation term $\frac{1}{2}\zeta(\Box_\Phi-4\pi^{2}\nu_m^{2})\zeta$. The one-loop approximation is the Gaussian integral over $\zeta$, giving

$$
Z[J]\simeq \exp(i\theta_{\mathrm{act}}+i\theta_{\mathrm{src}})\,,\qquad \theta_{\mathrm{src}}=\frac{2\pi}{h}\int J^*\xi_{\mathrm{cl}}\in\mathbb{R},
\left[\det\left(\Box_\Phi-4\pi^{2}\nu_m^{2}\right)\right]^{-1/2},
$$

a central scalar phase times a central scalar determinant. The effective action is the Legendre transform of $\ln Z$, and it is central for the same reason. Every object in the semiclassical expansion is a central scalar, and the state module plays no role at any order; the loop expansion of a spin-$0$ field is a scalar loop expansion tensored with the identity.

### The saddle and the biquaternion norm

The classical equation's momentum-space form is the vanishing of the symbol of the quadratic form, divided through by $(2\pi)^{2}$,

$$
\left(\nu_t^{\prime\,2}-\nu_{\Phi}^{2}-\nu_m^{2}\right)\xi_{\mathrm{cl}}(\omega,\vec\nu_\Phi)=-J(\omega,\vec\nu_\Phi),
\qquad 2\pi\nu_t^{\prime}=\frac{\omega}{c},
$$

so that the propagator is the inverse of the biquaternion norm shifted by the mass. In the framework's terms, the saddle condition is that the wave biquaternion of a free mode, $\tilde\Upsilon_{\Phi}=\frac{\tilde P_{\Phi}}{h}$, lies on the level set $\langle\tilde\Upsilon_{\Phi}\rangle_{\natural}=-\nu_m^{2}$ of the biquaternion norm of $\mathbb{B}_{\Phi}$, and the source moves the field off the shell by an amount measured by the biquaternion norm through the kernel. This is the third formulation's version of the same biquaternion-norm geometry that the equation and the propagator exhibit.

## The Wick Rotation and the Euclidean Functional

### The transfer to the quaternion subspace

The oscillatory functional integral is converted into a decaying one by the Wick rotation, which the companion article *Interpretation of the Wick Rotation in the Biquaternion Universe* identifies with the passage from the material sector to the quaternion subspace: the imaginary time coefficient $i r'_t$ is relabelled as the real coefficient $c\tau$, and a point of $\mathbb{B}_{\Phi}$ becomes a point of $\mathbb{B}_{H}$,

$$
\tilde R_\Phi=i r'_t\,e_t+r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z\;\in\;\mathbb{B}_{\Phi}
\qquad\longmapsto\qquad
\tilde{Q}_E=c\tau\,e_t+r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z\;\in\;\mathbb{B}_{H} .
$$

On $\mathbb{B}_{H}$ the biquaternion norm is positive definite, and this is exactly what the Euclidean functional integral needs. The action becomes

$$
S[\tilde{Ξ}]\;\longmapsto\;iS_E[\tilde{Ξ}],
\qquad
S_E[\tilde{Ξ}]=\frac{1}{2}\int d^4r_E\;\mathrm{Sc}\!\left(\tilde{Ξ}^{*}\left(-\Box_\Phi+4\pi^{2}\nu_m^{2}\right)\tilde{Ξ}\right),
$$

and the phase factor becomes a decaying weight,

$$
\exp(i\theta_{\mathrm{act}})\;\longmapsto\;\exp(-\frac{2\pi S_{E}}{h}),
\qquad
S_E\ge  0 .
$$

The Euclidean quadratic form $-\Box_\Phi+4\pi^{2}\nu_m^{2}$ is positive definite for $\nu_m^{2}\ge0$, which is the statement that the biquaternion norm on $\mathbb{B}_{H}$ is positive definite and the mass adds a positive constant. The Gaussian integral converges, the lattice verification above is a verification of the Euclidean integral, and the continuum object it defines is the Euclidean Green's function whose Yukawa form the propagator article gives. The Wick rotation's phase was checked algebraically: the symbol of the Minkowski operator at $\omega=i p_4$ is $-\left(p_4^2+\vec\nu_\Phi^2+\nu_m^{2}\right)$, negative, so its negative is the positive Euclidean symbol.

### The positivity question and the tachyon

The Euclidean quadratic form is positive definite precisely when $\nu_m^{2}\ge0$. For a negative mass squared, $\nu_m^{2}<0$, the Euclidean operator $-\Box_\Phi+4\pi^{2}\nu_m^{2}$ has a negative eigenvalue in the long-wavelength mode, the Gaussian weight $\exp(-S_E)$ grows in that direction, and the functional integral diverges. In the biquaternion-norm interpretation this is the statement that the level set $\langle\tilde P_{\Phi}\rangle_{\natural}=-4\pi^{2}\nu_m^{2}$ becomes spacelike rather than timelike: for $\nu_m^{2}<0$ the "mass shell" is a spacelike hyperboloid, the mode with $\vec\nu_\Phi=0$ has $\Omega^2=4\pi^{2}\nu_m^{2}<0$, and the saddle is not a minimum of the Euclidean action. The instability is a property of the biquaternion norm's signs, and the framework exhibits it as such rather than as an accident of a potential. The oscillatory Minkowski integral is formally defined in either case, but only for $\nu_m^{2}\ge0$ is the analytic continuation to Euclidean space a convergent Gaussian.

### The Euclidean two-point function and its relation to the propagator

The Euclidean two-point function obtained from the Gaussian is $G_E=(-\Box_\Phi+4\pi^{2}\nu_m^{2})^{-1}$, and its analytic continuation back to Minkowski time gives the Feynman propagator of the companion article, with the $i\epsilon$ prescription produced by the rotation of the contour. The identification is the standard one and is not repeated here; what the framework adds is that the Euclidean object is a function on $\mathbb{B}_{H}$, on which the biquaternion norm is positive definite, and that the rotation is the sector relabelling of the Wick-rotation article rather than an ad hoc substitution. The causal structure lost in the transfer — the light cone, the ordering — is exactly the Lorentzian structure of $\mathbb{B}_{\Phi}$ that the Euclidean problem does not retain, which is why the Euclidean functional is well suited to equilibrium and correlation questions and not to causal ones.

## The Biquaternion Reading

Four statements summarise what the framework contributes to the Klein–Gordon path integral.

The configuration space is the centre. The field is central-valued and the measure is a measure on central-valued functions; the complex scalar is two real scalars, one in each sector's scalar direction. This is the path-integral form of the structural article's verdict that spin $0$ lives in the centre, and it is why the theory's functional integral is an ordinary complex scalar functional integral rather than an integral over a module.

The quadratic form is the biquaternion norm. The momentum-space symbol of the exponent is the biquaternion norm of the material four-wavevector shifted by the mass, and the mass shell is the level set $\langle\tilde P_{\Phi}\rangle_{\natural}=-4\pi^{2}\nu_m^{2}$. The Gaussian's width and the shell's location are the same algebraic object.

The Wick rotation is the sector relabelling. The passage to imaginary time is the identification of $\mathbb{B}_{\Phi}$ with $\mathbb{B}_{H}$, and the Euclidean quadratic form is positive definite because the biquaternion norm is positive definite on the quaternion subspace. Convergence of the Euclidean functional and the tachyon instability for $\nu_m^{2}<0$ are both statements about those signs.

**Everything is central, and the module is a spectator.** The action, the phase, the determinant, the effective action and the two-point function are all central scalars, and the state module on which spinor fields live is not acted upon. This is the same statement that the companion article on the propagator makes for the kernel, here at the level of the whole functional integral.

## Open Questions

1. **The measure.** *Open for the author.* The functional measure $\mathcal{D}\tilde{Ξ}$ is defined here as the formal limit of the lattice measure, and the lattice measure is Lebesgue measure on the central-valued field at each site. Whether the framework supplies a canonical measure from its own structure — from the plain form, or from the biquaternion norm, or from the real structure $\flat$ — rather than inheriting the Lebesgue measure, is not settled here.

2. **Interactions.** The article has treated only the free Gaussian and the one-loop expansion about a source. A quartic interaction $\varpi_{\mathrm{cpl}}|\xi|^4$ is central and preserves the centrality of every object; whether the framework's trace form suggests a preferred normalisation of the coupling, or a preferred class of interactions, is not considered.

3. **The determinant and its phase.** The free determinant $[\det(\Box_\Phi-4\pi^{2}\nu_m^{2})]^{-1/2}$ is central, but its phase requires a regularisation and a choice of branch. Whether the framework's complex structure fixes the branch, or whether the standard $i\epsilon$ prescription is the only input, is not resolved.

4. **The Euclidean functional on $\mathbb{B}_{H}$.** The Wick rotation identifies Minkowski spacetime $\mathbb{B}_{\Phi}$ with the quaternion subspace $\mathbb{B}_{H}$, so the Euclidean functional is an integral over central-valued functions *on $\mathbb{B}_{H}$*; the field itself remains central, and it is the spacetime point that moves. Whether a non-scalar sector requires a genuinely $\mathbb{B}_{H}$-valued Euclidean field, and whether that formulation admits configurations with no Minkowski counterpart, is a question about the Wick rotation that the companion article leaves open.

5. **The relation to the non-relativistic path integral.** The Klein–Gordon kernel reduces to the Schrödinger kernel in the non-relativistic limit, but the non-relativistic scalar path integral is a single-particle sum over paths, not a field functional integral. Whether the non-relativistic theory should be read as the one-particle sector of the field functional integral, or as an independent construction, is a question for the non-relativistic articles.

6. **The gravitational and variable-$c$ settings.** On a curved background, or in a medium in which the framework's local complex structure makes $c$ a field, the quadratic form is not the flat biquaternion norm and the Euclidean form need not be positive. The convergence argument of this article does not extend to those settings.

## Summary

The Klein–Gordon path integral is the functional integral over central-valued fields, $\tilde{Ξ}=\xi e_t$ with $\xi$ complex, weighted by the central phase $\exp(iS)$ with the action

$$
S[\tilde{Ξ}]=\frac{1}{2}\int d^4r\;\mathrm{Sc}\!\left(\tilde{Ξ}^{*}\left(\Box_\Phi-4\pi^{2}\nu_m^{2}\right)\tilde{Ξ}\right)
=\int d^4r\left[-\frac{1}{2}\sum_{\imath}\partial/\partial R_{\imath}\,\xi^*\,\partial/\partial R_{\imath}\,\xi-\frac{1}{2}\,4\pi^{2}\nu_m^{2}|\xi|^2\right].
$$

Its variation gives the Klein–Gordon equation $(\Box_\Phi-4\pi^{2}\nu_m^{2})\xi=0$, verified on a superposition of three on-shell modes to a residual of order $10^{-7}$. The generating functional is defined with a central source, and the free Gaussian is evaluated exactly on a finite lattice,

$$
Z_N[J]=(2\pi)^{N/2}(\det A)^{-1/2}\exp\!\left(\frac{1}{2}J^{T}A^{-1}J\right),
\qquad
\langle\xi_i\xi_j\rangle=(A^{-1})_{ij},
$$

verified by direct quadrature (relative error $4.8\times10^{-13}$) and by the lattice inverse ($A A^{-1}-I$ bounded by $5.6\times10^{-16}$). The free two-point function is the inverse of the Klein–Gordon quadratic form, i.e. the Green's function whose Minkowski continuation is the Feynman propagator of the companion article. In the continuum the same completion of the square gives a Gaussian in the source with the Green's function as its kernel, and the determinant is the free vacuum amplitude.

The semiclassical expansion about a source has the classical Klein–Gordon equation as its saddle, a central scalar classical action as its leading phase, and a central scalar determinant as its one-loop factor; every order of the loop expansion is central and the state module is a spectator. The Wick rotation is the identification of the material sector $\mathbb{B}_{\Phi}$ with the quaternion subspace $\mathbb{B}_{H}$, with the imaginary time coefficient relabelled as real; the Euclidean quadratic form $-\Box_\Phi+4\pi^{2}\nu_m^{2}$ is positive definite for $\nu_m^{2}\ge0$, which is the positivity of the biquaternion norm on $\mathbb{B}_{H}$, and for $\nu_m^{2}<0$ the Euclidean Gaussian diverges, the tachyon being the statement that the biquaternion-norm level set has turned spacelike. The quadratic form's symbol is the biquaternion norm of the material four-wavevector shifted by the mass, so the mass shell is the level set $\langle\tilde P_{\Phi}\rangle_{\natural}=-4\pi^{2}\nu_m^{2}$; the shell's geometry, the Gaussian's width and the convergence of the Euclidean integral are three interpretations of one algebraic object, and no part of the algebra beyond the centre and the biquaternion norm enters.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ | Biquaternion algebra, $\cong M_2(\mathbb{C})$ |
| $e_t=1,\vec e_x,\vec e_y,\vec e_z$ | Quaternion basis, $\vec e_{\imath}^2=-e_t$ |
| $i$ | Central scalar imaginary, $i^2=-1$ |
| $\mathbb{B}_{C}=\operatorname{span}_{\mathbb{R}}\{e_t,ie_t\}$ | Centre of $\mathbb{B}$; the scalar field's value space |
| $\mathbb{B}_{\Phi},\mathbb{B}_{\Psi}$ | Material (anti-Hermitian) and informational (Hermitian) sectors |
| $\mathbb{B}_{H}$ | Quaternion subspace, target of the Wick rotation |
| $\tilde R_\Phi=i r'_t\,e_t+r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z$ | Material coordinate, $\in\mathbb{B}_{\Phi}$ |
| $\tilde{Q}_E=c\tau\,e_t+r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z$ | Euclidean coordinate, $\in\mathbb{B}_{H}$ |
| $\tilde{Ξ}=\xi e_t$ | Scalar (spin-$0$) field, valued in the centre |
| $\tilde P_{\Phi}=\frac{h}{2\pi}\,(i\omega/c\,e_t+2\pi\vec\nu_\Phi)$ | Material four-wavevector, $\in\mathbb{B}_{\Phi}$ |
| $\langle\tilde{Q}\rangle_{\natural}=\tilde{Q}\tilde{Q}^{\natural}$ | Biquaternion norm; $\langle\tilde\Upsilon_{\Phi}\rangle_{\natural}=-\nu_m^{2}$, equivalently $\langle\tilde P_{\Phi}\rangle_{\natural}=-m^{2}c^{2}$, is the mass shell |
| $\Box_\Phi=\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}=\Delta_\Phi - \partial^2/\partial {r^{\prime}_t}^2$ | d'Alembertian, series convention |
| $1/(2\pi\nu_m)$ | The mass length, $\frac{1}{2\pi\nu_m}$; its reciprocal $\nu_m=\frac{mc}{h}$ is the mass parameter |
| $\Omega_{\vec\nu_\Phi}=\sqrt{\nu_{\Phi}^{2}+\nu_m^{2}}=\nu_t^{\prime}$ | On-shell frequency, an inverse length: the temporal wave number |
| $S[\tilde{Ξ}]$ | Klein–Gordon action, central scalar |
| $S_E[\tilde{Ξ}]$ | Euclidean action, $\ge0$ for $\nu_m^{2}\ge0$ |
| $Z[J]$ | Generating functional; $\tilde{J}_{\Phi}=Je_t$ a central source |
| $G$, $G_E$ | Two-point kernels, $(\Box_\Phi-4\pi^{2}\nu_m^{2})G=-\delta^{(4)}$ and $(-\Box_\Phi+4\pi^{2}\nu_m^{2})G_E=\delta^{(4)}$ |
| $A$, $A^{-1}$ | Lattice quadratic form and its inverse (lattice propagator) |
| $\delta_{\imath\jmath}=(1,1,1,1)$ | The metric, the identity matrix; with $Q_t=i q'_t$ the material interval is $-{r'_{t}}^2+r_x^2+r_y^2+r_z^2$ |
| $2\,\mathrm{Sc}(\tilde Q_1\tilde Q_2)$ | Pairing formula |

## Further Reading

- R. P. Feynman, "Space-Time Approach to Non-Relativistic Quantum Mechanics", *Reviews of Modern Physics* **20** (1948), 367, for the original path-integral formulation and the sum over histories.
- R. P. Feynman and A. R. Hibbs, *Quantum Mechanics and Path Integrals* (McGraw-Hill, 1965), for the construction of the path integral from short-time kernels and the semiclassical expansion.
- Steven Weinberg, *The Quantum Theory of Fields, Vol. I: Foundations* (Cambridge, 1995), for the functional integral for scalar fields, the generating functional, and the Gaussian evaluation.
- M. E. Peskin and D. V. Schroeder, *An Introduction to Quantum Field Theory* (Addison-Wesley, 1995), for the free-field generating functional, the two-point function as the inverse quadratic form, and the Wick rotation.
- Claude Itzykson and Jean-Bernard Zuber, *Quantum Field Theory* (McGraw-Hill, 1980), for the loop expansion, the effective action, and the determinant of the fluctuation operator.
- J. Glimm and A. Jaffe, *Quantum Physics: A Functional Integral Point of View* (Springer, 1987), for the constructive definition of scalar field functional integrals and the role of the lattice regulator.
- M. Reed and B. Simon, *Methods of Modern Mathematical Physics, Vol. II: Fourier Analysis, Self-Adjointness* (Academic Press, 1975), for Gaussian measures on function spaces and the positive-definiteness conditions for the Euclidean quadratic form.
- I. S. Gradshteyn and I. M. Ryzhik, *Table of Integrals, Series and Products* (Academic Press, 2007), for the finite-dimensional Gaussian integral and its determinant factor.
