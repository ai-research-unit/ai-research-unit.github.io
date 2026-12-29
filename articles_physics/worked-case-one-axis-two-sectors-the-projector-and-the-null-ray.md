# __Worked Case: One Axis, Two Sectors — the Projector and the Null Ray__

## Introduction

**The question.** The chosen axis is one datum. What is it in each of the two sectors of the algebra, and what does the switch between the sectors carry?

**The answer.** In the informational sector $\mathbb{B}_{\Psi}$ the axis is the Hermitian root $i\vec u$ with its two projectors $\tilde\Pi_{\pm}=\tfrac12(e_t\pm i\vec u)$: idempotent, Hermitian, trace one. In the material sector $\mathbb{B}_{\Phi}$ the same axis is the pair of elements $\nu_{\pm}=i\tilde\Pi_{\pm}=\tfrac12(i e_t\mp\vec u)$: anti-Hermitian, $N$-null, of square $-\tilde\Pi_{\pm}$. The switch is multiplication by $i$; it preserves neither the product nor idempotence, so it carries a Boolean bit to a pair of null elements and no algebra to an algebra of the same kind.

**The numbers.** The axis is once more

$$
\vec u=\tfrac35\vec e_x+\tfrac45\vec e_z,\qquad \vec u^{2}=-e_t,\qquad \lvert\vec u\rvert=1 .
$$

**The conventions.** $\mathbb{B}_{\Psi}$ is the eigenspace of ${}^{*}$ with eigenvalue $+1$ (Hermitian), $\mathbb{B}_{\Phi}$ the eigenspace with eigenvalue $-1$ (anti-Hermitian); $i$ is central and swaps them. The norm is $N(\tilde Q)=\tilde Q\tilde Q^{\natural}=Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}$, with ${}^{\natural}$ keeping the scalar and negating the vectors. The reading follows [One Axis, Two Sectors: The Measurement Axis and the Null Ray](one-axis-two-sectors-the-measurement-axis-and-the-null-ray.html).

## 1. The Axis in the Informational Sector

$$
\tilde\Pi_{\pm}=\tfrac12(e_t\pm i\vec u)=\tfrac12e_t\pm\tfrac3{10}i\vec e_x\pm\tfrac25i\vec e_z .
$$

- **Hermitian:** $(i\vec u)^{*}=i\vec u$, since ${}^{*}$ conjugates the coefficient and negates the vector.
- **Idempotent:** $(i\vec u)^{2}=e_t$, so $\tilde\Pi_{\pm}^{2}=\tilde\Pi_{\pm}$.
- **Complete and orthogonal:** $\tilde\Pi_++\tilde\Pi_-=e_t$, $\tilde\Pi_+\tilde\Pi_-=0$.
- **Spectrum:** in the $2\times2$ representation $\vec e_{\imath}\mapsto-i\sigma_{\imath}$, $i\vec u\mapsto\vec u\cdot\vec\sigma$, the element $\tilde\Pi_+$ maps to $\tfrac12(I+\vec u\cdot\vec\sigma)$: eigenvalues $1$ and $0$, trace $1$, rank one.

This is the measurement axis of the declared context: the two eigenvalues are the two alternatives of the bit, and the two weights of a state on them are $p_\pm=2\,\mathrm{Sc}(\tilde\Pi_\pm\tilde\varpi)$.

## 2. The Same Axis in the Material Sector

Multiply by $i$: since $i(\pm i\vec u)=\mp\vec u$,

$$
\nu_{\pm}=i\tilde\Pi_{\pm}=\tfrac12(i e_t\mp\vec u),\qquad
\nu_+=\bigl(\tfrac i2,-\tfrac3{10},0,-\tfrac25\bigr),\quad
\nu_-=\bigl(\tfrac i2,+\tfrac3{10},0,+\tfrac25\bigr).
$$

