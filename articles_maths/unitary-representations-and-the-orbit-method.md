
# __Unitary Representations and the Orbit Method__

## Introduction

The **orbit method** assigns to each coadjoint orbit of a Lie group a unitary representation, and for the nilpotent and the exponential solvable groups it does so bijectively; the unitary dual is then the space of orbits, and the Fourier transform is an integral over that space. The assignment is built from the symplectic structure that every coadjoint orbit carries, from a polarisation of that structure, and from the induction of a character of a subgroup; the character of the resulting representation is computed by a formula of Kirillov from the orbit. The method is the meeting point of the representation theory, the harmonic analysis and the differential geometry of the group, and it is the most complete known description of a non-compact unitary dual.

This article treats unitary representations and the orbit method: the coadjoint orbits and the Kirillov correspondence. It is the sixth and last article of the `- * Theory` group of the category; the unitary representations and their decomposition are *Unitary Representations of a Lie Group*, the invariant forms that identify the algebra with its dual are *Hermitian Forms on a Lie Algebra*, the adjoint action is *The Regular Representation of a Lie Group*, and the analytic content is *Harmonic Analysis on Groups*.

The article assumes the Lie group, its Lie algebra and the adjoint representation from *Lie Groups* and *The Lie Correspondence and the Adjoint Representation*, the unitary representations and their decomposition from *Unitary Representations of a Lie Group*, the invariant bilinear form and its identifications from *Structure of Lie Algebras* and *Hermitian Forms on a Lie Algebra*, the elementary structure of a symplectic vector space, which belongs to the geometry of Part IV, is named here and not used, and the induced representations from *Induced Representations*. The symplectic manifold and its quantisation as objects of geometry belong to Part IV, and the orbit method is used here through the orbits and their polarisations only; no physical interpretation of the orbits or of the representations is made.

## The Coadjoint Action

### The Coadjoint Representation

**Definition.** Let $\mathfrak{g}$ be the Lie algebra of $G$ and $\mathfrak{g}^{*}$ its dual. The **coadjoint representation** is the action

$$
\operatorname{Ad}^{*} : G \longrightarrow \mathrm{GL}(\mathfrak{g}^{*}), \qquad \langle \operatorname{Ad}^{*}_g\zeta, X\rangle = \langle \zeta, \operatorname{Ad}_{g^{-1}}X\rangle ,
$$

and its orbits are the **coadjoint orbits** $\mathcal{O}_\zeta = \{\operatorname{Ad}^{*}_g\zeta : g\in G\}$; the orbit is the **coadjoint orbit through** $\zeta$.

**Proposition.** The coadjoint orbits are the orbits of a smooth action on the vector space $\mathfrak{g}^{*}$, each is a homogeneous space $G/G_\zeta$ with $G_\zeta$ the stabiliser, and the dimension of $\mathcal{O}_\zeta$ is $\dim\mathfrak{g} - \dim\mathfrak{g}_\zeta$. The differential of the coadjoint action is the coadjoint representation of the Lie algebra, $\operatorname{ad}^{*}_X\zeta = -\zeta\circ\operatorname{ad}_X$.

*Proof.* The coadjoint action is the dual of the adjoint action, so its orbits are the orbits of a smooth action; the orbit is the quotient by the stabiliser and its dimension is the codimension of the stabiliser; the differential is the dual of $\operatorname{ad}_X$, with the sign from the inverse in the definition.

### The Symplectic Structure

**Theorem (Kirillov--Kostant--Souriau).** Every coadjoint orbit $\mathcal{O}\subset\mathfrak{g}^{*}$ carries a canonical $G$-invariant symplectic form $\omega$, the **KKS form**, defined at $\zeta\in\mathcal{O}$ by

$$
\boxed{\;\omega_\zeta(\operatorname{ad}^{*}_X\zeta, \operatorname{ad}^{*}_Y\zeta) = \langle \zeta, [X,Y]\rangle\;} ,
$$

and the form is non-degenerate because its kernel is the annihilator of the stabiliser, which is the tangent space of the orbit.

*Proof.* The formula is well defined because the right side depends only on the images of $X$ and $Y$ in $\mathfrak{g}/\mathfrak{g}_\zeta$, and it is alternating and bilinear; the closedness is the Jacobi identity, and the non-degeneracy is the vanishing of the annihilator of the stabiliser. The manifold theory of the symplectic form is Part IV, and the present article uses the form only through the associated moment map and the polarisations.

**Corollary (the moment map).** The inclusion $\mathcal{O}\hookrightarrow\mathfrak{g}^{*}$ is a moment map for the coadjoint action, the orbit is the set of the coadjoint translates of a point, and the Casimir elements of the enveloping algebra are constant on each orbit; hence the invariants of the orbit are the invariants of the representation attached to it.

