# __The Peirce Decomposition of the Split-Complex Algebra__

## Introduction

The split-complex algebra $\mathbb{C}_{\mathrm{spl}}=\mathbb{R}[j]$, with $j^{2}=+1$, carries the two idempotents $\Pi_{\mathrm{id},++}=\tfrac12(1+j),\quad \Pi_{\mathrm{id},--}=\tfrac12(1-j)$. They are complete, orthogonal and central, and the Peirce decomposition relative to them is diagonal: the algebra is the sum of the two lines $\mathbb{R}\Pi_{\mathrm{id},++}$ and $\mathbb{R}\Pi_{\mathrm{id},--}$, and the two mixed components vanish.

This is the degenerate case of the Peirce construction. The general theory allows mixed components of dimension one or more; here they are zero, because the idempotents are central. The article states the decomposition for this algebra, gives the multiplication table and the root of $1$ that produces the family. The basis and the spinors are the subjects of *The Peirce Basis of the Split-Complex Algebra* and *Spinors as Peirce Coordinates in the Split-Complex Algebra*.

## The Algebra and the Family

**The algebra.** $\mathbb{C}_{\mathrm{spl}}=\mathbb{R}[j]$ with $j^{2}=+1$ is commutative, associative and unital, of real dimension $2$, with basis $1,j$. A general element is

$$
Q=q+jq',\qquad q,q'\in\mathbb{R}.
$$

The conjugation is $\bar Q=q-jq'$.

**The family.** Set

$$
\Pi_{\mathrm{id},++}=\frac{1+j}{2},\qquad \Pi_{\mathrm{id},--}=\frac{1-j}{2}.
$$

Then

$$
\Pi_{\mathrm{id},++}^{2}=\Pi_{\mathrm{id},++},\qquad \Pi_{\mathrm{id},--}^{2}=\Pi_{\mathrm{id},--},\qquad \Pi_{\mathrm{id},++}\Pi_{\mathrm{id},--}=0,\qquad \Pi_{\mathrm{id},++}+\Pi_{\mathrm{id},--}=1 .
$$

The family is complete, orthogonal and idempotent. It is also central: $j\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--}=\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--}j$, so $\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--}$ commutes with every element.

**The coordinates in the family.** Every element has the unique expansion

$$
Q=Q_+\Pi_{\mathrm{id},++}+Q_-\Pi_{\mathrm{id},--},\qquad Q_{\pm}=q\pm q'.
$$

The map $Q\mapsto(Q_+,Q_-)$ is an isomorphism of $\mathbb{R}$-algebras from $\mathbb{C}_{\mathrm{spl}}$ to $\mathbb{R}\times\mathbb{R}$.

## The Peirce Lines

**Definition.** For $\sigma,\tau\in\{+,-\}$ the Peirce line is

$$
\mathbb{C}_{\mathrm{spl},\sigma\tau}=\Pi_{\sigma}\mathbb{C}_{\mathrm{spl}}\Pi_{\tau}.
$$

**Proposition.** The two diagonal lines are one-dimensional, the two mixed lines are zero, and

$$
\mathbb{C}_{\mathrm{spl}}=\mathbb{C}_{\mathrm{spl},++}\oplus\mathbb{C}_{\mathrm{spl},--}.
$$

**Proof.** Since $\Pi_{\sigma}$ is central,

$$
\mathbb{C}_{\mathrm{spl},\sigma\tau}=\Pi_{\sigma}\Pi_{\tau}\mathbb{C}_{\mathrm{spl}}=\delta_{\sigma\tau}\,\Pi_{\sigma}\mathbb{C}_{\mathrm{spl}}.
$$

So $\mathbb{C}_{\mathrm{spl},+-}=\mathbb{C}_{\mathrm{spl},-+}=0$, and

