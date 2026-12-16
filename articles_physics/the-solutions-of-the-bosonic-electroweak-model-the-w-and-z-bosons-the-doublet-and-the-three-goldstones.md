# __The Solutions of the Bosonic Electroweak Model: The $W$ and $Z$ Bosons, the Doublet and the Three Goldstones__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


----> <a href="../articles_physics_simplified/the-solutions-of-the-bosonic-electroweak-model-the-w-and-z-bosons-the-doublet-and-the-three-goldstones_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives. The only gauge group is $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ with one scalar doublet; all fields in this category are bosonic.

## Introduction

**The claim.** The exact known solutions of the bosonic electroweak model are the vacuum, the homogeneous modulus, the plane-wave vector and scalar modes, the abelian Nielsen–Olesen vortex in a limiting case, and the static sphaleron saddle. No closed generic non-abelian solution is known.

**The answer.**

$$
\boxed{\;
\text{exact: vacuum, homogeneous }h(t),\ \text{plane waves }(A,Z,W_{\pm},h),\ \text{abelian vortex limit},\ \text{sphaleron saddle};\qquad
\text{no generic closed non-abelian solution.}\;}
$$

The physical spectrum in the broken phase is three massive vectors with dispersion $E^2=\mathbf p^2+M^2$, one massless photon with $E=|\mathbf p|$, and one Higgs with $E^2=\mathbf p^2+m_h^2$.

## The Vacuum

The vacuum is

$$
H_0=\begin{pmatrix}0\\ v/\sqrt2\end{pmatrix},\qquad
W_{a,\imath}=B_\imath=0,\qquad
h=0 .
$$

It solves the scalar equation because $v^2=\mu^2/\lambda$, and it solves the gauge equations because the currents vanish and the curvatures vanish. Its energy density is $V_0=-\lambda v^4/4$ (or zero after the cosmological subtraction); its pressure is $p=-V_0$.

## The Homogeneous Modulus

For a spatially constant real scalar $h(t)$ and vanishing vectors, the scalar equation is

$$
\ddot h+3H_{\mathrm{cos}}\dot h+m_h^2h+\frac{m_h^2}{2v}h^2+\frac{m_h^2}{2v^2}h^3=0
$$

in a cosmological background with Hubble rate $H_{\mathrm{cos}}$, or $\ddot h+m_h^2h+\cdots=0$ in flat space. The equation of state of the condensate sweeps $w\in[-1,+1]$ as the kinetic and potential terms exchange; in the vacuum $w=-1$. This is the only homogeneous solution with nonzero scalar density.

For a complex time-dependent doublet the phase direction is a Goldstone and is removed by a gauge transformation; the physical homogeneous degree of freedom is the modulus.

## The Plane-Wave Spectrum

Linearizing about the vacuum in the mass basis gives the free equations:

| Field | Equation | Dispersion | Polarizations |
|---|---|---|---:|
| $A_\imath$ | $\partial_\imath F_{\imath\jmath}=0$ | $E=|\mathbf p|$ | $2$ |
| $Z_\imath$ | $(\Box+M_Z^2)Z_\imath=0$, $\partial\cdot Z=0$ | $E^2=\mathbf p^2+M_Z^2$ | $3$ |
| $W_{\pm,\imath}$ | $(\Box+M_W^2)W_{\pm,\imath}=0$, $D\cdot W_{\pm}=0$ | $E^2=\mathbf p^2+M_W^2$ | $3$ each |
| $h$ | $(\Box+m_h^2)h=0$ | $E^2=\mathbf p^2+m_h^2$ | $1$ |

The massive vector modes have two transverse polarisations and one longitudinal polarisation; the longitudinal modes are the eaten Goldstones in the unitary gauge. The photon has two transverse modes. The count is $2+3+3+3+1=12$, matching the symmetric-phase count.

The three Goldstone fields $\xi_\pm,\xi_0$ satisfy $(\Box+\zeta M^2)\xi=0$ in a general $R_\xi$ gauge; their masses are gauge parameters, and they are not physical particles.

## The Abelian Limit and the Vortex

In the abelian truncation in which the gauge field is a single $\mathrm{U}(1)$ connection and the scalar is a single complex charged field, the Nielsen–Olesen vortex

