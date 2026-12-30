# __The Centraliser of a Hermitian Root: The Copy of the Reduced Algebra__

## Introduction

The declared context of one axis is the set of the elements that commute with the involution of the axis. This article identifies it as a centraliser, classifies the centralisers of every element of $\mathbb{B}$ in three rows, proves that every non-scalar Hermitian element lies in the row that gives two idempotents, and identifies the row with the reduced biquaternion algebra. It closes with the absence of a homomorphism from $\mathbb{B}$ to the reduced layer.

**Question.** Which subalgebras of $\mathbb{B}$ are declared contexts, what are the centralisers of the elements of $\mathbb{B}$, and in that list where does the reduced biquaternion algebra sit?

**Answer.** For every non-central $\tilde Q$ the centraliser is the plane $\mathbb{C}e_t\oplus\mathbb{C}\vec Q$, and its algebra type is decided by the square $\vec Q^{2}$: $\mathbb{C}\times\mathbb{C}$ when $\vec Q^{2}\neq0$, the dual numbers when $\vec Q^{2}=0$. The central element has the whole algebra as centraliser. Every non-scalar Hermitian element is of the first kind, with the two idempotents $\tfrac12(e_t\pm i\vec v/|\vec v|)$, and its centraliser is $\mathbb{A}_{\vec u_{\mathrm r}}$, a copy of $\mathbb{B}_{\mathrm{red}}$. There is no non-zero homomorphism $\mathbb{B}\to\mathbb{B}_{\mathrm{red}}$.

## The Centraliser

**Definition.** For $\tilde Q\in\mathbb{B}$ the **centraliser** is
$$
C(\tilde Q)=\{\tilde X\in\mathbb{B}:\tilde X\tilde Q=\tilde Q\tilde X\},
$$
a unital $\mathbb{C}$-subalgebra of $\mathbb{B}$ containing $e_t$ and $\tilde Q$.

**Theorem (the commutator in coordinates).** For $\tilde X=X_te_t+\vec X$ and $\tilde Q=Q_te_t+\vec Q$,
$$
\tilde X\tilde Q-\tilde Q\tilde X=2\,\vec X\times\vec Q,
$$
and consequently, for $\tilde Q$ non-central ($\vec Q\neq0$),
$$
C(\tilde Q)=\mathbb{C}e_t\oplus\mathbb{C}\vec Q .
$$
*Proof.* The scalars commute with everything, so the commutator is $\vec X\vec Q-\vec Q\vec X$, and the vector product law $\vec a\vec b-\vec b\vec a=2\vec a\times\vec b$ of [One Declared Axis](one-declared-axis-the-involution-the-projectors-and-the-peirce-corners.html) gives the display. For $\vec Q\neq0$ the complex cross product vanishes exactly when $\vec X$ is a complex multiple of $\vec Q$; the scalar coordinate $X_t$ is free. For $\vec Q=0$ the commutator vanishes for every $\tilde X$.

**Theorem (the three rows).** Let $\tilde Q=Q_te_t+\vec Q$. Then
$$
C(\tilde Q)=
\begin{cases}
\mathbb{B}, & \vec Q=0\text{ (central)},\\
\mathbb{C}e_t\oplus\mathbb{C}\vec Q\cong\mathbb{C}[y]/(y^{2}+B^{2})\cong\mathbb{C}\times\mathbb{C}, & B^{2}\neq0\text{ (radial)},\\
\mathbb{C}e_t\oplus\mathbb{C}\vec Q\cong\mathbb{C}[\varepsilon]/(\varepsilon^{2})\text{ (the dual numbers)}, & B^{2}=0,\ \vec Q\neq0\text{ (non-radial)} .
\end{cases}
$$
*Proof.* The first row is the theorem above. In the other two rows $\vec Q^{2}=-B^{2}e_t$, so the subalgebra spanned by $e_t$ and $\vec Q$ has the multiplication table of $\mathbb{C}[y]/(y^{2}+B^{2})$: the element $\vec Q$ satisfies the quadratic relation $y^{2}+B^{2}=0$, the two elements being independent since $\vec Q\neq0$ is not a scalar. When $B^{2}\neq0$ the polynomial $y^{2}+B^{2}$ has the two distinct roots $\pm iB$, so the Chinese remainder decomposition gives $\mathbb{C}\times\mathbb{C}$; when $B^{2}=0$ it is $y^{2}$, which gives the dual numbers.

