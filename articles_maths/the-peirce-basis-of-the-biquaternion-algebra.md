# __The Peirce Basis of a Peirce Decomposition of the Biquaternion Algebra__

## Introduction

A complete orthogonal family of two idempotents $\tilde\Pi_{\mathrm{id},+},\tilde\Pi_{\mathrm{id},-}$ cuts the biquaternion algebra into four complex lines $\mathbb{B}_{\mathrm{id},+},\mathbb{B}_{\mathrm{nil},+},\mathbb{B}_{\mathrm{nil},-},\mathbb{B}_{\mathrm{id},-}$. The diagonal lines are spanned by the idempotents, and those vectors are canonical. The mixed lines have no canonical nonzero element.

A **Peirce basis** is a choice of one nonzero element in each mixed line, normalized so that the two elements multiply to the two idempotents. The diagonal elements are then forced. The choice of one mixed element determines the other: for every nonzero $u\in\mathbb{B}_{\mathrm{nil},+}$ there is a unique $v\in\mathbb{B}_{\mathrm{nil},-}$ with $uv=\tilde\Pi_{\mathrm{id},+}$, and then $vu=\tilde\Pi_{\mathrm{id},-}$. The remaining freedom is a nonzero complex scale, the **frame group**. A basis is therefore a family together with a point of the frame group torsor.

The article defines the basis, proves existence by the nilpotent route, writes the basis at an axis by name, computes the frame group, the coordinates, the product and the determinant, states the torsor and its stabilizer, gives the matrix-unit reading, counts the real dimensions, treats the Hermitian frame group, and gives the standard family as an example.

**The particular-direction reading.** The chain that begins at one declared direction and ends at the objects of this article — the axis, the ordered completion, the oriented orthonormal basis and the Peirce basis — is stated once in *The Particular Spatial Direction — From One Axis to the Oriented Orthonormal and Peirce Bases, and the Consequences* ([link](the-particular-spatial-direction-from-one-axis-to-the-oriented-orthonormal-and-peirce-bases-and-the-consequences.html)). This article defines its object for its own sake and needs no declared direction; the reader who wants the chain reads it there.

## Definition

Let $\tilde\Pi_{\mathrm{id},+},\tilde\Pi_{\mathrm{id},-}$ be a nondegenerate complete family, with corners

$$
\mathbb{B}_{\mathrm{id},+}=\tilde\Pi_{\mathrm{id},+}\mathbb{B}\tilde\Pi_{\mathrm{id},+},\qquad\mathbb{B}_{\mathrm{nil},+}=\tilde\Pi_{\mathrm{id},+}\mathbb{B}\tilde\Pi_{\mathrm{id},-},
\mathbb{B}_{\mathrm{nil},-}=\tilde\Pi_{\mathrm{id},-}\mathbb{B}\tilde\Pi_{\mathrm{id},+},\qquad\mathbb{B}_{\mathrm{id},-}=\tilde\Pi_{\mathrm{id},-}\mathbb{B}\tilde\Pi_{\mathrm{id},-}.
$$

The label of a corner is the kind and sign of the basis unit it carries.

**Definition.** A **Peirce basis** of the family is a pair of nonzero elements

$$
\vec\Pi_{\mathrm{nil},+}\in\mathbb{B}_{\mathrm{nil},+},\qquad
\vec\Pi_{\mathrm{nil},-}\in\mathbb{B}_{\mathrm{nil},-}
$$

with

$$
\vec\Pi_{\mathrm{nil},+}\vec\Pi_{\mathrm{nil},-}=\tilde\Pi_{\mathrm{id},+},\qquad
\vec\Pi_{\mathrm{nil},-}\vec\Pi_{\mathrm{nil},+}=\tilde\Pi_{\mathrm{id},-}.
$$

The four elements of the basis are $\tilde\Pi_{\mathrm{id},+},\vec\Pi_{\mathrm{nil},+},\vec\Pi_{\mathrm{nil},-},\tilde\Pi_{\mathrm{id},-}$. The corner rule gives

$$
\tilde\Pi_{\mathrm{id},+}\vec\Pi_{\mathrm{nil},+}=\vec\Pi_{\mathrm{nil},+}=\vec\Pi_{\mathrm{nil},+}\tilde\Pi_{\mathrm{id},-},\qquad
\tilde\Pi_{\mathrm{id},-}\vec\Pi_{\mathrm{nil},-}=\vec\Pi_{\mathrm{nil},-}=\vec\Pi_{\mathrm{nil},-}\tilde\Pi_{\mathrm{id},+},
$$

and the products in the other directions vanish. In particular,

$$
\vec\Pi_{\mathrm{nil},+}^{2}=\vec\Pi_{\mathrm{nil},-}^{2}=0,
$$

so both mixed elements are nilpotents. The four elements satisfy the multiplication table of the four $2\times2$ matrix units, with $\tilde\Pi_{\mathrm{id},\pm}$ on the diagonal.

**The diagonal is forced.** If a nonzero diagonal element is written $\digamma_{\mathrm{scl}}\tilde\Pi_{\mathrm{id},s}$, then idempotence gives $\digamma_{\mathrm{scl}}^{2}=\digamma_{\mathrm{scl}}$, hence $\digamma_{\mathrm{scl}}=1$. The diagonal elements of a Peirce basis are therefore the idempotents themselves; they are not a choice.

