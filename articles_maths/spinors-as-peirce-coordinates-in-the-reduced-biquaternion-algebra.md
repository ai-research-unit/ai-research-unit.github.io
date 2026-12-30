# __Spinors as Peirce Coordinates in the Reduced Biquaternion Algebra__

## Introduction

In the reduced biquaternion algebra the Peirce coordinates are the two idempotent coordinates $\breve Q_+$ and $\breve Q_-$. A column of the coordinate array has one nonzero entry, because the mixed Peirce lines vanish. A spinor is therefore a single complex scalar, and it carries no frame freedom, no chirality and no half-angle.

This article states the coordinates, the columns and the degenerate spinor, and develops the three actions a column carries: the multiplication, the two involutions and the pairing of the two columns. It closes with the zero-divisor spinors and the projective reading. It assumes *The Peirce Decomposition of the Reduced Biquaternion Algebra* and *The Peirce Basis of the Reduced Biquaternion Algebra*.

**The results.**

1. **The columns.** Every element is $\breve Q=\breve Q_+\Pi_{\mathrm{id},++}+\breve Q_-\Pi_{\mathrm{id},--}$ with $\breve Q_{\pm}=u\pm v$; the two columns of the coordinate array are $(\breve Q_+,0)$ and $(0,\breve Q_-)$.
2. **The spinor.** A spinor is one of these columns, equivalently the single nonzero scalar $\breve Q_+$ or $\breve Q_-$.
3. **The multiplication.** $L_{\breve P}$ acts on the columns by the scalars $\breve P_+$ and $\breve P_-$; a nonzero column is an eigenvector of $L_{\breve P}$ with eigenvalue $\breve P_+$ or $\breve P_-$.
4. **The involutions.** The bar conjugates each coordinate, the tessarine sign swaps the two, and the star swaps and conjugates.
5. **The pairing.** The reduced norm is the product $\breve Q_+\breve Q_-$ of the two columns; the definite norm is half the sum of their squared moduli; the Krein norm is the real part of their Hermitian pairing.
6. **The projective reading.** A column has one entry, so its projective class is a point of $\mathbb{CP}^{0}$ and carries no parameter.

## The Coordinates and the Columns

Every element is

$$
\breve Q=\breve Q_+\Pi_{\mathrm{id},++}+\breve Q_-\Pi_{\mathrm{id},--},\qquad \breve Q_{\pm}=u\pm v .
$$

The coordinate array is diagonal, and the two columns are

$$
Ξ_{\mathrm{wfn}}^{(+)}=(\breve Q_+,0),\qquad Ξ_{\mathrm{wfn}}^{(-)}=(0,\breve Q_-).
$$

Each column has one nonzero entry. The vanishing of the other entry is not a choice: it is the vanishing of the mixed Peirce component $\mathbb{B}_{+-}=0$.

## The Spinor

**Definition.** A **spinor** is the tuple of the two coordinates of one column. In this algebra it is

$$
(\breve Q_+,0)\quad\text{or}\quad(0,\breve Q_-),
$$

equivalently the single nonzero scalar $\breve Q_+$ or $\breve Q_-$.

**There is no frame freedom.** The basis $\{\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--}\}$ is canonical, so the coordinates are determined by the element and no rescaling of the basis is available. The overall factor of a column is not a frame parameter here; it is the value of the scalar. The spinor is the coordinate itself; its projective class is treated in §*The Projective Reading*.

**The two columns are the two factors.** The column of index $+$ is the coordinate on $\mathbb{C}\Pi_{\mathrm{id},++}$, and the column of index $-$ is the coordinate on $\mathbb{C}\Pi_{\mathrm{id},--}$. The pair $(\breve Q_+,\breve Q_-)$ is the element $\breve Q$; a column is one of its two coordinates.

## The Action of the Multiplication

