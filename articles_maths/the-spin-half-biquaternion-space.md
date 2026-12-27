# __Introduction to the Spin-Half Biquaternion Space__

## Introduction

The carrier of spin $\tfrac12$ is a plane, of real dimension $2$, and its closure is not one subspace but a family. This article introduces that family: the plane, the two minimal left ideals that contain it, and the algebra that is their sum.

The family is infinite, and this is the point of the article. There is a plane for every unit real axis, two minimal left ideals for every axis, and one splitting for every axis up to a sign, so the algebra carries infinitely many spaces of each kind. Nothing singles one of them out. The situation is the one known from the Peirce basis: a basis is a choice, and the algebra has as many bases as it has axes.

**A second construction, in one section.** The same three spaces are built from the oriented orthonormal frame, with no idempotent in the construction, and the two constructions are related by a constant matrix of determinant $-4i$. That is §*The Closure Built from the Frame*, and it is isolated from the rest of the article: the sections either side use the idempotent only.

**Where the label comes from.** The label $\tfrac12$ is the label of the slot that the Clebsch–Gordan series squares: $\mathbb{B}\cong S\otimes S^{*}$ with $S=V_{1/2}$, and $V_{1/2}\otimes V_{1/2}=V_1\oplus V_0$. The slot is a factor and not a summand, so it is not the image of a projector of the algebra. It is realized by a minimal left ideal, and a minimal left ideal needs an idempotent and an axis. That is why this carrier is a family where the two integer carriers are single subspaces: the axis is the price of realizing a factor inside the algebra, and no projector can pay it.

**The question in one line.** Which real subspaces of $\mathbb{B}$ of dimension $2$, $4$ and $8$ carry the action with weights $\pm\tfrac12$.

**The answer in one line.** The plane $\Sigma(\vec u_{\mathrm r})=\mathbb{C}\tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r})$, the minimal left ideals $S_+(\vec u_{\mathrm r})=\mathbb{B}\tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r}),\quad S_-(\vec u_{\mathrm r})=\mathbb{B}\tilde\Pi_{\mathrm{id},--}(\vec u_{\mathrm r})$, and their sum, the algebra itself.

Nothing below is a statement of physics. The elements are written $X,Y$; the units are $e_t,\vec e_x,\vec e_y,\vec e_z$ with $e_t$ the identity and $\vec e_k^{2}=-e_t$; $*$ is the Hermitian conjugation and ${}^{\natural}$ the natural conjugation; $G=\mathrm{U}(2)$ is the group of unitary elements; and $\vec u_{\mathrm r}$ is a unit real axis, with $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$ an oriented orthonormal pair completing it.

**The particular-direction reading.** The chain that begins at one declared direction and ends at the objects of this article — the axis, the ordered completion, the oriented orthonormal basis and the Peirce basis — is stated once in *The Particular Spatial Direction — From One Axis to the Oriented Orthonormal and Peirce Bases, and the Consequences* ([link](the-particular-spatial-direction-from-one-axis-to-the-oriented-orthonormal-and-peirce-bases-and-the-consequences.html)). This article defines its object for its own sake and needs no declared direction; the reader who wants the chain reads it there.

## The Plane

**The idempotent.** For a unit real axis,

$$
\tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r})=\tfrac12\bigl(e_t+i\vec u_{\mathrm r}\bigr),
\qquad
\tilde\Pi_{\mathrm{id},++}^2=\tilde\Pi_{\mathrm{id},++} .
$$

The element is idempotent because $\vec u_{\mathrm r}^2=-e_t$: the square is $\tfrac14(e_t+2i\vec u_{\mathrm r}-\vec u_{\mathrm r}^2)=\tfrac14(2e_t+2i\vec u_{\mathrm r})=\tilde\Pi_{\mathrm{id},++}$. The verification is one line and needs no array.

**The plane.** The carrier is the complex line spanned by the idempotent, read as a real plane:

$$
\Sigma(\vec u_{\mathrm r})=\mathbb{C}\tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r})=\mathbb{R}\bigl\{\tilde\Pi_{\mathrm{id},++},\ i\tilde\Pi_{\mathrm{id},++}\bigr\},
$$

of real dimension $2$ and complex dimension $1$.

