# __The Aharonov–Casher Effect in Biquaternionic Form (simplified)__

**Charge convention.** Charges are dimensionless Original Planck charges with $\epsilon_0=1$; the elementary charge magnitude is $e^{2}=\alpha_u=1/861.023$, the Coulomb potential is $e/r$, the force is $e_1e_2/r^2$, and the electron carries $-e$. The charge/coupling letter $q$ is signed as stated on the page: $q=Qe$ where the page uses the electric-charge sign, and $q=-Qe$ where it uses the opposite coupling sign.

----> <a href="../articles_physics/the-aharonov-casher-effect-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** A magnetic dipole encircling an electric field acquires the geometric phase $\theta_{\mathrm{pha},AC}=2\pi\oint(\vec E\times\vec\mu)\cdot d\vec r$, which is the holonomy of a $\mathbb B_\Psi$-valued connection $\mathcal A_{AC}=\frac{\gamma}{2}(\vec E\times i\mathbf e)\cdot d\vec r$ — an $\mathrm{SU}(2)$ connection for spin-$\frac12$ — and it is the electric–magnetic dual of the Aharonov–Bohm phase, with charge dual to flux and the magnetic dipole dual to the electric field.

**Symbols:** $\vec\mu=\gamma\vec S$ the magnetic dipole moment; $\gamma$ the gyromagnetic ratio; $\vec E,\vec B$ the fields; $\vec v$ the velocity; $\mathbf e$ the vector of quaternion units with $\tilde S_{\Psi,k}=\frac{1}{4\pi}i\vec e_k$; $\mathcal A_{AC}$ the AC connection; $\theta_{\mathrm{pha},AC}$ the AC phase; $\varrho_{\mathrm{chg}}$ the line charge density; $R$ the circle radius; $\Omega_{\mathrm{sgn}}$ the oriented solid angle; $\mathcal P$ path ordering; $\operatorname{Sc}$ the scalar part.

## The Load-Bearing Ideas

### 1. The phase comes from the rest-frame field, through the action

In its rest frame a moving dipole sees $\vec B_2=\vec B-\vec v\times\vec E$ (the low-velocity boost; the electric field acquires $\vec E_2=\vec E+\vec v\times\vec B$, which does not couple to a magnetic dipole at this order), and the extra coupling is $1\vec\mu\cdot(\vec v\times\vec E)=1(\vec E\times\vec\mu)\cdot\vec v$ by the cyclic invariance of the triple product. This is a term linear in velocity, of the same kind as the minimal coupling $\varrho\vec A\cdot\vec v$ of a charge, so it enters the Lagrangian as $L_{AC}=1(\vec E\times\vec\mu)\cdot\vec v$ and the action fixes the phase $\delta\theta_{\mathrm{pha}}=2\pi\int L_{AC}dr'_t=2\pi\int_{\mathcal C}(\vec E\times\vec\mu)\cdot d\vec r$, using $\vec v\,dr'_t=d\vec r$. For a closed path this is the AC phase, with the sign convention that gives the Aharonov–Bohm phase $+2\pi\varrho\oint\vec A\cdot d\vec r$; it depends on the path and the field, not on the speed.

### 2. For spin-$\frac12$ the connection is an $\mathrm{SU}(2)$ connection

With $\vec\mu=\gamma\vec S=\frac{\gamma}{4\pi}i\mathbf e$ the connection becomes $\mathcal A_{AC}=\frac{\gamma}{2}(\vec E\times i\mathbf e)\cdot d\vec r$, a one-form with values in the Hermitian subspace $\mathbb B_\Psi$ (the components $i\vec e_k$ are Hermitian). Its integral is the generator of a rotor, and the phase for a given state is the expectation $\theta_{\mathrm{pha},AC}=\langle\frac{\gamma}{2}\oint(\vec E\times i\mathbf e)\cdot d\vec r\rangle$ read through the Hermitian form $\langle\tilde\varpi_\Psi,\mathcal A_{AC}\rangle_*=\operatorname{Sc}(\tilde\varpi_\Psi\mathcal A_{AC}^{*})$, i.e. $2\operatorname{Sc}(\tilde\varpi_\Psi\mathcal A_{AC}^{*})$ at normalisation. For a superposition the transport is the path-ordered $\tilde U=\mathcal P\exp(\frac{i\gamma}{2}\oint\vec E\times i\mathbf e\cdot d\vec r)$; the factor $i$ makes the exponent anti-Hermitian, so it is $i\mathcal A_{AC}$ that generates a $*$-unitary transport, and the holonomy is a genuine $\mathrm{SU}(2)$ rotor. In the adiabatic limit this reduces to the Berry phase $-\frac12\Omega_{\mathrm{sgn}}$, one half the oriented solid angle of the effective field's loop, but the AC form is the more primitive one since it needs no adiabaticity.

### 3. Why the closed integral does not vanish: three mechanisms

A curl-free field might suggest a vanishing loop integral, but three things prevent it: (1) the moment is an operator, so its components need not commute and the integral is path-ordered rather than a number — the non-abelian content; (2) the integrand is not curl-free, since $\vec\nabla_\Phi\times(\vec E\times\vec\mu)=(\vec\mu\cdot\vec\nabla_\Phi)\vec E$, so the loop measures the gradient of the field along the moment — not topological, and present for any field configuration along the path; (3) the path may enclose a charge, so that no smooth surface spans it, Stokes' theorem does not apply, and the charge contributes a term depending only on the enclosed charge. In the line-charge geometry the three separate cleanly: the field is radial and axial-independent, so the second contribution vanishes for an axial moment, the moment is conserved so the first does not act, and the third gives the whole effect.

