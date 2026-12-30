# __The Peirce Decomposition of the Reduced Biquaternion Algebra__

## Introduction

The reduced biquaternion algebra $\mathbb{B}_{\mathrm{red}}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{C}$ is commutative, associative and unital, of complex dimension $2$, with basis $1,\vec u_{\mathrm r}$ and $(i\vec u_{\mathrm r})^{2}=+1$. Its two idempotents $\Pi_{\mathrm{id},++}=\tfrac12(1+ i\vec u_{\mathrm r}),\quad \Pi_{\mathrm{id},--}=\tfrac12(1- i\vec u_{\mathrm r})$ are complete, orthogonal and central, and the Peirce decomposition relative to them is diagonal: the algebra is the sum of the two lines $\mathbb{C}\Pi_{\mathrm{id},++}$ and $\mathbb{C}\Pi_{\mathrm{id},--}$, and the two mixed components vanish.

This is the degenerate case of the Peirce construction. The mixed components vanish because the idempotents are central, exactly as in the split-complex algebra. The article states the decomposition, the multiplication table, the equations of the two lines, the projectors of the decomposition, the action of the involutions, the dimension count and the root of $1$ that produces the family. The basis and the spinors are *The Peirce Basis of the Reduced Biquaternion Algebra* and *Spinors as Peirce Coordinates in the Reduced Biquaternion Algebra*.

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

## The Peirce Lines in Coordinates

**Proposition (the equations of the lines).** In the coordinates $\breve Q=Q_t+Q_r\vec u_{\mathrm r}$ the two lines are

$$
\mathbb B_{++}=\{\breve Q:Q_-=0\}=\{\breve Q:Q_t+iQ_r=0\}=\mathbb C\Pi_{\mathrm{id},++},\qquad
\mathbb B_{--}=\{\breve Q:Q_+=0\}=\{\breve Q:Q_t-iQ_r=0\}=\mathbb C\Pi_{\mathrm{id},--}.
$$

*Proof.* $Q_+=Q_t-iQ_r$ and $Q_-=Q_t+iQ_r$. The idempotent $\Pi_{\mathrm{id},++}=\tfrac12(1+i\vec u_{\mathrm r})$ has $Q_t=\tfrac12$ and $Q_r=\tfrac i2$, so $Q_-=\tfrac12+i\,\tfrac i2=0$ and $Q_+=1$; its line is the set $\{Q_-=0\}$, which is also $\{Q_t+iQ_r=0\}$ because $Q_-$ is exactly that combination. The line $\mathbb C\Pi_{\mathrm{id},--}$ is the same with the indices exchanged.

**Corollary (the real equations).** With $Q_t=q_1+iq_2$ and $Q_r=q_3+iq_4$,

$$
\mathbb B_{++}=\{q_1=q_4,\ q_2=-q_3\},\qquad \mathbb B_{--}=\{q_1=-q_4,\ q_2=q_3\};
$$

each is a real plane through the origin.

*Proof.* $Q_t+iQ_r=(q_1-q_4)+i(q_2+q_3)$, which vanishes iff $q_1=q_4$ and $q_2=-q_3$; $Q_t-iQ_r=(q_1+q_4)+i(q_2-q_3)$, which vanishes iff $q_1=-q_4$ and $q_2=q_3$.

**Corollary (the lines meet only at the origin).** $\mathbb B_{++}\cap\mathbb B_{--}=\{0\}$.

*Proof.* An element of the intersection has $Q_+=Q_-=0$, hence $Q_t=Q_r=0$ and $\breve Q=0$.

**Proposition (the isotropy of the lines).** The two lines are isotropic for $\langle\cdot\rangle_{\mathrm{ts}}$ and for $\langle\cdot\rangle_*$: on each of them $Q_+Q_-=0$ and $\operatorname{Re}(Q_+\bar Q_-)=0$. They are not isotropic for $\langle\cdot\rangle$ nor for $\langle\cdot\rangle_{\mathrm{ts}*}$: on $\mathbb B_{++}$ those two norms equal $\tfrac12Q_+^{2}$ and $\tfrac12|Q_+|^{2}$, both nonzero when $Q_+\neq0$, and the same with $Q_-$ on $\mathbb B_{--}$.