**The action.** Left multiplication. To an element $X$ of the algebra attach the operator $\varrho_{\mathrm{def}}(X)=L_X$, with $L_X(Y)=XY$. The action is one-sided, and this is what separates the carrier from the other two: the line and the vector part are acted on by a two-sided map, and the plane by a one-sided one.

**The half angle.** The key identity is

$$
\vec u_{\mathrm r}\tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r})=\tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r})\vec u_{\mathrm r}=-i\tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r}),
$$

which follows in one line from the definition, since $\vec u_{\mathrm r}\tilde\Pi_{\mathrm{id},++}=\tfrac12(\vec u_{\mathrm r}+i\vec u_{\mathrm r}^2)=\tfrac12(\vec u_{\mathrm r}-ie_t)=-i\tilde\Pi_{\mathrm{id},++}$. Then for a rotor of angle $\theta$ about the same axis,

$$
\tilde u_{\mathrm r}\tilde\Pi_{\mathrm{id},++}=\bigl(\cos\tfrac{\theta}{2}-i\sin\tfrac{\theta}{2}\bigr)\tilde\Pi_{\mathrm{id},++}=e^{-i\theta/2}\,\tilde\Pi_{\mathrm{id},++} .
$$

The rotor multiplies the plane by the phase $e^{-i\theta/2}$. The half angle is a consequence of the identity, not an insertion.

**The weights.** The generator along the axis is $A(\vec u_{\mathrm r})=\tfrac12\vec u_{\mathrm r}$, and by the identity above it acts on the plane as the complex scalar $-\tfrac i2$. On the two real dimensions the eigenvalues are the scalar and its conjugate, so the spectrum is

$$
\{+\tfrac12,-\tfrac12\},
$$

and the spin is the largest weight, $s=\tfrac12$. The identity reads $2s+1=2=\dim_\mathbb{R}\Sigma$.

**The full turn.** At $\theta=2\pi$ the phase is $e^{-i\pi}=-1$, so the operator of a full turn is $-\mathrm{id}$ on the plane. The sign is $(-1)^{2s}=-1$, and here it is visible as a half turn of a real plane: a full rotation of space turns the plane by half a turn.

## The Plane Is Not a Carrier for the Whole Group

**The failure.** The plane is invariant under the rotations about its own axis and under no others. Left multiplication by the transverse axis sends $\tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r})$ out of the plane:

$$
\vec u_{\mathrm r1}\tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r})\notin\Sigma(\vec u_{\mathrm r}).
$$

The product has a component along $\vec u_{\mathrm r2}\tilde\Pi_{\mathrm{id},++}$, and that component is not a complex multiple of the idempotent.

**What this means.** Read strictly, the plane is a carrier for the circle of rotations about its axis, and not for the group. The defect is repaired by the closure, and the repair is the content of the next two sections. This is the one place among the three carriers where the carrier and the group do not match, and it is why the spin-half case has two closures while the other two have one.

## The First Closure: The Minimal Left Ideals

**The step.** The smallest real subspace containing the plane and invariant under the whole group is

$$
S_+(\vec u_{\mathrm r})=\mathbb{B}\tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r})
=\mathbb{C}\bigl\{\tilde\Pi_{\mathrm{id},++},\ \vec u_{\mathrm r1}\tilde\Pi_{\mathrm{id},++}\bigr\},
$$

of real dimension $4$ and complex dimension $2$. The plane is one complex line of the ideal; the transverse direction gives the second, and the two together are the ideal.

**What the step adds.** The step does not add the complex structure: the plane is a complex line already, and multiplication by $i$ acts inside it. The step adds the transverse direction, which is two real dimensions. The statement is worth the care, because the natural guess is the wrong one.

**The minimality.** $S_+$ is a minimal left ideal: no nonzero left subspace of it is invariant under left multiplication by the whole algebra. The dimension $4$ over $\mathbb{R}$ and $2$ over $\mathbb{C}$ is the smallest that supports the action, and the plane sits inside it as one of its two complex lines.

**The second ideal.** The complementary idempotent

$$
\tilde\Pi_{\mathrm{id},--}(\vec u_{\mathrm r})=\tfrac12\bigl(e_t-i\vec u_{\mathrm r}\bigr)=e_t-\tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r})
$$