**Corollary (the idempotents of the centraliser).** In the radial row the centraliser has exactly two non-trivial idempotents, and they are
$$
E_\pm=\tfrac12\Bigl(e_t\pm i\,\frac{\vec Q}{B}\Bigr),
$$
where $B$ is a square root of $B^{2}$; for $\vec Q$ Hermitian these are the projectors of the axis $\vec u_{\mathrm r}=\vec v/|\vec v|$. In the dual-number row the only idempotents are $0$ and $e_t$.
*Proof.* In $\mathbb{C}[y]/(y^{2}+B^{2})$ with $B^{2}\neq0$ the idempotents are the two characteristic functions, $E_\pm=\tfrac12(1\pm iy/B)$; in $\mathbb{C}[\varepsilon]/(\varepsilon^{2})$ an element $a+b\varepsilon$ is idempotent exactly when $a^{2}=a$ and $2ab=b$, giving $a=0,b=0$ or $a=1,b=0$.

**The names.** The two rows with $\vec Q\neq0$ are the **radial** row, where $B^{2}\neq0$, and the **non-radial** row, where $B^{2}=0$; the two families are the radial locus and the non-radial cone of [The Biquaternion Algebra and Its Involution](the-biquaternion-algebra-and-its-involution-conventions-for-the-reduced-theory.html). The scalar row is the vertex of the cone, the only element whose centraliser is not a plane.

## The Hermitian Case

**Theorem (every non-scalar Hermitian element is radial).** Let $\tilde H=q_te_t+i\vec v$ be Hermitian with $\vec v\neq0$. Then
$$
\vec Q=i\vec v,\qquad B^{2}=\vec Q\cdot\vec Q=-|\vec v|^{2}\neq0,
$$
and therefore
$$
C(\tilde H)=\mathbb{C}e_t\oplus\mathbb{C}(i\vec v)=\mathbb{C}e_t\oplus\mathbb{C}S,\qquad S:=i\vec v/|\vec v|,\quad S^{2}=e_t .
$$
*Proof.* $\vec Q=i\vec v$ gives $\vec Q\cdot\vec Q=i^{2}|\vec v|^{2}=-|\vec v|^{2}$. The element $S=i\vec v/|\vec v|$ spans the same complex line as $\vec Q$ and satisfies $S^{2}=i^{2}\vec v^{2}/|\vec v|^{2}=(-1)(-|\vec v|^{2})/|\vec v|^{2}=e_t$.

**Corollary (the axis of a Hermitian element).** Every non-scalar Hermitian element $\tilde H=q_te_t+i\vec v$ determines the axis
$$
\vec u_{\mathrm r}=\frac{\vec v}{|\vec v|},
$$
its involution $S=i\vec u_{\mathrm r}$, its projectors $\tilde\Pi_{\mathrm{id},\pm\pm}$, and the declared context $\mathbb{A}_{\vec u_{\mathrm r}}$; these are functions of $\tilde H$ alone, and they are the centraliser of $\tilde H$ with the two idempotents of the radial row.
*Proof.* The unit vector $\vec u_{\mathrm r}$ is determined up to sign by $\vec v$, and the sign changes neither $S$ nor the projectors: the corollary is the Hermitian case of the two theorems above.

**The non-radial row is never Hermitian.** A non-radial element with $\vec Q\neq0$ has $B^{2}=0$ and $\vec Q=i\vec v$ with $\vec v$ real only if $|\vec v|=0$; so no Hermitian element lies in the dual-number row and no centraliser of a Hermitian element is the dual-number algebra. The dual-number row is treated in [The Calculus of a Declared Context](the-calculus-of-a-declared-context-what-the-layer-supplies-and-what-it-does-not.html) for its own sake.

## The Copy of the Reduced Algebra

**Theorem (the copy).** Let $\vec u_{\mathrm r}$ be a declared axis. The map
$$
\phi:\mathbb{B}_{\mathrm{red}}\longrightarrow\mathbb{A}_{\vec u_{\mathrm r}},\qquad
Q_t+Q_r\vec u_{\mathrm r}\longmapsto Q_te_t+Q_r\vec u_{\mathrm r},
$$
is an isomorphism of complex algebras, with $\phi(i)=i$ and $\phi(i\vec u_{\mathrm r})=i\vec u_{\mathrm r}=S$, and
$$
\mathbb{A}_{\vec u_{\mathrm r}}=\mathbb{C}e_t\oplus\mathbb{C}S=\mathbb{C}\tilde\Pi_{\mathrm{id},++}\oplus\mathbb{C}\tilde\Pi_{\mathrm{id},--}\cong\mathbb{B}_{\mathrm{red}}\cong\mathbb{C}\oplus\mathbb{C}.
$$
Under $\phi$ the idempotents $\Pi_{\mathrm{id},++,--}$ of the reduced algebra go to the projectors of the axis, and the idempotent coordinates go to the idempotent coordinates.
*Proof.* The relations $i^{2}=\vec u_{\mathrm r}^{2}=-1$, $i\vec u_{\mathrm r}=\vec u_{\mathrm r}i$ of $\mathbb{B}_{\mathrm{red}}$ become $i^{2}=e_t$, $\vec u_{\mathrm r}^{2}=-e_t$, $i\vec u_{\mathrm r}=\vec u_{\mathrm r}i$ in $\mathbb{B}$, which hold in the declared context; the map is a bijection of the two complex bases and is multiplicative. The idempotents correspond because $\phi\bigl(\tfrac12(1\pm i\vec u_{\mathrm r})\bigr)=\tfrac12(e_t\pm i\vec u_{\mathrm r})$. The two decompositions of $\mathbb{A}$ are the same plane: $\mathbb{C}e_t\oplus\mathbb{C}S=\mathbb{C}\tilde\Pi_{\mathrm{id},++}\oplus\mathbb{C}\tilde\Pi_{\mathrm{id},--}$.

