# __The Quadratic Map and the Singular Sets (simplified)__

----> <a href="../articles_physics/the-quadratic-map-and-the-singular-sets.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The one dynamics in the mathematical corpus — the biquaternion quadratic map $F_{\tilde C}(\tilde Q)=\tilde Q^{2}+\tilde C$ — has no generator: its differential is the Jordan product with $\tilde Q$ (the anticommutator $\tilde Q_2\mapsto\tilde Q\tilde Q_2+\tilde Q_2\tilde Q$) and not a derivation (a commutator), so no one-parameter group has the step as its time-one map, and everything the entry reads is read from the identities of the step, including the fact that the locus where a step cannot be undone is the light cone plus the zero-trace slice.

## The Load-Bearing Ideas

### 1. A step, not a small motion

A derivation of $\mathbb{B}$ is a commutator; the differential of the square is an anticommutator — the step is graded by the symmetric product and the generator by the antisymmetric one, two different operators. There is no generator, so nothing is read from one. The map is a rule and not a flow, which is what makes it the corpus's only dynamics and what makes its physics the physics of a discrete rule.

### 2. The singular set is a set the corpus had already named

The derivative fails to be invertible exactly where the biquaternion norm vanishes or where the trace vanishes, and inside the material sector the norm-zero set is the light cone:

$$
\det dF_{\tilde Q}=16\,N(\tilde Q)\,Q_t^{2},
$$

verified to $1.0\times10^{-12}$ on one hundred random elements, so it vanishes on the cone $\mathscr{Z}$ and on the scalar-free hyperplane and nowhere else. The spin-one carrier lies on the critical set: the triple $\mathfrak{k}$ is scalar-free, so $dF$ is singular on the whole carrier of spin one, the determinant vanishing to machine precision on one hundred random elements of $\mathfrak{k}$. On the cone the step preserves the complex line and moves only the scale: $\tilde Q^{2}=2Q_t\tilde Q$ on $\mathscr{Z}$, to $9.9\times10^{-16}$ on one hundred cone elements, so a lightlike element keeps its direction forever and its size obeys the single real recursion $\mu\mapsto\mu^{2}$ in the variable $\mu=2Q_t$.

### 3. What the step preserves and what it does not

The square sends the material sector into the informational one, and the informational sector into itself (verified on one hundred elements of each sector): the step is a one-way valve from $\mathbb{B}_\Phi$ to $\mathbb{B}_\Psi$ — the material sector is not stable under it, and the informational one is.

The step prefers a frame. It is covariant under the rotations, which act by algebra automorphisms, and not covariant under the boosts, which do not: the square of a rotated element is the rotation of the square to $1.8\times10^{-15}$, while the squared boost of a random element differs from the boost of its square by at least $5.0$ in Euclidean norm over one hundred rapidities. A discrete step is an equal-time step, and equal time is not a Lorentz invariant notion — the same obstruction a lattice or an iterative regularisation meets in field theory.

### 4. The state space lies inside the filled set, and the pure states on its boundary

A normalised positive Hermitian element $\tilde\varsigma_\Psi=\tfrac12e_t+i\vec w$ with $\lvert\vec w\rvert\le\tfrac12$ has spectral radius $\tfrac12+\lvert\vec w\rvert\le1$, and equality holds exactly on the sphere $\lvert\vec w\rvert=\tfrac12$, which is the set of pure states. Verified: one hundred sampled mixed states lie at spectral radius at most $0.987$, one hundred sampled pure states at radius $1$ to $6.7\times10^{-16}$, and the Julia set of the parameter zero is the level set of radius one.

The step with no parameter contracts every mixed state to zero and leaves every pure state fixed, so the pure states are the only survivors of the parameterless iteration — the Bloch sphere is the trace of the Julia set through the state space, and the interior of the Bloch ball is inside the filled set. At the parameter zero the filled set is $\{\rho<1\}$ together with the diagonalisable elements of radius one, its boundary is $\{\rho=1\}$, and the unit-weight positive slice meets the boundary exactly on the Bloch sphere. An exceptional point is annihilated by one step: a square-zero element has spectrum $\{0,0\}$ and is nilpotent, the exceptional degeneracy of the spectrum, and $F_0$ sends it to $0$ whatever its Euclidean norm — an element of norm $1414$ reaches $0$ in one step.

