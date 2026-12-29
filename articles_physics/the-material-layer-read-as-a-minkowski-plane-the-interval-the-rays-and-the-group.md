# __The Material Layer Read as a Minkowski Plane: The Interval, the Rays and the Group__

## Introduction

A material layer $\mathcal M_{\vec u_{\mathrm r}}=\operatorname{span}_{\mathbb R}\{ie_t,\vec u_{\mathrm r}\}$ carries the indefinite norm $N=-a^{2}+b^{2}$ on the pair of real coordinates $(a,b)$. Read as a plane of spacetime this is a two-dimensional Minkowski plane: one time coordinate, one space coordinate, the two light lines, the boosts. This article states what the reading gets and what it does not: the interval, the light lines, the exact group the algebra induces on the plane — two components of $O(1,1)$ and not four — and the translations and the scale the plane does not carry.

**Question.** What is the 1+1 Minkowski structure of the layer, which elements of $O(1,1)$ are induced by the operations of the algebra, and what does the plane not carry?

**Answer.** With $t:=a$ and $x:=b$, $-N=t^{2}-x^{2}$ is minus the 1+1 interval; the null set is the pair of light lines $x=\pm t$; the algebra induces exactly the subgroup $\{\Lambda\in O(1,1):\Lambda^{t}{}_{t}>0\}$ — the boosts and the space reflection, two components — and induces neither the time reversal $(t,x)\mapsto(-t,x)$ nor the antipodal map $(t,x)\mapsto(-t,-x)$; the plane carries no translation and no unit.

## The Interval

**Conventions.** An element of the layer is $\tilde Q=a\,ie_t+b\,\vec u_{\mathrm r}$ with $a,b\in\mathbb R$; in the four real coordinates of $\mathbb B_\Phi$ it is $q_t=a$ and $\vec w=b\,\vec u_{\mathrm r}$.

**Definition.** On $\mathcal M_{\vec u_{\mathrm r}}$ put
$$
t:=a,\qquad x:=b,\qquad -N=t^{2}-x^{2}.
$$
The form $t^{2}-x^{2}$ is the interval of the two-dimensional Minkowski plane of signature $(1,1)$; $t$ is the time coordinate and $x$ the space coordinate along the axis.

**Proposition (the sign pattern).** $N|_{\mathcal M}=-t^{2}+x^{2}$ is positive on the two waists $|x|>|t|$, negative on the two quarters $|x|<|t|$, and zero on the four rays $|x|=|t|$; its inertia is $(1,1)$.
*Proof.* $N=Q_t^{2}+B^{2}=-a^{2}+b^{2}$ by the theorem on the two predicates of the layer; substitution of $t=a$, $x=b$ gives the three regions.

