# __The Peirce Basis of the Reduced Biquaternion Algebra__

## Introduction

The Peirce decomposition of the reduced biquaternion algebra has two diagonal lines and no mixed line. A Peirce basis is the pair of the two idempotents, $\Pi_{\mathrm{id},++}$ and $\Pi_{\mathrm{id},--}$, and it is canonical: there is no element to choose, no frame freedom and no freedom.

This article states the basis, proves its uniqueness, gives the coordinates and their multiplication table, the change of basis from the complex basis, the symmetry group of the basis and the degenerate dimension count. It assumes *The Peirce Decomposition of the Reduced Biquaternion Algebra*.

## The Definition

**Definition.** A **Peirce basis** of $\mathbb{B}_{\mathrm{red}}$ relative to the family $\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--}$ is a family $E_{\sigma\tau}\in\mathbb{B}_{\sigma\tau}$, one element for each pair, with

$$
E_{\sigma\tau}E_{\mu\nu}=\delta_{\tau\mu}E_{\sigma\nu},\qquad E_{\sigma\sigma}=\Pi_{\mathrm{id},\sigma}.
$$

**The off-diagonal elements do not exist.** Since $\mathbb{B}_{+-}=\mathbb{B}_{-+}=0$, the only possible elements are $E_{++}$ and $E_{--}$, and the definition forces

$$
E_{++}=\Pi_{\mathrm{id},++},\qquad E_{--}=\Pi_{\mathrm{id},--}.
$$

So the Peirce basis is the pair $\{\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--}\}$.

## Existence and Uniqueness

**Theorem.** The Peirce basis exists and is unique.

**Proof.** The diagonal line $\mathbb{B}_{++}=\mathbb{C}\Pi_{\mathrm{id},++}$ contains the two idempotents $0$ and $\Pi_{\mathrm{id},++}$; a basis element is nonzero, so it is $\Pi_{\mathrm{id},++}$. The same argument gives $E_{--}=\Pi_{\mathrm{id},--}$. The product rule holds because $\Pi_{\mathrm{id},++}\Pi_{\mathrm{id},--}=0$ and $\Pi_{\mathrm{id},++}^{2}=\Pi_{\mathrm{id},++},\quad \Pi_{\mathrm{id},--}^{2}=\Pi_{\mathrm{id},--}$. There is no other choice, because there is no other line.

**There is no frame freedom.** In the general theory two bases differ by $E_{\sigma\tau}\mapsto t_{\sigma}t_{\tau}^{-1}E_{\sigma\tau}$. Here the only entries are diagonal, and the replacement reads

$$
E_{\sigma\sigma}\longmapsto t_{\sigma}t_{\sigma}^{-1}E_{\sigma\sigma}=E_{\sigma\sigma}.
$$

The formula is defined but acts trivially. The effective frame group is the trivial group.

## The Coordinates

Every element is

$$
\breve Q=\breve Q_+E_{++}+\breve Q_-E_{--},\qquad \breve Q_{\pm}=u\pm v.
$$

The coordinate array is diagonal:

$$
\begin{pmatrix}\breve Q_+&0\\0&\breve Q_-\end{pmatrix}.
$$

The product is the componentwise product,

$$
(\breve Q_+,\breve Q_-)(\breve R_{+},\breve R_{-})=(\breve Q_+\breve R_{+},\breve Q_-\breve R_{-}),
$$

which is the matrix product of the diagonal arrays. The coordinates are the idempotent coordinates of the algebra, and no choice entered their definition.

## The Products of the Basis Elements

**Proposition (the multiplication table).** The two basis elements multiply by

$$
\begin{array}{c|cc}
 & E_{++} & E_{--}\\ \hline
E_{++} & E_{++} & 0\\
E_{--} & 0 & E_{--}
\end{array}
$$

that is $E_{++}^{2}=E_{++}$, $E_{--}^{2}=E_{--}$ and $E_{++}E_{--}=E_{--}E_{++}=0$.

*Proof.* $E_{++}=\Pi_{\mathrm{id},++}$ and $E_{--}=\Pi_{\mathrm{id},--}$ are idempotents and are orthogonal, $\Pi_{\mathrm{id},++}\Pi_{\mathrm{id},--}=0$; the algebra is commutative, so both cross products vanish.

**Corollary (the unit and the generator).** In the Peirce basis

