# __Worked Case: A Scalar at a Potential Step__

**Charge convention.** Charges are dimensionless Original Planck charges with $\epsilon_0=1$ and $e^{2}=\alpha_u=1/861.023$; the signed charge is $q=Qe$ with electron $Q=-1$, the Coulomb potential is $e/r$, and the force is $e_1e_2/r^{2}$. The symbol $q$ in covariant derivatives, currents and charge labels is this signed charge or the corresponding eigenvalue; chiral labels $q_L,q_R$ name the two values rather than separate elementary charges.


## Introduction

This worked case takes the oldest scattering problem there is — a plane wave incident on a sharp electrostatic step in one spatial dimension — and solves it twice: with the mainstream complex scalar and the operator $\Box+M^{2}$ with a minimal coupling, and with the corpus's central element $\tilde\Xi=\xi e_t$ and its covariant gradient $\tilde\nabla_{\mathrm{gco},\Phi}$.

**The physical situation.** A charged spin-zero particle of mass $m=1$ and energy $E=2$ — twice its rest energy, so $\gamma=E/m=2$ and speed $\beta=p/E=\sqrt3/2=0.8660$ — travels along $+\vec e_z$ and meets a region where the electrostatic potential jumps from $0$ to $v_0$ over a distance short compared with the particle's wavelength, so the jump is modelled as a step. The particle is spinless, so there is no polarisation to follow and no spin to be a spectator; the whole problem is the one complex amplitude. The question a scattering experiment answers is: of the incident flux, what fraction comes back and what fraction goes through? The numbers are chosen so that every square root is exact:

$$
m=1,\qquad E=2,\qquad p=\sqrt{E^{2}-m^{2}}=\sqrt3=1.732051 .
$$

**What the worked case is for.** The scalar step is the cleanest place to see three things at once. First, that a step is a shift of one number — the energy — in both formulations, and that the two formulations therefore have the same scattering amplitudes for every step height. Second, that a *second-order* equation matches two data at the junction, not one, so the scalar problem is more constrained than the spin-half problem and not less. Third, that the branch of the transmitted wave is not a convention: the sign of its wave number is fixed by requiring it to carry energy away from the step, which fixes the sign of the group velocity and hence the sign of $q$; in the Klein regime that forces $q<0$ and a negative transmitted current, and that is where the reflectance in excess of one comes from.

**What the article does not claim.** It does not add a prediction: the amplitudes are the textbook ones, and §*The Table* prints them. It does not treat the field theory of the pair-producing step, which is the subject of §*The Sign, the Threshold and the Klein Paradox* of [The Charged Spin-Zero Fluid: Vorticity Is the Field Strength](the-charged-spin-zero-fluid.html) and is not restated here. It does not use the spin or the value structure of the algebra, because a spin-zero field has neither; the corpus's contribution is the identification of the shift and of the branch, and that is all it is.

## The Problem

### The coupling, in both formulations

**The mainstream equation.** Minimal coupling replaces the derivative by the covariant one, $\partial_\mu\mapsto\partial_\mu+ieA_\mu$, with $A_0=v_0$ and the other three components zero:

$$
\left(\partial_t+ie v_0\right)^{2}\xi-\partial_z^{2}\xi+m^{2}\xi=0 .
$$

The potential is static and depends on $z$ only through its step, so on each side of the step the coefficient is a constant and the equation is free. On a plane wave $e^{i(kz-\omega t)}$ the bracket multiplies by $-i(\omega-ev_0)$, so the dispersion on a constant plateau is

$$
\left(\omega-e v_0\right)^{2}=k^{2}+m^{2},
$$

and the whole effect of the potential is the substitution $\omega\mapsto\omega-ev_0$. **There is no other effect**: no spin term, no magnetic term, no change to the mass. A scalar couples to the electrostatic potential through one number.

**The corpus equation.** The covariant gradient is $\tilde\nabla_{\mathrm{gco},\Phi}=\tilde\nabla_\Phi+2\pi iq\tilde A_\Phi$ with $\tilde A_\Phi=i a'_t e_t$ and $a'_t$ real, and the equation is

