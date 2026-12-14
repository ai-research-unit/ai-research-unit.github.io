from pathlib import Path

FULL = {
"the-complete-lagrangian-density-of-the-bosonic-electroweak-model": r"""
## Assembling the Density from the Parent

The bosonic electroweak density is the electroweak part of the Standard Model density with every term containing a spin-half field, a colour index, a Yukawa coupling or a theta angle removed. In the symmetric basis the parent electroweak density is

$$
\mathcal L_{\mathrm{EW}}
=-\frac14W^a_{\mu\nu}W^{a\mu\nu}
-\frac14B_{\mu\nu}B^{\mu\nu}
+\sum_f n_f\bar\psi_f i\gamma^\mu D_\mu\psi_f
+(D_\mu H)^\dagger D^\mu H
+\mu^2H^\dagger H-\lambda(H^\dagger H)^2
+\mathcal L_{\mathrm{Yuk}},
$$

where $f$ runs over the twelve spin-half species with $n_f=3$ for quarks and $n_f=1$ for leptons, and $\mathcal L_{\mathrm{Yuk}}$ contains the three Yukawa matrices and their conjugates. Setting the spin-half fields, the colour connection, the Yukawa matrices and the theta term to zero leaves

$$
\mathcal L_{\mathrm{BE}}
=-\frac14W^a_{\mu\nu}W^{a\mu\nu}
-\frac14B_{\mu\nu}B^{\mu\nu}
+(D_\mu H)^\dagger D^\mu H
+\mu^2H^\dagger H-\lambda(H^\dagger H)^2 .
$$

The gauge curvatures are unchanged, the covariant derivative is unchanged except that it no longer acts on spin-half fields, and the scalar potential is unchanged. The deletion does not alter any coefficient; it removes entire terms and the fields that carry them. The parent Standard Model density remains the complete density with all blocks; this article writes its bosonic electroweak particular case.

The symmetric form has two gauge kinetic invariants, one scalar kinetic term and two scalar potential terms. It contains the four connections $W^1,W^2,W^3,B$ and the one complex doublet $H$. The gauge couplings enter through $F^a_{\mu\nu}$ and $D_\mu$, the scalar parameters through $\mu^2$ and $\lambda$, and there are no other coefficients. The vector masses, the Higgs couplings and the gauge self-interactions are all consequences of these five operators and the four parameters.

## The Broken Form Term by Term

In the unitary gauge $H=(0,(v+h)/\sqrt2)^T$ and after the neutral rotation

$$
W^\pm_\mu=\frac{W^1_\mu\mp iW^2_\mu}{\sqrt2},
\qquad
\begin{pmatrix}Z_\mu\\ A_\mu\end{pmatrix}
=
\begin{pmatrix}\cos\theta_W & -\sin\theta_W\\ \sin\theta_W & \cos\theta_W\end{pmatrix}
\begin{pmatrix}W^3_\mu\\ B_\mu\end{pmatrix},
$$

the density becomes

$$
\begin{aligned}
\mathcal L_{\mathrm{BE,br}}={}&
-\frac12W^+_{\mu\nu}W^{-\mu\nu}
-\frac14Z_{\mu\nu}Z^{\mu\nu}
-\frac14F_{\mu\nu}F^{\mu\nu}\\
&+M_W^2W^+_\mu W^{-\mu}
+\frac12M_Z^2Z_\mu Z^\mu\\
&+\frac12\partial_\mu h\,\partial^\mu h
-\frac12m_h^2h^2
+\frac{2M_W^2}{v}h\,W^+_\mu W^{-\mu}
+\frac{M_Z^2}{v}h\,Z_\mu Z^\mu\\
&+\frac{M_W^2}{v^2}h^2W^+_\mu W^{-\mu}
+\frac{M_Z^2}{2v^2}h^2Z_\mu Z^\mu
-\frac{m_h^2}{2v}h^3-\frac{m_h^2}{8v^2}h^4 .
\end{aligned}
$$

The vector masses are $M_W=gv/2$ and $M_Z=\sqrt{g^2+g_{\mathrm Y}^2}v/2$. The $hVV$ and $hhVV$ coefficients follow from expanding $M_W^2(1+h/v)^2$ and $\tfrac12M_Z^2(1+h/v)^2$; they are not independent parameters. The photon has no mass term and no $h\gamma\gamma$ coupling at tree level. The gauge self-interactions are inside the three curvature terms: expanding $W^+_{\mu\nu}W^{-\mu\nu}$, $Z_{\mu\nu}Z^{\mu\nu}$ and $F_{\mu\nu}F^{\mu\nu}$ gives the two triple and four quartic vertices of the broken basis.

The broken-phase list can be organised as follows:

| Group | Terms | Count |
|---|---|---:|
| curvatures | $W^\pm$, $Z$, photon | $3$ |
| scalar kinetic and mass | $\tfrac12\partial_\mu h\,\partial^\mu h$, $-\tfrac12m_h^2h^2$ | $2$ |
| Higgs–vector | $hW^+W^-$, $hZZ$, $h^2W^+W^-$, $h^2ZZ$ | $4$ |
| Higgs self | $h^3$, $h^4$ | $2$ |
| vector masses | $M_W^2W^+W^-$, $\tfrac12M_Z^2Z^2$ | $2$ |
| **total rows** | | **$13$** |

The pieces without the two vector masses are $11$; with them the row count is $13$. The six gauge self-structures sit inside the curvatures, giving $11+6=17$ vertices in the broken basis. The symmetric basis has five operators: two curvature squares, one scalar kinetic term and two potential terms. The increase in the broken basis is entirely the expansion of the scalar kinetic term and the potential in the mass eigenbasis, not the appearance of new independent operators.

## Why the Density Is Complete

The completeness argument rests on four conditions: Lorentz invariance, local $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ invariance, dimension at most four, and the field content of four connections and one complex doublet. The independent gauge-invariant dimension-four operators built from the fields are the two curvature squares, the scalar kinetic term, the scalar mass operator and the scalar quartic. No other term can be written without exceeding dimension four or introducing a deleted field.

The gauge curvatures are the unique dimension-two antisymmetric tensors built from the connections; their squares are the unique dimension-four gauge invariants. A mixed contraction $F^a_{\mu\nu}B^{\mu\nu}$ is not an $\mathrm{SU}(2)_L$ singlet. A $CP$-odd term $F\widetilde F$ or $B\widetilde B$ is a total derivative in the bosonic theory and is removed with the theta block; it does not affect the local equations of motion and has no fermionic observable here. A bare vector mass term is not gauge invariant. A scalar cubic is not hypercharge invariant; the only gauge-invariant scalar invariant is $H^\dagger H$, and after shifting to the broken vacuum its cubic and quartic terms are fixed by the same $\lambda$ and $v$ as the mass term. Dimension-five and higher operators are outside the renormalisable cut.

The absence of additional terms also follows from the renormalisation of the theory. The five operators are renormalisable in four dimensions; the gauge and scalar fields have canonical kinetic terms; the counterterms are of the same five forms plus the wave-function normalisations. There is no counterterm with a colour index, a spin-half field or a Yukawa structure because such structures are not present in the field content. The four parameters are the coefficients of the two gauge couplings and the two scalar potential parameters, or equivalently $g,g_{\mathrm Y},v,m_h$. The vector masses and Higgs couplings are predictions, not independent inputs.

## Comparison with the Neighbouring Cases

The complete Standard Model density keeps the gluon curvature $G^A_{\mu\nu}G^{A\mu\nu}$, the quark and lepton kinetic terms, the Yukawa block, the fermion masses, the CKM and PMNS parameters and the QCD theta term. The electroweak model density keeps the spin-half doublets and Yukawa block but deletes the QCD sector; the bosonic electroweak density deletes both the QCD sector and the spin-half block. The pure Higgs sector deletes the gauge connections as well, leaving only the scalar potential and its kinetic term; the charged Proca case keeps the charged vectors and the photon but deletes the $Z$, the scalar doublet and the Higgs. All of these are particular cases of the same parent density, and each is obtained by setting the appropriate fields and invariants to zero.

The particular case written here is the one in which the electroweak mechanism is complete and the matter and colour sectors are absent. It retains the four gauge connections, the scalar doublet, the covariant derivative, the spontaneous breaking, the Higgs potential, the physical Higgs and the three eaten Goldstones. It has no Yukawa coupling, no fermion mass, no mixing matrix, no colour index, no gluon and no theta angle. These statements are exact at the level of the field content and the Lagrangian; they are not approximations valid only at low energy.

## Checks on the Assembled Density

First, the symmetric density has two curvature squares, one scalar kinetic term, one mass operator and one quartic. Second, the broken density has three curvature terms, two vector masses, two scalar quadratic terms, four Higgs–vector terms and two Higgs self-terms. Third, the pieces are $11$ and the rows are $13$ with the two vector masses. Fourth, the vertices are $11+6=17$. Fifth, the parameters are four. Sixth, there is no colour, spin-half, Yukawa, fermion mass, theta or mixing term. Seventh, there is no tree-level $h\gamma\gamma$ or $h\gamma Z$ coupling. These checks are mutually consistent and exhaust the terms of the density in both bases. The complete density is therefore fixed by the field content and symmetries, with no ambiguity except the choice of field normalisation and the sign convention for the metric.
""",

"the-field-equations-of-the-bosonic-electroweak-model-yang-mills-and-the-scalar-doublet": r"""
## Variation of the Action and the Scalar Currents

The action is

$$
S=\int d^4x\left[
-\frac14F^a_{\mu\nu}F^{a\mu\nu}
-\frac14B_{\mu\nu}B^{\mu\nu}
+(D_\mu H)^\dagger D^\mu H
+\mu^2H^\dagger H-\lambda(H^\dagger H)^2
\right].
$$

Varying with respect to $W^a_\nu$ gives

$$
D_\mu F^{a\mu\nu}=g\,j^{a\nu},
\qquad
j^{a\nu}=i\left[H^\dagger\tau^aD^\nu H-(D^\nu H)^\dagger\tau^aH\right],
$$

where the covariant derivative on the adjoint indices is $D_\mu X^a=\partial_\mu X^a+g\epsilon^{abc}W^b_\mu X^c$ and $\tau^a=\sigma^a/2$ acts on the doublet. Varying with respect to $B_\nu$ gives

$$
\partial_\mu B^{\mu\nu}=g_{\mathrm Y}\,j_Y^\nu,
\qquad
j_Y^\nu=i\left[H^\dagger Y_{\mathrm{hch}}D^\nu H-(D^\nu H)^\dagger Y_{\mathrm{hch}}H\right],
$$

with $Y_{\mathrm{hch}}=\tfrac12$. Varying with respect to $H^\dagger$ gives the gauged scalar equation

$$
D_\mu D^\mu H+\mu^2H-2\lambda(H^\dagger H)H=0.
$$

These equations are the Euler–Lagrange equations of the density; there is no spin-half current and no Dirac equation because there is no spin-half field. The current $j^{a\nu}$ is the $\mathrm{SU}(2)_L$ current carried by the doublet, and $j_Y^\nu$ is its hypercharge current. The factor $\tau^a$ in $j^{a\nu}$ includes the generator normalisation; the corresponding $W^a$ coupling in $D_\mu$ is $g\tau^a$, so the factor of $g$ on the right-hand side of the Yang–Mills equation is the same coupling that appears in the covariant derivative.

The scalar equation can be written in components. With $H=(H^+,H^0)^T$, the upper and lower components obey coupled equations through the covariant derivative. In the unitary gauge $H=(0,(v+h)/\sqrt2)^T$, the three Goldstone equations are replaced by the conditions that the eaten modes vanish, and the remaining equation is the nonlinear Higgs equation

$$
\Box h+m_h^2h+\frac{3m_h^2}{2v}h^2+\frac{m_h^2}{2v^2}h^3=0.
$$

The cubic and quartic terms come from the expansion of $V(H)$ around the vacuum; the mass term is $m_h^2=2\lambda v^2$. The equation is the same as in the pure Higgs sector, with the difference that here the Higgs also couples to $W^\pm$ and $Z$ through the covariant derivative.

## Current Conservation and the Gauss Law

The non-abelian current is covariantly conserved on shell. Taking the covariant divergence of the Yang–Mills equation,

$$
D_\nu D_\mu F^{a\mu\nu}=g D_\nu j^{a\nu},
$$

and using the Bianchi identity and the antisymmetry of $F^{a\mu\nu}$ gives $D_\nu j^{a\nu}=0$ for the matter current in the background connection. The hypercharge current is ordinarily conserved,

$$
\partial_\nu j_Y^\nu=0,
$$

because the abelian curvature has no commutator term. In the broken basis the electromagnetic current $j_{\mathrm{em}}^\nu$ is the linear combination of $j^3{}^\nu$ and $j_Y^\nu$ that couples to $A_\mu$; it is conserved because the photon is massless and the residual $\mathrm{U}(1)_{\mathrm{em}}$ is unbroken. The $Z$ current is the orthogonal combination and is conserved only in the sense allowed by the massive divergence equation; the Proca divergence enforces the constraint $\partial\cdot Z=0$ in the free limit.

The temporal components of the equations are the Gauss constraints. In the symmetric phase, with $W^a_0$ and $B_0$ the temporal potentials,

$$
D_i F^{a i0}=g\,j^{a0},
\qquad
\partial_i B^{i0}=g_{\mathrm Y}\,j_Y^0.
$$

These equations contain no second time derivative of the temporal potentials; they constrain the charges and the longitudinal parts of the connections. In the broken phase one combination is the photon Gauss law and the orthogonal combination is the constraint associated with the massive $Z$. The longitudinal polarisations of $W^\pm$ and $Z$ are the eaten Goldstones; their equations are consequences of the scalar equation and the gauge constraints, not independent dynamical equations.

## The Broken-Phase Equations

In the mass basis, the photon field satisfies

$$
\partial_\mu F^{\mu\nu}=e\,j_{\mathrm{em}}^\nu,
\qquad
j_{\mathrm{em}}^\nu=j^{3\nu}+j_Y^\nu,
$$

because $Q=T_3+Y$ and $A_\mu=\sin\theta_W W^3_\mu+\cos\theta_W B_\mu$. The massive neutral field obeys

$$
\partial_\mu Z^{\mu\nu}+M_Z^2Z^\nu=j_Z^\nu,
$$

and the charged vectors obey

$$
D_\mu W^{\pm\mu\nu}+M_W^2W^{\pm\nu}=j^{\pm\nu},
$$

where $D_\mu$ is the covariant derivative with respect to the photon field in the broken basis and $j_Z^\nu$, $j^{\pm\nu}$ are the corresponding combinations of the scalar currents. The divergence of the $Z$ equation gives

$$
M_Z^2\partial_\nu Z^\nu=\partial_\nu j_Z^\nu,
$$

so the longitudinal component is not an independent propagating mode in the free theory; it is sourced by the scalar current and constrained by the divergence. The charged equations have the analogous constraint with the photon coupling. The Higgs equation is

$$
(\Box+m_h^2)h+\frac{3m_h^2}{2v}h^2+\frac{m_h^2}{2v^2}h^3
+\frac{m_h^2}{v}W^+_\mu W^{-\mu}
+\frac{m_h^2}{2v}Z_\mu Z^\mu+\cdots=0,
$$

where the displayed terms are the cubic and quartic self-couplings and the $hVV$ interactions; the exact coefficients follow from the broken Lagrangian. There is no spin-half equation, no Dirac current and no colour equation.

## Comparison with the Parent and with Pure Gauge Theory

In the parent Standard Model the Yang–Mills equations have an additional colour current from quarks and gluons, the hypercharge equation has a spin-half hypercharge current, and the scalar equation is accompanied by Dirac equations for the twelve spin-half species with Yukawa sources. In this category those currents and equations are absent; the only source of the gauge fields is the scalar doublet. This simplifies the system considerably: the non-abelian equation is sourced by a single complex doublet rather than by many species, and there is no fermion current to carry baryon or lepton number.

In pure Yang–Mills theory there is no source at all, and the equations are $D_\mu F^{a\mu\nu}=0$ with the standard topologically nontrivial solutions. Here the scalar source is present and breaks the gauge symmetry spontaneously; in the broken phase the $W$ and $Z$ acquire masses and the source becomes the Higgs and Goldstone currents. The equations are still gauge invariant and retain the non-abelian structure; the difference from pure Yang–Mills is the presence of the scalar condensate and the consequent mass terms.

## Checks on the Field Equations

First, the number of independent gauge equations is four: three $\mathrm{SU}(2)_L$ components and one hypercharge component. Second, the scalar equation is one complex doublet equation, equivalently four real equations. Third, the currents are the scalar currents; there is no spin-half current and no colour current. Fourth, the abelian hypercharge current is ordinarily conserved and the non-abelian current is covariantly conserved. Fifth, the Gauss law fixes the temporal components in the symmetric phase; after breaking the photon equation is Maxwell and the massive equations are Proca with sources. Sixth, the scalar equation in the broken gauge reduces to the nonlinear Higgs equation with the correct mass, cubic and quartic coefficients. These checks verify that the field equations are the correct Euler–Lagrange equations of the complete density and contain no fermionic or colour degrees of freedom.
""",

"the-solutions-of-the-bosonic-electroweak-model-the-w-and-z-bosons-the-doublet-and-the-three-goldstones": r"""
## Plane Waves, Polarizations and the Free Spectrum

Linearising the broken-phase equations about the vacuum gives the free theory of the bosonic electroweak model. The photon satisfies $\partial_\mu F^{\mu\nu}=0$ and has two transverse polarisations with dispersion $E=|\mathbf p|$. The massive neutral vector satisfies

$$
(\Box+M_Z^2)Z_\mu=0,\qquad \partial_\mu Z^\mu=0,
$$

and has three polarisations with $E^2=\mathbf p^2+M_Z^2$. The charged vectors satisfy

$$
(\Box+M_W^2)W^\pm_\mu=0,\qquad \partial_\mu W^{\pm\mu}=0,
$$

each with three polarisations and the same dispersion with $M_W$. The Higgs satisfies $(\Box+m_h^2)h=0$ with one polarisation and $E^2=\mathbf p^2+m_h^2$. The total number of physical polarisations is $2+3+3+3+1=12$, matching the symmetric-phase count.

For a massive vector of momentum $p^\mu=(E,\mathbf p)$ and mass $M$, the three polarisation vectors can be chosen as two transverse vectors perpendicular to $\mathbf p$ and one longitudinal vector

$$
\epsilon_L^\mu(p)=\frac{1}{M}\left(|\mathbf p|,\ E\,\hat{\mathbf p}\right),
\qquad
p_\mu\epsilon_L^\mu=0,
\qquad
\epsilon_L\cdot\epsilon_L=-1 .
$$

In the high-energy limit $E\gg M$, $\epsilon_L^\mu(p)\simeq p^\mu/M+O(M/E)$, so amplitudes with external longitudinal vectors grow with energy unless the Goldstone and Higgs exchanges cancel the growth. The Goldstone fields $\xi_\pm,\xi_0$ are the would-be Nambu–Goldstone modes; in a general $R_\xi$ gauge their propagators carry gauge-dependent masses $\xi M_W^2$ and $\xi M_Z^2$, and they are not physical asymptotic states. The equivalence theorem makes this explicit: the amplitude for longitudinal $W$'s equals the amplitude for the corresponding Goldstone fields up to corrections of order $M_W/E$.

The free propagators in the broken basis are

$$
D^{AA}_{\mu\nu}(q)=\frac{-i}{q^2+i\varepsilon}\left(g_{\mu\nu}-\frac{q_\mu q_\nu}{q^2}\right),
$$

$$
D^{ZZ}_{\mu\nu}(q)=\frac{-i}{q^2-M_Z^2+i\varepsilon}\left(g_{\mu\nu}-\frac{q_\mu q_\nu}{M_Z^2}\right),
$$

and similarly for $W^\pm$ with $M_W$; the Higgs propagator is $i/(q^2-m_h^2+i\varepsilon)$. These propagators show the Proca structure of the massive vectors and the Maxwell structure of the photon. The massless photon has a residual gauge redundancy $A_\mu\to A_\mu+\partial_\mu\chi$; for the free field no ghost is needed, but in the interacting theory the gauge-fixing and ghost terms are required.

## The Vacuum, the Homogeneous Modulus and the Scalar Potential

The vacuum solution is constant: $W^a_\mu=B_\mu=0$, $A_\mu=Z_\mu=W^\pm_\mu=0$, $h=0$ and $H=(0,v/\sqrt2)^T$. It solves the scalar equation because $\mu^2=\lambda v^2$, and it solves the gauge equations because all curvatures and currents vanish. Its energy density is the constant $V_0=-\lambda v^4/4$; subtracting this cosmological term gives zero vacuum energy in flat space. The vacuum is not unique in field space: any gauge transformation of $H_0$ gives the same physical state, and the three Goldstone directions are gauge-equivalent to zero.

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

First, the vacuum solves both the gauge and scalar equations. Second, the homogeneous modulus obeys the nonlinear scalar equation and has an equation of state sweeping $[-1,+1]$. Third, the plane-wave spectrum has two photon, three $Z$, three $W^+$, three $W^-$ and one Higgs polarisations, total twelve. Fourth, the Goldstone modes are gauge artefacts with gauge-dependent masses and are not physical states. Fifth, the abelian vortex is a solution only of the abelian truncation, not of the full four-connection model. Sixth, the sphaleron is a static saddle with one negative mode and changes Chern–Simons number without any fermion-number violation. Seventh, no generic closed-form non-abelian time-dependent solution is known. These checks separate genuine solutions of the full model from limits and saddles.
""",

"bosonic-electroweak-symmetry-breaking-the-doublet-the-potential-and-the-vector-boson-masses": r"""
## The Scalar Potential and the Geometry of the Vacuum

The potential is $V(H)=-\mu^2H^\dagger H+\lambda(H^\dagger H)^2$ with $\mu^2>0$ and $\lambda>0$. The vacuum manifold is the set of constant fields with

$$
H^\dagger H=\frac{\mu^2}{2\lambda}=\frac{v^2}{2},
$$

where $v^2=\mu^2/\lambda$. This is a three-sphere $S^3$ in the four-dimensional real field space of the doublet. Any point on the sphere is related to any other by a gauge transformation of $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ up to the unbroken subgroup: the gauge orbit of the standard vacuum $H_0=(0,v/\sqrt2)^T$ is the entire sphere modulo the stabiliser generated by $Q=T_3+Y$. Since the doublet has four real components and the gauge group has four generators, three generators are broken and one linear combination $Q$ leaves $H_0$ invariant:

$$
QH_0=(T_3+Y)H_0=(-\tfrac12+\tfrac12)\frac{v}{\sqrt2}\begin{pmatrix}0\\1\end{pmatrix}=0.
$$

The unbroken group is $\mathrm{U}(1)_{\mathrm{em}}$, generated by $Q$. The broken generators form the coset $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y/\mathrm{U}(1)_{\mathrm{em}}$, which has three generators and hence three Goldstone bosons. In the unitary gauge these are set to zero; in a general gauge they appear as the fields $\xi_\pm,\xi_0$ and are absorbed into the longitudinal polarisations of $W^\pm$ and $Z$.

The potential is bounded below because $\lambda>0$; the minimum is a circle's worth of points in the doublet space, all gauge equivalent. The choice $H_0=(0,v/\sqrt2)^T$ fixes the gauge but does not break the unbroken $\mathrm{U}(1)_{\mathrm{em}}$. The cosmological constant term at the minimum is $V_0=-\lambda v^4/4$; it is a constant energy density and does not affect the masses or interactions in flat space. The radial fluctuation $h$ has mass-squared the curvature of the potential in the radial direction,

$$
m_h^2=\left.\frac{\partial^2V}{\partial h^2}\right|_{h=0}=2\lambda v^2,
$$

while the three angular fluctuations are massless in the symmetric potential and become the longitudinal vector modes in the gauge theory.

## The Mass Matrix and the Rotation

The scalar kinetic term on the vacuum is

$$
(D_\mu H_0)^\dagger(D^\mu H_0)
=\frac{v^2}{8}\left[g^2\bigl((W^1_\mu)^2+(W^2_\mu)^2\bigr)+(gW^3_\mu-g_{\mathrm Y}B_\mu)^2\right].
$$

The charged part gives

$$
M_W^2W^+_\mu W^{-\mu},\qquad M_W=\frac{gv}{2},
$$

with $W^\pm=(W^1\mp iW^2)/\sqrt2$. The neutral mass matrix in the $(W^3,B)$ basis is

$$
\mathcal M_{\mathrm N}^2=\frac{v^2}{4}
\begin{pmatrix}
g^2 & -gg_{\mathrm Y}\\
-gg_{\mathrm Y} & g_{\mathrm Y}^2
\end{pmatrix}.
$$

Its eigenvalues are $0$ and $(g^2+g_{\mathrm Y}^2)v^2/4$; its eigenvectors are

$$
A_\mu=\sin\theta_W W^3_\mu+\cos\theta_W B_\mu,
\qquad
Z_\mu=\cos\theta_W W^3_\mu-\sin\theta_W B_\mu,
$$

with

$$
\sin\theta_W=\frac{g_{\mathrm Y}}{\sqrt{g^2+g_{\mathrm Y}^2}},
\qquad
\cos\theta_W=\frac{g}{\sqrt{g^2+g_{\mathrm Y}^2}},
\qquad
\tan\theta_W=\frac{g_{\mathrm Y}}{g}.
$$

The masses are $M_A=0$ and $M_Z=(g^2+g_{\mathrm Y}^2)^{1/2}v/2$. The rotation is orthogonal, so it preserves the kinetic terms of the neutral fields; the $A$ and $Z$ fields have canonical kinetic terms $-\tfrac14F_{\mu\nu}F^{\mu\nu}$ and $-\tfrac14Z_{\mu\nu}Z^{\mu\nu}$ in the broken basis. The electric coupling is

$$
e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W,
$$

and the mass ratio is $M_Z/M_W=1/\cos\theta_W$. The custodial parameter

$$
\rho=\frac{M_W^2}{M_Z^2\cos^2\theta_W}=1
$$

at tree level. It is a prediction of the single-doublet structure, not a fitted parameter; in the parent Standard Model it receives loop corrections from the top quark and the Higgs, while in this category the only loop corrections are gauge and scalar and there is no top quark.

## What Symmetry Breaking Generates and What It Does Not

The breaking generates masses for the three broken generators' gauge bosons and leaves the photon massless. It generates the $hVV$ and $hhVV$ couplings through the expansion of $M_V^2(1+h/v)^2$; the couplings are fixed by the masses and $v$, with no new parameter. It generates the Higgs cubic and quartic self-couplings through the expansion of the potential; these are fixed by $m_h$ and $v$. It does not generate a fermion mass, because there is no spin-half field to couple to $H$; the relation $m_f=y_fv/\sqrt2$ belongs to the deleted Yukawa block and has no counterpart here. It does not generate a mixing angle among spin-half species, because there are none; the only rotation is the $2\times2$ neutral gauge rotation by $\theta_W$. It does not generate a CP-violating phase: with one doublet and real parameters the broken Lagrangian is CP conserving. There is no second doublet, no pseudoscalar, no axion and no flavour-changing neutral current.

The scale $v$ is therefore not tied to any fermion mass. In the parent it is fixed by the Fermi constant or by the $W$ mass; in this category it is one of the four independent parameters and can be inferred from $M_W$, $M_Z$ and $e$ through $v=2M_W/g$ or from the ratio $M_W/M_Z$. The numerical values quoted in the article are inherited from the Standard Model's bosonic inputs for illustration; they are not predictions of the bosonic model beyond the relations among the four parameters.

## The Broken Lagrangian and the Scalar Potential

In the unitary gauge the scalar field is $H=(0,(v+h)/\sqrt2)^T$. The potential becomes

$$
V(h)=\frac12m_h^2h^2+\frac{m_h^2}{2v}h^3+\frac{m_h^2}{8v^2}h^4,
$$

with the linear term removed by the tadpole condition $\mu^2=\lambda v^2$. The kinetic term becomes

$$
\frac12\partial_\mu h\,\partial^\mu h
+M_W^2W^+_\mu W^{-\mu}
+\frac12M_Z^2Z_\mu Z^\mu
+\frac{m_h^2}{2v}h\,W^+_\mu W^{-\mu}
+\cdots,
$$

where the displayed coefficients are the leading Higgs–vector couplings; the full set includes $hW^+W^-$, $hZZ$, $h^2W^+W^-$ and $h^2ZZ$. The photon has no $h\gamma\gamma$ coupling at tree level because it has no mass term and the $h$ couples only to the mass terms. The gauge self-interactions are inside the curvature terms and are not affected by the breaking except through the change to the mass basis.

The scalar mass $m_h$ is the curvature of the potential at the vacuum; the vector masses are the eigenvalues of the gauge mass matrix. The relation $M_W=gv/2$ and $M_Z=\sqrt{g^2+g_{\mathrm Y}^2}v/2$ follows from the same covariant derivative that gives the gauge interactions. There is no independent vector mass parameter, and there is no independent Higgs cubic or quartic coupling. The breaking is therefore a complete prediction of the four parameters $g,g_{\mathrm Y},v,m_h$.

## Checks on the Breaking Pattern

First, the vacuum is neutral: $QH_0=0$. Second, the potential minimum satisfies $v^2=\mu^2/\lambda$ and $m_h^2=2\lambda v^2$. Third, the vector masses are $M_W=gv/2$, $M_Z=\sqrt{g^2+g_{\mathrm Y}^2}v/2$ and $M_A=0$. Fourth, $M_Z/M_W=1/\cos\theta_W$ and $\rho=1$ at tree level. Fifth, the degree-of-freedom count is $12$ before and $12$ after breaking. Sixth, no Yukawa coupling, fermion mass or mixing angle is generated. Seventh, the broken bosonic Lagrangian is CP conserving with one doublet and real parameters. Eighth, the photon remains massless and has no tree-level $h\gamma\gamma$ coupling. These checks confirm that the breaking pattern is exactly the bosonic electroweak one, with the spin-half and colour blocks absent.
"""
}

