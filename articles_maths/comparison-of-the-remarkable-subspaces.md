# __Comparison of the Remarkable Subspaces__

## Introduction

This article puts the remarkable subspaces of the reduced biquaternion algebra side by side. The eight planes of real dimension two — the six coordinate planes of the involutions and the two idempotent lines — are listed with their defining equations, their bases, their dimensions, their norm type and their **closure** under the multiplication, and the comparison shows the three regularities of the list: the closed planes are exactly the fixed spaces of the three involutions, the idempotent lines alone are the ideals, and the invariance under the involutions is the one property all eight share. The article is the reference of the section: it collects in tables the statements proved in *The Centre Subspace and the Vector Subspace*, *The Quaternion Subspace and the Anti-Quaternion Subspace* and *The Hermitian Subspace and the Anti-Hermitian Subspace*, and it reads the three regularities of the list on the character table of the Klein group.

**The results.** The eight spaces are

$$
\boxed{\;\mathbb{C},\quad \mathbb{C}\vec u_{\mathrm r},\quad \mathbb{R}\{1,i\vec u_{\mathrm r}\},\quad \mathbb{R}\{i,-\vec u_{\mathrm r}\},\quad \mathbb{R}\{1,-\vec u_{\mathrm r}\},\quad \mathbb{R}\{i,i\vec u_{\mathrm r}\},\quad \mathbb{C}\Pi_{\mathrm{id},++},\quad \mathbb{C}\Pi_{\mathrm{id},--}\;},
$$

and the comparison is summarised by three statements. **The subalgebras among the coordinate planes are the three fixed planes** $\mathbb{C}=\mathbb{R}\{1,i\}$, $\mathbb{R}\{1,i\vec u_{\mathrm r}\}$ and $\mathbb{R}\{1,-\vec u_{\mathrm r}\}$; the three anti-fixed planes $\mathbb{C}\vec u_{\mathrm r}$, $\mathbb{R}\{i,-\vec u_{\mathrm r}\}$, $\mathbb{R}\{i,i\vec u_{\mathrm r}\}$ are not closed, because each contains a basis element whose square leaves it. **The ideals are the two idempotent lines alone**, the minimal ideals $\mathbb{C}\Pi_{\mathrm{id},++}$ and $\mathbb{C}\Pi_{\mathrm{id},--}$, which are also the two simple modules; no coordinate plane is an ideal, since none is stable under the whole algebra except the whole space. **All eight planes are permuted by the three involutions**, each involution fixing or exchanging them, and this invariance is the reason the space decomposes along them. Among the subalgebras, $\mathbb{C}$, $\mathbb{R}\{1,-\vec u_{\mathrm r}\}$, $\mathbb{C}\Pi_{\mathrm{id},++}$ and $\mathbb{C}\Pi_{\mathrm{id},--}$ are copies of the complex field — four copies, with the imaginary units $i$, $-\vec u_{\mathrm r}$, $i\Pi_{\mathrm{id},++}$ and $i\Pi_{\mathrm{id},--}$ respectively — and $\mathbb{R}\{1,i\vec u_{\mathrm r}\}$ is a copy of the split-complex numbers.

## The Table of the Spaces

**The eight spaces, with their defining equation, their basis, their real dimension and the type of their norm, are the following.**

| space | defining equation | basis | real dim | $\mathbb{C}$-linear | norm $\langle\cdot\rangle$ |
|---|---|---|---|---|---|
| $\mathbb{C}$ | $\breve Q_{\mathrm{ts}}=\breve Q$ | $1,\ i$ | $2$ | yes | $Q_t^{2}$, complex |
| $\mathbb{C}\vec u_{\mathrm r}$ | $\breve Q_{\mathrm{ts}}=-\breve Q$ | $i\vec u_{\mathrm r},\ -\vec u_{\mathrm r}$ | $2$ | yes | $Q_r^{2}$, complex |
| $\mathbb{R}\{1,i\vec u_{\mathrm r}\}$ | $\bar{\breve Q}=\breve Q$ | $1,\ i\vec u_{\mathrm r}$ | $2$ | no | $Q_t^{2} + Q_r^{2}$, split |
| $\mathbb{R}\{i,-\vec u_{\mathrm r}\}$ | $\bar{\breve Q}=-\breve Q$ | $i,\ -\vec u_{\mathrm r}$ | $2$ | no | $-(Q_t^{2} + Q_r^{2})$, split |
| $\mathbb{R}\{1,-\vec u_{\mathrm r}\}$ | $\breve Q^{*}=\breve Q$ | $1,\ -\vec u_{\mathrm r}$ | $2$ | no | $Q_t^{2} - Q_r^{2}$, positive definite |
| $\mathbb{R}\{i,i\vec u_{\mathrm r}\}$ | $\breve Q^{*}=-\breve Q$ | $i,\ i\vec u_{\mathrm r}$ | $2$ | no | $-(Q_t^{2} - Q_r^{2})$, negative definite |
| $\mathbb{C}\Pi_{\mathrm{id},++}$ | $i\vec u_{\mathrm r}\breve Q=\breve Q$ | $\Pi_{\mathrm{id},++},\ i\Pi_{\mathrm{id},++}$ | $2$ | yes | $0$ |
| $\mathbb{C}\Pi_{\mathrm{id},--}$ | $i\vec u_{\mathrm r}\breve Q=-\breve Q$ | $\Pi_{\mathrm{id},--},\ i\Pi_{\mathrm{id},--}$ | $2$ | yes | $0$ |

