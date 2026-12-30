# __The Calculus of a Declared Context: What the Layer Supplies and What It Does Not__

## Introduction

The declared context is a commutative algebra of dimension two. This article states its calculus: the product law, the functional calculus, the two-idempotent decomposition and the derivative calculus of the dual numbers; then it states exactly what the layer cannot supply: no commutator, no coherence, no interference, and no continuous motion of its own states under the unitaries that keep the axis (the exchange relabels the segment).

**Question.** What does the calculus of a declared context look like, and what are its limits?

**Answer.** In $\mathbb{A}_{\vec u_{\mathrm r}}=\mathbb{C}\oplus\mathbb{C}$ every product is pointwise in the idempotent coordinates, every function is evaluated at the two idempotent values, and a polynomial of a nilpotent is a Taylor polynomial of order one. The layer has no commutator and no interference term; a unitary evolution that keeps the axis and lies in the identity component commutes with the context and therefore fixes every state of the segment, while the exchange coset sends the Bloch parameter $s$ to $-s$; and the projection onto the context is not multiplicative on elements of different corners.

## The Pointwise Calculus

**Theorem (pointwise product).** For $X,Y\in\mathbb{A}_{\vec u_{\mathrm r}}$ with idempotent coordinates $(\alpha_+,\alpha_-)$ and $(\beta_+,\beta_-)$,
$$
XY=\alpha_+\beta_+\,\tilde\Pi_{\mathrm{id},++}+\alpha_-\beta_-\,\tilde\Pi_{\mathrm{id},--},\qquad [X,Y]=0 .
$$
*Proof.* The idempotents are orthogonal and complete and the plane is their span; the coordinates multiply componentwise by [The Reduced Biquaternion Algebra](the-reduced-biquaternion-algebra-a-commutative-two-dimensional-layer.html) read in the copy, and a pointwise product of tuples commutes.

**Corollary (no interference term).** For $X,Y\in\mathbb{A}_{\vec u_{\mathrm r}}$,
$$
(X+Y)^{2}=X^{2}+2XY+Y^{2},\qquad \|X+Y\|^{2}=\|X\|^{2}+\|Y\|^{2}+2\,\mathrm{Re}\langle X,Y\rangle,
$$
with no further term; in particular no cross term of the kind a non-commutative algebra supplies exists in the layer.
*Proof.* The first is commutativity; the second is the polarisation of the trace inner product restricted to the plane.

**Theorem (the functional calculus).** Let $p$ be a polynomial with complex coefficients and $X=\alpha_+\tilde\Pi_{\mathrm{id},++}+\alpha_-\tilde\Pi_{\mathrm{id},--}$. Then
$$
p(X)=p(\alpha_+)\tilde\Pi_{\mathrm{id},++}+p(\alpha_-)\tilde\Pi_{\mathrm{id},--}.
$$
*Proof.* The powers of the idempotents are the idempotents and the two are orthogonal: $X^{n}=\alpha_+^{n}\tilde\Pi_{\mathrm{id},++}+\alpha_-^{n}\tilde\Pi_{\mathrm{id},--}$, and linearity gives the display. Consequently a function of $X$ is the pair of the values of the function at the two coordinates, and the calculus of the plane is the calculus of two numbers.

**Corollary (every element has a square root and a logarithm).** If $\alpha_\pm$ lie in the domain of the function, $X$ has the corresponding value; in particular an invertible element of the plane has a logarithm and a square root in the plane.
*Proof.* Apply the functional calculus to the branch of the function on the two coordinates.

## The Dual Numbers and the Derivative

**Theorem (the derivative calculus).** Let $\varepsilon$ be a non-zero element of one of the mixed corners of the Peirce basis, so $\varepsilon^{2}=0$ and $\varepsilon$ is nilpotent. Then for a polynomial $p$,
$$
p(a\,e_t+\varepsilon)=p(a)e_t+p'(a)\varepsilon .
$$
*Proof.* By the binomial theorem and $\varepsilon^{2}=0$, $p(a+\varepsilon)=\sum_k \tfrac{p^{(k)}(a)}{k!}\varepsilon^{k}=p(a)+p'(a)\varepsilon$.

**The two calculi.** The radial element $\vec Q$ of a centraliser of [The Centraliser of a Hermitian Root](the-centraliser-of-a-hermitian-root-the-copy-of-the-reduced-algebra.html) has a quadratic relation with two distinct roots and its calculus is the pointwise calculus of two numbers; the non-radial element has a double root and its calculus is the Taylor calculus of order one. The layer of a **declared context** is the first kind: its two coordinates are distinct and every function is a pair of values, not a value and a derivative.

**The secondary calculus.** Functions of a nilpotent are also functions of its square, which is a scalar: $f(\varepsilon)=f(0)e_t+f'(0)\varepsilon$; so an element of the mixed corner carries exactly one derivative's worth of information, the value and the first derivative, and nothing of higher order.

## What the Layer Does Not Supply

**No commutator.** The layer is commutative; the commutator of any two of its elements is zero; the non-commutativity of $\mathbb B$ is carried entirely by the mixed corners, which the context excludes.

**No coherence.** A state of the segment has off-diagonal Peirce coordinate zero, $|\alpha|=\tfrac12|\vec s_\perp|=0$. The layer contains no state with coherence at its own axis.