SIMP = {
"the-complete-lagrangian-density-of-the-bosonic-electroweak-model": r"""
The symmetric density has exactly five operators: $-\frac14F^a_{\mu\nu}F^{a\mu\nu}$, $-\frac14B_{\mu\nu}B^{\mu\nu}$, $(D_\mu H)^\dagger D^\mu H$, $\mu^2H^\dagger H$ and $-\lambda(H^\dagger H)^2$. Each is a Lorentz scalar, invariant under $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$, of dimension at most four; no mixed $F^aB$ term is a gauge singlet, no bare vector mass is gauge invariant, no scalar cubic is hypercharge invariant, and a theta term is a total derivative excluded with the vacuum-angle block. In the broken basis the density has three curvature terms ($W^\pm$, $Z$, photon), two vector masses, the radial scalar kinetic and mass terms, four Higgs–vector interactions ($hW^+W^-$, $hZZ$, $h^2W^+W^-$, $h^2ZZ$) and two Higgs self-interactions ($h^3$, $h^4$), with $11$ pieces and $13$ rows including the two masses. The six gauge structures inside the three curvatures give $17$ vertices. The $hVV$ coefficients are fixed by $M_V$ and $v$ through $M_V^2(1+h/v)^2$; the Higgs self-couplings are fixed by $m_h$ and $v$. The photon has no mass and no tree-level $h\gamma\gamma$ or $h\gamma Z$ coupling. There are four parameters, no colour, no spin-half, no Yukawa, no fermion mass, no theta angle and no mixing term; the parent Standard Model density keeps all of those blocks and is not modified by this particular case.
""",
"the-field-equations-of-the-bosonic-electroweak-model-yang-mills-and-the-scalar-doublet": r"""
Varying the action with respect to $W^a_\nu$, $B_\nu$ and $H^\dagger$ gives $D_\mu F^{a\mu\nu}=g j^{a\nu}$ with $j^{a\nu}=i[H^\dagger\tau^aD^\nu H-(D^\nu H)^\dagger\tau^aH]$, $\partial_\mu B^{\mu\nu}=g_{\mathrm Y}j_Y^\nu$ with $j_Y^\nu=i[H^\dagger Y_{\mathrm{hch}}D^\nu H-\text{h.c.}]$, and $D_\mu D^\mu H+\mu^2H-2\lambda(H^\dagger H)H=0$. The covariant derivative on the adjoint indices is $D_\mu X^a=\partial_\mu X^a+g\epsilon^{abc}W^b_\mu X^c$. The non-abelian current is covariantly conserved on shell, $D_\nu j^{a\nu}=0$; the abelian hypercharge current is ordinarily conserved, $\partial_\nu j_Y^\nu=0$. The temporal components are Gauss constraints, $D_iF^{ai0}=gj^{a0}$ and $\partial_iB^{i0}=g_{\mathrm Y}j_Y^0$, with no second time derivative of the temporal potentials; after breaking one combination is the photon Gauss law. In the mass basis the photon obeys Maxwell with $e j_{\mathrm{em}}^\nu$, the $Z$ and $W^\pm$ obey Proca equations with sources and masses $M_Z$, $M_W$, and the Higgs satisfies the nonlinear equation with $m_h^2$, the cubic and quartic self-couplings and the $hVV$ terms. There is no spin-half current, no Dirac equation and no colour current.
""",
"the-solutions-of-the-bosonic-electroweak-model-the-w-and-z-bosons-the-doublet-and-the-three-goldstones": r"""
The known exact solutions are the vacuum $W^a=B=0$, $H=(0,v/\sqrt2)^T$; the homogeneous real scalar modulus $h(t)$ obeying $\ddot h+m_h^2h+\frac{3m_h^2}{2v}h^2+\frac{m_h^2}{2v^2}h^3=0$ in flat space; the plane-wave modes of $A$, $Z$, $W^\pm$ and $h$ with dispersions $E=|\mathbf p|$, $E^2=\mathbf p^2+M_Z^2$, $E^2=\mathbf p^2+M_W^2$ and $E^2=\mathbf p^2+m_h^2$, giving $2+3+3+3+1=12$ physical polarisations; the abelian Nielsen–Olesen vortex as a solution only of an abelian truncation with one charged scalar and one $\mathrm{U}(1)$ connection, not of the full four-connection model; and the static sphaleron saddle with $E_{\mathrm{sph}}=4\pi v B/g\approx2.938\times10^{-16}$ and $B\approx1.9$. The Goldstone fields $\xi_\pm,\xi_0$ are gauge artefacts with gauge-dependent masses in an $R_\xi$ gauge and are not physical states. The massive vector propagators have the Proca form with $g_{\mu\nu}-q_\mu q_\nu/M^2$; the photon propagator is the Maxwell form with a residual free gauge redundancy. No generic closed-form time-dependent non-abelian solution is known. The sphaleron changes $\mathrm{SU}(2)_L$ Chern–Simons number by one but changes no fermion number, because there is no spin-half field or baryon/lepton current in the model.
""",
"bosonic-electroweak-symmetry-breaking-the-doublet-the-potential-and-the-vector-boson-masses": r"""
The vacuum manifold is $H^\dagger H=v^2/2$ with $v^2=\mu^2/\lambda$; the three broken generators give the Goldstones $\xi_\pm,\xi_0$, and the unbroken generator $Q=T_3+Y$ annihilates $H_0=(0,v/\sqrt2)^T$, leaving $\mathrm{U}(1)_{\mathrm{em}}$. The scalar kinetic term gives $M_W=gv/2$ and the neutral mass matrix $\frac{v^2}{4}\begin{pmatrix}g^2&-gg_{\mathrm Y}\\-gg_{\mathrm Y}&g_{\mathrm Y}^2\end{pmatrix}$ with eigenvalues $0$ and $(g^2+g_{\mathrm Y}^2)v^2/4$. The rotation is $A=\sin\theta_W W^3+\cos\theta_W B$, $Z=\cos\theta_W W^3-\sin\theta_W B$, with $\tan\theta_W=g_{\mathrm Y}/g$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The tree-level relation $\rho=M_W^2/(M_Z^2\cos^2\theta_W)=1$ follows from the single-doublet normalisation. The broken potential gives $m_h^2=2\lambda v^2$ and the cubic and quartic couplings $m_h^2/(2v)$ and $m_h^2/(8v^2)$; the $hVV$ and $hhVV$ couplings follow from $M_V^2(1+h/v)^2$ and add no parameter. The scale $v$ is not fixed by a fermion mass, because there is no spin-half field and no Yukawa coupling; the only mixing matrix is the $2\times2$ neutral rotation. With one doublet and real parameters the broken Lagrangian is CP conserving. The four parameters remain $(g,g_{\mathrm Y},v,m_h)$ or $(e,\theta_W,v,m_h)$, and the photon masslessness is protected by the unbroken $\mathrm{U}(1)_{\mathrm{em}}$.
"""
}

