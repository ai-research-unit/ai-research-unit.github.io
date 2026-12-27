# __The Celestial Sphere of the N-Null Cone: Null Directions, Chirality and the Phase (simplified)__

----> <a href="../articles_physics/the-celestial-sphere-of-the-n-null-cone-null-directions-chirality-and-the-phase.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A massless element is a point of the celestial sphere together with a phase — the point is its direction, the phase is the little-group $\mathrm{U}(1)$ (the rotation about the propagation direction) that the helicity weights, and the norm, being zero, has removed only the scale.

## The Load-Bearing Ideas

### 1. The N-null cone of the algebra is the light cone of the material sector

The N-null cone $\mathcal N$ is the zero set of the biquaternion norm,

$$
\langle\tilde{Q}\rangle_{\natural}=\tilde{Q}\tilde{Q}^{\natural}=Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}=0,
$$

and its nonzero elements are exactly the *zero divisors* of the algebra, the elements whose matrix image $\mathsf{M}_2(\tilde{Q})$ has rank one. The cone is written $\mathcal N$; the letter $\mathcal C$ is kept for the celestial sphere, which is its projectivisation and not the cone itself. On the material sector $\mathbb{B}_{\Phi}$, with $\tilde R_\Phi=i r'_t\,e_t+r_x\vec e_x+r_y\vec e_y+r_z\vec e_z$, the norm is the interval,

