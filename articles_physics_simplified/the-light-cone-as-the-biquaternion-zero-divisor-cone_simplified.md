# __The Light Cone as the Biquaternion Zero-Divisor Cone (simplified)__

----> <a href="../articles_physics/the-light-cone-as-the-biquaternion-zero-divisor-cone.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The set on which the biquaternion norm vanishes is exactly the set of zero divisors, and on the real material slice that set is the light cone of Minkowski space — so the interval is not imported into the algebra and made to vanish, it *is* the algebra's own quadratic form, and its vanishing is the boundary of invertibility.

**Symbols:** $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ with $\tilde Q=Q_te_t+Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$, $Q_\imath$ complex; $\langle\tilde Q\rangle_{\natural}=\tilde Q\tilde Q^{\natural}=Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}$ the biquaternion norm, with $\tilde Q^{\natural}$ the quaternion conjugate; $\mathcal Z$ the zero set, origin removed; $\mathbb{B}_C=\mathrm{span}_\mathbb{R}\{e_t,ie_t\}$ the complex scalar line, $\mathbb{B}_H$ the real quaternions, $\mathbb{B}_\Phi$ the material slice $\tilde R_\Phi=ir'_te_t+r_x\vec e_x+r_y\vec e_y+r_z\vec e_z$, $\mathbb{B}_\Psi$ the Hermitian slice $\tilde H_\Psi=h_te_t+i\vec h_\Psi$; $\tilde\Pi_{\mathrm{id}}(\vec u)=\frac12(e_t+i\vec u)$ the idempotent along a real unit $\vec u$; $\Box_\Phi=\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}=\Delta_\Phi-\partial^{2}/\partial r_t'^{2}$ the d'Alembertian; $\tilde P_\Phi=i\omega e_t+2\pi\vec\nu_\Phi$ a four-wavevector; $\tilde U$ a rotor, $\tilde U\tilde U^{\natural}=e_t$, acting by $\tilde Q\mapsto\tilde U\tilde Q\tilde U^{*}$; $C$ the cone of squares.

## The Load-Bearing Ideas

### 1. The norm, the zero set and the algebra's non-division

$\langle\tilde Q\rangle_{\natural}=\tilde Q\tilde Q^{\natural}=Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}$ is a nondegenerate complex quadratic form on $\mathbb{C}^{4}$, the determinant of the matrix realisation and the quadratic invariant of the algebra; its zero set $\mathcal Z=\{\tilde Q\ne0:\langle\tilde Q\rangle_{\natural}=0\}$ is a complex cone of complex dimension three with the origin removed. Because the form is isotropic the algebra is split by it, and the elements of $\mathcal Z$ are exactly the zero divisors: a nonzero $\tilde Q$ has vanishing norm if and only if it annihilates some nonzero element — this is the precise sense in which $\mathbb{B}$ is not a division algebra.

### 2. Two families, separated by the scalar part

Pure family: if $Q_t=0$ then $\tilde Q=\vec Q$ is a pure vector and boxed $\tilde Q^{2}=\vec Q\vec Q=-\vec Q\cdot\vec Q=-\langle\tilde Q\rangle_{\natural}=0$, using $\vec Q\vec Q=-\vec Q\cdot\vec Q+\vec Q\times\vec Q$ with $\vec Q\times\vec Q=0$; a pure zero divisor is nilpotent, and these form the nilpotent cone. Non-pure family: if $Q_t\ne0$ write $\tilde Q=Q_t(e_t+\vec w)$ with $\vec w=\vec Q/Q_t$, so $\langle\tilde Q\rangle_{\natural}=Q_t^{2}(1+\vec w\cdot\vec w)$ vanishes exactly when $\vec w\cdot\vec w=-1$, equivalently $\vec w^{2}=+e_t$; then $\tilde Q^{2}=Q_t^{2}(e_t+2\vec w+\vec w^{2})=2Q_t\tilde Q$, boxed, which says $\tilde\Pi_{\mathrm{id}}=\tilde Q/(2Q_t)$ is idempotent and nonzero. So the nonzero complex multiples of idempotents are exactly the non-pure zero divisors, the standard one being $\tilde\Pi_{\mathrm{id}}(\vec u)=\frac12(e_t+i\vec u)$ with real unit $\vec u$, for which $\langle\tilde\Pi_{\mathrm{id}}\rangle_{\natural}=\frac14(1-\vec u\cdot\vec u)=0$ and $\tilde\Pi_{\mathrm{id}}^{2}=\frac14(e_t+2i\vec u+e_t)=\tilde\Pi_{\mathrm{id}}$. The families are disjoint, since the vanishing of the scalar part separates them, and they exhaust the zero divisors. A null element of the non-pure family obeys the pacwoman rule, $(i\vec u)(e_t+i\vec u)=(e_t+i\vec u)(i\vec u)=e_t+i\vec u$ — in the material sector $\vec u_\Phi(i+\vec u_\Phi)=i(i+\vec u_\Phi)=(i+\vec u_\Phi)\vec u_\Phi$ — a null element absorbing a factor matched to its own direction.