**Proposition (the action on the columns).** Let $\breve P\in\mathbb{B}_{\mathrm{red}}$ with idempotent coordinates $(\breve P_+,\breve P_-)$. The multiplication operator $L_{\breve P}$ acts on the columns by

$$
L_{\breve P}(\breve Q_+,0)=(\breve P_+\breve Q_+,0),\qquad L_{\breve P}(0,\breve Q_-)=(0,\breve P_-\breve Q_-).
$$

*Proof.* The product is componentwise in the idempotent coordinates, $\breve P\breve Q=(\breve P_+\breve Q_+)\Pi_{\mathrm{id},++}+(\breve P_-\breve Q_-)\Pi_{\mathrm{id},--}$, and the column of index $+$ of the product is its first coordinate and the column of index $-$ its second.

**Corollary (the columns are the eigenlines).** For $\breve Q_+\neq0$ the column $(\breve Q_+,0)$ spans the eigenline of $L_{\breve P}$ with eigenvalue $\breve P_+$; for $\breve Q_-\neq0$ the column $(0,\breve Q_-)$ spans the eigenline with eigenvalue $\breve P_-$. The multiplication acts on the spinor by the single eigenvalue attached to its index.

*Proof.* The proposition reads $L_{\breve P}(\breve Q_+,0)=\breve P_+(\breve Q_+,0)$ and $L_{\breve P}(0,\breve Q_-)=\breve P_-(0,\breve Q_-)$.

**The standard spinors.** The two idempotents have the coordinate arrays $\operatorname{diag}(1,0)$ and $\operatorname{diag}(0,1)$, so their spinors are the coordinate vectors

$$
e_+=(1,0),\qquad e_-=(0,1),\qquad \Pi_{\mathrm{id},++}\longmapsto e_+,\quad \Pi_{\mathrm{id},--}\longmapsto e_- .
$$

Every column is a scalar multiple of one of the two standard spinors: $(\breve Q_+,0)=\breve Q_+e_+$ and $(0,\breve Q_-)=\breve Q_-e_-$. The set of columns is the union of the two complex axes $\mathbb{C}e_+\cup\mathbb{C}e_-$.

**Corollary (the projection onto a column).** Multiplication by the idempotent $\Pi_{\mathrm{id},++}$ sends every element to its first column,

$$
\breve Q\,\Pi_{\mathrm{id},++}=(\breve Q_+,0),\qquad \breve Q\,\Pi_{\mathrm{id},--}=(0,\breve Q_-),
$$

so the idempotents are the projectors onto the two spinor axes.

*Proof.* $\breve Q\Pi_{\mathrm{id},++}=\breve Q_+\Pi_{\mathrm{id},++}$ has coordinates $(\breve Q_+,0)$, and similarly for $\Pi_{\mathrm{id},--}$.

**Corollary (the kernels on the columns).** If $\breve P_+=0$ then $L_{\breve P}$ annihilates the whole column of index $+$; if $\breve P_-\neq0$ then $L_{\breve P}$ acts invertibly on the column of index $-$. For $\breve P\neq0$ and one vanishing coordinate, $\breve P$ is a zero divisor and the annihilated column is the one of the vanished coordinate.

*Proof.* The two displayed formulas of the proposition; $(\breve P_+\breve Q_+,0)=(0,0)$ iff $\breve P_+=0$ or $\breve Q_+=0$.

## The Action of the Involutions

**Lemma (the coordinates of the conjugates).** Let $\breve Q$ have the idempotent coordinates $(Q_+,Q_-)$. Then

$$
\overline{\breve Q}\ \text{has}\ (\bar Q_+,\bar Q_-),\qquad (\breve Q)_{\mathrm{ts}}\ \text{has}\ (Q_-,Q_+),\qquad \breve Q^{*}\ \text{has}\ (\bar Q_-,\bar Q_+).
$$

