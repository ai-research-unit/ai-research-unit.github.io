# __The Own Axis of an Element of the Vector Part — The Root, the Own Pair and the Polar Word__

## Introduction

**The question.** The spin-half carrier costs an axis, and the element of that carrier is built from the same axis: $\lambda\tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r})$. The spin-one carrier costs no axis. What plays the role of $\vec u_{\mathrm r}$ for an element of $\mathfrak{k}$, and does the element carry its own pair of idempotents?

**The answer.** The element carries its own direction,

$$
\vec n=\frac{\vec v}{\lvert\vec v\rvert},
$$

and that direction is the analogue of the declared axis. The pair sits at $-\vec n$ with the labels kept,

$$
\vec{Ζ}=-i\vec n,\qquad
\tilde\Pi_{\mathrm{id},++}=\tfrac12\bigl(e_t+\vec{Ζ}\bigr)=\tfrac12\bigl(e_t- i\vec n\bigr)=\tilde\Pi_{\mathrm{id},++}(-\vec n),
,\qquad 
\vec{Ζ}=-i\vec n,\qquad
\tilde\Pi_{\mathrm{id},--}=\tfrac12\bigl(e_t-\vec{Ζ}\bigr)=\tfrac12\bigl(e_t+ i\vec n\bigr)=\tilde\Pi_{\mathrm{id},--}(-\vec n),
$$

and the element is the difference of its own idempotents with the two eigenvalues,

$$
\vec v=\lambda_+\tilde\Pi_{\mathrm{id},++}+\lambda_-\tilde\Pi_{\mathrm{id},--},\qquad
\lambda_{\pm}=\pm i\lvert\vec v\rvert .
$$

**Why the sign of the axis matters, and why it is not a defect.** Writing the pair at $-\vec n$ and not at $\vec n$ is what makes the corpus labels $\lambda_{\pm}$ sit on $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$ without exchange. The root of the eigenbasis is $\vec{Ζ}=-i\vec Q/B$, and at $\vec Q=\vec v$ this is $-i\vec n$; the axis that the pair names is therefore $-\vec n$, and the element points along $+\vec n$. A reader who writes the pair at $+\vec n$ must exchange the two labels, and both writings describe one pair.

**What this article separates.** Two constructions carry the name *Peirce decomposition*: the decomposition at an arbitrary complete family, which always exists and always decomposes the algebra, and the decomposition at the element's own root, which diagonalises the element and exists exactly when $B^{2}\neq0$. For an element of the vector part the second is the first at the axis $-\vec n$. At any other axis the first exists and the second does not, and the difference is a nonzero commutator, §*The Own Pair against a Declared Pair*.

**Conventions.** As in *The Eigenbasis of a Radial Biquaternion*: $\tilde Q=Q_te_t+\vec Q$ with $\vec Q^{2}=-B^{2}e_t$ and $B$ a fixed complex square root of $B^{2}$; the root is $\vec{Ζ}=-i\vec Q/B$; the eigenvalues are $\lambda_{\pm}=Q_t\pm iB$; the idempotents are $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+\vec{Ζ}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t-\vec{Ζ})$. On the vector part $Q_t=0$ and $B^{2}=\lvert\vec v\rvert^{2}$, and $B$ is taken to be the non-negative real root unless stated. An axis is a real unit pure element $\vec u_{\mathrm r}$, and $\vec u_{\mathrm r2},\vec u_{\mathrm r3}$ complete it to an oriented triple, $\vec u_{\mathrm r}\times\vec u_{\mathrm r2}=\vec u_{\mathrm r3}$ and $\vec u_{\mathrm r2}\times\vec u_{\mathrm r3}=\vec u_{\mathrm r}$; a frame is a choice of such a triple and carries no physics.

## The Direction of the Element

**Proposition (a nonzero vector is regular, with an imaginary pair).** For $\vec v\in\mathfrak{k}$, $\vec v\neq0$: $Q_t=0$, $B^{2}=\lvert\vec v\rvert^{2}>0$, and the two eigenvalues are $\pm i\lvert\vec v\rvert$. They are distinct, so $\vec v$ is Radial.

