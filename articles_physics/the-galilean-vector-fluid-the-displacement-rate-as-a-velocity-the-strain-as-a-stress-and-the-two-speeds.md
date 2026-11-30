# __The Galilean Vector Fluid: The Displacement Rate as a Velocity, the Strain as a Stress and the Two Speeds__

----> <a href="../articles_physics_simplified/the-galilean-vector-fluid-the-displacement-rate-as-a-velocity-the-strain-as-a-stress-and-the-two-speeds_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** [The Galilean vector carrier's fluid slot](../physics.html) has a displacement field and no fluid chart. **The band's vector field is an elastic displacement with three polarisations at two speeds; what fluid does its rate of change describe, and where does the description stop being a fluid?**

**The answer.**

$$
\boxed{\;\vec v=\frac{\partial\vec u}{\partial t},\qquad \sigma_{\imath\jmath}=\lambda\theta\delta_{\imath\jmath}+2\mu\varepsilon_{\imath\jmath},\qquad c_{L}^{2}=\frac{\lambda+2\mu}{\rho},\qquad c_{T}^{2}=\frac{\mu}{\rho}.\;}
$$

**Two statements, and the second is the boundary.** The displacement's rate is a velocity, the strain is a stress, and the momentum equation is the elastic wave equation: **the chart is a complete continuum mechanics with a density, a flow, a stress and two propagation speeds.** **But the stress has a shear part**, so the medium is an elastic solid and not a fluid; the fluid limit is $\mu\to0$, where the two transverse speeds vanish and one longitudinal mode remains.

**The article's thesis.** The Galilean vector carrier supplies **a fluid's kinematics and a solid's stress**. The continuity equation is the mass conservation; the momentum equation is the elastic law; the pressure is barotropic in the dilatation, and the shear is the obstruction. **The band's fluid is therefore a solid's continuum read as a fluid, and the reading is exact up to the shear modulus.**

**The scope.** A classical isotropic elastic continuum, small strains, three displacement components, mass density $\rho$, Lamé moduli $\lambda$ and $\mu$, no temperature. **The band's thermal slot is [the Galilean spin-one thermodynamics](the-galilean-spin-one-thermodynamics-kinematics-that-enters-no-gibbs-relation.html)**, and this article supplies the stress it lacks.

**Position.** The band's fluid slot, the continuum companion of [the elastic displacement field](the-elastic-displacement-field-in-a-classical-solid-three-polarizations-at-two-speeds.html) and the Galilean vector member of the fluids.

## The Displacement and Its Rate

**The configuration is a vector at each point.**

$$
\vec u(\vec r,t)=\sum_{\imath}u_{\imath}(\vec r,t)\,\vec e_{\imath},
\qquad
\vec v=\frac{\partial\vec u}{\partial t}.
$$

**The velocity is the displacement's rate, and the density is the mass density $\rho$.** The pair $(\rho,\vec v)$ is the fluid's, and **the continuity equation is the mass conservation**:

$$
\frac{\partial\rho}{\partial t}+\vec\nabla\cdot(\rho\vec v)=0.
$$

**For small strains the density and the dilatation are one object.**

$$
\theta=\vec\nabla\cdot\vec u,\qquad
\frac{\partial\theta}{\partial t}=\vec\nabla\cdot\vec v,\qquad
\rho=\rho_{0}(1-\theta),
$$

**so the continuity equation is the dilatation's rate.** The density is not an independent variable: **the elastic medium's density is the strain's trace**, and that is the first difference from a fluid whose density is a conserved charge.

**The gradient of the displacement splits into three pieces.**

$$
\partial_{\imath}u_{\jmath}=\tfrac13\theta\delta_{\imath\jmath}
+\Omega_{\imath\jmath}+\Sigma_{\imath\jmath},
\qquad
\Omega_{\imath\jmath}=\tfrac12(\partial_{\imath}u_{\jmath}-\partial_{\jmath}u_{\imath}),
\qquad
\Sigma_{\imath\jmath}=\tfrac12(\partial_{\imath}u_{\jmath}+\partial_{\jmath}u_{\imath})-\tfrac13\theta\delta_{\imath\jmath}.
$$

**The dilatation is spin zero, the local rotation is spin one, and the shear is spin two.** The elastic energy prices the first and the third and not the second: **a rigid rotation costs no energy, so the rotation is a gauge direction, while the dilatation and the shear are dynamical.**