**The mixed elements are a choice.** A nonzero $\vec\Pi_{\mathrm{nil},+}$ can be rescaled, and the product normalization forces the reciprocal rescaling of $\vec\Pi_{\mathrm{nil},-}$. That freedom is the frame group of §*The Indefinite Form*.

## Existence: The Nilpotent Route

**Theorem.** Every nondegenerate complete family of two idempotents of $\mathbb{B}$ admits a Peirce basis. More precisely, for every nonzero $u\in\mathbb{B}_{\mathrm{nil},+}$ there is a unique $v\in\mathbb{B}_{\mathrm{nil},-}$ with $uv=\tilde\Pi_{\mathrm{id},+}$, and then $vu=\tilde\Pi_{\mathrm{id},-}$. The Peirce bases of the family are in bijection with the nonzero elements of $\mathbb{B}_{\mathrm{nil},+}$, and also with the nonzero elements of $\mathbb{B}_{\mathrm{nil},-}$.

**Proof.** Let $u\in\mathbb{B}_{\mathrm{nil},+}$ be nonzero. By the corner rule, left multiplication by $u$ maps $\mathbb{B}_{\mathrm{nil},-}$ into $\mathbb{B}_{\mathrm{id},+}$ and annihilates $\mathbb{B}_{\mathrm{id},+}$. The product $\mathbb{B}_{\mathrm{nil},+}\mathbb{B}_{\mathrm{nil},-}$ is nonzero by the lemma of *Peirce Decompositions of the Biquaternion Algebra*, §*The Peirce Decompositions*; since $\mathbb{B}_{\mathrm{nil},-}$ is a line, $u\mathbb{B}_{\mathrm{nil},-}\ne0$. A nonzero linear map between two lines is an isomorphism, so there is a unique $v\in\mathbb{B}_{\mathrm{nil},-}$ with $uv=\tilde\Pi_{\mathrm{id},+}$.

Now $vu\in\mathbb{B}_{\mathrm{id},-}=\mathbb{C}\tilde\Pi_{\mathrm{id},-}$. It is nonzero: if $vu=0$, then $u(vu)=0$, but $(uv)u=\tilde\Pi_{\mathrm{id},+}u=u\ne0$. Write $vu=\lambda\tilde\Pi_{\mathrm{id},-}$ with $\lambda\ne0$. Then

$$
u=uvu=\lambda u,
$$

so $\lambda=1$ and $vu=\tilde\Pi_{\mathrm{id},-}$. Thus $(u,v)$ is a basis.

Conversely, a basis gives its first element $u=\vec\Pi_{\mathrm{nil},+}$, and the partner is unique by the argument above. The map from bases to nonzero elements of $\mathbb{B}_{\mathrm{nil},+}$ is therefore bijective. The same argument with the signs exchanged gives the bijection with the nonzero elements of $\mathbb{B}_{\mathrm{nil},-}$.

**The idempotents are products of the two nilpotents.** The theorem gives

$$
\tilde\Pi_{\mathrm{id},+}=\vec\Pi_{\mathrm{nil},+}\vec\Pi_{\mathrm{nil},-},\qquad
\tilde\Pi_{\mathrm{id},-}=\vec\Pi_{\mathrm{nil},-}\vec\Pi_{\mathrm{nil},+}.
$$

The mixed elements are nilpotents, and each idempotent is the product of the two in the appropriate order.

**The frame group is the reciprocal scaling.** If $u$ is replaced by $\lambda u$, then $v$ is replaced by $\lambda^{-1}v$, and the pair remains a basis. Every $\lambda\in\mathbb{C}^{\times}$ gives a basis. This one-parameter scaling is the whole freedom of the construction; it is computed in §*The Indefinite Form*.

## Coordinates

Every element has a unique expansion

$$
\tilde Q=Q_{\mathrm{id},+}\tilde\Pi_{\mathrm{id},+}+Q_{\mathrm{nil},+}\vec\Pi_{\mathrm{nil},+}+Q_{\mathrm{nil},-}\vec\Pi_{\mathrm{nil},-}+Q_{\mathrm{id},-}\tilde\Pi_{\mathrm{id},-},
$$

with $Q_{\mathrm{id},+},Q_{\mathrm{nil},+},Q_{\mathrm{nil},-},Q_{\mathrm{id},-}\in\mathbb{C}$. The four numbers are the **Peirce coordinates** of $\tilde Q$ in the basis.

**The product.** If $\tilde Q'$ has the primed coordinates, then

$$
Q''_{\mathrm{id},+}=Q_{\mathrm{id},+}Q'_{\mathrm{id},+}+Q_{\mathrm{nil},+}Q'_{\mathrm{nil},-},\qquad
Q''_{\mathrm{nil},+}=Q_{\mathrm{id},+}Q'_{\mathrm{nil},+}+Q_{\mathrm{nil},+}Q'_{\mathrm{id},-},
$$

$$
Q''_{\mathrm{nil},-}=Q_{\mathrm{nil},-}Q'_{\mathrm{id},+}+Q_{\mathrm{id},-}Q'_{\mathrm{nil},-},\qquad
Q''_{\mathrm{id},-}=Q_{\mathrm{nil},-}Q'_{\mathrm{nil},+}+Q_{\mathrm{id},-}Q'_{\mathrm{id},-}.
$$

The coordinates multiply as $2\times2$ matrices. This is the product rule of the four lines written in the basis.

