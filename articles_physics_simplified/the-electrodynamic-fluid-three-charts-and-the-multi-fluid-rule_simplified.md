# __The Electrodynamic Fluid: Three Carrier Charts, the Common Connection, and the Multi-Fluid Rule (simplified)__

----> <a href="../articles_physics/the-electrodynamic-fluid-three-charts-and-the-multi-fluid-rule.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** One charged fluid has three equivalent descriptions, and the gauge field enters the polar one as a shift of the phase gradient: $v_\mu=(1/m)(\partial_\mu\varsigma-ϙ A_\mu)$, $j_\mu=ϙ\,\psi^{\natural}\psi\,v_\mu$, $\partial_\mu j_\mu=0$, and $m v_\nu\partial_\nu v_\mu=ϙ F_{\mu\nu}v_\nu-\partial_\mu\Pi$ with $\Pi$ the pressure's contribution, $\partial_\mu\Pi=(1/n)\partial_\mu p$. Several species obey one rule: one flow each, one common field, one neutrality constraint.

## The Load-Bearing Ideas

### 1. The three charts

Each chart is a choice of variables that makes one identity trivial; a reader with one chart mistakes that simplicity for the content.

| chart | the variables | good for | what it makes trivial |
|---|---|---|---|
| Eulerian | $n$, $\vec v$, $p$ | conservation laws and shocks | continuity is a divergence |
| Lagrangian | comoving labels $X^{i}$ | trajectories and vorticity | acceleration is a material derivative |
| polar | amplitude $\sqrt{n}$, phase $\varsigma$ | gauge coupling and the quantum limit | minimal coupling is a shift |

The map is a change of variables: the density is the amplitude squared, $n=\psi^{\natural}\psi$, so the amplitude is $\sqrt{n}$ and the density a modulus, not a signed quantity; the velocity is the phase's gradient shifted by the connection, $\vec v=(\nabla\varsigma-ϙ\vec A)/m$; and the Lagrangian labels are the velocity's integral curves, $\mathrm dX^{i}/\mathrm dt=v^{i}$, invertible as long as the flow has no caustic. In the polar word $\psi=\sqrt{n}\,U$ the modulus carries the density and $U^{\natural}U=1$ makes $\psi^{\natural}\psi$ phase-blind, which is why the charge density precedes any current.

### 2. The connection

With $\psi=\sqrt{n}\,e^{2\pi i\varsigma/h}$, the covariant derivative becomes

$$
D_\mu\psi=e^{2\pi i\varsigma/h}\Bigl(\partial_\mu\sqrt{n}+\frac{2\pi i}{h}\bigl(\partial_\mu\varsigma-ϙ A_\mu\bigr)\sqrt{n}\Bigr),
$$

so the combination $\partial_\mu\varsigma-ϙ A_\mu$ is the gauge-invariant mechanical momentum and the velocity is it divided by the mass. A gauge transformation shifts phase and connection together: $\varsigma\mapsto\varsigma+ϙ\chi$ and $A_\mu\mapsto A_\mu+\partial_\mu\chi$ leave $\partial_\mu\varsigma-ϙ A_\mu$ fixed, so the momentum is invariant and the phase alone is not; a closed loop encloses $2\pi$ per flux quantum $h/ϙ$, which is $h/e=4.136\times10^{-15}\ \mathrm{Wb}$. The canonical momentum is $\partial\varsigma$, the mechanical one $\partial\varsigma-ϙ A$, and only the second is the velocity. The amplitude's gradient is not in the velocity: it enters the quantum potential $-(h/2\pi)^2(\nabla^2\sqrt{n})/(2m\sqrt{n})$, which the connection does not reach because it is built from the modulus.

### 3. What the connection can reach

For the scalar chart "minimal coupling shifts one slot" is one sentence: it moves the phase and leaves the modulus. The spin-half chart has four slots, and the sentence becomes a theorem of **types**. Dividing the covariant derivative of the word by the word gives four brackets of four irreducible types: real central (the density), central imaginary (the phase, hence the momentum), Hermitian (the boost, hence the rapidity and axis), and real vector part (the rotor, hence the spin direction). Minimal coupling adds a **central** element, and a central element is built from the first two types only; multiplying by it preserves type. **So the connection reaches the phase and the boost and cannot reach the density or the rotor** — at every order, at every field strength, and for any size or shape of the coupling.

