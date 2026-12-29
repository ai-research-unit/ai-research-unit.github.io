# __The Diagonal Projection at a Chosen Axis__

## Introduction

The plane of a chosen axis is the image of one linear map of the biquaternion algebra: the map that keeps the two diagonal Peirce corners and deletes the two mixed ones. This article
defines that map, proves that it is the average of the identity and the conjugation by the involution, that it is an algebraic conditional expectation onto the plane, and computes what it
deletes. It also proves that the map is not multiplicative and does not preserve radiality.

**Question.** What is the linear map that keeps the diagonal corners of the axis, what are its properties, and what does it delete?

**Answer.** $\Xi_{\vec u_{\mathrm r}}(\tilde X)=\tilde\Pi_{\mathrm{id},++}\tilde X\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}\tilde X\tilde\Pi_{\mathrm{id},--}=\tfrac12\bigl(\tilde X+S\tilde XS\bigr)$. Its image is
$\mathbb{A}_{\vec u_{\mathrm r}}$, it fixes the plane, it is unital, trace-preserving, $*$-preserving and a bimodule map over the plane (a conditional expectation), it is idempotent and
self-adjoint for the trace inner product; its kernel is the sum of the two mixed corners, of complex dimension two (real dimension four); it is not multiplicative and it does not preserve
radiality.

## The Definition

**Definition.** For the pair $\tilde\Pi_{\mathrm{id},++},\tilde\Pi_{\mathrm{id},--}$ of the chosen axis, the **diagonal projection** is
$$
\Xi_{\vec u_{\mathrm r}}(\tilde X):=\tilde\Pi_{\mathrm{id},++}\tilde X\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}\tilde X\tilde\Pi_{\mathrm{id},--},\qquad \tilde X\in\mathbb{B}.
$$

**Theorem (the formula).** With $S=i\vec u_{\mathrm r}$,
$$
\Xi_{\vec u_{\mathrm r}}(\tilde X)=\tfrac12\bigl(\tilde X+S\tilde X S\bigr).
$$
*Proof.* Expand the right-hand side with $S=\tilde\Pi_{\mathrm{id},++}-\tilde\Pi_{\mathrm{id},--}$ and $e_t=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}$: the term $\tilde X$ splits into its four corners and
$S\tilde XS$ keeps the sign $+$ on the diagonal corners and gives a sign $-$ on the mixed corners; the average doubles the two diagonal corners and kills the two mixed ones. Directly,
$\tfrac12(\tilde X+S\tilde XS)=\tfrac14\bigl((e_t+S)\tilde X(e_t+S)+(e_t-S)\tilde X(e_t-S)\bigr)=\tilde\Pi_{\mathrm{id},++}\tilde X\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}\tilde X\tilde\Pi_{\mathrm{id},--}$
by orthogonality of the projectors.

**In the Peirce coordinates.** For $\tilde X=\sum Q_{\varsigma\varsigma'}(\text{corner basis})$,
$$
\Xi_{\vec u_{\mathrm r}}(\tilde X)=Q_{++}\tilde\Pi_{\mathrm{id},++}+Q_{--}\tilde\Pi_{\mathrm{id},--};\qquad
\Xi_{\vec u_{\mathrm r}}\bigl(Q_{++},Q_{+-},Q_{-+},Q_{--}\bigr)=\bigl(Q_{++},0,0,Q_{--}\bigr).
$$
The map replaces the element by its diagonal part.

## The Properties

**Theorem (the list).** The map $\Xi:=\Xi_{\vec u_{\mathrm r}}$ satisfies
$$
\Xi^{2}=\Xi,\qquad \Xi(e_t)=e_t,\qquad \Xi(\tilde X)^{*}=\Xi(\tilde X^{*}),\qquad \tau\bigl(\Xi(\tilde X)\bigr)=\tau(\tilde X),
$$
and its image and fixed set are both $\mathbb{A}_{\vec u_{\mathrm r}}$:
$$
\operatorname{im}\Xi=\{\tilde X:\ \Xi(\tilde X)=\tilde X\}=\mathbb{A}_{\vec u_{\mathrm r}} .
$$
*Proof.* $\Xi^{2}=\Xi$: each projector satisfies $\tilde\Pi\tilde\Pi=\tilde\Pi$ and the mixed terms vanish. $\Xi(e_t)=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$. The star: the projectors are
Hermitian, so $\bigl(\tilde\Pi\tilde X\tilde\Pi\bigr)^{*}=\tilde\Pi\tilde X^{*}\tilde\Pi$ and the sum is $\Xi(\tilde X^{*})$. Trace: $\tau(\tilde\Pi\tilde X\tilde\Pi)=\tau(\tilde\Pi\tilde X)=\tau(\tilde\Pi\tilde X\tilde\Pi^{2})$
by cyclicity, and the two terms sum to $\tau\bigl((\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--})\tilde X\bigr)=\tau(\tilde X)$. The image consists of the two diagonal corners and is exactly the plane.