*Proof.* The quadratic relation $X^{2}-2Q_tX+N(X)e_t=0$ gives $\lambda_{\pm}=Q_t\pm iB$, and on the carrier $B^{2}=\lvert\vec v\rvert^{2}$ is a positive real number. ∎

**The direction.** Put $\vec n=\vec v/\lvert\vec v\rvert$. Then $\vec n$ is a real unit pure element, $\vec n^{2}=-e_t$, and $\vec v=\lvert\vec v\rvert\vec n$. **The direction is a function of the element and of nothing else**; no axis has to be declared, and no frame enters. This is the object that plays the role of $\vec u_{\mathrm r}$.

**Three objects carry an arrow, and they are of three kinds.**

| glyph | what it is | who supplies it | what it does |
|---|---|---|---|
| $\vec u_{\mathrm r}$ | a real unit pure element, a declared axis | a declaration, once per reading | fixes $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$, the four corners, the rotor $\exp(\theta\vec u_{\mathrm r}/2)$ |
| $\vec v$ | an element of the carrier $\mathfrak{k}$ | the element under study | is the thing decomposed; neither a unit nor an axis |
| $\vec n=\vec v/\lvert\vec v\rvert$ | the unit direction of $\vec v$ | the element, by division | the axis of the element's own pair and of the half-turn rotor |

**Remark (why the carrier does not need a declared axis, and the plane does).** The vector part is invariant under the conjugation by every unitary, so it is one space and its element has a canonical direction. The plane $\Sigma(\vec u_{\mathrm r})=\mathbb{C}\tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r})$ changes with the axis, and its element $\lambda\tilde\Pi_{\mathrm{id},++}$ is built from the axis that names the plane; there the carrier's axis and the element's own axis coincide by construction. The machinery is the same; the coincidence is not (*The Peirce Index as a Pair of Weights*, §*The Axis Is Not a Datum of the Carrier*).

## The Own Root and the Own Pair

**Proposition (the root is minus the direction).** For $\vec v\neq0$ the root of the eigenbasis is

$$
\vec{Ζ}=-i\frac{\vec v}{\lvert\vec v\rvert}=-i\vec n,
$$

and the pair of idempotents is the pair of the axis $-\vec n$,

$$
\tilde\Pi_{\mathrm{id},++}=\tfrac12\bigl(e_t+\vec{Ζ}\bigr)=\tfrac12\bigl(e_t- i\vec n\bigr)=\tilde\Pi_{\mathrm{id},++}(-\vec n).
,\qquad 
\tilde\Pi_{\mathrm{id},--}=\tfrac12\bigl(e_t-\vec{Ζ}\bigr)=\tfrac12\bigl(e_t+ i\vec n\bigr)=\tilde\Pi_{\mathrm{id},--}(-\vec n).
$$

*Proof.* Substitute $\vec Q=\vec v$ and $B=\lvert\vec v\rvert$ in $\vec{Ζ}=-i\vec Q/B$, then $\pm\vec{Ζ}=\mp i\vec n$ and $\tilde\Pi_{\mathrm{id},++}(-\vec n)=\tfrac12(e_t+ i(-\vec n))=\tfrac12(e_t- i\vec n),\quad \tilde\Pi_{\mathrm{id},--}(-\vec n)=\tfrac12(e_t- i(-\vec n))=\tfrac12(e_t+ i\vec n)$. ∎

**Proposition (the element is the difference of its own idempotents).** With $\lambda_{\pm}=\pm i\lvert\vec v\rvert$,

$$
\vec v=\lambda_+\tilde\Pi_{\mathrm{id},++}+\lambda_-\tilde\Pi_{\mathrm{id},--}
=i\lvert\vec v\rvert\bigl(\tilde\Pi_{\mathrm{id},++}-\tilde\Pi_{\mathrm{id},--}\bigr).
$$