Four consequences: **a force and no direct torque** (a torque would need the rotor bracket, so the magnetic moment is not a rotor rotation in this chart); **a coupling-blind spin direction** (its kinematics is exact and survives the coupling); **precession only as composition** with the frame's transport — Thomas precession, not an applied torque; and **no abelian coupling closes the spin-half chart**, since a longer equation in the reachable brackets cannot constrain the unreachable ones. The reach is fixed by types, not by magnitude.

And the additions are visible as additions: BMT transport and the anomalous moment are **non-central** insertions, which is exactly why they can write in the rotor bracket where minimal coupling cannot. **A term in the rotor bracket is the chart's definition of a non-minimal coupling.**

### 4. The equations

Continuity is $\partial_\mu j_\mu=0$ with $j_\mu=ϙ n v_\mu$, the Noether identity of the local phase; varying the polar Lagrangian gives $\partial_0 n+\nabla\cdot(n\vec v)=0$. Euler's equation is the material derivative equal to the Lorentz force plus the pressure gradient,

$$
m v_\nu\partial_\nu v_\mu=ϙ F_{\mu\nu}v_\nu-\frac{1}{n}\partial_\mu p ,
$$

obtained by projecting $\partial_\mu T_{\mu\nu}=ϙ F_{\nu\rho}j_\rho$ transverse to $v$ with $T_{\mu\nu}=(\varepsilon_{\mathrm{den}}+p)v_\mu v_\nu-p\,\delta_{\mu\nu}$; the projector is why only the transverse pressure gradient accelerates, and for cold matter $\varepsilon_{\mathrm{den}}=mn$, $p=0$ the division by $n$ returns the display. Maxwell's equation is $\partial_\mu F_{\mu\nu}=j_\nu$ with the fluid's current as source; there is no $4\pi$ in it because the charge $ϙ$ carries it, which is why $ϙ^2=4\pi\alpha$.

| equation | the display | what it states | the flattening limit |
|---|---|---|---|
| continuity | $\partial_\mu j_\mu=0$ | number conservation | incompressible: $\nabla\cdot\vec v=0$ |
| Euler | $m v\cdot\partial v=ϙ F\cdot v-\partial\Pi$ | momentum balance along the flow | neutral: Bernoulli |
| Maxwell | $\partial_\mu F_{\mu\nu}=j_\nu$ | the field is sourced by the fluid | vacuum: free waves |
| state | $p=p(n,\varepsilon_{\mathrm{den}})$ | the closure | dust: $p=0$ |

### 5. Vorticity and the sound speed

Taking the curl of Euler's equation and using Faraday's law gives

$$
\partial_0\vec\omega_c-\nabla\times(\vec v\times\vec\omega_c)=\frac{\nabla n\times\nabla p}{mn^{2}},
\qquad
\vec\omega_c=\vec\omega+\frac{ϙ}{m}\vec B ,
$$

so for barotropic flow the right side vanishes and $\vec\omega_c$ is frozen into the flow. The field does not create vorticity; it adds a piece to the conserved circulation — Kelvin's theorem with the canonical momentum. For a degenerate electron gas $p=\frac15nmv_F^2$ and $\varepsilon_{\mathrm{den}}=nmc^2$, so $c_s^2=\mathrm dp/\mathrm d\varepsilon_{\mathrm{den}}=v_F^2/3$; at copper density $v_F=1.57\times10^{6}\ \mathrm{m\,s^{-1}}$ gives $c_s=9.1\times10^{5}\ \mathrm{m\,s^{-1}}$. The $\frac13$ is the same tracelessness that gives the photon gas $p=\varepsilon_{\mathrm{den}}/3$; a non-relativistic gas trades it for $\frac53$ and recovers $\frac13$ only as $v_F\to c$.

### 6. The multi-fluid rule

Each species has its own density and velocity, $j_{f\mu}=ϙ Q_f n_f v_{f\mu}$; every species couples to the same $A_\mu$ with its own charge, so the field's source is $\sum_f j_{f\mu}$; and the total charge density vanishes on the scales described, $\sum_f Q_f n_f=0$, which gaps the longitudinal mode and makes the photon massive inside the medium. Displacing species $f$ by $\xi_f$ gives $m_f\ddot\xi_f=Q_fϙ\vec E$ and $\delta\rho_f=-ϙ Q_f n_f\nabla\cdot\xi_f$, so Poisson's law differentiated twice in time gives

$$
\nabla\cdot\ddot{\vec E}=-\sum_f\frac{ϙ^{2}Q_f^{2}n_f}{m_f}\nabla\cdot\vec E
\qquad\Longrightarrow\qquad
\omega_p^{2}=\sum_f\frac{ϙ^{2}Q_f^{2}n_f}{m_f},
$$

