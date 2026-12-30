# __The Normaliser of the Material Layer at a Declared Axis: The Torus and the Exchange__

## Introduction

A material layer $\mathcal M_{\vec u_{\mathrm r}}=\operatorname{span}_{\mathbb R}\{ie_t,\vec u_{\mathrm r}\}$ is a plane inside the material sector. The unitaries that send it to itself, and the congruences that send it to itself, are the two symmetry questions of the layer; both answers are computed here, and they differ: the unitary normaliser acts on the layer through a single reflection, while the congruence adds the boosts.

**Question.** Which unitaries keep the layer, how do they act on it, and which congruences keep it?

**Answer.** $\tilde U\mathcal M_{\vec u_{\mathrm r}}\tilde U^{*}=\mathcal M_{\vec u_{\mathrm r}}$ if and only if $\tilde U\mathbb A_{\vec u_{\mathrm r}}\tilde U^{*}=\mathbb A_{\vec u_{\mathrm r}}$, that is if and only if $\tilde U\in N(\mathbb A_{\vec u_{\mathrm r}})=\mathbb T^{2}\rtimes\mathbb Z_{2}$. The torus acts trivially on the layer; the exchange acts by $(a,b)\mapsto(a,-b)$, a reflection that swaps the two null rays and fixes the scalar line. The congruence stabiliser adds the one-parameter group of boosts $\cosh\theta\,e_t+i\sinh\theta\,\vec u_{\mathrm r}$, acting by the hyperbolic rotation of angle $2\theta$.

## The Unitaries That Keep the Layer

**Theorem (the normaliser of the layer).** For a unitary $\tilde U$,
$$
\tilde U\mathcal M_{\vec u_{\mathrm r}}\tilde U^{*}=\mathcal M_{\vec u_{\mathrm r}}
\iff
\tilde U\mathbb A_{\vec u_{\mathrm r}}\tilde U^{*}=\mathbb A_{\vec u_{\mathrm r}}
\iff
\tilde U\in N(\mathbb A_{\vec u_{\mathrm r}})=\mathbb T^{2}\rtimes\mathbb Z_{2}.
$$
*Proof.* $\mathbb A_{\vec u_{\mathrm r}}=\mathbb C\cdot\mathcal M_{\vec u_{\mathrm r}}$ and $\mathcal M_{\vec u_{\mathrm r}}=\mathbb A_{\vec u_{\mathrm r}}\cap\mathbb B_\Phi$, and a unitary conjugation preserves the star and the sector; so a unitary keeps the layer exactly when it keeps the context. The normaliser of the context is the stabiliser of the unordered pair of projectors, $\{d_+\tilde\Pi_{\mathrm{id},++}+d_-\tilde\Pi_{\mathrm{id},--}:\lvert d_\pm\rvert=1\}$ together with its coset by the exchange $i\vec\nu$ with $\vec\nu\perp\vec u_{\mathrm r}$; that is $\mathbb T^{2}\rtimes\mathbb Z_{2}$.

**Theorem (the torus acts trivially).** Every element of the torus $\mathbb T^{2}$ lies in $\mathbb A_{\vec u_{\mathrm r}}$, commutes with $\mathcal M_{\vec u_{\mathrm r}}\subset\mathbb A_{\vec u_{\mathrm r}}$, and acts on the layer as the identity.
*Proof.* $d_+\tilde\Pi_{\mathrm{id},++}+d_-\tilde\Pi_{\mathrm{id},--}\in\mathbb A_{\vec u_{\mathrm r}}$; the layer is abelian and the context is commutative, so the conjugation is the identity on the layer.

