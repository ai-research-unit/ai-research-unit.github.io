# __The Adiabatic Field Equations Above $M_{\mathrm{VR}}$: Hamilton–Jacobi, the Transport Equation and the Commuting Wave That Is Exact (simplified)__

----> <a href="../articles_physics/the-adiabatic-field-equations-above-m-c-hamilton-jacobi-the-transport-equation-and-the-commuting-wave-that-is-exact.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** In the corner's variables each of the three strata gives a Hamilton–Jacobi equation, a transport equation and a statement about exactness — and the corner is exact where the field is free and approximate where it is not, with the dividing line being the commutator.

| sector | the phase's equation | the amplitude's equation | exact? |
|---|---|---|---|
| scalar, trace direction | $(\partial S)^2=\mu_{\Xi}+4\mu_s+2\Lambda_4A^2$ | $\partial\!\cdot\!(A^2\partial S)=0$ | up to $\partial^2A/A$ |
| fermion | $p^2=0$ | Wilson transport along the ray | yes, given the ray |
| connection, commuting wave | $k^2=0$, $k\!\cdot\!\varepsilon=0$ | none needed | yes, at any amplitude |
| connection, non-commuting | $k^2=0$ at leading order | the exchange term, at the same order as the potential | no |

A wave along a single generator has no self-interaction and there the corner is not an approximation at all; a wave spanning non-commuting directions carries the exchange term at the same order as the potential, so the corner's two equations become three and the third is the phase's own transport.

## The Load-Bearing Ideas

### 1. The scalar: one matrix equation into two real ones

$$
D^2\Xi+\tfrac12\nabla_{\Xi}V=0,\qquad \Xi=A\,e^{2\pi iS},\qquad A=A^{\dagger},\ S\ \text{real},
$$

where $A$ is the amplitude, $S$ the phase and $\partial_{\imath}S$ the momentum. With the covariant d'Alembertian written out, the phase's gradient appears in three places and the connection in two:

$$
D^2\Xi=e^{iS}\Bigl[\partial^2A+2i\,\partial_{\imath}A\,\partial_{\imath}S+iA\,\partial^2S-A(\partial S)^2-2ig_4\bigl[A_{\imath},\partial_{\imath}A+iA\,\partial_{\imath}S\bigr]-ig_4\bigl[\partial_{\imath}A_{\imath},A\bigr]-g_4^2\bigl[A_{\imath},[A_{\imath},A]\bigr]\Bigr].
$$

The split is exact, and the real part gives the phase's equation while the imaginary part gives the transport:

$$
(\partial S)^2A=\frac12\nabla_{\Xi}V+\bigl(\partial^2A-g_4^2[A_{\imath},[A_{\imath},A]]\bigr),\qquad \partial\!\cdot\!\bigl(A^2\partial S\bigr)=2g_4\,[A_{\imath},\partial_{\imath}A]\,A .
$$

The right-hand side of the first is the potential's curvature plus the amplitude's covariant Laplacian, and the corner is the neglect of the second; the right-hand side of the second is the exchange — and this is where the corner's scalar differs from the corner's connection, since the scalar's transport is not sourceless once the connection is nonzero, because the phase's current is charged.

On the trace direction both equations simplify, and for the same reason:

