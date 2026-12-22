# __The Four Conjugations of the Biquaternion Carrier__

## Introduction

The biquaternion carrier carries four preferred involutions: the quaternion conjugation ${}^{\natural}$, the coefficient conjugation $\bar{\cdot}$, the Hermitian conjugation ${}^{*}=\bar{\cdot}\circ{}^{\natural}$, and the anti-Hermitian conjugation $\flat=-{}^{*}$. This article defines them on the carrier, gives their sign patterns on the eight real coordinates, determines which are complex-linear and which are complex-antilinear, and reads the group structure and the eigenspace splittings. No product is used.

The carrier and the element are *The Complex Four-Dimensional Space of the Biquaternion Carrier*; the operator $J$ is *The Complex Structure $J$ of the Biquaternion Carrier*. The fuller C4 treatment is *The Four Conjugations*. In compact sums $e_\mu$ denotes $e_t$ at $\mu=t$ and $\vec e_k$ at $\mu=k\in\{x,y,z\}$.

## The Four Maps

**Definition.** On $\tilde Q=Q_t e_t+\vec Q$ with $Q_\mu=q_\mu+iq'_\mu\in\mathbb{C}$, the four maps are
$$
\begin{aligned}
\tilde Q^{\natural} &= Q_t e_t-\vec Q, &&\text{the quaternion conjugation},\\
\bar{\tilde Q} &= \sum_\mu \bar Q_\mu e_\mu, &&\text{the coefficient conjugation},\\
\tilde Q^{*} &= (\tilde Q^{\natural})^{\bar{\ }} = \overline{\tilde Q^{\natural}}, &&\text{the Hermitian conjugation},\\
\tilde Q^{\flat} &= -\tilde Q^{*}, &&\text{the anti-Hermitian conjugation}.
\end{aligned}
$$
Here $\bar Q_\mu=q_\mu-iq'_\mu$ is the complex conjugate of the coefficient. The star is the composite $\bar{\cdot}\circ{}^{\natural}$; the two maps commute, so the order does not matter. The flat map is the sign-twisted star.

**In the eight real coordinates.** The four maps are the sign patterns

| map | $t$ pair | $k\in\{x,y,z\}$ pair |
|---|---|---|
| ${}^{\natural}$ | $(+1,+1)$ | $(-1,-1)$ |
| $\bar{\cdot}$ | $(+1,-1)$ | $(+1,-1)$ |
| ${}^{*}$ | $(+1,-1)$ | $(-1,+1)$ |
| $\flat$ | $(-1,+1)$ | $(+1,-1)$ |

Each row is a sign on each of the eight real coordinates $q_\mu,q'_\mu$; the table gives the action completely.

## Linearity

**Proposition.** ${}^{\natural}$ is $\mathbb{C}$-linear; $\bar{\cdot}$, ${}^{*}$ and $\flat$ are $\mathbb{C}$-antilinear.

*Proof.* The quaternion conjugation fixes $Q_t$ and negates the three vector coefficients $\vec Q$; it is multiplication by the real signs $\varepsilon=(1,-1,-1,-1)$, hence $\mathbb{C}$-linear. The coefficient conjugation acts by $\bar Q_\mu$, hence $\bar{\lambda\tilde Q}=\bar\lambda\bar{\tilde Q}$; it is antilinear. The composite ${}^{*}=\bar{\cdot}\circ{}^{\natural}$ and the multiple $\flat=-{}^{*}$ are antilinear.

In the language of *The Complex Structure $J$ of the Biquaternion Carrier*, ${}^{\natural}$ commutes with $J$, while $\bar{\cdot}$, ${}^{*}$ and $\flat$ anticommute with it.

## Involutions and the Klein Group

**Proposition.** Each of the four maps is an involution:
$$
{}^{\natural}\circ{}^{\natural}=\bar{\cdot}\circ\bar{\cdot}={}^{*}\circ{}^{*}=\flat\circ\flat=\mathrm{id}.
$$
*Proof.* A sign change of coordinates is an involution. For $\flat$, the two signs multiply: $\flat\circ\flat={}^{*}\circ{}^{*}=\mathrm{id}$.