**The projection is not multiplicative.** The projection $\Xi_{\vec u_{\mathrm r}}$ of [The Diagonal Projection](the-diagonal-projection-of-a-state-dephasing-as-conditional-expectation.html) is not a homomorphism:
$$
\Xi_{\vec u_{\mathrm r}}(\vec\Pi_{\mathrm{nil},+-})\,\Xi_{\vec u_{\mathrm r}}(\vec\Pi_{\mathrm{nil},-+})=0,\qquad
\Xi_{\vec u_{\mathrm r}}(\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+})=\Xi_{\vec u_{\mathrm r}}(\tilde\Pi_{\mathrm{id},++})=\tilde\Pi_{\mathrm{id},++}.
$$
*Proof.* The mixed corners lie in the kernel, and the product of the two mixed units is the projector by [The Nilpotent Pair](the-nilpotent-pair-and-the-orientation-bit.html). The two sides differ, so the projection destroys the products that build the diagonal from the off-diagonal.

**No motion of the states of the segment.** Let $\tilde U$ be a unitary that keeps the axis and let $\tilde\rho$ be a state of the segment, with Bloch vector $s\vec u_{\mathrm r}$. Then
$$
\tilde U\tilde\rho\tilde U^{*}=\tilde\rho\qquad(\tilde U\ \text{in the identity component of the normaliser}),
$$
and a $\tilde U$ in the exchange coset sends the state with Bloch vector $s\vec u_{\mathrm r}$ to the one with $-s\vec u_{\mathrm r}$.
*Proof.* $\tilde U$ lies in the normaliser: in the identity component it is $\tilde U=d_+\tilde\Pi_{\mathrm{id},++}+d_-\tilde\Pi_{\mathrm{id},--}$ with $|d_\pm|=1$ by [The Normaliser](the-normaliser-the-unitaries-that-keep-one-axis.html). Such an element commutes with every element of $\mathbb A$, so $\tilde U\tilde\rho\tilde U^{*}=\tilde\rho\tilde U\tilde U^{*}=\tilde\rho$. For the exchange the state with Bloch vector $s\vec u_{\mathrm r}$ is sent to the state with $-s\vec u_{\mathrm r}$, that is, the two weights are exchanged.

**No selection of the axis.** The layer contains no rule that makes an axis the declared one; the axis enters as a datum of the definition of $\mathbb{A}_{\vec u_{\mathrm r}}$ and the normaliser acts within it. What the algebra supplies is the list of the axes, the criterion of commutation and the transitivity of the unitary action; it supplies no dynamics that would prefer one.

**No time and no measurement.** The algebra contains no derivation, hence no canonical time; it contains no rule of measurement, hence no probability beyond the weight computed from the trace. Those are statements of the physics and the section does not supply them.

## Summary

- In $\mathbb{A}_{\vec u_{\mathrm r}}$ the product is pointwise in the idempotent coordinates; the algebra is commutative and has no commutator.
- The functional calculus evaluates a function at the two coordinates; for a nilpotent it is the Taylor calculus of order one.
- The projection onto the context is not a homomorphism: $\Xi(\vec\Pi_{\mathrm{nil},+-})\Xi(\vec\Pi_{\mathrm{nil},-+})=0$ while $\Xi(\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+})=\tilde\Pi_{\mathrm{id},++}$.
- A unitary that keeps the axis fixes every state of the segment in the identity component of the normaliser; the exchange coset sends $s$ to $-s$.
- The layer supplies no commutator, no coherence, no interference, no continuous motion, no selection, no time and no measurement.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $X=\alpha_+\tilde\Pi_{\mathrm{id},++}+\alpha_-\tilde\Pi_{\mathrm{id},--}$ | idempotent coordinates in the plane |
| $p(X)$ | functional calculus, $p(\alpha_\pm)$ on the two coordinates |
| $a\,e_t+\varepsilon$ | a dual number, the calculus with $\varepsilon^{2}=0$, $f(a)+f'(a)\varepsilon$ |
| $\Xi_{\vec u_{\mathrm r}}$ | the diagonal projection onto the plane |
| $\tilde U\tilde\rho\tilde U^{*}=\tilde\rho$ (torus), $s\mapsto-s$ (exchange) | the action of the axis's unitaries on the segment |

## Further Reading

- [The Conditional Expectation Operator](the-conditional-expectation-operator.html), for the projection as a conditional expectation in its own right.
- [The Normaliser of a Declared Context: Which Evolutions Keep the Axis](../articles_physics/the-normaliser-of-a-declared-context-which-evolutions-keep-the-axis.html), for the one-parameter groups that keep the axis.
- [The Reduced Biquaternion Algebra: A Commutative Two-Dimensional Layer](the-reduced-biquaternion-algebra-a-commutative-two-dimensional-layer.html), for the pointwise calculus of the reduced layer.
- [Dual-Numbers Algebra](dual-numbers-algebra.html), for the calculus of the nilpotent row.
- [The Rotation Group and Orientation](the-rotation-group-and-orientation.html), for the orientation of a frame and the rotations that carry one frame to another.
- [Reduced Biquaternion Elementary Functions](reduced-biquaternion-elementary-functions.html). The reduced counterpart in the prior category *Reduced Biquaternions*.
