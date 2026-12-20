# __The Peirce Basis of the Reduced Biquaternion Algebra__

## Introduction

The Peirce decomposition of the reduced biquaternion algebra has two diagonal lines and no mixed line. A Peirce basis is the pair of the two idempotents, $\Pi_{\mathrm{id},+}$ and $\Pi_{\mathrm{id},-}$, and it is canonical: there is no element to choose, no frame freedom and no freedom.

This article states the basis, proves its uniqueness, gives the coordinates and records the degenerate dimension count. It assumes *The Peirce Decomposition of the Reduced Biquaternion Algebra*.

## The Definition

**Definition.** A **Peirce basis** of $\mathbb{B}_{\mathrm{red}}$ relative to the family $\Pi_{\mathrm{id},+},\Pi_{\mathrm{id},-}$ is a family $E_{\sigma\tau}\in\mathbb{B}_{\sigma\tau}$, one element for each pair, with

$$
E_{\sigma\tau}E_{\mu\nu}=\delta_{\tau\mu}E_{\sigma\nu},\qquad E_{\sigma\sigma}=\Pi_{\mathrm{id},\sigma}.
$$

**The off-diagonal elements do not exist.** Since $\mathbb{B}_{\mathrm{nil},+}=\mathbb{B}_{\mathrm{nil},-}=0$, the only possible elements are $E_{\mathrm{id},+}$ and $E_{\mathrm{id},-}$, and the definition forces

$$
E_{\mathrm{id},+}=\Pi_{\mathrm{id},+},\qquad E_{\mathrm{id},-}=\Pi_{\mathrm{id},-}.
$$

So the Peirce basis is the pair $\{\Pi_{\mathrm{id},+},\Pi_{\mathrm{id},-}\}$.

## Existence and Uniqueness

**Theorem.** The Peirce basis exists and is unique.

**Proof.** The diagonal line $\mathbb{B}_{\mathrm{id},+}=\mathbb{C}\Pi_{\mathrm{id},+}$ contains the two idempotents $0$ and $\Pi_{\mathrm{id},+}$; a basis element is nonzero, so it is $\Pi_{\mathrm{id},+}$. The same argument gives $E_{\mathrm{id},-}=\Pi_{\mathrm{id},-}$. The product rule holds because $\Pi_{\mathrm{id},+}\Pi_{\mathrm{id},-}=0$ and $\Pi_{\mathrm{id},\pm}^{2}=\Pi_{\mathrm{id},\pm}$. There is no other choice, because there is no other line.

**There is no frame freedom.** In the general theory two bases differ by $E_{\sigma\tau}\mapsto t_{\sigma}t_{\tau}^{-1}E_{\sigma\tau}$. Here the only entries are diagonal, and the replacement reads

$$
E_{\sigma\sigma}\longmapsto t_{\sigma}t_{\sigma}^{-1}E_{\sigma\sigma}=E_{\sigma\sigma}.
$$

The formula is defined but acts trivially. The effective frame group is the trivial group.

## The Coordinates

Every element is

$$
\breve Q=\breve Q_{\mathrm{id},+}E_{\mathrm{id},+}+\breve Q_{\mathrm{id},-}E_{\mathrm{id},-},\qquad \breve Q_{\mathrm{id},\pm}=u\pm v.
$$

The coordinate array is diagonal:

$$
\begin{pmatrix}\breve Q_{\mathrm{id},+}&0\\0&\breve Q_{\mathrm{id},-}\end{pmatrix}.
$$

The product is the componentwise product,

$$
(\breve Q_{\mathrm{id},+},\breve Q_{\mathrm{id},-})(\breve R_{+},\breve R_{-})=(\breve Q_{\mathrm{id},+}\breve R_{+},\breve Q_{\mathrm{id},-}\breve R_{-}),
$$

which is the matrix product of the diagonal arrays. The coordinates are the idempotent coordinates of the algebra, and no choice entered their definition.

## The Dimension Count

**The family.** The idempotents of $\mathbb{B}_{\mathrm{red}}\cong\mathbb{C}\times\mathbb{C}$ are $(0,0)$, $(1,0)$, $(0,1)$ and $(1,1)$. The nontrivial complete orthogonal pairs are $(\Pi_{\mathrm{id},+},\Pi_{\mathrm{id},-})$ and $(\Pi_{\mathrm{id},-},\Pi_{\mathrm{id},+})$, the same unordered family, with the two labelings exchanged by $i\vec u_{\mathrm r}\mapsto-i\vec u_{\mathrm r}$. The unordered family space is a single point.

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

## Summary

The Peirce basis of the reduced biquaternion algebra is the pair $\{\Pi_{\mathrm{id},+},\Pi_{\mathrm{id},-}\}$, and it is unique. Every element is $\breve Q=\breve Q_{\mathrm{id},+}\Pi_{\mathrm{id},+}+\breve Q_{\mathrm{id},-}\Pi_{\mathrm{id},-}$ with $\breve Q_{\mathrm{id},\pm}=u\pm v$, the coordinate array is diagonal, and the product is componentwise. The frame group is trivial, the dimension count is $0=0+0$, and the only symmetry is $i\vec u_{\mathrm r}\mapsto-i\vec u_{\mathrm r}$, which swaps the two lines.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\Pi_{\mathrm{id},\pm}=\tfrac12(1\pm i\vec u_{\mathrm r})$ | The two idempotents |
| $E_{\mathrm{id},+}=\Pi_{\mathrm{id},+}$, $E_{\mathrm{id},-}=\Pi_{\mathrm{id},-}$ | The Peirce basis |
| $\breve Q_{\mathrm{id},\pm}=u\pm v$ | The coordinates |
| $\varsigma(i\vec u_{\mathrm r})=-i\vec u_{\mathrm r}$ | The nontrivial automorphism |

## Further Reading

- [The Peirce Decomposition of the Reduced Biquaternion Algebra](the-peirce-decomposition-of-the-reduced-biquaternion-algebra.html), for the lines and their multiplication.
- [Spinors as Peirce Coordinates in the Reduced Biquaternion Algebra](spinors-as-peirce-coordinates-in-the-reduced-biquaternion-algebra.html), for the degenerate spinor.
- [The Peirce Basis in $n$ Dimensions](the-peirce-basis-in-n-dimensions.html), for the nondegenerate case and the frame group.