gives a second left ideal $S_-(\vec u_{\mathrm r})=\mathbb{B}\tilde\Pi_{\mathrm{id},--}(\vec u_{\mathrm r})$, also of real dimension $4$. The two idempotents satisfy $\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}=0$, so the sum is direct:

$$
S_+(\vec u_{\mathrm r})\cap S_-(\vec u_{\mathrm r})=\{0\},
\qquad
\mathbb{B}=S_+(\vec u_{\mathrm r})\oplus S_-(\vec u_{\mathrm r}).
$$

Both spaces carry the same weights, $\pm\tfrac12$, and the same spin.

## The Second Closure: The Whole Algebra

**The space.** The sum of the two ideals is the whole algebra. The algebra read this way — together with the pair of idempotents and the two ideals they cut out — is **the spin-half biquaternion space**: the algebra with a splitting, and a Peirce basis is what writes the splitting down.

**The two closures are two steps.** The first step goes from the plane, of real dimension $2$, to an ideal, of real dimension $4$, and it adds the transverse direction. The second goes from the ideal to the whole algebra, of real dimension $8$, and it adds the second idempotent. The two steps are different in kind and the article keeps them apart: the first repairs an invariance, the second completes a pair.

**Why one space is a family.** There is one such splitting per Peirce basis, and one Peirce basis per unit real axis. Two axes that differ by a sign give the same unordered pair, since

$$
\tilde\Pi_{\mathrm{id},++}\bigl(-\vec u_{\mathrm r}\bigr)=\tilde\Pi_{\mathrm{id},--}\bigl(\vec u_{\mathrm r}\bigr),
$$

so the family is indexed by the real projective plane and it is infinite.

**As sets they coincide.** Each member is $\mathbb{B}$, so as sets the family has one member, and the singular in the title is the honest count of sets. What varies is the splitting: the pairs of ideals differ from axis to axis, since each contains its own idempotent. A splitting is not a proper subspace of the algebra; it is the algebra together with a decomposition. The ideals, by contrast, are proper subspaces, and they genuinely differ from axis to axis.

**The corners.** Inside the algebra read at an axis the four Peirce corners $\tilde\Pi_{\mathrm{id},\epsilon}\mathbb{B}\tilde\Pi_{\mathrm{id},\delta}$, with $\epsilon,\delta\in\{+,-\}$, have real dimension $2$ each, and the two ideals are their grouping two by two. The corner count and the ideal count therefore agree in number and not in kind: four corners of dimension $2$, two ideals of dimension $4$.

## The Closure Built from the Frame

**Why a second construction.** The two closures above start from the idempotent: the plane is the complex line through $\tilde\Pi_{\mathrm{id},++}$, and the two minimal left ideals are the ones it cuts out. The same three spaces are built from the oriented orthonormal frame alone, with no idempotent in the construction: the frame supplies one Hermitian axis element, and the three spaces are its eigenspaces under left and right multiplication. This section gives that construction, the matrix between the two coordinate systems, and the reason the corpus writes physics in the frame. It is isolated on purpose: nothing before or after it uses the orthonormal frame as a basis.

**The frame.** Let $\vec u_{\mathrm r}$ be the axis and let $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$ be the right-handed pair completing it, $\vec u_{\mathrm r}\times\vec u_{\mathrm r1}=\vec u_{\mathrm r2}$. The maths corpus numbers the frame from the axis, so the same pair is written $\vec u_{\mathrm r2},\vec u_{\mathrm r3}$ there, with $\vec u_{\mathrm r1}:=\vec u_{\mathrm r}$; the passage is $\vec u_{\mathrm r1}^{\mathrm{phys}}=\vec u_{\mathrm r2}$ and $\vec u_{\mathrm r2}^{\mathrm{phys}}=\vec u_{\mathrm r3}$ (*The Peirce Basis of a Peirce Decomposition of the Biquaternion Algebra*, §*The Basis at an Axis*). The four elements

$$
e_t,\qquad i\vec u_{\mathrm r},\qquad i\vec u_{\mathrm r1},\qquad i\vec u_{\mathrm r2}
$$

are Hermitian involutions, the last three pairwise anticommuting, and they are a complex basis of $\mathbb{B}$ of determinant $-i$.

