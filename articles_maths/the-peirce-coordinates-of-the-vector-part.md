# __The Peirce Coordinates of the Vector Part — The One-Plus-Two Split and the Null Cone__

## Introduction

**The question.** A Peirce decomposition is a decomposition of the algebra into four lines. What does it say about an *element* of the spin-one carrier? The carrier is $\mathfrak{k}$, of real dimension three; the decomposition is a basis of the algebra, of complex dimension four. The element has to fall somewhere, and the question is where.

**The answer.** The carrier never falls inside a single corner. It splits across the **sums** of the corners, with multiplicities one and two:

$$
\mathfrak{k}\cap\bigl(\mathbb{B}_{\mathrm{id},+}\oplus\mathbb{B}_{\mathrm{id},-}\bigr)=\mathbb{R}\,\vec u_{\mathrm r},\qquad
\mathfrak{k}\cap\bigl(\mathbb{B}_{\mathrm{nil},+}\oplus\mathbb{B}_{\mathrm{nil},-}\bigr)=\mathbb{R}\,\vec u_{\mathrm r2}\oplus\mathbb{R}\,\vec u_{\mathrm r3},
$$

and $\mathfrak{k}\cap\mathbb{B}_{\varsigma\varsigma'}=\{0\}$ for each of the four corners separately. In coordinates, a vector $\vec v=q_{\mathrm r}\vec u_{\mathrm r}+q_{\mathrm r2}\vec u_{\mathrm r2}+q_{\mathrm r3}\vec u_{\mathrm r3}$ reads

$$
\vec v=(-i\,q_{\mathrm r})\,\tilde\Pi_{\mathrm{id},+}+(q_{\mathrm r2}-i\,q_{\mathrm r3})\,\vec\Pi_{\mathrm{nil},+}+(-q_{\mathrm r2}-i\,q_{\mathrm r3})\,\vec\Pi_{\mathrm{nil},-}+(i\,q_{\mathrm r})\,\tilde\Pi_{\mathrm{id},-}.
$$

**Why it matters.** The formula is the dictionary between the carrier and the Peirce basis, and it makes three statements immediate that are otherwise assembled from three articles: the $1+2$ split, the reality conditions that characterise a real vector among complex elements, and the null cone as one quadratic equation in the mixed coordinate. It also shows why the spin-half carrier, which *is* a corner line, and the spin-one carrier, which meets no corner, behave differently under the same basis.

**Where the weights are.** The four coefficients of a *unit* are also the weight table (*The Peirce Index as a Pair of Weights*, §*The Joint Eigenbasis*). This article treats the coefficients of an *element*; the weight statements are cited and not repeated.

**Conventions.** As in *The Peirce Basis of a Peirce Decomposition of the Biquaternion Algebra*: at a real unit axis $\vec u_{\mathrm r}$ with an oriented orthonormal completion $\vec u_{\mathrm r2},\vec u_{\mathrm r3}$ ($\vec u_{\mathrm r2}\vec u_{\mathrm r3}=\vec u_{\mathrm r}$, $\vec u_{\mathrm r}\vec u_{\mathrm r2}=\vec u_{\mathrm r3}$),

$$
\tilde\Pi_{\mathrm{id},\pm}=\tfrac12(e_t\pm i\vec u_{\mathrm r}),\qquad
\vec\Pi_{\mathrm{nil},+}=\tfrac12(\vec u_{\mathrm r2}+i\vec u_{\mathrm r3}),\qquad
\vec\Pi_{\mathrm{nil},-}=\tfrac12(-\vec u_{\mathrm r2}+i\vec u_{\mathrm r3}).
$$

The three frame identities, used throughout, are

$$
\vec u_{\mathrm r}=-i\bigl(\tilde\Pi_{\mathrm{id},+}-\tilde\Pi_{\mathrm{id},-}\bigr),\qquad
\vec u_{\mathrm r2}=\vec\Pi_{\mathrm{nil},+}-\vec\Pi_{\mathrm{nil},-},\qquad
\vec u_{\mathrm r3}=-i\bigl(\vec\Pi_{\mathrm{nil},+}+\vec\Pi_{\mathrm{nil},-}\bigr).
$$

## The Coordinates

**Proposition (the table of a vector).** For $q_{\mathrm r},q_{\mathrm r2},q_{\mathrm r3}\in\mathbb{C}$ and $\vec v=q_{\mathrm r}\vec u_{\mathrm r}+q_{\mathrm r2}\vec u_{\mathrm r2}+q_{\mathrm r3}\vec u_{\mathrm r3}$,

$$
Q_{\mathrm{id},+}=-i\,q_{\mathrm r},\qquad Q_{\mathrm{nil},+}=q_{\mathrm r2}-i\,q_{\mathrm r3},\qquad Q_{\mathrm{nil},-}=-q_{\mathrm r2}-i\,q_{\mathrm r3},\qquad Q_{\mathrm{id},-}=i\,q_{\mathrm r},
$$

that is $\vec v=Q_{\mathrm{id},+}\tilde\Pi_{\mathrm{id},+}+Q_{\mathrm{nil},+}\vec\Pi_{\mathrm{nil},+}+Q_{\mathrm{nil},-}\vec\Pi_{\mathrm{nil},-}+Q_{\mathrm{id},-}\tilde\Pi_{\mathrm{id},-}$.

*Proof.* Substitute the three frame identities and collect:

$$
q_{\mathrm r}\vec u_{\mathrm r}=-i\,q_{\mathrm r}\,\tilde\Pi_{\mathrm{id},+}+i\,q_{\mathrm r}\,\tilde\Pi_{\mathrm{id},-},\qquad
q_{\mathrm r2}\vec u_{\mathrm r2}=q_{\mathrm r2}\,\vec\Pi_{\mathrm{nil},+}-q_{\mathrm r2}\,\vec\Pi_{\mathrm{nil},-},\qquad
q_{\mathrm r3}\vec u_{\mathrm r3}=-i\,q_{\mathrm r3}\,\vec\Pi_{\mathrm{nil},+}-i\,q_{\mathrm r3}\,\vec\Pi_{\mathrm{nil},-}.
$$

The diagonal coefficients come from the first line alone, the mixed ones from the other two. ∎

**Remark (no coordinate is the vector).** The four numbers are not the three components $q_{\mathrm r},q_{\mathrm r2},q_{\mathrm r3}$: the table stores one real number twice with opposite signs and one complex number twice with opposite real parts. The redundancy is the reality of the frame: three real numbers are stored in four complex slots constrained by two relations, §*The Reality Conditions*.

**Corollary (the diagonal part is the projection on the axis).** $Q_{\mathrm{id},+}\tilde\Pi_{\mathrm{id},+}+Q_{\mathrm{id},-}\tilde\Pi_{\mathrm{id},-}=-i\,q_{\mathrm r}\tilde\Pi_{\mathrm{id},+}+i\,q_{\mathrm r}\tilde\Pi_{\mathrm{id},-}=q_{\mathrm r}\vec u_{\mathrm r}$, and $Q_{\mathrm{nil},+}\vec\Pi_{\mathrm{nil},+}+Q_{\mathrm{nil},-}\vec\Pi_{\mathrm{nil},-}=q_{\mathrm r2}\vec u_{\mathrm r2}+q_{\mathrm r3}\vec u_{\mathrm r3}$. So the two pairs of corners carry the two orthogonal pieces of the vector, exactly.

## The Reality Conditions

**Proposition.** An element $X=Q_{\mathrm{id},+}\tilde\Pi_{\mathrm{id},+}+Q_{\mathrm{nil},+}\vec\Pi_{\mathrm{nil},+}+Q_{\mathrm{nil},-}\vec\Pi_{\mathrm{nil},-}+Q_{\mathrm{id},-}\tilde\Pi_{\mathrm{id},-}$ lies in the real vector part $\mathfrak{k}$ exactly when

$$
Q_{\mathrm{id},-}=\overline{Q_{\mathrm{id},+}},\qquad Q_{\mathrm{nil},-}=-\overline{Q_{\mathrm{nil},+}} .
$$

*Proof.* By the table, $\overline{Q_{\mathrm{id},+}}=i\,q_{\mathrm r}=Q_{\mathrm{id},-}$ and $-\overline{Q_{\mathrm{nil},+}}=-\overline{(q_{\mathrm r2}-i\,q_{\mathrm r3})}=-q_{\mathrm r2}-i\,q_{\mathrm r3}=Q_{\mathrm{nil},-}$ for real $q_{\mathrm r},q_{\mathrm r2},q_{\mathrm r3}$. Conversely, $Q_{\mathrm{id},-}=\overline{Q_{\mathrm{id},+}}$ with $Q_{\mathrm{id},+}=-i\,q_{\mathrm r}$ forces $q_{\mathrm r}$ real, and $Q_{\mathrm{nil},-}=-\overline{Q_{\mathrm{nil},+}}$ forces $q_{\mathrm r2}$ and $q_{\mathrm r3}$ real. ∎

**Remark (the two conditions are the two conjugations).** The first is the statement that the diagonal part is a real multiple of $\vec u_{\mathrm r}$; the second, with its minus sign, is the statement that the mixed part is a real combination of $\vec u_{\mathrm r2}$ and $\vec u_{\mathrm r3}$. The minus sign is not a choice: it is the same sign that makes the two nilpotents share their imaginary part and carry opposite real parts, and it is what the star does to a nilpotent.

**Corollary (the complexified carrier).** On $\mathbb{C}\mathfrak{k}$, with $q_{\mathrm r},q_{\mathrm r2},q_{\mathrm r3}$ complex, the identity $Q_{\mathrm{id},-}=-Q_{\mathrm{id},+}$ holds while neither reality condition does: $Q_{\mathrm{id},-}=\overline{Q_{\mathrm{id},+}}$ would force $q_{\mathrm r}$ real, and $Q_{\mathrm{nil},-}=-\overline{Q_{\mathrm{nil},+}}$ would force $q_{\mathrm r2}$ and $q_{\mathrm r3}$ real. The identity is tracelessness, $Q_{\mathrm{id},+}+Q_{\mathrm{id},-}=0$, not a coincidence of the frame. So the complexified carrier is the space of traceless tables, of complex dimension three, in which $Q_{\mathrm{nil},+}$ and $Q_{\mathrm{nil},-}$ are free; and the real carrier is the real form inside it cut out by the two conditions together, which is three real conditions, because on traceless tables the first collapses to "$Q_{\mathrm{id},+}$ purely imaginary".

## The One-Plus-Two Split

**Theorem.** $\mathfrak{k}\cap\mathbb{B}_{\varsigma\varsigma'}=\{0\}$ for each corner, and

$$
\mathfrak{k}\cap\bigl(\mathbb{B}_{\mathrm{id},+}\oplus\mathbb{B}_{\mathrm{id},-}\bigr)=\mathbb{R}\vec u_{\mathrm r},\qquad
\mathfrak{k}\cap\bigl(\mathbb{B}_{\mathrm{nil},+}\oplus\mathbb{B}_{\mathrm{nil},-}\bigr)=\mathbb{R}\vec u_{\mathrm r2}\oplus\mathbb{R}\vec u_{\mathrm r3},
$$

of real dimensions $1$ and $2$.

*Proof.* By the table with real $q_{\mathrm r},q_{\mathrm r2},q_{\mathrm r3}$: the two diagonal coordinates depend on $q_{\mathrm r}$ alone and the two mixed ones on $q_{\mathrm r2},q_{\mathrm r3}$ alone. For a single corner three of the four coordinates must vanish, which forces $q_{\mathrm r}=q_{\mathrm r2}=q_{\mathrm r3}=0$. ∎

**Remark (the contrast with the spin-half carrier).** The plane $\Sigma=\mathbb{C}\tilde\Pi_{\mathrm{id},+}$ is a line *inside* $\mathbb{B}_{\mathrm{id},+}$: its single idempotent is enough to name it, and the carrier is a corner line. The vector part meets no corner and needs both projectors at once. **This is the structural difference between the two carriers at the level of the decomposition, and it is not a difference of dimension:** a $2$-dimensional carrier sits inside one corner, a $3$-dimensional one is spread over the sums.

**Corollary (the split is by weight).** With the weights of *The Peirce Index as a Pair of Weights*, the diagonal summand carries the adjoint weight $0$ and the mixed summand the weights $\pm1$. The $1+2$ split of the carrier is therefore the weight split of §*The Two Readings of One Table* seen on a single element: the axis is the weight-$0$ direction of the triplet, and $\vec u_{\mathrm r2}\pm i\vec u_{\mathrm r3}$ are the weight $\pm1$ directions.

## Worked Examples in a Declared Frame

**The frame.** $\vec u_{\mathrm r}$ is a declared axis and $\vec u_{\mathrm r2},\vec u_{\mathrm r3}$ its oriented completion, so

$$
\tilde\Pi_{\mathrm{id},+}=\tfrac12(e_t+i\vec u_{\mathrm r}),\quad
\tilde\Pi_{\mathrm{id},-}=\tfrac12(e_t-i\vec u_{\mathrm r}),\quad
\vec\Pi_{\mathrm{nil},+}=\tfrac12(\vec u_{\mathrm r2}+i\vec u_{\mathrm r3}),\quad
\vec\Pi_{\mathrm{nil},-}=\tfrac12(-\vec u_{\mathrm r2}+i\vec u_{\mathrm r3}).
$$

**One realisation, for the matrices.** The displays below need concrete labels and nothing else, so they use the single dictionary $\vec u_{\mathrm r}\mapsto-i\sigma_3$, $\vec u_{\mathrm r2}\mapsto-i\sigma_1$, $\vec u_{\mathrm r3}\mapsto-i\sigma_2$. Any oriented orthonormal triple would serve as well, and the algebra singles out no direction of space: the frame is a choice of reading. In that dictionary the four units are

$$
\tilde\Pi_{\mathrm{id},+}\mapsto\begin{pmatrix}1&0\\0&0\end{pmatrix},\quad
\tilde\Pi_{\mathrm{id},-}\mapsto\begin{pmatrix}0&0\\0&1\end{pmatrix},\quad
\vec\Pi_{\mathrm{nil},+}\mapsto\begin{pmatrix}0&-i\\0&0\end{pmatrix},\quad
\vec\Pi_{\mathrm{nil},-}\mapsto\begin{pmatrix}0&0\\i&0\end{pmatrix},
$$

and the table of a vector is the matrix

$$
\mathsf M_2(\vec v)=\begin{pmatrix}-i\,q_{\mathrm r}&-i\,q_{\mathrm r2}-q_{\mathrm r3}\\ q_{\mathrm r3}-i\,q_{\mathrm r2}&i\,q_{\mathrm r}\end{pmatrix},
$$

whose two diagonal entries are the diagonal coordinates and whose two off-diagonal entries are the mixed ones.

**Example 1, along the axis.** $\vec v=2\vec u_{\mathrm r}$: the table is $(-2i,\,0,\,0,\,2i)$. Purely diagonal; the vector is $2\vec u_{\mathrm r}=-2i\tilde\Pi_{\mathrm{id},+}+2i\tilde\Pi_{\mathrm{id},-}$.

**Example 2, one transverse direction.** $\vec v=\vec u_{\mathrm r2}$: the table is $(0,\,1,\,-1,\,0)$. Purely mixed; $\vec u_{\mathrm r2}=\vec\Pi_{\mathrm{nil},+}-\vec\Pi_{\mathrm{nil},-}$.

**Example 3, the other transverse direction.** $\vec v=\vec u_{\mathrm r3}$: the table is $(0,\,-i,\,-i,\,0)$. Purely mixed, with equal coefficients; $\vec u_{\mathrm r3}=-i(\vec\Pi_{\mathrm{nil},+}+\vec\Pi_{\mathrm{nil},-})$. The difference between Examples 2 and 3 is the factor $-i$ on the conjugate, which is the quarter turn between the two directions of the transverse plane.

**Example 4, a generic vector.** $\vec v=\vec u_{\mathrm r}+2\vec u_{\mathrm r2}-3\vec u_{\mathrm r3}$, that is $q_{\mathrm r}=1$, $q_{\mathrm r2}=2$, $q_{\mathrm r3}=-3$: the table is $(-i,\,2+3i,\,-2+3i,\,i)$. The diagonal part is $\vec u_{\mathrm r}$ and the mixed part $2\vec u_{\mathrm r2}-3\vec u_{\mathrm r3}$.

**Example 5, the same vector at its own axis.** With $\vec u_{\mathrm r}=\vec n=\vec v/\lvert\vec v\rvert$ one has $q_{\mathrm r}=\lvert\vec v\rvert$ and $q_{\mathrm r2}=q_{\mathrm r3}=0$: the table is $(-i\lvert\vec v\rvert,\,0,\,0,\,i\lvert\vec v\rvert)$. **Every vector is diagonal at its own axis**, and by *The Own Axis of an Element of the Vector Part* that table is the eigenbasis.

**Example 6, a complex null direction.** $\vec w=i\vec u_{\mathrm r}+\vec u_{\mathrm r2}$, that is $q_{\mathrm r}=i$, $q_{\mathrm r2}=1$, $q_{\mathrm r3}=0$: the table is $(1,\,1,\,-1,\,-1)$ and $\vec w^{2}=0$, since $q_{\mathrm r}^{2}+q_{\mathrm r2}^{2}+q_{\mathrm r3}^{2}=0$. The table shows no vanishing coordinate; the nullity is a relation among the four and not the vanishing of one.

## The Null Cone

**Proposition.** For $\vec w\in\mathbb{C}\mathfrak{k}$ one has $Q_{\mathrm{id},-}=-Q_{\mathrm{id},+}$ and

$$
\vec w^{2}=\bigl(Q_{\mathrm{id},+}^{2}+Q_{\mathrm{nil},+}Q_{\mathrm{nil},-}\bigr)e_t .
$$

So $\vec w$ is null exactly when $Q_{\mathrm{id},+}^{2}+Q_{\mathrm{nil},+}Q_{\mathrm{nil},-}=0$.

*Proof.* By the table, $Q_{\mathrm{id},+}^{2}=-(q_{\mathrm r}^{2})$ and $Q_{\mathrm{nil},+}Q_{\mathrm{nil},-}=(q_{\mathrm r2}-i\,q_{\mathrm r3})(-q_{\mathrm r2}-i\,q_{\mathrm r3})=-(q_{\mathrm r2}^{2}+q_{\mathrm r3}^{2})$, so the bracket is $-(q_{\mathrm r}^{2}+q_{\mathrm r2}^{2}+q_{\mathrm r3}^{2})=-B^{2}$, and $\vec w^{2}=-B^{2}e_t$ is the defining relation of the vector part. ∎

**Corollary (the cone in the table).** The null cone is one complex equation on the three free coordinates, hence of complex dimension two. It contains the two nilpotent lines $\mathbb{C}\vec\Pi_{\mathrm{nil},\pm}$, whose tables are $(0,1,0,0)$ and $(0,0,1,0)$, and it meets the diagonal line only at the origin, since $q_{\mathrm r2}=q_{\mathrm r3}=0$ leaves $q_{\mathrm r}^{2}=0$. A general point of it carries all four coordinates, as Example 6 does.

**Remark (the real carrier is off the cone).** On the real form $q_{\mathrm r},q_{\mathrm r2},q_{\mathrm r3}\in\mathbb{R}$ the equation reads $q_{\mathrm r}^{2}+q_{\mathrm r2}^{2}+q_{\mathrm r3}^{2}=0$, whose only solution is the origin. So the real carrier is spectrally regular away from the origin (*The Spin-One Anti-Hermitian Subspace and Spectral Regularity*), and the cone is an artefact of the complexification of the carrier and not of the carrier.

## The Frame Freedom in the Coordinates

**The continuous part.** Replacing the completion by the rotated one, $\vec u_{\mathrm r2}'=\cos\theta\,\vec u_{\mathrm r2}+\sin\theta\,\vec u_{\mathrm r3}$ and $\vec u_{\mathrm r3}'=-\sin\theta\,\vec u_{\mathrm r2}+\cos\theta\,\vec u_{\mathrm r3}$, replaces the nilpotent by a phase,

$$
\vec\Pi_{\mathrm{nil},+}'=e^{-i\theta}\vec\Pi_{\mathrm{nil},+},\qquad
\vec\Pi_{\mathrm{nil},-}'=e^{+i\theta}\vec\Pi_{\mathrm{nil},-},
$$

so the coordinates of a fixed vector move by the inverse phase,

$$
Q_{\mathrm{nil},+}\mapsto e^{+i\theta}Q_{\mathrm{nil},+},\qquad Q_{\mathrm{nil},-}\mapsto e^{-i\theta}Q_{\mathrm{nil},-},
$$

and the two diagonal coordinates are unchanged. In terms of the frame components, $q_{\mathrm r2}-i\,q_{\mathrm r3}\mapsto e^{i\theta}(q_{\mathrm r2}-i\,q_{\mathrm r3})$ is the statement that the transverse pair is rotated: the phase is the frame's, not the vector's.

**The discrete part.** Reversing the completion, $\vec u_{\mathrm r2}\mapsto-\vec u_{\mathrm r2}$, exchanges the two nilpotents and hence exchanges the two mixed coordinates, $Q_{\mathrm{nil},+}\leftrightarrow Q_{\mathrm{nil},-}$, leaving the diagonal ones fixed. This is the orientation bit of *The Particular Spatial Direction*, §*The Completion and the Orientation Bit*, read on the table.

**What is invariant.** The four numbers are frame-dependent, and the invariants of the table are the ones that the weight grading sees: $Q_{\mathrm{id},+}^{2}+Q_{\mathrm{nil},+}Q_{\mathrm{nil},-}$ (the null equation), the modulus $\lvert\vec v\rvert^{2}=q_{\mathrm r}^{2}+q_{\mathrm r2}^{2}+q_{\mathrm r3}^{2}$ for the real form, and the two diagonal entries, which no frame freedom touches. **Everything else is the frame's, and a statement about a vector that quotes a single mixed coordinate is a statement about the frame.**

## Summary

The Peirce coordinates of an element of the vector part are $Q_{\mathrm{id},+}=-i\,q_{\mathrm r}$, $Q_{\mathrm{nil},+}=q_{\mathrm r2}-i\,q_{\mathrm r3}$, $Q_{\mathrm{nil},-}=-q_{\mathrm r2}-i\,q_{\mathrm r3}$, $Q_{\mathrm{id},-}=i\,q_{\mathrm r}$ in the frame of the axis, with the reality conditions $Q_{\mathrm{id},-}=\overline{Q_{\mathrm{id},+}}$ and $Q_{\mathrm{nil},-}=-\overline{Q_{\mathrm{nil},+}}$ characterising the real carrier inside the complexified one. The carrier splits across the sums of the corners as $1+2$: the axis in the two diagonal corners, the transverse plane in the two mixed ones, and no single corner contains a vector. The null cone is the single equation $Q_{\mathrm{id},+}^{2}+Q_{\mathrm{nil},+}Q_{\mathrm{nil},-}=0$ on the complexified carrier, empty away from the origin on the real one, and it contains the two nilpotent lines. The frame freedom acts as a phase on the mixed coordinates and as an exchange of them, and the invariants are the ones the weight grading sees.

## The Boxed Summary

| the point | in plain words |
|---|---|
| the table of a vector | One imaginary diagonal entry, one complex mixed entry and their conjugates with the signs forced by the star. |
| the reality conditions | $Q_{\mathrm{id},-}=\overline{Q_{\mathrm{id},+}}$ and $Q_{\mathrm{nil},-}=-\overline{Q_{\mathrm{nil},+}}$, two equations cutting the real carrier out of the complex one. |
| the split | $1$ along the axis in the two diagonal corners, $2$ in the transverse plane in the two mixed corners. |
| the single corner | Contains no vector. The spin-half plane, by contrast, is a corner line. |
| the null cone | One quadratic equation in the mixed coordinate; the two nilpotent lines lie in it; the real form meets it only at the origin. |
| the frame | A phase on each mixed coordinate and an exchange of the two; the diagonal entries are untouched. |

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\vec u_{\mathrm r},\vec u_{\mathrm r2},\vec u_{\mathrm r3}$ | the axis and an oriented orthonormal completion |
| $q_{\mathrm r},q_{\mathrm r2},q_{\mathrm r3}$ | the components of $\vec v$ in the frame |
| $\tilde\Pi_{\mathrm{id},\pm}$, $\vec\Pi_{\mathrm{nil},\pm}$ | the four Peirce units |
| $Q_{\varsigma\varsigma'}$ | the Peirce coordinates: $-i\,q_{\mathrm r}$, $q_{\mathrm r2}-i\,q_{\mathrm r3}$, $-q_{\mathrm r2}-i\,q_{\mathrm r3}$, $i\,q_{\mathrm r}$ |
| $\mathbb{B}_{\varsigma\varsigma'}$ | the corner; the left index is the projector on the left |
| $\mathfrak{k}$, $\mathbb{C}\mathfrak{k}$ | the real vector part and its complexification |
| $B^{2}$ | the square of the vector part, equal to $q_{\mathrm r}^{2}+q_{\mathrm r2}^{2}+q_{\mathrm r3}^{2}$ on the carrier |
| $\theta$ | the angle of the completion, the residual frame freedom |

## Further Reading

- [Peirce Decompositions of the Biquaternion Algebra](the-peirce-decomposition-of-the-biquaternion-algebra.html), for the corners and the product rule
- [The Peirce Basis of a Peirce Decomposition of the Biquaternion Algebra](the-peirce-basis-of-the-biquaternion-algebra.html), for the four units and the frame group
- [The Peirce Index as a Pair of Weights](the-peirce-index-as-a-pair-of-weights.html), for the weights of the four units and the two readings of the basis
- [The Particular Spatial Direction — From One Axis to the Oriented Orthonormal and Peirce Bases, and the Consequences](the-particular-spatial-direction-from-one-axis-to-the-oriented-orthonormal-and-peirce-bases-and-the-consequences.html), for the orientation bit and the completion
- [The Spin-One Anti-Hermitian Subspace and Spectral Regularity](the-spin-one-anti-hermitian-subspace-and-spectral-regularity.html), for the spectrum of a vector and the regularity of the real carrier
- [The Eigenbasis of a Spectrally Regular Biquaternion](the-eigenbasis-of-a-spectrally-regular-biquaternion.html), for the root and the eigenbasis that the table becomes at the own axis
- [The Own Axis of an Element of the Vector Part](the-own-axis-of-an-element-of-the-vector-part.html), for the table at $\vec n$ and the polar word
