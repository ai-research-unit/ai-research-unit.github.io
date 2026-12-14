from pathlib import Path

FULL = {
"the-bosonic-electroweak-fluid-the-gauge-and-scalar-charts-and-the-multi-fluid-rule": r"""
## Currents, Equations of Motion and Conservation

The gauge chart is built from the gauge-invariant currents of the scalar doublet. In the unbroken basis they are

$$
J^{a\mu}=i\left[H^\dagger\frac{\tau^a}{2}D^\mu H-(D^\mu H)^\dagger\frac{\tau^a}{2}H\right],
\qquad
J_Y^\mu=i\left[H^\dagger Y D^\mu H-(D^\mu H)^\dagger Y H\right],
$$

with $Y=\tfrac12$ and $D_\mu H=(\partial_\mu+ig\tau_aW^a_\mu+ig_{\mathrm Y}YB_\mu)H$. The scalar equation of motion is

$$
D_\mu D^\mu H+\mu^2H-2\lambda(H^\dagger H)H=0,
$$

and the Yang–Mills equations are

$$
D_\mu F^{a\mu\nu}=gJ^{a\nu},\qquad
\partial_\mu B^{\mu\nu}=g_{\mathrm Y}J_Y^\nu .
$$

Taking the covariant divergence of the non-abelian equation gives the covariant conservation law

$$
D_\mu J^{a\mu}=0,
$$

which in components reads

$$
\partial_\mu J^{a\mu}+g\epsilon^{abc}W^b_\mu J^{c\mu}=0,
$$

and the abelian equation gives the ordinary conservation $\partial_\mu J_Y^\mu=0$. The electromagnetic current is the linear combination

$$
J_{\mathrm{em}}^\mu=J^{3\mu}+J_Y^\mu,
$$

because the unbroken generator is $Q=T_3+Y$; its conservation is the residual $\mathrm{U}(1)_{\mathrm{em}}$ Ward identity. The corresponding electric charge is the integral of $J_{\mathrm{em}}^0$. In the broken basis the four connections are $W^\pm,Z,A$; the charged currents are the combinations $J^{1\mu}\pm iJ^{2\mu}$, the neutral currents are the orthogonal combinations of $J^{3\mu}$ and $J_Y^\mu$, and the massive currents are conserved covariantly.

The fluid interpretation assigns to each independent connection a fluid with a vorticity given by the corresponding field strength and a density given by the energy component of the field. The four gauge-carrier fluids are coupled through the nonlinear Yang–Mills terms and through the common scalar source. In the broken phase the $W^\pm$, $Z$ and photon fluids are the gauge chart around the Higgs vacuum; the photon vorticity is gauge invariant and massless, while the massive vorticities decay below their mass thresholds.

## The Scalar Chart and the Equation of State

The polar decomposition of the doublet is

$$
H=\rho\,U\chi_0,\qquad \chi_0=\begin{pmatrix}0\\1\end{pmatrix},\qquad U\in\mathrm{SU}(2),\qquad \rho=\sqrt{H^\dagger H}\ge0.
$$

The four real components of $H$ split into one modulus $\rho$ and three orientation angles in $U$. In the broken phase $U$ is fixed to the identity by the gauge choice and the three orientations become the longitudinal polarisations of $W^\pm,Z$; the modulus fluctuates around the vacuum value $v$ as the Higgs field $h=\rho-v$. The potential is the Mexican-hat form

$$
V(\rho)=-\mu^2\rho^2+\lambda\rho^4
=\frac{\lambda}{4}(\rho^2-v^2)^2-\frac{\lambda v^4}{4},
\qquad v^2=\frac{\mu^2}{\lambda}.
$$

The energy density and pressure of a homogeneous scalar modulus with time-dependent $\rho$ are

$$
\varepsilon=\frac12\dot\rho^{\,2}+V(\rho),\qquad
p=\frac12\dot\rho^{\,2}-V(\rho),
$$

so the equation-of-state parameter is

$$
w=\frac{p}{\varepsilon}
=\frac{\frac12\dot\rho^{\,2}-V}{\frac12\dot\rho^{\,2}+V}\in[-1,1].
$$

The energy-momentum tensor $T_{\mu\nu}=\partial_\mu\rho\,\partial_\nu\rho-g_{\mu\nu}\mathcal L$ is conserved when the scalar equation is satisfied in the absence of gauge fields. With gauge fields the covariant conservation of the total energy-momentum tensor combines the scalar and gauge contributions; the explicit scalar stress tensor contains the gauge-invariant kinetic term $(D_\mu H)^\dagger D_\nu H$ and the potential.

The scalar equation splits into the modulus equation and the Goldstone equations. Writing $D_\mu H=(\partial_\mu\rho+i\rho\mathcal A_\mu)U\chi_0+\rho U\partial_\mu\chi_0$ in a gauge where the Goldstones are eliminated, the modulus equation is

$$
\partial_\mu\partial^\mu\rho+\mathcal A_\mu\mathcal A^\mu\rho+\mu^2\rho-2\lambda\rho^3=0,
$$

where $\mathcal A_\mu$ contains the massive vector fields. The term $\mathcal A^2\rho$ is the gauge-field contribution that gives the Higgs a mass and produces the $hVV$ and irrelevant $h^2VV$ interactions. The three Goldstone equations are the constraints that become the longitudinal components of the massive vectors in unitary gauge. In the linear broken basis the same content is written with $h=\rho-v$, the three Goldstones $G^\pm,G^0$, and the massive vector fields.

## The Multi-Fluid Rule and the Independent Carriers

The multi-fluid rule is the statement that the number of independent fluids equals the number of independent gauge-invariant carriers. In the bosonic electroweak model the carriers are the four gauge connections and the scalar modulus. The scalar modulus is one fluid with density $\rho^2$ and a single velocity; the three Goldstone orientations are not independent fluids because they are pure gauge and are absorbed by the three massive vectors. The gauge connections give four fluids, one for each connection in the unbroken basis; in the broken basis they are the $W^+$, $W^-$, $Z$ and photon fluids.

The energy-momentum tensor is the sum of the gauge and scalar contributions and is covariantly conserved:

$$
\nabla_\mu T^{\mu\nu}=0,\qquad
T^{\mu\nu}=T^{\mu\nu}_{\mathrm{gauge}}+T^{\mu\nu}_{\mathrm{scalar}}.
$$

The gauge part contains the field-strength squares; the scalar part contains the covariant kinetic term and the potential. The total energy density and pressure of a homogeneous configuration are the sums over the fluids. Because the gauge couplings appear in the covariant derivative of the scalar, the scalar fluid exchanges energy and momentum with the gauge fluids through the interaction terms; the total is conserved. The electromagnetic current is conserved separately after symmetry breaking, so the photon fluid has an independent conserved charge.

The counting table is:

| Fluid family | Count | Density or vorticity | Source or coupling |
|---|---:|---|---|
| $\mathrm{SU}(2)_L$ gauge fluids | $3$ | $F^a_{\mu\nu}$ | $g$, scalar current $J^{a\mu}$ |
| $\mathrm{U}(1)_Y$ gauge fluid | $1$ | $B_{\mu\nu}$ | $g_{\mathrm Y}$, scalar current $J_Y^\mu$ |
| scalar modulus fluid | $1$ | $\rho^2=H^\dagger H$ | $D_\mu H$, potential $V(\rho)$ |
| Goldstone orientations | $3$ | absorbed | pure gauge |
| spin-half fluids | $0$ | none | none |
| colour fluids | $0$ | none | none |

The total of independent physical fluids is $3+1+1=5$, corresponding to the four gauge connections plus the one scalar modulus. The three Goldstones are counted in the scalar field content but not as independent fluids; after symmetry breaking they become the longitudinal components of the three massive vectors, which are already contained in the gauge fluids. The counting is consistent with the twelve physical states: the gauge fluids carry the eight polarisations of four massless vectors in the symmetric phase or the eleven polarisations of three massive vectors plus the photon in the broken phase, and the scalar modulus carries the Higgs degree of freedom.

## The Two Charts Are Gauge Equivalent

The gauge chart and the scalar chart are two descriptions of the same gauge-invariant system. A local $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ transformation changes the orientation $U$ and the connections $W^a_\mu,B_\mu$ together, leaving the curvature components and the modulus $\rho$ invariant. The physical observables are the gauge-invariant combinations: the curvatures, the modulus, and the covariant derivatives contracted into scalars. The Goldstone orientations are not observable separately; they are the longitudinal polarisations of the massive vectors in the broken phase. The fluid description therefore has no gauge-dependent entropy or density; the physical fluid variables are the gauge-invariant ones.

In the unbroken phase the two charts describe four massless gauge fluids and four real scalar components. After breaking, the three scalar orientations are eaten and the three combinations of gauge fields become massive; the four gauge fluids split into three massive fluids and one massless photon fluid, while the scalar chart reduces to the modulus fluid around the vacuum. The total number of physical degrees of freedom is twelve in both phases, and the fluid count is five independent carriers in both descriptions. There is no spin-half fluid, no colour fluid and no separate fluid for the ghosts or Goldstones.

## Checks on the Fluid Description

First, the gauge chart has four connections, four vorticities and conserved currents; the non-abelian current is conserved covariantly and the electromagnetic current is conserved ordinarily. Second, the scalar chart has $H=\rho U\chi_0$, one modulus and three gauge directions, with the potential depending only on $\rho^2$. Third, the scalar equation of state satisfies $w\in[-1,1]$ and the density is $\rho^2$. Fourth, the multi-fluid rule gives four gauge-carrier fluids plus one scalar modulus fluid; the three Goldstones are eaten and are not independent fluids. Fifth, there is no spin-half fluid and no colour fluid. Sixth, the total energy-momentum tensor is conserved. These checks show that the two charts and the five-fluid count are the exact gauge-invariant content of the bosonic electroweak model and contain no spin-half or colour carrier.
""",

"the-bosonic-electroweak-thermodynamics-the-gauge-higgs-plasma-and-the-electroweak-phase-transition": r"""
## The Free Energy and the Degrees of Freedom

The thermodynamics is obtained from the partition function

$$
Z(T,V)=\int\mathcal D\phi\,e^{-\int_0^\beta d\tau\int d^3x\,\mathcal L_E[\phi]},
\qquad
F=-T\ln Z,
$$

in Euclidean time with period $\beta=1/T$, and with the gauge-fixing and ghost terms included. The pressure and energy density are

$$
p=-\frac{\partial F}{\partial V},\qquad
\varepsilon=T\frac{\partial p}{\partial T}-p
=T^2\frac{\partial}{\partial T}\left(\frac{p}{T}\right).
$$

At high temperature, when the masses are negligible compared with $T$, the free bosonic gas of twelve degrees of freedom has

$$
p=\frac{\pi^2}{90}g_*T^4,\qquad
\varepsilon=\frac{\pi^2}{30}g_*T^4,\qquad
s=\frac{2\pi^2}{45}g_*T^3,
$$

with $g_*=12$. The twelve degrees of freedom are the four massless gauge connections with two polarisations each (eight) and the four real scalar components, all massless in the symmetric phase. There is no Fermi–Dirac term and no colour multiplicity; the polyatomic species count is exactly twelve in both phases. In the broken phase the same twelve degrees of freedom are the three massive vectors at three polarisations (nine), the photon at two and the Higgs at one. The equality is the statement that symmetry breaking rearranges the bosonic degrees of freedom without changing their total number.

The pressure of a bosonic species of mass $m$ at temperature $T$ is

$$
p_i(T)=\frac{g_iT^4}{2\pi^2}\int_0^\infty dk\,\frac{k^2}{\sqrt{k^2+m^2/T^2}}\frac{1}{e^{\sqrt{k^2+m^2/T^2}}-1},
$$

and the energy density is the corresponding integral with the Boltzmann factor. In the high-temperature expansion, this gives

$$
p_i=\frac{g_i\pi^2T^4}{90}-\frac{g_im_i^2T^2}{24}+\frac{g_im_i^3T}{12\pi}+\cdots
$$

for a bosonic species; the cubic term is the source of the barrier in the effective potential. Fermions would have a $+\frac{g_f m_f^2T^2}{48}$ term and no cubic term, but there are no fermions in the plasma. The photon is massless and contributes only the $T^4$ term; the massive $W$, $Z$ and Higgs decouple below their masses.

## The High-Temperature Effective Potential

The finite-temperature effective potential for a constant background $h$ is obtained by summing the one-loop bosonic vacuum diagrams with the thermal propagators:

$$
V_T(h;T)=V(h)+\frac{T^2}{24}\sum_i n_i m_i^2(h)
-\frac{T}{12\pi}\sum_i n_i m_i^3(h)+\cdots,
$$

where the sum runs over the bosonic degrees of freedom and $n_i$ counts them. The field-dependent masses in the background $h$ are

$$
m_W(h)=\frac{gh}{2},\qquad
m_Z(h)=\frac{\sqrt{g^2+g_{\mathrm Y}^2}h}{2},\qquad
m_A(h)=0,
$$

and the scalar masses are the eigenvalues of the Hessian of $V$ at $h$, which at large $h$ are $m_h^2(h)\simeq3\lambda h^2$ and $m_\pi^2(h)\simeq\lambda h^2$ for the three Goldstones. The $T^2$ term produces the Debye mass coefficient

$$
c=\frac{3g^2+g_{\mathrm Y}^2}{16}+\frac{\lambda}{2},
$$

which can be read off by expanding the gauge and scalar contributions to the $T^2$ term. In the parent Standard Model the top quark adds $y_t^2/4$ to $c$; here it is absent because there is no Yukawa coupling and no top quark. The cubic term comes from the zero Matsubara modes of the bosons and is

$$
E=\frac{2m_W^3(v)+m_Z^3(v)}{12\pi v^3}
=\frac{2g^3+\left(g^2+g_{\mathrm Y}^2\right)^{3/2}}{96\pi}.
$$

There is no fermionic cubic term because fermions have antiperiodic boundary conditions and no zero Matsubara mode. The gauge-boson cubic term is positive and provides the barrier. There is no contribution from colour or gluons and no top-quark contribution to either $c$ or $E$.

## The Phase Transition

With the cubic term retained, the potential near the transition is

$$
V(h;T)=\frac12\left(-\mu^2+cT^2\right)h^2-E\,T\,h^3+\frac{\lambda}{4}h^4 .
$$

The symmetric minimum is $h=0$. A broken minimum appears when the quadratic coefficient becomes negative or when the cubic term creates a second minimum; at the critical temperature the two minima are degenerate. Solving $V(h_c;T_c)=0$ and $V'(h_c;T_c)=0$ gives

$$
h_c=\frac{2ET_c}{\lambda},\qquad
T_c^2=\frac{\mu^2}{c-2E^2/\lambda}.
$$

The cubic term makes the transition first order in this one-loop calculation: there is a barrier between the symmetric and broken minima, and the transition proceeds by nucleation of bubbles of the broken phase. The sphaleron of [The Sphaleron](the-sphaleron-in-the-bosonic-electroweak-model-the-barrier-without-fermions.html) is the static saddle separating adjacent gauge vacua and sets the barrier height at nonzero temperature; it is a bosonic object and does not carry a fermion number. The latent heat is the difference of energy densities between the two phases at $T_c$; the free-energy difference vanishes at $T_c$ by definition.

The one-loop first-order result is modified by daisy resummation: the Matsubara zero modes acquire thermal Debye masses, which should be resummed to obtain a gauge-invariant and quantitatively reliable potential. With the resummation the cubic term is reduced and the transition in the bosonic electroweak model may become a crossover or a weak first order; the qualitative statement is that the bosonic plasma has a smooth change of the degrees of freedom at the electroweak scale. The absence of the top quark removes the main source of explicit symmetry breaking that controls the strength of the Standard Model transition, and the absence of color removes the gluon contribution to the Debye mass.

## The Broken Phase and the Low-Temperature Plasma

Below the transition the plasma consists of massive $W^\pm$ and $Z$, the massless photon and the Higgs. The pressure in the low-temperature expansion is

$$
p(T)=\frac{\pi^2}{90}\,2\,T^4
+\sum_{i=W,Z,h}\left(\frac{g_i\mu_i^2T^2}{24}+\cdots\right),
$$

where the photon contributes the two massless polarisations and the massive species are Boltzmann suppressed below their masses. The photon gas is the only strictly massless component and dominates the entropy at very low temperature. There is no neutrino gas, no electron-positron gas, no quark-gluon plasma and no colour entropy. The energy-momentum tensor of the plasma is conserved and its fluid description is given by [The Bosonic Electroweak Fluid](the-bosonic-electroweak-fluid-the-gauge-and-scalar-charts-and-the-multi-fluid-rule.html).

The transition scale is set by the vector masses and the Higgs mass; in the bosonic model there is no additional scale from fermion masses, no QCD scale and no neutrino decoupling. The thermodynamic functions are therefore functions of $T$ and the four bosonic parameters only. The entropy per unit volume is $s=\partial p/\partial T$; the effective number of bosonic degrees of freedom interpolates between $12$ at high temperature and the photon two plus the Boltzmann-suppressed massive states at low temperature. There is no contribution from fermionic thermal fluctuations and no colour degeneracy factor.

## Checks on the Thermodynamics

First, $g_*=12$ in both phases: the symmetric phase has $4\times2+4=12$ and the broken phase has $3\times3+2+1=12$. Second, there is no spin-half species and no colour species in the plasma or in the free energy. Third, the Debye coefficient is $c=(3g^2+g_{\mathrm Y}^2)/16+\lambda/2$, with no $y_t^2/4$ term. Fourth, the cubic coefficient is $E=[2g^3+(g^2+g_{\mathrm Y}^2)^{3/2}]/(96\pi)$, with no top loop. Fifth, the critical values are $h_c=2ET_c/\lambda$ and $T_c^2=\mu^2/(c-2E^2/\lambda)$. Sixth, the one-loop cubic barrier gives a first-order transition, with daisy resummation required for a complete treatment. Seventh, the photon is massless and the massive vectors and Higgs decouple at low temperature. These checks show that the thermodynamic description is the purely bosonic finite-temperature continuation of the bosonic electroweak model and that it contains no fermion-number or colour thermodynamics.
""",

"the-informational-sector-in-the-bosonic-electroweak-model-the-real-doublet-the-gauge-redundancy-and-the-absence-of-entanglement-carriers": r"""
## The Hilbert Space and the Gauge Quotient

The classical field content is four connections $W^a_\mu,B_\mu$ and one complex scalar doublet $H$. The Hilbert space before gauge fixing is the tensor product of the gauge-field Fock space and the scalar Fock space. The gauge symmetry is not a physical symmetry but a redundancy: two configurations related by a local $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ transformation are the same physical state. The physical Hilbert space is obtained by imposing the BRST condition

$$
Q_{\mathrm{BRST}}|\psi\rangle=0,
\qquad
|\psi\rangle\sim|\psi\rangle+Q_{\mathrm{BRST}}|\chi\rangle,
$$

so that

$$
\mathcal H_{\mathrm{phys}}=\mathrm{H}^0(\mathcal H,\,Q_{\mathrm{BRST}}),
\qquad Q_{\mathrm{BRST}}^2=0 .
$$

The cohomology is graded by the ghost number; physical states have ghost number zero. The longitudinal components of the massive vectors, the Goldstones and the ghosts combine into BRST multiplets that cancel out of the cohomology, leaving the three massive vectors with three polarisations each, the photon with two and the Higgs with one. This is the same physical count obtained from the classical field content, and it is the definition of the gauge-singlet subspace.

The gauge-fixing conditions and the ghost fields are not physical degrees of freedom. In a covariant $R_\xi$ gauge they make the path integral local and the propagator invertible; the Slavnov–Taylor identity ensures that the physical cohomology is independent of the gauge parameter. The ghosts are Grassmann fields and carry no physical states; the antighosts and the Nakanishi–Lautrup field are auxiliary. The physical inner product is positive definite on the cohomology; the unphysical longitudinal and scalar modes have indefinite norm in a covariant gauge and are removed by the BRST condition.

## The Real Doublet and the Gauge Directions

The scalar doublet has two complex components and hence four real components:

$$
H=\begin{pmatrix}\phi^+\\\phi^0\end{pmatrix},\qquad
H^\dagger H=|\phi^+|^2+|\phi^0|^2 .
$$

The polar decomposition separates the modulus and the orientation:

$$
H=\rho\,U\chi_0,\qquad \rho\ge0,\qquad U\in\mathrm{SU}(2),\qquad \chi_0=\begin{pmatrix}0\\1\end{pmatrix}.
$$

The dimension count is $1+3=4$: one modulus $\rho$ and three orientation parameters in $U$. The potential depends only on $\rho^2$; the three orientation directions are the Goldstones. In the broken phase the vacuum chooses an orientation, and the three orientation fluctuations are absorbed by the three massive vectors; the modulus fluctuates as the physical Higgs $h=\rho-v$. The only local gauge-invariant scalar observable is $\rho^2=H^\dagger H$, which is the density of the scalar fluid.

The four real components are not independent qubits. They are coordinates on $\mathbb R^4$ with a gauge action; the gauge orbit has dimension three, and the quotient by the gauge group is one-dimensional locally, corresponding to the modulus. At the origin $\rho=0$ the polar decomposition is singular, but the gauge-invariant variable $\rho^2$ is smooth. The scalar field therefore contributes one physical bosonic mode, the Higgs, after symmetry breaking; the other three real modes are gauge directions, not independent information carriers.

## Entropy and the Absence of Entanglement Carriers

Entanglement requires a tensor-product decomposition into two or more distinguishable subsystems, $|\psi\rangle=\sum_{ij}c_{ij}|i\rangle_A\otimes|j\rangle_B$ with a nontrivial matrix of coefficients. In the bosonic electroweak model the available tensor factors are the bosonic mode factors of the gauge fields and the scalar modulus. There is no spin-half field, hence no local spin qubit and no chiral fermion multiplet; there is no colour index, hence no colour degeneracy factor and no colour singlet algebra; there is no flavour or generation index, hence no mixing-matrix qubit. The gauge redundancy is a quotient, not a tensor factor, so it does not supply an entanglement carrier either.

The entropy of a reduced state on the physical subspace is the von Neumann entropy

$$
S=-\operatorname{Tr}\rho\ln\rho,
$$

with $\rho$ a positive operator on $\mathcal H_{\mathrm{phys}}$. Because the physical states are bosonic, the entropy is the bosonic entropy of the gauge and Higgs modes. At high temperature it reproduces the twelve bosonic degrees of freedom of [The Bosonic Electroweak Thermodynamics](the-bosonic-electroweak-thermodynamics-the-gauge-higgs-plasma-and-the-electroweak-phase-transition.html), with no Fermi–Dirac term and no $\ln 3$ colour entropy. The gauge-singlet constraint restricts the allowed density matrices to block-diagonal form in the conserved charge sectors; it does not create entanglement between gauge-equivalent descriptions.

The only gauge-invariant observables that can carry information are the curvature components $F^a_{\mu\nu},B_{\mu\nu}$, the modulus $\rho^2$, and the physical polarisations of $W^\pm,Z,\gamma,h$. The physical count is $6+3+2+1=12$. There is no spinor tensor product, no colour singlet algebra and no multi-qubit algebra in the informational sector. The informational content is therefore the bosonic mode content of the twelve physical states; the gauge redundancy, the Goldstone directions and the ghosts are not part of it.

## Gauge Fixing and the Physical Inner Product

To compute transition amplitudes and entropies one must gauge fix. A covariant gauge adds the gauge-fixing term and the ghost action; the physical states are still the BRST cohomology. A unitary gauge eliminates the Goldstones and ghosts altogether, at the price of non-manifest Lorentz invariance; in that gauge the physical Hilbert space is simply the Fock space of the massive vectors, the photon and the Higgs. The two descriptions are related by a BRST transformation and give the same physical inner product on the cohomology. The gauge redundancy is therefore a redundancy of description, not a resource: it cannot be used to store or transmit quantum information, and it does not generate entanglement entropy between regions.

The absence of spin-half fields also means that there are no Grassmann-valued conserved charges beyond the BRST ghost number, which is unphysical. The only conserved physical charge is the electric charge of the unbroken $\mathrm{U}(1)_{\mathrm{em}}$, whose generator is $Q=T_3+Y$. The charge sectors of the physical Hilbert space are labelled by the electric charge and by the total momentum and energy; there are no baryon, lepton, colour or flavour charges because no corresponding currents exist. The informational sector is therefore simpler than the parent electroweak model: it is a bosonic gauge theory with one conserved abelian charge and twelve physical modes, and its entropy is purely bosonic.

## Checks on the Informational Sector

First, the doublet has four real components: one modulus and three gauge directions. Second, the physical Hilbert space is the BRST cohomology; the gauge redundancy is a quotient, not a tensor factor. Third, the physical states are $W^\pm$ (six), $Z$ (three), photon (two) and Higgs (one), total twelve. Fourth, there are no spin-half qubits, no colour degeneracy and no chiral hypercharge qubit. Fifth, the entropy is bosonic only, with no $\ln3$ colour entropy and no fermionic entanglement. Sixth, there is no multi-qubit or spinor algebra in the informational sector. These checks confirm that the informational content of the bosonic electroweak model is exhausted by its twelve physical bosonic modes and the single unbroken electric charge.
""",

"the-neighbouring-objects-of-the-bosonic-electroweak-model-electroweak-model-charged-proca-and-the-higgs-sector": r"""
## The Full Electroweak Model as Parent

The parent Electroweak Model has the same gauge group $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$, the same four connections and the same scalar doublet, plus the spin-half matter sector. In the Standard Model the matter sector contains three generations of quarks and leptons with colour multiplicity three for quarks, Yukawa couplings to the Higgs doublet, fermion masses, the CKM mixing matrix in the quark sector, the PMNS mixing matrix and neutrino masses in the extended version, and the QCD sector with eight gluons and the $\theta_{\mathrm{QCD}}$ term. The parameter count of the Electroweak Model is $17$: the four bosonic parameters $g,g_{\mathrm Y},v,m_h$ (or $e,\theta_W,v,m_h$), nine fermion masses and four CKM parameters. The gauge anomaly cancellation conditions are non-trivial because the chiral fermions contribute triangle anomalies; the hypercharge assignments and the colour multiplicity are chosen so that the sums vanish.

The bosonic electroweak model is obtained from the parent by deleting the spin-half fields, the entire Yukawa block, the fermion masses, the mixing matrices, the neutrino sector and the colour multiplicity, and by deleting the QCD sector, the gluons, the colour gauge group and the $\theta_{\mathrm{QCD}}$ term. The deletion removes thirteen parameters and all anomaly sums. The Standard Model itself remains intact: its complete Lagrangian, including the fermion, Yukawa, colour and theta terms, is the parent and is not modified by this category. The bosonic model is a particular case of the Standard Model, not a replacement for it.

## The Charged Proca Case

The charged Proca case keeps the charged vector pair $W^\pm$ coupled to the electromagnetic field $A$ and deletes the neutral $Z$, the scalar doublet, the Higgs and the Goldstones. Its density is

$$
\mathcal L_{\mathrm{Proca}}
=-\frac14F_{\mu\nu}F^{\mu\nu}
-\frac12W^+_{\mu\nu}W^{-\mu\nu}
+M_W^2W^+_\mu W^{-\mu}
+ieA_\mu\left(W^+_\nu W^{-\nu\mu}-W^-_\nu W^{+\nu\mu}\right)
+\text{quartic terms},
$$

where the field strengths are $F_{\mu\nu}=\partial_\mu A_\nu-\partial_\nu A_\mu$ and $W^\pm_{\mu\nu}=\partial_\mu W^\pm_\nu-\partial_\nu W^\pm_\mu$, and the quartic terms are fixed by the minimal coupling $D_\mu W^\pm_\nu=\partial_\mu W^\pm_\nu\mp ieA_\mu W^\pm_\nu$. The independent parameters are $e$ and $M_W$; the quartic $AWW$ coupling is the geometric-mean relation fixed by $e$. The mass term is added by hand and breaks the local gauge invariance; the longitudinal $W$ mode has no Goldstone or Higgs partner, so the tree-level amplitude for $W^+W^-\to W^+W^-$ grows as $E^2/M_W^2$ and violates unitarity above a scale of order $M_W$. The theory is therefore an effective theory with a cutoff $\Lambda\lesssim M_W$, not a complete renormalisable quantum theory. It has no scalar, no Higgs, no neutral $Z$ and no spin-half or colour fields.

The Proca case is obtained from the bosonic electroweak model by deleting the neutral $Z$, the scalar doublet and the Higgs and taking the gauge group to $\mathrm{U}(1)_{\mathrm{em}}$ with the $W^\pm$ as charged massive vectors. The photon remains and the $W^\pm$ stay massive; the deletion removes the Higgs mechanism that would have made the mass term gauge invariant. The parameter count drops from four to two, and the gauge invariance is broken explicitly by the mass term.

## The Higgs Sector

The Higgs sector keeps one real scalar $h$ with the density

$$
\mathcal L_{\mathrm{Higgs}}
=\frac12\partial_\mu h\,\partial^\mu h-\frac12m_h^2h^2-\frac{m_h^2}{2v}h^3-\frac{m_h^2}{8v^2}h^4,
$$

with parameters $m_h$ and $v$ (or $m_h$ and $\lambda=m_h^2/(2v^2)$). It has no gauge connections, no Goldstones, no spin-half fields and no colour. The model is renormalisable and the potential is bounded below for $\lambda>0$; it is the scalar sector of the bosonic electroweak model with all gauge fields deleted and with the doublet reduced to its real neutral modulus. The Goldstones and the gauge fields disappear together in this limit. The Higgs sector has a single physical scalar and no gauge anomaly; its triviality Landau pole is the same as that of the scalar quartic in the larger model.

The Higgs sector is obtained from the bosonic electroweak model by deleting all four gauge connections and taking the scalar doublet to its real neutral component. The scalar potential is the same Mexican-hat potential expanded around the vacuum, with the cubic and quartic self-couplings fixed by $m_h$ and $v$. The parameter count drops from four to two because the gauge couplings $g$ and $g_{\mathrm Y}$ disappear with the connections.

## The Lattice of Deletions

The four objects form a small lattice of deletions and restorations:

- **Electroweak Model $\to$ Bosonic electroweak:** delete the spin-half sector, the Yukawa block, the fermion masses, the mixing and the colour multiplicity. Parameters $17\to4$; all anomaly sums become empty; the QCD and theta sectors are removed.
- **Bosonic electroweak $\to$ Charged Proca:** delete the $Z$ and the scalar doublet, hence the Higgs and the Goldstones. Parameters $4\to2$; gauge invariance is broken explicitly, and a cutoff is required.
- **Bosonic electroweak $\to$ Higgs sector:** delete all four gauge connections and reduce the doublet to the real modulus. Parameters $4\to2$; the single scalar is renormalisable.
- **Electroweak Model $\to$ Charged Proca or Higgs sector:** the corresponding deletions applied directly to the parent give the same results, because the deleted sectors are independent.

Each boundary is a statement about which rows of the dimension-four density survive and which fields are set absent. No neighbour adds a colour field or a spin-half field to the bosonic model; only the parent Electroweak Model does. The Standard Model complete Lagrangian remains the parent and is unchanged; the bosonic category is its particular case with the spin-half, Yukawa, mixing and colour rows deleted.

## Checks on the Neighbouring Objects

First, the parameter counts are Electroweak Model $17$, bosonic electroweak $4$, charged Proca $2$ and Higgs sector $2$. Second, the bosonic electroweak model is the Electroweak Model with the spin-half, Yukawa, mixing and colour multiplicity deleted. Third, the charged Proca case keeps $W^\pm$ and the photon, deletes the $Z$ and the scalar, and is not renormalisable, with cutoff of order $M_W$. Fourth, the Higgs sector keeps one real scalar with no gauge fields and is renormalisable with $m_h$ and $v$. Fifth, no neighbour introduces colour or spin-half fields except the parent Electroweak Model. Sixth, the complete Standard Model Lagrangian remains the parent and is unchanged. These checks locate the bosonic electroweak model precisely among its neighbours and confirm that each boundary is a consistent deletion of fields and terms.
"""
}