**Theorem (the exchange reflects the layer).** Let $\vec\nu$ be a real unit vector orthogonal to $\vec u_{\mathrm r}$ and $\tilde U=i\vec\nu$. Then $\tilde U^{*}=\tilde U$, $\tilde U^{2}=e_t$, and
$$
\tilde U(ie_t)\tilde U^{*}=ie_t,\qquad
\tilde U\vec u_{\mathrm r}\tilde U^{*}=-\vec u_{\mathrm r},\qquad
\tilde U(a\,ie_t+b\,\vec u_{\mathrm r})\tilde U^{*}=a\,ie_t-b\,\vec u_{\mathrm r}.
$$
So the exchange acts on the layer by the reflection $(a,b)\mapsto(a,-b)$: it fixes the imaginary scalar line pointwise, swaps the two rays $i\tilde\Pi_{\mathrm{id},\pm\pm}$, and preserves $N$.
*Proof.* $(i\vec\nu)^{*}=i\vec\nu$ and $(i\vec\nu)^{2}=-\vec\nu^{2}=e_t$. The conjugation is $\tilde U(i\vec u_{\mathrm r})\tilde U^{*}=i(i\vec\nu\vec u_{\mathrm r}(i\vec\nu))=-i\,\vec\nu\vec u_{\mathrm r}\vec\nu=-i(\vec u_{\mathrm r}-2(\vec u_{\mathrm r}\cdot\vec\nu)\vec\nu)=-i\vec u_{\mathrm r}$ when $\vec u_{\mathrm r}\cdot\vec\nu=0$, using $\vec\nu\vec u_{\mathrm r}\vec\nu=\vec u_{\mathrm r}-2(\vec u_{\mathrm r}\cdot\vec\nu)\vec\nu$. Hence $i\vec u_{\mathrm r}\mapsto-i\vec u_{\mathrm r}$ and $\vec u_{\mathrm r}\mapsto-\vec u_{\mathrm r}$.

**Corollary (the induced group is one bit).** The image of $N(\mathcal M_{\vec u_{\mathrm r}})$ in the linear group of the layer is $\{\mathrm{id},\text{reflection}\}\cong\mathbb Z_{2}$, and its kernel is the torus. In the material Lie algebra this quotient is the Weyl group of the Cartan subalgebra: $N(\mathcal M_{\vec u_{\mathrm r}})/\mathbb T^{2}=\{1,s\}\cong\mathbb Z_{2}$.

**Remark (the same bit as the informational one).** The exchange is the element of the normaliser that exchanges the two projectors; on the Hermitian plane it swaps the two ends of the state segment, and on the material layer it swaps the two null rays. It is the same one-bit datum read in the two planes.

## The Congruences That Keep the Layer

**Theorem (the boosts).** For $\theta\in\mathbb R$ the element $\tilde Q_\theta=\cosh\theta\,e_t+i\sinh\theta\,\vec u_{\mathrm r}$ has $N(\tilde Q_\theta)=1$, commutes with $\mathcal M_{\vec u_{\mathrm r}}$, and acts by the hyperbolic rotation of the plane
$$
\mathrm{Sd}_{\tilde Q_\theta}(a\,ie_t+b\,\vec u_{\mathrm r})
=(\cosh 2\theta\,a-\sinh 2\theta\,b)\,ie_t+(-\sinh 2\theta\,a+\cosh 2\theta\,b)\,\vec u_{\mathrm r}.
$$
*Proof.* $\tilde Q_\theta$ is Hermitian with $\tilde Q_\theta^{2}=(\cosh^{2}\theta+\sinh^{2}\theta)e_t+2i\cosh\theta\sinh\theta\,\vec u_{\mathrm r}$, so $\mathrm{Sd}_{\tilde Q_\theta}(ie_t)=i\tilde Q_\theta^{2}=i\cosh2\theta\,e_t-\sinh2\theta\,\vec u_{\mathrm r}$ and $\mathrm{Sd}_{\tilde Q_\theta}(\vec u_{\mathrm r})=\tilde Q_\theta\vec u_{\mathrm r}\tilde Q_\theta^{*}=\cosh2\theta\,\vec u_{\mathrm r}-i\sinh2\theta\,e_t$; the two columns give the matrix.

**Corollary (the stabiliser of the layer in the congruence group).** A congruence $\mathrm{Sd}_{\tilde Q}$ with $\lvert N(\tilde Q)\rvert=1$ keeps $\mathcal M_{\vec u_{\mathrm r}}$ exactly when $\tilde Q$ is monomial in a basis adapted to the axis (diagonal or anti-diagonal in the matrix model at $\vec u_{\mathrm r}=\vec e_z$). On the layer the diagonal part acts by the boosts of the theorem and the anti-diagonal part by the reflection of the exchange; the induced group is the two-component subgroup of $O(1,1)$ generated by the hyperbolic rotations and $(a,b)\mapsto(a,-b)$, and the sign of the scalar coordinate $a$ is never reversed.
*Proof.* In the basis at the axis the layer is the set of diagonal anti-Hermitian matrices $\operatorname{diag}(i\alpha,i\beta)$ and $\mathrm{Sd}_{\tilde Q}$ sends it to $\{\tilde Q\operatorname{diag}(i\alpha,i\beta)\tilde Q^{*}\}$; that set is diagonal for all $\alpha,\beta$ exactly when $\tilde Q$ is monomial. The diagonal part is the boost $\tilde Q_\theta$ up to phases, the anti-diagonal part is $\tilde Q_\theta\tilde U$ with $\tilde U$ the exchange, and the two displays of the theorems give the actions. For a boost the coefficient of $ie_t$ in $\mathrm{Sd}(ie_t)$ is $\cosh2\theta>0$ and the exchange fixes $ie_t$, so no element of the stabiliser sends $ie_t$ to a negative multiple of itself.

