# __The Force on a Trajectory in QCD+QED: The Wong Equation and the Lorentz Force Together (simplified)__

----> <a href="../articles_physics/the-force-on-a-trajectory-in-qcd-plus-qed-the-wong-equation-and-the-lorentz-force-together.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A point particle in QCD+QED obeys the sum of the Lorentz force and the Wong colour force, while its colour charge is parallel-transported and its electric charge is constant.

## The Load-Bearing Ideas

### 1. Two charges
The particle carries a constant electric charge $Q_{\mathrm{em}}\in\{+\tfrac23,-\tfrac13,-1\}$ and an adjoint colour charge $Q_{a}$, $a=1,\dots,8$. There is no scalar or weak charge.

### 2. The force equation
$$
\frac{\mathrm dp_{\imath}}{\mathrm d\tau}
=eQ_{\mathrm{em}}F_{\imath\jmath}\dot x_{\jmath}
+g_sQ_{a}G_{a,\imath\jmath}\dot x_{\jmath}.
$$
The first term is the ordinary Lorentz force $eQ_{\mathrm{em}}(\mathbf E+\mathbf v\times\mathbf B)$; the second is the Wong force with the non-abelian field strength. There is no mixed $A G$ term.

### 3. The Wong precession equation
$$
\frac{\mathrm dQ_{a}}{\mathrm d\tau}
+g_s f_{abc}\dot x_{\imath} G_{b,\imath}Q_{c}=0.
$$
The colour charge is parallel-transported in the adjoint along the worldline. Its norm $Q_{a}Q_{a}$ is conserved because $f_{abc}$ is antisymmetric:
$$
\frac{\mathrm d}{\mathrm d\tau}(Q_{a}Q_{a})=2g_s f_{abc}\dot x_{\imath} G_{b,\imath}Q_{a}Q_{c}=0.
$$
So the colour charge rotates but does not change magnitude.

### 4. Limits
- Abelian limit $f_{abc}=0$: $\dot Q_{a}=0$; eight constant abelian colour charges each obey a Lorentz force.
- Colour singlet $Q_{a}Q_{a}=0$: the colour force vanishes; only the electric force acts.
- Free limit $g_s=e=0$: the particle moves inertially.

### 5. The fields
The photon field is a Maxwell solution (e.g. $A_0=eQ_{\mathrm{tot}}/r$ for a static charge). The gluon field is a solution of the Yang–Mills equation, e.g. a weak plane wave or a Euclidean instanton. Backreaction enters through the currents in the field equations; the particle current is $eQ_{\mathrm{em}}\dot x_{\jmath}\delta^3$ plus the colour current $g_sQ_{a}\dot x_{\jmath}\delta^3$.


### 6. Additional review points
- A coloured charged particle obeys the Wong equation for colour precession and the Lorentz force for electric acceleration.
- The force couples $Q_{a}$ to the gluon field strength and $Q_{\mathrm{em}}$ to the photon field strength; there are no crossed couplings.
- The colour charge norm $Q_{a}Q_{a}$ is conserved by the colour-space rotation.
- A colour-singlet composite has zero total colour charge and feels no net colour force, but its total electric charge couples to the photon.
- The classical equations are the eikonal limit of the corresponding quantum scattering amplitudes.

### Why this article is longer than a bare definition

The full article writes the trajectory and colour-precession equations, distinguishes the two charges and curvatures, checks the conservation of the colour Casimir, and explains the colour-singlet limit.


### 7. Key checks and limits

**Derivation snapshot.** The particle's trajectory $x_{\imath}(\tau)$ and colour charge $Q_{a}(\tau)$ are subject to $m\,d u_{\imath}/d\tau=g_sQ_{a}G_{a,\imath\jmath}u_{\jmath}+eQ_{\mathrm{em}}F_{\imath\jmath}u_{\jmath}$ and $dQ_{a}/d\tau=-g_s f_{abc}Q_{b}G_{c,\imath}u_{\imath}$ (with signs fixed by the convention). The colour charge precesses in the colour space under the gluon potential, while the electric charge is a scalar and does not precess.

**Counting check.** The force has a colour term $g_sQ_{a}G_{a,\imath\jmath}$ and an electric term $eQ_{\mathrm{em}}F_{\imath\jmath}$. The colour charge precesses via the Wong equation; the electric charge is a scalar constant.

**Limit check.** For a colour singlet $Q_{a}=0$, only the Lorentz force remains. For a neutral particle $Q_{\mathrm{em}}=0$, only the colour force and precession remain.


**Place in the category.** The equations are the classical limit of The Field Equation and are applied to a quark in The Quark Trajectory and to composites in The Composite Corner. The parent limits are obtained by setting the other coupling to zero, and the boundary statements above identify which fields and parameters are deleted.

## Five-Sentence Summary
A trajectory in QCD+QED feels both the Lorentz force from its constant electric charge and the Wong force from its precessing colour charge. The combined equation is $\mathrm dp_{\imath}/\mathrm d\tau=eQ_{\mathrm{em}}F_{\imath\jmath}\dot x_{\jmath}+g_sQ_{a}G_{a,\imath\jmath}\dot x_{\jmath}$. The colour charge evolves by adjoint parallel transport, $\mathrm dQ_{a}/\mathrm d\tau+g_sf_{abc}\dot x_{\imath} G_{b,\imath}Q_{c}=0$, with conserved norm. In the abelian limit the colour charges freeze; for a colour singlet the colour force vanishes. No scalar, weak or mixed force appears.

## The One-Sentence Version
The particle obeys a summed Lorentz and Wong force with a constant electric charge and an adjoint colour charge that is parallel-transported with conserved norm.

## What This Simplification Omits
The worldline action and its variation, the backreaction currents, the test-particle approximation, the biquaternion form, and the sign-convention remarks are compressed. The full article spells out the limits and the consistency checks.