- **Anti-Hermitian:** $\nu_{\pm}^{*}=-\nu_{\pm}$. Check for $\nu_+$: $\overline{\tfrac i2}e_t-\bigl(-(-\tfrac3{10})\bigr)\vec e_x-\bigl(-(-\tfrac25)\bigr)\vec e_z=(-\tfrac i2,\tfrac3{10},0,\tfrac25)=-\nu_+$.
- **$N$-null:**

$$
N(\nu_+)=\Bigl(\tfrac i2\Bigr)^{2}+\Bigl(\tfrac3{10}\Bigr)^{2}+\Bigl(\tfrac25\Bigr)^{2}
=-\tfrac14+\tfrac9{100}+\tfrac{16}{100}=0 .
$$

- **Square:** $\nu_{\pm}^{2}=i^{2}\tilde\Pi_{\pm}^{2}=-\tilde\Pi_{\pm}$; the element is not idempotent and **not** a projector. In the $2\times2$ representation $\nu_+\mapsto\tfrac i2(I+\vec u\cdot\vec\sigma)$: eigenvalues $i$ and $0$, determinant $0$ — a rank-one nilpotent matrix.
- **Products and sum:** $\nu_+\nu_-=i^{2}\tilde\Pi_+\tilde\Pi_-=0$, and $\nu_++\nu_-=i e_t$; their difference is $\nu_--\nu_+=-\vec u$.

**A caution about the word null.** $\tilde\Pi_+$ itself is also $N$-null, $\tfrac14-\tfrac{9}{100}-\tfrac{16}{100}=0$, because it is rank one. Nullness is not what the switch changes. What the switch changes is the square and the reality: the Hermitian idempotent $\tilde\Pi_+$ goes to the anti-Hermitian element $\nu_+$ of square $-\tilde\Pi_+$. The two sectors are read by different tests — idempotence and Hermiticity on one side, the square and the $N$-norm and the anti-Hermitian eigenspace on the other.

## 3. The Switch Is Not a Homomorphism

The map $i\cdot$ is $\mathbb{C}$-linear and a bijection $\mathbb{B}_{\Psi}\leftrightarrow\mathbb{B}_{\Phi}$, and $i\cdot i\cdot=-\mathrm{id}$: it squares to minus one, not to one. On products it gives

$$
(iX)(iY)=-XY ,
$$

so it reverses the product's sign and takes a non-zero product with it. Consequences:

| in $\mathbb{B}_{\Psi}$ | in $\mathbb{B}_{\Phi}$ |
| --- | --- |
| $\tilde\Pi_{\pm}^{2}=\tilde\Pi_{\pm}$ | $\nu_{\pm}^{2}=-\tilde\Pi_{\pm}$, not idempotent |
| $\tilde\Pi_++\tilde\Pi_-=e_t$ | $\nu_++\nu_-=i e_t$ |
| $\tilde\Pi_+\tilde\Pi_-=0$ | $\nu_+\nu_-=0$ |
| Hermitian, trace $1$ | anti-Hermitian, trace $i$ |
| weight $p=2\,\mathrm{Sc}(\tilde\Pi\tilde\varpi)$ | no state, no weight |

A map sending an idempotent to a non-idempotent is not an algebra map. **The switch carries the objects and not their multiplication**: the Boolean skeleton of the measurement side has no image that is a Boolean skeleton of the material side.

## 4. What the Two Readings Share and What They Do Not

**Shared.** One datum: the axis $\vec u$. One pair of elements: $\tilde\Pi_{\pm}$ and their images $\nu_{\pm}$; the images are the two null directions of the material sector along the axis, and no second declaration is spent to obtain them. The sum $\nu_++\nu_-=ie_t$ returns the central unit, and $\nu_--\nu_+=-\vec u$ returns the axis itself.

**Not shared.** Everything that needs the product: idempotence, orthogonality as a lattice of projections, the Boolean bit, the Born weight on a state. The material-side pair obeys $\nu_\pm^{2}=-\tilde\Pi_\pm$, whose right-hand side is Hermitian, so the square of a material element need not stay in the material sector. That is the sign of the failure: $\mathbb{B}_{\Phi}$ is not closed under the Jordan product with the sign that would make it an algebra of observables.

