# __The Plane of a Chosen Axis: The Copy of the Reduced Algebra__

## Introduction

The involution of a chosen axis names a two-dimensional subalgebra of $\mathbb{B}$: the complex span of the identity and the involution. This article proves that this plane is
commutative, that it is the centraliser of the involution and of both projectors, and that it is a copy of the reduced biquaternion algebra $\mathbb{B}_{\mathrm{red}}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{C}\cong\mathbb{C}\oplus\mathbb{C}$.
It states the isomorphism with both axis glyphs printed, and closes with the absence of a homomorphism from $\mathbb{B}$ to the reduced layer.

**Question.** What is the plane of a chosen axis, what is its multiplication, and in what sense is it the reduced biquaternion algebra?

**Answer.** $\mathbb{A}_{\vec u_{\mathrm r}}=\mathbb{C}e_t\oplus\mathbb{C}S$ with $S=i\vec u_{\mathrm r}$, of complex dimension two; its product is
$(a e_t+b S)(c e_t+d S)=(ac+bd)e_t+(ad+bc)S$; it is the centraliser $C(S)=C(\tilde\Pi_{\mathrm{id},++})=C(\tilde\Pi_{\mathrm{id},--})$; it is a $*$-subalgebra; the map
$\phi(Q_t+Q_r\vec u_{\mathrm r})=Q_t e_t+Q_r\vec u_{\mathrm r}$ is a $*$-isomorphism from $\mathbb{B}_{\mathrm{red}}$ onto it, with $\phi(i\vec u_{\mathrm r})=S$; and there is no non-zero homomorphism
$\mathbb{B}\to\mathbb{B}_{\mathrm{red}}$.

## The Plane

**Definition.** The **plane of the chosen axis** is
$$
\mathbb{A}_{\vec u_{\mathrm r}}:=\mathbb{C}e_t\oplus\mathbb{C}S=\mathbb{C}\tilde\Pi_{\mathrm{id},++}\oplus\mathbb{C}\tilde\Pi_{\mathrm{id},--},\qquad S=i\vec u_{\mathrm r},
$$
of complex dimension two and real dimension four.

**Theorem (the multiplication).** For $X=a e_t+b S$ and $Y=c e_t+d S$, with $a,b,c,d\in\mathbb{C}$,
$$
XY=(ac+bd)e_t+(ad+bc)S,\qquad [X,Y]=0 .
$$
*Proof.* Expand by distributivity and use $S^{2}=e_t$; the coefficients of the product are symmetric in $(a,b)$ and $(c,d)$, so the commutator vanishes.

**Theorem (the four idempotents).** The idempotents of $\mathbb{A}_{\vec u_{\mathrm r}}$ are
$$
0,\qquad e_t,\qquad \tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+S),\qquad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t-S),
$$
and no others.
*Proof.* $X^{2}=X$ reads $(a^{2}+b^{2})e_t+2ab\,S=a e_t+b S$, that is $b(2a-1)=0$ and $a^{2}+b^{2}=a$. If $b=0$ then $a^{2}=a$, so $a=0$ or $a=1$; if $b\neq0$ then $a=\tfrac12$ and
$b^{2}=\tfrac14$, so $b=\pm\tfrac12$. The four solutions are the displayed elements.

**Theorem (no nilpotent).** The only solution of $X^{2}=0$ in $\mathbb{A}_{\vec u_{\mathrm r}}$ is $X=0$.
*Proof.* $X^{2}=0$ reads $a^{2}+b^{2}=0$ and $2ab=0$; the second gives $a=0$ or $b=0$, and then the first gives the other zero.

**Comparison with the reduced layer.** The four idempotents and the absence of a non-zero nilpotent are the multiplication table of $\mathbb{C}\oplus\mathbb{C}$: a plane without a
defective element. The next theorem makes the identification exact.

## The Centraliser

