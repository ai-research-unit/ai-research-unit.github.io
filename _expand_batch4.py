from pathlib import Path

FULL = {
"the-sphaleron-in-the-bosonic-electroweak-model-the-barrier-without-fermions": r"""
## Where the Sphaleron Comes From

The bosonic electroweak theory has a non-abelian $\mathrm{SU}(2)_L$ gauge sector. In the unbroken phase the space of gauge-field configurations on a large three-sphere falls into topological sectors labelled by the winding number of the map from the boundary of space to the gauge group,

$$
\pi_3(\mathrm{SU}(2))=Z.
$$

In Euclidean four-dimensional spacetime the transitions between adjacent winding sectors are instantons; in real time, at finite temperature, the corresponding transition passes over a static energy barrier. The sphaleron is the lowest saddle of the static Yang–Mills–Higgs energy functional on the path between two vacua whose $\mathrm{SU}(2)_L$ Chern–Simons numbers differ by one. It is not a solution in the sense of a stable particle; it is a critical point of the energy with one unstable direction.

The Higgs field is essential to the existence of the finite-energy saddle in the broken phase. In the unbroken theory the sphaleron is absent or has zero scale; the scalar vacuum expectation value sets the size of the configuration and the barrier height. In the bosonic electroweak model the scalar doublet has the standard potential $V=-\mu^2H^\dagger H+\lambda(H^\dagger H)^2$, and after breaking the vector masses are $M_W=gv/2$ and $M_Z=\sqrt{g^2+g_{\mathrm Y}^2}v/2$. The sphaleron energy is of order $v/g$, which in the original Planck units is of order $10^{-16}$; it is a semiclassical configuration at an energy scale far above the vector and Higgs masses but far below the Planck scale.

## The Ansatz and the Reduced Energy

The standard spherical ansatz can be written with dimensionless radial functions and $\tau_a$ the Pauli matrices as

$$
W^a_i=\frac{1-\cos\xi(r)}{g r^2}\epsilon_{aij}x_j,
\qquad
W^a_0=0,
$$

$$
H=\frac{v}{\sqrt2}\,h(r)\,i\tau_a\hat x_a\begin{pmatrix}0\\1\end{pmatrix},
\qquad
\hat x_a=\frac{x_a}{r},
$$

with $h(r)\to1$ at spatial infinity and $h(0)=0$, and with $\xi(r)\to0$ at infinity and $\xi(0)=\pi$ so that the gauge field is regular at the origin. The scalar field is a unit vector in the internal space multiplied by the radial profile; the factor $i\tau_a\hat x_a$ is a unitary matrix acting on the lower component of the doublet. The ansatz is spherically symmetric up to a combined spatial and gauge rotation; the gauge field and scalar field together are invariant under the diagonal subgroup, so the energy reduces to a one-dimensional integral.

The static energy functional is the spatial integral of the Hamiltonian of the bosonic electroweak model. Because the gauge group is $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ and the sphaleron ansatz uses only the $\mathrm{SU}(2)_L$ connections with $B_\mu=0$, the hypercharge field does not contribute to the classical energy. The energy is

$$
E=\frac{4\pi v}{g}\int_0^\infty d\tilde r\left[
\frac{1}{2}\left(\xi'+\frac{\sin\xi}{\tilde r}\right)^2
+\frac{1}{\tilde r^2}(1-\cos\xi)^2
+\frac{1}{2}\tilde r^2 h'^2
+\frac12\tilde r^2 h^2(1-\cos\xi)^2
+\frac{\tilde r^2}{8}(\lambda/g^2)(h^2-1)^2
\right]
$$

up to conventions for the radial variable $\tilde r=gvr$ and the definition of the dimensionless functions. The Euler–Lagrange equations for $\xi$ and $h$ are coupled radial ODEs with boundary conditions at the origin and infinity. The solution is obtained numerically; the dimensionless coefficient

$$
B\!\left(\frac{\lambda}{g^2}\right)
$$

is the value of the bracketed integral at the saddle. At $\lambda\to0$ it approaches about $1.52$ in this normalization; at the physical couplings $\lambda/g^2\simeq0.30$ it is about $1.9$. The energy is

$$
E_{\mathrm{sph}}=\frac{4\pi v}{g}B\!\left(\frac{\lambda}{g^2}\right)
\approx2.938\times10^{-16}
$$

in the corpus's original Planck units. The factor $4\pi v/g$ is the scale of the barrier; the coefficient $B$ is the nontrivial numerical part.

The sphaleron is not the only saddle. There are excited sphaleron configurations with additional nodes in the radial functions and nonspherical deformations; the lowest one is the relevant saddle for the thermal transition rate at temperatures below the barrier. The sphaleron has a finite size of order $1/(gv)\sim1/M_W$, so it is a localized object in the broken phase.

## Chern–Simons Number and the Topological Transition

The $\mathrm{SU}(2)_L$ Chern–Simons number of a gauge-field configuration is

$$
N_{\mathrm{CS}}=\frac{g^2}{32\pi^2}\int d^3x\,\epsilon^{ijk}
\left(W^a_i\partial_j W^a_k+\frac{g}{3}\epsilon^{abc}W^a_iW^b_jW^c_k\right).
$$

It is not gauge invariant under large gauge transformations; a large gauge transformation with winding number one changes $N_{\mathrm{CS}}$ by one unit. The vacua in a given topological sector have integer $N_{\mathrm{CS}}$; the sphaleron sits halfway between adjacent sectors and has $N_{\mathrm{CS}}=1/2$ in a suitable convention. A path from one vacuum to the next passes through the sphaleron and changes $N_{\mathrm{CS}}$ by one.

The change of Chern–Simons number is related to the space-time integral of the topological density,

$$
\Delta N_{\mathrm{CS}}=\frac{g^2}{32\pi^2}\int d^4x\,F^a_{\mu\nu}\widetilde F^{a\mu\nu},
$$

with $\widetilde F^{a\mu\nu}=\tfrac12\epsilon^{\mu\nu\rho\sigma}F^a_{\rho\sigma}$. This relation is purely bosonic: it involves only the gauge curvature and its dual. In the parent Standard Model with chiral fermions, the anomaly equation ties this topological charge to the change of fermion number, with a factor proportional to the number of chiral species. In the bosonic electroweak model there is no spin-half field, so there is no fermion-number current and no anomaly equation of that kind. The integral $\int F\widetilde F$ is still defined, and the sphaleron still changes $N_{\mathrm{CS}}$, but it changes no fermionic observable because no fermionic observable exists.

It is important to state the absence correctly. In the parent theory one says that the sphaleron violates baryon number because the chiral anomaly converts a change of $N_{\mathrm{CS}}$ into a change of baryon number. In this category the field content has no baryon-number current $j_B^\mu$, no lepton-number current, no chiral spin-half fields and no colour singlet baryon operator. The correct statement is therefore not that baryon number is conserved by a cancellation, but that baryon number is not a quantum number of the model. The sphaleron is a topological transition of the bosonic gauge field and a barrier in the bosonic free energy; the question of baryon-number violation does not arise.

## Thermal Transition Rate and Stability

At finite temperature $T$ below the barrier, the transition rate per unit volume is dominated by the sphaleron and is parametrically

$$
\Gamma\sim T^4\left(\frac{E_{\mathrm{sph}}}{T}\right)^\omega e^{-E_{\mathrm{sph}}/T},
$$

with a prefactor determined by the negative and zero modes of the fluctuation operator. The exponential suppression is the Boltzmann factor for reaching the saddle. Above the barrier the transition is not described by the sphaleron saddle; the symmetric phase has unsuppressed topological fluctuations. In the bosonic model the thermal ensemble contains only gauge and scalar fields, so the prefactor and the free energy are purely bosonic; there is no fermionic contribution to the entropy or to the fluctuation determinant.

Linearising the energy around the sphaleron gives a fluctuation spectrum with one negative eigenvalue, the unstable mode that descends to the adjacent vacua, a set of zero modes from spatial translations and from the unbroken $\mathrm{U}(1)_{\mathrm{em}}$ rotation, and positive modes. The zero modes make the sphaleron a family of configurations rather than a single point; the negative mode is responsible for the saddle character. There are no spin-half fluctuations in the spectrum; in the parent the fermion vacuum energy around the sphaleron contributes a small correction, while here the fluctuation determinant is built only from gauge, Goldstone, ghost and Higgs modes.

The sphaleron also has a magnetic dipole moment and a $CP$ property: it is $C$-odd and $P$-odd in a suitable convention, and in a model where $CP$ is violated it could carry asymmetries. In the bosonic electroweak model the Lagrangian has real parameters and one doublet, so it is $CP$ conserving; there is no $CP$-violating phase to bias transitions asymmetrically. This is another sense in which the sphaleron has no particle-asymmetry consequence in this category.

## Checks on the Sphaleron Article

First, the configuration is a static finite-energy saddle with unit $\mathrm{SU}(2)_L$ winding and $B_\mu=0$. Second, the energy is $E_{\mathrm{sph}}=(4\pi v/g)B$ with $B\approx1.9$ and numerically $E_{\mathrm{sph}}\approx2.938\times10^{-16}$ in the corpus's units. Third, the energy scales as $v/g$ and is of order $1/M_W$ in size. Fourth, the fluctuation spectrum has one negative mode, translational and $\mathrm{U}(1)_{\mathrm{em}}$ zero modes, and no fermionic modes. Fifth, the sphaleron changes $N_{\mathrm{CS}}$ by one but changes no fermion number because there is no fermion-number operator. Sixth, the thermal rate is Boltzmann suppressed as $e^{-E_{\mathrm{sph}}/T}$ below the barrier. Seventh, the bosonic model is $CP$ conserving with real parameters and one doublet. These checks keep the topological statement separate from any baryon-number statement and make clear that the bosonic saddle is a property of the gauge-and-Higgs sector alone.
""",

"the-applications-of-the-bosonic-electroweak-model-diboson-scattering-triple-gauge-couplings-and-the-electroweak-phase-transition": r"""
## Diboson Scattering and High-Energy Unitarity

The bosonic electroweak model makes definite predictions for vector-boson scattering. Consider $W^+W^-\to W^+W^-$. The tree-level amplitude receives contributions from the contact quartic vertex, from $s$-channel photon and $Z$ exchange, from $t$-channel photon and $Z$ exchange, and from $s$- and $t$-channel Higgs exchange. The quartic vertex is the $W^+W^-W^+W^-$ term inside the non-abelian curvature; its coefficient is $g^2$. The triple vertices are $\gamma W^+W^-$ with coupling $e$ and $ZW^+W^-$ with coupling $g\cos\theta_W$. The Higgs couplings are $hW^+W^-$ proportional to $M_W^2/v=m_h^2/(2v)$ in the normalization of the broken Lagrangian.

For longitudinal polarisations at high energy $E\gg M_W,m_h$, each individual diagram grows with energy. The contact term grows as $E^2$, the gauge-exchange diagrams grow as $E^2$ and $E^4$, and the Higgs-exchange diagrams grow as $E^2$ and $E^4$ in the unphysical-polarisation basis. Gauge invariance, encoded in the Slavnov–Taylor identities, relates the coefficients of the growing terms so that the $E^4$ and $E^2$ pieces cancel among the contact, gauge and Higgs diagrams. The residual amplitude is at most constant at tree level, with the constant set by the Higgs mass and the electroweak scale. Without the Higgs exchange the cancellation is incomplete and the longitudinal amplitude grows as $E^2/v^2$, violating partial-wave unitarity at a scale $\sqrt{s}\sim4\pi v\approx3$ TeV.

The same pattern holds for $W^+Z\to W^+Z$, $ZZ\to ZZ$, $W^+W^-\to ZZ$, $W^+W^-\to \gamma\gamma$, and the mixed neutral channels. The quartic coefficients are the four of the gauge self-interactions, with the geometric-mean identity among them. The scalar exchange includes the $hVV$ couplings fixed by the vector masses and $v$. There are no fermion-loop diagrams in the $s$ or $t$ channel because there are no spin-half fields, and no colour octet exchange because there is no colour. The bosonic model is therefore a closed and calculable system for diboson scattering at tree level and at one loop.

The equivalence theorem provides a useful cross-check. At high energy, the amplitude for external longitudinal vectors equals the amplitude for the corresponding Goldstone fields up to corrections of order $M_V/E$. The Goldstone couplings are determined by the scalar potential and covariant derivative; the cancellations among Goldstone, gauge and Higgs diagrams are the same as those among the longitudinal vector diagrams. In a general $R_\xi$ gauge the Goldstones have $\xi$-dependent masses, and the $\xi$ dependence cancels in physical amplitudes by the Slavnov–Taylor identity. The bosonic model is thus a consistent setting for testing the unitarity mechanism without the complication of fermionic loops.

## Triple Gauge Couplings and Their Predictions

The broken-basis triple gauge vertices are the $\gamma W^+W^-$ and $ZW^+W^-$ couplings generated by the $\mathrm{SU}(2)_L$ curvature. Their strengths are

$$
g_{\gamma WW}=g\sin\theta_W=e,
\qquad
g_{ZWW}=g\cos\theta_W=\frac{e}{\sin\theta_W\cos\theta_W}\cos\theta_W=\frac{e}{\tan\theta_W}.
$$

The ratio is

$$
\frac{g_{ZWW}}{g_{\gamma WW}}=\frac{g\cos\theta_W}{e}=\cot\theta_W.
$$

The $ZWW$ coupling is sometimes written $g_{ZWW}=g\cos\theta_W$ and sometimes normalized differently in the literature; the physical content is the ratio to the photon coupling and the relation to the vector masses. In the bosonic model these couplings are not independent parameters. They are fixed by $e$ and $\theta_W$, which are themselves related to $g$ and $g_{\mathrm Y}$ by $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$ and $\tan\theta_W=g_{\mathrm Y}/g$.

A general anomalous triple-coupling parameterization would introduce $\Delta\kappa_\gamma$, $\Delta\kappa_Z$, $\lambda_\gamma$ and $\lambda_Z$ multiplying dimension-six operators. In the renormalisable bosonic electroweak model all four vanish. The reason is gauge invariance: the triple vertices are the structure constants of the gauge algebra, and any deviation would require higher-dimension operators suppressed by a cutoff. In an effective-field-theory extension the anomalous couplings could be nonzero, but they would be accompanied by other dimension-six operators and would not be part of the renormalisable theory.

The neutral triple vertices $ZZZ$, $ZZ\gamma$, $Z\gamma\gamma$ and $\gamma\gamma\gamma$ are absent at tree level. In the unbroken basis the non-abelian triple vertex is $\epsilon^{abc}W^a W^b W^c$; all three neutral broken-basis fields are linear combinations of $W^3$ and $B$, and the antisymmetric epsilon with repeated index $3$ vanishes. The abelian $B$ has no self-interaction, and the photon and $Z$ are orthogonal combinations of $W^3$ and $B$. Hence no tree-level neutral triple gauge vertex exists. This is a prediction of the renormalisable gauge structure; the one-loop neutral triple couplings are also absent in this category because there are no charged spin-half or colour loops, though charged $W$ loops could in principle contribute to off-shell or higher-dimensional operators.

## The Electroweak Phase Transition in the Bosonic Plasma

At finite temperature the bosonic electroweak model is a gauge-Higgs plasma. The one-loop finite-temperature effective potential for the modulus $\rho$, defined by $H^\dagger H=\rho^2/2$, has the form

$$
V_T(\rho)=V_0(\rho)+\sum_i \frac{n_i T^4}{2\pi^2}J_B\!\left(\frac{M_i^2(\rho)}{T^2}\right),
$$

where the sum runs over the physical degrees of freedom of the four connections, the Goldstones and the Higgs, and $J_B$ is the bosonic thermal function. In the high-temperature expansion the leading terms are

$$
V_T(\rho)\simeq V_0(\rho)+\frac{T^2}{24}\sum_i n_i M_i^2(\rho)
-\frac{T}{12\pi}\sum_i n_i M_i^3(\rho)+\cdots,
$$

with the cubic term present only for bosonic fields. The field-dependent masses include the gauge masses $M_W(\rho)=g\rho/2$, $M_Z(\rho)=\sqrt{g^2+g_{\mathrm Y}^2}\rho/2$, the Higgs mass and the Goldstone masses; the precise coefficients depend on the normalization of $\rho$ and on the daisy resummation of the longitudinal gauge bosons. In the parent Standard Model the top quark contributes a large negative cubic-like term to the thermal potential; here there is no top quark, so the finite-temperature potential is purely bosonic.

The qualitative behaviour is as follows. At high temperature the thermal mass term is positive and the origin $\rho=0$ is the minimum; the gauge symmetry is restored. As the temperature decreases, the negative zero-temperature mass term competes with the positive thermal mass and a second minimum appears at nonzero $\rho$. The vector-loop cubic term creates a barrier between the origin and the broken minimum, so the transition can be first order at sufficiently small Higgs mass. At the physical Higgs mass the barrier is not strong enough for a strongly first-order transition, and in the full Standard Model the transition is a smooth crossover; in the purely bosonic truncation the nature of the transition is a lattice question, but the one-loop potential shows only a weak barrier at the physical point. The critical temperature is of order $v$, numerically $T_c\sim10^{-17}$ in the corpus's units, set by the same four parameters $g,g_{\mathrm Y},v,m_h$.

The phase transition in this category is therefore a purely bosonic electroweak transition. Above $T_c$ the four connections are massless and the doublet has a positive thermal mass; below $T_c$ the broken phase has the vector and Higgs masses and the vertices described in the earlier articles. There is no fermion contribution to the latent heat, no top-loop correction to the cubic term and no baryon-number or lepton-number asymmetry generated by the transition. The sphaleron exists in the broken phase and contributes to the topology, but with no fermion-number current there is no asymmetry to wash out or generate.

## What These Applications Do Not Include

There is no $W$ or $Z$ decay to fermion pairs, no Higgs decay to fermions, no $t\bar t$ production, no Higgs-strahlung with a fermion final state and no fermion-scattering cross section. There is no flavour-changing process and no CKM or PMNS mixing. The applications are the bosonic diboson scattering, the triple gauge couplings and the gauge-Higgs phase transition. In the parent Standard Model these same bosonic processes exist and are accompanied by fermionic ones; here the bosonic set is the complete set of applications of the model.

## Checks on the Applications

First, diboson scattering is fixed by the gauge quartic vertices, gauge exchanges and Higgs exchange; the high-energy cancellation requires the Higgs and fails without it. Second, the triple gauge couplings are $e$ and $g\cos\theta_W$, with ratio $\cot\theta_W$, and no independent anomalous couplings exist. Third, neutral triple gauge vertices vanish at tree level. Fourth, the finite-temperature effective potential has symmetry restoration at high $T$ and a vector-loop cubic barrier; at the physical $m_h$ the transition is not strongly first order. Fifth, the critical temperature is of order $v$ and is set by the four bosonic parameters. Sixth, all results use only gauge and scalar fields and contain no spin-half or colour contributions. These checks confirm that the three applications are internally consistent predictions of the four-parameter bosonic electroweak model.
""",

"the-force-on-a-trajectory-in-the-bosonic-electroweak-model-the-gauge-field-and-the-scalar-gradient": r"""
## The Scalar Current and the Guidance Equation

The bosonic electroweak model has one complex scalar doublet $H$. Its conserved current is

$$
j^\mu=i\left[H^\dagger D^\mu H-(D^\mu H)^\dagger H\right],
$$

with $D_\mu H=\partial_\mu H+ig\tau_aW^a_\mu H+ig_{\mathrm Y}Y_{\mathrm{hch}}B_\mu H$ and $Y_{\mathrm{hch}}=\tfrac12$. The current is real and gauge invariant; it is the Noether current of the global phase transformation $H\to e^{i\alpha}H$, which is part of the gauge group and is conserved on shell by the scalar equation. The temporal component is the density $\rho=j^0$, and the trajectory four-velocity is defined by

$$
u^\mu=\frac{j^\mu}{\rho},
\qquad
u_\mu u^\mu=1.
$$

The normalization $u_\mu u^\mu=1$ requires $j_\mu j^\mu=\rho^2$, which holds for a positive lumi-like density in the guidance-equation construction; in the scalar model the current is timelike for a positive-frequency solution and vanishes in the vacuum. The trajectory is the integral curve of $u^\mu$; it is not a particle worldline in the sense of a quantized spin-half field, but the guidance-equation kinematic variable associated with the scalar density.

Differentiating $u^\mu$ along the worldline and using the scalar equation

$$
D_\mu D^\mu H+\mu^2H-2\lambda(H^\dagger H)H=0
$$

produces an acceleration with two contributions: the gauge Lorentz force from the connections and the gradient of the effective scalar potential. This is the derivation pattern of the parent guidance-equation article, with the Dirac current replaced by the scalar current and with no spin transport equation because there is no spin density. The scalar is a bosonic collective degree of freedom; its current has no spinor indices and no colour indices.

In the symmetric phase, before the doublet acquires a vacuum expectation value, the scalar field has four real components and the current is the current of a four-component real scalar multiplet. The gauge force acts in the fundamental representation of $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$; the potential force is the gradient of $-\mu^2H^\dagger H+\lambda(H^\dagger H)^2$. In the broken phase, after shifting $H$ to $(0,(v+h)/\sqrt2)^T$, the scalar current includes the Higgs current and the Goldstone currents; the Goldstone directions are pure gauge and their gradients are absorbed by the longitudinal components of $W^\pm$ and $Z$.

## The Gauge Force in the Symmetric and Broken Bases

In the symmetric basis the gauge force on the scalar trajectory is

$$
f^\mu_{\mathrm{gauge}}
=g\,F^{a\mu\nu}J^{a}{}_\nu
+g_{\mathrm Y}\,B^{\mu\nu}J_Y{}_\nu,
$$

where $J^a{}_\nu$ and $J_Y{}_\nu$ are the representation currents of the doublet. In the broken mass basis, where the photon and $Z$ are defined by

$$
A_\mu=\sin\theta_W W^3_\mu+\cos\theta_W B_\mu,
\qquad
Z_\mu=\cos\theta_W W^3_\mu-\sin\theta_W B_\mu,
$$

the neutral force separates into an electromagnetic part with charge $q$ and coupling $e$, and a neutral-current part with coupling $g\cos\theta_W$ (or $g_Z=g/\cos\theta_W$ depending on the conventional normalization of the $Z$ current). The charged force involves $W^\pm$ and changes the charge of the scalar trajectory because the scalar doublet contains both charged and neutral components.

The long-range piece is the photon force. Since $M_A=0$, the electromagnetic interaction has an infinite-range $1/r$ potential between separated charged scalar configurations. The $Z$ and $W$ forces are short range, with Yukawa suppression $e^{-M_Z r}/r$ and $e^{-M_W r}/r$; at distances larger than $1/M_W$ they are negligible. The scalar current couples to the $W$ and $Z$ with strengths fixed by the gauge couplings and the representation; there is no independent magnetic moment or anomalous coupling because the scalar has spin zero and no spin density. There is no Stern–Gerlach term, no spin–field coupling, no Wong precession term and no colour Lorentz force. The Wong precession term in the parent appears for a colored particle carrying a matrix-valued charge that precesses in the gauge field; here there is no colour representation and no matrix-valued charge beyond the fixed representation of the doublet.

The electric charge of the scalar doublet components is $Q=T_3+Y$: $H^+$ has charge $+1$, $H^0$ has charge $0$, and their conjugates have the opposite charges. A trajectory built from the upper component couples to the photon with unit charge; a trajectory built from the lower component is neutral in the broken vacuum. The scalar current in the broken phase is a combination of these components; its electromagnetic coupling is determined by the component composition. The $W^\pm$ coupling connects the two components and is therefore charge-changing, as in the parent electroweak theory.

## The Scalar Gradient and the Effective Potential

The scalar force from the potential is minus the gradient of the effective potential with respect to the scalar field. In the broken phase with $H=(0,(v+h)/\sqrt2)^T$,

$$
V(h)=\frac12m_h^2h^2+\frac{m_h^2}{2v}h^3+\frac{m_h^2}{8v^2}h^4,
$$

so

$$
-\frac{\partial V}{\partial h}
=-m_h^2h-\frac{3m_h^2}{2v}h^2-\frac{m_h^2}{2v^2}h^3.
$$

The linear term is the restoring force of the radial Higgs mode with mass $m_h$; the quadratic and cubic terms are the nonlinear self-interactions. The force vanishes at $h=0$, the vacuum. For a homogeneous scalar condensate the gradient vanishes and the trajectory is force-free in the scalar sector except for the time-dependent damping in a cosmological background; for an inhomogeneous configuration the gradient pushes the field toward the vacuum.

In the symmetric phase the potential is $V(H)=-\mu^2H^\dagger H+\lambda(H^\dagger H)^2$. The gradient is

$$
-\partial^\mu V=-2\left(-\mu^2+2\lambda H^\dagger H\right)H^\dagger\cdots
$$

in the appropriate real-component notation; the origin is unstable for $\mu^2>0$ and the force pushes the field outward toward the vacuum manifold $H^\dagger H=v^2/2$. On the vacuum manifold the potential gradient vanishes; the only force is the gauge force. The Goldstone directions along the vacuum manifold are flat in the potential; in the gauge theory they are eaten by the massive vectors, and their would-be gradient forces become the longitudinal vector interactions.

There is also a gradient term from the scalar kinetic energy in the polar decomposition. Write

$$
H=\frac{\rho}{\sqrt2}U(\xi)\begin{pmatrix}0\\1\end{pmatrix},
$$

where $U(\xi)=\exp(i\xi^a\tau_a)$ is a gauge rotation and $\rho$ is the modulus. The kinetic term becomes

$$
(D_\mu H)^\dagger D^\mu H
=\frac12(\partial_\mu\rho)^2
+\frac{\rho^2}{8}\operatorname{tr}\left[(D_\mu U)U^{-1}\right]^2.
$$

The angular part is the Goldstone kinetic term; in unitary gauge $U=1$ and it vanishes, while the gauge fields acquire masses proportional to $\rho^2$. The physical scalar force is the gradient of the modulus potential; the angular gradients are gauge artefacts absorbed into the longitudinal vector modes. This is the bosonic analogue of the phase-force separation in the parent, without any spin or colour contribution.

## Comparison with the Parent and with the Pure Higgs Case

In the parent electroweak model the trajectory current is the sum of the scalar current and the spin-half currents; the spin-half part carries spin density, a magnetic moment and a Dirac equation. In this category the spin-half currents are deleted, so the only current is the scalar current and the only force is the gauge Lorentz force plus the scalar gradient. The absence of the spin term is not an approximation; there is no spin-half field to supply it. The absence of the colour force is similarly structural: there is no colour connection and no colour index.

In the pure Higgs sector (no gauge fields) the gauge force is absent and only the scalar gradient remains. In the charged Proca case the scalar doublet and Higgs are absent, so the scalar current and scalar gradient are absent and the force on a charge is the Maxwell-Proca Lorentz force. The bosonic electroweak model combines both: the four connections supply the gauge force and the doublet supplies the scalar current and the scalar gradient. This is why the force law has exactly two terms, one gauge and one scalar, with no third term from spin or colour.

## Checks on the Force Law

First, the guidance current is $j^\mu=i[H^\dagger D^\mu H-(D^\mu H)^\dagger H]$ and $u^\mu=j^\mu/\rho$. Second, the gauge force in the broken basis has a long-range photon term for charge, a short-range $Z$ term and a short-range charge-changing $W^\pm$ term, all with couplings fixed by $g,g_{\mathrm Y},\theta_W$. Third, the scalar force is the gradient of the broken potential with linear restoring term $m_h^2h$ and nonlinear terms fixed by $m_h,v$. Fourth, there is no spin force, no Stern–Gerlach term, no Wong precession, no colour force and no flavour-changing force. Fifth, at $h=0$ the scalar force vanishes and the vacuum is force-free in the scalar sector. Sixth, on the vacuum manifold the potential gradient vanishes and only the gauge force remains; the angular Goldstone gradients are gauge artefacts. These checks confirm that the trajectory force has exactly the two bosonic contributions and no hidden spin-half or colour term.
""",

"the-promotion-of-the-bosonic-electroweak-system-the-gauge-fixed-action-the-ghosts-and-the-five-propagators": r"""
## From the Classical Action to the Quantum Generating Functional

Promotion of the classical bosonic electroweak model to a quantum field theory begins with the path integral

$$
Z[J]=\int \mathcal D W\,\mathcal D B\,\mathcal D H\,\mathcal D H^\dagger\,
e^{iS_{\mathrm{BE}}[W,B,H]+i\int J\phi},
$$

where $S_{\mathrm{BE}}$ is the action of the symmetric density. The integral over the four connections is divergent because of the gauge redundancy: configurations related by a local $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ transformation are the same physical configuration and are counted infinitely many times. Gauge fixing selects one representative per orbit; the Faddeev–Popov determinant, represented by Grassmann ghost fields, compensates the Jacobian of the change of variables. The resulting gauge-fixed action is the sum of the classical action, the gauge-fixing term, the ghost term and the source terms.

The gauge-fixing is performed first in the symmetric basis with functions $G^a=\partial\cdot W^a$ and $G^B=\partial\cdot B$, or in the broken basis with separate conditions for $W^\pm$, $Z$ and $A$. In the $R_\xi$ family the gauge-fixing terms are quadratic in the connections and include a parameter $\xi$ (or $\zeta$) that interpolates between Feynman–'t Hooft, Landau and unitary gauges. In the broken basis the gauge-fixing terms for the massive vectors contain the Goldstone fields, so that the mixed propagator between the longitudinal vector and the Goldstone cancels and the quadratic action is diagonal. The gauge parameter is unphysical; physical amplitudes are independent of it by the Slavnov–Taylor identity.

The ghost fields are Grassmann-valued Lorentz scalars in the adjoint representation of the gauge group. For the four connections there are four ghost pairs: two charged ghosts $c^\pm,\bar c^\pm$ from the $W^\pm$ gauge fixing, one neutral ghost $c^Z,\bar c^Z$ from the $Z$ gauge fixing, and one photon ghost $c^A,\bar c^A$ from the photon gauge fixing. The photon ghost is massless and decouples from the physical $S$-matrix because the unbroken $\mathrm{U}(1)_{\mathrm{em}}$ is abelian; the massive ghosts have masses $\xi M_W^2$ and $\xi M_Z^2$. There are no spin-half ghosts, no Yukawa ghosts and no colour ghosts.

## Mode Expansion and the Five Propagator Types

After symmetry breaking the free fields are expanded in plane waves with the appropriate polarisation vectors. The massive vectors $W^\pm$ and $Z$ have three polarisations each, the photon has two transverse polarisations, and the Higgs has one real scalar mode. The Goldstone fields $G^\pm,G^0$ are kept in a general $R_\xi$ gauge and have masses $\xi M_W^2$ and $\xi M_Z^2$; they are unphysical because they are the would-be Nambu–Goldstone modes of the broken gauge symmetry. The total number of physical polarisations is $3+3+3+2+1=12$, matching the symmetric-phase count.

The quadratic action in the broken basis gives five propagator types. Writing $\Pi=-p^2=-p_0^2+\mathbf p^2$ for the positive momentum invariant and the projectors

$$
P_{ij}=\delta_{ij}+\frac{p_ip_j}{\Pi},
\qquad
L_{ij}=-\frac{p_ip_j}{\Pi},
$$

the propagator for a massive vector of mass $M$ is

$$
D_{ij}(p)=\frac{P_{ij}}{\Pi-M^2}+\frac{\zeta L_{ij}}{\Pi-\zeta M^2}
$$

in the spatial-components notation; the covariant form is

$$
D_{\mu\nu}(p)=\frac{-i}{p^2-M^2+i\varepsilon}
\left(g_{\mu\nu}-\frac{p_\mu p_\nu}{p^2}\right)
+\frac{-i}{p^2-\zeta M^2+i\varepsilon}
\frac{p_\mu p_\nu}{p^2}\left(1-\zeta\right)
$$

up to conventions. The first term has the physical pole at $p^2=M^2$; the second term has the gauge-dependent pole at $p^2=\zeta M^2$. At $\zeta=1$ the propagator is diagonal in Lorentz indices with denominator $p^2-M^2$; at $\zeta=0$ it is transverse; at $\zeta\to\infty$ it reduces to the Proca form $(-i)(g_{\mu\nu}-p_\mu p_\nu/M^2)/(p^2-M^2)$.

The photon propagator is the $\zeta_A$ family

$$
D^{AA}_{\mu\nu}(p)=\frac{-i}{p^2+i\varepsilon}
\left(g_{\mu\nu}-(1-\zeta_A)\frac{p_\mu p_\nu}{p^2}\right),
$$

with the physical pole at $p^2=0$ and the gauge-dependent longitudinal part. The Goldstone propagator is $i/(p^2-\zeta M^2+i\varepsilon)$ for the charged and neutral Goldstones; the ghost propagator is $i/(p^2-\zeta M^2+i\varepsilon)$ with the opposite sign for Grassmann loops; the Higgs propagator is $i/(p^2-m_h^2+i\varepsilon)$. These are the five types: massive vector, photon, Goldstone, ghost and physical scalar. The massive vector type is realised by $W^+,W^-,Z$; the Goldstone type by $G^\pm,G^0$; the ghost type by the four ghost pairs; the photon type by $A$; the scalar type by $h$.

## Gauge Fixing, BRST and Independence of the Gauge Parameter

The gauge-fixed action is invariant under BRST transformations, which replace the gauge parameters by Grassmann ghost fields. The BRST charge $Q_{\mathrm{BRST}}$ is nilpotent, $Q_{\mathrm{BRST}}^2=0$, and acts on the gauge fields as a gauge transformation with parameter $\epsilon c$, on the ghost fields as the adjoint action plus the gauge-fixing term, and on the antighosts as the gauge-fixing function. The physical Hilbert space is the cohomology of $Q_{\mathrm{BRST}}$ at ghost number zero; the ghosts and the unphysical longitudinal and temporal polarisations are not in the cohomology. The Slavnov–Taylor identities are the Ward identities associated with the BRST symmetry; they imply that physical $S$-matrix elements are independent of the gauge parameters $\xi_W,\xi_Z,\xi_A$ and of the choice of gauge.

The four ghost pairs are associated with the four gauge-fixing conditions. In the symmetric basis the ghost fields are in the adjoint of $\mathrm{SU}(2)_L$ for the three $W^a$ and a singlet for $B$; after the neutral rotation they mix in the same way as the gauge fields, giving the charged, neutral and photon ghost pairs. The ghost–ghost–gauge vertices and the ghost–Goldstone vertices are part of the gauge-fixing sector and are required for the cancellation of gauge-dependent terms in loops. The photon ghost has no interaction with the photon because $\mathrm{U}(1)_{\mathrm{em}}$ is abelian; it is a free massless Grassmann field and decouples from physical amplitudes. The massive ghosts have interactions with the massive vectors and with the Goldstones; their masses are $\xi M_W^2$ and $\xi M_Z^2$ in the $R_\xi$ gauge.

The gauge-fixing terms for the massive vectors contain the Goldstone fields. In the broken basis a convenient choice is

$$
\mathcal L_{\mathrm{gf}}
=-\frac{1}{2\xi_W}\left|\partial^\mu W^\pm_\mu-\xi_W M_W G^\pm\right|^2
-\frac{1}{2\xi_Z}\left(\partial^\mu Z_\mu-\xi_Z M_Z G^0\right)^2
-\frac{1}{2\xi_A}(\partial^\mu A_\mu)^2.
$$

The cross terms between $\partial\cdot W$ and $G$ cancel the mixed kinetic term between the longitudinal vector and the Goldstone in the quadratic action. The Goldstone masses become $\xi_W M_W^2$ and $\xi_Z M_Z^2$, and the vector propagators have the second pole at the same values. In the unitary gauge $\xi\to\infty$ the Goldstones and ghosts decouple and the vector propagator becomes the Proca form; in the Feynman–'t Hooft gauge $\xi=1$ the propagators are diagonal and the Goldstone masses equal the vector masses.

## What Is Absent and What the Promotion Does Not Add

There is no spin-half propagator, no spinor mode expansion, no fermion ghost and no Yukawa ghost. There is no colour ghost, no colour gauge-fixing term and no colour BRST quartet. The only ghosts are the four electroweak pairs from the gauge fixing of the four connections; the only gauge parameters are the electroweak $\xi_W,\xi_Z,\xi_A$ (often collected into one parameter $\zeta$ in the symmetric $R_\xi$ family). The promotion does not add new physical particles: the spectrum is still $W^\pm,Z,A,h$, with twelve physical polarisations. The ghosts and Goldstones are unphysical and cancel in the cohomology.

The promotion also does not add a theta term, a fermion mass or a colour interaction. The gauge-fixing and ghost sector is a technical necessity of the path integral, not a new sector of the classical model. In the parent Standard Model the promotion includes the same electroweak gauge-fixing and ghosts plus the QCD gauge-fixing and ghosts, the spin-half mode expansions and the Yukawa ghost vertices; here only the electroweak bosonic part is retained.

## Checks on the Promotion

First, the mode expansion has four connections and one doublet, with twelve physical polarisations and no spin-half modes. Second, there are five propagator types: massive vector, photon, Goldstone, ghost and physical scalar. Third, there are four ghost pairs: two charged, one neutral and one photon; the photon ghost is massless and decouples. Fourth, the Goldstone and massive ghost masses are $\xi M_W^2$ and $\xi M_Z^2$; the physical pole at $p^2=M^2$ is independent of $\xi$. Fifth, the BRST charge is nilpotent and the physical cohomology contains the twelve physical states. Sixth, the three limits $\xi=1$, $\xi=0$ and $\xi\to\infty$ reproduce the Feynman–'t Hooft, Landau and unitary forms. Seventh, there is no colour ghost, no spin-half propagator and no Yukawa ghost. These checks verify that the promoted theory is the standard gauge-fixed electroweak bosonic sector, with the spin-half and colour sectors absent.
"""
}

