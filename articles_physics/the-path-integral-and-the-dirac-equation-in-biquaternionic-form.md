# __The Path Integral and the Dirac Equation in Biquaternionic Form__

----> <a href="../articles_physics_simplified/the-path-integral-and-the-dirac-equation-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The path integral is the third formulation of quantum physics, alongside the operator formulation and the wave-equation formulation. For a particle of spin $\tfrac12$ it presents a difficulty that the scalar case does not: the Dirac operator is first order, and a path integral whose phase is a sum over a Lagrangian is naturally a device for a second-order operator. The history of the subject is the history of two complementary resolutions of that difficulty. Feynman's original "checkerboard" builds the first-order structure into a discrete lattice of directed paths. The proper-time and worldline formulation applies the first-order operator to a scalar path integral, or generates it from an additional odd degree of freedom on the worldline.

This article develops the biquaternionic interpretation of both. The square of the biquaternionic Dirac operator is the d'Alembertian — the companion article *Klein–Gordon from the Dirac Square in Biquaternionic Form* derives it — so the Dirac propagator is obtained from the scalar path integral by applying the first-order operator. The spin is carried by an integral over an odd variable for a reason the algebra states in one line: a single odd variable is not an element of $\mathbb{B}$ and a pair of them is, because the algebra has no odd part, and the even part of the envelope is the algebra itself. The two statements are the two halves of one algebraic fact. The derivative term is one element of the algebra and the spin weight is another, and the first order of the equation is the pairing of the two.

Three boundaries are respected. The Klein–Gordon path integral and the scalar propagator belong to the spin-$0$ subcategory and are cited, not re-derived. The spin-half path integral and the fermionic field path integral are different objects: the former is the non-relativistic spinning path integral and the latter is the quantised-field integral belonging to *Biquaternion Universe Quantum Fields*; neither is the single-particle Dirac path integral treated here. The general apparatus of the d'Alembertian and its Green's functions belongs to *the generalities*.

The conventions are the series conventions, and they are cited here and not developed. The algebra, its four units and the central scalar imaginary are those of *Algebra and Element Conventions*, §*The Algebra and Its Basis* and §*The Base and Its Units*: $e_t$ is the unit of the algebra and $i$ is central. The gradient $\tilde\nabla_\Phi$, its quaternion conjugate $(\tilde\nabla_\Phi)^{\natural}$ and the d'Alembertian $\Box_\Phi$ are those of *Operator and Calculus Conventions*, §*The Gradient*. The chiral pair is written as the two first-order lines of §*The Two First-Order Equations and Their Symbol*, each composed with the conjugate of the other giving $\Box_\Phi$, and no letter gathers the two. The coordinates $x_{\imath}=(x_0,x_1,x_2,x_3)$, the material sector $\mathbb{B}_{\Phi}$ and its interval $-{r'_{t}}^2+r_x^2+r_y^2+r_z^2$, whose one minus is the square of the $i$ in $Q_t=i q'_t$, are those of *Frame and Metric Conventions*, §*The $\mathbb{B}_{\Phi}$ Frame*, and the four-momentum element $\tilde{P}_{\Phi}$ is that of *Algebra and Element Conventions*, §*The Four-Vectors and the Currents*.

The dynamics is the chiral pair.

$$
\tilde\nabla_\Phi\tilde{Ξ}_{R} = 2\pi\nu_m\tilde{Ξ}_{L}, \qquad
(\tilde\nabla_\Phi)^{\natural}\tilde{Ξ}_{L} = 2\pi\nu_m\tilde{Ξ}_{R}, \qquad
\nu_m=\frac{mc}{h},
$$

with massless limit $\tilde\nabla_\Phi\tilde{Ξ} = 0$. Both lines act from the left, the conjugation $\natural$ separates them, and no glyph names a side (*Operator and Calculus Conventions*, §*The Two Sides and the Renaming Theorem*). Every coordinate form of the pair is the standard Dirac equation and is not a second dynamics. The field is one element of $\mathbb{B}$ with two parts, one for each letter of the pair, and the mass is the central coefficient that relates them; it takes no part into the other, since a coefficient multiplying on the left keeps the value.

Two different equations carry the name of Dirac, and this article uses one of them. The first is the one-sided pair displayed above: both gradients act by left multiplication and keep the value, and the mass is the central coefficient $\nu_m$ that relates the two components; it is off-diagonal in the pair, since each line joins a component of one letter to a component of the other, and it moves no value across, since a central coefficient multiplying on the left keeps it. The second is the two-sided form of *The Dirac Equation in Biquaternionic Form*, a single equation on $\mathbb{B}$ in which the derivative acts from the left and the mass by right multiplication through the fixed direction $\vec e_z$. The two are the same field read through the dictionary of that article, and they are not the same operator; the difference is exactly the difference between a one-sided and a two-sided action. Every statement below is about the one-sided pair, and the path integral is built for it.

The worldline parameter is $\tau$ and the proper time $T$. The material position is $\tilde R_\Phi = i r'_t\,e_t + r_x\,\vec e_x + r_y\,\vec e_y + r_z\,\vec e_z \in \mathbb{B}_{\Phi}$, with real coordinates $x_0 = r'_{t}$ and $r_{\imath}$ on the three spatial directions (*Frame and Metric Conventions*, §*The $\mathbb{B}_{\Phi}$ Frame*), so that $Q_t=i q'_t$.

The same integral in the other coordinates is the companion article. *The Path Integral and the Dirac Equation in Biquaternionic Polar Variables* substitutes the complete polar decomposition $\tilde\Xi=\varrho\,e^{i\theta_{\mathrm{pha}}}\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$ into the integral developed here, and reads which of the word's eight parameters a path carries, where the four factors of the kernel come from, and where the polar form fails. It constructs no second integral and adds no prediction; it is this propagator, read in the coordinates of *The Dirac Equation in Biquaternionic Polar Variables*. Nothing below depends on that reading.

## The Dirac Propagator and the Square

The object the path integral must compute is the Feynman propagator of the pair. Its two components are the amplitudes for the two letters of the pair, and each component is an element of the algebra: no array enters, and the pair is what the algebra's own product acts on.

The two symbols. A plane wave of the pair is $\tilde{Ξ}(x) = \tilde{Ξ}_{\mathrm{amp}}\exp(-i\theta_{\mathrm{pwp}})=\tilde{Ξ}_{\mathrm{amp}}\exp\!\big(i\,\mathrm{Sc}(\tilde\Upsilon_{\Phi}\tilde R_{\Phi}^{\natural})\big)$, with $p\cdot x = p_0x_0 - \vec p\cdot\vec r$, $p_0 = E/c$ and $\tilde\Upsilon_{\Phi}=\frac{\tilde P_{\Phi}}{h}$; the two exponents are one number, since $\frac{p\cdot x}{h}=-\mathrm{Sc}(\tilde\Upsilon_{\Phi}\tilde R_{\Phi}^{\natural})$. The momentum element is $\tilde{P}_{\Phi}$, and its norm is the mass-shell scalar,

$$
\langle\tilde{P}_{\Phi}\rangle_{\natural} = \tilde{P}_{\Phi}\tilde{P}_{\Phi}^{\natural} = N,
\qquad
N = -p_0^{2} + p_1^{2} + p_2^{2} + p_3^{2} .
$$

Here $\theta_{\mathrm{pwp}}:=\frac{2\pi p\cdot x}{h}=\omega_{\vec p}r'_t-\vec p\cdot\vec r$ is the plane-wave angle in momentum notation: $p$ and $x$ are real, so the exponent is $i$ times a real number and the mode factor is a phase of modulus one.

The gradient and its conjugate act on the plane wave by left multiplication by the two symbols,

$$
\tilde\nabla_\Phi\,e^{-i\theta_{\mathrm{pwp}}} = 2\pi i\tilde\Upsilon_{\Phi}\,e^{-i\theta_{\mathrm{pwp}}},
\qquad
(\tilde\nabla_\Phi)^{\natural}\,e^{-i\theta_{\mathrm{pwp}}} = 2\pi i\tilde\Upsilon_{\Phi}^{\natural}\,e^{-i\theta_{\mathrm{pwp}}},
$$

a derived form: the time derivative of the phase is $-ik_{t}^{\prime}$ and the spatial derivative $+ik_{\imath}$, the two coordinates of $\tilde\Upsilon_{\Phi}$ and nothing else, with $\nu_t^{\prime}=\frac{p_0}{h}=\frac{E}{h\,c}$ and $\nu_{\Phi k}=\frac{p_{\imath}}{h}$; on the material sector the time derivative of the gradient is read with $\partial/\partial R_t = -i\,\partial/\partial x_0$ (*Operator and Calculus Conventions*, §*The Gradient*). The product of the two symbols is the symbol of the d'Alembertian,