The four complex lines $\mathbb{C}$, $\mathbb{C}\vec u_{\mathrm r}$, $\mathbb{C}\Pi_{\mathrm{id},++}$, $\mathbb{C}\Pi_{\mathrm{id},--}$ are one-dimensional over $\mathbb{C}$; the four real planes $\mathbb{R}\{1,i\vec u_{\mathrm r}\}$, $\mathbb{R}\{i,-\vec u_{\mathrm r}\}$, $\mathbb{R}\{1,-\vec u_{\mathrm r}\}$, $\mathbb{R}\{i,i\vec u_{\mathrm r}\}$ have no complex structure of their own, and the multiplication by $i$ permutes them in pairs, $\mathbb{R}\{1,i\vec u_{\mathrm r}\}\leftrightarrow\mathbb{R}\{i,-\vec u_{\mathrm r}\}$ and $\mathbb{R}\{1,-\vec u_{\mathrm r}\}\leftrightarrow\mathbb{R}\{i,i\vec u_{\mathrm r}\}$. The two idempotent lines are the null set of the norm, and their nonzero elements are the zero divisors.

*Proof.* The defining equations are the fixed and anti-fixed conditions of *The Two Involutions and the Group of Involutions of the Reduced Biquaternions* and the eigenconditions of the multiplication by $i\vec u_{\mathrm r}$; the bases and dimensions are those of *The Centre Subspace and the Vector Subspace*, *The Quaternion Subspace and the Anti-Quaternion Subspace* and *The Hermitian Subspace and the Anti-Hermitian Subspace*; the norms are the table of §*The Norm on the Spaces* of that article.

## The Subalgebras and the Non-Closed Planes

**A coordinate plane is closed under the multiplication exactly when it is the fixed plane of one of the three involutions, and then it is a subalgebra.**

**Theorem (the closure).** Among the eight spaces:

- $\mathbb{C}$, $\mathbb{R}\{1,i\vec u_{\mathrm r}\}$, $\mathbb{R}\{1,-\vec u_{\mathrm r}\}$ are **subalgebras**, closed under the multiplication;
- $\mathbb{C}\vec u_{\mathrm r}$, $\mathbb{R}\{i,-\vec u_{\mathrm r}\}$, $\mathbb{R}\{i,i\vec u_{\mathrm r}\}$ are **not** closed;
- $\mathbb{C}\Pi_{\mathrm{id},++}$, $\mathbb{C}\Pi_{\mathrm{id},--}$ are subalgebras, and in fact ideals.

*Proof.* For a plane spanned by two basis elements it suffices to check the products of the basis elements. For $\mathbb{C}=\mathbb{R}\{1,i\}$: $1\cdot1=1$, $1\cdot i=i$ and $i\cdot i=-1$ lie in the plane. For $\mathbb{R}\{1,i\vec u_{\mathrm r}\}$: $i\vec u_{\mathrm r}\cdot i\vec u_{\mathrm r}=1$. For $\mathbb{R}\{1,-\vec u_{\mathrm r}\}$: $\vec u_{\mathrm r}^{2}=-1$. For $\mathbb{C}\vec u_{\mathrm r}=\mathbb{R}\{\vec u_{\mathrm r},i\vec u_{\mathrm r}\}$: $i\vec u_{\mathrm r}\cdot(-\vec u_{\mathrm r})=(i\vec u_{\mathrm r})^{2}i=i\notin\mathbb{C}\vec u_{\mathrm r}$, so it is not closed. For $\mathbb{R}\{i,-\vec u_{\mathrm r}\}$: $i\cdot(-\vec u_{\mathrm r})=i^{2}i\vec u_{\mathrm r}=-i\vec u_{\mathrm r}\notin$ the plane. For $\mathbb{R}\{i,i\vec u_{\mathrm r}\}$: $i\cdot i\vec u_{\mathrm r}=-\vec u_{\mathrm r}\notin$ the plane. The idempotent lines are the principal ideals $\mathbb{C}\Pi_{\mathrm{id},++}=\mathbb{B}_{\mathrm{red}}\Pi_{\mathrm{id},++},\quad \mathbb{C}\Pi_{\mathrm{id},--}=\mathbb{B}_{\mathrm{red}}\Pi_{\mathrm{id},--}$, hence closed, by *Ideals and Peirce Decomposition of the Algebra of the Reduced Biquaternions*.