$$
H=\rho(r)e^{in\theta},\qquad
B_\theta=\frac{n}{g_{\mathrm Y}r},\qquad
H(r\to\infty)\to v/\sqrt2,\qquad H(r=0)=0
$$

is a static finite-energy solution with quantized vorticity $n$. It is a solution of that abelian truncation, not of the full four-connection bosonic electroweak model. The full model has no stable finite-energy $Z$-string vortex solution; the static finite-energy saddle is the sphaleron.

## The Sphaleron Saddle

The static sphaleron is a saddle-point solution of the bosonic electroweak action with energy

$$
E_{\mathrm{sph}}=\frac{4\pi v}{g}B\!\left(\frac{\lambda}{g^2}\right)
=2.938\times10^{-16}
$$

in the corpus's units, with $B=1.90$ at the physical couplings. It is a barrier between vacua of different $\mathrm{SU}(2)_L$ winding; it carries no spin-half field and therefore changes no baryon or lepton number. Its detailed treatment is [The Sphaleron in the Bosonic Electroweak Model](the-sphaleron-in-the-bosonic-electroweak-model-the-barrier-without-fermions.html).

## No Generic Closed Form

The coupled Yang–Mills–Higgs equations with four connections and one doublet are not integrable in closed form. The known solutions above are either symmetric reductions (vacuum, homogeneous, plane waves), abelian limits (vortex) or static saddle points (sphaleron). No generic time-dependent non-abelian solution is claimed.

## Plane Waves, Polarizations and the Free Spectrum

Linearising the broken-phase equations about the vacuum gives the free theory of the bosonic electroweak model. The photon satisfies $\partial_\imath F_{\imath\jmath}=0$ and has two transverse polarisations with dispersion $E=|\mathbf p|$. The massive neutral vector satisfies

$$
(\Box+M_Z^2)Z_\imath=0,\qquad \partial_\imath Z_{\imath}=0,
$$

and has three polarisations with $E^2=\mathbf p^2+M_Z^2$. The charged vectors satisfy

$$
(\Box+M_W^2)W_{\pm,\imath}=0,\qquad \partial_\imath W_{\pm,\imath}=0,
$$

each with three polarisations and the same dispersion with $M_W$. The Higgs satisfies $(\Box+m_h^2)h=0$ with one polarisation and $E^2=\mathbf p^2+m_h^2$. The total number of physical polarisations is $2+3+3+3+1=12$, matching the symmetric-phase count.

For a massive vector of momentum element $\tilde P_{\Phi}=iEe_t+\vec p_{\Phi}\in\mathbb{B}_{\Phi}$, with $\vec u_{\mathbf p}=\vec p_{\Phi}/|\vec p_{\Phi}|$ the spatial unit direction, and mass $M$, the three polarisation elements can be chosen as two transverse material elements orthogonal to $\tilde P_{\Phi}$ and one longitudinal material element

$$
\tilde\epsilon_{L,\Phi}=\frac{|\vec p_{\Phi}|}{M}\,i e_t+\frac{E}{M}\,\vec u_{\mathbf p},
\qquad
\langle\tilde P_{\Phi},\tilde\epsilon_{L,\Phi}\rangle_{\natural}=0,
\qquad
\langle\tilde\epsilon_{L,\Phi}\rangle_{\natural}=1 .
$$

In the high-energy limit $E\gg M$, $\tilde\epsilon_{L,\Phi}\simeq \tilde P_{\Phi}/M+O(M/E)$, so amplitudes with external longitudinal elements grow with energy unless the Goldstone and Higgs exchanges cancel the growth. The Goldstone fields $\xi_\pm,\xi_0$ are the would-be Nambu–Goldstone modes; in a general $R_\xi$ gauge their propagators carry gauge-dependent masses $\xi M_W^2$ and $\xi M_Z^2$, and they are not physical asymptotic states. The equivalence theorem makes this explicit: the amplitude for longitudinal $W$'s equals the amplitude for the corresponding Goldstone fields up to corrections of order $M_W/E$.

The free propagators in the broken basis are

$$
D_{AA,\imath\jmath}(q)=\frac{-i}{q^2+i\varepsilon}\left(\delta_{\imath\jmath}-\frac{q_\imath q_\jmath}{q^2}\right),
$$