*Proof.* On $\mathbb B_{++}$ one has $Q_-=0$, so $Q_+Q_-=0$ and $\operatorname{Re}(Q_+\bar Q_-)=0$, while $\tfrac12(Q_+^{2}+Q_-^{2})=\tfrac12Q_+^{2}$ and $\tfrac12(|Q_+|^{2}+|Q_-|^{2})=\tfrac12|Q_+|^{2}$; on $\mathbb B_{--}$ the roles of $Q_+$ and $Q_-$ are exchanged.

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

## The Projectors of the Decomposition

**Definition.** The **projectors** of the decomposition are the two linear maps

$$
P_+(\breve Q)=\breve Q\,\Pi_{\mathrm{id},++},\qquad P_-(\breve Q)=\breve Q\,\Pi_{\mathrm{id},--}.
$$

**Proposition (the projector identities).** $P_+^{2}=P_+$, $P_-^{2}=P_-$, $P_+P_-=P_-P_+=0$ and $P_++P_-=\mathrm{id}$. The image of $P_+$ is $\mathbb B_{++}$ and its kernel is $\mathbb B_{--}$; the image of $P_-$ is $\mathbb B_{--}$ and its kernel is $\mathbb B_{++}$.

*Proof.* $P_+^{2}(\breve Q)=(\breve Q\Pi_{\mathrm{id},++})\Pi_{\mathrm{id},++}=\breve Q\Pi_{\mathrm{id},++}=P_+(\breve Q)$ because $\Pi_{\mathrm{id},++}^{2}=\Pi_{\mathrm{id},++}$, and similarly for $P_-$; $P_+P_-(\breve Q)=\breve Q\Pi_{\mathrm{id},++}\Pi_{\mathrm{id},--}=0$; $P_+(\breve Q)+P_-(\breve Q)=\breve Q(\Pi_{\mathrm{id},++}+\Pi_{\mathrm{id},--})=\breve Q$. For the image, $P_+(\breve Q)=\breve Q_+\Pi_{\mathrm{id},++}$ lies in $\mathbb B_{++}$, and every element $a\Pi_{\mathrm{id},++}$ of $\mathbb B_{++}$ is fixed by $P_+$, so the image is all of $\mathbb B_{++}$; $P_+(\breve Q)=0$ iff $\breve Q_+=0$, iff $\breve Q\in\mathbb B_{--}$. The statements for $P_-$ are the same with the indices exchanged.

**Corollary (the coordinates are the projections).** In the Peirce coordinates

$$
P_+(\breve Q)=\breve Q_+\Pi_{\mathrm{id},++},\qquad P_-(\breve Q)=\breve Q_-\Pi_{\mathrm{id},--},
$$

so the two coordinates are the scalars of the two projections and the element is the sum of its two projections.

*Proof.* $P_+(\breve Q)=\breve Q\Pi_{\mathrm{id},++}=(\breve Q_+\Pi_{\mathrm{id},++}+\breve Q_-\Pi_{\mathrm{id},--})\Pi_{\mathrm{id},++}=\breve Q_+\Pi_{\mathrm{id},++}$; the second formula is the same with $-$ in place of $+$.

## The Decomposition and the Involutions

**Proposition (the three involutions on the decomposition).** The bar fixes each idempotent, hence preserves each line and acts on it by complex conjugation of the scalar: $\overline{a\Pi_{\mathrm{id},\pm\pm}}=\bar a\,\Pi_{\mathrm{id},\pm\pm}$. The tessarine sign exchanges the two lines: $(a\Pi_{\mathrm{id},++})_{\mathrm{ts}}=a\Pi_{\mathrm{id},--}$. The star exchanges the two lines and conjugates the scalar: $(a\Pi_{\mathrm{id},++})^{*}=\bar a\,\Pi_{\mathrm{id},--}$.

