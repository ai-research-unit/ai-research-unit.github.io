# __The Peirce Decomposition of the Reduced Biquaternion Algebra__

## Introduction

The reduced biquaternion algebra $\mathbb{B}_{\mathrm{red}}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{C}$ is commutative, associative and unital, of complex dimension $2$, with basis $1,\vec u_{\mathrm r}$ and $(i\vec u_{\mathrm r})^{2}=+1$. Its two idempotents $\Pi_{\mathrm{id},++}=\tfrac12(1+ i\vec u_{\mathrm r}),\quad \Pi_{\mathrm{id},--}=\tfrac12(1- i\vec u_{\mathrm r})$ are complete, orthogonal and central, and the Peirce decomposition relative to them is diagonal: the algebra is the sum of the two lines $\mathbb{C}\Pi_{\mathrm{id},++}$ and $\mathbb{C}\Pi_{\mathrm{id},--}$, and the two mixed components vanish.

This is the degenerate case of the Peirce construction. The mixed components vanish because the idempotents are central, exactly as in the split-complex algebra. The article states the decomposition, the multiplication table and the root of $1$ that produces the family. The basis and the spinors are *The Peirce Basis of the Reduced Biquaternion Algebra* and *Spinors as Peirce Coordinates in the Reduced Biquaternion Algebra*.

## The Algebra and the Family

**The algebra.** Over $\mathbb{C}$,

$$
\mathbb{B}_{\mathrm{red}}=\mathbb{C}[\vec u_{\mathrm r}]/(\vec u_{\mathrm r}^{2}+1),\qquad (i\vec u_{\mathrm r})^{2}=1,
$$

with basis $1,\vec u_{\mathrm r}$ and product determined by $(i\vec u_{\mathrm r})^{2}=1$. A general element is

$$
\breve Q=u+i\vec u_{\mathrm r}v,\qquad u,v\in\mathbb{C}.
$$

The algebra is commutative, associative and unital, with unit $1$. Over $\mathbb{R}$ it has dimension $4$; over $\mathbb{C}$ it has dimension $2$. The scalar field of the Peirce decomposition is $\mathbb{C}$.

**The family.** Set

$$
\Pi_{\mathrm{id},++}=\frac{1+i\vec u_{\mathrm r}}{2},\qquad \Pi_{\mathrm{id},--}=\frac{1-i\vec u_{\mathrm r}}{2}.
$$

Then

$$
\Pi_{\mathrm{id},++}^{2}=\Pi_{\mathrm{id},++},\qquad \Pi_{\mathrm{id},--}^{2}=\Pi_{\mathrm{id},--},\qquad \Pi_{\mathrm{id},++}\Pi_{\mathrm{id},--}=0,\qquad \Pi_{\mathrm{id},++}+\Pi_{\mathrm{id},--}=1 .
$$

The family is complete, orthogonal and idempotent. It is central, because $i\vec u_{\mathrm r}$ commutes with $i$ and with every element.

**The coordinates in the family.** Every element has the unique expansion

$$
\breve Q=\breve Q_+\Pi_{\mathrm{id},++}+\breve Q_-\Pi_{\mathrm{id},--},\qquad \breve Q_{\pm}=u\pm v .
$$

The map $\breve Q\mapsto(\breve Q_+,\breve Q_-)$ is an isomorphism of $\mathbb{C}$-algebras from $\mathbb{B}_{\mathrm{red}}$ to $\mathbb{C}\times\mathbb{C}$.

## The Peirce Lines

**Definition.** For $\sigma,\tau\in\{+,-\}$ the Peirce line is

$$
\mathbb{B}_{\sigma\tau}=\Pi_{\mathrm{id},\sigma}\mathbb{B}_{\mathrm{red}}\Pi_{\mathrm{id},\tau}.
$$

**Proposition.** The two diagonal lines are one-dimensional over $\mathbb{C}$, the two mixed lines are zero, and

$$
\mathbb{B}_{\mathrm{red}}=\mathbb{B}_{++}\oplus\mathbb{B}_{--}.
$$

**Proof.** Since $\Pi_{\mathrm{id},\sigma}$ is central,

