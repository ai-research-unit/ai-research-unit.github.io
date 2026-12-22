# __The Four Conjugations__

## Introduction

The complex four-dimensional space carries four distinguished involutions, the **conjugations**. They are defined by sign changes on the eight real coordinates, so no product is needed to name them. Two of the four are $\mathbb{C}$-linear and two are $\mathbb{C}$-antilinear. Together with the identity, three of them form the Klein four-group of involutions.

The space and the element are read in *The Complex Four-Dimensional Space*, and the operator $J$ that tells linear from antilinear is *The Complex Structure $J$*. The product rules of the conjugations belong to *The Relations of the Four Products*.

## The Four Maps

**Definition.** On $\tilde Q=Q_te_t+\vec Q$ with $Q_\mu=q_\mu+iq'_\mu$, the four maps are

$$
\begin{aligned}
\tilde Q^{\natural} &= Q_te_t-\vec Q, &&\text{the quaternion conjugation},\\
\bar{\tilde Q} &= \sum_\mu \bar Q_\mu e_\mu, &&\text{the coefficient conjugation},\\
\tilde Q^{*} &= (\tilde Q^{\natural})^{-} = (\bar{\tilde Q})^{\natural}, &&\text{the Hermitian conjugation},\\
\tilde Q^{\flat} &= -\tilde Q^{*}, &&\text{the anti-Hermitian conjugation}.
\end{aligned}
$$

Here $\bar Q_\mu=q_\mu-iq'_\mu$ is the complex conjugate of the coefficient. The star is the composite $\bar{\cdot}\circ{}^{\natural}$; the two maps commute, so the order does not matter. The flat map is the sign-twisted star.