$$
\left(\tilde\nabla_{\mathrm{gco},\Phi}\right)^{\natural}\tilde\nabla_{\mathrm{gco},\Phi}\tilde\Xi=4\pi^{2}\nu_m^{2}\tilde\Xi,
$$

the free equation with the covariant gradient, [The Charged Spin-Zero Fluid: Vorticity Is the Field Strength](the-charged-spin-zero-fluid.html) §*The Bracket the Connection Reaches*. The connection is central in every slot, which is the fact the whole computation turns on: it commutes with the field's value and can only add to the two central brackets — the energy and the momentum — so it cannot reach the branch or the carrier, and a pure temporal potential moves the energy and nothing else.

**The symbol of the covariant gradient.** On a plane wave the free gradient multiplies by $2\pi i\tilde\Upsilon_\Phi=2\pi i\left(iEe_t+\vec\nu_\Phi\right)=-2\pi\left(Ee_t-i\vec\nu_\Phi\right)$, so

$$
\tilde\nabla_{\mathrm{gco},\Phi}\longmapsto-2\pi\left(Ee_t-i\vec\nu_\Phi\right)+2\pi iq\left(i a'_t e_t\right)
=-2\pi\left(\left(E+qa'_t\right)e_t-i\vec\nu_\Phi\right),
$$

and composing with the conjugate gives the mass shell of the mechanical momentum,

$$
\left(E+qa'_t\right)^{2}-\nu_\Phi^{2}=\nu_m^{2}.
$$

So the shift is $E\mapsto E+qa'_t$ and it is the same substitution as the mainstream's: one number moved in one slot. **The two charge letters differ by a sign, $e=-q$**, and the reason is one factor of $i$: the corpus's potential is the imaginary temporal slot, $\tilde A_\Phi=ia'_t e_t$, so $2\pi iq\tilde A_\Phi=-2\pi qa'_t e_t$ is real, while the mainstream's $A_0=v_0$ is real and enters as $+ieA_0$. With $q=-1$ and $e=+1$ — one charge, one sign, chosen once — the corpus's mechanical energy is $E-v_0$ and the mainstream's is $\omega-v_0$, and the two dispersions are one display. The corpus fixes no physical sign for $q$, so nothing below turns on which one is called the electron: the other sign is the same problem with $v_0\to-v_0$. **Nothing about the step depends on the sign convention for $q$**: reversing $q$ reverses the sign of the potential that produces the same physics, and the table's $v_0$ is the corpus's letter with $q=-1$ fixed once.

### The units of the potential

The potential is one number under two names, and the example is written in the corpus's letters. In the corpus, $a'_t=v_0$ is a wave number of the temporal slot, and the mainstream's $V_0$ is the same potential read in radians, $V_0=2\pi v_0$. The step heights below are the corpus's letters; the mainstream's are $2\pi$ times them, and the amplitudes $r$ and $t$ are dimensionless and identical in the two, which is the point of §*The Table*.

The mass is one number under three names. In the dispersion it is the corpus's mass wave number $\nu_m$, in the mainstream's letters the angular mass $M=2\pi\nu_m$, and where the arithmetic quotes it, the mass ratio $m$; here $\nu_m=m=1$, so the three are the same number and the article writes $m$ wherever the number is meant.

### The regimes, named

The transmitted wave number $q$ solves $\left(E-v_0\right)^{2}-q^{2}=m^{2}$, so

$$
q^{2}=\left(E-v_0\right)^{2}-m^{2},
$$

and the sign of the right side separates the regimes:

| regime | condition | transmitted wave |
|---|---|---|
| propagating, positive frequency | $v_0<E-m$ | real $q$, $\Omega=E-v_0>m$ |
| lower threshold | $v_0=E-m$ | $q=0$, constant in $z$ |
| gap | $E-m<v_0<E+m$ | $q$ imaginary, evanescent |
| upper threshold | $v_0=E+m$ | $q=0$, constant in $z$ |
| propagating, negative frequency | $v_0>E+m$ | real $q$, $\Omega<-m$ |

With $m=1$ and $E=2$ the boundaries are $v_0=1$ and $v_0=3$. §*The Table* prints the three propagating regimes at $v_0=1/2$, $5/2$ and $5$, the two thresholds at $1$ and $3$, and two controls: no step at $v_0=0$, and the interior point $v_0=E=2$ where the transmitted charge density vanishes.

## The Mainstream Solution

### The ansatz and the two matching conditions

The equation is second order in $z$ on each plateau, so the solution on the left is a sum of the two waves of wave number $\pm p$, and on the right a single wave of wave number $q$ travelling away from the step:

$$
\xi(z)=\begin{cases}e^{ipz}+r\,e^{-ipz}, & z<0,\\[2pt] t\,e^{iqz}, & z>0,\end{cases}
$$

No wave travels in from the right, which is the scattering condition and not an approximation. Continuity of $\xi$ and of $\partial_z\xi$ at $z=0$ gives two equations for the two unknowns,

$$
1+r=t,
\qquad
ip\left(1-r\right)=iqt,
\qquad\text{that is}\qquad
p\left(1-r\right)=qt .
$$

**Two conditions, one amplitude.** This is the structural difference from the spin-half step, where the first-order equation matches the column alone and the derivative is allowed to jump. Here the equation is second order in $z$, so a step in the potential — which introduces no delta function in the coefficient of $\partial_z^{2}$ — leaves both $\xi$ and $\partial_z\xi$ continuous, and the two numbers $r$ and $t$ are exactly determined. **A second-order equation matches two data and a first-order one matches one**; the scalar problem sits on the constrained side of that line.

### The reflection and transmission amplitudes

Eliminating $t=1+r$,

$$
p-pr=q+qr
\;\Longrightarrow\;
r=\frac{p-q}{p+q},
\qquad
t=1+r=\frac{2p}{p+q},
$$

and the two are the whole answer. They are functions of $p$ and $q$ only, and $q$ is a function of the step through $\left(E-v_0\right)^{2}-m^{2}$; so the step's only role is to move $E$ to $E-v_0$ and thereby to move $q$ away from $p$.

**The limits are the checks.** At $v_0=0$ the transmitted wave number is $q=p$, so $r=0$ and $t=1$: no step, no reflection. At $q=0$ the amplitudes are $r=1$ and $t=2$, which is total reflection with a doubled amplitude at the interface — the standard behaviour at a threshold, where the transmitted wave is constant in $z$ and carries no flux. The two limits are printed in the table and both are exact.

### The flux balance

The flux of a wave $Ae^{ikz}$ is $j_{3}=\dfrac{k}{M}\lvert A\rvert^{2}$, so the three fluxes are

$$
j_{3,\mathrm{inc}}=\frac{p}{M},
\qquad
j_{3,\mathrm{ref}}=-\frac{p}{M}\lvert r\rvert^{2},
\qquad
j_{3,\mathrm{tr}}=\frac{q}{M}\lvert t\rvert^{2},
$$

and conservation at the junction is $j_{3,\mathrm{inc}}+j_{3,\mathrm{ref}}=j_{3,\mathrm{tr}}$, that is $1-\lvert r\rvert^{2}=\dfrac{q}{p}\lvert t\rvert^{2}$. The two coefficients are therefore

$$
R=\lvert r\rvert^{2},
\qquad
T=\frac{q}{p}\lvert t\rvert^{2},
\qquad
R+T=\frac{\left(p-q\right)^{2}+4pq}{\left(p+q\right)^{2}}=1,
$$

where the last equality is the identity $\left(p-q\right)^{2}+4pq=\left(p+q\right)^{2}$. **The flux balance is exact for every real $p$ and $q$**, and it is an identity in the amplitudes rather than a consequence of the dispersion: any two real wave numbers matched by continuity give it.

**Three sign cases, and they are not the same statement.** For real $q>0$ both coefficients are positive and $R<1$. For real $q<0$ the coefficient $T$ is negative and $R=1-T>1$. For imaginary $q$ the transmitted flux vanishes, $T=0$ and $R=1$. The formula $T=\frac{q}{p}\lvert t\rvert^{2}$ covers the first two; the third needs the separate computation of the subsection *The gap*, because there $q$ is not a wave number in the flux but a decay rate.

### The branch rule

The two roots of $q^{2}=\left(E-v_0\right)^{2}-m^{2}$ are $\pm\lvert q\rvert$, and only one is the transmitted wave. The rule is the sign of the group velocity. With $\Omega=E-v_0$ and $\Omega^{2}=q^{2}+m^{2}$,

$$
\frac{\partial\Omega}{\partial q}=\frac{q}{\Omega},
$$

so a wave carrying energy in $+\vec e_z$ has $\partial\Omega/\partial q>0$ and therefore $\operatorname{sgn}q=\operatorname{sgn}\Omega$:

$$
\boxed{\;q=\operatorname{sgn}\left(E-v_0\right)\sqrt{\left(E-v_0\right)^{2}-m^{2}}\;}\qquad\text{when the root is real.}
$$

Below the step, $\Omega>0$ and $q>0$. Above $E+m$, $\Omega<0$ and $q<0$. **The negative wave number in the Klein regime is not a choice of sign; it is the only root whose group velocity points away from the step.** The other root has $\partial\Omega/\partial q<0$ and describes a wave carrying energy into the step from the right, which the scattering condition excludes.

## The Biquaternionic Solution

### The covariant gradient on a plane wave, step by step

On the left, $a'_t=0$ and the equation is the free one, so the left solution is the free superposition $\tilde\Xi_{\mathrm{inc}}+\tilde\Xi_{\mathrm{ref}}$ with $\tilde P_\Phi=iEe_t+p\vec e_z$ on the incident wave. On the right, $a'_t=v_0$ and the constant connection is absorbed by one substitution:

$$
\tilde\nabla_{\mathrm{gco},\Phi}\tilde\Xi_{\mathrm{tr}}=-2\pi\left(\left(E-v_0\right)e_t-iq\vec e_z\right)\tilde\Xi_{\mathrm{tr}},
\qquad
\left(E-v_0\right)^{2}-q^{2}=\nu_m^{2},
$$

which is the mainstream's dispersion with the same shift. The composition with the conjugate gives the box; the box on a constant plateau is the free box at the mechanical momentum; and the transmitted amplitude solves $\left(E-v_0\right)^{2}=q^{2}+\nu_m^{2}$.

### The same two conditions

Continuity of the element and of its normal derivative:

$$
\tilde\Xi(0^{-})=\tilde\Xi(0^{+}),
\qquad
\frac{\partial\tilde\Xi}{\partial r_z}\bigg|_{0^{-}}=\frac{\partial\tilde\Xi}{\partial r_z}\bigg|_{0^{+}} .
$$

Because $\tilde\Xi=\xi e_t$ is central and the derivatives act coefficient by coefficient, these are the two conditions of §*The Ansatz and the Two Matching Conditions* written on $\xi$, and the amplitudes are the same two functions of $p$ and $q$. **The connection does not enter the junction condition**, and the reason is worth one sentence: the potential is a step and not a delta, so it appears in the equation's coefficient and not in the coefficient of the highest derivative, and no jump is induced. A delta-function potential would change the matching; a step does not.

### The current across the step

The corpus's current is $\tilde J_\Phi=(\rho_{\mathrm{num}}/m)\tilde P_\Phi$ on a plane wave, so on each side

$$
\tilde J_{\Phi,\mathrm{inc}}=\frac{1}{m}\left(iEe_t+p\vec e_z\right),
\qquad
\tilde J_{\Phi,\mathrm{ref}}=-\frac{\lvert r\rvert^{2}}{m}\left(iEe_t-p\vec e_z\right),
\qquad
\tilde J_{\Phi,\mathrm{tr}}=\frac{\lvert t\rvert^{2}}{m}\left(i\left(E-v_0\right)e_t+q\vec e_z\right),
$$

per unit incident amplitude, and the continuity of the third component is the mainstream's $1-\lvert r\rvert^{2}=\frac{q}{p}\lvert t\rvert^{2}$. The temporal component of the transmitted current is the transmitted charge density,

$$
\rho_{\mathrm{tr}}=\frac{E-v_0}{m}\lvert t\rvert^{2},
$$

and it is the quantity that changes sign at $v_0=E$: not the number density, which is $\lvert t\rvert^{2}$ and never negative, but the charge density, which is the number density times the mechanical phase rate. **The corpus's reading of the threshold is that sentence and nothing more**: the sign of the charge density is the sign of the mechanical energy, and the surface $E-v_0=0$ is where it vanishes.

## The Four Regimes

### Below the step: $v_0<E-m$

With $v_0=1/2$ the transmitted wave number is $q=\sqrt{\left(3/2\right)^{2}-1}=\sqrt5/2=1.118034$, and

$$
r=\frac{2\sqrt3-\sqrt5}{2\sqrt3+\sqrt5}=0.215438,
\qquad
t=\frac{4\sqrt3}{2\sqrt3+\sqrt5}=1.215438,
\qquad
R=\frac{17-4\sqrt{15}}{17+4\sqrt{15}}=0.046414,
\qquad
T=0.953586 .
$$

The step is weak — half the rest energy against twice it — and $4.6\%$ of the flux comes back. The transmitted density is $\rho_{\mathrm{tr}}=1.5\times1.4773=2.2159$, larger than the incident density of $2$, because the slower wave ($q<p$) packs the same flux into a larger density: $\rho=j_{3}/\beta_{\mathrm{tr}}$, and $\beta_{\mathrm{tr}}=q/\left(E-v_0\right)=\sqrt5/3=0.7454<0.8660$.

### The two thresholds

At $v_0=E-m=1$ the transmitted wave number vanishes: $q=0$. Then $r=1$, $t=2$, $R=1$, $T=0$, and the transmitted field is constant in $z$ with density $\rho_{\mathrm{tr}}=4$. A constant field carries no flux — its bracket $\xi^{*}\partial_z\xi-\xi\partial_z\xi^{*}$ vanishes identically — so $T=0$ exactly, and the doubled amplitude is the value that matches a wave of unit amplitude and zero derivative.

At $v_0=E+m=3$ the same thing happens from the other side: $q=0$, $r=1$, $t=2$, $R=1$, $T=0$, and the transmitted density is $\rho_{\mathrm{tr}}=-4$. **The two thresholds are one surface each, and between them the transmitted wave does not propagate.**

### The gap: $E-m<v_0<E+m$

With $v_0=5/2$ the transmitted wave number is imaginary, $q=i\sqrt3/2$, and the transmitted field is $t\,e^{-\kappa z}$ with $\kappa=\sqrt3/2$ and penetration depth $1/\kappa=2/\sqrt3=1.1547$. The amplitudes are

$$
r=\frac{\sqrt3-i\sqrt3/2}{\sqrt3+i\sqrt3/2}=\frac35-\frac45 i,
\qquad
t=\frac{2\sqrt3}{\sqrt3+i\sqrt3/2}=\frac85-\frac45 i,
\qquad
\lvert r\rvert=1,\quad \lvert t\rvert^{2}=\frac{16}{5}=3.2 .
$$

Total reflection, and the transmitted flux is zero for a reason that is worth printing: for a purely decaying profile,

$$
\xi^{*}\partial_z\xi-\xi\partial_z\xi^{*}=\lvert t\rvert^{2}\left(-\kappa e^{-2\kappa z}+\kappa e^{-2\kappa z}\right)=0,
$$

so $T=0$ identically and not merely as a limit. The transmitted charge density is not zero, though: $\rho_{\mathrm{tr}}=\left(-1/2\right)\times3.2=-1.6$, a negative density in a region that carries no current. **A region can hold charge and transport none**, and the gap is the cleanest example of it.

At $v_0=E=2$, inside the gap, the transmitted density vanishes with the mechanical energy: $q=i$, $r=\frac{\sqrt3-i}{\sqrt3+i}=\frac12-i\frac{\sqrt3}{2}$, $t=\frac{3}{2}-i\frac{\sqrt3}{2}$, $\lvert t\rvert^{2}=3$, and $\rho_{\mathrm{tr}}=0$. That is the surface where the charge density changes sign, and it sits strictly inside the gap, where nothing propagates. **The density's sign change and the flux's sign change are two different surfaces**: the first at $v_0=E$, the second at $v_0=E+m$.

### The Klein regime: $v_0>E+m$

With $v_0=5$ the mechanical energy is $\Omega=-3$ and the wave number is

$$
q=-\sqrt{9-1}=-2\sqrt2=-2.828427,
\qquad
r=\frac{\sqrt3+2\sqrt2}{\sqrt3-2\sqrt2}=-4.159592,
\qquad
t=1+r=-3.159592,
$$

so

$$
R=\frac{11+4\sqrt6}{11-4\sqrt6}=17.302204,
\qquad
T=\frac{-2\sqrt2}{\sqrt3}\left(9.98302\right)=-16.302204,
\qquad
R+T=1 .
$$

**The reflectance exceeds one because the transmitted flux is negative.** The transmitted wave has $\Omega<0$ and $q<0$, so its current's third component is negative: charge flows in $-\vec e_z$ while the wave's phase propagates in $+\vec e_z$. The balance is exact — $1=R+T$ with $T=-16.30$ — and the excess reflected charge is exactly the charge the transmitted region supplies. In a steady state that is impossible without a source, which is the statement that the step is unstable against pair creation; the field theory of that instability is not this article's subject, and §*The Sign, the Threshold and the Klein Paradox* of [The Charged Spin-Zero Fluid: Vorticity Is the Field Strength](the-charged-spin-zero-fluid.html) is where it is stated.

**Why $R>1$ is not a paradox for a scalar.** $j_{\mu}$ is the charge current, and $j_{0}$ takes both signs, so $R$ is the reflected fraction of the incident *charge* and not a probability. A scalar's charge is not bounded below by zero, so nothing forbids more charge coming back than went in, provided the step supplies it. For a spin-half particle the same regime exists with the same sign structure; what changes there is that the current's interpretation as a particle number is restored only after the field is second-quantised, and that is a statement about the field theory and not about either formulation of the one-particle equation.

## The Table

The amplitudes in the corpus's letters, with $m=1$, $E=2$, $p=\sqrt3$ and $q=-1$, $a'_t=v_0$. The mainstream's angular step is $2\pi v_0$, and the amplitudes are the same.

| $v_0$ | $\Omega=E-v_0$ | $q$ | $r$ | $t$ | $R$ | $T$ | $R+T$ | $\rho_{\mathrm{tr}}$ |
|---|---|---|---|---|---|---|---|---|
| $0$ | $2$ | $\sqrt3$ | $0$ | $1$ | $0$ | $1$ | $1$ | $2$ |
| $1/2$ | $3/2$ | $\sqrt5/2$ | $0.215438$ | $1.215438$ | $0.046414$ | $0.953586$ | $1$ | $2.2159$ |
| $1$ | $1$ | $0$ | $1$ | $2$ | $1$ | $0$ | $1$ | $4$ |
| $2$ | $0$ | $i$ | $\tfrac{\sqrt3-i}{\sqrt3+i}=\tfrac12-i\tfrac{\sqrt3}{2}$ | $\tfrac32-i\tfrac{\sqrt3}{2}$ | $1$ | $0$ | $1$ | $0$ |
| $5/2$ | $-1/2$ | $i\sqrt3/2$ | $\tfrac35-\tfrac45 i$ | $\tfrac85-\tfrac45 i$ | $1$ | $0$ | $1$ | $-1.6$ |
| $3$ | $-1$ | $0$ | $1$ | $2$ | $1$ | $0$ | $1$ | $-4$ |
| $5$ | $-3$ | $-2\sqrt2$ | $-4.159592$ | $-3.159592$ | $17.302204$ | $-16.302204$ | $1$ | $-29.9491$ |

Every row is one evaluation of the two formulas of §*The Reflection and Transmission Amplitudes*, with $q$ chosen by the branch rule of §*The Branch Rule*; the gap rows use the same formulas with imaginary $q$ and $T$ computed from the vanishing bracket. The last column is the transmitted charge density $\left(E-v_0\right)\lvert t\rvert^{2}/m$, and it is the column that changes sign where the mechanical energy does.

## The Two Readings Agree, Number by Number

**One boundary-value problem, two spellings.** The two formulations agree at every entry of the table because they are the same problem: the derivative in one variable, matched at one point, with the step entering as the shift $E\mapsto E-v_0$. The corpus's covariant gradient performs the shift in the temporal slot of $\tilde P_\Phi$; the mainstream's covariant derivative performs it in the frequency. Both are the same substitution, and the amplitudes are functions of $p$ and $q$ alone.

**What the corpus adds is a reading, not a number.** Three statements in the corpus's letters have no equal in the mainstream's writing, and none of them changes an amplitude. The step is the temporal slot of the connection, and that is the slot the real bracket sits in, so it shifts the energy and hence the mass shell. A spatial connection would move the phase bracket and hence the momentum; a temporal one moves the energy, which is why a scalar step is a shift of one number and not a change of the field's structure. The branch is the sign of the scalar coefficient of $\tilde P_\Phi$, which is the sheet of the mass shell, so the choice between $q$ and $-q$ is the choice of a sheet and not of a sign of a square root. The transmitted charge density is the mechanical phase rate times the number density, so its sign change at $v_0=E$ is a statement about a density and not about a field, and the number density itself never changes sign.

**What the corpus does not add is an economy.** The two matching conditions are two in both formulations, the dispersion is one in both, and the arithmetic is the same arithmetic. **A reader should not expect the biquaternion form to reduce the number of conditions**; the equation is second order in $z$, and no rewriting changes the order.

## Checks

The amplitudes were computed in closed form and evaluated in double precision; the exact rows are those where the amplitudes are rational functions of $\sqrt3$ and $\sqrt5$ or $\sqrt6$, and their residuals are the round-off of the evaluation and not of the algebra.

| statement | residual |
|---|---|
| $1+r-t=0$ | $\le1.1\times10^{-16}$ (all rows) |
| $p\left(1-r\right)-qt=0$ | $\le1.8\times10^{-16}$ (real-$q$ rows) |
| $R+T-1$ | $\le2.2\times10^{-16}$ (all rows) |
| $1-\lvert r\rvert^{2}-\frac{q}{p}\lvert t\rvert^{2}$ | $\le2.2\times10^{-16}$ (real-$q$ rows) |
| the transmitted bracket for imaginary $q$ | $0$ (identically) |
| $\left(E-v_0\right)^{2}-q^{2}-\nu_m^{2}$ | $\le2.2\times10^{-16}$ (all rows) |
| $R$ at $v_0=1/2$ against $\frac{17-4\sqrt{15}}{17+4\sqrt{15}}$ | $0$ |
| $R$ at $v_0=5$ against $\frac{11+4\sqrt6}{11-4\sqrt6}$ | $0$ |
| $r$ at $v_0=2$ against $\frac12-i\frac{\sqrt3}{2}$ | $0$ |
| $\left\lvert t\right\rvert^{2}$ at $v_0=5/2$ against $16/5$ | $0$ |
| the corpus's matching against the mainstream's | $0$ (same two equations) |

The two exact identities are $\left(p-q\right)^{2}+4pq=\left(p+q\right)^{2}$ and the vanishing of the bracket of a real exponential; the third exact statement is that a step in the potential leaves the coefficient of $\partial_z^{2}$ free of a delta, so the two matching conditions are the free ones.

## Summary

A charged spin-zero particle of mass $m=1$ and energy $E=2$ ($p=\sqrt3$) meets a sharp electrostatic step of height $v_0$ in one dimension, solved twice — the mainstream operator $\Box+M^{2}$ with a minimal coupling and the corpus's central element $\tilde\Xi=\xi e_t$ with its covariant gradient. The step shifts one number, the energy, in both formulations, so the amplitudes agree at every height; the second-order equation matches two data at the junction, the field and its derivative; and the branch rule — the transmitted wave carries energy away from the step — fixes the sign of $q$, giving $q<0$ and a negative transmitted current in the Klein regime. At $v_0=5$ the reflectance is $17.302$, the transmittance $-16.302$ and their sum is one; the transmitted charge density changes sign with the mechanical energy.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\xi$ | the mainstream complex scalar field, written with a lowercase phi there |
| $m=\nu_m$, $M$ | the mass ratio, the mass wave number, and the mainstream's angular mass; $M=2\pi\nu_m=2\pi m$, and $\nu_m=m=1$ here |
| $E$, $p$ | the corpus's energy and momentum, $E=\nu_t'$, $p=\nu_\Phi$; $2$ and $\sqrt3$ here |
| $\omega$, $k$ | the mainstream's angular frequency and wave number; $\omega=2\pi E$, $k=2\pi p$ |
| $v_0$, $V_0$ | the step height in the corpus's and the mainstream's letters; $V_0=2\pi v_0$, $v_0=a'_t$ |
| $q$ | the charge; $q=-1$ here, so the mechanical energy is $E-v_0$ |
| $q$ | the transmitted wave number, by the branch rule $q=\operatorname{sgn}\left(E-v_0\right)\sqrt{\left(E-v_0\right)^{2}-m^{2}}$ |
| $\Omega$ | $E-v_0$, the mechanical energy on the right |
| $r$, $t$ | the reflected and transmitted amplitudes, $\frac{p-q}{p+q}$ and $\frac{2p}{p+q}$ |
| $R$, $T$ | $\lvert r\rvert^{2}$ and $\frac{q}{p}\lvert t\rvert^{2}$, the reflected and transmitted flux ratios |
| $\tilde\Xi=\xi e_t$ | the corpus's central field |
| $\tilde\nabla_{\mathrm{gco},\Phi}$ | $\tilde\nabla_\Phi+2\pi iq\tilde A_\Phi$, the covariant gradient |
| $\tilde A_\Phi=i a'_t e_t$ | the connection of a pure scalar potential; $a'_t=v_0$ on the right |
| $\tilde P_\Phi=iE e_t+\vec\nu_\Phi$ | the four-wave element; $i\left(E-v_0\right)e_t+q\vec e_z$ on the right |
| $\rho_{\mathrm{tr}}$ | $\left(E-v_0\right)\lvert t\rvert^{2}/m$, the transmitted charge density |
| $\kappa$ | $\lvert q\rvert$ in the gap; the penetration depth is $1/\kappa=2/\sqrt3$ at $v_0=5/2$ |

## Further Reading

- [The Klein–Gordon Transition: From the Complex Scalar Equation to the Central Biquaternionic Field](the-klein-gordon-transition-from-the-complex-scalar-equation-to-the-central-biquaternionic-field.html), for the dictionary, the current and the norm that this article uses as arithmetic.

- [The Charged Spin-Zero Fluid: Vorticity Is the Field Strength](the-charged-spin-zero-fluid.html), §*The Bracket the Connection Reaches* for the shift, §*The Sign, the Threshold and the Klein Paradox* for the field theory of the step, and §*The Three Charged Fluids* for the comparison with the spin-half and spin-one cases.

- [The Free Klein–Gordon Equation in Biquaternionic Form](the-free-klein-gordon-equation-in-biquaternionic-form.html), for the free plane waves and the current that the two sides of the step match.

- [Worked Case: A Fermion at a Potential Step](worked-case-a-fermion-at-a-potential-step.html), for the same problem with a first-order equation, one matching condition, and a transmitted branch that does not exist below the threshold.

- [Operator and Calculus Conventions](operator-and-calculus-conventions.html), §The Covariant Derivative, for the connection, the curvature and the rule that the substitution acts on the derivative and never on the potential.

- [Physics Units and the Original Planck Units](physics-units-and-the-original-planck-units.html), for the row of the potential and the turn that separates $v_0$ from $V_0$.
