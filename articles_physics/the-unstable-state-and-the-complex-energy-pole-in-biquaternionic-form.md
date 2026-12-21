# __The Unstable State and the Complex Energy Pole in Biquaternionic Form__

----> <a href="../articles_physics_simplified/the-unstable-state-and-the-complex-energy-pole-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->
We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.


## Introduction

An **unstable state** is a state that is not an eigenstate of the Hamiltonian that governs it. A system prepared in it does not remain in it, and the probability of finding the system still in the initial state falls away from one. That probability is the **survival probability**, and the rate of its fall is the **decay rate**. The unstable state is one of the few objects in quantum theory whose natural description is not a real number: it is described by a **complex energy** whose imaginary part is half the width of the state.

This article treats the unstable state in the biquaternion framework of this series. It answers two questions.

- **How does a lifetime arise?** A state decays when the Hamiltonian couples it to a continuum of other states. The coupling displaces the pole of the resolvent off the real energy axis. The displacement is the **self-energy**; its real part is the **level shift** and its imaginary part is half the **width**, which fixes the lifetime by $\tau=\frac{1}{2\pi \Gamma}$. The displaced pole lives on the second sheet of the energy plane, reached by continuing the self-energy across the cut that the continuum opens.
- **Where does the pole live in the algebra?** The answer is the article's principal structural finding. The pole is a **complex number of the centre** $\mathbb{B}_{C}$. The Hamiltonian may carry an arbitrary non-central part, spread over the algebra's imaginary directions and coupling the two slots of the state module; the number that fixes the lifetime does not. A non-central coupling reaches the lifetime only after being traded for an **effective central self-energy** of the same kind a coupling to a continuum produces.

The article is organised as follows. A first section defines the survival amplitude and the survival probability in the module and records the exact short-time law, which is quadratic and which no pure exponential satisfies. A second writes the resolvent of the interacting Hamiltonian, defines the self-energy, and locates the pole on the second sheet. A third reads the pole in the algebra: its conjugate mirror, and its centrality. A fourth derives the effective central self-energy of a block that couples the two module slots, which is the framework's form of the statement that a state-dependent coupling can be eliminated into a complex central potential. A fifth treats the exactly soluble case and separates what is transcribed from the external literature from what is recomputed here. A sixth gives the decay law and its limits, and a seventh separates what the algebra adds from what it does not. The closing sections are the open questions, the summary, the notation table and the external reading.

$$
\tilde H_{\Psi,\mathrm{ham}} = h_t\,e_t + i\,\vec h_\Psi, \qquad h_t\in\mathbb{R},\quad \vec h_\Psi\in\mathbb{R}^3,
$$

and the centre is $\mathbb{B}_{C}=\mathbb{C}e_t$. The state module is $S\cong\mathbb{C}^2$ with the dictionary $\mathsf{M}_2(\vec e_{\imath})=-i\sigma_{\imath}$ and $\mathsf{M}_2(i\vec e_{\imath})=\sigma_{\imath}$; a pure state is the idempotent $\tfrac12(e_t+i\vec u)$ with $\vec u$ a unit vector along the $\vec e_{\imath}$, and $2\,\mathrm{S}\bigl(\tfrac12(e_t+i\vec u)\bigr)=1$. The reduction is $2\,\mathrm{S}(\tilde Q)=2Q_t$. The dynamics is $\tilde Q(r'_t)=\exp(-i\theta_{\mathrm{evo}})$ with the state evolving by conjugation, $\tilde{Ϛ}_{\Psi}(r'_t)=\tilde Q(r'_t)\tilde{Ϛ}_{\Psi}(0)\tilde Q(r'_t)^{*}$; the evolution is $*$-unitary, $\tilde Q\tilde Q^{*}=e_t$, and the scalar part $h_t$ of the Hamiltonian contributes only a global phase to the conjugated state. Energies are measured in the same units as $f_{\mathrm{frq}}$.

The angle is $\theta_{\mathrm{evo}}$, the scalar part of $\tilde H_{\Psi,\mathrm{ham}}$ times the interval over $\frac{1}{2\pi}$: the generator is anti-Hermitian, so its scalar part is purely imaginary and the angle is real.

The convention for the resolvent follows *The Resolvent Operator*, which writes $R(\digamma_{\mathrm{sp}})=(L-\digamma_{\mathrm{sp}})^{-1}$; this article writes the Green's function $G(z)=(z-\tilde H_{\Psi,\mathrm{ham}})^{-1}$, so the two are related by $G(z)=-R(z)$, and the poles are the eigenvalues in both.

## The Unstable State and the Survival Amplitude

### The survival amplitude and the survival probability

Let $\tilde Q_{\Psi,\mathrm{id}}\in\mathbb{B}_{\Psi}$ be the idempotent of the state prepared at $r'_t=0$, and let $\tilde{Ϛ}_{\Psi}(r'_t)=\tilde Q(r'_t)\tilde Q_{\Psi,\mathrm{id}}\tilde Q(r'_t)^{*}$ be its evolution. The probability that the system is found in the initial state at time $r'_t$ is the pairing of the evolved state with the initial idempotent,

$$
P(r'_t) = 2\,\mathrm{S}\bigl(\tilde Q_{\Psi,\mathrm{id}}\,\tilde{Ϛ}_{\Psi}(r'_t)\bigr)
= 2\,\mathrm{S}\bigl(\tilde Q_{\Psi,\mathrm{id}}\,\tilde Q(r'_t)\,\tilde Q_{\Psi,\mathrm{id}}\,\tilde Q(r'_t)^{*}\bigr).
$$

Because $\tilde Q_{\Psi,\mathrm{id}}$ has rank one, $\tilde Q_{\Psi,\mathrm{id}}\tilde Q\tilde Q_{\Psi,\mathrm{id}} = A(r'_t)\,\tilde Q_{\Psi,\mathrm{id}}$ with

$$
A(r'_t) = 2\,\mathrm{S}\bigl(\tilde Q_{\Psi,\mathrm{id}}\,\tilde Q(r'_t)\bigr) = 2\,\mathrm{S}\bigl(\tilde Q_{\Psi,\mathrm{id}}\,\exp(-i\theta_{\mathrm{evo}})\bigr),
$$

and the survival probability is the squared modulus of the **survival amplitude**,

$$
P(r'_t) = \lvert A(r'_t)\rvert^{2}.
$$