### 5. No escape radius; a conditional one, and a Green's function

In $\mathbb{B}$ no uniform escape bound exists, because the square of a non-zero element can be zero: the estimate certifying escape needs a lower bound for $\lVert\tilde Q^{2}\rVert$ in terms of $\lVert\tilde Q\rVert$, and the cone supplies none — an element of any size can collapse in one step, so no radius in any norm can certify escape.

The replacement is conditional on the distance to the cone. With $0<\delta\le1$ the reciprocal condition number and $\sigma_1\ge\sigma_2$ the singular values of the matrix model $\mathsf M(\tilde Q)$,

$$
\lVert\tilde Q\rVert>R_\delta:=\frac{1+\sqrt{1+4\delta^{2}\lVert\tilde C\rVert}}{2\delta^{2}}\quad\text{and}\quad\frac{\sigma_2}{\sigma_1}\ge\delta\ \Longrightarrow\ \lVert F_{\tilde C}(\tilde Q)\rVert>\lVert\tilde Q\rVert,
$$

and the orbit escapes — verified on one hundred random pairs of a parameter and a point, with no counterexample. $\delta$ vanishes exactly on the cone, so the theorem is the honest replacement of the single radius: a family of radii indexed by the distance to the zero divisors, diverging as that distance goes to zero.

The Green's function on the escaping set is $G_{\tilde C}(\tilde Q)=\lim_{n\to\infty}2^{-n}\log^{+}\lVert F_{\tilde C,n}(\tilde Q)\rVert$, and

$$
G_{\tilde C}\circ F_{\tilde C}=2G_{\tilde C},
$$

vanishing exactly on the filled set, with $G_{Ce_t}(\tilde Q)=\max\bigl(G_C(\eta_1),G_C(\eta_2)\bigr)$ at a central parameter with a diagonalisable matrix. Verified: the doubling is exact as an identity of the spectral radius, $\rho(\mathsf M(\tilde Q)^{2})=\rho(\mathsf M(\tilde Q))^{2}$, to $4.1\times10^{-14}$ on one hundred random elements, and the numerical Green's function from six iterations agrees with $\log\rho$ to $8.4\times10^{-3}$, the size expected from the $2^{-n}$ rate. $G$ is the discrete Lyapunov exponent and is defined only off the cone; the normalization $G=\log\lVert\tilde Q\rVert+O(1)$ holds on the $\delta$-regular part for every $\delta>0$ and fails on orbits that meet the cone. The factor two in $G\circ F=2G$ is the degree of the square, and it is not the factor two of the double cover of the rotation group — a numeral that agrees is not an identity of objects.

### 6. The dimension is the frame plus twice the spectrum

At the parameter zero, $\dim_H\mathcal K_0=8$ (the filled set contains the open set $\{\rho<1\}$) and $\dim_H J_0=7$ (a real hypersurface off its singular locus); the idempotent manifold is contained in $J_0$ and has real dimension four, so the singular part of the fractal is not negligible. At a central parameter, with $\alpha=\dim_H K_C$,

$$
\dim_H\mathcal K_{Ce_t}\le4+2\alpha,
$$

with equality at $C=0$, where $\alpha=2$ and the bound is $8$: the four is the real dimension of the conjugacy class of a diagonalisable matrix modulo its centraliser — the frame — and the $2\alpha$ is the dimension of the pair of eigenvalues — the spectrum. The dimension of a biquaternion fractal is the dimension of the frame plus twice the dimension of the complex fractal the spectrum carries, and this is the only clean formula the category has; for a non-central parameter no such formula exists, because the orbit is not a polynomial in one element and the spectrum does not separate. The dimension says whether the marginal set is a wall or a dust: at the parameter zero the filled set is full and its boundary a hypersurface, so a small perturbation decides the fate with probability one only in a transverse direction; outside the complex Mandelbrot set the filled set has dimension at most $4+2\alpha<6$, empty interior, and its boundary is the set itself.

