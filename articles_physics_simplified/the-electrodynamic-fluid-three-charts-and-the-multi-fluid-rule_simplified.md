# __The Electrodynamic Fluid: Three Carrier Charts, the Common Connection, and the Multi-Fluid Rule (simplified)__

----> <a href="../articles_physics/the-electrodynamic-fluid-three-charts-and-the-multi-fluid-rule.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** One charged fluid has three equivalent descriptions, and the gauge field enters the polar one as a shift of the phase gradient: $v_{\imath}=(1/m)(\partial_{\imath}\varsigma-e A_{\imath})$, $j_{\imath}=e\,\psi^{\natural}\psi\,v_{\imath}$, $\partial_{\imath} j_{\imath}=0$, and $m v_{\jmath}\partial_{\jmath} v_{\imath}=e F_{\imath\jmath}v_{\jmath}-\partial_{\imath}\mathfrak{p}$ with $\mathfrak{p}$ the pressure's contribution, $\partial_{\imath}\mathfrak{p}=(1/n)\partial_{\imath} p$. Several species obey one rule: one flow each, one common field, one neutrality constraint.

The boost factor is the rotor of the rapidity, $\tilde U_{\Psi,\mathrm b}=\cosh\tfrac{\theta_{\mathrm{rap}}}{2}e_t+i\sinh\tfrac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm{rap}}$.

## The Load-Bearing Ideas

### 1. The three charts

Each chart is a choice of variables that makes one identity trivial; a reader with one chart mistakes that simplicity for the content.

| chart | the variables | good for | what it makes trivial |
|---|---|---|---|
| Eulerian | $n$, $\vec v$, $p$ | conservation laws and shocks | continuity is a divergence |
| Lagrangian | comoving labels $X_{i}$ | trajectories and vorticity | acceleration is a material derivative |
| polar | amplitude $\sqrt{n}$, phase $\varsigma$ | gauge coupling and the quantum limit | minimal coupling is a shift |

The map is a change of variables: the density is the amplitude squared, $n=\psi^{\natural}\psi$, so the amplitude is $\sqrt{n}$ and the density a modulus, not a signed quantity; the velocity is the phase's gradient shifted by the connection, $\vec v=(\nabla\varsigma-e\vec A)/m$; and the Lagrangian labels are the velocity's integral curves, $\mathrm dX_{i}/\mathrm dt=v_{i}$, invertible as long as the flow has no caustic. In the polar word $\psi=\sqrt{n}\,U$ the modulus carries the density and $U^{\natural}U=1$ makes $\psi^{\natural}\psi$ phase-blind, which is why the charge density precedes any current.

### 2. The connection

With $\psi=\sqrt{n}\,e^{2\pi i\varsigma}$, the covariant derivative becomes

$$
D_{\imath}\psi=e^{2\pi i\varsigma}\Bigl(\partial_{\imath}\sqrt{n}+2\pi i\bigl(\partial_{\imath}\varsigma-e A_{\imath}\bigr)\sqrt{n}\Bigr),
$$

so the combination $\partial_{\imath}\varsigma-e A_{\imath}$ is the gauge-invariant mechanical momentum and the velocity is it divided by the mass. A gauge transformation shifts phase and connection together: $\varsigma\mapsto\varsigma+e\chi$ and $A_{\imath}\mapsto A_{\imath}+\partial_{\imath}\chi$ leave $\partial_{\imath}\varsigma-e A_{\imath}$ fixed, so the momentum is invariant and the phase alone is not; a closed loop encloses $2\pi$ per flux quantum $1/e$, which is the flux quantum $1/e$. The canonical momentum is $\partial\varsigma$, the mechanical one $\partial\varsigma-e A$, and only the second is the velocity. The amplitude's gradient is not in the velocity: it enters the quantum potential $-(1/(2\pi))^2(\nabla^2\sqrt{n})/(2m\sqrt{n})$, which the connection does not reach because it is built from the modulus.

### 3. What the connection can reach

For the scalar chart "minimal coupling shifts one slot" is one sentence: it moves the phase and leaves the modulus. The spin-half chart has four slots, and the sentence becomes a theorem of **types**. Dividing the covariant derivative of the word by the word gives four brackets of four irreducible types: real central (the density), central imaginary (the phase, hence the momentum), Hermitian (the boost, hence the rapidity and axis), and real vector part (the rotor, hence the spin direction). Minimal coupling adds a **central** element, and a central element is built from the first two types only; multiplying by it preserves type. **So the connection reaches the phase and the boost and cannot reach the density or the rotor** — at every order, at every field strength, and for any size or shape of the coupling.

