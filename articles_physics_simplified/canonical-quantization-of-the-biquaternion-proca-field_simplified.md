# __Canonical Quantization of the Biquaternion Proca Field (simplified)__

----> <a href="../articles_physics/canonical-quantization-of-the-biquaternion-proca-field.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The massive vector field's two constraints are second class — their Poisson bracket is $-\mu^{2}\delta^{(3)}$ and the constraint matrix has determinant $\mu^{4}\neq0$ — and that single structural difference from Maxwell is what gives the Proca field three field degrees of freedom, three positive-norm polarizations with no timelike ghost, and a propagator whose residue is the sum over the three physical polarizations.

**Symbols:** $\tilde A_\Phi\in\mathbb B_\Phi$ the potential, $F_{\imath\jmath}$ the field strength with $\tilde F=(\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi$; $\mu$ the mass parameter, $\nu_m$ the mass frequency; $\pi_\imath$ the conjugate momenta, $\pi_0$ the temporal one, $\vec\pi=-i\vec E$ with $\vec E$ the electric and $\vec B$ the magnetic field, $A_0$ the temporal potential; $\xi_1,\xi_2$ the constraints, $\mathcal K_{\mathrm{con}}$ the constraint matrix, $\{\cdot,\cdot\}$ the Poisson bracket, $\approx$ weak equality; $N=p^{2}$ the momentum invariant; $a_{\mathrm{fop},r},a^{\dagger}_{\mathrm{fop},r}$ the annihilation and creation operators for polarization $r$, $|0\rangle$ the vacuum, $\omega_{\vec p}$ the frequency, $A_{\nu_\Phi}^{2}=\frac{c}{2\omega_{\vec p}}$ the mode amplitude squared, $h$ the action quantum, $c$ the speed of light; $D_{\imath\jmath}$ the propagator, $\epsilon$ the Feynman prescription; $S=\operatorname{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi)$, $\Gamma$ the gauge function.

## The Load-Bearing Ideas

### 1. The momenta are Maxwell's; the mass term carries no time derivative

The conjugate momenta come from the derivative terms alone, $\pi_\imath=\partial\mathcal L/\partial(\partial A_\imath/\partial R_t)=-F_{t\imath}$, so $\pi_0=0$ and $\vec\pi=-i\vec E$; the vanishing of $\pi_0$ is the primary constraint $\pi_0\approx0$, unchanged by the mass term because the mass term contains no time derivative. The Legendre transform, with $A_0$ retained as a coordinate, gives $H=\int\mathrm{d}^{3}r[\frac12(\vec E^{2}+\vec B^{2})+\frac12\mu^{2}(\vec A^{2}-A_0^{2})-A_0\sum_\imath\partial\pi_\imath/\partial R_\imath]$, in which $A_0$ appears linearly as a Lagrange multiplier and quadratically through the mass. Consistency of the primary constraint with the evolution requires $\sum_\imath\partial\pi_\imath/\partial R_\imath+\mu^{2}A_0\approx0$ — Gauss's law deformed by the mass term, which at $\mu=0$ reduces to the Maxwell companion's secondary constraint but here depends on the field itself.

### 2. The constraints are second class, and that is the whole difference

The two constraints $\xi_1=\pi_0$ and $\xi_2=\sum_\imath\partial\pi_\imath/\partial R_\imath+\mu^{2}A_0$ have $\{\xi_1,\xi_2\}=-\mu^{2}\delta^{(3)}\neq0$, so the constraint matrix is $\mathcal K_{\mathrm{con}}$ with entries $0,-\mu^{2},\mu^{2},0$ and $\det\mathcal K_{\mathrm{con}}=\mu^{4}\neq0$: the pair is second class. A second-class pair removes two phase-space dimensions, giving $\frac12(8-2)=3$ field degrees of freedom against the massless $\frac12(8-2\times2)=2$. The second-class system no longer generates a local transformation, and the constraint must be solved rather than used to fix a representative: the Dirac procedure imposes $\pi_{\mathrm{fop},0}=0$ and $A_0=-\mu^{-2}\sum_\imath\partial\pi_{\mathrm{fop},\imath}/\partial R_\imath$ strongly and quantizes with the Dirac bracket.

| | massive ($\mu\neq0$) | massless ($\mu=0$) |
| --- | --- | --- |
| constraint class | second class, $\det\mathcal K_{\mathrm{con}}=\mu^{4}$ | first class |
| field degrees of freedom | $\frac12(8-2)=3$ | $\frac12(8-2\times2)=2$ |
| polarizations in the expansion | three, all of positive norm | two transverse, covariance forced a negative-norm timelike mode |
| local symmetry | none generated; constraint solved | present; the Lorenz condition is a choice of representative |

### 3. The mode expansion has three positive-norm polarizations

The field operator is expanded in the three positive-norm polarizations, $A_\imath(x)=\int\frac{\mathrm{d}^{3}p}{h^{3}}A_{\nu_\Phi}\sum_{r=1}^{3}[\varepsilon_{r\imath}(\vec p)a_{\mathrm{fop},r}(\vec p)\exp(-i\theta_{\mathrm{pwp}})+\varepsilon^{*}_{r\imath}(\vec p)a^{\dagger}_{\mathrm{fop},r}(\vec p)\exp(+i\theta_{\mathrm{pwp}})]$, with $A_{\nu_\Phi}^{2}=\frac{c}{2\omega_{\vec p}}$ named through its square because a root of a frequency is a half power of the base units. The algebra is $[a_{\mathrm{fop},r}(\vec p),a^{\dagger}_{\mathrm{fop},s}(\vec p^{\,\prime})]=\delta_{rs}h^{3}\delta^{(3)}(\vec p-\vec p^{\,\prime})$ and $[a_{\mathrm{fop},r},a_{\mathrm{fop},s}]=0$, with all three polarizations of positive norm — the sharpest contrast with the massless case, where covariance forced a fourth timelike polarization of negative norm. The vacuum $|0\rangle$ is annihilated by every $a_{\mathrm{fop},r}(\vec p)$, and the one-particle states $|\vec p,r\rangle=a^{\dagger}_{\mathrm{fop},r}(\vec p)|0\rangle$ carry three polarizations at each momentum with positive scalar product for all three.

### 4. The Hamiltonian and the vacuum energy

Substituting the expansion and normal ordering gives $:H:=\int\frac{\mathrm{d}^{3}p}{h^{3}}\omega_{\vec p}\sum_{r=1}^{3}a^{\dagger}_{\mathrm{fop},r}(\vec p)a_{\mathrm{fop},r}(\vec p)$, the energy of a state being the sum of $\omega_{\vec p}$ over its quanta. The un-normal-ordered constant is the zero-point energy $E_0=\frac12\int\frac{\mathrm{d}^{3}p}{h^{3}}\omega_{\vec p}\sum_{r=1}^{3}1=\frac32\int\frac{\mathrm{d}^{3}p}{h^{3}}\omega_{\vec p}$ — three half-quanta per mode, one per polarization — quartically divergent and the same kind of object as the scalar field's, with the factor three counting the polarizations.

### 5. The propagator's residue is the sum over the three polarizations

The two-point function is the inverse of the momentum-space kinetic operator, $D_{\jmath\sigma}(p)=-\frac{\delta_{\jmath\sigma}+p_\jmath p_\sigma/\mu^{2}}{N+\mu^{2}}$, checked by direct inversion off the mass shell: the residual of $\mathcal A_{\mathrm{op}}D-I$ was $2\times10^{-16}$ at two independent off-shell momenta. The Feynman propagator is $D_{\imath\jmath}(p)=\frac{i(\delta_{\imath\jmath}+p_\imath p_\jmath/\mu^{2})}{-(N+\mu^{2})+i\epsilon}$, and the numerator is exactly the polarization projector of the plane-wave section: the residue at the pole is the sum over the three physical polarizations. The massless limit of the numerator is singular, as it must be — $\delta_{\imath\jmath}+p_\imath p_\jmath/\mu^{2}$ diverges as $\mu\to0$ for generic momenta — and the Proca propagator has no smooth massless limit.

### 6. The massless limit is a change of constraint class

As $\mu\to0$ the bracket $-\mu^{2}\delta^{(3)}$ vanishes, the constraints become first class, and the local transformation $\tilde A_\Phi\mapsto\tilde A_\Phi-\tilde\nabla_\Phi\Gamma$ with $S\mapsto S-\Box_\Phi\Gamma$ appears; the Lorenz condition, which for $\mu\neq0$ was a consequence of the equation, becomes for $\mu=0$ a choice of representative. The longitudinal polarization makes the point concretely: at $\mu\neq0$ its norm is positive and it is physical, its creation operator appearing in the mode expansion with no counterpart in the massless theory. What the algebra supplies is the material sector as the value space, the field strength with vanishing scalar part and its invariants, the d'Alembertian and the divergence; what is interpretation rather than derivation is the reading of the three polarizations as the three states of a spin-one particle and of the massless limit as the appearance of a local symmetry; and what is not supplied at all is a derivation of the mass term or of the value of $\mu$.

## Five-Sentence Summary

1. The mass term has no time derivative, so the momenta and the primary constraint $\pi_0\approx0$ are Maxwell's, but consistency deforms Gauss's law into $\sum_\imath\partial\pi_\imath/\partial R_\imath+\mu^{2}A_0\approx0$.
2. The two constraints are second class with determinant $\mu^{4}$, which removes two phase-space dimensions and leaves three field degrees of freedom against the massless two.
3. The mode expansion therefore carries three positive-norm polarizations and a commutator $\delta_{rs}h^{3}\delta^{(3)}$, with no negative-norm timelike mode.
4. The normal-ordered Hamiltonian counts $\omega_{\vec p}$ per quantum and the zero-point energy is $\frac32\int\omega_{\vec p}$, quartically divergent with the factor three counting polarizations.
5. The propagator, verified by inversion to $2\times10^{-16}$, has the polarization projector as its residue and no smooth massless limit, where the constraint class changes and the longitudinal polarization leaves the physical spectrum.

## One-Sentence Version

Because the mass term supplies no time derivative but does enter Gauss's law, the Proca constraints are second class, and that one fact yields three degrees of freedom, three positive-norm polarizations, a polarization-projector residue, and a massless limit that changes the constraint class rather than passing smoothly.

## What This Simplification Omits

- The plane-wave polarization construction, the Dirac-bracket algebra, the series conventions, the open questions, and the notation table.

Kept: the claim; the symbol list; the momenta and primary constraint with the deformed Gauss law and the Hamiltonian; the second-class derivation with the determinant and the degree count plus the four-row comparison table; the mode expansion with the commutators and positive norms; the Hamiltonian with the zero-point value; the propagator with its $2\times10^{-16}$ check and singular limit; and the massless limit with the supplied/interpreted/absent division.
