# __The Celestial Sphere of the N-Null Cone: Null Directions, Chirality and the Phase__

----> <a href="../articles_physics_simplified/the-celestial-sphere-of-the-n-null-cone-null-directions-chirality-and-the-phase_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

A massless element of the framework is an element of zero biquaternion norm, and its **direction** is the only datum its norm does not remove. The set of those directions is an object with a name and a long history in the relativity of the N-null cone: the **celestial sphere**. This article gathers the sphere, describes the two values it carries, and records the interpretation that a massless element is a point of the celestial sphere together with a phase. It is deliberately short, because most of the machinery it uses is owned elsewhere: the Hopf bundle and its winding numbers belong to *The Hopf Fibration and the Biquaternion Bundle*, the metric geometry of the sphere to *The Fubini–Study Geometry and the Biquaternion Norm*, the little group and the helicity weights to *Helicity in Biquaternionic Form*, and the photon's nullity to *The Null Four-Momentum: The Cone Derives $c$, the Mass Term Is Added*. What this article owns is the sphere of directions of the N-null cone — its definition inside the algebra, its the two values, and the sentence that says what a massless element physically is.

In the potency vocabulary the N-null cone is $\Sigma_{01}\cup\Sigma_{00}$: the scaled idempotents, with coefficient $\alpha=2Q_t$, and the nilpotents. The sphere of directions is the link of the first family; on the material slice the second is the apex alone.

## The N-Null Cone of the Algebra

The N-null cone $\mathcal N$ is the zero set of the biquaternion norm,

$$
\boxed{\;\langle\tilde{Q}\rangle_{\natural} = \tilde{Q}\tilde{Q}^{\natural} = Q_t^2 + Q_x^2 + Q_y^2 + Q_z^2 = 0\;},
$$

and its nonzero elements are exactly the **zero divisors** of the algebra, the elements whose matrix image $\mathsf{M}_2(\tilde{Q})$ has rank one. The cone is written $\mathcal N$; the letter $\mathcal C$ is kept for the celestial sphere of the next section, which is its projectivisation and not the cone itself. On the material sector $\mathbb{B}_{\Phi}$, with $\tilde R_\Phi = i r'_t\,e_t + r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z$, the norm is the interval,

