# __The Galilean Vector Fluid: The Displacement Rate as a Velocity, the Strain as a Stress and the Two Speeds (simplified)__

----> <a href="../articles_physics/the-galilean-vector-fluid-the-displacement-rate-as-a-velocity-the-strain-as-a-stress-and-the-two-speeds.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The Galilean vector carrier gives a complete continuum — $\vec v=\partial\vec u/\partial t$, $\sigma_{\imath\jmath}=\lambda\theta\delta_{\imath\jmath}+2\mu\varepsilon_{\imath\jmath}$, $c_L^{2}=(\lambda+2\mu)/\rho$, $c_T^{2}=\mu/\rho$ — supplying a fluid's kinematics and a solid's stress, with the shear modulus as the boundary.

**Symbols:** $\vec u$ the displacement, $\vec v=\partial_t\vec u$ its rate; $\rho$ density, $\rho_0$ its reference value; $\theta=\nabla\cdot\vec u$ the dilatation; $\Omega_{\imath\jmath}$ the local rotation, $\Sigma_{\imath\jmath}$ the shear, $\varepsilon_{\imath\jmath}=\Sigma_{\imath\jmath}+\frac13\theta\delta_{\imath\jmath}$ the strain; $\sigma_{\imath\jmath}$ the stress; $\lambda,\mu$ the Lamé moduli, $K=\lambda+\frac23\mu$ the bulk modulus; $p$ the pressure; $c_L,c_T$ the two speeds; $\mathcal E$ the energy density; $\mathrm D/\mathrm Dt$ the material derivative.

## The Load-Bearing Ideas

### 1. Velocity and density: the density is the strain's trace

The configuration is a vector at each point and the velocity is its rate, $\vec v=\partial_t\vec u$; the pair $(\rho,\vec v)$ is the fluid's and the continuity equation $\partial_t\rho+\nabla\cdot(\rho\vec v)=0$ is mass conservation. For small strains the density and the dilatation are one object: $\theta=\nabla\cdot\vec u$, $\partial_t\theta=\nabla\cdot\vec v$, $\rho=\rho_0(1-\theta)$ — so the continuity equation is the dilatation's rate. This is the first difference from a fluid: the elastic medium's density is not an independent conserved charge but the strain's trace.

### 2. The stress, the pressure, and the momentum equation

The stress is Hooke's law $\sigma_{\imath\jmath}=\lambda\theta\delta_{\imath\jmath}+2\mu\varepsilon_{\imath\jmath}$; the pressure is its isotropic part, $p=-\frac13\sum_{\imath}\sigma_{\imath\imath}=-(\lambda+\frac23\mu)\theta=-K\theta$, and the deviatoric part is $2\mu\Sigma_{\imath\jmath}$ — the shear, the piece a fluid does not have. The momentum equation $\rho\,\mathrm D\vec v/\mathrm Dt=\nabla\cdot\sigma$ is equivalently $\rho\,\partial_t^{2}\vec u=(\lambda+\mu)\nabla(\nabla\cdot\vec u)+\mu\Delta\vec u$: the elastic wave equation, which is the fluid's Euler equation with a shear term, the pressure gradient longitudinal and the shear's divergence transverse. The pressure is a function of $\theta$ and therefore of $\rho$, so the pressure alone is barotropic — but the stress is not isotropic, and a "fluid" with a shear modulus is a solid; the velocity's vorticity is not the displacement's local rotation.

### 3. The two speeds, and the fluid limit

Plane waves give $\omega^{2}=c_L^{2}k^{2}$ longitudinal and $\omega^{2}=c_T^{2}k^{2}$ transverse, with $c_L^{2}=(\lambda+2\mu)/\rho$ and $c_T^{2}=\mu/\rho$; the longitudinal mode is the dilatation and the two transverse modes are the shear — three polarisations at two speeds, fixed by the two moduli and the density. The fluid limit is $\mu\to0$: $c_T\to0$ and $c_L^{2}\to\lambda/\rho$, so the two transverse modes become zero-frequency and the longitudinal is the only propagating one — a fluid has no shear modulus and one sound speed, the elastic medium has two. This is the band's one quantitative prediction: a medium with $\mu>0$ supports both, with $\mu=0$ only one.

### 4. The equation of state and the solutions

The pressure is linear in the density and the stress is not: $p=K\frac{\rho_0-\rho}{\rho_0}$ and $\sigma_{\imath\jmath}=-p\delta_{\imath\jmath}+2\mu\Sigma_{\imath\jmath}$; the shear is fixed by the strain and not by the density. A thermodynamic equation of state would need a temperature and a Gibbs relation, and the band has neither — the stress is mechanical, and the thermal slot is the next article. The energy density is $\mathcal E=\frac12\lambda\theta^{2}+\mu\sum_{\imath,\jmath}\varepsilon_{\imath\jmath}\varepsilon_{\imath\jmath}=\frac12K\theta^{2}+\mu\sum_{\imath,\jmath}\Sigma_{\imath\jmath}\Sigma_{\imath\jmath}$: bulk energy plus shear energy, with the rotation absent — the gauge statement — and the shear energy the term a fluid would set to zero. Four solutions: the homogeneous strain $\vec u=\frac13\theta\vec r$ with $\theta$ constant, at rest under uniform compression with $p=-K\theta$; the longitudinal wave $\vec u=u_0\vec k\,e^{i(\vec k\cdot\vec r-\omega t)}$ with $\omega=c_Lk$; the transverse wave with $\vec u_0\cdot\vec k=0$ and $\omega=c_Tk$, which disappears in the fluid limit; and the static deformation with $\nabla\cdot\sigma=0$. The wave equation is linear and solvable by Fourier analysis; the nonlinear and thermal theories are not the band's, and no generic solution is known there.

## What the Article Does Not Claim

It does not claim a thermodynamic equation of state: that needs a temperature and a Gibbs relation, and the band has neither. It does not claim the full stress is a fluid's: only the pressure is barotropic, and a shear modulus makes the medium a solid. It does not claim a generic solution of the nonlinear or thermal theory. It does not claim the displacement's local rotation is dynamical: it is gauged, and one must not confuse it with the velocity's vorticity. It does not settle whether a Gibbs relation can carry shear, or whether $\mu\to0$ is the only thermalisable case. It does not treat finite strains: the chart is linear elasticity.

## Five-Sentence Summary

1. The displacement's rate is a velocity, and with small strains the density is the strain's trace, so continuity is the dilatation's rate.
2. Hooke's stress splits into a barotropic pressure $-K\theta$ and a shear $2\mu\Sigma$, and momentum balance is the elastic wave equation.
3. Plane waves give one longitudinal and two transverse branches at $c_L^{2}=(\lambda+2\mu)/\rho$ and $c_T^{2}=\mu/\rho$.
4. The fluid limit $\mu\to0$ kills the transverse modes and leaves one sound speed, making the shear modulus the boundary of the fluid reading.
5. The pressure is barotropic but the stress is not, there is no Gibbs relation, and the energy is bulk plus shear with the rotation absent.

## One-Sentence Version

The Galilean vector carrier is a continuum with a fluid's kinematics and a solid's stress — displacement rate as velocity, strain as Hooke stress, three polarisations at two speeds — whose single boundary is the shear modulus, which at $\mu=0$ leaves a perfect fluid with one sound speed.

## What This Simplification Omits

- The checks list; the open questions in full; the notation table and further reading; the summary's restatement; the corpus-position framing.

Kept: the claim; the symbol list; velocity, density and continuity; the stress, pressure and momentum equation; both speeds and the fluid limit; the equation of state, energy and absence of a Gibbs relation; the four solutions; every non-claim.