*Proof.* The moment map property is the defining identity $\langle \mu(\zeta),X\rangle = \langle\zeta,X\rangle$ with the coadjoint action, which the inclusion satisfies; the constancy of an invariant polynomial on an orbit is the invariance of the polynomial under the coadjoint action.

## The Kirillov Correspondence

### The Polarisation

**Definition.** Let $\zeta\in\mathfrak{g}^{*}$ and let $\mathfrak{g}_\zeta$ be its stabiliser. A **polarisation** of $\zeta$ is a subalgebra $\mathfrak{p}\subseteq\mathfrak{g}$ that is maximal among the isotropic subalgebras for the alternating form $B_\zeta(X,Y) = \langle\zeta,[X,Y]\rangle$ and contains $\mathfrak{g}_\zeta$; it is **real** when it is a real subalgebra, and there always exists a complex polarisation for the complexification.

**Proposition.** A polarisation $\mathfrak{p}$ of $\zeta$ is a subalgebra with $\langle\zeta,[\mathfrak{p},\mathfrak{p}]\rangle = 0$, so the linear functional $\chi_\zeta(X) = 2\pi i\langle\zeta,X\rangle$ is a character of the group $P$ with algebra $\mathfrak{p}$; the dimension of $\mathfrak{p}$ satisfies $\dim\mathfrak{p} = \frac12(\dim\mathfrak{g}+\dim\mathfrak{g}_\zeta)$.

*Proof.* The isotropy is the vanishing of the form on $\mathfrak{p}$; hence $\chi_\zeta$ is multiplicative on $P$ because the commutator of two elements of $\mathfrak{p}$ lies in the kernel of $\zeta$; the dimension formula is the maximality of the isotropic subspace and the inclusion of the stabiliser.

### The Corresponding Representation

**Theorem (Kirillov).** Let $G$ be a connected simply connected nilpotent Lie group, let $\zeta\in\mathfrak{g}^{*}$, and let $\mathfrak{p}$ be a real polarisation of $\zeta$. Then the induced representation

$$
\boxed{\;\pi_\zeta = \operatorname{Ind}_P^G\chi_\zeta\;}
$$

is irreducible, its equivalence class depends only on the orbit $\mathcal{O}_\zeta$ and not on the polarisation, and the assignment $\mathcal{O}\mapsto\pi_\zeta$ is a bijection from the coadjoint orbits onto the unitary dual $\widehat{G}$.

*Proof (sketch).* The irreducibility is proved by computing the commutant with the theory of the induced representations and the nilpotency, which makes the orbit method exact; the independence of the polarisation is the theorem that two polarisations of the same functional give equivalent representations; the surjectivity and the injectivity of the assignment are the Kirillov orbit bijection. The complete proof is in the references.

**Theorem (the character formula).** For $G$ nilpotent and $f\in C_c^\infty(G)$ with Fourier transform $(\mathcal F f)(\zeta) = \int_{\mathfrak{g}}f(X)\exp(-2\pi i\langle\zeta,X\rangle)\,dX$ on the algebra,

$$
\operatorname{tr}\pi_\zeta(f) = \int_{\mathcal{O}_\zeta}(\mathcal F f)(\eta)\,\frac{d\beta(\eta)}{(2\pi)^{n}} ,
$$

where $\beta$ is the Liouville measure of the symplectic form on the orbit and $2n$ is its dimension; equivalently the character of $\pi_\zeta$ is the Fourier transform of the invariant measure on the orbit.

*Proof (sketch).* Both sides are invariant distributions, they agree on the Zariski-dense set of the functionals with a polarisation of a fixed type, and the agreement extends by continuity; the proof is the computation of the character on the orbit through the Fourier transform, and it is in the references.

## The Scope of the Method

### The Exponential Solvable Case

**Theorem.** Let $G$ be a connected simply connected exponential solvable Lie group. Then the orbit method is an exact bijection between the coadjoint orbits and the unitary dual, the induced representations $\operatorname{Ind}_P^G\chi_\zeta$ are irreducible, and the Kirillov character formula holds; the Pukanszky condition, that the orbit of $\zeta$ under the adjoint action of $P$ is closed, is necessary and sufficient for the irreducibility in the solvable case.

*Proof (sketch).* The exponential solvable groups are the class for which the orbit method survives the passage from nilpotent to solvable; the Pukanszky condition is the criterion for the irreducibility of the induced representation, and the character formula is proved as in the nilpotent case. The details are in the references.

### The Compact Case

**Theorem (Borel--Weil).** For a compact connected Lie group $G$ the irreducible representations are in bijection with the integral coadjoint orbits of maximal dimension, by the assignment of the highest weight $\lambda$ to the orbit $\mathcal{O}_\lambda$ through $\lambda$; the representation is realised on the space of holomorphic sections of a line bundle over the orbit, the **Borel--Weil realisation**, and the character is given by the Weyl character formula as the integral over the orbit.

