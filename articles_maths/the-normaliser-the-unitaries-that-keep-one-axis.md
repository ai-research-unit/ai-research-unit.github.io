# __The Normaliser: The Unitaries That Keep One Axis__

## Introduction

Unitary conjugation of the algebra sends one declared context to another; the contexts it sends a given one to are the contexts of the rotated axis. The set of the unitaries that send a context to itself is its normaliser. This article computes the action, proves the transitivity on the sphere of the axes, computes the normaliser as a torus times one exchange, and states the infinitesimal form: a one-parameter group keeps the axis exactly when its generator commutes with the involution.

**Question.** Which unitaries keep a declared context, which unitaries move its axis, and what does the algebra say about the stability of an axis?

**Answer.** Every unitary acts by $\vec u_{\mathrm r}\mapsto R\vec u_{\mathrm r}$ with $R\in SO(3)$, and every rotation is obtained. The normaliser of the context is the set of the elements $d_+\tilde\Pi_{\mathrm{id},++}+d_-\tilde\Pi_{\mathrm{id},--}$ with $|d_\pm|=1$, together with its coset by the exchange $\vec u_2$; it is the stabiliser of the unordered pair of projectors. Infinitesimally, the generator keeps the axis exactly when it lies in the declared context; the algebra gives no rule that an axis be selected.

## Unitary Conjugation and the Rotation

**Definition.** An element $\tilde U$ is **unitary** when $\tilde U^{*}\tilde U=\tilde U\tilde U^{*}=e_t$. The **conjugation** by a unitary is the map $X\mapsto\tilde U X\tilde U^{*}$.

**Theorem (conjugation is a $*$-automorphism).** For a unitary $\tilde U$ the map $X\mapsto\tilde U X\tilde U^{*}$ is an algebra automorphism preserving the star and the trace, and it sends the pair of projectors at $\vec u_{\mathrm r}$ to a pair of projectors at a unit vector.
*Proof.* Multiplicativity and the star are $\tilde U^{*}\tilde U=e_t$; the trace is cyclicity. The image $\tilde U\tilde\Pi_{\mathrm{id},++}\tilde U^{*}$ is Hermitian, idempotent, of trace one and of rank one, so it is a projector of the form $\tfrac12(e_t+i\vec u')$ with $\vec u'$ a real unit vector by the pure-state computation of [The Biquaternion Algebra and Its Involution](the-biquaternion-algebra-and-its-involution-conventions-for-the-reduced-theory.html).

**Theorem (the action on the axis).** For a unitary $\tilde U$ there is a rotation $R\in SO(3)$ with
$$
\tilde U(i\vec u_{\mathrm r})\tilde U^{*}=i(R\vec u_{\mathrm r}),\qquad
\tilde U\mathbb{A}_{\vec u_{\mathrm r}}\tilde U^{*}=\mathbb{A}_{R\vec u_{\mathrm r}} .
$$
The map $\tilde U\mapsto R$ is a homomorphism of groups with kernel the scalars of modulus one. On the projectors, $\tilde U\tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r})\tilde U^{*}=\tilde\Pi_{\mathrm{id},++}(R\vec u_{\mathrm r})$.
*Proof.* The image of $i\vec u_{\mathrm r}$ is Hermitian, squares to $e_t$ and has trace zero, hence is $i\vec u'$ with $\vec u'$ real unit; the map $\vec u_{\mathrm r}\mapsto\vec u'$ preserves the dot product, because the anticommutator of two images is the image of the anticommutator, so it is an orthogonal map $R$; determinant plus one because the unitary group is connected and the map is continuous into $O(3)$. Composing two unitaries composes the two images, which is the homomorphism statement. If $R$ is the identity for every axis then $\tilde U$ commutes with every $i\vec u$, hence with every element of $\mathbb{B}$; the centre of the algebra is the scalars, and unitarity leaves the scalars of modulus one. The projector statement is the image of the two projectors, which are the two elements with eigenvalues $\pm1$.