**Remark (the sign is the sector's convention).** $N$ is indefinite on the whole material sector with inertia $(3,1)$; the layer inherits the reversed sign of the scalar coordinate, $N=-q_t^{2}+|\vec w|^{2}$. The Hermitian plane $\mathcal H_{\vec u_{\mathrm r}}$ of the same context carries $N=t^{2}-s^{2}$ with the other sign, and multiplication by the central $i$ exchanges the two planes, so $-N$ being the interval is a statement about the material reading and not about the algebra.

## The Light Lines

**Theorem (the null set of the plane).** $\tilde Q=a\,ie_t+b\,\vec u_{\mathrm r}$ is $N$-null if and only if $|a|=|b|$; the null set of the layer is the pair of lines
$$
\ell_+=\mathbb R\,(ie_t+\vec u_{\mathrm r}),\qquad \ell_-=\mathbb R\,(ie_t-\vec u_{\mathrm r}),
$$
and its four rays are $\pm\tfrac12(ie_t\mp\vec u_{\mathrm r})=\pm i\tilde\Pi_{\mathrm{id},\pm\pm}$: the two future rays ($a=\tfrac12>0$) and their negatives.
*Proof.* $N=-a^{2}+b^{2}=0$ gives $b=\pm a$; a ray is a line minus the origin, and the future rays are those with $q_t=a>0$. The two lines carry the rays $a(ie_t\pm\vec u_{\mathrm r})$, $a\neq0$.

**Remark (the light lines are the two projectors read in the material sector).** $ie_t-\vec u_{\mathrm r}=2\,i\tilde\Pi_{\mathrm{id},++}$ and $ie_t+\vec u_{\mathrm r}=2\,i\tilde\Pi_{\mathrm{id},--}$; the square of the generator of each future ray is minus the projector, $(\tfrac12(ie_t-\vec u_{\mathrm r}))^{2}=-\tilde\Pi_{\mathrm{id},++}$, so the light lines of the plane are the null rays of [One Axis in the Two Sectors](../articles_maths/one-axis-in-the-two-sectors-projectors-and-null-rays.html).

## The Group Induced on the Plane

**The two generators.** In the basis $(ie_t,\vec u_{\mathrm r})$ of the layer and the coordinates $(a,b)$:

- the **boost**: for $\theta\in\mathbb R$, $\tilde Q_\theta=\cosh\theta\,e_t+i\sinh\theta\,\vec u_{\mathrm r}$ has $N(\tilde Q_\theta)=1$, commutes with the layer, and its congruence acts by the hyperbolic rotation
$$
B(\theta)=\begin{pmatrix}\cosh 2\theta&-\sinh 2\theta\\[2pt] -\sinh 2\theta&\cosh 2\theta\end{pmatrix};
$$
- the **exchange**: for $\vec\nu\perp\vec u_{\mathrm r}$ a real unit vector, $\tilde U=i\vec\nu$ is unitary and Hermitian with $\tilde U^{2}=e_t$, fixes $ie_t$ and sends $\vec u_{\mathrm r}$ to $-\vec u_{\mathrm r}$; its unitary conjugation acts by the reflection
$$
R=\begin{pmatrix}1&0\\[2pt]0&-1\end{pmatrix}.
$$
Both are the theorems of [The Normaliser of the Material Layer](../articles_maths/the-normaliser-of-the-material-layer-at-a-declared-axis-the-torus-and-the-exchange.html); the torus $\mathbb T^{2}$ acts trivially on the layer and adds nothing.

**Theorem (the induced group).** The group induced on $\mathcal M_{\vec u_{\mathrm r}}$ by the unitary normaliser $N(\mathcal M_{\vec u_{\mathrm r}})=\mathbb T^{2}\rtimes\mathbb Z_{2}$ and by the congruence stabiliser is
$$
G_{\mathcal M}=\{B(\theta),\ RB(\theta):\theta\in\mathbb R\}=\{\Lambda\in O(1,1):\Lambda^{t}{}_{t}>0\},
$$
a subgroup of $O(1,1)$ of two components: the hyperbolic rotations and their products with the space reflection.
*Proof.* Every element of $O(1,1)$ is one of $S(\theta)=\begin{pmatrix}\cosh 2\theta&\sinh 2\theta\\ \sinh 2\theta&\cosh 2\theta\end{pmatrix}$, $RS(\theta)$, $TS(\theta)$, $TRS(\theta)$ with $T=\operatorname{diag}(-1,1)$, and $\Lambda^{t}{}_{t}=\cosh 2\theta$ for the first two and $-\cosh 2\theta$ for the last two. Since $B(\theta)=S(-\theta)$, $RBR=S(\theta)$ and $R^{2}=e_t$, the group generated by $B$ and $R$ is contained in the first two families; conversely $S(\theta)=B(-\theta)$ and $RS(\theta)=R B(-\theta)$, so the two families are the group. The stabiliser induces $B$ (congruence) and $R$ (exchange) and no other element, by the normaliser theorem; hence the induced group is exactly the first two families, i.e. the elements with $\Lambda^{t}{}_{t}>0$.

**Corollary (what is not induced).** The time reversal $T:(t,x)\mapsto(-t,x)$ and the antipodal map $(t,x)\mapsto(-t,-x)$ are not induced by any unitary of $N(\mathcal M_{\vec u_{\mathrm r}})$ and by no congruence that keeps the layer; no element of the normaliser, and no congruence that keeps the layer, reverses the sign of the coefficient of $ie_t$ of the time vector.
*Proof.* $T$ and $-e_t$ have $\Lambda^{t}{}_{t}=-1<0$, so they lie in the other two families; the theorem exhausts the induced group. Equivalently: for every element of the stabiliser the coefficient of $ie_t$ in its image of $ie_t$ is $\cosh 2\theta>0$ (boost) or $1$ (exchange), and the sign never changes.

**Theorem (no translations).** Every operation the algebra defines on the layer — the unitary conjugation, the congruence $\mathrm{Sd}_{\tilde Q}$, the squaring map and the projection onto the context — is linear or homogeneous of degree two and fixes the origin $0$. No element of the algebra acts on the layer as a translation $(t,x)\mapsto(t+\alpha,x+\beta)$ with $(\alpha,\beta)\neq(0,0)$.
*Proof.* The unitary conjugation and the congruence are linear maps with $0\mapsto0$; the squaring map is homogeneous of degree two, $(\lambda\tilde Q)^{2}=\lambda^{2}\tilde Q^{2}$, so $0\mapsto0$; the projection onto the context is linear. A translation carries $0$ to $(\alpha,\beta)\neq(0,0)$ and is not of any of these forms.

**Remark (a group and not a flow).** The layer carries the Lorentz group of its plane and not the Poincaré group: the induced group is linear, and a flow in the coordinate $t$ would be a one-parameter group of translations, which the theorem excludes. The boosts are congruences that act on the plane, not an evolution of a point of the plane.

## What the Plane Cannot Supply

- **No scale.** $N$ is a dimensionless quadratic form and $a,b$ are real numbers; no unit of time or length is an element of the layer. A scale is an adjunction.
- **No dimension three.** The layer is 1+1; the four-vector space is $\mathbb B_\Phi$, and the family of layers over the axes is the projective plane of directions, not a space of events ([The Causal Reading](the-material-layer-read-as-a-causal-structure-the-null-cone-as-the-union-of-the-layers.html)).
- **No affine structure.** The plane is a vector space and its group fixes the origin: the translations are not in the algebra (the theorem above).
- **No time reversal.** The induced group is the orthochronous one (the corollary above); the discrete operation that would negate $t$ is outside.
- **No arrow.** Nothing in the layer orders the two rays of a light line beyond the sign of $q_t$; no operation is a flow and no element selects a direction of time.

## Summary

- With $t=a$, $x=b$ the layer is the 1+1 Minkowski plane: $-N=t^{2}-x^{2}$, of inertia $(1,1)$; the null set is the pair of light lines $x=\pm t$, the rays $\pm i\tilde\Pi_{\mathrm{id},\pm\pm}$.
- The algebra induces on the plane exactly the subgroup of $O(1,1)$ with $\Lambda^{t}{}_{t}>0$: the boosts $B(\theta)$ (hyperbolic rotation of angle $2\theta$) and the space reflection $R$ (the exchange), two components; the torus acts trivially.
- The time reversal $T$ and the antipodal map are not induced: no element of the normaliser, and no congruence that keeps the layer, reverses the sign of the coefficient of $ie_t$ of the time vector.
- The plane has no translations: every operation of the layer is linear or homogeneous of degree two and fixes the origin; the plane has the Lorentz group and not the Poincaré group.
- The plane has no unit, no third dimension, no affine structure and no arrow.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathcal M_{\vec u_{\mathrm r}}$ | the material layer $\operatorname{span}_{\mathbb R}\{ie_t,\vec u_{\mathrm r}\}$; $\tilde Q=a\,ie_t+b\,\vec u_{\mathrm r}$ |
| $t,x$ | the coordinates $t=a$, $x=b$ of the Minkowski reading; $-N=t^{2}-x^{2}$ |
| $\tilde Q_\theta$ | the boost $\cosh\theta\,e_t+i\sinh\theta\,\vec u_{\mathrm r}$, $N=1$ |
| $\tilde U=i\vec\nu$, $\vec\nu\perp\vec u_{\mathrm r}$ | the exchange |
| $B(\theta)$, $R$, $T$ | the boost matrix, the space reflection $(t,x)\mapsto(t,-x)$, the time reversal $(t,x)\mapsto(-t,x)$ |
| $\mathrm{Sd}_{\tilde Q}$ | the congruence $\tilde Q_1\mapsto\tilde Q\tilde Q_1\tilde Q^{*}$ |

## Further Reading

- [The Material Layer at a Declared Axis: The Plane, the Two Rays and the Cartan Subalgebra](../articles_maths/the-material-layer-at-a-declared-axis-the-plane-the-two-rays-and-the-cartan-subalgebra.html), the layer, the norm and the null rays.
- [The Normaliser of the Material Layer at a Declared Axis: The Torus and the Exchange](../articles_maths/the-normaliser-of-the-material-layer-at-a-declared-axis-the-torus-and-the-exchange.html), the boosts and the exchange as maps of the layer.
- [The Strata on the Material Layer at a Declared Axis: The Four Cells in the Plane](../articles_maths/the-strata-on-the-material-layer-at-a-declared-axis-the-four-cells-in-the-plane.html), the sign pattern of $N$ in the plane.
- [One Axis in the Two Sectors: The Projectors and the Null Rays](../articles_maths/one-axis-in-the-two-sectors-projectors-and-null-rays.html), the two readings of the axis.
- [The Material Layer Read as a Causal Structure: The Null Cone as the Union of the Layers](the-material-layer-read-as-a-causal-structure-the-null-cone-as-the-union-of-the-layers.html), the conformal reading of the same plane.
- [The Reduced Material Theory on Biquaternions: A Declared Axis and Its Material Layer](../articles_maths/the-reduced-material-theory-on-biquaternions-a-declared-axis-and-its-material-layer.html), the maths section lead.