**Two commuting involutions.** Put $Z=i\vec u_{\mathrm r}$, so that $Z^{2}=e_t$. Then $L_Z$ and $R_Z$ are involutions of $\mathbb{B}$ and they commute, so $\mathbb{B}$ is their direct sum of four joint eigenspaces. The three spaces of this article are read off at once:

$$
\Sigma(\vec u_{\mathrm r})=\ker(L_Z-1)\cap\ker(R_Z-1),\qquad
S_+=\ker(R_Z-1),\qquad
S_-=\ker(R_Z+1),\qquad
\mathbb{B}=S_+\oplus S_- .
$$

**The plane.** $\ker(L_Z-1)\cap\ker(R_Z-1)=\mathbb{C}\tilde\Pi_{\mathrm{id},++}$, of real dimension $2$.

*Proof.* $L_ZX=X$ is $(Z-e_t)X=0$, and $Z-e_t=-2\tilde\Pi_{\mathrm{id},--}$, so the condition is $\tilde\Pi_{\mathrm{id},--}X=0$, that is $X=\tilde\Pi_{\mathrm{id},++}X$: the kernel is the right ideal $\tilde\Pi_{\mathrm{id},++}\mathbb{B}$, of real dimension $4$. The same computation on the right gives $\ker(R_Z-1)=\mathbb{B}\tilde\Pi_{\mathrm{id},++}$, the left ideal $S_+$, also of real dimension $4$. Both conditions together give $\tilde\Pi_{\mathrm{id},++}\mathbb{B}\tilde\Pi_{\mathrm{id},++}=\mathbb{C}\tilde\Pi_{\mathrm{id},++}$, of real dimension $2$.

**The two ideals and the whole algebra.** $\ker(R_Z-1)=\mathbb{B}\tilde\Pi_{\mathrm{id},++}=S_+$ and $\ker(R_Z+1)=\mathbb{B}\tilde\Pi_{\mathrm{id},--}=S_-$, each of real dimension $4$; the two are orthogonal because $\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}=0$, so their sum is direct and is $\mathbb{B}$. The algebra is therefore the $\pm1$ splitting of one involution, and the two ideals are its halves.

**The corners as joint eigenspaces.** With $\epsilon$ the sign of $L_Z$ and $\delta$ the sign of $R_Z$,

| | $R_Z=+1$ | $R_Z=-1$ |
|---|---|---|
| $L_Z=+1$ | $\mathbb{B}_{++}=\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ | $\mathbb{B}_{+-}$ |
| $L_Z=-1$ | $\mathbb{B}_{-+}$ | $\mathbb{B}_{--}=\mathbb{C}\tilde\Pi_{\mathrm{id},--}$ |

each of real dimension $2$. The Peirce indices are exactly the two signs, and the plane is the corner of the double $+1$.

**The two closures read in the frame.** The plane is fixed by two conditions, the left ideal by one, the algebra by none: the first closure drops $\ker(L_Z-1)$, and the second drops the sign of $R_Z$ as well. In Peirce language the passage is from a corner to an ideal to the algebra; in frame language it is from two commuting involutions to one to none.

**The base change.** In the orders $(\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+},\tilde\Pi_{\mathrm{id},--})$ and $(e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2})$ the passage is

$$
\begin{pmatrix}e_t\\ i\vec u_{\mathrm r}\\ i\vec u_{\mathrm r1}\\ i\vec u_{\mathrm r2}\end{pmatrix}
=\begin{pmatrix}1&0&0&1\\ 1&0&0&-1\\ 0&i&-i&0\\ 0&1&1&0\end{pmatrix}
\begin{pmatrix}\tilde\Pi_{\mathrm{id},++}\\ \vec\Pi_{\mathrm{nil},+-}\\ \vec\Pi_{\mathrm{nil},-+}\\ \tilde\Pi_{\mathrm{id},--}\end{pmatrix},
\qquad \det=-4i,
$$

with the inverse