**Corollary (the criterion).** The three closed coordinate planes are the fixed spaces of the three involutions, and the three non-closed ones are the anti-fixed spaces. In a fixed plane every basis element has square in the plane; in an anti-fixed plane the square of a basis element may leave it. The three subalgebras are also the realifiable ones in the sense of the two scalar systems.

**Corollary (the shapes of the subalgebras).** The three coordinate subalgebras and the two idempotent lines are
$$
\boxed{\;\mathbb{C}\cong\mathbb{C},\qquad \mathbb{R}\{1,i\vec u_{\mathrm r}\}\cong\mathbb{R}[i\vec u_{\mathrm r}]/((i\vec u_{\mathrm r})^{2}-1)\cong\mathbb{R}\times\mathbb{R},\qquad \mathbb{R}\{1,-\vec u_{\mathrm r}\}\cong\mathbb{C}\;},
$$
$$
\boxed{\;\mathbb{C}\Pi_{\mathrm{id},++}\cong\mathbb{C},\qquad \mathbb{C}\Pi_{\mathrm{id},--}\cong\mathbb{C}\;},
$$
so the algebra contains **four copies of the complex field** — the scalar line, the Hermitian subspace and the two idempotent lines — and one copy of the split-complex numbers, the real subalgebra.

## The Ideals and the Lattice

**The only ideals among the planes are the two idempotent lines, and they are the two minimal ideals of the algebra.**

**Theorem (the ideals).** The subspaces of the list that are ideals of the algebra are exactly $\mathbb{C}\Pi_{\mathrm{id},++}$ and $\mathbb{C}\Pi_{\mathrm{id},--}$, and they are the two minimal ideals, the two simple modules and the two summands of the direct-product decomposition.

*Proof.* The ideal lattice is $0\subsetneq\mathbb{C}\Pi_{\mathrm{id},++},\mathbb{C}\Pi_{\mathrm{id},--}\subsetneq\mathbb{B}_{\mathrm{red}}$ by *Ideals and Peirce Decomposition of the Algebra of the Reduced Biquaternions*; the coordinate planes are not ideals: an ideal is stable under the multiplication by every element, and each coordinate plane is moved by one — the multiplication by $i\vec u_{\mathrm r}$ moves $\mathbb{C}$, $\mathbb{C}\vec u_{\mathrm r}$, $\mathbb{R}\{1,-\vec u_{\mathrm r}\}$ and $\mathbb{R}\{i,i\vec u_{\mathrm r}\}$ ($i\vec u_{\mathrm r}\cdot1=i\vec u_{\mathrm r}$, $i\vec u_{\mathrm r}\cdot i\vec u_{\mathrm r}=1$, $i\vec u_{\mathrm r}\cdot i=-\vec u_{\mathrm r}$), and the multiplication by $i$ moves $\mathbb{R}\{1,i\vec u_{\mathrm r}\}$ and $\mathbb{R}\{i,-\vec u_{\mathrm r}\}$ ($i\cdot1=i$, $i\cdot i=-1$) — while stability under the whole algebra holds only for the two idempotent lines and their sums, by the ideal theorem.

**Corollary (the character of the section).** The section's two kinds of plane therefore divide the work: the coordinate planes carry the decompositions into gradings and the invariance under the involutions, and the idempotent lines carry the algebra decomposition into the two ideals. No plane belongs to both kinds: a coordinate plane is never an ideal, and an idempotent line is never a coordinate plane.

## Stability under the Involutions

**The three involutions permute the eight planes, fixing or exchanging them.**

**Theorem (the stability).** Each of the three involutions permutes the eight spaces: it maps each of the six coordinate planes onto itself, and it fixes each idempotent line for the bar and exchanges the two lines for the tessarine sign and the star; on the coordinate planes the involution is the reflection of the fixed or the anti-fixed character.