$$
\mathbb{C}_{\mathrm{spl},++}=\Pi_{\mathrm{id},++}\mathbb{C}_{\mathrm{spl}}=\mathbb{R}\Pi_{\mathrm{id},++},\qquad \mathbb{C}_{\mathrm{spl},--}=\Pi_{\mathrm{id},--}\mathbb{C}_{\mathrm{spl}}=\mathbb{R}\Pi_{\mathrm{id},--},
$$

each of real dimension one. The two lines sum to $\mathbb{C}_{\mathrm{spl}}$ because $\Pi_{\mathrm{id},++}+\Pi_{\mathrm{id},--}=1$, and their intersection is zero because $\Pi_{\mathrm{id},++}\Pi_{\mathrm{id},--}=0$.

**The diagonal is canonical.** Each diagonal line is spanned by its idempotent, and the idempotent is determined by the family. There is no off-diagonal line and therefore no off-diagonal element to choose.

## The Multiplication Rule

The general rule of the Peirce decomposition gives, for $\sigma,\tau,\mu,\nu\in\{+,-\}$,

$$
\mathbb{C}_{\mathrm{spl},\sigma\tau}\mathbb{C}_{\mathrm{spl},\mu\nu}\subseteq\delta_{\tau\mu}\mathbb{C}_{\mathrm{spl},\sigma\nu}.
$$

In this algebra the only nonzero lines are the diagonal ones, so the table reduces to

$$
\mathbb{C}_{\mathrm{spl},++}\mathbb{C}_{\mathrm{spl},++}\subseteq\mathbb{C}_{\mathrm{spl},++},\qquad
\mathbb{C}_{\mathrm{spl},--}\mathbb{C}_{\mathrm{spl},--}\subseteq\mathbb{C}_{\mathrm{spl},--},\qquad
\mathbb{C}_{\mathrm{spl},++}\mathbb{C}_{\mathrm{spl},--}=0,\qquad
\mathbb{C}_{\mathrm{spl},--}\mathbb{C}_{\mathrm{spl},++}=0.
$$

In coordinates the product is componentwise:

$$
(Q_+\Pi_{\mathrm{id},++}+Q_-\Pi_{\mathrm{id},--})(R_{+}\Pi_{\mathrm{id},++}+R_{-}\Pi_{\mathrm{id},--})=(Q_+R_{+})\Pi_{\mathrm{id},++}+(Q_-R_{-})\Pi_{\mathrm{id},--}.
$$

## The Root of $1$

**Proposition.** The roots of $x^{2}=1$ in $\mathbb{C}_{\mathrm{spl}}$ are $1,-1,j,-j$.

**Proof.** Write $x=a+bj$. Then $x^{2}=a^{2}+b^{2}+2abj$, so $x^{2}=1$ is equivalent to

$$
a^{2}+b^{2}=1,\qquad 2ab=0.
$$

If $b=0$ then $a=\pm1$; if $a=0$ then $b=\pm1$. These are the four elements listed.

**The family from the root.** The nontrivial roots are $\pm j$, and

$$
\Pi_{\mathrm{id},++}=\frac{1+j}{2},\quad \Pi_{\mathrm{id},--}=\frac{1-j}{2},\qquad \Pi_{\mp}=\frac{1\mp j}{2}.
$$

The two roots give the same unordered family: the root $j$ attaches $\Pi_{\mathrm{id},++}$ to $+1$ and $\Pi_{\mathrm{id},--}$ to $-1$, and the root $-j$ exchanges the two labels. The family is the spectral family of $j$.

**The root is not needed.** The pair $\{\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--}\}$ is the only nontrivial complete orthogonal pair of $\mathbb{C}_{\mathrm{spl}}$: the idempotents of $\mathbb{R}\times\mathbb{R}$ are $(0,0)$, $(1,0)$, $(0,1)$ and $(1,1)$. So the family is unique as an unordered pair, and every root of $1$ different from $\pm1$ produces it.

## Central Idempotents and the Product Decomposition