**Remark (what a congruence off the stabiliser does).** A congruence whose matrix is not monomial in the basis at the axis does not keep the layer: it carries it to a two-plane of $\mathbb B_\Phi$ which is not abelian and contains no line through the centre, so the image is not a layer (the example is in [The Strata on the Material Layer](the-strata-on-the-material-layer-at-a-declared-axis-the-four-cells-in-the-plane.html)). The family of layers is therefore not a congruence orbit; it is a unitary orbit, and only the monomial part of the congruence group acts inside a layer.

## Summary

- The unitaries that keep the layer are those that keep the context: $N(\mathcal M_{\vec u_{\mathrm r}})=\mathbb T^{2}\rtimes\mathbb Z_{2}$.
- The torus acts trivially on the layer; the exchange acts by the reflection $(a,b)\mapsto(a,-b)$, fixing the scalar line and swapping the two null rays.
- The image of the unitary normaliser on the layer is $\mathbb Z_{2}$, the Weyl group of the Cartan subalgebra.
- The congruence stabiliser adds the boosts $\cosh\theta\,e_t+i\sinh\theta\,\vec u_{\mathrm r}$ of norm one, acting by the hyperbolic rotation of angle $2\theta$; with the reflection they give the two components of $O(1,1)$ preserving the sign of the scalar coordinate.
- The exchange is the same bit in the two planes: it swaps the ends of the state segment and the two null rays.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathcal M_{\vec u_{\mathrm r}}$ | the material layer $\operatorname{span}_{\mathbb R}\{ie_t,\vec u_{\mathrm r}\}$ |
| $N(\mathbb A_{\vec u_{\mathrm r}})$ | the unitary normaliser $\mathbb T^{2}\rtimes\mathbb Z_{2}$ |
| $\tilde U=i\vec\nu$, $\vec\nu\perp\vec u_{\mathrm r}$ | the exchange |
| $\tilde Q_\theta$ | the boost $\cosh\theta\,e_t+i\sinh\theta\,\vec u_{\mathrm r}$ |
| $\mathrm{Sd}_{\tilde Q}$ | the congruence $\tilde Q_1\mapsto\tilde Q\tilde Q_1\tilde Q^{*}$ |

## Further Reading

- [The Normaliser: The Unitaries That Keep One Axis](the-normaliser-the-unitaries-that-keep-one-axis.html), the normaliser of the context and its action on the axes.
- [The Material Layer at a Declared Axis: The Plane, the Two Rays and the Cartan Subalgebra](the-material-layer-at-a-declared-axis-the-plane-the-two-rays-and-the-cartan-subalgebra.html), the layer and its rays.
- [The Congruence Group, the Operators and the Orbits of the Material Sector](material-theory-congruence-group-operators-and-orbits.html), the congruence group $|N(\tilde Q)|=1\cong\mathrm{PSL}_2(\mathbb C)$.
- [The Cartan Subalgebras, the Roots and the Real Forms of a Material Lie Algebra](the-cartan-subalgebras-the-roots-and-the-real-forms-of-a-material-lie-algebra.html), the Cartan subalgebra and its Weyl group.
- [The Reduced Material Theory on Biquaternions: A Declared Axis and Its Material Layer](the-reduced-material-theory-on-biquaternions-a-declared-axis-and-its-material-layer.html), the section lead.
- [The Congruence Group, the Operators and the Orbits of the Material Sector](the-congruence-group-the-operators-and-the-orbits-of-the-material-sector.html). The reduced counterpart in the prior category *Reduced Biquaternions*.