SIMP = {
"the-bosonic-electroweak-fluid-the-gauge-and-scalar-charts-and-the-multi-fluid-rule": r"""
The gauge chart has four connections ($W^1,W^2,W^3,B$ in the unbroken basis; $W^\pm,Z,A$ broken) and four vorticities given by the curvatures. The scalar currents $J^{a\mu}=i[H^\dagger\tau^a D^\mu H/2-\text{h.c.}]$ and $J_Y^\mu=i[H^\dagger YD^\mu H-\text{h.c.}]$ satisfy the covariant conservation $D_\mu J^{a\mu}=0$ and ordinary $\partial_\mu J_Y^\mu=0$; the electromagnetic combination $J_{\mathrm{em}}^\mu=J^{3\mu}+J_Y^\mu$ is conserved. The scalar chart is the polar decomposition $H=\rho U\chi_0$ with $\rho^2=H^\dagger H$ and $U\in\mathrm{SU}(2)$: one modulus and three orientation directions, with $V(\rho)=-\mu^2\rho^2+\lambda\rho^4$ depending only on $\rho^2$. The modulus has density $\rho^2$, energy $\varepsilon=\frac12\dot\rho^2+V$, pressure $p=\frac12\dot\rho^2-V$ and equation of state $w\in[-1,1]$. The multi-fluid rule assigns one fluid per independent carrier: four gauge-carrier fluids plus one scalar modulus fluid, with the three Goldstone orientations absorbed into the longitudinal polarisations of the massive vectors and not independent fluids. There is no spin-half fluid and no colour fluid, and the total energy-momentum tensor is conserved. The five independent physical carriers count the four gauge connections and the single scalar modulus, consistent with twelve physical states in both phases.
""",
"the-bosonic-electroweak-thermodynamics-the-gauge-higgs-plasma-and-the-electroweak-phase-transition": r"""
The bosonic electroweak plasma has $g_*=12$ in both phases: symmetric $4\times2+4=12$ (four massless connections and four real scalar components) and broken $3\times3+2+1=12$ (three massive vectors, photon and Higgs). There are no spin-half or colour species. The high-temperature potential is $V_T(h;T)=\frac12(-\mu^2+cT^2)h^2-ETh^3+\frac{\lambda}{4}h^4+\cdots$, with Debye coefficient $c=(3g^2+g_{\mathrm Y}^2)/16+\lambda/2$ (no $y_t^2/4$) and cubic coefficient $E=[2g^3+(g^2+g_{\mathrm Y}^2)^{3/2}]/(96\pi)$ from the gauge-boson zero Matsubara modes (no top loop). The cubic term gives a first-order barrier at one loop; the degenerate minima occur at $h_c=2ET_c/\lambda$ and $T_c^2=\mu^2/(c-2E^2/\lambda)$. Daisy resummation modifies the cubic term and is required for a complete treatment. Below $T_c$ the plasma consists of massive $W^\pm,Z$, the massless photon and the Higgs; the photon dominates the entropy at low temperature, and there is no neutrino, quark-gluon or colour plasma. The sphaleron is the static bosonic saddle between gauge vacua and carries no fermion number. The free-energy and pressure formulas contain only bosonic terms.
""",
"the-informational-sector-in-the-bosonic-electroweak-model-the-real-doublet-the-gauge-redundancy-and-the-absence-of-entanglement-carriers": r"""
The physical Hilbert space is the BRST cohomology $\mathcal H_{\mathrm{phys}}=\mathrm H^0(\mathcal H,Q_{\mathrm{BRST}})$ with $Q_{\mathrm{BRST}}^2=0$; gauge redundancy is a quotient, not a tensor factor. The complex doublet has four real components, decomposed as $H=\rho U\chi_0$ into one modulus $\rho$ and three gauge orientations in $U$; the only local gauge-invariant scalar observable is $\rho^2=H^\dagger H$, and after symmetry breaking the modulus fluctuates as the Higgs while the three orientations become longitudinal vector modes. The physical states are $W^\pm$ (six polarisations), $Z$ (three), photon (two) and Higgs (one), total twelve; Goldstones and ghosts are not physical. Because there are no spin-half fields, no colour index and no flavour index, there are no local spin qubits, no colour degeneracy factor $3$, no $\ln3$ colour entropy and no chiral fermion multiplets to supply entanglement carriers. The gauge redundancy cannot store or transmit quantum information, and the entropy $S=-\operatorname{Tr}\rho\ln\rho$ is the bosonic entropy of the twelve modes, with no Fermi–Dirac term. The only conserved physical charge is electric charge from the unbroken $\mathrm{U}(1)_{\mathrm{em}}$, whose generator is $Q=T_3+Y$. There is no multi-qubit, spinor or colour singlet algebra in the informational sector.
""",
"the-neighbouring-objects-of-the-bosonic-electroweak-model-electroweak-model-charged-proca-and-the-higgs-sector": r"""
The neighbours form a small deletion lattice around the bosonic electroweak model (four parameters: $g,g_{\mathrm Y},v,m_h$). The parent Electroweak Model has the same gauge group and doublet plus twelve spin-half species, Yukawa matrices, fermion masses, CKM mixing, colour multiplicity three and QCD, with $17$ parameters ($4$ bosonic $+9$ masses $+4$ CKM) and non-empty anomaly sums; deleting the spin-half, Yukawa, mixing and colour rows leaves the bosonic model with four parameters and empty anomaly sums. The charged Proca case keeps $W^\pm$ coupled to the photon, deletes the $Z$, scalar doublet and Higgs, and has two parameters $e,M_W$; its explicit mass term breaks gauge invariance, its longitudinal mode has no Goldstone partner, tree unitarity fails above $M_W$, and it is a cutoff effective theory rather than a complete renormalisable one. The Higgs sector keeps one real scalar with two parameters $m_h,v$ (or $m_h,\lambda$), has no gauge fields, Goldstones, spin-half or colour fields, is renormalisable and has a bounded potential for $\lambda>0$. Every neighbour is obtained by deleting rows of the dimension-four density; no neighbour adds colour or spin-half fields except the parent Electroweak Model. The complete Standard Model Lagrangian remains intact as the parent and is not modified by this category.
"""
}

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
print("batch7 done")
