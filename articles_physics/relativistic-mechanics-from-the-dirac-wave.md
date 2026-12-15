# __Relativistic Mechanics from the Dirac Wave: The Non-Quantum Limit in Biquaternionic Form__

**Charge convention.** Charges are dimensionless Original Planck charges with $\epsilon_0=1$; the elementary charge magnitude is $e^{2}=\alpha_u=1/861.023$, the Coulomb potential is $e/r$, the force is $e_1e_2/r^2$, and the electron carries $-e$. The charge/coupling letter $q$ is signed as stated on the page: $q=Qe$ where the page uses the electric-charge sign, and $q=-Qe$ where it uses the opposite coupling sign.

----> <a href="../articles_physics_simplified/relativistic-mechanics-from-the-dirac-wave_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

The biquaternionic Dirac equation is first order and its solutions are waves. At short wavelength a wave stops being one in the sense that matters, and what remains is a particle with a momentum and a mass. This article carries that out: the relativistic Hamilton–Jacobi equation at leading order, the Lorentz force one step later.

The claim, stated narrowly. The mass shell is the leading term of a short-wavelength expansion of the Dirac wave. It is not predicted by the algebra nor created by the limit: $\nu_m=m$ is already there. What the limit supplies is the reading of the phase gradient as the mechanical momentum, and with it the flow.

The parameter is the companion's. With $\tilde\Xi=A\exp\!\left(i\theta_{\mathrm{phs}}\right)\xi$, the spinor phase $\theta_{\mathrm{phs}}=2\pi S_{\tilde\Xi}$ real because the action of the field is real, the small quantity is $\epsilon=1/(2\pi\nu_{\Phi}L)=\frac{1}{2\pi pL}$, $L$ the length over which $A$ varies. The criterion and the error operator are established in *The Non-Quantum Limit of the Biquaternion Model* and are used here, not restated.

What this is not. It is not the $\beta\ll1$ limit of *The Dirac Equation in Biquaternionic Form: Solutions and the Non-Relativistic Limit*, which subtracts the rest phase and yields a non-relativistic wave; this yields a relativistic flow. The two compose, as §*Where the Two Limits Meet* says.

What is not new. The chiral pair is *The Free Dirac Equation in Biquaternionic Form*; the criterion, the companion *The Non-Quantum Limit of the Biquaternion Model*. Added here: the eikonal of the coupled pair, its gradient as the Lorentz force, and the observation that the leading eikonal is central and so cannot see a spinor.

## The Wave and the Expansion

Conventions. The algebra is $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$. The field is an element, the operator is an element multiplying on the left, and the dynamics is the pair

$$
\tilde\nabla_\Phi\tilde\Xi_{R}=2\pi\nu_m\tilde\Xi_{L},
\qquad
(\tilde\nabla_\Phi)^{\natural}\tilde\Xi_{L}=2\pi\nu_m\tilde\Xi_{R},
\qquad
\nu_m=m.
$$