**Theorem (a rotation is obtained).** Let $\vec w$ be a real unit pure element, $\vec u_{\mathrm r}$ an axis orthogonal to $\vec w$, and $\phi\in\mathbb{R}$. Then
$$
\tilde U:=\cos\phi+\vec w\sin\phi
$$
is unitary, and
$$
\tilde U(i\vec u_{\mathrm r})\tilde U^{*}=i(R\vec u_{\mathrm r}),\qquad R\vec u_{\mathrm r}=\vec u_{\mathrm r}\cos 2\phi+(\vec w\times\vec u_{\mathrm r})\sin 2\phi .
$$
Hence the action on the sphere of the axes is transitive: any axis is carried to any other.
*Proof.* $\vec w^{*}=-\vec w$ gives $\tilde U^{*}=\cos\phi-\vec w\sin\phi$ and $\tilde U\tilde U^{*}=(\cos^{2}\phi-\vec w^{2}\sin^{2}\phi)=(\cos^{2}\phi+\sin^{2}\phi)e_t$. The conjugation is
$$
(\cos\phi+\vec w\sin\phi)\,\vec u_{\mathrm r}\,(\cos\phi-\vec w\sin\phi)
=\vec u_{\mathrm r}\cos 2\phi+2(\vec u_{\mathrm r}\cdot\vec w)\vec w\sin^{2}\phi+(\vec w\times\vec u_{\mathrm r})\sin 2\phi,
$$
by $\vec w\vec u_{\mathrm r}-\vec u_{\mathrm r}\vec w=2\vec w\times\vec u_{\mathrm r}$ and $\vec w\vec u_{\mathrm r}\vec w=\vec u_{\mathrm r}-2(\vec u_{\mathrm r}\cdot\vec w)\vec w$; with $\vec u_{\mathrm r}\cdot\vec w=0$ this is the display. Transitivity is then the transitivity of the rotations of the sphere.

## The Normaliser of a Declared Context

**Definition.** The **normaliser** of the declared context is
$$
N(\mathbb{A}_{\vec u_{\mathrm r}}):=\bigl\{\tilde U\text{ unitary}:\ \tilde U\mathbb{A}_{\vec u_{\mathrm r}}\tilde U^{*}=\mathbb{A}_{\vec u_{\mathrm r}}\bigr\}.
$$

**Theorem (the normaliser is the stabiliser of the unordered pair).** A unitary $\tilde U$ normalises $\mathbb{A}_{\vec u_{\mathrm r}}$ exactly when it fixes the set $\{\tilde\Pi_{\mathrm{id},++},\tilde\Pi_{\mathrm{id},--}\}$, that is, exactly when
$$
\tilde U\tilde\Pi_{\mathrm{id},++}\tilde U^{*}=\tilde\Pi_{\mathrm{id},++},\qquad \text{or}\qquad \tilde U\tilde\Pi_{\mathrm{id},++}\tilde U^{*}=\tilde\Pi_{\mathrm{id},--}.
$$
*Proof.* The context is the span of the projectors, so it is fixed exactly when their set is; and an automorphism of the two-dimensional commutative algebra permutes its two primitive idempotents.

**Theorem (the two cosets).** Let $\vec u_2$ be a real unit element orthogonal to $\vec u_{\mathrm r}$. Then
$$
N(\mathbb{A}_{\vec u_{\mathrm r}})=\bigl\{d_+\tilde\Pi_{\mathrm{id},++}+d_-\tilde\Pi_{\mathrm{id},--}:\ |d_+|=|d_-|=1\bigr\}
\;\cup\;
\vec u_2\,\bigl\{d_+\tilde\Pi_{\mathrm{id},++}+d_-\tilde\Pi_{\mathrm{id},--}:\ |d_+|=|d_-|=1\bigr\},
$$
a torus together with one coset; the second coset exchanges the two projectors.
*Proof.* If $\tilde U$ fixes $\tilde\Pi_{\mathrm{id},++}$ and $\tilde\Pi_{\mathrm{id},--}$ then it commutes with $S$ and lies in the centraliser $C(S)=\mathbb{A}_{\vec u_{\mathrm r}}$ by [The Centraliser of a Hermitian Root](the-centraliser-of-a-hermitian-root-the-copy-of-the-reduced-algebra.html); writing $\tilde U=d_+\tilde\Pi_{\mathrm{id},++}+d_-\tilde\Pi_{\mathrm{id},--}$, unitarity is $|d_+|^2=|d_-|^2=1$. If $\tilde U$ exchanges them, then $\tilde U\tilde\Pi_{\mathrm{id},++}\tilde U^{*}=\tilde\Pi_{\mathrm{id},--}$ and $\tilde U S\tilde U^{*}=-S$. The element $\vec u_2$ is unitary ($\vec u_2^{*}=-\vec u_2$, so $\vec u_2\vec u_2^{*}=-\vec u_2^{2}=e_t$) and satisfies
$$
\vec u_2(i\vec u_{\mathrm r})\vec u_2^{*}=-i\,\vec u_2\vec u_{\mathrm r}\vec u_2=-i\vec u_{\mathrm r},
$$
because $\vec u_2\vec u_{\mathrm r}\vec u_2=\vec u_{\mathrm r}$ for orthogonal unit vectors. Hence $\vec u_2$ lies in the second set, and the quotient of any element of the second coset by $\vec u_2$ lies in the first.

