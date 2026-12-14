# __The Promotion of the Gluon–Quark System: Mode Expansions, the Gauge-Fixed Action, and the Ghost (simplified)__

----> <a href="../articles_physics/the-promotion-of-the-gluon-quark-system-mode-expansions-the-gauge-fixed-action-and-the-ghost.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The promotion is one substitution — bracket to commutator or anticommutator — with one non-abelian complication: the quadratic kernel is not invertible along an orbit, so a representative must be chosen, and choosing one costs a ghost. No new physics, one unphysical parameter, one unphysical field.

## The Load-Bearing Ideas

### 1. Two roads, one Fock space
Canonically, by mode expansions: two transverse gluon polarisations per momentum, with the adjoint index riding along, and quark operators with anticommutation relations. Functionally, by a path integral over fields. The roads agree term by term; the functional one makes the ghost's origin visible.

### 2. The obstruction is an over-counting
Two connections related by a gauge transformation have the same curvature, so the integrand is constant along the orbit and the integral diverges. Faddeev–Popov inserts $1=\Delta[A]\int\mathcal D\alpha\,\delta(f(A_{\alpha}))$, factors out the orbit, and leaves $\Delta=\det(\delta f/\delta\alpha)$ behind.

### 3. The ghost, and why it exists only here
In the abelian theory $\delta f/\delta\alpha$ is field-independent, so the determinant is a constant. Here it produces $D_{\imath} c$, which contains the connection, so the determinant depends on $A$ and must be written as a Grassmann integral: a scalar in the adjoint with the wrong statistics. It couples through $f_{abc}$ and is removed from the spectrum by the quartet mechanism.

### 4. The gauge-fixed action

$$
\mathcal L_{\mathrm{gf}}=-\frac1{2\zeta}\sum_{a,\imath}\Big(\frac{\partial G_{a,\imath}}{\partial R_{\imath}}\Big)^2,
\qquad
\mathcal L_{\mathrm{gh}}=\sum_a\bar c_a\Big(-\frac{\partial^2}{\partial R_{\imath}\partial R_{\imath}}\Big)c_a+g_s\sum_{a,b,c}f_{abc}\Big(\frac{\partial\bar c_a}{\partial R_{\imath}}\Big)G_{b,\imath}c_c .
$$

$\zeta=1$ is Feynman, $\zeta=0$ is Landau, and no observable depends on $\zeta$.

### 5. BRST is the statement that the action closes
$sG_{a,\imath}=D_{\imath} c_a$, $sc_a=-\tfrac12g_sf_{abc}c_bc_c$, $s\bar c_a=\partial_{\imath} G_{a,\imath}/\zeta$, with $s^2=0$, and the gauge-fixing plus ghost terms are $s$-exact. A physical state is a class of the cohomology at ghost number zero.

### 6. Gribov
The representative condition does not cut each orbit once for large fields. Perturbation theory never reaches the horizon; the lattice avoids the question by not fixing at all.

### 7. The mode expansion, written
Two transverse polarisations times eight colours for the gluon, the triplet for the quark, the adjoint with the wrong statistics for the ghost. The colour index is a label on the ladder operators and does nothing to the mode functions.

### 8. The ghost: what it is not
Not a particle (the cohomology removes it), not a negative-norm physical state (the physical subspace is cohomological), but the Jacobian of the gauge fixing. It couples through $f_{abc}$ and vanishes in the abelian limit because the Jacobian there is a constant.

### 9. BRST, and why the action is closed
$s$ is nilpotent on $G$, $q$, $c$, $\bar c$; the gauge-fixing action is $s$-exact, $S_{\mathrm{gf}}=s\Psi$; physical states are $\mathrm{Ker}\,s/\mathrm{Im}\,s$ at ghost number zero; the $\zeta$-independence of observables is a corollary.

### 10. The Gribov region, quantified
The representative condition fails where the Faddeev–Popov operator has a zero mode. The first Gribov region is the set where it is positive; the fundamental modular region cuts each orbit once. The restriction modifies the infrared propagators and changes nothing perturbative, because the horizon is at field strengths of order $1/g_s$.

### 11. What changes on the lattice
Link variables instead of the algebra, Haar measure instead of the gauge-fixing Jacobian, no ghost, the Wilson plaquette action, and reflection positivity at finite spacing. The lattice avoids the Gribov question by integrating over the group.

### 12. Why the measure is the whole story
The anomaly, the ghost and the theta term's physicality are all statements about the integral's domain and measure, not about the integrand. A reader who treats the promotion as a formal substitution will miss the three.

## The One-Line Version
The substitution adds a Fock space, a ghost and a horizon — and nothing that can be measured except through them. And the promotion's content is a Fock space, a ghost and a nilpotent operator — with the Gribov ambiguity as the one question the lattice answers and perturbation theory does not.