### 3. Which slices meet the cone

$\mathbb{B}_C$ and $\mathbb{B}_H$ are division subalgebras and meet $\mathcal Z$ only at the origin: on $\mathbb{B}_C$ a general element is $(a+ib)e_t$ with norm $(a+ib)^{2}$, nonzero unless the element vanishes. On the material slice $\mathbb{B}_\Phi$ the norm is $(ir'_t)^{2}+r_x^{2}+r_y^{2}+r_z^{2}=-r_t'^{2}+r_x^{2}+r_y^{2}+r_z^{2}$, so its vanishing locus is the light cone of Minkowski space; for a nonzero null element with $r'_t\ne0$, writing the vector part as $r'_t\vec u_x$ gives $\tilde R_\Phi=ir'_t(e_t-i\vec u_x)=2ir'_t\tilde\Pi_{\mathrm{id}}(-\vec u_x)$ — every future or past null point of the real material slice is a real multiple of an idempotent, so the material cone is the non-pure family realised over the reals. On the Hermitian slice $\mathbb{B}_\Psi$ the norm is $h_t^{2}-\vec h_\Psi^{2}$, and its vanishing set is the corresponding cone there. The distribution is forced by the topology of the four real slices: the two division slices are anisotropic, and the two on which $i$ appears with a relative sign carry cones.

### 4. The d'Alembertian is the norm of the gradient, and null is dispersionless

$\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}=(\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi=\Delta_\Phi-\partial^{2}/\partial r_t'^{2}=:\Box_\Phi$, the cross terms cancelling and the spatial part giving $+\sum_\imath\partial^{2}/\partial R_\imath^{2}$ because $(\tilde\nabla_\Phi)^{\natural}$ carries a minus sign that combines with $\vec e_\imath^{2}=-e_t$. For $\tilde P_\Phi=i\omega e_t+2\pi\vec\nu_\Phi$ the norm is $-\omega^{2}+4\pi^{2}\nu_\Phi^{2}$, and for a plane wave $Ξ=f(s)$ with $s=\mathrm{Sc}(\tilde P_\Phi\tilde Q^{\natural})=-\omega r'_t+2\pi\vec\nu_\Phi\cdot\vec r$ the chain rule gives $\Box_\Phi f(s)=[-\omega^{2}+4\pi^{2}\nu_\Phi^{2}]\frac{d^{2}f}{ds^{2}}(s)=\langle\tilde P_\Phi\rangle_{\natural}\frac{d^{2}f}{ds^{2}}(s)$ since $s$ is linear and $\Box_\Phi s=0$; hence boxed $\Box_\Phi f(s)=0$ for every smooth $f$ if and only if $\langle\tilde P_\Phi\rangle_{\natural}=0$. A four-wavevector supports a dispersionless wave precisely when it is null, and the null condition is the zero-divisor condition; the wave travels on the cone for that reason. A superposition $Ξ=\exp(is_1)+\frac12\exp(is_2)+\frac13\exp(is_3)$ with $\vec\nu_1=(1,0,0)$, $\vec\nu_2=(0,1,0)$, $\vec\nu_3=(0.6,0.8,0)$ and $\omega_i= \lvert2\pi\vec\nu_i\rvert$ gives $\lvert\Box_\PhiΞ\rvert\sim10^{-8}$ at the finite-difference resolution used, i.e. zero, so the cross terms between modes also cancel.

### 5. Invariance: the cone is intrinsic

A rotor is a unit-norm biquaternion $\tilde U\tilde U^{\natural}=e_t$ acting by $\tilde Q\mapsto\tilde U\tilde Q\tilde U^{*}$, and boxed $\langle\tilde U\tilde Q\tilde U^{*}\rangle_{\natural}=\langle\tilde U\rangle_{\natural}\langle\tilde Q\rangle_{\natural}\langle\tilde U^{*}\rangle_{\natural}=\langle\tilde Q\rangle_{\natural}$ by multiplicativity with both outer norms equal to $1$. So the action carries null to null and timelike or spacelike to itself, and the cone has an intrinsic characterisation — it is the set where the norm vanishes — which is why it is a physical object and not a coordinate artefact.

### 6. Three guises, the cone of squares, and the boundary

The same set appears in momentum space, where $\tilde P_\Phi=iE e_t+\vec p$ is null when $E= \lvert\vec p\rvert$, the massless shell; in field space, where the field-strength biquaternion $\tilde F=i\vec E-\vec B$ is a pure vector and so has $\langle\tilde F\rangle_{\natural}=\langle\tilde F,\tilde F\rangle_{\natural}$, its nullness being the radiative case with both invariants vanishing; and in wave space, where nullness is dispersionlessness. The cone also comes from the cone of squares: on the Hermitian sector the symmetrised plain product has a cone $C$, and $\mathcal Z\cap\mathbb{B}_\Phi=i(\partial C\cup\partial(-C))$ — the vanishing surface is the boundary of an object defined by a product and by no form, a symmetric cone whose two nappes the material slice meets. Finally the name records the boundary property: $\tilde Q$ is invertible exactly when $\langle\tilde Q\rangle_{\natural}\ne0$, with $\tilde Q^{-1}=\tilde Q^{\natural}/\langle\tilde Q\rangle_{\natural}$ and $\tilde Q\tilde Q^{-1}=\tilde Q\tilde Q^{\natural}/\langle\tilde Q\rangle_{\natural}=e_t$, the same expression serving as right inverse. A massive particle has $\langle\tilde P_\Phi\rangle_{\natural}=-m^{2}\ne0$, so its momentum is invertible and its wave is subluminal; the photon sits on the cone.

### 7. The cone as a horizon

The Unruh article asks whether the zero divisors, which have no inverse, supply a *derivation* of the temperature rather than only its description. Three parts of that question are algebraic and one is not. The defining property is exact: $\langle\tilde Q\rangle_{\natural}=\det\mathsf M_2(\tilde Q)$, so the cone is the singular locus, and on a zero divisor multiplication has a nontrivial kernel. The count is the slice's: one complex equation gives real codimension two on the algebra, and on the material slice, where the norm is real, one real equation gives the three-dimensional light cone with the apex as its only point stratum. The flow is there too: invariance under the rotor congruence and linearity of the map carry a ruling to a ruling, and every ruling is null, which is the property a horizon's generators have. What the cone does not carry is the normalisation: a level set of a quadratic form fixes the locus and the orbits and not the rate, and a dimensionless algebra fixes no scale. So the degeneracy derives the shape of the statement and imports exactly one rate — $\kappa$, and hence $\kappa/2\pi$ if the imported scale is the surface gravity, or a computable multiple of it if the orbit normalises itself.

## What the Algebra Supplies and What Is Standard

Supplied by the algebra: the identification of the interval with the biquaternion norm and hence of the light cone with the zero set; the criterion that non-pure zero divisors are exactly the multiples of idempotents; the nilpotency of the pure ones; and the d'Alembertian as the norm of the gradient. Standard physics transcribed: the light-cone structure of Minkowski space, the dispersion relation $\omega= \lvert2\pi\vec\nu_\Phi\rvert$, and the classification of the electromagnetic field as null or radiative when both invariants vanish. Interpretation: reading the material cone as physical causal structure, and its zero-divisor character as the boundary of the invertible sector, is the framework's structural hypothesis.

## Five-Sentence Summary

1. The biquaternion norm is a complex quadratic form whose zero set is exactly the zero divisors.
2. The zero divisors split into nilpotent pure vectors and nonzero multiples of idempotents, separated by the scalar part.
3. On the material slice the zero set is the light cone, and the division slices carry none.
4. The d'Alembertian is the norm of the gradient, so a null four-wavevector supports a dispersionless wave.
5. Rotor conjugation preserves the norm, making the cone intrinsic, and vanishing norm is exactly the boundary of invertibility.

## One-Sentence Version

The light cone is the vanishing set of the biquaternion norm, which is also the zero-divisor set, the locus of dispersionless propagation, and the boundary between invertible and non-invertible elements.

## What This Simplification Omits

- The open questions on the manifold structure of $\mathcal Z$; the full account of the cone of squares; the notation table and further reading.

Kept: the claim; the symbol list; the norm and zero set; both zero-divisor families with their boxed identities and the pacwoman rule; the four slices and the material identification with idempotent multiples; the d'Alembertian, the plane-wave derivation, the boxed equivalence and the $10^{-8}$ superposition check; rotor invariance; the three guises, the cone of squares identity and the inverse formula; the supplied-versus-standard split; and the horizon section with its determinant reading, the codimension count, the ruling argument and the normalisation gap.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the null generator of the cone, and the projection read is the side of the cone.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},\pm}=\tfrac12(e_t\pm i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},\pm}=\tfrac12(i\vec u_{\mathrm r1}\mp\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},\pm}^{2}=0$ and $\vec\Pi_{\mathrm{nil},\pm}\vec\Pi_{\mathrm{nil},\mp}=\tilde\Pi_{\mathrm{id},\pm}$, and $\{\vec\Pi_{\mathrm{nil},+},\vec\Pi_{\mathrm{nil},-}\}=\tilde\Pi_{\mathrm{id},+}+\tilde\Pi_{\mathrm{id},-}=e_t$ is the sum of the two products; they cut the ideals $S_\pm=\mathbb{B}\tilde\Pi_{\mathrm{id},\pm}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},+}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
