# __The Promotion of the Gluon–Quark System: Mode Expansions, the Gauge-Fixed Action, and the Ghost (simplified)__

----> <a href="../articles_physics/the-promotion-of-the-gluon-quark-system-mode-expansions-the-gauge-fixed-action-and-the-ghost.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The promotion is one substitution — bracket to commutator or anticommutator — with one non-abelian complication: the quadratic kernel is not invertible along an orbit, so a representative must be chosen, and choosing one costs a ghost. No new physics, one unphysical parameter, one unphysical field.

## The Load-Bearing Ideas

### 1. Two roads, one Fock space
Canonically, by mode expansions: two transverse gluon polarisations per momentum, with the adjoint index riding along, and quark operators with anticommutation relations. Functionally, by a path integral over fields. The roads agree term by term; the functional one makes the ghost's origin visible.

### 2. The obstruction is an over-counting
Two connections related by a gauge transformation have the same curvature, so the integrand is constant along the orbit and the integral diverges. Faddeev–Popov inserts $1=\Delta[A]\int\mathcal D\alpha\,\delta(f(A^\alpha))$, factors out the orbit, and leaves $\Delta=\det(\delta f/\delta\alpha)$ behind.

### 3. The ghost, and why it exists only here
In the abelian theory $\delta f/\delta\alpha$ is field-independent, so the determinant is a constant. Here it produces $D_\imath c$, which contains the connection, so the determinant depends on $A$ and must be written as a Grassmann integral: a scalar in the adjoint with the wrong statistics. It couples through $f_{abc}$ and is removed from the spectrum by the quartet mechanism.

### 4. The gauge-fixed action

$$
\mathcal L_{\mathrm{gf}}=-\frac1{2\zeta}\sum_{a,\imath}\Big(\frac{\partial G_{a,\imath}}{\partial R_\imath}\Big)^2,
\qquad
\mathcal L_{\mathrm{gh}}=\sum_a\bar c_a\Big(-\frac{\partial^2}{\partial R_\imath\partial R_\imath}\Big)c_a+g_s\sum_{a,b,c}f_{abc}\Big(\frac{\partial\bar c_a}{\partial R_\imath}\Big)G_{b,\imath}c_c .
$$

$\zeta=1$ is Feynman, $\zeta=0$ is Landau, and no observable depends on $\zeta$.

### 5. BRST is the statement that the action closes
$sG_{a,\imath}=D_\imath c_a$, $sc_a=-\tfrac12g_sf_{abc}c_bc_c$, $s\bar c_a=\partial_\imath G_{a,\imath}/\zeta$, with $s^2=0$, and the gauge-fixing plus ghost terms are $s$-exact. A physical state is a class of the cohomology at ghost number zero.

### 6. Gribov
The representative condition does not cut each orbit once for large fields. Perturbation theory never reaches the horizon; the lattice avoids the question by not fixing at all.

## The One-Line Version
The substitution adds a Fock space, a ghost and a horizon — and nothing that can be measured except through them.
