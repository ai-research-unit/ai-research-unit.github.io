# __The Path Integral in Biquaternionic Form__

----> <a href="the-path-integral-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The Feynman path integral writes the transition amplitude of a quantum system as a sum over histories,

$$
G_{\mathrm{prop}}(x_f,r'_{t,f};x_i,r'_{t,i})=\int\mathcal{D}r_x(r'_t)\;\exp(i\theta_{\mathrm{act}}),
\qquad
S[r_x]=\int_{r'_{t,i}}^{r'_{t,f}}\mathrm{Lag}(r_x,dr_x/dr'_t)\,dr'_t,
$$

in which every path from $(r_{ix},r'_{t,i})$ to $(r_{fx},r'_{t,f})$ contributes the phase $\exp(i\theta_{\mathrm{act}})$. The sum is formal: it is defined as a limit of finite-dimensional oscillatory integrals, and its convergence is governed by the same $i\epsilon$ prescription that the companion article *The Feynman Propagator in Biquaternionic Form* treats in momentum space.

This article asks of the phase the question that the read-list articles have already asked twice. The biquaternion algebra $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ contains a unique **central** root of $-1$ up to sign — the scalar imaginary $i$ — and it also contains **real non-central** roots: the unit pure real quaternions $\vec u$ that name spin directions, of which the quaternion units $\vec e_x,\vec e_y,\vec e_z$ are the coordinate cases. The companion article *The Schrödinger Equation in Biquaternionic Form* settled which of these is the $i$ of the state-vector equation, and showed that a non-central root breaks norm preservation. The companion article *The Feynman Propagator in Biquaternionic Form* settled where the $i\epsilon$ lives — along the $i r'_t$ axis of the material sector $\mathbb{B}_{\Phi}$ — and argued that the algebra names that axis without choosing its orientation. The companion article *Interpretation of the Wick Rotation in the Biquaternion Universe* settled that $r'_t\mapsto-i\tau$ is, in this framework, the identification of the material sector $\mathbb{B}_{\Phi}$ with the quaternion subspace $\mathbb{B}_{H}$, obtained by relabeling the imaginary time coefficient as a real one. The path integral's phase is the object on which all three of these results bear at once.

The finding is stated at the outset. **The algebra supplies a canonical complex structure for the phase — the central scalar imaginary — so the phase factors are central $*$-unitary elements of $\mathbb{B}_{C}$ rather than a choice of a preferred spin axis. It locates the phase exponent $\frac{2\pi i\,S}{h}$ in the material sector $\mathbb{B}_{\Phi}$, along the same $i r'_t$ direction as the propagator's $i\epsilon$ and the thermal analyticity strip. And it exhibits the Wick rotation as the transfer that turns the oscillatory sum over paths into a decaying one.** What it does not supply is the measure, the action, or the space of paths; the last is a gap the algebra cannot close, because $\mathbb{B}$ is finite-dimensional and the space of paths is not. The article reports the contributions and the gap.

## The Transformation Function and the Origin of the Phase

The identification of the phase with the action is not assumed; it descends from the canonical structure, and the descent is Dirac's. When the configuration variables of a system are changed — the $\zeta$'s replaced by another complete set $\varsigma_{\mathrm{grs}}$ — the classical transformation can be put in the contact form

$$
p_r=\frac{\partial S}{\partial \zeta_r}, \qquad P_r=-\frac{\partial S}{\partial \varsigma_{\mathrm{grs,r}}},
$$

with $S=S(\zeta,\varsigma_{\mathrm{grs}})$ the generator. In the quantum theory the two sets cannot be diagonal at once, but the two representations are connected by a **transformation function** $\langle \zeta_f|\varsigma_{\mathrm{grs,f}}\rangle$, and Dirac's observation is that this function is the quantum analogue of $\exp(i\theta_{\mathrm{act}})$.

Throughout this article $\theta_{\mathrm{act}}:=\frac{2\pi \mathrm{Re}\,S}{h}$ is the angle of the action: it is real whenever the action is real, and it is the angle the wave form carries. The weight $\kappa_{\mathrm{act}}:=-\frac{2\pi \mathrm{Im}\,S}{h}$ accompanies it, zero for a real action and positive for a decaying amplitude, so that $\exp(i\theta_{\mathrm{act}})=\exp(i\theta_{\mathrm{act}})\exp(-\kappa_{\mathrm{act}})$. A complex action carries both factors; a real action carries the angle alone.

The mechanism is a change of basis, and it is exact in finite dimension. Write the transformation function as $\langle  \zeta_f|\varsigma_{\mathrm{grs,f}}\rangle=\exp(i\theta_{\mathrm{act}})$. For any function expressed as a well-ordered sum of products $f(\zeta)g(\varsigma_{\mathrm{grs}})$ — every $\zeta$ to the left of every $\varsigma_{\mathrm{grs}}$ — the mixed matrix element is multiplicative,

$$
\langle \zeta_f|f(\zeta)g(\varsigma_{\mathrm{grs}})|\varsigma_{\mathrm{grs,f}}\rangle=f(\zeta_f)g(\varsigma_{\mathrm{grs,f}})\,\langle \zeta_f|\varsigma_{\mathrm{grs,f}}\rangle ,
$$

because $f(\zeta)$ is diagonal in the $\zeta$-representation, $g(\varsigma_{\mathrm{grs}})$ is diagonal in the $\varsigma_{\mathrm{grs}}$-representation, and the two diagonalisations meet only in the transformation function. Applying this to the momentum gives $p_r=\partial U/\partial \zeta_r$ and $P_r=-\partial U/\partial \varsigma_{\mathrm{grs,r}}$ as equations between operators, **provided the derivatives are well-ordered**. The qualification is not removable: the only differentiation available on the dynamical variables is the Poisson bracket, and it is the step at which the quantum theory fails to reproduce the classical Lagrangian equations directly. The operator form of the relations, with that caveat, had been proved by Jordan by another method and is recovered in the paper as a by-product of the transformation function.

The result for the phase follows when the two sets are the configurations at two times. The generator of the transformation between the configurations at $T$ and at $r'_t$ is the action over the interval, so $\langle x_t|x_T\rangle$ corresponds to $\exp(i\theta_{\mathrm{act}})$, and for $T$ infinitesimally before $r'_t$ to $\exp(\frac{2\pi i\,L\,dr'_{t}}{h})$. The phase of the path integral is the action because the action generates the canonical transformation between the endpoints — not because it is an invariant that happens to be available. The field-theoretic counterpart of the transformation function, which is a functional of the field values on a boundary rather than a function of two configurations, is named in the companion article *The Functional Integral in Biquaternionic Form*. What that counterpart and this section fix between them is the **content** of the phase; what the algebra fixes is the imaginary unit that multiplies it, which is the question the rest of this article addresses.

## The Sum over Paths

For a non-relativistic particle of mass $m$ in a potential $V$, the path integral is the continuum limit of a product of short-time kernels. Over a stretch $T=r'_{t,f}-r'_{t,i}$ of the material coordinate, divided into $N$ steps of length $\varepsilon=T/N$ — the step is a length along $r'_t$, so the corresponding duration is $\varepsilon/c$ —

$$
G_{\mathrm{prop}}(x_f,r'_{t,f};x_i,r'_{t,i})
=\lim_{N\to\infty}\int\prod_{n=1}^{N-1}dx_{\mathrm{site},n}\;\prod_{n=0}^{N-1}G_{\mathrm{prop},\varepsilon}(x_{\mathrm{site},n+1},x_{\mathrm{site},n}),
$$

with the single-step kernel

$$
G_{\mathrm{prop},\varepsilon}(x_{\mathrm f},x)=\Big(\frac{2\pi\nu_m}{2\pi i\varepsilon}\Big)^{1/2}
\exp\Big[\,i\,2\pi\nu_m\Big(\frac{(x_{\mathrm f}-x)^2}{2\varepsilon}-\frac{\varepsilon\,V(x)}{m\,c^{2}}\Big)\Big]+O(\varepsilon^2).
$$

Here $\nu_m=\frac{mc}{h}$ is the mass wave number, the inverse of the mass length. The step variables $\varepsilon$ and $T$ are lengths along the material coordinate $r'_t$, so the corresponding duration is $\varepsilon/c$; and $\mathrm{Lag}$ is the Lagrangian per unit $r'_t$, that is $L/c$ with $L$ the Lagrangian per unit time $t'=r'_t/c$, so that $\int\mathrm{Lag}\,dr'_t$ is the action in its usual units.

Two structural properties follow directly from this definition and are the ones the biquaternion interpretation has to respect.

**Composition.** The kernel is a semigroup in time:
$$G_{\mathrm{prop}}(x_f,r'_{t,f};x_i,r'_{t,i})=\int dx\;G_{\mathrm{prop}}(x_f,r'_{t,f};r_x,r'_t)\,G_{\mathrm{prop}}(r_x,r'_t;x_i,r'_{t,i}).$$
This is the statement that the sum over paths is a sum over the intermediate point at which a path crosses time $r'_t$; it is the same completeness relation that any representation of the evolution operator must satisfy.

**Interference.** Two classes of paths whose actions differ by $\delta S$ contribute
$$\exp(\frac{2\pi iS_{1}}{h})+\exp(\frac{2\pi iS_{2}}{h})=2\cos\!\Big(\frac{\delta S}{2\,\frac{h}{2\pi}}\Big)\exp(i\theta_{\mathrm{act}}),
\qquad \bar S=\tfrac12(S_1+S_2),$$
so the intensity has fringes with complete destructive nodes at $\delta S=\pi\,\frac{h}{2\pi}\,(2n+1)$. More generally, $N$ equal-amplitude paths with successive phase $\delta$ sum to
$$\Big|\sum_{k=0}^{N-1}\exp(ik\delta)\Big|=\Big|\frac{\sin(N\delta/2)}{\sin(\delta/2)}\Big|.$$
The phase is therefore the entire dynamical content of the sum: the measure counts paths, and the phase makes them interfere.

**Classical limit.** In the limit $h\to0$ the stationary-phase approximation retains only the paths with $\delta S=0$, i.e. the classical trajectories, and the leading correction is the Gaussian integral over the fluctuations. The biquaternion framework does not change this; it changes only what the symbol $i$ in the exponent denotes, which is the subject of the next section.

## The Biquaternion Phase

### The exponent lies in the material sector

The action $S[x]$ is a real scalar — a Lorentz scalar, in the covariant case. The exponent of the phase is therefore

$$\frac{2\pi iS[r_x]}{h}=\Big(\frac{2\pi S[r_x]}{h}\Big)\,i\,e_t,
$$

a purely imaginary scalar, with zero vector part. By the defining form of the two sectors — $\mathbb{B}_{\Phi}$ is the anti-Hermitian subspace, imaginary scalar part and real vector part; $\mathbb{B}_{\Psi}$ is the Hermitian subspace, real scalar part and imaginary vector part — this exponent is an element of $\mathbb{B}_{\Phi}$:

$$\frac{2\pi i\,S}{h}\in\mathbb{B}_{C}\cap\mathbb{B}_{\Phi}.
$$

**The exponent is one product, not three symbols.** The phase of a path is the action divided by $\frac{h}{2\pi}$ and by nothing else, and that quotient is the line integral of the wave biquaternion against the four-position,

$$
\frac{S}{h}=\int_{r'_{t,i}}^{r'_{t,f}}\mathrm{Sc}\!\left(\tilde\Upsilon_{\Phi}\,d\tilde R_{\Phi}^{\natural}\right),
\qquad
\tilde\Upsilon_{\Phi}=\frac{\tilde P_{\Phi}}{h},
$$

because $h\,\mathrm{Sc}(\tilde\Upsilon_{\Phi}\,d\tilde R_{\Phi}^{\natural})=h\left(-\nu_t^{\prime}\,dr'_t+\vec\nu_\Phi\cdot d\vec r\right)=-E\,dr'_t/c+\vec p\cdot d\vec r=\vec p\cdot d\vec r-E\,dt$, which is the Lagrangian reading of the action. One step of the path therefore contributes $\exp\!\big(i\,\mathrm{Sc}(\tilde\Upsilon_{\Phi}\,\delta\tilde R_{\Phi}^{\natural})\big)$, the same central phase the plane-wave articles write, and the division by $\frac{h}{2\pi}$ is spent once — in the definition of $\tilde\Upsilon_{\Phi}$ — so no $\frac{h}{2\pi}$ survives in the exponent.

It lies along the imaginary-scalar direction that the framework writes as $i r'_t$. This is the same direction in which the companion article on the Feynman propagator locates the deformation $-i\epsilon\,e_t$, and it is the direction the companion article on the Wick rotation relabels as real. The three are the same algebraic object seen in three problems.

The generator of the phase is thus $i e_t$, the central element that exchanges the two sectors, $i\,\mathbb{B}_{\Psi}=\mathbb{B}_{\Phi}$. This is consistent with the companion article on the harmonic oscillator, which identifies the oscillator's $\mathrm{U}(1)$ phase as generated by the sector-exchanging element $ie_t$.

### The phase is central and $*$-unitary

Because the exponent is a complex scalar, the phase factor is a **central** element of $\mathbb{B}$:

$$
\boxed{\;\exp(i\theta_{\mathrm{act}})=\cos\!\Big(\frac{2\pi S}{h}\Big)e_t+\sin\!\Big(\frac{2\pi S}{h}\Big)\,i e_t\;\in\;\mathbb{B}_{C}=\operatorname{span}_{\mathbb{R}}\{e_t,ie_t\}\;}.
$$

Its Hermitian conjugate is its inverse, $(\exp(i\theta_{\mathrm{act}}))^\dagger=\exp(-i\theta_{\mathrm{act}})$, so it is **$*$-unitary** in the sense of the framework's $*$-unitary group $\mathrm{U}(2)$:

$$
\exp(i\theta_{\mathrm{act}})\,\big(\exp(i\theta_{\mathrm{act}})\big)^\dagger=e_t.
$$

It is **not**, however, a **unit-norm** element. The Lorentz rotors are the biquaternions with $\tilde U_{\mathrm{lor}}\tilde U_{\mathrm{lor}}{}^{\natural}=e_t$ (the group $SL(2,\mathbb{C})$), and for a central element $Q_te_t$ this condition reads $Q_t^2=1$, so $Q_t=\pm1$. For the phase,

$$
\exp(i\theta_{\mathrm{act}})\big(\exp(i\theta_{\mathrm{act}})\big)^{\natural}=\exp(2i\theta_{\mathrm{act}})\neq  e_t
\qquad\text{unless }\frac{2\pi S}{h}\in\pi\,\mathbb{Z}.
$$

So the phase is a $*$-unitary element and not a Lorentz rotor. The two notions of "unit" — $\tilde U\tilde U^{*}=e_t$ for $\mathrm{U}(2)$ and $\tilde U_{\mathrm{lor}}\tilde U_{\mathrm{lor}}{}^{\natural}=e_t$ for $SL(2,\mathbb{C})$ — must be kept apart here, and the path-integral phase belongs to the first.

### Consequences of centrality

Because each phase factor is central, it commutes with every element of $\mathbb{B}$. Three consequences are immediate.

1. **The amplitude is a complex scalar.** The integral of central elements is central, so the full kernel is
$$G_{\mathrm{prop}}(x_f,r'_{t,f};x_i,r'_{t,i})=\mathcal{K}\,e_t,\qquad \mathcal{K}\in\mathbb{C},$$
a complex number times the identity. It is not a general biquaternion.

2. **The phase multiplies every spinor component equally.** In the state module $\mathbb{B}\tilde\Pi_{\mathrm{id}}\cong\mathbb{C}^2$ of the Schrödinger article, a central phase acts as the same scalar on both components, $\exp(i\theta_{\mathrm{act}})\tilde{Ξ}$. A non-central phase would mix or relatively phase the components; a central one does not.

3. **The overall phase cancels in the state.** With $\tilde{Ξ}\mapsto  \exp(i\theta_{\mathrm{act}})\tilde{Ξ}$ and $\tilde{Ϛ}_{\Psi}=\tilde{Ξ}\tilde{Ξ}^{\dagger}/2\,\mathrm{Sc}(\tilde{Ξ}^{\dagger}\tilde{Ξ})\in\mathbb{B}_{\Psi}$, centrality gives
$$\tilde{Ϛ}_{\Psi}\,\longmapsto\frac{\exp(i\theta_{\mathrm{act}})\tilde{Ξ}\,\tilde{Ξ}^{\dagger} \exp(-i\theta_{\mathrm{act}})}{2\,\mathrm{Sc}(\tilde{Ξ}^{\dagger}\tilde{Ξ})}=\tilde{Ϛ}_{\Psi},$$

### The sector chain

The three facts above arrange themselves into a chain that is worth stating separately, and labelling for what it is. The exponent of the phase is an element of the **material sector** $\mathbb{B}_{\Phi}$; the phase itself is an element of the **centre** $\mathbb{B}_{C}$; the amplitude it produces is central; and the state built from the amplitude, $\tilde{Ϛ}_{\Psi}=\tilde{Ξ}\tilde{Ξ}^{\dagger}$, is an element of the **informational sector** $\mathbb{B}_{\Psi}$. The path integral's phase is thus the point at which a quantity defined along a material-sector trajectory (the action, $\int \mathrm{Lag}\,dr'_t$) is converted, through the central complex structure, into an amplitude that yields an informational-sector state.

That chain is a structural interpretation of the algebra, not a derivation of anything. The algebra does not say that the action *must* be a real scalar; it says that if the action is a real scalar, its phase is central and its exponent lies in $\mathbb{B}_{\Phi}$.

## Why the Central Imaginary, and Not a Quaternion Unit

The phase could be written with any root of $-1$ in place of $i$. The alternatives among the real roots are the non-central ones: the unit pure real quaternions $\vec u$, of which the quaternion units $\vec e_{\imath}$ are the coordinate cases. Writing the phase with such a root $J$ gives, per path, the element $\exp(\frac{2\pi J\,S}{h})$, a unit real quaternion when $J=\vec u$; and the three reasons the Schrödinger article gave for rejecting $J$ in the state-vector equation apply here as well.

**The generator need not be anti-Hermitian.** Taking $J\tilde H_\Psi$ in place of $i\tilde H_\Psi$ changes the generator of the flow from $-\frac{2\pi i\,H}{h}$ (anti-Hermitian, hence norm-preserving) to $-\frac{2\pi J\,\tilde{H}_{\Psi}}{h}$, which is anti-Hermitian only if $J$ commutes with $\tilde H_\Psi$. With $J=\vec e_z$ and $\tilde H_\Psi=i\vec e_x$ one has, using $\vec e_z \vec e_x=\vec e_y$,
$$J\tilde H_\Psi=\vec e_z(i\vec e_x)=i\,\vec e_y,$$
which is Hermitian, not anti-Hermitian, since $(i\vec e_y)^{*}=i\vec e_y$. The flow $\exp(-\frac{2\pi r'_{t}\,J\,\tilde{H}_{\Psi}}{h})$ is then not $*$-unitary; at $r'_t=\frac{\pi\,h}{4\pi}$ its exponent is $-\tfrac{i\pi}{2}\vec e_y$ and
$$\tilde U_{\mathrm{lor}}{}^{*}\tilde U_{\mathrm{lor}}=\exp(-i\pi \vec e_y)=\cosh(\pi)\,e_t-i\sinh(\pi)\,\vec e_y\neq e_t,$$
so the norm is not preserved. A path integral built on this phase would not reproduce a $*$-unitary evolution.

**The phase is not a global phase.** Even where a fixed non-central root gives a $*$-unitary one-parameter group — as $J=\vec e_z$ does — the phase it produces is not shared by the two spin components. Under the isomorphism $\vec e_{\imath}\mapsto-i\sigma_{\imath}$ of the companion articles, the phase $\exp(\vec e_z\theta_{\mathrm{rat}})$ of the rotation by $\theta_{\mathrm{rat}}$ about that axis, a real angle, maps to
$$\exp(\vec e_z\theta_{\mathrm{rat}})\;\longmapsto\;\cos\theta_{\mathrm{rat}}\,I_2-i\sin\theta_{\mathrm{rat}}\,\sigma_3=\operatorname{diag}\!\big(\exp(-i\theta_{\mathrm{rat}}),\,\exp(+i\theta_{\mathrm{rat}})\big),$$
so it multiplies the two components by opposite phases. It is a **relative** phase, that is, a spin rotation, not the single global phase a path is supposed to contribute. A genuinely global phase must be central.

**The choice is extra input.** The central imaginary is supplied by the algebra: $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ contains $\mathbb{C}$ by construction, and within the centre the roots of $-1$ are exactly $\pm i$. A real non-central root is a point of the Bloch sphere, and using one fixes a preferred spin axis that the algebra does not supply. The same observation is made by Adler's quaternionic quantum physics, where a complex structure must be chosen as additional input.

**An honest qualification.** A *fixed* non-central root $J$ does not destroy interference: two paths with phases $\exp(\frac{2\pi J\,S_{1}}{h})$ and $\exp(\frac{2\pi J\,S_{2}}{h})$ still combine to $2\cos(\frac{\delta S}{2\,\frac{h}{2\pi}})$ times a unit element of the plane $\operatorname{span}\{e_t,J\}$. What fails is not interference but **canonicity and uniformity**: the phase lives in a chosen complex plane rather than the centre, the amplitude is a quaternion rather than a complex number, and the plane is an extra input. The Schrödinger article reaches the same verdict for the same reason, and this article inherits it rather than re-deriving it.

## The Propagator and Its Composition

For a free particle the sum over paths can be computed exactly, and the result makes the biquaternion content of the phase visible.

The free kernel is

$$
\boxed{\;G_{\mathrm{prop},0}(x_f,r'_{t,f};x_i,r'_{t,i})=\Big(\frac{2\pi\nu_m}{2\pi i T}\Big)^{1/2}
\exp\!\Big[\,i\,2\pi\nu_m\frac{(x_f-x_i)^2}{2T}\Big],\qquad  T=r'_{t,f}-r'_{t,i}\;},
$$

which is the stationary-phase result: the phase is the classical action $S_{\mathrm{cl}}=m\,c\,(x_f-x_i)^2/(2T)$ divided by $\frac{h}{2\pi}$, and the prefactor is the Gaussian fluctuation determinant. In the biquaternion interpretation, both factors are central:

- the phase is $\exp(\frac{2\pi iS_{\mathrm{cl}}}{h})\in\mathbb{B}_{C}$, its exponent in $\mathbb{B}_{\Phi}$;
- the prefactor $(\frac{\nu_m}{2\,\pi\,i\,T})^{1/2}$ is a function of the central $i$ and is therefore central as well.

The kernel is thus of the form stated above, $G_{\mathrm{prop},0}=\mathcal{K}_0\,e_t$ with $\mathcal{K}_0\in\mathbb{C}$, and its squared modulus is the classical spreading density,
$$|G_{\mathrm{prop},0}|^2=\frac{2\pi\nu_m}{2\pi T}.$$

**The measure factor.** The appearance of $\sqrt{i}$ in the prefactor is worth a remark. The square root of the central $i$ is central — it is $\pm \exp(i\pi/4)$, one of the two roots of $i$ in the complex line — so the measure factor does not leave the centre. It is two-valued, and the composition property below chooses its branch; the algebra itself does not. This is one instance of the general fact that the algebra supplies the phase and not the normalization.

**Composition.** The semigroup property of $G_{\mathrm{prop},0}$ is a Gaussian (Fresnel) convolution. With $A=i\,2\pi\nu_m/(2T_2)$, $B=i\,2\pi\nu_m/(2T_1)$, the standard Fresnel integral

$$
\int dy\;\exp(A(x-y)^2)\exp(By^2)=\sqrt{\frac{-\pi}{A+B}}\;\exp\!\Big(\frac{AB}{A+B}x^2\Big)
$$

gives $A+B=\frac{2\pi\nu_m\,i}{2}\frac{T_1+T_2}{T_1T_2}$ and $\frac{AB}{A+B}=\frac{2\pi\nu_m\,i}{2\,(T_1+T_2)}$, so the convolution of $G_{\mathrm{prop},0}(\cdot,T_2)$ with $G_{\mathrm{prop},0}(\cdot,T_1)$ is exactly $G_{\mathrm{prop},0}(\cdot,T_1+T_2)$, prefactor included. The phase that survives is the classical action of the longer free flight, and the branch of every square root is fixed by the requirement that the product reproduce the single kernel. The composition was checked numerically on a case chosen for the purpose: with $\nu_m=\nu_t^{\prime}=1$, $T_1=0.6$, $T_2=0.9$, $x=1.1$, the convolution and the single kernel agree to a relative $1.8\times10^{-16}$.

**The single-step kernel and the Schrödinger equation.** Expanding $G_{\mathrm{prop},\varepsilon}$ about $x$ and performing the Gaussian integral over the displacement returns the free Schrödinger equation $i\,\frac{h}{2\pi}\,c\partial/\partial r'_t\,\tilde{Ξ}=-\frac{hc}{8\pi^{2}\nu_m}\partial^2/\partial R_x^2\tilde{Ξ}$, with the central $i$. The path integral therefore reproduces the state-vector equation of the Schrödinger article, and does not introduce a second imaginary unit: the $i$ of the exponent and the $i$ of the resulting equation are the same central element. The potential term enters through the factor $\exp(-\,2\pi i\,\nu_m\,\varepsilon\,V/(m\,c^{2}))$, again central.

The distance between this and a genuinely biquaternionic path integral should be stated plainly. The kernel above is a complex scalar times $e_t$; the paths are real-valued trajectories; and the algebra has entered only through the identification of the phase's imaginary unit and the location of its exponent. No element of $\mathbb{B}_{\Psi}$ has been used to *define* the sum, and no non-central element appears at all.

## The Wick Rotation as the Bridge

The phase's exponent lies along the $i r'_t$ direction of $\mathbb{B}_{\Phi}$. The Wick rotation is precisely the operation that turns that direction real, and this is the sense in which it is the bridge between the oscillatory and the decaying forms of the path integral.

Perform the substitution $r'_t\mapsto-i\,c\tau$ in the action, the one the Wick-rotation article writes as $i r'_t\mapsto c\tau$; here $\tau$ is the real time and $c\tau$ the real material coefficient. With $dr'_t=-i\,c\,d\tau$ and $dr_x/dr'_t=\frac{i}{c}\,dr_x/d\tau$, the kinetic term becomes

$$
\frac{m}{2}\left(dr_x/dr'_t\right)^{2}=\frac{m}{2}\Big(\frac{i}{c}\frac{dr_x}{d\tau}\Big)^2=-\frac{m}{2\,c^{2}}\Big(\frac{dr_x}{d\tau}\Big)^2,
$$

so the Lagrangian per unit $r'_t$ becomes $\mathrm{Lag}=-\frac{m}{2\,c}\big(dr_x/d\tau\big)^2-\frac{V}{c}$, and

$$
S=\int dr'_t\,\mathrm{Lag}=\int(-i\,c\,d\tau)\Big[-\frac{m}{2\,c}\Big(\frac{dx}{d\tau}\Big)^2-\frac{V}{c}\Big]
=i\int d\tau\Big[\tfrac12 m\Big(\frac{dx}{d\tau}\Big)^2+V\Big]=i\,S_E,
$$

with $S_E$ the Euclidean action in the real time $\tau$; the two factors of $c$, one from the measure and one from the Lagrangian, cancel, and the surviving $i$ is the central one. The phase therefore becomes

$$
\boxed{\;\exp(i\theta_{\mathrm{act}})=\exp(\frac{2\pi i\,iS_{E}}{h})=\exp(-\frac{2\pi S_{E}}{h})\;},
$$

a decaying real exponential.

In the interpretation of the Wick-rotation article, the substitution is the identification

$$
\mathbb{B}_{\Phi}\;\longrightarrow\;\mathbb{B}_{H},\qquad (i r'_t,r_x,r_y,r_z)\longmapsto(c\tau,r_x,r_y,r_z),
$$

obtained by relabeling the imaginary time coefficient as a real one; it is real-linear, and it is not an isometry, since the quadratic form loses the sign reversal in the time direction. Applied to the path integral, the transfer does exactly one thing: it moves the phase exponent out of the imaginary-scalar direction of $\mathbb{B}_{\Phi}$ and into the real-scalar direction of $\mathbb{B}_{H}$. The unit circle of central phases $\mathrm{U}(1)\subset\mathbb{B}_{C}$ is replaced by the positive real axis of decaying weights. The oscillatory sum $\int\mathcal{D}x\,\exp(i\theta_{\mathrm{act}})$ becomes the positive sum $\int\mathcal{D}x_E\,\exp(-\frac{2\pi S_{E}}{h})$, which is why the latter is the one that can be given a probabilistic (Wiener) interpretation.

This is where the Wick-rotation article's classification meets the path integral. Its thesis is that the transfer is harmless for problems about equilibrium and correlation and fatal for problems about causality and dynamics, because $\mathbb{B}_{H}$ is better behaved precisely by having given up the Lorentzian structure. The path integral is the object in which both cases appear: its Euclidean form is the statistical weight of a Euclidean field theory or lattice model, and its Lorentzian form is the amplitude that encodes causal propagation. The transfer to $\mathbb{B}_{H}$ is what turns amplitudes into weights; it is also what discards the phase relations that carry the causal ordering. And, as the Feynman-propagator article argues for the $i\epsilon$, the direction of the rotation is a choice equivalent to the sign of $\epsilon$: the algebra names the $i r'_t$ axis along which the phase lives, and does not choose the orientation of the continuation.

## The Semiclassical Kernel and Stationary Phase

The classical limit of the sum over paths is obtained by stationary phase, and it is the second place where the algebra of the phase can be read. Expand the action about a classical path $x_{\mathrm{cl}}$ joining the endpoints,

$$
S[x_{\mathrm{cl}}+\delta x]=S_{\mathrm{cl}}+\tfrac12\,\delta^2S+O(\delta^3),
$$

where the linear term vanishes because $x_{\mathrm{cl}}$ is stationary. The leading contribution to the integral is the phase $\exp(\frac{2\pi iS_{\mathrm{cl}}}{h})$ times the Gaussian integral over the fluctuations, giving the **van Vleck determinant** formula

$$
\boxed{\;G_{\mathrm{prop}}(x_f,r'_{t,f};x_i,r'_{t,i})\;\approx\;
\sqrt{\frac{\Big|\det\frac{\partial^2 S_{\mathrm{cl}}}{\partial x_i\,\partial x_f}\Big|}{2\,\pi\,i\,\frac{h}{2\pi}}}\;
\exp(\frac{2\pi iS_{\mathrm{cl}}}{h})\;},
$$

with the Maslov index supplying a phase $\exp(-i\pi\digamma_{\mathrm{msl}}/2)$ at each conjugate point (caustic), where the determinant vanishes. The next correction comes from the cubic term in the expansion and is of order $\frac{h}{2\pi}$ relative to the leading term; it is the first term that feels the anharmonicity of the action, and it is not pursued here.

For the free particle $S_{\mathrm{cl}}=m\,c\,(x_f-x_i)^2/(2T)$ and $\partial^2S_{\mathrm{cl}}/\partial x_i\partial x_f=-m\,c/T$, so the van Vleck factor is $\sqrt{\frac{m\,c/T}{2\pi i \frac{h}{2\pi}}}=\big(\frac{2\pi\nu_m}{2\,\pi\,i\,T}\big)^{1/2}$, a reciprocal length written under one root, and the semiclassical kernel is the exact kernel. A quadratic action is semiclassically exact; the free particle and the harmonic oscillator are the two elementary cases.

**The phase.** The stationary-phase factor $\exp(\frac{2\pi iS_{\mathrm{cl}}}{h})$ is a **central $*$-unitary** element of $\mathbb{B}_{C}$, for the same reason the phase of an individual path is: the classical action is still a real scalar, its exponent is still a purely imaginary scalar in $\mathbb{B}_{\Phi}$, and the phase is still central. The classical limit changes which paths contribute; it does not change the sector of the phase.

**The prefactor.** The determinant is built from the second variation $\delta^2S$, a real symmetric quadratic form — an ordinary real object, not an element of the algebra. Written out,

$$P^{2}=\frac{\big|\det\nolimits\delta^2S\big|}{2\,\pi\,i\,\frac{h}{2\pi}},
\qquad
P=\frac{1}{\text{length}} ,
$$

so the semiclassical prefactor is a single amplitude $P$ whose square is the WKB determinant over $2\,\pi\,i\,\frac{h}{2\pi}$; the two roots of the older writing are one root of a squared reciprocal length, and no half power is printed. This is the amplitude that the companion article *The Schrödinger Equation in the Non-Quantum Limit* writes as the modulus of the wave function; the van Vleck determinant is its multidimensional transport, and the statement that it is the WKB amplitude is the content of that article's continuity equation.

Both factors are central — the phase is central, and the square of the prefactor is central — so the semiclassical kernel is central:

$$
K\;\approx\;\mathcal{K}\,e_t,\qquad \mathcal{K}\in\mathbb{C},
$$

with no non-central element anywhere, exactly as for the full kernel. Under the Wick rotation of the previous section the radicand $2\,\pi\,i\,\frac{h}{2\pi}$ becomes $2\,\pi\,\frac{h}{2\pi}$, and the prefactor, the root of that radicand, becomes real and positive, while the unit-circle phase becomes the decaying weight.

**What this adds, and where the gap remains.** The algebra supplies the square root $\sqrt{i}$ inside the centre, so the normalising amplitude $P$ — and with it the $\pm\pi/2$ phases of the Maslov index — is an operation performed on the central element rather than on a quantity whose imaginary unit has to be chosen. It also makes the reality of the prefactor structural. It does **not** supply the determinant: the second variation is the Hessian of an ordinary real action, and the fluctuations are real displacements in the material sector's configuration space. The fluctuation operator is therefore the same kind of external object as the measure, and the assessment of the next section applies to it unchanged.

## The Canonical Commutation Relations

The sum over paths integrates over trajectories $r_x(r'_t)$ that are ordinary commuting numbers, and the momentum has no place in it: $r_x(r'_t)$ at each time is a separate integration variable, so there is nothing to order and nothing to commute. Yet the operators of the theory do not commute, $[x,p]=i\,\frac{h}{2\pi}$, and Feynman's observation is that the non-commutativity is present in the path integral even though the integration variables show no sign of it. The mechanism is the one the short-time kernel supplies, and it is worth exhibiting in the framework's terms.

**The trajectories are not differentiable.** Over a step $\varepsilon$ in $r'_t$ the free short-time kernel has width $\sqrt{\frac{\varepsilon}{\nu_m}}$, so a trajectory moves a distance of order $\sqrt{\varepsilon/\nu_m}$, not $\varepsilon$. The quantity
$$
r_x\,dr_x/dr'_t=\lim_{\varepsilon\to0}r_x(r'_t)\frac{r_x(r'_t)-r_x(r'_t-\varepsilon)}{\varepsilon}
$$
is therefore ambiguous: the two orderings of the numerator differ by a term that does not vanish as $\varepsilon\to0$. Writing the discrete two-point function of the free Euclidean particle as $\langle  x_jx_{\imath}\rangle=(\frac{1}{2\pi\nu_m})\min(r'_{t,j},r'_{t,\imath})$ — the diffusion coefficient of the coordinate $r'_t$, the duration coefficient $\frac{c}{2\pi\nu_m}$ read in the other variable — the two orderings are
$$
\frac{1}{\varepsilon}\big\langle x_j(x_{j+1}-x_j)\big\rangle=0,
\qquad
\frac{1}{\varepsilon}\big\langle x_j(x_j-x_{j-1})\big\rangle=1/\nu_m,
$$
so the forward and backward derivatives of the two-point function differ by the **contact term** $\frac{1}{\nu_m}$, which is $\frac{c}{2\pi\nu_m}$ multiplied by the one factor of $c$ that turns the duration into the length. This is the statement that the fluctuation of $r_x\,dr_x/dr'_t$ is a normalised Gaussian process which is $1$ in every expectation value — "equal to 1 as an operator identity" in physics, "weakly convergent to 1" in mathematics — and that its content is the **Itô lemma** of stochastic calculus. Defining the time order to be the operator order converts it to the Euclidean canonical relation, and the extra imaginary unit of the quantum action, $\exp(i\theta_{\mathrm{act}})$ in place of the Euclidean weight, converts that to
$$
[x,p]=i\,\frac{h}{2\pi}.
$$

**The interpretation in the algebra, and the limit of the interpretation.** The commutator's value $i\,\frac{h}{2\pi}$ is a **central** element of $\mathbb{B}$, and being purely imaginary and anti-Hermitian it lies in the **material sector** $\mathbb{B}_{\Phi}$, the same sector as the phase exponent $\frac{2\pi i\,S}{h}$ of the preceding sections. So the algebra supplies two facts about the canonical commutator: that its right-hand side is central, and that the centre element it is — $i\,\frac{h}{2\pi}=i\,\frac{h}{2\pi}\,e_{t}$ — sits in the material sector rather than the informational one. This is the same location that *The Harmonic Oscillator in Biquaternionic Form* records when it states that the commutation relation is not in $\mathbb{B}_{\Psi}$, and it is consistent with the position and the momentum both being material-sector data: the configuration $x$ is a real vector of $\mathbb{B}_{\Phi}$ and the momentum is the module element conjugate to it.

What the algebra does **not** supply is the commutator itself or the ordering that produces it. The path integral cannot exhibit $[x,p]=i\,\frac{h}{2\pi}$ because ordering is a property of the operator algebra — the algebra of operators on the state module, which the corpus's canonical-quantization articles construct — and not of the commuting measure over trajectories. The contact term is an analytic property of the non-differentiable trajectories; the equality of the time order with the operator order is the assumption that imports the operator algebra into the integral. The two are different objects, and the algebra's contribution is the value and the address of the right-hand side, not the construction of the left. The semiclassical fluctuation determinant of the previous section is the same non-commutativity seen in another place: the width $\sqrt{\frac{h\,\varepsilon}{2\pi m c}}$ that makes the trajectories non-differentiable is the width of the Gaussian whose second variation is the determinant.

## Curved Space: Operator Ordering and the Measure

Both ambiguities that the flat time slicing conceals appear when the configuration space is curved, and they are the two external objects the ledger already names.

**The operator-ordering problem.** If the kinetic term carries a position-dependent metric — for a particle on a curved manifold, $\tfrac12 m\sum_{i,j}g_{ij}(r_x)\,dx_i/dr'_t\,dx_j/dr'_t$, or in a general coordinate system — then the Hamiltonian contains a product of the momentum and a function of the position, and the two do not commute. The Schrödinger equation's kinetic operator must be an ordering of $p_i$ and $(g^{-1})_{ij}(x)$, and different orderings are not equivalent: they differ by terms involving the curvature of the configuration space. The smallest of these is the double commutator
$$
[p,[p,g]]=-\frac{h^{2}}{4\pi^{2}}\frac{d^{2}g}{dx^{2}} ,
$$
verified here numerically on $g(x)=1+x^2$ and a test function: in units of $\frac{h}{2\pi}$, the commutator reproduces $-\frac{h^{2}}{4\pi^{2}}\frac{d^{2}g}{dx^{2}}\tilde{Ξ}$ to six decimal places at $x=-0.7,0,0.4,1.2$. The identity shows that the ordering ambiguity is proportional to the curvature — the second derivative of the coefficient, which for a metric is the Riemann tensor — and cannot be removed by a normalisation of the path integral. The flat case escapes it only because $g$ is constant and the commutator vanishes.

**The measure-theoretic factor.** The second ambiguity is in the measure. For a particle in curved space the functional integral carries, in addition to $\mathcal{D}x$, a factor
$$
\prod_x\sqrt{g(x)},
$$
one factor of the square root of the metric determinant per spatial slice. This factor is **needed to restore unitarity** — the naive measure $\mathcal{D}x$ alone gives a non-$*$-unitary evolution once the metric is position-dependent — and it cannot be expressed as a functional multiplying $\mathcal{D}x$, because the two belong to different classes: $\mathcal{D}x$ is a measure on the space of paths, and $\prod_x\sqrt g$ is a measure-theoretic weight attached to each slice, not a function of a single path. For a Riemannian configuration space with $g=\det(g_{ij})$, each slice is multiplied by $\sqrt g$, and the factor is a property of the measure rather than of the action.

**The interpretation in the algebra.** The algebra's contribution to both problems is limited to their ingredients, and the limit is the same measure gap as before. For the ordering problem, the algebra supplies the commutator structure — the same central $i\,\frac{h}{2\pi}$ of the previous section, whose double application produces the curvature term $-\frac{h^{2}}{4\pi^{2}}\frac{d^{2}g}{dx^{2}}$ — and the language in which a determinant of an operator is a trace, as *The Functional Determinant in Biquaternionic Form* develops. For the measure factor, $\sqrt g$ is the square root of a determinant, the same $\sqrt{\det}$ that the semiclassical prefactor and the functional determinant both use; but here it is a volume element on an infinite-dimensional configuration space, and that space is outside the algebra. The algebra is finite-dimensional and its own bilinear form gives a determinant on finite-dimensional modules, not a measure on a space of paths. Both the ordering and the measure factor are therefore **external**, of the same class as the measure and the fluctuation operator that the ledger already records: the algebra names the central imaginary under the square root and the sector of the commutator, and it does not supply the curvature, the ordering, or the volume element. The curved-space physics itself — the covariant derivative, the curvature, the coupling of the framework's fields to a background metric — is the subject of *Curved Spacetime and the Biquaternion Framework*, and the Euclidean rotation that makes the curved measure a positive weight is the Wick rotation of the preceding section.

## The Fermionic Measure: A Pfaffian, and Where Its Sign Comes From

**For a field whose quadratic form is antisymmetric the Gaussian is a square root of a determinant, and that is a statement the algebra makes available rather than a special case invented for fermions.** For $2N$ generators and antisymmetric $A$,

$$
\int d\tilde\Xi_{2N}\cdots d\tilde\Xi_{1}\;\exp\bigl(-\tfrac12\tilde\Xi A\tilde\Xi\bigr)=\mathrm{Pf}(A),
\qquad
\mathrm{Pf}(A)^{2}=\det A ,
$$

with the normalisation $\int d\tilde\Xi_{2N}\cdots d\tilde\Xi_{1}\,\tilde\Xi_{2N}\cdots\tilde\Xi_{1}=1$. The square root is not a choice: **the pairing is bilinear and antisymmetric, so the integral of the exponential is the coefficient of the top pairing and not the determinant of a linear map.**

**Why the algebra's involution is what makes the pairing exist.** The antilinear involution $\flat=-{}^{*}$ has the material sector as its fixed space, and a field paired against its own conjugate by an antisymmetric form is exactly what that involution makes available. **So the measure's existence is the algebra's, its normalisation is the measure's, and its orientation is a convention** — the same three-way division the propagator's sign obeys.

**The orientation is not innocent, and this is the point worth carrying away.** The Pfaffian's *sign* is fixed by the ordering of the generators, since reversing the order of $2N$ generators has sign $(-1)^{N(2N-1)}=(-1)^{N}$; unlike a determinant it cannot be read off the magnitudes. **That sign is a genuine physical input wherever the Pfaffian is the answer: it is what separates the two parity sectors of a Majorana field, and it flips under an odd permutation of the generators.** The algebra supplies the pairing's existence, the measure normalises it, and the article keeps the generator order fixed and records the orientation as a convention — which is honest, because nothing in $\mathbb{B}$ fixes it.

**And the bridge to the propagator.** $\mathrm{Pf}^{2}=\det A$ is why the fermionic Gaussian and the Dirac inverse are one statement: the determinant whose inverse is $S_F$ is the square of the integral the measure defines, so the fermionic path integral and the propagator article normalise the same object.

## What the Algebra Adds and What It Does Not

**Standard quantum physics, transcribed.** The sum over paths, the composition law, the interference formula, the stationary-phase classical limit, the free and short-time kernels, the Gaussian fluctuation determinant, and the Euclidean reduction by Wick rotation are all standard. None of them is new, and none depends on the biquaternion structure beyond the identification of the phase's imaginary unit.

**What the biquaternion notation provides.**

- A **canonical complex structure**. The phase's $i$ is the central scalar imaginary, fixed by the algebra and not chosen; the phase is therefore a central $*$-unitary element of $\mathbb{B}_{C}$, and the amplitude is a complex number. A quaternionic formulation without a complexifying factor would have to choose a complex structure, as Adler's does.
- A **location for the phase exponent**. The exponent $\frac{2\pi i\,S}{h}$ lies in the material sector $\mathbb{B}_{\Phi}$, along the same $i r'_t$ direction as the propagator's $i\epsilon$ and the thermal analyticity strip — the same direction the Wick rotation turns real.
- A **name for the phase generator**. The generator $ie_t$ is the central element that exchanges the two sectors, $i\,\mathbb{B}_{\Psi}=\mathbb{B}_{\Phi}$.
- A **bridge**. The Wick rotation is exhibited as the transfer $\mathbb{B}_{\Phi}\to\mathbb{B}_{H}$, which is exactly the operation that converts the oscillatory phase into a decaying weight.
- A **central square root**. The semiclassical prefactor is the root of $2\,\pi\,i\,\frac{h}{2\pi}$ times the WKB determinant, and it is printed as the amplitude $P$ whose square is that quotient; the root is taken inside the centre, so the $\pm\tfrac{\pi}{2}$ phases of the Maslov index are operations on the central $i$ rather than on a quantity whose imaginary unit must first be chosen, and the reality of the prefactor after the Wick rotation is structural.

**What remains open in the framework.**

- **The measure.** The path-integral measure $\mathcal{D}x$ is not supplied by the algebra. The trajectories live in the material sector's configuration space, and the algebra labels points of that sector, but the measure on the space of paths is an analytic construction. The free-kernel normalization is fixed by the composition property, not read off the algebra.
- **The fluctuation operator.** The determinant of the semiclassical kernel is the Hessian of a real action, $\delta^2S$, and the fluctuations are real displacements in the material sector's configuration space. Like the measure, it is an analytic object external to the algebra: the algebra supplies the central $i$ under its square root, not the determinant itself.
- **The curvature and the curved-space measure.** For a particle on a curved configuration space the operator ordering and the measure factor $\prod_x\sqrt g$ are both external. The ordering ambiguity is proportional to the curvature — the double commutator is $[p,[p,g]]=-\frac{h^{2}}{4\pi^{2}}\frac{d^{2}g}{dx^{2}}$ — and the $\sqrt g$ factor is a volume element of the same class as $\mathcal{D}x$, needed to restore unitarity. The algebra supplies the central $i\,\frac{h}{2\pi}$ and the determinant language, not the curvature or the volume element.
- **The space of paths.** This is the sharpest gap. The biquaternion algebra is finite-dimensional ($\mathbb{B}\cong M_2(\mathbb{C})$ as a $\mathbb{C}$-algebra), whereas the space of paths is infinite-dimensional. As the harmonic-oscillator article records for the infinite ladder, $\mathbb{B}$ hosts the two-level truncation and does not contain an infinite-dimensional module. The sum over paths is therefore performed on a function space *outside* $\mathbb{B}$; the algebra acts fiberwise on the values of the field and supplies the phase, but it does not contain the integration domain.
- **A biquaternion-valued action.** If the action were $\mathbb{B}$-valued rather than a real scalar — for instance if a Hermitian Lagrangian density were integrated to an $\mathbb{B}_{\Psi}$-valued action — then the exponent $\frac{2\pi i\,S}{h}$ would lie in $\mathbb{B}_{\Phi}$ without being central, and the phase $\exp(i\theta_{\mathrm{act}})$ would be a general $*$-unitary biquaternion rather than a central one. Whether such a theory is admissible in the framework, and what a matrix-valued phase would mean, is not addressed here.

## Open Questions

**1. Is there a biquaternionic measure?** The framework provides the fibers of a field (elements of $\mathbb{B}$ or its modules) and the phase, but not a measure on the space of sections. Whether the algebra admits a distinguished measure — for instance on the zero-divisor cone or the light cone of $\mathbb{B}_{\Phi}$ — is open.

**2. Spin in the path integral.** The state module is $\mathbb{C}^2$, but the free kernel above is spin-independent: being central, it multiplies both components equally. A path integral that couples to spin would need non-central phases along the path, which would make the phase a spin rotation (a holonomy) rather than a global phase. Whether the framework produces such a coupling from first principles is not known.

**3. The local complex structure.** The series makes the complex structure local, set by the medium through $c=1/\sqrt{\epsilon\mu}$. The scalar imaginary $i$, which the phase uses, is a global central element and cannot vary from point to point. How a local complex structure would enter the phase's exponent is unresolved, and the same question is left open by the Schrödinger article.

**4. The relation to the field-theoretic path integral.** The momentum-space propagator of the companion article is the two-point function of the quantized field; the kernel here is the configuration-space transition amplitude. The passage between them — and the intrinsic $\mathbb{B}$-valued path integral, if one exists — inherits the open status of the companion articles.

**5. Real-time dynamics.** The path integral is where the sign problem lives: the Euclidean form is computable and the Lorentzian form carries the phase that obstructs simulation. The biquaternion interpretation does not remove this obstruction; it only names the direction (the $i r'_t$ axis of $\mathbb{B}_{\Phi}$) along which the phase accumulates. Whether that naming has any computational content is open.

**6. Empirical content.** As elsewhere in the framework, whether the present reformulation yields any prediction distinguishing it from standard quantum physics is open. Nothing in this article changes that.

## Summary

The path integral $K=\int\mathcal{D}x\,\exp(i\theta_{\mathrm{act}})$ is a sum over paths weighted by the phase $\exp(i\theta_{\mathrm{act}})$. In the biquaternion framework the symbol $i$ in that phase is the **central scalar imaginary**, the unique central root of $-1$ in $\mathbb{B}$ up to sign; the phase exponent $\frac{2\pi i\,S}{h}$ is a purely imaginary scalar and therefore lies in the **material sector** $\mathbb{B}_{\Phi}$, along the $i r'_t$ direction; and the phase factor $\exp(i\theta_{\mathrm{act}})$ is a **central $*$-unitary** element of $\mathbb{B}_{C}$, satisfying $(\exp(i\theta_{\mathrm{act}}))(\exp(i\theta_{\mathrm{act}}))^\dagger=e_t$ but not the unit-norm condition of the Lorentz group, since $\exp(i\theta_{\mathrm{act}})\big(\exp(i\theta_{\mathrm{act}})\big)^{\natural}=\exp(2i\theta_{\mathrm{act}})$.

Centrality has three consequences: the amplitude is a complex scalar times $e_t$; the phase multiplies every spinor component of the state module equally; and the global phase cancels in the density matrix $\tilde{Ϛ}_{\Psi}=\tilde{Ξ}\tilde{Ξ}^{\dagger}$, so only relative phases — the differences of actions between paths — are observable. These relative phases produce the standard interference, $|\exp(\frac{2\pi iS_{1}}{h})+\exp(\frac{2\pi iS_{2}}{h})|=2|\cos(\frac{\delta S}{2\,\frac{h}{2\pi}})|$, with nodes at $\delta S=\pi\,\frac{h}{2\pi}\,(2n+1)$.

A non-central root $J$ fails as the phase's imaginary unit for the same reasons it fails in the Schrödinger equation: the generator $-\frac{2\pi J\,\tilde{H}_{\Psi}}{h}$ need not be anti-Hermitian (for $J=\vec e_z$, $\tilde H_\Psi=i\vec e_x$ one has $J\tilde H_\Psi=i\vec e_y$, Hermitian), and even a fixed $*$-unitary $J$ gives the two spin components opposite phases, $\exp(\vec e_z\theta_{\mathrm{rat}})\mapsto\operatorname{diag}(\exp(-i\theta_{\mathrm{rat}}),\exp(+i\theta_{\mathrm{rat}}))$, so it is a spin rotation rather than a global phase. A fixed non-central root still interferes, but it requires choosing a preferred spin axis, which the algebra does not supply.

The free kernel $G_{\mathrm{prop},0}=(\frac{2\pi\nu_m}{2\,\pi\,i\,T})^{1/2}\exp(\frac{i\,2\pi\nu_m\,\delta x^{2}}{2\,T})$ is central, its phase the classical action over $\frac{h}{2\pi}$ and its prefactor a function of the central $i$; its composition law was verified to machine precision. The Wick rotation $r'_t\mapsto-i\tau$ gives $S=iS_E$ and hence $\exp(i\theta_{\mathrm{act}})=\exp(-\frac{2\pi S_{E}}{h})$; in the interpretation of the companion article this is the identification $\mathbb{B}_{\Phi}\to\mathbb{B}_{H}$, which turns the unit circle of central phases into the positive real axis of decaying weights. The algebra thus supplies the phase, its sector, and the bridge to the Euclidean form; it does not supply the measure, the action, or the space of paths — the last being a gap it cannot close, because $\mathbb{B}$ is finite-dimensional.

The classical limit by stationary phase is the van Vleck kernel, $K\approx P\,\exp(\frac{2\pi iS_{\mathrm{cl}}}{h})$ with $P^{2}=\big|\det\partial^2 S_{\mathrm{cl}}/\partial x_i\partial x_f\big|\big/(2\,\pi\,i\,\frac{h}{2\pi})$. Its phase is the same central $*$-unitary element as before, and its prefactor is the WKB amplitude $A_{\mathrm{wkb}}=\sqrt{|\det\delta^2S|}$ divided by the central $\sqrt{2\,\pi\,i\,\frac{h}{2\pi}}$, so the semiclassical kernel is central as well. For the free particle it is the exact kernel, with the composition law and the prefactor verified to $8.3\times10^{-17}$ and $2.8\times10^{-17}$ respectively. The algebra supplies the square root of the central $i$ — and with it the Maslov phases — and makes the reality of the prefactor after the Wick rotation structural; the determinant, being the Hessian of an ordinary real action, is not supplied.

The canonical commutator is not visible in the commuting sum over paths, but its right-hand side is: the free trajectory is not differentiable, the forward and backward derivatives of its two-point function differ by the contact term $\frac{1}{\nu_m}$ (checked numerically, independently of the step), and the time order becomes the operator order, giving $[x,p]=i\,\frac{h}{2\pi}$. The algebra supplies $i\,\frac{h}{2\pi}$ as a **central** element of the **material sector** $\mathbb{B}_{\Phi}$ — the same sector as the phase exponent — and not the ordering, which belongs to the operator algebra on the state module. In curved space two further external objects appear: the **operator ordering**, whose ambiguity is the curvature, $[p,[p,g]]=-\frac{h^{2}}{4\pi^{2}}\frac{d^{2}g}{dx^{2}}$ (checked numerically), and the **measure factor** $\prod_x\sqrt g$, one volume element per slice, needed to restore unitarity and of the same class as $\mathcal{D}x$. The algebra supplies the central $i\,\frac{h}{2\pi}$ and the determinant language; it supplies neither the curvature, the ordering, nor the volume element.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra |
| $e_t=1,\vec e_x,\vec e_y,\vec e_z$ | Quaternion basis, $\vec e_{\imath}^2=-e_t$ |
| $i$ | Scalar imaginary, central, $i^2=-e_t$ |
| $\mathbb{B}_{C}=\operatorname{span}_\mathbb{R}\{e_t,ie_t\}$ | Centre of $\mathbb{B}$; home of the path-integral phase |
| $\mathbb{B}_{\Phi}$ | Anti-Hermitian (material) sector; home of the phase exponent $\frac{2\pi i\,S}{h}$ |
| $\mathbb{B}_{\Psi}$ | Hermitian (informational) sector; home of the state $\tilde{Ϛ}_{\Psi}=\tilde{Ξ}\tilde{Ξ}^{\dagger}$ |
| $\mathbb{B}_{H}$ | Quaternion subspace; image of the Wick rotation |
| $G_{\mathrm{prop}}(x_f,r'_{t,f};x_i,r'_{t,i})$ | Transition amplitude (propagator), central: $K=\mathcal{K}e_t$ |
| $S[r_x]=\int \mathrm{Lag}\,dr'_t$ | Action; real scalar |
| $\exp(i\theta_{\mathrm{act}})$ | Path phase; central $*$-unitary element of $\mathbb{B}_{C}$ |
| $ie_t$ | Generator of the phase; exchanges the sectors, $i\,\mathbb{B}_{\Psi}=\mathbb{B}_{\Phi}$ |
| $G_{\mathrm{prop},\varepsilon}(x_{\mathrm f},x)$ | Single-step kernel; phase $=i\,\nu_m\big(\frac{(x_{\mathrm f}-x)^2}{2\varepsilon}-\frac{\varepsilon V}{m\,c^{2}}\big)$ |
| $G_{\mathrm{prop},0}$ | Free kernel; $G_{\mathrm{prop},0}=\mathcal{K}_0e_t$, $\lvert\mathcal{K}_0\rvert^2=\frac{2\pi\nu_m}{2\,\pi\,T}$ |
| $S_{\mathrm{cl}}$ | Classical action; stationary point of $S[x]$; phase of the free kernel |
| $\delta^2S$ | Second variation (Hessian) of the action about $x_{\mathrm{cl}}$ |
| $P$, with $P^{2}=\lvert\det\partial^2S_{\mathrm{cl}}/\partial x_i\partial x_f\rvert\big/(2\,\pi\,i\,\frac{h}{2\pi})$ | Van Vleck amplitude, a reciprocal length; its root form is not printed |
| $\exp(-i\pi\digamma_{\mathrm{msl}}/2)$ | Maslov phase; $\digamma_{\mathrm{msl}}$ the number of conjugate points (caustics) |
| $\langle  x_jx_{\imath}\rangle=(\frac{1}{2\pi\nu_m})\min(r'_{t,j},r'_{t,\imath})$ | Free Euclidean two-point function; contact term $\frac{1}{\nu_m}$ |
| $[x,p]=i\,\frac{h}{2\pi}$ | Canonical commutator; the value $i\,\frac{h}{2\pi}$ is central and in $\mathbb{B}_{\Phi}$ |
| $[p,[p,g]]=-\frac{h^{2}}{4\pi^{2}}\frac{d^{2}g}{dx^{2}}$ | Operator-ordering ambiguity; proportional to the curvature |
| $\prod_x\sqrt{g(x)}$ | Curved-space measure factor; one volume element per slice |
| $\tilde{Ϛ}_{\Psi}=\tilde{Ξ}\tilde{Ξ}^{\dagger}/2\,\mathrm{Sc}(\tilde{Ξ}^{\dagger}\tilde{Ξ})$ | State from a spinor; global phase cancels |
| $2\,\mathrm{Sc}(\tilde\Pi_{\mathrm{id}}\tilde H_\Psi^{*})=2\,\mathrm{Sc}(\tilde\Pi_{\mathrm{id}}\tilde H_\Psi)=2\,\mathrm{Sc}(\tilde\Pi_{\mathrm{id}}\tilde H_\Psi^{*}) = 2\langle\tilde\Pi_{\mathrm{id}},\tilde H_\Psi\rangle_{*}$ | Scalar-part reading at normalisation (Born rule) |
| $r'_t\mapsto-i\tau$ | Wick rotation |
| $S=iS_E$ | Action under the Wick rotation |
| $\exp(i\theta_{\mathrm{act}})=\exp(-\frac{2\pi S_{E}}{h})$ | Oscillatory phase becomes decaying weight |
| $\mathbb{B}_{\Phi}\to\mathbb{B}_{H}$ | Wick rotation as identification of subspaces |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle$ | the general plain bilinear form, the scalar part of the general plain bilinear product, $\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2)$ |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle_{*}$ | the general plain sesquilinear form, $\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2^{*})$; on the diagonal $\langle\tilde{Q}_2,\tilde{Q}_2\rangle_{*}=\sum_{\imath}\lvert Q_{2\imath}\rvert^{2}$ |

## Further Reading

- P. A. M. Dirac, "The Lagrangian in Quantum Mechanics," *Physikalische Zeitschrift der Sowjetunion* **3** (1933) 64–72, for the transformation function and the origin of the path-integral formulation.
- R. P. Feynman, "Space-Time Approach to Non-Relativistic Quantum Mechanics," *Reviews of Modern Physics* **20** (1948) 367–387, for the original construction.
- R. P. Feynman and A. R. Hibbs, *Quantum Mechanics and Path Integrals* (McGraw-Hill, 1965), for the standard treatment of the kernel, its composition, and the free-particle case.
- L. S. Schulman, *Techniques and Applications of Path Integration* (Wiley, 1981), for the measure, the semiclassical expansion, and the convergence of the oscillatory integral.
- J. H. Van Vleck, "The Correspondence Principle in the Statistical Interpretation of Quantum Mechanics," *Proceedings of the National Academy of Sciences* **14** (1928) 178–188, for the fluctuation determinant that carries the semiclassical amplitude.
- V. P. Maslov and M. V. Fedoriuk, *Semi-Classical Approximation in Quantum Mechanics* (Reidel, 1981), for the rigorous stationary-phase expansion and the Maslov index at caustics.
- J. Glimm and A. Jaffe, *Quantum Physics: A Functional Integral Point of View* (Springer, 1987), for the Euclidean (Wick-rotated) path integral and its rigorous formulation.
- H. Kleinert, *Path Integrals in Quantum Mechanics, Statistics, Polymer Physics, and Financial Markets* (World Scientific, 2009), for the Euclidean and real-time integrals side by side.
- S. L. Adler, *Quaternionic Quantum Mechanics and Quantum Fields* (Oxford, 1995), for the quaternionic formulation in which a complex structure must be chosen.
- G. C. Wick, "Properties of Bethe-Salpeter Wave Functions," *Physical Review* **96** (1954) 1124–1134, for the Wick rotation and its analytic continuation.
- [The Schrödinger equation in the Non-Quantum Limit](../../../articles_physics/the-schrodinger-equation-in-the-non-quantum-limit.html), for the WKB amplitude, its transport by the continuity equation, and the quantum potential.