**Theorem (conditional expectation).** For $A,C\in\mathbb{A}_{\vec u_{\mathrm r}}$,
$$
\Xi(A\tilde X C)=A\,\Xi(\tilde X)\,C .
$$
In particular $\Xi$ is a $\mathbb{A}_{\vec u_{\mathrm r}}$-bimodule map, a conditional expectation of $\mathbb{B}$ onto the plane.
*Proof.* Write $A=a_+\tilde\Pi_{\mathrm{id},++}+a_-\tilde\Pi_{\mathrm{id},--}$ and $C=c_+\tilde\Pi_{\mathrm{id},++}+c_-\tilde\Pi_{\mathrm{id},--}$; use $\tilde\Pi\tilde\Pi=\tilde\Pi$ and
$\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}=0$, so $A\tilde\Pi_{\mathrm{id},\varsigma\varsigma'}=\tilde\Pi_{\mathrm{id},\varsigma\varsigma'}a_\varsigma$ and $\tilde\Pi_{\mathrm{id},\varsigma\varsigma'}C=c_{\varsigma'}\tilde\Pi_{\mathrm{id},\varsigma\varsigma'}$;
the diagonal corners acquire the factors $a_\varsigma c_\varsigma$ and the mixed corners vanish on both sides.

**Theorem (self-adjointness).** With the real inner product $\langle\tilde X,\tilde Y\rangle:=\mathrm{Re}\,\tau(\tilde X^{*}\tilde Y)$, the map $\Xi$ is self-adjoint: $\langle\Xi(\tilde X),\tilde Y\rangle=\langle\tilde X,\Xi(\tilde Y)\rangle$, and
it is the orthogonal projection of $\mathbb{B}$ onto $\mathbb{A}_{\vec u_{\mathrm r}}$.
*Proof.* $\Xi$ is a $*$-preserving idempotent with $*$-invariant image; for such a map $\langle\Xi(\tilde X),\tilde Y\rangle=\langle\tilde X,\Xi(\tilde Y)\rangle$ by
$\tau(\Xi(\tilde X)^{*}\tilde Y)=\tau(\Xi(\tilde X^{*})\tilde Y)=\tau(\tilde X^{*}\Xi(\tilde Y))$, using $\Xi(\tilde X^{*})=\Xi(\tilde X)^{*}$, $\Xi^{2}=\Xi$, and that $\Xi$ commutes with the trace.

## The Kernel

**Theorem (the kernel).** $\ker\Xi=\mathbb{B}_{+-}\oplus\mathbb{B}_{-+}$, the sum of the two mixed corners:
$$
\ker\Xi=\{\tilde X:\ \tilde\Pi_{\mathrm{id},++}\tilde X\tilde\Pi_{\mathrm{id},++}=0,\ \tilde\Pi_{\mathrm{id},--}\tilde X\tilde\Pi_{\mathrm{id},--}=0\},
$$
of complex dimension two and real dimension four; each mixed corner contributes a complex line.
*Proof.* $\Xi$ is the projection onto the diagonal corners along the mixed ones; the mixed corners are each a complex line by [The Chosen Axis and Its
Involution](the-chosen-axis-and-its-involution.html), so their sum has complex dimension two. The kernel is neither $0$ nor $\mathbb{B}$: for instance the nilpotent unit
$\vec\Pi_{\mathrm{nil},+-}$ is killed by $\Xi$ and $e_t$ is not.

**Corollary (the kernel is not an ideal).** The kernel is not a two-sided ideal of $\mathbb{B}$. Indeed the only ideals of $\mathbb{B}\cong M_2(\mathbb{C})$ are $0$ and $\mathbb{B}$, and $\ker\Xi$ is neither.

## What the Map Does Not Do

**Theorem (not multiplicative).** $\Xi$ is not an algebra homomorphism:
$$
\Xi(\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+})=\Xi(\tilde\Pi_{\mathrm{id},++})=\tilde\Pi_{\mathrm{id},++}\neq0=\Xi(\vec\Pi_{\mathrm{nil},+-})\,\Xi(\vec\Pi_{\mathrm{nil},-+}).
$$
*Proof.* The product of the two mixed units is the projector (see [The Nilpotent Pair and the Orientation Bit](the-nilpotent-pair-and-the-orientation-bit.html)), and both units lie in the
kernel.