Because $\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--}$ is central, the decomposition $\mathbb{C}_{\mathrm{spl}}=\mathbb{C}_{\mathrm{spl},++}\oplus\mathbb{C}_{\mathrm{spl},--}$ is a decomposition into two algebras, each with unit $\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--}$, and the algebra is the direct product of them:

$$
\mathbb{C}_{\mathrm{spl}}\cong\mathbb{R}\Pi_{\mathrm{id},++}\times\mathbb{R}\Pi_{\mathrm{id},--},\qquad Q\longmapsto(Q_+,Q_-).
$$

This is the structural reason for the vanishing of the mixed lines. In a general Peirce decomposition the mixed line $\mathbb{C}_{\mathrm{spl},+-}$ need not vanish; it vanishes exactly when $\Pi_{\mathrm{id},++}$ is central, because then $\Pi_{\mathrm{id},++}\mathbb{C}_{\mathrm{spl}}\Pi_{\mathrm{id},--}=\Pi_{\mathrm{id},++}\Pi_{\mathrm{id},--}\mathbb{C}_{\mathrm{spl}}=0$.

The scalar $j$ is the difference of the two idempotents:

$$
j=\Pi_{\mathrm{id},++}-\Pi_{\mathrm{id},--},\qquad \Pi_{\mathrm{id},++}=\frac{1+j}{2},\quad \Pi_{\mathrm{id},--}=\frac{1-j}{2}.
$$

## What the Decomposition Does Not Give

The decomposition gives two lines, each spanned by its idempotent, and no mixed line. It gives no off-diagonal element to choose, no frame freedom, no coordinate mixing and no two-component spinor. The basis is canonical and the spinor is a single scalar; these are the degenerate forms of the two constructions, and they are treated in the next two articles.

## Summary

The split-complex algebra $\mathbb{C}_{\mathrm{spl}}=\mathbb{R}[j]$, $j^{2}=1$, has the complete orthogonal family $\Pi_{\mathrm{id},++}=\tfrac12(1+j),\quad \Pi_{\mathrm{id},--}=\tfrac12(1-j)$. The idempotents are central, so the Peirce decomposition is diagonal, $\mathbb{C}_{\mathrm{spl}}=\mathbb{R}\Pi_{\mathrm{id},++}\oplus\mathbb{R}\Pi_{\mathrm{id},--}$, with the two mixed components zero. The multiplication is componentwise, the algebra is $\mathbb{R}\times\mathbb{R}$, and the nontrivial roots of $1$ are $\pm j$, both giving the same unordered family.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{C}_{\mathrm{spl}}=\mathbb{R}[j]$, $j^{2}=1$ | The split-complex algebra |
| $Q=q+jq'$ | A general element |
| $\Pi_{\mathrm{id},++}=\tfrac12(1+j),\quad \Pi_{\mathrm{id},--}=\tfrac12(1-j)$ | The two idempotents |
| $Q_{\pm}=q\pm q'$ | The idempotent coordinates |
| $\mathbb{C}_{\mathrm{spl},\sigma\tau}=\Pi_{\sigma}\mathbb{C}_{\mathrm{spl}}\Pi_{\tau}$ | A Peirce component |

## Further Reading

- [The Split-Complex Algebra](split-complex-algebra.html), for the algebra, its conjugation and its geometry.
- [Square Roots of One and the Idempotents of the Split-Complex Algebra](square-roots-of-one-and-the-idempotents-of-the-split-complex-algebra.html), for the idempotents and the halving map.
- [The Peirce Basis of the Split-Complex Algebra](the-peirce-basis-of-the-split-complex-algebra.html), for the canonical basis.
- [Spinors as Peirce Coordinates in the Split-Complex Algebra](spinors-as-peirce-coordinates-in-the-split-complex-algebra.html), for the degenerate spinor.
- [The Peirce Decomposition in $n$ Dimensions](the-peirce-decomposition-in-n-dimensions.html), for the nondegenerate case.