**The determinant.** The four basis elements satisfy the multiplication table of the matrix units, so the coordinate map

$$
\tilde\Pi_{\mathrm{id},+}\mapsto E_{11},\quad
\vec\Pi_{\mathrm{nil},+}\mapsto E_{12},\quad
\vec\Pi_{\mathrm{nil},-}\mapsto E_{21},\quad
\tilde\Pi_{\mathrm{id},-}\mapsto E_{22}
$$

is an algebra isomorphism from $\mathbb{B}$ onto $M_{2}(\mathbb{C})$. The determinant of the coordinate matrix is therefore the determinant of the element in the matrix model, that is the quaternionic norm:

$$
Q_{\mathrm{id},+}Q_{\mathrm{id},-}-Q_{\mathrm{nil},+}Q_{\mathrm{nil},-}=\langle\tilde Q\rangle_{\natural}
=Q_{t}^{2}+Q_{x}^{2}+Q_{y}^{2}+Q_{z}^{2}.
$$

The identity is independent of the basis: a change of basis conjugates the coordinate matrix and leaves its determinant unchanged.

## The Basis at an Axis

**The explicit basis.** Let $\vec u_{\mathrm r}$ be a real unit axis and $\vec u_{\mathrm r2},\vec u_{\mathrm r3}$ an oriented orthonormal pair completing it, $\vec u_{\mathrm r}\times\vec u_{\mathrm r2}=\vec u_{\mathrm r3}$. The family of §*Definition* is

$$
\tilde\Pi_{\mathrm{id},\pm}=\tfrac12(e_t\pm i\vec u_{\mathrm r}),
$$

and the Peirce basis of the family is

$$
\boxed{\;\tilde\Pi_{\mathrm{id},+}=\tfrac12(e_t+i\vec u_{\mathrm r}),\qquad
\vec\Pi_{\mathrm{nil},+}=\tfrac12(\vec u_{\mathrm r2}+i\vec u_{\mathrm r3}),\qquad
\vec\Pi_{\mathrm{nil},-}=\tfrac12(-\vec u_{\mathrm r2}+i\vec u_{\mathrm r3}),\qquad
\tilde\Pi_{\mathrm{id},-}=\tfrac12(e_t-i\vec u_{\mathrm r})\;}
$$

The two idempotents carry the tilde because they have a scalar part; the two nilpotents carry the arrow and no tilde because they are pure. Note the shape of the pair: the two nilpotents **share their imaginary part and carry opposite real parts**, so the pair is not $\tfrac12(\vec u_{\mathrm r2}\pm i\vec u_{\mathrm r3})$.

**The star of a nilpotent is the other nilpotent.** The star is antilinear, reverses the sign of a real pure element and leaves the vector inside the $i$ alone:

$$
\vec\Pi_{\mathrm{nil},+}^{*}=\tfrac12(-\vec u_{\mathrm r2}+i\vec u_{\mathrm r3})=\vec\Pi_{\mathrm{nil},-}.
$$

This is the Hermitian normalization of §*The Indefinite Form* realized: for a nonzero $u\in\mathbb{B}_{\mathrm{nil},+}$ the product $uu^{*}$ is a positive multiple of $\tilde\Pi_{\mathrm{id},+}$, and rescaling $u$ so that $uu^{*}=\tilde\Pi_{\mathrm{id},+}$ forces the partner to be $u^{*}$.

| element | form | corner | star |
|---|---|---|---|
| $\tilde\Pi_{\mathrm{id},+}$ | $\tfrac12(e_t+i\vec u_{\mathrm r})$ | $\mathbb{B}_{\mathrm{id},+}$ | fixed |
| $\vec\Pi_{\mathrm{nil},+}$ | $\tfrac12(\vec u_{\mathrm r2}+i\vec u_{\mathrm r3})$ | $\mathbb{B}_{\mathrm{nil},+}$ | $\vec\Pi_{\mathrm{nil},-}$ |
| $\vec\Pi_{\mathrm{nil},-}$ | $\tfrac12(-\vec u_{\mathrm r2}+i\vec u_{\mathrm r3})$ | $\mathbb{B}_{\mathrm{nil},-}$ | $\vec\Pi_{\mathrm{nil},+}$ |
| $\tilde\Pi_{\mathrm{id},-}$ | $\tfrac12(e_t-i\vec u_{\mathrm r})$ | $\mathbb{B}_{\mathrm{id},-}$ | fixed |

**The four units are a joint eigenbasis of the two multipliers.** The axis acts on the left and on the right with the signs of the two indices,

$$
i\vec u_{\mathrm r}\,\tilde\Pi_{\mathrm{id},\pm}=\pm\tilde\Pi_{\mathrm{id},\pm},\qquad
\tilde\Pi_{\mathrm{id},\pm}\,i\vec u_{\mathrm r}=\pm\tilde\Pi_{\mathrm{id},\pm},
$$