$$
2\pi i\tilde\Upsilon_{\Phi}\,2\pi i\tilde\Upsilon_{\Phi}^{\natural} = -\langle\tilde\Upsilon_{\Phi}\rangle_{\natural} = -\frac{(2\pi)^{2} N}{h^{2}} .
$$

The sign bookkeeping is the whole of that line. The two factors of $i$ multiply to $-1$ and the norm is $N$, so the product of the two symbols is the mass-shell scalar itself. Either order gives the same product, because the norm of an element is central: the sign with which the momentum is contracted is a labelling convention and not something the square can see.

The pair on a plane wave. Substituting the symbols into the two lines gives

$$
2\pi i\tilde\Upsilon_{\Phi}\,\tilde{Ξ}_{\mathrm{amp},R} = 2\pi\nu_m\tilde{Ξ}_{\mathrm{amp},L},
\qquad
2\pi i\tilde\Upsilon_{\Phi}^{\natural}\,\tilde{Ξ}_{\mathrm{amp},L} = 2\pi\nu_m\tilde{Ξ}_{\mathrm{amp},R} ,
$$

and eliminating one part returns the mass shell, $\tilde\Upsilon_{\Phi}\tilde\Upsilon_{\Phi}^{\natural}=-\nu_m^{2}$, that is $N=-m^{2}c^{2}$, since $\tilde\Upsilon_{\Phi}^{\natural}\tilde\Upsilon_{\Phi} = \langle\tilde\Upsilon_{\Phi}\rangle_{\natural}$.

The propagator. The Green kernel of the pair solves the two lines with a source, and on a plane wave its two components are

$$
\mathcal S_L = \frac{\tilde\Upsilon_{\Phi} - 2\pi i\nu_m}{4\pi^{2}\nu_m^{2} + \langle\tilde\Upsilon_{\Phi}\rangle_{\natural}},
\qquad
\mathcal S_R = \frac{\tilde\Upsilon_{\Phi}^{\natural} - 2\pi i\nu_m}{4\pi^{2}\nu_m^{2} + \langle\tilde\Upsilon_{\Phi}\rangle_{\natural}} .
$$

The numerator of the $L$ component is the wave number and the numerator of the $R$ component its conjugate; the denominator vanishes exactly on the mass shell, and that assignment is the one that satisfies both lines, since

$$
2\pi i\tilde\Upsilon_{\Phi}\,\mathcal S_R - 2\pi\nu_m\mathcal S_L = i,
\qquad
2\pi i\tilde\Upsilon_{\Phi}^{\natural}\,\mathcal S_L - 2\pi\nu_m\mathcal S_R = i .
$$

Each line is verified in one step: $2\pi i\tilde\Upsilon_{\Phi}(\tilde\Upsilon_{\Phi}^{\natural}-2\pi i\nu_m) = i\langle\tilde\Upsilon_{\Phi}\rangle_{\natural}+2\pi\nu_m\tilde\Upsilon_{\Phi}$ and $\nu_m(\tilde\Upsilon_{\Phi}-i\nu_m)=\nu_m\tilde\Upsilon_{\Phi}-i\nu_m^{2}$, so the difference is $i(\langle\tilde\Upsilon_{\Phi}\rangle_{\natural}+\nu_m^{2})$ over the same denominator, which is $i$. The form written is $\frac{h}{2\pi}$ times the momentum-space expression $(\tilde P_{\Phi}-imc)/(N+m^{2}c^{2})$, since $\tilde\Upsilon_{\Phi}=\frac{\tilde P_{\Phi}}{h}$ and $N+m^{2}c^{2}=\frac{h^{2}}{4\pi^{2}}(4\pi^{2}\nu_m^{2}+\langle\tilde\Upsilon_{\Phi}\rangle_{\natural})$: the two differ by the constant $\frac{h}{2\pi}$ of the wave-number normalisation and by nothing else, and they have the same pole.

Two factors of $i$ do different work and neither is redundant. The $i$ of the numerator is the normalisation of the Green's function, fixed by the right-hand side. The $i$ inside each symbol fixes the sign of the squared operator: the symbols are $2\pi i\tilde\Upsilon_{\Phi}$ and $2\pi i\tilde\Upsilon_{\Phi}^{\natural}$, their product is $-\langle\tilde\Upsilon_{\Phi}\rangle_{\natural}=-N/\frac{h^{2}}{4\pi^{2}}$, and without the two factors of $i$ the product would be the norm $\langle\tilde\Upsilon_{\Phi}\rangle_{\natural}=N/\frac{h^{2}}{4\pi^{2}}$ and the denominator would have the wrong sign.

The propagator satisfies

$$
\tilde\nabla_\Phi\mathcal S_R-2\pi\nu_m\mathcal S_L=i\,\delta^{(4)}\!\left(\tilde R_\Phi-\tilde R_{\Phi,2}\right),
\qquad
(\tilde\nabla_\Phi)^{\natural}\mathcal S_L-2\pi\nu_m\mathcal S_R=i\,\delta^{(4)}\!\left(\tilde R_\Phi-\tilde R_{\Phi,2}\right),
$$

the two lines with a source of unit strength. Each term carries the dimension of a wave number, the gradients and $\nu_m$ alike, so the two terms of a line add without a dimensional mismatch; the $\delta^{(4)}$ is the four-dimensional delta of the material four-position measured in metres, and the Fourier measure $d^4p/h^{4}$ of the display below is its matching transform, so the powers close on both sides. The powers, written out once: $\mathcal G_F$ carries $L^{-2}$, the bracket $\tilde\nabla_\Phi+2\pi\nu_m$ carries $L^{-1}$, so $\mathcal S_L$ and $\mathcal S_R$ carry $L^{-3}$, and a second application of the bracket carries $L^{-4}$, the dimension of the $\delta^{(4)}$ on the right-hand side. Each line composed with the conjugate of the other is scalar,

$$
(\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi\mathcal S_R = \Box_\Phi\,\mathcal S_R,
\qquad
\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}\mathcal S_L = \Box_\Phi\,\mathcal S_L,
$$

the composition of two left multiplications by the two gradients, whose product is central (*Operator and Calculus Conventions*, §*The Gradient*). In symbols that is the identity $2\pi i\tilde\Upsilon_{\Phi}\,2\pi i\tilde\Upsilon_{\Phi}^{\natural} = -N/\frac{h^{2}}{4\pi^{2}}$; the operator is $\Box_\Phi=\sum_{\imath}\partial^2/\partial R_{\imath}^2$, and on the material reading, $Q_t=i q'_t$ and $Q_{\imath}=q_{\imath}$, it is $\Delta_\Phi - \partial^2/\partial x_0^2$, with $\Delta_\Phi$ the Laplacian in the three real spatial coordinates. The square is therefore the series' own scalar operator and not a second one, and that is what makes the first-order operator a square root.

This is standard relativistic quantum physics (see the Further Reading); the companion article *The Feynman Propagator in Biquaternionic Form* treats the same object in the biquaternion framework. Two structural facts are needed here.

The propagator is the scalar kernel acted on by the first-order operator. Write

$$
\mathcal{G}_F(x-x_2) = \int\frac{d^4p}{h^{4}}\,
-\frac{i\,h^{2}}{(2\pi)^{2} N + m^{2}c^{2} - i\epsilon}\,
\exp(-i(p\cdot(x-x_2))\frac{2\pi}{h}),
\qquad
\left(\Box_\Phi - 4\pi^{2}\nu_m^{2}\right)\mathcal{G}_F = i\,\delta^{(4)},
$$

for the scalar (Klein–Gordon) Feynman propagator, the spin-$0$ object of the companion subcategory. It carries the same $i$ as $\mathcal S$, so the two kernels have one and the same Green's-function normalisation and differ by the first-order operator alone. Since $\Box_\Phi$ acts on the exponential as multiplication by $-N/\frac{h^{2}}{4\pi^{2}}$, the difference is exactly that operator, and formally

$$
\boxed{\;\mathcal S_L = \left(\tilde\nabla_\Phi + 2\pi\nu_m\right)\mathcal{G}_F,
\qquad
\mathcal S_R = \left((\tilde\nabla_\Phi)^{\natural}+ 2\pi\nu_m\right)\mathcal{G}_F\;}
$$

which is the Green kernel of the pair as *Operator and Calculus Conventions*, §*The Two First-Order Equations and Their Symbol* states it. The verification is the one-line algebra of the pair,

$$
(\tilde\nabla_\Phi)^{\natural}\bigl(\tilde\nabla_\Phi+2\pi\nu_m\bigr)\mathcal{G}_F
-2\pi\nu_m\bigl((\tilde\nabla_\Phi)^{\natural}+2\pi\nu_m\bigr)\mathcal{G}_F
= \left(\Box_\Phi-4\pi^{2}\nu_m^{2}\right)\mathcal{G}_F ,
$$