*Proof.* $\tilde\Pi_{\mathrm{id},++}-\tilde\Pi_{\mathrm{id},--}=\vec{Ζ}=-i\vec n$, so the right side is $i\lvert\vec v\rvert(-i\vec n)=\lvert\vec v\rvert\vec n=\vec v$. The eigenvalue statement is the defining property of the spectral pair: $\vec v$ commutes with $\vec{Ζ}$, hence with both idempotents, and $\vec v\tilde\Pi_{\mathrm{id},++}=\lambda_{+}\tilde\Pi_{\mathrm{id},++},\quad \vec v\tilde\Pi_{\mathrm{id},--}=\lambda_{-}\tilde\Pi_{\mathrm{id},--}$ with $\lambda_{\pm}$ read off the two spectral values. ∎

**Remark (the pair is the pair of the element's axis, with the opposite label).** $\vec n$ is the direction of the element and the pair names $-\vec n$. Equivalently, the idempotent $\tilde\Pi_{\mathrm{id},++}$ is the one on which $\vec v$ has the eigenvalue $+i\lvert\vec v\rvert$, and at the axis $-\vec n$ that is the idempotent written with the plus sign. This is the only place where the sign of the root is visible, and it is a labelling and not a second construction: replacing $B$ by $-B$ replaces $\vec{Ζ}$ by $-\vec{Ζ}$ and exchanges the two labels (*The Eigenbasis*, §*The Branch*).

**The two choices of the branch, side by side.**

| the branch | $\vec{Ζ}$ | $\tilde\Pi_{\mathrm{id},++}$ | $\tilde\Pi_{\mathrm{id},--}$ | eigenvalue on $\tilde\Pi_{\mathrm{id},++}$ |
|---|---|---|---|---|
| $B=+\lvert\vec v\rvert$ | $-i\vec n$ | $\tfrac12(e_t-i\vec n)$ | $\tfrac12(e_t+i\vec n)$ | $+i\lvert\vec v\rvert$ |
| $B=-\lvert\vec v\rvert$ | $+i\vec n$ | $\tfrac12(e_t+i\vec n)$ | $\tfrac12(e_t-i\vec n)$ | $-i\lvert\vec v\rvert$ |

The two rows are the same pair of idempotents with the numbering exchanged, and both give $\vec v=\lambda_+\tilde\Pi_{\mathrm{id},++}+\lambda_-\tilde\Pi_{\mathrm{id},--}$ with $\lambda_{\pm}=\pm iB$, so the eigenvalue carried by the idempotent called $+$ changes sign with the branch. The corpus fixes the first row, and that is the whole content of "the pair sits at $-\vec n$".

## The Own Pair against a Declared Pair

**Proposition (a declared axis does not diagonalise the element).** Let $\vec u_{\mathrm r}$ be a unit axis with $\vec v\times\vec u_{\mathrm r}\neq0$, and $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+i\vec u_{\mathrm r})$ its idempotent. Then

$$
\bigl[\vec v,\tilde\Pi_{\mathrm{id},++}\bigr]=\frac{i}{2}\bigl[\vec v,\vec u_{\mathrm r}\bigr]=i\,\bigl(\vec v\times\vec u_{\mathrm r}\bigr)\neq0 .
$$

*Proof.* $\tilde\Pi_{\mathrm{id},++}$ is $\tfrac12 e_t+\tfrac{i}{2}\vec u_{\mathrm r}$ and the scalar term commutes; the quaternion rule gives $[\vec v,\vec u_{\mathrm r}]=2\vec v\times\vec u_{\mathrm r}$. ∎

**Corollary (the Peirce basis at a declared axis is a basis and not an eigenbasis).** The four Peirce units at $\vec u_{\mathrm r}$ are a legitimate basis of the algebra, and the weight table of *The Peirce Index as a Pair of Weights* applies to them; but they do not diagonalise the left multiplication by $\vec v$ unless $\vec u_{\mathrm r}=\pm\vec n$. **A Peirce decomposition at an arbitrary family is not the spectral decomposition of the element,** and quoting the first as if it were the second is the mistake that the word *Peirce* invites.