*Proof.* The bar fixes $1$ and $i\vec u_{\mathrm r}$, so it fixes $\Pi_{\mathrm{id},\pm\pm}=\tfrac12(1\pm i\vec u_{\mathrm r})$, and it is $\mathbb C$-antilinear, so it conjugates the scalar. The tessarine sign sends $i\vec u_{\mathrm r}$ to $-i\vec u_{\mathrm r}$, so it exchanges $\Pi_{\mathrm{id},++}$ and $\Pi_{\mathrm{id},--}$, and it is $\mathbb C$-linear. The star is the composite of the two, so it exchanges the lines and conjugates the scalar.

**Corollary (the fixed elements of the involutions).** An element is bar-fixed iff both coordinates are real; tessarine-fixed iff $Q_+=Q_-$, that is iff it lies in the scalar line $\mathbb C$; star-fixed iff $Q_-=\bar Q_+$. The star-fixed space is a real plane that meets each of the two lines only at $0$.

*Proof.* By the proposition the bar-fixed condition is $\bar Q_+=Q_+$ and $\bar Q_-=Q_-$, the tessarine-fixed condition is $Q_-=Q_+$, and the star-fixed condition is $\bar Q_-=Q_+$ and $\bar Q_+=Q_-$, the same equation. On $\mathbb B_{++}$ one has $Q_-=0$, so the star-fixed condition gives $Q_+=0$; on $\mathbb B_{--}$ the same with the indices exchanged.

## The Root of $1$

**Proposition.** The roots of $x^{2}=1$ in $\mathbb{B}_{\mathrm{red}}$ are $1,-1,i\vec u_{\mathrm r},-i\vec u_{\mathrm r}$.

**Proof.** Write $x=u+i\vec u_{\mathrm r}v$ with $u,v\in\mathbb{C}$. Then $x^{2}=u^{2}+v^{2}+2uvi\vec u_{\mathrm r}$, so $x^{2}=1$ is equivalent to

$$
u^{2}+v^{2}=1,\qquad 2uv=0.
$$

If $v=0$ then $u=\pm1$; if $u=0$ then $v=\pm1$. These are the four elements listed.

**The family from the root.** The nontrivial roots are $\pm i\vec u_{\mathrm r}$, and

$$
\Pi_{\mathrm{id},++}=\frac{1+ i\vec u_{\mathrm r}}{2},\qquad \Pi_{\mathrm{id},--}=\frac{1- i\vec u_{\mathrm r}}{2}.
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
i\vec u_{\mathrm r}=\Pi_{\mathrm{id},++}-\Pi_{\mathrm{id},--},\qquad \Pi_{\mathrm{id},++}=\frac{1+ i\vec u_{\mathrm r}}{2},\qquad \Pi_{\mathrm{id},--}=\frac{1- i\vec u_{\mathrm r}}{2}.
$$

## The Dimension Count of the Decomposition

**Proposition (the dimensions of the four lines).** $\dim_{\mathbb C}\mathbb B_{++}=1$, $\dim_{\mathbb C}\mathbb B_{--}=1$, $\dim_{\mathbb C}\mathbb B_{+-}=\dim_{\mathbb C}\mathbb B_{-+}=0$, and

$$
\dim_{\mathbb C}\mathbb B_{\mathrm{red}}=1+0+0+1=2 .
$$

Over $\mathbb R$ the two nonzero lines are real planes, $\dim_{\mathbb R}\mathbb B_{++}=\dim_{\mathbb R}\mathbb B_{--}=2$, and $4=2+0+0+2$.

*Proof.* Each diagonal line is $\mathbb C\Pi_{\mathrm{id},\pm\pm}$, a complex line of complex dimension $1$ and real dimension $2$; the mixed lines are the zero subspace; the sums are the dimension of the algebra, $2$ over $\mathbb C$ and $4$ over $\mathbb R$.