### 4. Duality: AB, AC, and the HMW triangle

The AB phase is $2\pi\varrho\oint\vec A\cdot d\vec r=2\pi\varrho\Xi_B$ (enclosed flux $\Xi_B$) with a $\mathrm{U}(1)$ connection; the AC phase is the dipole's counterpart with an $\mathrm{SU}(2)$ connection; the He–McKellar–Wilkens phase $2\pi\oint(\vec B\times\vec d)\cdot d\vec r$ is the further dual for an electric dipole $\vec d$ in a magnetic field, coupling to the motional field $\vec v\times\vec B$.

| | Aharonov–Bohm | Aharonov–Casher |
| --- | --- | --- |
| Source | magnetic flux $\Xi_B$ | electric field $\vec E$ |
| Coupling | electric charge $\varrho$ | magnetic dipole $\vec\mu$ |
| Connection | $2\pi\varrho\vec A\cdot d\vec r$ | $2\pi(\vec E\times\vec\mu)\cdot d\vec r$ |
| Structure group | $\mathrm{U}(1)$ | $\mathrm{SU}(2)$ for spin-$\frac12$ |
| Observability | interference of charged beams | interference of neutral dipoles |

Both phases are geometric: neither depends on traversal speed, and both are defined modulo $2\pi$; the AC connection is non-abelian for a genuine spin-$\frac12$ because its components do not commute when the effective field direction varies along the path. The three effects form the electric–magnetic dual triangle, all integrals of connections in the framework.

### 5. A line charge gives a closed form, independent of radius

For a line charge of density $\varrho_{\mathrm{chg}}$ along $\vec u_z$ the field is $\vec E=\frac{\varrho_{\mathrm{chg}}}{2\pi r}\vec u_r$; a dipole $\vec\mu=\mu_z\vec u_z$ circling once at radius $R$ has $(\vec E\times\vec\mu)\cdot d\vec r=-E\mu_zR\,d\theta_{\mathrm{azm}}$, so $\theta_{\mathrm{pha},AC}=-2\pi\cdot2\pi RE\mu_z=-2\pi\varrho_{\mathrm{chg}}\mu_z$ — depending on the enclosed line charge and the axial moment, not on $R$ or the speed, and reversed by reversing the traversal. Magnitudes, with $\frac{1}{2\pi}=\frac{1}{2\pi}$ in the Planck units: a neutron ($\mu_n\approx1.913\mu_N\approx1.6925\times10^{17}$) on a $2.468\times10^{33}$ path with $E=3.884\times10^{-55}$ gives $\approx1.02\times10^{-3}\,\mathrm{rad}$; an electron ($\mu_e\approx1.6246\times10^{20}$) gives $\approx0.98\,\mathrm{rad}$; and a line charge of $8.618\times10^{-26}$ with the neutron moment gives $\approx1.15\times10^{-6}\,\mathrm{rad}$. The phase is not an overall phase but spin-dependent: an arm that reverses the spin doubles it, $\delta\theta_{\mathrm{pha},\uparrow\downarrow}=2\theta_{\mathrm{pha},AC}$, so the neutron's $\approx1.0\times10^{-3}\,\mathrm{rad}$ is a fringe shift of $\approx1.6\times10^{-4}$ of a period and the spin-flip difference $\approx3.2\times10^{-4}$. The neutron experiment of Cimmino and collaborators, and the atom interferometry of Sangster and collaborators, observed it; reversal of travel, of the enclosed charge, or of the spin reverses the phase, while changing the speed does not — the geometric character. Not claimed: the effect is standard and reproduced exactly; the reformulation adds no deviation.

## Five-Sentence Summary

1. The rest-frame field $\vec B-\vec v\times\vec E$ gives a velocity-linear action term and hence the AC phase.
2. For spin-$\frac12$ that phase is the holonomy of a $\mathbb B_\Psi$-valued $\mathrm{SU}(2)$ connection whose transport is a path-ordered rotor.
3. The closed integral survives through operator ordering, the non-zero curl $(\vec\mu\cdot\vec\nabla_\Phi)\vec E$, and enclosure of charge.
4. It is the dual of Aharonov–Bohm, and of He–McKellar–Wilkens for an electric dipole, forming a dual triangle.
5. A line charge gives $-2\pi\varrho_{\mathrm{chg}}\mu_z$ independent of radius, measured by neutron and atom interferometry.

## One-Sentence Version

The Aharonov–Casher phase is the $\mathrm{SU}(2)$ holonomy of a spin connection built from the rest-frame field, dual to Aharonov–Bohm and measurable as a spin-dependent fringe shift.

## What This Simplification Omits

- The introduction's advance list; the Lagrangian route detail; the spin-orbit/Rashba paragraph; the open questions; the notation table and further reading.

Kept: the claim; the symbol list; the rest-frame derivation; the spin-$\frac12$ connection and non-abelian transport; the three mechanisms; the duality table; the line-charge closed form with magnitudes, doubling and reversal tests.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra; the law above names none. It is one axis $\vec u_{\mathrm r}$ with one ordered completion, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ give the operator array in which the statements are read; the mass is the off-diagonal entry coupling the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ are a basis: squares zero, mixed products the two projectors, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=e_t$ their sum. They give the ideals, the $2+2$, the spinor plane and the creation/annihilation pair. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