**The star under the identification.** The star of $\mathbb{B}$ restricted to the copy is
$$
\bigl(Q_te_t+Q_r\vec u_{\mathrm r}\bigr)^{*}=\bar Q_te_t-\bar Q_r\vec u_{\mathrm r}=\phi\bigl(\bar Q_t-\bar Q_r\vec u_{\mathrm r}\bigr),
$$
because $\vec u_{\mathrm r}$ is pure and real. So the copy's star is the reduced **star**: the coefficient conjugation with the sign of the axis coordinate reversed. Under $\phi$ the reduced tessarine sign $Q_t-Q_r\vec u_{\mathrm r}$ goes to the quaternion conjugation of the copy, and the reduced star $\bar\cdot\circ{}_{\mathrm{ts}}$ goes to the composite of the two, which fixes the copy's scalar line.

**Chosen in $\mathbb{B}$, canonical in the copy.** Inside $\mathbb{B}$ the axis is a datum: the family of the declared contexts is the projective plane, and all its members are carried to one another by unitary conjugation (proved in [The Normaliser](the-normaliser-the-unitaries-that-keep-one-axis.html)). Inside the copy the axis is part of the definition of $\mathbb{B}_{\mathrm{red}}$; its idempotents are canonical, its Peirce basis is forced, and no rotation acts. The isomorphism $\phi$ is not a neutral identification: it carries the name of the generator onto the declared axis, and that name is the datum.

**Two readings of primitive.** A non-scalar Hermitian element generates its own axis (the corollary above), and on that axis the projector $\tilde\Pi_{\mathrm{id},++}$ is a primitive idempotent of the copy. The same projector is a rank-one idempotent of the whole algebra $\mathbb{B}$, where it is not central; in the copy it is central. The word *primitive* therefore has two readings, primitive of the copy (central, one of two) and primitive of $\mathbb{B}$ (rank one, one of a two-dimensional family). The section uses the first reading when it says that the axis's layer is $\mathbb{B}_{\mathrm{red}}$ and the second when it speaks of a carrier.

## No Homomorphism from $\mathbb{B}$ to the Reduced Layer