**Corollary (the sum is direct).** $\mathbb B_{\mathrm{red}}=\mathbb B_{++}\oplus\mathbb B_{--}$ is a direct sum of complex vector spaces, and each summand is closed under multiplication.

*Proof.* The intersection is the origin by the corollary on the intersection of the two lines, and their sum is the algebra because $\Pi_{\mathrm{id},++}+\Pi_{\mathrm{id},--}=1$; the closure under multiplication is the multiplication rule.

## The Decomposition and the Zero Divisors

**Proposition (the zero divisors are the lines minus the origin).** An element $\breve Q\neq0$ is a zero divisor iff it lies in $\mathbb B_{++}\cup\mathbb B_{--}$; every element outside the union of the two lines is invertible.

*Proof.* The reduced-norm criterion says that $\breve Q$ is a zero divisor iff $\langle\breve Q\rangle_{\mathrm{ts}}=Q_+Q_-=0$, iff $Q_+=0$ or $Q_-=0$, iff $\breve Q\in\mathbb B_{--}\cup\mathbb B_{++}$; and $\breve Q$ is invertible iff $Q_+Q_-\neq0$, iff $\breve Q\notin\mathbb B_{++}\cup\mathbb B_{--}$.

**Corollary (the algebra is not a division algebra).** The algebra has nonzero zero divisors, the nonzero elements of the two lines, so it is not a division algebra; it is the direct product $\mathbb C\times\mathbb C$ and its group of invertibles is $\mathbb C^{\times}\times\mathbb C^{\times}$.

*Proof.* $\Pi_{\mathrm{id},++}$ is a nonzero zero divisor, $\Pi_{\mathrm{id},++}\Pi_{\mathrm{id},--}=0$; the group of invertibles of $\mathbb C\times\mathbb C$ is the pair of the two nonzero coordinate groups.

## What the Decomposition Does Not Give

The decomposition gives two lines, each spanned by its idempotent, and no mixed line. It gives no off-diagonal element to choose, no frame freedom, no coordinate mixing and no two-component spinor. The basis is canonical and the spinor is a single complex scalar; these are the degenerate forms of the two constructions, treated in the next two articles.

## Summary

The reduced biquaternion algebra $\mathbb{B}_{\mathrm{red}}=\mathbb{C}[\vec u_{\mathrm r}]/(\vec u_{\mathrm r}^{2}+1)$, of complex dimension $2$, has the complete orthogonal family $\Pi_{\mathrm{id},++}=\tfrac12(1+ i\vec u_{\mathrm r}),\quad \Pi_{\mathrm{id},--}=\tfrac12(1- i\vec u_{\mathrm r})$. The idempotents are central, so the Peirce decomposition is diagonal, $\mathbb{B}_{\mathrm{red}}=\mathbb{C}\Pi_{\mathrm{id},++}\oplus\mathbb{C}\Pi_{\mathrm{id},--}$, with the mixed components zero. The two lines are the planes $\{Q_-=0\}$ and $\{Q_+=0\}$, they are isotropic for $\langle\cdot\rangle_{\mathrm{ts}}$ and for $\langle\cdot\rangle_*$, they are the zero-divisor lines minus the origin, and the projectors $P_\pm(\breve Q)=\breve Q\Pi_{\mathrm{id},\pm\pm}$ satisfy $P_+^{2}=P_+$, $P_-^{2}=P_-$, $P_+P_-=0$, $P_++P_-=\mathrm{id}$. The bar preserves each line and conjugates its scalar, the tessarine sign exchanges the two lines, the star exchanges them and conjugates; the dimension count is $2=1+0+0+1$ over $\mathbb{C}$ and $4=2+0+0+2$ over $\mathbb R$. The multiplication is componentwise, the algebra is $\mathbb{C}\times\mathbb{C}$, and the nontrivial roots of $1$ are $\pm i\vec u_{\mathrm r}$, both giving the same unordered family.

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