**Corollary (the normaliser has two components).** $N(\mathbb{A}_{\vec u_{\mathrm r}})$ is the semidirect product of the torus $\{d_+\tilde\Pi_{\mathrm{id},++}+d_-\tilde\Pi_{\mathrm{id},--}\}\cong T^{2}$ with the group of order two generated by the exchange; the exchange acts on the torus by $(d_+,d_-)\mapsto(d_-,d_+)$.
*Proof.* The two displays are the two cosets; conjugating the torus by $\vec u_2$ exchanges the projectors, hence exchanges the two scalars.

**The exchange is the orientation bit in the group.** The exchange $\vec u_2$ depends on the transverse direction chosen, but its coset does not: any two such unit vectors differ by an element of the torus. The discrete part of the normaliser is the exchange itself.

## The Infinitesimal Form

**Definition.** A one-parameter group of unitaries is $\tilde U(t)=e^{-it\tilde H}$ with $\tilde H$ Hermitian; the **generator** is $\tilde H$.

**Theorem (the generator condition).** The one-parameter group keeps the declared context for all $t$ exactly when
$$
[\tilde H,S]=0,
$$
that is, exactly when $\tilde H\in\mathbb{A}_{\vec u_{\mathrm r}}$, that is, exactly when $\tilde H$ is diagonal in the Peirce basis:
$$
\tilde H=h_+\tilde\Pi_{\mathrm{id},++}+h_-\tilde\Pi_{\mathrm{id},--},\qquad h_\pm\in\mathbb{R}.
$$
*Proof.* $\tilde U(t)S\tilde U(t)^{*}=S$ for all $t$ differentiates to $[\tilde H,S]=0$; the centraliser of $S$ is $\mathbb{A}_{\vec u_{\mathrm r}}$; a Hermitian element of the plane is a real combination of the two projectors. The off-diagonal Peirce components of $\tilde H$ are the ones that move the axis, and they enter the derivative at the first order as the mixed corners.

**What the algebra says about stability.** The algebra supplies a criterion — commutation with the involution — and nothing more. It does not single out an axis, it does not select one, and it contains no environment. A sentence about an environment selecting an axis is a statement about the physics and has no counterpart here.

## Summary

- Unitary conjugation acts on the axes by a rotation: $\tilde U(i\vec u_{\mathrm r})\tilde U^{*}=i(R\vec u_{\mathrm r})$, $\tilde U\mathbb{A}_{\vec u_{\mathrm r}}\tilde U^{*}=\mathbb{A}_{R\vec u_{\mathrm r}}$, with all of $SO(3)$ obtained.
- The normaliser is the set of $d_+\tilde\Pi_{\mathrm{id},++}+d_-\tilde\Pi_{\mathrm{id},--}$ with $|d_\pm|=1$, together with its coset by the exchange $\vec u_2$.
- The normaliser is the stabiliser of the unordered pair of projectors; its two components are the torus and the exchange.
- A one-parameter group keeps the axis exactly when its Hermitian generator lies in $\mathbb{A}_{\vec u_{\mathrm r}}$, that is, when it is diagonal in the Peirce basis.
- The algebra provides the criterion and selects no axis.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\tilde U$ | a unitary, $\tilde U^{*}\tilde U=e_t$ |
| $R\in SO(3)$ | the rotation induced by $\tilde U$ on the axes |
| $N(\mathbb{A}_{\vec u_{\mathrm r}})$ | the normaliser of the declared context |
| $\vec u_2$ | the exchange, a real unit vector orthogonal to the axis |
| $d_\pm$ | phases, $|d_\pm|=1$ |
| $\tilde H$ | a Hermitian generator, $\tilde U(t)=e^{-it\tilde H}$ |

## Further Reading

- [Biquaternion Versors and the Orthogonal Group](biquaternion-versors-and-the-orthogonal-group.html), for the versor description of the rotations used here.
- [The Clifford Group and the Frame Stabiliser](the-clifford-group-and-the-frame-stabiliser.html), for the stabilisers of a frame.
- [The Centraliser in the Biquaternion Algebra](the-centraliser-in-the-biquaternion-algebra.html), where $C(S)=\mathbb{A}_{\vec u_{\mathrm r}}$ is proved in the general classification.
- [The Group of Invertibles of the Algebra of the Reduced Biquaternions](the-group-of-invertibles-of-the-algebra-of-the-reduced-biquaternions.html), for the invertible group of the reduced layer whose unitaries appear here.
- [The Unitary Group of the Reduced Biquaternion Algebra](the-unitary-group-of-the-reduced-biquaternion-algebra.html). The reduced counterpart in the prior category *Reduced Biquaternions*.