**Theorem (the algebra has no non-trivial two-sided ideal).** Let $I$ be a two-sided ideal of $\mathbb{B}$ and $0\neq X\in I$. Then $I=\mathbb{B}$.
*Proof.* Write $X$ in the Peirce basis of [The Nilpotent Pair and the Orientation Bit](the-nilpotent-pair-and-the-orientation-bit.html): $X=\sum Q_{\varsigma\varsigma'}e_{\varsigma\varsigma'}$ with at least one coefficient non-zero. Multiplying on both sides by the projectors isolates that coefficient, $Q_{\varsigma\varsigma'}e_{\varsigma\varsigma'}=\tilde\Pi_{\mathrm{id},\varsigma\varsigma}X\tilde\Pi_{\mathrm{id},\varsigma'\varsigma'}\in I$, so $e_{\varsigma\varsigma'}\in I$. If $\varsigma\neq\varsigma'$, then the two products $e_{\varsigma'\varsigma}e_{\varsigma\varsigma'}=\tilde\Pi_{\mathrm{id},\varsigma'\varsigma'}$ and $e_{\varsigma\varsigma'}e_{\varsigma'\varsigma}=\tilde\Pi_{\mathrm{id},\varsigma\varsigma}$ put both projectors into $I$. If $\varsigma=\varsigma'$, the element is that projector, $\tilde\Pi_{\mathrm{id},\varsigma\varsigma}\in I$, and then $e_{\varsigma'\varsigma}\tilde\Pi_{\mathrm{id},\varsigma\varsigma}e_{\varsigma\varsigma'}=\tilde\Pi_{\mathrm{id},\varsigma'\varsigma'}$ puts the other one into $I$. In both cases $e_t=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}\in I$, and then $I=\mathbb{B}$.

**Corollary (no quotient to the reduced algebra).** There is no non-zero algebra homomorphism $\psi:\mathbb{B}\to\mathbb{B}_{\mathrm{red}}$.
*Proof.* The kernel of $\psi$ is a two-sided ideal, so it is $0$ or $\mathbb{B}$ by the theorem. It cannot be $0$ because $\mathbb{B}$ has real dimension eight and $\mathbb{B}_{\mathrm{red}}$ has real dimension four, so an injective linear map between them would contradict the dimension count. Hence the kernel is $\mathbb{B}$ and $\psi=0$; in particular a unital homomorphism ($\psi(e_t)=1\neq0$) cannot exist.

**What the copy is not.** The copy is a subalgebra and the inclusion runs the other way. Statements about the copy that depend on the star, the trace or the cone are statements about $\mathbb{A}_{\vec u_{\mathrm r}}$ with the inherited structure; they do not descend to or ascend from $\mathbb{B}$ through a map, because there is none.

## Summary

- $C(\tilde Q)=\{\tilde X:\tilde X\tilde Q=\tilde Q\tilde X\}$; for $\tilde Q$ non-central it is the plane $\mathbb{C}e_t\oplus\mathbb{C}\vec Q$, and its type is $\mathbb{C}\times\mathbb{C}$ for $B^{2}\neq0$ and the dual numbers for $B^{2}=0$.
- The central element has $C(\tilde Q)=\mathbb{B}$.
- Every non-scalar Hermitian element is radial; its centraliser is $\mathbb{A}_{\vec u_{\mathrm r}}$ with axis the direction of its vector part, and its idempotents are the projectors $\tilde\Pi_{\mathrm{id},\pm\pm} $.
- $\mathbb{A}_{\vec u_{\mathrm r}}\cong\mathbb{B}_{\mathrm{red}}$ by $Q_t+Q_r\vec u_{\mathrm r}\mapsto Q_te_t+Q_r\vec u_{\mathrm r}$; the copy's star is the reduced star.
- $\mathbb{B}$ has no non-trivial two-sided ideal, so there is no non-zero homomorphism $\mathbb{B}\to\mathbb{B}_{\mathrm{red}}$.
- The axis is chosen in $\mathbb{B}$ and canonical in the copy.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $C(\tilde Q)$ | the centraliser of $\tilde Q$ |
| $B^{2}=\vec Q\cdot\vec Q$ | the discriminant |
| $E_\pm=\tfrac12(e_t\pm i\vec Q/B)$ | the two idempotents of the radial centraliser |
| $\vec u_{\mathrm r}=\vec v/|\vec v|$ | the axis a Hermitian element determines |
| $\phi$ | the isomorphism $\mathbb{B}_{\mathrm{red}}\to\mathbb{A}_{\vec u_{\mathrm r}}$ |
| $\mathbb{A}_{\vec u_{\mathrm r}}$ | the declared context $\mathbb{C}e_t\oplus\mathbb{C}(i\vec u_{\mathrm r})$ |

## Further Reading

- [The Centraliser in the Biquaternion Algebra](the-centraliser-in-the-biquaternion-algebra.html), the same three-row table proved for the general element.
- [The Plane of a Chosen Axis: The Copy of the Reduced Algebra](the-plane-of-a-chosen-axis-the-copy-of-the-reduced-algebra.html), the algebraic root of this copy: the plane $\mathbb{C}e_t\oplus\mathbb{C}S$ and the isomorphism from $\mathbb{B}_{\mathrm{red}}$.
- [The Centraliser and the Diagonal Peirce Part](the-centraliser-and-the-diagonal-peirce-part.html), the general theorem that the centraliser of a diagonalisable element is the diagonal Peirce part.
- [Introduction to the Algebra of the Reduced Biquaternions](introduction-to-the-algebra-of-the-reduced-biquaternions.html), the reduced algebra in its own category.
- [The Peirce Decomposition of the Reduced Biquaternion Algebra](the-peirce-decomposition-of-the-reduced-biquaternion-algebra.html), for the reduced layer's own decomposition.
- [The Two Involutions and the Group of Involutions](the-two-involutions-and-the-group-of-involutions.html), for the reduced bar and the tessarine sign used under the identification.
- [Reduced Biquaternion Space](reduced-biquaternion-space.html). The reduced counterpart in the prior category *Reduced Biquaternions*.