## The Stress and the Momentum Equation

**The stress is Hooke's law.**

$$
\sigma_{\imath\jmath}=\lambda\theta\delta_{\imath\jmath}+2\mu\varepsilon_{\imath\jmath},
\qquad
\varepsilon_{\imath\jmath}=\Sigma_{\imath\jmath}+\tfrac13\theta\delta_{\imath\jmath}.
$$

**The pressure is the isotropic part.**

$$
p=-\tfrac13\sum_{\imath}\sigma_{\imath\imath}
=-\Bigl(\lambda+\tfrac23\mu\Bigr)\theta=-K\theta,
\qquad
K=\lambda+\tfrac23\mu,
$$

**with $K$ the bulk modulus.** The deviatoric part is $2\mu\Sigma_{\imath\jmath}$, **the shear**, and it is the piece a fluid does not have.

**The momentum equation.**

$$
\rho\frac{\mathrm{D}\vec v}{\mathrm{D}t}=\vec\nabla\cdot\sigma
\quad\Longleftrightarrow\quad
\rho\frac{\partial^{2}\vec u}{\partial t^{2}}
=(\lambda+\mu)\vec\nabla(\vec\nabla\cdot\vec u)+\mu\Delta\vec u.
$$

**The equation is the elastic wave equation, and it is the fluid's Euler equation with a shear term.** The force is the divergence of the stress; **the pressure gradient is the longitudinal part and the shear's divergence is the transverse part.**

**The baroclinic question is not the fluid's.** The pressure is a function of $\theta$ and therefore of $\rho$, **so the pressure alone is barotropic**; but the stress is not isotropic, and a "fluid" with a shear modulus is a solid. **The vorticity of the velocity is not the displacement's local rotation**: $\vec\nabla\times\vec v$ is dynamical and is carried by the transverse waves, while $\Omega$ is the displacement's rotation and is gauged.

## The Two Speeds

**Plane waves, and the two eigenvalues of the elastic tensor.**

$$
\vec u=\vec u_{0}\,e^{i(\vec k\cdot\vec r-\omega t)}
\quad\Longrightarrow\quad
\omega^{2}=c_{L}^{2}k^{2}\ \text{(longitudinal)},\qquad
\omega^{2}=c_{T}^{2}k^{2}\ \text{(transverse)},
$$

**with**

$$
c_{L}^{2}=\frac{\lambda+2\mu}{\rho},
\qquad
c_{T}^{2}=\frac{\mu}{\rho}.
$$

**The longitudinal mode is the dilatation and the two transverse modes are the shear.** Three polarisations at two speeds, and **the speeds are fixed by the two Lamé moduli and the density**: the band's count is exact.

**The fluid limit is $\mu\to0$.**

$$
\mu\to0:\qquad c_{T}\to0,\qquad c_{L}^{2}\to\frac{\lambda}{\rho},
$$

**the two transverse modes become zero-frequency and the longitudinal mode is the only propagating one.** The limit is the perfect fluid's: **a fluid has no shear modulus and one sound speed**, and the elastic medium has two.

**The two speeds are the band's one quantitative prediction.** A medium with $\mu>0$ supports both; **a medium with $\mu=0$ supports one**, and the count is the sharpest statement the slot can make without a temperature.

## The Equation of State

**The pressure is linear in the density and the stress is not.**

$$
p=K\frac{\rho_{0}-\rho}{\rho_{0}},
\qquad
\sigma_{\imath\jmath}=-p\delta_{\imath\jmath}+2\mu\Sigma_{\imath\jmath}.
$$

**The pressure alone is barotropic**; the shear is fixed by the strain and not by the density. **A thermodynamic equation of state would need a temperature and a Gibbs relation, and the band has neither**; the elastic stress is mechanical and the thermal slot is the band's next article.

**The energy density is the elastic energy.**

$$
\mathcal{E}=\tfrac12\lambda\theta^{2}+\mu\sum_{\imath,\jmath}\varepsilon_{\imath\jmath}\varepsilon_{\imath\jmath}
=\tfrac12K\theta^{2}+\mu\sum_{\imath,\jmath}\Sigma_{\imath\jmath}\Sigma_{\imath\jmath}.
$$