$$
\langle\tilde R_\Phi\rangle_{\natural}=-{r'_t}^{2}+\lvert r_x\vec e_x+r_y\vec e_y+r_z\vec e_z\rvert^{2},
$$

so the N-null cone of the algebra restricts to the *light cone* of the material sector and its nonzero elements are the lightlike four-vectors. It is a real three-dimensional cone in the four real dimensions of the sector, regular away from the single point at the origin.

### 2. The projectivisation is the celestial sphere

Two nonzero N-null elements define the *same direction* when one is a nonzero scalar multiple of the other; the set of directions is the projectivisation of the N-null cone, and on the material sector it is a two-dimensional sphere,

$$
\mathcal C=\mathbb{P}(\mathcal N)=\bigl\{\text{null directions of }\mathbb{B}_{\Phi}\bigr\}\cong S^{2},
$$

the *celestial sphere* of the light cone: the sphere of lightlike directions at a point, the sphere a photon's momentum points along, swept by the two angles $(\theta,\theta_{\mathrm{azm}})$. The Lorentz group acts on it transitively — the future lightlike directions form one orbit of the proper orthochronous group, the past directions the other, and time reversal exchanges them — so no direction is preferred, which is the statement that the sphere is a single orbit. A massless element is determined by its direction and its scale, and the scale is not a Lorentz datum of the direction; so the sphere, and not the cone, is the Lorentz-homogeneous object.

### 3. Complexified, the cone carries two chiral spheres

Over $\mathbb{C}$ the N-null cone is a complex three-dimensional cone in $\mathbb{B}\cong\mathbb{C}^{4}$, and its projectivisation is a quadric in projective three-space, the *Segre quadric*

$$
\mathbb{P}^{1}\times\mathbb{P}^{1}\subset\mathbb{P}^{3},
$$

whose two rulings are the two families of chiral spinor lines. The projectivisation is thus a product of two complex projective lines, the two *chiral celestial spheres*, and the two rulings are the two chiral spinor families. The relation between the two pictures is a real slice: the two chiral spheres of the complex cone are complex conjugates of one another, and the real celestial sphere of the material sector is their diagonal, the fixed set of the conjugation — so the real sphere $S^{2}$ is one sphere, the complex cone carries two, and the pair of them, not the one, is what the complexified cone projectivises to. The complex cone also comes with a circle bundle of its own: its *link* in the unit sphere is an $S^{1}$-bundle over the pair of chiral spheres,

$$
S^{1}\longrightarrow L\longrightarrow S^{2}\times S^{2},
$$

so over the complexified cone the phase is a circle over the two spheres together, whereas over the real sphere the phase is the circle of the Hopf fibration.

### 4. In spinor coordinates the sphere is a spinor up to phase

An N-null element of the material sector, carried to the informational sector by the central rotation, $\tilde H_\Psi=-i\tilde P_\Phi\in\mathbb{B}_\Psi$, is a rank-one Hermitian element, and a *positive* one is a product of a spinor with its conjugate,

$$
\tilde\Pi_{\mathrm{id},\zeta}=\zeta\,\zeta^{\dagger},\qquad \zeta\in\mathbb{C}^{2},
$$

of rank one exactly when $\zeta\neq0$, and idempotent when $\zeta$ is normalised. The sign is the direction of time: a future-pointing N-null element gives a positive-semidefinite matrix, a past-pointing one its negative, so the two orbits of the sphere are the two signs, and the positive case is the one the spinor-helicity factorisation uses.

The *direction* depends on the spinor only through its *ray*: replacing $\zeta$ by $\exp(i\theta_{\mathrm{cen}})\zeta$ multiplies $\zeta\zeta^{\dagger}$ by $\exp(i\theta_{\mathrm{cen}})\exp(-i\theta_{\mathrm{cen}})=1$ and leaves the element unchanged, so the direction is a spinor up to a phase, and

$$
\mathcal C\cong\mathbb{CP}^{1}\cong S^{2}.
$$

This is the standard identification of the Riemann sphere with the celestial sphere: $\zeta$ is a pair of complex numbers, its ray a point of $\mathbb{CP}^{1}$, and the transition between the two presentations is the stereographic projection of the sphere.

### 5. The little group attaches the phase, and helicity is its weight

A null direction is fixed by a subgroup of the Lorentz group, its *little group*, and that group is what attaches the phase to the point. On the spinor the direction is invariant under $\zeta\mapsto\exp(i\theta_{\mathrm{cen}})\zeta$, the compact $\mathrm{U}(1)$ part of the little group; a massless field of *helicity* $h$ transforms under that phase by

$$
\zeta\longmapsto\exp(i\theta_{\mathrm{cen}})\zeta,\qquad \text{the field}\longmapsto\exp(ih\theta_{\mathrm{cen}})\,\text{the field},
$$

so the helicity is the *weight* of the central $\mathrm{U}(1)$ carried at the point of the sphere.

The full little group of a null direction is $ISO(2)$, the semidirect product of the phase with two null translations, and the sphere is the base of the compact part alone. The translations shift the spinor representative along a null direction and leave the momentum and the point of the sphere fixed; they are represented by nilpotent operators and annihilate a state of finite helicity — which is why helicity is the only little-group label the sphere carries, the non-compact translations acting trivially on physical states. The nilpotent stratum of the cone is the element-level counterpart of that translation part: it is not a point of the sphere and not a direction, it has no scale and no phase to attach, and the sphere, which carries directions, does not reach it.

### 6. The reading

The sphere is the *sky of a photon*: the direction of propagation is a point of $S^{2}$, the two helicities are the two weights of the phase over that point, and the transitive Lorentz action on the sphere is the statement that no direction is preferred. The the two values make the statement spinorial: the complexified sphere is the product of the two chiral spheres, and a massless field of definite value lives on one of the two rulings while the real, physical directions are the diagonal on which the two are conjugate.

## What the Reading Does Not Claim

- The celestial sphere is not something the algebra adds to relativity: the sphere of lightlike directions is standard, met by every four-dimensional treatment of the N-null cone; the article records its place in the algebra, not a new result.
- The sphere does not derive the massless condition: the cone marks the massless shell and does not choose it; the sphere is the geometry of the marking.
- The article does not own the metric, the bundle or the little group: the Fubini–Study line element, the Hopf fibration with its winding numbers and the helicity weights are delegated by name.
- The direction datum and the phase are not independent in every representation: the spinor presentation ties them — the direction is the ray, the phase the remaining freedom of the representative — and the article states the tie rather than a product decomposition.

## Five-Sentence Summary

1. The N-null cone of the biquaternion norm is the zero-divisor cone, and on the material sector it is the light cone of the material geometry.
2. Its directions, the N-null elements up to nonzero scale, form the celestial sphere $\mathcal C\cong S^{2}$, on which the Lorentz group acts transitively with future and past directions as the two orbits.
3. Complexified, the projective N-null cone is the Segre quadric $\mathbb{P}^{1}\times\mathbb{P}^{1}$, the product of the two chiral celestial spheres whose real diagonal is the physical sphere and whose rulings are the two chiral spinor families.
4. In spinor coordinates a null Hermitian element is $\tilde\Pi_{\mathrm{id},\zeta}=\zeta\zeta^{\dagger}$, its direction is the ray of $\zeta$, and the sphere is $\mathbb{CP}^{1}$.
5. The little group of a direction contributes a $\mathrm{U}(1)$ phase whose weight is the helicity, with the null translations acting trivially, so a massless element is a point of the sphere together with a phase.

## One-Sentence Version

The projective N-null cone is the celestial sphere of light directions, and a massless element is one point of it together with the little-group phase whose weight is the helicity.

## What This Simplification Omits

- The cross-references to the Hopf-fibration, Fubini–Study, helicity and null-four-momentum articles, the discussion of the sphere's complex geometry beyond the Segre quadric, and the Summary of Notation and Further Reading.

Kept: the norm's zero set in all four components; the rank-one zero-divisor statement; the $\mathcal N$ versus $\mathcal C$ convention; the material interval with ${r'_t}$ and the vector part; the light-cone restriction, the dimension count and the origin; the direction-up-to-scale definition and $\mathbb{P}(\mathcal N)\cong S^{2}$ with both angles; the transitive action, the two orbits and time reversal; the scale-is-not-a-Lorentz-datum statement; the complexification with $\mathbb{B}\cong\mathbb{C}^{4}$; the Segre quadric with both rulings; the conjugate chiral spheres and the real diagonal; the link bundle $S^{1}\to L\to S^{2}\times S^{2}$; $\tilde H_\Psi=-i\tilde P_\Phi$ and the rank-one Hermitian element; $\zeta\zeta^{\dagger}$ with the rank and idempotence conditions; the time-direction sign with the positive-semidefinite case; the ray argument with $\exp(\pm i\theta_{\mathrm{cen}})$; $\mathbb{CP}^{1}\cong S^{2}$ and the stereographic transition; the little group's $\mathrm{U}(1)$ with the helicity weight law for both spinor and field; $ISO(2)$ with the null translations, the nilpotent operators and the annihilation of finite-helicity states; the nilpotent stratum's exclusion from the sphere; the photon-sky reading; the chirality reading; and all four disclaimers.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the null direction of the sphere's point, and the projection read is the chirality. The two future rays along that axis are the N-null elements $\tilde{\mathcal L}_{\Phi,+}=i\tilde\Pi_{\mathrm{id},++}=\tfrac12(i e_t-\vec u_{\mathrm r}),\quad \tilde{\mathcal L}_{\Phi,-}=i\tilde\Pi_{\mathrm{id},--}=\tfrac12(i e_t+\vec u_{\mathrm r})$, with vanishing natural norm; the point of the sphere named by $\vec u_{\mathrm r}$ is the ray $\tilde{\mathcal L}_{\Phi,-}=i\tilde\Pi_{\mathrm{id},--}$ up to scale, and the opposite point is the other ray. The identity of the two rays with the two projectors is the multiplication by $i$ written above.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
