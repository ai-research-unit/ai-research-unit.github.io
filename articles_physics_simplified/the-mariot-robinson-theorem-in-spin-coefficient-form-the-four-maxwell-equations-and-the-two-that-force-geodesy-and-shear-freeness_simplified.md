# __The Mariot–Robinson Theorem in Spin-Coefficient Form: The Four Maxwell Equations, and the Two That Force Geodesy and Shear-Freeness (simplified)__

----> <a href="../articles_physics/the-mariot-robinson-theorem-in-spin-coefficient-form-the-four-maxwell-equations-and-the-two-that-force-geodesy-and-shear-freeness.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The Mariot–Robinson theorem is two lines of the Newman–Penrose Maxwell equations. In a tetrad adapted to the principal null direction two of the three field scalars vanish, and two of the four equations collapse to $\kappa\digamma_{\mathrm{mxw},2}=0$ and $\sigma\digamma_{\mathrm{mxw},2}=0$; a non-vanishing amplitude then forces $\kappa=\sigma=0$, which is geodesy and shear-freeness. The other two equations transport the amplitude and carry the expansion as a coefficient, so the theorem constrains the congruence and never its expansion.

**Symbols:** $\vec l,\vec n,\vec m,\bar{\vec m}$ the null tetrad with $\vec l\cdot\vec n=1$, $\vec m\cdot\bar{\vec m}=-1$; $D,\Delta,\delta,\bar\delta$ the directional derivatives; $\digamma_{\mathrm{mxw},0},\digamma_{\mathrm{mxw},1},\digamma_{\mathrm{mxw},2}$ the three Maxwell scalars; $\kappa,\sigma,\rho$ the spin coefficients of geodesy, shear and expansion; $C$ the complex field two-form.

## The Load-Bearing Ideas

### 1. Three scalars, not six components

The field of a null article is a complex two-form. In a frame it has three complex components, $\digamma_{\mathrm{mxw},0}=C_{\vec l\vec m}$, $\digamma_{\mathrm{mxw},1}=\tfrac12(C_{\vec l\vec n}+C_{\vec m\bar{\vec m}})$ and $\digamma_{\mathrm{mxw},2}=C_{\bar{\vec m}\vec n}$, which is six real numbers and matches the count of a real field. If $\vec l$ is the principal direction, the contraction of $C$ with $\vec l$ vanishes, so the first two scalars vanish and only $\digamma_{\mathrm{mxw},2}$ survives.

### 2. The equations are the two-form equations in a frame

$dC=0$ and $d\star C=0$ are eight real equations. Resolved in the frame they become four complex ones, each a directional derivative of one scalar minus another, equated to a linear combination of the three with the twelve spin coefficients as coefficients. The connection terms are the frame projections of $\nabla\vec l$, $\nabla\vec n$, $\nabla\vec m$. Nothing is added by hand.

### 3. The collapse, and the two products

With $\digamma_{\mathrm{mxw},0}=\digamma_{\mathrm{mxw},1}=0$ the first and fourth equations lose their derivative terms and leave $0=-\kappa\digamma_{\mathrm{mxw},2}$ and $0=-\sigma\digamma_{\mathrm{mxw},2}$. A non-zero amplitude forces $\kappa=0$, geodesy, and $\sigma=0$, shear-freeness. This is the theorem.

### 4. The other two equations, and why the expansion is free

The second and fourth equations read $D\digamma_{\mathrm{mxw},2}=(\rho-2\varepsilon)\digamma_{\mathrm{mxw},2}$ and $\delta\digamma_{\mathrm{mxw},2}=(\tau-2\beta)\digamma_{\mathrm{mxw},2}$. They transport the amplitude; $\rho$ is a coefficient and is not constrained. So the theorem says nothing about the value of the expansion, and its magnitude in any example is a separate computation.

### 5. The converse is an existence statement

Every geodesic shear-free null congruence is the principal direction of some null field. The proof integrates the two transport equations, whose integrability is exactly geodesy plus shear-freeness, and the solution is fixed up to one function of one variable — the profile freedom of the Bateman field. It selects no field and no singular locus.

### 6. The sign conventions

Under $\vec l\mapsto-\vec l$ the coefficient $\kappa$ changes sign and the amplitude does not, so the product changes sign as a whole: the vanishing survives any normalisation. The same for $\sigma$. The theorem is a statement about products, which is why it is convention-free.

## The Accounting

| Statement | Status | Where it comes from |
| --- | --- | --- |
| Two of the four equations collapse to products | Derived | the adapted tetrad |
| Non-zero amplitude forces $\kappa=\sigma=0$ | Derived | the two products |
| The expansion is not constrained | Derived | the two transport equations |
| The converse holds locally | Quoted | integrability of the transport pair |
| The theorem says nothing of non-null fields | Stated | a Coulomb field has no principal direction |

## The Last Line

Four complex equations, three scalars, one adapted frame: the theorem is the observation that two of the equations have nothing left on their left-hand sides, and what remains is a product that can vanish only through the coefficient.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Here the declared axis is the principal null direction, and the projection read is the frame in which the tetrad is adapted.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; the null legs of the tetrad are the two combinations $\vec u_t\pm\vec u_{\mathrm r}$ and the complex transverse one $\vec u_{\mathrm r1}+i\vec u_{\mathrm r2}$, which is the tetrad's $\vec m$ up to normalisation.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and cut the ideals $S_\pm$. In the null-field reading of this article the two idempotents are the two rays of the axis, and the two nilpotents are the two transverse directions; the chain that states the identities once and in order is [the particular null direction](the-particular-null-direction-one-declared-axis-its-idempotent-and-the-light-ray-it-names_simplified.html).