$$
1=E_{++}+E_{--},\qquad i\vec u_{\mathrm r}=E_{++}-E_{--},
$$

and conversely $E_{\pm\pm}=\tfrac12(1\pm i\vec u_{\mathrm r})$.

*Proof.* $\Pi_{\mathrm{id},++}+\Pi_{\mathrm{id},--}=\tfrac12(1+i\vec u_{\mathrm r})+\tfrac12(1-i\vec u_{\mathrm r})=1$ and $\Pi_{\mathrm{id},++}-\Pi_{\mathrm{id},--}=\tfrac12(1+i\vec u_{\mathrm r})-\tfrac12(1-i\vec u_{\mathrm r})=i\vec u_{\mathrm r}$; the two displayed formulas are these identities read in the two directions.

**Corollary (the coordinate arrays of the basis).** The coordinate array of $E_{++}$ is $\operatorname{diag}(1,0)$ and that of $E_{--}$ is $\operatorname{diag}(0,1)$; the two arrays are the diagonal matrix units.

*Proof.* The coordinate of index $+$ of $E_{++}$ is $1$ and its coordinate of index $-$ is $0$; the other element is the same with the indices exchanged.

**Corollary (the products with an element).** For every $\breve Q$,

$$
\breve Q E_{++}=\breve Q_+E_{++},\qquad \breve Q E_{--}=\breve Q_-E_{--},
$$

so the two basis elements are the projectors onto the two lines.

*Proof.* $\breve Q E_{++}=(\breve Q_+E_{++}+\breve Q_-E_{--})E_{++}=\breve Q_+E_{++}$ by the table.

## The Change of Basis from the Complex Basis

**Proposition (the two coordinate systems).** Write $\breve Q=u\cdot1+w\cdot(i\vec u_{\mathrm r})$ in the complex basis $(1,i\vec u_{\mathrm r})$. The Peirce coordinates and the complex coordinates are related by

$$
\begin{pmatrix}u\\ w\end{pmatrix}=\frac12\begin{pmatrix}1&1\\1&-1\end{pmatrix}\begin{pmatrix}\breve Q_+\\ \breve Q_-\end{pmatrix},\qquad
\begin{pmatrix}\breve Q_+\\ \breve Q_-\end{pmatrix}=\begin{pmatrix}1&1\\1&-1\end{pmatrix}\begin{pmatrix}u\\ w\end{pmatrix}.
$$

*Proof.* $\breve Q=Q_+E_{++}+Q_-E_{--}=\tfrac12(Q_++Q_-)\cdot1+\tfrac12(Q_+-Q_-)\cdot i\vec u_{\mathrm r}$ by the corollary on the unit and the generator, so $u=\tfrac12(Q_++Q_-)$ and $w=\tfrac12(Q_+-Q_-)$; the inverse display is the pair of relations $Q_+=u+w$, $Q_-=u-w$.

**Corollary (invertibility of the change).** The change-of-basis matrix $S=\tfrac12\begin{pmatrix}1&1\\1&-1\end{pmatrix}$ satisfies $S^{2}=\tfrac12\mathrm I$ and $S^{-1}=\begin{pmatrix}1&1\\1&-1\end{pmatrix}$; its determinant is $-\tfrac12$. The Peirce pair is a basis.

*Proof.* $\begin{pmatrix}1&1\\1&-1\end{pmatrix}^{2}=2\mathrm I$, so $S^{2}=\tfrac12\mathrm I$ and $S^{-1}=2S$; the determinant of $S$ is $-\tfrac12$.

**Corollary (the real slice).** For real $u,w$ the element is in the real form $\mathbb R\{1,i\vec u_{\mathrm r}\}$, and its Peirce coordinates are real; conversely $u,w\in\mathbb R$ iff $\breve Q_+,\breve Q_-\in\mathbb R$.

*Proof.* $u=\tfrac12(\breve Q_++\breve Q_-)$ and $w=\tfrac12(\breve Q_+-\breve Q_-)$ are real exactly when $\breve Q_+=u+w$ and $\breve Q_-=u-w$ are real.

## The Symmetry Group of the Basis

**Theorem (the automorphism group).** The $\mathbb C$-algebra automorphisms of $\mathbb B_{\mathrm{red}}$ are the identity and the map $\varsigma$ with $\varsigma(i\vec u_{\mathrm r})=-i\vec u_{\mathrm r}$; $\varsigma$ exchanges $E_{++}$ and $E_{--}$, and the group is $\{1,\varsigma\}\cong\mathbb Z/2$.