**The first term is the bulk energy and the second is the shear energy.** The rotation's absence from the energy is the gauge statement, and **the shear energy is the term a fluid would set to zero.**

## Their Solutions

**Four configurations, and the first two are exact.**

*The homogeneous strain.* $\vec u=\tfrac13\theta\,\vec r$ with $\theta$ constant. The velocity vanishes, the dilatation is uniform, the shear vanishes, and the pressure is $-K\theta$. **The medium is at rest with a uniform compression**, and the configuration is the elastic analogue of a uniform fluid.

*The longitudinal wave.* $\vec u=u_{0}\vec k\,e^{i(\vec k\cdot\vec r-\omega t)}$ with $\omega=c_{L}k$. The velocity is along $\vec k$, the strain is longitudinal, and the wave is the dilatation's; its traceless part is not zero, so the shear is the longitudinal strain's deviatoric piece. **It is the sound wave of the medium**, and it survives the fluid limit.

*The transverse wave.* $\vec u=\vec u_{0}e^{i(\vec k\cdot\vec r-\omega t)}$ with $\vec u_{0}\cdot\vec k=0$ and $\omega=c_{T}k$. The dilatation vanishes, the shear is nonzero, and the velocity's vorticity is nonzero. **It is the shear wave**, and it disappears in the fluid limit.

*The static deformation.* $\vec u(\vec r)$ with $\partial_{t}\vec u=0$. The stress is in equilibrium, $\vec\nabla\cdot\sigma=0$, and the configuration is the elastic statics. **The fluid reading is at rest**, and the pressure and shear are the strain's.

**No generic solution is known.** The elastic wave equation is linear and solvable by Fourier analysis, but the nonlinear theory and the thermal coupling are not the band's.

## Checks

1. $\vec v=\partial_{t}\vec u$ and the continuity is the mass conservation.
2. The pressure is $p=-K\theta$ and the shear is $2\mu\Sigma$; the stress is not isotropic for $\mu\neq0$.
3. The two speeds are $c_{L}^{2}=(\lambda+2\mu)/\rho$ and $c_{T}^{2}=\mu/\rho$.
4. The fluid limit $\mu\to0$ kills the transverse modes and leaves one longitudinal mode.
5. The displacement's rotation is gauged; the velocity's vorticity is dynamical.
6. The elastic energy has a bulk and a shear term; the rotation is absent.
7. The pressure is barotropic in $\theta$; the full stress is not a fluid's.

## Open Questions

**The shear's thermal reading.** The elastic stress carries a shear. Whether a Gibbs relation can carry it, or whether $\mu\to0$ is the only thermalizable case, is not settled.

**The finite-strain theory.** The chart is linear elasticity. The fluid reading of the Lagrangian theory, where the strain is not additive, is not attempted.

## Summary

**The Galilean vector carrier supplies a complete continuum: a density, a velocity, a stress, and three polarisations at two speeds.** The velocity is the displacement's rate, the stress is Hooke's law, and the pressure is the bulk modulus times the dilatation.

**The shear modulus is the boundary.** A fluid has $\mu=0$ and one sound speed; the elastic medium has $\mu>0$ and two. The band's fluid is a solid's continuum, and its thermal slot states the same absence: the stress is mechanical and there is no Gibbs relation.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\vec u$ | the elastic displacement |
| $\vec v=\partial_{t}\vec u$ | the velocity |
| $\theta=\vec\nabla\cdot\vec u$ | the dilatation |
| $\varepsilon_{\imath\jmath},\Sigma_{\imath\jmath}$ | the strain and the shear |
| $\sigma_{\imath\jmath}$ | the stress |
| $\lambda,\mu$ | the Lamé moduli |
| $K=\lambda+\tfrac23\mu$ | the bulk modulus |
| $c_{L},c_{T}$ | the longitudinal and transverse speeds |

## Further Reading

- [The Elastic Displacement Field in a Classical Solid](the-elastic-displacement-field-in-a-classical-solid-three-polarizations-at-two-speeds.html). The field and the two speeds.
- [The Spin-One Fluid](the-spin-one-fluid.html). The same triad read as a velocity field.
- [The Galilean Spin-One Thermodynamics](the-galilean-spin-one-thermodynamics-kinematics-that-enters-no-gibbs-relation.html). The thermal slot this stress does not close.