Four consequences: **a force and no direct torque** (a torque would need the rotor bracket, so the magnetic moment is not a rotor rotation in this chart); **a coupling-blind spin direction** (its kinematics is exact and survives the coupling); **precession only as composition** with the frame's transport — Thomas precession, not an applied torque; and **no abelian coupling closes the spin-half chart**, since a longer equation in the reachable brackets cannot constrain the unreachable ones. The reach is fixed by types, not by magnitude.

And the additions are visible as additions: BMT transport and the anomalous moment are **non-central** insertions, which is exactly why they can write in the rotor bracket where minimal coupling cannot. **A term in the rotor bracket is the chart's definition of a non-minimal coupling.**

### 4. The equations

Continuity is $\partial_{\imath} j_{\imath}=0$ with $j_{\imath}=e n v_{\imath}$, the Noether identity of the local phase; varying the polar Lagrangian gives $\partial_0 n+\nabla\cdot(n\vec v)=0$. Euler's equation is the material derivative equal to the Lorentz force plus the pressure gradient,

$$
m v_{\jmath}\partial_{\jmath} v_{\imath}=e F_{\imath\jmath}v_{\jmath}-\frac{1}{n}\partial_{\imath} p ,
$$

obtained by projecting $\partial_{\imath} T_{\imath\jmath}=e F_{\jmath\rho}j_\rho$ transverse to $v$ with $T_{\imath\jmath}=(\epsilon+p)v_{\imath} v_{\jmath}-p\,\delta_{\imath\jmath}$; the projector is why only the transverse pressure gradient accelerates, and for cold matter $\epsilon=mn$, $p=0$ the division by $n$ returns the display. Maxwell's equation is $\partial_{\imath} F_{\imath\jmath}=4\pi j_{\jmath}$ with the fluid's current as source, in the unrationalized convention with $e^{2}=\alpha_u=1/861.023$.

| equation | the display | what it states | the flattening limit |
|---|---|---|---|
| continuity | $\partial_{\imath} j_{\imath}=0$ | number conservation | incompressible: $\nabla\cdot\vec v=0$ |
| Euler | $m v\cdot\partial v=e F\cdot v-\partial\mathfrak{p}$ | momentum balance along the flow | neutral: Bernoulli |
| Maxwell | $\partial_{\imath} F_{\imath\jmath}=j_{\jmath}$ | the field is sourced by the fluid | vacuum: free waves |
| state | $p=p(n,\epsilon)$ | the closure | dust: $p=0$ |

### 5. Vorticity and the sound speed

Taking the curl of Euler's equation and using Faraday's law gives

$$
\partial_0\vec\omega_c-\nabla\times(\vec v\times\vec\omega_c)=\frac{\nabla n\times\nabla p}{mn^{2}},
\qquad
\vec\omega_c=\vec\omega+\frac{e}{m}\vec B ,
$$

so for barotropic flow the right side vanishes and $\vec\omega_c$ is frozen into the flow. The field does not create vorticity; it adds a piece to the conserved circulation — Kelvin's theorem with the canonical momentum. For a degenerate electron gas $p=\frac15nmv_F^2$ and $\epsilon=nmc^2$, so $c_s^2=\mathrm dp/\mathrm d\epsilon=v_F^2/3$; at copper density $v_F=5.237\times10^{-3}$ gives $c_s=3.035\times10^{-3}$. The $\frac13$ is the same tracelessness that gives the photon gas $p=\epsilon/3$; a non-relativistic gas trades it for $\frac53$ and recovers $\frac13$ only as $v_F\to c$.

### 6. The multi-fluid rule

Each species has its own density and velocity, $j_{f\imath}=e Q_f n_f v_{f\imath}$; every species couples to the same $A_{\imath}$ with its own charge, so the field's source is $\sum_f j_{f\imath}$; and the total charge density vanishes on the scales described, $\sum_f Q_f n_f=0$, which gaps the longitudinal mode and makes the photon massive inside the medium. Displacing species $f$ by $\xi_f$ gives $m_f\ddot\xi_f=Q_fe\vec E$ and $\delta\rho_f=-e Q_f n_f\nabla\cdot\xi_f$, so Poisson's law differentiated twice in time gives