$$
\tilde\Pi_{\mathrm{id},++}=\tfrac12\bigl(e_t+ i\vec u_{\mathrm r}\bigr),\qquad
\vec\Pi_{\mathrm{nil},+-}=\tfrac12\bigl(\vec u_{\mathrm r1}+i\vec u_{\mathrm r2}\bigr),\qquad
\vec\Pi_{\mathrm{nil},-+}=\tfrac12\bigl(-\vec u_{\mathrm r1}+i\vec u_{\mathrm r2}\bigr).
,\qquad 
\tilde\Pi_{\mathrm{id},--}=\tfrac12\bigl(e_t- i\vec u_{\mathrm r}\bigr),\qquad
\vec\Pi_{\mathrm{nil},+-}=\tfrac12\bigl(\vec u_{\mathrm r1}+i\vec u_{\mathrm r2}\bigr),\qquad
\vec\Pi_{\mathrm{nil},-+}=\tfrac12\bigl(-\vec u_{\mathrm r1}+i\vec u_{\mathrm r2}\bigr).
$$

The two nilpotents are the combinations $\tfrac12(\pm\vec u_{\mathrm r1}+i\vec u_{\mathrm r2})$, that is the same formula written with the Hermitian units, since $i\,(i\vec u_{\mathrm r1})=-\vec u_{\mathrm r1}$.

**The correspondence, in one table.**

| frame object | Peirce object | real dimension |
|---|---|---|
| $i\vec u_{\mathrm r}$ | $\tilde\Pi_{\mathrm{id},++}-\tilde\Pi_{\mathrm{id},--}$ | — |
| $e_t$ | $\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}$ | — |
| $i\vec u_{\mathrm r1}$ | $i(\vec\Pi_{\mathrm{nil},+-}-\vec\Pi_{\mathrm{nil},-+})$ | — |
| $i\vec u_{\mathrm r2}$ | $\vec\Pi_{\mathrm{nil},+-}+\vec\Pi_{\mathrm{nil},-+}$ | — |
| $\Sigma=\{X:L_ZX=R_ZX=X\}$ | $\mathbb{C}\tilde\Pi_{\mathrm{id},++}=\mathbb{B}_{++}$ | 2 |
| $S_+=\{R_Z=1\}$ | $\mathbb{B}\tilde\Pi_{\mathrm{id},++}$ | 4 |
| $S_-=\{R_Z=-1\}$ | $\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ | 4 |
| $\mathbb{B}=S_+\oplus S_-$ | the algebra as the sum of its two halves | 8 |
| joint eigenspaces of $(L_Z,R_Z)$ | the four corners $\mathbb{B}_{\epsilon\delta}$ | 2 each |

**The same construction, and the corpus's preference.** Nothing above is an analogy. The space is $\mathbb{B}$ split as $S_+\oplus S_-$, and that split is the $\pm1$ eigendecomposition of $R_Z$; the Peirce corners are the joint eigenspaces of $L_Z$ and $R_Z$; the idempotents are the halvings $\tfrac12(e_t\pm i\vec u_{\mathrm r})$. The split and the Peirce basis therefore name one construction in two coordinate systems, and the matrix above is the whole difference between them.

**Which one is preferred.** The corpus writes the spin-half analysis and the Dirac equation in the frame, not in the Peirce basis, for three reasons. The frame is orthonormal for both scalar forms and Hermitian element by element, so its four coordinates are components along observables; the mass is central, hence a multiple of the identity and diagonal in every frame, so no off-diagonal term has to be read. The frame is the same triple the Dirac action is built from: its two transverse directions are exactly the elements the two terms multiply by, so the field and the operator are written in one frame. And the frame is fixed by the data of the problem, one axis and one bit of handedness, while the Peirce reading is that same data re-expressed through a halving. The Peirce basis keeps its place: it is the coordinate system in which the two values are addresses and the corners are visible.

## What the Family Teaches

**The infinity is not an accident.** The two other carriers also depend on the axis, but their closures do not: the centre and the anti-Hermitian space are the same space at every axis. Only the spin-half closure moves, because only it is built from an idempotent, and an idempotent is a choice.

**There is no canonical member.** Nothing in the algebra singles out an axis, so nothing singles out a plane, an ideal, or a splitting. A statement about one of them is a statement about all of them, and the article writes the axis as a parameter for that reason.

**The count of spaces exceeds the count of carriers.** The algebra has three carriers and infinitely many ideals, because a carrier is a module and a module can be realised in many subspaces. The realisation is not part of the carrier.

**The limits.** This article treats the plane, its two ideals and their sum. It does not treat products of ideals, it does not treat the action of the general invertible elements, and it does not prove that the two ideals are the only minimal left ideals up to the choice of axis.