$$
\langle\tilde R_\Phi\rangle_{\natural} = -{r'_{t}}^2 + |r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z|^2,
$$

so the N-null cone of the algebra restricts to the **light cone** of the material sector, and its nonzero elements are the lightlike four-vectors. The cone is a real three-dimensional cone in the four real dimensions of the sector; it has a single point at the origin and is otherwise regular, and its nonzero elements are the lightlike directions of the material geometry.

## The Projective N-Null Cone: the Celestial Sphere

The cone is a cone over its own directions. Two nonzero N-null elements define the **same direction** when one is a nonzero scalar multiple of the other; the set of directions is the **projectivisation** of the N-null cone, and on the material sector it is a two-dimensional sphere,

$$
\boxed{\;\mathcal{C} \;=\; \mathbb{P}(\mathcal{N}) \;=\; \bigl\{\text{null directions of }\mathbb{B}_{\Phi}\bigr\} \;\cong\; S^2\;},
$$

which is the **celestial sphere** of the light cone: the sphere of lightlike directions at a point, the sphere a photon's momentum points along, swept by the two angles $(\theta,\theta_{\mathrm{azm}})$. The Lorentz group acts on it transitively: the future lightlike directions form one orbit of the proper orthochronous Lorentz group, the past directions the other, and time reversal exchanges the two. No direction is preferred, which is the statement that the sphere is a single orbit. A **massless element** is determined by its direction and its scale, and the scale is not a Lorentz datum of the direction; so the sphere, and not the cone, is the Lorentz-homogeneous object.

## the two values: the Segre Quadric

Over the complex numbers the cone has a second structure, and it is the one the spinors see. Complexifying, the N-null cone of the biquaternion algebra is a complex three-dimensional cone in $\mathbb{B}\cong\mathbb{C}^4$, and its projectivisation is a **quadric in the projective three-space**, the **Segre quadric**

$$
\boxed{\;\mathbb{P}^1\times\mathbb{P}^1 \;\subset\; \mathbb{P}^3\;},
$$

whose two rulings are the two families of chiral spinor lines. This is the projective N-null cone of *The Topology of the Zero-Divisor Cone*, and its projectivisation is a product of two complex projective lines, the two **chiral celestial spheres**, and the two rulings are the two chiral spinor families. The relation between the two pictures is a real slice: the two chiral spheres of the complex cone are complex conjugates of one another, and the real celestial sphere of the material sector is their diagonal, the fixed set of the conjugation. So the real sphere $S^2$ is one sphere and the complex cone carries two, and the pair of them, not the one, is what the complexified cone projectivises to. The complex cone comes with a circle bundle of its own: its **link** in the unit sphere is an $S^1$-bundle over the pair of chiral spheres,

$$
S^1 \;\longrightarrow\; L \;\longrightarrow\; S^2\times S^2,
$$

so that over the complexified cone the phase is a circle over the two spheres together, as *The Topology of the Zero-Divisor Cone* records, whereas over the real sphere the phase is the circle of the Hopf fibration below.

## The Spinor Coordinates

The sphere and the spinors are the same object in two coordinates. An N-null element of the material sector, carried to the informational sector by the central rotation, $\tilde Q_\Psi= -i\tilde P_{\Phi} \in \mathbb{B}_{\Psi}$, is a rank-one Hermitian element, and a **positive** such element is a product of a spinor with its conjugate,

$$
\tilde\Pi_{\mathrm{id},\zeta} = \zeta\,\zeta^{\dagger}, \qquad \zeta \in \mathbb{C}^2,
$$

with $\tilde\Pi_{\mathrm{id},\zeta}$ of rank one exactly when $\zeta\neq0$, and idempotent when $\zeta$ is normalised. The sign is the direction of time: a future-pointing N-null element gives a positive-semidefinite matrix and a past-pointing one gives its negative, so the two orbits of the sphere are the two signs, and the positive case is the one the spinor-helicity factorisation uses (*Helicity in Biquaternionic Form*). The **direction** of $\tilde\Pi_{\mathrm{id},\zeta}$ depends on the spinor only through its **ray**: replacing $\zeta$ by $\exp(i\theta_{\mathrm{cen}})\zeta$ multiplies $\zeta\zeta^{\dagger}$ by $\exp(i\theta_{\mathrm{cen}})\exp(-i\theta_{\mathrm{cen}}) = 1$ and leaves the element unchanged, so the direction is a **spinor up to a phase**, and

$$
\mathcal{C} \;\cong\; \mathbb{C}\mathbb{P}^1 \;\cong\; S^2.
$$

This is the standard identification of the Riemann sphere with the celestial sphere: the spinor $\zeta$ is a pair of complex numbers, its ray is a point of $\mathbb{C}\mathbb{P}^1$, and the transition between the two presentations is the stereographic projection of the sphere. The metric the sphere carries in this presentation, and the transition probability between two of its rays, are *The Fubini–Study Geometry and the Biquaternion Norm*; this article records only the identification of the object.

## The Little Group and the Phase

A null direction is fixed by a subgroup of the Lorentz group, its **little group**, and the little group is what attaches the phase to the point. On the spinor $\zeta$ the direction is invariant under the phase $\zeta\mapsto \exp(i\theta_{\mathrm{cen}})\zeta$, which is the compact $\mathrm{U}(1)$ part of the little group; a massless field of **helicity** $h$ transforms under that phase by

$$
\zeta \;\longmapsto\; \exp(i\theta_{\mathrm{cen}})\zeta, \qquad \text{the field} \;\longmapsto\; \exp(i h\theta_{\mathrm{cen}})\,\text{the field},
$$

so the helicity is the **weight** of the central $\mathrm{U}(1)$ carried at the point of the sphere. The full statement of the little group, the two helicities of the photon and the weights of the massless amplitudes, are *Helicity in Biquaternionic Form*; the bundle the phase describes, the unit spinors over the sphere with fibre a circle, is the Hopf fibration of the algebra, and it is *The Hopf Fibration and the Biquaternion Bundle*. What the celestial sphere supplies here is only the **base**: the point of $S^2$ at which the phase sits.

The null translations and the nilpotent stratum. The full little group of a null direction is $ISO(2)$, the semidirect product of the phase with two null translations, and the sphere is the base of the compact part alone. The translations shift the spinor representative along a null direction and leave the momentum and the point of the sphere fixed; they are represented by nilpotent operators, and they annihilate a state of finite helicity. That is why the helicity is the only little-group label the sphere carries: the non-compact translations act trivially on the physical states. The nilpotent stratum of the cone is the element-level counterpart of this translation part. It is not a point of the sphere and not a direction: it has no scale and no phase to attach, and the sphere, which carries directions, does not reach it.

## The Reading

The interpretation is one sentence and it is the reason the sphere is worth naming. A massless element is a point of the celestial sphere together with a phase: the point is its direction, the phase is the little-group $\mathrm{U}(1)$ the helicity weights, and the norm — which is zero — has removed only the scale. Read physically, the sphere is the **sky of a photon**: the direction of propagation is a point of $S^2$, the two helicities are the two weights of the phase over that point, and the transitive action of the Lorentz group on the sphere is the statement that no direction is preferred. The two values make the statement spinorial: the complexified sphere is the product of the two chiral spheres, and a massless field of definite value lives on one of the two rulings while the real, physical directions are the diagonal on which the two are conjugate.

The interpretation also fixes the boundary of the object. The sphere is the set of **directions** and not of momenta: it carries no scale, and the norm that would give the scale vanishes on all of it. It carries no dynamics: the helicity is a weight, and a weight is a representation datum and not an equation of motion. And it is the **real** light cone's sphere when the physics is the real light cone; the two chiral spheres belong to the complexified cone, and the real diagonal of the pair is the physical sphere. A reader who wants the metric, the bundle or the little group is sent to the three articles that own them; a reader who wants the object and its name has it here.

## What the Reading Does Not Claim

- It does not claim that the celestial sphere is something the biquaternion algebra adds to relativity. The sphere of lightlike directions is standard, and it is met by every four-dimensional treatment of the N-null cone; the article records its place in the algebra and not a new result.
- It does not claim that the sphere derives the massless condition. The cone marks the massless shell and does not choose it, as *The Null Four-Momentum: The Cone Derives $c$, the Mass Term Is Added* records; the sphere is the geometry of the marking, not a derivation of it.
- It does not own the metric, the bundle or the little group. The Fubini–Study line element, the Hopf fibration with its winding numbers, and the helicity weights are delegated by name in the text.
- It does not claim that the direction datum and the phase are independent in every representation. The spinor presentation ties them — the direction is the ray and the phase is the remaining freedom of the representative — and the article states the tie rather than a product decomposition.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the null direction of the sphere's point, and the projection read is the chirality. The two future rays along that axis are the N-null elements $\tilde{\mathcal L}_{\Phi,+}=i\tilde\Pi_{\mathrm{id},++}=\tfrac12(i e_t-\vec u_{\mathrm r}),\quad \tilde{\mathcal L}_{\Phi,-}=i\tilde\Pi_{\mathrm{id},--}=\tfrac12(i e_t+\vec u_{\mathrm r})$, with vanishing natural norm; the point of the sphere named by $\vec u_{\mathrm r}$ is the ray $\tilde{\mathcal L}_{\Phi,-}=i\tilde\Pi_{\mathrm{id},--}$ up to scale, and the opposite point is the other ray. The identity of the two rays with the two projectors is the multiplication by $i$ written above.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the Peirce basis, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction.html); this section is its instance in the present article and cites it rather than re-deriving it.

## Summary

The N-null cone of the biquaternion norm is the zero-divisor cone, and on the material sector it is the light cone. Its **directions**, the N-null elements up to scale, form the **celestial sphere** $\mathcal{C}\cong S^2$, the sphere of lightlike directions. Complexified, the projective N-null cone is the **Segre quadric** $\mathbb{P}^1\times\mathbb{P}^1$, the product of the two **chiral celestial spheres**, whose real diagonal is the physical sphere; the two rulings are the two chiral spinor families. In spinor coordinates a null Hermitian element is $\tilde\Pi_{\mathrm{id},\zeta} = \zeta\zeta^{\dagger}$, its direction is the **ray** of $\zeta$, and the sphere is $\mathbb{C}\mathbb{P}^1$, with the metric and the transition probability delegated to the Fubini–Study article. The little group of a direction is a $\mathrm{U}(1)$ phase, the **helicity** is the weight of that phase, and the bundle it describes is the Hopf fibration of the algebra. The interpretation is that a massless element is a point of the celestial sphere together with a phase: the point is the direction, the phase is the helicity's $\mathrm{U}(1)$, and the norm, being zero, has removed only the scale.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\langle\tilde{Q}\rangle_{\natural} = \tilde{Q}\tilde{Q}^{\natural}$ | the biquaternion norm; $\langle\tilde{Q}\rangle_{\natural}=0$ is the N-null cone |
| $\mathbb{B}_{\Phi}$ | the material sector, $\tilde R_\Phi = i r'_t\,e_t + r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z$ |
| $\mathcal{C} \cong S^2$ | the celestial sphere, the null directions up to scale |
| $\mathbb{P}^1\times\mathbb{P}^1$ | the Segre quadric, the projective complex N-null cone, the two chiral spheres |
| $\zeta \in \mathbb{C}^2$ | the spinor; the direction is its ray, $\zeta\mapsto \exp(i\theta_{\mathrm{cen}})\zeta$ |
| $\tilde\Pi_{\mathrm{id},\zeta} = \zeta\zeta^{\dagger}$ | a positive rank-one Hermitian element, hence null; idempotent for unit $\zeta$ |
| $h$ | the helicity, the weight of the little-group $\mathrm{U}(1)$ |
| $\mathbb{C}\mathbb{P}^1 \cong S^2$ | the sphere in spinor coordinates |

## Further Reading

- [Helicity in Biquaternionic Form](helicity-in-biquaternionic-form.html) — the massless momentum as a zero divisor, rank one as factorisability, the little group and the helicity weights.
- [The Hopf Fibration and the Biquaternion Bundle](../articles_maths/the-hopf-fibration-and-the-biquaternion-bundle.html) — the unit spinors over the sphere, the Hopf map and its winding numbers.
- [The Fubini–Study Geometry and the Biquaternion Norm](the-fubini-study-geometry-and-the-biquaternion-norm.html) — the metric of the projective line and the transition probability of the pure states.
- [The Null Four-Momentum: The Cone Derives the Unit Speed, the Mass Term Is Added](the-null-four-momentum.html) — the massless shell as the zero-divisor cone and the limits of the derivation.
- [Conventions in the Biquaternion Universe](algebra-and-element-conventions.html) — the central imaginary that carries a material element to the informational sector, where the rank-one Hermitian element lives.
- [The Topology of the Zero-Divisor Cone](../articles_maths/the-topology-of-the-zero-divisor-cone.html) (mathematics) — the Segre embedding, the quadric $\mathbb{P}^1\times\mathbb{P}^1$, the two rulings and the link of the cone as an $S^1$-bundle over the projectivised cone $S^2\times S^2$.
- [Biquaternion Rotations and Lorentz Transformations](../articles_maths/biquaternion-rotations-and-lorentz-transformations.html)
- [The Particular Null Direction: One Declared Axis, Its Idempotent and the Light Ray It Names](the-particular-null-direction-one-declared-axis-its-idempotent-and-the-light-ray-it-names.html) — the declared axis with its two projectors, and the two future rays the projectors name.
- [The String Is the Chart: Two Stereographic Charts, the Spinor Pair and the Locus That Does Not Move](the-string-is-the-chart-two-stereographic-charts-the-spinor-pair-and-the-locus-that-does-not-move.html) — the sphere's two charts, the spinor pair that covers it, and the locus fixed by the change of chart. — the Lorentz action on the lightlike directions and the N-null cone.