**Theorem (the plane is the centraliser).**
$$
C(S)=C(\tilde\Pi_{\mathrm{id},++})=C(\tilde\Pi_{\mathrm{id},--})=\mathbb{A}_{\vec u_{\mathrm r}} .
$$
*Proof.* $S$ is non-central, since $\vec S=i\vec u_{\mathrm r}\neq0$; by the three-row centraliser theorem of [The Centraliser in the Biquaternion
Algebra](the-centraliser-in-the-biquaternion-algebra.html) the centraliser of a non-central element $\tilde Q=Q_te_t+\vec Q$ is $\mathbb{C}e_t\oplus\mathbb{C}\vec Q$, which here is
$\mathbb{C}e_t\oplus\mathbb{C}S$. The projectors are $\tfrac12(e_t\pm S)$ and generate the same span, so their centralisers coincide with that of $S$.

**Consequence.** A commutes with $S$ exactly when it lies in $\mathbb{A}_{\vec u_{\mathrm r}}$; the plane is characterised by commutation, with no reference to the basis.

## The Isomorphism with the Reduced Layer

**The reduced algebra.** $\mathbb{B}_{\mathrm{red}}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{C}$ has the $\mathbb{R}$-basis $1,i,\vec u_{\mathrm r},i\vec u_{\mathrm r}$ with
$$
i^{2}=-1,\qquad \vec u_{\mathrm r}^{2}=-1,\qquad i\vec u_{\mathrm r}=\vec u_{\mathrm r}i,\qquad (i\vec u_{\mathrm r})^{2}=+1,
$$
complex dimension two on the complex basis $1,\vec u_{\mathrm r}$, and is isomorphic to $\mathbb{C}\oplus\mathbb{C}$.

**Theorem (the isomorphism).** The map
$$
\phi:\mathbb{B}_{\mathrm{red}}\longrightarrow\mathbb{A}_{\vec u_{\mathrm r}},\qquad
\phi(Q_t+Q_r\vec u_{\mathrm r})=Q_t e_t+Q_r\vec u_{\mathrm r},\qquad \phi(i)=i
$$
— the same glyph $\vec u_{\mathrm r}$ on both sides, with $\vec u_{\mathrm r}^{2}=-1$ in the source and $\vec u_{\mathrm r}^{2}=-e_t$ in the target — is a unital isomorphism of
complex algebras. In particular
$$
\phi(i\vec u_{\mathrm r})=i\vec u_{\mathrm r}=S,\qquad
\phi(\Pi_{\mathrm{id},\pm})=\tilde\Pi_{\mathrm{id},\pm},
$$
and $\phi$ is a $*$-isomorphism for the reduced star $Q_t+Q_r\vec u_{\mathrm r}\mapsto\bar Q_t-\bar Q_r\vec u_{\mathrm r}$, whose fixed set in the plane is the real plane
$\{a e_t+b S:\ a,b\in\mathbb{R}\}$.
*Proof.* The map is $\mathbb{C}$-linear (it fixes $i$ by definition), sends $1\mapsto e_t$, and
$\phi(\vec u_{\mathrm r}^{2})=\phi(-1)=-e_t=\vec u_{\mathrm r}^{2}=\phi(\vec u_{\mathrm r})^{2}$, so it respects the defining relations; it is a bijection on the complex bases
$\{1,\vec u_{\mathrm r}\}$ and $\{e_t,S\}$. The images of $i\vec u_{\mathrm r}$ and of the two idempotents are the displayed elements; the star statement is the computation
$(a e_t+b S)^{*}=\bar a\,e_t+\bar b\,S$ against the reduced star.

**The two axis glyphs.** The reader must keep the two squares apart: in $\mathbb{B}$ the axis is a real pure element with $\vec u_{\mathrm r}^{2}=-e_t$ and it is $i\vec u_{\mathrm r}=S$ that is
Hermitian; in $\mathbb{B}_{\mathrm{red}}$ the generator has $\vec u_{\mathrm r}^{2}=-1$ and it is $i\vec u_{\mathrm r}$ that is the Hermitian involution of the layer. The isomorphism
carries the second to the first, $\phi(i\vec u_{\mathrm r})=S$.