$$
D_{ZZ,\imath\jmath}(q)=\frac{-i}{q^2-M_Z^2+i\varepsilon}\left(\delta_{\imath\jmath}-\frac{q_\imath q_\jmath}{M_Z^2}\right),
$$

and similarly for $W_{\pm}$ with $M_W$; the Higgs propagator is $i/(q^2-m_h^2+i\varepsilon)$. These propagators show the Proca structure of the massive vectors and the Maxwell structure of the photon. The massless photon has a residual gauge redundancy $A_\imath\to A_\imath+\partial_\imath\chi$; for the free field no ghost is needed, but in the interacting theory the gauge-fixing and ghost terms are required.

## The Vacuum, the Homogeneous Modulus and the Scalar Potential

The vacuum solution is constant: $W_{a,\imath}=B_\imath=0$, $A_\imath=Z_\imath=W_{\pm,\imath}=0$, $h=0$ and $H=(0,v/\sqrt2)^T$. It solves the scalar equation because $\mu^2=\lambda v^2$, and it solves the gauge equations because all curvatures and currents vanish. Its energy density is the constant $V_0=-\lambda v^4/4$; subtracting this cosmological term gives zero vacuum energy in flat space. The vacuum is not unique in field space: any gauge transformation of $H_0$ gives the same physical state, and the three Goldstone directions are gauge-equivalent to zero.

For a spatially homogeneous real scalar $h(t)$ with vanishing vectors, the equation is

$$
\ddot h+m_h^2h+\frac{3m_h^2}{2v}h^2+\frac{m_h^2}{2v^2}h^3=0
$$

in flat space, or with the friction term $3H_{\mathrm{cos}}\dot h$ in a Friedmann background. The equation is that of an anharmonic oscillator in the Mexican-hat potential; its solutions are oscillatory around $h=0$ for small amplitude and can be expressed in terms of elliptic functions for the quartic potential. The energy density and pressure of the homogeneous condensate satisfy $w\in[-1,+1]$; at the vacuum $w=-1$. This is the only homogeneous scalar solution with nonzero energy density; the phase direction of a time-dependent complex doublet is a Goldstone mode and is removed by a gauge transformation.

The static, spatially homogeneous field configuration with nonzero vector fields is also constrained. A constant electric field in the broken phase is not a solution of the source-free Maxwell/Proca equations because it carries energy and would require a charge density; a constant magnetic field is a solution of the free equations but its energy is infinite in unbounded space. The vacuum and the homogeneous scalar modulus are therefore the only homogeneous finite-energy configurations of the bosonic model without additional sources.

## The Abelian Limit and the Sphaleron

The Nielsen–Olesen vortex is a solution of an abelian $\mathrm{U}(1)$ gauge theory with one complex charged scalar and a quartic potential. In the bosonic electroweak model the non-abelian gauge structure and the hypercharge assignment do not reduce to a single charged scalar plus a neutral scalar by simply taking $g\to0$: when $g\to0$ the three $W$ connections decouple and the remaining $\mathrm{U}(1)_Y$ acts on both components of the doublet with hypercharge $1/2$. The vortex is therefore not a solution of the full bosonic electroweak model; it belongs to an abelian truncation with a single charged scalar and a single $\mathrm{U}(1)$ connection. It is listed here only as the abelian limit, not as a solution of the four-connection model. The full model has no stable $Z$-string vortex solution with finite energy per unit length in the broken phase; the known static finite-energy saddle is the sphaleron.

The sphaleron is a static saddle of the bosonic action with unit $\mathrm{SU}(2)_L$ Chern–Simons winding. Its energy is

$$
E_{\mathrm{sph}}=\frac{4\pi v}{g}B\!\left(\frac{\lambda}{g^2}\right)
\approx2.938\times10^{-16}
$$

in the corpus's original Planck units, with $B\approx1.9$ at the physical couplings. The sphaleron is not a particle and not a vacuum; it has one negative mode, zero modes from translations and the unbroken $\mathrm{U}(1)_{\mathrm{em}}$, and positive modes. It changes the Chern–Simons number by one, but there is no spin-half field and no baryon or lepton current, so no fermion-number violation is claimed. The sphaleron is discussed in detail in [The Sphaleron in the Bosonic Electroweak Model](the-sphaleron-in-the-bosonic-electroweak-model-the-barrier-without-fermions.html).