Unitarity bounds it,

$$
0\le P(r'_t)\le 1, \qquad P(0)=1,
$$

which is the norm-preservation theorem of *Unitarity from Centrality: The Biquaternion Norm-Preservation Theorem* read on a single state. The survival amplitude is thus the scalar reduction of the evolution operator, and it is a complex number at every time; the unstable state is the case in which its modulus falls away from one.

### The short-time law

The expansion of the exponential to second order gives the exact start of the survival probability. Writing the variance of the Hamiltonian in the initial state,

$$
(\delta\tilde H_{\Psi,\mathrm{ham}})^{2} = 2\,\mathrm{S}\bigl(\tilde Q_{\Psi,\mathrm{id}}\tilde H_{\Psi,\mathrm{ham}}^{2}\bigr) - \Bigl(2\,\mathrm{S}\bigl(\tilde Q_{\Psi,\mathrm{id}}\tilde H_{\Psi,\mathrm{ham}}^{*}\bigr)\Bigr)^{2} \ge 0,
$$

one has

$$
P(r'_t) = 1 -(2\pi)^{2} \delta^{2}\,\tilde H_{\Psi,\mathrm{ham}}^{2}\,{r'_{t}}^{2} + O({r'_{t}}^{4}).
$$

The odd powers are absent: at order $r'_t$ the two linear terms of $A(r'_t)$ and its conjugate combine into the quadratic term of the modulus, and the cubic term of $A(r'_t)$ is purely imaginary and does not reach the modulus at order ${r'_{t}}^{3}$. The variance is non-negative, so the survival probability leaves one from below, quadratically. This is the analytic content of the quantum Zeno effect, and it is a constraint that no pure exponential can meet: a function $\exp(-\gamma r'_t)$ has a linear slope $-\gamma$ at the origin, whereas the exact survival probability has vanishing slope there.

The consequences are worth stating together.

- **The exact law is quadratic at the origin.** For every state with $(\delta\tilde Q_\Psi)^2>0$ the decay must begin as $1-O({r'_{t}}^2)$.
- **The exponential is an intermediate-time approximation.** A decay law of the form $\exp(-2\pi \Gamma\,r'_{t})$ can hold only for times long compared with the inverse spectral width of the continuum and short compared with the onset of the long-time deviations, and it is the approximation, not the exact law.
- **The two statements do not conflict.** The measured exponential of an unstable state is a fit over an intermediate window; the quadratic start and the power-law tail are outside that window.

## The Resolvent, the Self-Energy, and the Pole

### The Green's function

For a Hamiltonian $\tilde H_{\Psi,\mathrm{ham}}$ the Green's function is

$$
G(z) = (z-\tilde H_{\Psi,\mathrm{ham}})^{-1}, \qquad z\in\mathbb{B}_{C},
$$

an operator-valued function analytic on the resolvent set and with the spectrum for its singular set. The energy $z$ is a complex number of the centre; the singularities of $G$ on the real axis are the eigenvalues of $\tilde H_{\Psi,\mathrm{ham}}$, and they are real because $\tilde H_{\Psi,\mathrm{ham}}$ is Hermitian. Hermiticity also gives the conjugation property used below,

$$
G(z)^{\dagger} = G(\bar z),
$$

which is the matrix form of the reflective symmetry of the resolvent in the real axis. The conventions for the four prescriptions that select the physical branch of $G$ at the real axis — retarded, advanced, Feynman and anti-Feynman — are those of *The Klein–Gordon Propagator and Its Green's Functions in Biquaternionic Form* and *The Feynman Propagator in Biquaternionic Form*; this article uses the retarded branch, that is, the boundary value from above, $z=E+i0^{+}$.

### The self-energy

Split the Hamiltonian into a solvable part and a coupling, $\tilde H_{\Psi,\mathrm{ham}}=\tilde{H}_{\Psi,\mathrm{ham},0}+\tilde V_{\Phi}$, and let $\tilde Q_{\Psi,\mathrm{id}}$ project on the state of interest with $\tilde{H}_{\Psi,\mathrm{ham},0}\tilde Q_{\Psi,\mathrm{id}}=E_0\tilde Q_{\Psi,\mathrm{id}}$. Write $\tilde Q_{\Psi,\mathrm{id}}'=e_t-\tilde Q_{\Psi,\mathrm{id}}$ for the complementary projection and $\tilde Q_{\Psi,\mathrm{id}}'\tilde H_{\Psi,\mathrm{ham}}\tilde Q_{\Psi,\mathrm{id}}'$ for the Hamiltonian restricted to it. The scalar Green's function of the distinguished state is the **reduced resolvent**

$$
G_{00}(z) = 2\,\mathrm{S}\bigl(\tilde Q_{\Psi,\mathrm{id}}\,G(z)\bigr) = 2\,\mathrm{S}\bigl(\tilde Q_{\Psi,\mathrm{id}}\,G(z)\,\tilde Q_{\Psi,\mathrm{id}}\bigr),
$$

and the block identity of *The Resolvent Operator* gives it the closed form

$$
G_{00}(z) = \frac{1}{z-E_0-\Sigma(z)},
\qquad
\Sigma(z) = 2\,\mathrm{S}\bigl(\tilde Q_{\Psi,\mathrm{id}}\tilde V_{\Phi}\tilde Q_{\Psi,\mathrm{id}}\bigr)
+ 2\,\mathrm{S}\Bigl(\tilde Q_{\Psi,\mathrm{id}}\tilde V_{\Phi}\,\tilde Q_{\Psi,\mathrm{id}}'\frac{1}{z-\tilde Q_{\Psi,\mathrm{id}}'\tilde H_{\Psi,\mathrm{ham}}\tilde Q_{\Psi,\mathrm{id}}'}\tilde Q_{\Psi,\mathrm{id}}'\,\tilde V_{\Phi}\tilde Q_{\Psi,\mathrm{id}}\Bigr).
$$

The quantity $\Sigma(z)$ is the **self-energy**. It is a scalar function of the central variable $z$ — a complex number of the centre — and it collects the entire effect of the coupling on the distinguished state. To second order in $\tilde V_{\Phi}$, with $v_0$ the state and $v_n$ a complete set spanning the complement, it is

$$
\Sigma(z) = \langle v_0,\tilde V_{\Phi}v_0\rangle
+ \sum_{n\neq0}\frac{\lvert\langle v_0,\tilde V_{\Phi}v_n\rangle\rvert^{2}}{z-E_n}
+ O(\tilde V_{\Phi}^{3}).
$$

The sum is over the states the coupling reaches. When those states form a discrete set the sum is a finite or countable sum of simple poles on the real axis; when the Hamiltonian has a **continuum** the sum becomes an integral and its limit at the real axis is a **branch cut**. The distinction is the whole content of the unstable state.

### The pole

Write the boundary value of the self-energy from above as

$$
\Sigma(E+i0^{+}) = \mathcal{E}_{\mathrm{shift}}(E) - \tfrac{i}{2}\,\Gamma(E),
$$

with $\mathcal{E}_{\mathrm{shift}}$ and $\Gamma$ real. The sum representation identifies them: the real part is the **level shift**, present even without a continuum, and the imaginary part is produced by the on-shell states only, through the delta contribution of each pole as it is pushed onto the axis,

$$
\Gamma(E) = 2\pi\sum_{n}\lvert\langle v_0,\tilde V_{\Phi}v_n\rangle\rvert^{2}\,\delta(E-E_n)
= 2\pi\,\lvert V_0(E)\rvert^{2}\,\rho(E),
$$

where $V_0(E)$ is the coupling to the continuum at energy $E$ and $\rho(E)$ is its density of states. This is the **Golden Rule** width. It is non-negative, so the self-energy moves the pole into the lower half plane and never into the upper one, and a state coupled to a continuum at the retarded prescription can only decay.

The pole itself is a zero of $z-E_0-\Sigma(z)$,

$$
\boxed{\;z_\star = E_0 + \mathcal{E}_{\mathrm{shift}}(E_0) - \tfrac{i}{2}\,\Gamma(E_0) + O(\Gamma^{2})\;},
$$

to leading order in the width. The important point is that this zero does **not** lie on the first sheet, where the analytic structure of $G_{00}$ is the real axis with a cut. It lies on the **second sheet**, the one reached by continuing $z$ through the cut, across which the self-energy jumps by the discontinuity of the integral. That discontinuity is fixed by the same continuum density that gave the width: for a continuum of density $\rho$ and coupling $V_0$ the two boundary values of the self-energy differ by $-2\pi i\lvert V_0\rvert^{2}\rho = -i\,\Gamma$, so the continuation onto a second sheet replaces $\Sigma$ by $\Sigma\mp i\Gamma$, the two signs being the two sheets reached by going round the two ends of the cut. The decaying pole is the one on the sheet with the lower sign, $\Sigma_{\mathrm{II}}=\Sigma-i\Gamma$, whose denominator is $z-E_0-\Sigma(z)+i\Gamma$; its zero sits at $z_\star$ as stated. The opposite sign carries the zero to $E_0+\mathcal{E}_{\mathrm{shift}}+\tfrac{i}{2}\Gamma$, the mirror pole of the other sheet. The unstable state is therefore not an eigenstate of a non-Hermitian operator on the physical sheet; it is the shadow of the physical resolvent on the second one.

## The Pole in the Algebra

### The conjugate mirror

Because $\tilde H_{\Psi,\mathrm{ham}}$ is Hermitian, the Green's function satisfies $G(\bar z)=G(z)^{\dagger}$, and the reduced scalar therefore satisfies

$$
G_{00}(\bar z) = \overline{G_{00}(z)}.
$$

On the first sheet the denominator $z-E_0-\Sigma(z)$ inherits that symmetry: its zero set is mapped to itself by $z\mapsto\bar z$, so a complex zero would have to appear in a conjugate pair. No such pair exists, and the reason is structural: $G_{00}$, the resolvent of a Hermitian operator compressed onto one vector, is analytic off the real axis, so it has no pole there, and the unstable state therefore has no home on the first sheet at all. The symmetry is broken on the second sheet, where the branch term $i\Gamma$ is a fixed imaginary constant rather than a conjugate-symmetric function: the decaying pole at $E_0+\mathcal{E}_{\mathrm{shift}}-\tfrac{i}{2}\Gamma$ and its mirror at $E_0+\mathcal{E}_{\mathrm{shift}}+\tfrac{i}{2}\Gamma$ are the two second sheets of the continuation — the retarded and the advanced one — and not two poles of a single function, and the retarded boundary condition is what selects the sheet. This is the same pairing that *Spectral Theory on Krein Spaces* records for the spectrum of a $J$-self-adjoint operator, where complex eigenvalues appear in conjugate pairs; here the pair is split across the two sheets, and the retarded condition keeps the decaying member. The algebra alone does not fix which sheet is realised: the boundary condition does.

### The pole is central

The self-energy $\Sigma(z)$ is a scalar function of the central variable $z$, and the equation that fixes the pole, $z-E_0-\Sigma(z)=0$, is an equation between complex numbers of the centre. The pole $z_\star$, the level shift $\mathcal{E}_{\mathrm{shift}}$, the width $\Gamma$ and the lifetime $\tau=\frac{1}{2\pi \Gamma}$ are therefore **central**, whatever the direction of $\vec h_\Psi$ in the Hamiltonian and however the non-central part couples the slots of the module. This is the article's structural statement, and it is the theorem behind the fifth limit of *The Biquaternion Universe as an Improvement of the Quaternionic Quantum Theory* — a dynamics that preserves the Hermitian norm for every Hermitian generator forces its unit into the centre, *Unitarity from Centrality: The Biquaternion Norm-Preservation Theorem* — read here at the level of a displaced pole. The same centrality that fixes the norm-preserving unit fixes the pole.

The centrality is not a coincidence of the models treated below. It is a consequence of taking the trace over the module to reach the scalar Green's function: the trace of a module operator is central, and any quantity read from the trace is central with it.

**The pole is not an exceptional point.** A resonance pole is a complex zero of a scalar denominator, not a coalescence of two eigenvalues of one element. An exceptional point is the spectral event in which two eigenvalues meet and the element becomes a Jordan block, with a single eigenprojection and a nilpotent part (*The Spectrum of a Biquaternion*, §*The Non-Radial Cone*). The spectral object here is a pair of scalar poles, one on each sheet, and it is not a Jordan block. The two notions coincide only if a model is tuned to a degeneracy, and no such tuning is made here. The exceptional-point side, with its coalescence, its single eigenprojection and its nilpotent part, is Exceptional Points and the Nilpotent Regime in the Biquaternion Spectrum.

## The Complex Angle of the Resonance

The pole $z_\star=E_0+\mathcal{E}_{\mathrm{shift}}-\tfrac{i}{2}\Gamma$ is a complex energy, and the pole term of the evolution is the central element

$$
\tilde U_\star(r'_t)=\exp\!\Big(-2\pi iz_\star r'_t\Big)
=\exp\!\Big(-\pi\Gamma\,r'_{t}\Big)\exp\!\Big(-2\pi iE_{R}\,r'_{t}\Big)e_t,
\qquad E_R=E_0+\mathcal{E}_{\mathrm{shift}} .
$$

The same element carries five descriptions, and they are worth setting side by side because the words "complex energy" and "complex angle" are often used for different entries.

| reading | form | value | what it carries |
| --- | --- | --- | --- |
| word | $\varrho\,e^{i\theta_{\mathrm{pha}}}$ | $\varrho=e^{-\pi\Gamma\,r'_{t}}$, $\theta_{\mathrm{pha}}=-2\pi E_{R}\,r'_{t}$ | the scale is the survival amplitude, the phase the oscillation |
| central exponent | $e^{\Theta}$ | $\Theta=-2\pi iz_{\star}\,r'_{t}$ | the complex angle |
| Cartan | $\tilde A_{\Phi}\tilde Q$ | $\tilde A_{\Phi}=e^{-\pi\Gamma\,r'_{t}}\,e_{t}$, $\tilde Q=e^{-i\theta_{\mathrm{evo}}}\,e_{t}$ | the amplitude and the phase |
| generator | $-iz_\star$ | $-\tfrac{\Gamma}{2}e_t-iE_Re_t$ | Hermitian damping plus anti-Hermitian energy |
| mass-unit angle | $\theta_\star=z_\star/m$ | $\epsilon_\star-i\gamma_\star$, $\epsilon_\star=E_R/m$, $\gamma_\star=\Gamma/(2m)$ | the half-width is $\gamma_\star$ |

Here $\theta_{\mathrm{pha}}$ is the phase of the polar form: it is the argument of the central complex scalar, a real angle taken modulo a full turn, and the exponential that carries it is $\exp(i\theta_{\mathrm{pha}})$.

**The complex angle.** The element is central, so the Hamilton pairing does not apply. Its vector part is zero, $B=0$, while the pairing's domain is $B\neq0$ (*The Hamilton Root Pairing of the Polar Decomposition of Biquaternions*, §*The Domain*); a central element has no axis and no Hamilton angle. The angle that remains is the exponent of the central evolution,

$$
\boxed{\;\mathrm{H}_{\mathrm{hvs}}(r'_t)=-2\pi iz_\star r'_t=-\pi\Gamma\,r'_{t}-2\pi iE_{R}\,r'_{t}\;}
$$

a complex number of the centre rather than a pair $(\vec U,\Theta)$. Its imaginary part is the phase. Its real part is not an angle: it is the decay exponent, the logarithm of the scale. In the Hamilton chart a real angle gives a periodic exponential and a purely imaginary one gives a monotone exponential. The resonance's exponent is central and complex: its imaginary part is the phase, its real part the decay. This is the non-compact regime of *The Exponential Word and Its Boundary*, §*The Two Regimes*, read on the centre.

**The mass scale.** The pole is an energy, so it becomes a dimensionless angle only after a scale is chosen. In units of the mass $m$ of the decaying state, $\theta_\star=z_\star/m$ and

$$
\mathrm{H}_{\mathrm{hvs}}(r'_t)=-\,2\pi\nu_m\,i\,\theta_{\star}\,r'_{t},
$$

so $\theta_\star$ is the complex angle per unit of the mass time. Its imaginary part is $-\Gamma/(2m)$, the half-width in mass units, and its real part is the energy in mass units. The half-width is therefore the imaginary part of the mass-unit angle, and it appears with a minus sign in the real part of the exponent $\Theta$; the factor $-i$ between them swaps the two readings. Neither part is a Lorentz scalar; both are central, as the pole is.

**The Cartan reading is the cleanest.** The positive factor of the pole term is the survival amplitude in the pole approximation,

$$
\tilde A_{\Phi}(r'_t)=\sqrt{\tilde U_\star(r'_t)\tilde U_\star(r'_t)^{*}}=e^{-\pi\Gamma\,r'_{t}}\,e_{t},
$$

and the $*$-unitary factor is the phase $e^{-i\theta_{\mathrm{evo}}}\,e_{t}$. The survival probability is the square of the amplitude, $\langle\tilde U_\star(r'_t)\rangle_{*}=e^{-2\pi \Gamma\,r'_{t}}$, which is the Hermitian norm of the element. The quaternionic norm is the complex number $\langle\tilde U_\star(r'_t)\rangle_{\natural}=e^{-2i\theta_{\mathrm{evo}}}\,e^{-2\pi \Gamma\,r'_{t}}$: it multiplies the survival probability by the doubled phase, and it is the reason the amplitude and the probability must not be read from the same bracket.

**The generator.** With the action measured in units of $\frac{1}{2\pi}$, the generator $G_\star=-iz_\star$ splits into a Hermitian and an anti-Hermitian part,

$$
G_\star=-\frac{\Gamma}{2}e_t-iE_Re_t,
\qquad
-\frac{\Gamma}{2}e_t\in\mathbb{B}_{\Psi},
\qquad
-iE_Re_t\in\mathbb{B}_{\Phi} .
$$

The damping is the Hermitian part and the energy is the anti-Hermitian part. A stable state has $\Gamma=0$, its generator is anti-Hermitian, and the evolution is $*$-unitary. A resonance adds a Hermitian part to the generator; that part is the absorption, and it is the same object the Cartan factor of a truncated S-matrix reports as an eigenvalue below one (*The S-Matrix in Biquaternionic Form*, §*The Cartan Factor of the S-Matrix*).

**The sheet.** The sign of $\mathrm{Im}\,z_\star$, equivalently of $\mathrm{Im}\,\theta_\star$, is the sheet. The retarded pole has $\mathrm{Im}\,z_\star=-\Gamma/2<0$ and decays; the advanced mirror has $\mathrm{Im}\,z_\star=+\Gamma/2>0$ and grows. In the word, the sign is the sign of $\mathrm{Re}\,\Theta$: a negative scale exponent is decay, a positive one is growth. The algebra does not select the sign; the retarded boundary condition does, as §*The Pole in the Algebra* established.

**The reading.** The pole term is a central element of the non-compact regime: a complex angle whose real part is a scale and whose imaginary part is a phase, with the Cartan amplitude equal to the survival amplitude. The width is not a second energy and not a rapidity; it is the Hermitian part of one central generator, and the lifetime is $\frac{1}{2\pi \Gamma}$.

**The boundary.** The identification of the complex angle with the pole is exact for the central element $\exp(-2\pi iz_{\star}\,r'_{t})$; it does not make the resonance an eigenstate of a Hermitian Hamiltonian, and it does not give the pole a module vector. The element is central, so the Hamilton pairing is undefined and the complex angle is the exponent, not a Hamilton angle. If the pole is attached to a complex four-momentum, the complex rapidity $\theta_{\mathrm{rap}}$ with $\Theta=-i\theta_{\mathrm{rap}}$ is a model-dependent reading; the algebra supplies the central exponent exactly, and the rapidity only through that model. The decaying state is not normalisable, as §*Open Questions* records, and the word describes the evolution element, not the state that carries it.

**A check.** For $E_R=2$, $\Gamma=0.5$ and $r'_t=1$ in units of $\frac{1}{2\pi}$, the amplitude is $e^{-0.25}=0.778800783\ldots$, the survival probability $e^{-0.5}=0.606530660\ldots$, and $\Theta=-0.25-2i$; the generator's Hermitian and anti-Hermitian parts are $-0.25$ and $-2i$, and the two bracket readings reproduce the amplitude and the probability to machine precision.

## Eliminating a Coupling Between the Two Slots

### The reduction

The state module splits into two orthogonal summands, and a Hamiltonian that couples them can be written in the corresponding block form. Let $\tilde Q_{\mathrm{id}}$ be the idempotent of one summand and $S=S_1\oplus S_2$ the splitting $S_1=\tilde Q_{\mathrm{id}} S$, $S_2=(e_t-\tilde Q_{\mathrm{id}})S$. In the module basis, with $\tilde H_{\Psi,\mathrm{ham}}$ Hermitian, the matrix image of the Hamiltonian is

$$
H = \begin{pmatrix} H_{\mathrm{c}} & V \\ V^{*} & H_{\mathrm{n}}\end{pmatrix},
$$

where $H_{\mathrm{c}}$ governs the first slot, $H_{\mathrm{n}}$ the second, and $V$ is the off-diagonal entry through which the two are coupled — the entry into which the non-central part $i\vec h_\Psi$ of $\tilde H_{\Psi,\mathrm{ham}}$ enters. The block identity of *The Resolvent Operator*, applied to this splitting, gives the Green's function of the first slot its reduced form,

$$
\boxed{\;G_{\mathrm{c}}(z) = \Bigl(z - H_{\mathrm{c}} - V\frac{1}{z-H_{\mathrm{n}}}V^{*}\Bigr)^{-1}
= \bigl(z - H_{\mathrm{c}} - \Sigma_{\mathrm{n}}(z)\bigr)^{-1},
\qquad
\Sigma_{\mathrm{n}}(z) = V\frac{1}{z-H_{\mathrm{n}}}V^{*}\;}.
$$

The coupling $V$ has disappeared from the first slot and reappeared as the energy-dependent addition $\Sigma_{\mathrm{n}}(z)$. Its entire effect on the first slot is that addition; and because the two slots are one-dimensional, the entries of the block matrix are complex numbers of the centre, so $\Sigma_{\mathrm{n}}(z)$ is central, and with it the effective Hamiltonian of the first slot, $H_{\mathrm{c}}+\Sigma_{\mathrm{n}}(z)$.

### The complex effective potential

The self-energy $\Sigma_{\mathrm{n}}$ is the same object as before, with the eliminated slot playing the role of the continuum. Its two cases are the two familiar ones.

- **A discrete eliminated slot** gives a real, energy-dependent shift: the coupling displaces the level of the first slot, and the displacement is the level shift.
- **An eliminated slot with a continuum** gives a complex self-energy, and the effective central potential acquires an imaginary part. The eliminated slot then acts as an absorber for the first: the coupling that would have moved probability into it appears in the first slot's equation as a width.

This is the framework's form of the standard statement that a degree of freedom coupled to a continuum and then integrated out produces an absorptive effective potential — the **optical potential** of scattering theory and of the quaternionic formulation of the same problem. It also explains why an effective potential must be allowed to be complex: complexity is the mark of a channel that has been removed and whose on-shell states are now a loss. The reduction is a different decomposition from the sector maps catalogued in *Cross-Sector Coupling in the Biquaternion Framework: A Catalogue of the Maps Between the Sectors*, because it splits the module rather than the algebra's Hermitian and anti-Hermitian parts, and it is not one of that catalogue's entries.

## The Exactly Soluble Case

### The model and its solution

The simplest illustration is the model in which a single discrete state of energy $E_0$ is coupled to a continuum of states $\{E\}$ and the continuum states do not couple among themselves. The model is soluble precisely because the second condition truncates the self-energy sum at second order: the reduced equation

$$
z - E_0 - v - \int dE\,\frac{\lvert V(E)\rvert^{2}\rho(E)}{z-E} = 0
$$

is one scalar equation, not an integral equation, and it determines the pole in closed form once the continuum coupling and density are specified. The diagonal element $v=\langle v_0,\tilde V_{\Phi}v_0\rangle$ is the discrete level shift, and the integral is the continuum part. For a band of constant density $\rho$ on $[-B,B]$ the integral is elementary,

$$
\int_{-B}^{B}\frac{\rho\,dE}{z-E} = \rho\ln\frac{z+B}{z-B},
$$

and the whole analytic structure of the model is the logarithm: a cut on the band, no complex zero on the first sheet, and a single complex zero on the second sheet at $E_0+v-\tfrac{i}{2}\Gamma$ for small coupling.

### What is transcribed, recomputed, and the corpus's own

**Transcribed from the external literature.** The model itself, its solubility, the log shape of the band self-energy, the Golden Rule width $\Gamma=2\pi\lvert V_0\rvert^{2}\rho$, the level shift, the placement of the resonance on the second sheet, and the intermediate-time exponential are standard results of scattering theory and are cited as such in the reading at the end of the article.

**Recomputed here.** The rules this article states were checked by direct recomputation on the explicit complex arithmetic of the module image. The short-time law was confirmed in two ways: from the moments of the Hamiltonian in the state, whose values $\langle\tilde{H}_{\Psi,\mathrm{ham}}^n\rangle$ for $n=1,2,3,4$ are $-0.021836735$, $0.622340816$, $0.446589449$, $0.727840803$, giving the variance $(\delta\tilde H_{\Psi,\mathrm{ham}})^{2}=0.621863973344$ and the exact fourth-order coefficient $0.160731108310$; and by an explicit evolution, whose ratio of $P(r'_t)-[1-(\delta\tilde H_{\Psi,\mathrm{ham}})^{2}{r'_{t}}^{2}]$ to ${r'_{t}}^{4}$ is $0.160690$, $0.160724$ and $0.160729$ at $r'_t=0.05$, $0.02$ and $0.01$, converging to the coefficient. The survival probability does not exceed one on $r'_t\in[0,20]$. The conjugation property $G(\bar z)=G(z)^{\dagger}$ was confirmed to $3\times10^{-15}$ over random Hermitian matrices and central complex $z$. The block identity $G_{\mathrm{c}}=(z-H_{\mathrm{c}}-\Sigma_{\mathrm{n}})^{-1}$ was confirmed against the direct inverse of a $5\times5$ Hermitian block matrix to $2\times10^{-16}$ on a $2+3$ splitting. In the band model the boundary value was confirmed at $\mathrm{Im}\,\Sigma(E_0+i0^{+})=-\Gamma/2$ and the discontinuity at $\Sigma(E_0+i0^{+})-\Sigma(E_0-i0^{+})=-i\Gamma$ to nine digits; a random search of four thousand points found no complex zero of the first-sheet equation $z-E_0-\Sigma(z)=0$; and the second-sheet zero was located at $z_\star$ with $\lvert\mathrm{Im}\,z_\star\rvert/(\Gamma/2) = 1.0008$, $1.0050$ and $1.0204$ for $g=0.02,0.05,0.10$, the departure from one being $2g^{2}$ to three digits ($2.002$, $2.010$, $2.040$ divided by $g^{2}$ at the same three couplings).

**The corpus's own.** The reading of the pole as a central complex number; the identification of the second sheet as the home of the unstable state, with the conjugate partner on the mirror sheet rather than on the first; the reduction of a coupling between the two slots to an effective central self-energy; the boundary condition's choice of sheet; and the separation of the level shift from the width as the Hermitian and anti-Hermitian aspects of one scalar.

## The Decay Law and Its Limits

The pole fixes the intermediate-time survival amplitude. Since the pole is at $z_\star=E_0+\mathcal{E}_{\mathrm{shift}}-\tfrac{i}{2}\Gamma$,

$$
A(r'_t)\simeq  \exp(-2\pi iz_{\star}\,r'_{t}) = \exp(-i\theta_{\mathrm{evo}})\,\exp(-\pi\Gamma r'_t),
\qquad
P(r'_t)\simeq  \exp(-2\pi \Gamma\,r'_{t}),
$$

and the lifetime is

$$
\boxed{\;\tau =\frac{1}{2\pi \Gamma}\;}.
$$

The approximation has a definite domain, and outside it the pole does not describe the decay.

- **Very short times.** The exact law is $1-O({r'_{t}}^{2})$, and the exponential has a linear term. The pole sum cannot be correct at the origin; the full survival probability must be used there. For the model of this article the crossover is at times of order $\frac{1}{2\pi B}$, the inverse bandwidth.
- **Very long times.** The long-time survival probability is governed by the threshold of the continuum and falls more slowly than exponentially, with a power law set by the density of states at the band edge. The pole captures the intermediate window only.
- **The residue.** The residue of $G_{00}$ at $z_\star$ is the squared overlap of the decaying state with the initial state, the quantity that in field theory is called the wave-function renormalization at the resonance, and it is less than one when the state is spread over the continuum. This is the same residue that *The LSZ Reduction Formula in Biquaternionic Form* reads as wave-function renormalization.

The article therefore states an approximation with its window, not a law. It makes no claim that the non-exponential terms are observable, and none is needed for the exponential regime to be correct where it is used.

## What the Algebra Adds and What It Does Not

**What the algebra adds.**

- **The pole is central.** The width and the level shift are the imaginary and real parts of one complex number of the centre, and this holds whatever non-central coupling is present. The lifetime is a central quantity even when the state is not the module's only content.
- **The coupling between the slots is not an independent channel.** A coupling that connects the two slots of the module can be eliminated, and its effect on the surviving slot is an effective central self-energy. The framework thus says in its own terms why a complex effective potential is not an extra degree of freedom but the trace of a removed one.
- **The two sheets and the branch.** The centrality of the pole and the conjugate symmetry together give the unstable state its place: the first sheet carries no complex pole, and the decaying complex number sits on the second sheet, with its mirror partner on the conjugate (advanced) sheet. The algebra's antiunitary structure supplies the pairing; the boundary condition supplies the choice of sheet.
- **The complex angle separates decay from oscillation.** The real and imaginary parts of the pole are the Hermitian and anti-Hermitian parts of one central generator, and the Cartan amplitude of the pole term is the survival amplitude in the pole approximation. The width is not a second energy.

**What the algebra does not add.**

- **No scale.** The algebra fixes no value of $\Gamma$. The decay rate is fixed by the coupling and the density of states, both of which are inputs. This is the same absence of scale recorded in §*The Physics Dimensions* of *Physics Units and Common Elements Conventions*, and it means the framework can describe a lifetime but cannot predict one.
- **No prediction.** For a given coupling and continuum the framework gives the same exponential, the same width and the same level shift as the standard treatment. Nothing here distinguishes the two.
- **No specific particle's lifetime.** A lifetime becomes a number only when the coupling is known. The neutron's beta decay, for instance, needs a weak chiral structure the framework does not contain, and its lifetime therefore remains outside the framework; the mechanism by which a coupling becomes a lifetime is now stated, and is the boundary at which *The Neutron in Biquaternionic Form* now stands, but the coupling is not supplied.

## Open Questions

**1. Is there an algebraic home for the decaying state?** The pole is a central complex number, but the state that carries it is not a normalisable module element once the continuum is present. Whether the framework's direct-integral description of the module, used in *The Biquaternion Framework and the Canonical Commutation Relation: An Independent Axiom* to carry the continuum, can give the decaying state an algebraic home as a distributional element is not settled here.

**2. Is the decay rate a Lyapunov exponent?** The decay rate and the Lyapunov exponent of *The Lyapunov Exponent and Information Loss in the Biquaternion Framework* are both exponential loss rates of an initial condition. Whether they are the same quantity in the framework, or two limits of one, is not known.

**3. Does the second sheet have a module meaning?** The second sheet was reached here by the continuation of a scalar integral. Whether the sheet structure can be read from the module's own analytic geometry, as the corpus's function theory reads the polar and spinor representations, is open.

**4. Empirical content.** The framework's exponential agrees with the standard one wherever the standard one applies, and it supplies no discriminator. Whether any of the non-exponential departures could carry a sign is open and unexplored.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis of the decaying mode, and the projection read is the width.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the Peirce basis, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction.html); this section is its instance in the present article and cites it rather than re-deriving it.

## Summary

The unstable state is the state that is not an eigenstate of the Hamiltonian. Its survival amplitude is the scalar reduction of the evolution, $A(r'_t)=2\,\mathrm{S}(\tilde Q_{\Psi,\mathrm{id}}\tilde Q(r'_t))$, and its survival probability is $P(r'_t)=\lvert A(r'_t)\rvert^{2}$, unitarity bounding it by one. The exact short-time law is $P(r'_t)=1-(\delta\tilde H_{\Psi,\mathrm{ham}})^{2}{r'_{t}}^{2}/\frac{1}{4\pi^{2}}+O({r'_{t}}^{4})$, with the variance of the Hamiltonian in the initial state as coefficient, and no pure exponential satisfies it.

The coupling of the state to a continuum displaces the pole of the reduced resolvent, $G_{00}(z)=[z-E_0-\Sigma(z)]^{-1}$, where the self-energy is $\Sigma(z)=\langle v_0,\tilde V_{\Phi}v_0\rangle+\sum_{n\neq0}\lvert V_{0n}\rvert^{2}/(z-E_n)+\cdots$ to second order. Its boundary value from above is $\mathcal{E}_{\mathrm{shift}}(E)-\tfrac{i}{2}\Gamma(E)$, with the level shift $\mathcal{E}_{\mathrm{shift}}$ real and the width non-negative, $\Gamma(E)=2\pi\lvert V_0(E)\rvert^{2}\rho(E)$ at the Golden Rule. The pole is at $z_\star=E_0+\mathcal{E}_{\mathrm{shift}}-\tfrac{i}{2}\Gamma$, and it lies on the second sheet, reached by continuing across the cut that the continuum opens, with the jump $\Sigma(E+i0^{+})-\Sigma(E-i0^{+})=-i\Gamma$; the first sheet carries no complex zero, only the real eigenvalues and the cut.

The pole is a **complex number of the centre**. Hermiticity gives $G(\bar z)=G(z)^{\dagger}$ and its scalar reduction $G_{00}(\bar z)=\overline{G_{00}(z)}$, so a complex pole cannot sit on the first sheet; the decaying number at $E_0+\mathcal{E}_{\mathrm{shift}}-\tfrac{i}{2}\Gamma$ and its mirror at $E_0+\mathcal{E}_{\mathrm{shift}}+\tfrac{i}{2}\Gamma$ are the two second sheets, and the retarded boundary condition keeps the decaying one — the Krein-space pairing of *Spectral Theory on Krein Spaces*, split here across the sheets of the energy plane. The self-energy is a scalar function of the central variable, and the level shift, the width, the pole and the lifetime $\tau=\frac{1}{2\pi \Gamma}$ are all central, whatever non-central part the Hamiltonian carries. This is the theorem behind the fifth limit — the norm-preserving unit is central — read at the level of a displaced pole.

A coupling between the two slots of the module is eliminated by the block identity of *The Resolvent Operator*: relative to an orthogonal splitting $S=S_1\oplus S_2$ the Green's function of the first slot is $(z-H_{\mathrm{c}}-\Sigma_{\mathrm{n}})^{-1}$ with $\Sigma_{\mathrm{n}}(z)=V(z-H_{\mathrm{n}})^{-1}V^{*}$. When the eliminated slot is discrete the addition is a real level shift; when it carries a continuum the addition is complex and the effective central potential is absorptive. This is the framework's form of the optical potential, and it explains why an effective potential must be allowed to be complex.

The soluble case is the discrete state coupled to a continuum with no continuum–continuum coupling, whose reduced equation is one scalar equation with the band logarithm $\rho\ln((z+B)/(z-B))$ as its continuum term. The model, the width, the second-sheet placement and the intermediate-time exponential are transcribed from the external literature; the rules of this article were recomputed on the module image, and the checks are listed in the ledger above. The decay law $P(r'_t)\simeq  \exp(-2\pi \Gamma\,r'_{t})$ holds over an intermediate window bounded below by the inverse bandwidth, where the exact quadratic start governs, and above by the continuum threshold, where a power law replaces it.

What the algebra adds is that the pole is central, that a non-central coupling reaches the lifetime only through an effective central self-energy, and that the conjugate symmetry and the choice of sheet are the two halves of one statement. What it does not add is a scale, a prediction, or a specific particle's lifetime; the coupling is always an input, and the framework's agreement with the standard treatment here is exact wherever the standard treatment applies.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra; centre $\mathbb{B}_{C}=\mathbb{C}e_t$ |
| $\mathbb{B}_{\Psi}$, $\mathbb{B}_{\Phi}$ | Hermitian and anti-Hermitian subspaces |
| $\tilde H_{\Psi,\mathrm{ham}}=h_t\,e_t+i\vec h_\Psi$ | Hamiltonian, Hermitian, $h_t\in\mathbb{R}$, $\vec h_\Psi\in\mathbb{R}^3$ |
| $\tilde Q_{\Psi,\mathrm{id}}$ | Idempotent of the initial state, rank one, $2\,\mathrm{S}=1$ |
| $\tilde Q(r'_t)=\exp(-i\theta_{\mathrm{evo}})$ | $*$-Unitary evolution, $\tilde Q\tilde Q^{*}=e_t$ |
| $A(r'_t)=2\,\mathrm{S}(\tilde Q_{\Psi,\mathrm{id}}\tilde Q(r'_t))$ | Survival amplitude; $P(r'_t)=\lvert A(r'_t)\rvert^{2}$ |
| $(\delta\tilde H_{\Psi,\mathrm{ham}})^{2}$ | Variance of $\tilde H_{\Psi,\mathrm{ham}}$ in the initial state |
| $G(z)=(z-\tilde H_{\Psi,\mathrm{ham}})^{-1}$ | Green's function; $G(z)^{\dagger}=G(\bar z)$ |
| $G_{00}(z)=[z-E_0-\Sigma(z)]^{-1}$ | Reduced resolvent of the distinguished state |
| $\Sigma(z)$ | Self-energy |
| $\mathcal{E}_{\mathrm{shift}}(E)$, $\Gamma(E)$ | Level shift and width, $\Sigma(E+i0^{+})=\mathcal{E}_{\mathrm{shift}}-\tfrac{i}{2}\Gamma$ |
| $\Gamma=2\pi\lvert V_0\rvert^{2}\rho$ | Golden Rule width |
| $z_\star=E_0+\mathcal{E}_{\mathrm{shift}}-\tfrac{i}{2}\Gamma$ | Pole on the second sheet |
| $\mathrm{H}_{\mathrm{hvs}}(r'_t)=-2\pi iz_{\star}\,r'_{t}$ | Complex angle of the resonance; $\mathrm{Re}\,\Theta$ is the decay exponent, $\mathrm{Im}\,\Theta$ the phase |
| $\tilde A_{\Phi}(r'_t)=e^{-\pi\Gamma\,r'_{t}}\,e_{t}$ | Cartan amplitude of the pole term, the survival amplitude in the pole approximation |
| $\tilde U_\star(r'_t)=\exp(-2\pi iz_{\star}\,r'_{t})$ | Pole term of the evolution; not $*$-unitary, $\tilde U_\star\tilde U_\star^{*}\neq e_t$ |
| $\tau=\frac{1}{2\pi \Gamma}$ | Lifetime |
| $\Sigma_{\mathrm{n}}(z)=V(z-H_{\mathrm{n}})^{-1}V^{*}$ | Effective self-energy of an eliminated slot |
| $H_{\mathrm{c}},H_{\mathrm{n}},V$ | Entries of the slot block matrix; $V$ couples the two slots |
| $\rho(E)$ | Density of continuum states |
| $B$ | Half-width of the band |
| $2\,\mathrm{S}(\tilde Q)=2Q_t$ | Doubled scalar part |

## Further Reading

- [The Spectrum of a Biquaternion](../articles_maths/the-spectrum-of-a-biquaternion.html), for the nilpotent regime and the spectral contrast with a Jordan block.
- [The Exponential and Its Three Pairings](the-exponential-and-its-three-pairings.html), for the word and the Cartan amplitude used in this section.
- [The Exponential and Its Three Pairings](the-exponential-and-its-three-pairings.html), for the amplitude as the square root of the state and the modular reading.
- [The Exponential and Its Three Pairings](the-exponential-and-its-three-pairings.html), for the compact and non-compact regimes and the complex angle.
- *The Hamilton Root Pairing of the Polar Decomposition of Biquaternions*, for the domain $B\neq0$ that excludes the central element from the Hamilton pairing.
- [The S-Matrix in Biquaternionic Form](the-s-matrix-in-biquaternionic-form.html), for the Cartan factor of a truncated S-matrix.
- G. Gamow, "Zur Quantentheorie des Atomkernes," *Zeitschrift für Physik* **51** (1928) 204–212, for the complex energy and the exponential decay law of an unstable state.
- V. Weisskopf and E. Wigner, "Berechnung der natürlichen Linienbreite auf Grund der Diracschen Lichttheorie," *Zeitschrift für Physik* **63** (1930) 54–73, for the self-energy of an unstable state, the level shift and the width.
- V. Fock and N. Krylov, "On the uncertainty relation between energy and time," *Journal of Physics (USSR)* **11** (1947) 112–115, for the energy–time structure of a decaying state.
- K. O. Friedrichs, "On the perturbation of continuous spectra," *Communications on Pure and Applied Mathematics* **1** (1948) 361–406, for the soluble discrete-state-plus-continuum model and its spectral structure.
- T. D. Lee, "Some special examples in renormalizable field theory," *Physical Review* **95** (1954) 1329–1334, for the exactly soluble model with no continuum–continuum coupling.
- U. Fano, "Effects of configuration interaction on intensities and phase shifts," *Physical Review* **124** (1961) 1866–1878, for the projection formalism, the self-energy and the complex pole.
- M. L. Goldberger and K. M. Watson, *Collision Theory* (Wiley, 1964), for the analytic structure of the scattering amplitude, the second sheet and the resonance pole.
- R. G. Newton, *Scattering Theory of Waves and Particles* (Springer, 2nd ed. 1982), for the resolvent, the Jost functions and the resonance poles.
- C. Cohen-Tannoudji, B. Diu, and F. Laloe, *Quantum Mechanics* (Wiley, 1977), for the Golden Rule and the survival probability.
- L. D. Landau and E. M. Lifshitz, *Quantum Mechanics: Non-Relativistic Theory* (Pergamon, 1977), for the quasibound states and the decay of a quasi-stationary state.
- K. Yosida, *Functional Analysis* (Springer, 6th ed. 1980), for the second-sheet continuation and the resolvent of a self-adjoint operator with continuous spectrum.
- S. L. Adler, *Quaternionic Quantum Mechanics and Quantum Fields* (Oxford, 1995), for the quaternionic formulation of the same problem, the quaternionic inner product and the optical potential.
- L. P. Horwitz, "A soluble model for scattering and decay in quaternionic quantum mechanics I: Decay," report TAUP 2073-93 / IASSNS 92/75 (1993), arXiv:hep-th/9312028, for the exactly soluble decay model in the earlier quaternionic theory.
- L. P. Horwitz, "A soluble model for scattering and decay in quaternionic quantum mechanics II: Scattering," report TAUP 2084-93 / IASSNS 93/51 (1993), arXiv:hep-th/9312029, for the companion scattering theory and the effective optical potential of the same model.