$$
\nabla\cdot\ddot{\vec E}=-\sum_f\frac{e^{2}Q_f^{2}n_f}{m_f}\nabla\cdot\vec E
\qquad\Longrightarrow\qquad
\omega_p^{2}=\sum_f\frac{4\pi e^{2}Q_f^{2}n_f}{m_f},
$$

the frequencies adding in quadrature, one term per flow. For copper the electron term alone is $\omega_p=2.216\times10^{-27}$, that is $3.529\times10^{-28}$ as a frequency; the proton term is smaller by $\sqrt{m_e/m_p}=1/42.9$, contributing $5.135\times10^{-29}$.

| species | $n$ | $Q_f$ | $m_f$ | $\omega_p/2\pi$ |
|---|---|---|---|---|
| electron | $5.652\times10^{-75}$ | $-1$ | $m_e$ | $3.527\times10^{-28}$ |
| proton | $5.652\times10^{-75}$ | $+1$ | $1836\,m_e$ | $1.312\times10^{-30}$ |

### 7. The screening scales and the limits

With the phase frozen, the London equation $\vec j=-(e^2n/m)\vec A$ gives $\nabla^2\vec B=(4\pi e^2n/m)\vec B$ and the penetration depth $\lambda=c/\omega_p$; at $n=5.652\times10^{-75}$ the plasma frequency is $\omega_p=2.216\times10^{-27}$ and $\lambda=4.443\times10^{26}$. The neutrality constraint is exact above the Debye length $\lambda_D=\sqrt{kT/(4\pi ne^2)}$, which at $T=2.816\times10^{-29}$ and $n=6.650\times10^{-84}$ is $1.703\times10^{28}$; below it thermal fluctuations violate the constraint and the longitudinal mode must be kept. When one species dominates, the rule reduces to one flow with the background's constraint and single-term plasma frequency and Debye length. The two-fluid model of superconductivity — two phases of one field — is a particular case of this rule, not the corpus's two-field model.

## What the Article Does Not Claim

- It does not derive the fluid from the action; that is the Lagrangian-to-fluid article's job.
- It does not take the non-relativistic limit, which changes the mass shell and splits the Lorentz force.
- It does not treat the superfluid's two-fluid model as the same object; the names collide, the objects do not.
- It does not give the non-abelian matrix fluid, which has only a balance and no velocity.

## Five-Sentence Summary

1. One charged fluid has three charts — Eulerian, Lagrangian and polar — each making one identity trivial.
2. The density is the amplitude squared, $n=\psi^{\natural}\psi$, and the velocity is the gauge-invariant phase gradient $(\partial\varsigma-e A)/m$.
3. Continuity, Euler with the Lorentz force and Maxwell with the fluid current close the system, with the explicit $4\pi$ of the unrationalized convention and $e^{2}=\alpha_u=1/861.023$.
4. The canonical vorticity $\vec\omega+(e/m)\vec B$ is frozen, and the degenerate sound speed is $c_s=v_F/\sqrt3=3.035\times10^{-3}$.
5. Several species obey one flow each, one common field and one neutrality constraint, with $\omega_p^2=\sum 4\pi e^2Q_f^2n_f/m_f$.

## One-Sentence Version

One charged fluid reads as three charts, its polar form makes the gauge coupling a shift of the phase gradient, and several species obey one flow each, one field and one neutrality constraint, with the plasma frequency summing their terms in quadrature.

## What This Simplification Omits

- The derivation from the Lagrangian, the non-relativistic expansion, the stress-tensor projection, the two-fluid-model comparison in full, the checks list, the summary of notation, the summary, and the further reading.

Kept: the boxed equations with $\mathfrak{p}$; the three-chart table and the map $n=\psi^{\natural}\psi$, $\vec v=(\nabla\varsigma-e\vec A)/m$; the covariant derivative, gauge invariance, flux quantum the flux quantum $1/e$ and quantum potential; continuity, Euler with the projector, Maxwell and the four-equation table; the frozen vorticity and $c_s=3.035\times10^{-3}$; the multi-fluid rule with $\omega_p^2=\sum 4\pi e^2Q_f^2n_f/m_f$, $2.216\times10^{-27}$, $3.529\times10^{-28}$ and the species table; and the London depth $4.443\times10^{26}$ and Debye length $1.703\times10^{28}$.