*Proof.* A coordinate plane spanned by two basis elements is stable because each involution sends a basis element to $\pm$ that element. The bar fixes $\Pi_{\mathrm{id},++}$ and $\Pi_{\mathrm{id},--}$, while ${}_{\mathrm{ts}}$ and ${}^{*}$ exchange them, by *Square Roots of One and the Idempotents of the Algebra of the Reduced Biquaternions*; since $\mathbb{C}\Pi_{\mathrm{id},++}$ is the complex span of $\Pi_{\mathrm{id},++}$ and $\mathbb{C}\Pi_{\mathrm{id},--}$ of $\Pi_{\mathrm{id},--}$, the exchange of the idempotents exchanges the lines and the bar fixes each.

**Corollary (why the section exists).** The permutation is the reason the algebra has three splittings: a plane stable under an involution gives a decomposition only when the involution acts on it by a single sign, that is when it is a fixed or an anti-fixed plane. The idempotent lines are permuted but are not eigenspaces of the tessarine sign or the star (they are eigenspaces of the bar), and this is why the idempotent decomposition is of a different kind from the halvings.

## The Dimensions and the Lattice of the Spaces

**The eight planes are all of real dimension two and complex dimension one; their incidence lattice is the one of the four real lines.**

**Theorem (the incidence).** Each space has real dimension two and is a complex line or a real plane; the four real lines $\mathbb{R}$, $\mathbb{R}i$, $\mathbb{R}i\vec u_{\mathrm r}$, $\mathbb{R}(-\vec u_{\mathrm r})$ are the atoms, every coordinate plane is the sum of two atoms, and there are exactly three complementary pairs of coordinate planes, the three halvings of *The Centre Subspace and the Vector Subspace*, *The Quaternion Subspace and the Anti-Quaternion Subspace* and *The Hermitian Subspace and the Anti-Hermitian Subspace*. The idempotent lines are not sums of atoms.

*Proof.* The atoms are the common eigenspaces of the two involutions, of real dimension one, and the coordinate planes are spanned by pairs of them, by §*The Character of Each Space* of *The Centre Subspace and the Vector Subspace*, *The Quaternion Subspace and the Anti-Quaternion Subspace* and *The Hermitian Subspace and the Anti-Hermitian Subspace*. A plane is the sum of two atoms when it is a coordinate plane; the idempotent lines have basis $\Pi_{\mathrm{id},++},i\Pi_{\mathrm{id},++},\quad \Pi_{\mathrm{id},--},i\Pi_{\mathrm{id},--}$ with neither $\Pi_{\mathrm{id},++}$ nor $\Pi_{\mathrm{id},--}$ an atom, since neither is a common eigenvector of the bar and the tessarine sign: $\Pi_{\mathrm{id},++}$ is bar-fixed and negated by the tessarine sign, so it is a complex combination of atoms with mixed signs, not a real combination of a single atom and its $i$-multiple.

## The Three Regularities Read on the Characters

**The list is the fixed and anti-fixed spaces of a Klein group acting on four real dimensions, and the three regularities are read from its character table.**

The bar and the tessarine sign commute and are their own inverses, so they generate the Klein four-group $\{\mathrm{id},\bar{\cdot},{}_{\mathrm{ts}},{}^{*}\}$ acting on the four-dimensional real space $\mathbb{B}_{\mathrm{red}}$; the common eigenspaces of the two generators are the four real lines $\mathbb{R}$, $i\mathbb{R}$, $\mathbb{R}\vec u_{\mathrm r}$ and $i\mathbb{R}\vec u_{\mathrm r}$, of characters $(+,+)$, $(-,+)$, $(-,-)$ and $(+,-)$. The fixed space of each involution is the sum of the two lines on which its character is $+1$, and the anti-fixed space is the sum of the other two, so the three involutions of the group have three planes each and the list of eight is exhausted by the planes, the two coordinate axes and the two idempotent lines.

**The closure of a coordinate plane is read from the characters of its two basis lines.** If $X$ and $Y$ are common eigenvectors with characters $\chi$ and $\psi$, then $X\cdot Y$ is a common eigenvector with character $\chi\psi$ on each generator; the plane $\mathbb{R}\{X,Y\}$ is closed under the multiplication exactly when the four products of the characters preserve the plane, and this is checked in the character table of *The Two Involutions and the Group of Involutions*. The two idempotent lines are the only ideals, because the algebra is commutative and its ideals are $\{0\}$, the two idempotent lines and the algebra itself; a coordinate plane is not an ideal, since it contains no idempotent line.

## Summary