## No Generic Closed Form and the Integrability Question

The bosonic electroweak field equations are a coupled system of four Yang–Mills equations and one complex gauged scalar equation. The system is nonlinear and non-integrable in general; no closed-form solution is known for a generic time-dependent configuration with all four connections and the doublet active. The known solutions are symmetric reductions: the vacuum, the homogeneous modulus, plane waves, the abelian vortex limit and the static sphaleron saddle. Instanton solutions of the pure gauge sector are not solutions of the broken theory with a nonzero scalar vacuum; in the symmetric phase of the pure gauge sector they exist, but the scalar coupling and the mass terms change the problem.

The absence of a generic closed form is not a defect of the model; it is the usual situation for four-dimensional non-abelian gauge theories with matter. The perturbative expansion, the semiclassical expansion around the known saddles and the classical solutions with additional symmetries are the available tools. The plane-wave spectrum and the sphaleron are sufficient to identify the physical spectrum and the topological barrier; the homogeneous modulus describes the scalar condensate; the abelian vortex illustrates the limiting solution that survives when the non-abelian structure is switched off. No claim is made that the list is exhaustive for all possible boundary conditions.

## Checks on the Solutions

First, the vacuum solves both the gauge and scalar equations. Second, the homogeneous modulus obeys the nonlinear scalar equation and has an equation of state sweeping $[-1,+1]$. Third, the plane-wave spectrum has two photon, three $Z$, three $W_{+}$, three $W_{-}$ and one Higgs polarisations, total twelve. Fourth, the Goldstone modes are gauge artefacts with gauge-dependent masses and are not physical states. Fifth, the abelian vortex is a solution only of the abelian truncation, not of the full four-connection model. Sixth, the sphaleron is a static saddle with one negative mode and changes Chern–Simons number without any fermion-number violation. Seventh, no generic closed-form non-abelian time-dependent solution is known. These checks separate genuine solutions of the full model from limits and saddles.

## Standing

The parent treatment is [The Solutions of the Standard Model](the-solutions-of-the-standard-model.html) and [Electroweak Symmetry Breaking](electroweak-symmetry-breaking-the-doublet-the-potential-and-the-vector-boson-masses.html). The field equations are [The Field Equations of the Bosonic Electroweak Model](the-field-equations-of-the-bosonic-electroweak-model-yang-mills-and-the-scalar-doublet.html).

## Checks

1. Vacuum: constant $H_0$, vanishing vectors.
2. Homogeneous modulus: one scalar function, $w\in[-1,+1]$.
3. Plane waves: photon $2$ polarisations, $Z$ $3$, $W_{\pm}$ $3$ each, Higgs $1$; total $12$.
4. Abelian vortex: quantized $n$ in the $g\to0$ limit only.
5. Sphaleron: static saddle with $E_{\mathrm{sph}}=2.938\times10^{-16}$, no baryon-number violation.
6. No generic closed non-abelian solution.

## Summary

The exact solutions are the vacuum, the homogeneous scalar modulus, the plane-wave modes of $A,Z,W_{\pm},h$, the abelian vortex limit and the sphaleron saddle. The plane-wave spectrum carries $12$ degrees of freedom with $M_W=\hat g\,v/2$, $M_Z=\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,v/2$ and $M_A=0$.

The full non-abelian coupled system has no known generic closed-form solution. The abelian vortex belongs to the $g\to0$ limit, and the sphaleron is a static saddle of the bosonic action.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $H_0$ | Vacuum doublet |
| $h(t)$ | Homogeneous modulus |
| $A_\imath,Z_\imath,W_{\pm,\imath}$ | Broken-basis vectors |
| $M_W,M_Z,m_h$ | Masses |
| $E_{\mathrm{sph}}$ | Sphaleron energy |

## Further Reading

- [The Sphaleron in the Bosonic Electroweak Model](the-sphaleron-in-the-bosonic-electroweak-model-the-barrier-without-fermions.html). The saddle solution.
- [The Field Equations of the Bosonic Electroweak Model](the-field-equations-of-the-bosonic-electroweak-model-yang-mills-and-the-scalar-doublet.html). The system solved here.
- [The Solutions of the Standard Model](the-solutions-of-the-standard-model.html). The parent solution list.