the frequencies adding in quadrature, one term per flow. For copper the electron term alone is $\omega_p=1.64\times10^{16}\ \mathrm{s^{-1}}$, that is $10.8\ \mathrm{eV}$ in units of $h$; the proton term is smaller by $\sqrt{m_e/m_p}=1/42.9$, contributing $3.8\times10^{14}\ \mathrm{s^{-1}}$.

| species | $n$ ($\mathrm{m^{-3}}$) | $Q_f$ | $m_f$ | $\omega_p/2\pi$ |
|---|---|---|---|---|
| electron | $8.5\times10^{28}$ | $-1$ | $m_e$ | $2.6\times10^{15}\ \mathrm{Hz}$ |
| proton | $8.5\times10^{28}$ | $+1$ | $1836\,m_e$ | $6.1\times10^{13}\ \mathrm{Hz}$ |

### 7. The screening scales and the limits

With the phase frozen, the London equation $\vec j=-(ϙ^2n/m)\vec A$ gives $\nabla^2\vec B=(ϙ^2n/m)\vec B$ and the penetration depth $\lambda=c/\omega_p$; at $n=8.5\times10^{28}\ \mathrm{m^{-3}}$ the plasma frequency is $\omega_p=1.64\times10^{16}\ \mathrm{s^{-1}}$ and $\lambda=1.8\times10^{-8}\ \mathrm{m}$. The neutrality constraint is exact above the Debye length $\lambda_D=\sqrt{\epsilon_0kT/(nϙ^2)}$, which at $T=10^4\ \mathrm{K}$ and $n=10^{20}\ \mathrm{m^{-3}}$ is $6.9\times10^{-7}\ \mathrm{m}$; below it thermal fluctuations violate the constraint and the longitudinal mode must be kept. When one species dominates, the rule reduces to one flow with the background's constraint and single-term plasma frequency and Debye length. The two-fluid model of superconductivity — two phases of one field — is a particular case of this rule, not the corpus's two-field model.

## What the Article Does Not Claim

- It does not derive the fluid from the action; that is the Lagrangian-to-fluid article's job.
- It does not take the non-relativistic limit, which changes the mass shell and splits the Lorentz force.
- It does not treat the superfluid's two-fluid model as the same object; the names collide, the objects do not.
- It does not give the non-abelian matrix fluid, which has only a balance and no velocity.

## Five-Sentence Summary

1. One charged fluid has three charts — Eulerian, Lagrangian and polar — each making one identity trivial.
2. The density is the amplitude squared, $n=\psi^{\natural}\psi$, and the velocity is the gauge-invariant phase gradient $(\partial\varsigma-ϙ A)/m$.
3. Continuity, Euler with the Lorentz force and Maxwell with the fluid current close the system, with no $4\pi$ because $ϙ^2=4\pi\alpha$.
4. The canonical vorticity $\vec\omega+(ϙ/m)\vec B$ is frozen, and the degenerate sound speed is $c_s=v_F/\sqrt3=9.1\times10^{5}\ \mathrm{m\,s^{-1}}$.
5. Several species obey one flow each, one common field and one neutrality constraint, with $\omega_p^2=\sumϙ^2Q_f^2n_f/m_f$.

## One-Sentence Version

One charged fluid reads as three charts, its polar form makes the gauge coupling a shift of the phase gradient, and several species obey one flow each, one field and one neutrality constraint, with the plasma frequency summing their terms in quadrature.

## What This Simplification Omits

- The derivation from the Lagrangian, the non-relativistic expansion, the stress-tensor projection, the two-fluid-model comparison in full, the checks list, the summary of notation, the summary, and the further reading.

Kept: the boxed equations with $\Pi$; the three-chart table and the map $n=\psi^{\natural}\psi$, $\vec v=(\nabla\varsigma-ϙ\vec A)/m$; the covariant derivative, gauge invariance, flux quantum $h/e=4.136\times10^{-15}\ \mathrm{Wb}$ and quantum potential; continuity, Euler with the projector, Maxwell and the four-equation table; the frozen vorticity and $c_s=9.1\times10^{5}\ \mathrm{m\,s^{-1}}$; the multi-fluid rule with $\omega_p^2=\sumϙ^2Q_f^2n_f/m_f$, $1.64\times10^{16}\ \mathrm{s^{-1}}$, $10.8$ eV and the species table; and the London depth $1.8\times10^{-8}\ \mathrm{m}$ and Debye length $6.9\times10^{-7}\ \mathrm{m}$.
