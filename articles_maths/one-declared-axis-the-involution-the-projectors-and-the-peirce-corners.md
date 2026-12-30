# __One Declared Axis: The Involution, the Projectors and the Peirce Corners__

## Introduction

One direction, declared once in $\mathbb{B}$, is enough to cut the algebra into four lines. This article states the datum, forms the involution it fixes, proves the two projectors, and proves the two-sided Peirce decomposition at that pair with its multiplication table, its two minimal left ideals and its $2+2$ split. Everything here is bought by the axis alone; the two named nilpotents are not, and the article says exactly where that border runs.

**Question.** What does one declared axis give, and what does it not give?

**Answer.** It gives the involution $S=i\vec u_{\mathrm r}$, the two projectors $\tilde\Pi_{\mathrm{id},\pm\pm}=\tfrac12(e_t\pm S)$, the four Peirce corners (each a complex line), the multiplication table of the corners, and the two minimal left ideals with their $2+2$ split. It does not give a named element of either mixed corner: the corners are canonical sets, their non-zero elements cost a choice.

**Conventions.** $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ with $\vec e_k^{2}=-e_t$, $\vec e_x\vec e_y=\vec e_z$ cyclically, $i$ central, ${}^{*}=\overline{{}^{\natural}}$ and $\tau=2\,\mathrm{Sc}$, as fixed in [The Biquaternion Algebra and Its Involution](the-biquaternion-algebra-and-its-involution-conventions-for-the-reduced-theory.html). For two vectors $\vec a,\vec b\in\mathbb{C}^{3}$ the products are
$$
\vec a\vec b=-\vec a\cdot\vec b+\vec a\times\vec b,\qquad \vec b\vec a=-\vec a\cdot\vec b-\vec a\times\vec b,
$$
with the complex bilinear dot and cross products; hence $\vec a\vec b-\vec b\vec a=2\,\vec a\times\vec b$.

## The Datum and the Involution

**Definition.** A **declared axis** is a real unit pure element
$$
\vec u_{\mathrm r}\in\mathbb{B},\qquad \vec u_{\mathrm r}^{\natural}=-\vec u_{\mathrm r},\qquad \vec u_{\mathrm r}\cdot\vec u_{\mathrm r}=1,\qquad \vec u_{\mathrm r}^{2}=-e_t .
$$
The algebra selects none: the set of declared axes is the unit sphere modulo $\vec u_{\mathrm r}\mapsto-\vec u_{\mathrm r}$, that is, the projective plane. The minus sign changes neither the involution below nor the pair of projectors, which is why the axis is a line and not an oriented vector.

**Definition.** The **involution of the axis** is
$$
S:=i\vec u_{\mathrm r}.
$$

**Theorem (the involution).** $S$ is Hermitian and involutive:
$$
S^{*}=S,\qquad S^{2}=e_t .
$$
*Proof.* $S^{*}=\overline{(i\vec u_{\mathrm r})^{\natural}}=\overline{-i\vec u_{\mathrm r}}=i\vec u_{\mathrm r}=S$, since the bar conjugates $i$ and $\vec u_{\mathrm r}$ is real. The square is $S^{2}=i^{2}\vec u_{\mathrm r}^{2}=(-1)(-1)e_t=e_t$.

The involution is the axis seen by the star: a real axis, sent to the central $i$, becomes a Hermitian element of square $+e_t$, and a Hermitian element of square $+e_t$ is exactly a spectral involution.

## The Two Projectors

**Definition.** Put
$$
\tilde\Pi_{\mathrm{id},++}=\tfrac12\bigl(e_t+S\bigr)=\tfrac12\bigl(e_t+i\vec u_{\mathrm r}\bigr),\qquad
\tilde\Pi_{\mathrm{id},--}=\tfrac12\bigl(e_t-S\bigr)=\tfrac12\bigl(e_t-i\vec u_{\mathrm r}\bigr).
$$