$$
\mathbb{B}_{\sigma\tau}=\Pi_{\mathrm{id},\sigma}\Pi_{\mathrm{id},\tau}\mathbb{B}_{\mathrm{red}}=\delta_{\sigma\tau}\,\Pi_{\mathrm{id},\sigma}\mathbb{B}_{\mathrm{red}}.
$$

So $\mathbb{B}_{+-}=\mathbb{B}_{-+}=0$, and

$$
\mathbb{B}_{++}=\mathbb{C}\Pi_{\mathrm{id},++},\qquad \mathbb{B}_{--}=\mathbb{C}\Pi_{\mathrm{id},--},
$$

each of complex dimension one. The two lines sum to the algebra because $\Pi_{\mathrm{id},++}+\Pi_{\mathrm{id},--}=1$, and their intersection is zero because $\Pi_{\mathrm{id},++}\Pi_{\mathrm{id},--}=0$.

**The diagonal is canonical.** Each diagonal line is spanned by its idempotent, and the idempotent is determined by the family. There is no off-diagonal line and no off-diagonal element to choose.

## The Multiplication Rule

The general rule gives, for $\sigma,\tau,\mu,\nu\in\{+,-\}$,

$$
\mathbb{B}_{\sigma\tau}\mathbb{B}_{\mu\nu}\subseteq\delta_{\tau\mu}\mathbb{B}_{\sigma\nu}.
$$

In this algebra the only nonzero lines are the diagonal ones, so the table reduces to

$$
\mathbb{B}_{++}\mathbb{B}_{++}\subseteq\mathbb{B}_{++},\qquad
\mathbb{B}_{--}\mathbb{B}_{--}\subseteq\mathbb{B}_{--},\qquad
\mathbb{B}_{++}\mathbb{B}_{--}=0,\qquad
\mathbb{B}_{--}\mathbb{B}_{++}=0.
$$

In coordinates the product is componentwise:

$$
(\breve Q_+\Pi_{\mathrm{id},++}+\breve Q_-\Pi_{\mathrm{id},--})(\breve R_{+}\Pi_{\mathrm{id},++}+\breve R_{-}\Pi_{\mathrm{id},--})=(\breve Q_+\breve R_{+})\Pi_{\mathrm{id},++}+(\breve Q_-\breve R_{-})\Pi_{\mathrm{id},--}.
$$

## The Root of $1$

**Proposition.** The roots of $x^{2}=1$ in $\mathbb{B}_{\mathrm{red}}$ are $1,-1,i\vec u_{\mathrm r},-i\vec u_{\mathrm r}$.

**Proof.** Write $x=u+i\vec u_{\mathrm r}v$ with $u,v\in\mathbb{C}$. Then $x^{2}=u^{2}+v^{2}+2uvi\vec u_{\mathrm r}$, so $x^{2}=1$ is equivalent to

$$
u^{2}+v^{2}=1,\qquad 2uv=0.
$$

If $v=0$ then $u=\pm1$; if $u=0$ then $v=\pm1$. These are the four elements listed.

**The family from the root.** The nontrivial roots are $\pm i\vec u_{\mathrm r}$, and

$$
\Pi_{\mathrm{id},++}=\frac{1+ i\vec u_{\mathrm r}}{2}.
,\qquad 
\Pi_{\mathrm{id},--}=\frac{1- i\vec u_{\mathrm r}}{2}.
$$

The root $i\vec u_{\mathrm r}$ attaches $\Pi_{\mathrm{id},++}$ to $+1$ and $\Pi_{\mathrm{id},--}$ to $-1$; the root $-i\vec u_{\mathrm r}$ exchanges the labels and gives the same unordered family. The family is the spectral family of $i\vec u_{\mathrm r}$.

**The root is not needed.** The idempotents of $\mathbb{C}\times\mathbb{C}$ are $(0,0)$, $(1,0)$, $(0,1)$ and $(1,1)$, so the nontrivial complete orthogonal pairs are $(\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--})$ and $(\Pi_{\mathrm{id},--},\Pi_{\mathrm{id},++})$, the same unordered family. Every nontrivial root of $1$ produces it.

## Central Idempotents and the Product Decomposition

