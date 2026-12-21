# __Spin 1/2: The Plane Carrier, the Idempotent and the Ideal__

----> <a href="../articles_physics_simplified/spin-half-the-plane-carrier-the-idempotent-and-the-ideal_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** The spin-half carrier is the plane

$$
\Sigma(\vec u)=\mathbb{C}\cdot\tfrac12\left(e_t+i\vec u\right),
\qquad
\tfrac12\left(e_t+i\vec u\right)^{2}=\tfrac12\left(e_t+i\vec u\right),
\qquad
\vec u\cdot\vec u=1,
$$

of real dimension $2$, acted on by left multiplication by the circle about $\vec u$, and its closure is the spinor space $S_+=\mathbb{B}\cdot\tfrac12(e_t+i\vec u)$, of real dimension $4$, which then closes into the whole algebra, of dimension $8$. The plane is named by an idempotent, and the idempotent carries an axis: the axis is a frame and not a datum. Left multiplication acts irreducibly on the ideal, and the ideal is the closure, not the carrier. The carrier has two states; the closure has four real dimensions; and the distinction between a state and an operator is the distinction between the ideal and the algebra.

**What the article does.** It states the carrier, its action, its closure, the idempotent and the axis, the irreducibility, and the two states. It keeps the carrier apart from its closure and states what the generic model fixes and what it leaves to a sector. It does not choose a group, a mass, a Yukawa matrix, a copy index or a particle content. The roster is [The Carrier Roster](the-carrier-roster-three-spins-and-no-fourth.html); the order of the three carriers is [Particle Spins in the Biquaternion Algebra](particle-spins-in-the-biquaternion-algebra-three-carriers-their-meaning-and-their-order.html); the group's acceptance is [What a Group Can Accept](what-a-group-can-accept-a-carrier-must-transform-in-a-representation.html).

**The scope.** The article is at no rung and at no group. It states the carrier that every sector draws from, before any sector says whether it accepts a spinor.

## The Carrier and Its Closure

The carrier and its closure are two different objects:

| object | set | real dimension | spin | action |
|---|---|---:|---:|---|
| the carrier | $\Sigma(\vec u)=\mathbb{C}\tilde Q_{\mathrm{id}}(\vec u)$ | $2$ | $\tfrac12$ | left multiplication by the circle about $\vec u$ |
| its closure | $S_+=\mathbb{B}\tilde Q_{\mathrm{id}}(\vec u)$ | $4$ | — | the spinor space |
| the next closure | the algebra itself | $8$ | — | the pair of ideals |

The carrier dimension is $2$, and $2s+1=2$ at $s=\tfrac12$. The closure is the smallest real subspace containing the plane that is closed under left multiplication by the whole algebra, and it is not the carrier: the plane is two real dimensions, the spinor space is four, and the algebra is eight. A statement about the plane and a statement about the ideal are different statements.

**The second closure is the whole algebra as a set, and the chain stops there.** It adds no subspace: it is $\mathbb{B}$ read through the two idempotents of the axis, so a field valued in it is a general element, $\tilde\Xi\in\mathbb{B}$, four complex coefficients and eight real, with no constraint beyond the equation it satisfies. The eight is the algebra's own dimension, which is why the roster lists three carriers and four closure dimensions, and why the second closure is not a fourth carrier. On the carrier column $2s+1=\dim_\mathbb{R}$ reads $2=2$; on the closure column it is not an identity but a count.

The action is left multiplication by the circle about the plane's own axis, $\tilde\Xi\mapsto\tilde g\tilde\Xi$ with $\tilde g$ in that circle. It is not the conjugation that acts on the vector part and not the trivial action that acts on the line. The plane is a carrier only for that circle: left multiplication by a transverse axis sends the plane out of itself, which is why no real two-dimensional subspace is invariant under the whole rotation group and why the closure exists. The circle is a double cover of the rotation it performs: a rotation by $2\pi$ about the axis acts on the plane as $-1$, and only $4\pi$ is the identity. That double cover is why the carrier carries spin one half and not a vector.

## The Idempotent and the Axis

The idempotent

$$
\tilde Q_{\mathrm{id}}(\vec u)=\tfrac12\left(e_t+i\vec u\right)
$$

satisfies $\tilde Q_{\mathrm{id}}^{2}=\tilde Q_{\mathrm{id}}$, and the left ideal $\mathbb{B}\tilde Q_{\mathrm{id}}$ is four real dimensions, two complex. The idempotent is not a property of the algebra alone: it carries the axis $\vec u$, and a different axis gives a different idempotent and a different plane. Conjugation by a rotor sends the ideal to a different ideal of the same dimension, and the span of the two is the whole algebra. So the ideal is a property of the algebra together with a chosen axis; the axis is a frame and not a datum.