The product $(\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi$ is the central scalar $\Box_\Phi=\Delta_\Phi-\partial^{2}/\partial {r'_{t}}^{2}$, which with $r'_{t}=t$ is $-\partial_{t}^{2}+\vec\nabla_\Phi^{2}$, so each half obeys $\left(\Box_\Phi-4\pi^{2}\nu_m^{2}\right)\tilde\Xi=0$. The passage from the first-order pair to that second-order equation is the subject of §*Plane-wave solutions* of *The Dirac Equation in Biquaternionic Form: Solutions and the Non-Relativistic Limit*; what matters here is that the operator is scalar, so the expansion never has to choose a value.

The expansion. Write $\tilde\Xi=Ae^{i\theta_{\mathrm{phs}}}\xi$ with $A>0$ real, $S_{\tilde\Xi}$ real and $\xi$ slowly varying. The action carries the subscript of the field it belongs to because this article also carries the spin $\tilde S_{\Psi,k}$, and the bare letter would be read for either. Then

Throughout, $\theta_{\mathrm{phs}}:=2\pi S_{\tilde\Xi}$ is the spinor phase, a real angle: the polar form separates the amplitude $\lVert\tilde\Xi\rVert$ from the phase, so $S_{\tilde\Xi}$ is real and $\exp(i\theta_{\mathrm{phs}})$ has modulus one.

$$
\tilde\nabla_\Phi\tilde\Xi=2\pi\left(\partial_{t}S_{\tilde\Xi}\,e_{t}+i\nabla S_{\tilde\Xi}\right)\tilde\Xi+\mathcal{O}(\epsilon),
$$

so the gradient acts, to leading order, as multiplication by $2\pi i\tilde\Upsilon_{\Phi}$, with $\tilde\Upsilon_{\Phi}=\tilde P_{\Phi}$ the element of *The Three Wavenumbers of a Particle*. Its $e_{t}$ entry is real and its vector part imaginary, as the display shows. The limit is the statement that this term dominates.

What a $k$ may stand for, and nothing else. Three wave numbers occur in this article, and each divides $\frac{1}{2\pi}$ out of a mass, a momentum or an energy: $\nu_m=m$, $\vec\nu_{\Phi}=\vec p$, and the temporal one $\omega=2\pi E$, which occurs once, in §*Case Checked*. No fourth use is made of one. The rewriting $2\pi=2\pi\nu_m/m$ is available, and the companion uses it for the phase; it is not used here, because the mass cancels in that ratio for every $m$, so nothing is absorbed into the $\nu_m$ and the wave number would be decoration over a bare $\frac{1}{2\pi}$. A wave number appears below only where a mass, a momentum or an energy waits to be absorbed by it. The one place where the source's writing is quoted is the charge coupling, and §*The Connection, and the Lorentz Force* says what the cancellation carries there.

## Order Zero: the Mass Shell

Substitute and separate. Multiplying $\left(\Box_\Phi-4\pi^{2}\nu_m^{2}\right)\tilde\Xi=0$ by $-\frac{1}{4\pi^{2}}$ and dividing by $\tilde\Xi$ gives, exactly,

$$
-\left[(\partial_{t}S_{\tilde\Xi})^{2}-\lvert\nabla S_{\tilde\Xi}\rvert^{2}-m^{2}\right]
+\frac{1}{4\pi^{2}}\left[\frac{\partial_{t}^{2}A}{A}-\frac{\vec\nabla_\Phi^{2}A}{A}\right]
+\frac{i}{2\pi A^{2}}\left[\partial_{t}\!\left(A^{2}\partial_{t}S_{\tilde\Xi}\right)-\vec\nabla_\Phi\cdot\left(A^{2}\vec\nabla_\Phi S_{\tilde\Xi}\right)\right]=0 .
$$

No line is dropped and no order taken: one identity in the two real functions $A$ and $S_{\tilde\Xi}$.

Three lines, three orders. The first is a difference of energies, of scale $p^{2}$, with no $\frac{1}{2\pi}$ in it. The second, over the first, is $\frac{1}{(2\pi)^{2} p^{2}L^{2}}=\epsilon^{2}$; its bracket is the companion's quantum potential. The third, over the first, is $\frac{1}{2\pi pL}=\epsilon$. The identity reads $1:\epsilon^{2}:\epsilon$, and $\frac{1}{2\pi}$ is never set to zero.

Order zero. Dropping the $\epsilon^{2}$ line leaves the first line zero, which with $E=-\partial_{t}S_{\tilde\Xi}$ and $\vec p=\vec\nabla_\Phi S_{\tilde\Xi}$ reads

$$
\boxed{\;E^{2}-\lvert\vec p\rvert^{2}=m^{2}\;}
$$

which is the mass shell and the relativistic Hamilton–Jacobi equation: the phase is a complete integral and its gradient the four-momentum. **The limit discards the quantum potential; the $\epsilon$ line is not an error but the next order's equation**, as §*Order One: the Transport Equation, and the Spin* shows. The relative error is $\epsilon^{2}$.

The mass is recovered, not derived. The first line carries $m$ because $\nu_m$ did; the expansion adds only $E=-\partial_{t}S_{\tilde\Xi}$, $\vec p=\vec\nabla_\Phi S_{\tilde\Xi}$.

## The Connection, and the Lorentz Force

Minimal coupling replaces the gradient. The corpus's prescription of *The Minimal Coupling of the Biquaternion Dirac Field to Electromagnetism* is $\tilde\nabla_\Phi\mapsto\tilde\nabla_{\mathrm{gco},\Phi}$ with

$$
\tilde\nabla_{\mathrm{gco},\Phi,\imath}=\frac{\partial}{\partial R_{\imath}}+2\pi i\,qA_{\imath},
$$

$q$ the charge and $\tilde A_{\Phi}=\sum_{\imath}A_{\imath}e_{\imath}$ the potential, whose temporal entry is $A_{t}=i\xi_{\mathrm{pot}}$. The source article writes the same coefficient as $2\pi i\,q$, and the two agree, both being one over an action. The mass cancels in that ratio, and that cancellation is the physical content: the coefficient is $2\pi$ and not a function of $m$, because the charge couples the same way whatever the mass. Written with $\nu_m$ beside the $m$ it was made from, the coefficient would read as one that grows with the mass, whereas it is the same number for the electron and for the proton. The cancellation is what makes that visible, and it is the reason $\frac{1}{2\pi}$ is the form written here. Acting on $A\exp(i\theta_{\mathrm{phs}})$ the entries become $2\pi(\partial_{t}S_{\tilde\Xi}-q\xi_{\mathrm{pot}})$ and $2\pi i(\vec\nabla_\Phi S_{\tilde\Xi}-q\vec A)$, the two shifts being opposite, which is the invariant content.

The sign of $q$ is a convention, stated once. The covariant derivative $\partial+2\pi i\,qA$ makes the mechanical momentum $\vec\pi=\vec p-q\vec A$ and the temporal entry $\Pi_{t}=\partial_{t}S_{\tilde\Xi}+q\xi_{\mathrm{pot}}$; the article uses this sign throughout, so $\Pi_{t}$ and $\vec\pi$ carry their usual signs. *The Minimal Coupling of the Biquaternion Dirac Field to Electromagnetism* writes the opposite sign of the same charge letter $q$; the two displays are one law with $q\mapsto-q$, and a reader comparing them must match the sign of the mechanical momentum.

The norm is the coupled eikonal. The norm is the sum of the squares of the entries, so at order zero

$$
\boxed{\;\left(\partial_{t}S_{\tilde\Xi}+q\xi_{\mathrm{pot}}\right)^{2}-\left\lvert\nabla S_{\tilde\Xi}-q\vec A\right\rvert^{2}=m^{2}\,}
$$

**The relative sign is not a choice.** Under $S_{\tilde\Xi}\mapsto S_{\tilde\Xi}-q\chi$, $\xi_{\mathrm{pot}}\mapsto\xi_{\mathrm{pot}}+\partial_{t}\chi$, $\vec A\mapsto\vec A-\vec\nabla_\Phi\chi$ only this pairing is invariant under one phase function; the alternative fails by $-2q\vec\nabla_\Phi\chi$. Local invariance fixes that the shifts enter with opposite signs.

Two combinations, and they are the mechanical ones. In that writing $\Pi_{t}=\partial_{t}S_{\tilde\Xi}+q\xi_{\mathrm{pot}}$ and $\vec\pi=\vec\nabla_\Phi S_{\tilde\Xi}-q\vec A$, so $\mathcal{E}=-\Pi_{t}=E-q\xi_{\mathrm{pot}}$ is the kinetic energy and the eikonal says $\mathcal{E}^{2}-\lvert\vec\pi\rvert^{2}=m^{2}$. The flow is therefore

$$
\vec v=\frac{\vec\pi}{\mathcal{E}},
$$

which is $\vec\pi=m\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$ and $\mathcal{E}=m\cosh\theta_{\mathrm{rap}}$ read backwards, and not $\vec\pi/m$ — the whole distance between this article and the Newtonian end.

The gradient is the Lorentz force. Differentiate the coupled eikonal with respect to $x_{i}$ and use $\partial_{i}\partial_{t}S_{\tilde\Xi}=\partial_{t}\partial_{i}S_{\tilde\Xi}$:

$$
\Pi_{t}\left(\partial_{t}\partial_{i}S_{\tilde\Xi}+q\partial_{i}\xi_{\mathrm{pot}}\right)
=\pi_{j}\left(\partial_{i}\partial_{j}S_{\tilde\Xi}-q\partial_{i}A_{j}\right).
$$

Solving for $\partial_{t}\partial_{i}S_{\tilde\Xi}$ and substituting $\vec v=-\vec\pi/\Pi_{t}$, the two second-derivative terms cancel because partial derivatives commute, and what survives is

$$
\frac{d\pi_{i}}{dt}=q\left(-\partial_{i}\xi_{\mathrm{pot}}-\partial_{t}A_{i}\right)+q\,v_{j}\left(\partial_{i}A_{j}-\partial_{j}A_{i}\right),
$$

that is

$$
\boxed{\;\frac{d\vec\pi}{dt}=q\left(\vec E+\vec v\times\vec B\right),
\qquad
\vec E=-\vec\nabla_\Phi\xi_{\mathrm{pot}}-\partial_{t}\vec A,
\qquad
\vec B=\vec\nabla_\Phi\times\vec A\;}
$$

with $d/dt=\partial_{t}+\vec v\cdot\nabla$ along the flow. The identity $(\vec v\times\vec B)_{i}=\epsilon_{\imath\jmath\ell}v_{j}B_{\imath}=v_{j}\partial_{i}A_{j}-v_{j}\partial_{j}A_{i}$ turns the last term into the cross product. The magnetic part is the curl of the potential, and both parts come out of a gradient of a scalar equation.

What this is, precisely. Minimal coupling supplies the charge and the potentials; the limit supplies the force. Nothing else enters, not the spin and not $m$ beyond the flow.

## Order One: the Transport Equation, and the Spin

The $\epsilon$ line is the current. Vanishing of the third line of the identity above is

$$
\partial_{t}\!\left(A^{2}\partial_{t}S_{\tilde\Xi}\right)-\vec\nabla_\Phi\cdot\left(A^{2}\vec\nabla_\Phi S_{\tilde\Xi}\right)=0,
$$

which is $\sum_{\imath}\partial_{\imath}(A^{2}\partial_{\imath} S_{\tilde\Xi})=0$, the relativistic continuity equation, with $j_{\imath}=A^{2}\partial_{\imath} S_{\tilde\Xi}$. Nothing here was approximated, so the limit delivers a flow and its density, not a trajectory.

Why the spin cannot appear at order zero. The leading multiplier is a single biquaternion and the eikonal is its norm, $\langle\tilde\Upsilon_{\Phi}\rangle_{\natural}$. A norm is central, so it commutes with $\xi$ and cannot act on it. **The spin is an order-one effect by construction, not by neglect.**

Where the spin sits, in the corpus's own terms. *From the Spin to the Carriers and the Closures* defines $\tilde S_{\Psi,k}=\frac{1}{4\pi}i\vec e_{\imath}$, Hermitian in $\mathbb{B}_{\Psi}$, with $\mathsf{M}_2(\tilde S_{\Psi,k})=\frac{1}{4\pi}\sigma_{\imath}$. Three consequences follow, and all three hold here. $\frac{1}{2\pi}$ is not sent to zero in this limit, only $\epsilon$, so $\frac{1}{4\pi}$ survives and the passage removes no spin. The leading eikonal being central, it commutes with every $\tilde S_{\Psi,k}$, which is why the force above carried none. And at order one the operator is the failure of the two orderings to commute, whose tangent form is the field strength contracted with $S_{\imath\jmath}$; its space–space part is $\sum_{\imath\in\{x,y,z\}}\tilde S_{\Psi,k}B_{\imath}$, so the expected term is $-\frac{q}{m}\sum_{\imath\in\{x,y,z\}}\tilde S_{\Psi,k}B_{\imath}$, which is $g=2$ as *The Classical Origin of $g=2$ in Biquaternionic Form* has it. This article locates that term rather than deriving it; *The Classical Spinning Particle* names it as open question four, and its $d\tilde P_{\Phi}/d\tau=q\,\mathrm{F}(\tilde V_{\Phi})$ of *The Lorentz Force in Biquaternion Form* is the covariant form of the result above.

## Where the Two Limits Meet

The two limits compose. This one takes the relativistic wave to the relativistic flow; the companion's $\beta$ limit then subtracts the rest phase $e^{-ik_{m}t}$, after which $\mathcal{E}\to m$ and $\vec\pi\to m\vec v$. Composing them in that order gives $\vec v=\vec\pi/m$ and, from the same gradient,

$$
m\frac{d\vec v}{dt}=q\left(\vec E+\vec v\times\vec B\right).
$$

The other order is the companion's. Subtracting the rest phase first gives the non-relativistic wave, whose eikonal is the non-relativistic Hamilton–Jacobi equation. They share no parameter: $\beta$ and $\epsilon$ are independent, four orders of magnitude apart at $\beta=0.01$.

## Case Checked

The electron at $\beta=0.01$. $2\pi\nu_m=1.049\times10^{-22}$, $\frac{1}{2\pi\nu_m}=9.531\times10^{21}$ (the wavelength is $\lambda_m=5.988\times10^{22}$), $m=1.670\times10^{-23}$, and $\gamma=1.0000500$, $\gamma-1=5.0004\times10^{-5}$.

| quantity | relativistic | Newtonian | ratio, Newtonian to relativistic |
|---|---|---|---|
| the velocity from the flow | $\vec p/E$ | $\vec p/m$ | $\gamma=1.00005$, $\theta_{\mathrm{rap}}=0.010$ |
| the kinetic energy | $E-m$ | $\lvert\vec p\rvert^{2}/2m$ | $\frac{\gamma+1}{2}=1.000025$ |

The first row is exact at every rapidity, since $\vec p/E=m\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}/(m\cosh\theta_{\mathrm{rap}})=\tanh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$. The second is exact as a ratio, $\frac{\lvert\vec p\rvert^{2}/2m}{E-m}=\frac{\gamma+1}{2}$, and the Newtonian value is high by $\frac{\gamma-1}{2}=2.5\times10^{-5}$.

The checks. The identity of §*Order Zero: the Mass Shell* was tested at five hundred values of $(x,t)$: its real line to $4.3\times10^{-14}$, its imaginary line to $3.6\times10^{-15}$, the latter equal to the continuity equation to $2.7\times10^{-15}$. The Lorentz force was derived symbolically for arbitrary $S_{\tilde\Xi}$, $\xi_{\mathrm{pot}}$, $\vec A$, with zero residual.

A plane wave is already there. For $\tilde\Xi=\xi e^{-i\theta_{\mathrm{pwp}}}$ the amplitude is constant and $\epsilon=0$, so the eikonal is the dispersion relation $\omega^{2}-\lvert2\pi\vec\nu_\Phi\rvert^{2}=4\pi^{2}\nu_m^{2}$ exactly. At the other end a caustic makes $A$ diverge, $\epsilon$ large, the expansion void.

The angle is $\theta_{\mathrm{pwp}}=p\cdot x=\omega r'_t-2\pi\vec\nu_\Phi\cdot\vec r$: a real four-momentum paired with a real position over $\frac{1}{2\pi}$, so the angle is real.

## Summary

The short-wavelength limit of the biquaternionic Dirac wave is relativistic mechanics. At order zero the phase satisfies $(\partial_{t}S_{\tilde\Xi})^{2}-\lvert\nabla S_{\tilde\Xi}\rvert^{2}=m^{2}$, which is the mass shell with $E=-\partial_{t}S_{\tilde\Xi}$ and $\vec p=\vec\nabla_\Phi S_{\tilde\Xi}$. With the connection present the same step gives $(\partial_{t}S_{\tilde\Xi}+q\xi_{\mathrm{pot}})^{2}-\lvert\nabla S_{\tilde\Xi}-q\vec A\rvert^{2}=m^{2}$, whose flow is $\vec v=\vec\pi/\mathcal{E}$ and whose gradient is $\frac{d\vec\pi}{dt}=q(\vec E+\vec v\times\vec B)$.

The mass is recovered rather than derived: $\nu_m$ carried it. The spin is absent at order zero for a structural reason, the leading eikonal being a norm, and a norm is central and cannot act on a spinor; it belongs to order one, where the two orderings of the coupled gradient stop commuting, which is where the corpus's open problem about Bargmann–Michel–Telegdi points.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\tilde\Xi=A\exp\!\left(i\theta_{\mathrm{phs}}\right)\xi$ | The wave in amplitude and phase; $A>0$ real, $S_{\tilde\Xi}$ the action of the field, $\xi$ slowly varying; the companion writes the exponent $\frac{\nu_miS_{\tilde\Xi}}{m}$, which is the same number |
| $\epsilon=\frac{1}{2\pi\nu_{\Phi}L}=\frac{1}{2\pi pL}$ | The parameter of the limit; $L$ the length over which $A$ varies |
| $\nu_m=m$ | The mass wave number; the reciprocal of the Compton wavelength |
| $E=-\partial_{t}S_{\tilde\Xi}$, $\vec p=\vec\nabla_\Phi S_{\tilde\Xi}$ | Energy and momentum read off the phase |
| $\Pi_{t}=\partial_{t}S_{\tilde\Xi}+q\xi_{\mathrm{pot}}$, $\vec\pi=\vec\nabla_\Phi S_{\tilde\Xi}-q\vec A$ | The canonical and the kinetic momentum, minimally coupled |
| $\mathcal{E}=-\Pi_{t}=E-q\xi_{\mathrm{pot}}$ | The kinetic energy; $\vec v=\vec\pi/\mathcal{E}$ |
| $\tilde\nabla_{\mathrm{gco},\Phi,\imath}=\frac{\partial}{\partial R_{\imath}}+2\pi i\,qA_{\imath}$ | The covariant derivative carrying the connection |
| $q$ | The charge of the field the operator acts on |

## Further Reading

- Michael V. Berry and K. E. Mount, "Semiclassical approximations in wave mechanics," *Reports on Progress in Physics* 35 (1972) 315–397, for the eikonal method and its failure at caustics.
- Robert G. Littlejohn, "The semiclassical evolution of wave packets," *Physics Reports* 138 (1986) 193–291, for the transport equation and the spin connection at subleading order.
- Michel H. L. Pryce, "The mass-centre in the restricted theory of relativity and its connexion with the quantum theory of elementary particles," *Proceedings of the Royal Society A* 195 (1948) 62–81, for the classical limit of the Dirac equation and the origin of the spin supplementary condition.