the two mass-gradient terms cancelling because each of them carries the same gradient, and $\Box_\Phi-4\pi^{2}\nu_m^{2}$ being the operator that $\mathcal{G}_F$ inverts. The Dirac propagator is therefore the Klein–Gordon propagator with the first-order operator applied; if the scalar kernel is available as a path integral, the Dirac propagator is available from it by a differential operation. This is one of the two standard resolutions of the first-order problem, and it is the one the biquaternion algebra states most directly: the inverse of the first-order operator is the conjugate first-order operator times the inverse of its square, and its square is central.

The propagator is not one path integral with one phase. The worldline proper-time representation makes the same point in a Lorentz-invariant way. Since

$$
\frac{-i}{N + m^{2}c^{2} - i\epsilon}
= \int_0^\infty dT\,\exp\left(iT\left(-\bigl(N + m^{2}c^{2}\bigr) + i\epsilon\right)\frac{2\pi}{h}\right),
$$

the scalar propagator is the integral over a proper time $T$ of a kernel $\langle x_2|\exp(i \frac{h}{2\pi} T(\Box_\Phi - 4\pi^{2}\nu_m^{2}))|x\rangle$, and that kernel is a sum over worldlines,

$$
\mathcal{G}_F(x,x_2) = \int_0^\infty dT\int_{x(0)=x}^{x(T)=x_2}\mathcal{D}x(\tau)\;
\exp(i\theta_{\mathrm{act}}),
\qquad
S_0[x] = \int_0^T d\tau\left(\frac{1}{4}\sum_{\imath}\frac{dR_{\imath}}{d\tau}\frac{dR_{\imath}}{d\tau} - h^{2}\nu_m^{2}\right),
\qquad  h^{2}\nu_m^{2}=m^{2}c^{2},
$$

up to the standard normalisation of the measure and the einbein choice of representative. The tangent is read in the complex coordinate, $Q_t=i q'_t$ and $Q_{\imath}=q_{\imath}$, so that for a straight worldline

$$
\sum_{\imath}\frac{dR_{\imath}}{d\tau}\frac{dR_{\imath}}{d\tau} = -\frac{(x-x_2)^2}{T^2},
\qquad
(x-x_2)^2 = (x_0-x_2^0)^2 - \left|\vec r-\vec r_2\right|^2 ,
$$

**The sign in the time slot is not a convention.** $R_t=ir'_t$ gives $\dot R_t^{2}=-(\dot r'_t)^{2}$, so the time direction enters the sum with the sign opposite to the three spatial ones, and $\sum_{\imath}\dot R_{\imath}\dot R_{\imath}$ is minus the Lorentzian square of the tangent. The kinetic term is negative along the time direction because the temporal coordinate is the imaginary one, and that is the whole of the sign bookkeeping of the proper-time exponent.

writing $\vec r = r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z$ for the vector part of the position, and the phase reduces to $\exp\left(-\frac{i}{h}\left[\frac{(x-x_2)^2}{4T} + \frac{h^{2}}{4\pi^{2}}\nu_m^{2} T\right]\right)$; this is the sign that the explicit free kernel of the next section displays. The Dirac propagator is then $\left(\tilde\nabla_\Phi + 2\pi\nu_m\right)\mathcal{G}_F$ in the first component and $\left((\tilde\nabla_\Phi)^{\natural}+ 2\pi\nu_m\right)\mathcal{G}_F$ in the second. The worldline is a curve in the material sector $\mathbb{B}_{\Phi}$: its tangent is a material four-velocity, and the phase $S_0$ is central. This is the biquaternion content of the scalar worldline: a central phase over a material curve.

The angle is $\theta_{\mathrm{act}}=\frac{2\pi \mathrm{Re}\,S}{h}$: the real part of the action is taken before dividing by $\frac{h}{2\pi}$, so the angle is real.

The deficiency of this representation is that the spin is nowhere to be seen until the differential operator is applied at the end. The second resolution supplies the spin directly.

## The Free Kernel, Explicitly

It is worth evaluating the scalar worldline kernel in the free case, because the calculation is the whole content of the proper-time method and fixes the sense in which a first-order object is a square root. The proper-time kernel is the Fourier transform

$$
\mathcal{G}_F(x,x_2) = \int_0^\infty dT\int\frac{d^4p}{h^{4}}\,
\exp\left(iT\left(-\bigl(N + m^{2}c^{2}\bigr) + i\epsilon\right)\frac{2\pi}{h}\right)\,\exp(-i(p\cdot(x-x_2))\frac{2\pi}{h}),
$$

where the $i\epsilon$ prescription makes the $T$-integral converge at large $T$. The $p$-integral is a Gaussian: completing the square in each of the four components gives the standard free kernel

$$
\mathcal{G}_F(x,x_2) = \int_0^\infty dT\;\mathcal{N}(T)\;
\exp\left(-\frac{i}{h}\left[\frac{(x-x_2)^2}{4T} + h^{2}\nu_m^{2} T\right]\right),
$$

with $\mathcal{N}(T)$ the standard Gaussian normalisation $\propto T^{-2}$, whose precise constant depends on the measure convention and is not needed below. Three features of this expression carry the physics.

- The proper time $T$ is the Schwinger parameter, and the exponent is the classical action of a relativistic free particle, $\frac{(x-x_2)^2}{4T}$ being the kinetic term and $h^{2}\nu_m^{2}T=m^{2}c^{2}T$ the mass term, both in units of action; the path integral over $x(\tau)$ is the statement that the exponent is extremised by a straight line, with the fluctuations around it producing the prefactor.
- The mass is a constant in the exponent. There is no spin and no algebra-valued weight: $\mathcal{G}_F$ is a scalar, and it obeys $(\Box_\Phi - 4\pi^{2}\nu_m^{2})\mathcal{G}_F = i\delta^{(4)}$ up to the measure convention.
- The first-order structure enters only through the differential prefactor. The Dirac propagator is obtained by applying $\left(\tilde\nabla_\Phi + 2\pi\nu_m\right)$ to $\mathcal{G}_F$, which is why the spin is invisible until that operation is performed.

The same proper-time integral is the bridge to the worldline of the next section: replacing the constant mass by a general worldline interaction, and adding the odd variables, converts this scalar kernel into the algebra-valued kernel of the pair.

Two limits are read in the polar companion. At $\nu_m=0$ the components reduce to the two gradients applied to the massless scalar kernel, $\mathcal S_L\propto\tilde R_\Phi\langle\tilde R_\Phi\rangle_{\natural}^{-2}$ and $\mathcal S_R\propto\tilde R_\Phi^{\natural}\langle\tilde R_\Phi\rangle_{\natural}^{-2}$, whose singular support is the light cone $\langle\tilde R_\Phi\rangle_{\natural}=0$. For small $\frac{h}{2\pi}$ the worldline integral is the van Vleck determinant times the phase $e^{\frac{2\pi iS_{\mathrm{cl}}}{h}}$ times the spin transport, and *The Path Integral and the Dirac Equation in Biquaternionic Polar Variables* reads those three factors as the scale, the angle and the rotor of the kernel's polar word. Neither limit is used below.

## The Spinning Worldline and the Spin Factor

The worldline that generates the Dirac propagator itself, rather than the Klein–Gordon kernel it acts on, carries an additional odd (Grassmann) degree of freedom $\tilde{Ξ}_{\imath}(\tau)$ at each point. The standard supersymmetric worldline action is

$$
S[x,\tilde{Ξ}] = \int_0^T d\tau\left[
\frac{1}{4}\sum_{\imath}\frac{dR_{\imath}}{d\tau}\frac{dR_{\imath}}{d\tau}
+ \frac{i}{2}\sum_{\imath}\tilde{Ξ}_{\imath}\frac{d\tilde{Ξ}_{\imath}}{d\tau}
- 4\pi^{2}\nu_m^{2}
\right],
$$

with both quadratic terms read on the same four slots and carrying the same signs: the tangent takes its sign from the square of the $i$ in $Q_t=i q'_t$ and the odd pair from the weight below, and the tangent and the odd pair are the two halves of one supersymmetric pair, which is why the same signs appear twice. Each half contributes its own kinetic term, the bosonic one from the tangent and the fermionic one from the odd variables.

The odd pair carries the anticommutation of the worldline. The odd variables are fixed by the symmetric pairing of the worldline action,

$$
\tilde{Ξ}_{\imath}\tilde{Ξ}_{\jmath} + \tilde{Ξ}_{\jmath}\tilde{Ξ}_{\imath} = -\tfrac12 \varepsilon_{\imath}\delta_{\imath\jmath}\,e_t ,
$$

with the unit $e_t$ of the algebra in place of the identity of the older display, and this is the whole of their definition: the right-hand side carries the weight and the unit and nothing else. The central $i$ sits in the kinetic term of the worldline action and not in this relation, so the odd sector carries the signs of the bosonic sector, the time slot negative and the three spatial slots positive, written as the negative of the plain weight.