The product structure is the chiral-diagonal case: on the idempotent plane the map is two independent complex quadratic maps, and off the plane the trace multiplies the off-diagonal entries and the off-diagonal product enters the diagonal, so no product of two one-variable fractals describes the result; the coupling is precisely the off-diagonal parameter. The idempotent-plane slice has dimension $\max(\dim_H J_{C_1}+\dim_H K_{C_2},\ \dim_H K_{C_1}+\dim_H J_{C_2})$, the dimension of the boundary of a product.

## What the Article Does Not Claim

- The map is not the field theory: the corpus's field equations are linear or quasilinear in a continuous variable, with an action, a stress tensor and boost-invariant propagation; the quadratic map has none of these. The readings are identifications of sets — the singular set with the light cone, the state space with a slice of the filled set, the pure states with the boundary — and no reading is a derivation of a physical process from a physical premise.
- The open problems are stated and not hidden: the relation between the connectedness locus and the critical-orbit locus is open in the full algebra and is the category's central question; the Hausdorff dimension of a non-central fractal is unknown and no formula is conjectured; the Green's function on orbits meeting the cone infinitely often is not defined, and its existence there is open.
- The cone is the one part of the dynamics completely understood, and it is understood because it is one-dimensional.
- Two notational collisions are recorded and not smoothed: the parameter is written $\tilde Q_2$ in one mathematical article and $\tilde Q_5$ in another, and the entry writes $\tilde C$; and the two factor-twos are different twos.
- The entry does not treat iterated function systems beyond naming them as the inverse-branch description, does not develop the Fatou theory, does not repeat the slice catalogue, and cites the dimension without re-deriving it.

## Five-Sentence Summary

1. The step has no generator, because its differential is a Jordan product and not a derivation, so the map is a rule of discrete time and not the time-one map of a flow.
2. Its singular set is the light cone together with the scalar-free slice, with determinant $16NQ_t^{2}$ vanishing exactly there, which puts the whole spin-one carrier on the critical set and leaves lightlike elements moving only in scale by $\mu\mapsto\mu^{2}$.
3. The step is a one-way valve from the material to the informational sector, covariant under rotations but not under boosts, so it is an equal-time rule and not a Lorentz invariant one.
4. The state space sits inside the filled set with the pure states exactly on its boundary at spectral radius one, the parameterless step contracting mixed states to zero and fixing pure ones, while any element can collapse in a single step so no uniform escape radius exists and only a cone-distance-conditioned radius and the doubling Green's function remain.
5. The dimension of the filled set is at most $4+2\alpha$, the frame plus twice the spectrum, with equality at the parameter zero where the filled set is everything and the Julia set a hypersurface of dimension seven.

## One-Sentence Version

The biquaternion square is a step with no generator, whose singular set is the light cone plus the zero-trace slice, which contracts the state space onto its pure-state boundary, admits no uniform escape radius but a conditional one with a doubling Green's function, and whose fractal dimension is the frame plus twice the spectrum.

## What This Simplification Omits

- The ten-article source table, the step's full component algebra, the eigenvalue reduction and matrix model, the parameter-locus section, the slice catalogue, the Fatou theory, the equilibrium measure, the interpretation notes, the Summary of Notation and Further Reading.

Kept: the no-generator argument with commutator versus anticommutator; the determinant formula with its residual; the spin-one carrier statement with machine-precision check; the cone recursion with its residual; the one-way valve with its check; the covariance asymmetry with $1.8\times10^{-15}$ and $5.0$; the positive-Hermitian state space with the $0.987$ and $6.7\times10^{-16}$ figures and the Julia/level-set identification; the pure-state survival, the Bloch sphere as trace, the filled-set description; the exceptional point and the norm $1414$ collapse; the failure of the uniform radius with its reason; the conditional radius formula and its status; the Green's function with both identities, both residuals and the normalization caveat; the two-twos warning; the dimension values $8$ and $7$, the idempotent manifold of dimension four, the $4+2\alpha$ bound with equality at $C=0$ and its frame/spectrum reading; the wall-or-dust statement; the product structure and slice formula; all listed limits and open problems.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra; the law above names none. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis of the map's own singular set, and the projection read is the branch.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