**Proposition (the three composites).** The quaternion conjugation and the coefficient conjugation commute, and their composites give the other two:
$$
\bar{\cdot}\circ{}^{\natural}={}^{\natural}\circ\bar{\cdot}={}^{*},\qquad
{}^{*}\circ\bar{\cdot}={}^{\natural},\qquad
{}^{*}\circ{}^{\natural}=\bar{\cdot}.
$$
The composite of $\flat$ with any of the three non-identity maps lies outside the set: for instance $\flat\circ{}^{*}=-\mathrm{id}$.

**Theorem (the Klein group).** The set $G=\{\mathrm{id},{}^{\natural},\bar{\cdot},{}^{*}\}$ is a group under composition, isomorphic to $\mathbb{Z}_2\times\mathbb{Z}_2$. The maps $\mathrm{id}$ and ${}^{\natural}$ are $\mathbb{C}$-linear; $\bar{\cdot}$ and ${}^{*}$ are $\mathbb{C}$-antilinear.

*Proof.* Each of the three non-identity maps is an involution, and the composite of two distinct non-identity maps is the third. The set is closed, contains the identity, and every element is its own inverse.

**The Cayley table.**

| $\circ$ | $\mathrm{id}$ | ${}^{\natural}$ | $\bar{\cdot}$ | ${}^{*}$ |
|---|---|---|---|---|
| $\mathrm{id}$ | $\mathrm{id}$ | ${}^{\natural}$ | $\bar{\cdot}$ | ${}^{*}$ |
| ${}^{\natural}$ | ${}^{\natural}$ | $\mathrm{id}$ | ${}^{*}$ | $\bar{\cdot}$ |
| $\bar{\cdot}$ | $\bar{\cdot}$ | ${}^{*}$ | $\mathrm{id}$ | ${}^{\natural}$ |
| ${}^{*}$ | ${}^{*}$ | $\bar{\cdot}$ | ${}^{\natural}$ | $\mathrm{id}$ |

**The three subgroups.** The group has three subgroups of order two,
$$
\{\mathrm{id},{}^{\natural}\},\qquad \{\mathrm{id},\bar{\cdot}\},\qquad \{\mathrm{id},{}^{*}\},
$$
and no other proper non-trivial subgroup. Each is the sign group of one splitting of the carrier.

**The anti-Hermitian conjugation is outside the group.** The map $\flat=-{}^{*}$ is an involution of the carrier, but it is not in $G$: the composite $\flat\circ{}^{*}=-\mathrm{id}$ is outside $G$.

## The Three Splittings

Each order-two subgroup gives the eigenspace decomposition into fixed and anti-fixed spaces:

| subgroup | fixed space | anti-fixed space | splitting |
|---|---|---|---|
| $\{\mathrm{id},{}^{\natural}\}$ | the scalar line $\mathbb{C}e_t$ | the vector subspace $\mathbb{C}\vec e_x\oplus\mathbb{C}\vec e_y\oplus\mathbb{C}\vec e_z$ | scalar–vector |
| $\{\mathrm{id},\bar{\cdot}\}$ | the real span $V_{\mathbb{R}}$ of $e_t,\vec e_x,\vec e_y,\vec e_z$ | its $i$-multiple $iV_{\mathbb{R}}$ | real–imaginary |
| $\{\mathrm{id},{}^{*}\}$ | the Hermitian subspace | the anti-Hermitian subspace | Hermitian |

The three splittings are pairwise distinct, and the intersection of the three fixed spaces is the real scalar line $\mathbb{R}e_t$. The complex dimensions are written where the map is linear; the antilinear maps have real fixed spaces. The Hermitian splitting is the sector splitting of the informational-material theory: the Hermitian subspace is the informational sector $A^{+}$ and the anti-Hermitian subspace the material sector $A^{-}$ ([The Common Object on the Biquaternion Algebra](the-common-object-on-the-biquaternion-algebra.html)).