so on a corner of signs $(\varsigma,\varsigma')$ one has $L_{i\vec u_{\mathrm r}}X=\varsigma X$ and $R_{i\vec u_{\mathrm r}}X=\varsigma'X$, and the four units above are simultaneously diagonal for both operators. The two eigenvalues are the two Peirce indices, and the weights of the rotor group are their halves, $\lambda_L=\tfrac{\varsigma}{2}$ and $\lambda_R=\tfrac{\varsigma'}{2}$, with the conjugation reading $\tfrac{\varsigma-\varsigma'}{2}$:

| unit | $(\varsigma,\varsigma')$ | $\lambda_L$ | $\lambda_R$ | $\lambda_{\mathrm{Ad}}$ |
|---|---|---|---|---|
| $\tilde\Pi_{\mathrm{id},+}$ | $(+,+)$ | $+\tfrac12$ | $+\tfrac12$ | $0$ |
| $\vec\Pi_{\mathrm{nil},+}$ | $(+,-)$ | $+\tfrac12$ | $-\tfrac12$ | $+1$ |
| $\vec\Pi_{\mathrm{nil},-}$ | $(-,+)$ | $-\tfrac12$ | $+\tfrac12$ | $-1$ |
| $\tilde\Pi_{\mathrm{id},-}$ | $(-,-)$ | $-\tfrac12$ | $-\tfrac12$ | $0$ |

This is why one basis carries both spins: the one-sided readings give the string $+\tfrac12,+\tfrac12,-\tfrac12,-\tfrac12$ twice over, and the two-sided reading gives $+1,0,0,-1$. The table, the proof and the two readings are [The Peirce Index as a Pair of Weights](the-peirce-index-as-a-pair-of-weights.html).

**The multiplication table is the matrix-unit table.**

$$
\tilde\Pi_{\mathrm{id},+}^{2}=\tilde\Pi_{\mathrm{id},+},\qquad
\tilde\Pi_{\mathrm{id},-}^{2}=\tilde\Pi_{\mathrm{id},-},\qquad
\tilde\Pi_{\mathrm{id},+}\tilde\Pi_{\mathrm{id},-}=\tilde\Pi_{\mathrm{id},-}\tilde\Pi_{\mathrm{id},+}=0,
$$

$$
\vec\Pi_{\mathrm{nil},+}^{2}=0,\qquad
\vec\Pi_{\mathrm{nil},-}^{2}=0,\qquad
\vec\Pi_{\mathrm{nil},+}\vec\Pi_{\mathrm{nil},-}=\tilde\Pi_{\mathrm{id},+},\qquad
\vec\Pi_{\mathrm{nil},-}\vec\Pi_{\mathrm{nil},+}=\tilde\Pi_{\mathrm{id},-},
$$

$$
\tilde\Pi_{\mathrm{id},+}\vec\Pi_{\mathrm{nil},+}=\vec\Pi_{\mathrm{nil},+}=\vec\Pi_{\mathrm{nil},+}\tilde\Pi_{\mathrm{id},-},\qquad
\tilde\Pi_{\mathrm{id},-}\vec\Pi_{\mathrm{nil},-}=\vec\Pi_{\mathrm{nil},-}=\vec\Pi_{\mathrm{nil},-}\tilde\Pi_{\mathrm{id},+}.
$$

The last line is the corner rule read at the two mixed units. Nilpotence is one line: $\vec u_{\mathrm r2}\vec u_{\mathrm r3}=\vec u_{\mathrm r}$ and $\vec u_{\mathrm r3}\vec u_{\mathrm r2}=-\vec u_{\mathrm r}$, so

$$
\vec\Pi_{\mathrm{nil},+}^{2}=\tfrac14\bigl(\vec u_{\mathrm r2}+i\vec u_{\mathrm r3}\bigr)^{2}
=\tfrac14\bigl(\vec u_{\mathrm r2}^{2}-\vec u_{\mathrm r3}^{2}+i(\vec u_{\mathrm r2}\vec u_{\mathrm r3}+\vec u_{\mathrm r3}\vec u_{\mathrm r2})\bigr)
=\tfrac14\bigl(-e_t+e_t+i(\vec u_{\mathrm r}-\vec u_{\mathrm r})\bigr)=0 .
$$

**The four corners are complex lines, of real dimension two.**

$$
\mathbb{B}=\mathbb{B}_{\mathrm{id},+}\oplus\mathbb{B}_{\mathrm{nil},+}\oplus\mathbb{B}_{\mathrm{nil},-}\oplus\mathbb{B}_{\mathrm{id},-},\qquad
\dim_{\mathbb{R}}\mathbb{B}_{\mathrm{id},+}=\dim_{\mathbb{R}}\mathbb{B}_{\mathrm{nil},+}=\dim_{\mathbb{R}}\mathbb{B}_{\mathrm{nil},-}=\dim_{\mathbb{R}}\mathbb{B}_{\mathrm{id},-}=2,
$$

and the two mixed corners are the two real planes transverse to the axis.

**The basis and the oriented frame determine each other.** Given the frame, the four elements are the ones written above; conversely the four elements return the frame,

$$
\vec u_{\mathrm r}=-i\bigl(\tilde\Pi_{\mathrm{id},+}-\tilde\Pi_{\mathrm{id},-}\bigr),\qquad
\vec u_{\mathrm r2}=\vec\Pi_{\mathrm{nil},+}-\vec\Pi_{\mathrm{nil},-},\qquad
\vec u_{\mathrm r3}=-i\bigl(\vec\Pi_{\mathrm{nil},+}+\vec\Pi_{\mathrm{nil},-}\bigr),
$$

so an **ordered** Peirce basis of the Hermitian family is the same datum as an oriented orthonormal frame. Without the order, the axis alone is recovered and the pair is free up to the frame group of §*The Indefinite Form*: a Peirce basis is an orbit and not a point.

## The Indefinite Form

**A change of basis of the same family.** Every other basis of the same family has the form

$$
\vec\Pi_{\mathrm{nil}}'{}_{+}=t_{+}t_{-}^{-1}\vec\Pi_{\mathrm{nil},+},\qquad
\vec\Pi_{\mathrm{nil}}'{}_{-}=t_{-}t_{+}^{-1}\vec\Pi_{\mathrm{nil},-},\qquad
t_{+},t_{-}\in\mathbb{C}^{\times},
$$

with the diagonal elements unchanged.

**Proof.** Each primed mixed element is a nonzero multiple of the unprimed one, say $\vec\Pi_{\mathrm{nil}}'{}_{+}=c_{+}\vec\Pi_{\mathrm{nil},+}$ and $\vec\Pi_{\mathrm{nil}}'{}_{-}=c_{-}\vec\Pi_{\mathrm{nil},-}$. The product normalization gives $c_{+}c_{-}=1$. Set $t_{+}=c_{+}$ and $t_{-}=1$; then $c_{+}=t_{+}t_{-}^{-1}$ and $c_{-}=t_{-}t_{+}^{-1}$. The converse is a direct check.

**The effective frame group.** Put $t=t_{-}t_{+}^{-1}$. Then

$$
\vec\Pi_{\mathrm{nil}}'{}_{+}=t^{-1}\vec\Pi_{\mathrm{nil},+},\qquad
\vec\Pi_{\mathrm{nil}}'{}_{-}=t\,\vec\Pi_{\mathrm{nil},-}.
$$

A common scalar in $t_{+}$ and $t_{-}$ acts trivially, because $(ct_{+})(ct_{-})^{-1}=t_{+}t_{-}^{-1}$. The effective group is

$$
G=(\mathbb{C}^{\times})^{2}/\mathbb{C}^{\times}\cong\mathbb{C}^{\times},
$$

of real dimension two. The parameter $t$ is the single complex frame parameter of the biquaternion case.

**The bases form a torsor.** Fix the family. The set $\mathcal{B}(F)$ of its Peirce bases is a $G$-torsor: the action is free and transitive.

- *Free:* if a frame group element fixes both mixed elements, then $t_{+}t_{-}^{-1}=1$ and $t_{-}t_{+}^{-1}=1$, so $t_{+}=t_{-}$; the class in $G$ is the identity.
- *Transitive:* given two bases, their first mixed elements are nonzero multiples, $u'=\mu u$; set $t_{+}=\mu$, $t_{-}=1$, and the product normalization forces the second mixed element to be $c^{-1}v$, which is the transformed basis.

Equivalently, the map $u\mapsto$ the basis with first element $u$ is a bijection

$$
\mathcal{B}(F)\cong\mathbb{B}_{\mathrm{nil},+}\setminus\{0\},
$$

and $G$ acts on the right-hand side by $u\mapsto t^{-1}u$. No basis is distinguished.

**The stabilizer.** In $G$, the action is free, so the stabilizer of a basis is trivial. In the group of invertibles, the units that fix the family are

$$
U=a\tilde\Pi_{\mathrm{id},+}+b\tilde\Pi_{\mathrm{id},-},\qquad a,b\in\mathbb{C}^{\times}.
$$

Conjugation by $U$ gives

$$
U\vec\Pi_{\mathrm{nil},+}U^{-1}=\frac{a}{b}\vec\Pi_{\mathrm{nil},+},\qquad
U\vec\Pi_{\mathrm{nil},-}U^{-1}=\frac{b}{a}\vec\Pi_{\mathrm{nil},-}.
$$

The map $U\mapsto(a,b)$ is an isomorphism from the stabilizer of the family in $\mathbb{B}^{\times}$ onto $\mathbb{C}^{\times}\times\mathbb{C}^{\times}$. The centre of $\mathbb{B}$ is $\mathbb{C}e_{t}$, and the centre of the group of invertibles is the diagonal $a=b$. The quotient is $G$. An invertible element fixes a basis exactly when $a=b$, that is exactly when it is central. Two bases of the same family are conjugate by an invertible element, unique up to the centre.

**Coordinates under the frame group.** With $t=t_{-}t_{+}^{-1}$,

$$
Q'_{\mathrm{id},+}=Q_{\mathrm{id},+},\qquad
Q'_{\mathrm{nil},+}=tQ_{\mathrm{nil},+},\qquad
Q'_{\mathrm{nil},-}=t^{-1}Q_{\mathrm{nil},-},\qquad
Q'_{\mathrm{id},-}=Q_{\mathrm{id},-}.
$$

The product and the determinant are unchanged: the same element is read in another basis.

**Fixing the frame.** A fixing the frame is a point of the torsor, that is a nonzero element of one mixed line. The nonvanishing and the product normalization are part of the definition of a basis and do not fix the scale. The Hermitian condition restricts the frame group but does not fix it; see below.

**The Hermitian frame group.** Suppose the family is Hermitian, $\tilde\Pi_{\mathrm{id},\pm}^{*}=\tilde\Pi_{\mathrm{id},\pm}$, with the positive definite Hermitian form of the algebra. Then:

- A Hermitian basis exists. Choose a nonzero $u\in\mathbb{B}_{\mathrm{nil},+}$. Then $u^{*}\in\mathbb{B}_{\mathrm{nil},-}$ and $uu^{*}\in\mathbb{B}_{\mathrm{id},+}=\mathbb{C}\tilde\Pi_{\mathrm{id},+}$. The element $uu^{*}$ is Hermitian and nonzero, and $\mathrm{Sc}(uu^{*})>0$ by positive definiteness; write $uu^{*}=\lambda\tilde\Pi_{\mathrm{id},+}$ with $\lambda>0$, since $\mathrm{Sc}(\tilde\Pi_{\mathrm{id},+})=\frac12$. Replace $u$ by $\lambda^{-1/2}u$; then $uu^{*}=\tilde\Pi_{\mathrm{id},+}$. Now $u^{*}u\in\mathbb{B}_{\mathrm{id},-}=\mathbb{C}\tilde\Pi_{\mathrm{id},-}$ is nonzero, because $u(u^{*}u)=0$ would give $(uu^{*})u=u=0$; write $u^{*}u=\mu\tilde\Pi_{\mathrm{id},-}$. Then $u=uu^{*}u=\mu u$, so $\mu=1$. Thus $\vec\Pi_{\mathrm{nil},+}=u$ and $\vec\Pi_{\mathrm{nil},-}=u^{*}$ are a Hermitian basis.
- The Hermitian bases are the bases with $\vec\Pi_{\mathrm{nil},-}=\vec\Pi_{\mathrm{nil},+}^{*}$. Under the frame group, this condition reads $t\vec\Pi_{\mathrm{nil},-}=\bar t^{-1}\vec\Pi_{\mathrm{nil},-}$, so $t\bar t=1$. The Hermitian bases are therefore a $U(1)$-torsor, of real dimension one.
- The Hermitian condition does not fix a basis; a circle of bases remains. A fixing the frame in the Hermitian case is a point of that circle.

### The Ladder of Uniqueness

**The four elements are a basis, but which basis?** The answer is a ladder: the identity is canonical, the two idempotents are canonical once the axis is fixed, and the two nilpotents cost one further real parameter, a phase.

| element | determined by | remaining freedom |
|---|---|---|
| $e_t$ | nothing | none |
| $\tilde\Pi_{\mathrm{id},\pm}$ | the axis $\vec u_{\mathrm r}$ as a unit vector | $\vec u_{\mathrm r}\mapsto-\vec u_{\mathrm r}$ exchanges the two idempotents |
| $i\vec u_{\mathrm r}$ | the axis as a unit vector | the same sign choice reverses it |
| $\vec\Pi_{\mathrm{nil},\pm}$ | the oriented transverse pair | none beyond the pair, once $uu^{*}=\tilde\Pi_{\mathrm{id},+}$ is imposed |

**The parameter count is the point.** The axis is two parameters and the transverse pair adds one, so a Peirce basis is three parameters — exactly $\dim SO(3)$, hence exactly a rotor up to the sign $\pm e_t$. The axis fixes two of the rotor's three parameters and the phase is the third: the basis is what a rotor produces, and the rotor is the change of basis, as *Biquaternion Versors and the Orthogonal Group*, §*The Adjoint Action on the Peirce Data* shows.

**What is canonical is the circle, not a point of it.** Given the axis, $i\vec u$ is Hermitian for every unit $\vec u$ perpendicular to it, so the axis determines a circle of observables; the basis picks an orthonormal pair out of the circle, equivalently a line. No member of the circle is distinguished and none can be: the stabilizer of the axis in the rotor group is the rotation about it, $SO(2)$, and it acts transitively on the circle, so a canonical pair would be a fixed point of a transitive action. What the axis alone gives is the plane $\mathrm{span}(e_t,i\vec u_{\mathrm r})$ — the populations — and the plane $\mathrm{span}(i\vec u_{\mathrm r2},i\vec u_{\mathrm r3})$ — the phases — as a plane; the basis adds the choice of a point of the circle in the second.

**The ladder read from a root instead of an axis.** The table starts at the axis because a Hermitian family is the family this article builds. A general root of $+1$ supplies its pair directly, $\tilde\Pi_{\mathrm{id},\pm}=\tfrac12(e_t\pm\tilde{Ζ})$, with no axis and no sign choice, and the ladder is then read from the root. At a purely imaginary root the root is the axis, two parameters, and the transverse pair is the same circle as the unimodular frame group, so the third rung is the one above; at a non-Hermitian root the root carries four parameters and the frame $\vec e_3=\vec\zeta/r$, $\vec e_2=\vec\zeta'/s$, $\vec e_1=\vec e_2\times\vec e_3$ is fixed by it, so the third rung closes and the basis is canonical. The two cases, and the criterion that produces the elements from the coefficients, are *The Peirce Basis at Every Nontrivial Root of One in the Biquaternion Algebra*.

## Systems of Matrix Units

**Definition.** A **system of $2\times2$ matrix units** in $\mathbb{B}$ is a family

$$
\tilde\Pi_{\mathrm{id},+},\quad\vec\Pi_{\mathrm{nil},+},\quad\vec\Pi_{\mathrm{nil},-},\quad\tilde\Pi_{\mathrm{id},-}
$$

with the multiplication table

$$
\tilde\Pi_{\mathrm{id},+}^{2}=\tilde\Pi_{\mathrm{id},+},\quad
\tilde\Pi_{\mathrm{id},-}^{2}=\tilde\Pi_{\mathrm{id},-},\quad
\tilde\Pi_{\mathrm{id},+}\tilde\Pi_{\mathrm{id},-}=\tilde\Pi_{\mathrm{id},-}\tilde\Pi_{\mathrm{id},+}=0,
$$

$$
\vec\Pi_{\mathrm{nil},+}\vec\Pi_{\mathrm{nil},-}=\tilde\Pi_{\mathrm{id},+},\quad
\vec\Pi_{\mathrm{nil},-}\vec\Pi_{\mathrm{nil},+}=\tilde\Pi_{\mathrm{id},-},\quad
\vec\Pi_{\mathrm{nil},+}^{2}=\vec\Pi_{\mathrm{nil},-}^{2}=0.
$$

A Peirce basis is exactly such a system. The coordinate map of §*Coordinates* sends it to the four elementary matrices, so a system of matrix units is the same data as an algebra isomorphism $\mathbb{B}\to M_{2}(\mathbb{C})$ in which the family is the standard diagonal pair.

**Uniqueness up to conjugation.** Every two systems of $2\times2$ matrix units of $\mathbb{B}$ are conjugate by an invertible element, and the conjugating unit is unique up to the centre.

**Proof.** For two systems of the same family, the two bases differ by the frame group of §*The Indefinite Form*, and that frame group is conjugation by $U=t_{+}\tilde\Pi_{\mathrm{id},+}+t_{-}\tilde\Pi_{\mathrm{id},-}$; the conjugating unit is unique up to a common scalar, that is up to the centre. For two systems of different families, pass to the matrix model. A nontrivial idempotent of $M_{2}(\mathbb{C})$ is a rank-one projection; choose a basis of $\mathbb{C}^{2}$ in which its image is the first coordinate line and its kernel the second. The projection is then $E_{11}$, and the mixed units are determined up to the diagonal torus. Every automorphism of $M_{2}(\mathbb{C})$ is inner, so the conjugation descends to $\mathbb{B}$. The centralizer of a full system of matrix units is the centre. Each system is therefore conjugate to the standard one, and any two systems are conjugate to each other; the unit is unique up to the centre.

## Dimensions

**The family.** A nondegenerate family is the same data as a nontrivial idempotent, by *Peirce Decompositions of the Biquaternion Algebra*, §*From One Idempotent to Its Complement*. In the matrix model a nontrivial idempotent is a rank-one projection: its image is a line, of one complex parameter, and its kernel is a complementary line, of one complex parameter. The family therefore has complex dimension two, that is real dimension four.

**The basis.** Fix the family. A basis is a nonzero element of one mixed line, by §*Existence: The Nilpotent Route*. A complex line with its zero removed has complex dimension one, that is real dimension two. The basis is the family together with this point, so the basis space has real dimension $4+2=6$.

**The frame group.** The effective frame group is $\mathbb{C}^{\times}$, of real dimension two. It is the fibre of the map from bases to families. The count is

$$
\underbrace{4}_{\text{family}}+\underbrace{2}_{\text{mixed element}}=\underbrace{6}_{\text{basis}},
\qquad
\underbrace{6}_{\text{basis}}-\underbrace{2}_{\text{frame group}}=\underbrace{4}_{\text{family}}.
$$

The family is the input and the mixed element is the choice.

**Four over $\mathbb{C}$, eight over $\mathbb{R}$, and the difference is the central $i$.** The four elements of a Peirce basis are independent over $\mathbb{C}$, and the same four together with their $i$-multiples are independent over $\mathbb{R}$:

| field | basis | size |
|---|---|---|
| $\mathbb{C}$ | $\tilde\Pi_{\mathrm{id},+},\ \vec\Pi_{\mathrm{nil},+},\ \vec\Pi_{\mathrm{nil},-},\ \tilde\Pi_{\mathrm{id},-}$ | $4$ |
| $\mathbb{R}$ | the same four, together with $i\tilde\Pi_{\mathrm{id},+},\ i\vec\Pi_{\mathrm{nil},+},\ i\vec\Pi_{\mathrm{nil},-},\ i\tilde\Pi_{\mathrm{id},-}$ | $8$ |

Four is exactly $\dim_{\mathbb{C}}\mathbb{B}$ and eight is exactly $\dim_{\mathbb{R}}\mathbb{B}=2\dim_{\mathbb{C}}\mathbb{B}$.

**Why four is not enough over $\mathbb{R}$.** None of the four has a component along the central $i$ alone: in $\tilde\Pi_{\mathrm{id},\pm}$ the $i$ multiplies a vector, and in the two nilpotents it multiplies a vector, so every real combination of the four has zero $i$-scalar part. But $i\tilde\Pi_{\mathrm{id},+}=\tfrac12i-\tfrac12\vec u_{\mathrm r}$ has $i$-scalar part $\tfrac12$, so it lies outside the real span, and four real coefficients cannot reach eight dimensions.

**The four $i$-multiples change sector.** Since the star is antilinear and $\tilde Q^{*}=\tilde Q$ for Hermitian $\tilde Q$, one has $(i\tilde Q)^{*}=-i\tilde Q$: the $i$-multiple of a Hermitian element is anti-Hermitian, and conversely. Each of the four lines therefore contributes one element to each half, and the $\mathbb{R}$-basis holds four Hermitian and four anti-Hermitian elements — but not in a canonical pairing, since $i\vec\Pi_{\mathrm{nil},\pm}$ is neither.

## Example: The Standard Family and Basis

The standard family is

$$
\tilde\Pi_{\mathrm{id},+}=\frac{e_{t}+i\vec e_{z}}{2},\qquad
\tilde\Pi_{\mathrm{id},-}=\frac{e_{t}-i\vec e_{z}}{2},
$$

and the standard mixed units are

$$
\vec\Pi_{\mathrm{nil},+}=\frac{i\vec e_{x}-\vec e_{y}}{2},\qquad
\vec\Pi_{\mathrm{nil},-}=\frac{i\vec e_{x}+\vec e_{y}}{2}.
$$

They satisfy

$$
\vec\Pi_{\mathrm{nil},+}\vec\Pi_{\mathrm{nil},-}=\tilde\Pi_{\mathrm{id},+},\qquad
\vec\Pi_{\mathrm{nil},-}\vec\Pi_{\mathrm{nil},+}=\tilde\Pi_{\mathrm{id},-},\qquad
\vec\Pi_{\mathrm{nil},+}^{2}=\vec\Pi_{\mathrm{nil},-}^{2}=0.
$$

The frame transformation is

$$
\vec\Pi_{\mathrm{nil}}'{}_{+}=t^{-1}\vec\Pi_{\mathrm{nil},+},\qquad
\vec\Pi_{\mathrm{nil}}'{}_{-}=t\vec\Pi_{\mathrm{nil},-},
$$

for $t\in\mathbb{C}^{\times}$. The standard basis is Hermitian, $\vec\Pi_{\mathrm{nil},-}=\vec\Pi_{\mathrm{nil},+}^{*}$; the Hermitian representatives are the circle $|t|=1$, so the standard basis is one point of a $U(1)$-family and not a canonical one.

The coordinate matrix of an element is

$$
\begin{pmatrix}
Q_{\mathrm{id},+} & Q_{\mathrm{nil},+}\\
Q_{\mathrm{nil},-} & Q_{\mathrm{id},-}
\end{pmatrix},
$$

with determinant $Q_{\mathrm{id},+}Q_{\mathrm{id},-}-Q_{\mathrm{nil},+}Q_{\mathrm{nil},-}=\langle\tilde Q\rangle_{\natural}$.

## Summary

A Peirce basis of a nondegenerate complete family $\tilde\Pi_{\mathrm{id},+},\tilde\Pi_{\mathrm{id},-}$ is a pair of nonzero mixed elements $\vec\Pi_{\mathrm{nil},+}\in\mathbb{B}_{\mathrm{nil},+}$ and $\vec\Pi_{\mathrm{nil},-}\in\mathbb{B}_{\mathrm{nil},-}$ with $\vec\Pi_{\mathrm{nil},+}\vec\Pi_{\mathrm{nil},-}=\tilde\Pi_{\mathrm{id},+}$ and $\vec\Pi_{\mathrm{nil},-}\vec\Pi_{\mathrm{nil},+}=\tilde\Pi_{\mathrm{id},-}$. The diagonal elements are the idempotents and are forced. Existence is the nilpotent route: every nonzero element of one mixed line has a unique partner in the other, and the two idempotents are the two products. The bases are a $\mathbb{C}^{\times}$-torsor, equivalently the nonzero elements of one mixed line; the frame group is the reciprocal scaling, free and transitive. In the group of invertibles the stabilizer of a basis is the centre. The Hermitian condition restricts the frame group to $U(1)$ and does not fix it. The coordinate matrix is a $2\times2$ matrix model, and its determinant is the quaternionic norm. The dimensions are $6=4+2$ real.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\tilde\Pi_{\mathrm{id},\pm}$ | The two idempotents of the family |
| $\mathbb{B}_{\mathrm{id},+},\mathbb{B}_{\mathrm{nil},+},\mathbb{B}_{\mathrm{nil},-},\mathbb{B}_{\mathrm{id},-}$ | The four Peirce lines, labelled by their basis units |
| $\vec\Pi_{\mathrm{nil},+},\vec\Pi_{\mathrm{nil},-}$ | The mixed units of a basis |
| $Q_{\mathrm{id},+},Q_{\mathrm{nil},+},Q_{\mathrm{nil},-},Q_{\mathrm{id},-}$ | The Peirce coordinates |
| $\mathcal{B}(F)$ | The set of bases of the family $F$ |
| $G=(\mathbb{C}^{\times})^{2}/\mathbb{C}^{\times}$ | The effective frame group |
| $t_{+},t_{-},t$ | The frame parameters, with $t=t_{-}t_{+}^{-1}$ |
| $\langle\tilde Q\rangle_{\natural}$ | The quaternionic norm |

## Further Reading

- [Peirce Decompositions of the Biquaternion Algebra](the-peirce-decomposition-of-the-biquaternion-algebra.html), for the family, the four lines and the product rule.
- [The Polarized Module of the Biquaternion Algebra](the-polarized-module-of-the-biquaternion-algebra.html), for the coordinates of the two ideals; the matrix model and the coordinate isomorphism.
- [The Peirce Decomposition in $n$ Dimensions](the-peirce-decomposition-in-n-dimensions.html), for the general frame group $(\mathbb{C}^{\times})^{n}/\mathbb{C}^{\times}$.
- [Biquaternion Automorphisms and Derivations](biquaternion-automorphisms-and-derivations.html), for the inner automorphisms used in §*Systems of Matrix Units*.
- [Idempotents](the-square-roots-of-one-and-the-idempotents-of-the-biquaternion-algebra.html), for the classification of the idempotents and the standard pair.