**The two tests, in one table.**

| | at the own pair's axis $-\vec n$ | at a declared axis with $\vec v\times\vec u_{\mathrm r}\neq0$ |
|---|---|---|
| the family | the two eigenprojectors of $\vec v$ | two idempotents of a declared axis |
| commutes with $\vec v$ | yes | no |
| $L_{\vec v}$ diagonal in the Peirce basis | yes, $\operatorname{diag}(\lambda_+,\lambda_-)$ on each ideal | no |
| the Peirce table of $\vec v$ | diagonal | not diagonal, four nonzero entries in general |

## The Polar Word

**Proposition (the polar decomposition of a vector is its direction times its length).** For $\vec v\neq0$, $\vec v^{*}\vec v=\lvert\vec v\rvert^{2}e_t$, so

$$
\vec v=\lvert\vec v\rvert\,\vec n,\qquad \lvert\vec v\rvert=\lvert\vec v\rvert e_t\ \text{Hermitian positive definite},\qquad \vec n^{*}\vec n=e_t .
$$

**Remark (the unitary factor is a half-turn rotor).** $\vec n$ is pure and unitary at once, and $\vec n^{2}=-e_t$, so

$$
\vec n=\exp\Bigl(\frac{\pi}{2}\vec n\Bigr)=\cos\frac{\pi}{2}\,e_t+\sin\frac{\pi}{2}\,\vec n ,
$$

the rotor of the half-turn about $\vec n$. Its adjoint action fixes $\vec n$ and reverses the transverse plane. So the polar factor of an element of the vector part is a rotor, and the rotation it performs is determined by the element's own direction: **the polar decomposition of a vector reads the vector as a length times the versor of the half-turn about itself.**

**The contrast with the spin-half carrier element.** The element $\lambda\tilde\Pi_{\mathrm{id},++}$ of the plane is singular: $\tilde\Pi_{\mathrm{id},++}^{*}\tilde\Pi_{\mathrm{id},++}=\tilde\Pi_{\mathrm{id},++}$, so its modulus is $\lvert\lambda\rvert\tilde\Pi_{\mathrm{id},++}$, a projection, and its polar factor is a partial isometry (*The Complete Polar Decomposition of a Non-Regular Biquaternion*). A nonzero element of $\mathfrak{k}$ is the opposite extreme: invertible, with a full polar factor and a modulus that is a positive scalar. **Spin $\tfrac12$ pays an axis and a partial isometry; spin $1$ pays neither.**

## The Two Peirce Decompositions

**They share a word and not a meaning.**

| | (A) at a complete family | (B) at the element's own root |
|---|---|---|
| exists when | always, at every axis | the element is Radial, $B^{2}\neq0$ |
| the family | arbitrary, declared | the two eigenprojectors |
| what it decomposes | the algebra | the algebra, and it diagonalises $L_{\vec v}$ |
| the table of the element | frame-dependent, not diagonal | diagonal, $\lambda_{\pm}$ |
| on the vector part | exists at every axis | exists for $\vec v\neq0$ |

**For an element of the vector part both exist**, and (B) is (A) at $-\vec n$. This is the sharpest form of the statement that the spin-one carrier is regular: the own pair exists for every nonzero element, and the only thing that fails at the origin is the direction itself.

**What (A) buys when (B) is unavailable.** On the complexified carrier the null cone $B^{2}=0$ is nonempty (*The Peirce Coordinates of the Vector Part*, §*The Null Cone*). There (B) does not exist and is replaced by the Jordan basis $J_{2}(0)$ of *The Jordan Basis of a Non-Radial Biquaternion*, while (A) still exists at every axis. **A Peirce table survives the degeneration of the element; a Peirce basis that diagonalises it does not.**

## Worked Examples