**Theorem (the projector pair).** $\tilde\Pi_{\mathrm{id},++}$ and $\tilde\Pi_{\mathrm{id},--}$ are Hermitian, idempotent, orthogonal and complete, each has rank one, and
$$
S\tilde\Pi_{\mathrm{id},++}=+\tilde\Pi_{\mathrm{id},++},\qquad
S\tilde\Pi_{\mathrm{id},--}=-\tilde\Pi_{\mathrm{id},--},\qquad
\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t .
$$
*Proof.* Hermitian: $S^{*}=S$. Idempotent: $\tfrac14(e_t\pm 2S+S^{2})=\tfrac12(e_t\pm S)$. Orthogonal: $\tfrac14(e_t-S^{2})=0$. Complete: the sum is $e_t$. The eigenvalue statements are the same computation multiplied by $S$. Rank one: the spectrum of $\tilde\Pi_{\mathrm{id},++}$ is $\{1,0\}$ because $\tilde\Pi_{\mathrm{id},++}^{2}=\tilde\Pi_{\mathrm{id},++}$ and $\tau(\tilde\Pi_{\mathrm{id},++})=1$, and a Hermitian element of trace one with square itself has that spectrum.

**What the pair carries.** The pair generates the commutative subalgebra
$$
\mathbb{A}_{\vec u_{\mathrm r}}:=\mathbb{C}e_t\oplus\mathbb{C}S=\mathbb{C}\tilde\Pi_{\mathrm{id},++}\oplus\mathbb{C}\tilde\Pi_{\mathrm{id},--},
$$
of complex dimension two. This is the declared context of the section; it is characterised in [The Centraliser of a Hermitian Root](the-centraliser-of-a-hermitian-root-the-copy-of-the-reduced-algebra.html) as the centraliser of $S$, and it is isomorphic to the reduced biquaternion algebra of [The Reduced Biquaternion Algebra](the-reduced-biquaternion-algebra-a-commutative-two-dimensional-layer.html).

## The Four Corners