*Proof.* The bar is $\breve Q\mapsto\bar Q_t-\bar Q_r\vec u_{\mathrm r}$, so its scalar and axis parts are $\bar Q_t$ and $-\bar Q_r$; the coordinate of index $+$ of the bar is therefore $\bar Q_t-i(-\bar Q_r)=\bar Q_t+i\bar Q_r=\overline{Q_t-iQ_r}=\bar Q_+$, and the coordinate of index $-$ is $\bar Q_-$. The tessarine sign is $\breve Q\mapsto Q_t-Q_r\vec u_{\mathrm r}$, whose scalar and axis parts are $Q_t$ and $-Q_r$; its coordinate of index $+$ is $Q_t+iQ_r=Q_-$. The star is the composite of the two, so its coordinates are the conjugate of the swapped pair, $(\bar Q_-,\bar Q_+)$.

**Corollary (the three readings).** The bar fixes each idempotent line and acts on its coordinate by complex conjugation; the tessarine sign exchanges the two idempotent lines; the star exchanges the lines and conjugates the coordinates.

*Proof.* The coordinate formulas of the lemma: the first is coordinatewise conjugation, the second is the transposition $(Q_+,Q_-)\mapsto(Q_-,Q_+)$, the third is the transposition composed with the conjugation.

**Corollary (the fixed spinors).** An element is fixed by the bar iff both coordinates are real, by the tessarine sign iff $Q_+=Q_-$ (the scalar line $\mathbb{C}$), and by the star iff $Q_-=\bar Q_+$. A nonzero spinor $(\breve Q_+,0)$ of the star-fixed element is paired with $(0,\bar{\breve Q}_+)$: the two columns of a star-real element are conjugate.

*Proof.* The conditions are read from the lemma: $\bar Q_\pm=Q_\pm$; $Q_-=Q_+$ and $Q_-=Q_+$; $\bar Q_-=Q_+$ and $\bar Q_+=$ $Q_-$, which are the same equation. For $\breve Q^{*}=\breve Q$ the second column is $(\bar Q_+,0)$ under the swap of the first.

## The Pairing of the Two Columns and the Norms

**Proposition (the norms in the columns).** With the idempotent coordinates $Q_\pm=Q_t\mp iQ_r$,

$$
\langle\breve Q\rangle_{\mathrm{ts}}=Q_+Q_-,\qquad \langle\breve Q\rangle_{*}=\operatorname{Re}(Q_+\bar Q_-),\qquad \langle\breve Q\rangle_{\mathrm{ts}*}=\tfrac12\bigl(|Q_+|^{2}+|Q_-|^{2}\bigr),\qquad \langle\breve Q\rangle=\tfrac12\bigl(Q_+^{2}+Q_-^{2}\bigr).
$$

*Proof.* $Q_t=\tfrac12(Q_++Q_-)$ and $Q_r=\tfrac{1}{2i}(Q_--Q_+)$; substituting in $Q_t^{2}\pm Q_r^{2}$ and $|Q_t|^{2}\pm|Q_r|^{2}$ gives the four formulas: $Q_t^{2}+Q_r^{2}=\tfrac14(Q_++Q_-)^{2}-\tfrac14(Q_--Q_+)^{2}=Q_+Q_-$, $Q_t^{2}-Q_r^{2}=\tfrac12(Q_+^{2}+Q_-^{2})$, $|Q_t|^{2}-|Q_r|^{2}=\tfrac14(|Q_++Q_-|^{2}-|Q_+-Q_-|^{2})=\operatorname{Re}(Q_+\bar Q_-)$, and $|Q_t|^{2}+|Q_r|^{2}=\tfrac12(|Q_+|^{2}+|Q_-|^{2})$.

**The reduced norm is the product of the two spinors.** The multiplicative norm is the product $\langle\breve Q\rangle_{\mathrm{ts}}=Q_+Q_-$ of the two columns of the same element. It vanishes exactly when one of the two columns vanishes; these are the zero-divisor lines, $\mathbb{C}\Pi_{\mathrm{id},++}$ (the column of index $+$ alone) and $\mathbb{C}\Pi_{\mathrm{id},--}$ (the column of index $-$ alone).