**What the example does not claim.** No isomorphism of algebras between the two sectors exists; no light ray is a measurement and no measurement is a field. The two readings are two readings of one axis, and the link between them is a link of objects, not of structures.

## Checks

| check | expression | value |
| --- | --- | --- |
| projectors Hermitian | $(\tilde\Pi_\pm)^{*}-\tilde\Pi_\pm$ | $0$ |
| projectors idempotent | $\tilde\Pi_\pm^{2}-\tilde\Pi_\pm$ | $0$ |
| projectors orthogonal, complete | $\tilde\Pi_+\tilde\Pi_-$, $\tilde\Pi_++\tilde\Pi_-$ | $0$, $e_t$ |
| images anti-Hermitian | $\nu_\pm^{*}+\nu_\pm$ | $0$ |
| images $N$-null | $N(\nu_+)$, $N(\nu_-)$ | $0,\ 0$ |
| images not idempotent | $\nu_\pm^{2}+\tilde\Pi_\pm$ | $0$ |
| images' products and sum | $\nu_+\nu_-$, $\nu_++\nu_-$ | $0$, $i e_t$ |
| switch on products | $(iX)(iY)+XY$ for $X=Y=\tilde\Pi_+$ | $0$ |
| trace | $\operatorname{tr}\tilde\Pi_+$, $\operatorname{tr}\nu_+$ | $1,\ i$ |

The residuals are exact; the arithmetic was checked in the $2\times2$ representation $\vec e_{\imath}\mapsto-i\sigma_{\imath}$, where $\tilde\Pi_+\mapsto\tfrac12(I+\vec u\cdot\vec\sigma)$ and $\nu_+\mapsto\tfrac i2(I+\vec u\cdot\vec\sigma)$.

## Summary

- One axis $\vec u$: in $\mathbb{B}_{\Psi}$ it is the Hermitian root $i\vec u$ and the two projectors $\tilde\Pi_\pm=\tfrac12(e_t\pm i\vec u)$; in $\mathbb{B}_{\Phi}$ it is the two $N$-null elements $\nu_\pm=i\tilde\Pi_\pm=\tfrac12(i e_t\mp\vec u)$.
- The projector is idempotent, Hermitian, trace $1$; its image is anti-Hermitian, $N$-null, of square $-\tilde\Pi$ and trace $i$.
- The switch $i\cdot$ is a real-linear bijection with $(iX)(iY)=-XY$: it preserves neither product nor idempotence, so a Boolean bit goes to a pair of null elements and no algebra goes to an algebra.
- The two readings share the datum and nothing else; neither authenticates the other.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\mathbb{B}_{\Psi}$, $\mathbb{B}_{\Phi}$ | the Hermitian and the anti-Hermitian sectors |
| $\tilde\Pi_\pm$ | $\tfrac12(e_t\pm i\vec u)$, the two projectors |
| $\nu_\pm$ | $i\tilde\Pi_\pm=\tfrac12(i e_t\mp\vec u)$, the two $N$-null elements |
| $i\cdot$ | the switch: a real-linear bijection, not an algebra map |
| $N$ | the quaternionic norm $\tilde Q\tilde Q^{\natural}$ |

## Further Reading

- [One Axis, Two Sectors: The Measurement Axis and the Null Ray](one-axis-two-sectors-the-measurement-axis-and-the-null-ray.html)
- [The Chosen Axis: One Direction, One Involution, One Bit](the-chosen-axis-one-direction-one-involution-one-bit.html)
- [The Switch and the Corners: How Multiplication by $i$ Meets a Peirce Basis](the-switch-and-the-corners-multiplication-by-i-and-the-peirce-basis.html)
- [Worked Case: One Qubit, One Chosen Axis](worked-case-one-qubit-one-chosen-axis-the-bit-the-dephasing-and-the-transverse-part.html), for the weights and the channel of the projector side.