**Definition.** The **Peirce corners** at the pair are
$$
A_{\varsigma\varsigma'}:=\tilde\Pi_{\mathrm{id},\varsigma\varsigma}\,\mathbb{B}\,\tilde\Pi_{\mathrm{id},\varsigma'\varsigma'},\qquad \varsigma,\varsigma'\in\{+,-\}.
$$

**Theorem (the two-sided Peirce decomposition).** Every $X\in\mathbb{B}$ has a unique expansion
$$
X=\sum_{\varsigma,\varsigma'}X_{\varsigma\varsigma'},\qquad X_{\varsigma\varsigma'}:=\tilde\Pi_{\mathrm{id},\varsigma\varsigma}X\tilde\Pi_{\mathrm{id},\varsigma'\varsigma'}\in A_{\varsigma\varsigma'},
$$
and $X\in A_{\varsigma\varsigma'}$ exactly when $SX=\varsigma X$ and $XS=\varsigma'X$.
*Proof.* Insert $e_t=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}$ on both sides of $X$ and expand; the four terms are the corners by definition, so the expansion exists, and uniqueness is the uniqueness of the same expansion. If $X=\tilde\Pi_\varsigma X\tilde\Pi_{\varsigma'}$ then $SX=\varsigma X$ and $XS=\varsigma'X$ because $S\tilde\Pi_{\mathrm{id},\varsigma\varsigma}=\varsigma\tilde\Pi_{\mathrm{id},\varsigma\varsigma}$. Conversely the conditions $SX=\varsigma X$ and $XS=\varsigma'X$ multiply by $\tilde\Pi_{\mathrm{id},\varsigma\varsigma}$ to give the projection identity.

**Theorem (the diagonal corners are the lines of the idempotents).** $A_{++}=\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ and $A_{--}=\mathbb{C}\tilde\Pi_{\mathrm{id},--}$.
*Proof.* Let $X=X_te_t+\vec X$. By the vector products,
$$
SX-XS=i(\vec u_{\mathrm r}\vec X-\vec X\vec u_{\mathrm r})=2i\,\vec u_{\mathrm r}\times\vec X,
$$
which vanishes exactly when $\vec X$ is a complex multiple of $\vec u_{\mathrm r}$. Hence the centraliser $C(S)=\{X:SX=XS\}$ is $\mathbb{C}e_t\oplus\mathbb{C}\vec u_{\mathrm r}=\mathbb{C}\tilde\Pi_{\mathrm{id},++}\oplus\mathbb{C}\tilde\Pi_{\mathrm{id},--}$. On the other hand $SX=XS$ is the pair of conditions $\varsigma=\varsigma'$ read in the eigenvalue statement, so $C(S)=A_{++}\oplus A_{--}$. The two idempotents are non-zero elements of the two summands, so each summand is a line and the two are as displayed.

**Theorem (the mixed corners are lines of nilpotents).** Each of $A_{+-}$, $A_{-+}$ is a complex line, and every element of either is nilpotent.
*Proof.* If $N\in A_{\varsigma\varsigma'}$ with $\varsigma\neq\varsigma'$, then
$$
N^{2}=\tilde\Pi_{\mathrm{id},\varsigma\varsigma}N\tilde\Pi_{\mathrm{id},\varsigma'\varsigma'}N\tilde\Pi_{\mathrm{id},\varsigma\varsigma}
=\tilde\Pi_{\mathrm{id},\varsigma\varsigma}N\cdot 0\cdot N\tilde\Pi_{\mathrm{id},\varsigma\varsigma}=0,
$$
the middle factor being $\tilde\Pi_{\mathrm{id},\varsigma'\varsigma'}\tilde\Pi_{\mathrm{id},\varsigma\varsigma}=0$. The four corners sum to the four-dimensional $\mathbb{B}$, the two diagonal ones contribute two, so the two mixed ones contribute two together; the star exchanges them ($\tilde\Pi_{\mathrm{id},\varsigma\varsigma}N\tilde\Pi_{\mathrm{id},\varsigma'\varsigma'}$ has star $\tilde\Pi_{\mathrm{id},\varsigma'\varsigma'}N^{*}\tilde\Pi_{\mathrm{id},\varsigma\varsigma}$), so they have equal dimension, each equal to one.

**Existence at one transverse direction.** Choose a real unit vector $\vec u_2$ orthogonal to $\vec u_{\mathrm r}$ and put $\vec u_3:=\vec u_{\mathrm r}\vec u_2=\vec u_{\mathrm r}\times\vec u_2$. Then $\vec u_3$ is a real unit pure element orthogonal to both, and
$$
\vec\Pi_{\mathrm{nil},+-}:=\tfrac12\bigl(\vec u_2+i\vec u_3\bigr),\qquad
\vec\Pi_{\mathrm{nil},-+}:=\tfrac12\bigl(-\vec u_2+i\vec u_3\bigr)
$$
lie in $A_{+-}$ and $A_{-+}$ respectively, are non-zero, and satisfy $\vec\Pi_{\mathrm{nil},+-}^{*}=\vec\Pi_{\mathrm{nil},-+}$. That is the computation of [The Nilpotent Pair and the Orientation Bit](the-nilpotent-pair-and-the-orientation-bit.html); it shows the mixed corners are non-zero and it exhibits elements by name at the cost of the one transverse direction $\vec u_2$.

**The multiplication table.** With the units named in that display,
$$
\begin{array}{c|cccc}
\cdot & \tilde\Pi_{\mathrm{id},++} & \vec\Pi_{\mathrm{nil},+-} & \vec\Pi_{\mathrm{nil},-+} & \tilde\Pi_{\mathrm{id},--}\\ \hline
\tilde\Pi_{\mathrm{id},++} & \tilde\Pi_{\mathrm{id},++} & \vec\Pi_{\mathrm{nil},+-} & 0 & 0\\
\vec\Pi_{\mathrm{nil},+-} & 0 & 0 & \tilde\Pi_{\mathrm{id},++} & \vec\Pi_{\mathrm{nil},+-}\\
\vec\Pi_{\mathrm{nil},-+} & \vec\Pi_{\mathrm{nil},-+} & \tilde\Pi_{\mathrm{id},--} & 0 & 0\\
\tilde\Pi_{\mathrm{id},--} & 0 & 0 & \vec\Pi_{\mathrm{nil},-+} & \tilde\Pi_{\mathrm{id},--}
\end{array}
$$
The general rule behind the table is
$$
A_{\varsigma\varsigma'}A_{\tau\tau'}\subseteq\delta_{\varsigma'\tau}\,A_{\varsigma\tau'},
$$
which is the middle projector $S$-eigenvalue condition read in the definition.

## The Two Minimal Left Ideals

**Definition.** $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++}$ and $S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ are the two left ideals of the pair.

**Theorem (the split).** $S_+=A_{++}\oplus A_{-+}$ and $S_-=A_{+-}\oplus A_{--}$; each has complex dimension two; each is minimal as a non-zero left ideal; and
$$
\mathbb{B}=S_+\oplus S_-
$$
as a direct sum of vector spaces. In the units of the table, $S_+=\mathbb{C}\{\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},-+}\}$ and $S_-=\mathbb{C}\{\vec\Pi_{\mathrm{nil},+-},\tilde\Pi_{\mathrm{id},--}\}$.
*Proof.* $\mathbb{B}=\mathbb{B}\tilde\Pi_{\mathrm{id},++}\oplus\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ by inserting $\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ on the right, and each term has dimension two because $\mathbb{B}\tilde\Pi_{\mathrm{id},++}=A_{++}\oplus A_{-+}$ by inserting the same sum on the left. Minimality: let $0\neq x\in S_+$; then $x=\alpha\tilde\Pi_{\mathrm{id},++}+\beta\vec\Pi_{\mathrm{nil},-+}$. Multiplying on the left by $\tilde\Pi_{\mathrm{id},++}$ gives $\tilde\Pi_{\mathrm{id},++}x=\alpha\tilde\Pi_{\mathrm{id},++}$, so if $\alpha\neq0$ then $\tilde\Pi_{\mathrm{id},++}\in\mathbb{B}x$ and $\vec\Pi_{\mathrm{nil},-+}=\vec\Pi_{\mathrm{nil},-+}\tilde\Pi_{\mathrm{id},++}\in\mathbb{B}x$; if $\alpha=0$ then $x=\beta\vec\Pi_{\mathrm{nil},-+}$ and $\vec\Pi_{\mathrm{nil},+-}x=\beta\tilde\Pi_{\mathrm{id},++}$ gives the same conclusion. Hence $\mathbb{B}x=S_+$ for every non-zero $x$, which is minimality. The same argument gives $S_-$.