**The definite norm is the sum of the two squared spinors.** The positive definite norm is $\langle\breve Q\rangle_{\mathrm{ts}*}=\tfrac12(|Q_+|^{2}+|Q_-|^{2})$: half the sum of the squared moduli of the two columns. It vanishes only when both spinors vanish, that is $\breve Q=0$; it is the norm on the disjoint union of the two spinor axes.

**The Krein norm is the Hermitian pairing of the two spinors.** The indefinite norm is the real part $\langle\breve Q\rangle_{*}=\operatorname{Re}(Q_+\bar Q_-)$ of the Hermitian pairing of the first column with the second; its sign regions are $|Q_+|>|Q_-|$ and $|Q_+|<|Q_-|$ in the column coordinates. One column alone does not determine it: the value depends on both.

**The plain norm is the quadratic sum.** The non-multiplicative bilinear norm is $\langle\breve Q\rangle=\tfrac12(Q_+^{2}+Q_-^{2})$, the sum of the squares of the two columns without conjugates; its null lines are $Q_+=\pm iQ_-$.

## The Zero-Divisor Spinors

**Proposition (the zero divisors in columns).** An element $\breve Q\neq0$ is a zero divisor iff one of its two coordinates vanishes, that is iff one of its two columns vanishes.

*Proof.* $\breve Q$ is a zero divisor iff $\langle\breve Q\rangle_{\mathrm{ts}}=Q_+Q_-=0$ (the reduced-norm criterion), iff $Q_+=0$ or $Q_-=0$.

**Corollary (the spinor of a zero divisor).** The zero divisors are the nonzero elements of the two lines; those on $\mathbb{C}\Pi_{\mathrm{id},++}$ have the column $(Q_+,0)$ with $Q_-\!=0$ and those on $\mathbb{C}\Pi_{\mathrm{id},--}$ the column $(0,Q_-)$ with $Q_+\neq0$. A zero-divisor element carries exactly one nonzero spinor, and that spinor determines it up to the scalar $Q_+$ or $Q_-$.

*Proof.* On $\mathbb{C}\Pi_{\mathrm{id},++}$ one has $Q_-=0$, so the second column vanishes and the element is $\breve Q_+\Pi_{\mathrm{id},++}$; the other line is the same with the indices exchanged.

**Corollary (the annihilator).** The annihilator of a nonzero spinor element $Q_+\Pi_{\mathrm{id},++}$ is the other idempotent line $\mathbb{C}\Pi_{\mathrm{id},--}$, and conversely the annihilator of $Q_-\Pi_{\mathrm{id},--}$ is $\mathbb{C}\Pi_{\mathrm{id},++}$.

*Proof.* $Q_+\Pi_{\mathrm{id},++}\breve R=Q_+R_+\Pi_{\mathrm{id},++}$, which vanishes iff $R_+=0$, that is $\breve R\in\mathbb{C}\Pi_{\mathrm{id},--}$.

## The Projective Reading

**The column is one entry, so its projective class is a point.** A column of the coordinate array has the form $(\breve Q_+,0)$ or $(0,\breve Q_-)$: one scalar, one entry. The set of complex lines in $\mathbb{C}$ is the single point $\mathbb{CP}^{0}$, so every nonzero column of a given index has the same projective class. The projective reading records only whether the column vanishes; the scalar $\breve Q_+$ or $\breve Q_-$ is the full content of the spinor.

**No parameter remains.** There is no projective family, no moduli and no scaling class to classify: the projective space of spinors of index $+$ is a point, and that of index $-$ is a point. The only invariant of the projective class is zero or nonzero, and a nonzero spinor is fixed up to its overall scalar by the element it comes from.