The odd pair closes on the algebra. A single odd variable is not an element of $\mathbb{B}$: the algebra has no odd part, and every element of it commutes with the central coefficients. The products of an even number of odd variables are even, and they close under multiplication; they span an algebra of real dimension eight, and that algebra is $\mathbb{B}$ — the even part of the envelope is the algebra, and the odd part is a second copy of it that the algebra does not contain (*Biquaternion Versors and the Orthogonal Group*, §*The Two Slots of the Envelope*). In the algebra itself the closure is visible on the units: a product of two units is invertible up to sign, since $e_te_t$ and $\vec e_{\imath}\vec e_{\imath}$ are $\pm e_t$, $e_t\vec e_{\imath}$ and $\vec e_{\imath} e_t$ are $\pm\vec e_{\imath}$, and $\vec e_j\vec e_{\imath}$ with distinct spatial indices is the third unit. The four units span the algebra, of complex dimension four, and that dimension is the one the older counting reports.

The path integral over the odd variables, with the boundary condition appropriate to the object computed, is a **spin factor** $\mathcal{F}[x]$ multiplying the scalar measure:

$$
\boxed{\;\mathcal S(x,x_2) = \int_0^\infty dT\int\mathcal{D}x\;\mathcal{F}[x]\,\exp(i\theta_{\mathrm{act}})\;}
$$

with the spin factor

$$
\mathcal{F}[x] = \int_{\text{b.c.}}\mathcal{D}\tilde{Ξ}\;
\exp\left(-\frac{1}{2}\int_0^T d\tau\;\sum_{\imath}\tilde{Ξ}_{\imath}\frac{d\tilde{Ξ}_{\imath}}{d\tau}\right).
$$

The exponent of $\mathcal{F}$ carries no $i$, and the reason is the product of two of them: the action contributes $\frac{i}{2}\sum_{\imath}\tilde{Ξ}_{\imath}\frac{d\tilde{Ξ}_{\imath}}{d\tau}$, the weight is the exponential of $i$ times the action, and $i\cdot i = -1$. Written with the two $i$'s kept apart, the spin factor is $\exp\left(i\int_0^T d\tau\,\frac{i}{2}\sum_{\imath}\tilde{Ξ}_{\imath}\frac{d\tilde{Ξ}_{\imath}}{d\tau}\right)$; multiplied out, it is $\exp\left(-\frac{1}{2}\int_0^T d\tau\,\sum_{\imath}\tilde{Ξ}_{\imath}\frac{d\tilde{Ξ}_{\imath}}{d\tau}\right)$, which is real. It is bilinear in the odd variables, so its expansion is a sum of products of pairs, and a pair corresponds to an element of the algebra, a product of two units being an invertible element up to sign: the weight the odd integral produces is an element of $\mathbb{B}$.

The complete worldline path integral, with the correct measure, reproduces the propagator $\mathcal S$; this is the Berezin–Marinov / Brink–Di Vecchia–Howe construction, and it is standard. The same construction in a background electromagnetic field replaces the free kinetic term by the minimally coupled one and produces the spin factor quoted in the literature, with the sign conventions of the cited works; twice the scalar part of the same object is the closed-worldline weight and belongs to the next section.

### The Biquaternion Interpretation of the Spin Factor

The spin factor is where the algebra sits, and its structure is the reason the odd variable carries the spin.

**A pair of odd variables is an element, and a single one is not.** The algebra carries no odd part: every element is even in the Grassmann sense, because the central coefficients commute with it. The oddness therefore lives in the variable and not in the algebra, and the weight is where it disappears: the exponent of $\mathcal{F}$ is bilinear, so each term of its expansion is a pair, and a pair is an element of the algebra, since a product of two units is invertible up to sign. The weight is an element of $\mathbb{B}$ and acts on the field by left multiplication. The transport of the field along the worldline is a multiplication by that element, and the algebra is not an auxiliary description of the spin: it is the algebra of the pairs.

The spin factor is the path-ordered product of the elements at the successive points. Order by order, $\mathcal{F}[x]$ is a sum of elements: the unit, then the products of two units, then of four. Each instant of the worldline contributes an element and the product is path ordered, because the elements at different instants do not commute. The exponent therefore grows one factor of the algebra per pair of odd variables, and the whole transport is a product of elements multiplying the field on the left.

The square of the operator is the scalar path integral. The worldline action has a bosonic kinetic term and a fermionic one, and integrating out the odd variables returns the weight that the first-order equation adds. The statement that the Dirac propagator is the Dirac operator applied to the scalar kernel, and the statement that a pair of odd variables is an element of the algebra, are two faces of the same relation: the odd variable is the spin and the pair is the algebra, so squaring the first-order operator removes the odd variable and returns the scalar operator whose path integral is $\mathcal{G}_F$.

## The Spin Factor in a Background Field

The spin factor earns its name in a background electromagnetic field, and the calculation shows how the algebra organises the result. Minimal coupling adds the connection term $\sum_{\imath} qA_{\imath}(x)\frac{dx_{\imath}}{d\tau}$ to the worldline action,

$$
S[x] = \int_0^T d\tau\left[\frac{1}{4}\sum_{\imath}\frac{dR_{\imath}}{d\tau}\frac{dR_{\imath}}{d\tau} - 4\pi^{2}\nu_m^{2} + \sum_{\imath} qA_{\imath}(x)\frac{dx_{\imath}}{d\tau}\right],
$$

and the odd kinetic term is unchanged. The coupling is through the pair of two units, contracted with the field strength. The six generators are written once, the three of a time index and a spatial one and the three of two spatial indices:

$$
\tilde\Sigma_{\Psi,0k} = i\vec e_{\imath},
\qquad
\tilde\Sigma_{\Psi,jk} = \vec e_j\vec e_{\imath},
\qquad
\tilde\Sigma_{\Psi,\jmath\imath} = -\tilde\Sigma_{\Psi,\imath\jmath} .
$$

The six generators are the two labels of the Lorentz action. On the field they act by left multiplication, and the six split by the index: with ${\imath}=t$ the element $i\vec e_{\imath}$ is a boost generator and lies in $\mathbb{B}_{\Psi}$, and with both indices spatial the element $\vec e_j\vec e_{\imath}$ is a rotation generator and lies in the real quaternion sector. The two families are the two labels of *Algebra and Element Conventions*, §*The Remarkable Subspaces of Biquaternions*, so a boost and a rotation are read on the same line with no second structure.

**The six elements are two triples and not six directions.** A boost and a rotation sharing the same direction differ by one factor of $i$: $\vec e_x\vec e_y$ and $i\vec e_z$ are the same direction, and the six elements therefore occupy the three directions twice. This is the coarsest reading of the six, and it is enough for the exponent below, which is linear in the generators. An identity that separates $\vec e_x\vec e_y$ from $i\vec e_z$ — the vanishing of the traced weight at a given order, for instance — is an identity of the two-sided generators and is read where those are written out.

The weight is the path-ordered exponential of an element. The path integral over the odd variables produces the path-ordered exponential of the contraction:

$$
\boxed{\;\mathcal{F}[x] = \mathcal{P}\exp\left(-\frac{i}{2}\int_0^T d\tau\;\sum_{\imath\neq\jmath}\tilde\Sigma_{\Psi,\imath\jmath}F_{\imath\jmath}(x(\tau))\right)\;}
$$

for the open worldline that computes the propagator, and for the worldline closed into a loop it is the traced weight

$$
\mathcal{F}_{\mathrm{loop}}[x] = \mathrm{Tr}\,\mathcal{P}\exp\left(-\frac{i}{2}\int_0^T d\tau\;\sum_{\imath\neq\jmath}\tilde\Sigma_{\Psi,\imath\jmath}F_{\imath\jmath}(x(\tau))\right).
$$

Closing the worldline into a loop turns the weight into a trace, and that is the antiperiodic case of the odd integral above: the fermionic variables are antiperiodic around the circle, as every fermionic trace requires. The contractions pair the electric components with the boost generators and the magnetic components with the rotation generators, so the exponent carries both labels at once.

This is the standard Berezin–Marinov spin factor, and the path ordering is required in both cases because the elements at different times do not commute. The same structure is what produces the anomalous magnetic moment in the worldline computation of the electron's form factors, and it is the worldline form of the spin–field coupling that the companion articles *The Electron in Biquaternionic Form* and *The Minimal Coupling of the Biquaternion Dirac Field to Electromagnetism* treat from the operator side.