*Proof.* An automorphism fixes $0$ and $1$, preserves products and therefore preserves the equation $x^{2}=x$; hence it permutes the set of nontrivial idempotents $\{E_{++},E_{--}\}$. If it fixes both, it fixes the basis and is the identity. If it exchanges them, it sends $i\vec u_{\mathrm r}=E_{++}-E_{--}$ to $E_{--}-E_{++}=-i\vec u_{\mathrm r}$. The map $\varsigma$ defined by $i\vec u_{\mathrm r}\mapsto-i\vec u_{\mathrm r}$ on the generators realizes this case: it fixes $1$, and $(i\vec u_{\mathrm r})^{2}=1=(-i\vec u_{\mathrm r})^{2}$ makes it an algebra map.

**Corollary (the labels).** $\varsigma$ exchanges the coordinates $\breve Q_+\leftrightarrow\breve Q_-$ and preserves the unordered pair $\{\breve Q_+,\breve Q_-\}$; the Peirce coordinates are determined up to this single exchange.

*Proof.* $\varsigma(\breve Q)=\breve Q_-E_{++}+\breve Q_+E_{--}$ by the exchange of the two basis elements.

**Proposition (the involutions on the basis).** The bar is a $\mathbb C$-antilinear algebra automorphism fixing each $E_{\pm\pm}$ (it conjugates the coordinates); the tessarine sign is the automorphism $\varsigma$, exchanging the two basis elements; the star is the composite.

*Proof.* The bar fixes $1$ and $i\vec u_{\mathrm r}$, so it fixes $E_{\pm\pm}=\tfrac12(1\pm i\vec u_{\mathrm r})$ and conjugates the scalar coefficients. The tessarine sign sends $i\vec u_{\mathrm r}$ to $-i\vec u_{\mathrm r}$, which is $\varsigma$, and $\varsigma(E_{++})=E_{--}$. The star is the composite $\bar{\cdot}\circ{}_{\mathrm{ts}}$.

## The Dimension Count

**The family.** The idempotents of $\mathbb{B}_{\mathrm{red}}\cong\mathbb{C}\times\mathbb{C}$ are $(0,0)$, $(1,0)$, $(0,1)$ and $(1,1)$. The nontrivial complete orthogonal pairs are $(\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--})$ and $(\Pi_{\mathrm{id},--},\Pi_{\mathrm{id},++})$, the same unordered family, with the two labelings exchanged by $i\vec u_{\mathrm r}\mapsto-i\vec u_{\mathrm r}$. The unordered family space is a single point.

**The frame.** The Peirce basis is unique, so the frame space is a single point.

**The frame group.** The frame group is trivial, of dimension $0$.

**The count.**

$$
0=0+0 .
$$

The automorphism group of $\mathbb{B}_{\mathrm{red}}$ is $\{1,\varsigma\}$ with $\varsigma(i\vec u_{\mathrm r})=-i\vec u_{\mathrm r}$; it has order $2$ and swaps the two lines. It fixes the unordered family and acts on the two labelings. There is no continuous parameter, no torus and no projective family.

## What the Basis Is Not

The basis is not a choice. In the nondegenerate case the word *basis* names a selection inside each line, and the selection carries a frame group; here the selection is forced and the frame group is trivial. The word remains correct, because the two units satisfy the product rule and span the algebra, but it carries no freedom.

The basis is not a second decomposition. The lines are the decomposition; the two idempotents are the only nonzero elements available.

## The Peirce Basis at the Four Idempotents and the Degenerate Morita Context

Relative to an idempotent $\Pi_{\mathrm{id},++}=\tfrac12(1+i\vec u_{\mathrm r})$, the Peirce decomposition of $\mathbb B_{\mathrm{red}}$ has the four pieces $\Pi_{++}A\Pi_{++}$, $\Pi_{++}A\Pi_{--}$, $\Pi_{--}A\Pi_{++}$, $\Pi_{--}A\Pi_{--}$. Because the algebra is commutative, the two **mixed corners vanish**: $\Pi_{++}A\Pi_{--}=\Pi_{--}A\Pi_{++}=0$.