**Theorem (radiality is not preserved).** Take the axis along $\vec e_z$, so $S=i\vec e_z$, and $\tilde X=\vec e_x$. Then $\tilde X$ is radial, $B^{2}=1$, while
$$
S\vec e_x S=(i\vec e_z)\vec e_x(i\vec e_z)=-\vec e_z\vec e_x\vec e_z=-\vec e_x,\qquad \Xi_{\vec e_z}(\vec e_x)=0,
$$
which is non-radial. So $\Xi$ sends a radial element to a non-radial one; the failure is one-sided, since $\Xi(\tilde X)$ lies in the plane whose non-radial elements are the scalar line alone.
*Proof.* $\vec e_z\vec e_x\vec e_z=\vec e_y\vec e_z=\vec e_x$, so the conjugation is $-\vec e_x$; the diagonal part vanishes.

**What the map keeps.** The diagonal Peirce coordinates $Q_{++}$ and $Q_{--}$ and nothing else; in particular it keeps the trace, the value at $e_t$ and the two coefficients of the plane.

## Summary

- $\Xi(\tilde X)=\tilde\Pi_{\mathrm{id},++}\tilde X\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}\tilde X\tilde\Pi_{\mathrm{id},--}=\tfrac12(\tilde X+S\tilde XS)$.
- In Peirce coordinates $\Xi(Q_{++},Q_{+-},Q_{-+},Q_{--})=(Q_{++},0,0,Q_{--})$.
- $\Xi^{2}=\Xi$, $\Xi(e_t)=e_t$, $*$-preserving, trace-preserving, self-adjoint, image and fixed set $\mathbb{A}_{\vec u_{\mathrm r}}$.
- Conditional expectation: $\Xi(A\tilde X C)=A\Xi(\tilde X)C$ for $A,C$ in the plane.
- Kernel $\mathbb{B}_{+-}\oplus\mathbb{B}_{-+}$: complex dimension two, real dimension four; not an ideal.
- Not multiplicative; does not preserve radiality; keeps the two diagonal coordinates.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\Xi_{\vec u_{\mathrm r}}$ | the diagonal projection onto $\mathbb{A}_{\vec u_{\mathrm r}}$ |
| $\tilde\Pi_{\mathrm{id},\varsigma\varsigma}$ | the diagonal projectors |
| $\mathbb{B}_{+-},\mathbb{B}_{-+}$ | the two mixed corners, the kernel |
| $\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}$ | the nilpotent units spanning the kernel |

## Further Reading

- [The Diagonal Projection of a State: Dephasing as Conditional Expectation](the-diagonal-projection-of-a-state-dephasing-as-conditional-expectation.html), the same map on states.
- [The Nilpotent Pair and the Orientation Bit](the-nilpotent-pair-and-the-orientation-bit.html), the mixed units used in the counterexample.
- [The Plane of a Chosen Axis in the Peirce Basis](the-plane-of-a-chosen-axis-in-the-peirce-basis.html), the coordinates the map keeps.
- [The Centraliser of a Hermitian Root: The Copy of the Reduced Algebra](the-centraliser-of-a-hermitian-root-the-copy-of-the-reduced-algebra.html), the copy the map projects onto.