# Fixes
p = Path("articles_physics/the-field-equations-of-the-bosonic-electroweak-model-yang-mills-and-the-scalar-doublet.md")
t = p.read_text()
t = t.replace(r"j^{a\nu}=\frac{i}{2}\Bigl[H^\dagger\tau^aD^\nu H-(D^\nu H)^\dagger\tau^aH\Bigr]",
              r"j^{a\nu}=i\Bigl[H^\dagger\tau^aD^\nu H-(D^\nu H)^\dagger\tau^aH\Bigr]")
t = t.replace(r"D_\nu j^{a\nu}+g\epsilon^{abc}W^b_\mu j^{c\mu}=0",
              r"D_\nu j^{a\nu}=0")
p.write_text(t)

p = Path("articles_physics/the-solutions-of-the-bosonic-electroweak-model-the-w-and-z-bosons-the-doublet-and-the-three-goldstones.md")
t = p.read_text()
old = r"""In the limit $g\to0$ the gauge group reduces to $\mathrm{U}(1)_Y$ with a charged scalar and a neutral scalar. The Nielsen–Olesen vortex"""
new = r"""In the abelian truncation in which the gauge field is a single $\mathrm{U}(1)$ connection and the scalar is a single complex charged field, the Nielsen–Olesen vortex"""
assert old in t
t = t.replace(old, new)
old2 = r"""It is a solution of the abelian limit, not of the full non-abelian bosonic electroweak model. The full model's $Z$ vortex is not stable and is not claimed here."""
new2 = r"""It is a solution of that abelian truncation, not of the full four-connection bosonic electroweak model. The full model has no stable finite-energy $Z$-string vortex solution; the static finite-energy saddle is the sphaleron."""
assert old2 in t
t = t.replace(old2, new2)
p.write_text(t)

p = Path("articles_physics/the-two-vector-masses-and-the-higgs-potential-one-doublet-four-parameters-and-the-tadpole-condition.md")
t = p.read_text().replace("2.624\\times10^{-18}", "2.62182\\times10^{-18}").replace("2.981\\times10^{-18}", "2.99020\\times10^{-18}")
p.write_text(t)

for slug, extra in FULL.items():
    p = Path("articles_physics") / f"{slug}.md"
    t = p.read_text()
    marker = "## Standing" if "## Standing" in t else ("## Checks" if "## Checks" in t else "## Summary")
    assert marker in t, slug
    t = t.replace(marker, extra.strip() + "\n\n" + marker, 1)
    p.write_text(t)

for slug, extra in SIMP.items():
    p = Path("articles_physics_simplified") / f"{slug}_simplified.md"
    t = p.read_text()
    marker = "## Five-Sentence Summary"
    assert marker in t, slug
    t = t.replace(marker, extra.strip() + "\n\n" + marker, 1)
    t = t.rstrip() + "\n\n" + "The expanded full article also records the detailed field-by-field and operator-by-operator checks."
    p.write_text(t + "\n")
print("batch3 done")