The plane itself is the carrier, and the ideal is its closure. The carrier is named by the idempotent, and the idempotent costs one choice. The line and the vector part cost no choice; the plane costs one. That cost is the reason the three carriers are ordered as they are in [Particle Spins in the Biquaternion Algebra](particle-spins-in-the-biquaternion-algebra-three-carriers-their-meaning-and-their-order.html).

## Irreducibility and the Two States

Left multiplication acts irreducibly on the ideal: the operators of left multiplication by the eight basis elements, written on a basis of the ideal, have a commutant of one complex dimension and no invariant subspace. That is the whole content of the spin-half carrier; the ideal is its closure, and the plane is the carrier.

The carrier has $2\cdot\tfrac12+1=2$ states, and its module is four real dimensions. The even dimension is the reason there is no spin-one module: every finite-dimensional module of $\mathbb{B}\cong M_2(\mathbb{C})$ is a direct sum of copies of the defining module, so its complex dimension is even. A three-dimensional module would need a unital algebra map $M_2(\mathbb{C})\to M_3(\mathbb{C})$; its image would be a unital simple subalgebra of $M_3(\mathbb{C})$, and the only one is $M_3(\mathbb{C})$ itself, of complex dimension nine. The counting argument $1+2+3>4$ is the same obstruction stated on the weights.

The distinction between a state and an operator is the distinction between the ideal and the algebra. An operator statement is a statement about $\mathfrak{k}$ or about the algebra, and it can be made without choosing anything. A state statement needs the ideal, because an amplitude is a component, and a component is a coefficient in a basis of an ideal. The cost of a state is one idempotent, and it is paid once per frame.

## What the Generic Model Fixes and What It Does Not

The generic model fixes the carrier, its dimension, its action, its closure, the idempotent and the two states. It does not fix five things:

- **The group.** A group may accept the spinor or decline it; the acceptance is a representation-theoretic fact about the group.
- **The mass.** A fermion mass is a coefficient in the Yukawa sector, not a carrier statement; the carrier supplies the two states and not their splitting.
- **The Yukawa matrix.** The matrix lives on the copy index, and the copy index is a commutant, not a carrier direction.
- **The copy index.** A generation index multiplies the module and is inert under every generator; the carrier does not fix its dimension.
- **The particle content.** The carrier is a slot; whether a sector writes one Weyl field or eight is the sector's business.

The absence of a fourth carrier is a roster statement, and the spin-half closure is the reason the spin-one module cannot be three-dimensional. The second closure is a closure of the closure, not a fourth carrier.

## The Sector Reading

The spin-half carrier read as a field is the fermion. In the Primordial Model the eight Weyl fields are the fill of this carrier at the group $\mathrm{SU}(4)$; the classification, the masslessness and the Yukawa block are the Primordial category's work. This article states only the carrier they fill.

The same carrier supplies the fermions of every other sector, and the same two states. The sector differences are in the group's acceptance and in the mass and Yukawa terms, not in the carrier's dimension or action.

## Summary

The spin-half carrier is the plane $\Sigma(\vec u)$, of real dimension $2$, acted on by left multiplication by the circle about $\vec u$, with closure the spinor space $S_+$, of dimension $4$, and then the algebra itself, of dimension $8$. The plane is named by an idempotent, and the axis is a frame. Left multiplication is irreducible on the ideal; the carrier has two states; the ideal is the closure, not the carrier. The generic model fixes the carrier and not the group, the mass, the Yukawa matrix, the copy index or the particle content.

## Further Reading

- [The Carrier Roster: Three Spins and No Fourth](the-carrier-roster-three-spins-and-no-fourth.html). The roster and the carrier/closure distinction.
- [Particle Spins in the Biquaternion Algebra: Three Carriers, Their Meaning and Their Order](particle-spins-in-the-biquaternion-algebra-three-carriers-their-meaning-and-their-order.html). The order of the three carriers and the state/operator distinction.
- [The Spin-Half Spaces](the-spin-half-spaces.html). The carrier's definition in *Biquaternion Universe Algebra*.
- [The Peirce Decomposition of the Biquaternion Algebra](../articles_maths/the-peirce-decomposition-of-the-biquaternion-algebra.html). The four corners, the two indices and the nilpotents, for a reader who wants the display of the closure written out.
- [Classification of the Fermions in the Primordial Model](classification-of-the-fermions-in-the-primordial-model-eight-weyl-fields-closed-under-c-and-cp.html) and [The Eight Weyl Fields Above $M_{\mathrm{VR}}$](the-eight-weyl-fields-above-m-c.html). The Primordial fill of the spinor carrier.
- [Fermion Masslessness Above $M_{\mathrm{VR}}$](fermion-masslessness-above-m-vr-one-coefficient-set-to-zero-four-dirac-masses-and-one-ratio-preserved.html) and [The Yukawa Block Above $M_{\mathrm{VR}}$](the-yukawa-block-above-m-c-two-matrices-eight-numbers-and-no-phase.html). The fermion mass and Yukawa fill.