**Theorem (no homomorphism from $\mathbb{B}$).** There is no non-zero complex-algebra homomorphism $\mathbb{B}\to\mathbb{B}_{\mathrm{red}}$.
*Proof.* $\mathbb{B}\cong M_2(\mathbb{C})$ is simple, so a non-zero homomorphism is injective; the domain has complex dimension four and the codomain two, and an injective linear map
would need the dimension of the domain not to exceed that of the codomain. The plane is a subalgebra of $\mathbb{B}$, not a quotient of it.

**Chosen in $\mathbb{B}$, canonical in the copy.** Inside $\mathbb{B}$ the plane is the copy selected by the datum: the family $\{\mathbb{A}_{\vec u_{\mathrm r}}\}$ is indexed by the axes
$\mathbb{RP}^2$ and all its members are carried to one another by inner automorphisms ([The Normaliser of a Chosen Plane](the-normaliser-of-a-chosen-plane.html)). Inside itself,
$\mathbb{B}_{\mathrm{red}}$ has one axis, written in its definition; no rotation acts on it, and its algebra automorphisms are two, the identity and the exchange of the two idempotents
(the tessarine sign).

## Summary

- $\mathbb{A}_{\vec u_{\mathrm r}}=\mathbb{C}e_t\oplus\mathbb{C}S$, $S=i\vec u_{\mathrm r}$; product $(ac+bd)e_t+(ad+bc)S$; commutative, complex dimension two.
- Its idempotents are $0,e_t,\tilde\Pi_{\mathrm{id},++},\tilde\Pi_{\mathrm{id},--}$; it contains no non-zero nilpotent.
- $C(S)=C(\tilde\Pi_{\mathrm{id},++})=C(\tilde\Pi_{\mathrm{id},--})=\mathbb{A}_{\vec u_{\mathrm r}}$.
- $\phi(Q_t+Q_r\vec u_{\mathrm r})=Q_t e_t+Q_r\vec u_{\mathrm r}$, $\phi(i)=i$, $\phi(i\vec u_{\mathrm r})=S$ is a $*$-isomorphism $\mathbb{B}_{\mathrm{red}}\to\mathbb{A}_{\vec u_{\mathrm r}}$.
- No non-zero homomorphism $\mathbb{B}\to\mathbb{B}_{\mathrm{red}}$; the plane is a subalgebra and not a quotient.
- Chosen in $\mathbb{B}$, canonical in the copy.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{A}_{\vec u_{\mathrm r}}$ | the plane $\mathbb{C}e_t\oplus\mathbb{C}S$ |
| $S=i\vec u_{\mathrm r}$ | the involution, $\vec u_{\mathrm r}^{2}=-e_t$ in $\mathbb{B}$ |
| $\mathbb{B}_{\mathrm{red}}$ | the reduced algebra, $\vec u_{\mathrm r}^{2}=-1$ |
| $\phi$ | the isomorphism $\mathbb{B}_{\mathrm{red}}\to\mathbb{A}_{\vec u_{\mathrm r}}$, $\phi(i)=i$ |
| $\Pi_{\mathrm{id},\pm}$ | the idempotents $\tfrac12(1\pm i\vec u_{\mathrm r})$ of $\mathbb{B}_{\mathrm{red}}$ |

## Further Reading

- [The Centraliser of a Hermitian Root: The Copy of the Reduced Algebra](the-centraliser-of-a-hermitian-root-the-copy-of-the-reduced-algebra.html), the same copy in the informational reading.
- [The Centraliser in the Biquaternion Algebra](the-centraliser-in-the-biquaternion-algebra.html), the three-row table.
- [The Reduced Biquaternion Algebra: A Commutative Two-Dimensional Layer](the-reduced-biquaternion-algebra-a-commutative-two-dimensional-layer.html), the intrinsic treatment of $\mathbb{B}_{\mathrm{red}}$.
- [The Two Involutions and the Group of Involutions](the-two-involutions-and-the-group-of-involutions.html), the reduced star used above.
- [The Plane of a Chosen Axis in the Peirce Basis](the-plane-of-a-chosen-axis-in-the-peirce-basis.html), the next article.