SIMP = {
"the-sphaleron-in-the-bosonic-electroweak-model-the-barrier-without-fermions": r"""
The sphaleron is the lowest static finite-energy saddle of the $\mathrm{SU}(2)_L$ Yang–Mills–Higgs energy functional between vacua whose Chern–Simons numbers differ by one, with $\pi_3(\mathrm{SU}(2))=Z$. The spherical ansatz uses radial functions $\xi(r)$ and $h(r)$ with $W^a_i=(1-\cos\xi)\epsilon_{aij}x_j/(g r^2)$, $W^a_0=0$ and $H=(v/\sqrt2)h\,i\tau_a\hat x_a(0,1)^T$ (with $\tau_a$ the Pauli matrices), $h(0)=0$, $h(\infty)=1$, $\xi(0)=\pi$, $\xi(\infty)=0$. Its energy is $E_{\mathrm{sph}}=(4\pi v/g)B(\lambda/g^2)$ with $B\approx1.52$ as $\lambda\to0$ and $B\approx1.9$ at the physical couplings, numerically $E_{\mathrm{sph}}\approx2.938\times10^{-16}$ in the corpus's units. The fluctuation spectrum has one negative mode, translational and $\mathrm{U}(1)_{\mathrm{em}}$ zero modes, and positive modes; no spin-half fluctuation exists. The sphaleron changes $N_{\mathrm{CS}}$ by one and the thermal rate is suppressed as $e^{-E_{\mathrm{sph}}/T}$ below the barrier. It changes no fermion number because the model has no spin-half field, no baryon-number current and no lepton-number current; the anomaly equation belongs to the parent with chiral fermions and is absent here. The model is $CP$ conserving with one doublet and real parameters.
""",
"the-applications-of-the-bosonic-electroweak-model-diboson-scattering-triple-gauge-couplings-and-the-electroweak-phase-transition": r"""
Diboson scattering amplitudes are built from the four gauge quartic vertices, the two triple gauge vertices and the $hVV$ Higgs couplings. At high energy the individual longitudinal amplitudes grow as $E^4$ and $E^2$, but gauge invariance relates the contact, gauge-exchange and Higgs-exchange terms so that the growing pieces cancel and the residual is at most constant; without the Higgs exchange the amplitude grows as $E^2/v^2$ and violates unitarity around $\sqrt{s}\sim4\pi v$. The same cancellations hold for $WZ$, $ZZ$, $W^+W^-\to ZZ$ and the mixed channels, with no fermion-loop or colour-loop contributions. The triple gauge couplings are $g_{\gamma WW}=e=g\sin\theta_W$ and $g_{ZWW}=g\cos\theta_W$, with ratio $\cot\theta_W$ and $g_{ZWW}/g_{\gamma WW}=\cot\theta_W$; the neutral triple vertices $ZZZ$, $ZZ\gamma$, $Z\gamma\gamma$ and $\gamma\gamma\gamma$ vanish at tree level. All anomalous triple-coupling parameters vanish in the renormalisable model. At finite temperature the bosonic gauge-Higgs plasma has one-loop effective potential with a vector-loop cubic term; the symmetry is restored at high $T$, $T_c\sim v$, and at the physical $m_h$ the transition is not strongly first order (a crossover in the full Standard Model). There is no top loop, no fermionic decay and no baryon-asymmetry generation. All three applications use only the four parameters $g,g_{\mathrm Y},v,m_h$ or $(e,\theta_W,v,m_h)$.
""",
"the-force-on-a-trajectory-in-the-bosonic-electroweak-model-the-gauge-field-and-the-scalar-gradient": r"""
The scalar doublet current is $j^\mu=i[H^\dagger D^\mu H-(D^\mu H)^\dagger H]$, with density $\rho=j^0$ and trajectory velocity $u^\mu=j^\mu/\rho$, $u_\mu u^\mu=1$. Differentiating along the worldline using $D_\mu D^\mu H+\mu^2H-2\lambda(H^\dagger H)H=0$ gives an acceleration with exactly two parts: the gauge Lorentz force and the scalar gradient. In the broken basis the gauge force has a long-range photon term for charge $q$, a short-range $Z$ term with strength set by $g\cos\theta_W$ and $g/\cos\theta_W$ according to normalization, and a short-range charge-changing $W^\pm$ term; the vector masses suppress the short-range pieces as $e^{-Mr}/r$. The scalar force is $-\partial V/\partial h=-m_h^2h-3m_h^2h^2/(2v)-m_h^2h^3/(2v^2)$, the restoring force of the radial Higgs mode with range $1/m_h$, vanishing at the vacuum $h=0$. In the symmetric phase the gradient pushes the field toward $H^\dagger H=v^2/2$; on the vacuum manifold the potential gradient vanishes and only the gauge force remains, while the Goldstone angular gradients are gauge artefacts absorbed by the massive vectors. There is no spin force, no Stern–Gerlach term, no Wong precession, no colour force and no flavour-changing force.
""",
"the-promotion-of-the-bosonic-electroweak-system-the-gauge-fixed-action-the-ghosts-and-the-five-propagators": r"""
Promotion to a quantum theory uses the path integral over the four connections and one scalar doublet, with gauge fixing for the gauge redundancy and Faddeev–Popov Grassmann ghosts for the four connections. The $R_\xi$ gauge-fixing terms are $-\frac{1}{2\xi_W}|\partial^\mu W^\pm_\mu-\xi_W M_W G^\pm|^2$, $-\frac{1}{2\xi_Z}(\partial^\mu Z_\mu-\xi_Z M_Z G^0)^2$ and $-\frac{1}{2\xi_A}(\partial^\mu A_\mu)^2$, which cancel the mixed Goldstone–longitudinal kinetic terms and give Goldstone and ghost masses $\xi M_W^2$ and $\xi M_Z^2$. The five propagator types are massive vector ($W^\pm,Z$), photon, Goldstone, ghost and physical scalar ($h$); the physical pole at $p^2=M^2$ is independent of $\xi$ by the Slavnov–Taylor identity. There are four ghost pairs: two charged, one neutral and one massless photon ghost that decouples because $\mathrm{U}(1)_{\mathrm{em}}$ is abelian. The BRST charge is nilpotent and the physical Hilbert space is the ghost-number-zero cohomology of $Q_{\mathrm{BRST}}$, containing $3+3+3+2+1=12$ physical polarisations. The three limits $\xi=1$, $\xi=0$ and $\xi\to\infty$ give Feynman–'t Hooft, Landau and unitary gauges; the unitary vector propagator is the Proca form with $g_{\mu\nu}-p_\mu p_\nu/M^2$. There is no spin-half propagator, no Yukawa ghost and no colour ghost.
"""
}

# Fix sphaleron ansatz normalization and h profile wording
p = Path("articles_physics/the-sphaleron-in-the-bosonic-electroweak-model-the-barrier-without-fermions.md")
t = p.read_text()
t = t.replace(r"H=\frac{v}{\sqrt2}\frac{h(r)}{\sqrt2}\,i\tau_a\frac{x_a}{r}\begin{pmatrix}0\\1\end{pmatrix}",
              r"H=\frac{v}{\sqrt2}\,h(r)\,i\tau_a\frac{x_a}{r}\begin{pmatrix}0\\1\end{pmatrix}")
t = t.replace(r"with $h$ vanishing at $r=0$ and approaching $v/\sqrt2$ at infinity in the broken-phase normalization.",
              r"with $h(r)\to1$ at spatial infinity and $h(0)=0$, so that $H^\dagger H\to v^2/2$ at infinity and the scalar field vanishes at the origin.")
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
print("batch4 done")