**In the eight real coordinates.** On the pairs $(q_\mu,q'_\mu)$, the four maps are the sign patterns

| map | $t$ pair | $k\in\{x,y,z\}$ pair |
|---|---|---|
| ${}^{\natural}$ | $(+1,+1)$ | $(-1,-1)$ |
| $\bar{\cdot}$ | $(+1,-1)$ | $(+1,-1)$ |
| ${}^{*}$ | $(+1,-1)$ | $(-1,+1)$ |
| $\flat$ | $(-1,+1)$ | $(+1,-1)$ |

Each row is a sign on each of the eight real coordinates; the table is the complete definition.

## Linearity

**Proposition.** ${}^{\natural}$ is $\mathbb{C}$-linear; $\bar{\cdot}$, ${}^{*}$ and $\flat$ are $\mathbb{C}$-antilinear.

*Proof.* The natural conjugation negates the three complex coefficients $\vec Q$ and fixes $Q_t$, a multiplication by the real signs $\varepsilon=(1,-1,-1,-1)$, so it is $\mathbb{C}$-linear. The coefficient conjugation acts by $\bar Q_\mu$, hence $\bar{\lambda\tilde Q}=\bar\lambda\bar{\tilde Q}$; it is antilinear. The composite ${}^{*}=\bar{\cdot}\circ{}^{\natural}$ and the multiple $\flat=-{}^{*}$ of the antilinear map ${}^{*}$ are antilinear.

In the language of *The Complex Structure $J$*, ${}^{\natural}$ commutes with $J$, and $\bar{\cdot}$, ${}^{*}$ and $\flat$ anticommute with it.

## The Involutions and Their Composites

**Proposition.** Each of the four maps is an involution: ${}^{\natural}\circ{}^{\natural}=\bar{\cdot}\circ\bar{\cdot}={}^{*}\circ{}^{*}=\flat\circ\flat=\mathrm{id}$.

*Proof.* A sign change of coordinates is an involution. For $\flat$, the two signs $-1$ multiply, $\flat\circ\flat={}^{*}\circ{}^{*}=\mathrm{id}$.

**Proposition (the three composites).** The quaternion conjugation and the coefficient conjugation commute, and their composites give the other two:

$$
\bar{\cdot}\circ{}^{\natural}={}^{\natural}\circ\bar{\cdot}={}^{*}, \qquad
{}^{*}\circ\bar{\cdot}={}^{\natural},\qquad {}^{*}\circ{}^{\natural}=\bar{\cdot}.
$$

The composite of $\flat$ with any of the three non-identity maps is a map outside the set: for instance $\flat\circ{}^{*}=-\mathrm{id}$. The set of the four conjugations is therefore not closed under composition; the closed set is the group of the next section.

## The Group

**Theorem (the Klein group).** The set $G=\{\mathrm{id},{}^{\natural},\bar{\cdot},{}^{*}\}$ is a group under composition, isomorphic to $\mathbb{Z}_2\times\mathbb{Z}_2$. The map ${}^{\natural}$ and the identity are $\mathbb{C}$-linear; $\bar{\cdot}$ and ${}^{*}$ are $\mathbb{C}$-antilinear.

*Proof.* Each of the three non-identity maps is an involution, and the composite of two distinct non-identity maps is the third: ${}^{\natural}\circ\bar{\cdot}={}^{*}$, ${}^{\natural}\circ{}^{*}=\bar{\cdot}$, $\bar{\cdot}\circ{}^{*}={}^{\natural}$. The set is closed, contains the identity, and every element is its own inverse.

**The Cayley table.**

| $\circ$ | $\mathrm{id}$ | ${}^{\natural}$ | $\bar{\cdot}$ | ${}^{*}$ |
|---|---|---|---|---|
| $\mathrm{id}$ | $\mathrm{id}$ | ${}^{\natural}$ | $\bar{\cdot}$ | ${}^{*}$ |
| ${}^{\natural}$ | ${}^{\natural}$ | $\mathrm{id}$ | ${}^{*}$ | $\bar{\cdot}$ |
| $\bar{\cdot}$ | $\bar{\cdot}$ | ${}^{*}$ | $\mathrm{id}$ | ${}^{\natural}$ |
| ${}^{*}$ | ${}^{*}$ | $\bar{\cdot}$ | ${}^{\natural}$ | $\mathrm{id}$ |

**The subgroups.** The group has three subgroups of order two,

$$
\{\mathrm{id},{}^{\natural}\},\qquad \{\mathrm{id},\bar{\cdot}\},\qquad \{\mathrm{id},{}^{*}\},
$$

and no other proper non-trivial subgroup. Each of the three is the sign group of one splitting of the space.

**The anti-Hermitian conjugation is outside the group.** The map $\flat=-{}^{*}$ is an involution of the space, but it is not in $G$: the composite $\flat\circ{}^{*}=-\mathrm{id}$ is outside $G$, and $G$ contains no multiple of the identity other than $\mathrm{id}$.

## The Three Splittings

Each of the three order-two subgroups gives the eigenspace decomposition of the space, its fixed space and its anti-fixed space:

| subgroup | fixed space | anti-fixed space | splitting |
|---|---|---|---|
| $\{\mathrm{id},{}^{\natural}\}$ | the scalar line $\mathbb{C}e_t$ | the vector subspace $\mathbb{C}e_x\oplus\mathbb{C}e_y\oplus\mathbb{C}e_z$ | scalar–vector |
| $\{\mathrm{id},\bar{\cdot}\}$ | the real span of $e_t,e_x,e_y,e_z$ | its $i$-multiple | real–imaginary |
| $\{\mathrm{id},{}^{*}\}$ | the Hermitian subspace | the anti-Hermitian subspace | Hermitian |

The fixed spaces of the four maps are the fixed spaces of these three subgroups together with the fixed space of $\flat$, the anti-Hermitian subspace. The three splittings are pairwise distinct, and the intersection of the three fixed spaces is the real scalar line $\mathbb{R}e_t$. The complex dimensions are written where the map is linear; the antilinear maps have real fixed spaces. The Hermitian splitting is the sector splitting of the informational-material theory: the Hermitian subspace is the informational sector $A^{+}$ and the anti-Hermitian subspace the material sector $A^{-}$ ([The Common Object on the Biquaternion Algebra](the-common-object-on-the-biquaternion-algebra.html)).

## Orbits

The group acts on the space, and the orbit of $\tilde Q$ is the set

$$
G\cdot\tilde Q=\{\tilde Q,\ \tilde Q^{\natural},\ \bar{\tilde Q},\ \tilde Q^{*}\}.
$$

The stabiliser of $\tilde Q$ is the subgroup of the maps fixing it. An element fixed by all three non-identity maps is fixed by ${}^{\natural}$ and by $\bar{\cdot}$, hence lies in $\mathbb{C}e_t$ and in the real span: it is a real scalar. The orbit sizes are therefore:

| stabiliser | orbit size | elements |
|---|---|---|
| $G$ | $1$ | the real scalar line $\mathbb{R}e_t$ |
| a subgroup of order two | $2$ | fixed by exactly one of ${}^{\natural},\bar{\cdot},{}^{*}$, and not a real scalar |
| trivial | $4$ | every other element |

An element fixed by ${}^{\natural}$ alone is a non-real element of the scalar line $\mathbb{C}e_t$; an element fixed by $\bar{\cdot}$ alone is a non-real element of the real span; an element fixed by ${}^{*}$ alone is a non-real element of the Hermitian subspace. The orbit count follows from the table of the group: the action of $G$ is the action of the sign group $\mathbb{Z}_2\times\mathbb{Z}_2$ on the two bits that the element carries.

## Summary

- The four conjugations are the quaternion conjugation ${}^{\natural}$, the coefficient conjugation $\bar{\cdot}$, the Hermitian conjugation ${}^{*}=\bar{\cdot}\circ{}^{\natural}$, and the anti-Hermitian conjugation $\flat=-{}^{*}$.
- Each is a sign change on the eight real coordinates and an involution.
- ${}^{\natural}$ is $\mathbb{C}$-linear; $\bar{\cdot}$, ${}^{*}$ and $\flat$ are $\mathbb{C}$-antilinear, by commutation or anticommutation with $J$.
- The identity, ${}^{\natural}$, $\bar{\cdot}$ and ${}^{*}$ form the Klein four-group $G\cong V_4\cong\mathbb{Z}_2\times\mathbb{Z}_2$; each of its three order-two subgroups is the sign group of one eigenspace splitting.
- The four conjugations are not closed under composition; $\flat$ is an involution outside $G$.
- The Hermitian splitting is the sector splitting: the fixed space of ${}^{*}$ is the informational sector $A^{+}$ and the anti-fixed space the material sector $A^{-}$.
- The orbits have size $1$, $2$ or $4$; the size-one orbit consists of the real scalars.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\tilde Q^{\natural}=Q_te_t-\vec Q$ | the quaternion conjugation, $\mathbb{C}$-linear |
| $\bar{\tilde Q}$ | the coefficient conjugation, $\mathbb{C}$-antilinear |
| $\tilde Q^{*}=(\bar{\tilde Q})^{\natural}$ | the Hermitian conjugation, $\mathbb{C}$-antilinear |
| $\tilde Q^{\flat}=-\tilde Q^{*}$ | the anti-Hermitian conjugation, $\mathbb{C}$-antilinear |
| $\varepsilon=(1,-1,-1,-1)$ | the signs of the quaternion conjugation in the coordinates |
| $G=\{\mathrm{id},{}^{\natural},\bar{\cdot},{}^{*}\}$ | the Klein four-group of involutions |
| $V_4\cong\mathbb{Z}_2\times\mathbb{Z}_2$ | its isomorphism type |
| $G\cdot\tilde Q$ | the orbit of $\tilde Q$ |

## Further Reading

- [The Complex Four-Dimensional Space](the-complex-four-dimensional-space.html), for the space and the element on which the maps act.
- [The Complex Structure $J$](the-complex-structure-j.html), for the linear and antilinear classes.
- [The Relations of the Four Products](the-plain-bilinear-product.html), for the product rules of the conjugations.