**The frame in every example.** In a frame $\vec u_{\mathrm r},\vec u_{\mathrm r2},\vec u_{\mathrm r3}$ of the conventions, a vector $\vec v=q_{\mathrm r}\vec u_{\mathrm r}+q_{\mathrm r2}\vec u_{\mathrm r2}+q_{\mathrm r3}\vec u_{\mathrm r3}$ reads $(-i\,q_{\mathrm r},\ q_{\mathrm r2}-i\,q_{\mathrm r3},\ -q_{\mathrm r2}-i\,q_{\mathrm r3},\ i\,q_{\mathrm r})$ in the order $++,+-,-+,--$ (*The Peirce Coordinates of the Vector Part*). A second declaration, at the element's own direction, is written $\vec u_{\mathrm r}'=\vec n$. **No direction of space is distinguished**: $\vec u_{\mathrm r}$ is whatever axis the reading declares, and each example is a statement about the pair $(\vec v,\vec u_{\mathrm r})$ alone.

**Example 1, the element along the declared axis.** $\vec v=2\vec u_{\mathrm r}$, so $\vec n=\vec u_{\mathrm r}$ and the commutator vanishes. The own root is $\vec{Ζ}=-i\vec n=-i\vec u_{\mathrm r}$. The declared frame's two idempotents are

$$
\tilde\Pi_{\mathrm{id},++}=\tfrac12\bigl(e_t-i\vec u_{\mathrm r}\bigr),\qquad
\tilde\Pi_{\mathrm{id},--}=\tfrac12\bigl(e_t+i\vec u_{\mathrm r}\bigr).
$$

So the own pair is the declared pair with the two labels exchanged — and only because the declared axis here is $+\vec n$; had it been $-\vec n$ the two pairs would be the same pair. The table at the declared axis is $(-2i,0,0,2i)$ and it is diagonal, as it must be: the axis of the reading and the direction of the element are one and the same vector, the commutator vanishes, and the own pair sits at $-\vec n=-\vec u_{\mathrm r}$.

**Example 2, a transverse vector.** $\vec v=3\vec u_{\mathrm r2}$ at the declared axis $\vec u_{\mathrm r}$. The table is $(0,3,-3,0)$, which is not diagonal — two nonzero entries here, four in general — and

$$
\bigl[\vec v,\tilde\Pi_{\mathrm{id},--}\bigr]=i(\vec v\times\vec u_{\mathrm r})=-3i\vec u_{\mathrm r3}\neq0 .
$$

Read instead at the declaration $\vec u_{\mathrm r}'=\vec n$, the table is $(-3i,0,0,3i)$ with eigenvalues $\pm3i$; the own pair sits at $-\vec n$, where the same element reads $(3i,0,0,-3i)$, the two diagonal entries exchanged.

**Example 3, a generic vector.** $\vec v=\vec u_{\mathrm r}+2\vec u_{\mathrm r2}-3\vec u_{\mathrm r3}$. At the declared axis the table is $(-i,2+3i,-2+3i,i)$; at the declaration $\vec u_{\mathrm r}'=\vec n$ it is $(-i\sqrt{14},0,0,i\sqrt{14})$, since $\lvert\vec v\rvert=\sqrt{14}$. The two tables are one element in two frames, and only the second is the eigenbasis. The direction $\vec n$ is not one of the three axes of the declared frame: it is a combination of them, and nothing singles it out before the element is given.

**Example 4, a null complex direction.** $\vec w=i\vec u_{\mathrm r}+\vec u_{\mathrm r2}$: $B^{2}=0$, so no own pair exists and the construction (B) fails, while the table $(1,1,-1,-1)$ at the declared axis is perfectly well defined. The Jordan form of $L_{\vec w}$ is the two-block nilpotent described in *The Jordan Basis of a Non-Radial Biquaternion*.

## Summary