## What the Axis Does Not Give

**The corners are canonical, their elements are not.** The four spaces $A_{\varsigma\varsigma'}$ are functions of $\vec u_{\mathrm r}$ alone, and the two diagonal lines carry the canonical units $\tilde\Pi_{\mathrm{id},\pm\pm}$. The mixed lines carry no canonical unit: any non-zero element of $A_{+-}$ is $c\,\vec\Pi_{\mathrm{nil},+-}$ with $c\in\mathbb{C}^{\times}$, and the choice $c=1$ uses the transverse vector $\vec u_2$. The pair of nilpotents, and the two-rung ladder they build, therefore cost the axis together with one transverse direction and one orientation.

**The sign is not a cost.** $\vec u_{\mathrm r}$ and $-\vec u_{\mathrm r}$ give the same involution, the same pair and the same four corners; the axis is a line.

**What is not here.** This article does not treat the normaliser, the states, the projection or the product over several axes. It does not require the two-dimensional carrier or the glue of the two minimal ideals; those belong to the reduced biquaternion category and are cited in *Further Reading*.

## Summary

- A declared axis is a real unit pure $\vec u_{\mathrm r}$; it fixes the Hermitian involution $S=i\vec u_{\mathrm r}$ with $S^{2}=e_t$.
- The projectors $\tilde\Pi_{\mathrm{id},\pm\pm}=\tfrac12(e_t\pm S)$ are Hermitian, idempotent, orthogonal, complete and of rank one; $S\tilde\Pi_{\mathrm{id},\varsigma\varsigma}=\varsigma\tilde\Pi_{\mathrm{id},\varsigma\varsigma}$.
- The four corners $A_{\varsigma\varsigma'}=\tilde\Pi_{\mathrm{id},\varsigma\varsigma}\mathbb{B}\tilde\Pi_{\mathrm{id},\varsigma'\varsigma'}$ are complex lines; the diagonal ones are the lines of the idempotents, the mixed ones are lines of nilpotents.
- $A_{\varsigma\varsigma'}A_{\tau\tau'}\subseteq\delta_{\varsigma'\tau}A_{\varsigma\tau'}$; $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++}$.
- The two minimal left ideals $\mathbb{B}\tilde\Pi_{\mathrm{id},\pm\pm}$ have complex dimension two and split $\mathbb{B}$ as $2+2$.
- The mixed lines are canonical; their non-zero elements cost one transverse direction.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\vec u_{\mathrm r}$ | the declared axis, real, unit, pure |
| $S=i\vec u_{\mathrm r}$ | the involution of the axis, $S^{*}=S$, $S^{2}=e_t$ |
| $\tilde\Pi_{\mathrm{id},\varsigma\varsigma}$ | the projectors $\tfrac12(e_t\pm S)$ |
| $A_{\varsigma\varsigma'}$ | the four corners $\tilde\Pi_{\mathrm{id},\varsigma\varsigma}\mathbb{B}\tilde\Pi_{\mathrm{id},\varsigma'\varsigma'}$ |
| $\vec u_2$ | a real unit vector orthogonal to the axis |
| $\vec u_3=\vec u_{\mathrm r}\vec u_2$ | the third axis of the frame |
| $\vec\Pi_{\mathrm{nil},\pm\mp}$ | the mixed units $\tfrac12(\pm\vec u_2+i\vec u_3)$ |
| $\mathbb{A}_{\vec u_{\mathrm r}}$ | the declared context $\mathbb{C}e_t\oplus\mathbb{C}S$ |
| $S_\pm$ | the minimal left ideals $\mathbb{B}\tilde\Pi_{\mathrm{id},\pm\pm}$ |

## Further Reading

- [The Chosen Axis — From One Axis to the Oriented Orthonormal and Peirce Bases, and the Consequences](the-chosen-axis-from-one-axis-to-the-oriented-orthonormal-and-peirce-bases-and-the-consequences.html), the origin of the axis chain and of its three links.
- [The Peirce Basis at the Direction $\vec e_z$ and the Pauli Matrix Representation](the-peirce-basis-at-the-direction-ez-and-the-pauli-matrix-representation.html), the same facts at the standard axis in the matrix display.
- [The Peirce Basis of the Biquaternion Algebra](the-peirce-basis-of-the-biquaternion-algebra.html), the general Peirce basis at an arbitrary pair.
- [Peirce Decompositions of the Biquaternion Algebra](the-peirce-decomposition-of-the-biquaternion-algebra.html), for the decomposition in the general setting and the ideals.
- [The Minimal Left Ideals of the Biquaternion Algebra](the-minimal-left-ideals-of-the-biquaternion-algebra.html), for the two-dimensional carrier as a spinor module.
- [The Peirce Basis as a Morita Context of the Biquaternion Algebra](the-peirce-basis-as-a-morita-context-of-the-biquaternion-algebra.html), for the glue of the two minimal ideals.
- [The Peirce Basis of the Reduced Biquaternion Algebra](the-peirce-basis-of-the-reduced-biquaternion-algebra.html). The reduced counterpart in the prior category *Reduced Biquaternions*.
- [The Peirce Basis as a Morita Context: the Reduced Diagonal, the Duo-Complex Carriers and the Generalized Matrix Algebra](the-peirce-basis-as-a-morita-context-the-reduced-diagonal-the-duo-complex-carriers-and-the-generalized-matrix-algebra.html). The Morita reading of the Peirce basis at a declared axis and its comparison with the degenerate reduced context.