**Action on the scalar–vector split.** All four maps preserve the scalar line $\mathbb{C}e_t$ and the vector subspace $\mathbb{C}\vec e_x\oplus\mathbb{C}\vec e_y\oplus\mathbb{C}\vec e_z$ as sets. The quaternion conjugation acts by $+1$ on the scalar line and $-1$ on the vector subspace; the antilinear maps conjugate coordinates inside each summand.

## Orbits

The group acts on the carrier, and the orbit of $\tilde Q$ is
$$
G\cdot\tilde Q=\{\tilde Q,\ \tilde Q^{\natural},\ \bar{\tilde Q},\ \tilde Q^{*}\}.
$$
The stabiliser of $\tilde Q$ is the subgroup of the maps fixing it. An element fixed by all three non-identity maps lies in $\mathbb{C}e_t$ and in $V_{\mathbb{R}}$, hence is a real scalar. The orbit sizes are therefore:

| stabiliser | orbit size | elements |
|---|---|---|
| $G$ | $1$ | the real scalar line $\mathbb{R}e_t$ |
| a subgroup of order two | $2$ | fixed by exactly one of ${}^{\natural},\bar{\cdot},{}^{*}$, and not a real scalar |
| trivial | $4$ | every other element |

An element fixed by ${}^{\natural}$ alone is a non-real element of the scalar line $\mathbb{C}e_t$; an element fixed by $\bar{\cdot}$ alone is a non-real element of $V_{\mathbb{R}}$; an element fixed by ${}^{*}$ alone is a non-real element of the Hermitian subspace.

## Summary

- The four conjugations are ${}^{\natural}$, $\bar{\cdot}$, ${}^{*}=\bar{\cdot}\circ{}^{\natural}$, and $\flat=-{}^{*}$.
- Each is a sign change on the eight real coordinates and an involution.
- ${}^{\natural}$ is $\mathbb{C}$-linear; $\bar{\cdot}$, ${}^{*}$ and $\flat$ are $\mathbb{C}$-antilinear.
- The identity, ${}^{\natural}$, $\bar{\cdot}$ and ${}^{*}$ form the Klein four-group $G\cong\mathbb{Z}_2\times\mathbb{Z}_2$; $\flat$ is an involution outside $G$.
- The three order-two subgroups give the scalar–vector, real–imaginary and Hermitian splittings.
- The orbits have size $1$, $2$ or $4$; the size-one orbit is the real scalar line.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\tilde Q^{\natural}=Q_te_t-\vec Q$ | quaternion conjugation, $\mathbb{C}$-linear |
| $\bar{\tilde Q}$ | coefficient conjugation, $\mathbb{C}$-antilinear |
| $\tilde Q^{*}=\overline{\tilde Q^{\natural}}$ | Hermitian conjugation, $\mathbb{C}$-antilinear |
| $\tilde Q^{\flat}=-\tilde Q^{*}$ | anti-Hermitian conjugation, $\mathbb{C}$-antilinear |
| $\varepsilon=(1,-1,-1,-1)$ | signs of the quaternion conjugation |
| $G=\{\mathrm{id},{}^{\natural},\bar{\cdot},{}^{*}\}$ | Klein four-group of involutions |
| $G\cdot\tilde Q$ | orbit of $\tilde Q$ |

Conventions follow *Algebra and Element Conventions*.

## Further Reading

- [The Complex Four-Dimensional Space of the Biquaternion Carrier](the-complex-four-dimensional-space-of-the-biquaternion-carrier.html), for the carrier and the element.
- [The Complex Structure $J$ of the Biquaternion Carrier](the-complex-structure-j-of-the-biquaternion-carrier.html), for the linear and antilinear classes.
- [The Distinguished Subspaces of the Biquaternion Carrier](the-distinguished-subspaces-of-the-biquaternion-carrier.html), for the fixed spaces in fuller detail.
- [The Four Conjugations](the-four-conjugations.html), for the fuller C4 treatment.