The eight remarkable subspaces of the reduced biquaternion algebra are the six coordinate planes $\mathbb{C}$, $\mathbb{C}\vec u_{\mathrm r}$, $\mathbb{R}\{1,i\vec u_{\mathrm r}\}$, $\mathbb{R}\{i,-\vec u_{\mathrm r}\}$, $\mathbb{R}\{1,-\vec u_{\mathrm r}\}$, $\mathbb{R}\{i,i\vec u_{\mathrm r}\}$ and the two idempotent lines $\mathbb{C}\Pi_{\mathrm{id},++}$, $\mathbb{C}\Pi_{\mathrm{id},--}$, all of real dimension two. They are listed with their defining equations, bases, dimensions, complex-linearity character and norm type; the norm is positive definite on the Hermitian plane, negative definite on the anti-Hermitian plane, split on the real subalgebra and its $i$-multiple, complex on the two complex lines, and zero on the idempotent lines. Under the multiplication, the subalgebras among the coordinate planes are exactly the three **fixed** planes $\mathbb{C}$, $\mathbb{R}\{1,i\vec u_{\mathrm r}\}$, $\mathbb{R}\{1,-\vec u_{\mathrm r}\}$, while the three **anti-fixed** planes $\mathbb{C}\vec u_{\mathrm r}$, $\mathbb{R}\{i,-\vec u_{\mathrm r}\}$, $\mathbb{R}\{i,i\vec u_{\mathrm r}\}$ are not closed, each containing a basis element whose square leaves it; the four coordinate subalgebras and lines comprise four copies of $\mathbb{C}$ and one copy of the split-complex numbers. The only ideals among the eight are the two idempotent lines, the two minimal ideals and simple modules, and no coordinate plane is an ideal; no plane is both a coordinate plane and an idempotent line. All eight planes are permuted by the three involutions, which fix or exchange them, and that invariance is why the space has the three halvings and the block decomposition; the idempotent lines are permuted but are not eigenspaces of the tessarine sign or the star, which is why the idempotent decomposition is a direct product and not a grading. The list is the list of the fixed and anti-fixed spaces of a Klein group acting on four real coordinates.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathbb{C}=\mathbb{R}\{1,i\}$ | scalar line, fixed space of the tessarine sign, subalgebra $\cong\mathbb{C}$ |
| $\mathbb{C}\vec u_{\mathrm r}=\mathbb{R}\{\vec u_{\mathrm r},i\vec u_{\mathrm r}\}$ | axis line, anti-fixed space of the tessarine sign, not closed |
| $\mathbb{R}\{1,i\vec u_{\mathrm r}\}$ | real subalgebra, fixed space of the bar, $\cong\mathbb{R}\times\mathbb{R}$ |
| $\mathbb{R}\{i,-\vec u_{\mathrm r}\}$ | anti-fixed space of the bar, not closed |
| $\mathbb{R}\{1,-\vec u_{\mathrm r}\}$ | Hermitian subspace, fixed space of the star, subalgebra $\cong\mathbb{C}$ |
| $\mathbb{R}\{i,i\vec u_{\mathrm r}\}$ | anti-Hermitian subspace, anti-fixed space of the star, not closed |
| $\mathbb{C}\Pi_{\mathrm{id},++},\ \mathbb{C}\Pi_{\mathrm{id},--}$ | idempotent lines, the two minimal ideals and simple modules |
| closure | the property of being a subalgebra of the multiplication |
| $\mathbb{R},\mathbb{R}i,\mathbb{R}i\vec u_{\mathrm r},\mathbb{R}(-\vec u_{\mathrm r})$ | the four atoms, the common eigenspaces of the bar and the tessarine sign |

## Further Reading

- [Introduction to the Remarkable Subspaces](introduction-to-the-remarkable-subspaces.html), for the defining equations, bases and norms.
- [Decompositions Along the Remarkable Subspaces](decompositions-along-the-remarkable-subspaces.html), for the block decomposition, the halvings and the idempotent decomposition.
- [The Two Involutions and the Group of Involutions](the-two-involutions-and-the-group-of-involutions.html), for the fixed and anti-fixed spaces.
- [Ideals and Peirce Decomposition of the Algebra of the Reduced Biquaternions](ideals-and-peirce-decomposition-of-the-algebra-of-the-reduced-biquaternions.html), for the two minimal ideals and the Peirce decomposition.
- [Square Roots of One and the Idempotents of the Algebra of the Reduced Biquaternions](square-roots-of-one-and-the-idempotents-of-the-algebra-of-the-reduced-biquaternions.html), for the idempotents and the two lines.
- [The Centre Subspace and the Vector Subspace](the-centre-subspace-and-the-vector-subspace.html), for the non-commutative companion.