$$
\Xi=c\,e^{iS}\,\mathbb{1}\quad\Longrightarrow\quad [A_{\imath},\Xi]=0\quad\Longrightarrow\quad (\partial S)^2=\frac{V'(c)}{c}=\mu_{\Xi}+4\mu_s+2\Lambda_4c^2,\qquad \partial\!\cdot\!\bigl(c^2\partial S\bigr)=0 .
$$

The commutators vanish because the identity commutes with everything, so the trace direction is the one place the corner's scalar equations are exactly the free ones with a potential — the same structural fact as the tree-level scalar equation's exact reduction. For the general matrix the phase equation is sixteen equations and not one, because $A$ does not commute with $\partial S$; the corner assumes one common $S$, and that assumption is what reduces sixteen to one, while a reader who wants sixteen phases has the fluid chart, where each label carries its own.

### 2. The fermion: no precession because the operator is dimension five

$$
\bigl(\mathbf{D}\,+\mathbb{M}(\Xi)\bigr)\xi=0,\qquad \xi=u\,e^{iS},\qquad \Bigl(i\sum_{\imath}\partial_{\imath}S\,\mathbf{g}_{\imath}\Bigr)u=0\ \text{at leading order},\qquad \partial_{\lambda}u=\tfrac{i}{2}g_4\,\sum_{\imath}\varepsilon_{\imath}\mathbf{g}_{\imath} A_{\imath}\,u,
$$

with $\lambda$ the parameter along the ray: the leading equation is the massless on-shell condition, so the corner's fermion is on the light cone with its momentum the phase's gradient, and the amplitude's transport is a parallel transport by the connection along the ray — a Wilson line, the fermion's version of the same exchange.

Why the helicity does not precess is a dimension count: the helicity along the ray is $\mathsf{V}_{\mathrm{vol}}$ projected on the momentum and is conserved if the transport commutes with it; the transport $\sum_{\imath}\varepsilon_{\imath}\mathbf{g}_{\imath} A_{\imath}$ contains no field strength, and the operator that would rotate the spin relative to the momentum is $S_{\imath\jmath}F_{\imath\jmath}$ — the Pauli term, dimension five, exactly what the derivative cut excludes. So "helicity does not precess" is not a property of the eikonal approximation at all: it is a property of the dimension-four Lagrangian, and it would fail at order $1/\Lambda$ if the cut were lifted.

This splits the corner's one sentence into two: the first reason is the masslessness, which removes the rest frame the BMT equation needs; the second is the cut, which removes the only operator that could rotate the spin relative to the momentum — so the corner supplies the ray, the masslessness the absent BMT, and the cut the absent Pauli rotation, and a reader who lifts the cut at order $1/\Lambda$ finds a spin that precesses after all. The mass matrix does not enter at leading order and enters at the next: $\mathbb{M}(\Xi)$ is linear in the amplitude and competes with the transport, and at the vacuum it vanishes and the transport is the whole story — which is why the corner's fermion is free above $M_{\mathrm{VR}}$ and would not be below it.

### 3. The connection: exact for a commuting wave

$$
\sum_{\imath}\varepsilon_{\imath}D_{\imath}F_{a,\imath\jmath}=0\quad\text{at }\Xi=\xi=0,\qquad A_{\imath}=\varepsilon_{\imath}\,a\,e^{ik\cdot x}\,t_a,
$$

with $a$ the amplitude and $t_a$ the generator. For a wave along a single generator the commutator vanishes identically, since $[t_a,t_a]=0$, so $\mathbb{F}=\mathrm{d}A$ and $D_{\imath}F=\partial_{\imath}F$; the equation becomes $k^2\varepsilon_{\jmath}-k_{\jmath}(k\!\cdot\!\varepsilon)=0$, solved by $k^2=0$ with $k\!\cdot\!\varepsilon=0$ at any amplitude and for any polarisation. The same holds for a wave spanning the Cartan, whose generators commute pairwise: a superposition of up to three commuting directions is still exact, so the corner's exact sector is the abelian subalgebra's and its dimension is the rank, three.

Where the directions do not commute the exchange enters at the same order as the potential,

$$
\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}F_{a,\imath\jmath}=-g_4\sum_{\imath}\varepsilon_{\imath}f_{abc}A_{b,\imath}F_{c,\imath\jmath},
$$

and the right-hand side is quadratic in the amplitude, so it is not small in the corner's counting: it is small in $g_4$ and not in $\partial S$ — which is exactly why the corner and the loop cut are independent approximations, one counting gradients and the other couplings, a term being able to be small in one and large in the other. So the corner describes the commuting wave exactly and the non-commuting wave at leading order, and since the commuting wave has no self-interaction, its exact gauge sector is exact and empty: there is nothing in it for the approximation to get wrong. The objection that an empty exact island is a triviality is answered by its having a boundary, and the boundary is three commuting directions — the rank, with every non-abelian configuration outside.

### 4. The caustic, and the failure of the two equations together

The phase equation's error is $\partial^2A/A$ and the transport's is the same order, so a region where the amplitude's second derivative is comparable to the momentum is a region where neither equation is reliable: that region is the caustic, and the corner's rays cross there. The failure is not a singularity of the theory — the field equations hold through a caustic, and what fails is the parametrisation, which a sum of two WKB waves or an Airy function near the turning point repairs — so the corner's two equations are a chart of the solution space with a coordinate singularity, exactly as the polar chart has one at a level crossing. The two singularities are of the same kind: both are places where a parametrisation loses rank, and both are repaired by adding a second patch rather than by changing the theory.

## Five-Sentence Summary

1. The scalar's matrix equation splits exactly into a Hamilton–Jacobi equation whose right-hand side is the potential's curvature plus the amplitude's covariant Laplacian, and a transport whose source is the exchange.
2. On the trace direction the commutators vanish, so the scalar reduces exactly to the free equations with $(\partial S)^2=\mu_{\Xi}+4\mu_s+2\Lambda_4c^2$.
3. The fermion is on the light cone with a Wilson transport along the ray, and its helicity does not precess for two separate reasons — masslessness and the dimension-five cut.
4. The connection is exact at any amplitude for a wave along one generator or the Cartan, three directions, and otherwise the exchange is of the same order as the potential, leaving the exact gauge sector exact and empty.
5. At a caustic both equations fail together as a coordinate singularity of the parametrisation, repaired by a second patch rather than by a change of theory.

## One-Sentence Version

In the corner's variables each sector yields a Hamilton–Jacobi equation and a transport equation, exact on the scalar's trace direction and for commuting gauge waves, approximate elsewhere, with a caustic that is a coordinate singularity rather than a failure of the theory.

## What This Simplification Omits

- The checks list, the summary, the notation table and further reading; the position paragraph.

Kept: the four-row master table; the exact real/imaginary split with both right-hand sides; the charged-transport remark; the trace-direction reduction; the sixteen-phase remark; the fermion's three equations; the dimension-five helicity argument with both reasons; the mass-matrix order; the commuting-wave proof and the rank-three boundary; the non-commuting exchange with the gradients-versus-couplings distinction; the empty-island objection; and the caustic with the polar-chart comparison.