*Proof (statement).* The integral orbits are the orbits of the coadjoint action passing through an integral element of $\mathfrak{g}^{*}$, and they are the maximal-dimensional orbits; the Borel--Weil realisation is the induction in the holomorphic category from a Borel subgroup, and its identification with the highest weight representation is the Borel--Weil theorem. The detailed proof is in the references, and the compact representation theory is also in *Unitary Representations of a Lie Group*.

### The General Case and the Obstructions

**Proposition.** For an arbitrary connected Lie group the orbit method is not exact: there are coadjoint orbits carrying no unitary representation, orbits carrying several, and unitary representations belonging to no orbit, and the method requires the additional condition of the integrality of the orbit and the existence of a real polarisation. The method nevertheless gives a complete answer for the type I exponential groups, a parametrisation of the tempered dual by the orbits of maximal dimension, and the guiding picture for the general case.

*Proof.* The counterexamples are the standard ones of the theory, in which the orbit method fails for a non-exponential group; the tempered statement is the characterisation of the tempered representations by the growth of the matrix coefficients, which corresponds to the maximal dimension of the orbit. The account is in the references.

## The Moment Map and the Convexity

### The Moment Map

**Theorem.** Let $\mathcal{O}_\zeta\subseteq\mathfrak{g}^{*}$ be a coadjoint orbit with the KKS form $\omega_\zeta$. The inclusion $\mathcal{O}_\zeta\hookrightarrow\mathfrak{g}^{*}$ is equivariant for the coadjoint action and is a **moment map**: for every $X\in\mathfrak{g}$ the function $\mu_X(\eta) = \langle\eta,X\rangle$ on the orbit has Hamiltonian vector field the fundamental vector field of $X$, that is

$$
d\mu_X = \omega_\zeta(X_{\mathcal{O}},\cdot) , \qquad X_{\mathcal{O}}(\eta) = -\operatorname{ad}^{*}_{X}\eta ,
$$

so the orbit is a homogeneous Hamiltonian $\mathfrak{g}$-space, and the moment map is unique up to the addition of a constant on the central directions.

*Proof.* The derivative of $\mu_X$ at $\eta$ in the direction $Y_{\mathcal{O}}(\eta) = -\operatorname{ad}^{*}_{Y}\eta$ is $\langle-\operatorname{ad}^{*}_{Y}\eta,X\rangle = \langle\eta,[Y,X]\rangle$, which is $\omega_\zeta(Y_{\mathcal{O}},X_{\mathcal{O}})$ by the definition of the KKS form; the identification of the Hamiltonian field follows, and the equivariance is the invariance of the form.

### The Convexity Theorem

**Theorem (Kostant).** Let $G$ be compact and connected, let $\mathrm{T}\subseteq\mathfrak{g}$ be a Cartan subalgebra and let $W$ be the Weyl group. For a coadjoint orbit $\mathcal{O}_\lambda$ the projection onto the dual of the Cartan subalgebra is the convex hull of the Weyl-group orbit of $\lambda$,

$$
\boxed{\;\operatorname{pr}_{\mathrm{T}^{*}}(\mathcal{O}_\lambda) = \operatorname{conv}\bigl(W\cdot\lambda\bigr)\;} ,
$$

a convex polytope whose vertices are the weights $w\lambda$; the orbit is the orbit of an integral weight exactly when it is the orbit of an irreducible representation, and the weight polytope is the moment polytope of that representation.

*Proof.* The projection is invariant and its extreme points are the images of the fixed points of the maximal torus, which are the weights $w\lambda$; the Atiyah--Guillemin--Sternberg convexity theorem for the torus action gives the convexity, and the reduction to the torus is the restriction of the moment map; the integrality is the Borel--Weil condition, which characterises the orbits of the representations.

**Corollary.** For a compact group the orbit method is the Borel--Weil realisation: the irreducible unitary representations correspond to the integral coadjoint orbits, the orbit is the flag manifold $G/B$ of the Borel subgroup, and the Weyl character formula is the Fourier transform of the invariant measure on the orbit; the dimension of the representation is the symplectic volume of the orbit divided by the volume of the maximal torus.

*Proof.* The correspondence is the Borel--Weil theorem, the identification of the orbit with $G/B$ is the transitivity of the coadjoint action on the integral orbits, and the character formula is the Kirillov formula evaluated on the class functions; the volume statement is the integrality of the form on the lattice and the Weyl dimension formula.

## Examples

### The Heisenberg Group

For the three-dimensional Heisenberg group the coadjoint orbits are the points of the centre-annihilator plane and the planes $\langle\zeta,Z\rangle = c\neq0$; the orbit with $c$ the nonzero central value is a plane of dimension two, its polarisation is the span of $X$ and $Z$, and the induced representation is the infinite-dimensional Schrödinger representation acting on $L^2(\mathbb{R})$; the point orbits give the characters of the abelian quotient, so the unitary dual is the line of the infinite-dimensional representations together with the plane of the characters.