Because $\Pi_{\mathrm{id},++},\quad \Pi_{\mathrm{id},--}$ is central, the decomposition is a decomposition into two algebras, each with unit $\Pi_{\mathrm{id},++},\quad \Pi_{\mathrm{id},--}$, and the algebra is the direct product

$$
\mathbb{B}_{\mathrm{red}}\cong\mathbb{C}\Pi_{\mathrm{id},++}\times\mathbb{C}\Pi_{\mathrm{id},--},\qquad \breve Q\longmapsto(\breve Q_+,\breve Q_-).
$$

This is the structural reason for the vanishing of the mixed lines: for central $\Pi_{\mathrm{id},++}$,

$$
\Pi_{\mathrm{id},++}\mathbb{B}_{\mathrm{red}}\Pi_{\mathrm{id},--}=\Pi_{\mathrm{id},++}\Pi_{\mathrm{id},--}\mathbb{B}_{\mathrm{red}}=0.
$$

The generator $i\vec u_{\mathrm r}$ is the difference of the two idempotents:

$$
i\vec u_{\mathrm r}=\Pi_{\mathrm{id},++}-\Pi_{\mathrm{id},--},\qquad \Pi_{\mathrm{id},++}=\frac{1+ i\vec u_{\mathrm r}}{2}.
,\qquad 
i\vec u_{\mathrm r}=\Pi_{\mathrm{id},++}-\Pi_{\mathrm{id},--},\qquad \Pi_{\mathrm{id},--}=\frac{1- i\vec u_{\mathrm r}}{2}.
$$

## What the Decomposition Does Not Give

The decomposition gives two lines, each spanned by its idempotent, and no mixed line. It gives no off-diagonal element to choose, no frame freedom, no coordinate mixing and no two-component spinor. The basis is canonical and the spinor is a single complex scalar; these are the degenerate forms of the two constructions, treated in the next two articles.

## Summary

The reduced biquaternion algebra $\mathbb{B}_{\mathrm{red}}=\mathbb{C}[\vec u_{\mathrm r}]/(\vec u_{\mathrm r}^{2}+1)$, of complex dimension $2$, has the complete orthogonal family $\Pi_{\mathrm{id},++}=\tfrac12(1+ i\vec u_{\mathrm r}),\quad \Pi_{\mathrm{id},--}=\tfrac12(1- i\vec u_{\mathrm r})$. The idempotents are central, so the Peirce decomposition is diagonal, $\mathbb{B}_{\mathrm{red}}=\mathbb{C}\Pi_{\mathrm{id},++}\oplus\mathbb{C}\Pi_{\mathrm{id},--}$, with the mixed components zero. The multiplication is componentwise, the algebra is $\mathbb{C}\times\mathbb{C}$, and the nontrivial roots of $1$ are $\pm i\vec u_{\mathrm r}$, both giving the same unordered family.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}_{\mathrm{red}}=\mathbb{C}[\vec u_{\mathrm r}]/(\vec u_{\mathrm r}^{2}+1)$ | The reduced biquaternion algebra |
| $\breve Q=u+i\vec u_{\mathrm r}v$ | A general element |
| $\Pi_{\mathrm{id},++}=\tfrac12(1+ i\vec u_{\mathrm r}),\quad \Pi_{\mathrm{id},--}=\tfrac12(1- i\vec u_{\mathrm r})$ | The two idempotents |
| $\breve Q_{\pm}=u\pm v$ | The idempotent coordinates |
| $\mathbb{B}_{\sigma\tau}=\Pi_{\mathrm{id},\sigma}\mathbb{B}_{\mathrm{red}}\Pi_{\mathrm{id},\tau}$ | A Peirce component |

## Further Reading

- [Introduction to the Algebra of the Reduced Biquaternions](introduction-to-the-algebra-of-the-reduced-biquaternions.html), for the algebra and its product.
- [The Peirce Basis of the Reduced Biquaternion Algebra](the-peirce-basis-of-the-reduced-biquaternion-algebra.html), for the canonical basis.
- [Spinors as Peirce Coordinates in the Reduced Biquaternion Algebra](spinors-as-peirce-coordinates-in-the-reduced-biquaternion-algebra.html), for the degenerate spinor.
- [The Peirce Decomposition in $n$ Dimensions](the-peirce-decomposition-in-n-dimensions.html), for the nondegenerate case.