**Theorem (the Peirce pieces).** $\Pi_{++}A\Pi_{++}=\mathbb C\Pi_{++}$, $\Pi_{--}A\Pi_{--}=\mathbb C\Pi_{--}$, the two mixed corners are $0$; the Peirce decomposition is $A=\mathbb C\Pi_{++}\oplus\mathbb C\Pi_{--}\cong\mathbb C\oplus\mathbb C$.

*Proof.* The commutativity; $\Pi_{++}\Pi_{--}=0$.

**Theorem (the four idempotents).** The idempotents of the algebra are the four elements $0,\Pi_{++},\Pi_{--},1$; they are the roots of $x^2=x$ in $A$, and they are the images $\tfrac12(1+\zeta)$ of the four roots $\zeta\in\{1,-1,i\vec u_{\mathrm r},-i\vec u_{\mathrm r}\}$ of $x^2=1$; each idempotent gives a Peirce decomposition (with the two mixed corners $0$ and the two trivial pieces).

*Proof.* The coordinate equations $q_\pm^2=q_\pm$ in $\mathbb C\oplus\mathbb C$; the halving map sends the four roots of $1$ onto the four idempotents, $\tfrac12(1+1)=1$, $\tfrac12(1-1)=0$, $\tfrac12(1+i\vec u_{\mathrm r})=\Pi_{++}$, $\tfrac12(1-i\vec u_{\mathrm r})=\Pi_{--}$.

**Theorem (the Morita context is degenerate).** The Peirce basis $(\Pi_{++},\Pi_{--})$ has the two mixed corners $0$: the Morita context $(A_{11},A_{12},A_{21},A_{22})$ with $A_{12}=A_{21}=0$ is the direct product of the two algebras $\mathbb C$; the diagonal subalgebra is the whole algebra, and the "carriers" $A\Pi_{\pm\pm}$ are the two copies $\mathbb C\Pi_{\pm\pm}$ (no nontrivial bimodule).

*Proof.* The vanishing of the mixed corners; $A\Pi_{++}=\mathbb C\Pi_{++}$.

## Summary

The Peirce basis of the reduced biquaternion algebra is the pair $\{\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--}\}$, and it is unique. Every element is $\breve Q=\breve Q_+\Pi_{\mathrm{id},++}+\breve Q_-\Pi_{\mathrm{id},--}$ with $\breve Q_{\pm}=u\pm v$, the coordinate array is diagonal, and the product is componentwise. The multiplication table is diagonal, $1=E_{++}+E_{--}$ and $i\vec u_{\mathrm r}=E_{++}-E_{--}$, the change of basis from $(1,i\vec u_{\mathrm r})$ has matrix $\tfrac12\begin{pmatrix}1&1\\1&-1\end{pmatrix}$ of determinant $-\tfrac12$, the frame group is trivial, the dimension count is $0=0+0$, and the only symmetry is $i\vec u_{\mathrm r}\mapsto-i\vec u_{\mathrm r}$, which swaps the two lines.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\Pi_{\mathrm{id},++}=\tfrac12(1+ i\vec u_{\mathrm r}),\quad \Pi_{\mathrm{id},--}=\tfrac12(1- i\vec u_{\mathrm r})$ | The two idempotents |
| $E_{++}=\Pi_{\mathrm{id},++}$, $E_{--}=\Pi_{\mathrm{id},--}$ | The Peirce basis |
| $\breve Q_{\pm}=u\pm v$ | The coordinates |
| $\varsigma(i\vec u_{\mathrm r})=-i\vec u_{\mathrm r}$ | The nontrivial automorphism, equal to the tessarine sign on $\mathbb B_{\mathrm{red}}$ |
| $S=\tfrac12\begin{pmatrix}1&1\\1&-1\end{pmatrix}$ | The change of basis from $(1,i\vec u_{\mathrm r})$ to $(E_{++},E_{--})$ |

## Further Reading

- [The Peirce Decomposition of the Reduced Biquaternion Algebra](the-peirce-decomposition-of-the-reduced-biquaternion-algebra.html), for the lines and their multiplication.
- [Spinors as Peirce Coordinates in the Reduced Biquaternion Algebra](spinors-as-peirce-coordinates-in-the-reduced-biquaternion-algebra.html), for the degenerate spinor.
- [The Peirce Basis in $n$ Dimensions](the-peirce-basis-in-n-dimensions.html), for the nondegenerate case and the frame group.