The analogue for an element of the vector part of the declared axis $\vec u_{\mathrm r}$ is the element's own direction $\vec n=\vec v/\lvert\vec v\rvert$. The own root is $\vec{Ζ}=-i\vec n$, so the own pair is the pair of the axis $-\vec n$, and the element is the difference of its two idempotents with the eigenvalues $\pm i\lvert\vec v\rvert$. At any axis transverse to $\vec v$ the Peirce family does not commute with the element, with commutator $i(\vec v\times\vec u_{\mathrm r})$, so a Peirce decomposition at an arbitrary family is a decomposition of the algebra and not of the element. The polar decomposition of a vector is a length times a half-turn rotor, in contrast with the partial isometry of the spin-half carrier element. Both Peirce decompositions exist for a nonzero vector and coincide at $-\vec n$; on the complex null cone only the arbitrary-family decomposition survives.

## The Boxed Summary

| the point | in plain words |
|---|---|
| the analogue of the axis | The element's own direction, $\vec n=\vec v/\lvert\vec v\rvert$, which needs no declaration. |
| the own root | $-i\vec n$, so the own pair is the pair of the axis $-\vec n$. |
| the element | The difference of its own two idempotents, with eigenvalues $\pm i\lvert\vec v\rvert$. |
| the test of the own pair | It commutes with the element; a declared axis does not, and the commutator is $i(\vec v\times\vec u_{\mathrm r})$. |
| the polar word | Length times the rotor of the half-turn about the element's own direction. |
| the two Peirce decompositions | At an arbitrary family, always; at the own root, exactly when the element is regular. |
| printing a table | In a declared frame $\vec u_{\mathrm r},\vec u_{\mathrm r2},\vec u_{\mathrm r3}$: any axis and its completion, never a preferred direction of space. |
| the moral | The spin-one carrier carries its own axis; the axis is needed to print a table, not to exist. |

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\vec v$ | a nonzero element of the vector part, $Q_t=0$, $B^{2}=\lvert\vec v\rvert^{2}$ |
| $\vec u_{\mathrm r},\vec u_{\mathrm r2},\vec u_{\mathrm r3}$ | the declared axis and an oriented completion of it, $\vec u_{\mathrm r}\times\vec u_{\mathrm r2}=\vec u_{\mathrm r3}$ |
| $\vec n$ | the own direction, $\vec v/\lvert\vec v\rvert$ |
| $\vec{Ζ}=-i\vec n$ | the own root |
| $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$ | the own idempotents, the pair of the axis $-\vec n$ |
| $\lambda_{\pm}$ | the eigenvalues $Q_t\pm iB$, which are $\pm i\lvert\vec v\rvert$ on the carrier |
| $\tfrac12(e_t\pm i\vec u_{\mathrm r})$ | the idempotents of a declared frame axis, when the two must be distinguished |
| $L_{\vec v}$ | left multiplication, the operator the own basis diagonalises |

## Further Reading

- [The Eigenbasis of a Radial Biquaternion](the-eigenbasis-of-a-radial-biquaternion.html), for the root, the pair, the two normalisations and the branch
- [The Spectrum of a Biquaternion](the-spectrum-of-a-biquaternion.html), for the eigenvalues $Q_t\pm iB$ and the quadratic relation
- [The Peirce Coordinates of the Vector Part](the-peirce-coordinates-of-the-vector-part.html), for the table of a vector in a frame, the $1+2$ split and the null cone
- [The Peirce Index as a Pair of Weights](the-peirce-index-as-a-pair-of-weights.html), for the weight reading of the same basis
- [Peirce Decompositions of the Biquaternion Algebra](the-peirce-decomposition-of-the-biquaternion-algebra.html), for the decomposition at an arbitrary family
- [The Jordan Basis of a Non-Radial Biquaternion](the-jordan-basis-of-a-non-radial-biquaternion.html), for what replaces the own pair on the null cone
- [The Complete Polar Decomposition of a Non-Regular Biquaternion](the-complete-polar-decomposition-of-a-non-regular-biquaternion.html), for the partial isometry of a singular element
- [The Complete Polar Decomposition of a Regular Biquaternion](the-complete-polar-decomposition-of-a-regular-biquaternion.html), for the four-factor word and the rotor factor
- [The Spin-One Anti-Hermitian Subspace and the Radial Split](the-spin-one-anti-hermitian-subspace-and-the-radial-split.html), for the regularity of the carrier away from the origin
