# __The Adiabatic Quantum Apparatus Above $M_{\mathrm{VR}}$: The Semiclassical Propagator and the Eikonal Phase Shift (simplified)__

----> <a href="../articles_physics/the-adiabatic-quantum-apparatus-above-m-vr-the-semiclassical-propagator-and-the-eikonal-phase-shift.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The adiabatic corner adds exactly two objects to the Feynman rules — one semiclassical propagator with its Van Vleck determinant and one eikonal phase shift — and no new vertex, no new ghost and no new gauge parameter, because a phase is an external wave and not an interaction.

## The Load-Bearing Ideas

### 1. The rules are the tree rules with one leg substituted

The vertex list is unchanged — three-connection, four-connection, fermion–connection, scalar–connection two- and three-point, scalar self-coupling and Yukawa — and the propagators are unchanged, because the quadratic part of the action is the same quadratic part: the phase is a particular configuration of the scalar, not a new field.

What changes is the external wave function: a leg that would carry a plane wave $e^{ikx}$ now carries $A(x)e^{2\pi iS(x)/h}$, with $A$ (the slow amplitude) varying slowly and $S$ (the fast phase) fast — a substitution in the external state, which produces no new Feynman rule, since the vertex still couples the same fields with the same constant.

### 2. The one object the corner adds

$$
K(x,x')\simeq\frac{1}{(ih)^{n/2}}\sqrt{\left|\det\left(-\frac{\partial^2S}{\partial x\,\partial x'}\right)\right|}\,e^{2\pi iS(x,x')/h},
$$

where $S(x,x')$ is the classical action between the endpoints, $h$ the constant setting the phase's scale and $n$ the number of coordinates — so the corner's only apparatus-like object is a propagator with a phase and a determinant rather than a vertex.

The Van Vleck factor is not free: it is the second variation of the classical action, and because the eikonal's potential is the scalar's own six-term potential it carries the amplitude's focusing and the caustics — so a reader who sets it to one has discarded the focusing of the wave, not the potential.

### 3. The eikonal phase shift

$$
(\partial S)^2=\frac{V'(A)}{A},\qquad V(A)=\mu_{\Xi}\operatorname{tr}A^2+\mu_s(\operatorname{tr}A)^2+\lambda_1\operatorname{tr}A^4+\lambda_2(\operatorname{tr}A^2)^2+\lambda_3(\operatorname{tr}A^2)(\operatorname{tr}A)^2+\lambda_4(\operatorname{tr}A)^4 .
$$

For the six-term potential the division is exact, so $V'(A)/A$ is a polynomial and the eikonal is one line; the phase's gradient is the local mass shell, and the potential is what makes it local. The accumulated phase along a ray is

$$
\chi=-\frac{2\pi}{hv}\int V\,dz,
$$

with $v$ the velocity along the ray: the potential does not bend the ray at this order, it shifts the phase, and the bending is the next order, the shift being additive along the ray.

Above $M_{\mathrm{VR}}$ the potential is the scalar's own six-term potential, so the shift is nonzero wherever the amplitude is and vanishes where the amplitude does; below $M_{\mathrm{VR}}$ the same formula would carry the condensate's potential, which is why the corner is written above $M_{\mathrm{VR}}$ and not at a vacuum.

### 4. The fermion and connection sectors

The fermion's leading order is the massless on-shell condition and its transport is a Wilson line, and the helicity does not precess for two reasons: masslessness removes the rest frame the BMT equation needs, and the derivative cut removes the Pauli operator $\sigma_{\imath\jmath}F_{\imath\jmath}$ that would rotate the spin — neither reason is a new vertex; both are absences in the rules. The connection's leading order is the free equation with the exact commuting wave as the island, and the corner adds no connection–connection vertex: the three- and four-connection vertices are the general ones and are simply not used at leading order. The would-be spin product is absent: above $M_{\mathrm{VR}}$ the sixteen Weyl fields are massless, so the spin is the helicity and there is no rest frame for a precession, and a semiclassical propagator for a spinning particle would need a spin connection and a Pauli term, of which the corner has neither.

### 5. What the corner cannot supply

No new vertex: a phase is an external wave, the seven vertex types are unchanged and no rule carries a factor of the phase. No new ghost: the fixing and the ghosts are as everywhere, and the phase is a configuration of the scalar and not a gauge choice. No new gauge parameter: the one gauge parameter is unchanged and the corner adds no condition or determinant. No terminating WKB series: the primordial quartic does not terminate the expansion, so the semiclassical propagator is an asymptotic series and not an exact formula, and the exact island is the free theory and the commuting wave, not the interacting scalar. And no spin product: masslessness removes the rest frame, the derivative cut removes the Pauli term, the spin does not precess, and there is no spin vertex to print.

## Five-Sentence Summary

1. A phase is an external wave rather than a vertex, so the seven vertex types, the propagators and the single gauge parameter are all unchanged.
2. The one object added is the semiclassical propagator $K$, carrying a classical action and a Van Vleck determinant that is the action's second variation and therefore carries the focusing.
3. The eikonal is $(\partial S)^2=V'(A)/A$, exact as a division for the six-term potential, so the phase's gradient is a local mass shell.
4. The accumulated phase is $\chi=-\frac{2\pi}{hv}\int V\,dz$, additive along the ray, nonzero above $M_{\mathrm{VR}}$ where the potential is the scalar's own.
5. No ghost, gauge parameter, terminating series or spin product is added, and helicity does not precess because the fields are massless and the Pauli term is cut.

## One-Sentence Version

The adiabatic corner prints only a semiclassical propagator with a Van Vleck determinant and an eikonal phase shift, leaving every vertex, ghost and gauge parameter untouched.

## What This Simplification Omits

- The checks list, the summary, the notation table and further reading; the position paragraph.

Kept: the unchanged vertex list and propagators; the external-leg substitution; the $K$ display with the Van Vleck reading; the eikonal with the full six-term potential; the exact division; the phase shift with $v$; the no-bending statement; the above/below $M_{\mathrm{VR}}$ contrast; the fermion's two reasons; the connection's island and the unadded vertex; and all five impossibilities.