### The Affine Group

For the affine group of the line with the algebra $[A,B] = B$, the coadjoint orbits are the two open half-lines and the family of points on the fixed line; the orbit method gives the two infinite-dimensional representations of the principal series from the half-lines and the characters from the points, which is the exact unitary dual of the group.

### The Rotation Group

For $G = SU(2)$ the integral coadjoint orbits are the spheres about the origin in the dual of the algebra, each with the symplectic form proportional to the area form; the Borel--Weil realisation on the holomorphic sections gives the irreducible representation of highest weight the radius of the sphere, and the Weyl character formula is the integral over the sphere; the example is the compact instance of the correspondence and the one in which it is a theorem of algebraic geometry.

### The Failure

For a semisimple group with a non-compact Cartan subgroup the orbit method is not exact: the coadjoint orbits are the unions of the sheets of the real forms, the integral orbits give the discrete series, but the representations of the complementary series belong to no single orbit; the exact description is the Harish-Chandra theory and the Langlands classification of *Unitary Representations of a Lie Group*, and the orbit picture remains as the organisation of the tempered dual.

## Summary

The **coadjoint action** of a Lie group on the dual of its Lie algebra has orbits that carry a canonical invariant symplectic form, the **KKS form**, defined by $\omega_\zeta(\operatorname{ad}^{*}_X\zeta,\operatorname{ad}^{*}_Y\zeta) = \langle\zeta,[X,Y]\rangle$; the inclusion of the orbit in the dual is a moment map, and the invariants of the enveloping algebra are constant on each orbit. A **polarisation** of $\zeta$ is a maximal isotropic subalgebra containing the stabiliser, and the functional $\chi_\zeta(X) = 2\pi i\langle\zeta,X\rangle$ is then a character of the corresponding subgroup, so the induced representation $\operatorname{Ind}_P^G\chi_\zeta$ is defined; the **orbit method** of Kirillov states that for a connected simply connected nilpotent group this representation is irreducible, independent of the polarisation, and that the assignment of the orbit to the representation is a bijection onto the unitary dual, with the **character formula** expressing the character as the Fourier transform of the Liouville measure of the orbit. The method is exact for the exponential solvable groups, where the Pukanszky condition decides the irreducibility, and for compact groups it becomes the Borel--Weil realisation of the irreducible representations on the integral orbits with the Weyl character formula; for a general group the method is not exact, and the failures are the orbits with no representation, the representations on several orbits and the representations on no orbit, the tempered dual being the part described by the orbits of maximal dimension. The symplectic and the quantisation geometry of the orbits as objects of study belong to Part IV.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\operatorname{Ad}^{*}_g\zeta$ | the coadjoint action on $\mathfrak{g}^{*}$ |
| $\mathcal{O}_\zeta$ | the coadjoint orbit through $\zeta$ |
| $G_\zeta$, $\mathfrak{g}_\zeta$ | the stabiliser of $\zeta$ in the group and in the algebra |
| $\omega_\zeta$ | the KKS symplectic form on the orbit |
| $B_\zeta(X,Y) = \langle\zeta,[X,Y]\rangle$ | the alternating form of the polarisation |
| $\mathfrak{p}$ | a polarisation, maximal isotropic containing $\mathfrak{g}_\zeta$ |
| $\chi_\zeta(X) = 2\pi i\langle\zeta,X\rangle$ | the character of the polarisation subgroup |
| $\pi_\zeta = \operatorname{Ind}_P^G\chi_\zeta$ | the representation of the orbit |
| $\operatorname{tr}\pi_\zeta(f) = \int_{\mathcal{O}_\zeta}\mathcal F f\,d\beta/(2\pi)^n$ | the Kirillov character formula |
| Pukanszky condition | the closedness of the orbit of $P$, the irreducibility criterion |

## Further Reading

- Alexandre A. Kirillov, *Lectures on the Orbit Method* (American Mathematical Society, 2004), for the orbit method, the polarisations and the character formula.
- Alexandre A. Kirillov, *Elements of the Theory of Representations* (Springer, 1976), for the nilpotent case and the orbit bijection.
- Michel Duflo, "Théorie de Mackey et méthode des orbites", in *Analyse Harmonique sur les Groupes de Lie* (Springer Lecture Notes in Mathematics 880, 1981), for the extension of the method to the general case.
- Jean-Marie Souriau, *Structure of Dynamical Systems* (Birkhäuser, 1997), for the moment map and the symplectic structure of the orbits.
- David A. Vogan, *Unitary Representations of Reductive Lie Groups* (Princeton University Press, 1987), for the orbit picture of the unitary dual and the tempered representations.