## Summary

The spin-half carrier is the plane $\Sigma(\vec u_{\mathrm r})=\mathbb{C}\tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r})$, of real dimension $2$, with weights $\pm\tfrac12$, spin $\tfrac12$, and a full turn acting as $-1$. The plane is invariant only under the rotations about its own axis. Its first closure is the minimal left ideal $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++}$, of real dimension $4$, and the second is the algebra itself, $\mathbb{B}=S_+\oplus S_-$, of real dimension $8$. The same three spaces are built from the oriented orthonormal frame, where they are the joint and single eigenspaces of two commuting involutions, $L_Z$ and $R_Z$ with $Z=i\vec u_{\mathrm r}$; that construction and the matrix to this one are §*The Closure Built from the Frame*. Both closures depend on the axis, so the family is infinite and indexed by the real projective plane. As sets the splittings coincide; as decompositions they differ.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}$ | the biquaternion algebra, real, of dimension $8$ |
| $\vec u_{\mathrm r}$ | a unit real axis, the parameter of the family |
| $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$ (physics), $\vec u_{\mathrm r2},\vec u_{\mathrm r3}$ (maths, with $\vec u_{\mathrm r1}:=\vec u_{\mathrm r}$) | an oriented orthonormal pair completing the axis, in the two numberings, related by $\vec u_{\mathrm r1}^{\mathrm{phys}}=\vec u_{\mathrm r2}$, $\vec u_{\mathrm r2}^{\mathrm{phys}}=\vec u_{\mathrm r3}$ |
| $\theta$ | the rotation angle, twice the rotor angle |
| $\tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r})=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}(\vec u_{\mathrm r})=\tfrac12(e_t- i\vec u_{\mathrm r})$ | the two idempotents of the axis, a Peirce basis |
| $\Sigma(\vec u_{\mathrm r})=\mathbb{C}\tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r})$ | the plane, the carrier, $\dim_\mathbb{R}=2$ |
| $L_Z$, $R_Z$ | left and right multiplication by $Z=i\vec u_{\mathrm r}$, commuting involutions in §*The Closure Built from the Frame* |
| $S_+(\vec u_{\mathrm r})=\mathbb{B}\tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r}),\quad S_-(\vec u_{\mathrm r})=\mathbb{B}\tilde\Pi_{\mathrm{id},--}(\vec u_{\mathrm r})$ | the minimal left ideals, $\dim_\mathbb{R}=4$ |
| $S_+\oplus S_-=\mathbb{B}$ | the algebra with a splitting, $\dim_\mathbb{R}=8$ |
| $L_X$, $R_X$ | left and right multiplication by $X$ |
| $\varrho$ | the representation of the action on the carrier |
| ${}^{\natural}$ | the natural conjugation, exchanging the two idempotents |

## Further Reading

- [The Clebsch–Gordan Decomposition of the Biquaternion Algebra](the-clebsch-gordan-decomposition-of-the-biquaternion-algebra.html), for the series $\mathbb{B}\cong V_1\oplus V_0$, the two projectors and the label of the slot
- [The Spin-Half Biquaternion Space and the N-Regular Split](the-spin-half-biquaternion-space-and-the-n-regular-split.html), for the nullity of the plane and of the ideals, and the pairing of the two halves
- [The Spin-Half Biquaternion Space and the Radial Split](the-spin-half-biquaternion-space-and-the-radial-split.html), for the spectrum $\{0,\lambda\}$ of the plane and the degenerate plane inside an ideal
- [From the Spin to the Carriers and the Closures](the-carriers-the-representation-the-spin-and-the-closure.html), for the three carriers, the spin table and the four closures
- [The Minimal Left Ideals of the Biquaternion Algebra](the-minimal-left-ideals-of-the-biquaternion-algebra.html), for the idempotents, the minimality and the splitting of the algebra
- [The Peirce Basis of the Biquaternion Algebra](the-peirce-basis-of-the-biquaternion-algebra.html), for the basis that parametrises the family
- [Peirce Decompositions of the Biquaternion Algebra](the-peirce-decomposition-of-the-biquaternion-algebra.html), for the four corners and their dimensions
- [The One-Sided Action and the Spin Representation](the-one-sided-action-and-the-spin-representation.html), for the left multiplication as a representation