On the closed worldline the weight is traced. The trace is that of the multiplication, four times the scalar part of the element: the unit contributes four and each vector unit zero, because multiplication by a vector unit permutes the four units up to sign with no fixed point (*Matrix Representations Conventions*, §*The Left Family*). A single generator is pure, so the term linear in the field strength vanishes and the loop weight begins with the quadratic term, built from $F_{\imath\jmath}F_{\imath\jmath}$. Which invariants of the field strength survive at each order is an identity of the two-sided generators, where the fifth basis operator is of zero array trace, and it is not restated here. The open weight is an element at each end, and it multiplies the field at the two ends of the worldline. The path-ordered exponential is the worldline image of the algebra's rotor construction: at each instant the field is carried by one generator, and the product of all the carries is the spin factor.

## Feynman's Checkerboard

Before the continuum worldline there was a discrete model, and in 1+1 dimensions it exhibits the algebraic structure with unusual clarity. Feynman's checkerboard (1949) represents the Dirac particle as moving at the speed of light along the two null directions of two-dimensional spacetime, with the amplitude for a path built from two rules: a directed step carries a phase, and each corner (reversal of direction) carries a factor $i\epsilon\,\nu_m$, with $\epsilon$ the step length and $m$ the mass; the sign of the corner weight is conjugate to the naming of the two directions, and the recurrence below fixes the one used here. The propagator is the sum over all such paths, and in the continuum limit the sum satisfies the two-dimensional Dirac equation.

The reason is the one on which this whole article turns. In 1+1 dimensions the field has two parts, and the two parts are exactly the amplitudes for the two directions of motion. Writing the propagator as the four amplitudes $G_{\mathrm{ctp},++}$, $G_{\mathrm{ctp},+-}$, $G_{\mathrm{ctp},-+}$, $G_{\mathrm{ctp},--}$, where the labels record the initial and final directions, the corner weight builds the mass mixing: the amplitudes that exchange the direction require an odd number of corners, so they are the ones proportional to $m$, and the ones that keep it require an even number.

| amplitude | corners | weight in $m$ | continuum role |
|---|---|---|---|
| $G_{\mathrm{ctp},++}$, $G_{\mathrm{ctp},--}$ | even number | $m^0$ | free propagation of one component |
| $G_{\mathrm{ctp},+-}$, $G_{\mathrm{ctp},-+}$ | odd number | $m^1$ | mass insertion between the two components |

The continuum limit is the two-part Dirac propagator in 1+1 dimensions, whose small-$\epsilon$ expansion satisfies the two-dimensional Dirac equation with the corner weight as its mass term; the standard derivations of the checkerboard (see the Further Reading) give the explicit form. The two directions are the two parts, and the mass is the corner that exchanges them.

The biquaternion interpretation is then immediate, and it needs no second algebra. In 1+1 dimensions the two retained units are $e_t$ and $\vec e_x$, and their products close on themselves; the two components of the pair are the two directions, and each corner is one application of the off-diagonal mass of the pair $\tilde\nabla_\Phi\tilde{Ξ}_{R} = 2\pi\nu_m\tilde{Ξ}_{L}$, $(\tilde\nabla_\Phi)^{\natural}\tilde{Ξ}_{L} = 2\pi\nu_m\tilde{Ξ}_{R}$. The checkerboard is the discrete, real-time picture of the mass pair: the free propagation is diagonal in the value — each part propagates on its own — and the mass is the reversal that connects them, one application of the second line of the pair per corner. The continuum limit is the statement that the off-diagonal mass pair, iterated on the lattice, reproduces the flat-space propagator of the pair.

### The Recurrence and Its Limit