## No Chirality

A graded split of a column requires two columns of the same row, one for each sign of a grading. Here each row has only one nonzero entry, so there is nothing to split. The two rows belong to the two factors of $\mathbb{B}_{\mathrm{red}}\cong\mathbb{C}\times\mathbb{C}$; they are not two graded halves of one spinor.

**The element is not a two-component spinor.** The pair $(\breve Q_+,\breve Q_-)$ has two components, but it is the element of the algebra, not a column. Calling it a spinor would identify the element with one of its columns, which the decomposition does not do.

## No Half-Angle

The family is a single unordered pair, with no continuous parameter: the only nontrivial idempotents are $\Pi_{\mathrm{id},++}$ and $\Pi_{\mathrm{id},--}$, and the only symmetry is $i\vec u_{\mathrm r}\mapsto-i\vec u_{\mathrm r}$. There is no path of families, no torus of rescalings and no lift to a double cover. A half-angle has no place in this layer.

## What a Spinor Is Not

A spinor is not an element of $\mathbb{B}_{\mathrm{red}}$; the element is the pair of the two coordinates. It is not a two-component object; it is a single scalar attached to one diagonal line. It is not a projective family, because the projective class of a one-entry column is a single point. It is a coordinate in the canonical Peirce basis.

## Summary

The Peirce coordinates of the reduced biquaternion algebra are $\breve Q_{\pm}=u\pm v$, and the two columns are $(\breve Q_+,0)$ and $(0,\breve Q_-)$. A spinor is one of these columns, equivalently the single complex scalar $\breve Q_+$ or $\breve Q_-$. The basis is canonical, the frame group is trivial, there is no graded split and no half-angle. The multiplication acts on a column by the scalar $\breve Q_\pm$; the bar conjugates the coordinates, the tessarine sign swaps them and the star swaps and conjugates; the reduced norm is the product of the two columns, the definite norm half the sum of their squared moduli, the Krein norm the real part of their Hermitian pairing. A zero-divisor element carries a single nonzero spinor, and the projective class of a one-entry column is a point. The pair $(\breve Q_+,\breve Q_-)$ is the element, not a spinor.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\breve Q_{\pm}=u\pm v$ | The Peirce coordinates |
| $Ξ_{\mathrm{wfn}}^{(\pm)}$ | The column of index $\pm$ |
| $e_\pm=(1,0)$ or $(0,1)$ | The standard spinors, the idempotents' columns |
| $\Pi_{\mathrm{id},++},\quad \Pi_{\mathrm{id},--}$ | The idempotents, the basis units |
| $Q_\pm=Q_t\mp iQ_r$ | The idempotent coordinates of $\breve Q=Q_t+Q_r\vec u_{\mathrm r}$ |

## Further Reading

- [The Peirce Decomposition of the Reduced Biquaternion Algebra](the-peirce-decomposition-of-the-reduced-biquaternion-algebra.html), for the lines and the root of $1$.
- [The Peirce Basis of the Reduced Biquaternion Algebra](the-peirce-basis-of-the-reduced-biquaternion-algebra.html), for the canonical basis.
- [The Two Involutions and the Group of Involutions of the Reduced Biquaternions](the-two-involutions-and-the-group-of-involutions.html), for the bar, the tessarine sign and the star.
- [Norm and Invertibility in the Algebra of the Reduced Biquaternions](norm-and-invertibility-in-the-algebra-of-the-reduced-biquaternions.html), for the reduced-norm criterion and the zero divisors.
- [The Algebraic Norms of the Reduced Biquaternion Algebra: Cones and Level Sets](the-algebraic-norms-of-the-reduced-biquaternion-algebra-cones-and-level-sets.html), for the four norms in the idempotent coordinates.
- [Spinors as Peirce Coordinates in $n$ Dimensions](spinors-as-peirce-coordinates-in-n-dimensions.html), for the nondegenerate case.