The discrete structure can be written as a pair of coupled recurrences and taken to the continuum, and doing so exhibits the mass pair explicitly. Let $A_+(r_x,r'_t)$ and $A_-(r_x,r'_t)$ be the amplitudes to arrive at the lattice point $(r_x,r'_t)$ having last moved in the $+x$ and $-x$ directions respectively, with the lattice spacing and time step both equal to $\epsilon$ (in the units of the check). A step carries the particle one site in its direction of motion, and a corner contributes the weight $i\epsilon\,\nu_m$; the recurrences are therefore

$$
A_+(r_x,r'_t+\epsilon) = A_+(r_x-\epsilon,r'_t) + \dfrac{i\epsilon\,2\pi\nu_m}{c}\,A_-(r_x-\epsilon,r'_t),
$$

$$
A_-(r_x,r'_t+\epsilon) = A_-(r_x+\epsilon,r'_t) + \dfrac{i\epsilon\,2\pi\nu_m}{c}\,A_+(r_x+\epsilon,r'_t),
$$

where the first term on each right-hand side is the straight continuation and the second is the corner. Two features are visible by inspection. The free propagation is diagonal: the term that carries $A_+$ to $A_+$ and $A_-$ to $A_-$ involves no mixing, and each direction propagates independently. The mass is off-diagonal: the corner terms couple the two amplitudes with the weight $i\epsilon\,\nu_m$, i.e. with an explicit factor of the mass and an explicit factor of $i$.

Taylor-expanding and taking $\epsilon \to 0$ with the lightlike constraint $|dr_x/dr'_t| = 1$ — the particle moves at the speed of light along the null directions, one lattice site per time step — turns the pair into

$$
\frac{\partial A_+}{\partial r'_t} = -\frac{\partial A_+}{\partial r_x} +2\pi\nu_m\,i\,A_-,
\qquad
\frac{\partial A_-}{\partial r'_t} = +\frac{\partial A_-}{\partial r_x} +2\pi\nu_m\,i\,A_+,
$$

the two-part Dirac equation in 1+1 dimensions. The corner weight $i\epsilon\,\nu_m$ becomes the mass term $i\,\nu_m$, the step $\epsilon$ dividing it out and leaving an inverse length that matches the derivative on the left, and the two directions become the two components of the pair. Squaring either line with the other substituted gives $\partial^2 A_+/\partial {r'_t}^2-\partial^2 A_+/\partial r_x^2 = -A_+\,4\pi^{2}\nu_m^{2}$: the cross terms cancel and the two corner factors meet as $i\cdot i=-1$, which is why the mass enters the squared equation with a minus sign. The $i$ of the corner is a relative phase of the two parts, since the rotation $A_+\mapsto e^{i\pi/4}A_+$, $A_-\mapsto e^{-i\pi/4}A_-$ turns the mass term $i\,\nu_m$ into the real $-\nu_m$; that is why the biquaternion pair can carry the real $\nu_m$, and why the corner weight is a convention rather than a sign. This is the Klein–Gordon equation of the series' d'Alembertian, so the discrete model carries the Dirac square as well as the Dirac equation. This is the discrete origin of the off-diagonal mass pair that the biquaternion algebra writes as $\tilde\nabla_\Phi\tilde{Ξ}_{R} = 2\pi\nu_m\tilde{Ξ}_{L}$, $(\tilde\nabla_\Phi)^{\natural}\tilde{Ξ}_{L} = 2\pi\nu_m\tilde{Ξ}_{R}$: the checkerboard is that pair before the continuum limit has identified the directions with the two components of the pair. The order of the two factors in a corner is the path ordering that survives as the ordering of the operators $\tilde\nabla_\Phi$ and $(\tilde\nabla_\Phi)^{\natural}$ in the continuum.

## Composition, the Propagator Equation, and the Scalar Reduction

The path integral must carry the composition law of a kernel and the Green's-function equation, and both are transparent in the biquaternion framework.

**Composition belongs to the proper-time kernel, not to $\mathcal S$.** Write $K_T(x,x_2)$ for the kernel of $\exp\left(iT\left(\Box_\Phi-4\pi^{2}\nu_m^{2}\right)\right)$. Then

$$
\int d^4y\;K_{T_1}(x,y)\,K_{T_2}(y,x_2) = K_{T_1+T_2}(x,x_2),
$$

a sum over paths being a sum over intermediate points, and $\mathcal S$ is the transform $\int_0^\infty dT$ of the family. The law stops there: $\int d^4y\,\mathcal S(x,y)\mathcal S(y,x_2)$ is the convolution of two propagators — in momentum space the square of the two components of $\mathcal S$, not the propagator itself — so $\mathcal S$ does not compose to itself and the composition law is not one of its properties. That is why the worldline keeps the proper time explicit instead of integrating it away at the start. In the biquaternion algebra the composition is the multiplication of algebra-valued amplitudes, with the central phase composing additively; the algebra's non-commutativity means that the order of the intermediate points matters, and the path-ordered spin factor is the price of that non-commutativity.

The propagator equation. The kernel satisfies the two lines with a source, $\tilde\nabla_\Phi\mathcal S_R-2\pi\nu_m\mathcal S_L=i\delta^{(4)}$ and $(\tilde\nabla_\Phi)^{\natural}\mathcal S_L-2\pi\nu_m\mathcal S_R=i\delta^{(4)}$. This is the statement that the propagator is the Green's function of the first-order pair. Applying $(\tilde\nabla_\Phi)^{\natural}$ to the first line and substituting the second, and symmetrically, gives

$$
\left(\Box_\Phi - 4\pi^{2}\nu_m^{2}\right)\mathcal S_L
= \left(\tilde\nabla_\Phi + 2\pi\nu_m\right)i\,\delta^{(4)} ,
\qquad
\left(\Box_\Phi - 4\pi^{2}\nu_m^{2}\right)\mathcal S_R
= \left((\tilde\nabla_\Phi)^{\natural}+ 2\pi\nu_m\right)i\,\delta^{(4)} ,
$$

so each component of the first-order propagator, composed with the conjugate of the other, obeys the Klein–Gordon equation, with the spin structure carried entirely by the source. This is the path-integral form of the Dirac square: the first-order propagator, acted on by its conjugate, obeys the second-order equation. The path integral for the first-order object is therefore not an independent construction; applying the conjugate operator to it returns the scalar path integral of the companion subcategory, and the spin factor is what distinguishes them.

It is worth stating what the square does not do in this setting. It does not remove the spin: the squared propagator is an element and not a scalar, so the spin survives in the algebra-valued weight even though its differential operator is central. The spin-0 theory is recovered only when the weight is reduced to its scalar part. In the algebra this is the statement that the algebra-valued weight is what survives squaring, while the odd variable has been absorbed into the two ends of the worldline.

## The Measure and the Einbein

The worldline integrals above are written with a proper-time parameter $T$ that has already been fixed-representative, and the fixing is worth stating because it is the reason the four-dimensional propagator carries a proper-time integral at all. A relativistic worldline is reparametrisation invariant: the action

$$
S[x,e] = \int_0^1 d\tau\left[\frac{1}{4e(\tau)}\sum_{\imath}\frac{dR_{\imath}}{d\tau}\frac{dR_{\imath}}{d\tau} - \frac{h^{2}}{4\pi^{2}}e(\tau)\,4\pi^{2}\nu_m^{2}\right]
$$

depends on the worldline only through its image, the auxiliary field $e(\tau)$ (the einbein) transforming as a density; the parameter $\tau$ has no physical meaning. In the path integral one does not fix $e$ but integrates over it, and the integral over the constant modes of $e$ is precisely the proper-time integral: writing $e(\tau) = T$ for the constant mode, the other modes can be set to zero by a choice of representative and divide out the volume of the reparametrisation group, and the action becomes

$$
S = \frac{1}{4T}\int_0^1 \sum_{\imath}\frac{dR_{\imath}}{d\tau}\frac{dR_{\imath}}{d\tau}\,d\tau - h^{2}\nu_m^{2} T ,
$$

which is the proper-time exponent of the previous sections, with $T$ identified as the total proper time. The fluctuations of the material trajectory about the straight line — equivalently, in the Fourier form used above, the four-dimensional Gaussian integral over $p$ — produce the $T^{-2}$ prefactor $\mathcal{N}(T)$ of the free kernel.

The algebraic interpretation is a statement about the two sectors. The einbein is a central scalar: it commutes with the odd variables and carries no odd degree of freedom, so its integral only reorganises the material part of the worldline. It is the same for every spin, and it is the reason the spin-0 and spin-$\tfrac12$ theories share the proper-time structure. The spin enters entirely through the odd variables and the spin factor, not through the measure. In the biquaternion framework the einbein is a central element of the worldline's phase, and the spin factor is the algebra-valued remainder; the split of the worldline integral into a central measure and an algebra-valued weight is the path-integral image of the distinction between the centre of the algebra and the rest of it.

## The Chiral Pair on the Worldline

The two constructions of the Dirac path integral can be expressed in one biquaternionic statement, and it is worth writing it explicitly because it is the point at which this article meets the rest of the subcategory.

A worldline carries two structures at once: a material trajectory $x_{\imath}(\tau)$, whose tangent is a four-velocity in $\mathbb{B}_{\Phi}$, and a spin transport, whose generator is the odd variable $\tilde{Ξ}_{\imath}$. The material trajectory is the object the scalar path integral sums over; the spin transport is the object the spin factor sums over. Squaring the first-order operator pairs them: the square of the Dirac operator is central and acts only on the material trajectory, while the spin is carried along by the element that multiplies the field. The chiral pair

$$
\tilde\nabla_\Phi\tilde{Ξ}_{R} = 2\pi\nu_m\tilde{Ξ}_{L}, \qquad
(\tilde\nabla_\Phi)^{\natural}\tilde{Ξ}_{L} = 2\pi\nu_m\tilde{Ξ}_{R}
$$

is the operator statement of the same split: the two gradients act on the two parts, the material trajectory is common to both, and the mass is the off-diagonal corner that turns one into the other. In the worldline language the two parts are the two ways the transport can hand the field at the boundary to the mass term, and the mass term is the reversal; in the checkerboard the same reversal is the lattice corner. The three descriptions — the operator pair, the discretised checkerboard, and the continuous spinning worldline — are the same off-diagonal mass structure in three registers.

There is a further consistency check that ties this article to *Klein–Gordon from the Dirac Square in Biquaternionic Form*. The scalar kernel $\mathcal{G}_F$ is the path integral of the squared theory; the spin factor is what the first-order theory adds. In the free case the spin factor is the unit, with no generator inserted, and the worldline path integral reduces to the scalar $\mathcal{G}_F$; this is why the square of the propagator's equation is the Klein–Gordon equation with a delta source, as computed above. The higher terms of the spin factor are the spin–field couplings, and they have no spin-0 counterpart. The spin-0 path integral of the companion subcategory is therefore not a separate construction with an analogous appearance; it is the trivial-spin-factor case of the worldline integral, and the full Dirac path integral is what the spin degrees of freedom add to it.

## What Is Standard and What the Algebra Adds

The Feynman propagator, the proper-time representation, the worldline supersymmetric action, the spin factor and the checkerboard limit are all standard results, transcribed here and cited. The biquaternion interpretation contributes three placements:

- The spin variable is the odd variable $\tilde{Ξ}_{\imath}$, whose pairs are elements of $\mathbb{B}$: the even products of odd variables span an algebra of real dimension eight, and that algebra is the biquaternion algebra. The biquaternion algebra is not an auxiliary description of spin; it is the algebra the pairs generate.
- The Dirac propagator is the Dirac operator applied to the scalar propagator, and the reason is the Dirac square: the first-order operator's square is the central Klein–Gordon operator, whose path integral is the spin-0 object of the companion subcategory. The first-order path integral is thus a "square root" of the scalar one, in the same sense as the Dirac equation itself.
- The checkerboard is the chiral pair on a lattice. Its two directions are the two components of the pair, and its corners are the mass insertions that join them; the continuum limit is the biquaternion mass pair.

The worldline and the checkerboard are complementary descriptions of the same object, and the algebra shows why both work: a first-order operator can be realised as a sum over directed paths, the checkerboard, which builds in the two components, or as a second-order path integral dressed by an algebra-valued spin factor, the worldline, which builds in the square. The two agree because the odd variable and the mass term are the two faces of the same off-diagonal structure.

## The Legacy Pauli Gamma Formulation

The Pauli and gamma formulation is legacy: the reasons are explained in the article *The AXF Matrices: Axis-Free, Integer Entries*, §*Why the Pauli and the Gamma Displays Are Refused*. The generators carry no frame label: $\gamma_{\imath}$ is one set of matrices, and the frame is named on the coordinate.

The gammas are a frame of $\mathrm{Cl}_{1,3}(\mathbb{C}) = M_4(\mathbb{C})$, not a different algebra; here $L_aR_b$ is the two-sided multiplication $\tilde{Ξ}\mapsto a\tilde{Ξ} b$. The five are the frame basis operators under the gammas' own letters, so that the dictionary between the two writings is the identity on the operators:

$$
\gamma_0 = iL_{\mathrm{pau},e_t}R_{\mathrm{pau},\vec e_x},\quad
\gamma_1 = iL_{\mathrm{pau},\vec e_x}R_{\mathrm{pau},\vec e_y},\quad
\gamma_2 = iL_{\mathrm{pau},\vec e_y}R_{\mathrm{pau},\vec e_y},\quad
\gamma_3 = iL_{\mathrm{pau},\vec e_z}R_{\mathrm{pau},\vec e_y},\quad
\gamma_5 = -iL_{\mathrm{pau},e_t}R_{\mathrm{pau},\vec e_z} .
$$

The same in the axis-free display:

$$
\gamma_0 = iL_{\mathrm{axf},e_t}R_{\mathrm{axf},\vec e_x},\quad
\gamma_1 = iL_{\mathrm{axf},\vec e_x}R_{\mathrm{axf},\vec e_y},\quad
\gamma_2 = iL_{\mathrm{axf},\vec e_y}R_{\mathrm{axf},\vec e_y},\quad
\gamma_3 = iL_{\mathrm{axf},\vec e_z}R_{\mathrm{axf},\vec e_y},\quad
\gamma_5 = -iL_{\mathrm{axf},e_t}R_{\mathrm{axf},\vec e_z} .
$$

The right factor $\vec e_y$ of the three spatial gammas is the frame's common direction and the left factor is the direction of the coordinate, so the four vectors $L_{\mathrm{pau},e_t}R_{\mathrm{pau},\vec e_x}$, $L_{\mathrm{pau},\vec e_x}R_{\mathrm{pau},\vec e_y}$, $L_{\mathrm{pau},\vec e_y}R_{\mathrm{pau},\vec e_y}$, $L_{\mathrm{pau},\vec e_z}R_{\mathrm{pau},\vec e_y}$ climb a staircase through the two-sided index pairs — a row in neither factor, and not a diagonal. That staircase is the choice of frame, not a feature of the gammas: the repetition of $\vec e_y$ is in the frame. A single product is a pure tensor; the products form the seven-dimensional cone $\operatorname{rank}c(M)\le 1$, and a general element is a sum of at most four, with $\ell(M) = \operatorname{rank}c(M)$.

$\gamma_5$ is the reference-frame basis operator of the chirality $\Gamma$; the central grading $\chi=i\tilde{Ζ}_{\mathrm{ad}}$ — the difference of the two central idempotents of the complexified algebra, so $\chi^2=e_t$ — is a different object, represented by $\gamma_5$ on the Dirac module.

The dictionary is complex-linear; over $\mathbb{R}$ the products span $\mathrm{Cl}_{1,3}(\mathbb{R})\cong M_2(\mathbb{H})$ and the basis operators span $\mathrm{Cl}_{3,1}(\mathbb{R})\cong M_4(\mathbb{R})$.

The identities the bodies cite. In the $\gamma$ reading, with $\varepsilon=(1,-1,-1,-1)$ the sign vector of the basis operators,
$$
\{\gamma_{\imath},\gamma_{\jmath}\}=2\varepsilon_{\imath}\delta_{\imath\jmath}I_4,\qquad
(\gamma_{\imath})^2=-I_4,\qquad
\gamma_5^2=I_4,\qquad
\{\gamma_{\imath},\gamma_5\}=0,
$$
$$
[\gamma_{\imath},\gamma_{\jmath}]=2\gamma_{\imath}\gamma_{\jmath}\quad(\imath\ne\jmath),\qquad
[\gamma_a,S_{cd}]=\varepsilon_a\delta_{ac}\gamma_d-\varepsilon_a\delta_{ad}\gamma_c,\qquad
S_{cd}=\tfrac14[\gamma_c,\gamma_d],
$$
$$
\mathrm{tr}(\gamma_{\imath}\gamma_{\jmath})=4\varepsilon_{\imath}\delta_{\imath\jmath},\qquad
\mathrm{tr}(\gamma_5\gamma_{\imath}\gamma_{\jmath}\gamma_\rho\gamma_\sigma)=-4i\,\epsilon_{\imath\jmath\rho\sigma},
$$
$$
\mathrm{tr}(\gamma_{\imath}\gamma_{\jmath}\gamma_\rho\gamma_\sigma)
=4\bigl(\varepsilon_{\imath}\delta_{\imath\jmath}\varepsilon_\rho\delta_{\rho\sigma}
-\varepsilon_{\imath}\delta_{\imath\rho}\varepsilon_{\jmath}\delta_{\jmath\sigma}
+\varepsilon_{\imath}\delta_{\imath\sigma}\varepsilon_{\jmath}\delta_{\jmath\rho}\bigr).
$$
The contraction sums follow from the squares. No index is raised: the summed index carries the weight $\varepsilon_{\imath}$, so that $\sum_{\imath}\varepsilon_{\imath}\gamma_{\imath}\gamma_{\imath}=4I_4$, $\sum_{\imath}\varepsilon_{\imath}\gamma_{\imath}\gamma_\alpha\gamma_{\imath}=-2\gamma_\alpha$, $\sum_{\imath}\varepsilon_{\imath}\gamma_{\imath}\gamma_\alpha\gamma_\beta\gamma_{\imath}=4\varepsilon_\alpha\delta_{\alpha\beta}I_4$ and $\sum_{\imath}\varepsilon_{\imath}\gamma_{\imath}\gamma_\gamma\gamma_\beta\gamma_\alpha\gamma_{\imath}=2\gamma_\gamma\gamma_\beta\gamma_\alpha$.

The basis operator is $-R_{\mathrm{pau},\vec e_z}=-L_{\mathrm{axf},e_t}R_{\mathrm{axf},\vec e_z}$, the same operator written in the two displays, and the product $\gamma_0\gamma_1\gamma_2\gamma_3=-i\gamma_5$ is the display's way of returning it from the four arrays.

The four contraction sums are the sums in which one gamma is contracted against a fixed string of $n$ gammas,

$$
\sum_{\imath}\varepsilon_{\imath}\gamma_{\imath}\gamma_{\imath},\qquad
\sum_{\imath}\varepsilon_{\imath}\gamma_{\imath}\gamma_\alpha\gamma_{\imath},\qquad
\sum_{\imath}\varepsilon_{\imath}\gamma_{\imath}\gamma_\alpha\gamma_\beta\gamma_{\imath},\qquad
\sum_{\imath}\varepsilon_{\imath}\gamma_{\imath}\gamma_\alpha\gamma_\beta\gamma_\gamma\gamma_{\imath} ,
$$

and one rule produces all four: for a string of distinct indices,

$$
\sum_{\imath}\varepsilon_{\imath}\gamma_{\imath}\gamma_{\alpha_1}\cdots\gamma_{\alpha_n}\gamma_{\imath} = -(-1)^{n+1}(4-2n)\,\gamma_{\alpha_1}\cdots\gamma_{\alpha_n},
$$

so that the four values are $4I_4$, $-2\gamma_\alpha$, $0$ and $2\gamma_\alpha\gamma_\beta\gamma_\gamma$. The two-gamma entry with distinct indices is the one that vanishes, and it is where the dimension enters: the two contracted gammas are moved past the $n$ fixed ones, which gives the $(-1)^n$, and what is left is the contraction of the string with itself, which counts $4-2n$. The two-gamma entry is diagonal and carries the weight, $-4I_4$ on the time direction and $+4I_4$ on the three spatial ones, and the last is the rule with the three indices reversed. With no weight the rule changes, because then the square of a generator is not uniform: $\sum_{\imath}\gamma_{\imath}\gamma_{\imath}=-2I_4$ and $\sum_{\imath}\gamma_{\imath}\gamma_\alpha\gamma_{\imath}=2(1+\varepsilon_\alpha)\gamma_\alpha$, which is $4\gamma_0$ for the time direction and vanishes for the three spatial ones. The one-gamma sum is uniform in the index only when the weight is carried.

The display. Every array printed in this section is given twice: in the Peirce display first, labelled $\mathrm{pau}$, whose arrays are the ones the literature prints, and in the axis-free display after it, labelled $\mathrm{axf}$, which is the display of the body and of the corpus. The two are carried into one another by $L_{\mathrm{axf},e_{\imath}}=C_{\Pi}L_{\mathrm{pau},e_{\imath}}C_{\Pi}^{-1}$, and a conjugation by $C_{\Pi}$ changes no product, no anticommutator, no trace and no determinant, so every identity of the section holds in both. An array is a statement about one display; a basis operator named in the running text keeps the Peirce label, and its axis-free array is the conjugate. The label names the array and not the operator.

## Summary

The Dirac path integral is the sum over worldlines that computes the propagator, the pair of element-valued kernels $\mathcal S_L$, $\mathcal S_R$ satisfying $\tilde\nabla_\Phi\mathcal S_R-2\pi\nu_m\mathcal S_L=i\delta^{(4)}$ and $(\tilde\nabla_\Phi)^{\natural}\mathcal S_L-2\pi\nu_m\mathcal S_R=i\delta^{(4)}$. Because the Dirac operator is first order, the path integral is organised in one of two standard ways. In the proper-time way, the scalar Klein–Gordon kernel is written as a worldline sum over material curves in $\mathbb{B}_{\Phi}$ with central phase $S_0$, and the Dirac propagator is obtained by applying the conjugate first-order operators: $\mathcal S_L = \left(\tilde\nabla_\Phi + 2\pi\nu_m\right)\mathcal{G}_F$ and $\mathcal S_R = \left((\tilde\nabla_\Phi)^{\natural}+ 2\pi\nu_m\right)\mathcal{G}_F$, the identity following because each line composed with the conjugate of the other is $\Box_\Phi$. In the spinning-worldline way, an odd Grassmann variable $\tilde{Ξ}_{\imath}$ is added at each point with kinetic term $\frac{i}{2}\sum_{\imath}\tilde{Ξ}_{\imath}\frac{d\tilde{Ξ}_{\imath}}{d\tau}$; a pair of odd variables is an element of the algebra with $\tilde{Ξ}_{\imath}\tilde{Ξ}_{\jmath} + \tilde{Ξ}_{\jmath}\tilde{Ξ}_{\imath} = -\frac12\varepsilon_{\imath}\delta_{\imath\jmath}e_t$; the path integral over $\tilde{Ξ}$ is the algebra-valued spin factor $\mathcal{F}[x]$; and the full worldline integral reproduces the propagator (Berezin–Marinov, Brink–Di Vecchia–Howe).

In the biquaternion framework, a single odd variable is not an element of the algebra and a pair is, because every product of two units is invertible up to sign; the spin factor is the path-ordered product of those elements, and squaring the first-order operator returns the central Klein–Gordon operator. In momentum space the two components of the propagator are $\mathcal S_L = (\tilde{P}_{\Phi}-i\,mc)/(N+m^{2}c^{2})$ and $\mathcal S_R = (\tilde{P}_{\Phi}^{\natural}-i\,mc)/(N+m^{2}c^{2})$, and the identity that the two lines compose to $\Box_\Phi-4\pi^{2}\nu_m^{2}$ is the whole of the square. The scalar path integral of the companion subcategory is the kernel that the first-order factor acts on, a consequence of this identity rather than an independent construction. Feynman's checkerboard is the discrete realisation of the same structure in 1+1 dimensions: the two directions are the two components of the pair, the corners carry the weight $i\epsilon\,\nu_m$ and are the mass insertions that join them, and the continuum limit is the two-dimensional propagator.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}$ | Biquaternion algebra; $e_t$ its unit, $\vec e_x, \vec e_y, \vec e_z$ the three vector units |
| $\mathbb{B}_{\Phi}$ | Anti-Hermitian (material) sector; the worldline position $\tilde R_\Phi$ |
| $i$ | Central scalar imaginary |
| $\tilde\nabla_\Phi\mathcal S_R-2\pi\nu_m\mathcal S_L=i\delta^{(4)}$, $(\tilde\nabla_\Phi)^{\natural}\mathcal S_L-2\pi\nu_m\mathcal S_R=i\delta^{(4)}$ | The pair as two first-order lines with a source; each composed with the conjugate of the other is $\Box_\Phi$ |
| $\Box_\Phi$ | Series d'Alembertian, $\sum_{\imath}\partial^2/\partial R_{\imath}^2$; $\Delta_\Phi-\partial^2/\partial x_0^2$ on the material reading |
| $\Delta_\Phi$ | Laplacian in the three real spatial coordinates |
| $\delta_{\imath\jmath}=(1,1,1,1)$ | The unit metric on the four slots, the one metric of the series; the interval is $\sum_{\imath} Q_{\imath}^2$ |
| $\varepsilon=(1,-1,-1,-1)$ | Plain weight, the sign of each squared unit: positive on the time slot, negative on the three spatial ones |
| $x_{\imath}$ | Real coordinates of the material sector, $x_0 = r'_{t}$ |
| $\tilde{P}_{\Phi} = ip_0e_t+\vec p$ | Four-momentum element, $\langle\tilde{P}_{\Phi}\rangle_{\natural} = \tilde{P}_{\Phi}\tilde{P}_{\Phi}^{\natural} = N$ |
| $N = -p_0^{2}+p_1^{2}+p_2^{2}+p_3^{2}$ | Mass-shell scalar of the momentum, with $p_0 = E/c$ |
| $i\tilde{P}_{\Phi}$, $i\tilde{P}_{\Phi}^{\natural}$ | Symbols of $\tilde\nabla_\Phi$ and $(\tilde\nabla_\Phi)^{\natural}$ on a plane wave |
| $1/(2\pi\nu_m)$ | The mass length, $\frac{1}{2\pi\nu_m}$; its reciprocal $\nu_m=\frac{mc}{h}$ is the mass parameter |
| $\tilde{Ξ}$, $\tilde{Ξ}_{L}$, $\tilde{Ξ}_{R}$ | The field and its two parts, one per letter of the pair |
| $\mathcal S_L$, $\mathcal S_R$ | Dirac propagator and its two components, the two lines with a source |
| $\mathcal{G}_F(x-x_2)$ | Scalar (Klein–Gordon) Feynman propagator, $\left(\Box_\Phi-4\pi^{2}\nu_m^{2}\right)\mathcal{G}_F = i\delta^{(4)}$ |
| $\mathcal S_L = \left(\tilde\nabla_\Phi+2\pi\nu_m\right)\mathcal{G}_F$, $\mathcal S_R = \left((\tilde\nabla_\Phi)^{\natural}+2\pi\nu_m\right)\mathcal{G}_F$ | Dirac propagator as the scalar kernel acted on |
| $T$ | Proper time (Schwinger parameter) |
| $x(\tau)$, $dR_{\imath}/d\tau$ | Worldline and its tangent, summed over the four slots |
| $S_0[x]$ | Scalar worldline action |
| $\tilde{Ξ}_{\imath}(\tau)$ | Odd (Grassmann) worldline variable; a single one is not an element of the algebra |
| $\tilde{Ξ}_{\imath}\tilde{Ξ}_{\jmath}+\tilde{Ξ}_{\jmath}\tilde{Ξ}_{\imath} = -\tfrac12\varepsilon_{\imath}\delta_{\imath\jmath}e_t$ | The pair of odd variables, an element of the algebra |
| $\mathcal{F}[x]$ | Spin factor, the algebra-valued path-ordered weight |
| $\tilde\Sigma_{\Psi,0k}=i\vec e_{\imath}$, $\tilde\Sigma_{\Psi,jk}=\vec e_j\vec e_{\imath}$ | The six Lorentz generators, boosts in $\mathbb{B}_{\Psi}$ and rotations in the real quaternion sector |
| $G_{\mathrm{ctp},++}$, $G_{\mathrm{ctp},+-}$, $G_{\mathrm{ctp},-+}$, $G_{\mathrm{ctp},--}$ | Checkerboard propagator amplitudes |
| $i\epsilon\,\nu_m$ per corner | Checkerboard corner weight |
| $A_+$, $A_-$ | Checkerboard amplitudes by direction of motion |
| $\tilde\nabla_\Phi\tilde{Ξ}_{R} = 2\pi\nu_m\tilde{Ξ}_{L}$, $(\tilde\nabla_\Phi)^{\natural}\tilde{Ξ}_{L} = 2\pi\nu_m\tilde{Ξ}_{R}$ | The chiral mass pair, the one-sided Dirac dynamics |

## Further Reading

- [The Path Integral and the Dirac Equation in Biquaternionic Polar Variables](the-path-integral-and-the-dirac-equation-in-biquaternionic-polar-variables.html), the companion, for the same integral read in the polar word.
- [The AXF Matrices: Axis-Free, Integer Entries](the-axf-matrices-axis-free-integer-entries.html#why-the-pauli-and-the-gamma-displays-are-refused), for the reasons the AXF matrices replace the Pauli and gamma matrices.
- R. P. Feynman, "Space-time approach to non-relativistic quantum mechanics," *Reviews of Modern Physics* **20** (1948) 367–387, for the path integral.
- R. P. Feynman, "The theory of positrons," *Physical Review* **76** (1949) 749–759, and "Mathematical formulation of the quantum theory of electromagnetic interaction," *Physical Review* **80** (1950) 440–457, for the first-order propagator and its proper-time structure.
- H. A. Gersch, "Feynman's relativistic chessboard as an Ising model," *International Journal of Theoretical Physics* **20** (1981) 491–501, for the checkerboard model and its continuum limit.
- F. A. Berezin and M. S. Marinov, "Particle spin dynamics as the Grassmann variant of classical mechanics," *Annals of Physics* **104** (1977) 336–362, for the Grassmann worldline and the spin factor.
- L. Brink, P. Di Vecchia and P. Howe, "A Lagrangian formulation of the classical and quantum dynamics of spinning particles," *Nuclear Physics B* **118** (1977) 76–94, for the supersymmetric worldline action.
- J. Schwinger, "On gauge invariance and vacuum polarization," *Physical Review* **82** (1951) 664–679, for the proper-time representation.
- M. G. Schmidt and C. Schubert, "The worldline path integral approach to Feynman graphs," in *Loops and Legs in Quantum Field Theory* (2000), and C. Schubert, "Perturbative quantum field theory in the string-inspired formalism," *Physics Reports* **355** (2001) 73–234, for the modern worldline formulation.
- T. Jacobson and L. S. Schulman, "Quantum stochastics: the passage from a relativistic to a non-relativistic path integral," *Journal of Physics A: Mathematical and General* **17** (1984) 375–383, for the checkerboard continuum limit.
- J. D. Bjorken and S. D. Drell, *Relativistic Quantum Mechanics* (McGraw-Hill, 1964), for the Dirac propagator, its momentum-space form, and the propagator equation.
